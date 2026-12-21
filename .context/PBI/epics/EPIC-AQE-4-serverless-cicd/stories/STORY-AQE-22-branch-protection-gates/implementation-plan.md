# Implementation Plan: STORY-AQE-22 - Branch Protection Quality Gate Rules

## Overview

Proteger la rama `main` en GitHub exigiendo los **6 checks obligatorios** del Quality Gate, actualización estricta de rama (`strict: true`) y bloqueo de force-push/eliminación.

**Acceptance Criteria & ATP Mapping:**
- `ATP-22-01`: Los 6 checks aparecen con etiqueta `Required` en cada PR hacia `main`.
- `ATP-22-02`: `git push --force origin main` y borrado de `main` bloqueados.
- `ATP-22-03`: Fallo en cualquiera de los 6 checks bloquea el merge estándar.

## Technical Approach

- **Chosen approach:** Configurar Branch Protection mediante GitHub REST API (`PUT /repos/{owner}/{repo}/branches/main/protection`) vinculando los 6 `contexts` exactos al `app_id: 15368` (GitHub Actions) y excluyendo Gate 4 (`Publish Living TestOps Showcase`).
- **Alternatives considered:** Configuración manual sin script reproducible (descartado; mantener un script/documentación reproducible evita drift si se recrea el repo).
- **Trade-offs:** ✅ Bloqueo matemático pre-merge verificado en PR #1 y PR #2 · ❌ `enforce_admins: false` deja override de emergencia al propietario.

## Technical Diagrams

### 1. Arquitectura global — ACTUAL
```mermaid
flowchart TD
  PR(["Pull Request -> main"])
  C1["Required: Code Quality & Unit Tests"]
  C2["Required: Layer 1 UI - chromium / firefox / webkit"]
  C3["Required: Layer 2 API - Contracts & SLAs"]
  C4["Required: Layer 3 AI - RAG Semantic Evaluation"]
  MERGE["Protected Branch: main (strict: true)"]

  PR --> C1
  PR --> C2
  PR --> C3
  PR --> C4
  C1 --> MERGE
  C2 --> MERGE
  C3 --> MERGE
  C4 --> MERGE
```

### 2. Cambios y adiciones
```mermaid
flowchart LR
  DOC_SH["🆕 scripts/verify-branch-protection.sh - auditoria reproducible via gh api"]
  BP["✅ Regla activa en GitHub main"]

  DOC_SH -->|"audita"| BP
```

### 3. Arquitectura global — RESULTANTE
```mermaid
flowchart TD
  RULE["GitHub Branch Protection Rule on main"]
  AUDIT["scripts/verify-branch-protection.sh"]
  SAFE_MAIN["main libre de force-push y regresiones"]

  RULE --> SAFE_MAIN
  AUDIT --> RULE
```

### 4. Flujo paso a paso de la solución
```mermaid
flowchart TD
  START(["Intento de Merge a main"]) --> UP{"¿Rama al dia con main?"}
  UP -->|"no"| REQ_UP["Exigir actualizar rama y re-correr CI"]
  UP -->|"si"| SIX{"¿6 Required Checks en success?"}
  SIX -->|"no"| BLOCK(["Merge Bloqueado"])
  SIX -->|"si"| ALLOW(["Merge Habilitado"])
  REQ_UP --> BLOCK
```

**ASCII:** `[PR -> main] -> [Up-to-date?] -> [All 6 Required Checks Green?] -> [Allow Merge]`

## Implementation Checklist
- [x] Activar protección de rama en `main` con los 6 checks exactos (`ATP-22-01`..`03`).
- [x] Validar comportamiento real en PR #1 y PR #2.

## Files Created/Modified
- Configuración remota GitHub (`repos/marttinroman/autonomous-qa-engine/branches/main/protection`)
- `.context/PBI/epics/EPIC-AQE-4-serverless-cicd/stories/STORY-AQE-22-branch-protection-gates/story.md`
