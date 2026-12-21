# STORY-AQE-14: Reusable ApiBase HTTP Helpers

| Field | Value |
| :--- | :--- |
| **Story Key** | `AQE-14` |
| **Epic** | [`EPIC-AQE-2`](../../epic.md) (`EPIC-AQE-002`) |
| **PRD Ref** | `US 2.4` |
| **SRS Ref** | `FR-008`, `NFR-MAINT-002` |
| **Priority** | High |
| **Status** | Done (Phase 3 Baseline) |
| **Persona** | Alex Rivera (Senior SDET) |

## User Story

**As an** SDET (Alex),  
**I want** built-in HTTP request, header, status code, and auth token helpers inside `ApiBase`,  
**So that** authoring API integration tests requires minimal repetitive boilerplate.

## Acceptance Criteria

- [x] `ApiBase` wraps Playwright `APIRequestContext` with typed GET/POST/PUT/DELETE helpers.
- [x] Base URL and authorization bearer headers are attached automatically from environment context.
- [x] Responses return status, headers, parsed body, and measured latency in milliseconds.
- [x] Domain clients (`AuthApi`, `HealthApi`) extend `ApiBase`.

## Implementation & Traceability

- `tests/components/api/ApiBase.ts`
- `tests/components/api/AuthApi.ts`
- `tests/components/api/HealthApi.ts`
- `tests/components/ApiFixture.ts`
