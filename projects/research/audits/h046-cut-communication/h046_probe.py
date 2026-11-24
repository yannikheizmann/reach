#!/usr/bin/env python3
# H046-P1 probe: fingerprint-coarsening profile of the region
# index across the layer-1 cut — EXACT (Fractions), no grids, no
# sampling, no floating point in any load-bearing comparison.
#
# Bars (preregistered in hypotheses/H046-*.md before this fire):
#  W: (i) census matches certified H044 complexes (pencil 2,
#     pencil2 4, nu-1|-7|0 2 cells); (ii) profile on all 10 nets;
#     (iii) visibility census per wall piece; (iv) the law check:
#     s2-classes == invisible-adjacency components.
#  K: wall visibility does not fully explain the coarsening.
#  X: no first-order quantity governs it.
#
# Smoke mode: asserts the hand-derived predictions on pencil,
# CI (nu-1|-1|1) and CIIIo (nu-1|-7|0) BEFORE the full fire.

from fractions import Fraction as F
import itertools, json, math, sys, time

BOX = F(2)

# ---------------- frozen-universe nets (verbatim) --------------------

def net_pencil():
    return ([2,2,2,1],
            [([[F(1),F(-1)],[F(1),F(-1)]],[F(0),F(0)]),
             ([[F(1),F(0)],[F(0),F(1)]],[F(0),F(0)]),
             ([[F(1),F(0)]],[F(0)])])

def net_pencil2():
    return ([2,3,3,1],
            [([[F(1),F(0)],[F(1),F(0)],[F(1),F(0)]],[F(-1),F(1),F(0)]),
             ([[F(1),F(0),F(0)],[F(0),F(1),F(0)],[F(0),F(0),F(1)]],[F(0),F(0),F(0)]),
             ([[F(1),F(1),F(-2)]],[F(0)])])

def net_wnu(w, delta, nu):
    w, delta, nu = F(w), F(delta), F(nu)
    return ([2,2,3,1],
            [([[w,F(0)],[F(0),F(1)]],[delta,F(0)]),
             ([[F(1),F(-nu)],[F(1),F(-nu)],[F(0),F(1)]],[F(0),F(0),F(0)]),
             ([[F(1),F(-1),F(1)]],[F(0)])])

def cell_of(w, d, nu):  # exp-013 classifier, verbatim
    W = abs(w)
    if d > 2*W: return "CIIa" if nu > (d-2*W)/2 else "CIIb"
    if d == 2*W: return "CIIa" if nu > 0 else "CIIb"
    if d <= -2*W:
        if nu > 0: return "CIII"
        if nu == 0: return "CIIIo"
        return "CIIIp"
    if nu > 0: return "CI"
    if nu == 0: return "CIo"
    return "CIm"

# ---------------- exact affine / polygon machinery -------------------

def pre_affines(net, layer, s1):
    """Affine forms (a,b,c): a*x+b*y+c of each HIDDEN layer's
    pre-activations. layer=1: forms in x directly. layer=2: forms
    given the layer-1 sign vector s1 (h1_i = s1_i * pre1_i)."""
    dims, layers = net
    if layer == 1:
        W, b = layers[0]
        return [(F(W[i][0]), F(W[i][1]), F(b[i])) for i in range(len(W))]
    W1, b1 = layers[0]; W2, b2 = layers[1]
    forms = []
    for j in range(len(W2)):
        a = F(0); bb = F(0); c = F(b2[j])
        for i in range(len(W1)):
            if s1[i]:
                a += W2[j][i]*W1[i][0]
                bb += W2[j][i]*W1[i][1]
                c += W2[j][i]*b1[i]
        forms.append((a, bb, c))
    return forms

def clip_halfplane(poly, a, b, c, keep_ge):
    """Sutherland-Hodgman, exact. keep_ge=True keeps a*x+b*y+c>=0."""
    if not poly: return []
    res = []
    n = len(poly)
    for i in range(n):
        p, q = poly[i], poly[(i+1) % n]
        fp = a*p[0] + b*p[1] + c
        fq = a*q[0] + b*q[1] + c
        pin = (fp >= 0) if keep_ge else (fp <= 0)
        qin = (fq >= 0) if keep_ge else (fq <= 0)
        if pin: res.append(p)
        if pin != qin:
            t = fp / (fp - fq)
            res.append((p[0] + t*(q[0]-p[0]), p[1] + t*(q[1]-p[1])))
    out = []
    for v in res:
        if not out or v != out[-1]: out.append(v)
    if len(out) >= 2 and out[0] == out[-1]: out.pop()
    return out

def area2(poly):
    if len(poly) < 3: return F(0)
    s = F(0); n = len(poly)
    for i in range(n):
        p, q = poly[i], poly[(i+1) % n]
        s += p[0]*q[1] - p[1]*q[0]
    return s

def centroid(poly):
    return (sum(p[0] for p in poly)/len(poly),
            sum(p[1] for p in poly)/len(poly))

