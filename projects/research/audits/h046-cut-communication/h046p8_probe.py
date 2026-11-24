#!/usr/bin/env python3
"""H046-P8: the permanence decision (preregistered in
hypotheses/H046-*.md, committed f917735 BEFORE this probe).

The monotonicity lemma (proof in the registration): pattern
regions are convex (cell sets monotone in the box); invisible
adjacency is weight-determined and box-monotone; every shared
wall piece is delimited by intersections of the net's line
family. Hence at B* = 2*max|wall-wall vertex| + 2 (computed
EXACTLY over all per-s1 line pairs) the invisible-adjacency
graph IS the unbounded graph, and the cell set is final — a
fingerprint class disconnected at B* is disconnected at EVERY
box: its pocket is PERMANENT.

Battery: the 10 persistent corpus nets (P6-verify tags, seeds
recomputed) + the three P7 constructions. Per net: B* exact;
enumerate at 10^6 (must reproduce P6-verify's pocketed-class
counts) and at the check box max(B*, 10^6); compare per-class
component structures. W: no healing anywhere — permanence
promoted to proved-per-net. K: any pocketed class heals —
the tier law revised. X: eval mismatch / monotonicity
violation / P6 reproduction failure.

Exact rationals throughout; nice 19; cap ~45 min.
"""
import itertools
import json
import os
import sys
import time
from fractions import Fraction as F

T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))

import importlib.util
def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

P4 = _load("h046_p4", os.path.join(HERE, "h046p4_probe.py"))
P1 = P4.P1
CEN = P4.CEN
P7 = _load("h046_p7", os.path.join(HERE, "h046p7_probe.py"))

# ---------------- B*: the exact unbounded-graph box ----------------

def line_families(net_t):
    """All wall lines: the k1 layer-1 forms plus, for every s1
    pattern, the k2 layer-2 forms affine in (x,y) under that s1
    (an over-approximation of the wall family — sufficient for
    the vertex bound)."""
    dims, layers = net_t
    k1, k2 = dims[1], dims[2]
    (W1, b1), (W2, b2) = layers[0], layers[1]
    lines = []
    for j in range(k1):
        lines.append((F(W1[j][0]), F(W1[j][1]), F(b1[j])))
    for s1 in itertools.product((0, 1), repeat=k1):
        h1 = [(F(W1[j][0]), F(W1[j][1]), F(b1[j])) if s1[j]
              else None for j in range(k1)]
        for i in range(k2):
            fa = fb = fc = F(0)
            for j in range(k1):
                if s1[j]:
                    w = F(W2[i][j])
                    ha, hb, hc = h1[j]
                    fa += w * ha
                    fb += w * hb
                    fc += w * hc
            fc += F(b2[i])
            if fa != 0 or fb != 0:
                lines.append((fa, fb, fc))
    return lines

def star_box(net_t):
    """B* = 2*max|coordinate| over all pairwise intersections
    of the net's line family, + 2. Exact."""
    lines = line_families(net_t)
    vmax = F(0)
    n = len(lines)
    for i in range(n):
        a1, b1_, c1 = lines[i]
        for j in range(i + 1, n):
            a2, b2_, c2 = lines[j]
            det = a1 * b2_ - a2 * b1_
            if det == 0:
                continue
            x = (-c1 * b2_ + b1_ * c2) / det
            y = (-a1 * c2 + c1 * a2) / det
            if abs(x) > vmax:
                vmax = abs(x)
            if abs(y) > vmax:
                vmax = abs(y)
    return 2 * vmax + 2, vmax

def profile_at(net_t, box):
    old = P1.BOX
    P1.BOX = box
    try:
        prof, cells = P4.pockets_and_profile(net_t)
    finally:
        P1.BOX = old
    return prof, cells

# ---------------- the corpus ----------------

CORPUS = [
    ("bump-k13-s4", "trained", ("bump", [2, 3, 2, 1], 32014)),
    ("bump-k13-s45", "trained", ("bump", [2, 3, 2, 1], 32055)),
    ("fold-k14-s11", "trained", ("fold", [2, 4, 2, 1], 32111)),
    ("fold-k14-s32", "trained", ("fold", [2, 4, 2, 1], 32132)),
    ("rnd-[2,3,8,1]-s24", "random", ([2, 3, 8, 1], 51024)),
    ("rnd-[2,3,8,1]-s78", "random", ([2, 3, 8, 1], 51078)),
    ("rnd-[2,4,8,1]-s14", "random", ([2, 4, 8, 1], 53014)),
    ("rnd-[2,4,8,1]-s19", "random", ([2, 4, 8, 1], 53019)),
    ("rnd-[2,4,8,1]-s51", "random", ([2, 4, 8, 1], 53051)),
    ("rnd-[2,4,8,1]-s92", "random", ([2, 4, 8, 1], 53092)),
]

P6_EXPECT = {"bump-k13-s4": 1, "bump-k13-s45": 2,
             "fold-k14-s11": 1, "fold-k14-s32": 1,
             "rnd-[2,3,8,1]-s24": 1, "rnd-[2,3,8,1]-s78": 3,
             "rnd-[2,4,8,1]-s14": 1, "rnd-[2,4,8,1]-s19": 4,
             "rnd-[2,4,8,1]-s51": 7, "rnd-[2,4,8,1]-s92": 2}

