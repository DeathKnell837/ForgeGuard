"""
Export Basic CNN Keras model to TensorFlow Lite (TFLite) for ForgeGuard Mobile.

Converts thesis-system/models/basic_cnn.keras to thesis-system/models/basic_cnn.tflite,
evaluating both float16 and float32 exports against Keras on canonical samples using
exact ELA (JPEG Q=90, 15.0x scale) + 224x224 bilinear resize + /255.0 normalization.
Selects the smallest format that preserves < 0.01 max probability delta vs Keras.
"""

from __future__ import annotations

import os
import sys
import tempfile
from typing import Dict, List, Tuple

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "3")

import numpy as np
from PIL import Image
import tensorflow as tf

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SYS_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
if SYS_DIR not in sys.path:
    sys.path.insert(0, SYS_DIR)

from preprocessing.ela import compute_ela, convert_ela_to_array

DEFAULT_KERAS_PATH = os.path.join(SYS_DIR, "models", "basic_cnn.keras")
DEFAULT_TFLITE_PATH = os.path.join(SYS_DIR, "models", "basic_cnn.tflite")
DEFAULT_SAMPLES = [
    os.path.join(SYS_DIR, "webapp", "samples", "authentic.jpg"),
    os.path.join(SYS_DIR, "webapp", "samples", "edited.jpg"),
    os.path.join(SYS_DIR, "webapp", "samples", "generated.jpg"),
]
PARITY_TOLERANCE = 0.01
IMG_SIZE = (224, 224)


def preprocess_for_model(image_path: str) -> np.ndarray:
    """Apply canonical ELA Q=90 / 15.0x + 224x224 bilinear / 255.0."""
    with Image.open(image_path) as img:
        rgb = img.convert("RGB")
        ela = compute_ela(rgb, quality=90, scale=15.0)
        arr = convert_ela_to_array(ela, target_size=IMG_SIZE)
    return np.expand_dims(arr.astype(np.float32), axis=0)


def _convert_model(model: tf.keras.Model, quantize_fp16: bool) -> bytes:
    """Convert a Keras model to TFLite bytes in float16 or float32 mode with frozen weights."""
    # Prefer from_keras_model (freezes Keras 3 weights cleanly); fallback to SavedModel if needed.
    with tempfile.TemporaryDirectory() as tmpdir:
        try:
            converter = tf.lite.TFLiteConverter.from_keras_model(model)
            if quantize_fp16:
                converter.optimizations = [tf.lite.Optimize.DEFAULT]
                converter.target_spec.supported_types = [tf.float16]
            tflite_bytes = converter.convert()
            if len(tflite_bytes) > 100_000:
                return tflite_bytes
        except Exception:
            pass

        saved_dir = os.path.join(tmpdir, "saved_model")
        model.export(saved_dir)
        converter = tf.lite.TFLiteConverter.from_saved_model(saved_dir)
        if quantize_fp16:
            converter.optimizations = [tf.lite.Optimize.DEFAULT]
            converter.target_spec.supported_types = [tf.float16]
        return converter.convert()


def _run_tflite(tflite_bytes: bytes, tensors: Dict[str, np.ndarray]) -> Tuple[Dict[str, float], Dict]:
    """Run TFLite inference on a dict of input tensors and return probabilities + specs."""
    with tempfile.NamedTemporaryFile(suffix=".tflite", delete=False) as tmp:
        tmp.write(tflite_bytes)
        tmp_path = tmp.name
    try:
        interpreter = tf.lite.Interpreter(model_path=tmp_path)
        interpreter.allocate_tensors()
        in_details = interpreter.get_input_details()[0]
        out_details = interpreter.get_output_details()[0]

        preds: Dict[str, float] = {}
        for name, x in tensors.items():
            interpreter.set_tensor(in_details["index"], x.astype(in_details["dtype"]))
            interpreter.invoke()
            out = interpreter.get_tensor(out_details["index"])
            preds[name] = float(np.asarray(out).reshape(-1)[0])

        specs = {
            "input_name": str(in_details["name"]),
            "input_shape": [int(d) for d in in_details["shape"]],
            "input_dtype": str(np.dtype(in_details["dtype"])),
            "output_name": str(out_details["name"]),
            "output_shape": [int(d) for d in out_details["shape"]],
            "output_dtype": str(np.dtype(out_details["dtype"])),
        }
        return preds, specs
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)


