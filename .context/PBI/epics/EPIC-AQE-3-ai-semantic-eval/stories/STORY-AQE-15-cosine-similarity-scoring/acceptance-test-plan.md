# Acceptance Test Plan — STORY-AQE-15: Vector Cosine Similarity Scoring

- **Story:** `AQE-15` (`US 3.1` / `FR-009`) · **Epic:** `EPIC-AQE-3`
- **Triage Decision:** **Full Testing** (Risk Score: 6 — MEDIUM; core AI metric)

## Refined Acceptance Criteria
1. Identical strings yield `1.0`, unrelated strings score well below threshold, paraphrased strings score high.
2. Execution completes in `< 50ms` per evaluation.
3. Empty strings handled deterministically without division-by-zero crashes.

## Test Scenarios
| ID | Type | Scenario | Expected Result |
| :--- | :--- | :--- | :--- |
| `ATP-15-01` | Positive | Identical text pair | `score == 1.0`, `passed is True`, `duration_ms < 50` |
| `ATP-15-02` | Positive | Paraphrased QA text pair | `score >= 0.60`, `passed is True` |
| `ATP-15-03` | Negative | Unrelated text pair | `score < 0.40`, `passed is False` |
| `ATP-15-04` | Negative | `assert_similarity` below threshold | Raises `AssertionError` (`Semantic Similarity Gate Breached`) |
| `ATP-15-05` | Edge | Empty vs non-empty and both empty | Returns `0.0` (fail) and `1.0` (pass) respectively |
