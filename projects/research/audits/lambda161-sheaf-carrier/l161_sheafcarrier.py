#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""λ161 — SHEAF-CARRIER: the per-net witness-to-wall incidence census of
λ154's empirical-exact sheaf⟹concurrence containment (unit 177).

PREREGISTRATION: report.md in this directory (frozen at commit 94783af,
BEFORE any implementation or run).  Bars, falsifiers, the §2.1
structural pre-analysis (the cut-point lemma + the closed-subsegment
reading repair, the λ156 §2.1bis precedent class), the incidence
classes + precedence frozen both ways, the bar arithmetic frozen both
readings, the audit subsample, the pin battery, and the credits live
there.

MACHINERY PROVENANCE (dated 2026-11-22; the `l0` mode byte-verifies
every copy against its emission source via ast source-segment
comparison — and, chain closure, against λ154's and λ156's own
verified copies — a mismatch aborts the lane):

  COPIED VERBATIM from audits/lambda137-sheaf-prev/l137_sheaf.py (the
  frozen built-census emission code; the λ134 kv_probe lineage):
    - canonical_line / clip_interval / seg_of_line / seg_point /
      seg_t / line_intersect                       (the segment core)
    - _gcd3 / norm_line                            (the key primitive)
    - state_masked_forms_gen / origin_lines_gen    (the inventory)
    - _side_piece_gen / kv_wall_jump_gen / net_forms_states /
      kv_census_gen                               (the κ_v core — the
      last two needed to REPRODUCE the census's per-wall
      functional/cls/fired_mu from the record's own params, the §3
      item 4 pin; the two helpers are internal dependencies of
      kv_census_gen, same frozen core — provenance-completeness note,
      the λ154 13→19 extension precedent)
    - fired_mus / wall_class                       (the fired-only rule)
    - parse_params                                 (params → Fractions)

  COPIED VERBATIM from audits/lambda105-census-base-rate/
  base_rate_census.py (the frozen census):
    - state_masked_forms / f2s / flats_of / origin_lines / _load /
      universe_net                                (flats_of IS the
      witness machinery — the λ156 Leg-A idiom; origin_lines the
      record-wall origin check route)

  COPIED VERBATIM from audits/lambda154-fourth-notion/l154_fourth.py
  (the adjudicated route-(b) pair, the d971912 full-superset standard):
    - _side_grad_direct / _direct_jump             (direct exact
      f-evaluation with the ε-ladder + separation validity)

NEVER IMPORTED: probe_pair87.py, l78-fg-p1-verify2.py (asserted at run
end).  census.py NOT imported (no replay leg — the built side only;
params come from the census records).  Frozen JSONs are read-only.
`reps` is loaded lazily (audit mode only) via the verbatim `_load`
idiom; sys.dont_write_bytecode set at import.

EXACTNESS (F2): fractions.Fraction in EVERY witness/incidence
decision, on-line test, subsegment comparison, count, and bar
comparison.  Floats appear ONLY in timing records.

Modes:
  l0     — the pin battery (verbatim byte-verify + every §3 pin);
            writes l161-l0.json.
  smoke  — l0 + L1 on the first 20 sheaf nets + the audit on the first
            3 audit nets (no results file; pre-registered-run check).
  run    — the REGISTERED run: l0 + L1 (all 1,214) + the 20-net audit
            + L2 verdict/co-reports; writes l161-l1-incidence.jsonl +
            results-l161.json (atomic: tempfile + os.replace).
