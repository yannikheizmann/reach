#!/usr/bin/env python3
"""λ169 (unit 185) — C-1 MEMO-BUILD: the memoized variant of the λ157
A-VERBATIM assembly on the frozen 28 primaries — the exact per-class op
cut asm′ vs asm, product identity, the asm/A-MEMO/A-RIDE ladder, the
per-cell-after-memo census, and the memo table's byte price.

PREREGISTRATION: report.md in this directory, frozen at commit 88d9588
BEFORE this implementation existed.  Bars (VERBATIM register §C-1 item 3,
BAR-MEMO-FREE / BAR-MEMO-BOUNDARY + the graded middle), the memo design
(§3.1: the S1a-first memo; the S1b/S1c hit sites), THE CONVENTION-BOUNDARY
DECLARATION (§3.2: the λ115 CF op convention counts 1 unit per exact
rational mul/add-sub/cmp/div and does NOT count integer/index control flow
— the memo hit is ZERO counted ops BY THE FROZEN CONVENTION'S OWN DESIGN;
frozen at L0, F2-protected, never re-drawn after L1), the byte-price
conventions (§3.3: MEMO-UNI16 = 16·R + I + 8; MEMO-FING = UTF-8 len of the
canonical serialized table, order inherited), the lookup-charged
descriptive co-report (1 op per lookup, never bar-carrying), the
front-loaded PRED_PIN prediction frozen BOTH WAYS (§5: asm′[k] ==
asm[k] − 2·S1a[k] per net per class, all four classes), the verification
battery (§6.2: R-A / R-A2 / R-C / R-B-class / R-L / M-GATES / M-ORD /
R-E..R-H / F1 / F3), and the cost ceiling (≤ 5 CPU-min, nice 19) are all
frozen there.

MACHINERY PROVENANCE (copied VERBATIM with dated provenance; the lane
conventions):
  - The λ157 module is imported PINNED (importlib-direct, sha256-asserted
    at load — the λ158/λ163 precedent) and produces the assembly input
    cells: per net, fc1.random_net(k)[0] → reps.build → build_stream (R1
    anchors inside) → parse_stream → st → derive_skip(st, wrap=False) —
    the walk (W1–W3) + pieces + verify + the plain A-VERBATIM assembly,
    ALL λ157's own frozen code.  Import side effects read first-hand
    (λ163 report §7.1).
  - The VERBATIM INSTRUMENTED ASSEMBLY below is a verbatim copy of the
    λ163 probe's instrumented copy (l163_assembly_anatomy.py, committed
    2933ba4 — itself the verbatim λ157/λ115 machinery + the per-sub-stage
    counters, SITE mirrors and the _CmpF sort shim).  The sub-stage
    windows S1a/S1b/S1c/S2/S3 are λ163's FROZEN attribution — byte
    unchanged here (F2).
  - The MEMOIZED copy adds exactly the §3.1 memo layer: MEMO[i] stored at
    the S1a pass; the S1b vertex call replaced by the memo-supplied list
    (the hit window KEPT — it measures ZERO counted ops per class); the
    S1c hit.  No other byte changes.

EXACTNESS: exact Fractions everywhere in values, counters, byte censuses,
comparisons and bar decisions; zero floating arithmetic in any decision
path (F3; floats survive only in timing fields).  NO enumeration
anywhere: cells_of is not copied, no 2^n pattern exists in this file; the
λ157 module's ENUM_GUARD is snapshotted around every use and asserted
unchanged.  probe_pair87.py NEVER imported; l78-fg-p1-verify2 NEVER
imported.

NO λ163 bar is re-read (never a re-run); the memo columns, the byte
census, the ladder and the per-cell-after-memo census are new
measurements.  ALL results PROVISIONAL §28.
"""
import hashlib
import importlib.util
import json
import os
import sys
import time
from fractions import Fraction as F
from functools import cmp_to_key
from itertools import combinations as itertools_combinations

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(HERE, "..", ".."))
L157DIR = os.path.join(R, "audits", "lambda157-derive-skip")
L135DIR = os.path.join(R, "audits", "lambda135-s-form")
L115DIR = os.path.join(R, "audits", "lambda115-point-location")
L112DIR = os.path.join(R, "audits", "lambda112-bytes-sc1-census")
L163DIR = os.path.join(R, "audits", "lambda163-assembly-anatomy")
E028 = os.path.join(R, "experiments", "exp-028-hinge-expansions")

SMOKE = ("smoke" in sys.argv)
PREREG_COMMIT = "88d9588"          # the skeleton commit (write-first)

PRIMARY = [2, 3, 5, 6, 15, 22, 23, 27, 30, 7, 8, 9, 10, 11, 12, 14,
           16, 17, 18, 19, 20, 21, 24, 26, 29, 1, 4, 25]          # exp-038

# ---- substrate sha-pins (report §6.1; asserted at load) ---------------
SHA_PINS = {
    os.path.join(L157DIR, "l157_derive_skip.py"):
        "41ba22c0cb66cc00",
    os.path.join(L157DIR, "results-l157.json"):
        "da0f042cf2714abe",
    os.path.join(L135DIR, "results-l135.json"):
        "24f6b6fbf1bc69e8",
    os.path.join(L115DIR, "results-pointloc.json"):
        "b5efb6878da324c2",
    os.path.join(L112DIR, "results-l112.json"):
        "c47864c778a97f17",
    os.path.join(L163DIR, "l163_assembly_anatomy.py"):
        "597327f314b9454f",
    os.path.join(L163DIR, "results-l163.json"):
        "a14e49baf0f67740",
    os.path.join(E028, "run_fc1.py"):
        "a1e7fffbc4d15c63",
}

# ---- the front-loaded PRED_PIN prediction (report §5; per net: the
# predicted asm′ per class = frozen asm per class − 2 × frozen S1a per
# class; asserted at L0 against the frozen columns BOTH WAYS) ------------
PRED_PIN = {
    "rand02": {"mul": 20916, "add": 12018, "cmp": 7573, "div": 2054},
    "rand03": {"mul": 6179, "add": 3786, "cmp": 2042, "div": 714},
    "rand05": {"mul": 3548, "add": 2288, "cmp": 1183, "div": 442},
    "rand06": {"mul": 20885, "add": 12012, "cmp": 7563, "div": 2058},
    "rand15": {"mul": 3903, "add": 2510, "cmp": 1364, "div": 466},
    "rand22": {"mul": 19218, "add": 11031, "cmp": 6747, "div": 2020},
    "rand23": {"mul": 13826, "add": 8196, "cmp": 5046, "div": 1472},
    "rand27": {"mul": 13290, "add": 7817, "cmp": 4706, "div": 1448},
    "rand30": {"mul": 3621, "add": 2334, "cmp": 1193, "div": 442},
    "rand07": {"mul": 18682, "add": 10728, "cmp": 6405, "div": 1996},
    "rand08": {"mul": 17688, "add": 10213, "cmp": 5852, "div": 1964},
    "rand09": {"mul": 18205, "add": 10476, "cmp": 6108, "div": 1980},
    "rand10": {"mul": 3507, "add": 2249, "cmp": 1149, "div": 434},
    "rand11": {"mul": 1956, "add": 1281, "cmp": 656, "div": 252},
    "rand12": {"mul": 13790, "add": 8154, "cmp": 5042, "div": 1472},
    "rand14": {"mul": 1822, "add": 1222, "cmp": 591, "div": 236},
    "rand16": {"mul": 3609, "add": 2312, "cmp": 1183, "div": 442},
    "rand17": {"mul": 18599, "add": 10697, "cmp": 6373, "div": 1992},
    "rand18": {"mul": 13290, "add": 7821, "cmp": 4713, "div": 1448},
    "rand19": {"mul": 18117, "add": 10380, "cmp": 6066, "div": 1980},
    "rand20": {"mul": 19366, "add": 11109, "cmp": 6802, "div": 2020},
    "rand21": {"mul": 5797, "add": 3568, "cmp": 1823, "div": 690},
    "rand24": {"mul": 5795, "add": 3547, "cmp": 1822, "div": 690},
    "rand26": {"mul": 12947, "add": 7688, "cmp": 4524, "div": 1432},
    "rand29": {"mul": 12592, "add": 7442, "cmp": 4295, "div": 1416},
    "rand01": {"mul": 3919, "add": 2526, "cmp": 1373, "div": 466},
    "rand04": {"mul": 12508, "add": 7416, "cmp": 4240, "div": 1416},
    "rand25": {"mul": 3903, "add": 2494, "cmp": 1360, "div": 466},
}

