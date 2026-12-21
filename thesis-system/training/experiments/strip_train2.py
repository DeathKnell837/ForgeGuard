"""Line-strip Basic CNN: full-detail ELA strips per receipt text line, labelled per line."""
import glob, io, json, os, random, sys, collections
import numpy as np
REPO = "C:/Users/USER/Desktop/THESIS/thesis-system"
S = "C:/Users/USER/AppData/Local/Temp/claude/s/532473867157/scratchpad"
sys.path.insert(0, REPO)
from PIL import Image, ImageChops, JpegImagePlugin
from preprocessing.receipt_validator import validate_gcash_receipt
import tensorflow as tf
from tensorflow.keras import layers, models
import json as _j
_nb=_j.load(open(REPO+"/training/ForgeGuard_Retrain_AI_Colab.ipynb",encoding="utf-8"))
_cell=[''.join(c["source"]) for c in _nb["cells"] if ''.join(c["source"]).startswith("# 12. Strips")][0]
exec(_cell.split("# Which lines each")[0])

SH, SW = 48, 768
FIELDS = ["name", "phone", "sent_via", "amount", "total", "ref_date"]
EDITED = {"amount": {"amount", "total"}, "name": {"name", "phone"}, "ref": {"ref_date"}}
SEED = 42
random.seed(SEED); np.random.seed(SEED); tf.keras.utils.set_random_seed(SEED)

strips = cut_strips

ds = f"{REPO}/dataset"
man = json.load(open(f"{ds}/forged/compressed/edited_forgeries_manifest.json", encoding="utf-8"))
field_of = {m["filename"]: m["field"] for m in man["samples"]}
recs = []
stem = lambda p: os.path.splitext(os.path.basename(p))[0]
for p in sorted(glob.glob(f"{ds}/authentic/compressed/*.jpg")):
    if "_aug" not in p: recs.append(dict(path=p, label=0, cat="authentic", group=stem(p), edited=set()))
for p in sorted(glob.glob(f"{ds}/authentic/resaved/*.jpg")):
    recs.append(dict(path=p, label=0, cat="authentic_resaved", group=stem(p).rsplit("_", 1)[0], edited=set()))
for cat in ["amount_alteration", "name_modification", "ref_fabrication"]:
    for p in sorted(glob.glob(f"{ds}/forged/compressed/{cat}/*.jpg")):
        recs.append(dict(path=p, label=1, cat=cat, group=stem(p).split("_", 1)[1].rsplit("_", 1)[0],
                         edited=EDITED[field_of[os.path.basename(p)]]))
for p in sorted(glob.glob(f"{ds}/forged/compressed/ai_diffusion_generated/*.*")):
    if p.lower().endswith((".jpg", ".png")):
        recs.append(dict(path=p, label=1, cat="ai_diffusion_generated", group="ai_" + stem(p), edited=set(FIELDS)))

keep = []
for r in recs:
    im = Image.open(r["path"]).convert("RGB")
    if not validate_gcash_receipt(im)["is_valid"]: continue
    st = strips(im)
    if st is None: continue
    r["strips"] = st; keep.append(r)
recs = keep
print("receipts with readable lines:", collections.Counter(r["cat"] for r in recs))

groups = sorted({r["group"] for r in recs}); random.shuffle(groups)
n = len(groups); test_g = set(groups[:int(n * .2)]); val_g = set(groups[int(n * .2):int(n * .35)])
part = lambda r: "test" if r["group"] in test_g else "val" if r["group"] in val_g else "train"
rng = random.Random(SEED)

def degrade(im):
    w, h = im.size; s = rng.uniform(.6, 1.0)
    im = im.resize((max(64, int(w * s)), max(64, int(h * s))), Image.Resampling.BILINEAR)
    b = io.BytesIO(); im.save(b, "JPEG", quality=rng.randint(70, 95)); b.seek(0)
    return Image.open(b).convert("RGB")

def to_xy(rs_, aug=False):
    X, y = [], []
    for r in rs_:
        sets = [r["strips"]]
        if aug:
            for _ in range(2 if r["label"] == 0 else 1):
                st = strips(degrade(Image.open(r["path"]).convert("RGB")))
                if st: sets.append(st)
        for st in sets:
            for f, a in st:
                X.append(a); y.append(1 if f in r["edited"] else 0)
    return np.stack(X), np.array(y, np.float32)

tr = [r for r in recs if part(r) == "train"]; va = [r for r in recs if part(r) == "val"]; te = [r for r in recs if part(r) == "test"]
Xtr, ytr = to_xy(tr, aug=True); Xva, yva = to_xy(va)
print("strips train", Xtr.shape, "forged share", ytr.mean().round(3), "| val", Xva.shape)