"""

import ast
import hashlib
import importlib.util
import json
import os
import sys
import tempfile
import time
from fractions import Fraction as F
from itertools import product as _product

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normos = os.path.normpath(os.path.join(HERE, "..", ".."))
L137_DIR = os.path.join(ROOT, "audits", "lambda137-sheaf-prev")
L137_CODE = os.path.join(L137_DIR, "l137_sheaf.py")
L137_CENSUS = os.path.join(L137_DIR, "l137-built-census.jsonl")
L105_DIR = os.path.join(ROOT, "audits", "lambda105-census-base-rate")
CENSUS = os.path.join(L105_DIR, "census-records.jsonl")
BASE_CODE = os.path.join(L105_DIR, "base_rate_census.py")
L154_DIR = os.path.join(ROOT, "audits", "lambda154-fourth-notion")
L154_CODE = os.path.join(L154_DIR, "l154_fourth.py")
L154_L1 = os.path.join(L154_DIR, "l154-l1-join.jsonl")
L154_L2 = os.path.join(L154_DIR, "l154-l2-table.json")
L156_CODE = os.path.join(ROOT, "audits", "lambda156-c4-residue",
                         "l156_c4residue.py")
E028 = os.path.join(ROOT, "experiments", "exp-028-hinge-expansions")

M_BOX = F(4)          # the census box [-4,4]^2 (base_rate_census l.87)

SHA_PINS = {
    L137_CENSUS: "9a2917345a7eb0d9eb0eb9e98ad7ed07bcd01a704a7be92cf"
                 "90851f1bd8585f8",
    L137_CODE: "50109be477183cc1fa61f45e14b1bddf836a666fd42cfe22bc"
               "a646ac0297e149",
    CENSUS: "8b45c6258a9015c0938b949309a880c8a5b59de7db6f7fd7fd4f"
            "dcca69626fdd",
    BASE_CODE: "b4bca89279f13fbe67857f8c15d980be2655ca9c155a886116"
               "e9a1dc5915a864",
    L154_L1: "29d10c6eae37195451acc84a8b12dec929579852769f2d9407d"
             "96735b313cbd2",
    L154_L2: "e36a1904eb7e3c6d541ff215c4d3c95d2cace47ecb732ee45873"
             "61f308b89b91",
    L154_CODE: "f5a0dcc69ce5deea75b669e8560b82a0718f0d54e01dd8168fa"
               "171b36ac5ed5d",
    L156_CODE: "652b8c24e9d4d30d8c6308ea5b283ba3436e6edc94add9fcd8f"
               "5531582815002",
}

# ---- the verbatim-copy expectation (source file → function names) ----
VERBATIM_EXPECT = {
    "l137_sheaf.py": (L137_CODE, [
        "canonical_line", "clip_interval", "seg_of_line", "seg_point",
        "seg_t", "line_intersect", "_gcd3", "norm_line",
        "state_masked_forms_gen", "origin_lines_gen", "_side_piece_gen",
        "kv_wall_jump_gen", "net_forms_states", "kv_census_gen",
        "fired_mus", "wall_class", "parse_params"]),
    "base_rate_census.py": (BASE_CODE, [
        "state_masked_forms", "f2s", "flats_of", "origin_lines",
        "_load", "universe_net"]),
    "l154_fourth.py": (L154_CODE, ["_side_grad_direct", "_direct_jump"]),
}
# chain-closure targets: my copies must ALSO equal these lanes' own
# verified copies (λ156 verified vs λ149/λ105; λ154 vs the emission sources).
# PRE-RUN BATTERY REPAIR (before L1, the λ156 "where shared" reading made
# exact): canonical_line/clip_interval/seg_of_line exist in TWO textual
# variants across the corpus — l137_sheaf.py + l154_fourth.py carry the
# "(via kv_probe …)" docstring annotations (this lane's designated source
# per skeleton §3 item 1), λ156's own copies pin to base_rate_census.py
# (bare docstrings).  Those three therefore take their chain closure via
# λ154 (whose copies match l137_sheaf.py byte-for-byte); they are NOT
# textually shared with λ156 and are excluded from the λ156 chain list.
CHAIN_EXPECT = {
    L156_CODE: ["state_masked_forms", "f2s",
                "flats_of", "origin_lines",
                "_load", "universe_net", "_gcd3", "norm_line",
                "state_masked_forms_gen", "origin_lines_gen",
                "parse_params"],
    L154_CODE: ["clip_interval", "seg_of_line", "seg_point", "seg_t",
                "line_intersect", "canonical_line", "_gcd3", "norm_line",
                "state_masked_forms_gen", "origin_lines_gen", "fired_mus",
                "wall_class", "parse_params", "_load", "universe_net",
                "_side_grad_direct", "_direct_jump"],
}

reps = None   # loaded lazily (audit leg only) via the verbatim _load


# ============ VERBATIM COPIES (byte-verified at l0) ====================

# ---------------- copied VERBATIM from l137_sheaf.py --------------------

def canonical_line(a1, a2, c):
    """reps.py l.96-101, verbatim (via kv_probe l.66-70)."""
    if a1 < 0 or (a1 == 0 and a2 < 0):
        return (-a1, -a2, -c)
    return (a1, a2, c)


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


# ---------------- κ_v core, GENERALIZED (l137; prereg §3) --------------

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


def _side_piece_gen(line, p, sigma, forms, W1, b1, outw, b3):
    """kv_probe l.197-255 generalized: the one-sided affine piece of f on
    side sigma of `line` at interior point p.  Returns ((a0, a1c, cc),
    st).  Exact rational algebra only (F1)."""
    n1 = len(W1)
    a1n, a2n = line[0], line[1]
    s = []
    for i in range(n1):
        v = F(W1[i][0]) * p[0] + F(W1[i][1]) * p[1] + F(b1[i])
        if v > 0:
            s.append(1)
        elif v < 0:
            s.append(0)
        else:
            d = sigma * (F(W1[i][0]) * a1n + F(W1[i][1]) * a2n)
            if d == 0:
                # degenerate zero-row unit (pre == 0 identically):
                # h_i = ReLU(0) = 0 either way; state immaterial.
                assert (F(W1[i][0]), F(W1[i][1])) == (F(0), F(0))
                s.append(0)
            else:
                s.append(1 if d > 0 else 0)
    st = tuple(s)
    fs = forms[st]
    a0 = F(0); a1c = F(0); cc = F(b3)
    for j in range(len(outw)):
        if F(outw[j]) == 0:
            continue                      # dead reader: no f contribution
        (r0, r1, bb) = fs[j]
        if (r0, r1) == (F(0), F(0)):
            if bb > 0:
                cc += F(outw[j]) * bb
            continue
        v = r0 * p[0] + r1 * p[1] + bb
        if v == 0:
            d = sigma * (r0 * a1n + r1 * a2n)
            if d == 0:
                raise AssertionError("interior point on foreign mask line")
            active = d > 0
        else:
            active = v > 0
        if active:
            a0 += F(outw[j]) * r0
            a1c += F(outw[j]) * r1
            cc += F(outw[j]) * bb
    return (a0, a1c, cc), st


def kv_wall_jump_gen(line, p, forms, W1, b1, outw, b3):
    """kv_probe l.258-269 generalized: exact two-sided gradient jump of f
    across `line` at interior point p + the continuity self-check."""
    (ap0, ap1, cp), stp = _side_piece_gen(line, p, 1, forms, W1, b1, outw, b3)
    (am0, am1, cm), stm = _side_piece_gen(line, p, -1, forms, W1, b1, outw, b3)
    cont = (ap0 * p[0] + ap1 * p[1] + cp) == (am0 * p[0] + am1 * p[1] + cm)
    return ((ap0 - am0, ap1 - am1), cont), (stp, stm)


def net_forms_states(W1, b1, W2, b2):
    return {s: state_masked_forms_gen(W1, b1, W2, b2, s)
            for s in _product((0, 1), repeat=len(W1))}


def kv_census_gen(W1, b1, W2, b2, outw, b3=F(0)):
    """kv_probe l.272-341 generalized: the exact parameter-side wall
    census on the census box [-4,4]^2 — per on-box inventory wall:
    functional flag, subsegment pieces [(u, v, d0, d1)], etc.  For
    [2,2,2,1] (b3=0) this must equal kv_probe's kv_census exactly."""
    forms = net_forms_states(W1, b1, W2, b2)
    L1set, L2set = origin_lines_gen(W1, b1, W2, b2, outw)
    inv = set()
    for ln in (L1set | L2set):
        nl = norm_line(*ln)
        if nl is not None:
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
            ((d0, d1), cont), _sts = kv_wall_jump_gen(
                ln, p, forms, W1, b1, outw, b3)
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
            "n_walls_onbox": len(onbox), "inventory": sorted(inv)}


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


