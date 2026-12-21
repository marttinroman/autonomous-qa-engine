# Feature Implementation Plan: EPIC-AQE-6 - Developer Ergonomics & CLI Tooling

## Overview

Proporciona una experiencia de desarrollo local sin fricción (`< 15 min` de onboarding) mediante un comando unificado (`bun run test:all`), hooks pre-commit ultrarrápidos (`< 2s` con Husky + `lint-staged` + ESLint 9 + Prettier) y conmutación limpia multi-entorno (`local`, `staging`, `production`) centralizada en `config/variables.ts`.

**Alcance:**
- `STORY-AQE-27`: Unified `test:all` Local Command (`FR-021`)
- `STORY-AQE-28`: Automated Lint, Format & Pre-Commit Hooks (`FR-022`)
- `STORY-AQE-29`: Multi-Environment Config Switching (`FR-023`)

**Stack técnico verificado:**
- Runtime & Task Runner: `Bun 1.3+` (`package.json`)
- Linting & Formatting: `eslint ^9.28.0` (`@antfu/eslint-config ^4.16.0`), `prettier ^3.7.4`
- Git Hooks: `husky ^9.1.7`, `lint-staged ^16.2.7`
- Env Management: `dotenv ^16.4.7` (`config/variables.ts`, `.env.example`)

---

## Technical Decisions

### Decision 1: Bun como Runtime y Orquestador Único de Scripts
- **Options considered:** A) `npm` + `ts-node` · B) `Makefile` · C) `Bun` scripts nativos.
- **Chosen:** Opción C.
- **Reasoning:**
  - ✅ Ejecuta TypeScript directamente sin paso de compilación previo (`bun cli/sync-openapi.ts`, `bun test`).
  - ✅ Instalación de dependencias en segundos con `--frozen-lockfile`.
  - ❌ Trade-off: En shells no interactivos (como ciertos clientes Git GUI) `bunx` puede no estar en `PATH` si `~/.bun/bin` no se exporta en `.husky/pre-commit`.

### Decision 2: `lint-staged` Incremental sobre Archivos Staged
- **Options considered:** A) Lintear todo el repositorio en cada commit · B) `lint-staged` filtrando solo archivos modificados.
- **Chosen:** Opción B.
- **Reasoning:**
  - ✅ Mantiene el hook pre-commit por debajo de `2 segundos` (`NFR-MAINT-003`).
  - ❌ Trade-off: Cambios de tipos globales se validan completamente en Gate 0 de CI.

### Decision 3: Validación Fail-Fast de Variables Requeridas por Entorno (Hardening Fase 7)
- **Options considered:** A) Fallback silencioso siempre a URLs placeholder · B) Validar `TEST_ENV` válido y exigir URLs explícitas cuando `TEST_ENV` es `staging` o `production` si se solicita modo estricto (`FR-023`, `ATP-29-03`).
- **Chosen:** Opción B.
- **Reasoning:**
  - ✅ Previene falsos diagnósticos contra dominios placeholder inexistentes.
  - ❌ Trade-off: Requiere definir `STAGING_WEB_URL` / `STAGING_API_URL` al apuntar a entornos remotos reales.

---

## Types & Type Safety

- `Environment = 'local' | 'staging' | 'production'` y `EnvironmentConfig` exportados desde `config/variables.ts` (`@variables`).

---

## Technical Architecture Diagrams

### 1. Arquitectura global — ACTUAL

```mermaid
flowchart TD
  ENV[".env y .env.example"]
  VARS["config/variables.ts - EnvironmentConfig"]
  PKG["package.json - test:all, lint, format, api:sync"]
  HUSKY[".husky/pre-commit -> lint-staged"]
  LINT["eslint.config.js + .prettierrc"]
  LAYERS["Playwright (L1+L2) + .venv/bin/pytest (L3)"]

  ENV --> VARS
  VARS --> LAYERS
  PKG --> LAYERS
  HUSKY --> LINT
```

### 2. Cambios y adiciones (Hardening Fase 7 derivado de Shift-Left QA)

```mermaid
flowchart LR
  HUSKY_PATH["✏️ .husky/pre-commit - asegurar PATH de Bun/npx en shells GUI"]
  RUNNER_SH["🆕 scripts/run-all-tests.ts - verificacion clara de .venv/python multiplataforma"]
  ENV_VAL["✏️ config/variables.ts - validacion fail-fast de TEST_ENV"]

  HUSKY_PATH -->|"estabiliza"| RUNNER_SH
  ENV_VAL -->|"valida"| RUNNER_SH
```

### 3. Arquitectura global — RESULTANTE

```mermaid
flowchart TD
  DEV(["Desarrollador / SDET"])
  COMMIT["git commit -> Husky PATH-safe -> lint-staged (< 2s)"]
  TESTALL["bun run test:all -> Verificador Prerrequisitos -> L1 + L2 + L3"]
  CFG_STRICT["config/variables.ts con validacion de entorno"]

  DEV --> COMMIT
  DEV --> TESTALL
  CFG_STRICT --> TESTALL
```

### 4. Flujo paso a paso de la solución

```mermaid
flowchart TD
  START(["bun run test:all"]) --> CHECK{"¿Existen binarios Playwright y Python pytest?"}
  CHECK -->|"no"| HELP["Mostrar mensaje claro de bootstrap y salir con codigo 1"]
  CHECK -->|"si"| ENVCHK{"¿TEST_ENV y variables validas?"}
  ENVCHK -->|"no"| CFGERR["Fallar rapido indicando variable faltante"]
  ENVCHK -->|"si"| RUN_PW["Ejecutar Playwright (Layer 1 UI + Layer 2 API)"]
  RUN_PW --> PW_OK{"¿Exit code 0?"}
  PW_OK -->|"no"| FAIL(["Retornar exit code != 0"])
  PW_OK -->|"si"| RUN_PY["Ejecutar Pytest (Layer 3 AI Semantic Eval)"]
  RUN_PY --> PY_OK{"¿Exit code 0?"}
  PY_OK -->|"no"| FAIL
  PY_OK -->|"si"| PASS(["Suite Completa Verde en < 30s"])
  HELP --> FAIL
  CFGERR --> FAIL
```

**Resumen ASCII equivalente:**
```text
[.env / TEST_ENV] -> [config/variables.ts (Fail-Fast Validation)]
                              |
[bun run test:all] -----------+--> [Playwright L1 + L2] --> [Pytest L3] --> [Exit 0/1]

[git commit] -> [.husky/pre-commit] -> [lint-staged: ESLint + Prettier < 2s]
```

---

## File Structure & Dependencies

- **Existentes:** `package.json`, `config/variables.ts`, `.env.example`, `eslint.config.js`, `.prettierrc`, `.husky/pre-commit`.
- **Hardening Fase 7:** Resiliencia de `PATH` en `.husky/pre-commit` (observamos `bunx: command not found` en shells no-login), chequeo de prerrequisitos en `test:all` y validación de `TEST_ENV` en `config/variables.ts`.
