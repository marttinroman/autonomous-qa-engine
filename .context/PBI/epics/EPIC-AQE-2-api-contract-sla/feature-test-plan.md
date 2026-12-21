# Feature Test Plan — EPIC-AQE-2: Layer 2: API Contract Validation & Latency SLA Guard

| Field | Value |
| :--- | :--- |
| **Epic Key** | `AQE-2` (`EPIC-AQE-002`) |
| **Role** | QA Lead / Test Strategy |
| **Sync Mode** | Local-First (Jira MCP pending) |
| **Related FRs** | `FR-005` – `FR-008` |
| **Related NFRs** | `NFR-PERF-004`, `NFR-PERF-005`, `NFR-MAINT-001`, `NFR-MAINT-004` |

## 1. Business Context & KPIs

- **Personas:** Alex Rivera (SDET), Sofia Chen (VP Eng), Marcus Vance (Full-Stack Dev).
- **Business Value:** Prevents breaking API contract drift and backend latency regressions from reaching frontend/mobile clients.
- **Target KPIs:** Schema validation overhead `< 5ms`; `p95 < 500ms` and `p99 < 1000ms` latency budgets enforced automatically.

## 2. Technical Architecture & Integration Points

- `ApiBase` → `HealthApi`, `AuthApi` → `ApiFixture` (lazy, no browser launched).
- `tests/schemas/openapi.yaml` → `cli/sync-openapi.ts` (`bun run api:sync`) → `tests/schemas/api.types.ts`.
- Ajv runtime schema validation against API JSON responses.

## 3. Risk Analysis

| Risk | Likelihood | Impact | Mitigation |
| :--- | :---: | :---: | :--- |
| Silent field renames / missing required fields | Medium | Critical | Strict Ajv schema validation on every endpoint (`AQE-101`–`AQE-106`) |
| Cold-start spikes causing false latency failures | Medium | Medium | Warmup requests before measuring percentile SLAs |
| Drift between `openapi.yaml` and TypeScript types | Low | High | Automated `bun run api:sync` validation before overwrite |

## 4. Critical Analysis & Open Questions (Shift-Left Feedback)

1. **Staging latency variance:** Confirm whether `API_SLA_P95_MS=500` should have a separate relaxed budget for remote staging endpoints vs. local mock server.
2. **Unauthorized error payload contract:** Ensure 401/403 responses share a consistent error schema across all protected routes.

## 5. Test Strategy & Story Triage

| Story | Triage | Testing Focus | Automated Evidence |
| :--- | :--- | :--- | :--- |
| `AQE-11` (`FR-005`) | **REQUIRE veto (Contract Integrity)** | Strict JSON Schema checks, missing/invalid field rejection | `tests/integration/*.test.ts` |
| `AQE-12` (`FR-006`) | **Full Testing** | Latency budget enforcement (`p95`, `p99`) | `tests/integration/health.test.ts` |
| `AQE-13` (`FR-007`) | **Full Testing** | OpenAPI sync & invalid spec protection | `cli/sync-openapi.ts` |
| `AQE-14` (`FR-008`) | **REQUIRE veto (Auth Headers)** | Bearer token injection, 5xx fail-fast, JSON parsing | `tests/components/api/ApiBase.ts` |
