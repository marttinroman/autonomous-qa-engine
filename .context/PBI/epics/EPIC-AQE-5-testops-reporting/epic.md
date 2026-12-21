# EPIC-AQE-5: Living TestOps Reporting & Showcase (GitHub Pages)

| Field | Value |
| :--- | :--- |
| **Epic Key** | `AQE-5` |
| **PRD Reference** | `EPIC-AQE-005` |
| **Category** | Observability, Reporting & Public Portfolio Showcase |
| **Priority** | High |
| **Status** | Done (4/4) |
| **Business Segment** | Engineering Managers (Sofia), SDETs (Alex), AI Engineers (Marcus), Technical Evaluators |
| **Functional Requirements** | `FR-017` – `FR-020` |
| **NFR Alignment** | `NFR-PERF-007`, `NFR-OBS-001`–`004`, `NFR-SCALE-003` |

---

## Description

Automates compilation and Edge CDN deployment of interactive Allure TestOps and Playwright HTML reports directly to GitHub Pages at $0 hosting cost, complete with failure media artifacts, visual AI metric diffs, and live repository status badges.

## Business Value

- Gives stakeholders and recruiters immediate, login-free visibility into test quality, latency, and AI faithfulness trends.
- Accelerates failure triage with attached screenshots, traces, HAR logs, and claim-level semantic diffs.

## Stories

| Story Key | PRD Ref | Title | FR | Status |
| :--- | :--- | :--- | :--- | :--- |
| `AQE-23` | US 5.1 | [Allure & Playwright Pages Deployment](stories/STORY-AQE-23-allure-pages-deployment/story.md) | `FR-017` | Done |
| `AQE-24` | US 5.2 | [Failure Screenshots, Traces & HAR Artifacts](stories/STORY-AQE-24-failure-screenshots-har/story.md) | `FR-018` | Done |
| `AQE-25` | US 5.3 | [Visual AI Metric Diffs in Allure](stories/STORY-AQE-25-ai-metric-visual-diffs/story.md) | `FR-019` | Done |
| `AQE-26` | US 5.4 | [Live Status Badges & Showcase Link](stories/STORY-AQE-26-live-status-badges/story.md) | `FR-020` | Done |

## Implemented Evidence (Phase 3 & 4)

- Reporting: `allure-playwright` in `playwright.config.ts`, `gh-pages` branch, `README.md` badges
- Layer 3 Allure visual diffs: `tests/ai_eval/evaluators/reporting.py` (`allure-pytest` HTML & JSON attachments)
