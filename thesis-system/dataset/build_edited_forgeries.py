"""
ForgeGuard: edited-receipt forgery generator
============================================
Makes edited forgeries from the authentic GCash receipts in
dataset/authentic/compressed, the way a person would fake one in a photo
editor: find a field, cover the old value with the surrounding background
colour, and type a new value in a similar font at the same size, colour and
alignment.

Three categories, all saved with the source JPEG's own quantisation tables
(same qtables and chroma subsampling), so the only difference from the authentic file is the edit:

  amount_alteration   Amount and Total Amount Sent changed to the same new value
  name_modification   recipient name and mobile number changed
  ref_fabrication     reference number changed, and on half of them the date too

Every forgery is one JPEG save newer than its source. So that a model can't learn
"saved once more" instead of "edited", the script also writes, for each source, an
unedited copy saved with the exact same settings to authentic/resaved/ (label: authentic).

Only receipts that pass preprocessing.receipt_validator are used, and every
forgery is checked again afterwards. Layout is found per image (text rows and
word clusters), not hard-coded, so the 828-px and 2048-px receipt variants both
work. Receipts whose layout can't be read are skipped.

Usage:  python build_edited_forgeries.py [--per-source 2] [--seed 42]
"""

import argparse
import glob
import json
import os
import random
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont, JpegImagePlugin

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from preprocessing.receipt_validator import validate_gcash_receipt  # noqa: E402

AUTH_DIR = os.path.join(HERE, "authentic", "compressed")
OUT_ROOT = os.path.join(HERE, "forged", "compressed")
RESAVED_DIR = os.path.join(HERE, "authentic", "resaved")
CATEGORIES = ["amount_alteration", "name_modification", "ref_fabrication"]

FONT_BOLD = r"C:\Windows\Fonts\segoeuib.ttf"
FONT_REGULAR = r"C:\Windows\Fonts\segoeui.ttf"

FIRST = ["JO", "MA", "AN", "RO", "CH", "KR", "AL", "JE", "MI", "LE", "DA", "PA", "CA", "RE", "EL"]
LAST = ["A", "E", "N", "L", "S", "Y", "O", "R", "D"]
INITIAL = "ABCDEFGHJLMNPRSTV"
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
PREFIXES = ["905", "906", "915", "916", "917", "926", "927", "935", "945", "955", "956", "961",
            "963", "965", "966", "969", "975", "977", "995", "996", "997", "999"]


# ---------------------------------------------------------------- layout ---

def text_mask(a):
    """Dark text pixels: navy and blue text, not white/pale-blue background."""
    lum = 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]
    return lum < 165


def card_span(a):
    """Left and right x of the white receipt card, read on a mid-card row."""
    h, w, _ = a.shape
    best = None
    for y in range(int(h * 0.25), int(h * 0.45), 4):
        white = (a[y].min(axis=1) > 235)
        xs = np.flatnonzero(white)
        if len(xs) > w * 0.6:
            best = (xs[0], xs[-1]) if best is None else (min(best[0], xs[0]), max(best[1], xs[-1]))
    return best


def runs(on, min_gap=1):
    """[(start, end)] of True runs, merging runs separated by < min_gap."""
    out = []
    i, n = 0, len(on)
    while i < n:
        if on[i]:
            j = i
            while j < n and on[j]:
                j += 1
            if out and i - out[-1][1] < min_gap:
                out[-1] = (out[-1][0], j)
            else:
                out.append((i, j))
            i = j
        else:
            i += 1
    return out


def clusters(mask, y0, y1, x0, x1, gap):
    """Horizontal word clusters in a text row: [(xa, xb, ya, yb)]."""
    sub = mask[y0:y1, x0:x1]
    cols = sub.any(axis=0)
    out = []
    for a, b in runs(cols, min_gap=gap):
        rows = np.flatnonzero(sub[:, a:b].any(axis=1))
        out.append((x0 + a, x0 + b, y0 + rows[0], y0 + rows[-1] + 1))
    return out


