# Acceptance Test Plan — STORY-AQE-24: Failure Screenshots, Traces & HAR Artifacts

- **Story:** `AQE-24` (`US 5.2` / `FR-018`) · **Epic:** `EPIC-AQE-5`
- **Triage Decision:** **Full Testing** (Risk Score: 5 — MEDIUM; root-cause diagnostics)

## Refined Acceptance Criteria
1. Screenshots, videos, and Playwright traces captured on failure/retry only.
2. Artifacts uploaded per browser job in CI with bounded retention.
3. Passing runs keep artifact storage minimal (`< 500MB`).

## Test Scenarios
| ID | Type | Scenario | Expected Result |
| :--- | :--- | :--- | :--- |
| `ATP-24-01` | Positive | UI test passes on first try | No unnecessary trace/video bloat stored |
| `ATP-24-02` | Negative | UI test fails | Screenshot/trace/video attached for triage |
