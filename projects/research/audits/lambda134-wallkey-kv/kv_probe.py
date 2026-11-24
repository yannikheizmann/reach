#!/usr/bin/env python3
"""λ134 — WALL-KEY κ_v: the exact parameter-side functional-wall census.

PREREGISTRATION: report.md in this directory (frozen at commit 89d4551,
BEFORE any measurement computation; bars + falsifiers frozen there).

OBJECT: κ_v(N) := the functional-wall count of N computed EXACTLY from the
parameters alone, by 1D piecewise-affine analysis on the census box
[-4,4]^2 (the census's own box, base_rate_census.py M_BOX = F(4)).

MACHINERY PROVENANCE (dated 2026-11-21; all copies VERBATIM with line
references; NOTHING that executes at module level is imported —
probe_l92.py, l78-fg-p1-verify2.py, base_rate_census.py and the λ128
lane's maskline_census.py are NEVER imported; validation is against the
FROZEN census records, never against λ128 code):

  COPIED VERBATIM from audits/lambda105-census-base-rate/base_rate_census.py
  (itself the verbatim run_fg2.py lineage — the λ128 1D segment machinery's
  ancestor; the λ128 reader_lines inventory's per-state masked form is the
  same construction, maskline_census.py l.1448-1457):
    - clip_interval          ~ base_rate_census.py l.199-209 (run_fg2 l.124-134)
    - seg_of_line            ~ base_rate_census.py l.212-234 (run_fg2 l.137-160)
    - seg_point / seg_t      ~ base_rate_census.py l.237-244 (run_fg2 l.162-168)
    - line_intersect         ~ base_rate_census.py l.247-255 (run_fg2 l.173-180)
    - state_masked_forms     ~ base_rate_census.py l.121-133 (profile.py
                               l.154-169 / probe_l92 l.494-502)
    - canonical_line         ~ base_rate_census.py l.192-196 (reps.py l.96-101)
    - origin_lines           ~ base_rate_census.py l.336-351 (the L1-unit-wall
                               + per-L1-state live-reader-mask-line inventory)
    - census box M = F(4)    ~ base_rate_census.py l.87 (run_fg2 l.86)

  NEW (κ_v's own extension, this lane): the per-subsegment two-sided f-level
  jump decision — sides_jump (base_rate_census.py l.378-386 / run_fg2.py
  l.215-225) is recomputed from the parameters by exact rational affine
  algebra (per-side activation states at an interior subsegment midpoint;
  one-sided affine pieces of f; gradient difference), replacing the census's
  region-table lookup.  The census's 5-point-per-subsegment sampling is exact
  for the affine-per-subsegment jump (the gradient difference is constant per
  subsegment); κ_v decides the same constant exactly, per subsegment, at one
  interior point.

EXACTNESS (F3): exact Fractions everywhere in the decision path.  Floats
appear ONLY in timing records (the census's own convention,
base_rate_census.py l.55-59).

TARGET SEMANTICS (frozen, base_rate_census.py l.417-441): a wall is
functional  ⟺  ∃ subsegment whose sides_jump (two-sided gradient jump of
the f-level affine pieces) is nonzero; subsegments are the box-clipped
wall segments cut at crossings with the other on-box lines.
"""
import json
import os
import sys
import time
from fractions import Fraction as F
from itertools import product as _product

HERE = os.path.dirname(os.path.abspath(__file__))
CENSUS = os.path.normpath(os.path.join(
    HERE, "..", "lambda105-census-base-rate", "census-records.jsonl"))

M_BOX = F(4)          # census box [-4,4]^2 (base_rate_census.py l.87)

# ---------------- copied VERBATIM (provenance in module docstring) --------

def canonical_line(a1, a2, c):
    """reps.py l.96-101, verbatim (via base_rate_census.py l.192-196)."""
    if a1 < 0 or (a1 == 0 and a2 < 0):
        return (-a1, -a2, -c)
    return (a1, a2, c)


def clip_interval(alpha, beta, lo, hi):
    """run_fg2.py l.124-134, verbatim."""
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
    """run_fg2.py l.137-160, verbatim."""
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
    """run_fg2.py l.173-180, verbatim."""
    a1, a2, c1 = l1
    b1, b2, c2 = l2
    det = a1 * b2 - a2 * b1
    if det == 0:
        return None
    return ((a2 * c2 - c1 * b2) / det,
            (c1 * b1 - a1 * c2) / det)


