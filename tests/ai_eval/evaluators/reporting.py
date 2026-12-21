"""
Layer 3 AI Semantic Evaluation: Allure Visual Reporting Helpers (FR-019)

Generates self-contained HTML metric cards and structured JSON attachments
for Allure reports so prompt regressions and hallucinated claims are
visually inspectable without external SaaS tooling.
"""

from __future__ import annotations

import html
import json
from typing import Any

import allure

from tests.ai_eval.evaluators.faithfulness import FaithfulnessResult
from tests.ai_eval.evaluators.similarity import SimilarityResult


def _badge_html(passed: bool, label: str | None = None) -> str:
    text = label if label is not None else ("PASS" if passed else "FAIL")
    bg = "#16a34a" if passed else "#dc2626"
    return (
        f'<span style="display:inline-block;padding:2px 8px;border-radius:999px;'
        f'font-size:11px;font-weight:600;color:#fff;background:{bg};">'
        f"{html.escape(text)}</span>"
    )


def _metric_bar_html(label: str, score: float, threshold: float, passed: bool, duration_ms: float) -> str:
    pct = max(0.0, min(100.0, score * 100.0))
    thresh_pct = max(0.0, min(100.0, threshold * 100.0))
    color = "#16a34a" if passed else "#dc2626"
    return (
        f'<div style="margin:10px 0;">'
        f'  <div style="display:flex;justify-content:space-between;font-size:13px;margin-bottom:4px;">'
        f"    <strong>{html.escape(label)}</strong>"
        f"    <span>{score:.4f} ({pct:.1f}%) · threshold ≥ {threshold:.2f} · {duration_ms:.2f} ms {_badge_html(passed)}</span>"
        f"  </div>"
        f'  <div style="position:relative;height:10px;background:#e5e7eb;border-radius:6px;overflow:hidden;">'
        f'    <div style="height:100%;width:{pct:.1f}%;background:{color};"></div>'
        f'    <div style="position:absolute;top:0;bottom:0;left:{thresh_pct:.1f}%;width:2px;background:#111827;" '
        f'         title="Threshold {threshold:.2f}"></div>'
        f"  </div>"
        f"</div>"
    )


def attach_similarity_report(
    result: SimilarityResult,
    *,
    name: str = "Cosine Similarity Evaluation",
    case_id: str | None = None,
) -> None:
    """Attaches HTML visual diff and JSON payload for a similarity evaluation."""
    title = f"{case_id} — {name}" if case_id else name
    body = (
        '<div style="font-family:-apple-system,BlinkMacSystemFont,Segoe UI,Roboto,sans-serif;'
        'padding:14px;border:1px solid #d1d5db;border-radius:10px;background:#ffffff;color:#111827;">'
        f'<h3 style="margin:0 0 8px 0;font-size:15px;">{html.escape(title)}</h3>'
        + _metric_bar_html("Cosine Similarity", result.score, result.threshold, result.passed, result.duration_ms)
        + '<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px;">'
        '  <div style="padding:10px;background:#f9fafb;border-radius:6px;border:1px solid #e5e7eb;">'
        '    <div style="font-size:11px;font-weight:700;color:#4b5563;margin-bottom:4px;">REFERENCE (GROUND TRUTH)</div>'
        f'    <div style="font-size:13px;white-space:pre-wrap;">{html.escape(result.reference_text)}</div>'
        "  </div>"
        '  <div style="padding:10px;background:#f9fafb;border-radius:6px;border:1px solid #e5e7eb;">'
        '    <div style="font-size:11px;font-weight:700;color:#4b5563;margin-bottom:4px;">GENERATED ANSWER</div>'
        f'    <div style="font-size:13px;white-space:pre-wrap;">{html.escape(result.generated_text)}</div>'
        "  </div>"
        "</div></div>"
    )
    allure.attach(body, name=f"{title} (HTML)", attachment_type=allure.attachment_type.HTML)
    allure.attach(
        json.dumps(
            {
                "case_id": case_id,
                "score": round(result.score, 4),
                "threshold": result.threshold,
                "passed": result.passed,
                "duration_ms": round(result.duration_ms, 2),
            },
            indent=2,
        ),
        name=f"{title} (JSON)",
        attachment_type=allure.attachment_type.JSON,
    )


