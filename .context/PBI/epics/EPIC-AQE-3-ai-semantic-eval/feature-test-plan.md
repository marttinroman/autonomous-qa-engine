# Feature Test Plan — EPIC-AQE-3: Layer 3: AI Semantic Evaluation & RAG Faithfulness Harness

| Field | Value |
| :--- | :--- |
| **Epic Key** | `AQE-3` (`EPIC-AQE-003`) |
| **Role** | QA Lead / AI Evaluation Strategist |
| **Sync Mode** | Local-First (Jira MCP pending) |
| **Related FRs** | `FR-009` – `FR-012` |
| **Related NFRs** | `NFR-PERF-006`, `NFR-REL-005`, `NFR-SEC-005` |

## 1. Business Context & KPIs

- **Personas:** Marcus Vance (RAG Builder), Alex Rivera (SDET), Sofia Chen (VP Eng).
- **Business Value:** Intercepts silent LLM hallucinations and prompt regressions that deterministic HTTP/JSON tests miss.
- **Target KPIs:** `>= 70%` hallucination detection on injected drift datasets; evaluation time `< 50ms` per pair; deterministic scores across runs.

## 2. Technical Architecture & Integration Points

- Python 3.11+ / Pytest harness under `tests/ai_eval/`.
- `CosineSimilarityEvaluator`, `ContextFaithfulnessEvaluator`, `reporting.py` (Allure HTML/JSON diffs).
- Benchmark catalog: `tests/ai_eval/data/benchmark_cases.json`.

## 3. Risk Analysis

| Risk | Likelihood | Impact | Mitigation |
| :--- | :---: | :---: | :--- |
| False negative (hallucination slips past threshold) | Medium | Critical | Adversarial injection tests asserting gate MUST block (`passed is False`) |
| Non-deterministic score drift across runs | Low | High | Deterministic local scoring engine with fixed thresholds |
| Invalid threshold env var (`<= 0` or `> 1`) | Low | Medium | Explicit `ValueError` validation at evaluator initialization |

## 4. Critical Analysis & Open Questions (Shift-Left Feedback)

1. **External LLM integration (v2+):** Current harness validates lexical/semantic similarity & claim grounding deterministically in `< 50ms` at $0 cost; when live LLM endpoints are tested, add response caching/mocking in CI to keep flake rate `< 1%`.
2. **Domain-specific disclaimers:** Expand `benchmark_cases.json` with legal/financial disclaimer regression cases as new RAG features are added.

## 5. Test Strategy & Story Triage

| Story | Triage | Testing Focus | Automated Evidence |
| :--- | :--- | :--- | :--- |
| `AQE-15` (`FR-009`) | **Full Testing** | Identical/paraphrased/unrelated/empty cosine scoring | `tests/ai_eval/test_similarity.py` |
| `AQE-16` (`FR-010`) | **REQUIRE veto (Safety/Hallucination)** | Grounded claims, isolated hallucinations, assertion gate | `tests/ai_eval/test_faithfulness.py` |
| `AQE-17` (`FR-011`) | **Full Testing** | Positive, adversarial, and boundary benchmark categories | `tests/ai_eval/test_benchmark.py` |
| `AQE-18` (`FR-012`) | **Full Testing** | Env var overrides, defaults, out-of-range validation | `tests/ai_eval/conftest.py` |
