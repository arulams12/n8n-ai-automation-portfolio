import json
import sys
import urllib.error
import urllib.request

WEBHOOK_URL = "http://localhost:5678/webhook/generate-ugc-pack"

TEST_CASES = [
    {
        "name": "Case A — D2C Consumer Product Ad (Reels)",
        "payload": {
            "brand_name": "Solstice Brew",
            "product_name": "Cold-Brew Concentrate Pods",
            "target_audience": "Busy remote workers and morning coffee lovers aged 24-38",
            "key_benefit": "Barista-grade iced coffee in 15 seconds for under $0.80 per cup with zero machine cleanup",
            "platform": "reels",
            "tone": "conversational",
        },
        "expected_status": 200,
    },
    {
        "name": "Case B — B2B SaaS Productivity Tool Ad (Shorts)",
        "payload": {
            "brand_name": "PulseDeck",
            "product_name": "AI Meeting Action-Item Tracker",
            "target_audience": "Startup founders, ops leads, and agency project managers",
            "key_benefit": "Turns 45-minute client calls into assigned Slack & Notion tasks automatically within 60 seconds",
            "platform": "shorts",
            "tone": "founder_story",
        },
        "expected_status": 200,
    },
    {
        "name": "Case C — Malformed Payload (Validation Error)",
        "payload": {
            "brand_name": "TestBrand",
            "product_name": "",
            "target_audience": "   ",
            "key_benefit": "Saves time",
            "platform": "linkedin",
            "tone": "",
        },
        "expected_status": 400,
    },
]


def post_json(url, payload):
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=50) as resp:
            status = resp.status
            body = resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as err:
        status = err.code
        body = err.read().decode("utf-8", errors="replace")
    try:
        parsed = json.loads(body)
    except json.JSONDecodeError:
        parsed = {"raw_body": body}
    return status, parsed


def main():
    all_passed = True
    for case in TEST_CASES:
        print("=" * 72)
        print(f"TEST: {case['name']}")
        status, parsed = post_json(WEBHOOK_URL, case["payload"])
        ok = status == case["expected_status"]

        if ok and status == 200:
            pack = parsed.get("creative_pack", {})
            hooks = pack.get("hooks", [])
            scenes = pack.get("script_30s", [])
            ctas = pack.get("cta_variants", [])
            tags = pack.get("ad_copy", {}).get("hashtags", [])
            ok = (len(hooks) == 3) and (len(scenes) > 0) and (len(ctas) == 2) and (len(tags) <= 5)
            print(f"HTTP Status: {status} (expected {case['expected_status']}) -> {'PASS' if ok else 'FAIL'}")
            print(f"Summary: {parsed.get('brief_summary')}")
            print(f"Model: {parsed.get('model_version')} | Hooks: {len(hooks)} | Scenes: {len(scenes)} | CTAs: {len(ctas)} | Hashtags: {tags}")
            if hooks:
                print(f"Sample Hook #1 ({hooks[0].get('angle')}): \"{hooks[0].get('spoken_line')}\"")
            print(f"Primary Ad Copy: {pack.get('ad_copy', {}).get('primary_text')}")
        else:
            print(f"HTTP Status: {status} (expected {case['expected_status']}) -> {'PASS' if ok else 'FAIL'}")
            print(json.dumps(parsed, indent=2))

        if not ok:
            all_passed = False

    print("=" * 72)
    print(f"OVERALL: {'ALL 3 TESTS PASSED' if all_passed else 'ONE OR MORE TESTS FAILED'}")
    sys.exit(0 if all_passed else 1)


if __name__ == "__main__":
    main()
