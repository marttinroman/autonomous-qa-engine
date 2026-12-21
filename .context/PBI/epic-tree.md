# Epic Tree — Autonomous QA & AI-TestOps Engine

> **Phase:** 4 - Specification (Product Backlog)  
> **Project Key:** `AQE` (Autonomous QA Engine)  
> **Sync Mode:** Local-First Ready (Pending Jira MCP connection for remote sync)  
> **Source of Truth:** [`.context/idea/business-model.md`](../idea/business-model.md) · [`.context/PRD/mvp-scope.md`](../PRD/mvp-scope.md) · [`.context/SRS/functional-specs.md`](../SRS/functional-specs.md)  
> **Updated:** 2026-12-21  

---

## 1. Backlog Overview

This Product Backlog translates the approved **6 MVP Epics**, **23 User Stories**, and **23 Functional Requirements (`FR-001` – `FR-023`)** into a structured `.context/PBI/` hierarchy following the unified KATA / PBI naming convention (`EPIC-AQE-{N}-{slug}` and `STORY-AQE-{N}-{slug}`).

> **Note on Jira-First Sync:** Atlassian Jira MCP is currently pending configuration (`AGENTS.md`). IDs `AQE-1` through `AQE-29` are assigned sequentially as clean local baseline keys so folders can map 1:1 to Jira issues once synced (`bun run jira:sync`). Automated test IDs already implemented in Phase 3 (`AQE-101`–`AQE-106`, `AQE-201`–`AQE-207`) are cross-referenced inside each corresponding story.

```mermaid
flowchart TD
    subgraph PBI ["Product Backlog — Autonomous QA & AI-TestOps Engine (AQE)"]
        E1["EPIC-AQE-1 (PRD: 001)<br/>KATA Harness & Layer 1 UI<br/>4 Stories · 4/4 Done"]
        E2["EPIC-AQE-2 (PRD: 002)<br/>Layer 2: API Contract & SLA<br/>4 Stories · 4/4 Done"]
        E3["EPIC-AQE-3 (PRD: 003)<br/>Layer 3: AI Semantic Eval<br/>4 Stories · 4/4 Done"]
        E4["EPIC-AQE-4 (PRD: 004)<br/>Serverless CI/CD Quality Gate<br/>4 Stories · 4/4 Done"]
        E5["EPIC-AQE-5 (PRD: 005)<br/>Living TestOps Reporting<br/>4 Stories · 4/4 Done"]
        E6["EPIC-AQE-6 (PRD: 006)<br/>Developer Ergonomics & CLI<br/>3 Stories · 3/3 Done"]
    end

    E1 --> E4
    E2 --> E4
    E3 --> E4
    E4 --> E5
    E6 --> E1
    E6 --> E2
    E6 --> E3
```

---

## 2. Epic & Story Tree

| Epic Key | PRD Ref | Title | Priority | Stories | Status | Folder |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **`AQE-1`** | `EPIC-AQE-001` | Test Automation Core & KATA Architectural Harness | Critical | 4 (`AQE-7`–`AQE-10`) | Done (Phase 3) | [`EPIC-AQE-1-kata-harness/`](epics/EPIC-AQE-1-kata-harness/epic.md) |
| **`AQE-2`** | `EPIC-AQE-002` | Layer 2: API Contract Validation & Latency SLA Guard | Critical | 4 (`AQE-11`–`AQE-14`) | Done (Phase 3) | [`EPIC-AQE-2-api-contract-sla/`](epics/EPIC-AQE-2-api-contract-sla/epic.md) |
| **`AQE-3`** | `EPIC-AQE-003` | Layer 3: AI Semantic Evaluation & RAG Faithfulness Harness | High | 4 (`AQE-15`–`AQE-18`) | Done (Phase 3) | [`EPIC-AQE-3-ai-semantic-eval/`](epics/EPIC-AQE-3-ai-semantic-eval/epic.md) |
| **`AQE-4`** | `EPIC-AQE-004` | Serverless CI/CD Quality Gate (GitHub Actions) | Critical | 4 (`AQE-19`–`AQE-22`) | Done (4/4) | [`EPIC-AQE-4-serverless-cicd/`](epics/EPIC-AQE-4-serverless-cicd/epic.md) |
| **`AQE-5`** | `EPIC-AQE-005` | Living TestOps Reporting & Showcase (GitHub Pages) | High | 4 (`AQE-23`–`AQE-26`) | Done (4/4) | [`EPIC-AQE-5-testops-reporting/`](epics/EPIC-AQE-5-testops-reporting/epic.md) |
| **`AQE-6`** | `EPIC-AQE-006` | Developer Ergonomics & CLI Tooling | Medium | 3 (`AQE-27`–`AQE-29`) | Done (Phase 3) | [`EPIC-AQE-6-dev-ergonomics-cli/`](epics/EPIC-AQE-6-dev-ergonomics-cli/epic.md) |

