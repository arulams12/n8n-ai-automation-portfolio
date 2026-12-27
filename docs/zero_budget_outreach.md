# Zero-Budget Outreach Pack

Ready-to-post organic content and cold DM templates linking directly to [n8n-ai-automation-portfolio](https://github.com/arulams12/n8n-ai-automation-portfolio). Zero personal emails, keys, or local paths included.

---

## 1. LinkedIn Posts (2 Ready-to-Post Drafts)

### LinkedIn Post A — Showcasing `final.mp4` (B2B Invoice & Lead Auto-Processor)

> **Attach:** `final.mp4` (+ optional cropped Gmail alert screenshot with inbox addresses hidden)

```text
Most "AI automation demos" look great on a slide — until a malformed payload hits the webhook or an API times out and everything silently breaks.

So I built and stress-tested a self-hosted n8n + Gemini 3.5 Flash-Lite pipeline that processes B2B vendor invoices and inbound sales leads end-to-end:

1️⃣ Strict payload validation (HTTP 400 JSON errors before touching the LLM)
2️⃣ Schema-enforced Gemini extraction (invoice line items, amounts, dates, confidence score — or lead budget signal, urgency tier, and next action)
3️⃣ Live Google Sheets OAuth2 logging into separate Invoices & Leads tabs
4️⃣ Conditional Gmail OAuth2 alert triggered only when a High-urgency lead arrives
5️⃣ 3 automatic retries (1.5s backoff) + HTTP 502 error-handling branches

Every commit is tested with a zero-dependency Python harness (Invoice → 200 appended, High-urgency Lead → 200 appended + Gmail alert sent, Malformed → 400 rejected), and all workflow JSON exports are 100% credential-free.

Watch the live run in the video below 👇
Open-source repo, schemas & test suites:
https://github.com/arulams12/n8n-ai-automation-portfolio

Building an internal ops pipeline or drowning in manual invoice/lead triage? DM me — happy to share the blueprint or help wire it into your stack.

#n8n #AIAutomation #WorkflowAutomation #GoogleWorkspace #B2BAutomation
```

---

### LinkedIn Post B — Showcasing `f.mp4` (Automated AI UGC Ad Creative Pipeline)

> **Attach:** `f.mp4`

```text
Turning a single product brief into a shoot-ready 30-second UGC ad pack used to take hours of back-and-forth docs.

I built an n8n + Gemini 3.5 Flash-Lite webhook pipeline that takes 6 fields — brand, product, audience, key benefit, platform (TikTok / Reels / Shorts), and tone — and returns a structured, ready-to-film creative pack in one call:

• 3 scroll-stopping opening hooks (0–3s: angle, spoken line, on-screen text)
• Timed 30-second scene-by-scene script (visuals, voiceover, B-roll/captions)
• 2 distinct CTA variants for A/B testing
• Platform-specific filming & editing checklist
• Ad copy primary text + up to 5 hashtags

What makes it production-ready (not just a prompt wrapper):
→ Strict JSON schema + automated quality gate verifying 3 hooks & non-empty scenes
→ HTTP 400 rejection on bad inputs (e.g., unsupported platforms)
→ 3x retries with backoff + HTTP 502 error branch
→ Disabled Notion & Google Drive delivery nodes ready for client OAuth
→ Automated Python end-to-end test suite

Full demo in the video below — code & sanitized workflow JSON here:
https://github.com/arulams12/n8n-ai-automation-portfolio

If you run a D2C brand or performance creative agency and want to cut brief-to-script turnaround down to seconds, drop a comment or DM me.

#UGCAds #n8n #AIAutomation #PerformanceMarketing #D2C
```

---

## 2. Community Posts (Reddit & n8n Community Forum)

### Reddit Post 1 — `r/n8n` (Showcase / Open-Source Build)

**Title:**
`Built 2 production-style n8n + Gemini 3.5 Flash-Lite webhook pipelines (Invoice/Lead w/ live Sheets & Gmail + UGC Ad Generator) with Python test suites`

**Body:**
```text
Hey r/n8n — wanted to share two sanitized, importable workflows I built locally with Docker Compose (named volume, no NTFS bind mount issues) and tested with stdlib-only Python harnesses:

1. **B2B Invoice & Lead Auto-Processor (v1 mock + v1B live OAuth2)**
   - Webhook `POST /ingest-document-live` → strict JS validation (HTTP 400) → Gemini 3.5 Flash-Lite (`responseSchema` JSON) → Switch by `invoice` / `lead` → appends to Google Sheets (`Invoices` / `Leads` tabs) → sends Gmail alert only if `urgency_tier === "High"`.
2. **Automated AI UGC Ad Creative Pipeline**
   - Webhook `POST /generate-ugc-pack` → validates `tiktok | reels | shorts` brief → Gemini structured output (3 hooks, timed 30s script, 2 CTAs, platform checklist, ad copy + max 5 hashtags) → IF quality gate verifying hook count & scenes → mock Notion/Drive nodes.

Both use `retryOnFail` (3 tries, 1.5s backoff), `continueErrorOutput` routed to HTTP 502 JSON error handlers, and zero hardcoded secrets (all exports scanned clean before push).

Also a quick tip if you hit 404 on `gemini-2.5-flash` with newer keys: switching to `gemini-3.5-flash-lite` fixed it immediately.

Repo + sanitized exports + test scripts:
https://github.com/arulams12/n8n-ai-automation-portfolio

Happy to answer questions on the JSON schema validation or OAuth setup!
```

---

### Reddit Post 2 — `r/freelance_forhire` (Short Value-First Offer)

**Title:**
`[FOR HIRE] n8n & AI Automation Developer — Reliable Webhook, Gemini, Google Sheets & Gmail Workflows (with Automated Tests)`

**Body:**
```text
I build production-ready **n8n + AI (Gemini/LLM) + Python** automation pipelines for B2B teams and agencies — with real input validation, retries, error handling, and credential-free JSON exports.

Recent builds (live tested with Python harnesses):
- **Invoice & Lead Auto-Processor:** Raw emails → structured JSON → live Google Sheets logging + instant Gmail alerts for high-urgency leads (HTTP 400 validation + 502 fallback).
- **AI UGC Ad Creative Pipeline:** 6-field product brief → 3 hooks, timed 30s script, 2 CTAs, platform filming checklist, and ad copy tailored to TikTok/Reels/Shorts.

Portfolio & sanitized code: https://github.com/arulams12/n8n-ai-automation-portfolio

DM me what manual process you want automated and your current tools (Sheets, Gmail, Slack, Notion, HubSpot, etc.) — I'll reply with a quick architecture breakdown.
```

---

### n8n Community Forum Post — "Built with n8n"

**Title:**
`Two Dockerized n8n + Gemini 3.5 Flash-Lite Webhook Pipelines (Invoice/Lead Triage & UGC Ad Brief Generator) with Validation, Retries & Python E2E Tests`

**Body:**
```text
Sharing two open-source, credential-free workflow templates built on self-hosted n8n (Docker Compose with a named `n8n_data` volume) that focus on reliability and testability:

**1. B2B Invoice & Lead Auto-Processor (`workflow1_invoice_lead_processor.json` & `workflow1b_live_sheets_gmail.json`)**
- Validates incoming payloads in a Code node before hitting the LLM (returns HTTP 400 JSON on invalid requests).
- Uses HTTP Request with encrypted `httpHeaderAuth` (`x-goog-api-key`) calling `gemini-3.5-flash-lite` with native `responseSchema`.
- Routes invoices and leads to separate Google Sheets tabs (`Invoices`, `Leads`) via OAuth2 and triggers Gmail alerts only for `High` urgency leads.
- Includes disabled mock nodes in v1 so anyone can test immediately without OAuth.

**2. Automated AI UGC Ad Creative Pipeline (`workflow2_ai_ugc_ad_pipeline.json`)**
- Converts a 6-field brief (`brand_name`, `product_name`, `target_audience`, `key_benefit`, `platform`, `tone`) into 3 opening hooks, a timed 30s script, 2 CTA variants, a platform checklist, and ad copy with max 5 hashtags.
- Adds a post-parse IF quality gate verifying exact hook count and non-empty scenes before downstream Notion/Drive placeholders.

Both workflows enforce `retryOnFail` (3 attempts, 1.5s wait) + `continueErrorOutput` routed to structured HTTP 502 error responders, and ship with stdlib-only Python test scripts (`scripts/test_workflow1_live.py`, `scripts/test_workflow2.py`).

GitHub repo & setup guide: https://github.com/arulams12/n8n-ai-automation-portfolio

Feedback on the error-handling pattern or schema design is very welcome!
```

---

## 3. Cold DM Templates for Small B2B & D2C Agencies (3 Lines Each)

### Template 1 — For B2B Ops / Lead-Gen Agencies
```text
Hey [Name] — quick note: I noticed [Agency] handles inbound B2B leads and vendor ops across multiple client accounts.
I just built an n8n + Gemini workflow that auto-parses incoming leads/invoices, logs clean rows to Google Sheets, and fires instant Gmail alerts only for high-urgency leads (with built-in validation & retries).
Happy to send the 60-second demo video + repo if useful: https://github.com/arulams12/n8n-ai-automation-portfolio
```

### Template 2 — For D2C / Performance Creative Agencies
```text
Hey [Name] — saw [Agency] scales short-form TikTok/Reels creatives for D2C brands.
I built an n8n + Gemini pipeline that turns a 6-field product brief into 3 hooks, a timed 30s UGC script, 2 CTAs, and a platform filming checklist in one webhook call.
Here's the open-source blueprint if you want to cut brief-to-script turnaround: https://github.com/arulams12/n8n-ai-automation-portfolio
```

### Template 3 — For Automation / No-Code Agencies (Subcontracting Partner)
```text
Hey [Name] — if [Agency] ever needs extra hands shipping clean n8n/API builds without fragile Zap chains, I specialize in Dockerized n8n + LLM workflows with strict JSON schemas and automated Python tests.
I just published two reference builds (live Sheets/Gmail lead+invoice processor & AI UGC ad pipeline) — all credential-free with HTTP 400/502 error handling.
Repo here in case a client project pops up: https://github.com/arulams12/n8n-ai-automation-portfolio
```
