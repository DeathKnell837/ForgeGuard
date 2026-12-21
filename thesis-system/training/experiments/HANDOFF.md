# Where the model work stands (Dec 21, 2026)

## Done, not committed
- dataset/build_edited_forgeries.py: careful edited forgeries (168 each amount/name/ref) replace the sloppy
  Antigravity folders; also writes authentic/resaved/ (84 unedited re-saved copies, label authentic).
- training/ForgeGuard_Retrain_AI_Colab.ipynb: reads authentic/resaved, skips template folders, splits by source receipt.
- App: forensics/ForgeryReasons.kt (+ test), reason line on the forged result screen. Tests pass.

## Key finding
Whole-receipt Basic CNN (224x224) can't see careful edits: v1.1.0 catches 0/90 new edits; a retrain mostly
learns "saved one more time" (flags 58/111 real receipts after one plain re-save). Don't ship that.

## In progress
experiments/strip_train.py: Basic CNN on full-detail ELA strips (48x768), one per text line, labelled per line.
Run: python strip_train.py (paths at top). Check the last two printed lines:
- TEST per receipt correct per category + whether the reason names the edited line
- real receipts flagged after re-save (must be low)
If good: export TFLite, add to app next to basic_cnn.tflite (forged if either says so; reason = top strip),
port strip extraction to Kotlin (ForgeryReasons.findFieldLines already finds the lines), add strip training to
the Colab notebook, bump to 1.2.0, build, commit, push, release.

basic_cnn_v1.0.0.tflite = original model (models are git-ignored).

## Update (strip model)
- strip_train.py run 1: catches 90/90 edits, 13/13 AI fakes, reason right 88/90, re-save shortcut gone
  (real receipts flagged 17/111 as-is, 18/111 re-saved) - but 17/111 false alarms, mostly 2048-tall screenshots.
- Colab notebook now has cells 11-15: app-identical strip cutting, strip training, combined report, strip_cnn.tflite export.
- App wired (not committed): StripClassifier.kt (optional asset strip_cnn.tflite), ForgeryReasons.cutStrips,
  AnalyzeViewModel combines both models; reason = top strip. All 36 unit tests pass.
- strip_train2.py: retrain with the notebook's strips + extra authentic augmentation, threshold sweep, exports strip_cnn.tflite.
  Next: pick threshold (STRIP threshold const in AnalyzeViewModel), copy strip_cnn.tflite to app assets, bump 1.2.0, build.
