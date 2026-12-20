"""
Executive Report Generator -- ForgeGuard Thesis System
=======================================================
Generates A4 ReportLab PDF reports and ASCII CSV exports strictly aligned with
SOP 1 -> SOP 2 -> SOP 3 -> SOP 4 -> SOP 5, using pure ASCII text (no emojis,
no unicode dashes, no peso sign U+20B1; currency written as PHP, plus/minus
written as +/-) so Helvetica renders cleanly across all PDF viewers.
"""

from __future__ import annotations

import csv
import io
from datetime import datetime
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
from reportlab.graphics.charts.barcharts import VerticalBarChart
from reportlab.graphics.shapes import Drawing, Rect, String
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    HRFlowable,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

# Brand Palette (Executive Navy / Slate / Semantic Accents)
NAVY = colors.HexColor("#1B365D")
NAVY_DARK = colors.HexColor("#0B162C")
COBALT = colors.HexColor("#1D4ED8")
SLATE = colors.HexColor("#334155")
MUTED = colors.HexColor("#64748B")
BORDER = colors.HexColor("#CBD5E1")
BG_LIGHT = colors.HexColor("#F1F5F9")
BG_ALT = colors.HexColor("#F8FAFC")
BG_TINT = colors.HexColor("#E8EEF7")
EMERALD = colors.HexColor("#047857")
EMERALD_BG = colors.HexColor("#ECFDF5")
CRIMSON = colors.HexColor("#BE123C")
CRIMSON_BG = colors.HexColor("#FFF1F2")
AMBER = colors.HexColor("#B45309")
AMBER_BG = colors.HexColor("#FFFBEB")

MODELS_ORDER: List[Tuple[str, str]] = [
    ("Basic_CNN", "Basic CNN"),
    ("MobileNetV2", "MobileNetV2"),
    ("ResNet50", "ResNet50"),
]


def _ascii_clean(value: Any) -> str:
    """Force clean ASCII-safe text for ReportLab Helvetica and CSV output."""
    if value is None:
        return ""
    text = str(value)
    replacements = {
        "\u2013": "-",
        "\u2014": "-",
        "\u2212": "-",
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u20b1": "PHP ",
        "\u00b1": "+/-",
        "\u2026": "...",
        "\u00d7": "x",
        "\u2192": "->",
        "\u2265": ">=",
        "\u2264": "<=",
        "\u00a0": " ",
        "\u00b5": "u",
        "\u03bc": "mean",
        "\u03c3": "SD",
    }
    for src, dst in replacements.items():
        text = text.replace(src, dst)
    # Strip any remaining non-ASCII bytes cleanly
    return text.encode("ascii", errors="ignore").decode("ascii")


def _fmt_pct(mean_val: float, std_val: Optional[float] = None, decimals: int = 2) -> str:
    if std_val is None:
        return f"{mean_val * 100.0:.{decimals}f}%"
    return f"{mean_val * 100.0:.{decimals}f}% +/- {std_val * 100.0:.{decimals}f}%"


def _fmt_num(mean_val: float, std_val: Optional[float] = None, unit: str = "", decimals: int = 2) -> str:
    suffix = f" {unit}" if unit else ""
    if std_val is None:
        return f"{mean_val:.{decimals}f}{suffix}"
    return f"{mean_val:.{decimals}f} +/- {std_val:.{decimals}f}{suffix}"


def compute_sop2_metrics(metrics: Dict[str, Any]) -> Dict[str, Any]:
    """
    Compute exact Section 2.8 SOP 2 subtype-specific accuracy and recall from seed_runs.

    Formulas (per seed):
      Accuracy_edited    = (edited_tp + tn) / (edited_tp + tn + fp + edited_fn)
      Accuracy_generated = (gen_tp + tn) / (gen_tp + tn + fp + gen_fn)
      Recall_edited      = edited_tp / (edited_tp + edited_fn)
      Recall_generated   = gen_tp / (gen_tp + gen_fn)
      Specificity_auth   = tn / (tn + fp)

    Uses ddof=0 (population SD) across seeds to match evaluate_balanced_5seeds.py.
    Returns a dict keyed by model/condition keys (e.g. 'Basic_CNN', 'Basic_CNN_Compressed', ...)
    with 'by_condition' convenience nesting as well? No -- keep top-level keys clean and
    predictable: every key in `metrics` that has `seed_runs` maps to its computed summary dict.
    """
    results: Dict[str, Any] = {}
    for key, entry in metrics.items():
        if not isinstance(entry, dict):
            continue
        seed_runs = entry.get("seed_runs")
        if not seed_runs:
            continue

        ed_accs: List[float] = []
        gen_accs: List[float] = []
        ed_recs: List[float] = []
        gen_recs: List[float] = []
        auth_specs: List[float] = []
        per_seed: List[Dict[str, Any]] = []

        for r in seed_runs:
            ed_tp = int(r.get("edited_tp", 0))
            ed_fn = int(r.get("edited_fn", 0))
            gen_tp = int(r.get("gen_tp", 0))
            gen_fn = int(r.get("gen_fn", 0))
            tn = int(r.get("tn", 0))
            fp = int(r.get("fp", 0))

            ed_acc_denom = ed_tp + tn + fp + ed_fn
            gen_acc_denom = gen_tp + tn + fp + gen_fn
            ed_rec_denom = ed_tp + ed_fn
            gen_rec_denom = gen_tp + gen_fn
            auth_denom = tn + fp

            ed_acc = (ed_tp + tn) / ed_acc_denom if ed_acc_denom > 0 else 0.0
            gen_acc = (gen_tp + tn) / gen_acc_denom if gen_acc_denom > 0 else 0.0
            ed_rec = ed_tp / ed_rec_denom if ed_rec_denom > 0 else float(r.get("edited_recall", 0.0))
            gen_rec = gen_tp / gen_rec_denom if gen_rec_denom > 0 else float(r.get("generated_recall", 0.0))
            auth_spec = tn / auth_denom if auth_denom > 0 else float(r.get("authentic_specificity", 0.0))

            ed_accs.append(ed_acc)
            gen_accs.append(gen_acc)
            ed_recs.append(ed_rec)
            gen_recs.append(gen_rec)
            auth_specs.append(auth_spec)

            per_seed.append({
                "seed": int(r.get("seed", 0)),
                "edited_tp": ed_tp,
                "edited_fn": ed_fn,
                "gen_tp": gen_tp,
                "gen_fn": gen_fn,
                "tn": tn,
                "fp": fp,
                "edited_accuracy": round(ed_acc, 6),
                "generated_accuracy": round(gen_acc, 6),
                "edited_recall": round(ed_rec, 6),
                "generated_recall": round(gen_rec, 6),
                "authentic_specificity": round(auth_spec, 6),
            })

        last_seed = per_seed[-1] if per_seed else {}
        results[key] = {
            "architecture": _ascii_clean(entry.get("architecture", key)),
            "condition": _ascii_clean(entry.get("condition", "Compressed" if key.endswith("_Compressed") else "Standard")),
            "n_seeds": len(per_seed),
            "n_edited": int(last_seed.get("edited_tp", 0) + last_seed.get("edited_fn", 0)),
            "n_generated": int(last_seed.get("gen_tp", 0) + last_seed.get("gen_fn", 0)),
            "n_authentic": int(last_seed.get("tn", 0) + last_seed.get("fp", 0)),
            "edited_accuracy_mean": round(float(np.mean(ed_accs)), 4),
            "edited_accuracy_std": round(float(np.std(ed_accs, ddof=0)), 4),
            "generated_accuracy_mean": round(float(np.mean(gen_accs)), 4),
            "generated_accuracy_std": round(float(np.std(gen_accs, ddof=0)), 4),
            "edited_recall_mean": round(float(np.mean(ed_recs)), 4),
            "edited_recall_std": round(float(np.std(ed_recs, ddof=0)), 4),
            "generated_recall_mean": round(float(np.mean(gen_recs)), 4),
            "generated_recall_std": round(float(np.std(gen_recs, ddof=0)), 4),
            "authentic_specificity_mean": round(float(np.mean(auth_specs)), 4),
            "authentic_specificity_std": round(float(np.std(auth_specs, ddof=0)), 4),
            "per_seed": per_seed,
        }
    return results


