# STORY-AQE-15: Vector Cosine Similarity Scoring

| Field | Value |
| :--- | :--- |
| **Story Key** | `AQE-15` |
| **Epic** | [`EPIC-AQE-3`](../../epic.md) (`EPIC-AQE-003`) |
| **PRD Ref** | `US 3.1` |
| **SRS Ref** | `FR-009`, `NFR-PERF-006`, `NFR-REL-005` |
| **Priority** | High |
| **Status** | Done (Phase 3 Baseline) |
| **Persona** | Marcus Vance (Full-Stack Engineer & RAG Builder) |

## User Story

**As a** RAG Builder (Marcus),  
**I want** automated vector embedding cosine similarity assertions between generated answers and ground truth,  
**So that** semantic drift is measured quantitatively whenever prompts or models change.

## Acceptance Criteria

- [x] Similarity evaluator computes normalized cosine similarity in range `[0.0, 1.0]`.
- [x] Evaluation executes in `< 50ms` per pair using fast local embeddings.
- [x] Empty inputs or mismatched vectors raise explicit validation errors.
- [x] Tests assert similarity `>= AI_SIMILARITY_THRESHOLD` (default `0.80`).

## Implementation & Traceability

- `tests/ai_eval/evaluators/similarity.py`
- `tests/ai_eval/test_similarity.py`
