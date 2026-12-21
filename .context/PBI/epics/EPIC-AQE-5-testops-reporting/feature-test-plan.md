# Feature Test Plan — EPIC-AQE-5: Living TestOps Reporting & Showcase (GitHub Pages)

| Field | Value |
| :--- | :--- |
| **Epic Key** | `AQE-5` (`EPIC-AQE-005`) |
| **Role** | QA Lead / Observability Strategist |
| **Sync Mode** | Local-First (Jira MCP pending) |
| **Related FRs** | `FR-017` – `FR-020` |
| **Related NFRs** | `NFR-PERF-007`, `NFR-OBS-001`–`004`, `NFR-SCALE-003` |

## 1. Business Context & KPIs

- **Personas:** Sofia Chen (VP Eng), Alex Rivera (SDET), Marcus Vance (AI Eng), Technical Evaluators.
- **Business Value:** Login-free, living multi-layer test dashboard hosted on GitHub Pages at $0 cost with rich failure diagnostics.
- **Target KPIs:** Report deploy `< 60s`; retained artifacts `< 500MB`; badges update within `< 60s`.

## 2. Technical Architecture & Integration Points

- Playwright `allure-playwright` + Python `allure-pytest` (`tests/ai_eval/evaluators/reporting.py`).
- Consolidated in CI Gate 4 (`simple-elf/allure-report-action` → `peaceiris/actions-gh-pages`).

## 3. Risk Analysis

| Risk | Likelihood | Impact | Mitigation |
| :--- | :---: | :---: | :--- |
| XSS / broken HTML in Layer 3 Allure diff cards | Low | High | All dynamic text escaped via `html.escape()` in `reporting.py` |
| Missing failure artifacts when debugging flaky UI | Low | High | Retain traces/videos/screenshots on failure/retry only |
| Broken history trend on `gh-pages` | Low | Medium | `continue-on-error: true` checkout of `gh-pages` keeping last 30 reports |

## 4. Critical Analysis & Open Questions (Shift-Left Feedback)

1. **Report accessibility (`NFR-OBS-002`):** Ensure custom HTML diff cards maintain high text/background contrast (`>= 4.5:1`) for WCAG AA compliance.
2. **PR comment idempotency:** Verified `publish-testops-report` updates existing bot comment rather than spamming duplicate comments on push.

## 5. Test Strategy & Story Triage

| Story | Triage | Testing Focus | Automated Evidence |
| :--- | :--- | :--- | :--- |
| `AQE-23` (`FR-017`) | **Full Testing** | Artifact consolidation & `gh-pages` deployment | `.github/workflows/ci.yml` |
| `AQE-24` (`FR-018`) | **Full Testing** | Capture screenshot/video/trace strictly on failure | `playwright.config.ts` |
| `AQE-25` (`FR-019`) | **Full Testing** | HTML/JSON Allure attachments, XSS escaping, hallucination badges | `tests/ai_eval/evaluators/reporting.py` (17 HTML + 17 JSON) |
| `AQE-26` (`FR-020`) | **SKIP veto (Docs)** | Visual badge link check in `README.md` | `README.md` |