def _build_styles() -> Dict[str, ParagraphStyle]:
    base = getSampleStyleSheet()
    return {
        "title": ParagraphStyle(
            "FGTitle",
            parent=base["Title"],
            fontName="Helvetica-Bold",
            fontSize=19,
            leading=23,
            textColor=colors.white,
            alignment=0,
            spaceAfter=3,
        ),
        "subtitle": ParagraphStyle(
            "FGSubtitle",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=9.5,
            leading=13,
            textColor=colors.HexColor("#DCE6F5"),
            spaceAfter=0,
        ),
        "h1": ParagraphStyle(
            "FGH1",
            parent=base["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=12.5,
            leading=16,
            textColor=NAVY,
            spaceBefore=12,
            spaceAfter=4,
        ),
        "h2": ParagraphStyle(
            "FGH2",
            parent=base["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=9.8,
            leading=13,
            textColor=SLATE,
            spaceBefore=8,
            spaceAfter=3,
        ),
        "body": ParagraphStyle(
            "FGBody",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=8.7,
            leading=12.2,
            textColor=SLATE,
            spaceAfter=4,
        ),
        "small": ParagraphStyle(
            "FGSmall",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=7.6,
            leading=10.4,
            textColor=MUTED,
            spaceAfter=2,
        ),
        "kpi_val": ParagraphStyle(
            "FGKpiVal",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=13,
            leading=16,
            textColor=NAVY,
            alignment=1,
        ),
        "kpi_lbl": ParagraphStyle(
            "FGKpiLbl",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=7.2,
            leading=9,
            textColor=MUTED,
            alignment=1,
        ),
        "badge_ok": ParagraphStyle(
            "FGBadgeOk",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=8.2,
            leading=11,
            textColor=EMERALD,
        ),
        "badge_bad": ParagraphStyle(
            "FGBadgeBad",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=8.2,
            leading=11,
            textColor=CRIMSON,
        ),
    }


def _std_table_style(header_bg=NAVY) -> TableStyle:
    return TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 7.8),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 1), (-1, -1), 7.7),
        ("TEXTCOLOR", (0, 1), (-1, -1), SLATE),
        ("ALIGN", (1, 0), (-1, -1), "CENTER"),
        ("ALIGN", (0, 0), (0, -1), "LEFT"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, BG_ALT]),
        ("GRID", (0, 0), (-1, -1), 0.45, BORDER),
        ("TOPPADDING", (0, 0), (-1, -1), 3.3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.3),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ])


def _page_chrome(canvas, doc, title_text: str):
    canvas.saveState()
    page_w, page_h = A4
    # Thin navy accent bar at top of continuation pages
    if doc.page > 1:
        canvas.setFillColor(NAVY)
        canvas.rect(0, page_h - 6 * mm, page_w, 6 * mm, stroke=0, fill=1)
        canvas.setFont("Helvetica", 7.2)
        canvas.setFillColor(MUTED)
        canvas.drawString(16 * mm, page_h - 11.5 * mm, _ascii_clean(title_text))
        canvas.drawRightString(page_w - 16 * mm, page_h - 11.5 * mm, "ForgeGuard Empirical Report")
    # Footer
    canvas.setStrokeColor(BORDER)
    canvas.setLineWidth(0.5)
    canvas.line(16 * mm, 13 * mm, page_w - 16 * mm, 13 * mm)
    canvas.setFont("Helvetica", 7.2)
    canvas.setFillColor(MUTED)
    canvas.drawString(
        16 * mm,
        8.5 * mm,
        "ForgeGuard | Receipt or Deceit (NDMC CITE - BSCS Thesis) | Image-only screening support.",
    )
    canvas.drawRightString(page_w - 16 * mm, 8.5 * mm, f"Page {doc.page}")
    canvas.restoreState()


