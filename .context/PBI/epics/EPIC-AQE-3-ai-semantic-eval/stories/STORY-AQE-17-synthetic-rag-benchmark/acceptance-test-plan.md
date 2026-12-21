# Acceptance Test Plan — STORY-AQE-17: Synthetic RAG Regression Benchmark

- **Story:** `AQE-17` (`US 3.3` / `FR-011`) · **Epic:** `EPIC-AQE-3`
- **Triage Decision:** **Full Testing** (Risk Score: 7 — MEDIUM; regression benchmark)

## Refined Acceptance Criteria
1. `benchmark_cases.json` contains `>= 3` positive grounded, `>= 2` adversarial injection, and boundary disclaimer cases.
2. Adversarial injections MUST fail faithfulness and flag hallucinated claims.
3. Each benchmark run attaches HTML/JSON summaries to Allure.

## Test Scenarios
| ID | Type | Scenario | Expected Result |
| :--- | :--- | :--- | :--- |
| `ATP-17-01` | Positive | `positive_grounded` cases | All pass similarity & faithfulness gates |
| `ATP-17-02` | Negative | `adversarial_injection` cases | All blocked with `hallucination_detected is True` |
| `ATP-17-03` | Edge | `boundary_case` disclaimer queries | Pass with grounded scope limitations |