def parse_params(pj):
    """kv_probe l.496-498, verbatim: census-record params → Fractions."""
    return ([[F(x) for x in row] for row in pj[0]], [F(x) for x in pj[1]],
            [[F(x) for x in row] for row in pj[2]], [F(x) for x in pj[3]],
            [F(x) for x in pj[4]])


# ------- copied VERBATIM from base_rate_census.py (λ105 census) ---------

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


def f2s(x):
    return str(F(x))


def flats_of(lines):
    """h019_triple_point_census.py l.46-70, VERBATIM (the frozen flat
    census): exact concurrence classes with k >= 3 lines, in-box
    (|x| <= 4)."""
    n = len(lines)
    pts = {}
    for i in range(n):
        for j in range(i + 1, n):
            (a1, b1, c1), (a2, b2, c2) = lines[i], lines[j]
            det = a1 * b2 - a2 * b1
            if det == 0:
                continue
            x = ((-c1) * b2 - b1 * (-c2)) / det
            y = (a1 * (-c2) - (-c1) * a2) / det
            if abs(x) > M_BOX or abs(y) > M_BOX:
                continue
            ks = [k for k in range(n)
                  if lines[k][0] * x + lines[k][1] * y
                  + lines[k][2] == 0]
            if len(ks) >= 3:
                pts.setdefault((x, y), set()).update(ks)
    out = {}
    for (x, y), ks in pts.items():
        out[(x, y)] = max(out.get((x, y), 0), len(ks))
    return out


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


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


def origin_lines(params_n):
    """Wall-origin line sets (report §4.4)."""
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


# ---- copied VERBATIM from l154_fourth.py (route (b), d971912) ---------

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


# ============ byte-verify battery =======================================

def _func_sources(path):
    tree = ast.parse(open(path).read())
    out = {}
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            out[node.name] = ast.get_source_segment(
                open(path).read(), node)
    return out


def byteverify_copies():
    """ast source-segment comparison: my copies == the emission sources
    == the λ154/λ156 chain copies.  A mismatch aborts (F0-class)."""
    mine = _func_sources(os.path.join(HERE, "l161_sheafcarrier.py"))
    fails = []
    n_checks = 0
    for label, (path, funcs) in VERBATIM_EXPECT.items():
        src = _func_sources(path)
        for fn in funcs:
            n_checks += 1
            if fn not in mine:
                fails.append(f"my copy missing: {fn}")
            elif fn not in src:
                fails.append(f"{label}: source function missing: {fn}")
            elif mine[fn] != src[fn]:
                fails.append(f"{label}.{fn}: my copy != source")
    for cpath, funcs in CHAIN_EXPECT.items():
        chain = _func_sources(cpath)
        for fn in funcs:
            n_checks += 1
            if fn not in mine:
                fails.append(f"my copy missing: {fn}")
            elif fn not in chain:
                fails.append(f"chain {os.path.basename(cpath)}: "
                             f"function missing: {fn}")
            elif mine[fn] != chain[fn]:
                fails.append(f"chain {os.path.basename(cpath)}.{fn}: "
                             f"my copy != chain copy")
    if fails:
        raise AssertionError("VERBATIM BATTERY FAILED:\n  "
                             + "\n  ".join(fails))
    return n_checks


def sha_check():
    for path, want in SHA_PINS.items():
        got = hashlib.sha256(open(path, "rb").read()).hexdigest()
        if got != want:
            raise AssertionError(f"sha256 mismatch {path}: "
                                 f"{got} != pinned {want}")


# ============ data loading ==============================================