def read_layout(img):
    """Find the six text rows of an Express Send receipt, or None."""
    a = np.asarray(img.convert("RGB")).astype(int)
    h, w, _ = a.shape
    span = card_span(a)
    if span is None:
        return None
    cx0, cx1 = span
    pad = int((cx1 - cx0) * 0.03)
    x0, x1 = cx0 + pad, cx1 - pad
    m = text_mask(a)
    rowsum = m[:, x0:x1].sum(axis=1)
    scale = w / 828.0
    rows = [(s, e) for s, e in runs(rowsum > 1, min_gap=max(2, int(3 * scale)))
            if 12 * scale <= e - s <= 70 * scale]
    # The first rows inside the card, in order: name, phone, "Sent via", amount, total, ref.
    # Rows above the card top (status bar, check circle) are white-on-blue: drop rows
    # whose text sits outside the card or that start above the first white card row.
    white_rows = np.flatnonzero((a[:, x0:x1].min(axis=2) > 235).mean(axis=1) > 0.5)
    if not len(white_rows):
        return None
    top = white_rows[0]
    rows = [r for r in rows if r[0] > top]
    if len(rows) < 6:
        return None
    name, phone, sent, amount, total, ref = rows[:6]
    word_gap = int(14 * scale)
    big_gap = int(60 * scale)
    L = dict(w=w, h=h, x0=x0, x1=x1, scale=scale, mask=m, arr=a)
    L["name"] = clusters(m, *name, x0, x1, big_gap)
    L["phone"] = clusters(m, *phone, x0, x1, big_gap)
    L["amount"] = clusters(m, *amount, x0, x1, big_gap)
    L["total"] = clusters(m, *total, x0, x1, big_gap)
    L["ref"] = clusters(m, *ref, x0, x1, big_gap)
    L["ref_words"] = clusters(m, *ref, x0, x1, max(3, int(4 * scale)))
    L["total_glyphs"] = clusters(m, *total, x0, x1, 1)
    # Sanity: amount/total/ref rows have a left label and a right value
    if len(L["name"]) != 1 or len(L["phone"]) != 1:
        return None
    for k in ("amount", "total", "ref"):
        if len(L[k]) < 2:
            return None
    cw = x1 - x0
    if L["amount"][-1][1] < x0 + 0.8 * cw or L["total"][-1][1] < x0 + 0.8 * cw:
        return None
    return L


# --------------------------------------------------------------- drawing ---

def bg_colour(a, box, grow=6):
    xa, xb, ya, yb = box
    ya2, yb2 = max(0, ya - grow), min(a.shape[0], yb + grow)
    xa2, xb2 = max(0, xa - grow), min(a.shape[1], xb + grow)
    patch = a[ya2:yb2, xa2:xb2].reshape(-1, 3)
    lum = patch.mean(axis=1)
    light = patch[lum > np.percentile(lum, 60)]
    return tuple(int(v) for v in np.median(light, axis=0))


def ink_colour(a, box):
    xa, xb, ya, yb = box
    patch = a[ya:yb, xa:xb].reshape(-1, 3)
    lum = patch.mean(axis=1)
    dark = patch[lum <= np.percentile(lum, 15)]
    return tuple(int(v) for v in np.median(dark, axis=0))


def font_for_height(path, text, target_h):
    """Font size whose rendered digit/cap height matches the measured height."""
    probe = "".join(c for c in text if c.isalnum()) or text
    size = max(6, int(target_h * 1.3))
    for _ in range(30):
        f = ImageFont.truetype(path, size)
        bb = f.getbbox(probe)
        hgt = bb[3] - bb[1]
        if abs(hgt - target_h) <= 0.5:
            break
        size = max(6, size + (1 if hgt < target_h else -1))
        if hgt > target_h and size <= 6:
            break
    return ImageFont.truetype(path, size)


def erase(draw, a, box, grow=3):
    xa, xb, ya, yb = box
    draw.rectangle([xa - grow, ya - grow, xb + grow, yb + grow], fill=bg_colour(a, box))


