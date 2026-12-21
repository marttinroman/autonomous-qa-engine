# Implementation Plan: STORY-AQE-11 - Strict JSON Schema Validation

## Overview

Validar en tiempo de ejecución todos los payloads críticos de la API (`AQE-101`–`AQE-106`) contra los esquemas de `tests/schemas/openapi.yaml` utilizando `Ajv` + `ajv-formats` en `< 5ms`.

**Acceptance Criteria & ATP Mapping:**
- `ATP-11-01`: Respuestas válidas de `/health` y `/auth` pasan en `< 5ms`.
- `ATP-11-02`: Campos obligatorios faltantes o renombrados fallan con detalle exacto.
- `ATP-11-03`: Discrepancias de tipos primitivos o formatos fallan inmediatamente.

## Technical Approach

- **Chosen approach:** Cargar y cachear en memoria los esquemas compilados de `openapi.yaml` con `Ajv({ allErrors: true, strict: false })` + `addFormats(ajv)` en un validador reutilizable.
- **Alternatives considered:** Recompilar el esquema YAML en cada petición (descartado por overhead innecesario).
- **Trade-offs:** ✅ Overhead `< 1ms` tras compilación inicial · ❌ Requiere mantener `openapi.yaml` sincronizado con los endpoints reales.

## Technical Diagrams

### 1. Arquitectura global — ACTUAL
```mermaid
flowchart TD
  YAML["tests/schemas/openapi.yaml"]
  VAL["Contract Validator - Ajv + ajv-formats"]
  APIS["HealthApi y AuthApi"]
  SPECS["tests/integration/health.test.ts y auth.test.ts"]

  YAML --> VAL
  VAL --> APIS
  APIS --> SPECS
```

### 2. Cambios y adiciones
```mermaid
flowchart LR
  UNIT["✏️ tests/utils/ - tests unitarios negativos de drift de esquema (ATP-11-02/03)"]
  VAL2["✅ Validador Ajv cacheado"]

  UNIT -->|"verifica"| VAL2
```

### 3. Arquitectura global — RESULTANTE
```mermaid
flowchart TD
  SCHEMA["OpenAPI Component Schemas"]
  CACHE["Compiled Ajv Validators (< 5ms)"]
  DIAG["Reporte detallado de path + keyword + mensaje"]

  SCHEMA --> CACHE
  CACHE --> DIAG
```

### 4. Flujo paso a paso de la solución
```mermaid
flowchart TD
  START(["Recibir JSON Payload"]) --> GETV["Obtener validador Ajv compilado por schemaName"]
  GETV --> RUN{"¿validate(payload) es true?"}
  RUN -->|"si"| OK(["Contrato Valido"])
  RUN -->|"no"| FMT["Formatear lista de errores instancePath + message"]
  FMT --> ERR(["Lanzar Error de Violacion de Contrato"])
```

**ASCII:** `[JSON Body] -> [Cached Ajv Validator] --(invalid)--> [Formatted Schema Drift Error]`

## Implementation Checklist
- [x] Definir esquemas completos en `tests/schemas/openapi.yaml` (`ATP-11-01`).
- [x] Integrar validación Ajv en `HealthApi` y `AuthApi` (`AQE-101`–`AQE-106`).
- [x] Verificar casos negativos de drift en tests unitarios/integración (`ATP-11-02`, `ATP-11-03`).

## Files Created/Modified
- `tests/schemas/openapi.yaml`
- `tests/utils/` (utilidades de validación de contratos)
- `tests/integration/{health,auth}.test.ts`
