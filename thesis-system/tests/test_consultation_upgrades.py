"""
Unit tests for ForgeGuard consultation upgrade modules:
  1. preprocessing/receipt_validator.py
  2. preprocessing/report_generator.py (SOP 2 math, PDF/CSV generation, ASCII safety)
  3. models/basic_cnn.tflite parity vs models/basic_cnn.keras (< 0.01 delta)
"""

from __future__ import annotations

import csv
import io
import json
import os
import sys
import unittest

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "3")

import numpy as np
from PIL import Image, ImageDraw
from pypdf import PdfReader

TESTS_DIR = os.path.dirname(os.path.abspath(__file__))
SYS_DIR = os.path.abspath(os.path.join(TESTS_DIR, ".."))
REPO_ROOT = os.path.abspath(os.path.join(SYS_DIR, ".."))
if SYS_DIR not in sys.path:
    sys.path.insert(0, SYS_DIR)

from preprocessing.ela import compute_ela, convert_ela_to_array
from preprocessing.receipt_validator import validate_gcash_receipt
from preprocessing.report_generator import (
    compute_sop2_metrics,
    generate_batch_analysis_pdf,
    generate_sop_comparison_csv,
    generate_sop_comparison_pdf,
)


def _messenger_compress(img: Image.Image, scale: float = 0.5, quality: int = 50) -> Image.Image:
    rgb = img.convert("RGB")
    nw = max(1, int(round(rgb.width * scale)))
    nh = max(1, int(round(rgb.height * scale)))
    small = rgb.resize((nw, nh), Image.Resampling.BILINEAR)
    buf = io.BytesIO()
    small.save(buf, format="JPEG", quality=quality)
    buf.seek(0)
    return Image.open(buf).convert("RGB")


def _assert_all_ascii(test_case: unittest.TestCase, text: str, context: str) -> None:
    non_ascii = [(i, ch, f"U+{ord(ch):04X}") for i, ch in enumerate(text) if ord(ch) >= 128]
    test_case.assertEqual(
        non_ascii,
        [],
        f"Found non-ASCII characters in {context}: {non_ascii[:10]}",
    )


