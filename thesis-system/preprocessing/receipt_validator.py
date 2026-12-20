"""
GCash Downloadable Receipt Validator -- ForgeGuard Thesis System
================================================================
Deterministic, zero-dependency (NumPy + PIL) structural and chromatic gate
that accepts downloadable GCash transaction receipts (including
Messenger-compressed JPEG variants) and hard-rejects screenshots with dark
status/navigation bars, other e-wallet palettes, non-receipt photos, blank
images, and low-resolution thumbnails.

All HSV thresholds use standard HSV space:
  H in [0, 360) degrees, S in [0, 1], V in [0, 1]
so that Android/Kotlin implementations mirror these exact values identically
without PIL 0..255 hue scaling drift.
"""

from __future__ import annotations

from typing import Any, Dict

import numpy as np
from PIL import Image

# Canonical numeric thresholds (mirrored identically in Android Kotlin).
THUMB_WIDTH = 120
THUMB_MIN_HEIGHT = 20
THUMB_MAX_HEIGHT = 260

MIN_WIDTH = 220
MIN_HEIGHT = 380
MIN_ASPECT_RATIO = 0.35   # width / height
MAX_ASPECT_RATIO = 0.72   # width / height

# Standard HSV GCash blue definition: H in [190, 240], S >= 0.35, V >= 0.35, B - R > 0.15
BLUE_HUE_MIN = 190.0
BLUE_HUE_MAX = 240.0
BLUE_SAT_MIN = 0.35
BLUE_VAL_MIN = 0.35
BLUE_B_MINUS_R_MIN = 0.15

# White receipt body definition: S < 0.14, V > 0.82
WHITE_SAT_MAX = 0.14
WHITE_VAL_MIN = 0.82

# Non-blue saturated hue exclusion band (allows GCash blue / cyan-blue accents)
NON_BLUE_EXCLUSION_HUE_MIN = 180.0
NON_BLUE_EXCLUSION_HUE_MAX = 250.0
NON_BLUE_SAT_MIN = 0.35
NON_BLUE_VAL_MIN = 0.25

# Darkness thresholds
DARK_VAL_MAX = 0.25
EDGE_DARK_VAL_MAX = 0.20

# Region bounds (fractions of thumb height/width)
TOP_BAND_END = 0.25
TOP_EDGE_END = 0.04
BOT_EDGE_START = 0.96
BODY_Y_START = 0.18
BODY_Y_END = 0.80
BODY_X_START = 0.15
BODY_X_END = 0.85
SIDE_Y_START = 0.10
SIDE_Y_END = 0.80
LEFT_EDGE_END = 0.06
RIGHT_EDGE_START = 0.94

# Pass/fail cutoffs
MIN_BLUE_RATIO = 0.18
MIN_TOP_BLUE_RATIO = 0.15
MIN_SIDE_BLUE_RATIO = 0.55
MIN_CENTER_WHITE_RATIO = 0.28
MIN_CENTER_STD = 0.04
MAX_DARK_RATIO = 0.20
MAX_TOP_EDGE_DARK_RATIO = 0.35
MAX_BOT_EDGE_DARK_RATIO = 0.35
MAX_NON_BLUE_SAT_RATIO = 0.18


def _rgb_to_hsv_standard(rgb: np.ndarray):
    """Convert HxWx3 float32 RGB in [0, 1] to standard HSV (H in [0,360), S, V in [0,1])."""
    r = rgb[:, :, 0]
    g = rgb[:, :, 1]
    b = rgb[:, :, 2]

    mx = np.maximum(np.maximum(r, g), b)
    mn = np.minimum(np.minimum(r, g), b)
    diff = mx - mn

    hue = np.zeros_like(mx, dtype=np.float32)
    nonzero = diff > 1e-6

    mask_r = nonzero & (mx == r)
    mask_g = nonzero & (mx == g)
    mask_b = nonzero & (mx == b)

    hue[mask_r] = (60.0 * ((g[mask_r] - b[mask_r]) / diff[mask_r])) % 360.0
    hue[mask_g] = 60.0 * (((b[mask_g] - r[mask_g]) / diff[mask_g]) + 2.0)
    hue[mask_b] = 60.0 * (((r[mask_b] - g[mask_b]) / diff[mask_b]) + 4.0)

    sat = np.where(mx > 1e-6, diff / np.maximum(mx, 1e-6), 0.0).astype(np.float32)
    return hue, sat, mx


