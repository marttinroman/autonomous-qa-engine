# STORY-AQE-18: Configurable Semantic Thresholds

| Field | Value |
| :--- | :--- |
| **Story Key** | `AQE-18` |
| **Epic** | [`EPIC-AQE-3`](../../epic.md) (`EPIC-AQE-003`) |
| **PRD Ref** | `US 3.4` |
| **SRS Ref** | `FR-012` |
| **Priority** | Medium |
| **Status** | Done (Phase 3 Baseline) |
| **Persona** | Sofia Chen (VP of Engineering) |

## User Story

**As an** Engineering Manager (Sofia),  
**I want** configurable semantic threshold parameters (`AI_SIMILARITY_THRESHOLD`, `AI_FAITHFULNESS_THRESHOLD`),  
**So that** our team can enforce quality fences tailored to domain risk tolerance without changing test code.

## Acceptance Criteria

- [x] Thresholds are read from environment variables at Pytest startup via `conftest.py`.
- [x] Defaults apply cleanly (`0.80` similarity, `0.85` faithfulness) when env vars are unset.
- [x] CI workflow explicitly declares active threshold values in job `env`.

## Implementation & Traceability

- `tests/ai_eval/conftest.py`
- `.github/workflows/ci.yml`
- `.env.example`
