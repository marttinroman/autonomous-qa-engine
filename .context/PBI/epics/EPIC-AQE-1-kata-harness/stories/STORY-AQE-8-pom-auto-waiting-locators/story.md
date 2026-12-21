# STORY-AQE-8: POM with Auto-Waiting Locators

| Field | Value |
| :--- | :--- |
| **Story Key** | `AQE-8` |
| **Epic** | [`EPIC-AQE-1`](../../epic.md) (`EPIC-AQE-001`) |
| **PRD Ref** | `US 1.2` |
| **SRS Ref** | `FR-002`, `NFR-PERF-003`, `NFR-REL-002`, `NFR-REL-003` |
| **Priority** | Critical |
| **Status** | Done (Phase 3 Baseline) |
| **Persona** | Alex Rivera (Senior SDET) |

## User Story

**As an** SDET (Alex),  
**I want** a standardized Page Object Model (POM) leveraging auto-waiting accessible locators (`getByRole`, `getByTestId`),  
**So that** browser tests execute reliably without arbitrary sleeps (`waitForTimeout`) or race conditions.

## Acceptance Criteria

- [x] All Page Objects extend `UiBase` and use Playwright smart locators (`getByRole`, `getByTestId`, `getByLabel`).
- [x] Zero static sleep calls (`page.waitForTimeout`, `sleep`) exist in UI test suites.
- [x] Actionability waits (attached, visible, stable, enabled) are handled automatically by Playwright.
- [x] Timeout failures throw clear errors identifying the failing locator and page state.

## Implementation & Traceability

- `tests/components/ui/LoginPage.ts`
- `tests/components/ui/DashboardPage.ts`
- `tests/components/ui/AIChatPage.ts`
