# STORY-AQE-11: Strict JSON Schema Validation

| Field | Value |
| :--- | :--- |
| **Story Key** | `AQE-11` |
| **Epic** | [`EPIC-AQE-2`](../../epic.md) (`EPIC-AQE-002`) |
| **PRD Ref** | `US 2.1` |
| **SRS Ref** | `FR-005`, `NFR-PERF-004` |
| **Priority** | Critical |
| **Status** | Done (Phase 3 Baseline) |
| **Persona** | Alex Rivera (Senior SDET) |

## User Story

**As an** SDET (Alex),  
**I want** automated JSON Schema validation for all critical API endpoints,  
**So that** breaking schema changes, missing fields, and payload drift are caught before frontend integration.

## Acceptance Criteria

- [x] API responses are validated against compiled OpenAPI/JSON schemas using Ajv.
- [x] Missing required properties, type mismatches, and invalid formats fail the test immediately with structured errors.
- [x] Schema validation overhead stays below 5ms per payload.
- [x] Automated API contract tests cover health and auth endpoints (`AQE-101`–`AQE-106`).

## Implementation & Traceability

- `tests/schemas/openapi.yaml`
- `tests/integration/health.test.ts` (`AQE-101`, `AQE-102`)
- `tests/integration/auth.test.ts` (`AQE-103`–`AQE-106`)
