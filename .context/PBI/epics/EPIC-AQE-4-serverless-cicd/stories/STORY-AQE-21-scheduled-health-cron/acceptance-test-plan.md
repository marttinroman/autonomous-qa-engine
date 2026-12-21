# Acceptance Test Plan — STORY-AQE-21: Daily Scheduled Health Check Cron

- **Story:** `AQE-21` (`US 4.3` / `FR-015`) · **Epic:** `EPIC-AQE-4`
- **Triage Decision:** **Code Review only** (Risk Score: 3 — LOW; schedule trigger config)

## Refined Acceptance Criteria
1. Cron triggers daily at `02:00 UTC` (`0 2 * * *`).
2. `concurrency.cancel-in-progress: true` cancels redundant overlapping runs.

## Review Checklist
- [x] Cron syntax valid in `.github/workflows/ci.yml`.
- [x] Concurrency group scoped by workflow and ref.
