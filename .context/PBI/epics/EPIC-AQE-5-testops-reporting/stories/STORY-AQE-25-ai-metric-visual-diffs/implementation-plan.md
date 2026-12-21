# Implementation Plan: STORY-AQE-25 - Visual AI Metric Diffs in Allure

## Overview

Emitir tarjetas HTML visuales (barras de progreso, marcador de umbral, *ground truth* vs. generado, claims soportados en verde y alucinados en rojo) y payloads JSON estructurados desde Layer 3 hacia Allure, escapando todo texto dinámico contra XSS.

**Acceptance Criteria & ATP Mapping:**
- `ATP-25-01`: `pytest tests/ai_eval` genera adjuntos HTML y JSON en Allure (`17 HTML + 17 JSON` actuales).
- `ATP-25-02`: Casos adversariales muestran badge `HALLUCINATION DETECTED` y lista roja de claims.
- `ATP-25-03`: Etiquetas `<script>` o HTML malicioso en prompts/respuestas quedan neutralizadas por `html.escape()`.

## Technical Approach

- **Chosen approach:** Módulo dedicado `tests/ai_eval/evaluators/reporting.py` con `attach_similarity_report`, `attach_faithfulness_report` y `attach_benchmark_summary` usando `allure.attach` y `html.escape`.
- **Alternatives considered:** Plugins externos pesados de gráficos o imágenes PNG renderizadas con `matplotlib` (descartado por lentitud y peso de dependencias).
- **Trade-offs:** ✅ Renderizado vectorial instantáneo (`< 1ms`) y legible en cualquier navegador · ❌ Estilos inline CSS deben mantenerse autocontenidos.

## Technical Diagrams

### 1. Arquitectura global — ACTUAL
```mermaid
flowchart TD
  RES["SimilarityResult / FaithfulnessResult"]
  REP["evaluators/reporting.py - html.escape + CSS cards"]
  ALL["allure.attach (HTML + JSON)"]

  RES --> REP
  REP --> ALL
```

### 2. Cambios y adiciones
```mermaid
flowchart LR
  SEC_TST["🆕 tests/ai_eval/test_thresholds_and_reporting.py - test unitario XSS (ATP-25-03)"]
  REP2["✅ reporting.py"]

  SEC_TST -->|"verifica escape HTML en"| REP2
```

### 3. Arquitectura global — RESULTANTE
```mermaid
flowchart TD
  EVAL["Evaluadores Layer 3"]
  CARDS["Tarjetas HTML Sanitizadas + Tablas Resumen + JSON"]
  VERIFIED["Suite Unitaria XSS + Showcase Allure"]

  EVAL --> CARDS
  CARDS --> VERIFIED
```

### 4. Flujo paso a paso de la solución
```mermaid
flowchart TD
  START(["Recibir Resultado de Evaluacion IA"]) --> ESC["Escapar strings dinamicos con html.escape()"]
  ESC --> BUILD["Construir barra porcentual, marca de threshold y columnas diff"]
  BUILD --> ATT_H["Adjuntar tarjeta como allure.attachment_type.HTML"]
  ATT_H --> ATT_J["Adjuntar metricas crudas como allure.attachment_type.JSON"]
  ATT_J --> END(["Visible en pestaña Suites de Allure"])
```

**ASCII:** `[Eval Result] -> [html.escape()] -> [HTML Diff Card + JSON] -> [allure.attach]`

## Implementation Checklist
- [x] Implementar `tests/ai_eval/evaluators/reporting.py` e integrarlo en las 3 suites Pytest (`ATP-25-01`, `ATP-25-02`).
- [ ] Hardening Fase 7: Añadir test unitario explícito con payload `<script>alert(1)</script>` verificando escape seguro (`ATP-25-03`).

## Files Created/Modified
- `tests/ai_eval/evaluators/reporting.py`
- `tests/ai_eval/evaluators/__init__.py`
- `tests/ai_eval/{test_benchmark,test_similarity,test_faithfulness}.py`
- `tests/ai_eval/test_thresholds_and_reporting.py` (Fase 7 hardening)
