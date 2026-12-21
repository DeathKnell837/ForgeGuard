"""
Report Generator -- ForgeGuard Thesis System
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
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    HRFlowable,
    KeepTogether,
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


INK = colors.HexColor("#0F172A")
TEXT = colors.HexColor("#334155")
FAINT = colors.HexColor("#94A3B8")
RULE = colors.HexColor("#E2E8F0")
HEAD_BG = colors.HexColor("#F1F5F9")
ACCENT = colors.HexColor("#2563EB")
SOFT_BG = colors.HexColor("#F8FAFC")

CONDITIONS: List[Tuple[str, str]] = [("Standard", ""), ("Compressed", "_Compressed")]

GLOSSARY: List[Tuple[str, str]] = [
    ("Accuracy", "Out of all receipts, how many the model got right."),
    ("Precision", "When the model says \"Forged\", how often the receipt really is forged."),
    ("Recall", "Out of all forged receipts, how many the model caught."),
    ("Specificity", "Out of all authentic receipts, how many the model correctly passed."),
    ("F1-Score", "One number that balances Precision and Recall. Higher is better."),
    ("Edited / Generated", "Edited = a real receipt with a small change, like the amount. "
                           "Generated = a fake receipt made from scratch with a tool or AI."),
    ("Standard / Compressed", "Standard = the original receipt image. Compressed = the same image after "
                              "being sent through Messenger, which lowers its quality."),
    ("Overall score", "50% accuracy + 25% speed + 25% memory use, out of 100. Higher is better."),
]


def _build_styles() -> Dict[str, ParagraphStyle]:
    base = getSampleStyleSheet()["Normal"]

    def ps(name, **kw):
        kw.setdefault("fontName", "Helvetica")
        kw.setdefault("textColor", TEXT)
        return ParagraphStyle(name, parent=base, **kw)

    return {
        "title": ps("FGTitle", fontName="Helvetica-Bold", fontSize=20, leading=24, textColor=INK, spaceAfter=4),
        "meta": ps("FGMeta", fontSize=8.3, leading=11.5, textColor=MUTED),
        "kicker": ps("FGKicker", fontName="Helvetica-Bold", fontSize=7.8, leading=10, textColor=ACCENT, spaceBefore=14),
        "h1": ps("FGH1", fontName="Helvetica-Bold", fontSize=13.5, leading=17, textColor=INK, spaceAfter=3),
        "h2": ps("FGH2", fontName="Helvetica-Bold", fontSize=10.5, leading=14, textColor=INK, spaceBefore=12, spaceAfter=4),
        "lead": ps("FGLead", fontSize=9.4, leading=13.4, spaceAfter=7),
        "body": ps("FGBody", fontSize=9.2, leading=13.2, spaceAfter=4),
        "bullet": ps("FGBullet", fontSize=9.6, leading=14, leftIndent=12, bulletIndent=2, spaceAfter=2),
        "small": ps("FGSmall", fontSize=7.8, leading=11, textColor=MUTED),
        "big": ps("FGBig", fontName="Helvetica-Bold", fontSize=15, leading=19, textColor=EMERALD),
        "cell": ps("FGCell", fontSize=8.6, leading=11),
        "cell_c": ps("FGCellC", fontSize=8.6, leading=11, alignment=1),
        "cell_b": ps("FGCellB", fontName="Helvetica-Bold", fontSize=8.6, leading=11, textColor=INK),
        # Kept for the batch report
        "kpi_val": ps("FGKpiVal", fontName="Helvetica-Bold", fontSize=15, leading=18, textColor=INK, alignment=1),
        "kpi_lbl": ps("FGKpiLbl", fontSize=7.8, leading=10, textColor=MUTED, alignment=1),
    }


def _std_table_style(header_bg=None) -> TableStyle:
    """Plain table: light header, thin row lines, no grid."""
    return TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), header_bg or HEAD_BG),
        ("TEXTCOLOR", (0, 0), (-1, 0), INK),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 8.0),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 1), (-1, -1), 8.6),
        ("TEXTCOLOR", (0, 1), (-1, -1), TEXT),
        ("ALIGN", (1, 0), (-1, -1), "CENTER"),
        ("ALIGN", (0, 0), (0, -1), "LEFT"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LINEBELOW", (0, 0), (-1, 0), 0.8, BORDER),
        ("LINEBELOW", (0, 1), (-1, -1), 0.4, RULE),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ])


def _page_chrome(canvas, doc, title_text: str):
    canvas.saveState()
    page_w, _ = A4
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.5)
    canvas.line(18 * mm, 13 * mm, page_w - 18 * mm, 13 * mm)
    canvas.setFont("Helvetica", 7.4)
    canvas.setFillColor(MUTED)
    canvas.drawString(18 * mm, 8.5 * mm, _ascii_clean(f"ForgeGuard - {title_text}"))
    canvas.drawRightString(page_w - 18 * mm, 8.5 * mm, f"Page {doc.page}")
    canvas.restoreState()


def _doc(buf, title: str) -> SimpleDocTemplate:
    return SimpleDocTemplate(
        buf, pagesize=A4,
        leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=18 * mm,
        title=title, author="ForgeGuard - NDMC CITE BSCS Thesis",
    )


def _report_header(story: List[Any], styles, title: str, meta_lines: List[str]) -> None:
    story.append(Paragraph(_ascii_clean(title), styles["title"]))
    for line in meta_lines:
        story.append(Paragraph(_ascii_clean(line), styles["meta"]))
    story.append(Spacer(1, 8))
    story.append(HRFlowable(width="100%", thickness=0.8, color=RULE))
    story.append(Spacer(1, 4))


def _section_intro(sop_label: str, question: str, explain: str, styles) -> List[Any]:
    return [
        Paragraph(_ascii_clean(sop_label).upper(), styles["kicker"]),
        Paragraph(_ascii_clean(question), styles["h1"]),
        Paragraph(_ascii_clean(explain), styles["lead"]),
    ]


def _takeaway(text: str, styles) -> Table:
    box = Table([[Paragraph("<b>What this shows:</b> " + _ascii_clean(text), styles["body"])]], colWidths=[174 * mm])
    box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), SOFT_BG),
        ("LINEBEFORE", (0, 0), (0, -1), 2.5, ACCENT),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
    ]))
    return box


def _pct(v: float) -> str:
    return f"{float(v) * 100.0:.1f}%"


def _rows_by_condition(metrics, build_row) -> Tuple[List[List[Any]], List[int]]:
    """Rows for Standard then Compressed; returns rows and the index where each block starts."""
    rows, starts = [], []
    for cond_label, suffix in CONDITIONS:
        starts.append(len(rows) + 1)
        for base_key, label in MODELS_ORDER:
            entry = metrics.get(f"{base_key}{suffix}")
            if entry:
                rows.append(build_row(base_key, label, cond_label, suffix, entry))
    return rows, starts


def _block_style(style: TableStyle, starts: List[int]) -> TableStyle:
    for start in starts[1:]:
        style.add("LINEABOVE", (0, start), (-1, start), 0.9, BORDER)
    return style


def generate_sop_comparison_pdf(
    metrics: Dict[str, Any],
    model_info: Optional[Dict[str, Any]] = None,
) -> bytes:
    """
    Plain-language A4 PDF comparing Basic CNN, MobileNetV2 and ResNet50,
    in order SOP 1 -> SOP 2 -> SOP 3 -> SOP 4 -> SOP 5. Values are averages of the test runs.
    """
    buf = io.BytesIO()
    info = model_info or {}
    sop2 = compute_sop2_metrics(metrics)
    styles = _build_styles()
    doc_title = "Model Comparison Report"
    doc = _doc(buf, f"ForgeGuard {doc_title}")
    story: List[Any] = []

    timestamp = _ascii_clean(info.get("generated_at") or datetime.now().strftime("%B %d, %Y"))
    first = metrics.get("Basic_CNN", {})
    test_size = int(info.get("test_size") or first.get("test_size", 225))
    n_auth = int(first.get("authentic_test_count", 112))
    n_forged = int(first.get("forged_test_count", test_size - n_auth))
    n_seeds = int(info.get("n_seeds") or len(first.get("seed_runs", [])) or 5)

    std_models = [(k, lbl, metrics[k]) for k, lbl in MODELS_ORDER if k in metrics]
    by_score = sorted(std_models, key=lambda t: t[2].get("composite_score_pct", 0.0), reverse=True)
    best_key, best_label, best = by_score[0]
    winner_name = _ascii_clean(info.get("recommended_model") or best_label)
    win_key = next((k for k, lbl in MODELS_ORDER if lbl == winner_name), best_key)
    w = metrics.get(win_key, best)
    wc = metrics.get(f"{win_key}_Compressed", {})
    fastest = min(std_models, key=lambda t: t[2].get("latency_ms", 1e9))
    lightest = min(std_models, key=lambda t: t[2].get("peak_memory_mb", 1e9))
    most_acc = max(std_models, key=lambda t: t[2].get("accuracy", 0.0))
    collapsed = [lbl for k, lbl, e in std_models if int(e.get("confusion", {}).get("tp", 1)) == 0]

    # ----------------------------------------------------------------- Page 1: summary
    _report_header(story, styles, f"ForgeGuard {doc_title}", [
        "Receipt or Deceit: A Cross-Architecture Analysis of Convolutional Neural Network Models "
        "in Detecting Forged Digital Transaction Receipts",
        f"BSCS Thesis - Notre Dame of Midsayap College (CITE) - {timestamp}",
    ])

    bullets = [f"It was right on <b>{_pct(w.get('accuracy', 0))}</b> of the test receipts"
               + (f" ({_pct(wc.get('accuracy', 0))} after Messenger compression)." if wc else ".")]
    if float(w.get("authentic_specificity", 0)) >= 0.9995 and (not wc or float(wc.get("authentic_specificity", 0)) >= 0.9995):
        bullets.append("It never marked an authentic receipt as forged.")
    speed = []
    if fastest[0] == win_key:
        speed.append(f"the fastest ({w.get('latency_ms', 0):.0f} ms per receipt)")
    if lightest[0] == win_key:
        speed.append(f"used the least memory ({w.get('peak_memory_mb', 0):,.0f} MB)")
    if speed:
        bullets.append("It was " + " and ".join(speed) + ".")
    bullets.append(f"It had the highest overall score: <b>{w.get('composite_score_pct', 0):.1f} out of 100</b>.")
    for name in collapsed:
        bullets.append(f"{name} did not learn to spot forgeries: it labeled every receipt as Authentic.")

    summary_cells = [[Paragraph("RECOMMENDED MODEL", styles["small"])],
                     [Paragraph(winner_name, styles["big"])]]
    summary_cells += [[Paragraph(_ascii_clean(b), styles["bullet"], bulletText="-")] for b in bullets]
    summary = Table(summary_cells, colWidths=[174 * mm])
    summary.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), EMERALD_BG),
        ("LINEBEFORE", (0, 0), (0, -1), 3, EMERALD),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 12),
        ("TOPPADDING", (0, 0), (-1, -1), 1),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
        ("TOPPADDING", (0, 0), (-1, 0), 10),
        ("BOTTOMPADDING", (0, 1), (-1, 1), 6),
        ("BOTTOMPADDING", (0, -1), (-1, -1), 10),
    ]))
    story.append(Spacer(1, 6))
    story.append(summary)

    story.append(Paragraph("How we tested", styles["h2"]))
    story.append(Paragraph(_ascii_clean(
        f"Each model checked the same {test_size} receipts ({n_auth} authentic and {n_forged} forged) in "
        f"{n_seeds} separate test runs. Every number in this report is the average of those {n_seeds} runs. "
        "We tested each receipt twice: as the original image, and again after sending it through Messenger."
    ), styles["body"]))

    story.append(Paragraph("What the words mean", styles["h2"]))
    gloss = Table(
        [[Paragraph(f"<b>{_ascii_clean(t)}</b>", styles["cell"]), Paragraph(_ascii_clean(d), styles["cell"])]
         for t, d in GLOSSARY],
        colWidths=[40 * mm, 134 * mm],
    )
    gloss.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LINEBELOW", (0, 0), (-1, -2), 0.4, RULE),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ]))
    story.append(gloss)
    story.append(Spacer(1, 16))
    story.append(Paragraph(
        "Note: ForgeGuard only checks the image of a downloadable GCash receipt. It does not connect to GCash and "
        "cannot confirm that a payment really happened. Use the result as a guide and always check your GCash "
        "transaction history.",
        styles["small"],
    ))
    story.append(PageBreak())

    # ----------------------------------------------------------------- SOP 1
    head = ["Model", "Images", "Accuracy", "Precision", "Recall", "F1-Score", "Specificity"]
    rows, starts = _rows_by_condition(metrics, lambda k, lbl, cond, suf, e: [
        lbl, cond, _pct(e["accuracy"]), _pct(e["precision"]), _pct(e["recall"]),
        _pct(e["f1_score"]), _pct(e["authentic_specificity"]),
    ])
    t1 = Table([head] + rows, colWidths=[28 * mm, 25 * mm, 24 * mm, 24 * mm, 24 * mm, 24 * mm, 25 * mm])
    t1.setStyle(_block_style(_std_table_style(), starts))

    head_cm = ["Model", "Images", "Authentic passed", "Forged caught", "Authentic wrongly flagged", "Forged missed"]
    rows_cm, starts_cm = _rows_by_condition(metrics, lambda k, lbl, cond, suf, e: [
        lbl, cond,
        f"{int(e.get('confusion', {}).get('tn', 0))} of {n_auth}",
        f"{int(e.get('confusion', {}).get('tp', 0))} of {n_forged}",
        str(int(e.get("confusion", {}).get("fp", 0))),
        str(int(e.get("confusion", {}).get("fn", 0))),
    ])
    t_cm = Table([head_cm] + rows_cm, colWidths=[28 * mm, 25 * mm, 29 * mm, 27 * mm, 36 * mm, 29 * mm])
    st_cm = _block_style(_std_table_style(), starts_cm)
    for i, r in enumerate(rows_cm, start=1):
        for col in (4, 5):
            if r[col] != "0":
                st_cm.add("TEXTCOLOR", (col, i), (col, i), CRIMSON)
    t_cm.setStyle(st_cm)

    take1 = f"{most_acc[1]} was the most accurate model ({_pct(most_acc[2]['accuracy'])} on original receipts)."
    if collapsed:
        take1 += (f" {', '.join(collapsed)} called every receipt Authentic, so it caught no forged receipts "
                  "and its Precision, Recall and F1-Score are 0%.")
    story.append(KeepTogether(_section_intro(
        "SOP 1 - Overall detection performance", "How accurate is each model?",
        "How often each model gave the right answer, on the original receipts and on the Messenger-compressed copies.",
        styles) + [t1, Spacer(1, 10)]))
    story.append(KeepTogether([
        Paragraph("Right and wrong answers (per test run)", styles["h2"]),
        t_cm, Spacer(1, 8), _takeaway(take1, styles),
    ]))

    # ----------------------------------------------------------------- SOP 2
    head2 = ["Model", "Images", "Edited caught", "Generated caught", "Edited accuracy", "Generated accuracy"]
    rows2, starts2 = [], []
    for cond_label, suffix in CONDITIONS:
        starts2.append(len(rows2) + 1)
        for base_key, label in MODELS_ORDER:
            s2 = sop2.get(f"{base_key}{suffix}")
            if s2:
                rows2.append([label, cond_label, _pct(s2["edited_recall_mean"]), _pct(s2["generated_recall_mean"]),
                              _pct(s2["edited_accuracy_mean"]), _pct(s2["generated_accuracy_mean"])])
    t2 = Table([head2] + rows2, colWidths=[28 * mm, 25 * mm, 28 * mm, 31 * mm, 30 * mm, 32 * mm])
    t2.setStyle(_block_style(_std_table_style(), starts2))
    ws2 = sop2.get(win_key, {})
    take2 = (f"{winner_name} caught {_pct(ws2.get('edited_recall_mean', 0))} of edited receipts and "
             f"{_pct(ws2.get('generated_recall_mean', 0))} of generated ones.")
    if ws2.get("edited_recall_mean", 0) < ws2.get("generated_recall_mean", 0):
        take2 += " Edited receipts are harder to catch because only a small part of the image is changed."
    story.append(KeepTogether(_section_intro(
        "SOP 2 - Forgery types", "Edited vs. generated receipts",
        "Can the models catch small edits to a real receipt (like a changed amount) as well as receipts "
        "that were generated from scratch?", styles) + [t2, Spacer(1, 8), _takeaway(take2, styles)]))

    # ----------------------------------------------------------------- SOP 3
    head3 = ["Model", "Images", "Time per receipt", "Memory used"]
    rows3, starts3 = _rows_by_condition(metrics, lambda k, lbl, cond, suf, e: [
        lbl, cond, f"{e['latency_ms']:.0f} ms", f"{e['peak_memory_mb']:,.0f} MB",
    ])
    t3 = Table([head3] + rows3, colWidths=[40 * mm, 34 * mm, 50 * mm, 50 * mm])
    t3.setStyle(_block_style(_std_table_style(), starts3))
    take3 = f"{fastest[1]} was the fastest and {lightest[1]} used the least memory."
    if fastest[0] == lightest[0]:
        take3 = f"{fastest[1]} was both the fastest and used the least memory."
    story.append(KeepTogether(_section_intro(
        "SOP 3 - Speed and memory", "How fast and light is each model?",
        "How long each model takes to check one receipt (including preparing the image), and how much "
        "computer memory it needs. Lower is better. Tested on a regular computer without a graphics card.",
        styles) + [t3, Spacer(1, 8), _takeaway(take3, styles)]))

    # ----------------------------------------------------------------- SOP 4
    head4 = ["Model", "Original accuracy", "After compression", "Change"]
    rows4, drops = [], []
    for base_key, label in MODELS_ORDER:
        s_e, c_e = metrics.get(base_key), metrics.get(f"{base_key}_Compressed")
        if not s_e or not c_e:
            continue
        diff = (c_e["accuracy"] - s_e["accuracy"]) * 100.0
        if diff < -0.05:
            drops.append(label)
        change = "No change" if abs(diff) < 0.05 else f"{'Up' if diff > 0 else 'Down'} {abs(diff):.1f} points"
        rows4.append([label, _pct(s_e["accuracy"]), _pct(c_e["accuracy"]), change])
    t4 = Table([head4] + rows4, colWidths=[40 * mm, 45 * mm, 45 * mm, 44 * mm])
    t4.setStyle(_std_table_style())
    take4 = ("Sending receipts through Messenger did not make any model less accurate."
             if not drops else f"Compression lowered accuracy for {', '.join(drops)}.")
    story.append(KeepTogether(_section_intro(
        "SOP 4 - Compression", "Does Messenger compression change the results?",
        "The same receipts, checked as the original image and again after being sent through Messenger.",
        styles) + [t4, Spacer(1, 8), _takeaway(take4, styles)]))

    # ----------------------------------------------------------------- SOP 5
    head5 = ["Rank", "Model", "Images", "Accuracy part", "Speed part", "Memory part", "Overall score"]
    rows5, starts5, firsts = [], [], []
    for cond_label, suffix in CONDITIONS:
        starts5.append(len(rows5) + 1)
        entries = [(lbl, metrics[f"{k}{suffix}"]) for k, lbl in MODELS_ORDER if f"{k}{suffix}" in metrics]
        entries.sort(key=lambda p: p[1].get("composite_score_pct", 0.0), reverse=True)
        if entries:
            firsts.append(entries[0][0])
        for rank, (label, e) in enumerate(entries, start=1):
            rows5.append([f"#{rank}", label, cond_label, f"{e.get('norm_accuracy', 0):.2f}",
                          f"{e.get('norm_latency', 0):.2f}", f"{e.get('norm_memory', 0):.2f}",
                          f"{e.get('composite_score_pct', 0):.1f}%"])
    t5 = Table([head5] + rows5, colWidths=[14 * mm, 28 * mm, 25 * mm, 27 * mm, 26 * mm, 27 * mm, 27 * mm])
    st5 = _block_style(_std_table_style(), starts5)
    st5.add("ALIGN", (0, 0), (0, -1), "CENTER")
    st5.add("ALIGN", (1, 0), (1, -1), "LEFT")
    st5.add("FONTNAME", (6, 1), (6, -1), "Helvetica-Bold")
    t5.setStyle(st5)

    both = len(firsts) == 2 and all(f == winner_name for f in firsts)
    verdict = Table([[Paragraph(_ascii_clean(
        f"<b>Recommended model: {winner_name}.</b> "
        + ("It ranked #1 on both original and compressed receipts. " if both else "")
        + "It is the model ForgeGuard uses for its main result."
    ), styles["body"])]], colWidths=[174 * mm])
    verdict.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), EMERALD_BG),
        ("LINEBEFORE", (0, 0), (0, -1), 3, EMERALD),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 12),
    ]))
    story.append(KeepTogether(_section_intro(
        "SOP 5 - Final verdict", "Overall score and recommended model",
        "Each model gets a score out of 100: 50% from accuracy, 25% from speed and 25% from memory use. "
        "Each part runs from 0 (worst of the three models) to 1 (best).",
        styles) + [t5, Spacer(1, 10), verdict]))


    doc.build(story, onFirstPage=lambda c, d: _page_chrome(c, d, doc_title),
              onLaterPages=lambda c, d: _page_chrome(c, d, doc_title))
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
    doc_title = "Receipt Check Results"

    doc = _doc(buf, f"ForgeGuard {doc_title}")
    story: List[Any] = []
    _report_header(story, styles, f"ForgeGuard {doc_title}", [
        f"Checked with Basic CNN, the recommended model - {datetime.now().strftime('%B %d, %Y %I:%M %p')}",
    ])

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
            status_label = "Not accepted"
            verdict_label = "Not accepted"
            n_invalid += 1
        else:
            status_label = "Accepted"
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
        if verdict_label == "Not accepted" or conf_raw is None:
            conf_str = "-"
        else:
            try:
                c_val = float(conf_raw)
                if 0.0 <= c_val <= 1.0:
                    conf_str = f"{c_val * 100.0:.1f}%"
                else:
                    conf_str = f"{c_val:.1f}%"
            except (TypeError, ValueError):
                conf_str = _ascii_clean(conf_raw)

        lat_raw = row.get("latency_ms", row.get("latency"))
        if verdict_label == "Not accepted" or lat_raw is None:
            lat_str = "-"
        else:
            try:
                lat_str = f"{float(lat_raw):.0f} ms"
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
            Paragraph("Checked", styles["kpi_lbl"]),
            Paragraph("Authentic", styles["kpi_lbl"]),
            Paragraph("Forged", styles["kpi_lbl"]),
            Paragraph("Not accepted", styles["kpi_lbl"]),
        ]],
        colWidths=[43.5 * mm] * 4,
    )
    kpi.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), SOFT_BG),
        ("LINEAFTER", (0, 0), (-2, -1), 0.5, RULE),
        ("TOPPADDING", (0, 0), (-1, 0), 7),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 1),
        ("TOPPADDING", (0, 1), (-1, 1), 1),
        ("BOTTOMPADDING", (0, 1), (-1, 1), 6),
    ]))
    story.append(kpi)
    story.append(Spacer(1, 10))

    story.append(Paragraph("Results for each receipt", styles["h2"]))

    if not norm_rows:
        story.append(Paragraph("No receipt records were provided for this batch report.", styles["body"]))
    else:
        table_data = [["#", "File", "Status", "Result", "Confidence", "Time", "Notes"]]
        for r in norm_rows:
            table_data.append(list(r))
        tbl = Table(
            table_data,
            colWidths=[8 * mm, 36 * mm, 22 * mm, 22 * mm, 20 * mm, 14 * mm, 52 * mm],
            repeatRows=1,
        )
        tstyle = _std_table_style()
        tstyle.add("ALIGN", (6, 0), (6, -1), "LEFT")
        tstyle.add("ALIGN", (1, 0), (1, -1), "LEFT")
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
            elif verdict == "Not accepted":
                tstyle.add("TEXTCOLOR", (3, row_idx), (3, row_idx), AMBER)
                tstyle.add("FONTNAME", (3, row_idx), (3, row_idx), "Helvetica-Bold")
                tstyle.add("BACKGROUND", (3, row_idx), (3, row_idx), AMBER_BG)
        tbl.setStyle(tstyle)
        story.append(tbl)

    story.append(Spacer(1, 10))
    story.append(HRFlowable(width="100%", thickness=0.6, color=BORDER))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "Note: Images that are not downloadable GCash receipts are not checked and are not counted in the results. "
        "ForgeGuard only checks the image; always confirm the payment in your GCash transaction history.",
        styles["small"],
    ))

    doc.build(
        story,
        onFirstPage=lambda c, d: _page_chrome(c, d, doc_title),
        onLaterPages=lambda c, d: _page_chrome(c, d, doc_title),
    )
    return buf.getvalue()
