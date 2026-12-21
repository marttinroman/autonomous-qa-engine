# Implementation Plan: STORY-AQE-28 - Automated Lint, Format & Pre-Commit Hooks

## Overview

Aplicar automáticamente ESLint (`--fix`) y Prettier sobre archivos staged mediante Husky + `lint-staged` en `< 2s`, garantizando resiliencia de `PATH` tanto en terminal como en clientes Git no interactivos.

**Acceptance Criteria & ATP Mapping:**
- `lint-staged` procesa `*.{ts,tsx,js,jsx}` con ESLint y `*.{json,md,yml,yaml}` con Prettier en `< 2s`.
- Errores de lint no autofixeables abortan el commit.
- `.husky/pre-commit` resuelve `bunx` / `npx` sin emitir `bunx: command not found` en shells no-login.

## Technical Approach

- **Chosen approach:** Configurar `@antfu/eslint-config` en `eslint.config.js`, `.prettierrc`, bloque `lint-staged` en `package.json` y asegurar exportación de `$HOME/.bun/bin` con fallback a `npx` en `.husky/pre-commit`.
- **Alternatives considered:** Ejecutar `bun run lint` global en pre-commit (descartado por superar `2s` a medida que crece el repo).
- **Trade-offs:** ✅ Pre-commit instantáneo y sin warnings en subshells · ❌ Requiere Gate 0 en CI para chequeo global del árbol.

## Technical Diagrams

### 1. Arquitectura global — ACTUAL
```mermaid
flowchart LR
  GIT(["git commit"])
  HK[".husky/pre-commit"]
  LS["lint-staged"]
  TOOLS["ESLint --fix + Prettier --write"]

  GIT --> HK
  HK --> LS
  LS --> TOOLS
```

### 2. Cambios y adiciones
```mermaid
flowchart LR
  PATH_FIX["✏️ .husky/pre-commit - exportar ~/.bun/bin y fallback limpio a npx"]
  ESL_RULE["✏️ eslint.config.js - bloquear waitForTimeout"]

  PATH_FIX -->|"ejecuta"| ESL_RULE
```

### 3. Arquitectura global — RESULTANTE
```mermaid
flowchart TD
  COMMIT(["git commit (CLI o GUI)"])
  HOOK["Husky Pre-Commit PATH-Safe"]
  STAGED["lint-staged (< 2s)"]
  CLEAN["Commit Limpio o Bloqueo por Error"]

  COMMIT --> HOOK
  HOOK --> STAGED
  STAGED --> CLEAN
```

### 4. Flujo paso a paso de la solución
```mermaid
flowchart TD
  START(["git commit"]) --> PATH["Resolver bunx en PATH o ~/.bun/bin (fallback npx)"]
  PATH --> RUN["Ejecutar lint-staged sobre archivos staged"]
  RUN --> PASS{"¿ESLint y Prettier sin errores?"}
  PASS -->|"si"| OK(["Re-stagear autofixes y completar commit"])
  PASS -->|"no"| BLOCK(["Abortar commit mostrando linea exacta del error"])
```

**ASCII:** `[git commit] -> [.husky/pre-commit (PATH safe)] -> [lint-staged] -> [ESLint/Prettier] -> [Commit/Abort]`

## Implementation Checklist
- [x] Configurar ESLint 9, Prettier, Husky y `lint-staged`.
- [ ] Hardening Fase 7: Corregir resolución de `bunx` en `.husky/pre-commit` para eliminar el warning `bunx: command not found`.

## Files Created/Modified
- `.husky/pre-commit`
- `eslint.config.js`
- `.prettierrc`
- `package.json`