def load_all():
    t0 = time.time()
    recs = {}          # census records: net -> record
    n_status = {"ok": 0, "build_fail": 0}
    n_flagged = 0
    n_flagged_buildfail = 0
    with open(CENSUS) as fh:
        for line in fh:
            r = json.loads(line)
            recs[r["net"]] = r
            n_status[r["status"]] = n_status.get(r["status"], 0) + 1
            if r["stratum"]["flagged"]:
                n_flagged += 1
                if r["status"] == "build_fail":
                    n_flagged_buildfail += 1
    l137 = {}
    with open(L137_CENSUS) as fh:
        for line in fh:
            d = json.loads(line)
            l137[d["net"]] = d
    join = {}
    with open(L154_L1) as fh:
        for line in fh:
            d = json.loads(line)
            join[d["net"]] = d
    l2tab = json.load(open(L154_L2))
    dt = time.time() - t0
    return recs, n_status, n_flagged, n_flagged_buildfail, l137, join, l2tab, dt


# ============ per-net machinery =========================================

def parse_key(key):
    return tuple(F(x) for x in key.split(","))


def net_wall_structures(kv):
    """Per census wall: line, seg, ts, pieces with fired flags, cls,
    fired_mu — from MY kv_census_gen recompute (pinned to the census
    row by the caller)."""
    out = {}
    for ln, d in kv["walls"].items():
        key = ",".join(str(x) for x in ln)
        seg = seg_of_line(ln)
        pieces = [(p[0], p[1], p[2], p[3]) for p in d["pieces"]]
        ts = ([pieces[0][0]] + [p[1] for p in pieces]
              if pieces else [seg["tlo"]])
        mus = fired_mus(ln, pieces)
        out[key] = {
            "line": ln, "seg": seg, "ts": ts, "pieces": pieces,
            "functional": d["functional"], "cls": wall_class(mus),
            "fired_mu": mus,
            "fired": [(p[2], p[3]) != (F(0), F(0)) for p in pieces],
        }
    return out


def classify_witness(P, walls, fired_override=None):
    """The frozen §2.1.2 classification.  fired_override (audit leg):
    {key: [bool per piece]} — direct-evaluation fired-ness.
    Returns (cls, on_keys, sheaf_on_keys, carrier_walls, carrier_mus,
    strict_interior)."""
    x, y = P
    on_keys = []
    for key, w in walls.items():
        a, b, c = w["line"]
        if a * x + b * y + c == 0:          # the exact no-tolerance test
            on_keys.append(key)
    sheaf_on = [k for k in on_keys if walls[k]["cls"] == "SHEAF"]
    fired_of = (lambda k, i: fired_override[k][i]
                if fired_override is not None else walls[k]["fired"][i])
    cls_a = False
    strict_a = False
    carrier_walls = []
    carrier_mus = []
    for k in sheaf_on:
        w = walls[k]
        t = seg_t(w["seg"], P)
        # the cut-point lemma machinery check (§2.1.1): t is a
        # decomposition boundary point on every containing wall
        if w["pieces"]:
            assert t in w["ts"], \
                f"cut-point lemma violated: t={t} not in ts {w['ts']}"
        else:
            assert w["seg"]["tlo"] == w["seg"]["thi"] == t, \
                "degenerate-segment lemma violation"
        for i, (u, v, d0, d1) in enumerate(w["pieces"]):
            fr = fired_of(k, i)
            if u <= t <= v and fr:
                cls_a = True
                if k not in carrier_walls:
                    carrier_walls.append(k)
                    mu = (d0 / w["line"][0] if w["line"][0] != 0
                          else d1 / w["line"][1])
                    carrier_mus.append(str(mu))
            if u < t < v and fr:
                strict_a = True
    if cls_a:
        cls = "A"
    elif sheaf_on:
        cls = "B"
    elif on_keys:
        cls = "C"
    else:
        cls = "D"
    return cls, on_keys, sheaf_on, carrier_walls, carrier_mus, strict_a


def process_net(nid, rec, l137row):
    """L0 pins + L1 incidence for one sheaf net.  Returns the kv
    recompute + wall structures + witness list + pin failure list."""
    fails = []
    cens = rec["census"]
    # -- census-record witness pins
    if not cens.get("flat_rich"):
        fails.append(f"net {nid}: flat_rich false on a sheaf net")
    if cens.get("origin_violations"):
        fails.append(f"net {nid}: origin_violations nonempty: "
                     f"{cens['origin_violations']}")
    if not cens.get("flats_func"):
        fails.append(f"net {nid}: empty flats_func on a sheaf net")
    # -- P1(i): every record ON-BOX wall is a census key (after norm_line)
    rec_onbox_keys = set()
    for w in cens["walls"]:
        if w["on_box"]:
            nl = norm_line(F(w["line"][0]), F(w["line"][1]),
                           F(w["line"][2]))
            if nl is None:
                fails.append(f"net {nid}: degenerate record wall line")
                continue
            k = ",".join(str(v) for v in nl)
            if k not in l137row["walls"]:
                fails.append(f"net {nid}: record on-box wall {k} "
                             "not a λ137 census key")
            rec_onbox_keys.add(k)
    # -- the κ_v recompute (params from the record itself)
    pn = parse_params(rec["params"])
    kv = kv_census_gen(*pn, F(0))
    walls = net_wall_structures(kv)
    # -- census reproduction pins (§3 item 4)
    if set(walls.keys()) != set(l137row["walls"].keys()):
        fails.append(f"net {nid}: recomputed key set != census keys")
    else:
        n_func = n_sheaf = n_ck = 0
        for key, w in walls.items():
            st = l137row["walls"][key]
            if w["functional"] != st["functional"]:
                fails.append(f"net {nid} wall {key}: functional "
                             f"{w['functional']} != {st['functional']}")
            if w["cls"] != st["cls"]:
                fails.append(f"net {nid} wall {key}: cls {w['cls']} "
                             f"!= {st['cls']}")
            if sorted(str(m) for m in w["fired_mu"]) != st["fired_mu"]:
                fails.append(f"net {nid} wall {key}: fired_mu "
                             f"{sorted(str(m) for m in w['fired_mu'])} "
                             f"!= {st['fired_mu']}")
            if w["functional"]:
                n_func += 1
                if w["cls"] == "SHEAF":
                    n_sheaf += 1
                elif w["cls"] == "CK-const":
                    n_ck += 1
        if (n_func, n_sheaf, n_ck) != (l137row["n_functional"],
                                       l137row["n_sheaf"],
                                       l137row["n_ck"]):
            fails.append(f"net {nid}: net counts "
                         f"{(n_func, n_sheaf, n_ck)} != "
                         f"{(l137row['n_functional'], l137row['n_sheaf'], l137row['n_ck'])}")
    # -- Leg A: the witness recompute (the λ156 64/64 idiom)
    func_lines = []
    for w in cens["walls"]:
        if w["on_box"] and w.get("functional"):
            func_lines.append(tuple(F(x) for x in w["line"]))
    recomp = flats_of(func_lines)
    stored = {}
    for fl in (cens["flats_func"] or []):
        stored[(F(fl["xy"][0]), F(fl["xy"][1]))] = fl["k"]
    if recomp != stored:
        fails.append(f"net {nid}: Leg-A witness recompute mismatch: "
                     f"recomputed {sorted((str(p), k) for p, k in recomp.items())} "
                     f"vs stored "
                     f"{sorted((str(p), k) for p, k in stored.items())}")
    return kv, walls, stored, fails


