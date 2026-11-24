#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""λ154 — FOURTH-NOTION: the 2⁴ structure-space census (unit 170).

PREREGISTRATION: report.md in this directory (frozen at commit 68327a1,
BEFORE any implementation or run).  Bars, falsifiers, the pre-committed
§2.1 structural pre-analysis + bar readings, the L0 pin spec, the
exception protocol, and the credits live there.

MACHINERY PROVENANCE (dated 2026-11-22; the `pins` mode byte-verifies
every copy against its emission source via ast source-segment
comparison / exact substring checks — a mismatch aborts the lane):

  COPIED VERBATIM from audits/lambda137-sheaf-prev/l137_sheaf.py
  (the frozen built-census emission code; itself the λ134 kv_probe
  lineage):
    - clip_interval        ~ l.116-126
    - seg_of_line          ~ l.129-151
    - seg_point / seg_t    ~ l.154-161
    - line_intersect       ~ l.164-172
    - fired_mus            ~ l.360-372   (the fired-only rule)
    - wall_class           ~ l.375-381   (DEAD / CK-const / SHEAF)
  PLUS exact-substring pins of the census EMISSION BLOCK (l.667-684,
  incl. `assert cls == "DEAD"` on the non-functional branch) and the
  ROW EMISSION (l.717-721, incl. `"sheaf_net": n_sheaf > 0`).

  COPIED VERBATIM from audits/lambda105-census-base-rate/
  base_rate_census.py (the frozen census; needed only by the
  verify mode's direct-evaluation route):
    - _load                ~ l.287-295  (the sanctioned exp-028 loader
                              idiom; main-guard verified λ105/λ115/
                              λ135/λ149)
    - universe_net         ~ l.309-318 (record params -> rp.Net)

NEVER IMPORTED: probe_l92.py, l78-fg-p1-verify2.py.  census.py not
imported (no replay leg — the built side only).  Frozen JSONs are
read-only.  `reps` is loaded lazily (verify mode only) via the
verbatim `_load` idiom; sys.dont_write_bytecode set at import.

EXACTNESS (F3): fractions.Fraction in EVERY notion decision, join
key, count, containment fraction, and bar comparison.  Floats appear
ONLY in timing records.

Modes:
  pins    — L0: the definitional pin (ast + substring verify) +
            substrate schema spot-assertions.  Writes
            l154-l0-pins.json.
  l1      — the pure join over the clean 8,821 (F1 gate; positive
            controls incl. the frozen 2³ table reproduction).
            Writes l154-l1-join.jsonl + l154-l1-summary.json.
  l2      — the 2⁴ table + 12 containments + 18 pairwise cells +
            sheaf-axis readings + both-way bar read + exception-
            protocol trigger detection.  Writes l154-l2-table.json.
  verify  — the conditional exception protocol (routes (a) raw-λ134-
            sidecar + (b) direct f-evaluation on a ≤20-net sample)
            and/or the beyond-spec sheaf spot check.  Writes
            l154-verify.json.
"""

import ast
import importlib.util
import json
import os
import sys
import time
from fractions import Fraction as F
from itertools import product as _product

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
L137_DIR = os.path.join(ROOT, "audits", "lambda137-sheaf-prev")
L137_CODE = os.path.join(L137_DIR, "l137_sheaf.py")
L137_CENSUS = os.path.join(L137_DIR, "l137-built-census.jsonl")
L149_DIR = os.path.join(ROOT, "audits", "lambda149-tri-notion")
L149_L1 = os.path.join(L149_DIR, "l149-l1-join.jsonl")
L149_L2 = os.path.join(L149_DIR, "l149-l2-cells.jsonl")
L149_L3 = os.path.join(L149_DIR, "l149-l3-table.json")
CENSUS = os.path.join(ROOT, "audits", "lambda105-census-base-rate",
                      "census-records.jsonl")
L105_CODE = os.path.join(ROOT, "audits", "lambda105-census-base-rate",
                         "base_rate_census.py")
SIDECAR = os.path.join(ROOT, "audits", "lambda134-wallkey-kv",
                       "jump-pieces-sidecar.jsonl")
E028 = os.path.join(ROOT, "experiments", "exp-028-hinge-expansions")

M_BOX = F(4)          # the census box [-4,4]^2 (base_rate_census l.87)

# ---------------- copied VERBATIM from l137_sheaf.py ----------------

def clip_interval(alpha, beta, lo, hi):
    """run_fg2.py l.124-134, verbatim (via kv_probe l.73-83)."""
    if alpha == 0:
        if lo <= beta <= hi:
            return (None, None)
        return ("empty",)
    l1 = (lo - beta) / alpha
    h1 = (hi - beta) / alpha
    if alpha < 0:
        l1, h1 = h1, l1
    return (l1, h1)


def seg_of_line(line, lo=-M_BOX, hi=M_BOX):
    """run_fg2.py l.137-160, verbatim (via kv_probe l.86-109)."""
    a1, a2, c = line
    if a2 != 0 and abs(a2) >= abs(a1):
        axis, alpha, beta = 0, -a1 / a2, -c / a2
        scale = (a1 * a1 + a2 * a2) / (a2 * a2)
    elif a1 != 0:
        axis, alpha, beta = 1, -a2 / a1, -c / a1
        scale = (a1 * a1 + a2 * a2) / (a1 * a1)
    else:
        return None
    iv = clip_interval(alpha, beta, lo, hi)
    if iv == ("empty",):
        return None
    l1, h1 = iv
    if l1 is None:
        l1, h1 = lo, hi
    tlo, thi = max(l1, lo), min(h1, hi)
    if tlo > thi:
        return None
    return {"axis": axis, "alpha": alpha, "beta": beta,
            "tlo": tlo, "thi": thi,
            "len2": (thi - tlo) * (thi - tlo) * scale}


def seg_point(seg, t):
    if seg["axis"] == 0:
        return (F(t), seg["alpha"] * t + seg["beta"])
    return (seg["alpha"] * t + seg["beta"], F(t))


def seg_t(seg, p):
    return p[seg["axis"]]


def line_intersect(l1, l2):
    """run_fg2.py l.173-180, verbatim (via kv_probe l.121-129)."""
    a1, a2, c1 = l1
    b1, b2, c2 = l2
    det = a1 * b2 - a2 * b1
    if det == 0:
        return None
    return ((a2 * c2 - c1 * b2) / det,
            (c1 * b1 - a1 * c2) / det)


def fired_mus(line, pieces):
    """The DISTINCT FIRED jump scalars μ of a wall (jump vector = μ·(a,b)
    — parallel to the normal by continuity; asserted).  The fired-only
    rule: zero-jump subsegments do not enter."""
    a, b = line[0], line[1]
    mus = set()
    for (u, v, d0, d1) in pieces:
        if (d0, d1) == (F(0), F(0)):
            continue
        assert d0 * b == d1 * a, "jump not parallel to wall normal"
        mu = d0 / a if a != 0 else d1 / b
        mus.add(mu)
    return mus


def wall_class(fired):
    """TRUE-class fired-only rule (the battery convention)."""
    if len(fired) == 0:
        return "DEAD"
    if len(fired) == 1:
        return "CK-const"
    return "SHEAF"


# -- copied VERBATIM from l137_sheaf.py (the κ_v candidate-inventory
# -- construction; needed by the verify mode's SEPARATION CHECK only —
# -- added by the dated route-(b) amendment below, the λ149 l3verify
# -- pattern: the inventory is the complete parameter-side kink
# -- superset on ANY box (λ134's F2); the DECISION stays direct
# -- f-evaluation, never parameter-side jump algebra) -----------------

def canonical_line(a1, a2, c):
    """reps.py l.96-101, verbatim (via kv_probe l.66-70)."""
    if a1 < 0 or (a1 == 0 and a2 < 0):
        return (-a1, -a2, -c)
    return (a1, a2, c)


def _gcd3(a, b, c):
    a, b, c = abs(a), abs(b), abs(c)
    while b:
        a, b = b, a % b
    while c:
        a, c = c, a % c
    return a


def norm_line(a1, a2, c):
    """kv_probe l.179-194, verbatim: primitive normalization (scale to
    coprime integers + canonical sign).  Unique key per GEOMETRIC line."""
    if (a1, a2) == (F(0), F(0)):
        return None
    dl = (a1.denominator * a2.denominator
          // _gcd3(a1.denominator, a2.denominator, 0))
    dl = dl * c.denominator // _gcd3(dl, c.denominator, 0)
    A1, A2, C = int(a1 * dl), int(a2 * dl), int(c * dl)
    g = _gcd3(A1, A2, C)
    assert g > 0
    return canonical_line(F(A1 // g), F(A2 // g), F(C // g))


def state_masked_forms_gen(W1, b1, W2, b2, s):
    """kv_probe l.132-144 generalized to (n1, n2): the masked affine
    form (r0, r1, bb) of every reader j under L1 state s.
    For n1 = 2 this is kv_probe's state_masked_forms verbatim."""
    n1 = len(W1)
    fs = []
    for j in range(len(W2)):
        r0 = F(0); r1 = F(0); bb = F(b2[j])
        for i in range(n1):
            if s[i] == 1:
                w = F(W2[j][i])
                r0 += w * F(W1[i][0])
                r1 += w * F(W1[i][1])
                bb += w * F(b1[i])
        fs.append((r0, r1, bb))
    return fs


def origin_lines_gen(W1, b1, W2, b2, outw):
    """kv_probe l.147-163 generalized: the candidate inventory (L1 unit
    walls of all nonzero-row units + per-L1-state mask lines of LIVE
    readers), canonicalized.  Complete by construction on any box."""
    n1 = len(W1)
    L1 = set()
    for i in range(n1):
        if (F(W1[i][0]), F(W1[i][1])) != (F(0), F(0)):
            L1.add(canonical_line(F(W1[i][0]), F(W1[i][1]), F(b1[i])))
    L2 = set()
    live = [j for j in range(len(outw)) if F(outw[j]) != 0]
    for s in _product((0, 1), repeat=n1):
        fs = state_masked_forms_gen(W1, b1, W2, b2, s)
        for j in live:
            (r0, r1, bb) = fs[j]
            if (r0, r1) != (F(0), F(0)):
                L2.add(canonical_line(r0, r1, bb))
    return L1, L2


def parse_params(pj):
    """kv_probe l.496-498, verbatim: census-record params → Fractions."""
    return ([[F(x) for x in row] for row in pj[0]], [F(x) for x in pj[1]],
            [[F(x) for x in row] for row in pj[2]], [F(x) for x in pj[3]],
            [F(x) for x in pj[4]])


# ------- copied VERBATIM from base_rate_census.py (verify mode) ------

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


reps = None            # set lazily in verify mode (the _load idiom)


def universe_net(params_n):
    """rp.Net construction matching fc1.random_net's layer layout."""
    W1, b1, W2, b2, outw = params_n
    return reps.rp.Net([2, 2, 2, 1], [
        ([[F(W1[0][0]), F(W1[0][1])], [F(W1[1][0]), F(W1[1][1])]],
         [F(b1[0]), F(b1[1])]),
        ([[F(W2[0][0]), F(W2[0][1])], [F(W2[1][0]), F(W2[1][1])]],
         [F(b2[0]), F(b2[1])]),
        ([[F(outw[0]), F(outw[1])]], [F(0)]),
    ])


# ---------------- L0: the exact-substring emission pins ---------------
# (the census-emission block inside run_census — l137_sheaf.py
# l.667-684 — and the row emission l.717-721; transcribed from the
# first-hand read of the frozen file; byte-exact substring pins)

CENSUS_EMISSION_BLOCK = '''        n_func = 0; n_sheaf = 0; n_ck = 0
        walls_out = {}
        for ln, d in kv["walls"].items():
            fired = fired_mus(ln, d["pieces"])
            cls = wall_class(fired)
            key = ",".join(str(x) for x in ln)
            walls_out[key] = {
                "functional": d["functional"],
                "cls": cls,
                "fired_mu": sorted(str(x) for x in fired)}
            if d["functional"]:
                n_func += 1
                if cls == "SHEAF":
                    n_sheaf += 1
                elif cls == "CK-const":
                    n_ck += 1
            else:
                assert cls == "DEAD"
'''

ROW_EMISSION_BLOCK = '''        row = {"net": rec["net"], "status": rec["status"],
               "flagged": bool(rec["stratum"]["flagged"]), "clean": clean,
               "n_inv_onbox": kv["n_walls_onbox"], "n_functional": n_func,
               "n_sheaf": n_sheaf, "n_ck": n_ck,
               "sheaf_net": n_sheaf > 0,
'''


def run_pins(out_path):
    fails = []
    t0 = time.time()
    src137 = open(L137_CODE, encoding="utf-8").read()
    src105 = open(L105_CODE, encoding="utf-8").read()

    # 1. ast source-segment comparison of the verbatim copies
    def seg_of(path_src, name):
        tree = ast.parse(path_src)
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef) and node.name == name:
                return ast.get_source_segment(path_src, node)
        return None

    checks = {}
    for fn in ("clip_interval", "seg_of_line", "seg_point", "seg_t",
               "line_intersect", "fired_mus", "wall_class",
               # the dated route-(b) amendment's verbatim additions:
               "canonical_line", "_gcd3", "norm_line",
               "state_masked_forms_gen", "origin_lines_gen",
               "parse_params"):
        mine = seg_of(open(__file__, encoding="utf-8").read(), fn)
        theirs = seg_of(src137, fn)
        ok = (mine is not None and theirs is not None
              and mine == theirs)
        checks["l137_sheaf.py::" + fn] = bool(ok)
        if not ok:
            fails.append("verbatim copy diverges: l137_sheaf.py::" + fn)
    for fn in ("_load", "universe_net"):
        mine = seg_of(open(__file__, encoding="utf-8").read(), fn)
        theirs = seg_of(src105, fn)
        ok = (mine is not None and theirs is not None
              and mine == theirs)
        checks["base_rate_census.py::" + fn] = bool(ok)
        if not ok:
            fails.append("verbatim copy diverges: base_rate_census.py::"
                         + fn)

    # 2. exact-substring pins of the census emission blocks
    for label, block in (("census_emission_block_l667-684",
                          CENSUS_EMISSION_BLOCK),
                         ("row_emission_block_l717-721",
                          ROW_EMISSION_BLOCK),
                         ("sheaf_net_line", '               "sheaf_net": '
                                             'n_sheaf > 0,\n'),
                         ("dead_assert_line",
                          '                assert cls == "DEAD"\n')):
        ok = block in src137
        checks[label] = bool(ok)
        if not ok:
            fails.append("substring pin not found in l137_sheaf.py: "
                         + label)

    # 3. substrate schema spot-assertions (heads, first-hand)
    with open(L137_CENSUS) as f:
        r = json.loads(f.readline())
    for k in ("net", "status", "flagged", "clean", "n_inv_onbox",
              "n_functional", "n_sheaf", "n_ck", "sheaf_net",
              "census_n_functional", "census_n_walls", "census_n_onbox",
              "walls", "kv_seconds"):
        if k not in r:
            fails.append("λ137 census record missing field: " + k)
    w0 = next(iter(r["walls"].values()))
    for k in ("functional", "cls", "fired_mu"):
        if k not in w0:
            fails.append("λ137 census wall record missing field: " + k)
    with open(L149_L1) as f:
        r1 = json.loads(f.readline())
    for k in ("net", "flat_rich", "stratum", "any_sheaf", "n_sheaf",
              "n_ck", "n_functional_kv", "census_box_exceeds_certified"):
        if k not in r1:
            fails.append("l149-l1-join record missing field: " + k)
    with open(L149_L2) as f:
        r2 = json.loads(f.readline())
    for k in ("net", "cells_box2", "cells_box4", "flat_cells_box2",
              "flat_cells_box4"):
        if k not in r2:
            fails.append("l149-l2-cells record missing field: " + k)
    schema_ok = not fails

    out = {"mode": "pins", "wall_seconds": time.time() - t0,
           "verbatim_ast_checks": checks,
           "substring_pins": {k: v for k, v in checks.items()
                              if k.startswith(("census_", "row_", "sheaf_",
                                               "dead_"))},
           "schema_ok": schema_ok, "fails": fails}
    with open(out_path, "w") as f:
        json.dump(out, f, indent=1, default=str)
    print(json.dumps({k: out[k] for k in
                      ("mode", "wall_seconds", "schema_ok", "fails")},
                     indent=1))
    print("verbatim checks:", sum(checks.values()), "/", len(checks),
          "pass")
    return out, fails


