# Feature Implementation Plan: EPIC-AQE-4 - Serverless CI/CD Quality Gate (GitHub Actions)

## Overview

Orquesta el pipeline **Serverless CI/CD Quality Gate** en `.github/workflows/ci.yml` sobre runners efímeros `ubuntu-latest` con **$0 de coste fijo mensual**, ejecutando un Gate 0 rápido seguido de fan-out paralelo de las 3 capas, caché inteligente por lockfiles, monitoreo diario por cron (`02:00 UTC`) y reglas de protección de rama en `main`.

**Alcance:**
- `STORY-AQE-19`: Parallel 3-Layer GitHub Actions Workflow (`FR-013`)
- `STORY-AQE-20`: CI Dependency & Browser Caching (`FR-014`)
- `STORY-AQE-21`: Daily Scheduled Health Check Cron (`FR-015`)
- `STORY-AQE-22`: Branch Protection Quality Gate Rules (`FR-016`)

**Stack técnico verificado:**
- CI Platform: `GitHub Actions` (`ubuntu-latest`)
- Actions oficiales: `actions/checkout@v4`, `oven-sh/setup-bun@v2`, `actions/cache@v4`, `actions/setup-python@v5`, `actions/upload-artifact@v4`, `actions/download-artifact@v4`
- Gobernanza: GitHub Branch Protection REST API (`strict: true`, 6 checks requeridos)

---

## Technical Decisions

### Decision 1: Topología Fan-Out / Fan-In con Gate 0 Rápido
- **Options considered:** A) Un único job monolítico secuencial · B) Gate 0 (lint + format + unit) → 5 jobs paralelos → Gate 4 consolidador (`if: always()`).
- **Chosen:** Opción B.
- **Reasoning:**
  - ✅ Falla en `< 30s` si hay errores de formato/lint sin gastar minutos en levantar 3 navegadores.
  - ✅ Mantiene el tiempo total de pared por debajo de `5 minutos` (`NFR-PERF-001`).
  - ❌ Trade-off: Requiere transferir `allure-results-*` entre jobs mediante artefactos efímeros (`retention-days: 1`).

### Decision 2: Protección de Rama `main` Excluyendo el Job de Reporting
- **Options considered:** A) Requerir los 7 jobs incluyendo `Publish Living TestOps Showcase` · B) Requerir exactamente los 6 jobs de validación técnica.
- **Chosen:** Opción B.
- **Reasoning:**
  - ✅ Un fallo externo transitorio al publicar el reporte no bloquea injustamente un código cuya calidad funcional/contractual/semántica ya pasó al 100%.
  - ❌ Trade-off: Requiere vigilar Gate 4 de forma no bloqueante (resuelto además migrando Allure CLI a GitHub Releases con caché).

### Decision 3: `timeout-minutes` Explícito por Job (Hardening Fase 7)
- **Options considered:** A) Timeout por defecto de GitHub (360 min) · B) `timeout-minutes: 10` por job según `FR-013`.
- **Chosen:** Opción B.
- **Reasoning:**
  - ✅ Corta de raíz cualquier proceso colgado sin agotar cuota de runners.
  - ❌ Trade-off: Ninguno para una suite cuyo presupuesto es `< 5 min`.

---

## Types & Type Safety

- Variables globales declaradas en el bloque `env:` de `ci.yml` sincronizadas con `EnvironmentConfig` (`config/variables.ts`) y `conftest.py`.

---

## Technical Architecture Diagrams

### 1. Arquitectura global — ACTUAL

```mermaid
flowchart LR
  TRIG(["push / pull_request / cron 02:00 / dispatch"])
  G0["Gate 0: Code Quality & Unit Tests"]
  L1C["Layer 1 UI: chromium"]
  L1F["Layer 1 UI: firefox"]
  L1W["Layer 1 UI: webkit"]
  L2["Layer 2 API: Contracts & SLAs"]
  L3["Layer 3 AI: RAG Semantic Eval"]
  G4["Gate 4: Publish Living TestOps Showcase"]

  TRIG --> G0
  G0 --> L1C
  G0 --> L1F
  G0 --> L1W
  G0 --> L2
  G0 --> L3
  L1C --> G4
  L1F --> G4
  L1W --> G4
  L2 --> G4
  L3 --> G4
```

### 2. Cambios y adiciones (Hardening Fase 7 derivado de Shift-Left QA)

```mermaid
flowchart LR
  TO["✏️ .github/workflows/ci.yml - agregar timeout-minutes: 10 por job (FR-013)"]
  ENV_CRON["✏️ .github/workflows/ci.yml - seleccionar TEST_ENV dinamico en schedule/dispatch"]

  TO -->|"endurece"| ENV_CRON
```

### 3. Arquitectura global — RESULTANTE

```mermaid
flowchart TD
  BP["Branch Protection main - 6 Required Checks + strict: true"]
  WF["ci.yml con timeout-minutes: 10 + Caches Bun/Playwright/Pip/Allure"]
  CRON["Scheduled Cron 02:00 UTC con concurrency cancel-in-progress"]
  PAGES["GitHub Pages + PR Bot Comment"]

  WF --> BP
  CRON --> WF
  WF --> PAGES
```

### 4. Flujo paso a paso de la solución

```mermaid
flowchart TD
  START(["Evento Git o Cron"]) --> CONC["Cancelar ejecucion previa en curso del mismo ref"]
  CONC --> GATE0{"¿Pasa Gate 0 Lint + Format + Unit?"}
  GATE0 -->|"no"| BLOCK["Bloquear PR inmediatamente"]
  GATE0 -->|"si"| FANOUT["Ejecutar en paralelo L1 (3 browsers) + L2 API + L3 AI"]
  FANOUT --> ALLPASS{"¿Pasan los 6 checks requeridos?"}
  ALLPASS -->|"si"| UNLOCK["Habilitar Merge en PR"]
  ALLPASS -->|"no"| BLOCK
  UNLOCK --> REPORT["Gate 4 consolida Allure y comenta PR o despliega Pages"]
  BLOCK --> REPORT
```

**Resumen ASCII equivalente:**
```text
[Trigger: push / PR / cron] -> [Concurrency Guard] -> [Gate 0: Lint/Format/Unit]
                                                              |
                 +--------------------+-----------------------+--------------------+
                 v                    v                       v                    v
        [L1 UI x3 Browsers]     [L2 API + SLA]         [L3 AI RAG Eval]    (timeout: 10m)
                 \                    |                       /
                  +-------------------+----------------------+
                                      v
                [6 Required Checks -> Branch Protection on main]
                                      |
                                      v
                   [Gate 4: Allure SPA -> PR Comment / gh-pages]
```

---

## File Structure & Dependencies

- **Existentes:** `.github/workflows/ci.yml`, regla de protección activa en `repos/marttinroman/autonomous-qa-engine/branches/main/protection`.
- **Hardening Fase 7:** Añadir `timeout-minutes: 10` explícito en los jobs de `.github/workflows/ci.yml` (`FR-013`).
