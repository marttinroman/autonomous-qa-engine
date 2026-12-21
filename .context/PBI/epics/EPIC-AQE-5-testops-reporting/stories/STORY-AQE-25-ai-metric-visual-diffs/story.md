# STORY-AQE-25: Visual AI Metric Diffs in Allure

| Field | Value |
| :--- | :--- |
| **Story Key** | `AQE-25` |
| **Epic** | [`EPIC-AQE-5`](../../epic.md) (`EPIC-AQE-005`) |
| **PRD Ref** | `US 5.3` |
| **SRS Ref** | `FR-019`, `NFR-OBS-003` |
| **Priority** | Medium |
| **Status** | Done |
| **Persona** | Marcus Vance (AI Engineer) |

## User Story

**As an** AI Engineer (Marcus),  
**I want** Layer 3 semantic evaluations to emit visual score tables and claim-level diffs (faithfulness score, cosine similarity, unsupported claims) directly into the Allure report,  
**So that** prompt regressions and hallucinations are immediately explainable.

## Acceptance Criteria

- [x] Added Allure reporting integration (`allure-pytest`) in `tests/ai_eval/evaluators/reporting.py` with HTML cards and JSON payloads.
- [x] Each benchmark test attaches visual HTML diffs showing scores, threshold bars, retrieved context, ground truth vs. generated text, and a consolidated benchmark summary table.
- [x] Unsupported / hallucinated claims are highlighted clearly in red alongside grounded claims in green.
- [x] Verified locally (`12 passed in 0.17s` generating 17 HTML + 17 JSON Allure attachments).

## Implementation & Traceability

- `tests/ai_eval/evaluators/reporting.py`
- `tests/ai_eval/evaluators/__init__.py`
- `tests/ai_eval/test_benchmark.py`
- `tests/ai_eval/test_similarity.py`
- `tests/ai_eval/test_faithfulness.py`
