"""Zero-dependency RSS gig watcher for n8n & AI automation opportunities.

Polls live public RSS/Atom feeds (n8n Community Forum Jobs and Freelancer.com
keyword feeds by default) for automation gigs, deduplicates seen posts in a
local .gig_watcher_state.json file, and renders docs/latest_gigs.md with
tailored 3-line copy-paste replies linking to the public GitHub portfolio.

Note on Reddit RSS: Reddit discontinued unauthenticated public .rss endpoints
(they now return HTTP 404/429 anonymously). Pass --include-reddit to opt back
into polling r/forhire, r/freelance_forhire, and r/n8n.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
STATE_PATH = REPO_ROOT / ".gig_watcher_state.json"
OUTPUT_MD_PATH = REPO_ROOT / "docs" / "latest_gigs.md"
PORTFOLIO_URL = "https://github.com/arulams12/n8n-ai-automation-portfolio"

DEFAULT_FEEDS = [
    ("n8n Community Jobs", "https://community.n8n.io/c/jobs/13.rss"),
    ("Freelancer (n8n)", "https://www.freelancer.com/rss.xml?keyword=n8n"),
    ("Freelancer (automation)", "https://www.freelancer.com/rss.xml?keyword=automation"),
    ("Freelancer (zapier)", "https://www.freelancer.com/rss.xml?keyword=zapier"),
    ("Freelancer (make.com)", "https://www.freelancer.com/rss.xml?keyword=make.com"),
]

REDDIT_FEEDS = [
    ("r/forhire", "https://www.reddit.com/r/forhire/new/.rss"),
    ("r/freelance_forhire", "https://www.reddit.com/r/freelance_forhire/new/.rss"),
    ("r/n8n", "https://www.reddit.com/r/n8n/new/.rss"),
]

KEYWORDS = [
    "n8n",
    "automation",
    "webhook",
    "make.com",
    "zapier",
    "ai workflow",
    "google sheets",
]

KEYWORD_PATTERNS = [
    (kw, re.compile(r"(?<![a-z0-9])" + re.escape(kw) + r"(?![a-z0-9])", re.IGNORECASE))
    for kw in KEYWORDS
]

USER_AGENT = (
    "windows:n8n-portfolio-gig-watcher:1.0 "
    "(public RSS reader; +https://github.com/arulams12/n8n-ai-automation-portfolio)"
)
REQUEST_TIMEOUT_SEC = 15
MAX_RETRIES = 3
RETRY_BACKOFF_SEC = 1.5
MAX_STORED_GIGS = 100

FOR_HIRE_SELF_PROMO_RE = re.compile(r"^\s*\[?\s*for\s+hire\s*\]?", re.IGNORECASE)
TAG_STRIP_RE = re.compile(r"<[^>]+>")
WS_COLLAPSE_RE = re.compile(r"\s+")

ATOM_NS = {"atom": "http://www.w3.org/2005/Atom"}


def clean_text(raw: str | None) -> str:
    if not raw:
        return ""
    unescaped = html.unescape(html.unescape(raw))
    stripped = TAG_STRIP_RE.sub(" ", unescaped)
    return WS_COLLAPSE_RE.sub(" ", stripped).strip()


def canonical_url(url: str) -> str:
    return url.strip().rstrip("/")


def fetch_feed(url: str) -> bytes:
    last_err: Exception | None = None
    for attempt in range(1, MAX_RETRIES + 1):
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": USER_AGENT,
                "Accept": "application/rss+xml, application/atom+xml, application/xml, text/xml;q=0.9",
            },
            method="GET",
        )
        try:
            with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT_SEC) as resp:
                return resp.read()
        except urllib.error.HTTPError as err:
            last_err = err
            if err.code != 429 and 400 <= err.code < 500:
                raise
        except (urllib.error.URLError, TimeoutError, OSError) as err:
            last_err = err

        if attempt < MAX_RETRIES:
            time.sleep(RETRY_BACKOFF_SEC * attempt)

    assert last_err is not None
    raise last_err


def parse_feed_entries(xml_bytes: bytes, source: str) -> list[dict[str, str]]:
    root = ET.fromstring(xml_bytes)
    entries: list[dict[str, str]] = []

    atom_entries = root.findall("atom:entry", ATOM_NS)
    if atom_entries:
        for el in atom_entries:
            title = clean_text(el.findtext("atom:title", default="", namespaces=ATOM_NS))
            link_el = el.find("atom:link[@rel='alternate']", ATOM_NS)
            if link_el is None:
                link_el = el.find("atom:link", ATOM_NS)
            url = link_el.attrib.get("href", "").strip() if link_el is not None else ""
            content = clean_text(el.findtext("atom:content", default="", namespaces=ATOM_NS))
            if not content:
                content = clean_text(el.findtext("atom:summary", default="", namespaces=ATOM_NS))
            published = clean_text(el.findtext("atom:published", default="", namespaces=ATOM_NS))
            if not published:
                published = clean_text(el.findtext("atom:updated", default="", namespaces=ATOM_NS))
            if title and url:
                entries.append(
                    {
                        "id": canonical_url(url),
                        "source": source,
                        "title": title,
                        "url": url,
                        "snippet": content[:500],
                        "published": published,
                    }
                )
        return entries

    for item in root.findall("./channel/item"):
        title = clean_text(item.findtext("title", default=""))
        url = clean_text(item.findtext("link", default=""))
        desc = clean_text(item.findtext("description", default=""))
        pub = clean_text(item.findtext("pubDate", default=""))
        if title and url:
            entries.append(
                {
                    "id": canonical_url(url),
                    "source": source,
                    "title": title,
                    "url": url,
                    "snippet": desc[:500],
                    "published": pub,
                }
            )
    return entries


def find_matching_keywords(title: str, snippet: str, source: str) -> list[str]:
    haystack = f"{title}\n{snippet}"
    matched = [kw for kw, pattern in KEYWORD_PATTERNS if pattern.search(haystack)]
    # Preserve keyword context from dedicated n8n/zapier/make.com feeds when body is brief.
    source_lower = source.lower()
    if not matched and "n8n community jobs" in source_lower:
        if any(term in haystack.lower() for term in ("hiring", "freelance", "engineer", "workflow", "ops")):
            matched.append("n8n")
    return matched


def is_buyer_relevant(entry: dict[str, str]) -> bool:
    title = entry["title"]
    if FOR_HIRE_SELF_PROMO_RE.search(title):
        return False
    return True


def score_gig(gig: dict) -> tuple[int, str]:
    title_lower = gig["title"].lower()
    kw_set = set(gig["matched_keywords"])
    score = len(kw_set) * 2
    if "n8n" in kw_set:
        score += 4
    if "google sheets" in kw_set:
        score += 3
    if "webhook" in kw_set or "ai workflow" in kw_set:
        score += 2
    if "[hiring]" in title_lower or "crm" in title_lower or "lead" in title_lower or "invoice" in title_lower:
        score += 3
    return (score, gig.get("discovered_at", ""))


def build_tailored_reply(entry: dict[str, str], matched: list[str]) -> list[str]:
    combined = f"{entry['title']} {entry['snippet']}".lower()
    matched_set = set(matched)
    has_word = lambda words: any(re.search(r"\b" + re.escape(w) + r"\b", combined) for w in words)

    if has_word(("invoice", "invoices", "lead", "leads", "crm", "gmail", "email", "sheets")) or "google sheets" in matched_set:
        line1 = "Hi — I specialize in self-hosted n8n + Gemini workflows wired to live Google Sheets & Gmail OAuth2."
        line2 = "I recently shipped an invoice & lead auto-processor with HTTP 400 validation, retries, instant high-urgency alerts, and Python E2E tests."
    elif has_word(("ugc", "tiktok", "reels", "shorts", "video ad", "ad creative", "ad script", "copywriting")):
        line1 = "Hi — I build production-ready n8n + Gemini creative automation pipelines for short-form ad and content workflows."
        line2 = "My latest build turns a 6-field brief into 3 hooks, a timed 30s script, 2 CTAs, and ad copy with strict JSON validation and retries."
    elif "make.com" in matched_set or "zapier" in matched_set:
        line1 = "Hi — if you're open to migrating or pairing with self-hosted n8n, I build reliable webhook/API automations with zero per-task bloat."
        line2 = "Every workflow ships with strict schema validation, automatic retries/backoff, credential-free JSON exports, and automated Python tests."
    else:
        line1 = "Hi — I build Dockerized n8n + Gemini AI automation workflows with clean webhook APIs, validation, and retry/error branches."
        line2 = "I deliver sanitized workflow JSON exports, live OAuth integrations (Sheets/Gmail), and zero-dependency Python test suites."

    line3 = f"You can review two verified reference builds here: {PORTFOLIO_URL} — happy to share a quick breakdown for your scope."
    return [line1, line2, line3]


def load_state(path: Path) -> dict:
    if not path.exists():
        return {"seen_ids": [], "gigs": []}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            return {"seen_ids": [], "gigs": []}
        seen_ids = data.get("seen_ids", [])
        gigs = data.get("gigs", [])
        if not isinstance(seen_ids, list) or not isinstance(gigs, list):
            return {"seen_ids": [], "gigs": []}
        return {"seen_ids": seen_ids, "gigs": gigs}
    except (OSError, json.JSONDecodeError):
        return {"seen_ids": [], "gigs": []}


def save_state(path: Path, state: dict) -> None:
    tmp_path = path.with_suffix(".tmp")
    tmp_path.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp_path.replace(path)


def render_markdown(
    gigs: list[dict],
    feeds_used: list[tuple[str, str]],
    new_count: int,
    feed_errors: list[str],
    run_timestamp: str,
) -> str:
    feed_names = ", ".join(f"`{name}`" for name, _ in feeds_used)
    lines = [
        "# Latest Matching Automation Gigs",
        "",
        f"- **Last Updated (UTC):** `{run_timestamp}`",
        f"- **Feeds Polled:** {feed_names}",
        f"- **Keywords:** {', '.join(f'`{kw}`' for kw in KEYWORDS)}",
        f"- **New Matches This Run:** `{new_count}` | **Total Tracked (Deduplicated):** `{len(gigs)}`",
        f"- **Portfolio Link:** {PORTFOLIO_URL}",
        "- **Note:** Reddit discontinued unauthenticated public `.rss` access (returns HTTP `404`/`429`); pass `--include-reddit` to opt in.",
        "",
    ]

    if feed_errors:
        lines.append("## Feed Fetch Warnings")
        for err in feed_errors:
            lines.append(f"- {err}")
        lines.append("")

    if not gigs:
        lines.extend(
            [
                "No matching buyer gigs found yet. Re-run `python scripts/gig_watcher.py` later to poll for new posts.",
                "",
            ]
        )
        return "\n".join(lines)

    lines.append("## Matching Gigs & Tailored Replies (Ranked by Fit)")
    lines.append("")

    for idx, gig in enumerate(gigs, start=1):
        kw_str = ", ".join(f"`{kw}`" for kw in gig["matched_keywords"])
        reply_lines = "\n".join(gig["reply_lines"])
        lines.extend(
            [
                f"### {idx}. [{gig['title']}]({gig['url']})",
                f"- **Source:** `{gig['source']}` | **Posted:** `{gig.get('published') or 'unknown'}`",
                f"- **Direct URL:** {gig['url']}",
                f"- **Matched Keywords:** {kw_str}",
                "",
                "**Tailored 3-Line Reply:**",
                "```text",
                reply_lines,
                "```",
                "",
                "---",
                "",
            ]
        )

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Poll public RSS feeds for n8n/automation gigs.")
    parser.add_argument(
        "--include-reddit",
        action="store_true",
        help="Also poll Reddit RSS feeds (often returns HTTP 404/429 without OAuth).",
    )
    args = parser.parse_args()

    feeds = list(DEFAULT_FEEDS) + (list(REDDIT_FEEDS) if args.include_reddit else [])
    run_ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    state = load_state(STATE_PATH)
    seen_set = set(state["seen_ids"])
    stored_gigs: list[dict] = list(state["gigs"])

    new_gigs: list[dict] = []
    feed_errors: list[str] = []
    fetched_feeds = 0

    for source, url in feeds:
        try:
            xml_bytes = fetch_feed(url)
            entries = parse_feed_entries(xml_bytes, source)
            fetched_feeds += 1
        except (urllib.error.URLError, urllib.error.HTTPError, ET.ParseError, TimeoutError, OSError) as err:
            msg = f"{source} ({url}): {err}"
            print(f"[WARN] Failed to fetch {msg}", file=sys.stderr)
            feed_errors.append(msg)
            continue

        print(f"[OK] {source}: fetched {len(entries)} entries")

        for entry in entries:
            if entry["id"] in seen_set:
                continue
            if not is_buyer_relevant(entry):
                seen_set.add(entry["id"])
                continue
            matched = find_matching_keywords(entry["title"], entry["snippet"], source)
            if matched:
                seen_set.add(entry["id"])
                new_gigs.append(
                    {
                        "id": entry["id"],
                        "source": entry["source"],
                        "title": entry["title"],
                        "url": entry["url"],
                        "published": entry["published"],
                        "matched_keywords": matched,
                        "reply_lines": build_tailored_reply(entry, matched),
                        "discovered_at": run_ts,
                    }
                )
        time.sleep(0.3)

    all_gigs = sorted(new_gigs + stored_gigs, key=score_gig, reverse=True)[:MAX_STORED_GIGS]
    save_state(STATE_PATH, {"seen_ids": sorted(seen_set), "gigs": all_gigs})

    OUTPUT_MD_PATH.parent.mkdir(parents=True, exist_ok=True)
    md = render_markdown(all_gigs, feeds, len(new_gigs), feed_errors, run_ts)
    OUTPUT_MD_PATH.write_text(md, encoding="utf-8")

    print(
        f"[DONE] Feeds OK: {fetched_feeds}/{len(feeds)} | "
        f"New matches: {len(new_gigs)} | Total tracked: {len(all_gigs)} | "
        f"Output: {OUTPUT_MD_PATH}"
    )

    if fetched_feeds == 0:
        print("[ERROR] All feeds failed to fetch.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
