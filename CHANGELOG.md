# Changelog

All notable changes to this project are documented in this file.

## 2026-12-29

### Fixed
- `backend/src/common/config.py`: migrated from Pydantic v1 `BaseSettings`/`@validator` to Pydantic v2 `pydantic_settings.BaseSettings`, `SettingsConfigDict`, and `@field_validator` to match pinned `pydantic==2.5.0` and `pydantic-settings==2.1.0`.
- `backend/src/database/config.py`: wrapped `"SELECT 1"` in SQLAlchemy `text()` so `test_db_connection()` does not crash under SQLAlchemy 2.0.
- `backend/src/common/responses.py`: replaced class-definition-time `datetime.utcnow()` defaults with `Field(default_factory=_utc_now)` so response timestamps are generated per request.
- `backend/src/common/exceptions.py`: replaced hardcoded `"2024-01-01T00:00:00Z"` error timestamps with live UTC ISO 8601 timestamps.
- `backend/src/auth/security.py`: fixed naive-UTC vs local-time comparison in JWT expiration check by using timezone-aware UTC datetimes throughout.
- `backend/src/auth/email.py`: opened SMTP connections with a context manager so connections are closed on error.
- `backend/validate_setup.py`: fixed import paths to use `src.*` consistently with `main.py` and `src/api/v1/router.py`.
- `backend/tests/test_main.py`: patched `main.test_db_connection` and `main.test_redis_connection` (instead of `src.database.config.*`) so health endpoint tests mock the references actually called by `main.py`.

### Changed
- `backend/main.py`: migrated deprecated `@app.on_event("startup"|"shutdown")` hooks to FastAPI `lifespan`, and used timezone-aware UTC timestamps.
- `backend/src/common/middleware.py`: switched request duration measurement to `time.perf_counter()` and formatted `X-Process-Time` to 6 decimals; removed import-time `logging.basicConfig`.
- `backend/src/database/config.py`: reused `get_settings()` for `DATABASE_URL`, `REDIS_URL`, and `debug` (single source of truth) and replaced `print()` with `logging`.
- `backend/src/common/logging.py` and `backend/src/auth/service.py`: migrated `datetime.utcnow()` to `datetime.now(timezone.utc)`.
- `backend/src/auth/router.py`: moved inline `get_password_hash` import to module top level.
- `.env.example`: added `DEBUG`, `LOG_LEVEL`, `CORS_ORIGINS`, and `REFRESH_TOKEN_EXPIRE_DAYS` to match `Settings`.
- `README.md`: corrected repo name/clone URL (`seekkrrapp`), noted scaffolded apps, and flagged missing `LICENSE` file accurately.
- `backend/README.md`: updated authentication endpoints section from "Coming Soon" to "Implemented".
- `AGENTS.md`: documented `CHANGELOG.md`, `docs/decisions.md`, and `docs/prompts/` tracking files.
- `TODO.md`: marked codebase cleanup task complete and moved it to `Completed` with date `2026-12-29`.

### Removed
- `backend/src/common/middleware.py`: removed unused duplicate `CORSMiddleware` class (which also combined `Access-Control-Allow-Origin: *` with `Access-Control-Allow-Credentials: true`).
- `backend/src/common/dependencies.py`: removed dead `get_database_session` / `get_redis_client` wrappers that returned `Depends(...)` instead of acting as dependencies, plus unused imports.
- `backend/src/api/v1/router.py`: removed commented-out imports/mounts for unimplemented routers.
- Unused imports across `config.py`, `exceptions.py`, `logging.py`, `security.py`, `email.py`, `service.py`, `router.py`, `test_main.py`, and `test_auth.py`.

### Added
- `CHANGELOG.md`, `docs/decisions.md`, and `docs/prompts/2026-12-29_codebase-cleanup-tech-debt.md`.
