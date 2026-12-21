# Feature Implementation Plan: EPIC-AQE-1 - Test Automation Core & KATA Architectural Harness

## Overview

Implementa el núcleo arquitectónico de automatización **Layer 1 (Web UI)** bajo el patrón **KATA de 4 capas** sobre Playwright + TypeScript + Bun, garantizando aislamiento de estado, locators resilientes con auto-waiting y ejecución paralela multi-navegador (Chromium, Firefox, WebKit) con `< 1%` de flakiness.

**Alcance:**
- `STORY-AQE-7`: KATA Layered Architecture (`FR-001`)
- `STORY-AQE-8`: POM with Auto-Waiting Locators (`FR-002`)
- `STORY-AQE-9`: Cross-Browser Parallel Execution (`FR-003`)
- `STORY-AQE-10`: Atomic ATCs & Isolated Fixtures (`FR-004`)

**Stack técnico verificado:**
- Runtime & Lenguaje: `Bun 1.3+`, `TypeScript 5.9.3` (`strict: true`)
- Browser Engine: `@playwright/test ^1.51.0`
- Test Data: `@faker-js/faker ^9.6.0`
- Reporting: `allure-playwright ^3.2.0`

---

## Technical Decisions

> *Nota de verificación:* Versiones y APIs contrastadas contra `package.json`, `tsconfig.json` y código fuente activo (`TestContext`, `UiBase`, `TestFixture`), dado que el servidor Context7 MCP no cuenta con salida de red en este entorno sandbox.

### Decision 1: Arquitectura KATA de 4 Capas con Fixtures Lazy
- **Options considered:** A) Page Objects planos instanciados en cada test · B) Screenplay Pattern completo · C) Arquitectura KATA en 4 capas con Playwright `test.extend`.
- **Chosen:** Opción C (`TestContext` → `UiBase`/`ApiBase` → Domain ATCs → `UiFixture`/`ApiFixture`/`TestFixture`).
- **Reasoning:**
  - ✅ Separa configuración/datos (Capa 1), primitivas Playwright/HTTP (Capa 2), flujos de negocio atómicos (Capa 3) e inyección de dependencias (Capa 4).
  - ✅ Evita levantar un navegador en tests exclusivos de API (`{ api }`).
  - ❌ Trade-off: Requiere disciplina estricta para que un ATC nunca invoque a otro ATC directamente.

### Decision 2: Locators Accesibles Auto-Waiting y Prohibición de Sleeps Estáticos
- **Options considered:** A) Selectores CSS/XPath · B) `getByRole` / `getByTestId` + auto-waiting nativo + regla AST ESLint.
- **Chosen:** Opción B.
- **Reasoning:**
  - ✅ Elimina condiciones de carrera y cumple `NFR-REL-002` (0 `waitForTimeout`).
  - ✅ Alinea los tests con accesibilidad real del DOM.
  - ❌ Trade-off: Requiere atributos `data-testid` o roles ARIA bien definidos en el SUT.

### Decision 3: Matriz Multi-Browser + Hardening de Viewports Móviles (Fase 7)
- **Options considered:** A) Solo Chromium · B) Chromium + Firefox + WebKit desktop + proyectos móviles opcionales (`NFR-PORT-002`).
- **Chosen:** Opción B.
- **Reasoning:**
  - ✅ Paridad real en motores Blink, Gecko y WebKit (`fail-fast: false` en CI).
  - ❌ Trade-off: Mayor consumo de minutos paralelos en CI (mitigado con runners gratuitos en repo público y caché de binarios).

---

## Types & Type Safety

- Configuración fuertemente tipada mediante `EnvironmentConfig` (`config/variables.ts`, alias `@variables`).
- Opciones de contexto tipadas con `TestContextOptions` (`@fixtures/TestContext`).
- Prohibición de imports relativos padres (`../../`); uso obligatorio de `@ui/*`, `@api/*`, `@fixtures/*`, `@schemas/*`, `@utils/*`.

---

## Technical Architecture Diagrams

### 1. Arquitectura global — ACTUAL

