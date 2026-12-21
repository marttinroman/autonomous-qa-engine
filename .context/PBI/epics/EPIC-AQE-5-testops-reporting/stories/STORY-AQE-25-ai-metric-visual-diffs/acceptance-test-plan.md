# Acceptance Test Plan — STORY-AQE-25: Visual AI Metric Diffs in Allure

- **Story:** `AQE-25` (`US 5.3` / `FR-019`) · **Epic:** `EPIC-AQE-5`
- **Triage Decision:** **Full Testing** (Risk Score: 6 — MEDIUM; HTML generation & AI observability)

## Refined Acceptance Criteria
1. `tests/ai_eval/evaluators/reporting.py` attaches HTML visual diff cards and JSON payloads via `allure.attach`.
2. Dynamic text fields are escaped via `html.escape()` to prevent HTML injection/XSS.
3. Hallucinated claims display in red; grounded claims in green; benchmark runs emit summary table.
4. Works seamlessly in local `.venv/bin/pytest` and CI `layer3-ai-eval`.

## Test Scenarios
| ID | Type | Scenario | Expected Result |
| :--- | :--- | :--- | :--- |
| `ATP-25-01` | Positive | Run `.venv/bin/pytest tests/ai_eval` | 12 passed; 17 HTML + 17 JSON Allure attachments generated |
| `ATP-25-02` | Edge | Adversarial case evaluated | HTML card shows `HALLUCINATION DETECTED` badge and red claim list |
| `ATP-25-03` | Security | Text containing `<script>` tags | Escaped safely by `html.escape()` in HTML attachment |
