# Workspace Rules — automation-hq

These rules apply to all automation code, scripts, and workflows inside `D:\automation-hq`.

## Stack & Runtime
- **Python**: Require Python **3.12+**. Use virtual environments (`.venv/`) for project dependencies.
- **n8n**: Manage local n8n exclusively via `docker-compose.yml` (`docker.n8n.io/n8nio/n8n:latest`) using the named Docker volume `n8n_data` (avoid Windows NTFS bind mounts for `/home/node/.n8n`).
- **Gemini Default Model**: Use **`gemini-3.5-flash-lite`** as the verified default model for n8n HTTP Request nodes (`https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent`), authenticated via the encrypted n8n `httpHeaderAuth` credential **`Gemini API Key`** (`x-goog-api-key` header) — avoid deprecated models such as `gemini-2.5-flash`.
- **Timezone**: `Asia/Kolkata` (`TZ` and `GENERIC_TIMEZONE`).

## Workspace Layout
- `workflows/` — Exported n8n workflow JSON definitions.
- `scripts/` — Python helper scripts, data processors, and automation utilities.
- `demos/` — Demo artifacts, sample payloads, and recordings (`*.mp4` ignored by Git).

## Output & Data Contracts
- Enforce **strict structured JSON outputs** across all LLM prompts, scripts, and workflow nodes. Validate schemas before downstream steps consume data.
- Keep payloads deterministic, well-typed, and explicitly documented.

## Security & Secrets
- Store secrets **only** in `.env` (for local Python scripts) or **n8n Credentials** (for workflows).
- Never hardcode API keys, tokens, passwords, or secrets in code, workflow JSON exports, or documentation.
- Keep `.env.example` updated with placeholder variable names only.

## Reliability & Error Handling
- Every n8n workflow must include **explicit retry settings** on external API/HTTP/LLM nodes and dedicated **error-handling branches** (e.g., Error Trigger or Continue On Error routed to logging/alerting).
- Python scripts calling external services must handle timeouts, HTTP errors, and malformed responses cleanly with retries/backoff where appropriate.