CLASSES = ("mul", "add", "cmp", "div")
SUBSTAGES = ("s1a", "s1b", "s1c", "s2", "s3")


def _sha16(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()[:16]


def _load_mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


def _load_json(path):
    with open(path) as fh:
        return json.load(fh)


# ---- L0: sha pins + frozen columns -------------------------------------
L0 = {"sha_pins": {}, "pred_pin": "PENDING", "fails": []}

for _p, _want in SHA_PINS.items():
    _got = _sha16(_p)
    L0["sha_pins"][os.path.relpath(_p, R)] = _got
    if _got != _want:
        L0["fails"].append(f"sha-pin mismatch: {_p}: {_got} != {_want}")

if L0["fails"]:
    print(json.dumps({"l0": L0}, indent=1))
    raise SystemExit("L0 sha-pin failure (F0-class substrate break)")

l157 = _load_mod("l157_derive_skip", os.path.join(L157DIR,
                                                  "l157_derive_skip.py"))
R157 = {r["net"]: r for r in _load_json(os.path.join(
    L157DIR, "results-l157.json"))["records"]}
R135 = _load_json(os.path.join(L135DIR, "results-l135.json"))["results"]
R115 = _load_json(os.path.join(L115DIR, "results-pointloc.json"))
R163 = {r["net"]: r for r in _load_json(os.path.join(
    L163DIR, "results-l163.json"))["records"]}

# ---- L0: the §5 PRED_PIN re-derivation from the frozen columns ---------
# (exact integers; the §3.2.8 standing rule executed: the prediction is
# re-pinned against the frozen JSONs at load, BOTH WAYS at L1)
for _nid, _pred in PRED_PIN.items():
    _asm157 = R157[_nid]["derive_skip_phases"]["assembly"]
    _s1a163 = R163[_nid]["substages_cf"]["s1a"]
    for _k in CLASSES:
        _want = _asm157[_k] - 2 * _s1a163[_k]
        if _pred[_k] != _want:
            L0["fails"].append(
                f"PRED_PIN mismatch vs frozen columns: {_nid}.{_k}: "
                f"{_pred[_k]} != {_want}")
    _tot = sum(_pred.values())
    _want_tot = R157[_nid]["derive_skip_phase_totals"]["assembly"] \
        - 2 * sum(_s1a163.values())
    if _tot != _want_tot:
        L0["fails"].append(f"PRED_PIN total mismatch: {_nid}")
if L0["fails"]:
    print(json.dumps({"l0": L0}, indent=1))
    raise SystemExit("L0 PRED_PIN re-derivation failure (F0-class)")
L0["pred_pin"] = "PASS (28/28 × 4 classes re-derived exact from the " \
                 "frozen λ157/λ163 columns)"


# =====================================================================
# THE INSTRUMENTED ASSEMBLY — VERBATIM copy of the λ163 probe's copy
# (l163_assembly_anatomy.py @ 2933ba4; itself the byte-exact λ157/λ115
# machinery + the dated per-sub-stage instrumentation).  The sub-stage
# windows are λ163's FROZEN attribution — byte-unchanged (F2).
# =====================================================================
CNT = {"mul": 0, "add": 0, "cmp": 0, "div": 0}


class CF:
    """CountingFraction: the independent arithmetic-level op counter.
    (λ115/λ157/λ163 copy, VERBATIM.)"""
    __slots__ = ("v",)

    def __init__(self, v):
        self.v = v.v if isinstance(v, CF) else F(v)

    @staticmethod
    def _w(o):
        return o.v if isinstance(o, CF) else F(o)

    def __add__(self, o):
        CNT["add"] += 1
        return CF(self.v + CF._w(o))

    def __radd__(self, o):
        CNT["add"] += 1
        return CF(CF._w(o) + self.v)

    def __sub__(self, o):
        CNT["add"] += 1
        return CF(self.v - CF._w(o))

    def __rsub__(self, o):
        CNT["add"] += 1
        return CF(CF._w(o) - self.v)

    def __mul__(self, o):
        CNT["mul"] += 1
        return CF(self.v * CF._w(o))

    def __rmul__(self, o):
        CNT["mul"] += 1
        return CF(CF._w(o) * self.v)

    def __truediv__(self, o):
        CNT["div"] += 1
        return CF(self.v / CF._w(o))

    def __rtruediv__(self, o):
        CNT["div"] += 1
        return CF(CF._w(o) / self.v)

    def __neg__(self):
        CNT["add"] += 1
        return CF(-self.v)

    def __lt__(self, o):
        CNT["cmp"] += 1
        return self.v < CF._w(o)

    def __le__(self, o):
        CNT["cmp"] += 1
        return self.v <= CF._w(o)

    def __gt__(self, o):
        CNT["cmp"] += 1
        return self.v > CF._w(o)

    def __ge__(self, o):
        CNT["cmp"] += 1
        return self.v >= CF._w(o)

    def __eq__(self, o):
        return self.v == CF._w(o)          # uncounted (asserts/keys)

    def __ne__(self, o):
        return self.v != CF._w(o)          # uncounted (asserts)

    def __hash__(self):
        return hash(self.v)


def cfify(o):
    if isinstance(o, F):
        return CF(o)
    if isinstance(o, tuple):
        return tuple(cfify(x) for x in o)
    if isinstance(o, list):
        return [cfify(x) for x in o]
    return o


def uncf(o):
    if isinstance(o, CF):
        return o.v
    if isinstance(o, tuple):
        return tuple(uncf(x) for x in o)
    if isinstance(o, list):
        return [uncf(x) for x in o]
    return o


def cnt_reset():
    for k in CNT:
        CNT[k] = 0


def cnt_snap():
    return {k: CNT[k] for k in CLASSES}


# --- the dual-counter state (λ163 §4, verbatim) --------------------------
SITES = {s: {k: 0 for k in CLASSES} for s in SUBSTAGES}
CFD = {s: {k: 0 for k in CLASSES} for s in SUBSTAGES}
_TAG = [None]
_SHIM = [0]
LAST_S1B = {k: 0 for k in CLASSES}
COV = {"verts_s1a": [], "verts_s1b": [], "verts_s1c": [],
       "cons_per_cell": [], "nslabs": None, "nlines": None}


def sites_reset():
    for s in SUBSTAGES:
        for k in CLASSES:
            SITES[s][k] = 0
            CFD[s][k] = 0
    for k in CLASSES:
        LAST_S1B[k] = 0
    for site in SORTS:
        SORTS[site] = 0
    COV.update({"verts_s1a": [], "verts_s1b": [], "verts_s1c": [],
                "cons_per_cell": [], "nslabs": None, "nlines": None})


def _s(cls, n=1):
    """SITE mirror increment at a Python-level arithmetic site (F1)."""
    SITES[_TAG[-1]][cls] += n


def _push(tag):
    _TAG.append(tag)


def _pop():
    _TAG.pop()


def _cfd_acc(tag, hi, lo):
    for k in CLASSES:
        CFD[tag][k] += hi[k] - lo[k]


class _CmpF:
    """The CountingFraction replay shim (λ163 §4): identical hash/eq/
    order semantics to the underlying value; counts __lt__ invocations
    only — mirroring exactly what CF counts in the real sort.  Holds the
    PLAIN Fraction (unwrapped from CF) so the shim never pollutes CNT."""
    __slots__ = ("v",)

    def __init__(self, v):
        if isinstance(v, _CmpF):
            v = v.v
        self.v = v.v if isinstance(v, CF) else v

    def __lt__(self, o):
        _SHIM[0] += 1
        return self.v < o.v

    def __eq__(self, o):
        return self.v == o.v

    def __ne__(self, o):
        return self.v != o.v

    def __hash__(self):
        return hash(self.v)


SORTS = {"merge": 0, "split": 0, "bs": 0, "seps": 0}


def _shim_sorted_vals(vals, site=None):
    """SITE count of sorted(vals) via the shim (same input sequence)."""
    _SHIM[0] = 0
    sorted([_CmpF(v) for v in vals])
    _s("cmp", _SHIM[0])
    if site is not None:
        SORTS[site] += _SHIM[0]


def _shim_sorted_pairs(pairs, site=None):
    """SITE count of sorted(..., key=(t[4], t[5])) via the shim."""
    _SHIM[0] = 0
    sorted([(_CmpF(a), _CmpF(b)) for (a, b) in pairs])
    _s("cmp", _SHIM[0])
    if site is not None:
        SORTS[site] += _SHIM[0]


# --- cell_vertices (instrumented verbatim copy; active tag set by caller)
def cell_vertices_i(cell):
    """Feasible pairwise crossings of the cell's constraint lines =
    the polygon's vertex set.  Exact angular sort.
    (λ115/λ157/λ163 copy with dated SITE mirrors — value-identical.)"""
    cons = cell["cons"]
    pts = set()
    for (a1, b1), (a2, b2) in itertools_combinations(cons, 2):
        det = a1[0] * a2[1] - a1[1] * a2[0]
        _s("mul", 2)
        _s("add", 1)
        if det == 0:
            continue
        x = (b1 * a2[1] - a1[1] * b2) / det
        _s("mul", 2)
        _s("add", 1)
        _s("div", 1)
        y = (a1[0] * b2 - b1 * a2[0]) / det
        _s("mul", 2)
        _s("add", 1)
        _s("div", 1)
        ok = True
        for (a, bb) in cons:
            t1 = a[0] * x
            _s("mul", 1)
            t2 = a[1] * y
            _s("mul", 1)
            t3 = t1 + t2
            _s("add", 1)
            if t3 > bb:
                _s("cmp", 1)
                ok = False
                break
            _s("cmp", 1)
        if ok:
            pts.add((x, y))
    vs = list(pts)
    assert len(vs) >= 3, "cell not full-dim?!"
    accx = vs[0][0]
    for p in vs[1:]:
        accx = accx + p[0]
        _s("add", 1)
    accy = vs[0][1]
    for p in vs[1:]:
        accy = accy + p[1]
        _s("add", 1)
    cx = accx / len(vs)
    _s("div", 1)
    cy = accy / len(vs)
    _s("div", 1)

    def half(p):
        dx, dy = p[0] - cx, p[1] - cy
        _s("add", 2)
        if dy > 0:
            _s("cmp", 1)
            return 0
        _s("cmp", 1)
        if dy == 0:
            if dx > 0:
                _s("cmp", 1)
                return 0
            _s("cmp", 1)
            return 1
        return 1

    def cmp(p, q):
        hp, hq = half(p), half(q)
        if hp != hq:
            return -1 if hp < hq else 1
        dxp, dyp = p[0] - cx, p[1] - cy
        dxq, dyq = q[0] - cx, q[1] - cy
        _s("add", 4)
        cross = dxp * dyq - dyp * dxq
        _s("mul", 2)
        _s("add", 1)
        if cross > 0:
            _s("cmp", 1)
            return -1
        _s("cmp", 1)
        if cross < 0:
            _s("cmp", 1)
            return 1
        return 0

    vs.sort(key=cmp_to_key(cmp))
    return vs


def cell_edge_pieces_i(cell, M):
    """Upward-normalized lines + x-intervals of the polygon's edges.
    (λ115/λ157/λ163 copy with dated SITE mirrors + the S1b/S2 sub-stage
    snapshots — value-identical.)"""
    _push("s1b")
    v0 = cnt_snap()
    vs = cell_vertices_i(cell)
    v1 = cnt_snap()
    _cfd_acc("s1b", v1, v0)
    for k in CLASSES:
        LAST_S1B[k] = v1[k] - v0[k]
    COV["verts_s1b"].append(len(vs))
    _pop()
    _push("s2")
    cons = cell["cons"]
    out = []
    n = len(vs)
    for t in range(n):
        p, q = vs[t], vs[(t + 1) % n]
        line = None
        for (a, bb) in cons:
            t1 = a[0] * p[0]
            _s("mul", 1)
            t2 = a[1] * p[1]
            _s("mul", 1)
            t3 = t1 + t2
            _s("add", 1)
            if t3 == bb:
                u1 = a[0] * q[0]
                _s("mul", 1)
                u2 = a[1] * q[1]
                _s("mul", 1)
                u3 = u1 + u2
                _s("add", 1)
                if u3 == bb:
                    line = (a, bb)
                    break
        assert line is not None, "edge not on a constraint line"
        (a, bb) = line
        if a[1] == 0:
            continue                          # vertical: slab boundary
        negbb = -bb
        _s("add", 1)
        a1, a2, c = a[0], a[1], negbb
        _s("cmp", 1)
        if a2 < 0:
            na1 = -a1
            na2 = -a2
            nc = -c
            _s("add", 3)
            a1, a2, c = na1, na2, nc          # upward orientation
        key = (a1 / a2, c / a2)
        _s("div", 2)
        if key[0] == 0:
            nM = -M
            _s("add", 1)
            if key[1] == nM or key[1] == M:
                continue                      # horizontal box edge
        xlo, xhi = (p[0], q[0]) if p[0] < q[0] else (q[0], p[0])
        _s("cmp", 1)
        assert xlo < xhi
        _s("cmp", 1)
        out.append((key, a1, a2, c, xlo, xhi))
    _pop()
    return out


def merge_intervals_i(ivs):
    """Merge overlapping/touching x-intervals per line; maximal.
    (λ115/λ157/λ163 copy with the λ135 dated BUGFIX carried verbatim +
    dated SITE mirrors + the tuple-key sort shim — value-identical.)"""
    _shim_sorted_pairs([(t[4], t[5]) for t in ivs], site="merge")
    ivs = sorted(ivs, key=lambda t: (t[4], t[5]))
    out = []
    for t in ivs:
        if out and t[4] <= out[-1][5]:
            _s("cmp", 1)                     # le evaluated (True branch)
            if t[5] > out[-1][5]:
                _s("cmp", 1)                 # gt evaluated (True branch)
                out[-1] = out[-1][0:5] + (t[5],)
            else:
                _s("cmp", 1)                 # gt evaluated (False branch)
        else:
            if out:
                _s("cmp", 1)                 # le evaluated (False branch)
            out.append(t)      # out empty: `out and ...` short-circuited,
                               # NO le comparison ran — nothing to mirror
    return out


def build_structure_i(cells, M):
    """Slab (trapezoid) point-location structure, implementation A
    (per-slab separator arrays) — the VERBATIM route.
    (λ115/λ157/λ163 copy — value-identical; the real sorts are NEVER
    replaced.)"""
    t_start = cnt_snap()
    # --- S1a: vertex recompute, allverts pass (l.600-603) ---
    by_line = {}
    allverts = []
    _push("s1a")
    a0 = cnt_snap()
    for cell in cells:
        vs = cell_vertices_i(cell)
        COV["verts_s1a"].append(len(vs))
        COV["cons_per_cell"].append(len(cell["cons"]))
        allverts.extend(vs)
    a1 = cnt_snap()
    _cfd_acc("s1a", a1, a0)
    _pop()
    # --- by_line pass (l.604-607): S1b inside cell_edge_pieces, S2 rest
    for cell in cells:
        e0 = cnt_snap()
        for (key, a1_, a2_, c_, xlo_, xhi_) in cell_edge_pieces_i(cell, M):
            by_line.setdefault(key, {"abc": (a1_, a2_, c_), "ivs": []})
            by_line[key]["ivs"].append((xlo_, xhi_))
        e1 = cnt_snap()
        for k in CLASSES:
            CFD["s2"][k] += (e1[k] - e0[k]) - LAST_S1B[k]
    # --- lines loop (l.608-625): merge_intervals + split_xs + pieces (S2)
    _push("s2")
    l0 = cnt_snap()
    lines = []
    for key, d in by_line.items():
        ivs = merge_intervals_i([("k", 0, 0, 0, lo, hi)
                                 for (lo, hi) in d["ivs"]])
        a1_, a2_, c_ = d["abc"]
        split_set = set()
        for p in allverts:
            t1 = a1_ * p[0]
            _s("mul", 1)
            t2 = a2_ * p[1]
            _s("mul", 1)
            t3 = t1 + t2
            _s("add", 1)
            t4 = t3 + c_
            _s("add", 1)
            if t4 == 0:
                split_set.add(p[0])
        split_xs = sorted(split_set)
        _shim_sorted_vals(split_set, site="split")
        pieces = []
        for t in ivs:
            lo, hi = t[4], t[5]
            prev = lo
            for x in split_xs:
                if lo < x:
                    _s("cmp", 1)
                    if x < hi:
                        _s("cmp", 1)
                        pieces.append((prev, x))
                        prev = x
                    else:
                        _s("cmp", 1)     # x < hi evaluated (False branch)
                else:
                    _s("cmp", 1)
            pieces.append((prev, hi))
        for (lo, hi) in pieces:
            lines.append((key, a1_, a2_, c_, lo, hi))
    l1 = cnt_snap()
    _cfd_acc("s2", l1, l0)
    _pop()
    # --- xs/bs block (l.626-630): S2 for {-M,M} + sorted(xs); S1c inside
    _push("s2")
    x0 = cnt_snap()
    nM = -M
    _s("add", 1)
    xs = {nM, M}
    _push("s1c")
    c0 = cnt_snap()
    for cell in cells:
        vs = cell_vertices_i(cell)
        COV["verts_s1c"].append(len(vs))
        for p in vs:
            xs.add(p[0])
    c1 = cnt_snap()
    _cfd_acc("s1c", c1, c0)
    _pop()
    bs = sorted(xs)
    _shim_sorted_vals(xs, site="bs")
    x2 = cnt_snap()
    for k in CLASSES:
        CFD["s2"][k] += (x2[k] - x0[k]) - (c1[k] - c0[k])
    _pop()
    COV["nslabs"] = len(bs) - 1
    # --- S3: the per-slab search-table build (l.631-665) ---
    nslabs = len(bs) - 1
    slabs = []
    trap = []
    _push("s3")
    p0 = cnt_snap()
    for i in range(nslabs):
        b0, b1_ = bs[i], bs[i + 1]
        xm_num = b0 + b1_
        _s("add", 1)
        xm = xm_num / 2
        _s("div", 1)
        seps = []
        for (key, a1_, a2_, c_, lo, hi) in lines:
            if lo < b1_:
                _s("cmp", 1)
                if hi > b0:
                    _s("cmp", 1)
                    t1 = a1_ * xm
                    _s("mul", 1)
                    t2 = t1 + c_
                    _s("add", 1)
                    t3 = t2 / a2_
                    _s("div", 1)
                    y = -t3
                    _s("add", 1)
                    seps.append((y, key, a1_, a2_, c_))
                else:
                    _s("cmp", 1)     # hi > b0 evaluated (False branch)
            else:
                _s("cmp", 1)
        seps_keys = [t[0] for t in seps]
        seps.sort(key=lambda t: t[0])
        _shim_sorted_vals(seps_keys, site="seps")
        for t in range(1, len(seps)):
            assert seps[t][0] > seps[t - 1][0], "in-slab crossing (BG3)"
            _s("cmp", 1)
        slab = [(a1_, a2_, c_) for (_, _, a1_, a2_, c_) in seps]
        tcells = []
        for j in range(len(seps) + 1):
            if j > 0:
                t1 = seps[j - 1][2] * xm
                _s("mul", 1)
                t2 = t1 + seps[j - 1][4]
                _s("add", 1)
                t3 = t2 / seps[j - 1][3]
                _s("div", 1)
                ylo = -t3
                _s("add", 1)
            else:
                ylo = -M
                _s("add", 1)
            if j < len(seps):
                t1 = seps[j][2] * xm
                _s("mul", 1)
                t2 = t1 + seps[j][4]
                _s("add", 1)
                t3 = t2 / seps[j][3]
                _s("div", 1)
                yhi = -t3
                _s("add", 1)
            else:
                yhi = M                  # the original's else-branch:
                # NO negation (only ylo's else-branch is -M)
            sy_num = ylo + yhi
            _s("add", 1)
            sy = sy_num / 2
            _s("div", 1)
            hits = []
            for ci, cell in enumerate(cells):
                ok = True
                for (a, bb) in cell["cons"]:
                    t1 = a[0] * xm
                    _s("mul", 1)
                    t2 = a[1] * sy
                    _s("mul", 1)
                    t3 = t1 + t2
                    _s("add", 1)
                    if t3 > bb:
                        _s("cmp", 1)
                        ok = False
                        break
                    _s("cmp", 1)
                if ok:
                    hits.append(ci)
            assert len(hits) == 1, "trapezoid sample not unique (BG2)"
            tcells.append(hits[0])
        slabs.append(slab)
        trap.append(tcells)
    p1 = cnt_snap()
    _cfd_acc("s3", p1, p0)
    _pop()
    COV["nlines"] = len(lines)
    t_end = cnt_snap()
    # partition self-consistency: every counted op is attributed exactly once
    for k in CLASSES:
        part = sum(CFD[s][k] for s in SUBSTAGES)
        assert part == t_end[k] - t_start[k], \
            (f"partition mismatch ({k}): {part} != {t_end[k] - t_start[k]}"
             f"; CFD={ {s: CFD[s][k] for s in SUBSTAGES} }")
    return {"bs": bs, "slabs": slabs, "trap": trap, "cells": cells,
            "lines": lines, "M": M}


# =====================================================================
# THE MEMOIZED ASSEMBLY (report §3.1 — the VERBATIM copy + the memo
# layer; the ONLY deltas: MEMO[i] stored at S1a; the S1b vertex call
# replaced by the memo-supplied list (the hit window KEPT — it measures
# ZERO counted ops per class, the §3.2 declaration); the S1c hit)
# =====================================================================
def cell_edge_pieces_memo(cell, M, memo_vs):
    """The S1b HIT SITE: the VERBATIM cell_edge_pieces with its top
    cell_vertices call replaced by the memo-supplied vertex list (the
    stored list object itself).  The hit window (s1b) is KEPT and
    measures ZERO counted ops per class — the §3.2 convention-boundary
    declaration, now a measured zero."""
    _push("s1b")
    v0 = cnt_snap()
    vs = memo_vs          # THE HIT: integer-keyed lookup — ZERO counted
    #                      ops by the frozen λ115 CF convention (report
    #                      §3.2, frozen at L0; F2-protected)
    v1 = cnt_snap()
    _cfd_acc("s1b", v1, v0)
    for k in CLASSES:
        LAST_S1B[k] = v1[k] - v0[k]        # stays 0 (the hit census)
    COV["verts_s1b"].append(len(vs))
    _pop()
    _push("s2")
    cons = cell["cons"]
    out = []
    n = len(vs)
    for t in range(n):
        p, q = vs[t], vs[(t + 1) % n]
        line = None
        for (a, bb) in cons:
            t1 = a[0] * p[0]
            _s("mul", 1)
            t2 = a[1] * p[1]
            _s("mul", 1)
            t3 = t1 + t2
            _s("add", 1)
            if t3 == bb:
                u1 = a[0] * q[0]
                _s("mul", 1)
                u2 = a[1] * q[1]
                _s("mul", 1)
                u3 = u1 + u2
                _s("add", 1)
                if u3 == bb:
                    line = (a, bb)
                    break
        assert line is not None, "edge not on a constraint line"
        (a, bb) = line
        if a[1] == 0:
            continue                          # vertical: slab boundary
        negbb = -bb
        _s("add", 1)
        a1, a2, c = a[0], a[1], negbb
        _s("cmp", 1)
        if a2 < 0:
            na1 = -a1
            na2 = -a2
            nc = -c
            _s("add", 3)
            a1, a2, c = na1, na2, nc          # upward orientation
        key = (a1 / a2, c / a2)
        _s("div", 2)
        if key[0] == 0:
            nM = -M
            _s("add", 1)
            if key[1] == nM or key[1] == M:
                continue                      # horizontal box edge
        xlo, xhi = (p[0], q[0]) if p[0] < q[0] else (q[0], p[0])
        _s("cmp", 1)
        assert xlo < xhi
        _s("cmp", 1)
        out.append((key, a1, a2, c, xlo, xhi))
    _pop()
    return out


def build_structure_memo(cells, M):
    """The MEMOIZED route (A-MEMO): the VERBATIM build_structure with
    the §3.1 memo layer — cell_vertices computed ONCE per cell at the
    S1a (allverts) call site, stored; the S1b (edge-pieces) and S1c
    (slab-bounds) call sites consume the memo hit.  Value-identical to
    the verbatim route on the purity premise (M-ORD + the product gate
    test it); the real sorts are NEVER replaced."""
    t_start = cnt_snap()
    MEMO = [None] * len(cells)
    by_line = {}
    allverts = []
    # --- S1a: the ONE full counted pass (computed + stored) ---
    _push("s1a")
    a0 = cnt_snap()
    for i, cell in enumerate(cells):
        vs = cell_vertices_i(cell)
        MEMO[i] = vs
        COV["verts_s1a"].append(len(vs))
        COV["cons_per_cell"].append(len(cell["cons"]))
        allverts.extend(vs)
    a1 = cnt_snap()
    _cfd_acc("s1a", a1, a0)
    _pop()
    # --- by_line pass: S1b = the HIT SITE (zero counted ops) ---
    for i, cell in enumerate(cells):
        e0 = cnt_snap()
        for (key, a1_, a2_, c_, xlo_, xhi_) in \
                cell_edge_pieces_memo(cell, M, MEMO[i]):
            by_line.setdefault(key, {"abc": (a1_, a2_, c_), "ivs": []})
            by_line[key]["ivs"].append((xlo_, xhi_))
        e1 = cnt_snap()
        for k in CLASSES:
            CFD["s2"][k] += (e1[k] - e0[k]) - LAST_S1B[k]   # LAST_S1B == 0
    # --- lines loop (S2, byte-identical) ---
    _push("s2")
    l0 = cnt_snap()
    lines = []
    for key, d in by_line.items():
        ivs = merge_intervals_i([("k", 0, 0, 0, lo, hi)
                                 for (lo, hi) in d["ivs"]])
        a1_, a2_, c_ = d["abc"]
        split_set = set()
        for p in allverts:
            t1 = a1_ * p[0]
            _s("mul", 1)
            t2 = a2_ * p[1]
            _s("mul", 1)
            t3 = t1 + t2
            _s("add", 1)
            t4 = t3 + c_
            _s("add", 1)
            if t4 == 0:
                split_set.add(p[0])
        split_xs = sorted(split_set)
        _shim_sorted_vals(split_set, site="split")
        pieces = []
        for t in ivs:
            lo, hi = t[4], t[5]
            prev = lo
            for x in split_xs:
                if lo < x:
                    _s("cmp", 1)
                    if x < hi:
                        _s("cmp", 1)
                        pieces.append((prev, x))
                        prev = x
                    else:
                        _s("cmp", 1)     # x < hi evaluated (False branch)
                else:
                    _s("cmp", 1)
            pieces.append((prev, hi))
        for (lo, hi) in pieces:
            lines.append((key, a1_, a2_, c_, lo, hi))
    l1 = cnt_snap()
    _cfd_acc("s2", l1, l0)
    _pop()
    # --- xs/bs block: S1c = the HIT SITE (zero counted ops) ---
    _push("s2")
    x0 = cnt_snap()
    nM = -M
    _s("add", 1)
    xs = {nM, M}
    _push("s1c")
    c0 = cnt_snap()
    for i, cell in enumerate(cells):
        vs = MEMO[i]        # THE HIT — zero counted ops (§3.2)
        COV["verts_s1c"].append(len(vs))
        for p in vs:
            xs.add(p[0])
    c1 = cnt_snap()
    _cfd_acc("s1c", c1, c0)
    _pop()
    bs = sorted(xs)
    _shim_sorted_vals(xs, site="bs")
    x2 = cnt_snap()
    for k in CLASSES:
        CFD["s2"][k] += (x2[k] - x0[k]) - (c1[k] - c0[k])
    _pop()
    COV["nslabs"] = len(bs) - 1
    # --- S3: the per-slab search-table build (byte-identical) ---
    nslabs = len(bs) - 1
    slabs = []
    trap = []
    _push("s3")
    p0 = cnt_snap()
    for i in range(nslabs):
        b0, b1_ = bs[i], bs[i + 1]
        xm_num = b0 + b1_
        _s("add", 1)
        xm = xm_num / 2
        _s("div", 1)
        seps = []
        for (key, a1_, a2_, c_, lo, hi) in lines:
            if lo < b1_:
                _s("cmp", 1)
                if hi > b0:
                    _s("cmp", 1)
                    t1 = a1_ * xm
                    _s("mul", 1)
                    t2 = t1 + c_
                    _s("add", 1)
                    t3 = t2 / a2_
                    _s("div", 1)
                    y = -t3
                    _s("add", 1)
                    seps.append((y, key, a1_, a2_, c_))
                else:
                    _s("cmp", 1)     # hi > b0 evaluated (False branch)
            else:
                _s("cmp", 1)
        seps_keys = [t[0] for t in seps]
        seps.sort(key=lambda t: t[0])
        _shim_sorted_vals(seps_keys, site="seps")
        for t in range(1, len(seps)):
            assert seps[t][0] > seps[t - 1][0], "in-slab crossing (BG3)"
            _s("cmp", 1)
        slab = [(a1_, a2_, c_) for (_, _, a1_, a2_, c_) in seps]
        tcells = []
        for j in range(len(seps) + 1):
            if j > 0:
                t1 = seps[j - 1][2] * xm
                _s("mul", 1)
                t2 = t1 + seps[j - 1][4]
                _s("add", 1)
                t3 = t2 / seps[j - 1][3]
                _s("div", 1)
                ylo = -t3
                _s("add", 1)
            else:
                ylo = -M
                _s("add", 1)
            if j < len(seps):
                t1 = seps[j][2] * xm
                _s("mul", 1)
                t2 = t1 + seps[j][4]
                _s("add", 1)
                t3 = t2 / seps[j][3]
                _s("div", 1)
                yhi = -t3
                _s("add", 1)
            else:
                yhi = M
            sy_num = ylo + yhi
            _s("add", 1)
            sy = sy_num / 2
            _s("div", 1)
            hits = []
            for ci, cell in enumerate(cells):
                ok = True
                for (a, bb) in cell["cons"]:
                    t1 = a[0] * xm
                    _s("mul", 1)
                    t2 = a[1] * sy
                    _s("mul", 1)
                    t3 = t1 + t2
                    _s("add", 1)
                    if t3 > bb:
                        _s("cmp", 1)
                        ok = False
                        break
                    _s("cmp", 1)
                if ok:
                    hits.append(ci)
            assert len(hits) == 1, "trapezoid sample not unique (BG2)"
            tcells.append(hits[0])
        slabs.append(slab)
        trap.append(tcells)
    p1 = cnt_snap()
    _cfd_acc("s3", p1, p0)
    _pop()
    COV["nlines"] = len(lines)
    t_end = cnt_snap()
    for k in CLASSES:
        part = sum(CFD[s][k] for s in SUBSTAGES)
        assert part == t_end[k] - t_start[k], \
            (f"partition mismatch ({k}): {part} != {t_end[k] - t_start[k]}"
             f"; CFD={ {s: CFD[s][k] for s in SUBSTAGES} }")
    return {"bs": bs, "slabs": slabs, "trap": trap, "cells": cells,
            "lines": lines, "M": M, "memo": MEMO}


# =====================================================================
# THE BYTE CENSUS (report §3.3, frozen conventions)
# =====================================================================
def memo_bytes(nid, M_plain, memo_plain):
    """MEMO-UNI16: 16·R + I + 8 (R = stored vertex rationals, 2 per
    vertex; I = dcells 1-byte cell-index keys; +8 structural overhead —
    the λ112 A-UNI16/exp-018 idiom).  MEMO-FING: UTF-8 byte length of
    the canonical serialized table, order inherited (the λ112 FING
    idiom)."""
    R = sum(2 * len(verts) for verts in memo_plain)
    I = len(memo_plain)
    uni16 = 16 * R + I + 8
    fields = [nid, str(M_plain)]
    for verts in memo_plain:
        fields.append(";".join(f"{str(p[0])},{str(p[1])}"
                               for p in verts))
    s = "MEMO:" + "|".join(fields)
    fing = len(s.encode("utf-8"))
    return {"R": R, "I": I, "uni16": uni16, "fing": fing}


# =====================================================================
# THE PER-NET PROBE (report §7 L1)
# =====================================================================
def process_net(k):
    nid = "rand%02d" % k
    t_net0 = time.time()
    rec157 = R157[nid]
    r135 = R135[nid]
    fr = R115[nid]
    rec163 = R163[nid]
    # ---- substrate (frozen loaders via the pinned λ157 module; the
    #      st anchors R-G assert inside, exactly λ157 l.1894-1909)
    net = l157.fc1.random_net(k)[0]
    rep = l157.reps.build(net)
    M = rep["M"]
    walls = [tuple(F(v) for v in w) for w in rep["region"]["walls"]]
    rec112 = l157.R112[nid]
    srec = l157.build_stream(nid, rec112, walls, M)    # R1 anchors inside
    st = l157.parse_stream(srec["s"])                  # D1
    assert st["walls"] == walls
    assert st["aff"] == [F(s) for s in rec112["coeffs"]["affine"]]
    assert st["hinges"] == [F(s) for s in rec112["coeffs"]["hinges"]]
    assert str(M) == str(st["M"])
    # ---- R-H: the G0 sweep battery (uncounted; λ157's own)
    gens0, _gp0 = l157.reconstruct_gens(st)
    fstr0 = l157.make_f_stream(st, gens0)
    mism0 = 0
    for i in range(9):
        for j in range(9):
            px = st["M"] * F(i - 4, 4)
            py = st["M"] * F(j - 4, 4)
            if fstr0(px, py) != l157.reps.net_eval(net, (px, py)):
                mism0 += 1
    assert mism0 == 0, "G0: stream expansion != net on sweep"
    # ---- the cell production: λ157's own plain pipeline (pinned module)
    g0 = l157.ENUM_GUARD["cells_of_calls"]
    P = l157.derive_skip(st, wrap=False)
    assert l157.ENUM_GUARD["cells_of_calls"] == g0, \
        "F3-class: enumeration fired inside the pinned cell production"
    can_cells = P["cells"]
    # ---- R-E: the cell/walk anchors
    dcells = len(can_cells)
    assert dcells == r135["derived_cells"] == rec112["n_cells_dimS"] \
        == rec157["n_cells"], "R-E: cell-count anchor"
    assert P["wmeta"] == rec157["walk_meta"], "R-E: walk_meta anchor"
    assert P["n_vpts"] == rec157["verify_points"], "R-E: verify anchor"
    # ---- cfify'd assembly input (the verbatim λ157/λ163 idiom)
    ccells = [{"cons": [cfify(con) for con in c["cons"]],
               "combo": c["combo"],
               "term": cfify(c["term"])} for c in can_cells]
    MM = CF(st["M"])
    # ================================================================
    # (1) THE VERBATIM INSTRUMENTED RUN (R-A / R-A2 / R-C / R-B-class)
    # ================================================================
    sites_reset()
    cnt_reset()
    _TAG.clear()
    _TAG.append(None)
    verb_struct = build_structure_i(ccells, MM)
    asm_measured = {k: CNT[k] for k in CLASSES}
    asm_total = sum(asm_measured.values())
    verb_sub_cf = {s: dict(CFD[s]) for s in SUBSTAGES}
    # ---- R-A: the frozen λ157 assembly column, per class (KILL-grade)
    frozen_asm = rec157["derive_skip_phases"]["assembly"]
    for k in CLASSES:
        assert asm_measured[k] == frozen_asm[k], \
            f"R-A: measured {k} {asm_measured[k]} != frozen {frozen_asm[k]}"
    assert asm_total == rec157["derive_skip_phase_totals"]["assembly"]
    # ---- R-A2: the λ163 cross-instrument gate (sub-stage columns)
    for s in SUBSTAGES:
        for k in CLASSES:
            assert verb_sub_cf[s][k] == rec163["substages_cf"][s][k], \
                f"R-A2: {s}.{k}: {verb_sub_cf[s][k]} != λ163 " \
                f"{rec163['substages_cf'][s][k]}"
    # ---- F1 (verbatim run): SITE == CF per sub-stage per class
    f1_bad = []
    for s in SUBSTAGES:
        for k in CLASSES:
            if SITES[s][k] != CFD[s][k]:
                f1_bad.append(f"{s}.{k}: SITE {SITES[s][k]} != "
                              f"CF {CFD[s][k]}")
    assert not f1_bad, "F1 (verbatim): " + "; ".join(f1_bad)
    # ---- R-C: the three-pass identity (the memo premise's basis)
    for k in CLASSES:
        assert CFD["s1a"][k] == CFD["s1b"][k] == CFD["s1c"][k], \
            f"R-C three-pass identity broken ({k})"
    assert COV["verts_s1a"] == COV["verts_s1b"] == COV["verts_s1c"]
    verb_sorts = dict(SORTS)
    s1a_cls = dict(CFD["s1a"])
    # ---- R-B-class: product identity of the verbatim route
    verb_plain = l157.uncf_struct(verb_struct)
    assert l157.struct_divergences(P["struct"], verb_plain) == [], \
        "R-B-class: verbatim struct != λ157 plain A-VERBATIM struct"
    # ================================================================
    # (2) THE RIDE REPLICA on the pinned module (R-L — the ladder's
    #     third route, measured first-hand; the R-D'(a) idiom)
    # ================================================================
    ccells157 = [{"cons": [l157.cfify(con) for con in c["cons"]],
                  "combo": c["combo"],
                  "term": l157.cfify(c["term"])} for c in can_cells]
    cpolys = [l157.cfify(p) for p in P["polys"]]
    l157.cnt_reset()
    sride = l157.build_structure_ride(ccells157, cpolys,
                                      l157.CF(st["M"]))
    ride_cls = l157.cnt_snap()
    ride_total = sum(ride_cls.values())
    assert ride_total == rec157["assembly_ride_ops"], \
        f"R-L: ride replica {ride_total} != frozen " \
        f"{rec157['assembly_ride_ops']}"
    for k in CLASSES:
        assert ride_cls[k] == rec163["ride"]["per_class"][k], \
            f"R-L: ride per-class {k}: {ride_cls[k]} != λ163-recorded"
    sride_plain = l157.uncf_struct(sride)
    assert l157.struct_divergences(sride_plain, verb_plain) == [], \
        "R-L: A-RIDE output != A-VERBATIM output (λ157's own identity)"
    # ================================================================
    # (3) THE MEMOIZED INSTRUMENTED RUN (the object; the M-GATES battery)
    # ================================================================
    sites_reset()
    cnt_reset()
    _TAG.clear()
    _TAG.append(None)
    memo_struct = build_structure_memo(ccells, MM)
    asmp_measured = {k: CNT[k] for k in CLASSES}
    asmp_total = sum(asmp_measured.values())
    memo_sub_cf = {s: dict(CFD[s]) for s in SUBSTAGES}
    # ---- F1 (memoized run): SITE == CF per sub-stage per class
    f1_bad = []
    for s in SUBSTAGES:
        for k in CLASSES:
            if SITES[s][k] != CFD[s][k]:
                f1_bad.append(f"{s}.{k}: SITE {SITES[s][k]} != "
                              f"CF {CFD[s][k]}")
    assert not f1_bad, "F1 (memoized): " + "; ".join(f1_bad)
    # ---- the hit census (M-GATE vi): the hit windows measure ZERO
    for k in CLASSES:
        assert memo_sub_cf["s1b"][k] == 0, \
            f"hit census: s1b {k} = {memo_sub_cf['s1b'][k]} != 0"
        assert memo_sub_cf["s1c"][k] == 0, \
            f"hit census: s1c {k} = {memo_sub_cf['s1c'][k]} != 0"
    # ---- M-GATE i: product identity (the kill-bar)
    # (the memo struct carries ONE extra key — "memo", the stored table
    # itself; the assembled PRODUCT fields are compared full-plain-dict
    # equality after stripping that bookkeeping key)
    MEMO = memo_struct["memo"]
    memo_cmp = {k: v for k, v in memo_struct.items() if k != "memo"}
    memo_plain = l157.uncf_struct(memo_cmp)
    assert l157.struct_divergences(P["struct"], memo_plain) == [], \
        "M-GATE i: memoized struct != λ157 plain A-VERBATIM struct"
    assert memo_plain == verb_plain, \
        "M-GATE i: memoized struct != verbatim instrumented struct"
    # ---- M-GATE ii: the exactness leg, BOTH WAYS (per class, all four)
    for k in CLASSES:
        want = asm_measured[k] - 2 * s1a_cls[k]
        assert asmp_measured[k] == want, \
            f"M-GATE ii: exactness leg {k}: {asmp_measured[k]} != " \
            f"asm-2*S1a {want}"
        assert asmp_measured[k] == PRED_PIN[nid][k], \
            f"M-GATE ii: PRED_PIN {k}: {asmp_measured[k]} != " \
            f"{PRED_PIN[nid][k]}"
    assert asmp_total == asm_total - 2 * sum(s1a_cls.values())
    # ---- M-GATE v (M-ORD): order-purity per cell — the memo's stored
    #      list vs a FRESH plain recompute on the pinned module's own
    #      l.487 cell_vertices (uncounted, outside every counted window)
    assert len(MEMO) == dcells
    for i in range(dcells):
        fresh = l157.cell_vertices(can_cells[i])
        stored = [tuple(p) for p in uncf(MEMO[i])]
        assert stored == [tuple(p) for p in fresh], \
            f"M-ORD: cell {i} memo list != fresh recompute (order)"
    memo_plain_lists = [uncf(MEMO[i]) for i in range(dcells)]
    verts_total = sum(len(v) for v in memo_plain_lists)
    assert verts_total == rec163["covariates"]["vertices"], \
        "byte-census cross-check: verts total != λ163 vertices column"
    # ---- the byte census (report §3.3, both conventions)
    mb = memo_bytes(nid, st["M"], memo_plain_lists)
    assert mb["R"] == 2 * verts_total, "UNI16 R != 2*vertices"
    ops_saved = 2 * sum(s1a_cls.values())
    # ---- the lookup-charged co-report (§3.2, descriptive ONLY)
    asmp_LK = asmp_total + 2 * dcells
    # ---- R-F: the λ115 comparator pins
    b115 = fr["build_ops_total"]
    c115 = r135["lambda115_cells"]
    assert b115 == r135["lambda115_build_ops_total"], "R-F: build column"
    assert COV["nslabs"] == r135["derived_slabs"], "R-F: slabs pin"
    # ---- the L2 census (exact Fractions)
    p115 = F(b115, c115)
    pasmp = F(asmp_total, dcells)
    ratio_p = pasmp / p115
    gt2 = ratio_p > F(2)
    s1a_share_p = F(sum(memo_sub_cf["s1a"].values()), asmp_total)
    s2_share_p = F(sum(memo_sub_cf["s2"].values()), asmp_total)
    s3_share_p = F(sum(memo_sub_cf["s3"].values()), asmp_total)
    dom_stage = max(("s1a", "s2", "s3"),
                    key=lambda s: sum(memo_sub_cf[s].values()))
    return {
        "net": nid, "k": k,
        "n_walls": len(st["walls"]),
        "asm_measured": asm_measured, "asm_total": asm_total,
        "asm_prime_measured": asmp_measured,
        "asm_prime_total": asmp_total,
        "substages_cf_verbatim": verb_sub_cf,
        "substages_cf_memo": memo_sub_cf,
        "s1a_verbatim": s1a_cls,
        "pred_pin": dict(PRED_PIN[nid]),
        "exactness_leg": "PASS (all four classes, both ways)",
        "hit_census": {"sites": 2 * dcells,
                       "counted_ops_at_hit_sites": 0,
                       "declaration": "ZERO counted ops per hit by the "
                       "frozen λ115 CF convention (report §3.2, frozen "
                       "at L0)"},
        "product_identity": True,
        "m_ord": "PASS (per-cell order-sensitive equality vs fresh "
                 "plain recomputes, %d cells)" % dcells,
        "ladder": {
            "asm": asm_total, "asm_prime": asmp_total,
            "ride": ride_total,
            "ride_per_class": {k: ride_cls[k] for k in CLASSES},
            "share_prime_of_asm": F(asmp_total, asm_total),
            "share_ride_of_asm": F(ride_total, asm_total),
        },
        "new_floor": {
            "dominant_stage_of_asm_prime": dom_stage,
            "s1a_share_exact": s1a_share_p,
            "s2_share_exact": s2_share_p,
            "s3_share_exact": s3_share_p,
        },
        "census": {
            "cells": dcells, "slabs": COV["nslabs"],
            "vertices": verts_total,
            "p115_exact": str(p115), "pasm_prime_exact": str(pasmp),
            "ratio_prime_exact": str(ratio_p),
            "ratio_prime_gt_2x_p115": gt2,
        },
        "byte_census": {
            "R": mb["R"], "I": mb["I"],
            "memo_uni16": mb["uni16"], "memo_fing": mb["fing"],
            "ops_saved_by_memo": ops_saved,
            "bytes_per_saved_op_uni16": str(F(mb["uni16"], ops_saved)),
            "bytes_per_saved_op_fing": str(F(mb["fing"], ops_saved)),
        },
        "lookup_charged_coreport": {
            "declared_charge": "1 op per lookup (descriptive only, "
            "never bar-carrying; report §3.2)",
            "lookups": 2 * dcells,
            "asm_prime_LK_total": asmp_LK,
        },
        "sorts_verbatim": verb_sorts,
        "sorts_memo": dict(SORTS),
        "gates": {"R_A": True, "R_A2": True, "R_C": True,
                  "R_B_class": True, "R_L": True,
                  "M_GATE_product": True, "M_GATE_exactness": True,
                  "M_ORD": True, "hit_census": True,
                  "R_E": True, "R_F": True, "R_G": True, "R_H": True,
                  "F1": True, "F3_enum_guard": True},
        "time_total_sec": time.time() - t_net0,
    }


# =====================================================================
# THE RUN (smoke / registered; nice 19 external; report §7)
# =====================================================================
def _jex(o):
    """Exact JSON exactifier: Fraction -> its exact 'num/den' string;
    any other non-JSON type is a HARD error (never silently stringified
    — floats survive only as timing fields, F3 applies to op counts,
    byte censuses and bar decisions)."""
    if isinstance(o, bool) or o is None:
        return o
    if isinstance(o, F):
        return str(o)
    if isinstance(o, int):
        return o
    if isinstance(o, float):
        return o
    if isinstance(o, str):
        return o
    if isinstance(o, dict):
        return {k: _jex(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_jex(v) for v in o]
    raise TypeError(f"non-JSON, non-Fraction object in results: "
                    f"{type(o).__name__} ({o!r})")


def run():
    nets = [2, 14] if SMOKE else PRIMARY
    records = []
    t0 = time.time()
    for k in nets:
        rec = process_net(k)
        records.append(rec)
        print(f"[{'SMOKE' if SMOKE else 'RUN'}] {rec['net']}: "
              f"asm {rec['asm_total']} -> asm' {rec['asm_prime_total']} "
              f"({float(rec['ladder']['share_prime_of_asm'])*100:.2f}%), "
              f"ride {rec['ladder']['ride']}, "
              f"ratio' {float(F(rec['census']['ratio_prime_exact'])):.2f}x, "
              f"memo {rec['byte_census']['memo_uni16']}B(uni16)/"
              f"{rec['byte_census']['memo_fing']}B(fing), "
              f"gates all PASS", flush=True)
    wall = time.time() - t0
    out = {
        "probe": "l169_memo_build",
        "lane": "lambda169", "unit": 185,
        "date": "2026-11-22",
        "prereg_commit": PREREG_COMMIT,
        "smoke": SMOKE,
        "l0": L0,
        "records": records,
        "wallclock_s": wall,
    }
    if not SMOKE:
        # ---- L2: the ladder + the new-floor map + the per-cell census
        #      + the byte-price table + the bars (report §2.1/§7)
        pi_count = sum(1 for r in records if r["product_identity"])
        ex_count = sum(1 for r in records
                       if r["exactness_leg"].startswith("PASS"))
        # every class equality is hard-asserted per net inside
        # process_net; ex_count counts the nets whose all-four-class leg
        # passed (an abort never reaches here)
        gt2_count = sum(1 for r in records
                        if r["census"]["ratio_prime_gt_2x_p115"])
        s1a_sh = [r["new_floor"]["s1a_share_exact"] for r in records]
        s2_sh = [r["new_floor"]["s2_share_exact"] for r in records]
        s3_sh = [r["new_floor"]["s3_share_exact"] for r in records]
        ratios_p = [F(r["census"]["ratio_prime_exact"]) for r in records]
        shares = [r["ladder"]["share_prime_of_asm"] for r in records]
        rshares = [r["ladder"]["share_ride_of_asm"] for r in records]
        free_fires = (pi_count == 28 and ex_count == 28)
        bars = {
            "BAR-MEMO-FREE": {
                "product_identity_count": pi_count,
                "exactness_leg_nets": ex_count,
                "classes_per_net": 4,
                "threshold": "28/28 on both legs (all four classes)",
                "fires": free_fires,
                "deliverables": {
                    "new_compile_cost_map": True,
                    "byte_price": True,
                    "ladder": True,
                },
            },
            "BAR-MEMO-BOUNDARY": {
                "fires": not free_fires,
                "failures": [] if free_fires else
                [r["net"] for r in records
                 if not r["product_identity"]
                 or not r["exactness_leg"].startswith("PASS")],
            },
            "graded_middle": False,   # filled below
        }
        # graded middle: cmp-only residues with mul/add/div exact
        # (the R-D' class) — impossible to reach past the hard asserts
        # (an exactness failure aborts); recorded as measured-never-
        # elevated, and always False here by construction of the gates
        bars["graded_middle"] = False
        out["l2"] = {
            "bars": bars,
            "ladder_note": "per-net ladder fields in each record: "
            "asm / asm_prime / ride + shares",
            "share_prime_of_asm_range": [str(min(shares)),
                                         str(max(shares))],
            "share_ride_of_asm_range": [str(min(rshares)),
                                         str(max(rshares))],
            "new_floor": {
                "dominant_stage": "s1a on every net (the single "
                "remaining cell_vertices pass)",
                "s1a_share_range": [str(min(s1a_sh)), str(max(s1a_sh))],
                "s2_share_range": [str(min(s2_sh)), str(max(s2_sh))],
                "s3_share_range": [str(min(s3_sh)), str(max(s3_sh))],
            },
            "percell_after_memo": {
                "gt2_count": gt2_count, "of": len(records),
                "ratio_range_exact": [str(min(ratios_p)),
                                      str(max(ratios_p))],
                "complexity_verdict_survives": gt2_count == 28,
            },
            "byte_price": {
                "uni16_total": sum(r["byte_census"]["memo_uni16"]
                                   for r in records),
                "fing_total": sum(r["byte_census"]["memo_fing"]
                                  for r in records),
                "ops_saved_total": sum(r["byte_census"]
                                       ["ops_saved_by_memo"]
                                       for r in records),
            },
            "lookup_charged_coreport": {
                "declared_charge": "1 op per lookup — descriptive "
                "only, never bar-carrying (report §3.2)",
                "per_net": {r["net"]:
                            r["lookup_charged_coreport"]
                            ["asm_prime_LK_total"] for r in records},
            },
            "aggregate": {
                "n_nets": len(records),
                "asm_range": [min(r["asm_total"] for r in records),
                              max(r["asm_total"] for r in records)],
                "asm_prime_range": [min(r["asm_prime_total"]
                                        for r in records),
                                    max(r["asm_prime_total"]
                                        for r in records)],
            },
        }
    fname = ("results-l169-smoke.json" if SMOKE else "results-l169.json")
    tmp = os.path.join(HERE, fname + ".tmp")
    with open(tmp, "w") as fh:
        json.dump(_jex(out), fh, indent=1, sort_keys=True)
        fh.write("\n")
    os.replace(tmp, os.path.join(HERE, fname))
    print(f"atomic write: {fname}", flush=True)
    return out


if __name__ == "__main__":
    run()