**Totals:** 6 Epics · 23 Stories · **23/23 Done (MVP Complete)**

---

## 3. Complete Story Index

### `EPIC-AQE-1` — Test Automation Core & KATA Architectural Harness
- [`STORY-AQE-7`](epics/EPIC-AQE-1-kata-harness/stories/STORY-AQE-7-kata-layered-architecture/story.md) — KATA Layered Architecture (`US 1.1` / `FR-001`) · **Done**
- [`STORY-AQE-8`](epics/EPIC-AQE-1-kata-harness/stories/STORY-AQE-8-pom-auto-waiting-locators/story.md) — POM with Auto-Waiting Locators (`US 1.2` / `FR-002`) · **Done**
- [`STORY-AQE-9`](epics/EPIC-AQE-1-kata-harness/stories/STORY-AQE-9-cross-browser-parallel-exec/story.md) — Cross-Browser Parallel Execution (`US 1.3` / `FR-003`) · **Done**
- [`STORY-AQE-10`](epics/EPIC-AQE-1-kata-harness/stories/STORY-AQE-10-atomic-atcs-isolated-fixtures/story.md) — Atomic ATCs & Isolated Fixtures (`US 1.4` / `FR-004`) · **Done**

### `EPIC-AQE-2` — Layer 2: API Contract Validation & Latency SLA Guard
- [`STORY-AQE-11`](epics/EPIC-AQE-2-api-contract-sla/stories/STORY-AQE-11-json-schema-validation/story.md) — Strict JSON Schema Validation (`US 2.1` / `FR-005`) · **Done**
- [`STORY-AQE-12`](epics/EPIC-AQE-2-api-contract-sla/stories/STORY-AQE-12-latency-sla-budgets/story.md) — Percentile Latency SLA Budgets (`US 2.2` / `FR-006`) · **Done**
- [`STORY-AQE-13`](epics/EPIC-AQE-2-api-contract-sla/stories/STORY-AQE-13-openapi-type-sync/story.md) — OpenAPI Type Synchronization (`US 2.3` / `FR-007`) · **Done**
- [`STORY-AQE-14`](epics/EPIC-AQE-2-api-contract-sla/stories/STORY-AQE-14-api-base-http-helpers/story.md) — Reusable `ApiBase` HTTP Helpers (`US 2.4` / `FR-008`) · **Done**

### `EPIC-AQE-3` — Layer 3: AI Semantic Evaluation & RAG Faithfulness Harness
- [`STORY-AQE-15`](epics/EPIC-AQE-3-ai-semantic-eval/stories/STORY-AQE-15-cosine-similarity-scoring/story.md) — Vector Cosine Similarity Scoring (`US 3.1` / `FR-009`) · **Done**
- [`STORY-AQE-16`](epics/EPIC-AQE-3-ai-semantic-eval/stories/STORY-AQE-16-context-faithfulness-fence/story.md) — Context Faithfulness Fence (`US 3.2` / `FR-010`) · **Done**
- [`STORY-AQE-17`](epics/EPIC-AQE-3-ai-semantic-eval/stories/STORY-AQE-17-synthetic-rag-benchmark/story.md) — Synthetic RAG Regression Benchmark (`US 3.3` / `FR-011`) · **Done**
- [`STORY-AQE-18`](epics/EPIC-AQE-3-ai-semantic-eval/stories/STORY-AQE-18-configurable-ai-thresholds/story.md) — Configurable Semantic Thresholds (`US 3.4` / `FR-012`) · **Done**

