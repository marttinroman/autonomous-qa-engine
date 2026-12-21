# EPIC-AQE-1: Test Automation Core & KATA Architectural Harness

| Field | Value |
| :--- | :--- |
| **Epic Key** | `AQE-1` |
| **PRD Reference** | `EPIC-AQE-001` |
| **Category** | Foundation & Layer 1 UI Automation |
| **Priority** | Critical |
| **Status** | Done (Phase 3 Baseline) |
| **Business Segment** | SDETs & QA Automation Engineers (Alex Rivera) |
| **Functional Requirements** | `FR-001` – `FR-004` |
| **NFR Alignment** | `NFR-PERF-003`, `NFR-REL-001`–`004`, `NFR-PORT-001`, `NFR-MAINT-001`–`004` |

---

## Description

Establishes the core TypeScript testing architecture using the layered **KATA pattern** (`TestContext` → `UiBase`/`ApiBase` → Domain ATCs → `TestFixture`) and Playwright for fast, deterministic, zero-flakiness web automation across Chromium, Firefox, and WebKit.

## Business Value

- Eliminates test flakiness (< 1% false-positive rate target) by prohibiting arbitrary static sleeps and enforcing auto-waiting accessible locators.
- Cuts UI test suite setup and maintenance effort by separating config, helpers, atomic test flows, and dependency injection.

## Stories

| Story Key | PRD Ref | Title | FR | Status |
| :--- | :--- | :--- | :--- | :--- |
| `AQE-7` | US 1.1 | [KATA Layered Architecture](stories/STORY-AQE-7-kata-layered-architecture/story.md) | `FR-001` | Done |
| `AQE-8` | US 1.2 | [POM with Auto-Waiting Locators](stories/STORY-AQE-8-pom-auto-waiting-locators/story.md) | `FR-002` | Done |
| `AQE-9` | US 1.3 | [Cross-Browser Parallel Execution](stories/STORY-AQE-9-cross-browser-parallel-exec/story.md) | `FR-003` | Done |
| `AQE-10` | US 1.4 | [Atomic ATCs & Isolated Fixtures](stories/STORY-AQE-10-atomic-atcs-isolated-fixtures/story.md) | `FR-004` | Done |

## Implemented Evidence (Phase 3)

- Core layers: `tests/components/TestContext.ts`, `tests/components/ui/UiBase.ts`, `tests/components/TestFixture.ts`, `tests/components/UiFixture.ts`
- Page Objects: `LoginPage.ts`, `DashboardPage.ts`, `AIChatPage.ts`
- E2E Specs (`AQE-201`–`AQE-207`): `tests/e2e/auth.e2e.test.ts`, `tests/e2e/dashboard.e2e.test.ts`, `tests/e2e/aiChat.e2e.test.ts`
