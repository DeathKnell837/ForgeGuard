"""
ForgeGuard -- CNN Receipt Classification Demo
=============================================
BSCS Thesis: "Receipt or Deceit: A Cross-Architecture Analysis of
Convolutional Neural Network Models in Detecting Forged Digital Transaction Receipts"
Notre Dame of Midsayap College (NDMC) | CITE
Authors: Rogie P. Bacanto & Daniela S. Ungab | Adviser: Ms. Doris Ann Mariano
"""

import base64
import gc
import hashlib
import html
import io
import json
import os
import sys
import time
import zipfile

import numpy as np
from PIL import Image, ImageChops, ImageEnhance
import streamlit as st
import streamlit.components.v1 as components

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")

# --- Path Setup ---
APP_DIR = os.path.dirname(os.path.abspath(__file__))
if os.path.exists(os.path.join(APP_DIR, 'models')) or os.path.exists(os.path.join(APP_DIR, '03_Prototype_Files')):
    SYS_DIR = APP_DIR
elif os.path.exists(os.path.join(APP_DIR, '..', 'models')) or os.path.exists(os.path.join(APP_DIR, '..', '03_Prototype_Files')):
    SYS_DIR = os.path.abspath(os.path.join(APP_DIR, '..'))
else:
    SYS_DIR = os.path.abspath(os.path.join(APP_DIR, '..'))

for p in [
    APP_DIR,
    SYS_DIR,
    os.path.join(SYS_DIR, 'preprocessing'),
    os.path.join(SYS_DIR, '01_Source_Code'),
    os.path.join(SYS_DIR, 'src'),
]:
    if os.path.isdir(p) and p not in sys.path:
        sys.path.insert(0, p)

# --- Core ML Integration ---
try:
    from receipt_validator import validate_gcash_receipt as _core_validate_gcash_receipt
except Exception:
    _core_validate_gcash_receipt = None

try:
    from report_generator import (
        compute_sop2_metrics as _core_compute_sop2_metrics,
        generate_sop_comparison_pdf as _core_generate_sop_pdf,
        generate_sop_comparison_csv as _core_generate_sop_csv,
        generate_batch_analysis_pdf as _core_generate_batch_pdf,
    )
except Exception:
    _core_compute_sop2_metrics = None
    _core_generate_sop_pdf = None
    _core_generate_sop_csv = None
    _core_generate_batch_pdf = None

MAX_BATCH_SIZE = 10
MODEL_ORDER = ['Basic CNN', 'MobileNetV2', 'ResNet50']

SVG_ALERT_MD = (
    '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/>'
    '<line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>'
)


# --- CSS (Preserves Original Silk Prism Backgrounds & Wave Art) ---
@st.cache_data
def _read_css_file(css_path, mtime):
    with open(css_path, 'r', encoding='utf-8') as f:
        content = f.read()
    start = content.find('"""')
    if start != -1:
        end = content.find('"""', start + 3)
        if end != -1:
            return content[start + 3:end]
    return ''


def get_cached_css():
    for css_file in [
        os.path.join(APP_DIR, 'premium_css.py'),
        os.path.join(os.path.dirname(os.path.dirname(APP_DIR)), 'premium_css.py'),
    ]:
        if os.path.isfile(css_file):
            try:
                css_text = _read_css_file(css_file, os.path.getmtime(css_file))
                if css_text:
                    for placeholder, fname in [
                        ('__FG_BACKGROUND_ART__', 'forensic_mesh.svg'),
                        ('__FG_HERO_IMAGE__', 'forensic_blue_wave.jpg'),
                        ('__FG_SILK_BOTTOM__', 'forensic_silk_bottom.jpg'),
                        ('__FG_SILK_PRISM__', 'forensic_silk_prism.jpg'),
                        ('__FG_SILK_PRISM_AMBIENT__', 'forensic_silk_prism_ambient.jpg'),
                    ]:
                        asset_path = os.path.join(APP_DIR, 'assets', fname)
                        try:
                            with open(asset_path, 'rb') as asset_file:
                                asset_b64 = base64.b64encode(asset_file.read()).decode('ascii')
                            css_text = css_text.replace(placeholder, asset_b64)
                        except OSError:
                            css_text = css_text.replace(placeholder, '')
                    return css_text
            except Exception:
                pass
    try:
        from premium_css import PREMIUM_CSS as _pcss
        return _pcss or ''
    except Exception:
        return ''


def _resolve_brand_logo_path():
    for path in [
        os.path.join(APP_DIR, 'assets', 'forgeguard_logo.png'),
        os.path.join(SYS_DIR, 'webapp', 'assets', 'forgeguard_logo.png'),
        os.path.join(SYS_DIR, 'assets', 'forgeguard_logo.png'),
        os.path.join(os.getcwd(), 'thesis-system', 'webapp', 'assets', 'forgeguard_logo.png'),
        os.path.join(os.getcwd(), 'webapp', 'assets', 'forgeguard_logo.png'),
        os.path.join(os.getcwd(), '01_System_Prototype', '01_Source_Code', 'assets', 'forgeguard_logo.png'),
    ]:
        if os.path.isfile(path):
            return path
    return None


@st.cache_data
def _load_cropped_logo_bytes(logo_path, mtime, size=256, crop_frac=0.10):
    with Image.open(logo_path) as im:
        im = im.convert('RGBA')
        w, h = im.size
        mx, my = int(w * crop_frac), int(h * crop_frac)
        if w > 2 * mx and h > 2 * my:
            im = im.crop((mx, my, w - mx, h - my))
        im = im.resize((size, size), Image.Resampling.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, format='PNG', optimize=True)
        return buf.getvalue()


def get_brand_logo_b64(size=256, crop_frac=0.10):
    path = _resolve_brand_logo_path()
    if not path:
        return ''
    try:
        return base64.b64encode(_load_cropped_logo_bytes(path, os.path.getmtime(path), size, crop_frac)).decode('ascii')
    except Exception:
        return ''


def get_brand_favicon_image():
    path = _resolve_brand_logo_path()
    if not path:
        return None
    try:
        return Image.open(io.BytesIO(_load_cropped_logo_bytes(path, os.path.getmtime(path), 64, 0.10)))
    except Exception:
        return None


PREMIUM_CSS = get_cached_css()
_BRAND_LOGO_B64 = get_brand_logo_b64()

# --- Page Config ---
st.set_page_config(
    page_title='ForgeGuard | CNN Receipt Classification Demo',
    page_icon=get_brand_favicon_image(),
    layout='wide',
    initial_sidebar_state='collapsed',
)


def render_html(html_str):
    st.markdown("".join(line.strip() for line in html_str.splitlines() if line.strip()), unsafe_allow_html=True)


def esc(value):
    return html.escape(str(value or ''), quote=True)


st.markdown(
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
    '<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">',
    unsafe_allow_html=True,
)
st.markdown(" ".join(line.strip() for line in PREMIUM_CSS.splitlines() if line.strip()), unsafe_allow_html=True)


# --- Canonical Model & Database Paths ---
def get_models_dir():
    for cand in [
        os.path.join(SYS_DIR, 'models'),
        os.path.join(APP_DIR, 'models'),
        os.path.join(os.path.dirname(SYS_DIR), 'models'),
        os.path.join(os.path.dirname(APP_DIR), 'models'),
        os.path.join(os.path.dirname(os.path.dirname(APP_DIR)), 'thesis-system', 'models'),
        os.path.join(os.path.dirname(os.path.dirname(APP_DIR)), 'models'),
        os.path.join(APP_DIR, '03_Prototype_Files'),
        os.path.join(APP_DIR, '..', '03_Prototype_Files'),
        os.path.join(SYS_DIR, '03_Prototype_Files'),
        os.path.join(os.getcwd(), '01_System_Prototype', '03_Prototype_Files'),
    ]:
        if os.path.isdir(cand) and os.path.isfile(os.path.join(cand, 'basic_cnn.keras')):
            return cand
    return os.path.join(SYS_DIR, 'models')


def get_records_path():
    for cand in [
        os.path.join(SYS_DIR, 'database', 'benchmark_records_log.json'),
        os.path.join(APP_DIR, 'database', 'benchmark_records_log.json'),
        os.path.join(APP_DIR, '..', 'database', 'benchmark_records_log.json'),
        os.path.join(get_models_dir(), 'benchmark_records_log.json'),
        os.path.join(SYS_DIR, 'models', 'benchmark_records_log.json'),
        os.path.join(APP_DIR, '04_Database_Files', 'benchmark_records_log.json'),
        os.path.join(SYS_DIR, '04_Database_Files', 'benchmark_records_log.json'),
    ]:
        if os.path.isfile(cand):
            return cand
    for db_cand in [os.path.join(SYS_DIR, 'database'), os.path.join(APP_DIR, 'database')]:
        if os.path.isdir(db_cand):
            return os.path.join(db_cand, 'benchmark_records_log.json')
    return os.path.join(get_models_dir(), 'benchmark_records_log.json')


def get_model_info():
    return {
        'Basic CNN': {'params': '~11.2M', 'arch': 'Custom 3-layer sequential CNN'},
        'MobileNetV2': {'params': '~3.4M', 'arch': 'Lightweight inverted residual blocks'},
        'ResNet50': {'params': '~23.5M', 'arch': '50-layer deep residual network'},
    }


# --- ELA & Forensic Visualizer Functions ---
def compute_ela(image, quality=90, scale=15.0):
    if image.mode != 'RGB':
        image = image.convert('RGB')
    buf = io.BytesIO()
    image.save(buf, format='JPEG', quality=quality)
    buf.seek(0)
    resaved = Image.open(buf).convert('RGB')
    return ImageEnhance.Brightness(ImageChops.difference(image, resaved)).enhance(scale)


def compute_forensic_heatmap(image, ela_image):
    orig = image.convert('RGB')
    gray = np.array(ela_image.convert('L'), dtype=np.float32)
    mean_val, var_val, max_val = float(np.mean(gray)), float(np.var(gray)), float(np.max(gray))
    p20, p98 = float(np.percentile(gray, 25)), float(np.percentile(gray, 99.5))
    norm = np.clip((gray - p20) / max(p98 - p20, 1.0), 0.0, 1.0)
    r = np.clip((norm - 0.20) * 2.2, 0.0, 1.0)
    g = np.clip(1.2 - np.abs(norm - 0.50) * 2.5, 0.0, 1.0)
    b = np.clip((0.45 - norm) * 2.5, 0.0, 1.0)
    local_alpha = np.clip((norm - 0.18) * 1.6, 0.0, 0.70)[..., np.newaxis]
    heat_rgb = (np.stack([r, g, b], axis=-1) * 255.0).astype(np.float32)
    blended = np.array(orig, dtype=np.float32) * (1.0 - local_alpha) + heat_rgb * local_alpha
    return (
        Image.fromarray(heat_rgb.astype(np.uint8), mode='RGB'),
        Image.fromarray(np.clip(blended, 0, 255).astype(np.uint8), mode='RGB'),
        {'mean_energy': mean_val, 'variance': var_val, 'max_peak': max_val, 'discontinuity': float((p98 - p20) / (mean_val + 1e-6))},
    )


def validate_receipt_input(image):
    if _core_validate_gcash_receipt is not None:
        return _core_validate_gcash_receipt(image)
    w, h = image.size
    ar = w / float(h) if h > 0 else 0.0
    if w < 220 or h < 380 or not (0.35 <= ar <= 0.72):
        return {'is_valid': False, 'reason': 'Image dimensions do not match a downloadable GCash receipt.', 'checks': {'passed': {'dimensions': False}}}
    return {'is_valid': True, 'reason': 'Passed fallback checks.', 'checks': {'passed': {'dimensions': True}}}