# ---------------- L1: the pure join -----------------------------------

def _load_jsonl(path, key="net"):
    out = {}
    with open(path) as f:
        for line in f:
            d = json.loads(line)
            out[d[key]] = d
    return out


def run_l1(out_path, summary_path):
    t0 = time.time()
    fails = []

    # ---- substrate recount (never memory)
    n_tot = n_ok = n_bf = n_flag = 0
    clean_ids = set()
    bf_flagged = 0
    with open(CENSUS) as f:
        for line in f:
            r = json.loads(line)
            n_tot += 1
            if r["status"] == "ok":
                n_ok += 1
            elif r["status"] == "build_fail":
                n_bf += 1
            fl = bool(r["stratum"]["flagged"])
            if fl:
                n_flag += 1
                if r["status"] == "build_fail":
                    bf_flagged += 1
            if r["status"] == "ok" and not fl:
                clean_ids.add(r["net"])
    facts = {"records": n_tot, "ok": n_ok, "build_fail": n_bf,
             "flagged": n_flag, "build_fail_among_flagged": bf_flagged,
             "clean_denominator": len(clean_ids)}
    for k, v in (("records", 10000), ("ok", 9860), ("build_fail", 140),
                 ("flagged", 1179), ("clean_denominator", 8821)):
        if facts[k] != v:
            fails.append(f"substrate recount: {k}={facts[k]} != {v}")
    if bf_flagged != 140:
        fails.append("the 140 build_fail lines are not all flagged "
                     f"({bf_flagged})")

    # ---- the three frozen columns
    l1map = _load_jsonl(L149_L1)
    l2map = _load_jsonl(L149_L2)
    l137map = {}
    with open(L137_CENSUS) as f:
        for line in f:
            d = json.loads(line)
            l137map[d["net"]] = d
    if set(l1map) != clean_ids:
        fails.append("l149-l1-join net set != clean denominator "
                     f"({len(l1map)} vs {len(clean_ids)})")
    if set(l2map) != clean_ids:
        fails.append("l149-l2-cells net set != clean denominator "
                     f"({len(l2map)} vs {len(clean_ids)})")
    missing_l137 = clean_ids - set(l137map)
    unmapped = len(missing_l137)

    # ---- the join + the notion booleans
    rows = []
    n_any_sheaf_mismatch = 0
    tri = {}                      # the 2^3 positive control
    n_iv = 0
    for net in sorted(clean_ids):
        if net not in l137map:
            continue              # counted in unmapped; F1 gate below
        a = l1map[net]
        b = l2map[net]
        c = l137map[net]
        i = bool(a["flat_rich"])
        ii = bool(b["flat_cells_box2"] > 0)
        iii = bool(a["stratum"] == "structural-in-pocket") and ii
        iv = bool(c["sheaf_net"])
        if bool(a["any_sheaf"]) != iv:
            n_any_sheaf_mismatch += 1
        if iv:
            n_iv += 1
        tri["%d%d%d" % (int(i), int(ii), int(iii))] = \
            tri.get("%d%d%d" % (int(i), int(ii), int(iii)), 0) + 1
        rows.append({"net": net, "conc": i, "cc": ii, "pocket": iii,
                     "sheaf": iv,
                     "nf": a["n_functional_kv"],
                     "box_exceeds":
                         bool(a["census_box_exceeds_certified"])})
    for k in ("000", "001", "010", "011", "100", "101", "110", "111"):
        tri.setdefault(k, 0)

    # ---- positive controls (frozen targets)
    l3 = json.load(open(L149_L3))
    want_tri = l3["table_2pow3"]
    for k, v in want_tri.items():
        if tri[k] != v:
            fails.append(f"tri-cell {k}: {tri[k]} != frozen {v}")
    want_marg = {k: v["count"] for k, v in l3["marginals"].items()}
    got_marg = {"concurrence": sum(1 for r in rows if r["conc"]),
                "constant_cell": sum(1 for r in rows if r["cc"]),
                "pocket": sum(1 for r in rows if r["pocket"])}
    for k, v in want_marg.items():
        if got_marg[k] != v:
            fails.append(f"tri-marginal {k}: {got_marg[k]} != frozen {v}")
    if n_iv != 1214:
        fails.append(f"sheaf marginal {n_iv} != λ137 frozen R2 1214")

    # ---- F1: join key mismatch > 0.1% of the denominator
    f1_n = unmapped + n_any_sheaf_mismatch
    f1_frac = F(f1_n, len(clean_ids))
    f1_fired = f1_frac > F(1, 1000)

    with open(out_path, "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    summary = {"mode": "l1", "records": len(rows),
               "wall_seconds": time.time() - t0,
               "substrate_facts": facts,
               "unmapped_nets": unmapped,
               "any_sheaf_vs_sheaf_net_mismatches":
                   n_any_sheaf_mismatch,
               "f1_join_mismatch_count": f1_n,
               "f1_fraction": str(f1_frac),
               "f1_fires": bool(f1_fired),
               "tri_positive_control": tri,
               "marginals": got_marg,
               "fails": fails}
    with open(summary_path, "w") as f:
        json.dump(summary, f, indent=1, default=str)
    print(json.dumps({k: summary[k] for k in
                      ("records", "unmapped_nets",
                       "any_sheaf_vs_sheaf_net_mismatches",
                       "f1_fires", "marginals", "fails")}, indent=1))
    if fails or f1_fired:
        sys.stderr.write("L1 FAILURES:\n" + "\n".join(map(str, fails))
                         + ("\nF1 FIRES — descope per prereg\n"
                            if f1_fired else "\n"))
    return summary, fails, f1_fired


