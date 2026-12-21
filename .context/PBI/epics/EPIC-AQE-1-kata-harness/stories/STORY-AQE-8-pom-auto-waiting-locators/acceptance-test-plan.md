# Acceptance Test Plan — STORY-AQE-8: POM with Auto-Waiting Locators

- **Story:** `AQE-8` (`US 1.2` / `FR-002`) · **Epic:** `EPIC-AQE-1`
- **Triage Decision:** **Full Testing** (Risk Score: 6 — MEDIUM; primary flakiness defense)

## Refined Acceptance Criteria
1. All Page Objects (`LoginPage`, `DashboardPage`, `AIChatPage`) extend `UiBase`.
2. Locators rely on accessible roles/labels/`data-testid` with zero `waitForTimeout` calls.
3. Non-actionable element throws timeout error containing locator metadata.

## Test Scenarios
| ID | Type | Scenario | Expected Result |
| :--- | :--- | :--- | :--- |
| `ATP-8-01` | Positive | Grep `tests/` for `waitForTimeout` | 0 occurrences found |
| `ATP-8-02` | Positive | Execute UI flows across slow DOM render | Playwright auto-waits until actionable |
| `ATP-8-03` | Negative | Target missing locator | Fails cleanly after configured timeout with selector info |

## QA Feedback
- Consider adding an ESLint `no-restricted-syntax` rule to block `waitForTimeout` automatically on PRs.
