# Implementation Plan: STORY-AQE-21 - Daily Scheduled Health Check Cron

## Overview

Ejecutar diariamente a las `02:00 UTC` el monitoreo sintético automatizado mediante cron de GitHub Actions con cancelación segura de ejecuciones solapadas.

**Acceptance Criteria & ATP Mapping:**
- Trigger `schedule: - cron: '0 2 * * *'` activo en `.github/workflows/ci.yml`.
- Grupo `concurrency` con `cancel-in-progress: true` por workflow y ref.
- Publicación automática del estado actualizado en GitHub Pages cuando corre sobre `main`.

## Technical Approach

- **Chosen approach:** Combinar `on.schedule` con `concurrency.group: ${{ github.workflow }}-${{ github.ref }}` y permitir parametrizar `TEST_ENV` vía variable de repositorio cuando se habilite staging remoto.
- **Alternatives considered:** Servicios SaaS externos de cron/synthetics (descartado por violar la promesa de `$0` infraestructura).
- **Trade-offs:** ✅ Coste `$0` · ❌ GitHub Actions puede aplicar jitter de pocos minutos en horas pico.

## Technical Diagrams

### 1. Arquitectura global — ACTUAL
```mermaid
flowchart LR
  CRON(["Cron 02:00 UTC"])
  CONC["Concurrency Guard"]
  PIPE["3-Layer CI Pipeline"]
  PAGES["GitHub Pages Deploy"]

  CRON --> CONC
  CONC --> PIPE
  PIPE --> PAGES
```

### 2. Cambios y adiciones
```mermaid
flowchart LR
  VAR["✏️ ci.yml - permitir vars.SCHEDULE_TEST_ENV con fallback a local"]
  PIPE2["✅ Scheduled Pipeline"]

  VAR -->|"flexibiliza"| PIPE2
```

### 3. Arquitectura global — RESULTANTE
```mermaid
flowchart TD
  SCHED(["0 2 * * *"])
  ENV_SEL["TEST_ENV: vars.SCHEDULE_TEST_ENV || local"]
  RUN["Monitoreo Sintetico Multi-Capa"]
  DASH["Reporte Diario en GitHub Pages"]

  SCHED --> ENV_SEL
  ENV_SEL --> RUN
  RUN --> DASH
```

### 4. Flujo paso a paso de la solución
```mermaid
flowchart TD
  START(["Disparo Cron 02:00 UTC"]) --> PREV{"¿Hay corrida previa activa en main?"}
  PREV -->|"si"| CANCEL["Cancelar corrida previa"]
  PREV -->|"no"| EXEC["Ejecutar Gate 0 + Capas 1, 2 y 3"]
  CANCEL --> EXEC
  EXEC --> PUB(["Compilar Allure y publicar estado en gh-pages"])
```

**ASCII:** `[02:00 UTC Cron] -> [Cancel Overlapping] -> [Run L1+L2+L3] -> [Publish gh-pages]`

## Implementation Checklist
- [x] Configurar `schedule` (`0 2 * * *`) y `concurrency` en `.github/workflows/ci.yml`.
- [ ] Hardening Fase 7: Permitir `vars.SCHEDULE_TEST_ENV || 'local'` para futura conexión directa a staging.

## Files Created/Modified
- `.github/workflows/ci.yml`
