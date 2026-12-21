# Implementation Plan: STORY-AQE-26 - Live Status Badges & Showcase Link

## Overview

Mantener en `README.md` los badges dinámicos de estado del workflow CI/CD, enlace directo al Living Allure TestOps Showcase en GitHub Pages y badges precisos del stack tecnológico.

**Acceptance Criteria & Triage:**
- **Triage Fase 5:** `SKIP veto` (documentación / badges en `README.md`).
- Badges de GitHub Actions, GitHub Pages, Playwright, TypeScript, Python, Bun y licencia MIT presentes y apuntando a URLs válidas.

## Technical Approach

- **Chosen approach:** Badges SVG servidos directamente por GitHub Actions (`actions/workflows/ci.yml/badge.svg`) y `shields.io` apuntando a `https://marttinroman.github.io/autonomous-qa-engine/`.
- **Alternatives considered:** Actualizar `README.md` mediante commits automáticos del bot en cada corrida (descartado por ensuciar el historial de `main`).
- **Trade-offs:** ✅ Actualización dinámica en `< 60s` sin commits basura · ❌ Depende de caché CDN HTTP de GitHub para el SVG.

## Technical Diagrams

### 1. Arquitectura global — ACTUAL
```mermaid
flowchart LR
  GH_ACT["ci.yml Workflow Status"]
  GH_PGS["GitHub Pages Showcase"]
  README["README.md Header Badges"]

  GH_ACT --> README
  GH_PGS --> README
```

### 2. Cambios y adiciones
```mermaid
flowchart LR
  NONE["✅ Sin cambios de codigo requeridos (SKIP veto verificado)"]
  README2["✅ README.md"]

  NONE -->|"mantiene"| README2
```

### 3. Arquitectura global — RESULTANTE
```mermaid
flowchart TD
  USER(["Visitante / Recruiter / Stakeholder"])
  BADGE["README.md Live Badges"]
  LIVE["Allure Dashboard + CI Runs"]

  USER --> BADGE
  BADGE --> LIVE
```

### 4. Flujo paso a paso de la solución
```mermaid
flowchart TD
  START(["Abrir README.md en GitHub"]) --> LOAD["Renderizar SVG dinamico de ci.yml"]
  LOAD --> CLICK{"¿Usuario hace clic en Live Showcase?"}
  CLICK -->|"si"| OPEN(["Abrir https://marttinroman.github.io/autonomous-qa-engine/"])
  CLICK -->|"no"| VIEW(["Visualizar estado pass/fail actual"])
```

**ASCII:** `[README.md Badges] --> [CI Status SVG] & [Live GitHub Pages Allure URL]`

## Implementation Checklist
- [x] Configurar badges dinámicos y enlace al showcase en `README.md`.

## Files Created/Modified
- `README.md`