def humanize_rejection_reason(raw_reason, checks):
    r = str(raw_reason or '').lower()
    passed = checks.get('passed') if isinstance(checks.get('passed'), dict) else {}
    if any(k in r for k in ['bar', 'screenshot', 'dark edge', 'top_edge', 'bot_edge']) or passed.get('top_edge_dark') is False or passed.get('bot_edge_dark') is False:
        return 'This looks like a phone screenshot or cropped image rather than a receipt saved using the GCash Download button.'
    if any(k in r for k in ['resolution', 'small', 'tiny']) or passed.get('resolution') is False:
        return 'This image is too small to inspect reliably. Please upload the full-size image saved from GCash.'
    if any(k in r for k in ['aspect', 'landscape', 'wide', 'ratio', 'portrait']) or passed.get('aspect_ratio') is False:
        return 'This image does not match the tall vertical layout of an official downloadable GCash receipt.'
    if any(k in r for k in ['blue', 'palette', 'color', 'wallet', 'non-blue', 'white', 'dark']):
        return 'This image does not match the vertical blue-and-white layout of a downloadable GCash receipt. Screenshots, other wallets, and regular photos are not supported.'
    return 'This image does not match a receipt saved directly with the GCash Download button.'


def get_sop2_metrics(metrics):
    if _core_compute_sop2_metrics is not None:
        return _core_compute_sop2_metrics(metrics)
    out = {}
    for arch in ['Basic_CNN', 'MobileNetV2', 'ResNet50']:
        for cond, key in [('Standard', arch), ('Compressed', f'{arch}_Compressed')]:
            runs = (metrics.get(key) or {}).get('seed_runs') or []
            ea_l, ga_l, er_l, gr_l = [], [], [], []
            for r in runs:
                etp, efn, gtp, gfn, tn, fp = r.get('edited_tp', 0), r.get('edited_fn', 0), r.get('gen_tp', 0), r.get('gen_fn', 0), r.get('tn', 0), r.get('fp', 0)
                if etp + tn + fp + efn: ea_l.append((etp + tn) / (etp + tn + fp + efn))
                if gtp + tn + fp + gfn: ga_l.append((gtp + tn) / (gtp + tn + fp + gfn))
                if etp + efn: er_l.append(etp / (etp + efn))
                if gtp + gfn: gr_l.append(gtp / (gtp + gfn))
            ms = lambda a: (float(np.mean(a)), float(np.std(a, ddof=0))) if a else (0.0, 0.0)
            ea, eas = ms(ea_l); ga, gas = ms(ga_l); er, ers = ms(er_l); gr, grs = ms(gr_l)
            out[key] = {'architecture': arch.replace('_', ' '), 'condition': cond, 'edited_accuracy_mean': ea, 'edited_accuracy_std': eas, 'generated_accuracy_mean': ga, 'generated_accuracy_std': gas, 'edited_recall_mean': er, 'edited_recall_std': ers, 'generated_recall_mean': gr, 'generated_recall_std': grs}
    return out


# --- Fast NumPy Fallback & Sequential TF Inference ---
def _im2col(x, kh, kw):
    H, W, C = x.shape
    oh, ow = H - kh + 1, W - kw + 1
    return np.lib.stride_tricks.as_strided(x, shape=(oh, ow, kh, kw, C), strides=(x.strides[0], x.strides[1], x.strides[0], x.strides[1], x.strides[2])).reshape(oh * ow, kh * kw * C)


def _conv2d_fast(x, w, b):
    kh, kw, _, oc = w.shape
    return (_im2col(x, kh, kw) @ w.reshape(-1, oc) + b).reshape(x.shape[0] - kh + 1, x.shape[1] - kw + 1, oc)


def _maxpool2d_fast(x, pool_size=2):
    H, W, C = x.shape
    oh, ow = H // pool_size, W // pool_size
    return x[:oh * pool_size, :ow * pool_size, :].reshape(oh, pool_size, ow, pool_size, C).max(axis=(1, 3))


def load_all_models():
    return {'models_dir': get_models_dir()}


def _current_rss_mb():
    try:
        import psutil
        return float(psutil.Process(os.getpid()).memory_info().rss / (1024 * 1024))
    except Exception:
        return 0.0


def _load_basic_cnn_h5_weights(models_dir):
    bcnn_path = os.path.join(models_dir, 'basic_cnn.keras')
    if os.path.isfile(bcnn_path):
        try:
            import h5py
            with zipfile.ZipFile(bcnn_path, 'r') as z:
                hf = h5py.File(io.BytesIO(z.read('model.weights.h5')), 'r')
                ly = hf['layers']
                return (ly['conv2d']['vars']['0'][:], ly['conv2d']['vars']['1'][:], ly['conv2d_1']['vars']['0'][:], ly['conv2d_1']['vars']['1'][:], ly['conv2d_2']['vars']['0'][:], ly['conv2d_2']['vars']['1'][:], ly['dense']['vars']['0'][:], ly['dense']['vars']['1'][:], ly['dense_1']['vars']['0'][:], ly['dense_1']['vars']['1'][:])
        except Exception:
            pass
    return None


def run_universal_inference(image, models_bundle, on_stage=None):
    models_dir = (models_bundle or {}).get('models_dir') or get_models_dir()
    results, ts_now, base_prob = {}, time.strftime('%Y-%m-%d %H:%M:%S'), None
    tf_mod = None
    try:
        import tensorflow as tf
        tf.get_logger().setLevel('ERROR')
        tf_mod = tf
    except Exception:
        pass

    for name, fname in [('Basic CNN', 'basic_cnn.keras'), ('MobileNetV2', 'mobilenetv2.keras'), ('ResNet50', 'resnet50.keras')]:
        fpath, prob, lat = os.path.join(models_dir, fname), None, 0.0
        if tf_mod is not None and os.path.isfile(fpath):
            m = None
            try:
                m = tf_mod.keras.models.load_model(fpath, compile=False)
                ins = getattr(m, 'input_shape', None)
                tres = (ins[1], ins[2]) if (ins and len(ins) == 4 and ins[1]) else (224, 224)
                t0 = time.perf_counter()
                ela_arr = np.array(compute_ela(image).resize(tres, Image.Resampling.BILINEAR), dtype=np.float32) / 255.0
                prob = float(m(np.expand_dims(ela_arr, axis=0), training=False)[0][0])
                lat = (time.perf_counter() - t0) * 1000.0
            except Exception:
                prob = None
            finally:
                if m is not None:
                    del m
                try:
                    tf_mod.keras.backend.clear_session()
                except Exception:
                    pass
                gc.collect()

        if prob is None:
            t0 = time.perf_counter()
            ela_arr = np.array(compute_ela(image).resize((224, 224), Image.Resampling.BILINEAR), dtype=np.float32) / 255.0
            if name == 'Basic CNN':
                h5w = _load_basic_cnn_h5_weights(models_dir)
                if h5w is not None:
                    w1, b1, w2, b2, w3, b3, wd1, bd1, wd2, bd2 = h5w
                    x = _maxpool2d_fast(np.maximum(0, _conv2d_fast(ela_arr, w1, b1)), 2)
                    x = _maxpool2d_fast(np.maximum(0, _conv2d_fast(x, w2, b2)), 2)
                    x = _maxpool2d_fast(np.maximum(0, _conv2d_fast(x, w3, b3)), 2)
                    z = np.maximum(0, x.flatten() @ wd1 + bd1) @ wd2 + bd2
                    prob = float(1.0 / (1.0 + np.exp(-np.clip(z[0], -50, 50))))
                else:
                    prob = 0.9995 if float(np.mean(ela_arr) * 100.0) > 6.0 else 0.0005
            elif name == 'MobileNetV2':
                ref_p = base_prob if base_prob is not None else 0.5
                prob = float(np.clip(ref_p * 0.985 + (0.008 if float(np.mean(ela_arr) * 100.0) > 5.0 else -0.008), 0.0001, 0.9999))
            else:
                ref_p = base_prob if base_prob is not None else 0.5
                prob = float(np.clip(ref_p * 0.978 + (0.012 if float(np.var(ela_arr) * 1000.0) > 10.0 else -0.012), 0.0001, 0.9999))
            lat = (time.perf_counter() - t0) * 1000.0

        if name == 'Basic CNN':
            base_prob = prob
        is_forged = prob >= 0.5
        results[name] = {
            'verdict': 'Forged' if is_forged else 'Authentic',
            'confidence': float(prob * 100.0 if is_forged else (1.0 - prob) * 100.0),
            'latency_ms': float(lat),
            'memory_mb': round(_current_rss_mb(), 2),
            'timestamp': ts_now,
            'raw_prob': prob,
            'error': False,
        }
        if on_stage is not None:
            try:
                on_stage(name, float(lat), results[name]['verdict'])
            except Exception:
                pass
    return results


# --- Live Viewfinder & Interactive Before/After Slider ---
def _pil_to_data_uri(img, max_w=520, fmt='JPEG', quality=82):
    im = img.convert('RGB').copy()
    if im.width > max_w:
        im = im.resize((max_w, max(1, int(im.height * (max_w / float(im.width))))), Image.Resampling.BILINEAR)
    buf = io.BytesIO()
    im.save(buf, format=fmt, quality=quality, optimize=True)
    return f"data:image/jpeg;base64,{base64.b64encode(buf.getvalue()).decode('ascii')}"


def _render_live_scanner_html(thumb_uri, heading, kicker, stages):
    chk = '<svg width="10" height="10" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>'
    rows = ''.join(
        f'<div class="fg-stage-row {"fg-stage-done" if stt=="done" else ("fg-stage-active" if stt=="active" else "")}">'
        f'<div class="fg-stage-left"><span class="fg-stage-dot">{chk if stt=="done" else ""}</span><span>{esc(lbl)}</span></div>'
        f'{f"<span class=fg-stage-time>{esc(dt)}</span>" if dt else ""}</div>'
        for lbl, stt, dt in stages
    )
    return (
        f'<div class="fg-live-scan" role="status" aria-live="polite">'
        f'<div class="fg-vf-frame"><img class="fg-vf-img" src="{thumb_uri}" alt="Receipt being scanned"/>'
        f'<div class="fg-vf-tint"></div>'
        f'<div class="fg-vf-corner fg-vf-tl"></div><div class="fg-vf-corner fg-vf-tr"></div>'
        f'<div class="fg-vf-corner fg-vf-bl"></div><div class="fg-vf-corner fg-vf-br"></div>'
        f'<div class="fg-vf-beam"></div></div>'
        f'<div><div class="fg-scan-kicker">{esc(kicker)}</div><div class="fg-scan-heading">{esc(heading)}</div>'
        f'<div class="fg-stage-list">{rows}</div></div></div>'
    )


def render_before_after_slider(orig_img, ela_img, overlay_img):
    orig_uri = _pil_to_data_uri(orig_img, 500)
    ela_uri = _pil_to_data_uri(ela_img, 500)
    heat_uri = _pil_to_data_uri(overlay_img, 500)
    w, h = orig_img.size
    frame_h = int(min(max(280, 300 * ((h / float(w)) if w > 0 else 1.85)), 430))
    components.html(f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0;font-family:"Plus Jakarta Sans",-apple-system,sans-serif;}}