def _grouped_bar_drawing(
    categories: List[str],
    series_data: List[List[float]],
    series_labels: List[str],
    series_colors: List[colors.Color],
    value_max: float = 100.0,
    value_step: Optional[float] = None,
    width: float = 490,
    height: float = 148,
    unit_suffix: str = "%",
) -> Drawing:
    drawing = Drawing(width, height)
    drawing.hAlign = "CENTER"
    drawing.add(Rect(0, 0, width, height, fillColor=colors.white, strokeColor=BORDER, strokeWidth=0.5))

    chart = VerticalBarChart()
    chart.x = 44
    chart.y = 24
    chart.width = width - 64
    chart.height = height - 56
    chart.data = series_data
    chart.categoryAxis.categoryNames = [_ascii_clean(c) for c in categories]
    chart.categoryAxis.labels.fontName = "Helvetica"
    chart.categoryAxis.labels.fontSize = 7.8
    chart.categoryAxis.labels.fillColor = SLATE
    chart.valueAxis.valueMin = 0
    chart.valueAxis.valueMax = value_max
    if value_step is not None and value_step > 0:
        chart.valueAxis.valueStep = value_step
    else:
        chart.valueAxis.valueStep = round(value_max / 4.0, 2) if value_max > 0 else 25
    chart.valueAxis.labels.fontName = "Helvetica"
    chart.valueAxis.labels.fontSize = 7.2
    chart.valueAxis.labels.fillColor = MUTED
    escaped_unit = unit_suffix.replace("%", "%%")
    chart.valueAxis.labelTextFormat = f"%g{escaped_unit}"
    chart.valueAxis.visibleGrid = True
    chart.valueAxis.gridStrokeColor = colors.HexColor("#E2E8F0")
    chart.valueAxis.gridStrokeWidth = 0.4
    chart.groupSpacing = 14
    chart.barSpacing = 3
    chart.barLabels.fontName = "Helvetica-Bold"
    chart.barLabels.fontSize = 6.3
    chart.barLabels.fillColor = SLATE
    chart.barLabels.dy = 2.5
    chart.barLabelFormat = "%.1f"

    for i, col in enumerate(series_colors):
        chart.bars[i].fillColor = col
        chart.bars[i].strokeColor = None

    drawing.add(chart)

    # Legend at top with comfortable clearance above 100% bar labels
    lx = 44
    ly = height - 13
    for label, col in zip(series_labels, series_colors):
        drawing.add(Rect(lx, ly - 1, 8, 8, fillColor=col, strokeColor=None))
        drawing.add(String(lx + 11, ly, _ascii_clean(label), fontName="Helvetica", fontSize=7.3, fillColor=SLATE))
        lx += 11 + len(label) * 4.4 + 16

    return drawing


def _make_section_header(num_label: str, title: str, styles: Dict[str, ParagraphStyle]) -> Table:
    tbl = Table(
        [[
            Paragraph(f"<font color='#FFFFFF'><b>{_ascii_clean(num_label)}</b></font>", ParagraphStyle(
                "Badge", fontName="Helvetica-Bold", fontSize=8.0, textColor=colors.white, alignment=1,
            )),
            Paragraph(f"<b>{_ascii_clean(title)}</b>", ParagraphStyle(
                "SecTitle", fontName="Helvetica-Bold", fontSize=11.0, textColor=NAVY,
            )),
        ]],
        colWidths=[20 * mm, 158 * mm],
    )
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, 0), NAVY),
        ("BACKGROUND", (1, 0), (1, 0), BG_TINT),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("LINEBELOW", (0, 0), (-1, 0), 1.2, NAVY),
    ]))
    return tbl