def state_masked_forms(W1, b1, W2, b2, s):
    """profile.py l.154-169, verbatim (probe_l92 l.494-502)."""
    fs = []
    for j in range(2):
        r0 = F(0); r1 = F(0); bb = F(b2[j])
        for ii in range(2):
            if s[ii] == 1:
                w = F(W2[j][ii])
                r0 += w * F(W1[ii][0])
                r1 += w * F(W1[ii][1])
                bb += w * F(b1[ii])
        fs.append((r0, r1, bb))
    return fs


def origin_lines(params_n):
    """base_rate_census.py l.336-351, verbatim (the candidate inventory:
    L1 unit walls + per-L1-state live-reader mask lines, canonicalized)."""
    W1, b1, W2, b2, outw = params_n
    L1 = set()
    for i in range(2):
        if (F(W1[i][0]), F(W1[i][1])) != (F(0), F(0)):
            L1.add(canonical_line(F(W1[i][0]), F(W1[i][1]), F(b1[i])))
    L2 = set()
    live = [j for j in range(2) if F(outw[j]) != 0]
    for s in _product((0, 1), repeat=2):
        fs = state_masked_forms(W1, b1, W2, b2, s)
        for j in live:
            (r0, r1, bb) = fs[j]
            if (r0, r1) != (F(0), F(0)):
                L2.add(canonical_line(r0, r1, bb))
    return L1, L2

# ------------------------- κ_v core (this lane) ---------------------------

STATES = tuple(_product((0, 1), repeat=2))


def _gcd3(a, b, c):
    a, b, c = abs(a), abs(b), abs(c)
    while b:
        a, b = b, a % b
    while c:
        a, c = c, a % c
    return a


