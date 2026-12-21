# Implementation Plan: STORY-AQE-12 - Percentile Latency SLA Budgets

## Overview

Imponer presupuestos de latencia percentil configurables (`API_SLA_P95_MS=500`, `API_SLA_P99_MS=1000`) con sondas de warmup previas para detectar regresiones de rendimiento sin falsas alarmas por arranque en frío.

**Acceptance Criteria & ATP Mapping:**
- `ATP-12-01`: Endpoints sanos por debajo de `500ms` p95 aprueban el SLA.
- `ATP-12-02`: Picos superiores a `API_SLA_P95_MS` fallan reportando latencia medida vs. presupuesto.
- `ATP-12-03`: Sobrescritura limpia mediante variables de entorno.

## Technical Approach

- **Chosen approach:** Medición de alta resolución (`performance.now()`) en `ApiBase`, descartando iteraciones de warmup y calculando percentiles `p95`/`p99` ordenados.
- **Alternatives considered:** Promedio aritmético simple (descartado porque oculta colas lentas p95/p99).
- **Trade-offs:** ✅ Detecta degradaciones reales de cola · ❌ Requiere múltiples muestras por medición SLA.

## Technical Diagrams

### 1. Arquitectura global — ACTUAL
```mermaid
flowchart TD
  CFG["config.slaP95Ms / config.slaP99Ms"]
  TIMER["ApiBase - performance.now() + latencyLog"]
  PROBE["HealthApi SLA Probe - AQE-102"]

  CFG --> PROBE
  TIMER --> PROBE
```

### 2. Cambios y adiciones
```mermaid
flowchart LR
  PCT_TEST["✏️ tests/utils/ - test unitario de calculo p95/p99 y brecha SLA"]
  TIMER2["✅ ApiBase latency tracker"]

  PCT_TEST -->|"verifica"| TIMER2
```

### 3. Arquitectura global — RESULTANTE
```mermaid
flowchart TD
  WARM["Warmup Probes (descartadas)"]
  SAMPLES["Muestras cronometradas en ms"]
  CALC["Calculador Percentil p95 / p99"]
  GATE["SLA Budget Gate"]

  WARM --> SAMPLES
  SAMPLES --> CALC
  CALC --> GATE
```

### 4. Flujo paso a paso de la solución
```mermaid
flowchart TD
  START(["Iniciar Probe SLA"]) --> W["Ejecutar N peticiones de warmup"]
  W --> LOOP["Ejecutar M peticiones midiendo duracion en ms"]
  LOOP --> SORT["Ordenar muestras y calcular p95 y p99"]
  SORT --> CMP{"¿p95 <= slaP95Ms y p99 <= slaP99Ms?"}
  CMP -->|"si"| PASS(["SLA Cumplido"])
  CMP -->|"no"| FAIL(["Fallar informando p95/p99 medido vs limite"])
```

**ASCII:** `[Warmup x3] -> [Timed Samples] -> [Sort & Compute p95/p99] -> [Assert <= Budget]`

## Implementation Checklist
- [x] Configurar `slaP95Ms` y `slaP99Ms` en `config/variables.ts` (`ATP-12-03`).
- [x] Registrar tiempos por request en `ApiBase` y validar SLA en `tests/integration/health.test.ts` (`ATP-12-01`, `ATP-12-02`).

## Files Created/Modified
- `config/variables.ts`
- `tests/components/api/{ApiBase,HealthApi}.ts`
- `tests/integration/health.test.ts`