def _confusion_table(arch_label: str, cond_label: str, cm: Dict[str, int]) -> Table:
    tn = int(cm.get("tn", 0))
    fp = int(cm.get("fp", 0))
    fn = int(cm.get("fn", 0))
    tp = int(cm.get("tp", 0))
    data = [
        [f"{_ascii_clean(arch_label)} ({_ascii_clean(cond_label)})", "", ""],
        ["Actual \\ Pred.", "Pred. Auth.", "Pred. Forged"],
        ["Authentic", f"TN = {tn}", f"FP = {fp}"],
        ["Forged", f"FN = {fn}", f"TP = {tp}"],
    ]
    t = Table(data, colWidths=[20 * mm, 18.5 * mm, 18.5 * mm])
    t.setStyle(TableStyle([
        ("SPAN", (0, 0), (-1, 0)),
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 7.0),
        ("ALIGN", (0, 0), (-1, 0), "CENTER"),
        ("BACKGROUND", (0, 1), (-1, 1), BG_TINT),
        ("TEXTCOLOR", (0, 1), (-1, 1), NAVY),
        ("FONTNAME", (0, 1), (-1, 1), "Helvetica-Bold"),
        ("FONTSIZE", (0, 1), (-1, -1), 6.5),
        ("FONTNAME", (0, 2), (0, -1), "Helvetica-Bold"),
        ("TEXTCOLOR", (0, 2), (0, -1), SLATE),
        ("BACKGROUND", (1, 2), (1, 2), EMERALD_BG),
        ("TEXTCOLOR", (1, 2), (1, 2), EMERALD),
        ("BACKGROUND", (2, 3), (2, 3), EMERALD_BG),
        ("TEXTCOLOR", (2, 3), (2, 3), EMERALD),
        ("BACKGROUND", (2, 2), (2, 2), CRIMSON_BG if fp > 0 else colors.white),
        ("BACKGROUND", (1, 3), (1, 3), CRIMSON_BG if fn > 0 else colors.white),
        ("ALIGN", (1, 1), (-1, -1), "CENTER"),
        ("ALIGN", (0, 1), (0, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("GRID", (0, 0), (-1, -1), 0.4, BORDER),
        ("TOPPADDING", (0, 0), (-1, -1), 3.0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.0),
        ("LEFTPADDING", (0, 0), (-1, -1), 2.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 2.5),
    ]))
    return t


def generate_sop_comparison_pdf(
    metrics: Dict[str, Any],
    model_info: Optional[Dict[str, Any]] = None,
) -> bytes:
    """
    Generate an A4 executive PDF comparing Basic CNN, MobileNetV2, and ResNet50
    arranged strictly in order: SOP 1 -> SOP 2 -> SOP 3 -> SOP 4 -> SOP 5.
    """
    buf = io.BytesIO()
    info = model_info or {}
    sop2 = compute_sop2_metrics(metrics)
    styles = _build_styles()
    doc_title = "ForgeGuard Model Comparison Report (SOP 1 to SOP 5)"

    doc = SimpleDocTemplate(
        buf,
        pagesize=A4,
        leftMargin=16 * mm,
        rightMargin=16 * mm,
        topMargin=14 * mm,
        bottomMargin=16 * mm,
        title=doc_title,
        author="ForgeGuard - NDMC CITE BSCS Thesis",
    )

    story: List[Any] = []
    timestamp = _ascii_clean(info.get("generated_at") or datetime.now().strftime("%Y-%m-%d %H:%M"))
    test_size = int(info.get("test_size") or metrics.get("Basic_CNN", {}).get("test_size", 225))
    n_seeds = int(info.get("n_seeds") or len(metrics.get("Basic_CNN", {}).get("seed_runs", [])) or 5)

    # Executive Cover Banner
    banner = Table(
        [[
            Paragraph(
                "ForgeGuard Empirical Benchmark Report<br/>"
                "<font size='10' color='#DCE6F5'>Cross-Architecture CNN Comparison (SOP 1 -> SOP 2 -> SOP 3 -> SOP 4 -> SOP 5)</font>",
                styles["title"],
            )
        ]],
        colWidths=[178 * mm],
    )
    banner.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), NAVY),
        ("TOPPADDING", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
        ("LEFTPADDING", (0, 0), (-1, -1), 14),
        ("RIGHTPADDING", (0, 0), (-1, -1), 14),
        ("LINEBELOW", (0, 0), (-1, -1), 3, COBALT),
    ]))
    story.append(banner)
    story.append(Spacer(1, 5))

    meta_text = _ascii_clean(
        f"Thesis: Receipt or Deceit: A Cross-Architecture Analysis of Convolutional Neural Network Models in Detecting Forged Digital Transaction Receipts | "
        f"Pipeline: ELA (JPEG Q=90, 15.0x) + 224x224 bilinear / 255.0 | "
        f"Evaluation: {n_seeds}-seed stratified test partition (N={test_size}: 112 Authentic, 56 Edited, 57 Generated) | "
        f"Generated: {timestamp}"
    )
    story.append(Paragraph(meta_text, styles["small"]))
    story.append(Spacer(1, 4))

    # Top KPI Summary Strip
    bc_std = metrics.get("Basic_CNN", {})
    bc_cmp = metrics.get("Basic_CNN_Compressed", {})
    winner_name = _ascii_clean(info.get("recommended_model") or bc_std.get("architecture", "Basic CNN"))
    kpi_tbl = Table(
        [[
            Paragraph(f"<b>{winner_name}</b>", styles["kpi_val"]),
            Paragraph(f"<b>{bc_std.get('composite_score_pct', 0.0):.2f}%</b>", styles["kpi_val"]),
            Paragraph(f"<b>{bc_std.get('accuracy', 0.0) * 100:.2f}%</b>", styles["kpi_val"]),
            Paragraph(f"<b>{bc_cmp.get('accuracy', 0.0) * 100:.2f}%</b>", styles["kpi_val"]),
        ], [
            Paragraph("RECOMMENDED MODEL (SOP 5)", styles["kpi_lbl"]),
            Paragraph("COMPOSITE SCORE", styles["kpi_lbl"]),
            Paragraph("STANDARD ACCURACY", styles["kpi_lbl"]),
            Paragraph("COMPRESSED ACCURACY", styles["kpi_lbl"]),
        ]],
        colWidths=[44.5 * mm] * 4,
    )
    kpi_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), BG_LIGHT),
        ("BOX", (0, 0), (-1, -1), 0.7, BORDER),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, BORDER),
        ("LINEABOVE", (0, 0), (-1, 0), 2.0, COBALT),
        ("TOPPADDING", (0, 0), (-1, 0), 7),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 1),
        ("TOPPADDING", (0, 1), (-1, 1), 1),
        ("BOTTOMPADDING", (0, 1), (-1, 1), 6),
    ]))
    story.append(kpi_tbl)
    story.append(Spacer(1, 8))

    # =========================================================================
    # SOP 1: Overall Detection Performance (Precision, Recall, F1, Accuracy)
    # =========================================================================
    story.append(_make_section_header("SOP 1", "Overall Detection Performance & Confusion Matrices", styles))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        _ascii_clean(
            f"Evaluates Precision, Recall, F1-Score, and Accuracy across {n_seeds} independent stratified test seeds "
            f"(N={test_size} receipts per seed) for Standard (original high-resolution) and Messenger-Compressed conditions. "
            "Values are reported as mean +/- SD (population standard deviation, ddof=0)."
        ),
        styles["body"],
    ))

    sop1_rows = [["Architecture", "Condition", "Accuracy", "Precision", "Recall", "F1-Score", "Specificity"]]
    for cond_label, suffix in [("Standard", ""), ("Compressed", "_Compressed")]:
        for base_key, label in MODELS_ORDER:
            entry = metrics.get(f"{base_key}{suffix}")
            if not entry:
                continue
            sop1_rows.append([
                label,
                cond_label,
                _fmt_pct(entry["accuracy"], entry.get("accuracy_std")),
                _fmt_pct(entry["precision"], entry.get("precision_std")),
                _fmt_pct(entry["recall"], entry.get("recall_std")),
                _fmt_pct(entry["f1_score"], entry.get("f1_std")),
                _fmt_pct(entry["authentic_specificity"], entry.get("authentic_specificity_std")),
            ])
    t_sop1 = Table(sop1_rows, colWidths=[26 * mm, 21 * mm, 29 * mm, 25 * mm, 25 * mm, 26 * mm, 26 * mm])
    t_sop1.setStyle(_std_table_style())
    story.append(t_sop1)
    story.append(Spacer(1, 6))

    story.append(Paragraph("Mean Rounded Confusion Matrices (Authentic vs. Forged)", styles["h2"]))
    cm_grid = []
    for cond_label, suffix in [("Standard", ""), ("Compressed", "_Compressed")]:
        row_cards = []
        for base_key, label in MODELS_ORDER:
            entry = metrics.get(f"{base_key}{suffix}", {})
            row_cards.append(_confusion_table(label, cond_label, entry.get("confusion", {})))
        cm_grid.append(row_cards)
    cm_outer = Table(cm_grid, colWidths=[59.3 * mm, 59.3 * mm, 59.3 * mm])
    cm_outer.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 1.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 1.5),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
    ]))
    story.append(cm_outer)
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "Note: ResNet50 collapsed to predicting all inputs as Authentic (TP=0, FN=113) under both conditions, yielding 49.78% accuracy and 0.00% Precision/Recall/F1.",
        styles["small"],
    ))

    # =========================================================================
    # SOP 2: Forgery Subtype Analysis (Edited vs. Generated)
    # =========================================================================
    story.append(PageBreak())
    story.append(_make_section_header("SOP 2", "Forgery Subtype Accuracy & Recall (Edited vs. Generated)", styles))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        _ascii_clean(
            "Section 2.8 subtype accuracy isolates each forgery subtype against the Authentic pool (112 Authentic per seed): "
            "Accuracy_edited = (edited_tp + tn) / (edited_tp + tn + fp + edited_fn); "
            "Accuracy_generated = (gen_tp + tn) / (gen_tp + tn + fp + gen_fn). "
            "Forged-class subtype recalls measure detection rates within Digitally Edited (n=56) and Programmatically Generated (n=57) subsets."
        ),
        styles["body"],
    ))

    sop2_rows = [[
        "Architecture", "Condition",
        "Edited Acc.\n(Mean +/- SD)", "Generated Acc.\n(Mean +/- SD)",
        "Edited Recall\n(Mean +/- SD)", "Generated Recall\n(Mean +/- SD)",
    ]]
    for cond_label, suffix in [("Standard", ""), ("Compressed", "_Compressed")]:
        for base_key, label in MODELS_ORDER:
            s2 = sop2.get(f"{base_key}{suffix}")
            if not s2:
                continue
            sop2_rows.append([
                label,
                cond_label,
                _fmt_pct(s2["edited_accuracy_mean"], s2["edited_accuracy_std"]),
                _fmt_pct(s2["generated_accuracy_mean"], s2["generated_accuracy_std"]),
                _fmt_pct(s2["edited_recall_mean"], s2["edited_recall_std"]),
                _fmt_pct(s2["generated_recall_mean"], s2["generated_recall_std"]),
            ])
    t_sop2 = Table(sop2_rows, colWidths=[26 * mm, 21 * mm, 33 * mm, 33 * mm, 33 * mm, 32 * mm])
    t_sop2.setStyle(_std_table_style())
    story.append(t_sop2)
    story.append(Spacer(1, 6))

    # Visual Chart for SOP 2 (Standard Subtype Accuracies)
    cats_s2 = [lbl for _, lbl in MODELS_ORDER]
    ed_std_vals = [round(sop2.get(k, {}).get("edited_accuracy_mean", 0.0) * 100.0, 2) for k, _ in MODELS_ORDER]
    gn_std_vals = [round(sop2.get(k, {}).get("generated_accuracy_mean", 0.0) * 100.0, 2) for k, _ in MODELS_ORDER]
    ed_cmp_vals = [round(sop2.get(f"{k}_Compressed", {}).get("edited_accuracy_mean", 0.0) * 100.0, 2) for k, _ in MODELS_ORDER]
    gn_cmp_vals = [round(sop2.get(f"{k}_Compressed", {}).get("generated_accuracy_mean", 0.0) * 100.0, 2) for k, _ in MODELS_ORDER]
    story.append(_grouped_bar_drawing(
        categories=cats_s2,
        series_data=[ed_std_vals, gn_std_vals, ed_cmp_vals, gn_cmp_vals],
        series_labels=["Edited Acc (Std)", "Generated Acc (Std)", "Edited Acc (Cmp)", "Generated Acc (Cmp)"],
        series_colors=[COBALT, NAVY, EMERALD, AMBER],
        value_max=100.0,
        value_step=25.0,
        width=174 * mm,
        height=47 * mm,
        unit_suffix="%",
    ))

    # =========================================================================
    # SOP 3: Computational Efficiency (Latency & Peak Memory)
    # =========================================================================
    story.append(Spacer(1, 10))
    story.append(_make_section_header("SOP 3", "Computational Efficiency (Latency & Peak Memory Load)", styles))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        _ascii_clean(
            "Measures end-to-end processing time per receipt (file read, ELA 90Q/15x preprocessing, resize, and inference) "
            "and peak resident memory (MB) across fixed merchant-grade CPU hardware over 5 seeds."
        ),
        styles["body"],
    ))

    sop3_rows = [["Architecture", "Params", "Condition", "Latency Mean +/- SD (ms)", "Peak Memory Mean +/- SD (MB)"]]
    for cond_label, suffix in [("Standard", ""), ("Compressed", "_Compressed")]:
        for base_key, label in MODELS_ORDER:
            entry = metrics.get(f"{base_key}{suffix}")
            if not entry:
                continue
            sop3_rows.append([
                label,
                _ascii_clean(entry.get("params", "-")),
                cond_label,
                _fmt_num(entry["latency_ms"], entry.get("latency_ms_std"), "ms"),
                _fmt_num(entry["peak_memory_mb"], entry.get("peak_memory_mb_std"), "MB"),
            ])
    t_sop3 = Table(sop3_rows, colWidths=[30 * mm, 20 * mm, 24 * mm, 50 * mm, 54 * mm])
    t_sop3.setStyle(_std_table_style())
    story.append(t_sop3)
    story.append(Spacer(1, 6))

    lat_std = [round(metrics.get(k, {}).get("latency_ms", 0.0), 2) for k, _ in MODELS_ORDER]
    lat_cmp = [round(metrics.get(f"{k}_Compressed", {}).get("latency_ms", 0.0), 2) for k, _ in MODELS_ORDER]
    lat_peak = max(lat_std + lat_cmp + [10.0])
    # Round axis max cleanly up to a multiple of 25 (e.g. 79.11 -> 100)
    lat_max = float(int((lat_peak + 24.999) // 25) * 25)
    lat_step = 25.0 if lat_max <= 125.0 else round(lat_max / 4.0, 0)
    story.append(_grouped_bar_drawing(
        categories=[lbl for _, lbl in MODELS_ORDER],
        series_data=[lat_std, lat_cmp],
        series_labels=["Standard Latency (ms)", "Compressed Latency (ms)"],
        series_colors=[NAVY, COBALT],
        value_max=lat_max,
        value_step=lat_step,
        width=174 * mm,
        height=42 * mm,
        unit_suffix=" ms",
    ))

    # =========================================================================
    # SOP 4: Compression Robustness (Standard vs. Messenger-Compressed)
    # =========================================================================
    story.append(PageBreak())
    story.append(_make_section_header("SOP 4", "Compression Robustness (Original vs. Messenger-Compressed)", styles))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        _ascii_clean(
            "3x2 factorial robustness analysis comparing Original High-Resolution (Standard) receipts against "
            "Messenger-Compressed JPEG equivalents. Compression Delta = Compressed - Standard (percentage points)."
        ),
        styles["body"],
    ))

    sop4_rows = [[
        "Architecture", "Standard Acc.", "Compressed Acc.",
        "Accuracy Delta", "Edited Recall Delta", "Latency Delta",
    ]]
    for base_key, label in MODELS_ORDER:
        s_e = metrics.get(base_key, {})
        c_e = metrics.get(f"{base_key}_Compressed", {})
        if not s_e or not c_e:
            continue
        acc_d = (c_e["accuracy"] - s_e["accuracy"]) * 100.0
        ed_d = (c_e["edited_recall"] - s_e["edited_recall"]) * 100.0
        lat_d = c_e["latency_ms"] - s_e["latency_ms"]
        sop4_rows.append([
            label,
            _fmt_pct(s_e["accuracy"], s_e.get("accuracy_std")),
            _fmt_pct(c_e["accuracy"], c_e.get("accuracy_std")),
            f"{acc_d:+.2f} pp",
            f"{ed_d:+.2f} pp",
            f"{lat_d:+.2f} ms",
        ])
    t_sop4 = Table(sop4_rows, colWidths=[28 * mm, 33 * mm, 33 * mm, 27 * mm, 31 * mm, 26 * mm])
    t_sop4.setStyle(_std_table_style())
    story.append(t_sop4)
    story.append(Spacer(1, 6))

    acc_std_vals = [round(metrics.get(k, {}).get("accuracy", 0.0) * 100.0, 2) for k, _ in MODELS_ORDER]
    acc_cmp_vals = [round(metrics.get(f"{k}_Compressed", {}).get("accuracy", 0.0) * 100.0, 2) for k, _ in MODELS_ORDER]
    story.append(_grouped_bar_drawing(
        categories=[lbl for _, lbl in MODELS_ORDER],
        series_data=[acc_std_vals, acc_cmp_vals],
        series_labels=["Standard Accuracy (%)", "Compressed Accuracy (%)"],
        series_colors=[NAVY, EMERALD],
        value_max=100.0,
        value_step=25.0,
        width=174 * mm,
        height=42 * mm,
        unit_suffix="%",
    ))

    # =========================================================================
    # SOP 5: Composite Deployment Ranking & Final Recommendation
    # =========================================================================
    story.append(Spacer(1, 5))
    story.append(_make_section_header("SOP 5", "Weighted Min-Max Composite Score & Model Recommendation", styles))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        _ascii_clean(
            "Section 2.10 composite deployment ranking formula: "
            "Composite = 0.50 * Norm(Accuracy) + 0.25 * Norm(Latency Efficiency) + 0.25 * Norm(Memory Efficiency), "
            "where higher accuracy, lower latency, and lower peak memory map toward 1.00."
        ),
        styles["body"],
    ))

    sop5_rows = [["Architecture", "Condition", "Norm Acc.", "Norm Latency", "Norm Memory", "Composite Score", "Rank"]]
    for cond_label, suffix in [("Standard", ""), ("Compressed", "_Compressed")]:
        cond_entries = []
        for base_key, label in MODELS_ORDER:
            entry = metrics.get(f"{base_key}{suffix}")
            if entry:
                cond_entries.append((label, entry))
        cond_entries.sort(key=lambda pair: pair[1].get("composite_score_pct", 0.0), reverse=True)
        for rank_idx, (label, entry) in enumerate(cond_entries, start=1):
            sop5_rows.append([
                label,
                cond_label,
                f"{entry.get('norm_accuracy', 0.0):.4f}",
                f"{entry.get('norm_latency', 0.0):.4f}",
                f"{entry.get('norm_memory', 0.0):.4f}",
                f"{entry.get('composite_score_pct', 0.0):.2f}%",
                f"#{rank_idx}",
            ])
    t_sop5 = Table(sop5_rows, colWidths=[30 * mm, 24 * mm, 23 * mm, 26 * mm, 26 * mm, 31 * mm, 18 * mm])
    t_sop5.setStyle(_std_table_style())
    story.append(t_sop5)
    story.append(Spacer(1, 8))

    # Verdict Callout Box
    verdict_text = _ascii_clean(
        f"RECOMMENDED DEPLOYMENT ARCHITECTURE: {winner_name} "
        f"(Composite Score: {bc_std.get('composite_score_pct', 100.0):.2f}% Standard, "
        f"{bc_cmp.get('composite_score_pct', 100.0):.2f}% Compressed). "
        f"Basic CNN ranked #1 across all weighted objectives: highest detection accuracy "
        f"({bc_std.get('accuracy', 0.0) * 100:.2f}% Standard / {bc_cmp.get('accuracy', 0.0) * 100:.2f}% Compressed), "
        f"zero false positives (100.00% Authentic specificity), fastest inference "
        f"({bc_std.get('latency_ms', 0.0):.2f} ms / {bc_cmp.get('latency_ms', 0.0):.2f} ms), "
        f"and lowest peak memory load ({bc_std.get('peak_memory_mb', 0.0):.2f} MB / {bc_cmp.get('peak_memory_mb', 0.0):.2f} MB)."
    )
    verdict_box = Table([[Paragraph(verdict_text, styles["badge_ok"])]], colWidths=[178 * mm])
    verdict_box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), EMERALD_BG),
        ("BOX", (0, 0), (-1, -1), 0.8, EMERALD),
        ("LINEBEFORE", (0, 0), (0, -1), 3.0, EMERALD),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
    ]))
    story.append(verdict_box)
    story.append(Spacer(1, 8))

    story.append(HRFlowable(width="100%", thickness=0.6, color=BORDER))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "Limitations & Screening Disclaimer: ForgeGuard performs image-level forensic screening on downloadable GCash receipts only "
        "(screenshots excluded). It does not connect to GCash servers or verify transaction ledger records. "
        "Treat model verdicts as decision-support indicators alongside official wallet history verification.",
        styles["small"],
    ))

    doc.build(
        story,
        onFirstPage=lambda c, d: _page_chrome(c, d, doc_title),
        onLaterPages=lambda c, d: _page_chrome(c, d, doc_title),
    )
    return buf.getvalue()