# ---------------- L2: the 2^4 table + bars ----------------------------

STRUCTURAL_EMPTY = ["0010", "0011", "1010", "1011", "0111", "1111"]
AXES = ["conc", "cc", "pocket", "sheaf"]
UNORDERED_PAIRS = [("conc", "cc"), ("conc", "pocket"),
                   ("conc", "sheaf"), ("cc", "pocket"),
                   ("cc", "sheaf"), ("pocket", "sheaf")]
DEFINITIONAL = {("pocket", "cc"), ("pocket", "sheaf"),
                ("sheaf", "pocket")}


def run_l2(in_path, out_path):
    t0 = time.time()
    rows = _load_jsonl(in_path)
    D = len(rows)
    fails = []

    tab = {}
    for r in rows.values():
        key = "%d%d%d%d" % (int(r["conc"]), int(r["cc"]),
                            int(r["pocket"]), int(r["sheaf"]))
        tab[key] = tab.get(key, 0) + 1
    for k in ("%d%d%d%d" % (i, j, k, m) for i in (0, 1) for j in (0, 1)
              for k in (0, 1) for m in (0, 1)):
        tab.setdefault(k, 0)

    # the structural-empty machinery check (S-3)
    for k in STRUCTURAL_EMPTY:
        if tab[k] != 0:
            fails.append(f"structural-empty cell {k} has population "
                         f"{tab[k]} — instrument defect (F0-class)")

    marg = {a: sum(1 for r in rows.values() if r[a]) for a in AXES}

    # ---- the 12 ordered pairwise containments
    containments = {}
    for (A, B) in UNORDERED_PAIRS:
        for (X, Y) in ((A, B), (B, A)):
            nA = marg[X]
            nAB = sum(1 for r in rows.values() if r[X] and r[Y])
            exc = sorted(r["net"] for r in rows.values()
                         if r[X] and not r[Y])
            fr = F(nAB, nA) if nA else None
            containments[f"{X}=>{Y}"] = {
                "statement": f"{X} => {Y}",
                "definitional": (X, Y) in DEFINITIONAL,
                "|A|": nA, "|A_and_B|": nAB,
                "|exceptions|": len(exc), "exceptions": exc,
                "fraction": {"n": nAB, "d": nA, "str": str(fr)}
                if fr is not None else None,
                "frac": fr}

    # ---- the 18 pairwise cells (6 overlaps + 12 differences)
    pairwise = {}
    for (A, B) in UNORDERED_PAIRS:
        n = sum(1 for r in rows.values() if r[A] and r[B])
        pairwise[f"{A}_and_{B}"] = {
            "count": n, "fraction": str(F(n, D)),
            "structural_empty": (A == "pocket" and B == "sheaf")}
    for (A, B) in ((X, Y) for (X, Y) in
                   [(a, b) for p in UNORDERED_PAIRS
                    for a, b in (p, p[::-1])]):
        n = sum(1 for r in rows.values() if r[A] and not r[B])
        pairwise[f"{A}_not_{B}"] = {
            "count": n, "fraction": str(F(n, D)),
            "structural_empty": (A == "pocket" and B == "cc")}

    # ---- sheaf-axis readings the bar names
    sheaf_readings = {}
    unions = {"conc|cc": ("conc", "cc"),
              "conc|pocket": ("conc", "pocket"),
              "cc|pocket": ("cc", "pocket"),
              "conc|cc|pocket": ("conc", "cc", "pocket")}
    nsheaf = marg["sheaf"]
    for label, axes in unions.items():
        n = sum(1 for r in rows.values()
                if r["sheaf"] and any(r[a] for a in axes))
        sheaf_readings[f"sheaf=>({label})"] = {
            "statement": f"sheaf => ({' or '.join(axes)})",
            "|A|": nsheaf, "|A_and_B|": n,
            "exceptions": sorted(r["net"] for r in rows.values()
                                 if r["sheaf"]
                                 and not any(r[a] for a in axes)),
            "frac": F(n, nsheaf)}
    tri_dist = {}
    for r in rows.values():
        k3 = "%d%d%d" % (int(r["conc"]), int(r["cc"]),
                         int(r["pocket"]))
        if r["sheaf"]:
            tri_dist[k3] = tri_dist.get(k3, 0) + 1
    for k in ("000", "001", "010", "011", "100", "101", "110", "111"):
        tri_dist.setdefault(k, 0)

    # ---- descriptive co-reports
    bands = {}
    for r in rows.values():
        b = ("0" if r["nf"] == 0 else "1-2" if r["nf"] <= 2
             else "3-4" if r["nf"] <= 4 else "5+")
        d = bands.setdefault(b, {"n": 0, **{a: 0 for a in AXES}})
        d["n"] += 1
        for a in AXES:
            if r[a]:
                d[a] += 1
    strata = {}
    for r in rows.values():
        s = "box_exceeds" if r["box_exceeds"] else "census_complete"
        d = strata.setdefault(s, {"n": 0, **{a: 0 for a in AXES}})
        d["n"] += 1
        for a in AXES:
            if r[a]:
                d[a] += 1

    # ---- the bar read (§2.1 pre-committed; both ways)
    pct1, pct99 = F(1, 100), F(99, 100)
    empirical_marginal = ["sheaf=>conc", "sheaf=>cc", "conc=>sheaf",
                          "cc=>sheaf"]
    lit_nested_via = [k for k, v in containments.items()
                      if v["frac"] is not None and v["frac"] >= pct99]
    sub_nested_via = [k for k in empirical_marginal
                      if containments[k]["frac"] >= pct99]
    sub_nested_via += [k for k, v in sheaf_readings.items()
                       if v["frac"] >= pct99]
    below1 = [k for k, v in pairwise.items()
              if not v["structural_empty"] and F(v["count"], D) < pct1]
    sub_independent_fires = (len(below1) == 0)

    # exception protocol triggers: any containment in [99%, 100%)
    triggers = [k for k, v in containments.items()
                if v["frac"] is not None
                and pct99 <= v["frac"] < 1]
    triggers += [k for k, v in sheaf_readings.items()
                 if pct99 <= v["frac"] < 1]

    if sub_nested_via:
        headline = ("BAR-FOURTH-NESTED fires (substantive): "
                    + ", ".join(sub_nested_via))
    elif sub_independent_fires:
        headline = ("BAR-FOURTH-INDEPENDENT fires (substantive): all "
                    "16 non-structural pairwise cells >= 1%")
    else:
        headline = ("GRADED third branch: neither substantive bar "
                    "fires — the measured 2^4 lattice is reported, "
                    "never elevated")

    out = {"mode": "l2", "denominator": D,
           "wall_seconds": time.time() - t0,
           "table_2pow4": tab,
           "structural_empty_cells": STRUCTURAL_EMPTY,
           "marginals": {a: {"count": marg[a],
                             "fraction": str(F(marg[a], D))}
                         for a in AXES},
           "containments": {k: {kk: vv for kk, vv in v.items()
                                if kk != "frac"}
                            for k, v in containments.items()},
           "pairwise_cells": pairwise,
           "sheaf_axis_readings": {k: {kk: (str(vv) if isinstance(
               vv, F) else vv) for kk, vv in v.items()}
               for k, v in sheaf_readings.items()},
           "sheaf_over_tri_cells": tri_dist,
           "n_functional_bands": bands,
           "census_complete_vs_box_exceeds": strata,
           "bar_read": {
               "literal_nested": {
                   "fires": bool(lit_nested_via), "via": lit_nested_via},
               "literal_independent": {
                   "fires": False,
                   "note": "unsatisfiable as written: two structural "
                           "pairwise cells are exactly empty (pocket∧"
                           "sheaf; pocket∧¬cc — §2.1 S-3/S-4)"},
               "substantive_nested": {
                   "fires": bool(sub_nested_via), "via": sub_nested_via},
               "substantive_independent": {
                   "fires": sub_independent_fires,
                   "cells_below_1pct": below1},
               "headline": headline},
           "exception_protocol_triggers": triggers,
           "fails": fails}
    with open(out_path, "w") as f:
        json.dump(out, f, indent=1, default=str)
    print(json.dumps({"denominator": D, "table_2pow4": tab,
                      "marginals": out["marginals"],
                      "bar_read": out["bar_read"],
                      "exception_protocol_triggers": triggers,
                      "fails": fails}, indent=1, default=str))
    return out, fails


