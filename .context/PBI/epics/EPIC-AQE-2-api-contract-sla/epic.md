# EPIC-AQE-2: Layer 2: API Contract Validation & Latency SLA Guard

| Field | Value |
| :--- | :--- |
| **Epic Key** | `AQE-2` |
| **PRD Reference** | `EPIC-AQE-002` |
| **Category** | API Quality & Backend SLA Assurance |
| **Priority** | Critical |
| **Status** | Done (Phase 3 Baseline) |
| **Business Segment** | SDETs (Alex), Engineering Managers (Sofia), Full-Stack Developers (Marcus) |
| **Functional Requirements** | `FR-005` – `FR-008` |
| **NFR Alignment** | `NFR-PERF-004`, `NFR-PERF-005`, `NFR-MAINT-001`, `NFR-MAINT-004` |

---

## Description

Delivers automated REST API integration testing validating strict OpenAPI 3.x / JSON Schema payload conformance alongside percentile response time budgets (`p95 < 500ms`, `p99 < 1000ms`), backed by automated TypeScript type synchronization.

## Business Value

- Intercepts breaking API contract drift (renamed/missing fields, type regressions) before frontend or mobile clients are impacted.
- Enforces performance latency SLAs automatically on every PR and nightly schedule.

## Stories

| Story Key | PRD Ref | Title | FR | Status |
| :--- | :--- | :--- | :--- | :--- |
| `AQE-11` | US 2.1 | [Strict JSON Schema Validation](stories/STORY-AQE-11-json-schema-validation/story.md) | `FR-005` | Done |
| `AQE-12` | US 2.2 | [Percentile Latency SLA Budgets](stories/STORY-AQE-12-latency-sla-budgets/story.md) | `FR-006` | Done |
| `AQE-13` | US 2.3 | [OpenAPI Type Synchronization](stories/STORY-AQE-13-openapi-type-sync/story.md) | `FR-007` | Done |
| `AQE-14` | US 2.4 | [Reusable ApiBase HTTP Helpers](stories/STORY-AQE-14-api-base-http-helpers/story.md) | `FR-008` | Done |

## Implemented Evidence (Phase 3)

- Core components: `tests/components/api/ApiBase.ts`, `AuthApi.ts`, `HealthApi.ts`, `tests/components/ApiFixture.ts`
- Schemas & sync: `tests/schemas/openapi.yaml`, `tests/schemas/api.types.ts`, `cli/sync-openapi.ts`
- Integration Specs (`AQE-101`–`AQE-106`): `tests/integration/health.test.ts`, `tests/integration/auth.test.ts`