def generate_sop_comparison_csv(metrics: Dict[str, Any]) -> str:
    """Export all SOP 1-5 benchmark metrics as a clean ASCII CSV string."""
    sop2 = compute_sop2_metrics(metrics)
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")

    headers = [
        "model_key",
        "architecture",
        "condition",
        "params",
        "test_size",
        "accuracy_mean",
        "accuracy_std",
        "precision_mean",
        "precision_std",
        "recall_mean",
        "recall_std",
        "f1_mean",
        "f1_std",
        "authentic_specificity_mean",
        "authentic_specificity_std",
        "sop2_edited_accuracy_mean",
        "sop2_edited_accuracy_std",
        "sop2_generated_accuracy_mean",
        "sop2_generated_accuracy_std",
        "sop2_edited_recall_mean",
        "sop2_edited_recall_std",
        "sop2_generated_recall_mean",
        "sop2_generated_recall_std",
        "latency_ms_mean",
        "latency_ms_std",
        "peak_memory_mb_mean",
        "peak_memory_mb_std",
        "compression_accuracy_delta_pp",
        "norm_accuracy",
        "norm_latency",
        "norm_memory",
        "composite_score_pct",
        "cm_tp",
        "cm_tn",
        "cm_fp",
        "cm_fn",
    ]
    writer.writerow(headers)

    for cond_label, suffix in [("Standard", ""), ("Compressed", "_Compressed")]:
        for base_key, label in MODELS_ORDER:
            key = f"{base_key}{suffix}"
            entry = metrics.get(key)
            if not entry:
                continue
            s2 = sop2.get(key, {})
            std_entry = metrics.get(base_key, {})
            if suffix == "_Compressed" and std_entry:
                delta_pp = round((entry["accuracy"] - std_entry["accuracy"]) * 100.0, 2)
            else:
                delta_pp = 0.0
            cm = entry.get("confusion", {})
            writer.writerow([
                key,
                _ascii_clean(entry.get("architecture", label)),
                cond_label,
                _ascii_clean(entry.get("params", "")),
                entry.get("test_size", 225),
                entry.get("accuracy", 0.0),
                entry.get("accuracy_std", 0.0),
                entry.get("precision", 0.0),
                entry.get("precision_std", 0.0),
                entry.get("recall", 0.0),
                entry.get("recall_std", 0.0),
                entry.get("f1_score", 0.0),
                entry.get("f1_std", 0.0),
                entry.get("authentic_specificity", 0.0),
                entry.get("authentic_specificity_std", 0.0),
                s2.get("edited_accuracy_mean", 0.0),
                s2.get("edited_accuracy_std", 0.0),
                s2.get("generated_accuracy_mean", 0.0),
                s2.get("generated_accuracy_std", 0.0),
                s2.get("edited_recall_mean", entry.get("edited_recall", 0.0)),
                s2.get("edited_recall_std", entry.get("edited_recall_std", 0.0)),
                s2.get("generated_recall_mean", entry.get("generated_recall", 0.0)),
                s2.get("generated_recall_std", entry.get("generated_recall_std", 0.0)),
                entry.get("latency_ms", 0.0),
                entry.get("latency_ms_std", 0.0),
                entry.get("peak_memory_mb", 0.0),
                entry.get("peak_memory_mb_std", 0.0),
                delta_pp,
                entry.get("norm_accuracy", 0.0),
                entry.get("norm_latency", 0.0),
                entry.get("norm_memory", 0.0),
                entry.get("composite_score_pct", 0.0),
                cm.get("tp", 0),
                cm.get("tn", 0),
                cm.get("fp", 0),
                cm.get("fn", 0),
            ])

    return _ascii_clean(out.getvalue())


