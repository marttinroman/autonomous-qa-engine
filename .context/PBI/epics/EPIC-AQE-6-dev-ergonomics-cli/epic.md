# EPIC-AQE-6: Developer Ergonomics & CLI Tooling

| Field | Value |
| :--- | :--- |
| **Epic Key** | `AQE-6` |
| **PRD Reference** | `EPIC-AQE-006` |
| **Category** | Developer Experience & Local Tooling |
| **Priority** | Medium |
| **Status** | Done (Phase 3 Baseline) |
| **Business Segment** | SDETs (Alex), Full-Stack Developers (Marcus) |
| **Functional Requirements** | `FR-021` – `FR-023` |
| **NFR Alignment** | `NFR-PERF-002`, `NFR-PORT-003`, `NFR-PORT-004`, `NFR-MAINT-003` |

---

## Description

Provides unified local CLI commands, fast pre-commit linting/formatting hooks, and environment-driven multi-target configuration (`local`, `staging`, `production`) so developers can onboard and run the entire 3-layer Quality Gate in under 15 minutes.

## Business Value

- Validates MVP Hypothesis 2 (< 15 min onboarding, frictionless local verification).
- Prevents formatting and lint drift automatically before code reaches CI.

## Stories

| Story Key | PRD Ref | Title | FR | Status |
| :--- | :--- | :--- | :--- | :--- |
| `AQE-27` | US 6.1 | [Unified `test:all` Local Command](stories/STORY-AQE-27-unified-test-all-command/story.md) | `FR-021` | Done |
| `AQE-28` | US 6.2 | [Automated Lint, Format & Pre-Commit Hooks](stories/STORY-AQE-28-lint-format-precommit/story.md) | `FR-022` | Done |
| `AQE-29` | US 6.3 | [Multi-Environment Config Switching](stories/STORY-AQE-29-multi-env-config-switch/story.md) | `FR-023` | Done |

## Implemented Evidence (Phase 3)

- Scripts: `package.json` (`test:all`, `test:e2e`, `test:api`, `test:ai`, `lint`, `format`, `api:sync`)
- Hooks & config: `.husky/`, `eslint.config.js`, `.prettierrc`, `config/variables.ts`, `.env.example`
