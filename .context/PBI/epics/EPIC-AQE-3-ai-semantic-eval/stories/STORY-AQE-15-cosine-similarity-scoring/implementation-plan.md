# Implementation Plan: STORY-AQE-15 - Vector Cosine Similarity Scoring

## Overview

Calcular la similitud semántica calibrada `[0.0, 1.0]` entre respuestas generadas y *ground truth* en `< 50ms` mediante `CosineSimilarityEvaluator`.

**Acceptance Criteria & ATP Mapping:**
- `ATP-15-01`: Textos idénticos obtienen `1.0` en `< 50ms`.
- `ATP-15-02`: Paráfrasis del dominio superan el umbral (`>= 0.60` / `0.80`).
- `ATP-15-03` / `ATP-15-04`: Textos inconexos reprueban y `assert_similarity` lanza `AssertionError`.
- `ATP-15-05`: Manejo seguro de cadenas vacías (`""` vs texto → `0.0`; `""` vs `""` → `1.0`).

## Technical Approach

- **Chosen approach:** Combinación ponderada de similitud coseno TF-IDF / tokens normalizados (filtrando `STOP_WORDS`), alineación léxica difusa y solapamiento de n-gramas de caracteres, devolviendo `SimilarityResult` inmutable.
- **Alternatives considered:** Descarga de `sentence-transformers` en runtime CI (descartado por añadir > 1 GB y > 30s de arranque en frío).
- **Trade-offs:** ✅ Latencia `< 5ms` y cero descargas de red · ❌ Menor captura de relaciones semánticas sin ningún anclaje léxico/estructural.

## Technical Diagrams

### 1. Arquitectura global — ACTUAL
```mermaid
flowchart TD
  IN["Texto Generado + Ground Truth + Threshold"]
  EVAL["CosineSimilarityEvaluator - similarity.py"]
  RES["SimilarityResult: score, passed, duration_ms"]
  TST["test_similarity.py"]

  IN --> EVAL
  EVAL --> RES
  RES --> TST
```

### 2. Cambios y adiciones
```mermaid
flowchart LR
  REP["✅ Integracion con attach_similarity_report para Allure"]
  TST2["✅ test_similarity.py"]

  REP -->|"enriquece"| TST2
```

### 3. Arquitectura global — RESULTANTE
```mermaid
flowchart TD
  NORM["Tokenizacion + Filtro Stop-Words + N-Grams"]
  COS["Calculo Coseno Calibrado [0.0, 1.0]"]
  OUT["SimilarityResult + Tarjeta HTML Allure"]

  NORM --> COS
  COS --> OUT
```

### 4. Flujo paso a paso de la solución
```mermaid
flowchart TD
  START(["compute_similarity(gen, ref)"]) --> EMPTY{"¿Alguna cadena esta vacia?"}
  EMPTY -->|"ambas vacias"| BOTH1(["Retornar score 1.0, passed True"])
  EMPTY -->|"solo una vacia"| ONE0(["Retornar score 0.0, passed False"])
  EMPTY -->|"ninguna vacia"| VEC["Vectorizar tokens y n-gramas y medir coseno"]
  VEC --> CMP{"¿score >= threshold?"}
  CMP -->|"si"| PASS(["Retornar passed True"])
  CMP -->|"no"| FAIL(["Retornar passed False / AssertionError en assert_similarity"])
```

**ASCII:** `[gen, ref] -> [Empty Guard] -> [Token/N-Gram Vectors] -> [Cosine Score] -> [Threshold Gate]`

## Implementation Checklist
- [x] Implementar `CosineSimilarityEvaluator` y `SimilarityResult` (`ATP-15-01`..`05`).
- [x] Cubrir los 5 escenarios en `tests/ai_eval/test_similarity.py`.

## Files Created/Modified
- `tests/ai_eval/evaluators/similarity.py`
- `tests/ai_eval/test_similarity.py`
