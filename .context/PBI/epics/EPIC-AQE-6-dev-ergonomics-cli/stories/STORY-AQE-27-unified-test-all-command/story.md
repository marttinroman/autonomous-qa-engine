# STORY-AQE-27: Unified `test:all` Local Command

| Field | Value |
| :--- | :--- |
| **Story Key** | `AQE-27` |
| **Epic** | [`EPIC-AQE-6`](../../epic.md) (`EPIC-AQE-006`) |
| **PRD Ref** | `US 6.1` |
| **SRS Ref** | `FR-021`, `NFR-PERF-002`, `NFR-PORT-003`, `NFR-PORT-004` |
| **Priority** | High |
| **Status** | Done (Phase 3 Baseline) |
| **Persona** | Alex Rivera (Senior SDET) |

## User Story

**As an** SDET (Alex),  
**I want** a single command (`bun run test:all`) that runs the complete 3-layer test suite locally,  
**So that** I can verify full-system health before opening a Pull Request.

## Acceptance Criteria

- [x] `package.json` provides `test:e2e`, `test:api`, `test:ai`, and unified `test:all` scripts.
- [x] `test:all` runs Playwright (Layer 1 + Layer 2) and Pytest AI eval (Layer 3) returning non-zero exit code on any failure.
- [x] Works locally on macOS/Linux/WSL2 with Bun and Python `.venv`.

## Implementation & Traceability

- `package.json` (`scripts.test:all`, `scripts.test:e2e`, `scripts.test:api`, `scripts.test:ai`)
