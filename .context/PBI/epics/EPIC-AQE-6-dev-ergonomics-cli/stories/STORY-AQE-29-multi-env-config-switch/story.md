# STORY-AQE-29: Multi-Environment Config Switching

| Field | Value |
| :--- | :--- |
| **Story Key** | `AQE-29` |
| **Epic** | [`EPIC-AQE-6`](../../epic.md) (`EPIC-AQE-006`) |
| **PRD Ref** | `US 6.3` |
| **SRS Ref** | `FR-023` |
| **Priority** | Medium |
| **Status** | Done (Phase 3 Baseline) |
| **Persona** | Alex Rivera (Senior SDET) |

## User Story

**As an** SDET (Alex),  
**I want** environment-driven configuration via `.env` and `config/variables.ts`,  
**So that** test suites can switch cleanly between `local`, `staging`, and `production` targets without editing test code.

## Acceptance Criteria

- [x] `config/variables.ts` resolves URLs, timeouts, SLA budgets, and AI thresholds based on `TEST_ENV`.
- [x] `.env.example` documents all required and optional environment variables.
- [x] Test components consume config via `TestContext` instead of hardcoded URLs.

## Implementation & Traceability

- `config/variables.ts`
- `.env.example`
- `tests/components/TestContext.ts`
