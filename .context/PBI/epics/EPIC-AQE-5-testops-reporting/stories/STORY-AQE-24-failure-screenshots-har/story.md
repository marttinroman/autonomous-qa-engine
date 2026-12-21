# STORY-AQE-24: Failure Screenshots, Traces & HAR Artifacts

| Field | Value |
| :--- | :--- |
| **Story Key** | `AQE-24` |
| **Epic** | [`EPIC-AQE-5`](../../epic.md) (`EPIC-AQE-005`) |
| **PRD Ref** | `US 5.2` |
| **SRS Ref** | `FR-018`, `NFR-OBS-003`, `NFR-SCALE-003` |
| **Priority** | High |
| **Status** | Done (Phase 3 Baseline) |
| **Persona** | Alex Rivera (Senior SDET) |

## User Story

**As an** SDET (Alex),  
**I want** failed test steps to capture screenshots, Playwright traces, and diagnostic artifacts,  
**So that** root causes can be diagnosed in seconds without reproducing locally.

## Acceptance Criteria

- [x] Playwright captures screenshots, videos, and traces on failure/retry only to conserve storage.
- [x] CI uploads trace/video artifacts when a job fails.
- [x] `allure-playwright` attaches failure media cleanly to the Allure report.

## Implementation & Traceability

- `playwright.config.ts`
- `.github/workflows/ci.yml`
