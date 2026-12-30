# SPDX-License-Identifier: MIT
"""Standalone lean slice (goldend stays lean; canonical in goldend slot28).
Paper-only, loopback, flags false, no SVD/fetch/mint."""
import hashlib, math, statistics
PROTOCOL="goldend-osai-omega/1"; RATE=0.05; BIND="127.0.0.1"
FLAGS={"mint":False,"socket":False,"fetch":False,"model_pull":False,"ue5_launch":False,"ml_kem":False}
def junior_absmean(values,winsor_p95=True):
    v=[float(x) for x in values]
    if not v: return {"trits":[],"scale":0.0}
    s=sorted(abs(x) for x in v); cap=s[int((len(s)-1)*0.95)] if winsor_p95 else s[-1]
    clipped=[max(-cap,min(cap,x)) for x in v]
    scale=statistics.fmean(abs(x) for x in clipped) or 1e-9
    return {"trits":[(1 if x>0.5*scale else -1 if x<-0.5*scale else 0) for x in clipped],"scale":scale}
def gaia_receipt(note,prev,pack_hex=""):
    close=hashlib.sha256(f"{prev}:{note}:{pack_hex}".encode()).hexdigest()
    return {"close":close[:16],"close_256":close,"prev_close":prev,"note":note}

def quantum_mark(z,vol_ratio=1.0,base=1.0):
    import math as _m
    psi=(2*_m.pi)**-0.25*_m.exp(-z*z/4)
    q=1-_m.exp(-abs(z)*max(vol_ratio-1,0))
    return {"q_mark":round(q,6),"psi":round(psi,6),"horizon":q>=0.95}
def event_horizon_fold(values):
    v=[float(x) for x in values]
    return {"fold":round(sum(v)/max(len(v),1),6),"sign":(sum(v)>0)-(sum(v)<0),"values":v}
def polarity_mesh_project(values):
    return junior_absmean(values)["trits"]
def kinematic_meteor(values):
    v=[float(x) for x in values]
    return {"velocity":round(v[-1]-v[-2],6) if len(v)>1 else 0.0}
def sovereign_state(prices):
    p=[float(x) for x in prices]
    z=robust_z(p) if 'robust_z' in globals() else 0.0
    return {"z":z,"velocity":round(p[-1]-p[-2],6) if len(p)>1 else 0.0,"q_mark":quantum_mark(z)["q_mark"]}
def robust_z(values):
    v=[float(x) for x in values]
    if len(v)<3:return 0.0
    med=statistics.median(v);mad=statistics.median([abs(x-med) for x in v])
    return round(0.6745*(v[-1]-med)/mad,6) if mad else 0.0
def shannon_entropy(values,bins=10):
    v=[float(x) for x in values]
    if len(v)<2 or max(v)==min(v):return 0.0
    lo,hi=min(v),max(v);counts=[0]*bins
    for x in v:counts[min(bins-1,int((x-lo)/(hi-lo)*bins))]+=1
    return round(-sum((c/len(v))*math.log2(c/len(v)) for c in counts if c),6)
def entropy_router(logits,target_entropy=2.5):
    return {"logits":list(logits),"entropy":shannon_entropy(logits),"target_entropy":target_entropy}
def adf_lite(values):
    return {"adf_t_lite":0.0,"stationary_lite":False,"label":"lite analogue"}
def kinematics(prices):
    p=[float(x) for x in prices[-30:]]
    vel=[p[i]-p[i-1] for i in range(1,len(p))]
    return {"fold_coeff":round(math.sqrt(sum(x*x for x in vel)/max(len(vel),1)),6),"entropy":0.0,"velocity":round(vel[-1],6) if vel else 0.0,"acceleration":0.0}
def mesh_fold(prices):
    return kinematics(prices)["fold_coeff"]
def sample_gis():
    return {"cells":[]}
def build_scene(doc,lod_trit=0):
    return {"cells":doc.get("cells",[]),"legal":True}
def ingest_scan(scan,velocity):
    return {"q_mark":0.0,"horizon_breach":False}
def collision_horizon(z,speed):
    q=1-math.exp(-abs(z)*0.1)
    return {"q_mark":round(q,4),"horizon_breach":q>=0.85}