class TestReceiptValidator(unittest.TestCase):
    POSITIVE_PATHS = [
        os.path.join(SYS_DIR, "webapp", "samples", "authentic.jpg"),
        os.path.join(SYS_DIR, "webapp", "samples", "edited.jpg"),
        os.path.join(SYS_DIR, "webapp", "samples", "generated.jpg"),
        os.path.join(REPO_ROOT, "authentic_test.jpg"),
        os.path.join(REPO_ROOT, "forged_test.jpg"),
        os.path.join(REPO_ROOT, "ai_test.png"),
    ]

    def test_all_bundled_gcash_samples_pass(self) -> None:
        for path in self.POSITIVE_PATHS:
            self.assertTrue(os.path.isfile(path), f"Missing sample: {path}")
            with Image.open(path) as im:
                res = validate_gcash_receipt(im)
            self.assertTrue(
                res["is_valid"],
                f"Expected PASS for {os.path.basename(path)}, got FAIL: {res['reason']} checks={res['checks']}",
            )
            self.assertIsInstance(res["reason"], str)
            self.assertIsInstance(res["checks"], dict)
            _assert_all_ascii(self, res["reason"], f"validator reason for {os.path.basename(path)}")

    def test_messenger_compressed_variants_pass(self) -> None:
        for path in self.POSITIVE_PATHS:
            with Image.open(path) as im:
                compressed = _messenger_compress(im, scale=0.5, quality=50)
            res = validate_gcash_receipt(compressed)
            self.assertTrue(
                res["is_valid"],
                f"Expected PASS for Messenger-compressed {os.path.basename(path)}, got FAIL: {res['reason']}",
            )

    def test_cyber_background_rejected(self) -> None:
        bg_path = os.path.join(SYS_DIR, "webapp", "cyber_background.jpg")
        with Image.open(bg_path) as im:
            res = validate_gcash_receipt(im)
        self.assertFalse(res["is_valid"])
        _assert_all_ascii(self, res["reason"], "cyber_background rejection")

    def test_synthetic_negatives_rejected(self) -> None:
        negatives = {}
        negatives["solid_white"] = Image.new("RGB", (800, 1600), (255, 255, 255))
        negatives["solid_black"] = Image.new("RGB", (800, 1600), (0, 0, 0))
        negatives["solid_blue"] = Image.new("RGB", (800, 1600), (0, 125, 254))

        blank_card = Image.new("RGB", (800, 1600), (0, 125, 254))
        ImageDraw.Draw(blank_card).rectangle([50, 120, 750, 1300], fill=(255, 255, 255))
        negatives["blank_blue_card"] = blank_card

        landscape = Image.new("RGB", (1200, 800), (135, 206, 235))
        ImageDraw.Draw(landscape).rectangle([0, 450, 1200, 800], fill=(34, 139, 34))
        negatives["landscape"] = landscape

        dark_ss = Image.new("RGB", (828, 1608), (18, 22, 30))
        d = ImageDraw.Draw(dark_ss)
        d.rectangle([0, 0, 828, 70], fill=(5, 5, 5))
        d.rectangle([0, 1520, 828, 1608], fill=(5, 5, 5))
        d.rectangle([60, 200, 768, 1200], fill=(40, 48, 60))
        negatives["dark_screenshot"] = dark_ss

        with Image.open(os.path.join(SYS_DIR, "webapp", "samples", "authentic.jpg")) as src:
            gc_bars = src.convert("RGB").copy()
        d2 = ImageDraw.Draw(gc_bars)
        d2.rectangle([0, 0, gc_bars.width, 75], fill=(0, 0, 0))
        d2.rectangle([0, gc_bars.height - 85, gc_bars.width, gc_bars.height], fill=(0, 0, 0))
        negatives["gcash_screenshot_black_bars"] = gc_bars

        maya = Image.new("RGB", (828, 1608), (0, 179, 89))
        dm = ImageDraw.Draw(maya)
        dm.rectangle([45, 160, 783, 1300], fill=(255, 255, 255))
        dm.rectangle([120, 300, 700, 340], fill=(20, 20, 20))
        negatives["maya_green"] = maya

        spay = Image.new("RGB", (828, 1608), (238, 77, 45))
        ds = ImageDraw.Draw(spay)
        ds.rectangle([45, 160, 783, 1300], fill=(255, 255, 255))
        ds.rectangle([120, 300, 700, 340], fill=(30, 30, 30))
        negatives["shopeepay_orange"] = spay

        sky_snow = Image.new("RGB", (800, 1600), (245, 248, 255))
        ImageDraw.Draw(sky_snow).rectangle([0, 0, 800, 500], fill=(30, 120, 230))
        negatives["blue_sky_white_bottom"] = sky_snow

        negatives["tiny_thumb"] = Image.new("RGB", (100, 194), (0, 125, 254))

        rng = np.random.default_rng(7)
        negatives["random_noise"] = Image.fromarray(
            rng.integers(0, 256, (1200, 600, 3), dtype=np.uint8)
        )

        for name, img in negatives.items():
            res = validate_gcash_receipt(img)
            self.assertFalse(
                res["is_valid"],
                f"Expected REJECT for negative '{name}', but got PASS: {res['checks']}",
            )
            _assert_all_ascii(self, res["reason"], f"rejection reason for {name}")


