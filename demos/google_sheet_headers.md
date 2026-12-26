# TradeOps_Demo_Tracker — Sandbox Google Sheet Schema

Create a new Google Sheet named **`TradeOps_Demo_Tracker`** on your sandbox Gmail account with **two tabs** named exactly `Invoices` and `Leads`.

Copy and paste the header row below into **row 1 (`A1`)** of each tab (you can paste the tab-separated line directly into cell `A1` in Google Sheets and it will split across columns automatically).

---

## Tab 1: `Invoices`

**Headers (A1:J1):**
```text
processed_at	vendor_name	invoice_number	invoice_date	due_date	currency	total_amount	line_items_summary	confidence_score	sender_email
```

| Column | Header |
|---|---|
| A | `processed_at` |
| B | `vendor_name` |
| C | `invoice_number` |
| D | `invoice_date` |
| E | `due_date` |
| F | `currency` |
| G | `total_amount` |
| H | `line_items_summary` |
| I | `confidence_score` |
| J | `sender_email` |

---

## Tab 2: `Leads`

**Headers (A1:H1):**
```text
processed_at	urgency_tier	contact_name	company	budget_signal	intent_summary	recommended_next_action	sender_email
```

| Column | Header |
|---|---|
| A | `processed_at` |
| B | `urgency_tier` |
| C | `contact_name` |
| D | `company` |
| E | `budget_signal` |
| F | `intent_summary` |
| G | `recommended_next_action` |
| H | `sender_email` |

---

## Where to Find the Spreadsheet ID

In your browser URL bar:
```text
https://docs.google.com/spreadsheets/d/<SPREADSHEET_ID>/edit#gid=0
```
Copy only the `<SPREADSHEET_ID>` segment between `/d/` and `/edit`.
