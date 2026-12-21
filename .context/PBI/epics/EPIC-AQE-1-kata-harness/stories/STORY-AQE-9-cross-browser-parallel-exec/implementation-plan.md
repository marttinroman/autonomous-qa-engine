# Implementation Plan: STORY-AQE-9 - Cross-Browser Parallel Execution

## Overview

Ejecutar de forma concurrente y aislada la suite Layer 1 en **Chromium, Firefox y WebKit** tanto en local como en matriz paralela de GitHub Actions.

**Acceptance Criteria & ATP Mapping:**
- `ATP-9-01`: Los 3 motores pasan independientemente en local y CI.
- `ATP-9-02`: Sin contaminación de cookies/sesión entre workers paralelos.
- `ATP-9-03`: `fail-fast: false` permite completar motores restantes si uno falla.

## Technical Approach

- **Chosen approach:** Configurar `fullyParallel: true` y proyectos multi-motor en `playwright.config.ts`, espejo con `strategy.matrix.browser` en `ci.yml`.
- **Alternatives considered:** Ejecución secuencial de los 3 navegadores en un mismo runner (descartado por triplicar duración en CI).
- **Trade-offs:** ✅ Ejecución rápida y diagnósticos por motor · ❌ Requiere instalar dependencias del sistema por navegador en CI.

## Technical Diagrams

### 1. Arquitectura global — ACTUAL
```mermaid
flowchart TD
  PWC["playwright.config.ts - fullyParallel: true"]
  CH["Proyecto: chromium"]
  FF["Proyecto: firefox"]
  WK["Proyecto: webkit"]

  PWC --> CH
  PWC --> FF
  PWC --> WK
```

### 2. Cambios y adiciones
```mermaid
flowchart LR
  MOB["✏️ playwright.config.ts - perfiles mobile opcionales Pixel 7 e iPhone 14"]
  DESK["✅ Matriz Desktop 3 Browsers"]

  MOB -->|"complementa"| DESK
```

### 3. Arquitectura global — RESULTANTE
```mermaid
flowchart TD
  CFG["playwright.config.ts"]
  DESKTOP["Desktop: chromium, firefox, webkit"]
  MOBILE["Mobile Emulation: Pixel 7, iPhone 14 (opt-in)"]

  CFG --> DESKTOP
  CFG --> MOBILE
```

### 4. Flujo paso a paso de la solución
```mermaid
flowchart TD
  START(["Trigger Suite E2E"]) --> SPAWN["Levantar mockServer si no existe instancia"]
  SPAWN --> DIST["Distribuir specs en workers con BrowserContext limpio"]
  DIST --> EXEC["Ejecutar en Chromium, Firefox y WebKit"]
  EXEC --> CHECK{"¿Algun motor fallo?"}
  CHECK -->|"si"| ART["Guardar trace/video del motor fallido sin cancelar otros"]
  CHECK -->|"no"| OK(["100% Paridad Multi-Browser"])
  ART --> END(["Consolidar reporte por proyecto"])
  OK --> END
```

**ASCII:** `[playwright.config.ts] -> [Workers Aislados] -> [Chromium | Firefox | WebKit] -> [Allure Report]`

## Implementation Checklist
- [x] Configurar proyectos `chromium`, `firefox`, `webkit` y `webServer` en `playwright.config.ts` (`ATP-9-01`, `ATP-9-02`).
- [x] Configurar matriz con `fail-fast: false` en `.github/workflows/ci.yml` (`ATP-9-03`).
- [ ] Hardening Fase 7: Añadir proyectos mobile opt-in (`NFR-PORT-002`) sin penalizar el tiempo base de CI.

## Files Created/Modified
- `playwright.config.ts`
- `.github/workflows/ci.yml`
