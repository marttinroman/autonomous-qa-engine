# STORY-AQE-12: Percentile Latency SLA Budgets

| Field | Value |
| :--- | :--- |
| **Story Key** | `AQE-12` |
| **Epic** | [`EPIC-AQE-2`](../../epic.md) (`EPIC-AQE-002`) |
| **PRD Ref** | `US 2.2` |
| **SRS Ref** | `FR-006`, `NFR-PERF-005` |
| **Priority** | Critical |
| **Status** | Done (Phase 3 Baseline) |
| **Persona** | Sofia Chen (VP of Engineering) |

## User Story

**As an** Engineering Manager (Sofia),  
**I want** strict percentile latency budget assertions (`p95 < 500ms`, `p99 < 1000ms`),  
**So that** backend performance regressions and slow queries fail the Quality Gate before production release.

## Acceptance Criteria

- [x] SLA thresholds (`API_SLA_P95_MS`, `API_SLA_P99_MS`) are configurable via environment variables.
- [x] Warmup requests mitigate cold-start spikes before recording latency metrics.
- [x] Latency breach fails the test run with exact measured duration vs. configured budget.

## Implementation & Traceability

- `config/variables.ts`
- `tests/integration/health.test.ts` (`AQE-101`, `AQE-102`)
- `.github/workflows/ci.yml` (`API_SLA_P95_MS=500`, `API_SLA_P99_MS=1000`)
