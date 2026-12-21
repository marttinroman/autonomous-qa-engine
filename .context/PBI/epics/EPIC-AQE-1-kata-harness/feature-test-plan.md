# Feature Test Plan — EPIC-AQE-1: Test Automation Core & KATA Architectural Harness

| Field | Value |
| :--- | :--- |
| **Epic Key** | `AQE-1` (`EPIC-AQE-001`) |
| **Role** | QA Lead / Test Strategy |
| **Sync Mode** | Local-First (Jira MCP pending) |
| **Related FRs** | `FR-001` – `FR-004` |
| **Related NFRs** | `NFR-PERF-003`, `NFR-REL-001`–`004`, `NFR-PORT-001`, `NFR-MAINT-001`–`004` |

## 1. Business Context & KPIs

- **Persona:** Alex Rivera (Senior SDET).
- **Business Value:** Eliminates brittle E2E suites and false-positive CI failures by enforcing KATA layering and auto-waiting accessible locators.
- **Target KPIs:** Flakiness rate `< 1%` across 100 CI runs; `100%` pass parity across Chromium, Firefox, and WebKit; `0` static `waitForTimeout` calls.

## 2. Technical Architecture & Integration Points

- `TestContext` (Layer 1) → `UiBase` (Layer 2) → `LoginPage`, `DashboardPage`, `AIChatPage` (Layer 3 ATCs) → `UiFixture` / `TestFixture` (Layer 4).
- Runs against local/staging web app via `config/variables.ts` and `playwright.config.ts`.

## 3. Risk Analysis

| Risk | Likelihood | Impact | Mitigation |
| :--- | :---: | :---: | :--- |
| Cross-browser rendering/timing differences (WebKit vs Chromium) | Medium | High | Parallel 3-browser matrix in CI with `fail-fast: false` and retry=1 traces |
| Test state leakage across parallel workers | Low | High | Isolated browser contexts per test via `UiFixture` |
| Fragile CSS/XPath selector drift | Low | Medium | Enforce `getByRole`, `getByTestId`, `getByLabel` in Page Objects |

## 4. Critical Analysis & Open Questions (Shift-Left Feedback)

1. **Mobile viewport coverage (`NFR-PORT-002`):** `playwright.config.ts` validates desktop Chromium/Firefox/WebKit; Pixel 7 / iPhone 14 emulation can be added in Phase 2 expansion.
2. **Static sleep enforcement:** Add an ESLint custom rule (`no-restricted-syntax`) if future contributors need automated blocking of `waitForTimeout`.

## 5. Test Strategy & Story Triage

| Story | Triage | Testing Focus | Automated Evidence |
| :--- | :--- | :--- | :--- |
| `AQE-7` (`FR-001`) | **Full Testing** | Layer isolation, lazy browser init, path aliases | `tests/components/`, `bun run lint` |
| `AQE-8` (`FR-002`) | **Full Testing** | Auto-waiting locators, zero static sleeps | `LoginPage.ts`, `DashboardPage.ts`, `AIChatPage.ts` |
| `AQE-9` (`FR-003`) | **Full Testing** | Parallel Chromium/Firefox/WebKit parity | `.github/workflows/ci.yml` matrix |
| `AQE-10` (`FR-004`) | **REQUIRE veto (Auth/State)** | Atomic ATCs, isolated sessions (`AQE-201`–`AQE-207`) | `tests/e2e/*.e2e.test.ts` |