def generate_batch_analysis_pdf(batch_rows: List[Dict[str, Any]]) -> bytes:
    """
    Generate an A4 executive PDF summarizing batch receipt screening results.

    Accepts a list of dicts with flexible keys:
      filename / file / name, status / is_valid, verdict / prediction,
      confidence / score / probability, latency_ms / latency, reason / notes,
      model / architecture.
    """
    buf = io.BytesIO()
    styles = _build_styles()
    doc_title = "ForgeGuard Batch Receipt Screening Report"

    doc = SimpleDocTemplate(
        buf,
        pagesize=A4,
        leftMargin=16 * mm,
        rightMargin=16 * mm,
        topMargin=14 * mm,
        bottomMargin=16 * mm,
        title=doc_title,
        author="ForgeGuard - NDMC CITE BSCS Thesis",
    )

    story: List[Any] = []
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

    # Banner
    banner = Table(
        [[
            Paragraph(
                "ForgeGuard Batch Receipt Analysis Report<br/>"
                "<font size='9.5' color='#DCE6F5'>Multi-Receipt Downloadable GCash Screening Summary</font>",
                styles["title"],
            )
        ]],
        colWidths=[178 * mm],
    )
    banner.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), NAVY),
        ("TOPPADDING", (0, 0), (-1, -1), 12),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
        ("LEFTPADDING", (0, 0), (-1, -1), 14),
        ("RIGHTPADDING", (0, 0), (-1, -1), 14),
        ("LINEBELOW", (0, 0), (-1, -1), 3, COBALT),
    ]))
    story.append(banner)
    story.append(Spacer(1, 5))
    story.append(Paragraph(
        f"Generated: {timestamp} | Model: Basic CNN (SOP 5 Recommended) | Preprocessing: ELA Q=90 / 15.0x, 224x224 bilinear / 255.0",
        styles["small"],
    ))
    story.append(Spacer(1, 6))

    # Normalize rows and tally counts
    total = len(batch_rows)
    n_auth = 0
    n_forged = 0
    n_invalid = 0
    norm_rows = []
    for idx, row in enumerate(batch_rows, start=1):
        fname = _ascii_clean(row.get("filename") or row.get("file") or row.get("name") or f"Receipt_{idx}")
        is_valid = row.get("is_valid")
        status_raw = str(row.get("status") or "").strip().lower()
        verdict_raw = _ascii_clean(row.get("verdict") or row.get("prediction") or "")

        if is_valid is False or "invalid" in status_raw or "reject" in status_raw or "invalid" in verdict_raw.lower():
            status_label = "Invalid Input"
            verdict_label = "Rejected"
            n_invalid += 1
        else:
            status_label = "Valid GCash"
            if "forged" in verdict_raw.lower() or "tampered" in verdict_raw.lower():
                verdict_label = "Forged"
                n_forged += 1
            elif "authentic" in verdict_raw.lower():
                verdict_label = "Authentic"
                n_auth += 1
            else:
                verdict_label = verdict_raw or "Pending"

        conf_raw = row.get("confidence")
        if conf_raw is None:
            conf_raw = row.get("probability", row.get("score"))
        if verdict_label == "Rejected" or conf_raw is None:
            conf_str = "-"
        else:
            try:
                c_val = float(conf_raw)
                if 0.0 <= c_val <= 1.0:
                    conf_str = f"{c_val * 100.0:.2f}%"
                else:
                    conf_str = f"{c_val:.2f}%"
            except (TypeError, ValueError):
                conf_str = _ascii_clean(conf_raw)

        lat_raw = row.get("latency_ms", row.get("latency"))
        if verdict_label == "Rejected" or lat_raw is None:
            lat_str = "-"
        else:
            try:
                lat_str = f"{float(lat_raw):.2f} ms"
            except (TypeError, ValueError):
                lat_str = _ascii_clean(lat_raw)

        notes = _ascii_clean(row.get("reason") or row.get("notes") or "-")
        if len(notes) > 78:
            notes = notes[:75] + "..."

        norm_rows.append((str(idx), fname[:28], status_label, verdict_label, conf_str, lat_str, notes))

    # KPI Summary Strip
    kpi = Table(
        [[
            Paragraph(f"<b>{total}</b>", styles["kpi_val"]),
            Paragraph(f"<b><font color='#047857'>{n_auth}</font></b>", styles["kpi_val"]),
            Paragraph(f"<b><font color='#BE123C'>{n_forged}</font></b>", styles["kpi_val"]),
            Paragraph(f"<b><font color='#B45309'>{n_invalid}</font></b>", styles["kpi_val"]),
        ], [
            Paragraph("TOTAL UPLOADED", styles["kpi_lbl"]),
            Paragraph("AUTHENTIC", styles["kpi_lbl"]),
            Paragraph("FORGED", styles["kpi_lbl"]),
            Paragraph("INVALID / REJECTED", styles["kpi_lbl"]),
        ]],
        colWidths=[44.5 * mm] * 4,
    )
    kpi.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), BG_LIGHT),
        ("BOX", (0, 0), (-1, -1), 0.7, BORDER),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, BORDER),
        ("LINEABOVE", (0, 0), (-1, 0), 2.0, NAVY),
        ("TOPPADDING", (0, 0), (-1, 0), 7),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 1),
        ("TOPPADDING", (0, 1), (-1, 1), 1),
        ("BOTTOMPADDING", (0, 1), (-1, 1), 6),
    ]))
    story.append(kpi)
    story.append(Spacer(1, 10))

    story.append(_make_section_header("BATCH", "Per-Receipt Screening Results", styles))
    story.append(Spacer(1, 4))

    if not norm_rows:
        story.append(Paragraph("No receipt records were provided for this batch report.", styles["body"]))
    else:
        table_data = [["#", "File Name", "Gate Status", "Verdict", "Confidence", "Latency", "Reason / Notes"]]
        for r in norm_rows:
            table_data.append(list(r))
        tbl = Table(
            table_data,
            colWidths=[8 * mm, 36 * mm, 21 * mm, 19 * mm, 19 * mm, 18 * mm, 57 * mm],
            repeatRows=1,
        )
        tstyle = _std_table_style()
        tstyle.add("ALIGN", (6, 1), (6, -1), "LEFT")
        for row_idx, r in enumerate(norm_rows, start=1):
            verdict = r[3]
            if verdict == "Authentic":
                tstyle.add("TEXTCOLOR", (3, row_idx), (3, row_idx), EMERALD)
                tstyle.add("FONTNAME", (3, row_idx), (3, row_idx), "Helvetica-Bold")
                tstyle.add("BACKGROUND", (3, row_idx), (3, row_idx), EMERALD_BG)
            elif verdict == "Forged":
                tstyle.add("TEXTCOLOR", (3, row_idx), (3, row_idx), CRIMSON)
                tstyle.add("FONTNAME", (3, row_idx), (3, row_idx), "Helvetica-Bold")
                tstyle.add("BACKGROUND", (3, row_idx), (3, row_idx), CRIMSON_BG)
            elif verdict == "Rejected":
                tstyle.add("TEXTCOLOR", (3, row_idx), (3, row_idx), AMBER)
                tstyle.add("FONTNAME", (3, row_idx), (3, row_idx), "Helvetica-Bold")
                tstyle.add("BACKGROUND", (3, row_idx), (3, row_idx), AMBER_BG)
        tbl.setStyle(tstyle)
        story.append(tbl)

    story.append(Spacer(1, 10))
    story.append(HRFlowable(width="100%", thickness=0.6, color=BORDER))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "Notice: Invalid inputs are hard-rejected before CNN inference and excluded from verdict statistics. "
        "ForgeGuard performs offline image-level forensic screening only; verify transactions directly inside the official GCash app ledger.",
        styles["small"],
    ))

    doc.build(
        story,
        onFirstPage=lambda c, d: _page_chrome(c, d, doc_title),
        onLaterPages=lambda c, d: _page_chrome(c, d, doc_title),
    )
    return buf.getvalue()