def validate_gcash_receipt(pil_image: Image.Image) -> Dict[str, Any]:
    """
    Validate whether a PIL Image matches a downloadable GCash transaction receipt.

    Args:
        pil_image: Input PIL Image (any mode; converted to RGB internally).

    Returns:
        dict with keys:
          - is_valid (bool): True if all structural and chromatic checks pass.
          - reason (str): Concise human-readable pass/rejection explanation (ASCII only).
          - checks (dict): Detailed numeric metrics and per-check pass booleans.
    """
    if pil_image is None or not isinstance(pil_image, Image.Image):
        return {
            "is_valid": False,
            "reason": "Invalid image object provided.",
            "checks": {},
        }

    rgb_img = pil_image.convert("RGB")
    width, height = rgb_img.size
    if width <= 0 or height <= 0:
        return {
            "is_valid": False,
            "reason": "Image has empty dimensions.",
            "checks": {"width": width, "height": height},
        }

    aspect_ratio = width / float(height)

    # Bilinear resize to canonical thumbnail preserving aspect ratio
    thumb_w = THUMB_WIDTH
    thumb_h = max(THUMB_MIN_HEIGHT, min(THUMB_MAX_HEIGHT, int(round(thumb_w * height / float(width)))))
    thumb = rgb_img.resize((thumb_w, thumb_h), Image.Resampling.BILINEAR)

    arr = np.asarray(thumb, dtype=np.float32) / 255.0
    hue, sat, val = _rgb_to_hsv_standard(arr)
    red = arr[:, :, 0]
    blue_ch = arr[:, :, 2]

    blue_mask = (
        (hue >= BLUE_HUE_MIN)
        & (hue <= BLUE_HUE_MAX)
        & (sat >= BLUE_SAT_MIN)
        & (val >= BLUE_VAL_MIN)
        & ((blue_ch - red) > BLUE_B_MINUS_R_MIN)
    )
    white_mask = (sat < WHITE_SAT_MAX) & (val > WHITE_VAL_MIN)
    dark_mask = val < DARK_VAL_MAX
    edge_dark_mask = val < EDGE_DARK_VAL_MAX
    non_blue_sat_mask = (
        (sat >= NON_BLUE_SAT_MIN)
        & (val >= NON_BLUE_VAL_MIN)
        & ~((hue >= NON_BLUE_EXCLUSION_HUE_MIN) & (hue <= NON_BLUE_EXCLUSION_HUE_MAX))
    )

    top_end = max(1, int(thumb_h * TOP_BAND_END))
    top_edge_end = max(1, int(thumb_h * TOP_EDGE_END))
    bot_edge_start = min(thumb_h - 1, max(0, int(thumb_h * BOT_EDGE_START)))
    body_y0 = int(thumb_h * BODY_Y_START)
    body_y1 = max(body_y0 + 1, int(thumb_h * BODY_Y_END))
    body_x0 = int(thumb_w * BODY_X_START)
    body_x1 = max(body_x0 + 1, int(thumb_w * BODY_X_END))
    side_y0 = int(thumb_h * SIDE_Y_START)
    side_y1 = max(side_y0 + 1, int(thumb_h * SIDE_Y_END))
    left_x1 = max(1, int(thumb_w * LEFT_EDGE_END))
    right_x0 = min(thumb_w - 1, max(0, int(thumb_w * RIGHT_EDGE_START)))

    blue_ratio = float(blue_mask.mean())
    top_blue_ratio = float(blue_mask[:top_end, :].mean())
    left_side_blue = float(blue_mask[side_y0:side_y1, :left_x1].mean())
    right_side_blue = float(blue_mask[side_y0:side_y1, right_x0:].mean())
    side_blue_ratio = 0.5 * (left_side_blue + right_side_blue)

    center_white_ratio = float(white_mask[body_y0:body_y1, body_x0:body_x1].mean())
    body_arr = arr[body_y0:body_y1, body_x0:body_x1, :]
    body_gray = 0.299 * body_arr[:, :, 0] + 0.587 * body_arr[:, :, 1] + 0.114 * body_arr[:, :, 2]
    center_std = float(body_gray.std())

    dark_ratio = float(dark_mask.mean())
    top_edge_dark_ratio = float(edge_dark_mask[:top_edge_end, :].mean())
    bot_edge_dark_ratio = float(edge_dark_mask[bot_edge_start:, :].mean())
    non_blue_sat_ratio = float(non_blue_sat_mask.mean())

    pass_map = {
        "resolution": (width >= MIN_WIDTH) and (height >= MIN_HEIGHT),
        "aspect_ratio": MIN_ASPECT_RATIO <= aspect_ratio <= MAX_ASPECT_RATIO,
        "not_dark_image": dark_ratio <= MAX_DARK_RATIO,
        "no_dark_status_bar": top_edge_dark_ratio <= MAX_TOP_EDGE_DARK_RATIO,
        "no_dark_nav_bar": bot_edge_dark_ratio <= MAX_BOT_EDGE_DARK_RATIO,
        "gcash_palette_dominance": non_blue_sat_ratio <= MAX_NON_BLUE_SAT_RATIO,
        "gcash_blue_overall": blue_ratio >= MIN_BLUE_RATIO,
        "gcash_blue_header": top_blue_ratio >= MIN_TOP_BLUE_RATIO,
        "gcash_blue_side_frame": side_blue_ratio >= MIN_SIDE_BLUE_RATIO,
        "white_receipt_body": center_white_ratio >= MIN_CENTER_WHITE_RATIO,
        "receipt_content_contrast": center_std >= MIN_CENTER_STD,
    }

    checks: Dict[str, Any] = {
        "width": int(width),
        "height": int(height),
        "aspect_ratio": round(aspect_ratio, 4),
        "blue_ratio": round(blue_ratio, 4),
        "top_blue_ratio": round(top_blue_ratio, 4),
        "side_blue_ratio": round(side_blue_ratio, 4),
        "center_white_ratio": round(center_white_ratio, 4),
        "center_std": round(center_std, 4),
        "dark_ratio": round(dark_ratio, 4),
        "top_edge_dark_ratio": round(top_edge_dark_ratio, 4),
        "bot_edge_dark_ratio": round(bot_edge_dark_ratio, 4),
        "non_blue_sat_ratio": round(non_blue_sat_ratio, 4),
        "passed": pass_map,
    }

    # Ordered rejection messages for clear user feedback
    if not pass_map["resolution"]:
        return {
            "is_valid": False,
            "reason": (
                f"Image resolution ({width}x{height}) is below the minimum "
                f"required size ({MIN_WIDTH}x{MIN_HEIGHT})."
            ),
            "checks": checks,
        }
    if not pass_map["aspect_ratio"]:
        return {
            "is_valid": False,
            "reason": (
                f"Image aspect ratio ({aspect_ratio:.2f}) does not match a portrait "
                f"downloadable GCash receipt ({MIN_ASPECT_RATIO:.2f}-{MAX_ASPECT_RATIO:.2f})."
            ),
            "checks": checks,
        }
    if not pass_map["not_dark_image"]:
        return {
            "is_valid": False,
            "reason": (
                f"Image is predominantly dark ({dark_ratio * 100:.1f}% dark pixels), "
                "which does not match a downloadable GCash receipt."
            ),
            "checks": checks,
        }
    if not pass_map["no_dark_status_bar"] or not pass_map["no_dark_nav_bar"]:
        return {
            "is_valid": False,
            "reason": (
                "Detected dark status bar or navigation bar edges indicative of a "
                "mobile screenshot rather than a downloadable GCash receipt."
            ),
            "checks": checks,
        }
    if not pass_map["gcash_palette_dominance"]:
        return {
            "is_valid": False,
            "reason": (
                f"Detected excessive non-GCash saturated colors ({non_blue_sat_ratio * 100:.1f}%), "
                "consistent with another wallet or non-receipt image."
            ),
            "checks": checks,
        }
    if not pass_map["gcash_blue_overall"] or not pass_map["gcash_blue_header"]:
        return {
            "is_valid": False,
            "reason": (
                f"Missing characteristic GCash blue header/branding "
                f"(blue={blue_ratio * 100:.1f}%, header={top_blue_ratio * 100:.1f}%)."
            ),
            "checks": checks,
        }
    if not pass_map["gcash_blue_side_frame"]:
        return {
            "is_valid": False,
            "reason": (
                f"Missing downloadable GCash blue outer side frame "
                f"(side_blue={side_blue_ratio * 100:.1f}%)."
            ),
            "checks": checks,
        }
    if not pass_map["white_receipt_body"]:
        return {
            "is_valid": False,
            "reason": (
                f"Missing bright white central receipt card "
                f"(center_white={center_white_ratio * 100:.1f}%)."
            ),
            "checks": checks,
        }
    if not pass_map["receipt_content_contrast"]:
        return {
            "is_valid": False,
            "reason": (
                f"Central receipt area appears blank or lacks text contrast "
                f"(std={center_std:.3f})."
            ),
            "checks": checks,
        }

    return {
        "is_valid": True,
        "reason": "Valid downloadable GCash receipt format detected.",
        "checks": checks,
    }
