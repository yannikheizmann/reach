#!/usr/bin/env python3
"""F-B-1 RUN 2: the refined law (KEY 2 / W_FA 2) after the E-FB1
a/b/c correction layer (PREREGISTRATION.md, dated). Run 1 preserved
verbatim (fb1-run-output.txt). Machinery VERBATIM; exact Fractions.
"""
import importlib.util
import json
import os
import time
from fractions import Fraction as F
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/yannikheizmann/github/research"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


T = _load("tropics", os.path.join(
    ROOT, "experiments", "exp-017-tropical-sizes-probe", "tropics.py"))
e13 = _load("run_exp013", os.path.join(
    ROOT, "experiments", "exp-013-nu-family-phase-diagram",
    "run_exp013.py"))
rp = T.rp
SMALL = rp.box_constraints(2)
EPS = F(1, 256)

# --- memoize deep_path_data per net (tropical_box computes it for the
# small AND the big box of the same net); cache cleared after each key
# computation so object-id reuse across nets can never alias.
_dp_cache = {}
_dp_orig = T.deep_path_data


def _dp_cached(net):
    k = id(net)
    if k not in _dp_cache:
        _dp_cache[k] = _dp_orig(net)
    return _dp_cache[k]


T.deep_path_data = _dp_cached


# ------------------------------------------------------------- key ----

def _canon_classes(class_frozenset):
    """frozenset of label-tuples -> canonical sorted tuple."""
    return tuple(sorted(tuple(sorted(lbls)) for lbls in class_frozenset))


def _side_data(sigma1, forms_all, s, rows, wts, big_cons):
    """(partition, surviving classes) of subset-sum monomial labels;
    None if the parent is not full-dim even on the big box."""
    if len(rows) == 0:
        return ((), ())          # trivial side (e.g. Q for the six)
    surv_forms = T.pruned_hull(sigma1, forms_all, s, rows, wts, big_cons)
    if surv_forms is None:
        return None
    forms = forms_all[s]
    label_map = {}
    for bits in product((0, 1), repeat=len(rows)):
        r0 = F(0); r1 = F(0); bb = F(0)
        for i, j in enumerate(rows):
            if bits[i]:
                (r, b) = forms[j]
                w = wts[j]
                r0 += w * r[0]; r1 += w * r[1]; bb += w * b
        label_map.setdefault(((r0, r1), bb), []).append(bits)
    partition = frozenset(tuple(v) for v in label_map.values())
    surv = frozenset(tuple(label_map[f]) for f in surv_forms)
    return (_canon_classes(partition), _canon_classes(surv))


def type_key(net):
    """The combinatorial tropical type key (dict of named parts)."""
    small = T.tropical_box(net, SMALL, with_paths=False)
    big_cons, M = T.certified_box(net)
    big = T.tropical_box(net, big_cons, with_paths=False)
    sigma1 = small["sigma1"]
    forms_all = small["forms_all"]
    outw = T.net_outw(net)
    Jp, Jm = small["Jp"], small["Jm"]
    wP = {j: outw[j] for j in Jp}
    wQ = {j: -outw[j] for j in Jm}
    per = {}
    for s in sorted(forms_all.keys()):
        dP = _side_data(sigma1, forms_all, s, Jp, wP, big_cons)
        if dP is None:
            continue
        dQ = _side_data(sigma1, forms_all, s, Jm, wQ, big_cons)
        if dQ is None:
            continue
        sc = small["per"].get(s)
        counts = (sc["cells_P"], sc["cells_Q"]) if sc else (-1, -1)
        per[s] = {"partP": dP[0], "survP": dP[1],
                  "partQ": dQ[0], "survQ": dQ[1],
                  "cells": counts}
    return {"per": per,
            "small_glob": (small["P_B"], small["Q_B"],
                           small["ref_B"], small["f_B"]),
            "big_glob": (big["P_B"], big["Q_B"],
                         big["ref_B"], big["f_B"]),
            "M": M}


