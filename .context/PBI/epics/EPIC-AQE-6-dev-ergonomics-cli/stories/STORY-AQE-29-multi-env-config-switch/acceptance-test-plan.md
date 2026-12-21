# Acceptance Test Plan — STORY-AQE-29: Multi-Environment Config Switching

- **Story:** `AQE-29` (`US 6.3` / `FR-023`) · **Epic:** `EPIC-AQE-6`
- **Triage Decision:** **Full Testing** (Risk Score: 5 — MEDIUM; environment routing)

## Refined Acceptance Criteria
1. `config/variables.ts` resolves URLs, SLAs, and thresholds dynamically from `TEST_ENV`.
2. `.env.example` documents every supported environment variable cleanly.

## Test Scenarios
| ID | Type | Scenario | Expected Result |
| :--- | :--- | :--- | :--- |
| `ATP-29-01` | Positive | `TEST_ENV=local` | Points to `localhost:3000` mock server |
| `ATP-29-02` | Edge | Switch `TEST_ENV=staging` with staging URLs | Routes tests to staging without code edits |
| `ATP-29-03` | Negative | Missing required staging URL | Fails fast with descriptive config error |