# ============ audit leg (route (b), direct exact f-evaluation) =========

def audit_net(nid, rec, walls, stored_witnesses):
    """The §2.1.4 direct-evaluation cross-check for one audit net.
    Returns (record, fails)."""
    global reps
    fails = []
    if reps is None:
        fc1 = _load("fc1", os.path.join(E028, "run_fc1.py"))
        reps = fc1.reps
    pn = parse_params(rec["params"])
    W1p, b1p, W2p, b2p, outwp = pn
    net_obj = universe_net(pn)

    def f(x):
        return reps.net_eval(net_obj, x)

    # the FULL parameter-side candidate kink superset (the d971912
    # amendment inventory — exactly kv_census_gen's own construction)
    L1s, L2s = origin_lines_gen(W1p, b1p, W2p, b2p, outwp)
    inv_lines = []
    for ln in sorted(L1s | L2s):
        nl = norm_line(*ln)
        if nl is not None:
            inv_lines.append(nl)
    direct_fired = {}
    per_wall = {}
    n_ambiguous = 0
    for key in sorted(walls.keys()):
        line = parse_key(key)
        if line not in inv_lines:
            fails.append(f"net {nid} wall {key}: census key not in the "
                         "parameter-side inventory")
        others = [l2 for l2 in inv_lines if l2 != line]
        seg = seg_of_line(line)
        mus = set()
        fired_flags = []
        amb_here = 0
        for (u, v, d0, d1) in walls[key]["pieces"]:
            t = (u + v) / 2
            p = seg_point(seg, t)
            J = _direct_jump(f, line, p, others)
            if J == "AMBIGUOUS":
                amb_here += 1
                fired_flags.append(None)      # undetermined
                continue
            j0, j1 = J
            if (j0, j1) != (F(0), F(0)):
                assert j0 * line[1] == j1 * line[0], \
                    "direct jump not parallel to wall normal"
                mu = j0 / line[0] if line[0] != 0 else j1 / line[1]
                mus.add(mu)
                fired_flags.append(True)
            else:
                fired_flags.append(False)
        n_ambiguous += amb_here
        dmu = sorted(str(m) for m in mus)
        st = None          # census row access is done by the caller
        per_wall[key] = {"direct_fired_mu": dmu,
                         "direct_cls": wall_class(mus),
                         "n_ambiguous": amb_here,
                         "fired_flags": fired_flags}
        direct_fired[key] = fired_flags
    rec_out = {"net": nid, "per_wall": {
        k: {kk: vv for kk, vv in v.items() if kk != "fired_flags"}
        for k, v in per_wall.items()},
        "n_ambiguous_subsegments": n_ambiguous}
    return rec_out, direct_fired, fails


# ============ L0 =========================================================

