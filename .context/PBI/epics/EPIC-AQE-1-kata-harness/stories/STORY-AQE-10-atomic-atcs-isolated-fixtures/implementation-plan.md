# Implementation Plan: STORY-AQE-10 - Atomic ATCs & Isolated Fixtures

## Overview

Implementar Acceptance Test Cases (ATCs) atómicos y autocontenidos para autenticación (`AQE-201`–`202`), dashboard (`AQE-203`–`205`) y consola AI Chat (`AQE-206`–`207`) con aislamiento total de estado.

**Acceptance Criteria & ATP Mapping:**
- `ATP-10-01` / `ATP-10-02`: Login válido e inválido aislados (`AQE-201`, `AQE-202`).
- `ATP-10-03`: Inspección de paneles y métricas del dashboard (`AQE-203`–`AQE-205`).
- `ATP-10-04`: Interacción con consola RAG AI Chat (`AQE-206`, `AQE-207`).
- `ATP-10-05`: Cualquier test ejecutado con `--grep` pasa sin depender de otro test.

## Technical Approach

- **Chosen approach:** Cada método ATC en Capa 3 ejecuta un mini-flujo completo con sus aserciones fijas internas; para precondiciones compartidas (ej. sesión autenticada en dashboard/chat) el spec orquesta pasos explícitos sobre un contexto limpio sin que un ATC llame a otro ATC.
- **Alternatives considered:** Estado compartido en variables globales entre tests (descartado por romper paralelismo y `--grep`).
- **Trade-offs:** ✅ Independencia total de orden · ❌ Pequeño coste de login rápido por spec aislado.

## Technical Diagrams

### 1. Arquitectura global — ACTUAL
```mermaid
flowchart TD
  AUTH["auth.e2e.test.ts - AQE-201..202"]
  DASH["dashboard.e2e.test.ts - AQE-203..205"]
  CHAT["aiChat.e2e.test.ts - AQE-206..207"]
  ATCS["LoginPage / DashboardPage / AIChatPage ATCs"]

  AUTH --> ATCS
  DASH --> ATCS
  CHAT --> ATCS
```

### 2. Cambios y adiciones
```mermaid
flowchart LR
  STEPS["✅ Orquestacion limpia en specs sin acoplamiento ATC-a-ATC"]
  SUT["✅ tests/server/mockServer.ts - endpoints deterministas"]

  STEPS -->|"ejecuta contra"| SUT
```

### 3. Arquitectura global — RESULTANTE
```mermaid
flowchart TD
  FIX["UiFixture - Contexto efimero por test"]
  SPEC["E2E Spec File"]
  ATC1["ATC Precondicion (ej. login)"]
  ATC2["ATC Objetivo (ej. query AI Console)"]

  FIX --> SPEC
  SPEC --> ATC1
  SPEC --> ATC2
```

### 4. Flujo paso a paso de la solución
```mermaid
flowchart TD
  START(["Inicio Test Individual (--grep)"]) --> CTX["Crear BrowserContext virgen"]
  CTX --> EXEC["Ejecutar ATC atomico con datos aislados"]
  EXEC --> FIXED{"¿Pasan aserciones fijas del ATC?"}
  FIXED -->|"no"| FAIL["Fallar en el componente Capa 3"]
  FIXED -->|"si"| SCEN["Validar asercion de negocio en el Spec"]
  SCEN --> TEARDOWN(["Destruir cookies y storage del contexto"])
  FAIL --> TEARDOWN
```

**ASCII:** `[Isolated Context] -> [Spec] -> [Atomic ATC + Fixed Assertions] -> [Scenario Assertion] -> [Teardown]`

## Implementation Checklist
- [x] Implementar ATCs atómicos en `LoginPage`, `DashboardPage` y `AIChatPage` (`ATP-10-01`..`04`).
- [x] Implementar specs `auth.e2e.test.ts`, `dashboard.e2e.test.ts` y `aiChat.e2e.test.ts` (`ATP-10-05`).

## Files Created/Modified
- `tests/components/ui/{LoginPage,DashboardPage,AIChatPage}.ts`
- `tests/e2e/{auth,dashboard,aiChat}.e2e.test.ts`
- `tests/server/mockServer.ts`
