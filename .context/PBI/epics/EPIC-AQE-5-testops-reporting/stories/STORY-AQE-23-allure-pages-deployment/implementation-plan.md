# Implementation Plan: STORY-AQE-23 - Allure & Playwright Pages Deployment

## Overview

Consolidar resultados Allure de las 3 capas en Gate 4 y desplegar la SPA estática con historial en GitHub Pages (`gh-pages`) sin depender de Maven Central ni exponer secretos.

**Acceptance Criteria & ATP Mapping:**
- `ATP-23-01`: Ejecución en `main` o `workflow_dispatch` actualiza `https://marttinroman.github.io/autonomous-qa-engine/`.
- `ATP-23-02`: Ejecución en PR comenta el enlace sin sobrescribir `gh-pages`.
- `ATP-23-03`: Si una capa falla, Gate 4 corre igualmente (`if: always()`).

## Technical Approach

- **Chosen approach:** Descargar `allure-results-*` con `actions/download-artifact@v4` (`merge-multiple: true`), restaurar `allure-2.32.0` desde caché/GitHub Releases, inyectar `gh-pages/history` y publicar con `peaceiris/actions-gh-pages@v4`.
- **Alternatives considered:** `simple-elf/allure-report-action@master` (reemplazado en `f51246d` tras sufrir `HTTP 429` de Maven Central).
- **Trade-offs:** ✅ 100% inmune a rate-limits de Maven Central y sin overhead de Docker build · ❌ Requiere Java preinstalado en `ubuntu-latest` (incluido por defecto).

## Technical Diagrams

### 1. Arquitectura global — ACTUAL
```mermaid
flowchart TD
  ARTS["Artifacts: allure-results-ui-*, api, ai"]
  HIST["Branch gh-pages/history"]
  CLI["Allure CLI 2.32.0 (Cached GitHub Release)"]
  DEPLOY["peaceiris/actions-gh-pages@v4"]

  ARTS --> CLI
  HIST --> CLI
  CLI --> DEPLOY
```

### 2. Cambios y adiciones
```mermaid
flowchart LR
  FIX["✅ Migracion desde simple-elf Docker a Allure CLI cacheado (commit f51246d)"]
  GHP["✅ Despliegue condicional solo en main o dispatch"]

  FIX -->|"estabiliza"| GHP
```

### 3. Arquitectura global — RESULTANTE
```mermaid
flowchart TD
  MERGED["allure-results consolidados + history"]
  REPORT["allure-report SPA limpia"]
  EDGE["GitHub Pages Edge CDN"]
  PRBOT["Comentario idempotente en PR"]

  MERGED --> REPORT
  REPORT --> EDGE
  REPORT --> PRBOT
```

### 4. Flujo paso a paso de la solución
```mermaid
flowchart TD
  START(["Gate 4: if always()"]) --> DL["Descargar y fusionar allure-results-*"]
  DL --> CACHE{"¿Allure 2.32.0 en cache?"}
  CACHE -->|"no"| FETCH["Descargar tgz desde GitHub Releases con retry"]
  CACHE -->|"si"| GEN["Copiar gh-pages/history y ejecutar allure generate"]
  FETCH --> GEN
  GEN --> COND{"¿Ref == main o workflow_dispatch?"}
  COND -->|"si"| PUB(["Publicar en rama gh-pages"])
  COND -->|"no"| COM(["Actualizar comentario de PR sin tocar gh-pages"])
```

**ASCII:** `[allure-results-*] + [gh-pages/history] -> [Cached Allure 2.32.0] -> [gh-pages | PR Comment]`

## Implementation Checklist
- [x] Consolidar artefactos multi-capa y publicar a `gh-pages` (`ATP-23-01`..`03`).
- [x] Eliminar dependencia de Maven Central usando GitHub Releases + caché (`f51246d`).

## Files Created/Modified
- `.github/workflows/ci.yml`