# ---------------- verify: the exception protocol ----------------------

def _side_grad_direct(f, p, nvec, eps, others, sgn):
    """One-sided affine gradient of f at wall point p, side sgn, by
    DIRECT exact f-evaluation.  Validity: q = p + sgn*eps*nvec is
    unseparated from p by every OTHER candidate-inventory line (the
    complete parameter-side kink superset on ANY box — λ134's F2; the
    DATED route-(b) amendment after the net-71 box-edge catch: the
    census's on-box keys are complete only INSIDE the census box, so a
    wall coincident with the box edge (e.g. y=4) had an undecidable
    + side — the full inventory closes it), and the δ-probe points
    q+δe_i (δ = eps/16) are likewise unseparated from q.  Returns None
    on any invalidity."""
    q = (p[0] + sgn * eps * nvec[0], p[1] + sgn * eps * nvec[1])
    for ln2 in others:
        v1 = ln2[0] * p[0] + ln2[1] * p[1] + ln2[2]
        v2 = ln2[0] * q[0] + ln2[1] * q[1] + ln2[2]
        if v1 == 0 or v2 == 0:
            return None
        if (v1 > 0) != (v2 > 0):
            return None
    d = eps / 16
    pts = [(q[0] + d, q[1]), (q[0], q[1] + d)]
    for pt in pts:
        for ln2 in others:
            v1 = ln2[0] * q[0] + ln2[1] * q[1] + ln2[2]
            v2 = ln2[0] * pt[0] + ln2[1] * pt[1] + ln2[2]
            if v1 == 0 or v2 == 0:
                return None
            if (v1 > 0) != (v2 > 0):
                return None
    g1 = (f(pts[0]) - f(q)) / d
    g2 = (f(pts[1]) - f(q)) / d
    return (g1, g2)


