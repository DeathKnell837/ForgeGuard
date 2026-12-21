import sys, glob, json, collections, numpy as np
sys.path.insert(0,"..")
from PIL import Image, ImageChops
import io
def ela_gray(im):
    b=io.BytesIO(); im.save(b,"JPEG",quality=90); b.seek(0)
    d=np.asarray(ImageChops.difference(im,Image.open(b).convert("RGB"))).astype(float)*15
    return np.clip(d,0,255).mean(2)
def runs(on,gap):
    out=[];i=0;n=len(on)
    while i<n:
        if on[i]:
            j=i
            while j<n and on[j]: j+=1
            if out and i-out[-1][1]<gap: out[-1]=(out[-1][0],j)
            else: out.append((i,j))
            i=j
        else: i+=1
    return out
def lines(a):
    h,w,_=a.shape; s=w/828
    white=(a.min(2)>235)
    # card columns: columns that are white in >30% of rows in middle band
    colw=white[int(h*.2):int(h*.5)].mean(0); xs=np.flatnonzero(colw>.3)
    if len(xs)<w*.5: return None
    x0,x1=xs[0]+int(20*s),xs[-1]-int(20*s)
    wr=np.flatnonzero(white[:,x0:x1].mean(1)>.5)
    if not len(wr): return None
    top=wr[0]
    lum=a[...,:3].mean(2); m=lum<165
    rs=[(p,q) for p,q in runs(m[:,x0:x1].sum(1)>1,max(2,int(3*s))) if p>top and 12*s<=q-p<=70*s]
    return rs[:6],(x0,x1)
NAMES=["name","phone","sent_via","amount","total","ref_date"]
def scores(im):
    a=np.asarray(im).astype(int); L=lines(a)
    if not L or len(L[0])<6: return None
    rs,(x0,x1)=L; e=ela_gray(im)
    pad=lambda p,q: (max(0,p-4),q+4)
    v=[]
    for p,q in rs:
        p,q=pad(p,q); band=e[p:q,x0:x1]; v.append(float(np.percentile(band,99)))
    v=np.array(v); med=np.median(v)+1e-6
    return dict(zip(NAMES,(v/med).round(2)))
expect={"amount_alteration":{"amount","total"},"name_modification":{"name","phone"},"ref_fabrication":{"ref_date"}}
for cat,exp in expect.items():
    ps=sorted(glob.glob(f"forged/compressed/{cat}/*.jpg"))[::4]; hit=0;n=0;tops=collections.Counter()
    for p in ps:
        sc=scores(Image.open(p).convert("RGB"))
        if not sc: continue
        n+=1; top=max(sc,key=sc.get); tops[top]+=1; hit+= top in exp
    print(cat,f"top line correct {hit}/{n}",tops.most_common(4))
au=[p for p in glob.glob("authentic/compressed/*.jpg") if "_aug" not in p]
mx=[]
for p in au:
    sc=scores(Image.open(p).convert("RGB"))
    if sc: mx.append(max(sc.values()))
print("authentic max ratio pctiles 50/90/99:",np.percentile(mx,[50,90,99]).round(2))
fm=[]
for p in sorted(glob.glob("forged/compressed/*_*/*.jpg"))[::5]:
    if "template" in p or "ai_" in p: continue
    sc=scores(Image.open(p).convert("RGB"))
    if sc: fm.append(max(sc.values()))
print("forged max ratio pctiles 10/50/90:",np.percentile(fm,[10,50,90]).round(2))
