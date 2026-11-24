"""Item (x) / dead0 census: rebuild ALL 86 finds from the frozen
finds86.json parameters (independent of regeneration), verify the
79/86 zero-term-sharing, 7/86 nonzero-only, 0-both counts, and go one
level deeper than the frozen census: for every comp that shares the
constant-zero term, classify HOW its term is 0 at an exact witness
point: both-outer-dead (u <= 0 both) vs live-cancellation (u = b2
constant, all-inner-dead parent) vs other. Also record outw.b2."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from fractions import Fraction as F
from collections import defaultdict

fd27 = load_machinery()
rp = fd27.rp; reps = fd27.reps
rows = json.load(open(os.path.join(EXPDIR, "finds86.json")))

def mknet(r):
    W1 = [[F(x) for x in row] for row in r["W1"]]
    b1 = [F(x) for x in r["b1"]]
    W2 = [[F(x) for x in row] for row in r["W2"]]
    b2 = [F(x) for x in r["b2"]]
    ow = [F(x) for x in r["outw"]]
    return rp.Net([2,2,2,1], [(W1,b1),(W2,b2),([ow],[F(0)])]), b2, ow

stats = defaultdict(int)
pairtypes = defaultdict(int)
det_rows = []
for r in rows:
    net, b2, ow = mknet(r)
    region = reps.build(net)["region"]
    terms = region["terms"]
    assert region["pieces"] == r["pieces"], (r["idx"], "pieces mismatch")
    assert len(set(map(tuple, terms))) == r["terms"], (r["idx"], "terms mismatch")
    bt = defaultdict(list)
    for i, t in enumerate(terms):
        bt[tuple(t)].append(i)
    zs = nz = 0
    for t, comps in bt.items():
        if len(comps) < 2: continue
        is0 = (t[0][0] == 0 and t[0][1] == 0 and t[1] == 0)
        if is0:
            zs += 1
            kinds = []
            for ci in comps:
                w = comp_witness(region, ci, net)
                assert w is not None, (r["idx"], ci, "no witness")
                pre, f = forward(net, w)
                (z, u) = pre
                if u[0] <= 0 and u[1] <= 0:
                    k = "dead"
                elif tuple(u) == tuple(b2):
                    k = "live-cancel(u=b2)"
                else:
                    k = "live-other(%s,%s)" % (u[0], u[1])
                kinds.append(k)
                assert f == 0, (r["idx"], ci, f)
            for a in kinds: stats[a] += 1
            pairtypes[tuple(sorted(kinds))] += 1
            det_rows.append({"idx": r["idx"], "comps": comps, "kinds": kinds,
                             "outw_dot_b2": str(ow[0]*b2[0] + ow[1]*b2[1])})
        else:
            nz += 1
    stats["FIND_zero_shared"] += (zs > 0)
    stats["FIND_nonzero_shared"] += (nz > 0)
    stats["FIND_both"] += (zs > 0 and nz > 0)
    ob = ow[0]*b2[0] + ow[1]*b2[1]
    stats["FIND_outw_dot_b2_zero"] += (ob == 0)
    if zs > 0:
        stats["zero_shared_with_ob0"] += (ob == 0)

print("finds: %d" % len(rows))
print("with zero-term sharing : %d   (frozen census: 79)" % stats["FIND_zero_shared"])
print("with nonzero-term only : %d   (frozen census: 7)" % stats["FIND_nonzero_shared"])
print("both                   : %d   (frozen census: 0)" % stats["FIND_both"])
print("finds with outw.b2==0  : %d" % stats["FIND_outw_dot_b2_zero"])
print("zero-term-sharing finds that also have outw.b2==0: %d"
      % stats["zero_shared_with_ob0"])
print("\nzero-sharing comp kinds (per comp):", dict(stats) if False else "")
for k in ("dead", "live-cancel(u=b2)"):
    print("  %-20s %d comps" % (k, stats[k]))
others = {k: v for k, v in stats.items() if k.startswith("live-other")}
print("  live-other:", others)
print("\nzero-sharing comp-PAIR types:")
for k, v in sorted(pairtypes.items()):
    print("  %-55s %d finds" % (str(k), v))
json.dump(det_rows, open("s5_det.json", "w"))
print("saved s5_det.json")
