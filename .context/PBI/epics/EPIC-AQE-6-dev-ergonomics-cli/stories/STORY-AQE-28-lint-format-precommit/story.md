# STORY-AQE-28: Automated Lint, Format & Pre-Commit Hooks

| Field | Value |
| :--- | :--- |
| **Story Key** | `AQE-28` |
| **Epic** | [`EPIC-AQE-6`](../../epic.md) (`EPIC-AQE-006`) |
| **PRD Ref** | `US 6.2` |
| **SRS Ref** | `FR-022`, `NFR-MAINT-003` |
| **Priority** | Medium |
| **Status** | Done (Phase 3 Baseline) |
| **Persona** | Marcus Vance (Full-Stack Developer) |

## User Story

**As a** Developer (Marcus),  
**I want** pre-configured linters (`bun run lint`) and formatters (`bun run format`) enforced via Husky pre-commit hooks,  
**So that** code quality and formatting remain consistent across every commit.

## Acceptance Criteria

- [x] ESLint 9 (`@antfu/eslint-config`) and Prettier are configured for TypeScript, JSON, Markdown, and YAML.
- [x] Husky triggers `lint-staged` automatically on `git commit` for staged files only.
- [x] Unfixable lint errors block the commit cleanly.

## Implementation & Traceability

- `eslint.config.js`
- `.prettierrc`
- `.husky/`
- `package.json` (`lint-staged`, `lint`, `format`)
