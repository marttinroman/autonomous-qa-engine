# Implementation Plan: STORY-AQE-20 - CI Dependency & Browser Caching

## Overview

Cachear módulos de Bun, binarios de Playwright por motor, paquetes pip de Python y el binario de Allure CLI en GitHub Actions para mantener cold-starts de dependencias `< 30s`.

**Acceptance Criteria & ATP Mapping:**
- Caché de `~/.bun/install/cache` indexada por hash de `bun.lock` y `package.json`.
- Caché de `~/.cache/ms-playwright` indexada por navegador y `bun.lock`.
- Caché de `pip` activa en `actions/setup-python@v5` y caché de `~/.cache/allure/allure-2.32.0`.

## Technical Approach

- **Chosen approach:** `actions/cache@v4` con claves deterministas por `hashFiles(...)` y `restore-keys` de respaldo por sistema operativo.
- **Alternatives considered:** Construir una imagen Docker custom pesada (descartado por mantenimiento y latencia de `docker pull`).
- **Trade-offs:** ✅ Tasa de acierto `>= 90%` sin infraestructura extra · ❌ `playwright install --with-deps` sigue verificando paquetes apt del sistema.

## Technical Diagrams

### 1. Arquitectura global — ACTUAL
```mermaid
flowchart TD
  BUN["Cache: ~/.bun/install/cache"]
  PW["Cache: ~/.cache/ms-playwright"]
  PIP["Cache: setup-python pip"]
  ALL["Cache: ~/.cache/allure/allure-2.32.0"]
  JOBS["Jobs CI Gate 0..4"]

  BUN --> JOBS
  PW --> JOBS
  PIP --> JOBS
  ALL --> JOBS
```

### 2. Cambios y adiciones
```mermaid
flowchart LR
  ALL_C["✅ Cache Allure CLI 2.32.0 agregada en fix f51246d"]
  CACHES["✅ Caches Bun + Playwright + Pip"]

  ALL_C -->|"completa"| CACHES
```

### 3. Arquitectura global — RESULTANTE
```mermaid
flowchart TD
  LOCKS["bun.lock + requirements.txt + version tags"]
  KEYS["Content-Addressable Cache Keys"]
  FAST["Instalacion CI < 30s"]

  LOCKS --> KEYS
  KEYS --> FAST
```

### 4. Flujo paso a paso de la solución
```mermaid
flowchart TD
  START(["Inicio Job CI"]) --> HASH["Calcular hash de lockfiles"]
  HASH --> HIT{"¿Cache Hit?"}
  HIT -->|"si"| REST["Restaurar binarios/dependencias en segundos"]
  HIT -->|"no"| INST["Descargar e instalar desde fuente oficial"]
  INST --> SAVE["Guardar nueva entrada de cache al finalizar"]
  REST --> RUN(["Ejecutar Tests"])
  SAVE --> RUN
```

**ASCII:** `[Lockfile Hash] -> [Cache Lookup] --(hit)--> [Restore <10s] -> [Run Tests]`

## Implementation Checklist
- [x] Configurar cachés para Bun, Playwright, pip y Allure CLI en `.github/workflows/ci.yml`.

## Files Created/Modified
- `.github/workflows/ci.yml`
