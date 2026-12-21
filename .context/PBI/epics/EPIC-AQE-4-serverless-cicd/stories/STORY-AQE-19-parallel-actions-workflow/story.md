# STORY-AQE-19: Parallel 3-Layer GitHub Actions Workflow

| Field | Value |
| :--- | :--- |
| **Story Key** | `AQE-19` |
| **Epic** | [`EPIC-AQE-4`](../../epic.md) (`EPIC-AQE-004`) |
| **PRD Ref** | `US 4.1` |
| **SRS Ref** | `FR-013`, `NFR-PERF-001`, `NFR-SCALE-001`, `NFR-SEC-002` |
| **Priority** | Critical |
| **Status** | Done (Phase 3 Baseline) |
| **Persona** | Sofia Chen (VP of Engineering) |

## User Story

**As an** Engineering Manager (Sofia),  
**I want** a GitHub Actions workflow (`ci.yml`) that runs all three testing layers in parallel on ephemeral Linux runners,  
**So that** the team enforces continuous quality with $0 in fixed monthly cloud infrastructure costs.

## Acceptance Criteria

- [x] `.github/workflows/ci.yml` executes Gate 0 (lint/format/unit) followed by parallel jobs for Layer 1 UI matrix, Layer 2 API, and Layer 3 AI.
- [x] Uses ephemeral `ubuntu-latest` runners with least-privilege permissions and concurrency cancellation.
- [x] Triggers on `push`, `pull_request`, `schedule`, and `workflow_dispatch`.

## Implementation & Traceability

- `.github/workflows/ci.yml`
