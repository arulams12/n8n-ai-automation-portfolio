# Upwork Project Catalog Listings

Two complete, copy-paste-ready Upwork Project Catalog offerings grounded in the verified workflows in [n8n-ai-automation-portfolio](https://github.com/arulams12/n8n-ai-automation-portfolio).

---

## Listing 1 — B2B Invoice & Lead Auto-Processor (n8n + Gemini + Google Sheets/Gmail)

### Basic Setup
- **Title (You will get...):**
  `You will get an n8n AI invoice & lead processor with Google Sheets & Gmail`
- **Category:** Development & IT → AI & Machine Learning → AI Integration (or Scripts & Utilities / Automation)
- **Search Tags (max 5):**
  `n8n`, `AI Automation`, `Google Sheets`, `Gmail API`, `Webhook`
- **Project Summary:**
  Eliminate manual invoice entry and slow lead follow-ups. I will build, connect, and end-to-end test a self-hosted **n8n + Gemini 3.5 Flash-Lite** webhook pipeline that validates incoming B2B emails/documents, extracts strict JSON fields, logs every record to **Google Sheets**, and sends instant **Gmail OAuth2** alerts for high-urgency leads.

### Pricing & Tier Matrix

| Feature | Starter — Core Extractor | Standard — Live Sheets & Gmail | Advanced — Production Stack |
|---|---|---|---|
| **Suggested Price** | **$149** | **$299** | **$549** |
| **Delivery Time** | **3 days** | **5 days** | **7 days** |
| **Revisions** | 1 | 2 | 3 |
| **Webhook Ingestion (`POST`)** | Yes | Yes | Yes |
| **Strict Input Validation (HTTP 400)** | Yes | Yes | Yes |
| **Gemini 3.5 Flash-Lite JSON Extraction** | 1 document type (`invoice` OR `lead`) | Both (`invoice` AND `lead`) | Both + 1 custom schema |
| **Retries (3x / 1.5s) + Error Branch (HTTP 502)** | Yes | Yes | Yes |
| **Live Google Sheets OAuth2 Append** | Disabled mock nodes | `Invoices` + `Leads` tabs | Custom tabs + dedup check |
| **Conditional Gmail OAuth2 Alert** | — | High-urgency lead alerts | Alerts + daily summary digest |
| **Python Stdlib E2E Test Harness (3 cases)** | Yes | Yes | Yes (expanded edge cases) |
| **Docker Compose Setup + `.env.example`** | — | Included | Included + runbook |
| **Sanitized Credential-Free JSON Export** | Yes | Yes | Yes |

### Deliverables
- Importable, **100% credential-free n8n workflow JSON** (`workflow1_invoice_lead_processor.json` or `workflow1b_live_sheets_gmail.json` architecture)
- Configured **Google Sheets** schema template (`TradeOps_Demo_Tracker.xlsx` / header guide for `Invoices` and `Leads` tabs)
- **Zero-dependency Python test suite** validating valid invoice (`HTTP 200`), high-urgency lead (`HTTP 200`, row appended + alert sent), and malformed payload (`HTTP 400`)
- Clear setup README covering encrypted n8n Credentials, OAuth2 callback setup, and Docker Compose deployment (Standard & Advanced)

### Project Description (Copy-Paste)
```text
Stop copying invoice fields and inbound lead details into spreadsheets by hand.

I will deliver a production-grade n8n automation powered by Google Gemini 3.5 Flash-Lite that turns raw email or webhook text into clean, typed JSON — ready for your finance and sales teams.

What gets built:
• Strict Payload Validation: Rejects missing or malformed fields immediately with structured HTTP 400 JSON errors before spending any LLM tokens.
• Schema-Enforced AI Extraction:
  – Invoices: vendor_name, invoice_number, invoice_date, due_date, currency, total_amount, line_items_summary, confidence_score
  – Leads: contact_name, company, budget_signal, urgency_tier (High/Medium/Low), intent_summary, recommended_next_action
• Live Google Sheets & Gmail OAuth2 (Standard & Advanced): Appends every invoice to your Invoices tab, every lead to your Leads tab, and triggers an instant Gmail alert whenever a High-urgency lead arrives.
• Built-In Reliability: 3 automatic retries with 1.5s backoff on external API nodes, plus dedicated error-handling branches returning clean HTTP 502 JSON payloads instead of silent failures.
• Security & Verification: Zero hardcoded API keys or tokens anywhere in the exported workflow JSON. Every delivery is tested end-to-end with a Python standard-library test harness.

Reference implementation: https://github.com/arulams12/n8n-ai-automation-portfolio
```

### FAQs
1. **Can this run on my existing self-hosted n8n or n8n Cloud instance?**
   Yes. The workflow is delivered as a clean, credential-free JSON export compatible with modern n8n versions (self-hosted Docker or Cloud). I can also include a Docker Compose setup using a persistent named volume.
2. **Do I have to share my personal Google password or API keys in chat?**
   No. Credentials are entered directly into your own n8n encrypted Credentials store (or `.env` locally). You can use a dedicated sandbox Google account for initial testing.
3. **Why Gemini 3.5 Flash-Lite?**
   It supports strict native JSON schema enforcement (`responseMimeType: "application/json"` with `responseSchema`), delivers fast extraction latency, and keeps per-document inference costs very low.
4. **What happens if Gemini or Google Sheets has a temporary hiccup?**
   Every external node retries up to 3 times with a 1.5s wait. If it still fails, the error-handling branch catches it cleanly and returns a structured HTTP `502` JSON error instead of dropping the request silently.
5. **Can you swap Google Sheets/Gmail for Slack, HubSpot, or Notion?**
   Yes — the modular Switch/Routing architecture is built for swapping downstream nodes. Choose the **Advanced** tier or message me for a custom integration quote.

### Client Requirements
1. Confirmation of your n8n environment (n8n Cloud, existing self-hosted instance, or new Docker Compose setup)
2. Your target document types and any custom fields/column names you want extracted (if different from the standard `Invoices` and `Leads` headers)
3. A Google Cloud project with Google Sheets API & Gmail API enabled (for Standard/Advanced) — or confirmation that you want the mock-ready export with setup instructions
4. One or two anonymized sample invoices/leads (no real customer PII required)

---

## Listing 2 — Automated AI UGC Ad Creative Pipeline (n8n + Gemini 3.5 Flash-Lite)

### Basic Setup
- **Title (You will get...):**
  `You will get an n8n AI UGC ad script & creative brief generator pipeline`
- **Category:** Development & IT → AI & Machine Learning → AI Integration (or Marketing Automation)
- **Search Tags (max 5):**
  `n8n`, `UGC Ads`, `AI Automation`, `Google Gemini`, `Prompt Engineering`
- **Project Summary:**
  Turn any short product brief into a complete, ready-to-shoot **30-second UGC video ad pack** in seconds. I will build and test an **n8n + Gemini 3.5 Flash-Lite** webhook pipeline tailored to **TikTok, Instagram Reels, or YouTube Shorts** — outputting 3 opening hooks, a timed scene-by-scene script, 2 CTAs, a platform filming checklist, and ad copy with hashtags.

### Pricing & Tier Matrix

| Feature | Starter — Creative API | Standard — Agency Pipeline | Advanced — Multi-Platform Ops |
|---|---|---|---|
| **Suggested Price** | **$129** | **$249** | **$449** |
| **Delivery Time** | **2 days** | **4 days** | **6 days** |
| **Revisions** | 1 | 2 | 3 |
| **Webhook Brief Ingestion (`POST`)** | Yes | Yes | Yes |
| **Brief Validation (`tiktok \| reels \| shorts`)** | Yes (HTTP 400) | Yes (HTTP 400) | Yes (HTTP 400) |
| **Gemini 3.5 Flash-Lite Structured Pack** | 1 tone preset | Custom brand tone tuning | Multi-platform fan-out (all 3 in 1 call) |
| **Output Pack (3 Hooks, 30s Script, 2 CTAs, Checklist, Copy + <=5 Hashtags)** | Yes | Yes | Yes |
| **Quality Gate IF Node + Retry/Error Branch (HTTP 502)** | Yes | Yes | Yes |
| **Downstream Delivery Nodes** | Mock Notion & Drive nodes | Live Notion OR Google Drive | Live Notion + Drive + Slack alert |
| **Python Stdlib E2E Test Harness (3 cases)** | Yes | Yes | Yes |
| **Sanitized Credential-Free JSON Export** | Yes | Yes | Yes |

### Deliverables
- Importable, **100% credential-free n8n workflow JSON** (`workflow2_ai_ugc_ad_pipeline.json` architecture)
- Schema-validated creative output template covering `hooks` (3), `script_30s`, `cta_variants` (2), `production_checklist`, and `ad_copy` (`primary_text` + max 5 `hashtags`)
- **Zero-dependency Python test harness** verifying D2C Reels (`HTTP 200`), B2B SaaS Shorts (`HTTP 200`), and malformed payload rejection (`HTTP 400`)
- Setup documentation for credentials, webhook usage, and optional Notion/Google Drive wiring

### Project Description (Copy-Paste)
```text
Your performance creative team shouldn't spend hours staring at a blank doc for every new ad variation.

I will build an automated n8n + Gemini 3.5 Flash-Lite UGC creative pipeline that turns a 6-field product brief (brand, product, target audience, key benefit, platform, tone) into a complete, ready-to-shoot 30-second video ad pack via a single webhook call.

Every generated creative pack includes:
• 3 Scroll-Stopping Opening Hooks (0–3s): angle, spoken line, and on-screen text overlay
• Timed 30-Second Script: scene-by-scene visual direction, spoken voiceover, and B-roll/caption notes
• 2 Distinct CTA Ending Variants for rapid A/B testing
• Platform-Specific Production Checklist tailored to TikTok, Instagram Reels, or YouTube Shorts
• Ready-to-Post Ad Copy: primary text plus up to 5 relevant hashtags

Production Engineering Included:
• Strict brief validation (HTTP 400 on missing fields or unsupported platforms)
• Automated quality gate verifying exactly 3 hooks, non-empty script scenes, and 2 CTAs
• 3 automatic retries with 1.5s backoff + HTTP 502 error branch
• Disabled mock Notion & Google Drive delivery nodes (or live OAuth wiring in Standard/Advanced)
• End-to-end Python stdlib test suite and credential-free JSON export

Reference implementation: https://github.com/arulams12/n8n-ai-automation-portfolio
```

### FAQs
1. **Can we customize the tone, hook angles, or brand compliance rules?**
   Yes. Standard and Advanced tiers include custom prompt/schema tuning so outputs match your brand voice, forbidden claims, and preferred creative frameworks (e.g., founder story, problem-agitate-solve, comparison).
2. **Does it work without Notion or Google Drive connected?**
   Yes. Out of the box, the Notion and Google Drive nodes are wired as disabled mock placeholders so the workflow returns the full JSON creative pack immediately with zero external OAuth required.
3. **What stops the AI from returning broken or incomplete scripts?**
   The workflow uses Gemini native JSON schema enforcement plus a dedicated JavaScript validation parser and an n8n `IF` Quality Check node verifying 3 hooks, non-empty timed scenes, 2 CTAs, and ad copy before delivering the result.
4. **Can I call this from Airtable, Make, a form, or my internal app?**
   Yes. Because it starts with a standard `POST` webhook returning clean JSON, any form tool, CRM, Airtable automation, or custom backend can trigger it directly.
5. **Are my API keys embedded in the workflow file?**
   Never. Your Gemini API key is stored only in n8n's encrypted Credentials store (`httpHeaderAuth` via `x-goog-api-key`), keeping exported workflow JSON clean and safe to version-control.

### Client Requirements
1. Target platform focus (`tiktok`, `reels`, `shorts`, or all three)
2. 1–2 example brand/product briefs (and any brand-voice guidelines or banned phrases)
3. Confirmation of whether you want JSON-only webhook delivery (mock placeholders) or live Notion / Google Drive archiving
4. Your n8n environment details (Cloud or self-hosted Docker)
