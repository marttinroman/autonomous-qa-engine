# EPIC-AQE-3: Layer 3: AI Semantic Evaluation & RAG Faithfulness Harness

| Field | Value |
| :--- | :--- |
| **Epic Key** | `AQE-3` |
| **PRD Reference** | `EPIC-AQE-003` |
| **Category** | GenAI / LLM Semantic Quality & Hallucination Fencing |
| **Priority** | High |
| **Status** | Done (Phase 3 Baseline) |
| **Business Segment** | AI/ML Engineers & RAG Builders (Marcus), SDETs (Alex), VP Eng (Sofia) |
| **Functional Requirements** | `FR-009` – `FR-012` |
| **NFR Alignment** | `NFR-PERF-006`, `NFR-REL-005`, `NFR-SEC-005` |

---

## Description

Implements a Python 3.11+ / Pytest semantic evaluation harness measuring vector embedding cosine similarity, atomic claim context faithfulness, and synthetic RAG benchmark regressions with configurable quality gate thresholds.

## Business Value

- Detects silent AI hallucinations, missing disclaimers, and prompt drift that pass deterministic HTTP/JSON assertions.
- Validates MVP Hypothesis 1 (`>= 70%` detection on injected drift datasets) without expensive enterprise LLM observability SaaS tools.

## Stories

| Story Key | PRD Ref | Title | FR | Status |
| :--- | :--- | :--- | :--- | :--- |
| `AQE-15` | US 3.1 | [Vector Cosine Similarity Scoring](stories/STORY-AQE-15-cosine-similarity-scoring/story.md) | `FR-009` | Done |
| `AQE-16` | US 3.2 | [Context Faithfulness Fence](stories/STORY-AQE-16-context-faithfulness-fence/story.md) | `FR-010` | Done |
| `AQE-17` | US 3.3 | [Synthetic RAG Regression Benchmark](stories/STORY-AQE-17-synthetic-rag-benchmark/story.md) | `FR-011` | Done |
| `AQE-18` | US 3.4 | [Configurable Semantic Thresholds](stories/STORY-AQE-18-configurable-ai-thresholds/story.md) | `FR-012` | Done |

## Implemented Evidence (Phase 3)

- Evaluators: `tests/ai_eval/evaluators/similarity.py`, `tests/ai_eval/evaluators/faithfulness.py`
- Benchmark dataset: `tests/ai_eval/data/benchmark_cases.json`
- Pytest suite (12 tests): `tests/ai_eval/test_similarity.py`, `tests/ai_eval/test_faithfulness.py`, `tests/ai_eval/test_benchmark.py`
