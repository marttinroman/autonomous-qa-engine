# Feature Implementation Plan: EPIC-AQE-5 - Living TestOps Reporting & Showcase (GitHub Pages)

## Overview

Automatiza la observabilidad multi-capa y el **Living TestOps Showcase** compilando resultados de Playwright (Layer 1 y 2) y Pytest (Layer 3) en una Single-Page Application de Allure con historial de 30 ejecuciones, artefactos forenses en fallos, diffs visuales HTML/JSON de métricas IA y publicación gratuita en GitHub Pages Edge CDN.

**Alcance:**
- `STORY-AQE-23`: Allure & Playwright Pages Deployment (`FR-017`)
- `STORY-AQE-24`: Failure Screenshots, Traces & HAR Artifacts (`FR-018`)
- `STORY-AQE-25`: Visual AI Metric Diffs in Allure (`FR-019`)
- `STORY-AQE-26`: Live Status Badges & Showcase Link (`FR-020`)

**Stack técnico verificado:**
- Reporters: `allure-playwright ^3.2.0`, `allure-pytest >= 2.13.0`
- Allure CLI: `Allure 2.32.0` (binario cacheado desde GitHub Releases)
- Hosting & PR Bot: `peaceiris/actions-gh-pages@v4`, `actions/github-script@v7`

---

## Technical Decisions

### Decision 1: Binario Allure CLI Cacheado desde GitHub Releases vs. Docker Action en Maven Central
- **Options considered:** A) `simple-elf/allure-report-action@master` (Docker + Maven Central) · B) Descarga directa de `allure-2.32.0.tgz` desde GitHub Releases cacheada con `actions/cache@v4`.
- **Chosen:** Opción B.
- **Reasoning:**
  - ✅ Elimina por completo errores `HTTP 429: Too Many Requests` de Maven Central y ahorra el tiempo de `docker build` en cada corrida.
  - ✅ Conserva historial copiando `gh-pages/history` → `allure-results/history`.
  - ❌ Trade-off: Requiere mantener explícitamente la versión de Allure CLI en `ci.yml`.

### Decision 2: Tarjetas HTML Autocontenidas con `html.escape` para Layer 3 AI Diffs
- **Options considered:** A) Texto plano en stdout · B) Tarjetas HTML inline con estilos CSS seguros + JSON adjunto (`reporting.py`).
- **Chosen:** Opción B.
- **Reasoning:**
  - ✅ Visualización inmediata de barras de progreso, umbral, contexto recuperado y claims alucinados en rojo dentro de Allure.
  - ✅ `html.escape()` previene inyección HTML/XSS al evaluar prompts adversariales.
  - ❌ Trade-off: Incrementa ligeramente el tamaño de `allure-results-ai` (~60 KB por corrida).

### Decision 3: Captura de Multimedia Estrictamente en Fallo/Reintento
- **Options considered:** A) Grabar video y trace siempre · B) `screenshot: 'only-on-failure'`, `video: 'retain-on-failure'`, `trace: 'on-first-retry'`.
- **Chosen:** Opción B.
- **Reasoning:**
  - ✅ Cumple `NFR-SCALE-003` (`< 500 MB` de almacenamiento) sin perder capacidad de diagnóstico forense.
  - ❌ Trade-off: Las ejecuciones exitosas no incluyen video paso a paso.

---

## Types & Type Safety

- `reporting.py` consume `SimilarityResult` y `FaithfulnessResult` inmutables con tipado estático completo.

---

## Technical Architecture Diagrams

### 1. Arquitectura global — ACTUAL

```mermaid
flowchart TD
  PW["Playwright L1 y L2 - allure-playwright + failure traces"]
  PY["Pytest L3 - allure-pytest + reporting.py HTML/JSON"]
  ART["GitHub Actions Artifacts - allure-results-*"]
  CLI["Cached Allure CLI 2.32.0 + gh-pages/history"]
  GHP["peaceiris/actions-gh-pages -> gh-pages CDN"]
  PRB["actions/github-script -> Comentario idempotente en PR"]
  README["README.md - Live Status & Showcase Badges"]

  PW --> ART
  PY --> ART
  ART --> CLI
  CLI --> GHP
  CLI --> PRB
  GHP --> README
```

### 2. Cambios y adiciones (Hardening Fase 7 derivado de Shift-Left QA)

```mermaid
flowchart LR
  HIST_CAP["✏️ ci.yml - limitar o limpiar historial corrupto si falla generacion"]
  XSS_TEST["🆕 tests/ai_eval/test_reporting.py - test unitario de escape XSS y contraste WCAG AA"]

  XSS_TEST -->|"verifica"| HIST_CAP
```

### 3. Arquitectura global — RESULTANTE

```mermaid
flowchart TD
  MULTI["Resultados Consolidados L1 + L2 + L3 Sanitizados"]
  BUILDER["Allure 2.32.0 Cacheado con Historial Resiliente"]
  CDN["GitHub Pages Edge CDN Publico Sin Secretos"]
  UX["PR Comment Idempotente + Badges en Tiempo Real"]

  MULTI --> BUILDER
  BUILDER --> CDN
  BUILDER --> UX
```

### 4. Flujo paso a paso de la solución

```mermaid
flowchart TD
  START(["Fin de Ejecucion L1, L2 y L3"]) --> DL["Descargar todos los artefactos allure-results-*"]
  DL --> HIST{"¿Existe gh-pages/history?"}
  HIST -->|"si"| COPYH["Copiar historial previo a allure-results/history"]
  HIST -->|"no"| GEN["Ejecutar allure generate --clean"]
  COPYH --> GEN
  GEN --> ISMAIN{"¿Ref es main o workflow_dispatch?"}
  ISMAIN -->|"si"| DEPLOY["Publicar estaticos en rama gh-pages"]
  ISMAIN -->|"no (PR)"| COMMENT["Crear o actualizar comentario unico del bot en PR"]
  DEPLOY --> DONE(["Showcase Actualizado en < 60s"])
  COMMENT --> DONE
```

**Resumen ASCII equivalente:**
```text
[L1 UI Results] + [L2 API Results] + [L3 AI HTML/JSON Diffs]
                             |
                             v
            [Allure CLI 2.32.0 (GitHub Cache)] <-- [gh-pages/history]
                             |
              +--------------+--------------+
              | (on main/dispatch)          | (on pull_request)
              v                             v
    [GitHub Pages Edge CDN]       [Idempotent PR Bot Comment]
```

---

## File Structure & Dependencies

- **Existentes:** `playwright.config.ts`, `tests/ai_eval/evaluators/reporting.py`, `.github/workflows/ci.yml` (Gate 4), `README.md`.
- **Hardening Fase 7:** Test unitario dedicado `tests/ai_eval/test_reporting.py` verificando escape XSS (`ATP-25-03`).
