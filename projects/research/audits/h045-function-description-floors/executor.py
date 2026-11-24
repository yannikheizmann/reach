#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""executor.py — P-M45: two-part description floors for the
FUNCTION (H045): canonical-form near-optimality + shared codes.

Frozen prereg: audits/h045-function-description-floors/skeleton.md
(committed BEFORE this file; sha16 of both recorded in STATE.md at
registration). Hypothesis record:
hypotheses/H045-function-description-floors.md (scan SCOPED-NOVEL;
riders §7 BINDING: triple reporting, parameter-side siding, never
claim canonical forms new, K_mach quantified).

Bars W-H45 / K-H45 / X-H45 verbatim in skeleton §6. Exit 0 clean /
1 X-H45 / 2 crash. P-DET: full measurement twice in-process,
byte-identical. No floats/timestamps in results-h045.json;
Fractions as canonical "num/den" strings.

Registration-time notes (clock-read 2026-11-22 22:27 CET —
the skeleton's freeze stamp reads 2026-11-24, a recorded erratum,
never shopped):

(1) The RESTRICTION WELL-DEFINEDNESS claim (skeleton §4: a
real-pattern region is convex, hence lies in one piece) is
TESTED at run time — two stored patterns restricting to the same
real-pattern but mapping to different pieces falsify the
registered claim and CRASH (exit 2, X-class), never silently
coerced.

(2) BOX PINNING (skeleton §9 AMENDMENT 1): all codes are computed
on the PINNED COMMON BOX [-2,2]^2 = the WP-H comparison box
(WP-H BOX = 2, frozen binding). First-hand smoke finding: the
machinery's native certified boxes are PER-NET (net 7 M = 9/2,
net 22 M = 4; net 22's function is NOT constant on its own box
below y = -2) — the λ78 f-equality datum is box-scoped, and the
floor code is canonical for (function, box). The pin is a
runtime override of tropics.certified_box HERE (pinned reps.py
untouched), sound because the certificate formula
M = 2 + M0 + M2 >= 2 guarantees every native box contains
[-2,2]^2; each net's native M is recorded as provenance.

(3) C2 RE-SCOPE (skeleton §9 AMENDMENT 2): BOTH cancellation
constructions (naive ReLU(s) - ReLU(s) and the scale
ReLU(ReLU(s)) - (1/2) ReLU(ReLU(2s))) yield walls_canon = 0 —
R's stored wall set is already function-relevant on them; no
stored phantom wall is constructible by these routes. C2 is the
DEGENERATE CONSISTENCY control (canon == floor == the trivial
code); the phantom-wall axis is measured by the corpus tally
(walls_canon - walls_floor).

Bit-cost convention (skeleton §3, frozen):
  C(v)  = |num|.bit_length() + den.bit_length()   (v=num/den
          lowest terms, den>0; ints as n/1; v=0 -> 1)
  C(L)  = sum C(x) + len(L).bit_length() + 1      (self-delimit)
K_mach = 64 bits (the machinery constant; comparisons below it
are machinery-dominated, per K-H45).

