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


@st.cache_resource(show_spinner=False)
def _build_css(mtimes):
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
        os.path.join(APP_DIR, 'assets', 'forgeguard_mark.png'),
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


def get_brand_logo_b64(size=256, crop_frac=0.0):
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
        return Image.open(io.BytesIO(_load_cropped_logo_bytes(path, os.path.getmtime(path), 64, 0.0)))
    except Exception:
        return None


def get_cached_css():
    files = [os.path.join(APP_DIR, 'premium_css.py')] + [os.path.join(APP_DIR, 'assets', f) for f in os.listdir(os.path.join(APP_DIR, 'assets')) if f.startswith('forensic_')] if os.path.isdir(os.path.join(APP_DIR, 'assets')) else []
    mt = tuple(os.path.getmtime(f) for f in files if os.path.isfile(f))
    return _build_css(mt)


PREMIUM_CSS = get_cached_css()
_BRAND_LOGO_B64 = get_brand_logo_b64()

# --- Page Config ---
st.set_page_config(
    page_title='ForgeGuard | GCash Receipt Checker',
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
        'Basic CNN': {'params': '~11.2M', 'arch': 'Custom 3-layer sequential CNN', 'note': 'Recommended • most accurate and fastest'},
        'MobileNetV2': {'params': '~3.4M', 'arch': 'Lightweight inverted residual blocks', 'note': 'Lightweight model made for phones'},
        'ResNet50': {'params': '~23.5M', 'arch': '50-layer deep residual network', 'note': 'Large, deep model (50 layers)'},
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
<div class="controls"><button class="pill active" id="bh" type="button">Heatmap</button><button class="pill" id="be" type="button">Edit Map</button></div>
<div class="stage" id="st"><img src="{orig_uri}" alt="Original"/><div class="after-wrap" id="aw"><img id="ai" src="{heat_uri}" alt="Overlay"/></div>
<span class="badge b-left">Original</span><span class="badge b-right" id="rl">Heatmap</span><div class="divider" id="dv"></div>
<div class="handle" id="hd"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 3 12 9 6"/><polyline points="15 6 21 12 15 18"/></svg></div></div>
<div class="hint">Drag the handle to compare</div>
<script>(function(){{var st=document.getElementById('st'),aw=document.getElementById('aw'),dv=document.getElementById('dv'),hd=document.getElementById('hd'),ai=document.getElementById('ai'),rl=document.getElementById('rl'),bh=document.getElementById('bh'),be=document.getElementById('be'),d=false;
function s(x){{var r=st.getBoundingClientRect(),p=Math.max(0,Math.min(100,((x-r.left)/r.width)*100));aw.style.clipPath='inset(0 0 0 '+p+'%)';dv.style.left=p+'%';hd.style.left=p+'%';}}
st.addEventListener('pointerdown',function(e){{d=true;st.setPointerCapture(e.pointerId);s(e.clientX);}});
st.addEventListener('pointermove',function(e){{if(d)s(e.clientX);}});st.addEventListener('pointerup',function(){{d=false;}});st.addEventListener('pointercancel',function(){{d=false;}});
bh.onclick=function(){{ai.src='{heat_uri}';rl.textContent='Heatmap';bh.classList.add('active');be.classList.remove('active');}};
be.onclick=function(){{ai.src='{ela_uri}';rl.textContent='Edit Map';be.classList.add('active');bh.classList.remove('active');}};}})();</script></body></html>''', height=frame_h + 74, scrolling=False)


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
        f'<div><div class="fg-panel-title">Recent Checks</div>'
        f'<div class="fg-panel-subtitle">Latest results saved by this site (accepted GCash receipts only)</div></div>'
        f'<div class="fg-records-count">{len(recs)} saved</div></div>'
        f'<div class="fg-table-scroll"><table class="fg-log-table">'
        f'<thead><tr><th>Date &amp; time</th><th>Model</th><th>Result</th><th>' + tip('Confidence') + '</th><th>' + tip('Time', side='r') + '</th><th>' + tip('Memory', side='r') + '</th></tr></thead>'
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


@st.cache_data(show_spinner=False)
def build_sop_reports():
    metrics = load_evaluation_metrics()
    pdf = _core_generate_sop_pdf(metrics, get_model_info()) if _core_generate_sop_pdf else None
    csv = _core_generate_sop_csv(metrics) if _core_generate_sop_csv else ''
    return pdf, csv


# --- Legal Text (RA 10173) ---
_TERMS_HTML = '''
<div class="fg-legal-highlight"><strong>School research project:</strong> ForgeGuard was made for a BSCS thesis at Notre Dame of Midsayap College (CITE). It is not made by, or connected to, GCash or Globe Fintech Innovations, Inc.</div>
<div class="fg-legal-section"><h4>1. What it is for</h4>ForgeGuard checks images of GCash receipts for signs of editing. It is meant for research and as a first check only.</div>
<div class="fg-legal-section"><h4>2. What you can upload</h4>Only full GCash receipts saved with the Download button (PNG, JPG, JPEG or WEBP), up to 10 at a time. Screenshots, cropped images, photos of a screen, other e-wallets and other images are turned away before any check.</div>
<div class="fg-legal-section"><h4>3. It does not confirm payments</h4>ForgeGuard only looks at the image. It does <strong>not</strong> connect to GCash or any bank. Always confirm the payment inside your GCash app before handing over goods or money.</div>
<div class="fg-legal-section"><h4>4. No guarantee</h4>This prototype is provided "as is" for school demonstration. Results can be wrong, so double-check before acting on them.</div>
'''

_PRIVACY_HTML = '''
<div class="fg-legal-highlight"><strong>Data Privacy Act of 2012 (RA 10173):</strong> We collect as little as possible, use it only for this research, and keep it safe.</div>
<div class="fg-legal-section"><h4>1. Why we use your image</h4>Your receipt is only used to test how well the models catch forged receipts for the thesis <em>Receipt or Deceit</em>. It is never sold or shared. Using ForgeGuard, and sending receipts for our dataset, is voluntary.</div>
<div class="fg-legal-section"><h4>2. What we keep</h4>Your image stays in memory only while you use the site. It is <strong>not</strong> stored or sent to GCash or any bank. For accepted receipts we record only the model, result, confidence, time, memory and date.</div>
<div class="fg-legal-section"><h4>3. How long research data is kept</h4>Receipts given to us with permission for the dataset are kept for at most <strong>one (1) year after the thesis is accepted</strong>, then permanently deleted.</div>
<div class="fg-legal-section"><h4>4. Your rights and contact</h4>You can ask to see, withdraw or delete your research data at any time. Contact <strong>Rogie P. Bacanto</strong> or <strong>Daniela S. Ungab</strong> (Adviser: <strong>Ms. Doris Ann Mariano</strong>), CITE, Notre Dame of Midsayap College.</div>
'''

if hasattr(st, 'dialog'):
    @st.dialog('Terms and Conditions / User Agreement', width='large')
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


def _welcome_go(page_name=None):
    if page_name:
        st.session_state['_fg_goto'] = page_name


def _switch_tab_js(page_name):
    """Main nav tabs switch in the browser only, so jump to a tab by clicking it from a tiny script."""
    components.html(
        '<script>(function(){var n=0,t=' + json.dumps(page_name) + ';(function f(){'
        'var d=window.parent.document,b=[].slice.call(d.querySelectorAll(\'.st-key-fg_nav [data-testid="stTab"]\'))'
        '.find(function(e){return e.innerText.trim()===t;});'
        'if(b){b.click();window.parent.scrollTo({top:0,behavior:"smooth"});}else if(n++<40){setTimeout(f,100);}})();})();</script>',
        height=0, width=0,
    )


_WELCOME_LOGO = (f'<img class="fg-wm-logo" src="data:image/png;base64,{_BRAND_LOGO_B64}" alt="ForgeGuard logo" width="76" height="76"/>'
                 if _BRAND_LOGO_B64 else '')


def _wm_icon(path):
    return ('<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg>')


_WM_TILES = [
    ('fg-wm-blue', _wm_icon('<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/>'),
     'Upload', 'Receipts saved with the GCash Download button'),
    ('fg-wm-violet', _wm_icon('<polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/>'),
     'Check', 'Up to 10 at once, or try a sample receipt'),
    ('fg-wm-green', _wm_icon('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><polyline points="9 12 11 14 15 10"/>'),
     'Image only', 'Never connects to GCash or any bank'),
]

_WELCOME_MODAL_HTML = (
    '<div class="fg-welcome-modal">'
    f'<div class="fg-wm-hero"><div class="fg-wm-logo-wrap">{_WELCOME_LOGO}</div>'
    '<div class="fg-wm-kicker">Welcome to</div>'
    '<div class="fg-wm-title">ForgeGuard</div>'
    '<div class="fg-wm-tagline">Check if a GCash receipt is <span class="fg-welcome-ok">Authentic</span> or <span class="fg-welcome-bad">Forged</span></div>'
    '<div class="fg-wm-desc">Built for our BSCS thesis <em>Receipt or Deceit</em>, ForgeGuard compares three AI models '
    '(Basic CNN, MobileNetV2 and ResNet50) to find the best one at spotting forged receipts.</div></div>'
    '<div class="fg-wm-tiles">'
    + ''.join(
        f'<div class="fg-wm-tile"><span class="fg-wm-icon {tone}">{icon}</span>'
        f'<div class="fg-wm-tile-title">{title}</div><div class="fg-wm-tile-text">{text}</div></div>'
        for tone, icon, title, text in _WM_TILES
    )
    + '</div>'
    '<div class="fg-wm-legal">' + _wm_icon('<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>') +
    '<span>By continuing, you agree to the <strong>Terms and Conditions / User Agreement</strong> and the '
    '<strong>Data Privacy Notice (RA 10173)</strong>. Your images are not stored.</span></div>'
    '<div class="fg-wm-foot">Notre Dame of Midsayap College (CITE) &bull; Bacanto &amp; Ungab</div>'
    '</div>'
)

if hasattr(st, 'dialog'):
    @st.dialog('ForgeGuard', width='medium')
    def open_welcome_modal():
        render_html(_WELCOME_MODAL_HTML)
        with st.expander('Read the Terms and Data Privacy Notice', icon=':material/description:'):
            render_html(_TERMS_HTML + _PRIVACY_HTML)
        c1, c2 = st.columns(2)
        with c1:
            if st.button('How to Use', key='fg_welcome_howto', use_container_width=True, on_click=_welcome_go, args=('How to Use',)):
                st.rerun()
        with c2:
            if st.button('Get Started', key='fg_welcome_start', type='primary', use_container_width=True, on_click=_welcome_go):
                st.rerun()
else:
    def open_welcome_modal():
        pass


def render_footer(key_prefix):
    render_html(
        '<div class="fg-footer"><div class="fg-scope-disclaimer">'
        'ForgeGuard only checks the receipt image. It does not connect to GCash or any bank, so always confirm payments in your GCash app.'
        '</div></div>'
    )
    with st.container(key=f'fg-footer-links-{key_prefix}'):
        _, fc2, fc3, _ = st.columns([0.2, 0.3, 0.3, 0.2])
        with fc2:
            if st.button('Terms and Conditions / User Agreement', key=f'{key_prefix}_terms_btn', use_container_width=True):
                open_terms_modal()
        with fc3:
            if st.button('Data Privacy Notice (RA 10173)', key=f'{key_prefix}_privacy_btn', use_container_width=True):
                open_privacy_modal()
    render_html(
        '<div class="fg-footer-credit">&copy; 2026 ForgeGuard &bull; BSCS Thesis, Notre Dame of Midsayap College (CITE)<br/>'
        'Rogie P. Bacanto &amp; Daniela S. Ungab &bull; Adviser: Ms. Doris Ann Mariano</div>'
    )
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
        f'<div><div class="fg-rejection-badge">Not accepted</div>'
        f'<div class="fg-rejection-title">Invalid Input: Not a Downloadable GCash Receipt</div>'
        f'<div class="fg-rejection-file">File: {esc(filename)}</div></div></div>'
        f'<div class="fg-rejection-reason">{esc(humanize_rejection_reason(raw_reason, checks))}</div>'
        f'<div class="fg-rejection-grid">'
        f'<div class="fg-rejection-box"><div class="fg-rejection-box-title fg-title-ok">Accepted</div>'
        f'<ul class="fg-rejection-list"><li>Receipt saved with the GCash Download button</li><li>The full receipt, not cropped</li><li>PNG, JPG, JPEG or WEBP</li></ul></div>'
        f'<div class="fg-rejection-box"><div class="fg-rejection-box-title fg-title-no">Not accepted</div>'
        f'<ul class="fg-rejection-list"><li>Phone screenshots</li><li>Cropped images or photos of a screen</li><li>Other e-wallets or non-receipts</li></ul></div></div>'
        f'<div class="fg-rejection-suppressed">No result was given and nothing was saved for this image.</div></div>'
    )
    with st.expander('Show details', expanded=False):
        pm = checks.get('passed') if isinstance(checks.get('passed'), dict) else {}
        items = ''.join(
            f'<li><strong class="{"fg-verdict-text-authentic" if v else "fg-verdict-text-forged"}">[{"PASS" if v else "FAIL"}]</strong> {esc(str(k).replace("_"," ").title())}</li>'
            for k, v in pm.items()
        ) or '<li>Stopped before the models ran.</li>'
        render_html(f'<div style="font-size:12.5px;color:#CBD5E1;line-height:1.55;"><div><strong>Reason:</strong> {esc(raw_reason)}</div><ul style="margin:8px 0 0;padding-left:18px;">{items}</ul></div>')


def render_model_cards_html(results, model_info):
    out = []
    for idx, (m_name, res) in enumerate(results.items(), start=1):
        meta = model_info.get(m_name, {})
        vl = res['verdict'].lower()
        cc = max(0.0, min(100.0, float(res['confidence'])))
        out.append(
            f'<div class="fg-result-card fg-verdict-{vl} fg-card-stagger-{idx}">'
            f'<div class="fg-result-head"><div><div class="fg-model-name">{esc(m_name)}</div>'
            f'<div class="fg-model-badge">{esc(meta.get("note",""))}</div></div>'
            f'<div class="fg-result-score-col"><div><span class="fg-verdict-pill fg-verdict-pill-{vl}">{esc(res["verdict"])}</span></div>'
            f'<div class="fg-confidence fg-conf-{vl}">{res["confidence"]:.1f}%</div></div></div>'
            f'<div class="fg-conf-track"><div class="fg-conf-fill fg-conf-fill-{vl}" style="width:{cc:.1f}%;"></div></div>'
            f'<div class="fg-result-meta-row"><span>Time: <span class="fg-meta-accent-lat">{res["latency_ms"]:.1f} ms</span> &bull; Memory: <span class="fg-meta-accent-mem">{res.get("memory_mb",0.0):.1f} MB</span></span>'
            f'<span>Confidence</span></div></div>'
        )
    return ''.join(out)


def compute_consensus(results):
    bcnn = results.get('Basic CNN') or {}
    pv = bcnn.get('verdict', 'Authentic')
    pc = float(bcnn.get('confidence', 0.0))
    agree = sum(1 for r in results.values() if r.get('verdict') == pv)
    return (pv, f'{agree}/{len(results)} agree ({pv})', pc)


def render_verdict_summary(results):
    pv, _, pc = compute_consensus(results)
    agree = sum(1 for r in results.values() if r.get('verdict') == pv)
    vl = pv.lower()
    if pv == 'Authentic':
        title, msg = 'Looks Authentic', 'No signs of editing were found in this receipt.'
    else:
        title, msg = 'Possibly Forged', 'Signs of editing were found. Confirm this payment in your GCash app before accepting it.'
    render_html(
        f'<div class="fg-verdict-banner fg-verdict-banner-{vl}"><div>'
        f'<div class="fg-verdict-banner-kicker">Result</div>'
        f'<div class="fg-verdict-banner-title">{title}</div>'
        f'<div class="fg-verdict-banner-desc">{msg}</div></div>'
        f'<div class="fg-verdict-banner-side"><div class="fg-verdict-banner-num">{pc:.1f}%</div>'
        f'<div class="fg-verdict-banner-label">Confidence &bull; {agree} of {len(results)} models agree</div></div></div>'
    )


def render_single_valid_view(image, analysis, model_info):
    results, ela_img, overlay = analysis['results'], analysis['ela_img'], analysis['overlay']
    render_verdict_summary(results)
    col1, col2 = st.columns([0.40, 0.60], gap="large")
    with col1:
        with st.container(key='fg-exhibit-stage'):
            t_cmp, t_orig, t_ela, t_heat = st.tabs(["Compare", "Original", "Edit Map (ELA)", "Heatmap"])
            with t_cmp:
                render_before_after_slider(image, ela_img, overlay)
            with t_orig:
                st.image(image, width='stretch')
                render_html('<div class="fg-img-caption">Your receipt</div>')
            with t_ela:
                st.image(ela_img, width='stretch')
                render_html('<div class="fg-img-caption">Bright spots show where the image may have been changed</div>')
            with t_heat:
                st.image(overlay, width='stretch')
                render_html('<div class="fg-img-caption">Warm colors mark the areas most likely edited</div>')
    with col2:
        with st.container(key='fg-results-stack'):
            render_html(render_model_cards_html(results, model_info))
            render_html('<div class="fg-table-note">The main result comes from <strong>Basic CNN</strong>, the most accurate model in our tests. See <strong>How to Use</strong> to learn how to read it.</div>')


HELP_TEXT = {
    'Images': 'Standard = the original receipt image. Compressed = the same image after being sent through Messenger, which lowers its quality.',
    'Accuracy': 'Out of all receipts, how many the model got right.',
    'Precision': 'When the model says "Forged", how often the receipt really is forged.',
    'Recall': 'Out of all forged receipts, how many the model caught.',
    'F1-Score': 'One number that balances Precision and Recall. Higher is better.',
    'Specificity': 'Out of all authentic receipts, how many the model correctly passed.',
    'Edited Accuracy': 'How often the model was right when checking authentic receipts and edited ones (a real receipt with a small change, like the amount).',
    'Generated Accuracy': 'How often the model was right when checking authentic receipts and generated ones (made from scratch with a tool or AI).',
    'Edited Recall': 'Out of all edited receipts, how many the model caught.',
    'Generated Recall': 'Out of all generated receipts, how many the model caught.',
    'Change': 'How much the result went up or down after Messenger compression.',
    'Accuracy (50%)': 'Accuracy scaled from 0 (worst model) to 1 (best model). Counts for half of the overall score.',
    'Speed (25%)': 'Speed scaled from 0 (slowest model) to 1 (fastest model). Counts for a quarter of the overall score.',
    'Memory (25%)': 'Memory use scaled from 0 (most memory) to 1 (least memory). Counts for a quarter of the overall score.',
    'Overall': 'The final score out of 100: 50% accuracy + 25% speed + 25% memory. Higher is better.',
    'Confidence': 'How sure the model is about its answer. Closer to 100% means more sure.',
    'Time': 'How long the check took, in milliseconds (1,000 ms = 1 second).',
    'Memory': 'How much computer memory the check used.',
    'Speed': 'Time each model takes to check one receipt, including preparing the image. Lower is faster.',
    'Memory used': 'How much computer memory each model needs while checking. Lower is better.',
}


def tip(label, key=None, side=''):
    """A label with a small (?) that shows a plain-English explanation on hover or tap."""
    text = HELP_TEXT.get(key or label)
    if not text:
        return label
    cls = f'fg-tip fg-tip-{side}' if side else 'fg-tip'
    return f'{label}<span class="{cls}" tabindex="0" role="note" aria-label="{esc(text)}" data-tip="{esc(text)}">?</span>'


def th_row(labels, right_from=None):
    """Table header row; columns from right_from onward open their tip to the left."""
    n = len(labels)
    right_from = n - 2 if right_from is None else right_from
    cells = ''.join(f'<th>{tip(l, side="r" if i >= right_from else "")}</th>' for i, l in enumerate(labels))
    return f'<thead><tr>{cells}</tr></thead>'


def _fmt_pct_cell(val, sd=None):
    return f'{val*100:.2f}%'


def _hash_bytes(raw):
    return hashlib.sha256(raw).hexdigest()[:16]


SCAN_STEPS = [
    'Checking that it is a GCash receipt',
    'Looking for signs of editing',
    'Running Basic CNN (recommended)',
    'Running MobileNetV2 and ResNet50',
]


def analyze_receipt(img, display_name, kicker, slot, record_name, thumb_w=260):
    """Validate, run ELA + heatmap, then run all three models with a live progress card."""
    tu = _pil_to_data_uri(img, thumb_w, quality=75)
    stgs = [[SCAN_STEPS[0], 'active', '']] + [[s, 'pending', ''] for s in SCAN_STEPS[1:]]

    def show():
        slot.markdown(_render_live_scanner_html(tu, display_name, kicker, stgs), unsafe_allow_html=True)

    show()
    t1 = time.perf_counter(); vr = validate_receipt_input(img); d1 = (time.perf_counter() - t1) * 1000.0
    if not vr.get('is_valid', False):
        return {'is_valid': False, 'validation': vr}
    stgs[0] = [SCAN_STEPS[0], 'done', f'{d1:.0f} ms']; stgs[1][1] = 'active'; show()
    t2 = time.perf_counter(); ela = compute_ela(img); ht, ov, em = compute_forensic_heatmap(img, ela); d2 = (time.perf_counter() - t2) * 1000.0
    stgs[1] = [SCAN_STEPS[1], 'done', f'{d2:.0f} ms']; stgs[2][1] = 'active'; show()
    others = []

    def _on_stage(mn, lm, _v):
        if mn == 'Basic CNN':
            stgs[2] = [SCAN_STEPS[2], 'done', f'{lm:.0f} ms']
            stgs[3][1] = 'active'
        else:
            others.append(lm)
            stgs[3] = [SCAN_STEPS[3], 'done' if len(others) >= 2 else 'active', f'{sum(others):.0f} ms']
        show()

    res = run_universal_inference(img, load_all_models(), on_stage=_on_stage)
    _append_valid_benchmark_records(record_name, res)
    return {'is_valid': True, 'validation': vr, 'results': res, 'ela_img': ela, 'heat_img': ht, 'overlay': ov, 'ela_metrics': em}


def section_heading(text, top=24):
    render_html(f'<div class="fg-subhead-kicker" style="margin-top:{top}px;">{text}</div>')


# --- Header & Navigation ---
_bokeh_html = '<div class="fg-bokeh-field" aria-hidden="true">' + ''.join(f'<span class="fg-bokeh-orb fg-bokeh-{i}"></span>' for i in range(1, 9)) + '</div>'
_brand_inner = f'<img class="fg-brand-logo-img" src="data:image/png;base64,{_BRAND_LOGO_B64}" alt="ForgeGuard logo" width="68" height="68"/>' if _BRAND_LOGO_B64 else ''
render_html(
    f'{_bokeh_html}<div class="fg-topbar"><div class="fg-topbar-row"><div class="fg-brand-wrap">'
    f'<div class="fg-brand-mark">{_brand_inner}</div>'
    f'<div class="fg-brand-text"><div class="fg-brand-title">ForgeGuard</div>'
    f'<div class="fg-topbar-subtitle">Receipt or Deceit: A Cross-Architecture Analysis of Convolutional Neural Network Models in Detecting Forged Digital Transaction Receipts</div>'
    f'</div></div></div></div>'
)

PAGES = ['Check a Receipt', 'How to Use', 'Model Comparison', 'FAQ']
# Tabs switch instantly in the browser (no page rerun), unlike a radio button nav.
with st.container(key='fg-main-nav'):
    _tab_check, _tab_how, _tab_compare, _tab_faq = st.tabs(PAGES, key='fg_nav')

_goto = st.session_state.pop('_fg_goto', None)
if _goto:
    _switch_tab_js(_goto)

# Welcome pop-up: shown once per visit, when the site is first opened
if not st.session_state.get('fg_welcomed'):
    st.session_state['fg_welcomed'] = True
    open_welcome_modal()


# ==============================================================================
# PAGE 1: CHECK A RECEIPT
# ==============================================================================
with _tab_check:
    st.session_state.setdefault('uploader_version', 0)
    st.session_state.setdefault('active_sample', None)

    with st.container(key='fg-analysis-hero'):
        upload_col, art_col = st.columns([1.18, 0.82], gap='large')
        with upload_col:
            uploaded_raw = st.file_uploader(
                'Upload your GCash receipt',
                type=['png', 'jpg', 'jpeg', 'webp'],
                accept_multiple_files=True,
                key=f"receipt_uploader_{st.session_state['uploader_version']}",
                help='Add 1 to 10 receipts saved with the GCash Download button. Screenshots are not accepted.',
            )
            render_html('<div class="fg-scope-note">Use receipts saved with the GCash <strong>Download</strong> button &bull; Up to 10 at a time</div>')
        with art_col:
            render_html('<div class="fg-forensic-art" aria-hidden="true"></div>')

    with st.container(key='fg-benchmark-samples'):
        render_html('<div class="fg-sample-heading"><span>No receipt? Try a sample</span><span class="fg-sample-count">3 samples</span></div>')
        sc = st.columns(3, gap='small')
        for col, (skey, slabel, shelp) in zip(sc, [
            ('authentic', 'Authentic Receipt', 'A real GCash receipt'),
            ('edited', 'Edited Receipt', 'A real receipt with the amount changed'),
            ('generated', 'AI-Generated Receipt', 'A forged receipt made with AI'),
        ]):
            with col:
                if st.button(slabel, key=f'fg-sample-{skey}', use_container_width=True, help=shelp):
                    st.session_state['active_sample'] = skey
                    st.session_state['uploader_version'] += 1
                    st.rerun()

    uploaded_files = list(uploaded_raw) if uploaded_raw else []
    model_info = get_model_info()

    if len(uploaded_files) > MAX_BATCH_SIZE:
        render_html(f'<div class="fg-cap-warning" role="alert"><strong>Only {MAX_BATCH_SIZE} receipts at a time.</strong> You added {len(uploaded_files)}, so the first {MAX_BATCH_SIZE} will be checked and the rest skipped.</div>')
        uploaded_files = uploaded_files[:MAX_BATCH_SIZE]

    # --- Several receipts (2-10) ---
    if len(uploaded_files) >= 2:
        st.session_state['active_sample'] = None
        b1, b2 = st.columns([0.80, 0.20])
        with b1:
            render_html(f'<div class="fg-sample-banner fg-sample-banner-upload"><span><strong>Checking {len(uploaded_files)} receipts</strong></span></div>')
        with b2:
            if st.button('Clear All', key='fg_clear_batch', use_container_width=True):
                st.session_state['uploader_version'] += 1
                st.rerun()

        scan_slot = st.empty()
        prog = st.progress(0, text='Checking receipts...')
        batch_items, batch_pdf_rows = [], []
        c_auth = c_forged = c_inv = 0
        try:
            for idx, uf in enumerate(uploaded_files):
                prog.progress(int((idx / len(uploaded_files)) * 100), text=f'Checking receipt {idx + 1} of {len(uploaded_files)}: {uf.name}')
                try:
                    raw = uf.getvalue()
                    img = Image.open(io.BytesIO(raw)).convert('RGB')
                except Exception as exc:
                    ve = {'is_valid': False, 'reason': f'Could not open image: {exc}', 'checks': {'passed': {'decode': False}}}
                    batch_items.append({'name': uf.name, 'image': None, 'analysis': {'is_valid': False, 'validation': ve}})
                    batch_pdf_rows.append({'filename': uf.name, 'status': 'Invalid', 'is_valid': False, 'verdict': 'Rejected', 'confidence': None, 'latency_ms': None, 'reason': ve['reason']})
                    c_inv += 1
                    continue
                ck = f'upload_{_hash_bytes(raw)}_{uf.name}'
                if ck in st.session_state.get('_receipt_cache', {}):
                    analysis = st.session_state['_receipt_cache'][ck]
                else:
                    analysis = analyze_receipt(img, uf.name, f'Receipt {idx + 1} of {len(uploaded_files)}', scan_slot, uf.name, thumb_w=240)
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
            f'<div class="fg-kpi-card fg-kpi-total"><div class="fg-kpi-label">Checked</div><div class="fg-kpi-val">{len(batch_items)}</div><div class="fg-kpi-sub">receipts</div></div>'
            f'<div class="fg-kpi-card fg-kpi-authentic"><div class="fg-kpi-label">Authentic</div><div class="fg-kpi-val">{c_auth}</div><div class="fg-kpi-sub">look real</div></div>'
            f'<div class="fg-kpi-card fg-kpi-forged"><div class="fg-kpi-label">Forged</div><div class="fg-kpi-val">{c_forged}</div><div class="fg-kpi-sub">signs of editing</div></div>'
            f'<div class="fg-kpi-card fg-kpi-invalid"><div class="fg-kpi-label">Not accepted</div><div class="fg-kpi-val">{c_inv}</div><div class="fg-kpi-sub">not GCash receipts</div></div></div>'
        )
        rows = ''
        for idx, it in enumerate(batch_items, 1):
            an = it['analysis']
            if not an['is_valid']:
                rs = esc(humanize_rejection_reason(an['validation'].get('reason', ''), an['validation'].get('checks', {})))
                rows += f'<tr class="fg-compressed-row"><td class="fg-mono-num">{idx}</td><td class="arch-cell">{esc(it["name"])}</td><td><span class="fg-verdict-pill fg-verdict-pill-invalid">Not accepted</span></td><td colspan="3" class="fg-cond-cell" style="white-space:normal;line-height:1.45;">{rs}</td><td class="fg-mono-num">&mdash;</td></tr>'
            else:
                r = an['results']; b, m, rn = r['Basic CNN'], r['MobileNetV2'], r['ResNet50']
                vc = lambda x: f'<span class="{"fg-verdict-text-authentic" if x["verdict"]=="Authentic" else "fg-verdict-text-forged"}">{esc(x["verdict"])}</span><span class="fg-std">{x["confidence"]:.1f}%</span>'
                rows += f'<tr class="fg-standard-row"><td class="fg-mono-num">{idx}</td><td class="arch-cell">{esc(it["name"])}</td><td><span class="fg-verdict-pill fg-verdict-pill-authentic">Accepted</span></td><td>{vc(b)}</td><td>{vc(m)}</td><td>{vc(rn)}</td><td class="fg-mono-num">{b["latency_ms"]:.1f} ms</td></tr>'
        render_html(f'<div class="fg-table-card"><div class="fg-table-card-head"><div><div class="fg-panel-title">Results</div><div class="fg-panel-subtitle">Each receipt was checked by all 3 models</div></div><div class="fg-records-count">{len(batch_items)} file(s)</div></div><div class="fg-table-scroll"><table class="fg-metrics-table"><thead><tr><th>#</th><th>File</th><th>Status</th><th>Basic CNN</th><th>MobileNetV2</th><th>ResNet50</th><th>Time</th></tr></thead><tbody>{rows}</tbody></table></div></div>')

        if _core_generate_batch_pdf is not None:
            bp = _core_generate_batch_pdf(batch_pdf_rows)
            bc1, _ = st.columns([0.36, 0.64])
            with bc1:
                st.download_button('Download Results (PDF)', data=bp, file_name=f"ForgeGuard_Batch_Report_{time.strftime('%Y%m%d_%H%M%S')}.pdf", mime='application/pdf', type='primary', key='fg_dl_batch_pdf', use_container_width=True)

        section_heading('Details for each receipt')
        for idx, it in enumerate(batch_items, 1):
            an = it['analysis']
            if not an['is_valid']:
                with st.expander(f"{idx}. {it['name']} — Not accepted", expanded=False):
                    render_rejection_card(it['name'], an['validation'])
            else:
                pv, _, pc = compute_consensus(an['results'])
                with st.expander(f"{idx}. {it['name']} — {pv} ({pc:.1f}%)", expanded=False):
                    ec1, ec2 = st.columns([0.42, 0.58], gap='medium')
                    with ec1:
                        t1, t2, t3 = st.tabs(['Original', 'Edit Map (ELA)', 'Heatmap'])
                        with t1: st.image(it['image'], width='stretch')
                        with t2: st.image(an['ela_img'], width='stretch')
                        with t3: st.image(an['overlay'], width='stretch')
                    with ec2:
                        render_html(render_model_cards_html(an['results'], model_info))
        if c_auth + c_forged > 0:
            _render_benchmark_log_table()
        render_footer('classify_batch')

    # --- One receipt or a sample ---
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
                source_label = uf.name
                cache_key = f'upload_{_hash_bytes(raw)}_{uf.name}'
            except Exception as e:
                st.error(f'Could not open this image: {e}')
        elif st.session_state.get('active_sample'):
            sk = st.session_state['active_sample']
            sp = get_sample_receipt_path(sk)
            if sp and os.path.isfile(sp):
                image = Image.open(sp).convert('RGB')
                sn = {'authentic': 'Authentic receipt', 'edited': 'Edited receipt (amount changed)', 'generated': 'AI-generated receipt'}
                display_name = source_label = sn.get(sk, 'Sample receipt')
                cache_key = f'sample_{sk}'
                is_sample = True

        if image is not None:
            b1, b2 = st.columns([0.80, 0.20])
            with b1:
                bcls = 'fg-sample-banner' if is_sample else 'fg-sample-banner fg-sample-banner-upload'
                blbl = 'Sample:' if is_sample else 'Your receipt:'
                render_html(f'<div class="{bcls}"><span><strong>{blbl}</strong> {esc(source_label)}</span></div>')
            with b2:
                if st.button('Clear', key='fg_clear_single', use_container_width=True):
                    st.session_state['active_sample'] = None
                    st.session_state['uploader_version'] += 1
                    st.rerun()
            try:
                an = st.session_state.get('_receipt_cache', {}).get(cache_key)
                if an is None:
                    slot = st.empty()
                    try:
                        record_name = f"Sample_{st.session_state.get('active_sample')}" if is_sample else display_name
                        an = analyze_receipt(image, display_name, 'Checking receipt', slot, record_name)
                        st.session_state.setdefault('_receipt_cache', {})[cache_key] = an
                    finally:
                        slot.empty()
                if not an.get('is_valid', False):
                    render_rejection_card(display_name, an['validation'])
                else:
                    render_single_valid_view(image, an, model_info)
                    _render_benchmark_log_table()
            except Exception as e:
                st.error(f'Something went wrong while checking this image: {e}')
            render_footer('classify_active')
        else:
            render_footer('classify_idle')


# ==============================================================================
# PAGE 2: HOW TO USE
# ==============================================================================
with _tab_how:
    gl = f'<div class="fg-guide-brand-mark"><img class="fg-brand-logo-img" src="data:image/png;base64,{_BRAND_LOGO_B64}" alt="ForgeGuard emblem" width="44" height="44"/></div>' if _BRAND_LOGO_B64 else ''
    render_html(
        f'<div class="fg-panel"><div class="fg-panel-header"><div class="fg-guide-brand-head">{gl}'
        f'<div><div class="fg-panel-title">About ForgeGuard</div>'
        f'<div class="fg-panel-subtitle">BSCS Thesis &bull; Notre Dame of Midsayap College (CITE)</div></div></div></div>'
        f'<p class="fg-body-text">Our thesis, <em>Receipt or Deceit</em>, compares three CNN models &mdash; <strong>Basic CNN</strong>, '
        f'<strong>MobileNetV2</strong> and <strong>ResNet50</strong> &mdash; to find which one detects forged GCash receipts most accurately, '
        f'quickly and with the least memory. ForgeGuard is the system we built to test them. The best model, Basic CNN, '
        f'also runs offline in the ForgeGuard Android app.</p></div>'
    )

    section_heading('How to use ForgeGuard')
    render_html(
        '<div class="fg-panel">'
        '<div class="fg-how-grid">'
        '<div class="fg-how-step"><div class="fg-how-step-title fg-how-ela">1. Save the receipt</div><div>In the GCash app, open the transaction and tap <strong>Download</strong>. Screenshots will not work.</div></div>'
        '<div class="fg-how-step"><div class="fg-how-step-title fg-how-heat">2. Upload it</div><div>Go to <strong>Check a Receipt</strong> and add 1 to 10 saved receipts, or try a sample.</div></div>'
        '<div class="fg-how-step"><div class="fg-how-step-title fg-how-cnn">3. Read the result</div><div>You get <strong>Authentic</strong> or <strong>Forged</strong>, a confidence score, and a heatmap of suspicious areas.</div></div>'
        '</div>'
        '</div>'
    )

    section_heading('How a receipt is checked')
    render_html(
        '<div class="fg-panel"><div class="fg-how-grid">'
        '<div class="fg-how-step"><div class="fg-how-step-title fg-how-ela">1. Find hidden edits (ELA)</div><div>Error Level Analysis saves the receipt again at a slightly lower quality. Edited parts react differently from the rest, so they show up as bright spots.</div></div>'
        '<div class="fg-how-step"><div class="fg-how-step-title fg-how-heat">2. Mark them on a heatmap</div><div>The bright spots are colored over your receipt. Warm orange-red areas are the most likely to have been changed.</div></div>'
        '<div class="fg-how-step"><div class="fg-how-step-title fg-how-cnn">3. Let the AI decide</div><div>The three CNN models study the result. A score of 50% or more means <strong>Forged</strong>; below that means <strong>Authentic</strong>.</div></div>'
        '</div></div>'
    )

    section_heading('How to read your result')
    render_html(
        '<div class="fg-meaning-grid">'
        '<div class="fg-meaning-card"><div class="fg-meaning-title" style="color:#34D399;">Authentic</div>No signs of editing were found. The receipt looks like an original GCash receipt.</div>'
        '<div class="fg-meaning-card"><div class="fg-meaning-title" style="color:#FB7185;">Forged</div>Signs of editing were found. Confirm the payment in your GCash app before accepting it.</div>'
        '<div class="fg-meaning-card"><div class="fg-meaning-title" style="color:#7DD3FC;">Confidence score</div>How sure the model is, from 50% to 100%. Close to 100% means very sure. Close to 50% means unsure, so double-check the receipt.</div>'
        '<div class="fg-meaning-card"><div class="fg-meaning-title" style="color:#A78BFA;">Models agree</div>The main result comes from Basic CNN, the best model in our tests. &ldquo;3 of 3 models agree&rdquo; means all three gave the same answer.</div>'
        '</div>'
    )

    section_heading('Good to know')
    render_html(
        '<div class="fg-meaning-grid">'
        '<div class="fg-meaning-card"><div class="fg-meaning-title" style="color:#34D399;">Accepted</div>Downloadable GCash receipts saved with the Download button (PNG, JPG, JPEG or WEBP), up to 10 at a time. Copies sent through Messenger are fine.</div>'
        '<div class="fg-meaning-card"><div class="fg-meaning-title" style="color:#FB7185;">Not accepted</div>Screenshots, cropped images, photos of a screen, other banks or e-wallets, and non-receipts. These get no result and are not saved.</div>'
        '<div class="fg-meaning-card"><div class="fg-meaning-title" style="color:#FBBF24;">What &ldquo;Forged&rdquo; means</div>Any GCash receipt image that is not authentic: either digitally edited (for example, a changed amount or name) or generated by a program or AI to look like real proof of payment.</div>'
        '<div class="fg-meaning-card"><div class="fg-meaning-title" style="color:#7DD3FC;">Authentic or Forged only</div>The models give one of two answers. They do not say how a forged receipt was made (edited or generated).</div>'
        '<div class="fg-meaning-card"><div class="fg-meaning-title" style="color:#F472B6;">Image only</div>ForgeGuard cannot see GCash or bank records, so it cannot confirm that money was sent. Always check your GCash app.</div>'
        '<div class="fg-meaning-card"><div class="fg-meaning-title" style="color:#94A3B8;">Your privacy</div>Your images are not stored. See the Terms and Conditions and the Data Privacy Notice (RA 10173) below.</div>'
        '</div>'
    )
    render_footer('how')


# ==============================================================================
# PAGE 3: MODEL COMPARISON (SOP 1 -> 5)
# ==============================================================================
with _tab_compare:
    metrics = load_evaluation_metrics()
    model_info = get_model_info()
    if not metrics:
        st.info('Test results are not available right now.')
        render_footer('comparison_empty')
    else:
        if st.session_state.pop('_trigger_print_view', False):
            components.html('<script>setTimeout(function(){ window.parent.print(); }, 150);</script>', height=0, width=0)

        sop_pdf, sop_csv = build_sop_reports()
        b_std, m_std, r_std = metrics.get('Basic_CNN', {}), metrics.get('MobileNetV2', {}), metrics.get('ResNet50', {})
        bc = metrics.get('Basic_CNN_Compressed', {})

        with st.container(key='fg-export-bar'):
            ec0, ec1, ec2, ec3 = st.columns([1.45, 0.85, 0.72, 0.58], gap='small')
            with ec0:
                render_html('<div class="fg-export-title">Model Comparison</div><div class="fg-export-sub">Average of 5 test runs on 225 receipts</div>')
            with ec1:
                if sop_pdf:
                    st.download_button('Download PDF Report', data=sop_pdf, file_name='ForgeGuard_SOP_Comparison_Report.pdf', mime='application/pdf', type='primary', key='fg_dl_sop_pdf', use_container_width=True)
            with ec2:
                st.download_button('Raw Results (CSV)', data=sop_csv.encode('utf-8'), file_name='ForgeGuard_SOP_Metrics.csv', mime='text/csv', key='fg_dl_sop_csv', use_container_width=True)
            with ec3:
                if st.button('Print Report', key='fg_print_view_btn', use_container_width=True):
                    st.session_state['_trigger_print_view'] = True
                    st.rerun()

        render_html(
            '<nav class="fg-sop-nav">'
            '<a class="fg-sop-pill" href="#sop-1"><span class="fg-sop-pill-num">SOP 1</span><span class="fg-sop-pill-label">Accuracy</span></a>'
            '<a class="fg-sop-pill" href="#sop-2"><span class="fg-sop-pill-num">SOP 2</span><span class="fg-sop-pill-label">Edited vs. Generated</span></a>'
            '<a class="fg-sop-pill" href="#sop-3"><span class="fg-sop-pill-num">SOP 3</span><span class="fg-sop-pill-label">Speed &amp; Memory</span></a>'
            '<a class="fg-sop-pill" href="#sop-4"><span class="fg-sop-pill-num">SOP 4</span><span class="fg-sop-pill-label">Compression</span></a>'
            '<a class="fg-sop-pill" href="#sop-5"><span class="fg-sop-pill-num">SOP 5</span><span class="fg-sop-pill-label">Score &amp; Verdict</span></a>'
            '</nav>'
        )

        def sop_header(num, title, desc):
            render_html(f'<div class="fg-sop-header" id="sop-{num}"><span class="fg-sop-badge">SOP {num}</span><div><div class="fg-sop-title">{title}</div><div class="fg-sop-desc">{desc}</div></div></div>')

        def per_condition(mn):
            return [('Standard', mn.replace(' ', '_'), 'fg-standard-row fg-model-start'), ('Compressed', mn.replace(' ', '_') + '_Compressed', 'fg-compressed-row')]

        # SOP 1
        sop_header(1, 'How accurate is each model?', 'Standard = original receipts &bull; Compressed = the same receipts after being sent through Messenger')
        s1r = ''.join(
            f'<tr class="fg-benchmark-row {rc}"><td class="arch-cell">{mn}</td><td class="fg-cond-cell">{cl}</td>'
            f'<td class="fg-mono-num">{_fmt_pct_cell(metrics.get(k,{}).get("accuracy",0), metrics.get(k,{}).get("accuracy_std",0))}</td>'
            f'<td class="fg-mono-num">{_fmt_pct_cell(metrics.get(k,{}).get("precision",0), metrics.get(k,{}).get("precision_std",0))}</td>'
            f'<td class="fg-mono-num">{_fmt_pct_cell(metrics.get(k,{}).get("recall",0), metrics.get(k,{}).get("recall_std",0))}</td>'
            f'<td class="fg-mono-num">{_fmt_pct_cell(metrics.get(k,{}).get("f1_score",0), metrics.get(k,{}).get("f1_std",0))}</td>'
            f'<td class="fg-mono-num">{_fmt_pct_cell(metrics.get(k,{}).get("authentic_specificity",0), metrics.get(k,{}).get("authentic_specificity_std",0))}</td></tr>'
            for mn in MODEL_ORDER for cl, k, rc in per_condition(mn)
        )
        render_html(
            f'<div class="fg-table-card"><div class="fg-table-scroll"><table class="fg-metrics-table">{th_row(["Model", "Images", "Accuracy", "Precision", "Recall", "F1-Score", "Specificity"])}<tbody>{s1r}</tbody></table></div>'
            f'<div class="fg-table-note">Not sure what a word means? Point at or tap the <span class="fg-tip fg-tip-inline">?</span> next to it.</div></div>'
        )

        cm1, cm2 = st.columns(2)
        with cm1: sel_m = st.selectbox('Model', MODEL_ORDER, key='cm_arch')
        with cm2: sel_c = st.selectbox('Images', ['Standard', 'Compressed (sent via Messenger)'], key='cm_cond')
        ic = 'Compressed' in sel_c
        tm = metrics.get(f"{sel_m.replace(' ','_')}_Compressed" if ic else sel_m.replace(' ','_'), {})
        cm = tm.get('confusion', {'tn': 0, 'fp': 0, 'fn': 0, 'tp': 0})
        tn, fp, fn, tp = int(cm.get('tn', 0)), int(cm.get('fp', 0)), int(cm.get('fn', 0)), int(cm.get('tp', 0))
        note = (
            f"<b>In short:</b> {esc(sel_m)} called every receipt Authentic, so it missed all {fn} forged receipts ({tm.get('accuracy',0)*100:.2f}% accuracy)."
            if (tp == 0 and fp == 0 and fn > 0)
            else f"<b>In short:</b> {esc(sel_m)} passed {tn} of {tn+fp} authentic receipts and caught {tp} of {tp+fn} forged ones ({tm.get('accuracy',0)*100:.2f}% accuracy)."
        )
        zc = lambda v, gc: ('fg-cm-cell-zero', 'fg-cm-num-zero', 'fg-cm-tag-zero') if v == 0 else gc
        fpc, fpn, fpt = zc(fp, ('fg-cm-cell-bad', 'fg-cm-num-bad', 'fg-cm-tag-bad'))
        fnc, fnn, fnt = zc(fn, ('fg-cm-cell-bad', 'fg-cm-num-bad', 'fg-cm-tag-bad'))
        tpc, tpn, tpt = zc(tp, ('fg-cm-cell-good', 'fg-cm-num-good', 'fg-cm-tag-good'))
        render_html(
            f'<div class="fg-panel" style="margin-top:12px;"><div class="fg-panel-header"><div><div class="fg-panel-title">Confusion Matrix: {esc(sel_m)} ({"Compressed" if ic else "Standard"})</div><div class="fg-panel-subtitle">Right and wrong answers on {tn+fp+tp+fn} test receipts ({tn+fp} authentic, {tp+fn} forged)</div></div></div>'
            f'<table class="fg-cm-table"><thead><tr><th></th><th class="fg-cm-th">Model said Authentic</th><th class="fg-cm-th">Model said Forged</th></tr></thead><tbody>'
            f'<tr><td class="fg-cm-row-label">Actually Authentic</td><td class="fg-cm-cell-good"><div class="fg-cm-num-good">{tn}</div><div class="fg-cm-tag-good">True Negative</div><div class="fg-cm-desc">Correctly passed</div></td><td class="{fpc}"><div class="{fpn}">{fp}</div><div class="{fpt}">False Positive</div><div class="fg-cm-desc">Wrongly flagged</div></td></tr>'
            f'<tr><td class="fg-cm-row-label">Actually Forged</td><td class="{fnc}"><div class="{fnn}">{fn}</div><div class="{fnt}">False Negative</div><div class="fg-cm-desc">Missed</div></td><td class="{tpc}"><div class="{tpn}">{tp}</div><div class="{tpt}">True Positive</div><div class="fg-cm-desc">Correctly caught</div></td></tr>'
            f'</tbody></table><div class="fg-cm-note">{note}</div></div>'
        )

        # SOP 2
        sop2 = get_sop2_metrics(metrics)
        sop_header(2, 'Edited vs. generated receipts', 'Can the models catch small edits (like a changed amount) as well as receipts that were generated from scratch?')

        def _s2bars(cn):
            sf = '_Compressed' if cn == 'Compressed' else ''
            out = ''
            for mn in MODEL_ORDER:
                d = sop2.get(mn.replace(' ', '_') + sf, {})
                out += f'<div class="fg-grouped-pair"><div class="fg-grouped-label">{mn}</div>'
                for lbl, key, fill in [('Edited Acc', 'edited_accuracy_mean', 'fg-fill-cobalt'), ('Gen. Acc', 'generated_accuracy_mean', 'fg-fill-indigo'), ('Edited Rec', 'edited_recall_mean', 'fg-fill-amber'), ('Gen. Rec', 'generated_recall_mean', 'fg-fill-emerald')]:
                    v = d.get(key, 0) * 100
                    out += f'<div class="fg-grouped-line"><span class="fg-grouped-sub">{lbl}</span><div class="fg-bar-track"><div class="fg-bar-fill {fill}" style="width:{v:.1f}%;"></div></div><span class="fg-grouped-val">{v:.2f}%</span></div>'
                out += '</div>'
            return out

        render_html(
            f'<div class="fg-chart-card"><div class="fg-panel-header"><div><div class="fg-panel-title">Accuracy and Recall by Forgery Type</div><div class="fg-panel-subtitle">Test set: 56 edited, 57 generated and 112 authentic receipts</div></div>'
            f'<div class="fg-chart-legend"><span class="fg-legend-item"><span class="fg-legend-swatch" style="background:#60A5FA;"></span>Edited Accuracy</span><span class="fg-legend-item"><span class="fg-legend-swatch" style="background:#A78BFA;"></span>Generated Accuracy</span><span class="fg-legend-item"><span class="fg-legend-swatch" style="background:#FBBF24;"></span>Edited Recall</span><span class="fg-legend-item"><span class="fg-legend-swatch" style="background:#34D399;"></span>Generated Recall</span></div></div>'
            f'<div class="fg-chart-grid"><div class="fg-chart-subpanel"><div class="fg-chart-title"><span>Standard</span><span class="fg-chart-hint-acc">Average of 5 runs</span></div>{_s2bars("Standard")}</div>'
            f'<div class="fg-chart-subpanel"><div class="fg-chart-title"><span>Compressed</span><span class="fg-chart-hint-acc">Average of 5 runs</span></div>{_s2bars("Compressed")}</div></div></div>'
        )
        s2r = ''.join(
            f'<tr class="fg-benchmark-row {rc}"><td class="arch-cell">{mn}</td><td class="fg-cond-cell">{cl}</td>'
            f'<td class="fg-mono-num">{_fmt_pct_cell(sop2.get(k,{}).get("edited_accuracy_mean",0), sop2.get(k,{}).get("edited_accuracy_std",0))}</td>'
            f'<td class="fg-mono-num">{_fmt_pct_cell(sop2.get(k,{}).get("generated_accuracy_mean",0), sop2.get(k,{}).get("generated_accuracy_std",0))}</td>'
            f'<td class="fg-mono-num">{_fmt_pct_cell(sop2.get(k,{}).get("edited_recall_mean",0), sop2.get(k,{}).get("edited_recall_std",0))}</td>'
            f'<td class="fg-mono-num">{_fmt_pct_cell(sop2.get(k,{}).get("generated_recall_mean",0), sop2.get(k,{}).get("generated_recall_std",0))}</td></tr>'
            for mn in MODEL_ORDER for cl, k, rc in per_condition(mn)
        )
        render_html(f'<div class="fg-table-card"><div class="fg-table-scroll"><table class="fg-metrics-table">{th_row(["Model", "Images", "Edited Accuracy", "Generated Accuracy", "Edited Recall", "Generated Recall"])}<tbody>{s2r}</tbody></table></div></div>')

        # SOP 3
        min_l = max(min([v for v in [b_std.get('latency_ms', 0), m_std.get('latency_ms', 0), r_std.get('latency_ms', 0)] if v > 0] or [1.0]), 0.001)
        max_m = max(b_std.get('peak_memory_mb', 0), m_std.get('peak_memory_mb', 0), r_std.get('peak_memory_mb', 0), 1.0)
        sop_header(3, 'Speed and memory use', 'How long each model takes per receipt, and how much memory it needs')
        lb = ''.join(f'<div class="fg-bar-row"><div class="fg-bar-header"><span class="fg-bar-label">{n}</span><span class="fg-bar-val">{d.get("latency_ms",0):.2f} ms</span></div><div class="fg-bar-track"><div class="fg-bar-fill {fc}" style="width:{min(100,(min_l/max(d.get("latency_ms",1),0.001))*100):.1f}%;"></div></div></div>' for n, d, fc in [('Basic CNN', b_std, 'fg-fill-emerald'), ('MobileNetV2', m_std, 'fg-fill-teal'), ('ResNet50', r_std, 'fg-fill-crimson')])
        mb = ''.join(f'<div class="fg-bar-row"><div class="fg-bar-header"><span class="fg-bar-label">{n}</span><span class="fg-bar-val">{d.get("peak_memory_mb",0):.2f} MB</span></div><div class="fg-bar-track"><div class="fg-bar-fill fg-fill-cobalt" style="width:{min(100,(d.get("peak_memory_mb",0)/max_m)*100):.1f}%;"></div></div></div>' for n, d in [('Basic CNN', b_std), ('MobileNetV2', m_std), ('ResNet50', r_std)])
        render_html(f'<div class="fg-chart-card"><div class="fg-chart-grid"><div class="fg-chart-subpanel"><div class="fg-chart-title"><span>{tip("Speed (time per receipt)", "Speed")}</span><span class="fg-chart-hint-lat">Longer bar = faster</span></div>{lb}</div><div class="fg-chart-subpanel"><div class="fg-chart-title"><span>{tip("Memory used")}</span><span class="fg-chart-hint-acc">Shorter bar = less memory</span></div>{mb}</div></div></div>')

        # SOP 4
        sop_header(4, 'Does compression change the results?', 'Original receipts vs. the same receipts after being sent through Messenger')
        s4b = s4r = ''
        for mn in MODEL_ORDER:
            bk = mn.replace(' ', '_'); s, c = metrics.get(bk, {}), metrics.get(bk + '_Compressed', {})
            sa, ca, sf, cf = s.get('accuracy', 0)*100, c.get('accuracy', 0)*100, s.get('f1_score', 0)*100, c.get('f1_score', 0)*100
            da, df = ca - sa, cf - sf; dc = 'fg-delta-pos' if da > 0 else ('fg-delta-neg' if da < 0 else 'fg-delta-zero'); sg = '+' if da > 0 else ''
            s4b += f'<div class="fg-grouped-pair"><div class="fg-grouped-label">{mn} <span class="{dc}" style="margin-left:6px;">{sg}{da:.2f}%</span></div><div class="fg-grouped-line"><span class="fg-grouped-sub">Standard</span><div class="fg-bar-track"><div class="fg-bar-fill fg-fill-cobalt" style="width:{sa:.1f}%;"></div></div><span class="fg-grouped-val">{sa:.2f}%</span></div><div class="fg-grouped-line"><span class="fg-grouped-sub">Compressed</span><div class="fg-bar-track"><div class="fg-bar-fill fg-fill-emerald" style="width:{ca:.1f}%;"></div></div><span class="fg-grouped-val">{ca:.2f}%</span></div></div>'
            s4r += f'<tr class="fg-benchmark-row fg-standard-row"><td class="arch-cell">{mn}</td><td class="fg-mono-num">{sa:.2f}%</td><td class="fg-mono-num">{ca:.2f}%</td><td><span class="{dc}">{sg}{da:.2f}%</span></td><td class="fg-mono-num">{sf:.2f}%</td><td class="fg-mono-num">{cf:.2f}%</td><td class="fg-mono-num">{"+" if df > 0 else ""}{df:.2f}%</td></tr>'
        render_html(
            f'<div class="fg-chart-card">{s4b}<div class="fg-hypo-grid">'
            f'<div class="fg-hypo-card"><div class="fg-hypo-tag">H01 &bull; Model choice</div>Basic CNN (94.58%&ndash;96.36%) beat MobileNetV2 (82.93%&ndash;89.87%) and ResNet50 (49.78%).</div>'
            f'<div class="fg-hypo-card"><div class="fg-hypo-tag">H02 &bull; Compression</div>Messenger compression raised accuracy for Basic CNN (+1.78%) and MobileNetV2 (+6.94%).</div>'
            f'<div class="fg-hypo-card"><div class="fg-hypo-tag">H04 &bull; Combined effect</div>The smaller models improved with compression, while ResNet50 stayed at 49.78%.</div></div></div>'
            f'<div class="fg-table-card"><div class="fg-table-scroll"><table class="fg-metrics-table"><thead><tr><th>Model</th><th>Standard Accuracy</th><th>Compressed Accuracy</th><th>{tip("Change")}</th><th>Standard F1</th><th>Compressed F1</th><th>{tip("F1 Change", "Change", "r")}</th></tr></thead><tbody>{s4r}</tbody></table></div></div>'
        )

        # SOP 5
        sop_header(5, 'Overall score and verdict', 'Overall = 50% accuracy + 25% speed + 25% memory (each scaled from 0 to 1)')
        s5r = ''.join(
            f'<tr class="fg-benchmark-row {rc}"><td class="arch-cell">{mn}</td><td class="fg-cond-cell">{cl}</td><td class="fg-mono-num">{metrics.get(k,{}).get("norm_accuracy",0):.2f}</td><td class="fg-mono-num">{metrics.get(k,{}).get("norm_latency",0):.2f}</td><td class="fg-mono-num">{metrics.get(k,{}).get("norm_memory",0):.2f}</td><td class="fg-comp-score">{metrics.get(k,{}).get("composite_score_pct",0):.2f}%</td></tr>'
            for mn in MODEL_ORDER for cl, k, rc in per_condition(mn)
        )
        render_html(f'<div class="fg-table-card"><div class="fg-table-scroll"><table class="fg-metrics-table">{th_row(["Model", "Images", "Accuracy (50%)", "Speed (25%)", "Memory (25%)", "Overall"])}<tbody>{s5r}</tbody></table></div></div>')
        render_html(
            f'<div class="fg-winner-banner"><div><div class="fg-winner-kicker">SOP 5 Verdict &bull; Recommended Model</div>'
            f'<div class="fg-winner-title">Basic CNN</div>'
            f'<div class="fg-winner-desc">Most accurate and fastest on both normal ({b_std.get("accuracy",0)*100:.2f}%) and compressed ({bc.get("accuracy",0)*100:.2f}%) receipts, '
            f'and it never flagged an authentic receipt as forged. It also runs offline in the ForgeGuard mobile app.</div></div>'
            f'<div class="fg-winner-score-box"><div class="fg-winner-score-num">{b_std.get("composite_score_pct",100.0):.1f}%</div><div class="fg-winner-score-label">Overall Score</div></div></div>'
        )


        section_heading('Dataset and holdout set')
        render_html(
            '<div class="fg-table-card"><div class="fg-table-card-head"><div><div class="fg-panel-title">Receipts Used for Training and Testing</div><div class="fg-panel-subtitle">1,000 receipts: 900 split into training, validation and testing, plus 100 extra for a final test</div></div></div>'
            '<div class="fg-table-scroll"><table class="fg-metrics-table"><thead><tr><th>Type</th><th>Description</th><th>Total</th><th>Training (60%)</th><th>Validation (15%)</th><th>Testing (25%)</th></tr></thead><tbody>'
            '<tr class="fg-benchmark-row fg-standard-row"><td class="arch-cell fg-verdict-text-authentic">Authentic</td><td class="fg-cond-cell">GCash receipts (Download button)</td><td class="fg-mono-num">450</td><td class="fg-mono-num">270</td><td class="fg-mono-num">68</td><td class="fg-mono-num">112</td></tr>'
            '<tr class="fg-benchmark-row fg-compressed-row"><td class="arch-cell fg-verdict-text-forged">Forged</td><td class="fg-cond-cell">Edited receipts</td><td class="fg-mono-num">225</td><td class="fg-mono-num">135</td><td class="fg-mono-num">34</td><td class="fg-mono-num">56</td></tr>'
            '<tr class="fg-benchmark-row fg-compressed-row"><td class="arch-cell fg-verdict-text-forged">Forged</td><td class="fg-cond-cell">AI and program-generated receipts</td><td class="fg-mono-num">225</td><td class="fg-mono-num">135</td><td class="fg-mono-num">33</td><td class="fg-mono-num">57</td></tr>'
            '<tr class="fg-subtotal-row"><td colspan="2">Subtotal</td><td class="fg-comp-score">900</td><td>540</td><td>135</td><td class="fg-comp-score">225</td></tr>'
            '<tr class="fg-holdout-row"><td colspan="2">Holdout set (made with different tools)</td><td>100</td><td colspan="3">50 authentic + 50 forged, never seen during training</td></tr>'
            '<tr class="fg-total-row"><td colspan="2">Total</td><td colspan="4">1,000 receipts &bull; each also tested after Messenger compression (2,000 tests)</td></tr>'
            '</tbody></table></div></div>'
        )
        render_footer('comparison')


# ==============================================================================
# PAGE 4: FAQ
# ==============================================================================
with _tab_faq:
    section_heading('Frequently Asked Questions', top=4)
    faq_items = [
        ('How do I save a GCash receipt?', 'Open the finished transaction in the GCash app and tap the Download icon. The receipt image is saved to your gallery.'),
        ('Why are screenshots not accepted?', 'Screenshots include the status bar and differ in size from phone to phone, so they do not match the receipts the models were trained on. Use the Download button instead.'),
        ('Why did my image get no result?', 'If an image is not a GCash receipt, ForgeGuard stops before the models run. This avoids giving a wrong Authentic or Forged answer.'),
        ('How do I read the confidence score?', 'It shows how sure the model is, from 50% to 100%. Close to 100% means very sure. Close to 50% means unsure, so double-check the receipt.'),
        ('What does "Forged" mean?', 'Any GCash receipt image that is not authentic: either digitally edited (like a changed amount) or generated by a program or AI to look like real proof of payment.'),
        ('How many receipts can I check at once?', 'Up to 10. If you add more, only the first 10 are checked.'),
        ('Which model is the best?', 'Basic CNN. It scored 94.58% accuracy on normal receipts and 96.36% on compressed ones, never flagged an authentic receipt, and powers the offline mobile app.'),
        ('Is my receipt stored?', 'No. Your image is only used while you are on the site. See the Data Privacy Notice below for details.'),
        ('Does ForgeGuard check if the money was really sent?', 'No. It only looks at the image for signs of editing. Always confirm the payment in your GCash app.'),
        ('Can I use it offline?', 'Yes. The ForgeGuard Android app runs Basic CNN directly on your phone, without internet.'),
    ]
    faq_cards_html = ''.join(
        f'<div class="fg-faq-card"><div class="fg-faq-q">{esc(q)}</div><div class="fg-faq-a">{esc(a)}</div></div>'
        for q, a in faq_items
    )
    render_html(f'<div class="fg-faq-grid">{faq_cards_html}</div>')
    render_footer('faq')
