"""
Unit Tests for Configurable Semantic Thresholds & Allure XSS Sanitization
(FR-012 / ATP-18-01..03, FR-019 / ATP-25-03)
"""

from __future__ import annotations

from typing import Any
from unittest.mock import patch

import allure
import pytest

from tests.ai_eval.evaluators import (
    ContextFaithfulnessEvaluator,
    CosineSimilarityEvaluator,
    FaithfulnessResult,
    SimilarityResult,
    attach_benchmark_summary,
    attach_faithfulness_report,
    attach_similarity_report,
)


@allure.epic("Layer 3: AI Semantic Evaluation")
@allure.feature("Threshold Validation & Report Security")
class TestThresholdsAndReportingSecurity:
    """Validates threshold bounds and HTML XSS escaping in Allure attachments."""

    def test_default_thresholds_when_env_unset(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.delenv("AI_SIMILARITY_THRESHOLD", raising=False)
        monkeypatch.delenv("AI_FAITHFULNESS_THRESHOLD", raising=False)

        sim = CosineSimilarityEvaluator()
        faith = ContextFaithfulnessEvaluator()

        assert sim.default_threshold == 0.80
        assert faith.default_threshold == 0.85

    def test_custom_valid_env_thresholds(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setenv("AI_SIMILARITY_THRESHOLD", "0.91")
        monkeypatch.setenv("AI_FAITHFULNESS_THRESHOLD", "0.95")

        sim = CosineSimilarityEvaluator()
        faith = ContextFaithfulnessEvaluator()

        assert sim.default_threshold == 0.91
        assert faith.default_threshold == 0.95

    @pytest.mark.parametrize("bad_value", ["0.0", "-0.25", "1.05", "85"])
    def test_out_of_range_env_thresholds_raise_value_error(
        self, monkeypatch: pytest.MonkeyPatch, bad_value: str
    ) -> None:
        monkeypatch.setenv("AI_SIMILARITY_THRESHOLD", bad_value)
        with pytest.raises(ValueError, match="Similarity threshold must be in range"):
            CosineSimilarityEvaluator()

        monkeypatch.setenv("AI_SIMILARITY_THRESHOLD", "0.80")
        monkeypatch.setenv("AI_FAITHFULNESS_THRESHOLD", bad_value)
        with pytest.raises(ValueError, match="Faithfulness threshold must be in range"):
            ContextFaithfulnessEvaluator()

    def test_html_attachments_escape_xss_payloads(self) -> None:
        malicious = '<script>alert("xss")</script><img src=x onerror=alert(1)>'
        captured: list[tuple[str, str, Any]] = []

        def fake_attach(body: str, name: str = "", attachment_type: Any = None) -> None:
            captured.append((body, name, attachment_type))

        sim_res = SimilarityResult(
            score=0.42,
            passed=False,
            threshold=0.80,
            duration_ms=1.2,
            generated_text=malicious,
            reference_text=malicious,
        )
        faith_res = FaithfulnessResult(
            score=0.0,
            passed=False,
            threshold=0.85,
            total_claims=1,
            supported_claims=[],
            hallucinated_claims=[malicious],
            duration_ms=1.5,
        )

        with patch("tests.ai_eval.evaluators.reporting.allure.attach", side_effect=fake_attach):
            attach_similarity_report(sim_res, name=malicious, case_id=malicious)
            attach_faithfulness_report(
                faith_res,
                context=[malicious],
                generated_text=malicious,
                name=malicious,
                case_id=malicious,
            )
            attach_benchmark_summary(
                [
                    {
                        "id": malicious,
                        "category": malicious,
                        "similarity": 0.42,
                        "faithfulness": 0.0,
                        "expected_outcome": malicious,
                        "as_expected": False,
                    }
                ],
                title=malicious,
            )

        html_bodies = [
            body for body, _, att_type in captured if att_type == allure.attachment_type.HTML
        ]
        assert len(html_bodies) == 3
        for html_body in html_bodies:
            assert "<script>" not in html_body
            assert "<img src=x" not in html_body
            assert "&lt;script&gt;" in html_body
