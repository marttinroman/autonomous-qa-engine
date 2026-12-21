# Implementation Plan: STORY-AQE-14 - Reusable ApiBase HTTP Helpers

## Overview

Centralizar en `ApiBase` las primitivas HTTP (`get`, `post`, `put`, `delete`), inyección automática de `Authorization: Bearer`, resolución de `baseURL`, registro de latencias y manejo explícito de errores 5xx o cuerpos no-JSON.

**Acceptance Criteria & ATP Mapping:**
- `ATP-14-01`: Peticiones autenticadas inyectan Bearer token y devuelven JSON tipado + latencia.
- `ATP-14-02`: Rutas protegidas sin token o con token inválido devuelven `401` manejado limpiamente.
- `ATP-14-03`: Cuerpos no-JSON exponen error legible en vez de crash opaco de `JSON.parse`.

## Technical Approach

- **Chosen approach:** `ApiBase` extiende `TestContext`, inicializa perezosamente `APIRequestContext` (`getOrInitRequest`), envuelve cada verbo HTTP midiendo tiempo y parsea JSON de forma defensiva.
- **Alternatives considered:** Llamar a `request.get/post` directamente en cada spec (descartado por duplicar headers, medición y parseo).
- **Trade-offs:** ✅ Clientes de dominio (`AuthApi`, `HealthApi`) ultracompactos · ❌ Toda nueva opción HTTP debe exponerse en `RequestOptions`.

## Technical Diagrams

### 1. Arquitectura global — ACTUAL
```mermaid
flowchart TD
  CTX["TestContext"]
  BASE["ApiBase - get/post/put/delete + Bearer + timing"]
  AUTH["AuthApi"]
  HLTH["HealthApi"]

  CTX --> BASE
  BASE --> AUTH
  BASE --> HLTH
```

### 2. Cambios y adiciones
```mermaid
flowchart LR
  PARSE["✅ Parseo JSON defensivo con mensaje diagnostico claro (ATP-14-03)"]
  BASE2["✅ ApiBase.ts"]

  PARSE -->|"integrado en"| BASE2
```

### 3. Arquitectura global — RESULTANTE
```mermaid
flowchart TD
  OPTS["RequestOptions + AuthToken State"]
  DISPATCH["ApiBase HTTP Dispatcher"]
  RESP["ApiResponse<T>: status + headers + body + durationMs"]

  OPTS --> DISPATCH
  DISPATCH --> RESP
```

### 4. Flujo paso a paso de la solución
```mermaid
flowchart TD
  START(["Llamada HTTP en Domain Api"]) --> HDR["Construir headers + Authorization Bearer si existe token"]
  HDR --> SEND["Enviar request con APIRequestContext y medir duracion"]
  SEND --> IS5XX{"¿Status >= 500 inesperado?"}
  IS5XX -->|"si"| ERR5["Fallar rapido con status y extracto de respuesta"]
  IS5XX -->|"no"| JSON{"¿Payload es JSON valido?"}
  JSON -->|"si"| RET(["Retornar respuesta tipada y latencia"])
  JSON -->|"no"| ERRJ(["Lanzar error legible de contenido no-JSON"])
```

**ASCII:** `[Domain Api] -> [ApiBase: Auth Header + Timer] -> [HTTP Call] -> [Safe JSON Parse] -> [Typed Response]`

## Implementation Checklist
- [x] Implementar gestión de token, resolución de URLs, timing y verbos HTTP en `ApiBase.ts` (`ATP-14-01`..`03`).
- [x] Implementar `AuthApi.ts` y `HealthApi.ts` sobre `ApiBase`.

## Files Created/Modified
- `tests/components/api/ApiBase.ts`
- `tests/components/api/{AuthApi,HealthApi}.ts`