```mermaid
flowchart TD
  CFG["config/variables.ts - EnvironmentConfig"]
  L1["Layer 1: TestContext - config + faker"]
  L2["Layer 2: UiBase - auto-waiting helpers"]
  L3A["Layer 3: LoginPage - auth ATCs"]
  L3B["Layer 3: DashboardPage - metrics ATCs"]
  L3C["Layer 3: AIChatPage - RAG console ATCs"]
  L4["Layer 4: UiFixture y TestFixture"]
  SPECS["tests/e2e/*.e2e.test.ts - Chromium Firefox WebKit"]

  CFG --> L1
  L1 --> L2
  L2 --> L3A
  L2 --> L3B
  L2 --> L3C
  L3A --> L4
  L3B --> L4
  L3C --> L4
  L4 --> SPECS
```

### 2. Cambios y adiciones (Hardening Fase 7 derivado de Shift-Left QA)

```mermaid
flowchart LR
  ESL["✏️ eslint.config.js - bloquear waitForTimeout via AST"]
  PWC["✏️ playwright.config.ts - proyectos mobile Pixel 7 e iPhone 14"]
  UIB["✅ UiBase y Page Objects - baseline KATA verificado"]

  ESL -->|"protege"| UIB
  PWC -->|"amplia cobertura"| UIB
```

### 3. Arquitectura global — RESULTANTE

```mermaid
flowchart TD
  AST["ESLint AST Guard - zero waitForTimeout"]
  CTX["TestContext - Layer 1"]
  BASE["UiBase - Layer 2"]
  DOM["Domain Page Objects - Layer 3 ATCs"]
  FIX["UiFixture / TestFixture - Layer 4 DI"]
  DESK["Desktop Matrix: Chromium + Firefox + WebKit"]
  MOB["Mobile Viewports: Pixel 7 + iPhone 14"]

  AST -->|"valida en lint"| DOM
  CTX --> BASE
  BASE --> DOM
  DOM --> FIX
  FIX --> DESK
  FIX --> MOB
```

### 4. Flujo paso a paso de la solución

```mermaid
flowchart TD
  START(["Inicio Test E2E"]) --> INIT["UiFixture crea BrowserContext aislado"]
  INIT --> NAV["Page Object ejecuta goto con domcontentloaded"]
  NAV --> LOC["Resolver locator via getByRole o getByTestId"]
  LOC --> ACT{"¿Elemento accionable < 5s?"}
  ACT -->|"si"| RUN["Ejecutar interaccion y asercion fija del ATC"]
  ACT -->|"no"| FAIL["Capturar screenshot + trace y fallar rapido"]
  RUN --> ASSERT["Spec valida asercion de escenario"]
  ASSERT --> CLEAN(["Cerrar contexto sin fuga de estado"])
  FAIL --> CLEAN
```

**Resumen ASCII equivalente:**
```text
[Config] -> [L1 TestContext] -> [L2 UiBase] -> [L3 Login/Dashboard/AIChat POMs]
                                                      |
   [ESLint no-waitForTimeout] ------------------------+
                                                      v
                                            [L4 UiFixture Isolated]
                                                      |
                           +--------------------------+--------------------------+
                           v                                                     v
          [Desktop: Chromium / Firefox / WebKit]                 [Mobile: Pixel 7 / iPhone 14]
```

---

## File Structure & Dependencies

- **Existentes (Baseline Fase 3):** `tests/components/TestContext.ts`, `tests/components/ui/UiBase.ts`, `tests/components/ui/{LoginPage,DashboardPage,AIChatPage}.ts`, `tests/components/{UiFixture,TestFixture}.ts`, `tests/e2e/{auth,dashboard,aiChat}.e2e.test.ts`.
- **Hardening Fase 7:** `eslint.config.js` (regla anti-`waitForTimeout`), `playwright.config.ts` (proyectos mobile opcionales).
- **Dependencias:** Requiere `EPIC-AQE-6` (`config/variables.ts`) y alimenta `EPIC-AQE-4` (CI matrix) y `EPIC-AQE-5` (Allure UI traces).
