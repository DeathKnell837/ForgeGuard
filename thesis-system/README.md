# ForgeGuard: Cross-Architecture CNN Digital Receipt Forgery Detection System

<div align="center">

[![Live Application](https://img.shields.io/badge/Live_System-forgeguard.streamlit.app-8B5CF6?style=for-the-badge&logo=streamlit)](https://forgeguard.streamlit.app/)
[![Python Version](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python)](https://python.org)
[![TensorFlow Engine](https://img.shields.io/badge/TensorFlow-2.13+-FF6F00?style=for-the-badge&logo=tensorflow)](https://tensorflow.org)
[![Peak Accuracy](https://img.shields.io/badge/Peak_Accuracy-94.58%25-10B981?style=for-the-badge)](https://forgeguard.streamlit.app/)
[![Fastest Latency](https://img.shields.io/badge/Fastest_Latency-34.25ms-06B6D4?style=for-the-badge)](https://forgeguard.streamlit.app/)
[![License](https://img.shields.io/badge/License-Academic_Research-64748B?style=for-the-badge)](LICENSE)

**Receipt or Deceit: A Cross-Architecture Analysis of Convolutional Neural Network Models in Detecting Forged Digital Transaction Receipts**

[Live Web Demo](https://forgeguard.streamlit.app/) &bull; [System Architecture](#system-architecture) &bull; [Empirical Benchmark](#empirical-benchmark-evaluation) &bull; [Dataset](#empirical-dataset-specifications) &bull; [Installation](#quickstart--local-deployment) &bull; [Academic Context](#academic-research-context)

</div>

---

## Overview

**ForgeGuard** is an AI-powered image forensics platform engineered to detect raster tampering, digital amount splicing, font manipulation, and synthetic generation in mobile wallet payment confirmation receipts, focusing specifically on the Philippine **GCash** transaction ecosystem.

Digital receipt fraud exploits the widespread reliance of peer-to-peer online merchants, micro-retailers, and transport operators on electronic payment confirmation slips. Fraudulent actors utilize graphic manipulation tools (such as Photoshop and Canva) or automated receipt generator applications to alter amounts, reference numbers, and recipient details without transferring funds.

ForgeGuard resolves this verification challenge by combining mathematical **Error Level Analysis (ELA)** signal decomposition with a rigorous comparative evaluation of **three distinct Convolutional Neural Network (CNN) architectures** (Basic CNN, MobileNetV2, and ResNet50), delivering millisecond-level verification, authentic inference latency benchmarking, and reproducible empirical evidence.

---

## Core Capabilities & Features

* **Error Level Analysis (ELA) Forensic Pipeline:**
  Re-compresses incoming receipt images at a calibrated JPEG quality factor ($Q = 90$) and amplifies pixel residual discrepancies by a $15.0\times$ difference multiplier, exposing altered or re-saved regions as localized compression variance spikes.
* **Cross-Architecture CNN Evaluation:**
  Evaluates three benchmarked deep learning models in parallel without synthetic score overrides or rule-based bypasses:
  * **Basic CNN (Baseline & SOP 5 Winner):** Custom 3-block convolutional network (~11.2M parameters at 224 x 224 input) achieving **94.58%** standard accuracy (52.28 ms latency) and **96.36%** compressed accuracy (34.25 ms latency), achieving top Section 2.10 Composite Score (100.00%). Exported to standalone TFLite float16 (`basic_cnn.tflite`, 21.31 MB) for the offline Android APK.
  * **MobileNetV2 (Efficient):** Inverted residual depthwise separable CNN (~3.4M parameters) achieving **82.93%** standard accuracy (56.21 ms latency) and **89.87%** compressed accuracy (38.48 ms latency); catches every AI-generated receipt (100.00% recall) while missing many digitally edited ones (39.64% Std / 59.29% Cmp edited recall).
  * **ResNet50 (Deep Residual):** 50-layer deep network (~23.5M parameters, frozen ImageNet base) at 49.78% standard and compressed accuracy (79.11 ms / 61.34 ms latency): labels every receipt Authentic, showing the limits of a frozen deep feature extractor on ELA residuals.
* **Three-Screen Operational Workflow:**
  * **Classify a Receipt:** Preserves the original dark silk prism upload dropzone, blue wave art, minimalist diagonal-arrow sample bars, and ready card, upgraded with a real-time dark-glass live scan viewfinder (four genuine pipeline stages with measured milliseconds and no artificial delays), a draggable before/after `Compare` slider (`Original` vs. `Heatmap` / `ELA Matrix`), **Hard GCash Receipt Rejection Gate** (`receipt_validator.py`) that blocks non-GCash images, phone screenshots, and other wallets *before* any CNN inference, verdict cards, or benchmark logging; **Bulk Upload (1–10 receipts per batch)** with Batch Summary Table, expandable per-receipt inspection panels, and downloadable Batch Report PDF; rich single-receipt Tri-Spectral inspection stage (Original Exhibit, ELA Residual Matrix, Tamper Heatmap Overlay) with 3-model cards and Benchmark Records table.
  * **Model Comparison (SOP 1 -> SOP 5):** Jump-navigated empirical report strictly ordered **SOP 1** (5-seed binary metrics & interactive `Authentic` vs. `Forged` Confusion Matrix) -> **SOP 2** (Section 2.8 Digitally Edited vs. Programmatically Generated subtype accuracy & forged-class recall) -> **SOP 3** (Latency & Peak Memory, H03) -> **SOP 4** (Compression Delta & 3x2 factorial summary, H01/H02/H04) -> **SOP 5** (Weighted Min-Max Composite Score, Basic CNN 100.00% verdict, holdout note & Table 1), plus **Download SOP Report (PDF)** (3-page A4 ReportLab report), **Download Metrics (CSV)**, and **Print View**.
  * **Guide & FAQ:** Research overview, accepted vs. excluded file rationale, ELA/heatmap interpretation notes, image-only screening limits, and expandable merchant FAQs styled in native dark silk glass.
* **Legal & Privacy Transparency:** Footer-accessible **Terms & Conditions / User Agreement** and **Data Privacy Notice (RA 10173)** modal dialogs detailing research purpose, 1-year post-acceptance retention/deletion policy, right to withdraw, session-only inference, and zero GCash server access.
* **Zero-Emoji Dark Silk Prism Glassmorphism Interface:**
  Deep obsidian-blue atmospheric silk prism backdrop (`#091022`), sculptural blue wave art, feathered cyan-violet hairline borders, underline navigation (`Classify a Receipt` | `Model Comparison` | `Guide & FAQ`), the ForgeGuard shield logo (also the browser favicon), inline Lucide-style SVG icons, Plus Jakarta Sans and JetBrains Mono typography, dark-glass `@st.dialog` legal modals, and verified zero horizontal overflow across desktop (`1440px`) and mobile (`375px`).
* **Standalone Offline Android Companion App (`android-app/`):**
  Native Kotlin + Jetpack Compose app (signed release `release/ForgeGuard-Mobile-v1.0-release.apk`, `41,233,028` bytes / `39.32 MB`, R8 minified, `apksigner` v2/v3 verified, RSA 2048) bundling strictly the winning **Basic CNN** (`basic_cnn.tflite`, float16 `22,345,024` bytes uncompressed, `<0.0002` parity delta vs. Keras) with mirrored hard validation thresholds, on-device ELA Q=90 / 15.0x preprocessing, a Dribbble receipt-app-inspired `#0A101F` / `#121B31` dark mobile UI (atmospheric spotlight backdrops, top-lit specular glass cards, canonical `forgeguard_logo.png`, bundled offline `Inter` and `Space Grotesk` `.ttf` fonts, dark edge-to-edge bars, calibrated `#070C18` scanner chamber with serrated paper GCash receipt and cyan-cobalt gradient laser sweep, glowing medallion sample tiles, tall live viewfinder scan chamber with connected 3-stage pipeline rail, digital forensic receipt tickets with perforated cutout notches, halo `104dp` confidence ring, inline `Scan preview` receipt + heatmap thumbnails, left-accented safety callouts, single-row 4-column `Batch summary` strip, thumbnail-badged collapsed rows, floating `64dp` dark-glass bottom navigation capsule, connected Help step rail, grouped FAQ accordion, draggable before/after `Compare` curtain, `>= 48dp` tap targets, reduced-motion animations, zero web assets reused), 1–10 receipt batch picker, zero `INTERNET` permission, zero database, and zero `MobileNetV2`/`ResNet50` weights (`26/26` debug unit & Robolectric UI tests and `14/14` release unit tests passing).

---

## System Architecture

The ForgeGuard system operates across a five-tier forensic pipeline:

```
[Uploaded GCash Receipt (JPG/PNG)]
         │
         ▼
[1. User Interface & Preprocessing Layer]
  • Mode Normalization (RGB)
  • JPEG Re-compression (Q = 90) & Pixel Residual Amplification (15.0x)
  • Preprocessing Resizing (224 x 224 x 3) & Normalization (/ 255.0)
  • Dynamic Input Tensor Adaptation
         │
         ▼
[2. Parallel CNN Inference Engine]
  ├── Basic CNN (~11.2M params, 52.28 ms standard, 34.25 ms compressed)
  ├── MobileNetV2 (~3.4M params, 56.21 ms standard, 38.48 ms compressed)
  └── ResNet50 (~23.5M params, 79.11 ms standard, 61.34 ms compressed)
         │
         ▼
[3. Result Processing & Telemetry Layer]
  • Independent Sigmoid Verdicts (Authentic < 0.50 <= Forged)
  • Probability Confidence Calculation
  • High-Resolution Execution Timer (perf_counter latency in ms)
  • Peak Working Set Memory Load (psutil RSS in MB)
         │
         ▼
[4. Database & Logging Layer]
  • Serialized Model Weights (HDF5 / Keras format)
  • Benchmark Records (Logs and Records): Prediction result, Confidence score,
    Processing time, Memory load, Date and time
         │
         ▼
[5. Presentation Layer (Streamlit)]
  • Synchronized Multi-Model Verdict Cards
  • ELA Exhibit Display & Tri-Spectral Heatmap
  • Full Empirical Benchmark Suite & Section 2.10 Composite Scores
```

---

## Empirical Benchmark Evaluation

> **Input size change (Oct 22, 2026):** the system now uses **224 x 224** ELA inputs, as the approved manuscript specifies, and all three models were retrained at 224. The numbers below are from the 224 models. What changed and why: [docs/CHANGELOG_224.md](../docs/CHANGELOG_224.md).

All architectures were evaluated on the balanced 1:1 empirical test partition ($N = 225$ per seed: 112 Authentic, 56 Digitally Edited, 57 AI-Generated; 5 predetermined seeds: `[42, 101, 202, 303, 404]`) across both Standard and Compressed conditions:

### Standard Evaluation Condition (Uncompressed PNG)
*Partition Size: N = 225 per seed (112 Authentic, 56 Digitally Edited, 57 AI-Generated)*

| Architecture | Condition | Accuracy | Precision | Recall | F1-Score | End-to-End Latency | Peak Memory | Composite Score |
|:---|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Basic CNN** | Standard | **94.58% &plusmn; 0.99%** | **100.00% &plusmn; 0.00%** | **89.20% &plusmn; 1.97%** | **94.28% &plusmn; 1.09%** | **52.28 &plusmn; 0.90 ms** | **1004.9 MB** | **100.00%** |
| **MobileNetV2** | Standard | **82.93% &plusmn; 1.53%** | **94.53% &plusmn; 1.73%** | **70.09% &plusmn; 2.53%** | **80.47% &plusmn; 1.93%** | **56.21 &plusmn; 0.89 ms** | **1010.0 MB** | **73.11%** |
| **ResNet50** | Standard | **49.78% &plusmn; 0.00%** | **0.00% &plusmn; 0.00%** | **0.00% &plusmn; 0.00%** | **0.00% &plusmn; 0.00%** | **79.11 &plusmn; 2.91 ms** | **1017.4 MB** | **0.00%** |

### Compressed Evaluation Condition (Simulated Transmission Compression)
*Partition Size: N = 225 per seed (112 Authentic, 56 Digitally Edited, 57 AI-Generated)*

| Architecture | Condition | Accuracy | Delta | Precision | Recall | F1-Score | End-to-End Latency | Peak Memory | Composite Score |
|:---|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Basic CNN** | Compressed | **96.36% &plusmn; 1.03%** | **+1.78%** | **100.00% &plusmn; 0.00%** | **92.74% &plusmn; 2.05%** | **96.22% &plusmn; 1.10%** | **34.25 &plusmn; 2.38 ms** | **1019.1 MB** | **100.00%** |
| **MobileNetV2** | Compressed | **89.87% &plusmn; 1.33%** | **+6.94%** | **100.00% &plusmn; 0.00%** | **79.82% &plusmn; 2.65%** | **88.76% &plusmn; 1.64%** | **38.48 &plusmn; 1.05 ms** | **1021.0 MB** | **72.85%** |
| **ResNet50** | Compressed | **49.78% &plusmn; 0.00%** | **+0.00%** | **0.00% &plusmn; 0.00%** | **0.00% &plusmn; 0.00%** | **0.00% &plusmn; 0.00%** | **61.34 &plusmn; 1.47 ms** | **1022.1 MB** | **0.00%** |

### SOP 2 Forgery Subtype Accuracy & Recall (Section 2.8, 5-Seed Mean &plusmn; SD)
*Isolates Digitally Edited (n = 56) and Programmatically Generated (n = 57) against Authentic controls (n = 112) per seed (`ddof=0`)*

| Architecture | Condition | Edited Accuracy | Generated Accuracy | Edited Recall | Generated Recall |
|:---|:---|:---:|:---:|:---:|:---:|
| **Basic CNN** | Standard | 92.74% &plusmn; 1.33% | 100.00% &plusmn; 0.00% | 78.21% &plusmn; 3.98% | 100.00% &plusmn; 0.00% |
| **Basic CNN** | Compressed | 95.12% &plusmn; 1.38% | 100.00% &plusmn; 0.00% | 85.36% &plusmn; 4.13% | 100.00% &plusmn; 0.00% |
| **MobileNetV2** | Standard | 77.14% &plusmn; 2.05% | 97.28% &plusmn; 0.89% | 39.64% &plusmn; 5.10% | 100.00% &plusmn; 0.00% |
| **MobileNetV2** | Compressed | 86.43% &plusmn; 1.78% | 100.00% &plusmn; 0.00% | 59.29% &plusmn; 5.35% | 100.00% &plusmn; 0.00% |
| **ResNet50** | Standard | 66.67% &plusmn; 0.00% | 66.27% &plusmn; 0.00% | 0.00% &plusmn; 0.00% | 0.00% &plusmn; 0.00% |
| **ResNet50** | Compressed | 66.67% &plusmn; 0.00% | 66.27% &plusmn; 0.00% | 0.00% &plusmn; 0.00% | 0.00% &plusmn; 0.00% |

> **Key Research Finding (224 x 224 retrain, Oct 22, 2026):** The compact custom Basic CNN had the highest accuracy (94.58% standard, 96.36% compressed) and the lowest end-to-end latency, with zero false alarms (mean FP = 0 of 112 authentic receipts). MobileNetV2 reached 82.93% standard and 89.87% compressed, catching every AI-generated receipt but missing many digitally edited ones (edited recall 39.64% Std / 59.29% Cmp). ResNet50 (frozen ImageNet base) did not learn the ELA signal and labels every receipt Authentic (49.78%). Latencies were measured on the retraining machine (CPU) and are not directly comparable with earlier runs. See [docs/CHANGELOG_224.md](../docs/CHANGELOG_224.md).

---

## Empirical Dataset Specifications

The benchmark dataset consists of a 1:1 balanced distribution of 1,000 base downloadable GCash transaction receipts (and their paired 1,000 Messenger-compressed versions):

```
Empirical Evaluation Dataset (N = 1,000 Base Receipts)
├── Experimental Partition (N = 900 Images)
│   ├── Authentic Receipts (450 Images, 50.0%)
│   └── Forged Receipts (450 Images, 50.0%)
│       ├── Digitally Edited (Photoshop / Pixelmator): 225 Images (25.0%)
│       └── AI Diffusion Generated (Reference-Conditioned): 225 Images (25.0%)
│   ├── Training Split (60%): 540 Images (270 Auth, 135 Edited, 135 Gen)
│   ├── Validation Split (15%): 135 Images (67 Auth, 34 Edited, 34 Gen)
│   └── Testing Split (25%): 225 Images (112 Auth, 56 Edited, 57 Gen)
└── Holdout Evaluation Partition (N = 100 Images)
    ├── Unseen Authentic Receipts: 50 Images
    └── Unseen Third-Party Forgeries (Canva / Web Generators): 50 Images
```

*Scope Delimitation (Section 1.4):* The dataset strictly targets officially downloaded GCash transaction receipts. Screen captures containing operating system status bars, battery indicators, and mobile UI chrome are excluded to ensure controlled forensic evaluation.

---

## Quickstart & Local Deployment

### Prerequisites
* Python 3.10, 3.11, or 3.12
* Git

### 1. Clone Repository
```bash
git clone https://github.com/DeathKnell837/ForgeGuard.git
cd ForgeGuard
```

### 2. Set Up Virtual Environment & Dependencies
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows PowerShell:
.\venv\Scripts\Activate.ps1
# Linux/macOS:
source venv/bin/activate

# Install required dependencies
pip install -r requirements.txt
```

### 3. Launch Local Forensic Webapp
```bash
streamlit run app.py
```
Open your browser and navigate to `http://localhost:8501`.

---

## Project Structure

```
ForgeGuard/
├── app.py                      # Root Streamlit deployment entrypoint
├── premium_css.py              # Responsive fintech light styling system & layout overrides
├── requirements.txt            # System Python dependencies
├── models/                     # Serialized neural network weights & evaluation telemetry
│   ├── basic_cnn.keras         # Serialized Basic CNN model weights (SOP 5 winner)
│   ├── basic_cnn.tflite        # Quantized float16 TFLite model (21.31 MB, Android APK)
│   ├── mobilenetv2.keras       # Serialized MobileNetV2 model weights
│   ├── resnet50.keras          # Serialized ResNet50 model weights
│   └── evaluation_metrics.json # Empirical 5-seed benchmark metrics
├── preprocessing/              # Forensic processing & reporting tools
│   ├── ela.py                  # Error Level Analysis computation engine (Q=90, 15.0x)
│   ├── receipt_validator.py    # Hard GCash receipt input validation gate
│   ├── report_generator.py     # ReportLab A4 SOP 1-5 PDF, Batch PDF & CSV exporter
│   └── export_tflite.py        # Basic CNN Keras-to-TFLite converter & parity verifier
├── tests/                      # Automated unit tests
│   └── test_consultation_upgrades.py # Validator, SOP 2 math, PDF & TFLite parity tests
├── android-app/                # Standalone offline Basic CNN Kotlin + Compose Android app
│   └── release/ForgeGuard-Mobile-v1.0-release.apk # Signed R8 release APK (38.56 MB, Basic CNN only; git-ignored)
├── generator/                  # GCash receipt template synthesis engine
└── dataset/                    # Labeled empirical receipt corpus
    ├── authentic/              # Authentic receipts (highres & compressed)
    └── forged/                 # Stratified forgery attack vectors
```

---

## Academic Research Context

This software system represents the practical implementation and artifact for the undergraduate thesis:

* **Approved Canonical Title:** *Receipt or Deceit: A Cross-Architecture Analysis of Convolutional Neural Network Models in Detecting Forged Digital Transaction Receipts* (ForgeGuard System)
* **Institution:** Notre Dame of Midsayap College (NDMC)
* **College:** College of Information Technology and Engineering (CITE)
* **Program:** Bachelor of Science in Computer Science (BSCS)
* **Researchers:**
  * **Rogie P. Bacanto** (BSCS-4)
  * **Daniela S. Ungab** (BSCS-4)
* **Adviser:** **Ms. Doris Ann Mariano**
* **Live Deployment:** [forgeguard.streamlit.app](https://forgeguard.streamlit.app/)

---

## License

This project is developed for academic research and educational evaluation under Notre Dame of Midsayap College. All rights reserved.
