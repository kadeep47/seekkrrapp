# TODO

## Basic information

This file tracks what this project still needs: features to build and
implementation work to do. Every entry, in either section, must say:

- **Why** — why this is needed at all.
- **When** — when it is needed (the trigger, milestone or date that makes it due).
- **Timeline** — the expected timeline to do it once it is due.

Add new entries under the right section, keep the checkboxes honest, and move
finished entries to the bottom with the date they were done. Record the work in
the commits and in `CHANGELOG.md` where this repo has one.

## Features

Feature work: new capabilities this project should gain. One entry per feature.

<!--
### <Feature name>

- [ ] <What to build, in one or two lines.>
  - **Why:** <why this feature is needed>
  - **When:** <when it is needed — trigger, milestone or date>
  - **Timeline:** <expected timeline once due>
-->

_No feature entries yet._

## Implementation

Implementation work: building, fixing, cleaning up and improving what exists.
One entry per piece of work, each with why, when and timeline as above.

_No open implementation entries._

## Completed

- [x] **Codebase cleanup, tech-debt removal and optimisation** (done: 2026-12-29) —
  cleaned up backend code, scripts, tests, config, and docs end to end:
  - Fixed Pydantic v2 config (`pydantic_settings.BaseSettings`, `@field_validator`, `SettingsConfigDict`) in `backend/src/common/config.py`.
  - Fixed SQLAlchemy 2.0 `text("SELECT 1")` crash and reused `get_settings()` (with `logging` instead of `print`) in `backend/src/database/config.py`.
  - Fixed stale class-definition-time `timestamp` defaults in `backend/src/common/responses.py` and hardcoded `"2024-01-01T00:00:00Z"` timestamps in `backend/src/common/exceptions.py`.
  - Fixed naive-UTC vs local-time JWT expiration bug in `backend/src/auth/security.py` and migrated deprecated `datetime.utcnow()` calls across `main.py`, `logging.py`, `service.py`, `security.py`, `responses.py`, and `exceptions.py`.
  - Removed unused insecure duplicate `CORSMiddleware` and import-time `logging.basicConfig` in `backend/src/common/middleware.py`; switched request timing to `time.perf_counter()`.
  - Removed dead `get_database_session` / `get_redis_client` wrappers and unused imports across `common/dependencies.py`, `common/logging.py`, `common/exceptions.py`, `auth/email.py`, `auth/service.py`, `auth/router.py`, `tests/test_main.py`, `tests/test_auth.py`, and commented-out router lines in `api/v1/router.py`.
  - Wrapped SMTP connection in a `with` context manager in `backend/src/auth/email.py`, migrated FastAPI startup/shutdown events to `lifespan` in `backend/main.py`, and moved inline `get_password_hash` import to top-level in `backend/src/auth/router.py`.
  - Fixed `backend/validate_setup.py` to import `src.*` consistently, and fixed `backend/tests/test_main.py` mocks to patch `main.test_db_connection` / `main.test_redis_connection` (the actual module bindings).
  - Aligned `.env.example`, `README.md`, `backend/README.md`, and `AGENTS.md` with actual repository state; added `CHANGELOG.md`, `docs/decisions.md`, and `docs/prompts/2026-12-29_codebase-cleanup-tech-debt.md`.
  - Verified with `python3 -m py_compile` on all backend Python files, static import/diff audit, and clean git status. Note: `pytest`, `fastapi`, `node_modules`, and `flutter` are not installed in this environment (system Python is 3.15.2 vs 3.11+ pinned deps), so runtime test suite / frontend build / mobile build were NOT executed here.
  - **Why:** every idea here has gone through multiple iterations and changes
    without a dedicated cleanup pass, so debt and misalignment accumulate.
  - **When:** before the next feature iteration on this repo, or whenever an
    agent next picks this repo up — whichever comes first.
  - **Timeline:** one focused pass; small repos in a single sitting, larger
    ones split into reviewed commits on the same branch.