### `EPIC-AQE-4` — Serverless CI/CD Quality Gate (GitHub Actions)
- [`STORY-AQE-19`](epics/EPIC-AQE-4-serverless-cicd/stories/STORY-AQE-19-parallel-actions-workflow/story.md) — Parallel 3-Layer GitHub Actions Workflow (`US 4.1` / `FR-013`) · **Done**
- [`STORY-AQE-20`](epics/EPIC-AQE-4-serverless-cicd/stories/STORY-AQE-20-ci-dependency-caching/story.md) — CI Dependency & Browser Caching (`US 4.2` / `FR-014`) · **Done**
- [`STORY-AQE-21`](epics/EPIC-AQE-4-serverless-cicd/stories/STORY-AQE-21-scheduled-health-cron/story.md) — Daily Scheduled Health Check Cron (`US 4.3` / `FR-015`) · **Done**
- [`STORY-AQE-22`](epics/EPIC-AQE-4-serverless-cicd/stories/STORY-AQE-22-branch-protection-gates/story.md) — Branch Protection Quality Gate Rules (`US 4.4` / `FR-016`) · **Done**

### `EPIC-AQE-5` — Living TestOps Reporting & Showcase (GitHub Pages)
- [`STORY-AQE-23`](epics/EPIC-AQE-5-testops-reporting/stories/STORY-AQE-23-allure-pages-deployment/story.md) — Allure & Playwright Pages Deployment (`US 5.1` / `FR-017`) · **Done**
- [`STORY-AQE-24`](epics/EPIC-AQE-5-testops-reporting/stories/STORY-AQE-24-failure-screenshots-har/story.md) — Failure Screenshots, Traces & HAR Artifacts (`US 5.2` / `FR-018`) · **Done**
- [`STORY-AQE-25`](epics/EPIC-AQE-5-testops-reporting/stories/STORY-AQE-25-ai-metric-visual-diffs/story.md) — Visual AI Metric Diffs in Allure (`US 5.3` / `FR-019`) · **Done**
- [`STORY-AQE-26`](epics/EPIC-AQE-5-testops-reporting/stories/STORY-AQE-26-live-status-badges/story.md) — Live Status Badges & Showcase Link (`US 5.4` / `FR-020`) · **Done**

### `EPIC-AQE-6` — Developer Ergonomics & CLI Tooling
- [`STORY-AQE-27`](epics/EPIC-AQE-6-dev-ergonomics-cli/stories/STORY-AQE-27-unified-test-all-command/story.md) — Unified `test:all` Local Command (`US 6.1` / `FR-021`) · **Done**
- [`STORY-AQE-28`](epics/EPIC-AQE-6-dev-ergonomics-cli/stories/STORY-AQE-28-lint-format-precommit/story.md) — Automated Lint, Format & Pre-Commit Hooks (`US 6.2` / `FR-022`) · **Done**
- [`STORY-AQE-29`](epics/EPIC-AQE-6-dev-ergonomics-cli/stories/STORY-AQE-29-multi-env-config-switch/story.md) — Multi-Environment Config Switching (`US 6.3` / `FR-023`) · **Done**

---

## 4. Recommended Next Steps (Phase 5 & Optional Sync)

1. **Proceed to Phase 5 (Shift-Left Testing):**
   - Generate `feature-test-plan.md` per Epic and `acceptance-test-plan.md` per Story.
2. **Optional Jira Sync:**
   - Once Atlassian MCP / credentials are configured, run `bun run jira:check` and sync local PBIs to Jira.
