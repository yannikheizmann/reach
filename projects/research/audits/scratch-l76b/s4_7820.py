"""Item (x) adjudication of find #7820 + causality probes for the other
no-zero strata (w1prop #729, w2prop #8608, b1origin #1074).
Extended falsification family: perturb EVERY parameter of #7820; the
outw.b2 stratum hypothesis predicts sharing dies exactly when
outw.b2 != 0 after the perturbation."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from fractions import Fraction as F

fd27 = load_machinery()
rp = fd27.rp; reps = fd27.reps

def net_of(W1, b1, W2, b2, ow):
    return rp.Net([2,2,2,1],
                  [([[F(x) for x in r] for r in W1], [F(x) for x in b1]),
                   ([[F(x) for x in r] for r in W2], [F(x) for x in b2]),
                   ([[F(x) for x in ow]], [F(0)])])

def classify(net):
    """Return (pieces, nterms, shared_terms, outw.b2)."""
    (W1, b1), (W2, b2), _ = net.layers
    ow = net.layers[2][0][0]
    region = reps.build(net)["region"]
    terms = region["terms"]
    sh = shared_terms(region)
    ob = ow[0]*b2[0] + ow[1]*b2[1]
    return region["pieces"], len(set(map(tuple, terms))), \
        [term_str(t) for t in sh], ob

# ---------------- find #7820 ----------------
W1 = [[2, 2], [-1, -2]]; b1 = [1, -1]
W2 = [[-1, -2], [1, -1]]; b2 = [1, 2]; ow = [-2, 1]
net = net_of(W1, b1, W2, b2, ow)
print("#7820 BASE:", classify(net))
print("same-row check: W2[0] == W1[1] ==", W2[0] == W1[1])
region = reps.build(net)["region"]
pre, f = None, None
for ci in (0, 5):
    w = comp_witness(region, ci, net)
    pre, f = forward(net, w)
    print("  comp %d witness %s: z=%s u=%s f=%s"
          % (ci, (str(w[0]), str(w[1])),
             [str(v) for v in pre[0]], [str(v) for v in pre[1]], f))

names = [("W1", W1), ("b1", b1), ("W2", W2), ("b2", b2), ("outw", ow)]
def deep(c):
    return [[F(x) for x in r] for r in c]
print("\nextended falsification family (every scalar param, deltas +1, -1, +1/2, -1/2):")
mismatch = 0; probes = 0
tab = {}
for k in ((True, True), (True, False), (False, True), (False, False)):
    tab[k] = 0
def iter_entries(mat):
    """Yield (setter_idx) over scalar entries of a param group."""
    first = mat[0]
    if isinstance(first, list):
        for i in range(len(mat)):
            for j in range(len(mat[i])):
                yield (i, j)
    else:
        for i in range(len(mat)):
            yield (i, None)

def get(mat, i, j):
    return mat[i][j] if j is not None else mat[i]

def setp(mat, i, j, v):
    if j is not None:
        mat[i][j] = v
    else:
        mat[i] = v

for gname, mat in names:
    for (i, j) in iter_entries(mat):
        for d in (F(1), F(-1), F(1,2), F(-1,2)):
            W1p, b1p = deep(W1), [F(x) for x in b1]
            W2p, b2p = deep(W2), [F(x) for x in b2]
            owp = [F(x) for x in ow]
            tgt = {"W1": W1p, "b1": b1p, "W2": W2p,
                   "b2": b2p, "outw": owp}[gname]
            setp(tgt, i, j, get(tgt, i, j) + d)
            try:
                (p, t, sh, ob) = classify(net_of(W1p, b1p, W2p, b2p, owp))
                tab[(ob == 0, len(sh) > 0)] += 1
                if ob != 0 and len(sh) > 0:
                    mismatch += 1
                    print("   MISMATCH(sharing with ob!=0) %s[%d][%d]+%s: "
                          "shared=%s outw.b2=%s" % (gname, i, j, d, sh, ob))
                if ob == 0 and not sh:
                    print("   NOTE(ob==0, sharing gone) %s[%d][%d]+%s "
                          "(dead region destroyed?)" % (gname, i, j, d))
                probes += 1
            except Exception as e:
                print("   %s[%s][%s]+%s: EXCEPTION %s"
                      % (gname, i, j, d, type(e).__name__))
print("probes %d, sharing-with-ob!=0 violations: %d" % (probes, mismatch))
print("tabulation (ob==0?, sharing?):", tab)

# ---------------- causality: other no-zero strata ----------------
def family(idx, W1r, b1r, W2r, b2r, owr, perturb):
    """perturb(net params) -> modified params; report sharing."""
    print("\nfind #%d family:" % idx)
    base = classify(net_of(W1r, b1r, W2r, b2r, owr))
    print("   BASE pieces %d terms %d shared %s outw.b2=%s"
          % (base[0], base[1], base[2], base[3]))
    for (tag, params) in perturb(W1r, b1r, W2r, b2r, owr):
        try:
            (p, t, sh, ob) = classify(net_of(*params))
            print("   %-24s pieces %2d terms %2d shared %s outw.b2=%s"
                  % (tag, p, t, sh, ob))
        except Exception as e:
            print("   %-24s EXCEPTION %s" % (tag, type(e).__name__))

rows = {r["idx"]: r for r in json.load(open(EXPDIR + "/finds86.json"))}
def fr(r):
    return ([[F(x) for x in q] for q in r["W1"]], [F(x) for x in r["b1"]],
            [[F(x) for x in q] for q in r["W2"]], [F(x) for x in r["b2"]],
            [F(x) for x in r["outw"]])
rowsf = {k: fr(v) for k, v in rows.items()}

# #1074 (b1origin): break b1 || W1-row minimally; stratum claim would
# predict sharing dies. outw.b2 hypothesis predicts survival.
r = rows[1074]
def p1074(W1, b1, W2, b2, ow):
    out = []
    for d in (F(1,2), F(-1,2)):
        out.append(("b1[0] += %s (off b1origin)" % d,
                    (W1, [b1[0]+d, b1[1]], W2, b2, ow)))
        out.append(("b1[1] += %s (off b1origin)" % d,
                    (W1, [b1[0], b1[1]+d], W2, b2, ow)))
    for d in (F(1,2), F(-1,2)):
        out.append(("outw[0] += %s (breaks ob)" % d,
                    (W1, b1, W2, b2, [ow[0]+d, ow[1]])))
    return out
family(1074, *rowsf[1074], p1074)

# #729 (w1prop, dead-dead sharing): break W1 row proportionality; the
# w1prop stratum claim would predict death; open-condition story says
# the two dead regions likely persist.
r = rows[729]
def p729(W1, b1, W2, b2, ow):
    out = []
    for d in (F(1,2), F(-1,2), F(1), F(-1)):
        out.append(("W1[1][0] += %s (off w1prop)" % d,
                    ([W1[0], [W1[1][0]+d, W1[1][1]]], b1, W2, b2, ow)))
    for d in (F(1,2), F(-1,2)):
        out.append(("outw[0] += %s (keeps ob!=0)" % d,
                    (W1, b1, W2, b2, [ow[0]+d, ow[1]])))
    return out
family(729, *rowsf[729], p729)

# #8608 (w2prop, b2-cancel + dead, outw.b2 = 0): break W2 row
# proportionality; outw.b2 hypothesis says sharing survives.
r = rows[8608]
def p8608(W1, b1, W2, b2, ow):
    out = []
    for d in (F(1,2), F(-1,2)):
        out.append(("W2[1][0] += %s (off w2prop)" % d,
                    (W1, b1, [W2[0], [W2[1][0]+d, W2[1][1]]], b2, ow)))
        out.append(("outw[0] += %s (breaks ob)" % d,
                    (W1, b1, W2, b2, [ow[0]+d, ow[1]])))
    return out
family(8608, *rowsf[8608], p8608)
