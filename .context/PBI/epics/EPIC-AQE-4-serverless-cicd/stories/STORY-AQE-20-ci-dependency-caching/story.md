# STORY-AQE-20: CI Dependency & Browser Caching

| Field | Value |
| :--- | :--- |
| **Story Key** | `AQE-20` |
| **Epic** | [`EPIC-AQE-4`](../../epic.md) (`EPIC-AQE-004`) |
| **PRD Ref** | `US 4.2` |
| **SRS Ref** | `FR-014`, `NFR-PERF-001`, `NFR-SCALE-004` |
| **Priority** | High |
| **Status** | Done (Phase 3 Baseline) |
| **Persona** | Marcus Vance (Full-Stack Developer) |

## User Story

**As a** Developer (Marcus),  
**I want** fast PR check feedback completing in under 5 minutes with intelligent caching (Bun dependencies, Python venv, Playwright binaries),  
**So that** the Quality Gate does not slow down daily development velocity.

## Acceptance Criteria

- [x] GitHub Actions caches `~/.bun/install/cache` keyed by `bun.lock` and `package.json`.
- [x] GitHub Actions caches `~/.cache/ms-playwright` per browser engine keyed by `bun.lock`.
- [x] Cache keys automatically invalidate when lockfiles change.

## Implementation & Traceability

- `.github/workflows/ci.yml` (`actions/cache@v4`)
