# STORY-AQE-13: OpenAPI Type Synchronization

| Field | Value |
| :--- | :--- |
| **Story Key** | `AQE-13` |
| **Epic** | [`EPIC-AQE-2`](../../epic.md) (`EPIC-AQE-002`) |
| **PRD Ref** | `US 2.3` |
| **SRS Ref** | `FR-007`, `NFR-MAINT-001` |
| **Priority** | High |
| **Status** | Done (Phase 3 Baseline) |
| **Persona** | Marcus Vance (Full-Stack Developer) |

## User Story

**As a** Developer (Marcus),  
**I want** automated TypeScript type synchronization from OpenAPI specifications (`bun run api:sync`),  
**So that** API test payloads remain type-safe and aligned with backend contracts.

## Acceptance Criteria

- [x] `bun run api:sync` parses `tests/schemas/openapi.yaml` (or configured source) and generates typed facades.
- [x] Generated types are imported via `@schemas/*` path alias without manual editing.
- [x] Invalid OpenAPI specs fail cleanly before overwriting existing type files.

## Implementation & Traceability

- `cli/sync-openapi.ts`
- `tests/schemas/api.types.ts`
- `package.json` (`api:sync`)