def run_l0(recs, n_status, n_flagged, n_flagged_buildfail, l137, join,
           l2tab):
    fails = []
    pins = {}
    n_ver = byteverify_copies()
    pins["verbatim_copies_verified"] = n_ver
    sha_check()
    pins["sha_pins"] = "all pass (8 substrates)"
    # denominator pins
    if n_status != {"ok": 9860, "build_fail": 140}:
        fails.append(f"denominator status pins: {n_status}")
    if n_flagged != 1179 or n_flagged_buildfail != 140:
        fails.append(f"flagged pins: flagged {n_flagged}, "
                     f"build_fail-among-flagged {n_flagged_buildfail}")
    if len(recs) != 10000 or len(join) != 8821:
        fails.append(f"record counts: census {len(recs)}, join {len(join)}")
    # λ137 clean-flag consistency on all 10,000
    n_clean_l137 = 0
    for nid, row in l137.items():
        rec = recs[nid]
        want = (rec["status"] == "ok") and not rec["stratum"]["flagged"]
        if bool(row["clean"]) != want:
            fails.append(f"net {nid}: l137 clean flag != census-derived")
        if row["clean"]:
            n_clean_l137 += 1
    if n_clean_l137 != 8821:
        fails.append(f"l137 clean count {n_clean_l137} != 8821")
    # join pins over the 8,821
    n_conc_eq = n_box_eq = 0
    for nid, j in join.items():
        cens = recs[nid]["census"]
        if j["conc"] == cens.get("flat_rich"):
            n_conc_eq += 1
        if j["box_exceeds"] == cens.get("census_box_exceeds_certified"):
            n_box_eq += 1
    if n_conc_eq != 8821:
        fails.append(f"conc == flat_rich join: {n_conc_eq}/8821")
    if n_box_eq != 8821:
        fails.append(f"box_exceeds join: {n_box_eq}/8821")
    # the 1,214 sheaf list byte-identity (both ways)
    sheaf_join = sorted(nid for nid, j in join.items() if j["sheaf"])
    sheaf_l137 = sorted(nid for nid, row in l137.items()
                        if row["sheaf_net"] and row["clean"])
    if sheaf_join != sheaf_l137:
        fails.append("the 1,214-net sheaf list byte-identity FAILED")
    if len(sheaf_join) != 1214:
        fails.append(f"sheaf list length {len(sheaf_join)} != 1214")
    pins["sheaf_list"] = sheaf_join
    # λ154 join-column + l2-table pins
    n_conc_on_sheaf = sum(1 for nid in sheaf_join if join[nid]["conc"])
    if n_conc_on_sheaf != 1214:
        fails.append(f"conc on sheaf nets {n_conc_on_sheaf} != 1214 "
                     "(the exact containment pin)")
    marg = l2tab["marginals"]
    if marg["conc"]["count"] != 3902 or marg["sheaf"]["count"] != 1214:
        fails.append(f"l154 marginal pins: {marg}")
    sc = l2tab["containments"]["sheaf=>conc"]
    if (sc["|A|"], sc["|A_and_B|"], sc["|exceptions|"]) != (1214, 1214, 0):
        fails.append(f"l154 sheaf=>conc pin: {sc}")
    cbe = l2tab["census_complete_vs_box_exceeds"]
    if (cbe["census_complete"]["n"], cbe["census_complete"]["sheaf"]) != \
            (7754, 1191):
        fails.append(f"l154 census_complete pin: {cbe['census_complete']}")
    if (cbe["box_exceeds"]["n"], cbe["box_exceeds"]["sheaf"]) != \
            (1067, 23):
        fails.append(f"l154 box_exceeds pin: {cbe['box_exceeds']}")
    bands_l2 = l2tab["n_functional_bands"]
    # band + box pins over the 1,214 from the join columns
    band_counts = {"0": 0, "1-2": 0, "3-4": 0, "5+": 0}
    box_counts = {True: 0, False: 0}
    for nid in sheaf_join:
        nf = join[nid]["nf"]
        band = "0" if nf == 0 else "1-2" if nf <= 2 else \
            "3-4" if nf <= 4 else "5+"
        band_counts[band] += 1
        box_counts[join[nid]["box_exceeds"]] += 1
    if band_counts != {"0": 0, "1-2": 0, "3-4": 365, "5+": 849}:
        fails.append(f"band pins over the 1,214: {band_counts}")
    for b in ("0", "1-2", "3-4", "5+"):
        if bands_l2[b]["sheaf"] != band_counts[b]:
            fails.append(f"l154 band table pin {b}: {bands_l2[b]['sheaf']}"
                         f" != {band_counts[b]}")
    if box_counts != {True: 23, False: 1191}:
        fails.append(f"box_exceeds pins over the 1,214: {box_counts}")
    pins["band_counts"] = band_counts
    pins["box_counts"] = {str(k): v for k, v in box_counts.items()}
    return pins, sheaf_join, fails


# ============ L1 =========================================================