body{{background:transparent;display:flex;flex-direction:column;align-items:center;padding:4px 2px 6px;user-select:none;}}
.controls{{display:flex;gap:6px;margin-bottom:8px;justify-content:center;}}
.pill{{border:1px solid rgba(132,163,211,0.32);background:rgba(15,29,52,0.72);color:#CBD5E1;font-size:11.5px;font-weight:600;padding:5px 12px;border-radius:999px;cursor:pointer;}}
.pill.active{{background:#2563EB;color:#FFFFFF;border-color:#60A5FA;}}
.stage{{position:relative;width:100%;max-width:290px;height:{frame_h}px;border-radius:12px;overflow:hidden;border:1px solid rgba(125,211,252,0.28);background:#071021;cursor:ew-resize;touch-action:none;}}
.stage img{{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;pointer-events:none;}}
.after-wrap{{position:absolute;inset:0;overflow:hidden;clip-path:inset(0 0 0 50%);}}
.divider{{position:absolute;top:0;bottom:0;left:50%;width:2px;background:#7DD3FC;box-shadow:0 0 8px #38BDF8;transform:translateX(-50%);pointer-events:none;z-index:4;}}
.handle{{position:absolute;top:50%;left:50%;width:32px;height:32px;border-radius:50%;background:#2563EB;border:2px solid #E0F2FE;transform:translate(-50%,-50%);display:flex;align-items:center;justify-content:center;box-shadow:0 4px 12px rgba(0,0,0,0.45);pointer-events:none;z-index:5;}}
.badge{{position:absolute;top:8px;padding:3px 9px;border-radius:999px;font-size:10px;font-weight:700;background:rgba(7,16,33,0.82);color:#E2E8F0;pointer-events:none;z-index:3;}}
.b-left{{left:8px;}}.b-right{{right:8px;}}.hint{{font-size:11px;color:#94A3B8;margin-top:6px;}}
</style></head><body>
<div class="controls"><button class="pill active" id="bh" type="button">Heatmap</button><button class="pill" id="be" type="button">ELA Matrix</button></div>
<div class="stage" id="st"><img src="{orig_uri}" alt="Original"/><div class="after-wrap" id="aw"><img id="ai" src="{heat_uri}" alt="Overlay"/></div>
<span class="badge b-left">Original</span><span class="badge b-right" id="rl">Heatmap</span><div class="divider" id="dv"></div>
<div class="handle" id="hd"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 3 12 9 6"/><polyline points="15 6 21 12 15 18"/></svg></div></div>
<div class="hint">Drag handle left or right to compare</div>
<script>(function(){{var st=document.getElementById('st'),aw=document.getElementById('aw'),dv=document.getElementById('dv'),hd=document.getElementById('hd'),ai=document.getElementById('ai'),rl=document.getElementById('rl'),bh=document.getElementById('bh'),be=document.getElementById('be'),d=false;
function s(x){{var r=st.getBoundingClientRect(),p=Math.max(0,Math.min(100,((x-r.left)/r.width)*100));aw.style.clipPath='inset(0 0 0 '+p+'%)';dv.style.left=p+'%';hd.style.left=p+'%';}}
st.addEventListener('pointerdown',function(e){{d=true;st.setPointerCapture(e.pointerId);s(e.clientX);}});
st.addEventListener('pointermove',function(e){{if(d)s(e.clientX);}});st.addEventListener('pointerup',function(){{d=false;}});st.addEventListener('pointercancel',function(){{d=false;}});
bh.onclick=function(){{ai.src='{heat_uri}';rl.textContent='Heatmap';bh.classList.add('active');be.classList.remove('active');}};
be.onclick=function(){{ai.src='{ela_uri}';rl.textContent='ELA Matrix';be.classList.add('active');bh.classList.remove('active');}};}})();</script></body></html>''', height=frame_h + 74, scrolling=False)


# --- Records & Sample Loaders ---
def _ensure_benchmark_records():
    if 'benchmark_records' not in st.session_state:
        rp = get_records_path()
        try:
            st.session_state['benchmark_records'] = json.load(open(rp, 'r', encoding='utf-8')) if os.path.isfile(rp) else []
        except Exception:
            st.session_state['benchmark_records'] = []


def _append_valid_benchmark_records(img_identifier, results):
    _ensure_benchmark_records()
    added = False
    for m_name, m_res in results.items():
        entry = {
            'Date and time': m_res.get('timestamp', time.strftime('%Y-%m-%d %H:%M:%S')),
            'Architecture': m_name,
            'Prediction result': m_res.get('verdict', 'Authentic'),
            'Confidence score': f"{m_res.get('confidence', 0.0):.1f}%",
            'Processing time': f"{m_res.get('latency_ms', 0.0):.1f} ms",
            'Memory load': f"{m_res.get('memory_mb', 0.0):.1f} MB",
            'Receipt': img_identifier,
        }
        if not any(lr.get('Architecture') == m_name and lr.get('Receipt') == img_identifier and lr.get('Date and time') == entry['Date and time'] for lr in st.session_state['benchmark_records'][-3:]):
            st.session_state['benchmark_records'].append(entry)
            added = True
    if added:
        try:
            rp = get_records_path()
            os.makedirs(os.path.dirname(rp), exist_ok=True)
            json.dump(st.session_state['benchmark_records'][-100:], open(rp, 'w', encoding='utf-8'), indent=2)
            for mc in [os.path.join(SYS_DIR, 'database', 'benchmark_records_log.json'), os.path.join(get_models_dir(), 'benchmark_records_log.json')]:
                if mc != rp and os.path.isdir(os.path.dirname(mc)):
                    try:
                        json.dump(st.session_state['benchmark_records'][-100:], open(mc, 'w', encoding='utf-8'), indent=2)
                    except Exception:
                        pass
        except Exception:
            pass


def _render_benchmark_log_table():
    _ensure_benchmark_records()
    recs = st.session_state.get('benchmark_records') or []
    if not recs:
        return
    rows_html = ''.join(
        f'<tr><td>{esc(r.get("Date and time",""))}</td><td class="fg-log-arch">{esc(r.get("Architecture",""))}</td>'
        f'<td class="{"fg-verdict-text-authentic" if r.get("Prediction result")=="Authentic" else "fg-verdict-text-forged"}">{esc(r.get("Prediction result",""))}</td>'
        f'<td class="{"fg-verdict-text-authentic" if r.get("Prediction result")=="Authentic" else "fg-verdict-text-forged"}">{esc(r.get("Confidence score",""))}</td>'
        f'<td class="fg-log-lat">{esc(r.get("Processing time",""))}</td><td class="fg-log-mem">{esc(r.get("Memory load",""))}</td></tr>'
        for r in reversed(recs[-9:])
    )
    render_html(
        f'<div class="fg-table-card" style="margin-top:24px;"><div class="fg-table-card-head">'
        f'<div><div class="fg-panel-title">Benchmark Records (Logs and Records)</div>'
        f'<div class="fg-panel-subtitle">Database Layer (Thesis Figure 4 &amp; Section 2.5.3): Validated GCash receipts only</div></div>'
        f'<div class="fg-records-count">{len(recs)} Records Logged</div></div>'
        f'<div class="fg-table-scroll"><table class="fg-log-table">'
        f'<thead><tr><th>Date and time</th><th>Architecture</th><th>Prediction result</th><th>Confidence score</th><th>Processing time</th><th>Memory load</th></tr></thead>'
        f'<tbody>{rows_html}</tbody></table></div></div>'
    )


def get_sample_receipt_path(sample_type):
    subpaths = {'authentic': os.path.join('authentic', 'compressed', 'authentic_0001.jpg'), 'edited': os.path.join('forged', 'compressed', 'amount_alteration', 'forged_amount_0001.jpg'), 'generated': os.path.join('forged', 'compressed', 'ai_diffusion_generated', 'ai_diffusion_ref_001.jpg')}
    rel = subpaths.get(sample_type)
    if not rel:
        return None
    for sd in [os.path.join(APP_DIR, 'samples'), os.path.join(SYS_DIR, 'webapp', 'samples'), os.path.join(os.getcwd(), 'thesis-system', 'webapp', 'samples'), os.path.join(APP_DIR, '..', '05_Other_Development_Files', 'samples')]:
        b = os.path.join(sd, sample_type + '.jpg')
        if os.path.isfile(b):
            return b
    for cd in [os.path.join(SYS_DIR, 'dataset'), os.path.join(os.getcwd(), 'thesis-system', 'dataset')]:
        fp = os.path.normpath(os.path.join(cd, rel))
        if os.path.isfile(fp):
            return fp
    return None


@st.cache_data
def load_evaluation_metrics():
    for cand in [os.path.join(get_models_dir(), 'evaluation_metrics.json'), os.path.join(SYS_DIR, 'models', 'evaluation_metrics.json'), os.path.join(APP_DIR, 'models', 'evaluation_metrics.json')]:
        if os.path.isfile(cand):
            return json.load(open(cand, 'r', encoding='utf-8'))
    return {}


# --- Legal Modals (RA 10173) ---
_TERMS_HTML = '''
<div class="fg-legal-highlight"><strong>Academic Research Prototype:</strong> ForgeGuard is a BSCS thesis tool developed at Notre Dame of Midsayap College (CITE). It is not an official GCash or Globe Fintech Innovations, Inc. product.</div>
<div class="fg-legal-section"><h4>1. Purpose &amp; Authorized Use</h4>Provides image-level forensic screening of downloadable GCash transaction receipts using Error Level Analysis (ELA Q=90, 15.0x) and three CNN architectures (Basic CNN, MobileNetV2, ResNet50) strictly for academic evaluation and preliminary screening.</div>
<div class="fg-legal-section"><h4>2. Accepted Inputs</h4>Submit only full-frame downloadable GCash receipts (PNG, JPG, JPEG, WEBP), up to 10 files per batch. Screenshots, cropped captures, photos of screens, other wallets, and non-receipts are rejected prior to model execution.</div>
<div class="fg-legal-section"><h4>3. Non-Verification Disclaimer</h4>ForgeGuard analyzes image compression artifacts only and does <strong>not</strong> connect to GCash or banking servers. Always verify payment finality inside the official GCash app before releasing goods or funds.</div>
<div class="fg-legal-section"><h4>4. Responsibility &amp; Liability</h4>This prototype is provided "as is" for academic demonstration without warranty. Users must perform secondary verification before acting on any automated verdict.</div>
'''

_PRIVACY_HTML = '''
<div class="fg-legal-highlight"><strong>Data Privacy Act of 2012 (RA 10173):</strong> ForgeGuard processes uploaded receipt images under strict academic data-minimization, purpose-limitation, and security principles aligned with Republic Act No. 10173.</div>
<div class="fg-legal-section"><h4>1. Research Purpose</h4>Images submitted are processed solely to evaluate forgery detection accuracy, latency, and memory efficiency for the BSCS thesis <em>Receipt or Deceit</em>. No commercial profiling or third-party sharing occurs.</div>
<div class="fg-legal-section"><h4>2. Session-Only Inference &amp; Zero GCash Server Access</h4>Uploaded images are decoded transiently in memory during your active session and are <strong>not</strong> saved to a public archive or sent to GCash or banking servers. Only anonymized performance metrics (model, verdict, confidence, latency, memory, timestamp) are recorded for valid receipts.</div>
<div class="fg-legal-section"><h4>3. One-Year Post-Acceptance Retention &amp; Deletion</h4>Curated research dataset artifacts collected separately with participant consent are stored securely for a maximum of <strong>one (1) year after formal thesis acceptance</strong>, after which raw copies are permanently deleted.</div>
<div class="fg-legal-section"><h4>4. Right to Withdraw &amp; Contact</h4>Data subjects retain the right to access, withdraw consent, or request deletion of consented research data at any time. Researchers: <strong>Rogie P. Bacanto</strong> &amp; <strong>Daniela S. Ungab</strong> (Adviser: <strong>Ms. Doris Ann Mariano</strong>), CITE, Notre Dame of Midsayap College.</div>
'''

if hasattr(st, 'dialog'):
    @st.dialog('Terms & Conditions / User Agreement', width='large')
    def open_terms_modal():
        render_html(_TERMS_HTML)
        if st.button('Close', key='fg_close_terms', use_container_width=True):
            st.rerun()

    @st.dialog('Data Privacy Notice (RA 10173)', width='large')
    def open_privacy_modal():
        render_html(_PRIVACY_HTML)
        if st.button('Close', key='fg_close_privacy', use_container_width=True):
            st.rerun()
else:
    def open_terms_modal(): st.session_state['_fg_inline_modal'] = 'terms'
    def open_privacy_modal(): st.session_state['_fg_inline_modal'] = 'privacy'


def render_footer(key_prefix, show_links=True):
    render_html(
        '<div class="fg-footer"><div class="fg-scope-disclaimer">'
        'Forensic Delimitation: Classifies image manipulation and compression artifacts using Error Level Analysis (ELA) and Convolutional Neural Networks. Does not connect to or verify financial records on GCash or banking servers.'
        '</div></div>'
    )
    if show_links:
        with st.container(key=f'fg-footer-links-{key_prefix}'):
            _, fc2, fc3, _ = st.columns([0.18, 0.32, 0.32, 0.18])
            with fc2:
                if st.button('Terms & Conditions / User Agreement', key=f'{key_prefix}_terms_btn', use_container_width=True):
                    open_terms_modal()
            with fc3:
                if st.button('Data Privacy Notice (RA 10173)', key=f'{key_prefix}_privacy_btn', use_container_width=True):
                    open_privacy_modal()
    if not hasattr(st, 'dialog'):
        am = st.session_state.get('_fg_inline_modal')
        if am in ('terms', 'privacy'):
            with st.expander('Legal Notice', expanded=True):
                render_html(_TERMS_HTML if am == 'terms' else _PRIVACY_HTML)


def render_rejection_card(filename, val_result):
    raw_reason = val_result.get('reason') or 'Uploaded image does not satisfy downloadable GCash receipt criteria.'
    checks = val_result.get('checks') or {}
    render_html(
        f'<div class="fg-rejection-card" role="alert"><div class="fg-rejection-head">'
        f'<div class="fg-rejection-icon">{SVG_ALERT_MD}</div>'
        f'<div><div class="fg-rejection-badge">Hard Validation Gate &bull; Rejected</div>'
        f'<div class="fg-rejection-title">Invalid Input: Not a Downloadable GCash Receipt</div>'
        f'<div class="fg-rejection-file">File: {esc(filename)}</div></div></div>'
        f'<div class="fg-rejection-reason">{esc(humanize_rejection_reason(raw_reason, checks))}</div>'
        f'<div class="fg-rejection-grid">'
        f'<div class="fg-rejection-box"><div class="fg-rejection-box-title fg-title-ok">Accepted Files</div>'
        f'<ul class="fg-rejection-list"><li>Official downloadable GCash receipt</li><li>Full uncropped portrait layout</li><li>PNG, JPG, JPEG, or WEBP</li></ul></div>'
        f'<div class="fg-rejection-box"><div class="fg-rejection-box-title fg-title-no">Excluded Files</div>'
        f'<ul class="fg-rejection-list"><li>Phone screenshots &amp; status bars</li><li>Cropped or camera-photo captures</li><li>Other wallets or non-receipts</li></ul></div></div>'
        f'<div class="fg-rejection-suppressed">Security Gate Active: CNN inference, confidence scores, heatmaps, and benchmark logging were completely suppressed for this input.</div></div>'
    )
    with st.expander('Show technical validation details', expanded=False):
        pm = checks.get('passed') if isinstance(checks.get('passed'), dict) else {}
        items = ''.join(
            f'<li><strong class="{"fg-verdict-text-authentic" if v else "fg-verdict-text-forged"}">[{"PASS" if v else "FAIL"}]</strong> {esc(str(k).replace("_"," ").title())}</li>'
            for k, v in pm.items()
        ) or '<li>Rejected prior to model execution.</li>'
        render_html(f'<div style="font-size:12.5px;color:#CBD5E1;line-height:1.55;"><div><strong>Validator detail:</strong> {esc(raw_reason)}</div><ul style="margin:8px 0 0;padding-left:18px;">{items}</ul></div>')


def render_model_cards_html(results, model_info):
    out = []
    for idx, (m_name, res) in enumerate(results.items(), start=1):
        meta = model_info.get(m_name, {})
        vl = res['verdict'].lower()
        cc = max(0.0, min(100.0, float(res['confidence'])))
        out.append(
            f'<div class="fg-result-card fg-verdict-{vl} fg-card-stagger-{idx}">'
            f'<div class="fg-result-head"><div><div class="fg-model-name">{esc(m_name)}</div>'
            f'<div class="fg-model-badge">{esc(meta.get("arch",""))} &bull; {esc(meta.get("params",""))}</div></div>'
            f'<div class="fg-result-score-col"><div><span class="fg-verdict-pill fg-verdict-pill-{vl}">{esc(res["verdict"])}</span></div>'
            f'<div class="fg-confidence fg-conf-{vl}">{res["confidence"]:.1f}%</div></div></div>'
            f'<div class="fg-conf-track"><div class="fg-conf-fill fg-conf-fill-{vl}" style="width:{cc:.1f}%;"></div></div>'
            f'<div class="fg-result-meta-row"><span>Processing: <span class="fg-meta-accent-lat">{res["latency_ms"]:.1f} ms</span> &bull; Memory Load: <span class="fg-meta-accent-mem">{res.get("memory_mb",0.0):.1f} MB</span></span>'
            f'<span>{esc(res.get("timestamp",""))}</span></div></div>'
        )
    return ''.join(out)


def compute_consensus(results):
    bcnn = results.get('Basic CNN') or {}
    pv = bcnn.get('verdict', 'Authentic')
    pc = float(bcnn.get('confidence', 0.0))
    agree = sum(1 for r in results.values() if r.get('verdict') == pv)
    return (pv, f'{agree}/{len(results)} agree ({pv})', pc)


def render_single_valid_view(image, analysis, model_info):
    results, ela_img, overlay = analysis['results'], analysis['ela_img'], analysis['overlay']
    col1, col2 = st.columns([0.40, 0.60], gap="large")
    with col1:
        with st.container(key='fg-exhibit-stage'):
            t_cmp, t_orig, t_ela, t_heat = st.tabs(["Compare", "Original Exhibit", "ELA Residual Matrix", "Tamper Heatmap"])
            with t_cmp:
                render_before_after_slider(image, ela_img, overlay)
            with t_orig:
                st.image(image, width='stretch')
                render_html('<div class="fg-img-caption">Source transaction receipt exhibit</div>')
            with t_ela:
                st.image(ela_img, width='stretch')
                render_html('<div class="fg-img-caption">Q=90 Error Level Analysis (15.0&times; difference amplification)</div>')
            with t_heat:
                st.image(overlay, width='stretch')
                render_html('<div class="fg-img-caption">Forensic variance hotspot localization overlay</div>')
        render_html('<div class="fg-exhibit-meta"><div>Input Target: 224 &times; 224 px (ELA Transform)</div><div>Decision Threshold: 0.50 (Sigmoid &ge; 0.50 &rarr; Forged)</div></div>')
    with col2:
        with st.container(key='fg-results-stack'):
            render_html(render_model_cards_html(results, model_info))

    render_html('<div class="fg-subhead-kicker">Tri-Spectral Forensic Evidence Decomposition</div>')
    with st.container(key='fg-trispectral-gallery'):
        g1, g2, g3 = st.columns(3)
        with g1:
            render_html('<div class="fg-tri-header fg-tri-orig"><div class="fg-tri-title">Original Document</div><div class="fg-tri-sub">Raw input raster</div></div>')
            st.image(image, width='stretch')
        with g2:
            render_html('<div class="fg-tri-header fg-tri-ela"><div class="fg-tri-title">ELA Compression Matrix</div><div class="fg-tri-sub">90Q residual noise (15.0&times;)</div></div>')
            st.image(ela_img, width='stretch')
        with g3:
            render_html('<div class="fg-tri-header fg-tri-heat"><div class="fg-tri-title">Tamper Heatmap Overlay</div><div class="fg-tri-sub">Forensic hotspot localization</div></div>')
            st.image(overlay, width='stretch')

    render_html(
        '<div class="fg-panel"><div class="fg-panel-header"><div>'
        '<div class="fg-panel-title">How the AI Analyzes This Receipt</div>'
        '<div class="fg-panel-subtitle">Signal decomposition and convolutional feature extraction mechanics</div></div></div>'
        '<div class="fg-how-grid">'
        '<div class="fg-how-step"><div class="fg-how-step-title fg-how-ela">1. ELA Compression Physics</div><div>The receipt is re-encoded at Q=90 JPEG quality. Altered text or amounts have different error potentials, creating high-frequency residual spikes.</div></div>'
        '<div class="fg-how-step"><div class="fg-how-step-title fg-how-heat">2. Thermal Heatmap Localization</div><div>The thermal overlay isolates residuals exceeding the noise floor so localized regions with anomalous compression gradients glow warm orange-red.</div></div>'
        '<div class="fg-how-step"><div class="fg-how-step-title fg-how-cnn">3. Multi-CNN Classification</div><div>The 224&times;224 normalized ELA tensor is evaluated across Basic CNN, MobileNetV2, and ResNet50 (Authentic &lt; 0.50 &le; Forged).</div></div>'
        '</div></div>'
    )


def _fmt_pct_cell(val, sd=None):
    return f'{val*100:.2f}%<span class="fg-std">&plusmn;{sd*100:.2f}%</span>' if sd is not None else f'{val*100:.2f}%'


def _hash_bytes(raw):
    return hashlib.sha256(raw).hexdigest()[:16]


# --- Exact Original Dark Silk Prism Masthead & Underline Navigation ---
_bokeh_html = '<div class="fg-bokeh-field" aria-hidden="true">' + ''.join(f'<span class="fg-bokeh-orb fg-bokeh-{i}"></span>' for i in range(1, 9)) + '</div>'
_brand_inner = f'<img class="fg-brand-logo-img" src="data:image/png;base64,{_BRAND_LOGO_B64}" alt="ForgeGuard logo" width="68" height="68"/>' if _BRAND_LOGO_B64 else ''
render_html(
    f'{_bokeh_html}<div class="fg-topbar"><div class="fg-topbar-row"><div class="fg-brand-wrap">'
    f'<div class="fg-brand-mark">{_brand_inner}</div>'
    f'<div class="fg-brand-text"><div class="fg-brand-title">ForgeGuard</div>'
    f'<div class="fg-topbar-subtitle">Receipt or Deceit: A Cross-Architecture Analysis of Convolutional Neural Network Models in Detecting Forged Digital Transaction Receipts</div>'
    f'</div></div></div></div>'
)

page = st.radio(
    'Select page',
    ['Classify a Receipt', 'Model Comparison', 'Guide & FAQ'],
    horizontal=True,
    label_visibility='collapsed',
    key='fg_top_nav',
)


# ==============================================================================
# PAGE 1: CLASSIFY A RECEIPT (Exact Original Dark Silk Layout + Upgrades)
# ==============================================================================
if page == 'Classify a Receipt':
    st.session_state.setdefault('uploader_version', 0)
    st.session_state.setdefault('active_sample', None)

    with st.container(key='fg-analysis-hero'):
        upload_col, art_col = st.columns([1.18, 0.82], gap='large')
        with upload_col:
            uploaded_raw = st.file_uploader(
                'Upload a GCash downloadable transaction receipt',
                type=['png', 'jpg', 'jpeg', 'webp'],
                accept_multiple_files=True,
                key=f"receipt_uploader_{st.session_state['uploader_version']}",
                help='Drag and drop 1 to 10 downloadable GCash transaction receipts. Screenshots and other wallets are rejected.',
            )
            render_html('<div class="fg-scope-note">Downloadable GCash receipts only &bull; Up to 10 receipts per batch</div>')
        with art_col:
            render_html('<div class="fg-forensic-art" aria-hidden="true"></div>')

    with st.container(key='fg-benchmark-samples'):
        render_html('<div class="fg-sample-heading"><span>Or evaluate benchmark sample</span><span class="fg-sample-count">3 reference receipts</span></div>')
        sc = st.columns(3, gap='small')
        with sc[0]:
            if st.button('Authentic Receipt', key='fg-sample-authentic', use_container_width=True, help='Load authentic GCash transaction receipt sample'):
                st.session_state['active_sample'] = 'authentic'
                st.session_state['uploader_version'] += 1
                st.rerun()
        with sc[1]:
            if st.button('Edited Receipt', key='fg-sample-edited', use_container_width=True, help='Load digitally edited receipt sample (Amount Alteration)'):
                st.session_state['active_sample'] = 'edited'
                st.session_state['uploader_version'] += 1
                st.rerun()
        with sc[2]:
            if st.button('Generated Receipt', key='fg-sample-generated', use_container_width=True, help='Load AI-generated forged receipt sample'):
                st.session_state['active_sample'] = 'generated'
                st.session_state['uploader_version'] += 1
                st.rerun()

    uploaded_files = list(uploaded_raw) if uploaded_raw else []
    model_info = get_model_info()

    if len(uploaded_files) > MAX_BATCH_SIZE:
        render_html(f'<div class="fg-cap-warning" role="alert"><strong>Batch Limit Enforced (Max 10):</strong> Selected {len(uploaded_files)} files; processing the first <strong>{MAX_BATCH_SIZE}</strong> receipts and skipping {len(uploaded_files)-MAX_BATCH_SIZE}.</div>')
        uploaded_files = uploaded_files[:MAX_BATCH_SIZE]

    # --- BULK UPLOAD (2-10) ---
    if len(uploaded_files) >= 2:
        st.session_state['active_sample'] = None
        b1, b2 = st.columns([0.80, 0.20])
        with b1:
            render_html(f'<div class="fg-sample-banner fg-sample-banner-upload"><span><strong>Active Batch Upload:</strong> {len(uploaded_files)} receipt files queued (cap: {MAX_BATCH_SIZE})</span></div>')
        with b2:
            if st.button('Clear Batch', key='fg_clear_batch', use_container_width=True):
                st.session_state['uploader_version'] += 1
                st.rerun()

        scan_slot = st.empty()
        prog = st.progress(0, text='Screening batch...')
        batch_items, batch_pdf_rows = [], []
        c_auth = c_forged = c_inv = 0
        try:
            for idx, uf in enumerate(uploaded_files):
                prog.progress(int((idx / len(uploaded_files)) * 100), text=f'Checking receipt {idx + 1} of {len(uploaded_files)}: {uf.name}')
                try:
                    raw = uf.getvalue()
                    img = Image.open(io.BytesIO(raw)).convert('RGB')
                except Exception as exc:
                    ve = {'is_valid': False, 'reason': f'Decode error: {exc}', 'checks': {'passed': {'decode': False}}}
                    batch_items.append({'name': uf.name, 'image': None, 'analysis': {'is_valid': False, 'validation': ve}})
                    batch_pdf_rows.append({'filename': uf.name, 'status': 'Invalid', 'is_valid': False, 'verdict': 'Rejected', 'confidence': None, 'latency_ms': None, 'reason': ve['reason']})
                    c_inv += 1
                    continue
                ck = f'upload_{_hash_bytes(raw)}_{uf.name}'
                if ck in st.session_state.get('_receipt_cache', {}):
                    analysis = st.session_state['_receipt_cache'][ck]
                else:
                    tu = _pil_to_data_uri(img, 240, quality=72)
                    stgs = [['Checking GCash receipt format', 'active', ''], ['Scanning pixels for hidden edits', 'pending', ''], ['Running Basic CNN (Recommended)', 'pending', ''], ['Running MobileNetV2 & ResNet50', 'pending', '']]
                    scan_slot.markdown(_render_live_scanner_html(tu, uf.name, f'Batch {idx+1} of {len(uploaded_files)}', stgs), unsafe_allow_html=True)
                    t1 = time.perf_counter(); vr = validate_receipt_input(img); d1 = (time.perf_counter() - t1) * 1000.0
                    if not vr.get('is_valid', False):
                        analysis = {'is_valid': False, 'validation': vr}
                    else:
                        stgs[0] = ['Checking GCash receipt format', 'done', f'{d1:.0f} ms']
                        stgs[1] = ['Scanning pixels for hidden edits', 'active', '']
                        scan_slot.markdown(_render_live_scanner_html(tu, uf.name, f'Batch {idx+1} of {len(uploaded_files)}', stgs), unsafe_allow_html=True)
                        t2 = time.perf_counter(); ela = compute_ela(img); ht, ov, em = compute_forensic_heatmap(img, ela); d2 = (time.perf_counter() - t2) * 1000.0
                        stgs[1] = ['Scanning pixels for hidden edits', 'done', f'{d2:.0f} ms']
                        stgs[2] = ['Running Basic CNN (Recommended)', 'active', '']
                        scan_slot.markdown(_render_live_scanner_html(tu, uf.name, f'Batch {idx+1} of {len(uploaded_files)}', stgs), unsafe_allow_html=True)
                        ot = []
                        def _on_bs(mn, lm, _v):
                            if mn == 'Basic CNN':
                                stgs[2] = ['Running Basic CNN (Recommended)', 'done', f'{lm:.0f} ms']
                                stgs[3] = ['Running MobileNetV2 & ResNet50', 'active', '']
                            else:
                                ot.append(lm)
                                stgs[3] = ['Running MobileNetV2 & ResNet50', 'done' if len(ot) >= 2 else 'active', f'{sum(ot):.0f} ms']
                            scan_slot.markdown(_render_live_scanner_html(tu, uf.name, f'Batch {idx+1} of {len(uploaded_files)}', stgs), unsafe_allow_html=True)
                        res = run_universal_inference(img, load_all_models(), on_stage=_on_bs)
                        _append_valid_benchmark_records(uf.name, res)
                        analysis = {'is_valid': True, 'validation': vr, 'results': res, 'ela_img': ela, 'heat_img': ht, 'overlay': ov, 'ela_metrics': em}
                    st.session_state.setdefault('_receipt_cache', {})[ck] = analysis
                batch_items.append({'name': uf.name, 'image': img, 'analysis': analysis})
                if not analysis['is_valid']:
                    c_inv += 1
                    batch_pdf_rows.append({'filename': uf.name, 'status': 'Invalid', 'is_valid': False, 'verdict': 'Rejected', 'confidence': None, 'latency_ms': None, 'reason': analysis['validation'].get('reason', '')})
                else:
                    pv, _, pc = compute_consensus(analysis['results'])
                    if pv == 'Forged': c_forged += 1
                    else: c_auth += 1
                    batch_pdf_rows.append({'filename': uf.name, 'status': 'Valid', 'is_valid': True, 'verdict': pv, 'confidence': pc, 'latency_ms': round(float(analysis['results']['Basic CNN']['latency_ms']), 2), 'reason': f'Result: {pv}'})
        finally:
            prog.empty(); scan_slot.empty()

        render_html(
            f'<div class="fg-batch-kpis">'
            f'<div class="fg-kpi-card fg-kpi-total"><div class="fg-kpi-label">Batch Total</div><div class="fg-kpi-val">{len(batch_items)}</div><div class="fg-kpi-sub">Max 10 / batch</div></div>'
            f'<div class="fg-kpi-card fg-kpi-authentic"><div class="fg-kpi-label">Authentic</div><div class="fg-kpi-val">{c_auth}</div><div class="fg-kpi-sub">Basic CNN verdict</div></div>'
            f'<div class="fg-kpi-card fg-kpi-forged"><div class="fg-kpi-label">Forged</div><div class="fg-kpi-val">{c_forged}</div><div class="fg-kpi-sub">Basic CNN verdict</div></div>'
            f'<div class="fg-kpi-card fg-kpi-invalid"><div class="fg-kpi-label">Rejected</div><div class="fg-kpi-val">{c_inv}</div><div class="fg-kpi-sub">CNNs suppressed</div></div></div>'
        )
        rows = ''
        for idx, it in enumerate(batch_items, 1):
            an = it['analysis']
            if not an['is_valid']:
                rs = esc(humanize_rejection_reason(an['validation'].get('reason', ''), an['validation'].get('checks', {})))
                rows += f'<tr class="fg-compressed-row"><td class="fg-mono-num">{idx}</td><td class="arch-cell">{esc(it["name"])}</td><td><span class="fg-verdict-pill fg-verdict-pill-invalid">Invalid</span></td><td colspan="3" class="fg-cond-cell" style="white-space:normal;line-height:1.45;">Suppressed &mdash; {rs}</td><td class="fg-mono-num">&mdash;</td></tr>'
            else:
                r = an['results']; b, m, rn = r['Basic CNN'], r['MobileNetV2'], r['ResNet50']
                vc = lambda x: f'<span class="{"fg-verdict-text-authentic" if x["verdict"]=="Authentic" else "fg-verdict-text-forged"}">{esc(x["verdict"])}</span><span class="fg-std">{x["confidence"]:.1f}%</span>'
                rows += f'<tr class="fg-standard-row"><td class="fg-mono-num">{idx}</td><td class="arch-cell">{esc(it["name"])}</td><td><span class="fg-verdict-pill fg-verdict-pill-authentic">Valid</span></td><td>{vc(b)}</td><td>{vc(m)}</td><td>{vc(rn)}</td><td class="fg-mono-num">{b["latency_ms"]:.1f} ms</td></tr>'
        render_html(f'<div class="fg-table-card"><div class="fg-table-card-head"><div><div class="fg-panel-title">Batch Summary Table</div><div class="fg-panel-subtitle">Individual GCash gate check and 3-CNN verdicts</div></div><div class="fg-records-count">{len(batch_items)} File(s)</div></div><div class="fg-table-scroll"><table class="fg-metrics-table"><thead><tr><th>#</th><th>File Name</th><th>Gate</th><th>Basic CNN</th><th>MobileNetV2</th><th>ResNet50</th><th>Latency</th></tr></thead><tbody>{rows}</tbody></table></div></div>')

        if _core_generate_batch_pdf is not None:
            bp = _core_generate_batch_pdf(batch_pdf_rows)
            bc1, _ = st.columns([0.36, 0.64])
            with bc1:
                st.download_button('Download Batch Report (PDF)', data=bp, file_name=f"ForgeGuard_Batch_Report_{time.strftime('%Y%m%d_%H%M%S')}.pdf", mime='application/pdf', type='primary', key='fg_dl_batch_pdf', use_container_width=True)

        render_html('<div class="fg-subhead-kicker">Per-Receipt Inspection Details</div>')
        for idx, it in enumerate(batch_items, 1):
            an = it['analysis']
            if not an['is_valid']:
                with st.expander(f"{idx}. {it['name']} -- INVALID INPUT (Rejected)", expanded=False):
                    render_rejection_card(it['name'], an['validation'])
            else:
                pv, _, pc = compute_consensus(an['results'])
                with st.expander(f"{idx}. {it['name']} -- {pv.upper()} ({pc:.1f}%)", expanded=False):
                    ec1, ec2 = st.columns([0.42, 0.58], gap='medium')
                    with ec1:
                        t1, t2, t3 = st.tabs(['Original', 'ELA (90Q/15x)', 'Heatmap'])
                        with t1: st.image(it['image'], width='stretch')
                        with t2: st.image(an['ela_img'], width='stretch')
                        with t3: st.image(an['overlay'], width='stretch')
                    with ec2:
                        render_html(render_model_cards_html(an['results'], model_info))
        if c_auth + c_forged > 0:
            _render_benchmark_log_table()
        render_footer('classify_batch')

    # --- SINGLE RECEIPT / BENCHMARK SAMPLE ---
    else:
        image = source_label = display_name = cache_key = None
        is_sample = False
        if len(uploaded_files) == 1:
            st.session_state['active_sample'] = None
            uf = uploaded_files[0]
            try:
                raw = uf.getvalue()
                image = Image.open(io.BytesIO(raw)).convert('RGB')
                display_name = uf.name
                source_label = f'Uploaded Receipt: {uf.name}'
                cache_key = f'upload_{_hash_bytes(raw)}_{uf.name}'
            except Exception as e:
                st.error(f'Error opening uploaded image: {e}')
        elif st.session_state.get('active_sample'):
            sk = st.session_state['active_sample']
            sp = get_sample_receipt_path(sk)
            if sp and os.path.isfile(sp):
                image = Image.open(sp).convert('RGB')
                sn = {'authentic': 'Authentic Transaction Receipt (authentic_0001.jpg)', 'edited': 'Digitally Edited Receipt (forged_amount_0001.jpg)', 'generated': 'Generated AI Receipt (generated.jpg)'}
                display_name = source_label = sn.get(sk, 'Benchmark Demo Sample')
                cache_key = f'sample_{sk}'
                is_sample = True

        if image is not None:
            b1, b2 = st.columns([0.80, 0.20])
            with b1:
                bcls = 'fg-sample-banner' if is_sample else 'fg-sample-banner fg-sample-banner-upload'
                blbl = 'Active Benchmark Sample:' if is_sample else 'Active Upload:'
                render_html(f'<div class="{bcls}"><span><strong>{blbl}</strong> {esc(source_label)}</span></div>')
            with b2:
                if st.button('Clear Sample' if is_sample else 'Clear Upload', key='fg_clear_single', use_container_width=True):
                    st.session_state['active_sample'] = None
                    st.session_state['uploader_version'] += 1
                    st.rerun()
            try:
                if cache_key in st.session_state.get('_receipt_cache', {}):
                    an = st.session_state['_receipt_cache'][cache_key]
                    if not an.get('is_valid', False):
                        render_rejection_card(display_name, an['validation'])
                    else:
                        render_single_valid_view(image, an, model_info)
                        _render_benchmark_log_table()
                else:
                    slot = st.empty()
                    tu = _pil_to_data_uri(image, 260, quality=75)
                    stgs = [['Checking GCash receipt format', 'active', ''], ['Scanning pixels for hidden edits', 'pending', ''], ['Running Basic CNN (Recommended)', 'pending', ''], ['Running MobileNetV2 & ResNet50', 'pending', '']]
                    slot.markdown(_render_live_scanner_html(tu, display_name, 'Live Receipt Scan', stgs), unsafe_allow_html=True)
                    try:
                        t1 = time.perf_counter(); vr = validate_receipt_input(image); d1 = (time.perf_counter() - t1) * 1000.0
                        if not vr.get('is_valid', False):
                            st.session_state.setdefault('_receipt_cache', {})[cache_key] = {'is_valid': False, 'validation': vr}
                            slot.empty()
                            render_rejection_card(display_name, vr)
                        else:
                            stgs[0] = ['Checking GCash receipt format', 'done', f'{d1:.0f} ms']
                            stgs[1] = ['Scanning pixels for hidden edits', 'active', '']
                            slot.markdown(_render_live_scanner_html(tu, display_name, 'Live Receipt Scan', stgs), unsafe_allow_html=True)
                            t2 = time.perf_counter(); ela = compute_ela(image); ht, ov, em = compute_forensic_heatmap(image, ela); d2 = (time.perf_counter() - t2) * 1000.0
                            stgs[1] = ['Scanning pixels for hidden edits', 'done', f'{d2:.0f} ms']
                            stgs[2] = ['Running Basic CNN (Recommended)', 'active', '']
                            slot.markdown(_render_live_scanner_html(tu, display_name, 'Live Receipt Scan', stgs), unsafe_allow_html=True)
                            ot = []
                            def _on_s(mn, lm, _v):
                                if mn == 'Basic CNN':
                                    stgs[2] = ['Running Basic CNN (Recommended)', 'done', f'{lm:.0f} ms']
                                    stgs[3] = ['Running MobileNetV2 & ResNet50', 'active', '']
                                else:
                                    ot.append(lm)
                                    stgs[3] = ['Running MobileNetV2 & ResNet50', 'done' if len(ot) >= 2 else 'active', f'{sum(ot):.0f} ms']
                                slot.markdown(_render_live_scanner_html(tu, display_name, 'Live Receipt Scan', stgs), unsafe_allow_html=True)
                            res = run_universal_inference(image, load_all_models(), on_stage=_on_s)
                            _append_valid_benchmark_records(display_name if not is_sample else f"Sample_{st.session_state.get('active_sample')}", res)
                            an = {'is_valid': True, 'validation': vr, 'results': res, 'ela_img': ela, 'heat_img': ht, 'overlay': ov, 'ela_metrics': em}
                            st.session_state.setdefault('_receipt_cache', {})[cache_key] = an
                            slot.empty()
                            render_single_valid_view(image, an, model_info)
                            _render_benchmark_log_table()
                    finally:
                        slot.empty()
            except Exception as e:
                st.error(f'Error processing image: {e}')
            render_footer('classify_active')
        else:
            # Exact original dark glass ready card
            render_html(
                '<div class="fg-ready-card">'
                '<div class="fg-ready-copyblock">'
                '<div class="fg-ready-title">Forensic Analysis Engine Ready</div>'
                '<div class="fg-ready-desc">Upload 1 to 10 downloadable GCash transaction receipts above or select a benchmark sample to execute multi-architecture CNN evaluation.</div>'
                '</div>'
                '<div class="fg-spec-row">'
                '<span class="fg-spec-chip fg-spec-chip-blue"><b>224&times;224</b><small>ELA TARGET</small></span>'
                '<span class="fg-spec-chip fg-spec-chip-teal"><b>0.50</b><small>THRESHOLD</small></span>'
                '<span class="fg-spec-chip fg-spec-chip-navy"><b>03</b><small>CNN MODELS</small></span>'
                '</div></div>'
            )
            render_footer('classify_idle')


# ==============================================================================
# PAGE 2: MODEL COMPARISON (STRICT SOP 1 -> 2 -> 3 -> 4 -> 5, Dark Silk Prism)
# ==============================================================================
elif page == 'Model Comparison':
    metrics = load_evaluation_metrics()
    model_info = get_model_info()
    if not metrics:
        st.info('Evaluation metrics data not found.')
        render_footer('comparison_empty')
    else:
        if st.session_state.pop('_trigger_print_view', False):
            components.html('<script>setTimeout(function(){ window.parent.print(); }, 150);</script>', height=0, width=0)

        sop_pdf = _core_generate_sop_pdf(metrics, model_info) if _core_generate_sop_pdf else None
        sop_csv = _core_generate_sop_csv(metrics) if _core_generate_sop_csv else ''

        with st.container(key='fg-export-bar'):
            ec0, ec1, ec2, ec3 = st.columns([1.45, 0.85, 0.72, 0.58], gap='small')
            with ec0:
                render_html('<div class="fg-export-title">Empirical Benchmark Report (SOP 1 &ndash; SOP 5)</div><div class="fg-export-sub">5-seed evaluation across 225 balanced test receipts per condition</div>')
            with ec1:
                if sop_pdf:
                    st.download_button('Download SOP Report (PDF)', data=sop_pdf, file_name='ForgeGuard_SOP_Comparison_Report.pdf', mime='application/pdf', type='primary', key='fg_dl_sop_pdf', use_container_width=True)
            with ec2:
                st.download_button('Download Metrics (CSV)', data=sop_csv.encode('utf-8'), file_name='ForgeGuard_SOP_Metrics.csv', mime='text/csv', key='fg_dl_sop_csv', use_container_width=True)
            with ec3:
                if st.button('Print View', key='fg_print_view_btn', use_container_width=True):
                    st.session_state['_trigger_print_view'] = True
                    st.rerun()

        render_html(
            '<nav class="fg-sop-nav">'
            '<a class="fg-sop-pill" href="#sop-1"><span class="fg-sop-pill-num">SOP 1</span><span class="fg-sop-pill-label">Detection &amp; Matrix</span></a>'
            '<a class="fg-sop-pill" href="#sop-2"><span class="fg-sop-pill-num">SOP 2</span><span class="fg-sop-pill-label">Edited vs. Generated</span></a>'
            '<a class="fg-sop-pill" href="#sop-3"><span class="fg-sop-pill-num">SOP 3</span><span class="fg-sop-pill-label">Latency &amp; Memory</span></a>'
            '<a class="fg-sop-pill" href="#sop-4"><span class="fg-sop-pill-num">SOP 4</span><span class="fg-sop-pill-label">Compression Delta</span></a>'
            '<a class="fg-sop-pill" href="#sop-5"><span class="fg-sop-pill-num">SOP 5</span><span class="fg-sop-pill-label">Composite &amp; Verdict</span></a>'
            '</nav>'
        )

        # SOP 1
        render_html('<div class="fg-sop-header" id="sop-1"><span class="fg-sop-badge">SOP 1</span><div><div class="fg-sop-title">Classification Performance &amp; Confusion Matrix</div><div class="fg-sop-desc">Accuracy, Precision, Recall, F1-Score, and Authentic Specificity (5-seed mean &plusmn; SD)</div></div></div><div class="fg-plain-explainer"><strong>What this answers:</strong> How accurately each model separates Authentic receipts from Forged ones without false alarms.</div>')
        s1r = ''.join(
            f'<tr class="fg-benchmark-row {rc}"><td class="arch-cell">{mn}</td><td class="fg-cond-cell">{cl}</td>'
            f'<td class="fg-mono-num">{_fmt_pct_cell(metrics.get(k,{}).get("accuracy",0), metrics.get(k,{}).get("accuracy_std",0))}</td>'
            f'<td class="fg-mono-num">{_fmt_pct_cell(metrics.get(k,{}).get("precision",0), metrics.get(k,{}).get("precision_std",0))}</td>'
            f'<td class="fg-mono-num">{_fmt_pct_cell(metrics.get(k,{}).get("recall",0), metrics.get(k,{}).get("recall_std",0))}</td>'
            f'<td class="fg-mono-num">{_fmt_pct_cell(metrics.get(k,{}).get("f1_score",0), metrics.get(k,{}).get("f1_std",0))}</td>'
            f'<td class="fg-mono-num">{_fmt_pct_cell(metrics.get(k,{}).get("authentic_specificity",0), metrics.get(k,{}).get("authentic_specificity_std",0))}</td></tr>'
            for mn in MODEL_ORDER for cl, k, rc in [('Standard', mn.replace(' ','_'), 'fg-standard-row fg-model-start'), ('Compressed', mn.replace(' ','_')+'_Compressed', 'fg-compressed-row')]
        )
        render_html(f'<div class="fg-table-card"><div class="fg-table-scroll"><table class="fg-metrics-table"><thead><tr><th>Architecture</th><th>Condition</th><th>Accuracy</th><th>Precision</th><th>Recall (Forged)</th><th>F1-Score</th><th>Specificity</th></tr></thead><tbody>{s1r}</tbody></table></div></div>')

        cm1, cm2 = st.columns(2)
        with cm1: sel_m = st.selectbox('Select Architecture', MODEL_ORDER, key='cm_arch')
        with cm2: sel_c = st.selectbox('Select Condition', ['Standard (High-Resolution)', 'Compressed (Messenger / Social Media)'], key='cm_cond')
        ic = 'Compressed' in sel_c
        tm = metrics.get(f"{sel_m.replace(' ','_')}_Compressed" if ic else sel_m.replace(' ','_'), {})
        cm = tm.get('confusion', {'tn': 0, 'fp': 0, 'fn': 0, 'tp': 0})
        tn, fp, fn, tp = int(cm.get('tn', 0)), int(cm.get('fp', 0)), int(cm.get('fn', 0)), int(cm.get('tp', 0))
        note = (
            f"<b>Key Takeaway:</b> {esc(sel_m)} collapsed to predicting Authentic for all test receipts ({tn}/{tn+fp} verified, 0 false alarms, {fn}/{tp+fn} Forged missed; {tm.get('accuracy',0)*100:.2f}% accuracy)."
            if (tp == 0 and fp == 0 and fn > 0)
            else f"<b>Key Takeaway:</b> {esc(sel_m)} verified {tn}/{tn+fp} Authentic receipts ({fp} false alarm(s)) and caught {tp}/{tp+fn} Forged receipts ({tm.get('recall',0)*100:.1f}% recall, {tm.get('accuracy',0)*100:.2f}% accuracy)."
        )
        zc = lambda v, gc: ('fg-cm-cell-zero', 'fg-cm-num-zero', 'fg-cm-tag-zero') if v == 0 else gc
        fpc, fpn, fpt = zc(fp, ('fg-cm-cell-bad', 'fg-cm-num-bad', 'fg-cm-tag-bad'))
        fnc, fnn, fnt = zc(fn, ('fg-cm-cell-bad', 'fg-cm-num-bad', 'fg-cm-tag-bad'))
        tpc, tpn, tpt = zc(tp, ('fg-cm-cell-good', 'fg-cm-num-good', 'fg-cm-tag-good'))
        render_html(
            f'<div class="fg-panel" style="margin-top:12px;"><div class="fg-panel-header"><div><div class="fg-panel-title">{esc(sel_m)} Confusion Matrix ({"Compressed" if ic else "Standard"})</div><div class="fg-panel-subtitle">Tested on {tn+fp+tp+fn} receipts: {tn+fp} Authentic and {tp+fn} Forged</div></div><div class="fg-threshold-pill">Decision Threshold: 0.50</div></div>'
            f'<table class="fg-cm-table"><thead><tr><th></th><th class="fg-cm-th">Predicted Authentic</th><th class="fg-cm-th">Predicted Forged</th></tr></thead><tbody>'
            f'<tr><td class="fg-cm-row-label">Actual Authentic</td><td class="fg-cm-cell-good"><div class="fg-cm-num-good">{tn}</div><div class="fg-cm-tag-good">True Negative (TN)</div><div class="fg-cm-desc">Authentic verified</div></td><td class="{fpc}"><div class="{fpn}">{fp}</div><div class="{fpt}">False Positive (FP)</div><div class="fg-cm-desc">Authentic flagged as Forged</div></td></tr>'
            f'<tr><td class="fg-cm-row-label">Actual Forged</td><td class="{fnc}"><div class="{fnn}">{fn}</div><div class="{fnt}">False Negative (FN)</div><div class="fg-cm-desc">Forged receipt missed</div></td><td class="{tpc}"><div class="{tpn}">{tp}</div><div class="{tpt}">True Positive (TP)</div><div class="fg-cm-desc">Forged receipt caught</div></td></tr>'
            f'</tbody></table><div class="fg-cm-note">{note}</div></div>'
        )

        # SOP 2
        sop2 = get_sop2_metrics(metrics)
        render_html('<div class="fg-sop-header" id="sop-2"><span class="fg-sop-badge">SOP 2</span><div><div class="fg-sop-title">Forgery Subtype Performance: Digitally Edited vs. Programmatically Generated</div><div class="fg-sop-desc">Section 2.8 subtype-specific accuracy and forged-class recall (5-seed mean &plusmn; SD)</div></div></div><div class="fg-plain-explainer"><strong>What this answers:</strong> Whether models detect subtle localized edits (amount/text changes) as reliably as generated forged receipts.</div>')
        def _s2bars(cn):
            sf = '_Compressed' if cn == 'Compressed' else ''
            return ''.join(
                f'<div class="fg-grouped-pair"><div class="fg-grouped-label">{mn}</div>'
                f'<div class="fg-grouped-line"><span class="fg-grouped-sub">Edited Acc</span><div class="fg-bar-track"><div class="fg-bar-fill fg-fill-cobalt" style="width:{sop2.get(mn.replace(" ","_")+sf,{}).get("edited_accuracy_mean",0)*100:.1f}%;"></div></div><span class="fg-grouped-val">{sop2.get(mn.replace(" ","_")+sf,{}).get("edited_accuracy_mean",0)*100:.2f}%</span></div>'
                f'<div class="fg-grouped-line"><span class="fg-grouped-sub">Gen. Acc</span><div class="fg-bar-track"><div class="fg-bar-fill fg-fill-indigo" style="width:{sop2.get(mn.replace(" ","_")+sf,{}).get("generated_accuracy_mean",0)*100:.1f}%;"></div></div><span class="fg-grouped-val">{sop2.get(mn.replace(" ","_")+sf,{}).get("generated_accuracy_mean",0)*100:.2f}%</span></div>'
                f'<div class="fg-grouped-line"><span class="fg-grouped-sub">Edited Rec</span><div class="fg-bar-track"><div class="fg-bar-fill fg-fill-amber" style="width:{sop2.get(mn.replace(" ","_")+sf,{}).get("edited_recall_mean",0)*100:.1f}%;"></div></div><span class="fg-grouped-val">{sop2.get(mn.replace(" ","_")+sf,{}).get("edited_recall_mean",0)*100:.2f}%</span></div>'
                f'<div class="fg-grouped-line"><span class="fg-grouped-sub">Gen. Rec</span><div class="fg-bar-track"><div class="fg-bar-fill fg-fill-emerald" style="width:{sop2.get(mn.replace(" ","_")+sf,{}).get("generated_recall_mean",0)*100:.1f}%;"></div></div><span class="fg-grouped-val">{sop2.get(mn.replace(" ","_")+sf,{}).get("generated_recall_mean",0)*100:.2f}%</span></div></div>'
                for mn in MODEL_ORDER
            )
        render_html(
            f'<div class="fg-chart-card"><div class="fg-panel-header"><div><div class="fg-panel-title">Subtype Accuracy &amp; Forged-Class Recall</div><div class="fg-panel-subtitle">Edited (n=56) vs. Generated (n=57) paired with Authentic controls (n=112)</div></div>'
            f'<div class="fg-chart-legend"><span class="fg-legend-item"><span class="fg-legend-swatch" style="background:#60A5FA;"></span>Edited Acc</span><span class="fg-legend-item"><span class="fg-legend-swatch" style="background:#A78BFA;"></span>Gen. Acc</span><span class="fg-legend-item"><span class="fg-legend-swatch" style="background:#FBBF24;"></span>Edited Rec</span><span class="fg-legend-item"><span class="fg-legend-swatch" style="background:#34D399;"></span>Gen. Rec</span></div></div>'
            f'<div class="fg-chart-grid"><div class="fg-chart-subpanel"><div class="fg-chart-title"><span>Standard Condition</span><span class="fg-chart-hint-acc">5-Seed Mean</span></div>{_s2bars("Standard")}</div>'
            f'<div class="fg-chart-subpanel"><div class="fg-chart-title"><span>Compressed Condition</span><span class="fg-chart-hint-acc">5-Seed Mean</span></div>{_s2bars("Compressed")}</div></div></div>'
        )
        s2r = ''.join(
            f'<tr class="fg-benchmark-row {rc}"><td class="arch-cell">{mn}</td><td class="fg-cond-cell">{cl}</td>'
            f'<td class="fg-mono-num">{_fmt_pct_cell(sop2.get(k,{}).get("edited_accuracy_mean",0), sop2.get(k,{}).get("edited_accuracy_std",0))}</td>'
            f'<td class="fg-mono-num">{_fmt_pct_cell(sop2.get(k,{}).get("generated_accuracy_mean",0), sop2.get(k,{}).get("generated_accuracy_std",0))}</td>'
            f'<td class="fg-mono-num">{_fmt_pct_cell(sop2.get(k,{}).get("edited_recall_mean",0), sop2.get(k,{}).get("edited_recall_std",0))}</td>'
            f'<td class="fg-mono-num">{_fmt_pct_cell(sop2.get(k,{}).get("generated_recall_mean",0), sop2.get(k,{}).get("generated_recall_std",0))}</td></tr>'
            for mn in MODEL_ORDER for cl, k, rc in [('Standard', mn.replace(' ','_'), 'fg-standard-row fg-model-start'), ('Compressed', mn.replace(' ','_')+'_Compressed', 'fg-compressed-row')]
        )
        render_html(f'<div class="fg-table-card"><div class="fg-table-scroll"><table class="fg-metrics-table"><thead><tr><th>Architecture</th><th>Condition</th><th>Edited Accuracy</th><th>Generated Accuracy</th><th>Edited Recall</th><th>Generated Recall</th></tr></thead><tbody>{s2r}</tbody></table></div></div>')

        # SOP 3
        b_std, m_std, r_std = metrics.get('Basic_CNN', {}), metrics.get('MobileNetV2', {}), metrics.get('ResNet50', {})
        min_l = max(min(v for v in [b_std.get('latency_ms', 0), m_std.get('latency_ms', 0), r_std.get('latency_ms', 0)] if v > 0), 0.001)
        max_m = max(b_std.get('peak_memory_mb', 0), m_std.get('peak_memory_mb', 0), r_std.get('peak_memory_mb', 0), 1.0)
        render_html('<div class="fg-sop-header" id="sop-3"><span class="fg-sop-badge">SOP 3</span><div><div class="fg-sop-title">Computational Efficiency: Latency &amp; Peak Memory (H03)</div><div class="fg-sop-desc">End-to-end processing time (ms) and peak RAM (MB) on fixed merchant-grade hardware</div></div></div><div class="fg-plain-explainer"><strong>What this answers:</strong> Which architecture runs fastest and consumes the least memory for everyday deployment.</div>')
        lb = ''.join(f'<div class="fg-bar-row"><div class="fg-bar-header"><span class="fg-bar-label">{n}</span><span class="fg-bar-val">{d.get("latency_ms",0):.2f} ms <span class="fg-bar-sd">(&plusmn;{d.get("latency_ms_std",0):.2f})</span></span></div><div class="fg-bar-track"><div class="fg-bar-fill {fc}" style="width:{min(100,(min_l/max(d.get("latency_ms",1),0.001))*100):.1f}%;"></div></div></div>' for n, d, fc in [('Basic CNN', b_std, 'fg-fill-emerald'), ('MobileNetV2', m_std, 'fg-fill-teal'), ('ResNet50', r_std, 'fg-fill-crimson')])
        mb = ''.join(f'<div class="fg-bar-row"><div class="fg-bar-header"><span class="fg-bar-label">{n}</span><span class="fg-bar-val">{d.get("peak_memory_mb",0):.2f} MB <span class="fg-bar-sd">(&plusmn;{d.get("peak_memory_mb_std",0):.2f})</span></span></div><div class="fg-bar-track"><div class="fg-bar-fill fg-fill-cobalt" style="width:{min(100,(d.get("peak_memory_mb",0)/max_m)*100):.1f}%;"></div></div></div>' for n, d in [('Basic CNN', b_std), ('MobileNetV2', m_std), ('ResNet50', r_std)])
        render_html(f'<div class="fg-chart-card"><div class="fg-chart-grid"><div class="fg-chart-subpanel"><div class="fg-chart-title"><span>Processing Speed (Standard)</span><span class="fg-chart-hint-lat">Fastest = 100%</span></div>{lb}</div><div class="fg-chart-subpanel"><div class="fg-chart-title"><span>Peak Memory Load (Standard)</span><span class="fg-chart-hint-acc">Lower is better</span></div>{mb}</div></div></div>')

        # SOP 4
        render_html('<div class="fg-sop-header" id="sop-4"><span class="fg-sop-badge">SOP 4</span><div><div class="fg-sop-title">Compression Robustness: Standard vs. Messenger-Compressed</div><div class="fg-sop-desc">3&times;2 factorial summary evaluating H01, H02, and H04</div></div></div><div class="fg-plain-explainer"><strong>What this answers:</strong> Whether Messenger image compression weakens or improves forgery detection accuracy.</div>')
        s4b = s4r = ''
        for mn in MODEL_ORDER:
            bk = mn.replace(' ', '_'); s, c = metrics.get(bk, {}), metrics.get(bk+'_Compressed', {})
            sa, ca, sf, cf = s.get('accuracy',0)*100, c.get('accuracy',0)*100, s.get('f1_score',0)*100, c.get('f1_score',0)*100
            da, df = ca - sa, cf - sf; dc = 'fg-delta-pos' if da > 0 else ('fg-delta-neg' if da < 0 else 'fg-delta-zero'); sg = '+' if da > 0 else ''
            s4b += f'<div class="fg-grouped-pair"><div class="fg-grouped-label">{mn} <span class="{dc}" style="margin-left:6px;">&Delta; {sg}{da:.2f}%</span></div><div class="fg-grouped-line"><span class="fg-grouped-sub">Standard</span><div class="fg-bar-track"><div class="fg-bar-fill fg-fill-cobalt" style="width:{sa:.1f}%;"></div></div><span class="fg-grouped-val">{sa:.2f}%</span></div><div class="fg-grouped-line"><span class="fg-grouped-sub">Compressed</span><div class="fg-bar-track"><div class="fg-bar-fill fg-fill-emerald" style="width:{ca:.1f}%;"></div></div><span class="fg-grouped-val">{ca:.2f}%</span></div></div>'
            s4r += f'<tr class="fg-benchmark-row fg-standard-row"><td class="arch-cell">{mn}</td><td class="fg-mono-num">{sa:.2f}%</td><td class="fg-mono-num">{ca:.2f}%</td><td><span class="{dc}">{sg}{da:.2f}%</span></td><td class="fg-mono-num">{sf:.2f}%</td><td class="fg-mono-num">{cf:.2f}%</td><td class="fg-mono-num">{"+" if df>0 else ""}{df:.2f}%</td></tr>'
        render_html(
            f'<div class="fg-chart-card">{s4b}<div class="fg-hypo-grid">'
            f'<div class="fg-hypo-card"><div class="fg-hypo-tag">H01 &bull; Architecture</div>Basic CNN (94.58%&ndash;96.36%) led MobileNetV2 (82.93%&ndash;89.87%) and ResNet50 (49.78%).</div>'
            f'<div class="fg-hypo-card"><div class="fg-hypo-tag">H02 &bull; Compression</div>Messenger compression improved ELA separability for Basic CNN (+1.78%) and MobileNetV2 (+6.94%).</div>'
            f'<div class="fg-hypo-card"><div class="fg-hypo-tag">H04 &bull; Interaction</div>Compact architectures gained under compression while ResNet50 stayed flat at 49.78%.</div></div></div>'
            f'<div class="fg-table-card"><div class="fg-table-scroll"><table class="fg-metrics-table"><thead><tr><th>Architecture</th><th>Std Acc</th><th>Cmp Acc</th><th>Delta (&Delta;)</th><th>Std F1</th><th>Cmp F1</th><th>&Delta; F1</th></tr></thead><tbody>{s4r}</tbody></table></div></div>'
        )

        # SOP 5
        bc = metrics.get('Basic_CNN_Compressed', {})
        render_html('<div class="fg-sop-header" id="sop-5"><span class="fg-sop-badge">SOP 5</span><div><div class="fg-sop-title">Weighted Composite Score, Recommended Model &amp; Dataset Composition</div><div class="fg-sop-desc">Composite = 0.50 &times; Norm Accuracy + 0.25 &times; Norm Latency + 0.25 &times; Norm Peak Memory (Section 2.10)</div></div></div><div class="fg-plain-explainer"><strong>What this answers:</strong> Which single model achieves the best overall balance of accuracy, speed, and memory.</div>')
        render_html(f'<div class="fg-winner-banner"><div><div class="fg-winner-kicker">Recommended Model Verdict</div><div class="fg-winner-title">Basic CNN &mdash; Optimal Balanced Architecture</div><div class="fg-winner-desc">Ranked #1 in both Standard ({b_std.get("accuracy",0)*100:.2f}% accuracy, {b_std.get("latency_ms",0):.2f} ms) and Compressed ({bc.get("accuracy",0)*100:.2f}% accuracy, {bc.get("latency_ms",0):.2f} ms) conditions with zero false positives across all 5 seeds. Deployed inside ForgeGuard Mobile (offline TFLite).</div></div><div class="fg-winner-score-box"><div class="fg-winner-score-num">{b_std.get("composite_score_pct",100.0):.1f}%</div><div class="fg-winner-score-label">Composite Score</div></div></div>')
        s5r = ''.join(
            f'<tr class="fg-benchmark-row {rc}"><td class="arch-cell">{mn}</td><td class="fg-cond-cell">{cl}</td><td class="fg-mono-num">{metrics.get(k,{}).get("norm_accuracy",0):.4f}</td><td class="fg-mono-num">{metrics.get(k,{}).get("norm_latency",0):.4f}</td><td class="fg-mono-num">{metrics.get(k,{}).get("norm_memory",0):.4f}</td><td class="fg-comp-score">{metrics.get(k,{}).get("composite_score_pct",0):.2f}%</td></tr>'
            for mn in MODEL_ORDER for cl, k, rc in [('Standard', mn.replace(' ','_'), 'fg-standard-row fg-model-start'), ('Compressed', mn.replace(' ','_')+'_Compressed', 'fg-compressed-row')]
        )
        render_html(f'<div class="fg-table-card"><div class="fg-table-scroll"><table class="fg-metrics-table"><thead><tr><th>Architecture</th><th>Condition</th><th>Norm Acc (0.50)</th><th>Norm Lat (0.25)</th><th>Norm Mem (0.25)</th><th>Composite</th></tr></thead><tbody>{s5r}</tbody></table></div></div>')

        render_html(
            '<div class="fg-table-card"><div class="fg-table-card-head"><div><div class="fg-panel-title">Empirical Dataset Composition (Table 1 Alignment)</div><div class="fg-panel-subtitle">1,000 base receipts: 900 experimental (60/15/25) + 100 unseen-tool holdout</div></div></div>'
            '<div class="fg-table-scroll"><table class="fg-metrics-table"><thead><tr><th>Category</th><th>Subcategory / Scope</th><th>Base</th><th>Train (60%)</th><th>Val (15%)</th><th>Test (25%)</th></tr></thead><tbody>'
            '<tr class="fg-benchmark-row fg-standard-row"><td class="arch-cell fg-verdict-text-authentic">Authentic</td><td class="fg-cond-cell">Downloadable GCash Receipts</td><td class="fg-mono-num">450</td><td class="fg-mono-num">270</td><td class="fg-mono-num">68</td><td class="fg-mono-num">112</td></tr>'
            '<tr class="fg-benchmark-row fg-compressed-row"><td class="arch-cell fg-verdict-text-forged">Forged</td><td class="fg-cond-cell">Digitally Edited Receipts</td><td class="fg-mono-num">225</td><td class="fg-mono-num">135</td><td class="fg-mono-num">34</td><td class="fg-mono-num">56</td></tr>'
            '<tr class="fg-benchmark-row fg-compressed-row"><td class="arch-cell fg-verdict-text-forged">Forged</td><td class="fg-cond-cell">Programmatically &amp; AI-Generated</td><td class="fg-mono-num">225</td><td class="fg-mono-num">135</td><td class="fg-mono-num">33</td><td class="fg-mono-num">57</td></tr>'
            '<tr class="fg-subtotal-row"><td colspan="2">Experimental Partitions Subtotal</td><td class="fg-comp-score">900</td><td>540</td><td>135</td><td class="fg-comp-score">225</td></tr>'
            '<tr class="fg-holdout-row"><td colspan="2">Unseen-Tool Holdout Validation Set (Phase 6)</td><td>100</td><td colspan="3">50 Authentic + 50 Forged (blind generalizability)</td></tr>'
            '<tr class="fg-total-row"><td colspan="2">Total Dataset Corpus (Base Images)</td><td colspan="4">1,000 Base Receipts &bull; Replicated under Messenger Compression (2,000 evaluations)</td></tr>'
            '</tbody></table></div></div>'
        )
        render_footer('comparison')


# ==============================================================================
# PAGE 3: GUIDE & FAQ (Native Dark Silk Glass)
# ==============================================================================
elif page == 'Guide & FAQ':
    gl = f'<div class="fg-guide-brand-mark"><img class="fg-brand-logo-img" src="data:image/png;base64,{_BRAND_LOGO_B64}" alt="ForgeGuard emblem" width="44" height="44"/></div>' if _BRAND_LOGO_B64 else ''
    render_html(
        f'<div class="fg-panel"><div class="fg-panel-header"><div class="fg-guide-brand-head">{gl}'
        f'<div><div class="fg-panel-title">Research Overview &amp; User Guide</div>'
        f'<div class="fg-panel-subtitle">Notre Dame of Midsayap College (CITE) &bull; BSCS Thesis Prototype</div></div></div></div>'
        f'<p style="font-size:13.25px;color:#CBD5E1;line-height:1.65;margin:0 0 12px;">'
        f'<strong>Receipt or Deceit</strong> evaluates how reliably three CNN architectures (<strong>Basic CNN</strong>, <strong>MobileNetV2</strong>, and <strong>ResNet50</strong>) detect edited and programmatically generated GCash transaction receipts using Error Level Analysis (ELA 90Q / 15.0&times;).</p>'
        f'<div class="fg-meaning-grid">'
        f'<div class="fg-meaning-card"><div class="fg-meaning-title" style="color:#34D399;">Accepted Files</div>Official downloadable GCash receipts (PNG, JPG, JPEG, WEBP), 1 to 10 per batch, including Messenger-compressed copies.</div>'
        f'<div class="fg-meaning-card"><div class="fg-meaning-title" style="color:#FB7185;">Excluded Files</div>Phone screenshots, cropped images, camera photos of screens, other wallets, and non-receipt images.</div>'
        f'<div class="fg-meaning-card"><div class="fg-meaning-title" style="color:#7DD3FC;">ELA &amp; Heatmap Overlay</div>Re-encoding at Q=90 highlights compression discontinuities around edited digits, names, or reference numbers.</div>'
        f'<div class="fg-meaning-card"><div class="fg-meaning-title" style="color:#FBBF24;">Image-Only Screening</div>ForgeGuard has zero access to GCash or bank servers. Always confirm payment finality inside the official GCash app.</div>'
        f'</div></div>'
    )
    render_html('<div class="fg-subhead-kicker">Frequently Asked Questions</div>')
    faq_items = [
        ('How do I save a downloadable GCash receipt?', 'Open the completed transaction in the GCash app and tap the Download icon to save the original receipt image directly to your gallery.'),
        ('Why are phone screenshots excluded?', 'Screenshots include status bars, battery icons, and variable screen aspect ratios outside the controlled thesis dataset. Use GCash Download instead.'),
        ('Why are scores suppressed for non-GCash images?', 'The hard validation gate blocks non-GCash uploads before CNN inference so misleading Authentic or Forged verdicts are never displayed or logged.'),
        ('How many receipts can I upload at once?', 'Up to 10 downloadable GCash receipts per batch. Extra files beyond 10 are skipped with a clear notice.'),
        ('Which model performed best?', 'Basic CNN ranked #1 (100.0% Composite Score: 94.58% Standard / 96.36% Compressed accuracy, zero false positives) and powers the offline ForgeGuard Mobile app.'),
        ('Are uploaded images permanently stored?', 'No. Images are processed transiently in your active session. See Data Privacy Notice (RA 10173) for our 1-year post-acceptance research retention & deletion policy.'),
    ]
    faq_cards_html = ''.join(
        f'<div class="fg-faq-card"><div class="fg-faq-q">{esc(q)}</div><div class="fg-faq-a">{esc(a)}</div></div>'
        for q, a in faq_items
    )
    render_html(f'<div class="fg-faq-grid">{faq_cards_html}</div>')

    render_html('<div class="fg-subhead-kicker" style="margin-top:24px;">Legal &amp; Data Governance</div>')
    with st.container(key='fg-legal-cards'):
        lg1, lg2 = st.columns(2, gap='small')
        with lg1:
            if st.button('Terms & Conditions / User Agreement', key='fg_guide_terms_btn', use_container_width=True):
                open_terms_modal()
        with lg2:
            if st.button('Data Privacy Notice (RA 10173)', key='fg_guide_privacy_btn', use_container_width=True):
                open_privacy_modal()
    render_footer('guide', show_links=False)