def _direct_jump(f, line, p, others):
    """The two-sided gradient jump of f across `line` at p by direct
    exact evaluation, with a two-rung ε-ladder agreement requirement.
    Returns the jump (d0, d1) or the string 'AMBIGUOUS'."""
    a, b = line[0], line[1]
    prev = None
    for k in range(1, 15):
        eps = F(1, 2 ** k)
        gp = _side_grad_direct(f, p, (a, b), eps, others, 1)
        gm = _side_grad_direct(f, p, (a, b), eps, others, -1)
        if gp is None or gm is None:
            prev = None
            continue
        J = (gp[0] - gm[0], gp[1] - gm[1])
        if prev is not None and J == prev:
            return J
        prev = J
    return "AMBIGUOUS"


def _parse_key(key):
    return tuple(F(x) for x in key.split(","))


def run_verify(out_path, sample_nets, beyond=False):
    """Routes (a) raw-λ134-sidecar and (b) direct f-evaluation, on the
    declared ≤20-net sample (first in net-id order)."""
    global reps
    t0 = time.time()
    fails = []
    sample = sorted(sample_nets)[:20]
    cap_note = (f"sample capped at 20 of {len(sample_nets)}"
                if len(sample_nets) > 20 else "full exception list "
                "sampled")

    # λ137 census + census-records params + sidecar for the sample
    l137 = {}
    with open(L137_CENSUS) as f:
        for line in f:
            d = json.loads(line)
            if d["net"] in sample:
                l137[d["net"]] = d
    params = {}
    with open(CENSUS) as f:
        for line in f:
            r = json.loads(line)
            if r["net"] in sample:
                params[r["net"]] = r["params"]
    sidecar = {}
    with open(SIDECAR) as f:
        for line in f:
            d = json.loads(line)
            if d["net"] in sample:
                sidecar[d["net"]] = d["walls"]

    fc1 = _load("fc1", os.path.join(E028, "run_fc1.py"))
    reps = fc1.reps

    results = {}
    n_cls_disagree = n_mu_disagree = n_ambiguous = 0
    for net in sample:
        walls137 = l137[net]["walls"]
        rec = {"route_a_sidecar": {}, "route_b_direct": {},
               "sheaf_flag_census": bool(l137[net]["sheaf_net"])}
        # ---- route (a): RAW λ134 sidecar pieces -> fired_mus/wall_class
        cls_a = {}
        sw = sidecar[net]
        if set(sw.keys()) != set(walls137.keys()):
            fails.append(f"net {net}: sidecar wall keys != census keys")
        for key, sd in sw.items():
            line = _parse_key(key)
            pieces = [(F(p[0]), F(p[1]), F(p[2]), F(p[3]))
                      for p in sd["pieces"]]
            mus = fired_mus(line, pieces)
            cls_a[key] = {"cls": wall_class(mus),
                          "fired_mu": sorted(str(x) for x in mus)}
            if cls_a[key]["cls"] != walls137[key]["cls"]:
                n_cls_disagree += 1
                fails.append(f"net {net} wall {key}: sidecar class "
                             f"{cls_a[key]['cls']} != census "
                             f"{walls137[key]['cls']}")
            elif cls_a[key]["fired_mu"] != walls137[key]["fired_mu"]:
                n_mu_disagree += 1
                fails.append(f"net {net} wall {key}: sidecar fired_mu "
                             "!= census fired_mu")
        sheaf_a = any(v["cls"] == "SHEAF" for v in cls_a.values())
        rec["route_a_sidecar"] = {
            "sheaf_flag": sheaf_a,
            "agree": sheaf_a == rec["sheaf_flag_census"],
            "per_wall": cls_a}
        if not rec["route_a_sidecar"]["agree"]:
            fails.append(f"net {net}: route (a) sheaf flag disagrees")

        # ---- route (b): direct exact f-evaluation
        net_obj = universe_net(params[net])

        def f(x):
            return reps.net_eval(net_obj, x)
        # DATED route-(b) amendment (the net-71 box-edge catch; the
        # λ149 l3verify precedent class): the separation inventory is
        # now the FULL parameter-side candidate kink superset —
        # origin_lines_gen, then dedup by norm_line, exactly
        # kv_census_gen's own construction (l137_sheaf.py l.306-311) —
        # which is complete on ANY box (λ134's F2).  The census's
        # on-box wall keys are complete only INSIDE the census box,
        # so a wall coincident with the box edge (net 71's y=4) had
        # an undecidable side.  The DECISION stays direct
        # f-evaluation; each census key must be an inventory member
        # (per-key positive control).
        W1p, b1p, W2p, b2p, outwp = parse_params(params[net])
        L1s, L2s = origin_lines_gen(W1p, b1p, W2p, b2p, outwp)
        inv_lines = []
        for ln in sorted(L1s | L2s):
            nl = norm_line(*ln)
            if nl is not None:
                inv_lines.append(nl)
        cls_b = {}
        for key in sorted(walls137.keys()):
            line = _parse_key(key)
            if line not in inv_lines:
                fails.append(f"net {net} wall {key}: census on-box key "
                             "not in the parameter-side inventory")
            others = [l2 for l2 in inv_lines if l2 != line]
            seg = seg_of_line(line)
            sd = sw[key]
            mus = set()
            ambiguous = 0
            for (u, v) in [(F(p[0]), F(p[1])) for p in sd["pieces"]]:
                t = (u + v) / 2
                p = seg_point(seg, t)
                J = _direct_jump(f, line, p, others)
                if J == "AMBIGUOUS":
                    ambiguous += 1
                    continue
                d0, d1 = J
                if (d0, d1) == (F(0), F(0)):
                    continue
                assert d0 * line[1] == d1 * line[0], \
                    "direct jump not parallel to wall normal"
                mu = d0 / line[0] if line[0] != 0 else d1 / line[1]
                mus.add(mu)
            cls_b[key] = {"cls": wall_class(mus),
                          "fired_mu": sorted(str(x) for x in mus),
                          "n_ambiguous_subseg": ambiguous}
            if ambiguous:
                n_ambiguous += ambiguous
            if (cls_b[key]["cls"] != walls137[key]["cls"]
                    or cls_b[key]["fired_mu"]
                    != walls137[key]["fired_mu"]):
                fails.append(f"net {net} wall {key}: direct route "
                             f"{cls_b[key]} != census "
                             f"{walls137[key]['cls']}/"
                             f"{walls137[key]['fired_mu']}")
        sheaf_b = any(v["cls"] == "SHEAF" for v in cls_b.values())
        rec["route_b_direct"] = {
            "sheaf_flag": sheaf_b,
            "agree": sheaf_b == rec["sheaf_flag_census"],
            "per_wall": cls_b}
        if not rec["route_b_direct"]["agree"]:
            fails.append(f"net {net}: route (b) sheaf flag disagrees")
        results[net] = rec

    n_agree = sum(1 for r in results.values()
                  if r["route_a_sidecar"]["agree"]
                  and r["route_b_direct"]["agree"])
    out = {"mode": "verify", "beyond_spec": bool(beyond),
           "sample": sample, "cap_note": cap_note,
           "wall_seconds": time.time() - t0,
           "n_nets": len(sample),
           "n_nets_both_routes_agree": n_agree,
           "n_cls_disagree_route_a": n_cls_disagree,
           "n_mu_disagree_route_a": n_mu_disagree,
           "n_ambiguous_subsegments_route_b": n_ambiguous,
           "results": results, "fails": fails}
    with open(out_path, "w") as f:
        json.dump(out, f, indent=1, default=str)
    print(json.dumps({k: out[k] for k in
                      ("mode", "beyond_spec", "n_nets",
                       "n_nets_both_routes_agree",
                       "n_cls_disagree_route_a",
                       "n_mu_disagree_route_a",
                       "n_ambiguous_subsegments_route_b", "fails")},
                     indent=1, default=str))
    return out, fails


