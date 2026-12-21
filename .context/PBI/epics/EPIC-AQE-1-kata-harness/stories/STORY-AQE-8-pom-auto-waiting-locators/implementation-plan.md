# Implementation Plan: STORY-AQE-8 - POM with Auto-Waiting Locators

## Overview

Estandarizar los Page Objects (`LoginPage`, `DashboardPage`, `AIChatPage`) sobre `UiBase` utilizando exclusivamente locators accesibles con auto-waiting (`getByRole`, `getByTestId`, `getByPlaceholder`) y cero `waitForTimeout`.

**Acceptance Criteria & ATP Mapping:**
- `ATP-8-01`: Cero llamadas a `waitForTimeout` en `tests/`.
- `ATP-8-02`: Auto-waiting ante renderizado asíncrono del DOM.
- `ATP-8-03`: Error descriptivo con metadatos del selector ante timeout.

## Technical Approach

- **Chosen approach:** Encapsular helpers de navegación y locators semánticos en `UiBase` y bloquear llamadas a sleeps arbitrarios por revisión/regla AST ESLint.
- **Alternatives considered:** Wrappers manuales con `waitForSelector` y timeouts fijos (descartado por introducir flakiness).
- **Trade-offs:** ✅ Cero sleeps estáticos (`NFR-REL-002`) · ❌ Exige atributos semánticos consistentes en la UI.

## Technical Diagrams

### 1. Arquitectura global — ACTUAL
```mermaid
flowchart TD
  UIB["UiBase - getByRole, getByTestId, goto"]
  LP["LoginPage"]
  DP["DashboardPage"]
  ACP["AIChatPage"]

  UIB --> LP
  UIB --> DP
  UIB --> ACP
```

### 2. Cambios y adiciones
```mermaid
flowchart LR
  RULE["✏️ eslint.config.js - no-restricted-properties para waitForTimeout"]
  POMS["✅ Page Objects Layer 3"]

  RULE -->|"bloquea sleeps en"| POMS
```

### 3. Arquitectura global — RESULTANTE
```mermaid
flowchart TD
  GUARD["ESLint Anti-Sleep Rule"]
  UIBASE["UiBase Smart Locators"]
  PAGES["LoginPage + DashboardPage + AIChatPage"]

  GUARD --> PAGES
  UIBASE --> PAGES
```

### 4. Flujo paso a paso de la solución
```mermaid
flowchart TD
  START(["Accion en Page Object"]) --> LOC["Construir Locator accesible"]
  LOC --> WAIT{"¿Visible, estable y habilitado?"}
  WAIT -->|"si"| DO["Ejecutar click o fill"]
  WAIT -->|"no (timeout)"| ERR["Lanzar error con selector y URL actual"]
  DO --> DONE(["Paso completado"])
  ERR --> DONE
```

**ASCII:** `[Page Object] -> [UiBase.getByRole/getByTestId] -> [Playwright Auto-Wait] -> [DOM Action]`

## Implementation Checklist
- [x] Implementar helpers `getByRole`, `getByTestId`, `getByText`, `goto` en `UiBase` (`ATP-8-02`).
- [x] Construir `LoginPage`, `DashboardPage` y `AIChatPage` sin sleeps estáticos (`ATP-8-01`).
- [ ] Hardening Fase 7: Agregar regla ESLint que prohíba `waitForTimeout` (`ATP-8-01`, `ATP-8-03`).

## Files Created/Modified
- `tests/components/ui/UiBase.ts`
- `tests/components/ui/{LoginPage,DashboardPage,AIChatPage}.ts`
- `eslint.config.js` (Fase 7 hardening)
