# STORY-AQE-7: KATA Layered Architecture

| Field | Value |
| :--- | :--- |
| **Story Key** | `AQE-7` |
| **Epic** | [`EPIC-AQE-1`](../../epic.md) (`EPIC-AQE-001`) |
| **PRD Ref** | `US 1.1` |
| **SRS Ref** | `FR-001`, `NFR-MAINT-001`, `NFR-MAINT-002`, `NFR-MAINT-004` |
| **Priority** | Critical |
| **Status** | Done (Phase 3 Baseline) |
| **Persona** | Alex Rivera (Senior SDET) |

## User Story

**As an** SDET (Alex),  
**I want** a structured KATA layered architecture separating configuration, base helpers, domain components, and unified fixtures,  
**So that** test code remains clean, DRY, strongly typed, and scalable across UI and API layers.

## Acceptance Criteria

- [x] `TestContext` (Layer 1) encapsulates environment configuration, faker utilities, and shared test context.
- [x] `UiBase` and `ApiBase` (Layer 2) encapsulate low-level Playwright and HTTP helpers.
- [x] Domain components (`*Page.ts`, `*Api.ts`, Layer 3) house atomic ATCs.
- [x] `TestFixture` (Layer 4) provides dependency injection with lazy browser initialization for API-only tests.
- [x] TypeScript path aliases (`@ui/`, `@api/`, `@schemas/`, `@utils/`) are enforced with zero parent relative imports.

## Implementation & Traceability

- `tests/components/TestContext.ts`
- `tests/components/ui/UiBase.ts`
- `tests/components/api/ApiBase.ts`
- `tests/components/TestFixture.ts`
- `tsconfig.json`