def export_basic_cnn_tflite(
    keras_path: str = DEFAULT_KERAS_PATH,
    output_path: str = DEFAULT_TFLITE_PATH,
    sample_paths: List[str] | None = None,
    parity_tolerance: float = PARITY_TOLERANCE,
) -> Dict:
    """Export basic_cnn.keras to TFLite choosing the smallest accurate format."""
    if sample_paths is None:
        sample_paths = list(DEFAULT_SAMPLES)

    if not os.path.isfile(keras_path):
        raise FileNotFoundError(f"Keras model not found: {keras_path}")

    model = tf.keras.models.load_model(keras_path, compile=False)

    tensors: Dict[str, np.ndarray] = {}
    keras_preds: Dict[str, float] = {}
    for p in sample_paths:
        if not os.path.isfile(p):
            raise FileNotFoundError(f"Sample image not found: {p}")
        label = os.path.basename(p)
        x = preprocess_for_model(p)
        tensors[label] = x
        keras_preds[label] = float(np.asarray(model(x, training=False)).reshape(-1)[0])

    candidates = []
    for mode, is_fp16 in [("float16", True), ("float32", False)]:
        tflite_bytes = _convert_model(model, quantize_fp16=is_fp16)
        tflite_preds, specs = _run_tflite(tflite_bytes, tensors)
        deltas = {k: abs(tflite_preds[k] - keras_preds[k]) for k in keras_preds}
        max_delta = max(deltas.values()) if deltas else 0.0
        candidates.append({
            "mode": mode,
            "bytes": tflite_bytes,
            "size_bytes": len(tflite_bytes),
            "size_mb": round(len(tflite_bytes) / (1024 * 1024), 2),
            "specs": specs,
            "keras_preds": keras_preds,
            "tflite_preds": tflite_preds,
            "deltas": deltas,
            "max_delta": max_delta,
        })

    passing = [c for c in candidates if c["max_delta"] < parity_tolerance]
    if not passing:
        best = min(candidates, key=lambda c: c["max_delta"])
        raise RuntimeError(
            f"No TFLite export met parity tolerance < {parity_tolerance}; "
            f"best was {best['mode']} with max_delta={best['max_delta']:.6f}"
        )

    chosen = min(passing, key=lambda c: c["size_bytes"])
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    with open(output_path, "wb") as f:
        f.write(chosen["bytes"])

    return {
        "output_path": output_path,
        "selected_mode": chosen["mode"],
        "size_bytes": chosen["size_bytes"],
        "size_mb": chosen["size_mb"],
        "specs": chosen["specs"],
        "keras_preds": chosen["keras_preds"],
        "tflite_preds": chosen["tflite_preds"],
        "deltas": chosen["deltas"],
        "max_delta": chosen["max_delta"],
        "all_candidates": [
            {
                "mode": c["mode"],
                "size_bytes": c["size_bytes"],
                "size_mb": c["size_mb"],
                "max_delta": c["max_delta"],
            }
            for c in candidates
        ],
    }


def main() -> None:
    report = export_basic_cnn_tflite()
    print("=== TFLite Export Summary ===")
    print(f"Selected mode : {report['selected_mode']}")
    print(f"Output path   : {report['output_path']}")
    print(f"File size     : {report['size_bytes']:,} bytes ({report['size_mb']:.2f} MB)")
    print(f"Input spec    : {report['specs']['input_shape']} {report['specs']['input_dtype']} ({report['specs']['input_name']})")
    print(f"Output spec   : {report['specs']['output_shape']} {report['specs']['output_dtype']} ({report['specs']['output_name']})")
    print("Candidates:")
    for c in report["all_candidates"]:
        print(f"  - {c['mode']:7s}: {c['size_bytes']:,} bytes ({c['size_mb']:.2f} MB), max_delta={c['max_delta']:.6f}")
    print("Parity check:")
    for k in report["keras_preds"]:
        kp = report["keras_preds"][k]
        tp = report["tflite_preds"][k]
        dl = report["deltas"][k]
        print(f"  - {k:16s}: Keras={kp:.6f}  TFLite={tp:.6f}  delta={dl:.6f}")


if __name__ == "__main__":
    main()
