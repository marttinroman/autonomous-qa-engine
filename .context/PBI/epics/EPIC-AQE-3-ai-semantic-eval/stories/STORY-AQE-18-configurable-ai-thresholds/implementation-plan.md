# Implementation Plan: STORY-AQE-18 - Configurable Semantic Thresholds

## Overview

Permitir parametrizar `AI_SIMILARITY_THRESHOLD` (default `0.80`) y `AI_FAITHFULNESS_THRESHOLD` (default `0.85`) vía variables de entorno o `.env`, validando estrictamente el rango `(0.0, 1.0]`.

**Acceptance Criteria & ATP Mapping:**
- `ATP-18-01`: Sin variables de entorno aplica `0.80` y `0.85`.
- `ATP-18-02`: Valores válidos en `(0.0, 1.0]` sobrescriben el umbral activo.
- `ATP-18-03`: Valores fuera de rango (`0.0`, negativos o `> 1.0`) lanzan `ValueError` inmediato.

## Technical Approach

- **Chosen approach:** `conftest.py` carga `.env` con `python-dotenv`, y los constructores de `CosineSimilarityEvaluator` y `ContextFaithfulnessEvaluator` leen `os.getenv` validando `0.0 < threshold <= 1.0`.
- **Alternatives considered:** Clamping silencioso al rango `[0, 1]` (descartado porque ocultaría errores como configurar `85` en lugar de `0.85`).
- **Trade-offs:** ✅ Fail-fast seguro · ❌ Requiere formato decimal explícito.

## Technical Diagrams

### 1. Arquitectura global — ACTUAL
```mermaid
flowchart TD
  DOTENV[".env / process env"]
  INIT["__init__ en Similarity y Faithfulness Evaluators"]
  CHECK["Validacion 0.0 < threshold <= 1.0"]

  DOTENV --> INIT
  INIT --> CHECK
```

### 2. Cambios y adiciones
```mermaid
flowchart LR
  UT["🆕 tests/ai_eval/test_thresholds_and_reporting.py - tests explicitos ATP-18-01..03"]
  INIT2["✅ Validacion ValueError en constructores"]

  UT -->|"verifica"| INIT2
```

### 3. Arquitectura global — RESULTANTE
```mermaid
flowchart TD
  ENV_IN["AI_SIMILARITY_THRESHOLD / AI_FAITHFULNESS_THRESHOLD"]
  GUARD["Range Guard (0.0, 1.0]"]
  TEST_COV["Unit Tests de Defaults, Overrides y ValueError"]

  ENV_IN --> GUARD
  GUARD --> TEST_COV
```

### 4. Flujo paso a paso de la solución
```mermaid
flowchart TD
  START(["Instanciar Evaluador"]) --> ARG{"¿Se paso default_threshold explicito?"}
  ARG -->|"si"| PARSE["Convertir argumento a float"]
  ARG -->|"no"| READENV["Leer os.getenv con fallback 0.80 / 0.85"]
  PARSE --> RANGE{"¿0.0 < valor <= 1.0?"}
  READENV --> RANGE
  RANGE -->|"si"| OK(["Asignar self.default_threshold"])
  RANGE -->|"no"| ERR(["Lanzar ValueError descriptivo"])
```

**ASCII:** `[ENV / Arg] -> [Float Parse] -> [0.0 < x <= 1.0 ?] --(no)--> [ValueError]`

## Implementation Checklist
- [x] Implementar lectura `os.getenv` y validación `(0.0, 1.0]` en ambos evaluadores (`ATP-18-01`..`03`).
- [ ] Hardening Fase 7: Añadir tests unitarios dedicados para `ATP-18-01`, `ATP-18-02` y `ATP-18-03` con `monkeypatch.setenv`.

## Files Created/Modified
- `tests/ai_eval/conftest.py`
- `tests/ai_eval/evaluators/{similarity,faithfulness}.py`
- `tests/ai_eval/test_thresholds_and_reporting.py` (Fase 7 hardening)