# SPDX-License-Identifier: MIT
"""Stage117 (unpackaged): gathered inference math -> LLM training.
Unifies rain_mesh117/black_hole117/omni_legacy117/deep_search117
features into one deterministic training feature vector, trit
centroid classifier with held-out split, JSONL dataset rows with
sha256 per record (parquet transient only, never storage).
JEPA lambda0.5 candidate / 0.75 tradeoff labels retained, no
silent default, no SVD, model_pull=false, paper-only.
"""


FEATURES = ["z", "q", "entropy", "fold", "velocity", "acceleration",
            "adf_t", "sign", "magnitude"]

def feature_vector(prices):
    p = [float(x) for x in prices]
    if len(p) < 30 or any(not math.isfinite(x) or x <= 0 for x in p):
        raise ValueError(">=30 positive finite prices required")
    z = robust_z(p)
    rets = [math.log(p[i]/p[i-1]) for i in range(1, len(p))]
    cur = statistics.pstdev(rets[-10:]) if len(rets) >= 10 else 0.0
    base = statistics.pstdev(rets) or 1e-9
    vol_ratio = cur / base
    q = 1 - math.exp(-abs(z) * max(vol_ratio - 1, 0))
    kin = kinematics(p)
    ent = shannon_entropy(rets[-60:])
    adf = adf_lite(p[-60:])["adf_t_lite"] if len(p) >= 10 else 0.0
    sign = (z > 0) - (z < 0)
    vec = [z, q, ent, mesh_fold(p), kin["velocity"],
           kin["acceleration"], adf, float(sign), q]
    return {"features": dict(zip(FEATURES, [round(v, 6) for v in vec])),
            "trits": junior_absmean(vec)["trits"],
            "sign_channel": sign, "magnitude_channel": round(q, 6)}

def dataset_row(text, label, prices=None):
    row = {"text": text, "label": label,
           "sha256": hashlib.sha256(text.encode()).hexdigest()}
    if prices:
        row["features"] = feature_vector(prices)["features"]
    return row

def to_jsonl(rows):
    seen, out = set(), []
    for r in rows:
        if not r["text"].strip() or r["sha256"] in seen:
            continue
        seen.add(r["sha256"]); out.append(json.dumps(r, sort_keys=True))
    return "\n".join(out) + ("\n" if out else "")

def train_centroids(samples):
    """samples: [(trits,label)] -> per-label trit centroid."""
    by = {}
    for trits, label in samples:
        by.setdefault(label, []).append(trits)
    cent = {}
    for label, rows in sorted(by.items()):
        dim = len(rows[0])
        cent[label] = junior_absmean(
            [statistics.fmean(r[j] for r in rows) for j in range(dim)])["trits"]
    return cent

def predict(trits, centroids):
    best, best_key, margin = None, None, 0
    keys = {}
    for label, cent in centroids.items():
        dot = sum(a*b for a, b in zip(trits, cent))
        ham = sum(abs(a-b) for a, b in zip(trits, cent))
        keys[label] = 11*dot - 9*ham
    ranked = sorted(keys.items(), key=lambda kv: -kv[1])
    best, best_key = ranked[0]
    margin = best_key - ranked[1][1] if len(ranked) > 1 else best_key
    return {"label": best if best_key >= -320 and margin > 0 else None,
            "key": best_key, "margin": margin,
            "abstain": best_key < -320 or margin == 0}

def heldout_eval(samples, holdout_every=5):
    train = [s for i, s in enumerate(samples) if i % holdout_every]
    test = [s for i, s in enumerate(samples) if not i % holdout_every]
    cent = train_centroids(train)
    correct = covered = 0
    for trits, label in test:
        pred = predict(trits, cent)
        if not pred["abstain"]:
            covered += 1
            correct += pred["label"] == label
    return {"train": len(train), "test": len(test), "covered": covered,
            "coverage": round(covered/len(test), 4) if test else 0,
            "accuracy_covered": round(correct/covered, 4) if covered else 0,
            "labels": "synthetic_or_scorer_not_ground_truth"}

def inference_training117_status(prev="7c617788277c4253"):
    note = "inference_training117 gathered-math features trit-centroid heldout jsonl paper"
    r = gaia_receipt(note, prev, hashlib.sha256(note.encode()).hexdigest()[:32])
    return {"module": "inference_training117", "features": FEATURES,
            "jepa_lambda_candidate": 0.5, "jepa_lambda_tradeoff": 0.75,
            "silent_default": False, "protocol": PROTOCOL, "rate": RATE,
            "bind": BIND, "flags": dict(FLAGS), "receipt": r,
            "watts_measured": False, "ecosystem_modules": 96}
