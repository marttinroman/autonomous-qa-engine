# Acceptance Test Plan — STORY-AQE-18: Configurable Semantic Thresholds

- **Story:** `AQE-18` (`US 3.4` / `FR-012`) · **Epic:** `EPIC-AQE-3`
- **Triage Decision:** **Full Testing** (Risk Score: 4 — MEDIUM; quality gate configuration)

## Refined Acceptance Criteria
1. Defaults apply (`0.80` similarity, `0.85` faithfulness) when env vars are unset.
2. Custom valid floats in `(0.0, 1.0]` override default thresholds cleanly.
3. Out-of-range values (`0.0`, `-0.5`, `1.5`) raise `ValueError` immediately.

## Test Scenarios
| ID | Type | Scenario | Expected Result |
| :--- | :--- | :--- | :--- |
| `ATP-18-01` | Positive | Unset env vars | Evaluators default to `0.80` and `0.85` |
| `ATP-18-02` | Positive | Valid override (e.g. `0.90`) | Gate enforces stricter threshold |
| `ATP-18-03` | Negative | Invalid override (`0.0` or `1.2`) | Raises `ValueError` at initialization |
