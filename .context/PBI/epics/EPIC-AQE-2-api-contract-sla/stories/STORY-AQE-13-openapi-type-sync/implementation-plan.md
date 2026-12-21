# Implementation Plan: STORY-AQE-13 - OpenAPI Type Synchronization

## Overview

Automatizar la generación de definiciones TypeScript (`tests/schemas/api.types.ts`) desde especificaciones OpenAPI (`openapi.yaml` local, URL o GitHub) mediante `bun run api:sync`, preservando el archivo previo ante especificaciones inválidas.

**Acceptance Criteria & ATP Mapping:**
- `ATP-13-01`: `bun run api:sync` genera `api.types.ts` válido con exit code `0`.
- `ATP-13-02`: Un YAML/JSON OpenAPI corrupto aborta con código distinto de cero sin sobrescribir `api.types.ts`.

## Technical Approach

- **Chosen approach:** Script CLI en Bun (`cli/sync-openapi.ts`) que valida estructura OpenAPI (`openapi` / `swagger` + `paths`) y genera tipos en archivo temporal o memoria antes de escribir `tests/schemas/api.types.ts`.
- **Alternatives considered:** Mantener interfaces TypeScript a mano (descartado por deriva respecto al contrato real).
- **Trade-offs:** ✅ Tipado 100% fiel al contrato · ❌ Dependencia de `openapi-typescript` en devDependencies.

## Technical Diagrams

### 1. Arquitectura global — ACTUAL
```mermaid
flowchart TD
  SRC["Fuente OpenAPI: Local / URL / GitHub"]
  CLI["cli/sync-openapi.ts"]
  OAT["openapi-typescript CLI"]
  OUT["tests/schemas/api.types.ts"]

  SRC --> CLI
  CLI --> OAT
  OAT --> OUT
```

### 2. Cambios y adiciones
```mermaid
flowchart LR
  ATOMIC["✏️ cli/sync-openapi.ts - generar en archivo temporal y mover atomicamente solo si exito"]
  OUT2["✅ tests/schemas/api.types.ts"]

  ATOMIC -->|"protege contra corrupcion"| OUT2
```

### 3. Arquitectura global — RESULTANTE
```mermaid
flowchart TD
  SPEC["openapi.yaml"]
  VAL["Validacion Sintactica + estructural"]
  TMP["Generacion en api.types.ts.tmp"]
  FINAL["Reemplazo atomico de api.types.ts"]

  SPEC --> VAL
  VAL --> TMP
  TMP --> FINAL
```

### 4. Flujo paso a paso de la solución
```mermaid
flowchart TD
  START(["bun run api:sync"]) --> READ["Leer archivo o descargar OpenAPI spec"]
  READ --> PARSE{"¿YAML/JSON valido con campo openapi y paths?"}
  PARSE -->|"no"| ABORT["Conservar api.types.ts actual y salir con exit 1"]
  PARSE -->|"si"| GEN["Ejecutar openapi-typescript hacia archivo temporal"]
  GEN --> OK{"¿Generacion exitosa?"}
  OK -->|"no"| ABORT
  OK -->|"si"| MOVE["Mover temporal a tests/schemas/api.types.ts y salir 0"]
```

**ASCII:** `[openapi.yaml] -> [Validate Spec] -> [Gen .tmp] --(ok)--> [Atomic Rename api.types.ts]`

## Implementation Checklist
- [x] Implementar `cli/sync-openapi.ts` y comando `api:sync` en `package.json` (`ATP-13-01`).
- [ ] Hardening Fase 7: Asegurar generación atómica vía archivo `.tmp` para blindar `ATP-13-02`.

## Files Created/Modified
- `cli/sync-openapi.ts`
- `tests/schemas/api.types.ts`
- `package.json`
