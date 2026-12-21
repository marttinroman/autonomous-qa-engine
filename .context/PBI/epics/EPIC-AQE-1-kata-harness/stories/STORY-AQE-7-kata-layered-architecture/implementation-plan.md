# Implementation Plan: STORY-AQE-7 - KATA Layered Architecture

## Overview

Establecer la jerarquía KATA de 4 capas (`TestContext` → `UiBase`/`ApiBase` → Domain Components → `TestFixture`/`UiFixture`/`ApiFixture`) con inicialización lazy y alias de rutas estrictos.

**Acceptance Criteria & ATP Mapping:**
- `ATP-7-01`: Tests de API (`{ api }`) no levantan procesos de navegador.
- `ATP-7-02`: `bun run lint` y TypeScript `strict: true` sin imports relativos padres.
- `ATP-7-03`: Alias inválidos fallan en compilación/lint.

## Technical Approach

- **Chosen approach:** Herencia simple controlada en Capas 1–3 combinada con composición vía `test.extend` de `@playwright/test` en Capa 4 (`UiFixture`, `ApiFixture`, `TestFixture`).
- **Alternatives considered:** Clases utilitarias estáticas (descartado por compartir estado mutable entre workers paralelos).
- **Trade-offs:** ✅ Aislamiento total por worker y cero overhead de browser en Layer 2 · ❌ Requiere mantener `tsconfig.json` `paths` alineado.

## Technical Diagrams

### 1. Arquitectura global — ACTUAL
```mermaid
flowchart TD
  L1["TestContext - config y faker"]
  L2U["UiBase - Page helpers"]
  L2A["ApiBase - APIRequestContext helpers"]
  L3["LoginPage / DashboardPage / HealthApi / AuthApi"]
  L4["UiFixture / ApiFixture / TestFixture"]

  L1 --> L2U
  L1 --> L2A
  L2U --> L3
  L2A --> L3
  L3 --> L4
```

### 2. Cambios y adiciones
```mermaid
flowchart LR
  LINT["✏️ eslint.config.js - reforzar prohibicion de imports relativos padres"]
  FIX["✅ TestFixture.ts - baseline lazy verificado"]

  LINT -->|"protege"| FIX
```

### 3. Arquitectura global — RESULTANTE
```mermaid
flowchart TD
  TS["tsconfig.json paths + ESLint import rules"]
  KATA["Capas 1-4 KATA tipadas y aisladas"]
  SPECS["Specs E2E y API sin acceso crudo a page/request"]

  TS --> KATA
  KATA --> SPECS
```

### 4. Flujo paso a paso de la solución
```mermaid
flowchart TD
  START(["Inicio Test Spec"]) --> KIND{"¿Que fixture solicita el test?"}
  KIND -->|"{ api }"| LAZY_API["Instanciar ApiFixture sin lanzar Browser"]
  KIND -->|"{ ui } o { test }"| INIT_UI["Crear BrowserContext y Page aislados"]
  LAZY_API --> EXEC["Ejecutar ATC tipado"]
  INIT_UI --> EXEC
  EXEC --> END(["Dispose automatico de recursos"])
```

**ASCII:** `[TestContext] -> [UiBase | ApiBase] -> [Domain ATCs] -> [Lazy Fixtures] -> [Specs]`

## Implementation Checklist
- [x] Implementar `TestContext` con `@variables` y `@faker-js/faker` (`ATP-7-02`).
- [x] Implementar `ApiFixture` lazy sin dependencia de `page` (`ATP-7-01`).
- [x] Implementar `UiFixture` y `TestFixture` unificado (`ATP-7-02`).
- [ ] Hardening Fase 7: Añadir test/regla que valide cero imports relativos `../..` en `tests/` (`ATP-7-03`).

## Files Created/Modified
- `tests/components/TestContext.ts`
- `tests/components/{ApiFixture,UiFixture,TestFixture}.ts`
- `tsconfig.json`
