"""Items (viii)+(x): fresh full re-run of the E-FD-027-d ensemble
(10,000 nets, seed 20261120, values F(next(g)%5-2), zeros allowed).
Independently coded (not the frozen scripts): count nets, skips,
pattern-sharing (two definitions), maximal-piece-sharing finds; then
re-derive the analyze19 stratum classification for the finds and the
dead0 shared-term classification. Skip nets are recorded with their
exception type+message for classification in s3."""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from fractions import Fraction as F
from collections import defaultdict

t0 = time.time()
fd27 = load_machinery()
rp = fd27.rp; reps = fd27.reps
g = lcg(20261120)

def prop(r1, r2):
    return r1[0]*r2[1] - r1[1]*r2[0] == 0

n = 0
skips = []           # (idx, params, exc_type, msg)
finds = []           # rows incl. classification
patA = patB = 0
find_idx = []
import time as _t
_t0 = _t.time()
while n < 10000:
    net = small_net(rp, g); n += 1
    if n % 500 == 0:
        print("progress %d (%.0fs)" % (n, _t.time() - _t0), flush=True)
    try:
        region = reps.build(net)["region"]
    except Exception as e:
        (W1, b1), (W2, b2), _ = net.layers
        ow = net.layers[2][0][0]
        skips.append({"idx": n,
                      "params": [[[str(x) for x in r] for r in W1],
                                 [str(x) for x in b1],
                                 [[str(x) for x in r] for r in W2],
                                 [str(x) for x in b2],
                                 [str(x) for x in ow]],
                      "exc": type(e).__name__, "msg": str(e)[:200]})
        continue
    terms = region["terms"]; table = region["table"]
    tvals = [terms[c] for c in table.values()]
    a = len(set(map(tuple, tvals))) < len(table)
    b = len(set(table.values())) < len(table)
    patA += a; patB += b
    if len(set(map(tuple, terms))) < region["pieces"]:
        (W1, b1), (W2, b2), _ = net.layers
        ow = net.layers[2][0][0]
        z = (any(x == 0 for r in W1 for x in r) or
             any(x == 0 for r in W2 for x in r) or
             any(x == 0 for x in ow) or
             any(x == 0 for x in b1) or
             any(x == 0 for x in b2))
        find_idx.append(n)
        # dead0-style shared-term classification (fresh logic)
        bt = defaultdict(list)
        for i, t in enumerate(terms):
            bt[tuple(t)].append(i)
        zs = sum(1 for t, c in bt.items()
                 if len(c) > 1 and t[0][0] == 0 and t[0][1] == 0 and t[1] == 0)
        nzs = sum(1 for t, c in bt.items() if len(c) > 1) - zs
        finds.append({"idx": n, "zero": z,
                      "w1prop": prop(W1[0], W1[1]),
                      "w2prop": prop(W2[0], W2[1]),
                      "b1origin": (b1[0]*W1[0][1] - b1[1]*W1[0][0] == 0) or
                                  (b1[0]*W1[1][1] - b1[1]*W1[1][0] == 0),
                      "outw_dot_b2": str(sum(ow[j]*b2[j] for j in range(2))),
                      "zero_shared": zs, "nonzero_shared": nzs,
                      "pieces": region["pieces"],
                      "nterms": len(set(map(tuple, terms))),
                      "params": [[[str(x) for x in r] for r in W1],
                                 [str(x) for x in b1],
                                 [[str(x) for x in r] for r in W2],
                                 [str(x) for x in b2],
                                 [str(x) for x in ow]]})

print("nets %d | skips %d | pattern-sharing A(term-level) %d | "
      "B(comp-level) %d | maximal-piece-sharing finds %d"
      % (n, len(skips), patA, patB, len(finds)))
nz = [r for r in finds if not r["zero"]]
print("no-zero finds: %d -> %s" % (len(nz), [r["idx"] for r in nz]))
for r in nz:
    print("  #%d w1prop=%s w2prop=%s b1origin=%s outw.b2=%s zero_shared=%d nonzero_shared=%d"
          % (r["idx"], r["w1prop"], r["w2prop"], r["b1origin"],
             r["outw_dot_b2"], r["zero_shared"], r["nonzero_shared"]))
zsc = sum(1 for r in finds if r["zero_shared"] > 0)
nzc = sum(1 for r in finds if r["nonzero_shared"] > 0)
both = sum(1 for r in finds if r["zero_shared"] > 0 and r["nonzero_shared"] > 0)
print("dead0-style: zero-term sharing %d | nonzero-term only %d | both %d"
      % (zsc, nzc, both))
ob0 = sum(1 for r in finds if F(r["outw_dot_b2"]) == 0)
print("finds with outw.b2 == 0: %d/86" % ob0)
print("skip exception types:", {k: sum(1 for s in skips if s["exc"] == k)
                                for k in set(s["exc"] for s in skips)})
json.dump({"finds": finds, "skips": skips}, open("s2_results.json", "w"))
print("elapsed %.0fs; saved s2_results.json" % (time.time() - t0))
