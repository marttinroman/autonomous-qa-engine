# Acceptance Test Plan — STORY-AQE-14: Reusable ApiBase HTTP Helpers

- **Story:** `AQE-14` (`US 2.4` / `FR-008`) · **Epic:** `EPIC-AQE-2`
- **Triage Decision:** **REQUIRE veto** (Authentication headers & HTTP error handling)

## Refined Acceptance Criteria
1. `ApiBase` attaches configured base URL and bearer token headers automatically.
2. Responses include status, headers, parsed JSON body, and elapsed duration in ms.
3. Unexpected non-JSON payloads or 5xx errors fail fast with readable diagnostics.

## Test Scenarios
| ID | Type | Scenario | Expected Result |
| :--- | :--- | :--- | :--- |
| `ATP-14-01` | Positive | Authenticated request via `AuthApi` | Bearer header sent, 200 JSON parsed with latency |
| `ATP-14-02` | Negative | Missing/invalid token on protected route | Returns 401 handled cleanly without silent swallow |
| `ATP-14-03` | Edge | Non-JSON response body returned | Surfaces clear error instead of raw JSON parse crash |
