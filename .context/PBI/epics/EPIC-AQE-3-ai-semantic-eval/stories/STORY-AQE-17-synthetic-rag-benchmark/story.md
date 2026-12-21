# STORY-AQE-17: Synthetic RAG Regression Benchmark

| Field | Value |
| :--- | :--- |
| **Story Key** | `AQE-17` |
| **Epic** | [`EPIC-AQE-3`](../../epic.md) (`EPIC-AQE-003`) |
| **PRD Ref** | `US 3.3` |
| **SRS Ref** | `FR-011`, `NFR-REL-005` |
| **Priority** | High |
| **Status** | Done (Phase 3 Baseline) |
| **Persona** | Alex Rivera (Senior SDET) |

## User Story

**As an** SDET (Alex),  
**I want** a curated synthetic regression benchmark dataset covering positive, edge-case, and adversarial hallucination prompts,  
**So that** model and prompt updates can be regression-tested reproducibly in CI.

## Acceptance Criteria

- [x] Benchmark dataset lives in `tests/ai_eval/data/benchmark_cases.json`.
- [x] Dataset includes grounded positive cases, boundary cases, and adversarial hallucination injections.
- [x] Pytest runs all benchmark cases parametrically and achieves deterministic scoring.

## Implementation & Traceability

- `tests/ai_eval/data/benchmark_cases.json`
- `tests/ai_eval/test_benchmark.py`
