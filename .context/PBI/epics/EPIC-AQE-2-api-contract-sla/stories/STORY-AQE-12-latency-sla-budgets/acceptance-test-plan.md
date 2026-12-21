# Acceptance Test Plan — STORY-AQE-12: Percentile Latency SLA Budgets

- **Story:** `AQE-12` (`US 2.2` / `FR-006`) · **Epic:** `EPIC-AQE-2`
- **Triage Decision:** **Full Testing** (Risk Score: 6 — MEDIUM; SLA regression guard)

## Refined Acceptance Criteria
1. `API_SLA_P95_MS` (default `500`) and `API_SLA_P99_MS` (default `1000`) are loaded from env config.
2. Latency probes execute warmup before recording timings.
3. Exceeding SLA threshold fails the test with measured vs. allowed milliseconds.

## Test Scenarios
| ID | Type | Scenario | Expected Result |
| :--- | :--- | :--- | :--- |
| `ATP-12-01` | Positive | Healthy API responds `< 500ms` p95 | SLA assertion passes |
| `ATP-12-02` | Negative | Simulated latency spike `> API_SLA_P95_MS` | Test fails reporting exact measured duration |
| `ATP-12-03` | Edge | Override `API_SLA_P95_MS` via `.env` | Test uses overridden threshold without code edits |
