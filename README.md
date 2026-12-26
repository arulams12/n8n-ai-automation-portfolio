# AI Automation Portfolio — Local n8n + Gemini Pipelines

Production-style B2B automation workflows built with **n8n (Docker Compose)**, **Google Gemini (`gemini-3.5-flash-lite`) structured JSON outputs**, and **zero-dependency Python test harnesses**.

Every workflow enforces strict input validation, deterministic JSON schemas, automatic retries with backoff, dedicated error-handling branches, and credential-free Git exports.

---

## Repository Structure

```text
.
├── docker-compose.yml                          # Local n8n runtime (named volume, Asia/Kolkata TZ)
├── .env.example                                # Placeholder environment variable names only
├── .gitignore                                  # Ignores .env, .agents/mcp_config.json, .venv/, *.mp4
├── GEMINI.md                                   # Workspace standards & conventions
├── workflows/
│   ├── workflow1_invoice_lead_processor.json   # Sanitized importable export (no credentials)
│   └── workflow2_ai_ugc_ad_pipeline.json       # Sanitized importable export (no credentials)
└── scripts/
    ├── test_workflow1.py                       # Stdlib Python end-to-end test suite (3 cases)
    └── test_workflow2.py                       # Stdlib Python end-to-end test suite (3 cases)
```

---

## Workflow 1 — B2B Invoice & Lead Auto-Processor

**File:** `workflows/workflow1_invoice_lead_processor.json`  
**Endpoint:** `POST http://localhost:5678/webhook/ingest-document`

### Problem Solved
Manual triage of inbound vendor invoices and sales inquiries slows down accounts payable and delays lead response times. This workflow ingests raw email text, validates the request contract, extracts typed JSON using Gemini, and routes each record to the appropriate downstream queue.

### Architecture Flow
```text
Webhook (POST /ingest-document)
  └─> Validate & Normalize (Code)
        └─> Is Valid Payload? (IF)
              ├─ false ─> Respond 400 Validation Error
              └─ true  ─> AI Extract (Gemini gemini-3.5-flash-lite, 3 retries / 1.5s backoff)
                            ├─ error ─> Format AI Error ─> Respond 502 Processing Error
                            └─ ok    ─> Parse & Validate AI Output (Code)
                                          └─> Parse Succeeded? (IF)
                                                ├─ false ─> Format AI Error ─> Respond 502 Processing Error
                                                └─ true  ─> Route by Source Type (Switch)
                                                              ├─ invoice ─> Format Invoice Summary ─> [Google Sheets mock] ─> [Slack mock] ─> Respond 200
                                                              └─ lead    ─> Format Lead Summary    ─> [Google Sheets mock] ─> [Slack mock] ─> Respond 200
```

### Input Payload
```json
{
  "source_type": "invoice",
  "sender_email": "billing@vendor.example.com",
  "subject": "Invoice #INV-2026-0418",
  "raw_text": "Vendor: Acme CloudOps Inc. ... Total Amount Due: USD 3,500.00 ..."
}
```
Supported `source_type` values: `"invoice"` | `"lead"`.

### Output Example (`invoice`, HTTP 200)
```json
{
  "status": "processed",
  "source_type": "invoice",
  "route": "finance_ap_queue",
  "summary": "Invoice INV-2026-0418 from Acme CloudOps Inc. for USD 3500 (due 2027-01-09)",
  "extracted": {
    "vendor_name": "Acme CloudOps Inc.",
    "invoice_number": "INV-2026-0418",
    "invoice_date": "2026-12-10",
    "due_date": "2027-01-09",
    "currency": "USD",
    "total_amount": 3500,
    "line_items_summary": "Managed Kubernetes Cluster, Observability Add-on, Support SLA",
    "confidence_score": 1
  },
  "integrations": {
    "google_sheets": "mocked_disabled",
    "slack": "mocked_disabled"
  },
  "model_version": "gemini-3.5-flash-lite"
}
```
For `"lead"`, Gemini extracts `contact_name`, `company`, `budget_signal`, `urgency_tier` (`High`/`Medium`/`Low`), `intent_summary`, and `recommended_next_action`, routing `High` urgency leads to `sales_priority_queue`.

---

## Workflow 1B — Live Google Sheets & Gmail Demo (OAuth2)

**File:** `workflows/workflow1b_live_sheets_gmail.json`  
**Endpoint:** `POST http://localhost:5678/webhook/ingest-document-live`  
**Test Harness:** `scripts/test_workflow1_live.py`  
**Sheet Schema & Template:** `demos/google_sheet_headers.md` and `demos/TradeOps_Demo_Tracker.xlsx`

An upgrade of Workflow 1 wired to real **Google Sheets OAuth2** and **Gmail OAuth2** credentials for live end-to-end demos while keeping the original mock-ready Workflow 1 intact:

