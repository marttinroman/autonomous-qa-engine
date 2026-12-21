# STORY-AQE-23: Allure & Playwright Pages Deployment

| Field | Value |
| :--- | :--- |
| **Story Key** | `AQE-23` |
| **Epic** | [`EPIC-AQE-5`](../../epic.md) (`EPIC-AQE-005`) |
| **PRD Ref** | `US 5.1` |
| **SRS Ref** | `FR-017`, `NFR-PERF-007`, `NFR-OBS-001` |
| **Priority** | High |
| **Status** | Done (Phase 3 Baseline) |
| **Persona** | Sofia Chen (VP of Engineering) |

## User Story

**As an** Engineering Manager (Sofia),  
**I want** interactive, multi-layer Allure HTML reports automatically published to GitHub Pages,  
**So that** stakeholders can inspect test results and trends without logging into SaaS dashboards.

## Acceptance Criteria

- [x] CI compiles consolidated Allure results into a static HTML report.
- [x] Report deploys automatically to the `gh-pages` branch on GitHub Pages Edge CDN.
- [x] Live showcase URL is accessible publicly at `https://marttinroman.github.io/autonomous-qa-engine/`.
- [x] Zero secrets or API keys are embedded in published report artifacts.

## Implementation & Traceability

- `.github/workflows/ci.yml`
- `gh-pages` branch