def enumerate_cells(net):
    """Positive-area (s1,s2) pattern regions = arrangement cells
    under the s=1 iff pre>0, s=0 iff pre<=0 convention."""
    dims, layers = net
    k1, k2 = dims[1], dims[2]
    box = [(-BOX,-BOX),(BOX,-BOX),(BOX,BOX),(-BOX,BOX)]
    pre1 = pre_affines(net, 1, None)
    cells = []
    for s1 in itertools.product((0,1), repeat=k1):
        poly = list(box); feas = True
        for i in range(k1):
            a, b, c = pre1[i]
            zf = (a == 0 and b == 0 and c == 0)
            if s1[i] == 1 and zf: feas = False; break
            if not zf:
                poly = clip_halfplane(poly, a, b, c, s1[i] == 1)
                if not poly: feas = False; break
        if not feas or area2(poly) == 0: continue
        pre2 = pre_affines(net, 2, s1)
        for s2 in itertools.product((0,1), repeat=k2):
            p2 = list(poly); ok = True
            for j in range(k2):
                a, b, c = pre2[j]
                zf = (a == 0 and b == 0 and c == 0)
                if s2[j] == 1 and zf: ok = False; break
                if zf: continue          # s=0 on an identically-zero form
                p2 = clip_halfplane(p2, a, b, c, s2[j] == 1)
                if not p2: ok = False; break
            if ok and len(p2) >= 3 and area2(p2) != 0:
                cells.append({"s1": s1, "s2": s2, "poly": p2,
                             "witness": centroid(p2)})
    return cells

def cross3(o, a, b):
    return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])

def segs_overlap(p1, q1, p2, q2):
    """True iff the two (collinear-checked) segments overlap with
    positive length."""
    dx, dy = q1[0]-p1[0], q1[1]-p1[1]
    dd = dx*dx + dy*dy
    if dd == 0: return False
    if cross3(p1, q1, p2) != 0 or cross3(p1, q1, q2) != 0:
        return False
    def t(pt): return ((pt[0]-p1[0])*dx + (pt[1]-p1[1])*dy) / dd
    t2a, t2b = t(p2), t(q2)
    lo, hi = min(t2a, t2b), max(t2a, t2b)
    return max(F(0), lo) < min(F(1), hi)

def analyze(net):
    cells = enumerate_cells(net)
    n = len(cells)
    classes = {}
    for i, c in enumerate(cells):
        classes.setdefault(c["s2"], []).append(i)
    adj = []
    for i in range(n):
        for j in range(i+1, n):
            A, B = cells[i]["poly"], cells[j]["poly"]
            shared = False
            for a in range(len(A)):
                p1, q1 = A[a], A[(a+1) % len(A)]
                for b in range(len(B)):
                    p2, q2 = B[b], B[(b+1) % len(B)]
                    if segs_overlap(p1, q1, p2, q2):
                        shared = True; break
                if shared: break
            if shared:
                fs1 = [t for t in range(len(cells[i]["s1"]))
                       if cells[i]["s1"][t] != cells[j]["s1"][t]]
                fs2 = [t for t in range(len(cells[i]["s2"]))
                       if cells[i]["s2"][t] != cells[j]["s2"][t]]
                adj.append({"i": i, "j": j, "flip_s1": fs1,
                           "flip_s2": fs2, "visible": len(fs2) > 0})
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for e in adj:
        if not e["visible"]:
            a, b = find(e["i"]), find(e["j"])
            if a != b: parent[a] = b
    comps = {}
    for i in range(n): comps.setdefault(find(i), []).append(i)
    inv_part = sorted(sorted(v) for v in comps.values())
    cls_part = sorted(sorted(v) for v in classes.values())
    return {
        "n_cells": n,
        "n_fingerprints": len(classes),
        "class_sizes": sorted(len(v) for v in classes.values()),
        "classes": {"|".join(map(str, k)): {
                        "cells": [{"s1": list(cells[i]["s1"]),
                                   "s2": list(cells[i]["s2"]),
                                   "witness": [str(cells[i]["witness"][0]),
                                               str(cells[i]["witness"][1])]}
                                  for i in v]}
                    for k, v in classes.items()},
        "adjacencies": [{"pair": [e["i"], e["j"]],
                         "flip_s1": e["flip_s1"], "flip_s2": e["flip_s2"],
                         "visible": e["visible"]} for e in adj],
        "n_visible": sum(1 for e in adj if e["visible"]),
        "n_invisible": sum(1 for e in adj if not e["visible"]),
        "invisible_adj": [e for e in adj if not e["visible"]],
        "law_classes_eq_inv_components": (inv_part == cls_part),
        "cc_anchor_bits": (int(math.ceil(math.log2(n))) if n > 1 else 0),
        "secondhalf_intrinsic_bits": (int(math.ceil(math.log2(len(classes))))
                                      if len(classes) > 1 else 0),
    }

# ---------------- smoke: hand-derived expectations -------------------

