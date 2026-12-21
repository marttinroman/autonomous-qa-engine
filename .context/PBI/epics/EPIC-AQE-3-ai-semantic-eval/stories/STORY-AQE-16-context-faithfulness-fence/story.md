# STORY-AQE-16: Context Faithfulness Fence

| Field | Value |
| :--- | :--- |
| **Story Key** | `AQE-16` |
| **Epic** | [`EPIC-AQE-3`](../../epic.md) (`EPIC-AQE-003`) |
| **PRD Ref** | `US 3.2` |
| **SRS Ref** | `FR-010`, `NFR-REL-005`, `NFR-SEC-005` |
| **Priority** | Critical |
| **Status** | Done (Phase 3 Baseline) |
| **Persona** | Marcus Vance (AI Engineer) |

## User Story

**As an** AI Engineer (Marcus),  
**I want** a Context Faithfulness verification fence that checks if claims in generated responses are supported by retrieved context chunks,  
**So that** factual hallucinations are intercepted and blocked before merge.

## Acceptance Criteria

- [x] Decomposes generated response into atomic propositional claims.
- [x] Evaluates each claim against retrieved context passages and returns a faithfulness score (`supported / total`).
- [x] Identifies and reports unsupported/hallucinated claims explicitly on failure.
- [x] Fails quality gate when score drops below `AI_FAITHFULNESS_THRESHOLD` (default `0.85`).

## Implementation & Traceability

- `tests/ai_eval/evaluators/faithfulness.py`
- `tests/ai_eval/test_faithfulness.py`
