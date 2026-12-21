"""Local check: train the Basic CNN on the repo data with the new edited forgeries,
split by source receipt, and compare with the shipped models on the same test set."""
import glob, io, json, os, random, sys, collections
import numpy as np
REPO = "C:/Users/USER/Desktop/THESIS/thesis-system"
S = "C:/Users/USER/AppData/Local/Temp/claude/s/532473867157/scratchpad"
sys.path.insert(0, REPO)
from PIL import Image
from preprocessing.ela import compute_ela, convert_ela_to_array
from preprocessing.receipt_validator import validate_gcash_receipt
import tensorflow as tf
from tensorflow.keras import layers, models

SEED = 42
random.seed(SEED); np.random.seed(SEED); tf.keras.utils.set_random_seed(SEED)
ds = f"{REPO}/dataset"
recs = []
for p in sorted(glob.glob(f"{ds}/authentic/compressed/*.jpg")):
    if "_aug" in p: continue
    recs.append(dict(path=p, label=0, cat="authentic", group=os.path.splitext(os.path.basename(p))[0]))
for p in sorted(glob.glob(f"{ds}/authentic/resaved/*.jpg")):
    recs.append(dict(path=p, label=0, cat="authentic_resaved", group=os.path.basename(p).rsplit("_", 1)[0]))
for cat in ["amount_alteration", "name_modification", "ref_fabrication"]:
    for p in sorted(glob.glob(f"{ds}/forged/compressed/{cat}/*.jpg")):
        stem = os.path.basename(p).split("_", 1)[1].rsplit("_", 1)[0]
        recs.append(dict(path=p, label=1, cat=cat, group=stem))
for p in sorted(glob.glob(f"{ds}/forged/compressed/ai_diffusion_generated/*.*")):
    if p.lower().endswith((".jpg", ".png")):
        recs.append(dict(path=p, label=1, cat="ai_diffusion_generated", group="ai_" + os.path.basename(p)))

def ela(im): return (convert_ela_to_array(compute_ela(im.convert("RGB"))) * 255).round().astype(np.uint8)
keep = []
for r in recs:
    im = Image.open(r["path"]).convert("RGB")
    if not validate_gcash_receipt(im)["is_valid"]: continue
    r["ela"] = ela(im); keep.append(r)
recs = keep
print("records", collections.Counter(r["cat"] for r in recs))

groups = sorted({r["group"] for r in recs}); random.shuffle(groups)
n = len(groups); test_g = set(groups[: int(n * .2)]); val_g = set(groups[int(n * .2): int(n * .35)])
split = lambda r: "test" if r["group"] in test_g else "val" if r["group"] in val_g else "train"
tr = [r for r in recs if split(r) == "train"]; va = [r for r in recs if split(r) == "val"]; te = [r for r in recs if split(r) == "test"]
print({k: len(v) for k, v in dict(train=tr, val=va, test=te).items()})

rng = random.Random(SEED)
def degrade(im):
    w, h = im.size; s = rng.uniform(.45, 1.0)
    im = im.resize((max(64, int(w * s)), max(64, int(h * s))), Image.Resampling.BILINEAR)
    b = io.BytesIO(); im.save(b, "JPEG", quality=rng.randint(55, 95)); b.seek(0)
    return Image.open(b).convert("RGB")
Xtr, ytr = [r["ela"] for r in tr], [r["label"] for r in tr]
for r in tr:
    im = Image.open(r["path"]).convert("RGB")
    for _ in range(2):
        Xtr.append(ela(degrade(im))); ytr.append(r["label"])
Xtr = np.stack(Xtr); ytr = np.array(ytr, np.float32)
Xva = np.stack([r["ela"] for r in va]); yva = np.array([r["label"] for r in va], np.float32)

def dsf(X, y, train):
    d = tf.data.Dataset.from_tensor_slices((X, y))
    if train: d = d.shuffle(len(X), seed=SEED)
    d = d.map(lambda x, t: (tf.cast(x, tf.float32) / 255., t))
    if train: d = d.map(lambda x, t: (tf.image.random_flip_left_right(x), t))
    return d.batch(32).prefetch(2)
m = models.Sequential([layers.Input((224, 224, 3)),
    layers.Conv2D(32, 3, activation="relu"), layers.MaxPooling2D(),
    layers.Conv2D(64, 3, activation="relu"), layers.MaxPooling2D(),
    layers.Conv2D(128, 3, activation="relu"), layers.MaxPooling2D(),
    layers.Flatten(), layers.Dense(128, activation="relu"), layers.Dropout(.5), layers.Dense(1, activation="sigmoid")])
m.compile(tf.keras.optimizers.Adam(1e-3), "binary_crossentropy", metrics=["accuracy", tf.keras.metrics.AUC(name="auc")])
pos = ytr.mean(); cw = {0: .5 / (1 - pos), 1: .5 / pos}
m.fit(dsf(Xtr, ytr, True), validation_data=dsf(Xva, yva, False), epochs=25, class_weight=cw, verbose=2,
      callbacks=[tf.keras.callbacks.EarlyStopping(monitor="val_auc", mode="max", patience=5, restore_best_weights=True),
                 tf.keras.callbacks.ReduceLROnPlateau(monitor="val_loss", factor=.5, patience=2, min_lr=1e-5)])
m.save(f"{S}/local_model2.keras")

def tfl_pred(path, X):
    it = tf.lite.Interpreter(model_path=path); it.allocate_tensors()
    i, o = it.get_input_details()[0]["index"], it.get_output_details()[0]["index"]; out = []
    for x in X:
        it.set_tensor(i, (x[None].astype(np.float32) / 255.)); it.invoke(); out.append(float(it.get_tensor(o).ravel()[0]))
    return np.array(out)
Xte = np.stack([r["ela"] for r in te]); cats = np.array([r["cat"] for r in te]); yte = np.array([r["label"] for r in te])
res = {"local retrain": m.predict(Xte.astype(np.float32) / 255., verbose=0).ravel(),
       "v1.1.0 app": tfl_pred(f"{S}/basic_cnn_NEW.tflite", Xte),
       "v1.0.0 app": tfl_pred(f"{S}/basic_cnn_OLD_backup.tflite", Xte)}
report = {}
for k, p in res.items():
    pr = (p >= .5).astype(int)
    row = {"accuracy": float((pr == yte).mean())}
    for c in sorted(set(cats)):
        mk = cats == c; row[c] = f"{int((pr[mk] == yte[mk]).sum())}/{int(mk.sum())}"
    report[k] = row; print(k, row)
json.dump(report, open(f"{S}/local_report2.json", "w"), indent=1)