def run_l1(recs, l137, join, sheaf_list, limit=None, audit_nets=(),
           census_rows=None):
    """The incidence census (+ the census reproduction + Leg-A pins per
    net).  Returns (per-net rows, audit records, fails, strict_count)."""
    census_rows = census_rows if census_rows is not None else l137
    fails = []
    rows = []
    audit_records = {}
    strict_total = 0
    for nid in (sheaf_list[:limit] if limit is not None else sheaf_list):
        rec = recs[nid]
        l137row = census_rows[nid]
        kv, walls, witnesses, pfails = process_net(nid, rec, l137row)
        fails.extend(pfails)
        wit_rows = []
        ncls = {"A": 0, "B": 0, "C": 0, "D": 0}
        strict_here = 0
        carrier_walls_set = set()
        for (P, k) in sorted(witnesses.items()):
            cls, on_keys, sheaf_on, cw, cmus, strict_a = classify_witness(
                P, walls)
            ncls[cls] += 1
            if strict_a:
                strict_here += 1
            carrier_walls_set.update(cw)
            wit_rows.append({
                "xy": [str(P[0]), str(P[1])], "k": k, "class": cls,
                "on": on_keys, "sheaf_on": sheaf_on,
                "carrier_walls": cw, "carrier_mus": cmus})
        strict_total += strict_here
        nf = join[nid]["nf"]
        band = "0" if nf == 0 else "1-2" if nf <= 2 else \
            "3-4" if nf <= 4 else "5+"
        n_sheaf_walls = sum(1 for w in walls.values() if w["cls"] == "SHEAF")
        best = ("A" if ncls["A"] else "B" if ncls["B"]
                else "C" if ncls["C"] else "D")
        rows.append({
            "net": nid, "n_witnesses": len(wit_rows),
            "class_counts": ncls, "best_class": best,
            "carrier": ncls["A"] > 0,
            "n_sheaf_walls": n_sheaf_walls,
            "n_sheaf_walls_carried": len(carrier_walls_set),
            "nf": nf, "band": band,
            "box_exceeds": bool(join[nid]["box_exceeds"]),
            "strict_interior_witness": strict_here > 0,
            "witnesses": wit_rows})
        # ---- the audit leg
        if nid in audit_nets:
            arec, direct_fired, afails = audit_net(nid, rec, walls,
                                                    witnesses)
            fails.extend(afails)
            # census-row agreement for the direct fired-μ sets
            for key, pw in arec["per_wall"].items():
                st = l137row["walls"][key]
                if pw["direct_fired_mu"] != st["fired_mu"]:
                    fails.append(f"net {nid} wall {key}: direct "
                                 f"fired_mu {pw['direct_fired_mu']} != "
                                 f"census {st['fired_mu']}")
                if pw["direct_cls"] != st["cls"]:
                    fails.append(f"net {nid} wall {key}: direct cls "
                                 f"{pw['direct_cls']} != census "
                                 f"{st['cls']}")
            # witness class re-derivation under direct fired-ness
            cls_disagree = []
            for w in rows[-1]["witnesses"]:
                P = (F(w["xy"][0]), F(w["xy"][1]))
                dcls, _, _, dcw, _, _ = classify_witness(
                    P, walls, fired_override=direct_fired)
                if dcls != w["class"]:
                    cls_disagree.append((w["xy"], w["class"], dcls))
                elif w["class"] == "A":
                    # the adjacent fired subsegment's direct jump != 0
                    for k in dcw:
                        pass              # asserted via class agreement
            if cls_disagree:
                fails.append(f"net {nid}: direct-route class "
                             f"disagreements: {cls_disagree}")
            arec["n_class_disagreements"] = len(cls_disagree)
            audit_records[nid] = arec
    return rows, audit_records, fails, strict_total


# ============ L2 =========================================================

def run_l2(rows, strict_total, pins):
    n_nets = len(rows)
    carrier_count = sum(1 for r in rows if r["carrier"])
    frac = F(carrier_count, n_nets)
    verdict = {
        "carrier_count": carrier_count,
        "denominator": n_nets,
        "fraction": {"n": carrier_count, "d": n_nets,
                     "str": f"{carrier_count}/{n_nets}"},
        "pct_display": round(float(frac) * 100, 4),
        "bar_threshold_exact": "95/100 ⟹ carrier_count ≥ 1,154",
        "bar_threshold_literal_register": "(≥ 1,153)",
        "BAR_CARRIER_ON_fires_exact": bool(100 * carrier_count
                                           >= 95 * n_nets),
        "BAR_CARRIER_ON_fires_literal_1153": bool(carrier_count >= 1153),
        "BAR_CARRIER_OFF_fires_exact": bool(100 * carrier_count
                                            < 95 * n_nets),
        "divergence_window_1153": carrier_count == 1153,
        "strict_interior_carrier_nets": strict_total,
        "strict_interior_expected": 0,
    }
    nets_by_best = {"A": 0, "B": 0, "C": 0, "D": 0}
    wit_by_class = {"A": 0, "B": 0, "C": 0, "D": 0}
    band_tab = {}
    box_tab = {True: [0, 0], False: [0, 0]}
    tot_sheaf_walls = 0
    tot_carried_walls = 0
    k_hist = {}
    non_carried = {"band": {}, "box": {True: 0, False: 0}, "best": {}}
    for r in rows:
        nets_by_best[r["best_class"]] += 1
        for w in r["witnesses"]:
            wit_by_class[w["class"]] += 1
            if w["class"] == "A":
                k_hist[w["k"]] = k_hist.get(w["k"], 0) + 1
        b = r["band"]
        bt = band_tab.setdefault(b, [0, 0])
        bt[0] += 1 if r["carrier"] else 0
        bt[1] += 1
        bx = box_tab[r["box_exceeds"]]
        bx[0] += 1 if r["carrier"] else 0
        bx[1] += 1
        tot_sheaf_walls += r["n_sheaf_walls"]
        tot_carried_walls += r["n_sheaf_walls_carried"]
        if not r["carrier"]:
            nb = non_carried["band"].setdefault(b, 0)
            non_carried["band"][b] = nb + 1
            non_carried["box"][r["box_exceeds"]] += 1
            non_carried["best"][r["best_class"]] = \
                non_carried["best"].get(r["best_class"], 0) + 1
    return {
        "verdict": verdict,
        "nets_by_best_class": nets_by_best,
        "witness_class_census": wit_by_class,
        "band_x_carrier": {k: [v[0], v[1]] for k, v in band_tab.items()},
        "box_exceeds_x_carrier": {str(k): v for k, v in box_tab.items()},
        "sheaf_wall_census": {"total_sheaf_walls": tot_sheaf_walls,
                              "walls_carrying_A_witness":
                                  tot_carried_walls},
        "carrier_witness_k_histogram": {str(k): v
                                        for k, v in sorted(k_hist.items())},
        "non_carried_anatomy": {
            "n": sum(non_carried["best"].values()),
            "by_band": non_carried["band"],
            "by_box": {str(k): v for k, v in non_carried["box"].items()},
            "by_best_class": non_carried["best"]},
    }


