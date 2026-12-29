# Decisions

Append-only decision log, newest first.

## 2026-12-29 — Codebase cleanup and tech-debt pass

- **Status:** added / changed / removed
- **Context:** PR #1 (`chore/2026-12-28_main/codebase-cleanup-tech-debt`) staged a cleanup pass before the next feature iteration. Inspection uncovered Pydantic v1/v2 mismatches, SQLAlchemy 2.0 incompatibility in `test_db_connection()`, stale/hardcoded timestamps, a timezone bug in JWT expiry checks, an unused insecure duplicate `CORSMiddleware`, dead dependency wrappers, broken mock targets in `test_main.py`, and doc/env drift.
- **Options considered:**
  1. Only remove unused imports and update docs.
  2. Full rewrite/upgrade of pinned dependencies and adding missing frontend/mobile test harnesses.
  3. Targeted cleanup: fix verified bugs and dead code, align docs/env/tracking, leave unrelated large assets and CI config untouched for owner review.
- **Decision:** Option 3.
- **Why:** Fixes real runtime/test bugs and removes genuine debt without introducing risky dependency churn or out-of-scope changes.
- **Left untouched (flagged for owner review):**
  - `MVP[1].fig` (~20 MB Figma file already committed on `main`): exceeds the 5 MB git rule in `agents-workflow`, kept untouched pending owner decision on Git LFS / external storage.
  - `.github/workflows/ci.yml`: already present on `main`; not modified or removed without explicit owner direction.
  - Missing `LICENSE` file (referenced in `package.json` as MIT and previously linked in `README.md`): owner should commit the chosen license text.
  - `content/package.json` has no `test` script (root `npm test` calls it): left as-is rather than adding placeholder tests.
  - `scripts/check-all.sh`, `scripts/check-tracking.sh`, and `scripts/push.sh`: not yet copied into this repo from `agents-workflow/templates/scripts/`.
- **What would make us revisit:** Next feature iteration, setting up Python 3.11+ venv with `pytest`, or owner deciding how to handle `MVP[1].fig` and CI workflows.
