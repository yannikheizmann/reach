"""s6: remaining causality probes for the no-zero strata finds
(#775, #1109, #2054, #6066) + the b1origin label check: does the
predicate 'b1 origin-proportional' correspond to any hinge-through-
origin geometry?"""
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
    (W1, b1), (W2, b2), _ = net.layers
    ow = net.layers[2][0][0]
    region = reps.build(net)["region"]
    terms = region["terms"]
    sh = shared_terms(region)
    ob = ow[0]*b2[0] + ow[1]*b2[1]
    return region["pieces"], len(set(map(tuple, terms))), \
        [term_str(t) for t in sh], ob

rows = {r["idx"]: r for r in json.load(open(EXPDIR + "/finds86.json"))}
def fr(r):
    return ([[F(x) for x in q] for q in r["W1"]], [F(x) for x in r["b1"]],
            [[F(x) for x in q] for q in r["W2"]], [F(x) for x in r["b2"]],
            [F(x) for x in r["outw"]])

def report(idx, probes):
    W1, b1, W2, b2, ow = fr(rows[idx])
    print("\nfind #%d: BASE %s" % (idx, classify(net_of(W1, b1, W2, b2, ow))))
    for tag, params in probes(W1, b1, W2, b2, ow):
        try:
            print("   %-34s %s" % (tag, classify(net_of(*params))))
        except Exception as e:
            print("   %-34s EXCEPTION %s" % (tag, type(e).__name__))

# #775 (w1prop): is the duplicate-inner-row structure causal?
def p775(W1, b1, W2, b2, ow):
    out = []
    for d in (F(1,2), F(-1,2)):
        out.append(("W1[1][0] += %s (off w1prop)" % d,
                    ([W1[0], [W1[1][0]+d, W1[1][1]]], b1, W2, b2, ow)))
    return out
report(775, p775)

# #1109 (w1prop AND w2prop): which flag is causal?
def p1109(W1, b1, W2, b2, ow):
    out = []
    for d in (F(1,2), F(-1,2)):
        out.append(("W1[1][0] += %s (off w1prop)" % d,
                    ([W1[0], [W1[1][0]+d, W1[1][1]]], b1, W2, b2, ow)))
        out.append(("W2[1][0] += %s (off w2prop)" % d,
                    (W1, b1, [W2[0], [W2[1][0]+d, W2[1][1]]], b2, ow)))
    return out
report(1109, p1109)

# #2054, #6066 (b1origin): off-stratum b1 perturbation -> survives?
def pb1(idx):
    def p(W1, b1, W2, b2, ow):
        out = []
        for d in (F(1,2), F(-1,2)):
            out.append(("b1[0] += %s (off b1origin)" % d,
                        (W1, [b1[0]+d, b1[1]], W2, b2, ow)))
            out.append(("b1[1] += %s (off b1origin)" % d,
                        (W1, [b1[0], b1[1]+d], W2, b2, ow)))
            out.append(("outw[0] += %s (breaks ob)" % d,
                        (W1, b1, W2, b2, [ow[0]+d, ow[1]])))
        return out
    return p
report(2054, pb1(2054))
report(6066, pb1(6066))

# ---- the b1origin label check: geometric meaning of b1 || W1[r]
print("\nb1origin label check (b1 parallel to an inner row):")
for idx in (1074, 2054, 6066):
    r = rows[idx]
    W1 = [[F(x) for x in q] for q in r["W1"]]
    b1 = [F(x) for x in r["b1"]]
    print("#%d: W1=%s b1=%s" % (idx, r["W1"], r["b1"]))
    print("   hinge line of unit j: W1[j].x + b1[j] = 0; passes through "
          "origin iff b1[j] == 0: b1 = %s -> NO hinge through origin"
          % r["b1"])
    # does the bias POINT (b1[0], b1[1]) lie on one of the hinge lines?
    for j in range(2):
        val = W1[j][0]*b1[0] + W1[j][1]*b1[1] + b1[j]
        print("   W1[%d].b1point + b1[%d] = %s" % (j, j, val))
    # intersection of the two hinge lines:
    det = W1[0][0]*W1[1][1] - W1[0][1]*W1[1][0]
    if det != 0:
        px = (F(-1)*b1[0]*W1[1][1] - W1[0][1]*F(-1)*b1[1]) / det
        py = (W1[0][0]*F(-1)*b1[1] - F(-1)*b1[0]*W1[1][0]) / det
        print("   hinge intersection x* = (%s, %s); z-image W1.x* = %s"
              % (px, py, [W1[0][0]*px + W1[0][1]*py,
                          W1[1][0]*px + W1[1][1]*py]))