def smoke():
    checks = []
    # pencil: 2 cells, 2 fp, all classes size 1, law PASS, 1 visible adj
    r = analyze(net_pencil())
    checks.append(("pencil n_cells=2", r["n_cells"] == 2))
    checks.append(("pencil n_fp=2", r["n_fingerprints"] == 2))
    checks.append(("pencil class_sizes=[1,1]", r["class_sizes"] == [1,1]))
    checks.append(("pencil law", r["law_classes_eq_inv_components"]))
    checks.append(("pencil 1 visible 0 invisible",
                   r["n_visible"] == 1 and r["n_invisible"] == 0))
    # CI = nu-1|-1|1: 5 cells, 4 fp, sizes [1,1,1,2], law PASS,
    # exactly 1 invisible adjacency flipping only s1 bit 0
    r = analyze(net_wnu(1, -1, 1))
    checks.append(("CI n_cells=5", r["n_cells"] == 5))
    checks.append(("CI n_fp=4", r["n_fingerprints"] == 4))
    checks.append(("CI sizes=[1,1,1,2]", r["class_sizes"] == [1,1,1,2]))
    checks.append(("CI law", r["law_classes_eq_inv_components"]))
    checks.append(("CI 1 invisible", r["n_invisible"] == 1))
    ok_inv = (len(r["invisible_adj"]) == 1
              and r["invisible_adj"][0]["flip_s1"] == [0]
              and r["invisible_adj"][0]["flip_s2"] == [])
    checks.append(("CI invisible flips s1[0] only", ok_inv))
    # CIIIo = nu-1|-7|0 (the certified H44 control): 2 cells, 2 fp
    r = analyze(net_wnu(1, -7, 0))
    checks.append(("CIIIo n_cells=2", r["n_cells"] == 2))
    checks.append(("CIIIo n_fp=2", r["n_fingerprints"] == 2))
    checks.append(("CIIIo law", r["law_classes_eq_inv_components"]))
    # pencil2: 4 cells, 4 fp (pass-throughs mirror s1)
    r = analyze(net_pencil2())
    checks.append(("pencil2 n_cells=4", r["n_cells"] == 4))
    checks.append(("pencil2 n_fp=4", r["n_fingerprints"] == 4))
    checks.append(("pencil2 law", r["law_classes_eq_inv_components"]))
    # CIm = nu-1|-1|-1: 4 cells, 3 fp, size-2 class, law PASS
    r = analyze(net_wnu(1, -1, -1))
    checks.append(("CIm n_cells=4", r["n_cells"] == 4))
    checks.append(("CIm n_fp=3", r["n_fingerprints"] == 3))
    checks.append(("CIm law", r["law_classes_eq_inv_components"]))
    bad = [name for name, ok in checks if not ok]
    for name, ok in checks:
        print(("PASS " if ok else "FAIL ") + name)
    if bad:
        print("SMOKE FAILED: " + ", ".join(bad)); sys.exit(1)
    print("SMOKE CLEAN: %d/%d hand-derived checks pass"
          % (len(checks), len(checks)))

# ---------------- full fire ----------------------------------------

NU_POINTS = [(1,-1,1), (1,-1,0), (1,-1,-1), (1,2,1),
             (1,2,0), (1,-3,1), (1,-7,0), (1,-3,-1)]

def main():
    t0 = time.time()
    if "--smoke" in sys.argv:
        smoke(); return
    out = {"fired": "2026-11-23", "probe": "H046-P1",
           "note": "exact; Fractions only; no grids; no sampling"}
    nets = [("pencil", net_pencil(), None),
            ("pencil2", net_pencil2(), None)]
    for (w, d, nu) in NU_POINTS:
        nets.append((f"nu-{w}|{d}|{nu}", net_wnu(w, d, nu),
                     cell_of(w, d, nu)))
    table = []
    for tag, net, cls in nets:
        r = analyze(net)
        r["tag"] = tag; r["phase_class"] = cls
        r["extra_cut_bits"] = r["cc_anchor_bits"] - r["secondhalf_intrinsic_bits"]
        table.append(r)
        print("%-14s %-6s cells=%d fp=%d sizes=%s vis=%d invis=%d "
              "law=%s CC=%d intrinsic=%d extra=%d"
              % (tag, cls or "-", r["n_cells"], r["n_fingerprints"],
                 r["class_sizes"], r["n_visible"], r["n_invisible"],
                 "PASS" if r["law_classes_eq_inv_components"] else "FAIL",
                 r["cc_anchor_bits"], r["secondhalf_intrinsic_bits"],
                 r["extra_cut_bits"]))
    out["nets"] = table
    n_law = sum(1 for r in table if r["law_classes_eq_inv_components"])
    print("LAW: %d/%d nets PASS (s2-classes == invisible-adjacency "
          "components)" % (n_law, len(table)))
    out["law_pass_count"] = n_law
    with open(__file__.replace(".py", "-results.json"), "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("wrote results json; %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
