# Implementation Plan: STORY-AQE-24 - Failure Screenshots, Traces & HAR Artifacts

## Overview

Capturar automáticamente screenshots de página completa, videos y trazas de Playwright/red exclusivamente cuando un test falla o reintenta, optimizando almacenamiento (`< 500 MB`).

**Acceptance Criteria & ATP Mapping:**
- `ATP-24-01`: Tests verdes en primer intento no generan bloat de videos ni traces.
- `ATP-24-02`: Tests fallidos adjuntan screenshot/video/trace para diagnóstico inmediato.

## Technical Approach

- **Chosen approach:** Configurar `screenshot: 'only-on-failure'`, `video: 'retain-on-failure'` y `trace: 'on-first-retry'` en `playwright.config.ts`, complementado con `if: failure()` en el upload de `playwright-artifacts-${{ matrix.browser }}` (`retention-days: 14`).
- **Alternatives considered:** Captura incondicional en todos los tests (descartado por saturar cuota de almacenamiento).
- **Trade-offs:** ✅ Diagnóstico completo con huella mínima · ❌ Para inspeccionar un trace exitoso debe correrse localmente con `--trace on`.

## Technical Diagrams

### 1. Arquitectura global — ACTUAL
```mermaid
flowchart TD
  PWC["playwright.config.ts - only-on-failure / on-first-retry"]
  ALLP["allure-playwright reporter"]
  UP["actions/upload-artifact (if: failure, 14d)"]

  PWC --> ALLP
  PWC --> UP
```

### 2. Cambios y adiciones
```mermaid
flowchart LR
  RET["✅ Politica de retencion acotada (< 500 MB)"]
  PWC2["✅ playwright.config.ts"]

  RET -->|"configurada en"| PWC2
```

### 3. Arquitectura global — RESULTANTE
```mermaid
flowchart TD
  EXEC["Ejecucion Test UI"]
  PASS_FLOW["Pass: Solo JSON metadata ligera"]
  FAIL_FLOW["Fail/Retry: PNG + WebM + ZIP Trace"]

  EXEC --> PASS_FLOW
  EXEC --> FAIL_FLOW
```

### 4. Flujo paso a paso de la solución
```mermaid
flowchart TD
  START(["Fin de Test Playwright"]) --> OK{"¿Test paso al primer intento?"}
  OK -->|"si"| CLEAN(["Descartar buffers temporales de media"])
  OK -->|"no"| SAVE["Persistir screenshot PNG, video y trace ZIP"]
  SAVE --> ATTACH(["Adjuntar a Allure y subir artifact CI por 14 dias"])
```

**ASCII:** `[Test Finish] --(pass)--> [No Media Bloat] | --(fail)--> [PNG + Video + Trace -> Allure & CI]`

## Implementation Checklist
- [x] Configurar captura condicional en `playwright.config.ts` y upload en `ci.yml` (`ATP-24-01`, `ATP-24-02`).

## Files Created/Modified
- `playwright.config.ts`
- `.github/workflows/ci.yml`