def check_net(tag, rpnet, net_t, expect6=None):
    """Returns the per-net record; asserts the X-conditions."""
    Bstar, vmax = star_box(net_t)
    prof6, cells6 = profile_at(net_t, F(10) ** 6)
    if expect6 is not None:
        assert prof6["n_pocketed_classes"] == expect6, \
            "X: %s 10^6 reproduction %d != P6-verify %d" % (
                tag, prof6["n_pocketed_classes"], expect6)
    check = max(Bstar, F(10) ** 6)
    if check == F(10) ** 6:
        profC, cellsC = prof6, cells6
    else:
        profC, cellsC = profile_at(net_t, check)
        # monotonicity: merging only — pocketed classes cannot
        # increase with the box; cells cannot appear if 10^6
        # already realized everything (reported either way)
        assert profC["n_pocketed_classes"] <= \
            prof6["n_pocketed_classes"], \
            "X: monotonicity violation %s" % tag
    # healing comparison: per-class components at check vs 10^6
    ppc6 = prof6["pockets_per_class"]
    ppcC = profC["pockets_per_class"]
    healed = []
    for cls, k6 in ppc6.items():
        kC = ppcC.get(cls, 0)
        if k6 > 1 and kC < k6:
            healed.append((cls, k6, kC))
    new_cells = (profC["n_cells"] != prof6["n_cells"])
    rec = {"tag": tag,
           "B_star": str(Bstar), "vmax": str(vmax),
           "check_box": str(check),
           "n_cells_1e6": prof6["n_cells"],
           "n_cells_check": profC["n_cells"],
           "new_cells_appeared": new_cells,
           "pocketed_1e6": prof6["n_pocketed_classes"],
           "pocketed_check": profC["n_pocketed_classes"],
           "healed_classes": healed,
           "permanent": (profC["n_pocketed_classes"] >= 1
                        and not healed)}
    return rec, cellsC

def eval_net(rpnet, net_t, cells):
    if rpnet is not None:
        return P4.eval_agreement(rpnet, net_t, cells)
    return P7.tuple_eval_check(net_t, cells)

def main():
    full = not (len(sys.argv) > 1 and sys.argv[1] == "smoke")
    print("[P] H046-P8 %s (registration f917735)"
          % ("full" if full else "smoke"), flush=True)
    # ---- smoke ----
    prof, cells = profile_at(P1.net_pencil(), F(2))
    assert prof["law_pass"] and prof["n_pocketed_classes"] == 0
    print("[S] pencil: law PASS pocket-free", flush=True)
    k3 = P7.net_k3()
    Bk, _ = star_box(k3)
    profk, cellsk = profile_at(k3, max(Bk, F(10) ** 6))
    mm, ck = P7.tuple_eval_check(k3, cellsk)
    assert profk["n_pocketed_classes"] >= 1 and mm == 0
    print("[S] k3 construction: B*=%s pocketed=%d eval %d/%d"
          % (Bk, profk["n_pocketed_classes"], ck - mm, ck),
          flush=True)
    rp = P4.trained_net("bump", [2, 3, 2, 1], 32014)
    rec, cellsC = check_net("bump-k13-s4", rp, P4.to_p1_net(rp),
                            expect6=1)
    mm, ck = P4.eval_agreement(rp, P4.to_p1_net(rp), cellsC)
    assert mm == 0
    print("[S] bump-k13-s4: B*=%s pocketed@check=%d (P6: 1)"
          % (rec["B_star"], rec["pocketed_check"]), flush=True)
    print("[S] SMOKE CLEAN", flush=True)
    if not full:
        return 0
    # ---- battery ----
    out = {"fired": "2026-11-23", "probe": "H046-P8",
           "nets": {}}
    all_ok = True
    for tag, kind, args in CORPUS:
        if kind == "trained":
            rp = P4.trained_net(args[0], args[1], args[2])
        else:
            rp = CEN.random_net(args[0], args[1])
        net_t = P4.to_p1_net(rp)
        rec, cellsC = check_net(tag, rp, net_t,
                               expect6=P6_EXPECT[tag])
        mm, ck = P4.eval_agreement(rp, net_t, cellsC)
        assert mm == 0, "X: eval mismatch %s" % tag
        rec["eval"] = [ck - mm, ck]
        out["nets"][tag] = rec
        ok = (not rec["healed_classes"]
              and rec["pocketed_check"] == rec["pocketed_1e6"])
        all_ok = all_ok and ok
        print("[B] %-18s B*=%-14s check=%-14s pockets %d->%d "
              "cells %d->%d %s"
              % (tag, rec["B_star"][:12], rec["check_box"][:12],
                 rec["pocketed_1e6"], rec["pocketed_check"],
                 rec["n_cells_1e6"], rec["n_cells_check"],
                 "PERMANENT" if ok else "*** K ***"), flush=True)
    for cname, cnet in (("parallel", P7.net_parallel()),
                        ("void", P7.net_void()),
                        ("k3-wall", P7.net_k3())):
        Bc, _ = star_box(cnet)
        recc, cellsC = check_net(cname, None, cnet, expect6=None)
        mm, ck = P7.tuple_eval_check(cnet, cellsC)
        assert mm == 0, "X: eval mismatch %s" % cname
        recc["eval"] = [ck - mm, ck]
        out["nets"]["construction-" + cname] = recc
        ok = (not recc["healed_classes"]
              and recc["pocketed_check"] >= 1)
        all_ok = all_ok and ok
        print("[B] construction-%-9s B*=%-12s pockets %d->%d %s"
              % (cname, recc["B_star"][:12],
                 recc["pocketed_1e6"], recc["pocketed_check"],
                 "PERMANENT" if ok else "*** K ***"), flush=True)
    print("[ADJ] all-permanent=%s -> %s"
          % (all_ok, "W" if all_ok else "K"), flush=True)
    out["verdict"] = {"all_permanent": all_ok}
    with open(os.path.join(HERE, "h046p8-results.json"),
              "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("[TIME] total %.1fs" % (time.time() - T0), flush=True)
    return 0

if __name__ == "__main__":
    sys.exit(main())