def canonical(key):
    """KEY 2 (E-FB1-a): the PRUNED combinatorial type — surviving
    upper-hull label classes + per-parent small-box counts + glued
    counts. Raw partitions (partP/partQ) are supplementary only."""
    per = tuple((s, v["survP"], v["survQ"], v["cells"])
                for s, v in sorted(key["per"].items()))
    return (per, key["small_glob"], key["big_glob"])


def diff_parts(k0, k1):
    """Which named KEY-2 parts differ (mechanism table); and the
    raw-partition diff separately (P5prime reporting)."""
    out = []
    raw = []
    for s in sorted(set(k0["per"]) | set(k1["per"])):
        if s not in k0["per"] or s not in k1["per"]:
            out.append(f"parent{s}presence")
            continue
        a, b = k0["per"][s], k1["per"][s]
        for f in ("survP", "survQ", "cells"):
            if a[f] != b[f]:
                out.append(f"parent{s}.{f}")
        for f in ("partP", "partQ"):
            if a[f] != b[f]:
                raw.append(f"parent{s}.{f}")
    for f in ("small_glob", "big_glob"):
        if k0[f] != k1[f]:
            out.append(f + {"small_glob": "P_B/Q_B/ref_B/f_B",
                            "big_glob": "P_R2/Q_R2/ref_R2/f_R2"}[f])
    return out, raw


# ------------------------------------------------------- walls / grid --

def wall_strata(w, d, nu):
    W = abs(w); d = F(d); nu = F(nu)
    st = []
    if nu == 0:
        st.append("reader-sign")
    if nu == 1:
        st.append("kink-cancel")
    if d == 2 * W:
        st.append("edge+")
    if d == -2 * W:
        st.append("edge-")
    if d == 2 * nu + 2 * W and nu > 0:
        st.append("tilted")            # unshadowed corner wall (E-FB1-b)
    if d == 2 * nu + 2 * W and nu < 0:
        st.append("tilted-shadowed")   # shadowed: predicted calm (P3')
    if d == -(2 * nu + 2 * W):
        st.append("shadowed-corner")
    return st


def key_at(w, d, nu):
    net = e13.net_wnu(w, d, nu)
    k = type_key(net)
    _dp_cache.clear()
    return k


