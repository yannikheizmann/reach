#!/usr/bin/env python3
"""E-FD-027-d layer (registered in this docstring BEFORE its run;
dated post-hoc analysis layer for exp-027, the E-FD026-a/b/c
pattern): the MAXIMAL-PIECE injectivity open question — CLOSED BY
COUNTEREXAMPLE, in-class, SAME WINDOW as registered.

Registered claims under test:

  M1  A deterministic LCG ensemble of 10,000 small-integer
      [2,2,2,1] nets (all parameters in {-2..2}, ZEROS allowed —
      the frozen random_net nonzero rule excludes exactly these
      strata) contains nets where the frozen machinery's
      union-find piece components VIOLATE maximal-piece
      injectivity: len(pieces) > len(set(terms)).  First find at
      ensemble index #80 (7 comps, 6 terms); ensemble totals
      (from the probe transcript, maxpiece_output.txt): 10,000
      nets, 4,632 pattern-sharing, 86 MAXIMAL-PIECE-sharing,
      140 skips (recorded, never dropped).
  M2  The canonical find (#80) VERIFIES: the two comps sharing a
      term are distinct adjacency-components of the frozen
      machinery; f equals the SHARED affine term on witness
      cells of BOTH comps (3-point direct evaluation, 0
      mismatches); the straight midpath between the two comps'
      witnesses passes non-affine points (separation evidence);
      and the net sits on the Mechanism-A codim-1 stratum
      (W2[0][1] = 0: outer unit 1 reads only z1).
  M3  The E-FD-027-c bridge argument is CORRECTED: the
      unit-2-inactive bridge ray along a shared parent line is
      connected, but unit-1's OWN kink can cross it, changing the
      term along the bridge — so Mechanism A CAN produce
      disconnected equal-term comps after all (the #80 mechanism).

Consequence: genuine DAG/representation sharing exists at the
COMP level (the REGION's own piece objects), the strongest form
of the F-D sharing regime; the E-FD026-b trie corollary has no
in-class injectivity hypothesis left to rescue it at either the
pattern or the comp level.
"""
import importlib.util
import json
import os
from fractions import Fraction as F
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


fd27 = _load("fd27", os.path.join(HERE, "run_fd27.py"))
rp = fd27.rp
reps = fd27.reps

OUT = {}

# ---- the canonical find: ensemble index #80 (probe transcript) ----
net80 = rp.Net([2, 2, 2, 1], [
    ([[F(1), F(-2)], [F(1), F(0)]], [F(0), F(-1)]),
    ([[F(-1), F(0)], [F(-2), F(-2)]], [F(1), F(1)]),
    ([[F(1), F(-1)]], [F(0)]),
])
region = reps.build(net80)["region"]
pieces = region["pieces"]
terms = region["terms"]
nterms = len(set(terms))
print("M1: pieces %d, distinct terms %d -> maximal-piece "
      "injectivity %s" % (pieces, nterms,
                          "HELD" if pieces == nterms else "REFUTED"))
assert pieces > nterms
OUT["M1"] = {"pieces": pieces, "terms": nterms}

# which term is shared, and which comps share it
from collections import Counter
tc = Counter(terms)
shared = [t for t, c in tc.items() if c > 1]
print("shared term(s):", [[str(x) for x in t] for t in shared])
comps_shared = [i for i, t in enumerate(terms) if t == shared[0]]
print("comps sharing it:", comps_shared)
OUT["M2"] = {"shared_term": [[str(x) for x in t] for t in shared],
             "comps": comps_shared}

# ---- M2: per-comp direct verification + separation evidence ----
pp = region["piece_patterns"]
walls = [tuple(w) for w in region["walls"]]
table = region["table"]
W = len(walls)


def cell_witnesses(pattern):
    """3 rational points inside the arrangement cell of `pattern`
    (frozen convention: bit d = 1 means a.x + c >= 0)."""
    cons = [((F(1), F(0)), F(4)), ((F(-1), F(0)), F(4)),
            ((F(0), F(1)), F(4)), ((F(0), F(-1)), F(4))]
    for d, (a, b, c) in enumerate(walls):
        bit = (pattern >> (W - 1 - d)) & 1
        if bit:
            cons.append(((-a, -b), c))
        else:
            cons.append(((a, b), -c))
    pts = []
    for (c1, c2) in combinations(cons, 2):
        (a1, b1), (a2, b2) = c1, c2
        det = a1[0] * a2[1] - a1[1] * a2[0]
        if det == 0:
            continue
        px = (b1 * a2[1] - a1[1] * b2) / det
        py = (a1[0] * b2 - b1 * a2[0]) / det
        if all(q[0][0] * px + q[0][1] * py <= q[1] for q in cons):
            pts.append((px, py))
    trip = None
    for (p1, p2, p3) in combinations(sorted(set(pts)), 3):
        dd = (p2[0] - p1[0]) * (p3[1] - p1[1]) - \
            (p2[1] - p1[1]) * (p3[0] - p1[0])
        if dd != 0:
            trip = (p1, p2, p3)
            break
    assert trip is not None
    return trip


bad = 0
wit = {}
for ci in comps_shared:
    pats = sorted(pp[ci])
    trip = cell_witnesses(pats[0])
    wit[ci] = trip[0]
    (g, c0) = terms[ci]
    for p in trip:
        if g[0] * p[0] + g[1] * p[1] + c0 != reps.net_eval(net80, p):
            bad += 1
    print("  comp %d (patterns %s): term %s verified on witness "
          "cell of pattern %d, mismatches %d"
          % (ci, pats, [str(x) for x in terms[ci]], pats[0], bad))
OUT["M2"]["direct_mismatches"] = bad
assert bad == 0

# separation evidence: straight midpath between the comps'
# witnesses passes non-affine points
(wa, wb) = (wit[comps_shared[0]], wit[comps_shared[1]])
(g, c0) = terms[comps_shared[0]]
nonaff = 0
for k in range(1, 8):
    p = (wa[0] + (wb[0] - wa[0]) * F(k, 8),
         wa[1] + (wb[1] - wa[1]) * F(k, 8))
    if reps.net_eval(net80, p) != g[0] * p[0] + g[1] * p[1] + c0:
        nonaff += 1
print("  midpath: %d/7 interior points break the shared affine "
      "function (separation evidence)" % nonaff)
OUT["M2"]["midpath_nonaffine"] = nonaff
assert nonaff > 0

# mechanism: W2 zero structure
W2 = net80.layers[1][0]
print("M3: W2 = %s -> Mechanism-A stratum present: %s"
      % ([[str(x) for x in r] for r in W2],
         any(x == 0 for r in W2 for x in r)))
OUT["M3"] = {"W2": [[str(x) for x in r] for r in W2],
             "mechanismA_zero": any(x == 0 for r in W2
                                    for x in r)}

json.dump(OUT, open(os.path.join(HERE, "e-fd027d-output.json"), "w"),
          indent=1)
print("saved -> e-fd027d-output.json")
