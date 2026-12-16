- **Watch the Alembic branch-switching gotcha:** If you apply a new migration on a feature branch and later switch back
  to `main`, remember to run an Alembic `downgrade -1` before switching branches so your local PostgreSQL schema stays
  aligned with `main`'s SQLAlchemy models.

---

### BYOK Design Checklist Before You Cut the First Branch

Because you chose **Bring Your Own Key**, keep these four architectural details in mind while researching and designing
your first slice:

- **Symmetric encryption at rest:** Unlike user passwords (which are one-way hashed with `bcrypt`), external LLM API
  keys must be **encrypted** rather than hashed because FastAPI needs to decrypt the user's key in memory when sending
  requests to the LLM provider. Look up symmetric authenticated encryption in Python (such as
  `cryptography.fernet.Fernet`) backed by a dedicated encryption secret in `server/.env`.
- **Write-only API contract:** Avoid returning the raw or decrypted API key in `GET` responses. Return only
  `ai_enabled`, `is_configured`, the selected `provider`, and optionally a masked hint (such as the last four
  characters) so the frontend can show connection status without exposing secrets in network traffic.
- **Validate the key on save:** When a user submits or updates their key in `AITab`, consider making a lightweight test
  call (such as listing models or running a minimal token check) before saving it to PostgreSQL so typos or revoked keys
  fail immediately with clear UI feedback.
- **Key storage by `user_id`:** Link the AI settings table to `users.id` rather than `telegram_user_id`. Because
  `telegram_accounts` already maps Telegram users to `users.id`, both your Next.js app and your Telegram bot will
  automatically share the same encrypted key and toggle.

Which provider (or multi-provider setup) do you plan to support first in `AITab`—Gemini, OpenAI, or an OpenAI-compatible
interface?

**Yes—short-lived feature branches (GitHub Flow) are worth it**, even on a solo project, especially for a cross-stack
feature like BYOK AI that touches database migrations, backend encryption, Next.js settings UI, and Telegram bot
endpoints.

### Why Feature Branches Pay Off Here

- **Keeps `main` runnable:** If you hit a snag mid-week with encryption setup, LLM structured outputs, or UI state,
  `main` stays in a clean, working state that you can still run or demo without half-wired database tables.
- **Safer iteration with AI coding tools:** When using Antigravity across multiple directories (`server/`, `client/`,
  `bot/`), isolating changes on a branch lets you run a focused diff against `main` as a self-review before merging,
  making it much easier to catch unintended edits or leaked secrets.
- **Realistic portfolio history:** Small, focused branches paired with self-reviewed pull requests mirror standard team
  workflows and make your commit history easy for interviewers to follow.
- **Keep branches small and vertical:** Rather than keeping one mega-branch open for weeks, split the work into two
  short-lived branches that each ship a complete, testable slice:

1. `feat/byok-ai-settings` — Alembic migration, encrypted key persistence, `/users/me/ai` endpoints, and the Next.js
   `AITab` UI.
2. `feat/ai-quick-add` — Backend AI task-parsing service, `/tasks/quick` and `/bot/task/quick` endpoints, and the
   Telegram Quick Add handler.

- **Watch the Alembic branch-switching gotcha:** If you apply a new migration on a feature branch and later switch back
  to `main`, remember to run an Alembic `downgrade -1` before switching branches so your local PostgreSQL schema stays
  aligned with `main`'s SQLAlchemy models.

---

### BYOK Design Checklist Before You Cut the First Branch

Because you chose **Bring Your Own Key**, keep these four architectural details in mind while researching and designing
your first slice:

- **Symmetric encryption at rest:** Unlike user passwords (which are one-way hashed with `bcrypt`), external LLM API
  keys must be **encrypted** rather than hashed because FastAPI needs to decrypt the user's key in memory when sending
  requests to the LLM provider. Look up symmetric authenticated encryption in Python (such as
  `cryptography.fernet.Fernet`) backed by a dedicated encryption secret in `server/.env`.
- **Write-only API contract:** Avoid returning the raw or decrypted API key in `GET` responses. Return only
  `ai_enabled`, `is_configured`, the selected `provider`, and optionally a masked hint (such as the last four
  characters) so the frontend can show connection status without exposing secrets in network traffic.
- **Validate the key on save:** When a user submits or updates their key in `AITab`, consider making a lightweight test
  call (such as listing models or running a minimal token check) before saving it to PostgreSQL so typos or revoked keys
  fail immediately with clear UI feedback.
- **Key storage by `user_id`:** Link the AI settings table to `users.id` rather than `telegram_user_id`. Because
  `telegram_accounts` already maps Telegram users to `users.id`, both your Next.js app and your Telegram bot will
  automatically share the same encrypted key and toggle.

Which provider (or multi-provider setup) do you plan to support first in `AITab`—Gemini, OpenAI, or an OpenAI-compatible
interface?