def main():
    t0 = time.time()
    print("F-B-1: Wall--Corner-Locus Equality Law (first-hand run)")
    print("Exact Fractions, no randomness, CPU-only")
    print(f"eps = 1/256; universe = 408-grid (e13.WS x DS x NUS)\n")

    grid = [(w, d, nu) for w in e13.WS for d in e13.DS for nu in e13.NUS]
    assert len(grid) == 408

    results = {"points": {}, "wfa_count": 0, "wtrop_count": 0}
    tp = fa = fb = 0                 # wall&jump, wall-no-jump, jump-no-wall
    fb_list = []                     # falsifier B details
    fa_list = []                     # falsifier A details
    p3_points = []                   # shadowed-corner outcomes
    mirror_bad = []
    mirror_pairs = []

    raw_only = []                       # P5': raw-diff, no KEY-2 diff
    for n, p in enumerate(grid):
        w, d, nu = p
        k0 = key_at(w, d, nu)
        jumped_dirs = []
        mech = []
        raw_hit = False
        for idx, sgn in ((0, 1), (0, -1), (1, 1), (1, -1), (2, 1), (2, -1)):
            q = list(map(F, p))
            q[idx] += sgn * EPS
            kq = key_at(*q)
            if canonical(kq) != canonical(k0):
                jumped_dirs.append(f"{'wdn'[idx]}{'+' if sgn > 0 else '-'}")
                if not mech:
                    mech, rawd = diff_parts(k0, kq)
            elif canonical(kq) == canonical(k0):
                _, rawd = diff_parts(k0, kq)
                if rawd and not raw_hit:
                    raw_hit = True
        st = wall_strata(w, d, nu)
        wfa = any(s in ("reader-sign", "kink-cancel", "edge+", "edge-",
                        "tilted") for s in st)
        is_jump = bool(jumped_dirs)
        if raw_hit and not is_jump:
            raw_only.append((str(p), st, nu))
        if wfa and is_jump:
            tp += 1
        elif wfa and not is_jump:
            fa += 1
            fa_list.append((str(p), st, "NO KEY JUMP"))
        elif (not wfa) and is_jump:
            fb += 1
            fb_list.append((str(p), st, jumped_dirs, mech))
        if ("shadowed-corner" in st) or ("tilted-shadowed" in st):
            p3_points.append((str(p), is_jump,
                              [s for s in st
                               if s not in ("shadowed-corner",
                                            "tilted-shadowed")]))
        results["points"][str(p)] = {
            "class": e13.cell_of(w, d, nu),
            "strata": st, "wfa": wfa, "jump": is_jump,
            "dirs": jumped_dirs, "mech": mech[:8],
        }
        if (n + 1) % 51 == 0:
            print(f"  ... {n + 1}/408 points ({time.time() - t0:.0f}s)")

    # P4': w-mirror (E-FB1-c: the input-reflection mirror (-w, +d, nu))
    pts = {tuple(map(F, p)) for p in grid}
    for (w, d, nu) in grid:
        w, d, nu = F(w), F(d), F(nu)
        if w == 1 and (-w, d, nu) in pts:
            mirror_pairs.append(((w, d, nu), (-w, d, nu)))

    print(f"\npoints done in {time.time() - t0:.1f}s; mirror check:")
    for a, b in mirror_pairs:
        if canonical(key_at(*a)) != canonical(key_at(*b)):
            mirror_bad.append((str(a), str(b)))

    wfa_total = sum(1 for v in results["points"].values() if v["wfa"])
    wtrop_total = sum(1 for v in results["points"].values() if v["jump"])

    print("\n=== VERDICT ===")
    print(f"W_FA 2 points: {wfa_total}; W_trop (KEY 2) points: "
          f"{wtrop_total}")
    print(f"wall&jump (TP): {tp}")
    print(f"falsifier A (wall, NO jump): {fa}  {fa_list}")
    print(f"falsifier B (jump, NOT wall): {fb}  {fb_list}")
    print(f"P5' raw-only stratum points (no KEY-2 jump, raw-diff): "
          f"{len(raw_only)}")
    nu_minus1_raw = [x for x in raw_only if x[2] == -1]
    print(f"   of which nu=-1: {len(nu_minus1_raw)}")
    others = [x[:2] for x in raw_only if x[2] != -1]
    print(f"   other raw-only points (PREDICTED NONE): {others}")
    print(f"P3' shadowed loci (calm predicted): {p3_points}")
    print(f"P4 mirror pairs: {len(mirror_pairs)}, mismatches: "
          f"{len(mirror_bad)} {mirror_bad[:5]}")
    print("VERDICT:", "P1' LAW CONFIRMED (W_trop == W_FA, refined)"
          if fa == 0 and fb == 0 else "P1' REFUTED -- see falsifiers")

    results["verdict"] = {
        "wfa": wfa_total, "wtrop": wtrop_total, "tp": tp, "fa": fa,
        "fb": fb, "fa_list": fa_list, "fb_list": fb_list,
        "p3": [list(x) for x in p3_points],
        "raw_only": [list(x) for x in raw_only],
        "mirror_pairs": len(mirror_pairs),
        "mirror_bad": [list(x) for x in mirror_bad],
        "elapsed_s": round(time.time() - t0, 1),
    }
    with open(os.path.join(HERE, "fb1b-results.json"), "w") as fh:
        json.dump(results, fh, indent=1, default=str)
    print(f"\nresults -> fb1-results.json "
          f"({time.time() - t0:.1f}s total)")


if __name__ == "__main__":
    main()
