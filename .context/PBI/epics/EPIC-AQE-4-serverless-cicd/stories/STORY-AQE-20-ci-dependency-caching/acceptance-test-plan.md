# Acceptance Test Plan — STORY-AQE-20: CI Dependency & Browser Caching

- **Story:** `AQE-20` (`US 4.2` / `FR-014`) · **Epic:** `EPIC-AQE-4`
- **Triage Decision:** **Code Review only** (Risk Score: 3 — LOW; infra optimization)

## Refined Acceptance Criteria
1. Bun cache keyed by `bun.lock` and `package.json`.
2. Playwright browser cache keyed per browser engine and `bun.lock`.
3. Python pip caching enabled via `actions/setup-python@v5`.

## Review Checklist
- [x] `actions/cache@v4` keys include OS and lockfile hashes.
- [x] `restore-keys` fallback prevents cold rebuild failures.
