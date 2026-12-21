# STORY-AQE-10: Atomic ATCs & Isolated Fixtures

| Field | Value |
| :--- | :--- |
| **Story Key** | `AQE-10` |
| **Epic** | [`EPIC-AQE-1`](../../epic.md) (`EPIC-AQE-001`) |
| **PRD Ref** | `US 1.4` |
| **SRS Ref** | `FR-004`, `NFR-REL-001`, `NFR-MAINT-002` |
| **Priority** | Critical |
| **Status** | Done (Phase 3 Baseline) |
| **Persona** | Alex Rivera (Senior SDET) |

## User Story

**As an** SDET (Alex),  
**I want** atomic Acceptance Test Cases (ATCs) with isolated state fixtures,  
**So that** any test case can run independently in any order without leaking state.

## Acceptance Criteria

- [x] Each ATC executes a complete mini-flow and does not invoke other ATCs directly.
- [x] Fixed assertions live inside ATC components; scenario-level assertions live in spec files.
- [x] Each test receives isolated fixtures and leaves zero persistent cross-test state.
- [x] E2E specs cover auth (`AQE-201`, `AQE-202`), dashboard (`AQE-203`–`AQE-205`), and AI chat (`AQE-206`, `AQE-207`).

## Implementation & Traceability

- `tests/e2e/auth.e2e.test.ts` (`AQE-201`, `AQE-202`)
- `tests/e2e/dashboard.e2e.test.ts` (`AQE-203`–`AQE-205`)
- `tests/e2e/aiChat.e2e.test.ts` (`AQE-206`, `AQE-207`)
