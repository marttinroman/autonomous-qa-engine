# Acceptance Test Plan — STORY-AQE-7: KATA Layered Architecture

- **Story:** `AQE-7` (`US 1.1` / `FR-001`) · **Epic:** `EPIC-AQE-1`
- **Triage Decision:** **Full Testing** (Risk Score: 6 — MEDIUM; architectural foundation)

## Refined Acceptance Criteria
1. Test specs import fixtures from `TestFixture` / `UiFixture` / `ApiFixture` and never instantiate raw `page` or `request`.
2. API-only tests run lazily without launching a browser instance.
3. Path aliases (`@ui/`, `@api/`, `@schemas/`, `@utils/`) compile under TypeScript strict mode.

## Test Scenarios
| ID | Type | Scenario | Expected Result |
| :--- | :--- | :--- | :--- |
| `ATP-7-01` | Positive | Run API suite (`bun run test:api`) | Completes with zero browser processes spawned |
| `ATP-7-02` | Positive | Run `bun run lint` & TS check | Zero relative parent imports or strict type errors |
| `ATP-7-03` | Negative | Invalid import path alias | TypeScript / ESLint fails fast before execution |

## QA Feedback
- Keep `TestContext` strictly free of Playwright UI imports so Layer 2 stays lightweight.
