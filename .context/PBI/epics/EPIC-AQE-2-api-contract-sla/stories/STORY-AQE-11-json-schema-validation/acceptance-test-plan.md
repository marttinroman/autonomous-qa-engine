# Acceptance Test Plan — STORY-AQE-11: Strict JSON Schema Validation

- **Story:** `AQE-11` (`US 2.1` / `FR-005`) · **Epic:** `EPIC-AQE-2`
- **Triage Decision:** **REQUIRE veto** (API data integrity / contract boundary)

## Refined Acceptance Criteria
1. Every critical endpoint response (`AQE-101`–`AQE-106`) is validated with Ajv against OpenAPI schemas.
2. Missing required fields or wrong types fail immediately with field-level diff output.
3. Validation overhead remains `< 5ms` per response.

## Test Scenarios
| ID | Type | Scenario | Expected Result |
| :--- | :--- | :--- | :--- |
| `ATP-11-01` | Positive | Valid `/health` and `/auth` payloads | Schema validation passes in `< 5ms` |
| `ATP-11-02` | Negative | Renamed required field (e.g. `user_id` → `userId`) | Ajv fails with missing required property error |
| `ATP-11-03` | Negative | Wrong primitive type (string instead of number) | Ajv fails with type mismatch error |