def put_text(draw, text, font, colour, *, right=None, left=None, centre=None, cap_top=None):
    bb = font.getbbox(text)
    width = bb[2] - bb[0]
    if right is not None:
        x = right - width - bb[0]
    elif centre is not None:
        x = centre - width / 2 - bb[0]
    else:
        x = left - bb[0]
    # align the top of the tallest glyph with the old text's top
    probe = font.getbbox("".join(c for c in text if c.isalnum()) or text)
    y = cap_top - probe[1]
    draw.text((x, y), text, font=font, fill=colour)


def cap_height(box_list):
    return max(b[3] - b[2] for b in box_list)


# ---------------------------------------------------------- new values ---

def money(rng, old_scale):
    """New amount, usually a bigger, round-ish number than the original."""
    base = rng.choice([150, 200, 250, 300, 450, 500, 750, 800, 900, 1000, 1200, 1500,
                       2000, 2500, 3000, 3500, 4000, 4500, 5000, 6000, 7500, 8000,
                       9500, 10000, 12000, 15000, 18000, 20000, 25000])
    if rng.random() < 0.25:
        base += rng.choice([5, 10, 20, 50])
    cents = "00" if rng.random() < 0.85 else f"{rng.randint(1, 99):02d}"
    return f"{base:,}.{cents}"


def masked_name(rng):
    first = rng.choice(FIRST) + "•" * rng.choice([3, 3, 4, 5]) + rng.choice(LAST)
    if rng.random() < 0.35:
        first += " " + rng.choice(FIRST) + "•" * 3 + rng.choice(LAST)
    return f"{first} {rng.choice(INITIAL)}."


def phone_no(rng):
    return f"+63 {rng.choice(PREFIXES)} {rng.randint(100, 999)} {rng.randint(1000, 9999)}"


def ref_no(rng):
    return f"10{rng.randint(10, 49)}{rng.randint(100000000, 999999999)}"


def date_str(rng):
    hour = rng.randint(1, 12)
    return (f"{rng.choice(MONTHS)} {rng.randint(1, 28)}, {rng.choice([2025, 2026])} "
            f"{hour}:{rng.randint(0, 59):02d} {rng.choice(['AM', 'PM'])}")


# ---------------------------------------------------------------- edits ---

def edit_amount(img, L, rng):
    a, d = L["arr"], ImageDraw.Draw(img)
    new = money(rng, L["scale"])
    # Amount row value (right cluster)
    av = L["amount"][-1]
    col = ink_colour(a, av)
    f = font_for_height(FONT_BOLD, new, av[3] - av[2] - (2 * L["scale"] if "," in new else 0))
    erase(d, a, av)
    put_text(d, new, f, col, right=av[1], cap_top=av[2])
    # Total row value: keep the original peso sign glyph, retype the digits
    tv = L["total"][-1]
    glyphs = [g for g in L["total_glyphs"] if g[0] >= tv[0]]
    peso = glyphs[0]
    peso_img = img.crop((peso[0] - 1, tv[2] - 2, peso[1] + 1, tv[3] + 2))
    tcol = ink_colour(a, tv)
    total_txt = new.replace(",", "")     # GCash writes the total without a thousands comma
    digits_h = cap_height(glyphs[1:])
    tf = font_for_height(FONT_BOLD, total_txt, digits_h)
    gap = glyphs[1][0] - peso[1]
    erase(d, a, tv, grow=4)
    bb = tf.getbbox(total_txt)
    width = bb[2] - bb[0]
    put_text(d, total_txt, tf, tcol, right=tv[1], cap_top=glyphs[1][2])
    px = int(tv[1] - width - gap - (peso[1] - peso[0]) - 1)
    img.paste(peso_img, (px, tv[2] - 2))
    return {"field": "amount", "new_value": new}


def edit_name(img, L, rng):
    a, d = L["arr"], ImageDraw.Draw(img)
    nb = L["name"][0]
    new_name = masked_name(rng)
    col = ink_colour(a, nb)
    f = font_for_height(FONT_BOLD, new_name.replace("•", ""), nb[3] - nb[2])
    centre = (nb[0] + nb[1]) / 2
    erase(d, a, nb)
    put_text(d, new_name, f, col, centre=centre, cap_top=nb[2])
    pb = L["phone"][0]
    new_phone = phone_no(rng)
    pcol = ink_colour(a, pb)
    pf = font_for_height(FONT_BOLD, new_phone, pb[3] - pb[2])
    pc = (pb[0] + pb[1]) / 2
    erase(d, a, pb, grow=2)            # pill colour is sampled around the digits
    put_text(d, new_phone, pf, pcol, centre=pc, cap_top=pb[2])
    return {"field": "name", "new_value": f"{new_name} | {new_phone}"}


