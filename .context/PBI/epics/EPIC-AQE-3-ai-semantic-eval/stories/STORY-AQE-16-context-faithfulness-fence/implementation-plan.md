# Implementation Plan: STORY-AQE-16 - Context Faithfulness Fence

## Overview

Detectar y bloquear alucinaciones descomponiendo la respuesta generada en afirmaciones atómicas y verificando el soporte factual de cada claim frente a los fragmentos de contexto recuperados (`ContextFaithfulnessEvaluator`).

**Acceptance Criteria & ATP Mapping:**
- `ATP-16-01`: Respuestas fundamentadas obtienen `1.0` y `hallucination_detected is False` en `< 50ms`.
- `ATP-16-02`: Afirmaciones fabricadas se aíslan en `hallucinated_claims` y reprueban el umbral (`< 0.85`).
- `ATP-16-03`: `assert_faithfulness` lanza `AssertionError` (`Context Faithfulness Gate Breached`).
- `ATP-16-04`: Segmentación limpia de párrafos y listas con viñetas.

## Technical Approach

- **Chosen approach:** `extract_claims` divide por saltos de línea, viñetas y puntuación oracional; cada claim se contrasta por cobertura de entidades/números/tokens clave contra los chunks recuperados, calculando `supported / total`.
- **Alternatives considered:** Comparar longitud o keywords globales sin segmentar claims (descartado porque diluye 1 frase alucinada dentro de 5 frases ciertas).
- **Trade-offs:** ✅ Diagnóstico accionable frase por frase · ❌ Requiere que las cifras/hechos clave estén explícitos en el contexto.

## Technical Diagrams

### 1. Arquitectura global — ACTUAL
```mermaid
flowchart TD
  IN["Respuesta Generada + Chunks de Contexto"]
  SEG["extract_claims - Segmentador Proposicional"]
  ENT["Verificador de Entailment por Claim"]
  RES["FaithfulnessResult - supported y hallucinated_claims"]

  IN --> SEG
  SEG --> ENT
  ENT --> RES
```

### 2. Cambios y adiciones
```mermaid
flowchart LR
  ALLURE["✅ attach_faithfulness_report - resalta alucinaciones en rojo"]
  RES2["✅ FaithfulnessResult"]

  ALLURE -->|"visualiza"| RES2
```

### 3. Arquitectura global — RESULTANTE
```mermaid
flowchart TD
  CLAIMS["Lista de Claims Atomicos"]
  MATCH["Grounding Engine contra Context Chunks"]
  DIFF["FaithfulnessResult + Visual Claim Diff en Allure"]

  CLAIMS --> MATCH
  MATCH --> DIFF
```

### 4. Flujo paso a paso de la solución
```mermaid
flowchart TD
  START(["compute_faithfulness(answer, context)"]) --> SPLIT["Segmentar respuesta en claims atomicos"]
  SPLIT --> EACH["Evaluar soporte de cada claim contra context chunks"]
  EACH --> CLASS{"¿Claim soportado?"}
  CLASS -->|"si"| ADD_OK["Agregar a supported_claims"]
  CLASS -->|"no"| ADD_BAD["Agregar a hallucinated_claims"]
  ADD_OK --> RATIO["Calcular score = supported / total"]
  ADD_BAD --> RATIO
  RATIO --> GATE{"¿score >= threshold?"}
  GATE -->|"si"| PASS(["Grounded: passed True"])
  GATE -->|"no"| BLOCK(["Hallucination Detected: passed False"])
```

**ASCII:** `[Answer] -> [Extract Claims] -> [Verify vs Context] -> [Supported / Hallucinated] -> [Gate >= 0.85]`

## Implementation Checklist
- [x] Implementar `ContextFaithfulnessEvaluator` y `FaithfulnessResult` (`ATP-16-01`..`04`).
- [x] Validar detección y aislamiento en `tests/ai_eval/test_faithfulness.py`.

## Files Created/Modified
- `tests/ai_eval/evaluators/faithfulness.py`
- `tests/ai_eval/test_faithfulness.py`