- **Invoice branch:** Extracts structured fields via Gemini (`gemini-3.5-flash-lite`), appends a row to the **`Invoices`** tab (`A1:J1`), and returns HTTP `200` with `"google_sheets": "appended"`.
- **Lead branch:** Extracts structured fields via Gemini, appends a row to the **`Leads`** tab (`A1:H1`), and if `urgency_tier === "High"`, sends a concise alert email via **Gmail OAuth2** to the configured sandbox recipient — returning HTTP `200` with `"google_sheets": "appended"` and `"gmail_alert": "sent"` (or `"skipped"` for non-high urgency).
- **Reliability:** Retains strict HTTP `400` input validation, 3 retries / 1.5s backoff on Gemini, Sheets, and Gmail nodes, and `continueErrorOutput` routed to a structured HTTP `502` error handler.
- **Setup:** Upload `demos/TradeOps_Demo_Tracker.xlsx` to Google Drive, save as Google Sheets, set `DEMO_SPREADSHEET_ID` and `DEMO_ALERT_EMAIL` in `.env` (and inside the imported n8n nodes), connect your Google Sheets & Gmail OAuth2 credentials, and run `python scripts/test_workflow1_live.py`.

---

## Workflow 2 — Automated AI UGC Ad Creative Pipeline

**File:** `workflows/workflow2_ai_ugc_ad_pipeline.json`  
**Endpoint:** `POST http://localhost:5678/webhook/generate-ugc-pack`

### Problem Solved
Performance marketing teams spend hours turning product briefs into platform-native short-form ad scripts. This workflow converts a structured campaign brief into a ready-to-shoot 30-second UGC ad pack tailored for TikTok, Instagram Reels, or YouTube Shorts.

### Architecture Flow
```text
Webhook (POST /generate-ugc-pack)
  └─> Validate & Normalize (Code)
        └─> Is Valid Payload? (IF)
              ├─ false ─> Respond 400 Validation Error
              └─ true  ─> AI Creative Director (Gemini gemini-3.5-flash-lite, 3 retries / 1.5s backoff)
                            ├─ error ─> Format AI Error ─> Respond 502 Processing Error
                            └─ ok    ─> Parse & Validate AI Output (Code)
                                          └─> Quality Check (3 Hooks & Script)? (IF)
                                                ├─ false ─> Format AI Error ─> Respond 502 Processing Error
                                                └─ true  ─> Format Creative Brief
                                                              └─> [Notion mock] ─> [Google Drive mock] ─> Respond 200
```

### Input Payload
```json
{
  "brand_name": "Solstice Brew",
  "product_name": "Cold-Brew Concentrate Pods",
  "target_audience": "Busy remote workers and morning coffee lovers aged 24-38",
  "key_benefit": "Barista-grade iced coffee in 15 seconds for under $0.80 per cup",
  "platform": "reels",
  "tone": "conversational"
}
```
Supported `platform` values: `"tiktok"` | `"reels"` | `"shorts"`.

### Output Contents (HTTP 200)
- `hooks`: 3 distinct scroll-stopping 3-second hooks (`angle`, `spoken_line`, `on_screen_text`)
- `script_30s`: timed scenes (`timestamp`, `visual_direction`, `spoken_voiceover`, `b_roll_or_caption`)
- `cta_variants`: 2 distinct call-to-action endings
- `production_checklist`: filming and editing notes tailored to the selected platform
- `ad_copy`: `primary_text` and up to 5 `hashtags`

---

## Security & Reliability Design

- **No hardcoded secrets:** Workflow JSON exports contain zero API keys, tokens, or credential IDs. Secrets live only in `.env` (gitignored) or n8n's encrypted Credentials store.
- **Strict input validation:** Missing fields or unsupported enum values return deterministic HTTP `400` JSON errors immediately before calling any LLM API.
- **Retries & fault tolerance:** All Gemini HTTP Request nodes use `retryOnFail: true` (3 attempts, 1.5s backoff) and `continueErrorOutput` routed to a structured HTTP `502` error handler.
- **Schema & quality gates:** Responses are parsed with `try/catch` and validated for required keys and item counts before downstream delivery.
- **Out-of-the-box demos:** External SaaS nodes (Google Sheets, Slack, Notion, Google Drive) are pre-wired as **disabled mock placeholders** so the workflows run cleanly without third-party OAuth setup.

---

## Local Setup & Testing

### 1. Start n8n with Docker Compose
```bash
cp .env.example .env
# Add your GEMINI_API_KEY to .env
docker compose up -d
```
Open `http://localhost:5678` and complete the initial local owner account setup.

### 2. Add Your Gemini Credential in n8n
1. Go to **Credentials → Add Credential → Header Auth** (`httpHeaderAuth`).
2. Set:
   - **Name:** `Gemini API Key`
   - **Header Name:** `x-goog-api-key`
   - **Value:** your `GEMINI_API_KEY` from `.env`

### 3. Import & Activate Workflows
1. Import `workflows/workflow1_invoice_lead_processor.json` and `workflows/workflow2_ai_ugc_ad_pipeline.json` in n8n.
2. Select the `Gemini API Key` credential on the Gemini HTTP Request node in each workflow.
3. Toggle both workflows to **Active**.

### 4. Run End-to-End Tests (Python 3.12+, stdlib only)
```bash
python scripts/test_workflow1.py
python scripts/test_workflow2.py
```
Each harness runs 3 tests (2 valid production-style payloads expecting `HTTP 200` and 1 malformed payload expecting `HTTP 400`).
