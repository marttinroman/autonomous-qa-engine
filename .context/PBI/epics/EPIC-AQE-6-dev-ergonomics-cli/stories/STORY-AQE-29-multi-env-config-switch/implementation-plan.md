# Implementation Plan: STORY-AQE-29 - Multi-Environment Config Switching

## Overview

Centralizar en `config/variables.ts` la resolución dinámica de URLs, credenciales, presupuestos SLA y umbrales IA según `TEST_ENV` (`local`, `staging`, `production`), fallando rápido ante valores inválidos o variables remotas obligatorias faltantes.

**Acceptance Criteria & ATP Mapping:**
- `ATP-29-01`: `TEST_ENV=local` enruta a `http://localhost:3000` y `/api/v1`.
- `ATP-29-02`: `TEST_ENV=staging` con `STAGING_WEB_URL` / `STAGING_API_URL` enruta sin tocar tests.
- `ATP-29-03`: Un `TEST_ENV` desconocido o URL remota faltante lanza un error descriptivo *fail-fast* (`FR-023`).

## Technical Approach

- **Chosen approach:** Función pura `resolveEnvironmentConfig(envMap)` en `config/variables.ts` (testeable unitariamente sin recargar el proceso) que valida `TEST_ENV in {'local','staging','production'}`, exige URLs explícitas cuando se selecciona `staging` o `production`, y exporta el singleton `config`.
- **Alternatives considered:** Fallbacks silenciosos a `webUrls.local` ante un typo como `TEST_ENV=stagin` (descartado porque ejecutaría tests contra local creyendo que validó staging).
- **Trade-offs:** ✅ Cumple estrictamente `FR-023` y `ATP-29-03` · ❌ Requiere definir `STAGING_WEB_URL` y `STAGING_API_URL` antes de correr con `TEST_ENV=staging`.

## Technical Diagrams

### 1. Arquitectura global — ACTUAL
```mermaid
flowchart LR
  ENV["process.env + .env"]
  VARS["config/variables.ts"]
  CTX["TestContext.config"]

  ENV --> VARS
  VARS --> CTX
```

### 2. Cambios y adiciones
```mermaid
flowchart LR
  FN["✏️ config/variables.ts - extraer resolveEnvironmentConfig() con validacion fail-fast"]
  UT["🆕 tests/utils/config.test.ts - unit tests ATP-29-01..03"]

  UT -->|"verifica"| FN
```

### 3. Arquitectura global — RESULTANTE
```mermaid
flowchart TD
  INPUT["Variables de Entorno"]
  RESOLVER["resolveEnvironmentConfig() - Validacion TEST_ENV + URLs + Numeros"]
  SINGLETON["Export config: EnvironmentConfig"]
  UNIT["Unit Tests Agnosticos en Gate 0"]

  INPUT --> RESOLVER
  RESOLVER --> SINGLETON
  RESOLVER --> UNIT
```

### 4. Flujo paso a paso de la solución
```mermaid
flowchart TD
  START(["Cargar config/variables.ts"]) --> VALID_ENV{"¿TEST_ENV es local, staging o production?"}
  VALID_ENV -->|"no"| ERR_ENV["Lanzar Error: Unsupported TEST_ENV"]
  VALID_ENV -->|"local"| USE_LOC["Usar LOCAL_WEB_URL / LOCAL_API_URL con default localhost:3000"]
  VALID_ENV -->|"staging o production"| HAS_URL{"¿URLs explicitas definidas en env?"}
  HAS_URL -->|"no"| ERR_URL["Lanzar Error: Missing required URL variables for target env"]
  HAS_URL -->|"si"| BUILD["Construir y validar numeros SLA y AI Thresholds"]
  USE_LOC --> BUILD
  BUILD --> READY(["Exportar EnvironmentConfig inmutable"])
```

**ASCII:** `[process.env] -> [Validate TEST_ENV] -> [Require Remote URLs if staging/prod] -> [EnvironmentConfig]`

## Implementation Checklist
- [x] Implementar `config/variables.ts` y `.env.example` (`ATP-29-01`, `ATP-29-02`).
- [ ] Hardening Fase 7: Extraer `resolveEnvironmentConfig` con validación *fail-fast* y cubrir `ATP-29-01`..`03` en `tests/utils/config.test.ts`.

## Files Created/Modified
- `config/variables.ts`
- `.env.example`
- `tests/utils/config.test.ts` (Fase 7 hardening)