def dsf(X, y, train):
    d = tf.data.Dataset.from_tensor_slices((X, y))
    if train: d = d.shuffle(len(X), seed=SEED)
    return d.map(lambda x, t: (tf.cast(x, tf.float32) / 255., t)).batch(64).prefetch(2)

m = models.Sequential([layers.Input((SH, SW, 3)),
    layers.Conv2D(32, 3, activation="relu"), layers.MaxPooling2D(),
    layers.Conv2D(64, 3, activation="relu"), layers.MaxPooling2D(),
    layers.Conv2D(128, 3, activation="relu"), layers.MaxPooling2D(),
    layers.Flatten(), layers.Dense(128, activation="relu"), layers.Dropout(.5), layers.Dense(1, activation="sigmoid")])
m.compile(tf.keras.optimizers.Adam(1e-3), "binary_crossentropy", metrics=["accuracy", tf.keras.metrics.AUC(name="auc")])
pos = ytr.mean(); cw = {0: .5 / (1 - pos), 1: .5 / pos}
m.fit(dsf(Xtr, ytr, True), validation_data=dsf(Xva, yva, False), epochs=25, class_weight=cw, verbose=2,
      callbacks=[tf.keras.callbacks.EarlyStopping(monitor="val_auc", mode="max", patience=5, restore_best_weights=True),
                 tf.keras.callbacks.ReduceLROnPlateau(monitor="val_loss", factor=.5, patience=2, min_lr=1e-5)])
m.save(f"{S}/strip_model2.keras")

def receipt_eval(rs_, thr=.5):
    res = collections.defaultdict(lambda: [0, 0]); right_line = [0, 0]
    for r in rs_:
        X = np.stack([a for _, a in r["strips"]]).astype(np.float32) / 255.
        p = m.predict(X, verbose=0).ravel(); forged = p.max() >= thr
        res[r["cat"]][0] += int(forged == bool(r["label"])); res[r["cat"]][1] += 1
        if forged and r["label"] == 1 and r["cat"] != "ai_diffusion_generated":
            right_line[1] += 1; right_line[0] += r["strips"][int(p.argmax())][0] in r["edited"]
    return {k: f"{a}/{b}" for k, (a, b) in sorted(res.items())}, f"{right_line[0]}/{right_line[1]}"

for thr in (.5,.7,.8,.9,.95):
    print("thr", thr, receipt_eval(te, thr))
acc, rl = receipt_eval(te)
print("TEST per receipt (correct):", acc, "| reason names the edited line:", rl)
# Re-save check on every real receipt: as-is, and re-saved with its own settings
n = f0 = f1 = f2 = 0
for p in sorted(glob.glob(f"{ds}/authentic/compressed/*.jpg")):
    if "_aug" in p: continue
    src = Image.open(p); im = src.convert("RGB")
    if not validate_gcash_receipt(im)["is_valid"]: continue
    b = io.BytesIO(); im.save(b, "JPEG", qtables=src.quantization, subsampling=max(0, JpegImagePlugin.get_sampling(src))); b.seek(0)
    b2 = io.BytesIO(); im.save(b2, "JPEG", quality=85); b2.seek(0)
    vals = []
    for x in (im, Image.open(b).convert("RGB"), Image.open(b2).convert("RGB")):
        st = strips(x)
        vals.append(False if st is None else m.predict(np.stack([a for _, a in st]).astype(np.float32) / 255., verbose=0).max() >= .5)
    n += 1; f0 += vals[0]; f1 += vals[1]; f2 += vals[2]
print(f"real receipts flagged: as-is {f0}/{n}, re-saved same settings {f1}/{n}, re-saved q85 {f2}/{n}")

sc=[]
for p in sorted(glob.glob(f"{ds}/authentic/compressed/*.jpg")):
    if "_aug" in p: continue
    im = Image.open(p).convert("RGB")
    if not validate_gcash_receipt(im)["is_valid"]: continue
    st = strips(im)
    if st: sc.append(m.predict(np.stack([a for _, a in st]).astype(np.float32) / 255., verbose=0).max())
sc=np.array(sc)
for t in (.5,.7,.8,.9,.95): print("all real receipts flagged at", t, int((sc>=t).sum()), "/", len(sc))
conv = tf.lite.TFLiteConverter.from_keras_model(m); conv.optimizations=[tf.lite.Optimize.DEFAULT]; conv.target_spec.supported_types=[tf.float16]
open(f"{S}/strip_cnn.tflite","wb").write(conv.convert()); print("EXPORTED")
