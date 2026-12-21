# Acceptance Test Plan — STORY-AQE-23: Allure & Playwright Pages Deployment

- **Story:** `AQE-23` (`US 5.1` / `FR-017`) · **Epic:** `EPIC-AQE-5`
- **Triage Decision:** **Full Testing** (Risk Score: 5 — MEDIUM; stakeholder reporting)

## Refined Acceptance Criteria
1. Gate 4 consolidates `allure-results-*` across all 3 layers even if a layer fails (`if: always()`).
2. Deploys static Allure SPA to `gh-pages` only on `main` or `workflow_dispatch`.
3. Keeps last 30 historical reports without embedding secrets.

## Test Scenarios
| ID | Type | Scenario | Expected Result |
| :--- | :--- | :--- | :--- |
| `ATP-23-01` | Positive | Run completes on `main` | Updated report deployed to GitHub Pages |
| `ATP-23-02` | Edge | Run completes on PR | Comments PR with link; does NOT overwrite `gh-pages` |
| `ATP-23-03` | Negative | One layer fails | Gate 4 still runs and publishes failure report |
