# Acceptance Test Plan — STORY-AQE-19: Parallel 3-Layer GitHub Actions Workflow

- **Story:** `AQE-19` (`US 4.1` / `FR-013`) · **Epic:** `EPIC-AQE-4`
- **Triage Decision:** **Full Testing** (Risk Score: 6 — MEDIUM; CI/CD backbone)

## Refined Acceptance Criteria
1. Gate 0 runs lint, format check, and unit tests before fanning out to the 5 parallel jobs.
2. Layer 1 (3 browsers), Layer 2 (API), and Layer 3 (AI) run in parallel on `ubuntu-latest`.
3. Workflow completes within `< 5 minutes` with least-privilege permissions.

## Test Scenarios
| ID | Type | Scenario | Expected Result |
| :--- | :--- | :--- | :--- |
| `ATP-19-01` | Positive | Open PR against `main` (e.g. PR #1) | Gate 0 passes, then 5 parallel checks execute |
| `ATP-19-02` | Negative | Lint/format error introduced | Gate 0 fails; downstream layers skipped |
| `ATP-19-03` | Edge | Trigger `workflow_dispatch` manually | Full pipeline runs and updates `gh-pages` |