# ---------------- exception nets from the L2 table ---------------------

def exception_nets_from_table(l2_table_path):
    """The union of exception lists over the triggered containments
    (the pre-committed protocol population)."""
    t = json.load(open(l2_table_path))
    nets = []
    for k in t["exception_protocol_triggers"]:
        src = t["containments"].get(k) or t["sheaf_axis_readings"][k]
        nets += src["exceptions"]
    return sorted(set(nets))


# ---------------- main ------------------------------------------------

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "pins"
    if mode == "pins":
        _, fails = run_pins(os.path.join(HERE, "l154-l0-pins.json"))
        sys.exit(1 if fails else 0)
    elif mode == "l1":
        _, fails, f1 = run_l1(
            os.path.join(HERE, "l154-l1-join.jsonl"),
            os.path.join(HERE, "l154-l1-summary.json"))
        sys.exit(1 if (fails or f1) else 0)
    elif mode == "l2":
        _, fails = run_l2(os.path.join(HERE, "l154-l1-join.jsonl"),
                         os.path.join(HERE, "l154-l2-table.json"))
        sys.exit(1 if fails else 0)
    elif mode == "verify":
        l2path = os.path.join(HERE, "l154-l2-table.json")
        beyond = "--beyond" in sys.argv
        if beyond:
            # the beyond-spec spot check: first 20 sheaf nets in net-id
            # order (the population the fourth axis carries)
            rows = _load_jsonl(os.path.join(HERE, "l154-l1-join.jsonl"))
            nets = sorted(n for n, r in rows.items() if r["sheaf"])
        else:
            nets = exception_nets_from_table(l2path)
            if not nets:
                print("NO exception-protocol trigger — nothing owed "
                      "(use --beyond for the spot check)")
                sys.exit(0)
        _, fails = run_verify(os.path.join(HERE, "l154-verify.json"),
                              nets, beyond=beyond)
        sys.exit(1 if fails else 0)
    else:
        sys.exit("unknown mode: " + mode)