# ============ atomic write ==============================================

def atomic_write_json(path, obj):
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path),
                                prefix=".tmp-l161-")
    try:
        with os.fdopen(fd, "w") as fh:
            json.dump(obj, fh, indent=1, default=str)
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.remove(tmp)
        raise


# ============ modes =====================================================

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "run"
    t_wall0 = time.time()
    t_cpu0 = time.process_time()
    print(f"=== λ161 SHEAF-CARRIER mode={mode} (nice "
          f"{os.nice(0)}) ===", flush=True)
    recs, n_status, n_flagged, n_flagged_buildfail, l137, join, l2tab, \
        dt_load = load_all()
    print(f"loaded in {dt_load:.1f}s "
          f"({len(recs)} census records, {len(l137)} l137 rows, "
          f"{len(join)} join rows)", flush=True)
    pins, sheaf_list, fails = run_l0(recs, n_status, n_flagged,
                                     n_flagged_buildfail, l137, join,
                                     l2tab)
    print(f"L0 pins: verbatim {pins['verbatim_copies_verified']} copies "
          "byte-verified; sheaf list byte-identity "
          f"{len(pins['sheaf_list'])} nets; "
          f"{'FAILS: ' + repr(fails) if fails else 'all pass'}",
          flush=True)

    if mode == "l0":
        atomic_write_json(os.path.join(HERE, "l161-l0.json"),
                          {"mode": "l0", "pins": {
                              k: v for k, v in pins.items()},
                           "fails": fails})
        print("l0 done", flush=True)
        return

    audit_nets = tuple(sheaf_list[i] for i in range(0, 1214, 61))[:20]
    if mode == "smoke":
        rows, arecs, sfails, strict_total = run_l1(
            recs, l137, join, sheaf_list[:20], limit=20,
            audit_nets=tuple(sheaf_list[:3]))
        print(f"smoke: 20 nets processed, "
              f"{sum(r['n_witnesses'] for r in rows)} witnesses, "
              f"{sum(1 for r in rows if r['carrier'])} carriers, "
              f"strict-interior {strict_total}, "
              f"audit nets {tuple(sheaf_list[:3])}",
              flush=True)
        print(f"smoke fails: {sfails if sfails else 'NONE'}", flush=True)
        return

    # ---- the registered run
    rows, arecs, sfails, strict_total = run_l1(
        recs, l137, join, sheaf_list, audit_nets=audit_nets)
    fails.extend(sfails)
    n_wit = sum(r["n_witnesses"] for r in rows)
    print(f"L1: {len(rows)} nets, {n_wit} witnesses, "
          f"{sum(1 for r in rows if r['carrier'])} carriers, "
          f"strict-interior {strict_total}", flush=True)
    l2 = run_l2(rows, strict_total, pins)
    v = l2["verdict"]
    print(f"L2: carrier_count {v['carrier_count']}/{v['denominator']} "
          f"({v['pct_display']}%); BAR-CARRIER-ON (exact ≥1,154): "
          f"{v['BAR_CARRIER_ON_fires_exact']}; "
          f"BAR-CARRIER-OFF (exact): {v['BAR_CARRIER_OFF_fires_exact']}",
          flush=True)
    # hygiene asserts
    for bad in ("probe_pair87", "l78-fg-p1-verify2"):
        assert not any(bad in m for m in sys.modules), \
            f"forbidden module imported: {bad}"
    cpu = time.process_time() - t_cpu0
    wall = time.time() - t_wall0
    out = {
        "mode": "run",
        "lane": "λ161 / unit 177 (C-2 SHEAF-CARRIER)",
        "timing": {"wall_seconds": wall, "cpu_seconds": cpu,
                   "load_seconds": dt_load},
        "l0": {"verbatim_copies_verified":
                   pins["verbatim_copies_verified"],
               "sheaf_list_byte_identity": True,
               "band_counts": pins["band_counts"],
               "box_counts": pins["box_counts"],
               "pins_all_pass": not fails,
               "fails": fails},
        "l1": {"n_nets": len(rows), "n_witnesses": n_wit,
               "strict_interior_total": strict_total},
        "l2": l2,
        "audit": {"nets": list(audit_nets),
                  "n_ambiguous_subsegments_total": sum(
                      a["n_ambiguous_subsegments"]
                      for a in arecs.values()),
                  "records": arecs},
        "hygiene": {"probe_pair87_not_imported": True,
                    "l78-fg-p1-verify2_not_imported": True},
    }
    atomic_write_json(os.path.join(HERE, "results-l161.json"), out)
    with open(os.path.join(HERE, "l161-l1-incidence.jsonl"), "w") as fh:
        for r in rows:
            fh.write(json.dumps(r, default=str) + "\n")
    print(f"results-l161.json + l161-l1-incidence.jsonl written "
          f"atomically; cpu {cpu:.1f}s wall {wall:.1f}s", flush=True)
    if fails:
        print(f"!!! {len(fails)} PIN/L1 FAILURES — F1-class; "
              "results recorded, lane STOPS for report", flush=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
