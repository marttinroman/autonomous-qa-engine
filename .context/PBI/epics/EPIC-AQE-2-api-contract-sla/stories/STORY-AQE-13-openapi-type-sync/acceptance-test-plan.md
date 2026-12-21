# Acceptance Test Plan — STORY-AQE-13: OpenAPI Type Synchronization

- **Story:** `AQE-13` (`US 2.3` / `FR-007`) · **Epic:** `EPIC-AQE-2`
- **Triage Decision:** **Full Testing** (Risk Score: 4 — MEDIUM; code generation tooling)

## Refined Acceptance Criteria
1. `bun run api:sync` parses `tests/schemas/openapi.yaml` and emits valid TypeScript types.
2. Generated files compile cleanly under `tsconfig.json` strict mode.
3. Invalid OpenAPI YAML aborts before overwriting existing `tests/schemas/api.types.ts`.

## Test Scenarios
| ID | Type | Scenario | Expected Result |
| :--- | :--- | :--- | :--- |
| `ATP-13-01` | Positive | Run `bun run api:sync` on valid spec | Generates `api.types.ts` with exit code `0` |
| `ATP-13-02` | Negative | Run on malformed OpenAPI YAML | Exits non-zero; previous valid file preserved |
