"""H010 P1/P2 SLICE SMOKE (2026-11-20 evening) — sanctioned
seconds-scale probe per §28/§CPU policy (nice 19; the serial queue
head is the λ73 resume).

PURPOSE (recorded BEFORE the run, per the prereg discipline):
verify the H010 instruments on a 300-net slice of the SAME frozen
E-FD-027-d ensemble (LCG seed 20261120, identical net order, the
FG-P1 convention verbatim — keys identical to fg_p1_entropy.py's):

  P1 (Zipf slice):  func-class frequencies; distinct classes; top
    share; H(func) slice; log2(freq) vs log2(rank) slope over the
    freq>=2 classes (the 1805.08522 Zipf P(r) ~ 1/r predicts slope
    ~ -1).
  P2 PREVIEW (n = top-10 classes only — NO significance claimed):
    bytes_region of one representative per top class; Spearman
    rho(log2 freq, bytes). A preview datum to firm the prereg's
    design (variance of bytes over mass-carrying classes), NOT a
    test of the bridge hypothesis.

HONEST CAVEATS (frozen here): at N = 300 most classes are
singletons (the H007 slice precedent: 238 classes / 295 survivors)
— slice Zipf/preview numbers are PIPELINE DATUMS, not predictions;
the 10k run decides. Skips recorded, never dropped.
"""
import importlib.util, os, json, hashlib, time, math
from fractions import Fraction as F
from collections import Counter

R = "/Users/yannikheizmann/github/research"
HERE = os.path.dirname(os.path.abspath(__file__))

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try: spec.loader.exec_module(mod)
    except SystemExit: pass
    return mod

fd27 = _load("fd27", os.path.join(R, "experiments/exp-027-reduced-wall-dags/run_fd27.py"))
rp = fd27.rp
reps = fd27.reps

def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x
g = lcg(20261120)
def v(): return F(next(g) % 5 - 2)

def sha(obj):
    s = json.dumps(obj, sort_keys=True, default=str)
    return hashlib.sha256(s.encode()).hexdigest()

def H(counter):
    tot = sum(counter.values())
    if tot == 0: return 0.0
    return -sum((c/tot) * math.log2(c/tot) for c in counter.values())

def spearman(xs, ys):
    def ranks(a):
        order = sorted(range(len(a)), key=lambda i: a[i])
        r = [0.0]*len(a); i = 0
        while i < len(order):
            j = i
            while j+1 < len(order) and a[order[j+1]] == a[order[i]]:
                j += 1
            avg = (i + j)/2 + 1
            for k2 in range(i, j+1): r[order[k2]] = avg
            i = j+1
        return r
    rx, ry = ranks(xs), ranks(ys)
    mx, my = sum(rx)/len(rx), sum(ry)/len(ry)
    num = sum((a-mx)*(b-my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a-mx)**2 for a in rx) * sum((b-my)**2 for b in ry))
    return num/den if den else float('nan')

t0 = time.time()
func_c = Counter()          # func_key -> count
rep_bytes = {}              # func_key -> bytes_region of first representative
skips = Counter()
n = 0
while n < 300:
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    n += 1
    net = rp.Net([2, 2, 2, 1], [(W1, b1), (W2, b2), ([outw], [F(0)])])
    try:
        rep = reps.build(net)
    except Exception as e:
        skips[type(e).__name__] += 1
        continue
    fk = sha(rep["region"])
    func_c[fk] += 1
    if fk not in rep_bytes:
        rep_bytes[fk] = rep["region"]["bytes"]

surv = sum(func_c.values())
print("nets %d survivors %d skips %s (%.1fs)"
      % (n, surv, dict(skips), time.time()-t0))
print("distinct classes:", len(func_c))
tops = func_c.most_common()
print("top share:", round(tops[0][1]/surv, 4),
      "| top-10 mass:", round(sum(c for _, c in tops[:10])/surv, 4))
print("H(func) slice:", round(H(func_c), 4))

# P1 Zipf slice: freq>=2 classes only (singletons carry no rank info)
fq = [c for _, c in tops if c >= 2]
print("classes with freq>=2:", len(fq), "freqs:", fq[:20])
if len(fq) >= 3:
    xs = [math.log2(i+1) for i in range(len(fq))]
    ys = [math.log2(c) for c in fq]
    mx, my = sum(xs)/len(xs), sum(ys)/len(ys)
    slope = sum((a-mx)*(b-my) for a, b in zip(xs, ys)) / \
        sum((a-mx)**2 for a in xs)
    print("Zipf slice slope (log2 freq ~ a + b*log2 rank, freq>=2):",
          round(slope, 3))

# P2 preview: top-10 classes, representative bytes
pv = [(fk, c, rep_bytes[fk]) for fk, c in tops[:10]]
print("P2 preview (class, freq, bytes_region):")
for fk, c, by in pv:
    print("   ", fk[:10], c, by)
rh = spearman([math.log2(c) for _, c, _ in pv], [b for _, _, b in pv])
print("P2 preview Spearman(log2 freq, bytes) over top-10:",
      round(rh, 3), "| NOTE: n=10 preview, no significance claimed")
json.dump({"survivors": surv, "skips": dict(skips),
           "distinct": len(func_c),
           "freqs": [[k, c] for k, c in tops],
           "bytes_preview": {k: rep_bytes[k] for k, _ in tops[:10]},
           "seconds": round(time.time()-t0, 1)},
          open(os.path.join(HERE, "smoke-results.json"), "w"), indent=1)
print("-> smoke-results.json written")
