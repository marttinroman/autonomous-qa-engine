# Acceptance Test Plan — STORY-AQE-10: Atomic ATCs & Isolated Fixtures

- **Story:** `AQE-10` (`US 1.4` / `FR-004`) · **Epic:** `EPIC-AQE-1`
- **Triage Decision:** **REQUIRE veto** (Authentication & session isolation)

## Refined Acceptance Criteria
1. Each ATC executes one complete mini-flow without calling another ATC directly.
2. Specs cover login/logout (`AQE-201`, `AQE-202`), dashboard (`AQE-203`–`AQE-205`), and AI chat (`AQE-206`, `AQE-207`).
3. Running any single test in isolation or reversed order yields identical pass results.

## Test Scenarios
| ID | Type | Scenario | Expected Result |
| :--- | :--- | :--- | :--- |
| `ATP-10-01` | Positive | Valid login flow (`AQE-201`) | Redirects to dashboard with authenticated state |
| `ATP-10-02` | Negative | Invalid credentials (`AQE-202`) | Error feedback shown, session remains unauthenticated |
| `ATP-10-03` | Positive | Dashboard inspection (`AQE-203`–`AQE-205`) | Metrics and status panels render accurately |
| `ATP-10-04` | Positive | AI evaluation chat flow (`AQE-206`, `AQE-207`) | Grounded answer and evaluation score displayed |
| `ATP-10-05` | Edge | Execute single test via `--grep` | Passes independently with zero setup dependency |
