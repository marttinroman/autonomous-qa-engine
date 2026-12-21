# Implementation Plan: STORY-AQE-19 - Parallel 3-Layer GitHub Actions Workflow

## Overview

Orquestar en `.github/workflows/ci.yml` la ejecución paralela de las 3 capas en runners efímeros `ubuntu-latest` tras superar Gate 0, manteniendo el coste fijo en `$0` y el tiempo total `< 5 min`.

**Acceptance Criteria & ATP Mapping:**
- `ATP-19-01`: Gate 0 aprueba y dispara 5 jobs paralelos (3 browsers UI + API + AI).
- `ATP-19-02`: Un fallo en Gate 0 omite las capas downstream ahorrando minutos de runner.
- `ATP-19-03`: `workflow_dispatch` ejecuta el flujo completo y actualiza GitHub Pages.

## Technical Approach

- **Chosen approach:** Grafo DAG en GitHub Actions con `needs: [quality-gate-lint]` en las 3 capas y `needs: [layer1-web-ui, layer2-rest-api, layer3-ai-eval]` + `if: always()` en Gate 4.
- **Alternatives considered:** Workflows separados por archivo YAML (descartado por dificultar consolidar un único reporte Allure por commit).
- **Trade-offs:** ✅ Un solo run y reporte unificado · ❌ Requiere `timeout-minutes: 10` por job (`FR-013`).

## Technical Diagrams

### 1. Arquitectura global — ACTUAL
```mermaid
flowchart LR
  G0["quality-gate-lint"]
  L1["layer1-web-ui (x3)"]
  L2["layer2-rest-api"]
  L3["layer3-ai-eval"]
  G4["publish-testops-report"]

  G0 --> L1
  G0 --> L2
  G0 --> L3
  L1 --> G4
  L2 --> G4
  L3 --> G4
```

### 2. Cambios y adiciones
```mermaid
flowchart LR
  TMO["✏️ ci.yml - declarar timeout-minutes: 10 en cada job"]
  DAG["✅ DAG paralelo de 4 etapas"]

  TMO -->|"protege cuota en"| DAG
```

### 3. Arquitectura global — RESULTANTE
```mermaid
flowchart TD
  EVENT(["push / PR / schedule / dispatch"])
  GATE0["Gate 0 (timeout 10m)"]
  PARALLEL["5 Jobs Paralelos L1/L2/L3 (timeout 10m)"]
  REPORT["Gate 4 Showcase (timeout 10m)"]

  EVENT --> GATE0
  GATE0 --> PARALLEL
  PARALLEL --> REPORT
```

### 4. Flujo paso a paso de la solución
```mermaid
flowchart TD
  START(["Trigger Workflow"]) --> G0{"¿Pasa Gate 0?"}
  G0 -->|"no"| STOP(["Abortar capas 1-3 y fallar rapido"])
  G0 -->|"si"| PAR["Correr L1 (3 browsers), L2 API y L3 AI en paralelo"]
  PAR --> G4["Ejecutar Gate 4 (if: always) para consolidar resultados"]
  G4 --> END(["Fin del Pipeline < 5 min"])
```

**ASCII:** `[Trigger] -> [Gate 0] --(pass)--> [L1x3 | L2 | L3] -> [Gate 4 Report]`

## Implementation Checklist
- [x] Implementar DAG completo de 4 etapas en `.github/workflows/ci.yml` (`ATP-19-01`..`03`).
- [ ] Hardening Fase 7: Añadir `timeout-minutes: 10` explícito en todos los jobs (`FR-013`).

## Files Created/Modified
- `.github/workflows/ci.yml`
