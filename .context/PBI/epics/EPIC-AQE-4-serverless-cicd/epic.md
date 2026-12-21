# EPIC-AQE-4: Serverless CI/CD Quality Gate (GitHub Actions)

| Field | Value |
| :--- | :--- |
| **Epic Key** | `AQE-4` |
| **PRD Reference** | `EPIC-AQE-004` |
| **Category** | Continuous Integration & DevOps Automation |
| **Priority** | Critical |
| **Status** | Done (4/4) |
| **Business Segment** | Engineering Managers (Sofia), Developers (Marcus), SDETs (Alex) |
| **Functional Requirements** | `FR-013` – `FR-016` |
| **NFR Alignment** | `NFR-PERF-001`, `NFR-SEC-001`–`003`, `NFR-SCALE-001`–`004` |

---

## Description

Orchestrates an automated, zero-cost serverless CI/CD Quality Gate on ephemeral GitHub Actions runners executing all three verification layers in parallel on pushes, Pull Requests, and daily cron schedules.

## Business Value

- Enforces pre-merge quality fences across UI, API, and AI in under 5 minutes with **$0 fixed recurring cloud spend**.
- Automates continuous synthetic health monitoring via scheduled daily runs.

## Stories

| Story Key | PRD Ref | Title | FR | Status |
| :--- | :--- | :--- | :--- | :--- |
| `AQE-19` | US 4.1 | [Parallel 3-Layer GitHub Actions Workflow](stories/STORY-AQE-19-parallel-actions-workflow/story.md) | `FR-013` | Done |
| `AQE-20` | US 4.2 | [CI Dependency & Browser Caching](stories/STORY-AQE-20-ci-dependency-caching/story.md) | `FR-014` | Done |
| `AQE-21` | US 4.3 | [Daily Scheduled Health Check Cron](stories/STORY-AQE-21-scheduled-health-cron/story.md) | `FR-015` | Done |
| `AQE-22` | US 4.4 | [Branch Protection Quality Gate Rules](stories/STORY-AQE-22-branch-protection-gates/story.md) | `FR-016` | Done |

## Implemented Evidence (Phase 3 & 4)

- Workflow: `.github/workflows/ci.yml` (Gate 0 lint/unit + parallel Layer 1 matrix + Layer 2 API + Layer 3 AI + Allure deploy)
- Branch protection active on `main` requiring all 6 Quality Gate checks (`strict: true`, no force pushes/deletions).
