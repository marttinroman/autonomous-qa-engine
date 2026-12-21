# Feature Test Plan — EPIC-AQE-6: Developer Ergonomics & CLI Tooling

| Field | Value |
| :--- | :--- |
| **Epic Key** | `AQE-6` (`EPIC-AQE-006`) |
| **Role** | QA Lead / DX Strategist |
| **Sync Mode** | Local-First (Jira MCP pending) |
| **Related FRs** | `FR-021` – `FR-023` |
| **Related NFRs** | `NFR-PERF-002`, `NFR-PORT-003`, `NFR-PORT-004`, `NFR-MAINT-003` |

## 1. Business Context & KPIs

- **Personas:** Alex Rivera (SDET), Marcus Vance (Full-Stack Dev).
- **Business Value:** Enables `< 15 min` developer onboarding and consistent code quality across local workstations.
- **Target KPIs:** Local suite `< 30s`; pre-commit hook `< 2s`; unified single-command execution (`bun run test:all`).

## 2. Technical Architecture & Integration Points

- `package.json` scripts (`test:all`, `test:e2e`, `test:api`, `test:ai`, `lint`, `format`, `api:sync`).
- `.husky/` + `lint-staged` + `eslint.config.js` + `.prettierrc`.
- `config/variables.ts` + `.env.example`.

## 3. Risk Analysis

| Risk | Likelihood | Impact | Mitigation |
| :--- | :---: | :---: | :--- |
| Missing Python `.venv` breaks `bun run test:all` | Medium | Medium | Document bootstrap clearly; surface clear exit code on missing binary |
| Slow pre-commit hooks encourage `--no-verify` | Low | Medium | `lint-staged` runs strictly on staged files only |
| Hardcoded URLs leak across environments | Low | High | Centralize all env resolution inside `config/variables.ts` |

## 4. Critical Analysis & Open Questions (Shift-Left Feedback)

1. **Cross-platform `.venv` path:** `package.json` calls `.venv/bin/pytest` (macOS/Linux/WSL2). Windows native users would need a small wrapper script or cross-platform hint if supported in future.

## 5. Test Strategy & Story Triage

| Story | Triage | Testing Focus | Automated Evidence |
| :--- | :--- | :--- | :--- |
| `AQE-27` (`FR-021`) | **Full Testing** | Exit code propagation across Playwright + Pytest | `package.json` (`test:all`) |
| `AQE-28` (`FR-022`) | **Code Review (Risk 3)** | Husky + `lint-staged` blocks unfixable lint errors | `.husky/`, `eslint.config.js` |
| `AQE-29` (`FR-023`) | **Full Testing** | `TEST_ENV` switching (`local`, `staging`, `production`) | `config/variables.ts`, `.env.example` |
