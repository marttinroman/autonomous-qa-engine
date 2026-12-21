# Feature Implementation Plan: EPIC-AQE-2 - Layer 2: API Contract Validation & Latency SLA Guard

## Overview

Implementa la capa **Layer 2 (REST API Contracts & SLAs)** combinando validación estricta de esquemas OpenAPI 3.x mediante `Ajv`, guardas de presupuesto de latencia percentil (`p95 < 500ms`, `p99 < 1000ms`), sincronización automática de tipos TypeScript (`bun run api:sync`) y primitivas HTTP tipadas en `ApiBase` sin levantar navegador.

**Alcance:**
- `STORY-AQE-11`: Strict JSON Schema Validation (`FR-005`)
- `STORY-AQE-12`: Percentile Latency SLA Budgets (`FR-006`)
- `STORY-AQE-13`: OpenAPI Type Synchronization (`FR-007`)
- `STORY-AQE-14`: Reusable `ApiBase` HTTP Helpers (`FR-008`)

**Stack técnico verificado:**
- HTTP Client: Playwright `APIRequestContext` (`@playwright/test ^1.51.0`)
- Schema Validator: `ajv ^8.17.1` + `ajv-formats ^3.0.1` + `yaml ^2.8.2`
- Type Codegen: `openapi-typescript ^7.13.0` (`cli/sync-openapi.ts`)

---

## Technical Decisions

### Decision 1: Validación Runtime con Ajv + Tipado Estático con `openapi-typescript`
- **Options considered:** A) Solo tipos TypeScript en compilación · B) Zod manual · C) OpenAPI YAML como fuente única → `openapi-typescript` (compile-time) + `Ajv` (runtime).
- **Chosen:** Opción C.
- **Reasoning:**
  - ✅ Cero duplicación manual entre especificación OpenAPI y validadores runtime (`< 5ms` por payload).
  - ✅ Detecta drift real del backend en ejecución aunque TypeScript compile localmente.
  - ❌ Trade-off: Requiere ejecutar `bun run api:sync` cuando cambia `openapi.yaml`.

### Decision 2: `APIRequestContext` Lazy en `ApiFixture` sin Browser
- **Options considered:** A) `fetch` nativo sin trazas Playwright · B) `APIRequestContext` dedicado en `ApiBase`.
- **Chosen:** Opción B.
- **Reasoning:**
  - ✅ Comparte runner, reportes Allure y paralelismo con Layer 1 sin coste de memoria de navegador.
  - ❌ Trade-off: Acopla el cliente HTTP de tests al ecosistema `@playwright/test`.

### Decision 3: Medición Percentil con Warmup Probes
- **Options considered:** A) Medir una única petición en frío · B) Ejecutar sondas de warmup previas al cálculo de `p95`/`p99`.
- **Chosen:** Opción B.
- **Reasoning:**
  - ✅ Evita falsos positivos por arranque en frío del servidor mock o funciones serverless.
  - ❌ Trade-off: Añade milisegundos extra por endpoint evaluado.

---

## Types & Type Safety

- `tests/schemas/openapi.yaml` genera `tests/schemas/api.types.ts` consumido vía `@schemas/api.types`.
- `ApiBase` registra telemetría tipada con `TimedResponseMeta` y opciones `RequestOptions`.

---

## Technical Architecture Diagrams

### 1. Arquitectura global — ACTUAL

```mermaid
flowchart TD
  SPEC["tests/schemas/openapi.yaml"]
  SYNC["cli/sync-openapi.ts - bun run api:sync"]
  TYPES["tests/schemas/api.types.ts"]
  BASE["Layer 2: ApiBase - Bearer auth + latencyLog"]
  DOMA["Layer 3: HealthApi"]
  DOMB["Layer 3: AuthApi"]
  FIX["Layer 4: ApiFixture - sin browser"]
  TESTS["tests/integration/*.test.ts - AQE-101..106"]

  SPEC --> SYNC
  SYNC --> TYPES
  SPEC -->|"compila esquemas Ajv"| BASE
  TYPES --> DOMA
  TYPES --> DOMB
  BASE --> DOMA
  BASE --> DOMB
  DOMA --> FIX
  DOMB --> FIX
  FIX --> TESTS
```

### 2. Cambios y adiciones (Hardening Fase 7 derivado de Shift-Left QA)

```mermaid
flowchart LR
  SYNC_SAFE["✏️ cli/sync-openapi.ts - escritura atomica tras validar YAML"]
  ERR_SCHEMA["✏️ tests/schemas/openapi.yaml - contrato uniforme 401/403"]
  SLA_CFG["✏️ config/variables.ts - soporte presupuesto SLA por entorno"]

  SYNC_SAFE -->|"protege"| ERR_SCHEMA
  SLA_CFG -->|"calibra"| ERR_SCHEMA
```

### 3. Arquitectura global — RESULTANTE

```mermaid
flowchart TD
  YAML["openapi.yaml - Contrato Maestro + Errores 401/403"]
  SAFE_GEN["sync-openapi.ts - Validacion previa a escritura"]
  TYPED["api.types.ts + Ajv Validator"]
  APIBASE["ApiBase - HTTP + Warmup + Percentiles p95/p99"]
  APIS["HealthApi y AuthApi - ATCs"]
  SUITE["Suite Integracion Layer 2"]

  YAML --> SAFE_GEN
  SAFE_GEN --> TYPED
  TYPED --> APIBASE
  APIBASE --> APIS
  APIS --> SUITE
```

### 4. Flujo paso a paso de la solución

```mermaid
flowchart TD
  START(["Inicio Test API"]) --> WARM["Ejecutar warmup probes si evalua SLA"]
  WARM --> REQ["ApiBase envia request con Bearer Token y mide latencia"]
  REQ --> STATUS{"¿HTTP Status esperado y JSON valido?"}
  STATUS -->|"no"| FAIL_HTTP["Fallar rapido con diagnostico de status/body"]
  STATUS -->|"si"| AJV{"¿Cumple JSON Schema en Ajv?"}
  AJV -->|"no"| FAIL_SCHEMA["Reportar propiedades faltantes o tipos invalidos"]
  AJV -->|"si"| SLA{"¿p95 <= API_SLA_P95_MS?"}
  SLA -->|"no"| FAIL_SLA["Fallar por violacion de presupuesto de latencia"]
  SLA -->|"si"| PASS(["Test API Aprobado"])
  FAIL_HTTP --> END(["Fin con fallo registrado en Allure"])
  FAIL_SCHEMA --> END
  FAIL_SLA --> END
```

**Resumen ASCII equivalente:**
```text
[openapi.yaml] --(api:sync)--> [api.types.ts]
      |                              |
      +---(Ajv <5ms)---+             v
                       v      [HealthApi / AuthApi]
                   [ApiBase] <-------+
                       |
        (Warmup -> HTTP -> Schema -> p95/p99 SLA)
                       |
                       v
         [tests/integration/*.test.ts]
```

---

## File Structure & Dependencies

- **Existentes (Baseline Fase 3):** `cli/sync-openapi.ts`, `tests/schemas/openapi.yaml`, `tests/schemas/api.types.ts`, `tests/components/api/{ApiBase,HealthApi,AuthApi}.ts`, `tests/components/ApiFixture.ts`, `tests/integration/{health,auth}.test.ts`.
- **Hardening Fase 7:** Validación atómica en `cli/sync-openapi.ts` y tests unitarios de utilidades de contrato/latencia en `tests/utils/`.
