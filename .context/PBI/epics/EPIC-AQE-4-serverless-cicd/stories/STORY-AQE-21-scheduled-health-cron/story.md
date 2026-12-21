# STORY-AQE-21: Daily Scheduled Health Check Cron

| Field | Value |
| :--- | :--- |
| **Story Key** | `AQE-21` |
| **Epic** | [`EPIC-AQE-4`](../../epic.md) (`EPIC-AQE-004`) |
| **PRD Ref** | `US 4.3` |
| **SRS Ref** | `FR-015`, `NFR-SCALE-001` |
| **Priority** | Medium |
| **Status** | Done (Phase 3 Baseline) |
| **Persona** | Alex Rivera (Senior SDET) |

## User Story

**As an** SDET (Alex),  
**I want** a daily scheduled health check cron (02:00 UTC) running against configured environments,  
**So that** synthetic health is monitored continuously without manual triggers or dedicated servers.

## Acceptance Criteria

- [x] `.github/workflows/ci.yml` declares `schedule: - cron: '0 2 * * *'`.
- [x] Concurrency group cancels redundant in-progress runs safely.
- [x] Execution results publish to GitHub Pages automatically.

## Implementation & Traceability

- `.github/workflows/ci.yml` (`schedule` trigger & `concurrency`)
