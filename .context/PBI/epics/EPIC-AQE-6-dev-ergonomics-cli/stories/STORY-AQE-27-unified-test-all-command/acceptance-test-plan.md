# Acceptance Test Plan — STORY-AQE-27: Unified `test:all` Local Command

- **Story:** `AQE-27` (`US 6.1` / `FR-021`) · **Epic:** `EPIC-AQE-6`
- **Triage Decision:** **Full Testing** (Risk Score: 4 — MEDIUM; developer workflow)

## Refined Acceptance Criteria
1. `bun run test:all` executes Playwright (Layer 1 + Layer 2) followed by Pytest (Layer 3).
2. Exits `0` only if all layers succeed; returns non-zero on any failure.

## Test Scenarios
| ID | Type | Scenario | Expected Result |
| :--- | :--- | :--- | :--- |
| `ATP-27-01` | Positive | Run `bun run test:all` on healthy repo | All 3 layers pass; exit code `0` in `< 30s` |
| `ATP-27-02` | Negative | Failing test in Layer 3 | Command returns non-zero exit code |
