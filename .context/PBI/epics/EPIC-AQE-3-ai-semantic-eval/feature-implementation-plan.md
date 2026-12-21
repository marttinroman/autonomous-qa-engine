# Feature Implementation Plan: EPIC-AQE-3 - Layer 3: AI Semantic Evaluation & RAG Faithfulness Harness

## Overview

Implementa el arnés **Layer 3 (AI Semantic Evaluation & RAG Faithfulness)** en Python 3.11+ / Pytest para cuantificar similitud semántica (`>= 0.80`), verificar fidelidad factual por descomposición de claims atómicos (`>= 0.85`), evaluar un catálogo sintético de regresión (casos positivos, adversariales y de borde) y emitir adjuntos visuales HTML/JSON a Allure en `< 50ms` por par y con **$0 en llamadas a APIs externas**.

**Alcance:**
- `STORY-AQE-15`: Vector Cosine Similarity Scoring (`FR-009`)
- `STORY-AQE-16`: Context Faithfulness Fence (`FR-010`)
- `STORY-AQE-17`: Synthetic RAG Regression Benchmark (`FR-011`)
- `STORY-AQE-18`: Configurable Semantic Thresholds (`FR-012`)

**Stack técnico verificado:**
- Lenguaje & Runner: `Python 3.11+`, `pytest >= 8.0.0`
- Librerías científicas/config: `numpy >= 1.26.0`, `scikit-learn >= 1.4.0`, `python-dotenv >= 1.0.0`
- Reporting: `allure-pytest >= 2.13.0` (`tests/ai_eval/evaluators/reporting.py`)

---

## Technical Decisions

### Decision 1: Motor Semántico Determinista Local vs. LLM-as-a-Judge Externo en CI
- **Options considered:** A) Llamar a OpenAI/Gemini en cada PR · B) Descargar modelos Torch pesados (> 1 GB) en cada job · C) Evaluador híbrido ligero determinista local (alineación léxica + n-gramas sublineales + descomposición proposicional) con soporte extensible.
- **Chosen:** Opción C.
- **Reasoning:**
  - ✅ Ejecución completa de la suite en `~0.17s` (`< 15ms` por par), 100% determinista (`0%` flakiness) y `$0` coste variable.
  - ✅ No requiere secretos externos para validar PRs de forks o repos públicos.
  - ❌ Trade-off: Menor sensibilidad a sinónimos abstractos profundos frente a embeddings densos de 1536 dimensiones.

### Decision 2: Descomposición en Claims Atómicos para Context Faithfulness
- **Options considered:** A) Similitud global respuesta-contexto · B) Segmentación en afirmaciones atómicas verificando soporte individual por claim.
- **Chosen:** Opción B (`ContextFaithfulnessEvaluator`).
- **Reasoning:**
  - ✅ Aísla exactamente cuál frase fue alucinada (`hallucinated_claims`) aunque el resto del párrafo sea verídico.
  - ❌ Trade-off: Oraciones compuestas muy largas requieren reglas limpias de segmentación.

### Decision 3: Umbrales Validados en Rango Estricto `(0.0, 1.0]`
- **Options considered:** A) Aceptar cualquier float · B) Validar `0.0 < threshold <= 1.0` al inicializar el evaluador.
- **Chosen:** Opción B.
- **Reasoning:**
  - ✅ Impide desactivar accidentalmente la compuerta de calidad con `0` o romperla con valores `> 1` (ej. `85` en vez de `0.85`).
  - ❌ Trade-off: Falla inmediatamente en arranque si `.env` está mal configurado (comportamiento deseado *fail-fast*).

---

## Types & Type Safety

- Dataclasses inmutables (`@dataclass(frozen=True)`) con type hints estrictos (`from __future__ import annotations`): `SimilarityResult` y `FaithfulnessResult`.

---

## Technical Architecture Diagrams

### 1. Arquitectura global — ACTUAL

```mermaid
flowchart TD
  ENV[".env / CI env - AI_SIMILARITY_THRESHOLD y AI_FAITHFULNESS_THRESHOLD"]
  CONF["tests/ai_eval/conftest.py - session fixtures"]
  DATA["tests/ai_eval/data/benchmark_cases.json"]
  SIM["evaluators/similarity.py - CosineSimilarityEvaluator"]
  FAITH["evaluators/faithfulness.py - ContextFaithfulnessEvaluator"]
  REP["evaluators/reporting.py - HTML y JSON Allure"]
  SUITES["test_similarity.py + test_faithfulness.py + test_benchmark.py"]

  ENV --> CONF
  DATA --> CONF
  CONF --> SIM
  CONF --> FAITH
  SIM --> SUITES
  FAITH --> SUITES
  REP --> SUITES
```

### 2. Cambios y adiciones (Hardening Fase 7 derivado de Shift-Left QA)

```mermaid
flowchart LR
  TST_CFG["🆕 tests/ai_eval/test_thresholds_and_reporting.py - tests ValueError y escape XSS"]
  DATA_EXP["✏️ benchmark_cases.json - casos adicionales de disclaimers legales/financieros"]

  TST_CFG -->|"valida"| DATA_EXP
```

### 3. Arquitectura global — RESULTANTE

```mermaid
flowchart TD
  CAT["Catalogo Benchmark JSON Ampliado"]
  EVALS["Similarity + Faithfulness Evaluators con validacion (0.0, 1.0]"]
  ALLURE_REP["Reporting HTML Escapado + JSON Metrics"]
  PYTEST["Suite Pytest Layer 3 + Cobertura XSS y Thresholds"]

  CAT --> EVALS
  EVALS --> ALLURE_REP
  ALLURE_REP --> PYTEST
```

### 4. Flujo paso a paso de la solución

```mermaid
flowchart TD
  START(["Inicio Evaluacion Layer 3"]) --> LOAD["Cargar umbrales env y caso de prueba"]
  LOAD --> VALID{"¿Umbrales en (0.0, 1.0]?"}
  VALID -->|"no"| ERR_VAL["Lanzar ValueError inmediato"]
  VALID -->|"si"| SCORE_SIM["Calcular SimilarityResult (< 15ms)"]
  SCORE_SIM --> CLAIMS["Extraer claims atomicos y verificar soporte en contexto"]
  CLAIMS --> ATTACH["Adjuntar tarjeta HTML escapada y JSON a Allure"]
  ATTACH --> GATE{"¿Cumple expectativa de categoria?"}
  GATE -->|"positivo pasa / adversarial bloquea"| OK(["Caso Validado"])
  GATE -->|"brecha o falso negativo"| FAIL(["Fallo de Quality Gate con claims aislados"])
  ERR_VAL --> FAIL
```

**Resumen ASCII equivalente:**
```text
[benchmark_cases.json] + [ENV Thresholds]
              |
              v
   [conftest.py Session Fixtures]
       /                    \
      v                      v
[CosineSimilarity]   [ContextFaithfulness]
      \                      /
       v                    v
  [reporting.py -> Allure HTML/JSON]
              |
              v
     [Pytest Gate Exit 0/1]
```

---

## File Structure & Dependencies

- **Existentes (Baseline Fase 3 + Fase 4):** `tests/ai_eval/conftest.py`, `tests/ai_eval/data/benchmark_cases.json`, `tests/ai_eval/evaluators/{__init__,similarity,faithfulness,reporting}.py`, `tests/ai_eval/{test_similarity,test_faithfulness,test_benchmark}.py`.
- **Hardening Fase 7:** Tests explícitos de validación de rangos de umbral (`ATP-18-03`) y sanitización HTML/XSS (`ATP-25-03`).
