# Implementation Plan: STORY-AQE-27 - Unified `test:all` Local Command

## Overview

Ejecutar las 3 capas de verificación localmente mediante un único comando (`bun run test:all`) propagando códigos de salida y verificando prerrequisitos en `< 30s`.

**Acceptance Criteria & ATP Mapping:**
- `ATP-27-01`: `bun run test:all` ejecuta Layer 1 + Layer 2 + Layer 3 y devuelve `0` en `< 30s`.
- `ATP-27-02`: Cualquier fallo en Playwright o Pytest corta o propaga código de salida distinto de cero.

## Technical Approach

- **Chosen approach:** Orquestador ligero en `scripts/run-all-tests.ts` invocado por `bun run test:all` que resuelve de forma segura el ejecutable de Pytest (`.venv/bin/pytest`, `.venv/Scripts/pytest.exe` o `pytest` en `PATH`), ejecuta Playwright + Pytest y propaga el exit code exacto con mensajes claros si falta `.venv`.
- **Alternatives considered:** Cadena shell fija `playwright test && .venv/bin/pytest` (funciona en macOS/Linux con `.venv`, pero falla con mensaje críptico si `.venv` no existe o en Windows).
- **Trade-offs:** ✅ Diagnóstico claro de prerrequisitos (`FR-021`) y compatibilidad multiplataforma · ❌ Añade un pequeño script TypeScript de ~40 líneas.

## Technical Diagrams

### 1. Arquitectura global — ACTUAL
```mermaid
flowchart LR
  CMD["bun run test:all"]
  PW["playwright test (L1 + L2)"]
  PY[".venv/bin/pytest tests/ai_eval -v (L3)"]

  CMD --> PW
  PW --> PY
```

### 2. Cambios y adiciones
```mermaid
flowchart LR
  ORCH["🆕 scripts/run-all-tests.ts - chequeo de prerrequisitos y resolucion multiplataforma de pytest"]
  PKG["✏️ package.json - apuntar test:all al orquestador"]

  PKG -->|"invoca"| ORCH
```

### 3. Arquitectura global — RESULTANTE
```mermaid
flowchart TD
  CLI(["bun run test:all"])
  PRE["Verificador de Playwright y Python/Pytest"]
  L12["Layer 1 UI + Layer 2 API"]
  L3["Layer 3 AI Pytest"]
  SUM["Resumen Unificado + Exit Code 0/1"]

  CLI --> PRE
  PRE --> L12
  L12 --> L3
  L3 --> SUM
```

### 4. Flujo paso a paso de la solución
```mermaid
flowchart TD
  START(["bun run test:all"]) --> PYBIN{"¿Se encuentra pytest (.venv o PATH)?"}
  PYBIN -->|"no"| ERR_PRE["Imprimir guia de instalacion .venv y salir 1"]
  PYBIN -->|"si"| RUN_PW["Ejecutar bunx playwright test"]
  RUN_PW --> OK_PW{"¿Exit 0?"}
  OK_PW -->|"no"| EXIT_FAIL(["Retornar codigo de fallo de Playwright"])
  OK_PW -->|"si"| RUN_PY["Ejecutar pytest tests/ai_eval -v"]
  RUN_PY --> OK_PY{"¿Exit 0?"}
  OK_PY -->|"no"| EXIT_PY(["Retornar codigo de fallo de Pytest"])
  OK_PY -->|"si"| EXIT_OK(["Imprimir resumen verde y salir 0"])
```

**ASCII:** `[bun run test:all] -> [Check Pytest Binary] -> [Playwright L1+L2] -> [Pytest L3] -> [Exit 0/1]`

## Implementation Checklist
- [x] Configurar scripts `test:e2e`, `test:api`, `test:ai` y `test:all` en `package.json` (`ATP-27-01`, `ATP-27-02`).
- [ ] Hardening Fase 7: Crear `scripts/run-all-tests.ts` con validación diagnóstica de prerrequisitos (`FR-021`).

## Files Created/Modified
- `package.json`
- `scripts/run-all-tests.ts` (Fase 7 hardening)
