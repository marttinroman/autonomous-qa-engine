# Acceptance Test Plan — STORY-AQE-28: Automated Lint, Format & Pre-Commit Hooks

- **Story:** `AQE-28` (`US 6.2` / `FR-022`) · **Epic:** `EPIC-AQE-6`
- **Triage Decision:** **Code Review only** (Risk Score: 3 — LOW; DX tooling)

## Refined Acceptance Criteria
1. Husky runs `lint-staged` on staged files only in `< 2s`.
2. Unfixable ESLint errors block the commit cleanly.

## Review Checklist
- [x] `lint-staged` configured in `package.json` for TS/JS and JSON/MD/YAML.
- [x] ESLint + Prettier rules align with CI Gate 0.
