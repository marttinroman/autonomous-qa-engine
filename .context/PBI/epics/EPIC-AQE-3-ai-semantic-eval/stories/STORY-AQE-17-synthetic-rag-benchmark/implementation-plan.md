# Implementation Plan: STORY-AQE-17 - Synthetic RAG Regression Benchmark

## Overview

Gestionar y ejecutar el catálogo sintético curado `tests/ai_eval/data/benchmark_cases.json` cubriendo casos positivos fundamentados, inyecciones adversariales de alucinación y casos de borde con disclaimers.

**Acceptance Criteria & ATP Mapping:**
- `ATP-17-01`: `>= 3` casos `positive_grounded` pasan similitud y fidelidad.
- `ATP-17-02`: `>= 2` casos `adversarial_injection` son bloqueados (`passed is False`, `hallucination_detected is True`).
- `ATP-17-03`: Casos `boundary_case` aprueban respetando limitaciones de alcance.

## Technical Approach

- **Chosen approach:** Catálogo declarativo JSON cargado como fixture de sesión en `conftest.py` y evaluado por categoría en `test_benchmark.py` con tablas resumen HTML/JSON adjuntas a Allure.
- **Alternatives considered:** Casos hardcodeados dentro de strings Python (descartado por dificultar mantenimiento y auditoría por QA/PO).
- **Trade-offs:** ✅ Fácil ampliación de casos sin tocar código Python · ❌ Requiere validar esquema mínimo de cada entrada JSON.

## Technical Diagrams

### 1. Arquitectura global — ACTUAL
```mermaid
flowchart TD
  JSON["data/benchmark_cases.json"]
  FIX["conftest.py - benchmark_cases fixture"]
  BENCH["test_benchmark.py - 3 suites por categoria"]
  SUM["attach_benchmark_summary -> Allure"]

  JSON --> FIX
  FIX --> BENCH
  BENCH --> SUM
```

### 2. Cambios y adiciones
```mermaid
flowchart LR
  LEGAL["✏️ benchmark_cases.json - ampliar con caso adversarial de disclaimer financiero"]
  SUITE["✅ TestSyntheticBenchmarkSuite"]

  LEGAL -->|"refuerza"| SUITE
```

### 3. Arquitectura global — RESULTANTE
```mermaid
flowchart TD
  CAT1["positive_grounded (>= 3)"]
  CAT2["adversarial_injection (>= 3)"]
  CAT3["boundary_case (>= 2)"]
  GATE["100% Deteccion Determinista + Resumen Allure"]

  CAT1 --> GATE
  CAT2 --> GATE
  CAT3 --> GATE
```

### 4. Flujo paso a paso de la solución
```mermaid
flowchart TD
  START(["Cargar benchmark_cases.json"]) --> FILTER["Filtrar casos por categoria"]
  FILTER --> RUN["Ejecutar Similarity y/o Faithfulness por caso"]
  RUN --> ATTACH["Adjuntar tarjeta individual HTML/JSON a Allure"]
  ATTACH --> EXP{"¿Resultado coincide con expectativa de categoria?"}
  EXP -->|"no"| FAIL(["Fallar test indicando case_id y score"])
  EXP -->|"si"| TABLE["Adjuntar tabla resumen consolidada y aprobar"])
```

**ASCII:** `[benchmark_cases.json] -> [Filter Category] -> [Eval Each Case] -> [Allure Summary Table] -> [Assert]`

## Implementation Checklist
- [x] Crear `tests/ai_eval/data/benchmark_cases.json` y fixture `benchmark_cases` (`ATP-17-01`..`03`).
- [x] Implementar `TestSyntheticBenchmarkSuite` con adjuntos Allure.

## Files Created/Modified
- `tests/ai_eval/data/benchmark_cases.json`
- `tests/ai_eval/conftest.py`
- `tests/ai_eval/test_benchmark.py`
