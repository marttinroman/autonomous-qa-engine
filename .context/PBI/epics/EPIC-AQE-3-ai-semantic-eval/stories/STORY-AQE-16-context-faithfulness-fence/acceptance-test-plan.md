# Acceptance Test Plan — STORY-AQE-16: Context Faithfulness Fence

- **Story:** `AQE-16` (`US 3.2` / `FR-010`) · **Epic:** `EPIC-AQE-3`
- **Triage Decision:** **REQUIRE veto** (AI safety / hallucination prevention)

## Refined Acceptance Criteria
1. Response is decomposed into atomic claims and checked against retrieved context chunks.
2. Unsupported claims are isolated in `hallucinated_claims` and set `hallucination_detected = True`.
3. `assert_faithfulness` raises `AssertionError` whenever score `< AI_FAITHFULNESS_THRESHOLD`.

## Test Scenarios
| ID | Type | Scenario | Expected Result |
| :--- | :--- | :--- | :--- |
| `ATP-16-01` | Positive | Fully grounded response | `score == 1.0`, `hallucination_detected is False`, `< 50ms` |
| `ATP-16-02` | Negative | Response injects fabricated claim | `score < 0.85`, fabricated claim isolated |
| `ATP-16-03` | Negative | `assert_faithfulness` on hallucinated claim | Raises `AssertionError` (`Context Faithfulness Gate Breached`) |
| `ATP-16-04` | Edge | Bullet-list response segmentation | Extracts all 3 atomic claims cleanly |