def norm_line(a1, a2, c):
    """Primitive normalization of a line: scale to coprime integers and
    apply the canonical sign convention.  Unique key per GEOMETRIC line
    (canonical_line alone fixes only the sign — (0,2,2) and (0,4,4) are
    the same line y=-1; the census stores such a line once, via its
    term-change adjacency, in whichever scale the producing form had).
    Returns None for degenerate (0-normal) tuples."""
    if (a1, a2) == (F(0), F(0)):
        return None
    dl = (a1.denominator * a2.denominator
          // _gcd3(a1.denominator, a2.denominator, 0))
    dl = dl * c.denominator // _gcd3(dl, c.denominator, 0)
    A1, A2, C = int(a1 * dl), int(a2 * dl), int(c * dl)
    g = _gcd3(A1, A2, C)
    assert g > 0
    return canonical_line(F(A1 // g), F(A2 // g), F(C // g))


def _side_piece(line, p, sigma, forms, W1, b1, outw):
    """The one-sided affine piece of f on side sigma of `line` at p.

    p: an interior point of a wall subsegment (on no other inventory
    line — guaranteed by cut construction).  Returns (a, c, state_ok):
    the affine piece a.x + c of f on the side sigma*normal, plus the
    exact continuity self-check flag (c must satisfy a.p + c = f(p)).
    Exact rational algebra only (F3).
    """
    a1n, a2n = line[0], line[1]
    # ---- L1 states on side sigma at p
    s = []
    for i in range(2):
        v = F(W1[i][0]) * p[0] + F(W1[i][1]) * p[1] + F(b1[i])
        if v > 0:
            s.append(1)
        elif v < 0:
            s.append(0)
        else:
            # p lies on unit i's L1 wall: must be THIS line (interior
            # point of the subsegment).  Sign on side sigma:
            d = sigma * (F(W1[i][0]) * a1n + F(W1[i][1]) * a2n)
            if d == 0:
                # degenerate zero-row unit (pre == 0 identically):
                # h_i = ReLU(0) = 0 either way; state immaterial (the
                # masked forms coincide).  Treat as inactive.
                assert (F(W1[i][0]), F(W1[i][1])) == (F(0), F(0))
                s.append(0)
            else:
                s.append(1 if d > 0 else 0)
    st = tuple(s)
    fs = forms[st]
    # ---- reader states under st + f's affine piece on this side
    a0 = F(0); a1c = F(0); cc = F(0)
    for j in range(2):
        if F(outw[j]) == 0:
            continue                      # dead reader: no f contribution
        (r0, r1, bb) = fs[j]
        if (r0, r1) == (F(0), F(0)):
            # reader pre-activation constant bb on this side-cell
            if bb > 0:
                cc += F(outw[j]) * bb
            continue
        v = r0 * p[0] + r1 * p[1] + bb
        if v == 0:
            # p on reader j's mask line under state st: must be THIS line
            d = sigma * (r0 * a1n + r1 * a2n)
            if d == 0:
                # mask line crosses `line` transversally at p — impossible
                # for an interior subsegment point (cut construction).
                raise AssertionError("interior point on foreign mask line")
            active = d > 0
        else:
            active = v > 0
        if active:
            a0 += F(outw[j]) * r0
            a1c += F(outw[j]) * r1
            cc += F(outw[j]) * bb
    return (a0, a1c, cc), st


def kv_wall_jump(line, p, forms, W1, b1, outw):
    """Exact two-sided gradient jump of f across `line` at interior point p.

    Returns ((d0, d1), continuity_ok): the gradient difference of the two
    one-sided affine pieces (κ_v's sides_jump; sign convention:
    side +1 minus side -1), and the exact continuity self-check
    (f must agree on the wall: a+.p + c+ == a-.p + c-).
    """
    (ap0, ap1, cp), stp = _side_piece(line, p, 1, forms, W1, b1, outw)
    (am0, am1, cm), stm = _side_piece(line, p, -1, forms, W1, b1, outw)
    cont = (ap0 * p[0] + ap1 * p[1] + cp) == (am0 * p[0] + am1 * p[1] + cm)
    return ((ap0 - am0, ap1 - am1), cont), (stp, stm)


def kv_census(params_n):
    """κ_v per net: the exact parameter-side functional-wall census on
    the census box [-4,4]^2.  Returns a dict:
      walls: {canonical line tuple: {"functional": bool, "n_subseg": int,
                                     "n_zero_jump_subseg": int,
                                     "pieces": [[u, v, d0, d1], ...]}}
      n_functional, n_walls_onbox
    pieces carries per-subsegment (u, v, gradient-difference) — the λ137
    SHEAF-PREV sidecar (composition note, report §9).
    """
    W1 = [[F(x) for x in params_n[0][0]], [F(x) for x in params_n[0][1]]]
    b1 = [F(x) for x in params_n[1]]
    W2 = [[F(x) for x in params_n[2][0]], [F(x) for x in params_n[2][1]]]
    b2 = [F(x) for x in params_n[3]]
    outw = [F(x) for x in params_n[4]]
    P = (W1, b1, W2, b2, outw)

    forms = {s: state_masked_forms(W1, b1, W2, b2, s) for s in STATES}
    L1set, L2set = origin_lines(P)
    inv = set()
    for ln in (L1set | L2set):
        nl = norm_line(*ln)
        if nl is not None:            # drop degenerate zero-normal tuples
            inv.add(nl)
    segs = {}
    for line in inv:
        segs[line] = seg_of_line(line)
    onbox = [ln for ln in sorted(inv) if segs[ln] is not None]

    cuts = {ln: set() for ln in onbox}
    for i, li in enumerate(onbox):
        for lj in onbox[i + 1:]:
            q = line_intersect(li, lj)
            if q is None:
                continue
            si, sj = segs[li], segs[lj]
            if (si["tlo"] <= seg_t(si, q) <= si["thi"] and
                    sj["tlo"] <= seg_t(sj, q) <= sj["thi"]):
                cuts[li].add(seg_t(si, q))
                cuts[lj].add(seg_t(sj, q))

    walls = {}
    n_functional = 0
    for ln in onbox:
        sg = segs[ln]
        ts = sorted(set([sg["tlo"], sg["thi"]]) | cuts[ln])
        subs = [(ts[i], ts[i + 1])
                for i in range(len(ts) - 1) if ts[i + 1] > ts[i]]
        functional = False
        n_zero = 0
        pieces = []
        for (u, v) in subs:
            t = (u + v) / 2          # interior midpoint (never a cut)
            p = seg_point(sg, t)
            ((d0, d1), cont), _sts = kv_wall_jump(ln, p, forms, W1, b1, outw)
            assert cont, "continuity self-check failed (F1-class)"
            pieces.append([u, v, d0, d1])
            if (d0, d1) != (F(0), F(0)):
                functional = True
            else:
                n_zero += 1
        walls[ln] = {"functional": functional,
                     "n_subseg": len(subs),
                     "n_zero_jump_subseg": n_zero,
                     "pieces": pieces}
        if functional:
            n_functional += 1
    return {"walls": walls, "n_functional": n_functional,
            "n_walls_onbox": len(onbox),
            "inventory": sorted(inv)}


# --------------------- direct exact f-evaluation (F1 audit) ----------------

def f_eval(P, x):
    """Direct exact f evaluation from parameters (no affine machinery)."""
    W1, b1, W2, b2, outw = P
    h = [max(W1[k][0] * x[0] + W1[k][1] * x[1] + b1[k], F(0))
         for k in range(2)]
    g = [max(W2[j][0] * h[0] + W2[j][1] * h[1] + b2[j], F(0))
         for j in range(2)]
    return outw[0] * g[0] + outw[1] * g[1]


def direct_jump(P, inv_lines, ln, p):
    """Direct exact normal-derivative jump of f across wall `ln` at p,
    by PURE f-evaluation at ε-offsets (no κ_v affine machinery in the
    decision).  The offset segments [p, p±2εn] are verified exactly to
    cross no inventory line (all L1 walls + all live-reader mask lines,
    box membership irrelevant — dead-reader lines are excluded from the
    inventory and cannot affect f, which is affine across them).

    Returns (jump, eps) with jump = (a₊−a₋)·n computed as
      (f(p+2εn)−f(p+εn))/ε + (f(p−2εn)−f(p−εn))/ε,
    or None if p lies ON a foreign inventory line (measure-zero
    coincidence — the point is skipped and counted)."""
    n = (ln[0], ln[1])
    for l2 in inv_lines:
        if l2 == ln:
            continue
        if l2[0] * p[0] + l2[1] * p[1] + l2[2] == 0:
            return None
    eps = F(1)
    while True:
        ok = True
        for l2 in inv_lines:
            if l2 == ln:
                continue
            g0 = l2[0] * p[0] + l2[1] * p[1] + l2[2]
            s0 = g0 > 0
            for sigma in (1, -1):
                for k in (1, 2):
                    g = (l2[0] * (p[0] + sigma * k * eps * n[0])
                         + l2[1] * (p[1] + sigma * k * eps * n[1])
                         + l2[2])
                    if g == 0 or (g > 0) != s0:
                        ok = False
        if ok:
            break
        eps = eps / 2
        assert eps.denominator < 2 ** 200, "eps search diverged"
    dplus = (f_eval(P, (p[0] + 2 * eps * n[0], p[1] + 2 * eps * n[1]))
             - f_eval(P, (p[0] + eps * n[0], p[1] + eps * n[1]))) / eps
    dminus = (f_eval(P, (p[0] - 2 * eps * n[0], p[1] - 2 * eps * n[1]))
              - f_eval(P, (p[0] - eps * n[0], p[1] - eps * n[1]))) / eps
    # a₊·n = dplus; a₋·n = −dminus  ⟹  jump = (a₊−a₋)·n = dplus + dminus
    return dplus + dminus, eps


def f1_audit_net(P, census_onbox_lines):
    """F1 falsifier audit for ONE net.

    Points audited: (i) the census's own 5-point grid per census-wall
    subsegment (subsegments rebuilt exactly as the census did — cuts at
    the census's on-box wall set only), and (ii) the midpoint of every
    κ_v wall subsegment.  At each non-skipped point, κ_v's computed
    gradient jump (Δa·n, sign convention side+1 minus side−1) is
    compared to the DIRECT exact f-evaluation jump.  Functional flags
    are compared per wall both ways.

    Returns a summary dict; any disagreement or functional-set
    mismatch is an F1 event (KILL per the prereg).
    """
    W1, b1, W2, b2, outw = P
    forms = {s: state_masked_forms(W1, b1, W2, b2, s) for s in STATES}
    kv = kv_census(P)
    inv = kv["inventory"]

    # (i) census-grid: rebuild the census's subsegments from its walls
    lines = sorted(census_onbox_lines)
    segs = {ln2: seg_of_line(ln2) for ln2 in lines}
    onbox = [ln2 for ln2 in lines if segs[ln2] is not None]
    cuts = {ln2: set() for ln2 in onbox}
    for i, li in enumerate(onbox):
        for lj in onbox[i + 1:]:
            q = line_intersect(li, lj)
            if q is None:
                continue
            si, sj = segs[li], segs[lj]
            if (si["tlo"] <= seg_t(si, q) <= si["thi"] and
                    sj["tlo"] <= seg_t(sj, q) <= sj["thi"]):
                cuts[li].add(seg_t(si, q))
                cuts[lj].add(seg_t(sj, q))

    n_pts = 0
    n_agree = 0
    n_skip = 0
    direct_func = set()
    points = []          # (ln, p) audit points
    for ln2 in onbox:
        sg = segs[ln2]
        ts = sorted(set([sg["tlo"], sg["thi"]]) | cuts[ln2])
        subs = [(ts[i], ts[i + 1])
                for i in range(len(ts) - 1) if ts[i + 1] > ts[i]]
        for (u, v) in subs:
            for kk in range(1, 6):
                t = u + (v - u) * F(kk, 6)
                points.append((ln2, seg_point(sg, t)))
    # (ii) κ_v subsegment midpoints
    for ln2, d in kv["walls"].items():
        for (u, v, d0, d1) in d["pieces"]:
            sg = seg_of_line(ln2)
            points.append((ln2, seg_point(sg, (u + v) / 2)))

    wall_skips = {}
    for (ln2, p) in points:
        res = direct_jump(P, inv, ln2, p)
        if res is None:
            n_skip += 1
            wall_skips[ln2] = wall_skips.get(ln2, 0) + 1
            continue
        (j_dir, _eps) = res
        ((d0, d1), _cont), _sts = kv_wall_jump(ln2, p, forms, W1, b1, outw)
        n_pts += 1
        if d0 * ln2[0] + d1 * ln2[1] == j_dir:
            n_agree += 1
        if j_dir != 0:
            direct_func.add(ln2)

    kv_func = {ln2 for ln2, d in kv["walls"].items() if d["functional"]}
    return {
        "n_points": n_pts, "n_agree": n_agree, "n_skipped": n_skip,
        "kv_func": kv_func, "direct_func": direct_func,
        "functional_sets_match": kv_func == direct_func,
        "skipped_walls": {str(k): v for k, v in wall_skips.items()},
    }

# ------------------------------ the join ---------------------------------

def load_clean():
    """The frozen clean denominator: status ok AND stratum.flagged false,
    in net-id order (8,821 nets — λ105 report §A4)."""
    out = []
    with open(CENSUS) as f:
        for line in f:
            r = json.loads(line)
            if r["status"] != "ok" or r["stratum"]["flagged"]:
                continue
            out.append(r)
    out.sort(key=lambda r: r["net"])
    return out


def parse_params(pj):
    return ([[F(x) for x in row] for row in pj[0]], [F(x) for x in pj[1]],
            [[F(x) for x in row] for row in pj[2]], [F(x) for x in pj[3]],
            [F(x) for x in pj[4]])


def line_key(strs):
    """Census line strings → κ_v's normalized (primitive) line key."""
    nl = norm_line(F(strs[0]), F(strs[1]), F(strs[2]))
    return nl if nl is not None else (F(strs[0]), F(strs[1]), F(strs[2]))


def join_net(kv, rec):
    """Per-net join: κ_v vs the frozen census record.

    Net agreement is read exactly as the frozen bar: per-wall
    FUNCTIONAL-SET equality (census_func == kv_func).  Inventory
    structure is recorded separately: the census's walls are its
    term-change lines (reps.build adds a line only at a differing-terms
    adjacency), a strict subset of κ_v's candidate inventory —
    non-functional κ_v inventory extras are a DECLARED census-side
    definitional artifact, not a functional disagreement.  only_census
    (a census on-box wall absent from κ_v's candidate inventory) is an
    F2-class event when the wall is functional.
    """
    cw = rec["census"]["walls"]
    census_onbox = {}       # normalized line key -> functional flag
    for w in cw:
        if w["on_box"]:
            k = line_key(w["line"])
            census_onbox[k] = w.get("functional", None)
    kv_onbox = {ln: d["functional"] for ln, d in kv["walls"].items()}

    census_func = {k for k, fl in census_onbox.items() if fl is True}
    kv_func = {ln for ln, fl in kv_onbox.items() if fl}

    only_census = set(census_onbox) - set(kv_onbox)      # κ_v inventory gap
    only_census_func = {k for k in only_census if census_onbox[k] is True}
    only_kv = set(kv_onbox) - set(census_onbox)          # census wall-list gap
    only_kv_func = {ln for ln in only_kv if kv_onbox[ln]}
    only_kv_nonfunc = {ln for ln in only_kv if not kv_onbox[ln]}
    common = set(census_onbox) & set(kv_onbox)
    flag_disagree = {k for k in common
                     if census_onbox[k] is not None
                     and bool(census_onbox[k]) != bool(kv_onbox[k])}
    census_undet = {k for k in common if census_onbox[k] is None}

    agrees = (census_func == kv_func)
    return {
        "net": rec["net"],
        "agrees": agrees,
        "census_n_functional": rec["census"]["n_functional"],
        "kv_n_functional": kv["n_functional"],
        "count_match": rec["census"]["n_functional"] == kv["n_functional"],
        "only_census_func": sorted(only_census_func),
        "only_kv_func": sorted(only_kv_func),
        "n_only_kv_nonfunc": len(only_kv_nonfunc),
        "flag_disagree": sorted(flag_disagree),
        "census_undetermined": sorted(census_undet),
        "census_func": census_func,
        "kv_func": kv_func,
        "box_exceeds": rec["census"]["census_box_exceeds_certified"],
    }


# ------------------------------ modes -------------------------------------

def run_pilot(n_nets=100, out="pilot100.json"):
    recs = load_clean()[:n_nets]
    results = []
    t0 = time.perf_counter()
    per_net_times = []
    for rec in recs:
        P = parse_params(rec["params"])
        tp = time.perf_counter()
        kv = kv_census(P)
        per_net_times.append(time.perf_counter() - tp)
        results.append(join_net(kv, rec))
    wall = time.perf_counter() - t0
    n_agree = sum(1 for r in results if r["agrees"])
    n_count = sum(1 for r in results if r["count_match"])
    summary = {
        "mode": "pilot100", "n": len(recs), "wall_seconds": wall,
        "per_net_seconds": per_net_times,
        "median_kv_seconds": sorted(per_net_times)[len(per_net_times)//2],
        "nets_agreeing": n_agree, "counts_matching": n_count,
        "projected_full_seconds": wall * 8821 / len(recs),
        "mismatches": [r for r in results if not r["agrees"]],
    }
    with open(os.path.join(HERE, out), "w") as f:
        json.dump(summary, f, indent=1, default=str)
    return summary


def run_full(out="full-join.json", sidecar="jump-pieces-sidecar.jsonl"):
    recs = load_clean()
    results = []
    per_net_times = []
    t0 = time.perf_counter()
    with open(os.path.join(HERE, sidecar), "w") as sf:
        for rec in recs:
            P = parse_params(rec["params"])
            tp = time.perf_counter()
            kv = kv_census(P)
            per_net_times.append(time.perf_counter() - tp)
            j = join_net(kv, rec)
            results.append(j)
            # λ137 sidecar: per-wall jump pieces (composition note §9)
            sf.write(json.dumps({
                "net": rec["net"],
                "walls": {",".join(str(x) for x in ln):
                         {"functional": d["functional"],
                          "n_subseg": d["n_subseg"],
                          "pieces": [[str(u), str(v), str(d0), str(d1)]
                                     for (u, v, d0, d1) in d["pieces"]]}
                         for ln, d in kv["walls"].items()},
            }, default=str) + "\n")
    wall = time.perf_counter() - t0
    n_agree = sum(1 for r in results if r["agrees"])
    n_count = sum(1 for r in results if r["count_match"])
    summary = {
        "mode": "full", "n": len(recs), "wall_seconds": wall,
        "nets_agreeing": n_agree,
        "per_wall_set_agreement_rate": F(n_agree, len(recs)),
        "nets_count_match": n_count,
        "count_agreement_rate": F(n_count, len(recs)),
        "mismatches": [r for r in results if not r["agrees"]],
        "median_kv_seconds": sorted(per_net_times)[len(per_net_times)//2],
    }
    with open(os.path.join(HERE, out), "w") as f:
        json.dump(summary, f, indent=1, default=str)
    return summary


def run_cost(n_nets=300, out="cost300.json"):
    """L3: κ_v wall-clock vs the frozen census_seconds column on the
    first 300 clean-denominator nets in net-id order."""
    recs = load_clean()[:n_nets]
    kv_t = []
    cs = []
    for rec in recs:
        P = parse_params(rec["params"])
        tp = time.perf_counter()
        kv_census(P)
        kv_t.append(time.perf_counter() - tp)
        cs.append(float(rec["census"]["census_seconds"]))
    kv_t_sorted = sorted(kv_t)
    cs_sorted = sorted(cs)
    med_kv = kv_t_sorted[len(kv_t)//2]
    med_cs = cs_sorted[len(cs)//2]
    summary = {
        "mode": "cost300", "n": len(recs),
        "median_kv_seconds": med_kv,
        "median_census_seconds": med_cs,
        "ratio": med_kv / med_cs,
        "bar_cheap_pass": med_kv <= 0.25 * med_cs,
        "kv_seconds": kv_t, "census_seconds": cs,
    }
    with open(os.path.join(HERE, out), "w") as f:
        json.dump(summary, f, indent=1, default=str)
    return summary


def run_audit20(out="audit20.json"):
    """F1: declared 20-net audit subsample — clean-denominator nets at
    1-based ranks 1, 442, 883, ..., 8380 (stride 441) in net-id order.
    Direct exact f-evaluation vs κ_v's computed jumps (the census's own
    5-point-per-subsegment grid + every κ_v subsegment midpoint)."""
    recs = load_clean()
    sel = [recs[k - 1] for k in range(1, 8381, 441)][:20]
    assert len(sel) == 20, len(sel)
    results = []
    for rec in sel:
        P = parse_params(rec["params"])
        lines = set()
        for w in rec["census"]["walls"]:
            if w["on_box"]:
                lines.add(line_key(w["line"]))
        r = f1_audit_net(P, lines)
        results.append({
            "net": rec["net"],
            "n_points": r["n_points"], "n_agree": r["n_agree"],
            "n_skipped": r["n_skipped"],
            "functional_sets_match": r["functional_sets_match"],
            "kv_func": sorted(str(x) for x in r["kv_func"]),
            "direct_func": sorted(str(x) for x in r["direct_func"]),
            "skipped_walls": r["skipped_walls"],
        })
    summary = {"mode": "audit20", "nets": results,
               "all_pointwise_agree": all(
                   r["n_points"] == r["n_agree"] for r in results),
               "all_functional_sets_match": all(
                   r["functional_sets_match"] for r in results),
               "total_skipped": sum(r["n_skipped"] for r in results)}
    with open(os.path.join(HERE, out), "w") as f:
        json.dump(summary, f, indent=1, default=str)
    return summary


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "pilot"
    if mode == "pilot":
        s = run_pilot()
        print(json.dumps({k: v for k, v in s.items()
                          if k != "mismatches"}, indent=1, default=str))
        print("mismatch nets:", len(s["mismatches"]))
        for m in s["mismatches"][:5]:
            print(" ", m["net"],
                  "only_census_func", m["only_census_func"],
                  "only_kv_func", len(m["only_kv_func"]),
                  "flag_disagree", m["flag_disagree"][:3],
                  "count", m["census_n_functional"], "vs",
                  m["kv_n_functional"], "exceeds", m["box_exceeds"])
    elif mode == "full":
        s = run_full()
        print(json.dumps({k: v for k, v in s.items()
                          if k not in ("mismatches",)}, indent=1,
                         default=str))
        print("mismatch nets:", len(s["mismatches"]))
    elif mode == "cost":
        s = run_cost()
        print(json.dumps({k: v for k, v in s.items()
                          if k not in ("kv_seconds", "census_seconds")},
                          indent=1, default=str))
    elif mode == "audit":
        s = run_audit20()
        print(json.dumps({k: v for k, v in s.items()
                          if k != "nets"}, indent=1, default=str))
        for r in s["nets"]:
            print(" net", r["net"], "pts", r["n_points"],
                  "agree", r["n_agree"], "skip", r["n_skipped"],
                  "sets_match", r["functional_sets_match"])