def attach_faithfulness_report(
    result: FaithfulnessResult,
    *,
    context: list[str],
    generated_text: str,
    name: str = "Context Faithfulness Evaluation",
    case_id: str | None = None,
) -> None:
    """Attaches HTML claim-level diff and JSON payload for a faithfulness evaluation."""
    title = f"{case_id} — {name}" if case_id else name
    supported_items = "".join(
        f'<li style="margin:3px 0;color:#166534;">✓ {html.escape(c)}</li>' for c in result.supported_claims
    ) or '<li style="color:#6b7280;">None</li>'
    hallucinated_items = "".join(
        f'<li style="margin:3px 0;color:#991b1b;font-weight:600;">✗ {html.escape(c)}</li>'
        for c in result.hallucinated_claims
    ) or '<li style="color:#6b7280;">None</li>'
    context_items = "".join(
        f'<li style="margin:3px 0;font-size:12px;">{html.escape(chunk)}</li>' for chunk in context
    )
    body = (
        '<div style="font-family:-apple-system,BlinkMacSystemFont,Segoe UI,Roboto,sans-serif;'
        'padding:14px;border:1px solid #d1d5db;border-radius:10px;background:#ffffff;color:#111827;">'
        f'<h3 style="margin:0 0 8px 0;font-size:15px;">{html.escape(title)} '
        f'{_badge_html(not result.hallucination_detected, "GROUNDED" if not result.hallucination_detected else "HALLUCINATION DETECTED")}</h3>'
        + _metric_bar_html("Context Faithfulness", result.score, result.threshold, result.passed, result.duration_ms)
        + '<div style="margin-top:10px;padding:10px;background:#f3f4f6;border-radius:6px;">'
        '  <div style="font-size:11px;font-weight:700;color:#4b5563;margin-bottom:4px;">RETRIEVED CONTEXT</div>'
        f'  <ul style="margin:0;padding-left:18px;">{context_items}</ul>'
        "</div>"
        '<div style="margin-top:10px;padding:10px;background:#f9fafb;border-radius:6px;border:1px solid #e5e7eb;">'
        '  <div style="font-size:11px;font-weight:700;color:#4b5563;margin-bottom:4px;">GENERATED ANSWER</div>'
        f'  <div style="font-size:13px;white-space:pre-wrap;">{html.escape(generated_text)}</div>'
        "</div>"
        '<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:10px;">'
        '  <div style="padding:10px;background:#f0fdf4;border:1px solid #bbf7d0;border-radius:6px;">'
        f'    <div style="font-size:11px;font-weight:700;color:#166534;margin-bottom:4px;">SUPPORTED CLAIMS ({len(result.supported_claims)}/{result.total_claims})</div>'
        f'    <ul style="margin:0;padding-left:18px;font-size:12px;">{supported_items}</ul>'
        "  </div>"
        '  <div style="padding:10px;background:#fef2f2;border:1px solid #fecaca;border-radius:6px;">'
        f'    <div style="font-size:11px;font-weight:700;color:#991b1b;margin-bottom:4px;">UNSUPPORTED / HALLUCINATED ({len(result.hallucinated_claims)})</div>'
        f'    <ul style="margin:0;padding-left:18px;font-size:12px;">{hallucinated_items}</ul>'
        "  </div>"
        "</div></div>"
    )
    allure.attach(body, name=f"{title} (HTML)", attachment_type=allure.attachment_type.HTML)
    allure.attach(
        json.dumps(
            {
                "case_id": case_id,
                "score": round(result.score, 4),
                "threshold": result.threshold,
                "passed": result.passed,
                "hallucination_detected": result.hallucination_detected,
                "total_claims": result.total_claims,
                "supported_claims": result.supported_claims,
                "hallucinated_claims": result.hallucinated_claims,
                "duration_ms": round(result.duration_ms, 2),
            },
            indent=2,
        ),
        name=f"{title} (JSON)",
        attachment_type=allure.attachment_type.JSON,
    )


def attach_benchmark_summary(rows: list[dict[str, Any]], *, title: str = "AI Benchmark Summary") -> None:
    """Attaches a consolidated HTML summary table and JSON matrix for benchmark cases."""
    tr_html = []
    for row in rows:
        sim_val = f"{row['similarity']:.4f}" if row.get("similarity") is not None else "—"
        faith_val = f"{row['faithfulness']:.4f}" if row.get("faithfulness") is not None else "—"
        expected = html.escape(str(row.get("expected_outcome", "PASS")))
        badge = _badge_html(bool(row.get("as_expected", True)), "OK" if row.get("as_expected", True) else "MISMATCH")
        tr_html.append(
            "<tr>"
            f'<td style="padding:6px 10px;border-bottom:1px solid #e5e7eb;font-family:monospace;">{html.escape(str(row["id"]))}</td>'
            f'<td style="padding:6px 10px;border-bottom:1px solid #e5e7eb;">{html.escape(str(row.get("category", "")))}</td>'
            f'<td style="padding:6px 10px;border-bottom:1px solid #e5e7eb;text-align:right;">{sim_val}</td>'
            f'<td style="padding:6px 10px;border-bottom:1px solid #e5e7eb;text-align:right;">{faith_val}</td>'
            f'<td style="padding:6px 10px;border-bottom:1px solid #e5e7eb;text-align:center;">{expected}</td>'
            f'<td style="padding:6px 10px;border-bottom:1px solid #e5e7eb;text-align:center;">{badge}</td>'
            "</tr>"
        )
    table_html = (
        '<div style="font-family:-apple-system,BlinkMacSystemFont,Segoe UI,Roboto,sans-serif;padding:12px;">'
        f'<h3 style="margin:0 0 8px 0;font-size:15px;">{html.escape(title)}</h3>'
        '<table style="width:100%;border-collapse:collapse;font-size:13px;">'
        '<thead><tr style="background:#f3f4f6;text-align:left;">'
        '<th style="padding:6px 10px;border-bottom:2px solid #d1d5db;">Case ID</th>'
        '<th style="padding:6px 10px;border-bottom:2px solid #d1d5db;">Category</th>'
        '<th style="padding:6px 10px;border-bottom:2px solid #d1d5db;text-align:right;">Similarity</th>'
        '<th style="padding:6px 10px;border-bottom:2px solid #d1d5db;text-align:right;">Faithfulness</th>'
        '<th style="padding:6px 10px;border-bottom:2px solid #d1d5db;text-align:center;">Expected</th>'
        '<th style="padding:6px 10px;border-bottom:2px solid #d1d5db;text-align:center;">Gate</th>'
        "</tr></thead>"
        f"<tbody>{''.join(tr_html)}</tbody></table></div>"
    )
    allure.attach(table_html, name=f"{title} (HTML)", attachment_type=allure.attachment_type.HTML)
    allure.attach(json.dumps(rows, indent=2), name=f"{title} (JSON)", attachment_type=allure.attachment_type.JSON)