def edit_ref(img, L, rng):
    a, d = L["arr"], ImageDraw.Draw(img)
    words = [w for w in L["ref_words"] if w[1] <= L["ref"][0][1] + 2]
    num = words[-1]                       # last word of the left cluster = the number
    new_ref = ref_no(rng)
    col = ink_colour(a, num)
    f = font_for_height(FONT_BOLD, new_ref, num[3] - num[2])
    erase(d, a, num, grow=2)
    put_text(d, new_ref, f, col, left=num[0], cap_top=num[2])
    out = {"field": "ref", "new_value": new_ref}
    if rng.random() < 0.5:
        dv = L["ref"][-1]
        new_date = date_str(rng)
        dcol = ink_colour(a, dv)
        df = font_for_height(FONT_BOLD, "0123456789", (dv[3] - dv[2]) * 0.78)
        erase(d, a, dv, grow=2)
        put_text(d, new_date, df, dcol, right=dv[1], cap_top=dv[2])
        out["new_value"] += f" | {new_date}"
    return out


EDITS = {"amount_alteration": edit_amount, "name_modification": edit_name, "ref_fabrication": edit_ref}


# ----------------------------------------------------------------- main ---

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--per-source", type=int, default=2)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--out", default=OUT_ROOT)
    ap.add_argument("--resaved-out", default=RESAVED_DIR)
    args = ap.parse_args()
    rng = random.Random(args.seed)

    sources = sorted(p for p in glob.glob(os.path.join(AUTH_DIR, "*.jpg")) if "_aug" not in p)
    usable, skipped = [], []
    for p in sources:
        im = Image.open(p)
        if not validate_gcash_receipt(im.convert("RGB"))["is_valid"]:
            skipped.append((os.path.basename(p), "fails the GCash check"))
            continue
        L = read_layout(im)
        if L is None:
            skipped.append((os.path.basename(p), "layout not readable"))
            continue
        usable.append((p, L))
    print(f"{len(usable)} usable sources, {len(skipped)} skipped")

    meta = []
    for cat in CATEGORIES:
        os.makedirs(os.path.join(args.out, cat), exist_ok=True)
    counts = {c: 0 for c in CATEGORIES}
    rejected = 0
    os.makedirs(args.resaved_out, exist_ok=True)
    for p, L in usable:
        src = Image.open(p)
        stem = os.path.splitext(os.path.basename(p))[0]
        save_kw = dict(qtables=src.quantization, subsampling=max(0, JpegImagePlugin.get_sampling(src)))
        # Unedited control: same re-save as the forgeries, no edit
        src.convert("RGB").save(os.path.join(args.resaved_out, f"{stem}_resaved.jpg"), "JPEG", **save_kw)
        for cat in CATEGORIES:
            for k in range(args.per_source):
                img = src.convert("RGB")
                info = EDITS[cat](img, L, rng)
                if not validate_gcash_receipt(img)["is_valid"]:
                    rejected += 1
                    continue
                name = f"{cat.split('_')[0]}_{stem}_{k + 1}.jpg"
                img.save(os.path.join(args.out, cat, name), "JPEG", **save_kw)
                meta.append(dict(filename=name, category=cat, source=os.path.basename(p), **info))
                counts[cat] += 1
    with open(os.path.join(args.out, "edited_forgeries_manifest.json"), "w", encoding="utf-8") as fh:
        json.dump(dict(generator="build_edited_forgeries.py", seed=args.seed, counts=counts,
                       skipped_sources=skipped, samples=meta), fh, indent=1, ensure_ascii=False)
    print("written:", counts, "| rejected by the GCash check after editing:", rejected)


if __name__ == "__main__":
    main()
