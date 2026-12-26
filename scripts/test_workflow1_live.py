import json
import sys
import urllib.error
import urllib.request

WEBHOOK_URL = "http://localhost:5678/webhook/ingest-document-live"

TEST_CASES = [
    {
        "name": "Case A — B2B Vendor Invoice (Live Sheets Append)",
        "payload": {
            "source_type": "invoice",
            "sender_email": "billing@acmecloudops.example.com",
            "subject": "Invoice #INV-2026-0418 from Acme CloudOps Inc.",
            "raw_text": (
                "INVOICE\n"
                "Vendor: Acme CloudOps Inc.\n"
                "Invoice Number: INV-2026-0418\n"
                "Invoice Date: 2026-12-10\n"
                "Due Date: 2027-01-09\n"
                "Line Items:\n"
                "- Managed Kubernetes Cluster (Dec 2026): USD 2,400.00\n"
                "- Observability & Log Retention Add-on: USD 650.00\n"
                "- Dedicated Support SLA: USD 450.00\n"
                "Total Amount Due: USD 3,500.00\n"
                "Payment Terms: Net 30\n"
            ),
        },
        "expected_status": 200,
    },
    {
        "name": "Case B — High-Urgency Inbound Lead (Live Sheets Append + Gmail Alert)",
        "payload": {
            "source_type": "lead",
            "sender_email": "priya.nair@veridianlogistics.example.com",
            "subject": "Urgent: Looking to automate invoice processing across 4 branches",
            "raw_text": (
                "Hi team,\n"
                "I'm Priya Nair, VP of Operations at Veridian Logistics. We process around "
                "1,800 vendor invoices a month manually across 4 regional offices and need an "
                "automated AI ingestion pipeline live before Q1 close (next 3 weeks).\n"
                "We have an approved budget of $18,000-$25,000 for implementation plus ongoing "
                "support. Can we schedule a scoping call tomorrow or Thursday?\n"
                "Best,\n"
                "Priya"
            ),
        },
        "expected_status": 200,
    },
    {
        "name": "Case C — Malformed Payload (Validation Error)",
        "payload": {
            "source_type": "receipt",
            "sender_email": "not-an-email",
            "subject": "",
            "raw_text": "   ",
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
        with urllib.request.urlopen(req, timeout=60) as resp:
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
            integ = parsed.get("integrations", {})
            if parsed.get("source_type") == "invoice":
                ok = integ.get("google_sheets") == "appended"
            elif parsed.get("source_type") == "lead":
                ok = integ.get("google_sheets") == "appended" and integ.get("gmail_alert") in ("sent", "skipped")
        print(f"HTTP Status: {status} (expected {case['expected_status']}) -> {'PASS' if ok else 'FAIL'}")
        print(json.dumps(parsed, indent=2))
        if not ok:
            all_passed = False

    print("=" * 72)
    print(f"OVERALL: {'ALL 3 TESTS PASSED' if all_passed else 'ONE OR MORE TESTS FAILED'}")
    sys.exit(0 if all_passed else 1)


if __name__ == "__main__":
    main()