C1 hand-check (frozen expected values, derived by hand at
registration; the machinery's term shape is NESTED — (gradient
tuple, constant) — introspected first-hand): the single-kink net
f = ReLU(x-y) on [2,2,2,1] has floor payload  walls=[[1,-1,0]],
table=[2,0,0,1,1], term_table=[((0,0),0),((1,-1),0)], n=[2]  and
L_floor = 55 bits (10 walls-part + 13 table-part + 23 terms-part
[9 + 11 + header 3] + 5 count-part + 4 outer header). The smoke's
own battery caught this orchestrator hand-count erratum (the
first derivation missed the +1 in the two inner count headers,
giving 53; the encoder is right, the hand count was wrong —
re-derived by hand, never shopped). C2 (re-scoped, AMENDMENT 2):
the scale-cancellation net  out = ReLU(ReLU(s)) - (1/2)
ReLU(ReLU(2s)) == 0  with s = x+y — R stores ZERO walls for it
(already function-relevant); canon == floor == the trivial code.
C3: ReLU(x-1)+ReLU(x+1)-2ReLU(x) on [2,3,3,1] revisits term 0 on
two non-adjacent pieces (floor term table holds it ONCE; canon
stores 4; walls at x = -1, 0, 1 all interior to the box).
"""

import importlib.util
import json
import os
import sys
import time
import hashlib
import traceback
from fractions import Fraction as F

# WP-H clears sys.argv at import (its line 60): capture first.
SMOKE_ONLY = ("--smoke" in sys.argv)

ROOT = "/Users/yannikheizmann/github/research"
OUTJSON = os.path.join(ROOT, "audits", "h045-function-description-floors",
                       "results-h045.json")
REPORT = os.path.join(ROOT, "audits", "h045-function-description-floors",
                      "report.md")
CEILING_S = 900
K_MACH = 64


def _sha16(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()[:16]


PINS = {
    "audits/l78-fg-p1-verify2.py": "50349696aa510ade",
    "audits/l78-fg-p1-audit-results.json": "8d4a15a35bb31123",
    "audits/l78-fg-p1-verify-results.json": "3b9d206840101aa5",
    "audits/wp-harness-protocol/executor.py": "4c94b6a9390c8a7a",
    "experiments/exp-018-exact-rep-efficiency/reps.py":
        "25b56075435dc402",
    "experiments/exp-013-nu-family-phase-diagram/run_exp013.py":
        "1ca299738abdd867",
}
for _rel, _pin in PINS.items():
    _got = _sha16(os.path.join(ROOT, _rel))
    if _got != _pin:
        raise SystemExit(f"SHA-PIN VIOLATION: {_rel} {_got} != {_pin}")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


WPH = _load("wph_executor", os.path.join(
    ROOT, "audits", "wp-harness-protocol", "executor.py"))
rp = WPH.CEN.rp
R = _load("reps_mod", os.path.join(
    ROOT, "experiments", "exp-018-exact-rep-efficiency", "reps.py"))
M13 = _load("run_exp013", os.path.join(
    ROOT, "experiments", "exp-013-nu-family-phase-diagram",
    "run_exp013.py"))
import ast  # noqa: E402


# ---- BOX PINNING (skeleton §9 AMENDMENT 1; clock-read          ---------
# ---- 2026-11-22 22:27 CET)                                     ---------
# All three codes are computed on the PINNED COMMON BOX [-2,2]^2 —
# the WP-H comparison box (BOX = 2, frozen binding) on which the
# λ78 f-equality datum lives. Native certified boxes are PER-NET
# (M = 2 + M0 + M2 >= 2, so [-2,2]^2 is always contained — the
# pin is sound by the certificate formula); native M is recorded
# per net as provenance. Pinned reps.py itself is UNTOUCHED.
FIXED_BOX_M = F(2)
FIXED_BIG = [((F(1), F(0)), F(2)), ((F(-1), F(0)), F(2)),
            ((F(0), F(1)), F(2)), ((F(0), F(-1)), F(2))]
_NATIVE_CERTIFIED_BOX = R.tropics.certified_box


def _pinned_certified_box(net):
    return (list(FIXED_BIG), FIXED_BOX_M)


R.tropics.certified_box = _pinned_certified_box


# ---- lambda-78 witness generator (the P-G43 protocol verbatim) --------
def _load_verify2_net_n():
    path = os.path.join(ROOT, "audits", "l78-fg-p1-verify2.py")
    with open(path, "r") as fh:
        tree = ast.parse(fh.read())
    keep = [n for n in tree.body if isinstance(n, ast.FunctionDef)
            and n.name in ("lcg", "make_net", "net_n")]
    if len(keep) != 3:
        raise SystemExit("verify2 ast-extraction: expected 3 FunctionDefs")
    ns = {"F": F, "rp": rp}
    exec(compile(ast.Module(body=keep, type_ignores=[]), path, "exec"),
         ns)
    return ns["net_n"]


NET_N = _load_verify2_net_n()


def witness_seed(src):
    return 20261120 if src == "frozen-sub" else 20261122


# ---- bit-cost convention (skeleton §3) ----------------------------------
def c_rat(v):
    v = F(v)
    return abs(v.numerator).bit_length() + v.denominator.bit_length()


def c_atom(x):
    if isinstance(x, (list, tuple)):
        vals = list(x)
        return sum(c_atom(e) for e in vals) \
            + len(vals).bit_length() + 1
    return c_rat(x)


def fstr(v):
    v = F(v)
    return f"{v.numerator}/{v.denominator}"


def jsonable(x):
    if isinstance(x, (list, tuple)):
        return [jsonable(e) for e in x]
    if isinstance(x, F):
        return fstr(x)
    if isinstance(x, int):
        return x
    raise TypeError(f"non-canonical atom {x!r}")


def norm_exact(x):
    """Recursively normalize nested tuple/list structures of exact
    rationals (the machinery's term shape is (gradient, constant)
    with the gradient itself a tuple)."""
    if isinstance(x, (tuple, list)):
        return tuple(norm_exact(e) for e in x)
    return F(x)


# ---- parameter serialization (L_param) ----------------------------------
def param_payload(net):
    payload = []
    for rows, bias in net.layers:
        layer = [list(r) for r in rows] + [list(bias)]
        payload.append(layer)
    return payload


# ---- the three codes (skeleton §4) ---------------------------------------
def _prim_walls(region):
    """X-H45 AMENDMENT: stored walls are in DERIVATION SCALE, not
    primitive form (first-hand: 5/91 λ78 TWINS pairs diverged on
    positive scale multiples — e.g. (0,1,0) vs (0,2,0) — with
    identical primitive forms, tables, terms, pieces and f-equal
    functions; FE-P3 recorded the same instrument fact). Primitive-
    canonicalize each wall and track ORIENTATION: a negative scale
    factor inverts the bit convention (stored affine > 0 is the
    primitive affine < 0 side)."""
    out = []
    flips = []
    for w in region["walls"]:
        w = tuple(F(x) for x in w)
        g = w[0] if w[0] != 0 else (w[1] if w[1] != 0 else None)
        if g is None:
            raise AssertionError(
                f"stored wall with zero gradient {w} (X-class)")
        out.append((w[0] / g, w[1] / g, w[2] / g))
        flips.append(g < 0)
    if len(set(out)) != len(out):
        raise AssertionError(
            f"duplicate primitive walls {sorted(out)} (X-class)")
    return out, flips


def canon_payload(region):
    # X-H45 AMENDMENT: walls emitted in PRIMITIVE form; key bits
    # orientation-normalized (negative scale -> bit flip) and
    # re-ranked by the sorted primitive wall list — the payload is
    # invariant to derivation scale, scale sign, and storage order.
    walls, flips = _prim_walls(region)
    W = len(walls)
    sw = sorted(walls)
    spos = {w: i for i, w in enumerate(sw)}
    rank = {d: spos[walls[d]] for d in range(W)}

    def can_key(k):
        r = 0
        for d in range(W):
            b = (k >> (W - 1 - d)) & 1
            if flips[d]:
                b ^= 1
            if b:
                r |= 1 << (W - 1 - rank[d])
        return r

    table = [len(region["table"])]
    for k in sorted(region["table"]):
        table.append(can_key(k))
        table.append(region["table"][k])
    terms = [norm_exact(t) for t in region["terms"]]
    return [sw, table, terms, [region["pieces"]]]


def classify_and_floor(region):
    """Real-kink classification + the intrinsic minimal floor code.

    Wall d is REAL iff some realized pattern pair differs only in
    bit d and maps to different pieces. The restricted table is
    well-defined (convexity; skeleton §4) — a violation CRASHES.
    Pieces are canonically ordered by (term-table index, minimal
    realized real-pattern key), so the floor payload is
    FUNCTION-CANONICAL (the TWINS gate tests this claim)."""
    walls, flips = _prim_walls(region)
    W = len(walls)
    table = region["table"]
    keys = sorted(table)

    # X-H45 AMENDMENT: orientation-normalized keys over the
    # primitive walls (a negatively-scaled stored wall has its bit
    # flipped to the primitive affine > 0 convention)
    def geo_key(k):
        r = 0
        for d in range(W):
            b = (k >> (W - 1 - d)) & 1
            if flips[d]:
                b ^= 1
            if b:
                r |= 1 << (W - 1 - d)
        return r

    geo = {geo_key(k): table[k] for k in keys}
    gkeys = sorted(geo)
    real = []
    for d in range(W):
        bit = 1 << (W - 1 - d)
        for k in gkeys:
            k2 = k ^ bit
            if k2 in geo and geo[k] != geo[k2]:
                real.append(d)
                break
    # X-H45 AMENDMENT: restriction ranked by the SORTED primitive
    # real-wall list — invariant to storage order, not just scale
    real_walls = sorted(walls[d] for d in real)
    Wr = len(real_walls)
    rpos = {w: i for i, w in enumerate(real_walls)}

    def restrict(k):
        r = 0
        for d in real:
            if (k >> (W - 1 - d)) & 1:
                r |= 1 << (Wr - 1 - rpos[walls[d]])
        return r

    # restricted table + well-definedness (tested claim)
    new_table = {}
    for k in gkeys:
        rk = restrict(k)
        p = geo[k]
        if rk in new_table and new_table[rk] != p:
            raise AssertionError(
                f"RESTRICTION NOT WELL-DEFINED: real-pattern {rk} "
                f"maps to pieces {new_table[rk]} and {p} — falsifies "
                f"skeleton §4's convexity claim (X-class)")
        new_table[rk] = p

    # deduped term table, canonical (sorted tuple) order
    terms = [norm_exact(t) for t in region["terms"]]
    term_table = sorted(set(terms))
    term_idx = {t: i for i, t in enumerate(term_table)}

    # canonical piece order: (term-table index, minimal realized
    # real-pattern key); injective — two pieces cannot share a
    # realized real-pattern (the restricted table is a function)
    pp = region["piece_patterns"]
    order_key = {}
    for p in range(len(terms)):
        mink = min(restrict(geo_key(k)) for k in pp[p])
        order_key[p] = (term_idx[terms[p]], mink)
    canon_rank = {p: i for i, p in
                  enumerate(sorted(order_key, key=lambda p: order_key[p]))}

    rkeys = sorted(new_table)
    table_payload = [len(rkeys)]
    for k in rkeys:
        table_payload.append(k)
        table_payload.append(canon_rank[new_table[k]])
    return ([real_walls, table_payload, term_table,
             [len(terms)]], len(real), len(term_table))


# ---- universe ------------------------------------------------------------
def load_universe():
    nets = {}
    frozen, trained, random = WPH.rebuild_corpus()
    WPH.loader_controls(frozen, trained, random)
    loader_ok = len(WPH.FAILS) == 0
    for tag in sorted(trained):
        nets[f"tr-{tag}"] = trained[tag]["net"]
    for tag in sorted(random):
        nets[f"rnd-{tag}"] = random[tag]["net"]
    n_nu = 0
    for w in M13.WS:
        for d in M13.DS:
            for nu in M13.NUS:
                if n_nu >= 12:
                    break
                nets[f"nu-{w}|{d}|{nu}"] = M13.net_wnu(w, d, nu)
                n_nu += 1
    return nets, loader_ok, len(trained), len(random), n_nu


_net_cache = {}


def member_net(m):
    key = (m[0], m[1])
    if key not in _net_cache:
        _net_cache[key] = NET_N(witness_seed(m[0]), m[1])
    return _net_cache[key]


def l78_pairs():
    audit = json.load(open(os.path.join(
        ROOT, "audits", "l78-fg-p1-audit-results.json")))
    splits = sorted(audit["hunt"]["split_groups_equal_fp_diff_fk"],
                    key=lambda g: -g["size"])[:12]
    verify = json.load(open(os.path.join(
        ROOT, "audits", "l78-fg-p1-verify-results.json")))
    pairs = []
    for gi, (g, vg) in enumerate(zip(splits, verify["groups"])):
        base = list(g["members"][0])
        for p in vg["pairs"]:
            pairs.append((gi, base, list(p["vs"])))
    return pairs, len(pairs)


# ---- constructed controls --------------------------------------------------
def net_C1():
    # f = ReLU(x - y) on the proven [2,2,2,1] arch: both h1 units
    # carry the SAME wall line (deduped); one live output path
    # (outw = [1, 0]) -> one real kink, two pieces
    return rp.Net([2, 2, 2, 1],
                  [([[F(1), F(-1)], [F(1), F(-1)]], [F(0), F(0)]),
                   ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
                   ([[F(1), F(0)]], [F(0)])])


def net_C2():
    # C2 re-scoped (skeleton §9 AMENDMENT 2): out = ReLU(ReLU(s))
    # - (1/2) ReLU(ReLU(2s)) == 0 with s = x + y — two DISTINCT
    # live forms (scales 1 and 2) whose outw-weighted kinks cancel
    # exactly. Smoke finding: R stores ZERO walls for it (and for
    # the naive ReLU(s) - ReLU(s) construction) — the stored wall
    # set is already function-relevant; no stored phantom wall is
    # constructible by these routes. C2 is the DEGENERATE
    # CONSISTENCY control: canon == floor == the trivial code.
    return rp.Net([2, 2, 2, 1],
                  [([[F(1), F(1)], [F(2), F(2)]], [F(0), F(0)]),
                   ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
                   ([[F(1), F(-1, 2)]], [F(0)])])


def net_C3():
    # ReLU(x-1)+ReLU(x+1)-2ReLU(x) on [2,3,3,1]: term 0 revisited
    # on two NON-ADJACENT pieces (x < -1 and x > 1); walls at
    # x = -1, 0, 1 all interior to the pinned box [-2,2]^2
    # (the first C3 draft's +-2 walls sat ON the box boundary —
    # its outer pieces were dim-1 and vanished; caught at smoke).
    return rp.Net([2, 3, 3, 1],
                  [([[F(1), F(0)], [F(1), F(0)], [F(1), F(0)]],
                    [F(-1), F(1), F(0)]),
                   ([[F(1), F(0), F(0)], [F(0), F(1), F(0)],
                     [F(0), F(0), F(1)]], [F(0), F(0), F(0)]),
                   ([[F(1), F(1), F(-2)]], [F(0)])])


# C1 frozen expected values (hand-derived at registration; the
# machinery's term shape is NESTED — (gradient tuple, constant) —
# introspected first-hand at registration, walls/pieces/table
# matching the hand analysis):
C1_FLOOR_PAYLOAD = [
    [(F(1), F(-1), F(0))],
    [2, 0, 0, 1, 1],
    [((F(0), F(0)), F(0)), ((F(1), F(-1)), F(0))],
    [2],
]
# bits: walls 10 + table 13 + terms 23 (9 + 11 + header 3)
#       + piece-count 5 + outer header 4  =  55
C1_FLOOR_BITS = 55


# ---- per-net measurement ---------------------------------------------------
def measure_net(tag, net):
    _, native_m = _NATIVE_CERTIFIED_BOX(net)  # provenance only
    rep = R.build(net)                         # on the pinned box
    region = rep["region"]
    cp = canon_payload(region)
    fp, n_real, n_terms_floor = classify_and_floor(region)
    l_param = c_atom(param_payload(net))
    l_canon = c_atom(cp)
    l_floor = c_atom(fp)
    return {
        "tag": tag,
        "sizes": [int(s) for s in net.sizes],
        "native_box_M": fstr(native_m),
        "L_param": l_param,
        "L_canon": l_canon,
        "L_floor": l_floor,
        "gap_canon": l_canon - l_floor,
        "gap_param": l_param - l_floor,
        "walls_canon": len(region["walls"]),
        "walls_floor": n_real,
        "pieces": region["pieces"],
        "terms_canon": len(region["terms"]),
        "terms_floor": n_terms_floor,
        "floor_payload_json": json.dumps(jsonable(fp), sort_keys=True),
    }


def compute_stats(rec):
    """Corpus stats (full mode): exact-Fraction means (strings),
    per-class tallies vs K_mach."""
    for cls, tagsel in (
            ("cohort", lambda t: t.startswith(("tr-", "rnd-"))),
            ("l78", lambda t: t.startswith("l78-")),
            ("nu", lambda t: t.startswith("nu-"))):
        sub = [m for m in rec["nets"] if tagsel(m["tag"])]
        if not sub:
            continue
        gaps_c = [m["gap_canon"] for m in sub]
        gaps_p = [m["gap_param"] for m in sub]
        rec["stats"][cls] = {
            "n": len(sub),
            "max_gap_canon": max(gaps_c),
            "mean_gap_canon": fstr(F(sum(gaps_c), len(gaps_c))),
            "max_gap_param": max(gaps_p),
            "mean_gap_param": fstr(F(sum(gaps_p), len(gaps_p))),
            "n_gap_canon_ge_Kmach":
                sum(1 for g in gaps_c if g >= K_MACH),
            "n_gap_param_ge_Kmach":
                sum(1 for g in gaps_p if g >= K_MACH)}
    return rec


# ---- measurement ------------------------------------------------------------
def measure(subset):
    rec = {"probe": "P-M45",
           "mode": "smoke" if subset else "full",
           "controls": {}, "gates": {}, "nets": [], "twins": [],
           "stats": {}}

    nets, loader_ok, n_tr, n_rnd, n_nu = load_universe()
    rec["gates"]["loader_ok"] = loader_ok
    rec["gates"]["counts"] = {"trained": n_tr, "random": n_rnd,
                              "nu": n_nu}

    # controls
    ok_c = True
    try:
        m1 = measure_net("C1", net_C1())
        good1 = (m1["floor_payload_json"] ==
                 json.dumps(jsonable(list(C1_FLOOR_PAYLOAD)),
                            sort_keys=True)
                 and m1["L_floor"] == C1_FLOOR_BITS)
        rec["controls"]["C1-hand-check"] = {
            "floor_bits": m1["L_floor"], "expected": C1_FLOOR_BITS,
            "payload_match": m1["floor_payload_json"] ==
            json.dumps(jsonable(list(C1_FLOOR_PAYLOAD)),
                       sort_keys=True)}
        ok_c = ok_c and good1

        m2 = measure_net("C2", net_C2())
        # C2 re-scoped (AMENDMENT 2): degenerate CONSISTENCY — R
        # stores no wall for the cancellation net; canon == floor
        # == the trivial code (0 walls, 1 piece, 1 term, gap 0).
        good2 = (m2["walls_canon"] == 0 and m2["walls_floor"] == 0
                 and m2["gap_canon"] == 0 and m2["pieces"] == 1)
        rec["controls"]["C2-degenerate-consistency"] = {
            "walls_canon": m2["walls_canon"],
            "walls_floor": m2["walls_floor"],
            "gap_canon": m2["gap_canon"],
            "pieces": m2["pieces"]}
        ok_c = ok_c and good2

        m3 = measure_net("C3", net_C3())
        good3 = (m3["terms_canon"] == 4 and m3["terms_floor"] == 3)
        rec["controls"]["C3-term-dedup"] = {
            "terms_canon": m3["terms_canon"],
            "terms_floor": m3["terms_floor"]}
        ok_c = ok_c and good3
    except AssertionError as e:
        rec["controls"]["error"] = str(e)
        ok_c = False
    rec["gates"]["controls_pass"] = ok_c

    # main: universe nets
    fails = []
    sel = list(nets.items())
    if subset:
        sel = sel[:5]
    for tag, net in sel:
        try:
            rec["nets"].append(measure_net(tag, net))
        except AssertionError as e:
            fails.append({"tag": tag, "error": str(e)})
        except Exception as e:
            fails.append({"tag": tag, "error": f"R.build failure: {e}"})
    rec["gates"]["rbuild_failures"] = fails
    rec["gates"]["n_rbuild_failures"] = len(fails)

    # lambda-78: measure each DISTINCT member once (deterministic
    # sorted order; the per-net triples join rec["nets"] as the
    # l78 stats class), then the TWINS gate on the cached codes
    pairs, n_pairs_all = l78_pairs()
    rec["gates"]["pair_count_is_91"] = (n_pairs_all == 91)
    sel_pairs = pairs if not subset else (
        # X-H45 AMENDMENT: the smoke twins subset now includes a
        # KNOWN scale-diverging pair (group 7: frozen-sub 380 vs
        # 532 — the derivation-scale class the original 3-pair
        # subset missed and the full run's X caught)
        pairs[:3] + [(7, ["frozen-sub", 380], ["frozen-sub", 532])])
    member_tags = {}
    for gi, base, vs in sel_pairs:
        for mem in (tuple(base), tuple(vs)):
            if mem not in member_tags:
                member_tags[mem] = f"l78-{mem[0]}-{mem[1]}"
    twins_recs = {}
    twins_fail = False
    for mem in sorted(member_tags):
        try:
            twins_recs[mem] = measure_net(member_tags[mem],
                                          member_net(list(mem)))
            if not subset:
                rec["nets"].append(twins_recs[mem])
        except AssertionError as e:
            twins_fail = True
            rec["gates"].setdefault("twins_errors", []).append(
                {"member": list(mem), "error": str(e)})
        except Exception as e:
            twins_fail = True
            rec["gates"].setdefault("twins_errors", []).append(
                {"member": list(mem),
                 "error": f"R.build failure: {e}"})
    twins_ok = not twins_fail
    for gi, base, vs in sel_pairs:
        ma = twins_recs.get(tuple(base))
        mb = twins_recs.get(tuple(vs))
        if ma is None or mb is None:
            twins_ok = False
            rec["twins"].append({
                "group": gi, "base": base, "vs": vs,
                "floor_identical": False, "member_error": True})
            continue
        identical = (ma["floor_payload_json"] ==
                     mb["floor_payload_json"])
        twins_ok = twins_ok and identical
        rec["twins"].append({
            "group": gi, "base": base, "vs": vs,
            "floor_identical": identical,
            "L_floor": ma["L_floor"],
            "L_canon_spread": abs(ma["L_canon"] - mb["L_canon"]),
            "L_param_spread": abs(ma["L_param"] - mb["L_param"])})
    rec["gates"]["twins_all_identical"] = twins_ok

    # corpus stats (full mode)
    if not subset:
        compute_stats(rec)
    return rec


def main():
    t0 = time.time()
    print("[P-M45] pins verified, machinery loaded", flush=True)

    if SMOKE_ONLY:
        n_checks = 0

        def check(cond, label):
            nonlocal n_checks
            n_checks += 1
            print(f"{'ok ' if cond else 'FAIL'} {label}", flush=True)
            return bool(cond)

        rec = measure(subset=True)
        c = rec["controls"]
        check(rec["gates"]["loader_ok"], "S1 loader controls")
        check(rec["gates"]["counts"]["trained"] == 36
              and rec["gates"]["counts"]["random"] == 9,
              "S2 cohort counts 36/9")
        check(c.get("C1-hand-check", {}).get("payload_match", False),
              "S3 C1 floor payload matches hand derivation")
        check(c.get("C1-hand-check", {}).get("floor_bits", -1)
              == C1_FLOOR_BITS, "S4 C1 L_floor == 55 bits (hand)")
        m2 = c.get("C2-degenerate-consistency", {})
        check(m2.get("walls_canon", -1) == 0
              and m2.get("walls_floor", -1) == 0
              and m2.get("gap_canon", -1) == 0
              and m2.get("pieces", 0) == 1,
              "S5 C2 degenerate consistency (canon == floor == trivial)")
        m3 = c.get("C3-term-dedup", {})
        check(m3.get("terms_canon", 0) == 4
              and m3.get("terms_floor", 0) == 3,
              "S6 C3 shared term deduped (4 -> 3)")
        check(rec["gates"]["n_rbuild_failures"] == 0,
              "S7 no R.build failures (subset)")
        check(rec["gates"]["pair_count_is_91"], "S8 pair count 91")
        check(rec["gates"]["twins_all_identical"],
              "S9 TWINS floor-code identity (4-pair subset incl. "
              "the known scale-diverging pair)")
        r1 = json.dumps(measure(subset=True), sort_keys=True)
        r2 = json.dumps(measure(subset=True), sort_keys=True)
        check(r1 == r2, "S10 P-DET subset measurement identical")
        print(f"[P-M45] SMOKE: {n_checks} checks, "
              f"cpu {time.process_time():.1f}s, "
              f"wall {time.time()-t0:.1f}s", flush=True)
        return 0

    # production: full measurement, twice, byte-identical (P-DET)
    r1 = json.dumps(measure(subset=False), sort_keys=True)
    print(f"[P-M45] pass 1 done, cpu {time.process_time():.1f}s",
          flush=True)
    r2 = json.dumps(measure(subset=False), sort_keys=True)
    print(f"[P-M45] pass 2 done, cpu {time.process_time():.1f}s",
          flush=True)
    if r1 != r2:
        print("X-H45: P-DET divergence (two passes differ)", flush=True)
        return 1

    rec = json.loads(r1)
    bad = []
    if not rec["gates"]["loader_ok"]:
        bad.append("loader")
    if rec["gates"]["counts"]["trained"] != 36 \
            or rec["gates"]["counts"]["random"] != 9:
        bad.append("cohort_counts")
    if not rec["gates"]["controls_pass"]:
        bad.append("controls")
    if rec["gates"]["n_rbuild_failures"] > 0:
        bad.append(f"rbuild:{rec['gates']['n_rbuild_failures']}")
    if not rec["gates"]["pair_count_is_91"]:
        bad.append("pair_count")
    if not rec["gates"]["twins_all_identical"]:
        bad.append("twins")
    if bad:
        print(f"X-H45: gate failures: {bad}", flush=True)
        with open(OUTJSON, "w") as fh:
            fh.write(r1)
        return 1

    with open(OUTJSON, "w") as fh:
        fh.write(r1)

    s = rec["stats"]
    lines = ["# P-M45 report — function-description floors (H045)", ""]

    def statline(cls):
        d = s.get(cls, {})
        if not d:
            return f"{cls}: (none)"
        return (f"{cls}: n={d['n']}, gap_canon max {d['max_gap_canon']}"
                f" mean {d['mean_gap_canon']}, gap_param max "
                f"{d['max_gap_param']} mean {d['mean_gap_param']},"
                f" >=K_mach(64): canon {d['n_gap_canon_ge_Kmach']}"
                f"/{d['n']}, param {d['n_gap_param_ge_Kmach']}/{d['n']}")

    lines += [statline("cohort"), statline("l78"), statline("nu"), ""]
    tw = rec["twins"]
    lines += [
        f"TWINS: {sum(1 for t in tw if t.get('floor_identical'))}"
        f"/{len(tw)} pairs byte-identical at the floor code.",
        f"  within-pair spreads: L_canon max "
        f"{max(t.get('L_canon_spread', 0) for t in tw)}, "
        f"L_param max "
        f"{max(t.get('L_param_spread', 0) for t in tw)}.",
        f"P-DET: two in-process passes byte-identical.",
        f"CPU seconds (report-only): {time.process_time():.1f}; "
        f"wall {time.time()-t0:.1f}s.",
        "",
        "Adjudication vs W-H45/K-H45/X-H45 per skeleton §6 (lean,",
        "first-hand, from results-h045.json).",
    ]
    with open(REPORT, "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("[P-M45] DONE: stats " +
          "; ".join(statline(c) for c in ("cohort", "l78", "nu"))
          + f"; twins {sum(1 for t in tw if t.get('floor_identical'))}"
          f"/{len(tw)}", flush=True)
    return 0


if __name__ == "__main__":
    try:
        rc = main()
        if time.process_time() > CEILING_S:
            print(f"X-H45: process_time ceiling {CEILING_S}s exceeded",
                  flush=True)
            rc = 1
        sys.exit(rc)
    except SystemExit:
        raise
    except Exception:
        traceback.print_exc()
        sys.exit(2)
