<div align="center">

<img src="screenshots/forgeguard-icon.png" width="96" alt="ForgeGuard icon">

# ForgeGuard

**Check if a GCash receipt is real or forged, right on your phone.**

[![Live web app](https://img.shields.io/badge/Live_web_app-forgeguard.streamlit.app-2B64F2?style=for-the-badge&logo=streamlit&logoColor=white)](https://forgeguard.streamlit.app/)
[![Android](https://img.shields.io/badge/Android-Offline_APK-3DDC97?style=for-the-badge&logo=android&logoColor=white)](#android-app)
[![Thesis](https://img.shields.io/badge/NDMC_BSCS-Thesis_2026--2027-7C5CFF?style=for-the-badge)](#the-research)
[![Open In Colab](https://img.shields.io/badge/Retrain_model-Open_in_Colab-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/DeathKnell837/ForgeGuard/blob/main/thesis-system/training/ForgeGuard_Retrain_AI_Colab.ipynb)

</div>

ForgeGuard is the system behind our BSCS thesis, **"Receipt or Deceit: A Cross-Architecture Analysis of Convolutional Neural Network Models in Detecting Forged Digital Transaction Receipts"** (Notre Dame of Midsayap College, CITE). It looks at a downloaded GCash receipt, runs Error Level Analysis (ELA) and a trained CNN on it, and tells the person at the counter whether the receipt looks authentic or likely forged, before they release any items.

<div align="center">
<img src="screenshots/forgeguard-mobile-screens.png" width="760" alt="ForgeGuard Android app screens">
</div>

## What it does

- **Checks 1 to 10 receipts at once** and gives each one a clear verdict: *Looks authentic*, *Likely forged*, or *Not a GCash receipt*.
- **Rejects the wrong input first.** A validator blocks screenshots and non-GCash images before the model ever runs.
- **Shows its evidence.** A compare slider puts the original receipt next to the ELA scan and the highlight heatmap.
- **Stays private.** The Android app runs fully offline with no internet permission and no database. Receipts live in memory only and disappear when you clear them or close the app.

## Two ways to use it

| | Web app | Android app |
|:--|:--|:--|
| Where | [forgeguard.streamlit.app](https://forgeguard.streamlit.app/) | APK, installed on the phone |
| Models | Basic CNN, MobileNetV2, ResNet50 (side by side) | Basic CNN only (the winning model, as TFLite) |
| Internet | Needed | Not needed |
| Best for | Panel demos and the model comparison (SOP 1 to 5) | Real use at a store counter |

## The research

We compared three CNN architectures on the same 224×224 ELA input, under **Standard** (downloaded receipt) and **Compressed** (re-sent through Facebook Messenger) conditions, using 5 fixed seeds on a balanced test set (n = 225 per seed: 112 authentic, 56 edited, 57 generated).

| Model | Condition | Accuracy | Precision | Recall | F1 | Latency | Composite |
|:--|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| **Basic CNN** | Standard | **94.58% ± 0.99** | 100.00% | 89.20% | 94.28% | 52.28 ms | **100.00%** |
| **Basic CNN** | Compressed | **96.36% ± 1.03** | 100.00% | 92.74% | 96.22% | 34.25 ms | **100.00%** |
| MobileNetV2 | Standard | 82.93% ± 1.53 | 94.53% | 70.09% | 80.47% | 56.21 ms | 73.11% |
| MobileNetV2 | Compressed | 89.87% ± 1.33 | 100.00% | 79.82% | 88.76% | 38.48 ms | 72.85% |
| ResNet50 | Standard | 49.78% | 0.00% | 0.00% | 0.00% | 79.11 ms | 0.00% |
| ResNet50 | Compressed | 49.78% | 0.00% | 0.00% | 0.00% | 61.34 ms | 0.00% |

**Finding:** the compact Basic CNN is the most accurate and the fastest, with zero false alarms on authentic receipts, so it is the model shipped in the Android app. The frozen ResNet50 backbone never learned the ELA signal and labelled every receipt as authentic. Full numbers, per-forgery-type results and methodology are in [`thesis-docs/`](thesis-docs/).

## Repository layout

```
THESIS/
├── app.py, streamlit_app.py     Streamlit Cloud entry points (run thesis-system/webapp/app.py)
├── requirements.txt, runtime.txt
├── thesis-system/               The system
│   ├── webapp/                  Streamlit web app
│   ├── android-app/             Kotlin + Jetpack Compose offline app
│   ├── preprocessing/           ELA engine, receipt validator, report generator, TFLite export
│   ├── models/                  Trained .keras models, basic_cnn.tflite, evaluation metrics
│   ├── training/                Training notebooks and train.py (retrain: ForgeGuard_Retrain_AI_Colab.ipynb)
│   ├── evaluate_*.py            5-seed balanced and compressed evaluation
│   ├── dataset/                 Authentic and forged receipt dataset
│   └── tests/                   Python tests
├── thesis-docs/                 The paper
│   ├── manuscript/              Chapters 1 to 3, full manuscript (.docx and .md), proposal
│   ├── defense/                 Defense guide, script and slides
│   ├── diagrams/                System architecture diagrams
│   ├── guidelines/              NDMC and CITE thesis guidelines
│   └── notes/                   Consultation notes, changelogs, planning
├── 01_System_Prototype/         NDMC Section III.1 submission package
└── screenshots/                 Images used in this README
```

## Run it yourself

**Web app**

```bash
pip install -r requirements.txt
streamlit run app.py
```

<a id="android-app"></a>**Android app** (needs Android Studio or the Android SDK, JDK 17)

```bash
cd thesis-system/android-app
./gradlew testDebugUnitTest     # validator, ELA and screenshot tests
./gradlew assembleRelease       # signed APK in app/build/outputs/apk/release/
```

Build the APK with the commands above, or grab one from this repo's Releases page when a release is published. The signing keystore is not in this repository.

## Team

| Role | Name |
|:--|:--|
| Researchers | Daniela S. Ungab, Rogie P. Bacanto |
| Thesis adviser | Ms. Doris Ann Mariano |
| School | Notre Dame of Midsayap College, College of Information Technology and Engineering |

ForgeGuard is a decision aid. Always confirm the payment in your own GCash balance before releasing items.