class TestReportGenerator(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        metrics_path = os.path.join(SYS_DIR, "models", "evaluation_metrics.json")
        with open(metrics_path, "r", encoding="utf-8") as f:
            cls.metrics = json.load(f)

    def test_sop2_exact_section_2_8_math(self) -> None:
        sop2 = compute_sop2_metrics(self.metrics)
        expected_keys = [
            "Basic_CNN",
            "MobileNetV2",
            "ResNet50",
            "Basic_CNN_Compressed",
            "MobileNetV2_Compressed",
            "ResNet50_Compressed",
        ]
        for key in expected_keys:
            self.assertIn(key, sop2)
            runs = self.metrics[key]["seed_runs"]
            ed_accs = [
                (r["edited_tp"] + r["tn"]) / (r["edited_tp"] + r["tn"] + r["fp"] + r["edited_fn"])
                for r in runs
            ]
            gen_accs = [
                (r["gen_tp"] + r["tn"]) / (r["gen_tp"] + r["tn"] + r["fp"] + r["gen_fn"])
                for r in runs
            ]
            self.assertAlmostEqual(sop2[key]["edited_accuracy_mean"], float(np.mean(ed_accs)), places=4)
            self.assertAlmostEqual(sop2[key]["edited_accuracy_std"], float(np.std(ed_accs, ddof=0)), places=4)
            self.assertAlmostEqual(sop2[key]["generated_accuracy_mean"], float(np.mean(gen_accs)), places=4)
            self.assertAlmostEqual(sop2[key]["generated_accuracy_std"], float(np.std(gen_accs, ddof=0)), places=4)
            self.assertAlmostEqual(
                sop2[key]["edited_recall_mean"], self.metrics[key]["edited_recall"], places=4
            )
            self.assertAlmostEqual(
                sop2[key]["generated_recall_mean"], self.metrics[key]["generated_recall"], places=4
            )

    def test_sop_comparison_pdf_valid_ordered_and_ascii(self) -> None:
        pdf_bytes = generate_sop_comparison_pdf(
            self.metrics,
            model_info={"recommended_model": "Basic CNN", "test_size": 225, "n_seeds": 5},
        )
        self.assertTrue(pdf_bytes.startswith(b"%PDF"))
        reader = PdfReader(io.BytesIO(pdf_bytes))
        self.assertGreaterEqual(len(reader.pages), 2)

        full_text = "\n".join((page.extract_text() or "") for page in reader.pages)
        _assert_all_ascii(self, full_text, "SOP comparison PDF extracted text")

        # Verify strict SOP 1 -> SOP 2 -> SOP 3 -> SOP 4 -> SOP 5 ordering of section headers
        positions = []
        for label in [
            "How accurate is each model?",
            "Edited vs. generated receipts",
            "How fast and light is each model?",
            "Does Messenger compression change the results?",
            "Overall score and recommended model",
        ]:
            idx = full_text.find(label)
            self.assertNotEqual(idx, -1, f"Missing section header '{label}' in PDF")
            positions.append(idx)
        self.assertEqual(positions, sorted(positions), f"SOP sections out of order: {positions}")
        self.assertNotIn("Fake", full_text)
        self.assertIn("Basic CNN", full_text)
        self.assertIn("100.0%", full_text)

    def test_sop_comparison_csv(self) -> None:
        csv_text = generate_sop_comparison_csv(self.metrics)
        _assert_all_ascii(self, csv_text, "SOP comparison CSV")
        rows = list(csv.DictReader(io.StringIO(csv_text)))
        self.assertEqual(len(rows), 6)
        self.assertIn("sop2_edited_accuracy_mean", rows[0])
        self.assertIn("sop2_generated_accuracy_mean", rows[0])
        bc_std = [r for r in rows if r["model_key"] == "Basic_CNN"][0]
        self.assertEqual(bc_std["composite_score_pct"], "100.0")

    def test_batch_analysis_pdf_and_unicode_sanitization(self) -> None:
        rows = [
            {
                "filename": "authentic.jpg",
                "is_valid": True,
                "verdict": "Authentic",
                "confidence": 0.9998,
                "latency_ms": 48.2,
                "reason": "Consistent ELA residuals (PHP 170.00 sample).",
            },
            {
                "filename": "edited.jpg",
                "is_valid": True,
                "verdict": "Forged",
                "confidence": 0.9999,
                "latency_ms": 51.4,
                "reason": "Amount region anomaly \u20b15,000 \u2014 flagged.",
            },
            {
                "filename": "cyber_background.jpg",
                "is_valid": False,
                "verdict": "Rejected",
                "confidence": None,
                "latency_ms": None,
                "reason": "Non-GCash dark landscape \u2014 CNN suppressed.",
            },
        ]
        pdf_bytes = generate_batch_analysis_pdf(rows)
        self.assertTrue(pdf_bytes.startswith(b"%PDF"))
        reader = PdfReader(io.BytesIO(pdf_bytes))
        self.assertGreaterEqual(len(reader.pages), 1)
        full_text = "\n".join((page.extract_text() or "") for page in reader.pages)
        _assert_all_ascii(self, full_text, "Batch analysis PDF extracted text")
        self.assertIn("authentic.jpg", full_text)
        self.assertIn("edited.jpg", full_text)
        self.assertIn("cyber_background.jpg", full_text)
        self.assertIn("PHP 5,000", full_text)


class TestTFLiteParity(unittest.TestCase):
    def test_tflite_model_exists_and_matches_keras(self) -> None:
        import tensorflow as tf

        keras_path = os.path.join(SYS_DIR, "models", "basic_cnn.keras")
        tflite_path = os.path.join(SYS_DIR, "models", "basic_cnn.tflite")
        self.assertTrue(os.path.isfile(tflite_path), f"Missing TFLite file: {tflite_path}")
        size_bytes = os.path.getsize(tflite_path)
        self.assertGreater(size_bytes, 1_000_000, f"TFLite file unexpectedly small: {size_bytes}")

        keras_model = tf.keras.models.load_model(keras_path, compile=False)
        interpreter = tf.lite.Interpreter(model_path=tflite_path)
        interpreter.allocate_tensors()
        in_d = interpreter.get_input_details()[0]
        out_d = interpreter.get_output_details()[0]

        self.assertEqual(list(in_d["shape"]), [1, 224, 224, 3])
        self.assertEqual(list(out_d["shape"]), [1, 1])

        expected_verdicts = {
            "authentic.jpg": "Authentic",
            "edited.jpg": "Forged",
            "generated.jpg": "Forged",
        }
        for fname, expected in expected_verdicts.items():
            fpath = os.path.join(SYS_DIR, "webapp", "samples", fname)
            with Image.open(fpath) as im:
                rgb = im.convert("RGB")
                v_res = validate_gcash_receipt(rgb)
                self.assertTrue(v_res["is_valid"], f"Validator rejected {fname}: {v_res['reason']}")
                ela = compute_ela(rgb, quality=90, scale=15.0)
                arr = convert_ela_to_array(ela, target_size=(224, 224))
            x = np.expand_dims(arr.astype(np.float32), axis=0)
            k_prob = float(np.asarray(keras_model(x, training=False)).reshape(-1)[0])
            interpreter.set_tensor(in_d["index"], x.astype(in_d["dtype"]))
            interpreter.invoke()
            t_prob = float(np.asarray(interpreter.get_tensor(out_d["index"])).reshape(-1)[0])

            self.assertTrue(np.isfinite(t_prob), f"Non-finite TFLite output on {fname}")
            delta = abs(t_prob - k_prob)
            self.assertLess(
                delta,
                0.01,
                f"Parity failed on {fname}: Keras={k_prob:.6f}, TFLite={t_prob:.6f}, delta={delta:.6f}",
            )
            k_verdict = "Forged" if k_prob >= 0.5 else "Authentic"
            t_verdict = "Forged" if t_prob >= 0.5 else "Authentic"
            self.assertEqual(k_verdict, expected, f"Keras verdict mismatch on {fname}: {k_prob:.6f}")
            self.assertEqual(t_verdict, expected, f"TFLite verdict mismatch on {fname}: {t_prob:.6f}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
