#!/usr/bin/env python3
"""λ163 (unit 179) — C-6 ASSEMBLY-ANATOMY: the exact sub-stage op
decomposition of A-VERBATIM over the 28 primaries + the per-cell cost
census against λ115's OWN per-cell build cost + the closed-form
membership test.

PREREGISTRATION: report.md in this directory, frozen at commit 2340c69
BEFORE this implementation existed.  Bars (VERBATIM register §C-6 item 3,
BAR-FLOOR-CELLCOUNT / BAR-FLOOR-COMPLEXITY), the five-column sub-stage
attribution (§3: S1a/S1b/S1c = the three cell_vertices call sites;
S2 = slab construction; S3 = search-table build — FROZEN, never re-drawn
after L1), the dual-counter design (§4 incl. the C-level sort shim — the
declared instrumentation), the closed-form family list + the exact-integer
least-squares procedure (§6), the corrected per-cell baseline table (§5.2 —
the 0e83593 binding correction), the λ158 co-report's exact frozen form
(§9), the verification battery (§7.3) and the cost ceiling (≤ 5 CPU-min)
are all frozen there.

MACHINERY PROVENANCE (copied VERBATIM with dated provenance; the lane
conventions):
  - The λ157 module is imported PINNED (importlib-direct, sha256-asserted
    at load — the λ158 precedent) and produces the assembly input cells:
    per net, fc1.random_net(k)[0] → reps.build → build_stream (R1 anchors
    inside) → parse_stream → st → derive_skip(st, wrap=False) — the walk
    (W1–W3) + pieces + verify + the plain A-VERBATIM assembly, ALL λ157's
    own frozen code; the assembly input is taken exactly as λ157's
    derive_skip constructs it (can_cells, l.1618–1620).  Its import side
    effects were read first-hand (report §7.1): dont_write_bytecode, the
    pinned run_fc1 load (main-guard verified), three frozen-JSON loads.
  - The INSTRUMENTED ASSEMBLY below is a VERBATIM COPY of λ157's
    cell_vertices / cell_edge_pieces / merge_intervals / build_structure /
    CF / cfify / uncf / cnt_reset / cnt_snap (themselves the byte-exact
    λ115/λ135 copies) with ONE dated instrumentation: per-sub-stage
    counters — (a) CF cnt_snap deltas at the §3 boundaries (the
    authoritative λ115-convention cost, exactly as λ157 measured the
    assembly total), (b) hand-incremented SITE mirrors at every
    Python-level arithmetic site (the λ157 SITE/CNT idiom extended to the
    copied machinery), asserted equal per sub-stage per class (F1), and
    (c) the C-level sort sites counted by the independent CountingFraction
    replay shim (report §4 — 4 sites; the fifth sort routes through
    Python-level cmp and is hand-mirrored; the real sorts are NEVER
    replaced).

EXACTNESS: exact Fractions everywhere in values, counters, comparisons
and fits; zero floating arithmetic in any decision path (F3).  NO
enumeration anywhere: cells_of is not copied, no 2^n pattern exists in
this file; the λ157 module's ENUM_GUARD is snapshotted around every use
and asserted unchanged.  probe_pair87.py NEVER imported; l78-fg-p1-verify2
NEVER imported.

NO λ157 bar is re-read (never a re-run); the decomposition columns, the
covariates, the per-cell census and the closed-form fits are new
measurements.  ALL results PROVISIONAL §28.
"""
import ast
import hashlib
import importlib.util
import itertools as _it
import json
import math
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
L158DIR = os.path.join(R, "audits", "lambda158-piece-glue")
E028 = os.path.join(R, "experiments", "exp-028-hinge-expansions")

SMOKE = ("smoke" in sys.argv)
PREREG_COMMIT = "2340c69"          # the skeleton commit (write-first)

PRIMARY = [2, 3, 5, 6, 15, 22, 23, 27, 30, 7, 8, 9, 10, 11, 12, 14,
           16, 17, 18, 19, 20, 21, 24, 26, 29, 1, 4, 25]          # exp-038

# ---- substrate sha-pins (report §7.2; asserted at load) ---------------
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
    os.path.join(L158DIR, "results-l158.json"):
        "b471a7a30a030324",
    os.path.join(E028, "run_fc1.py"):
        "a1e7fffbc4d15c63",
}

# ---- the corrected per-cell baseline pin table (report §5.2) ------------
# (net, c115, b115, asm, dcells) — exact integers from the frozen columns;
# the §5.2 Fractions re-derive from these and are asserted at L0.
PIN_TABLE = {
    "rand02": (10, 1512, 92313, 22), "rand03": (7, 693, 29931, 12),
    "rand05": (6, 653, 17677, 9),    "rand06": (10, 1513, 92122, 22),
    "rand15": (6, 612, 18445, 9),    "rand22": (10, 1593, 87988, 22),
    "rand23": (8, 1105, 62184, 18),  "rand27": (8, 1086, 60653, 18),
    "rand30": (6, 615, 17802, 9),    "rand07": (9, 1207, 86923, 22),
    "rand08": (10, 1571, 84825, 22), "rand09": (10, 1579, 85885, 22),
    "rand10": (6, 619, 17683, 9),    "rand11": (6, 612, 9657, 6),
    "rand12": (8, 1102, 61840, 18),  "rand14": (6, 619, 9457, 6),
    "rand16": (6, 615, 17682, 9),    "rand17": (9, 1208, 87053, 22),
    "rand18": (8, 1088, 60680, 18),  "rand19": (10, 1572, 85441, 22),
    "rand20": (9, 1238, 88469, 22),  "rand21": (7, 698, 29106, 12),
    "rand24": (7, 676, 29020, 12),   "rand26": (9, 1432, 60273, 18),
    "rand29": (9, 1438, 59265, 18),  "rand01": (6, 611, 18552, 9),
    "rand04": (8, 1100, 58986, 18),  "rand25": (6, 597, 18379, 9),
}
# The §5.2 exact ratio pins (the binding-corrected anchors of record).
RATIO_PINS = {
    "rand02": F(17095, 616), "rand14": F(9457, 619),
    "rand17": F(783477, 26576), "rand11": F(1073, 68),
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
L0 = {"sha_pins": {}, "ast": None, "pin_table": "PENDING", "fails": []}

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
R158 = {r["net"]: r for r in _load_json(os.path.join(
    L158DIR, "results-l158.json"))["records"]}


# ---- L0: the ast call-structure verification (report §3) --------------
def ast_verify():
    with open(os.path.join(L157DIR, "l157_derive_skip.py")) as fh:
        tree = ast.parse(fh.read())
    fns = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}

    def machinery_calls(fn):
        """Calls to module-level functions only (the attribution's
        load-bearing structure; builtins are uncounted/irrelevant)."""
        out = {}
        for c in ast.walk(fn):
            if (isinstance(c, ast.Call) and isinstance(c.func, ast.Name)
                    and c.func.id in fns):
                out[c.func.id] = out.get(c.func.id, 0) + 1
        return out

    res = {nm: machinery_calls(fns[nm]) for nm in
           ("build_structure", "cell_edge_pieces", "cell_vertices",
            "merge_intervals")}
    # cell_vertices sits at cell_edge_pieces' top (first Assign, after
    # the docstring)
    first_assign = next(st for st in fns["cell_edge_pieces"].body
                        if isinstance(st, ast.Assign))
    top_ok = any(isinstance(c, ast.Call)
                 and isinstance(c.func, ast.Name)
                 and c.func.id == "cell_vertices"
                 for c in ast.walk(first_assign))
    checks = [
        ("build_structure: cell_vertices x2 (l.603, l.628)",
         res["build_structure"].get("cell_vertices") == 2),
        ("build_structure: cell_edge_pieces x1 (l.605)",
         res["build_structure"].get("cell_edge_pieces") == 1),
        ("build_structure: merge_intervals x1 (l.610)",
         res["build_structure"].get("merge_intervals") == 1),
        ("build_structure: no other module-function calls",
         set(res["build_structure"]) ==
         {"cell_vertices", "cell_edge_pieces", "merge_intervals"}),
        ("cell_edge_pieces: cell_vertices x1, at its top (l.540)",
         res["cell_edge_pieces"] == {"cell_vertices": 1} and top_ok),
        ("cell_vertices: no module-function calls (the cmp_to_key sort "
         "is Python-level)",
         res["cell_vertices"] == {}),
        ("merge_intervals: no module-function calls",
         res["merge_intervals"] == {}),
    ]
    fails = [tag for tag, ok in checks if not ok]
    return {"machinery_call_censuses": res, "fails": fails}


L0["ast"] = ast_verify()
if L0["ast"]["fails"]:
    print(json.dumps({"l0": L0}, indent=1))
    raise SystemExit("L0 ast verification failure (F0-class; the §3 "
                     "attribution's presupposition broken): "
                     + "; ".join(L0["ast"]["fails"]))

# ---- L0: the §5.2 pin-table reproduction (exact Fractions) -------------
for _nid, (_c, _b, _a, _d) in PIN_TABLE.items():
    r135, r157 = R135[_nid], R157[_nid]
    ok = (r135["lambda115_cells"] == _c
          and r135["lambda115_build_ops_total"] == _b
          and r157["derive_skip_phase_totals"]["assembly"] == _a
          and r157["n_cells"] == _d
          and r135["derived_cells"] == _d)
    if not ok:
        L0["fails"].append(f"pin-table mismatch vs frozen JSONs: {_nid}")
for _nid, _want in RATIO_PINS.items():
    _c, _b, _a, _d = PIN_TABLE[_nid]
    _ratio = (F(_a, _d)) / (F(_b, _c))
    if _ratio != _want:
        L0["fails"].append(f"ratio pin mismatch: {_nid}")
if L0["fails"]:
    print(json.dumps({"l0": L0}, indent=1))
    raise SystemExit("L0 pin-table failure (F0-class substrate break)")
L0["pin_table"] = "PASS (28/28 columns + ratio anchors exact)"

# =====================================================================
# THE INSTRUMENTED ASSEMBLY (verbatim copy of the λ157 assembly
# machinery — itself the byte-exact λ115/λ135 copy — with the ONE dated
# instrumentation: per-sub-stage counters; report §3/§4)
# =====================================================================
CNT = {"mul": 0, "add": 0, "cmp": 0, "div": 0}


class CF:
    """CountingFraction: the independent arithmetic-level op counter.
    (λ115/λ157 copy, VERBATIM.)"""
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


# --- the dual-counter state (report §4) ---------------------------------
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
    """The CountingFraction replay shim (report §4): identical hash/eq/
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
    (λ115/λ157 copy with dated SITE mirrors — value-identical.)"""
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
    (λ115/λ157 copy with dated SITE mirrors + the S1b/S2 sub-stage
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
    (λ115/λ157 copy with the λ135 dated BUGFIX carried verbatim +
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
    (per-slab separator arrays) — the primary cost datum, decomposed.
    (λ115/λ157 copy with the dated per-sub-stage instrumentation of
    report §3/§4 — value-identical; the real sorts are NEVER replaced.)"""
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
# THE L2 CLOSED-FORM FITS (report §6 — exact-integer least squares)
# =====================================================================
def _ls_continuous(X, y):
    """Exact continuous LS optimum via the normal equations (Cramer,
    Fractions).  X: list of columns (each len-28 list of Fractions)."""
    m = len(X)
    A = [[sum(X[i][t] * X[j][t] for t in range(len(y)))
          for j in range(m)] for i in range(m)]
    b = [sum(X[i][t] * y[t] for t in range(len(y))) for i in range(m)]
    det = _det(A)
    if det == 0:
        return None
    # Cramer: v_i = det(A_i)/det(A)
    out = []
    for i in range(m):
        Ai = [row[:] for row in A]
        for r in range(m):
            Ai[r][i] = b[r]
        out.append(_det(Ai) / det)
    return out


def _det(Mx):
    n = len(Mx)
    if n == 1:
        return Mx[0][0]
    if n == 2:
        return Mx[0][0] * Mx[1][1] - Mx[0][1] * Mx[1][0]
    acc = F(0)
    for j in range(n):
        if Mx[0][j] == 0:
            continue
        minor = [[Mx[r][c] for c in range(n) if c != j]
                 for r in range(1, n)]
        acc += ((-1) ** j) * Mx[0][j] * _det(minor)
    return acc


def _resid_sum_sq(coef, X, y):
    acc = F(0)
    for t in range(len(y)):
        pred = sum(F(coef[j]) * X[j][t] for j in range(len(X)))
        acc += (y[t] - pred) ** 2
    return acc


def fit_family(name, X, y):
    """Report §6.2: exact continuous optimum, the declared ±5 integer
    window, exact Σr² per candidate, ALL minimizers (ties reported),
    exact-fit count per minimizer; the family datum = max over minimizers
    (the skeleton's 'ties reported' + 'at the fitted coefficients',
    operationalized pre-run — see the dated log)."""
    v_star = _ls_continuous(X, y)
    if v_star is None:
        return {"family": name, "status": "DEGENERATE (singular normal "
                "equations on this cohort — recorded honestly)",
                "minimizers": [], "family_exact_hits": 0}
    ranges = [range(math.floor(v - 5), math.floor(v + 5) + 1)
              for v in v_star]
    best = None
    minimizers = []
    for coef in _it.product(*ranges):
        r2 = _resid_sum_sq(list(coef), X, y)
        if best is None or r2 < best:
            best = r2
            minimizers = [list(coef)]
        elif r2 == best:
            minimizers.append(list(coef))
    hits = []
    for coef in minimizers:
        h = 0
        for t in range(len(y)):
            pred = sum(F(coef[j]) * X[j][t] for j in range(len(X)))
            if pred == y[t]:
                h += 1
        hits.append(h)
    return {"family": name, "status": "FIT",
            "continuous_optimum": [str(v) for v in v_star],
            "resid_sum_sq_exact": str(best),
            "minimizers": [str(c) for c in minimizers],
            "minimizer_exact_hits": hits,
            "family_exact_hits": max(hits) if hits else 0}


# =====================================================================
# THE PER-NET PROBE (report §8 L1)
# =====================================================================
def process_net(k):
    nid = "rand%02d" % k
    t_net0 = time.time()
    rec157 = R157[nid]
    r135 = R135[nid]
    fr = R115[nid]
    rec158 = R158[nid]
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
        == rec157["n_cells"], "R4/R-E: cell-count anchor"
    assert P["wmeta"] == rec157["walk_meta"], "R-E: walk_meta anchor"
    assert P["n_vpts"] == rec157["verify_points"], "R-E: verify anchor"
    # ---- THIS lane's instrumented A-VERBATIM assembly (wrap mode).
    # cfify does not recurse dicts (the verbatim λ157 copy) — the cells
    # are wrapped field-wise, exactly the fields the assembly consumes
    # (cons/combo/term; λ157's wrap run produced CF cells directly in
    # the walk; the VALUES are identical, asserted by R-B).
    sites_reset()
    cnt_reset()
    _TAG.clear()
    _TAG.append(None)
    ccells = [{"cons": [cfify(con) for con in c["cons"]],
               "combo": c["combo"],
               "term": cfify(c["term"])} for c in can_cells]
    MM = CF(st["M"])
    my_struct = build_structure_i(ccells, MM)
    asm_measured = {k: CNT[k] for k in CLASSES}
    asm_total = sum(asm_measured[k] for k in CLASSES)
    # ---- R-A: the frozen λ157 assembly column, per class (KILL-grade)
    frozen_asm = rec157["derive_skip_phases"]["assembly"]
    for k in CLASSES:
        assert asm_measured[k] == frozen_asm[k], \
            f"R-A: measured {k} {asm_measured[k]} != frozen " \
            f"{frozen_asm[k]}"
    assert asm_total == rec157["derive_skip_phase_totals"]["assembly"]
    assert asm_total == PIN_TABLE[nid][2]
    # ---- F1: SITE == CF per sub-stage per class (abort on disagreement)
    f1_bad = []
    for s in SUBSTAGES:
        for k in CLASSES:
            if SITES[s][k] != CFD[s][k]:
                f1_bad.append(f"{s}.{k}: SITE {SITES[s][k]} != "
                              f"CF {CFD[s][k]}")
    assert not f1_bad, "F1 dual-counter disagreement: " + "; ".join(f1_bad)
    # ---- R-C: the three-pass identity (source-predicted)
    for k in CLASSES:
        assert CFD["s1a"][k] == CFD["s1b"][k] == CFD["s1c"][k], \
            f"R-C three-pass identity broken ({k})"
    assert COV["verts_s1a"] == COV["verts_s1b"] == COV["verts_s1c"]
    # ---- R-D' (corrected 2026-11-22, pre-results — dated correction layer
    #      in report §12): the RIDE anchor.  The skeleton's exact identity
    #      S1 == asm - ride was FALSIFIED first-hand on rand22 (registered
    #      run aborted at the gate, no results produced): A-RIDE consumes
    #      the walk-maintained polys, whose cyclic order can differ from
    #      cell_vertices' angular order (rand22: 9/22 pure rotations) —
    #      the by_line insertion order then differs and the per-slab
    #      seps sorts need different comparison counts (rand22: 40
    #      verbatim vs 37 rided).  The corrected anchor:
    #      (a) the frozen ride column reproduces EXACTLY with the pinned
    #          module (first-hand, per class);
    #      (b) in every order-independent class (mul/add/div) the ride
    #          subtracts EXACTLY the three vertex passes: S1 == asm-ride;
    #      (c) the cmp residue equals the measured sort-site variance
    #          (shim-counted on both sides), asserted exactly per net.
    s1_total = sum(CFD[s][k] for s in ("s1a", "s1b", "s1c")
                   for k in CLASSES)
    s1_cls = {k: sum(CFD[s][k] for s in ("s1a", "s1b", "s1c"))
              for k in CLASSES}
    ride_frozen = rec157["assembly_ride_ops"]
    # (a)+(b): the counted ride replica on the PINNED module (λ157's own
    # CF/cfify/cnt — the same machinery that produced the frozen column)
    ccells157 = [{"cons": [l157.cfify(con) for con in c["cons"]],
                  "combo": c["combo"],
                  "term": l157.cfify(c["term"])} for c in can_cells]
    cpolys = [l157.cfify(p) for p in P["polys"]]
    l157.cnt_reset()
    sride = l157.build_structure_ride(ccells157, cpolys,
                                      l157.CF(st["M"]))
    ride_cls = l157.cnt_snap()
    assert sum(ride_cls[k] for k in CLASSES) == ride_frozen, \
        f"R-D'(a): ride replica {sum(ride_cls[k] for k in CLASSES)}" \
        f" != frozen {ride_frozen}"
    for k in ("mul", "add", "div"):
        assert s1_cls[k] == asm_measured[k] - ride_cls[k], \
            f"R-D'(b): order-independent class {k}: S1 {s1_cls[k]}" \
            f" != asm-ride {asm_measured[k] - ride_cls[k]}"
    # (c): the ride's four sort sites, replayed on PLAIN values in the
    # pinned source's exact construction order (no counting machinery —
    # the sequences are what the counted replica actually sorted;
    # faithfulness pinned by the lines/bs equality asserts below)
    polys_p = P["polys"]
    by_line_r = {}
    allverts_r = []
    for poly in polys_p:
        allverts_r.extend(poly)
    for cell, poly in zip(can_cells, polys_p):
        for (rkey, ra1, ra2, rc, rxlo, rxhi) in \
                l157.cell_edge_pieces_rided(cell, poly, st["M"]):
            by_line_r.setdefault(rkey, {"abc": (ra1, ra2, rc), "ivs": []})
            by_line_r[rkey]["ivs"].append((rxlo, rxhi))
    lines_r = []
    sorts_r = {"merge": 0, "split": 0, "bs": 0, "seps": 0}
    for rkey, d in by_line_r.items():
        ivs_r = l157.merge_intervals([("k", 0, 0, 0, lo, hi)
                                      for (lo, hi) in d["ivs"]])
        ra1, ra2, rc = d["abc"]
        split_set_r = set()
        for p in allverts_r:
            if ra1 * p[0] + ra2 * p[1] + rc == 0:
                split_set_r.add(p[0])
        split_xs_r = sorted(split_set_r)
        _SHIM[0] = 0
        sorted([_CmpF(v) for v in split_set_r])
        sorts_r["split"] += _SHIM[0]
        _SHIM[0] = 0
        sorted([(_CmpF(t[4]), _CmpF(t[5])) for t in
                [("k", 0, 0, 0, lo, hi) for (lo, hi) in d["ivs"]]])
        sorts_r["merge"] += _SHIM[0]
        pieces_r = []
        for t in ivs_r:
            lo, hi = t[4], t[5]
            prev = lo
            for x in split_xs_r:
                if lo < x < hi:
                    pieces_r.append((prev, x))
                    prev = x
            pieces_r.append((prev, hi))
        for (lo, hi) in pieces_r:
            lines_r.append((rkey, ra1, ra2, rc, lo, hi))
    xs_r = {-st["M"], st["M"]}
    for poly in polys_p:
        for p in poly:
            xs_r.add(p[0])
    bs_r = sorted(xs_r)
    _SHIM[0] = 0
    sorted([_CmpF(v) for v in xs_r])
    sorts_r["bs"] += _SHIM[0]
    sride_plain = l157.uncf_struct(sride)
    assert lines_r == sride_plain["lines"], \
        "R-D'(c): ride replay lines != counted replica lines"
    assert bs_r == sride_plain["bs"], \
        "R-D'(c): ride replay bs != counted replica bs"
    nslabs_r = len(bs_r) - 1
    for i in range(nslabs_r):
        b0, b1_ = bs_r[i], bs_r[i + 1]
        xm = (b0 + b1_) / 2
        yseq = []
        for (rkey, ra1, ra2, rc, lo, hi) in lines_r:
            if lo < b1_ and hi > b0:
                yseq.append(-(ra1 * xm + rc) / ra2)
        _SHIM[0] = 0
        sorted([_CmpF(v) for v in yseq])
        sorts_r["seps"] += _SHIM[0]
    delta_cmp = (asm_measured["cmp"] - ride_cls["cmp"]) - s1_cls["cmp"]
    delta_pred = sum(SORTS[s] - sorts_r[s] for s in SORTS)
    assert delta_cmp == delta_pred, \
        f"R-D'(c): cmp residue {delta_cmp} != predicted sort variance " \
        f"{delta_pred} (SORTS={dict(SORTS)}, sorts_r={sorts_r})"
    # ---- R-B: product identity vs λ157's own plain A-VERBATIM struct
    my_plain = l157.uncf_struct(my_struct)
    div = l157.struct_divergences(P["struct"], my_plain)
    assert div == [], f"R-B: struct divergence vs λ157 plain: {div}"
    assert l157.struct_divergences(sride_plain, my_plain) == [], \
        "R-B: A-RIDE output != A-VERBATIM output (λ157's own identity)"
    # ---- R-F: the λ115 comparator pins
    b115 = fr["build_ops_total"]
    c115 = r135["lambda115_cells"]
    assert b115 == r135["lambda115_build_ops_total"], "R-F: build column"
    assert c115 == PIN_TABLE[nid][0] and b115 == PIN_TABLE[nid][1]
    assert COV["nslabs"] == r135["derived_slabs"], "R-F: slabs pin"
    assert all(n == len(st["walls"]) + 4
               for n in COV["cons_per_cell"]), "cons count = walls+4"
    # ---- the L2 census (exact Fractions; the binding-corrected baseline)
    p115 = F(b115, c115)
    pasm = F(asm_total, dcells)
    ratio = pasm / p115
    gt2 = ratio > F(2)
    # ---- the λ158 co-report (report §9 — pure frozen-column join)
    g_ops = rec158["assembly_glued_ops"]
    g_cells = rec158["n_glued_cells"]
    gperc = F(g_ops, g_cells)
    gratio = gperc / p115
    # ---- the record
    verts = sum(COV["verts_s1a"])
    return {
        "net": nid, "k": k,
        "n_walls": len(st["walls"]),
        "asm_measured": asm_measured, "asm_total": asm_total,
        "asm_frozen_total": rec157["derive_skip_phase_totals"]["assembly"],
        "substages_cf": {s: dict(CFD[s]) for s in SUBSTAGES},
        "substages_site": {s: dict(SITES[s]) for s in SUBSTAGES},
        "s1_total": s1_total, "s1_share_exact": F(s1_total, asm_total),
        "ride": {
            "frozen_ops": ride_frozen,
            "reproduced": True,
            "per_class": {k: ride_cls[k] for k in CLASSES},
            "delta_cmp": delta_cmp,
            "sorts_verbatim": dict(SORTS),
            "sorts_ride": dict(sorts_r),
            "delta_predicted": delta_pred,
        },
        "covariates": {
            "cells": dcells, "slabs": COV["nslabs"],
            "vertices": verts, "lines": COV["nlines"],
            "cons_per_cell": len(st["walls"]) + 4,
            "verts_per_cell_mean": F(verts, dcells),
            "verts_per_cell": COV["verts_s1a"],
        },
        "census": {
            "p115_exact": str(p115), "pasm_exact": str(pasm),
            "ratio_exact": str(ratio), "pasm_gt_2x_p115": gt2,
        },
        "co_report_l158": {
            "assembly_glued_ops": g_ops, "n_glued_cells": g_cells,
            "glued_percell_exact": str(gperc),
            "glued_ratio_exact": str(gratio),
            "glued_ratio_gt_2": gratio > F(2),
        },
        "gates": {"R_A": True, "R_B": True, "R_C": True,
                  "R_D_prime_corrected": True,
                  "R_E": True, "R_F": True, "R_G": True, "R_H": True,
                  "F1": True, "F3_enum_guard": True},
        "time_total_sec": time.time() - t_net0,
    }


# =====================================================================
# THE RUN (smoke / registered; nice 19 external; report §8)
# =====================================================================
def _jex(o):
    """Exact JSON exactifier: Fraction -> its exact 'num/den' string;
    any other non-JSON type is a HARD error (never silently stringified
    — floats survive only as timing fields, F3 applies to op counts
    and fit decisions)."""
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
        print(f"[{ 'SMOKE' if SMOKE else 'RUN' }] {rec['net']}: "
              f"asm {rec['asm_total']} (S1 {rec['s1_total']} = "
              f"{float(rec['s1_share_exact'])*100:.1f}%), "
              f"ratio {float(F(rec['census']['ratio_exact'])):.2f}x, "
              f"gates all PASS", flush=True)
    wall = time.time() - t0
    out = {
        "probe": "l163_assembly_anatomy",
        "lane": "lambda163", "unit": 179,
        "date": "2026-11-22",
        "prereg_commit": PREREG_COMMIT,
        "smoke": SMOKE,
        "l0": L0,
        "records": records,
        "wallclock_s": wall,
    }
    if not SMOKE:
        # ---- L2: the closed-form fits + the verdict (report §6/§2.1)
        y = [F(r["asm_total"]) for r in records]
        cells = [F(r["covariates"]["cells"]) for r in records]
        slabs = [F(r["covariates"]["slabs"]) for r in records]
        verts = [F(r["covariates"]["vertices"]) for r in records]
        # x115 = the binding-corrected λ115 per-cell constant × the
        # derived cell count (report §6.1, family 5)
        x115 = [(F(R135[r["net"]]["lambda115_build_ops_total"],
                   R135[r["net"]]["lambda115_cells"])
                 * F(r["covariates"]["cells"])) for r in records]
        fits = [
            fit_family("F-CELLS (a*cells)", [cells], y),
            fit_family("F-CELLS-SLABS (a*cells + b*slabs)",
                       [cells, slabs], y),
            fit_family("F-CELLS-VERTICES (a*cells + b*vertices)",
                       [cells, verts], y),
            fit_family("F-CELLS-SLABS-VERTICES "
                       "(a*cells + b*slabs + c*vertices)",
                       [cells, slabs, verts], y),
            fit_family("F-115CONST (k * p115 * dcells)", [x115], y),
        ]
        leg1_le = sum(1 for r in records
                      if not r["census"]["pasm_gt_2x_p115"])
        leg1_gt = sum(1 for r in records
                      if r["census"]["pasm_gt_2x_p115"])
        leg2 = max(f["family_exact_hits"] for f in fits)
        cc_fires = (leg1_le >= 20) and (leg2 >= 24)
        cx_fires = leg1_gt >= 20
        bars = {
            "BAR-FLOOR-CELLCOUNT": {
                "leg1_count_le_2x": leg1_le,
                "leg1_threshold": 20,
                "leg2_max_exact_fits": leg2,
                "leg2_threshold": 24,
                "fires": cc_fires,
            },
            "BAR-FLOOR-COMPLEXITY": {
                "leg_count_gt_2x": leg1_gt,
                "threshold": 20,
                "fires": cx_fires,
            },
            "graded_middle": (not cc_fires) and (not cx_fires),
        }
        out["l2"] = {
            "fits": fits,
            "leg1_le": leg1_le, "leg1_gt": leg1_gt, "leg2_max": leg2,
            "bars": bars,
            "dominant_term": {
                "s1_share_range": [
                    str(min(r["s1_share_exact"] for r in records)),
                    str(max(r["s1_share_exact"] for r in records))],
                "s2_share_range": None,   # filled below
                "s3_share_range": None,
            },
        }
        s2s = [F(sum(r["substages_cf"]["s2"][k] for k in CLASSES),
                 r["asm_total"]) for r in records]
        s3s = [F(sum(r["substages_cf"]["s3"][k] for k in CLASSES),
                 r["asm_total"]) for r in records]
        out["l2"]["dominant_term"]["s2_share_range"] = \
            [str(min(s2s)), str(max(s2s))]
        out["l2"]["dominant_term"]["s3_share_range"] = \
            [str(min(s3s)), str(max(s3s))]
        out["l2"]["dominant_term"]["percell_vertex_recompute"] = {
            "def": "S1_total / (3 * cells) — one cell_vertices call",
            "values_exact": [str(F(r["s1_total"], 3 * r["covariates"]
                                   ["cells"])) for r in records],
        }
        out["l2"]["dominant_term"]["co_report_glued_gt2_count"] = \
            sum(1 for r in records
                if r["co_report_l158"]["glued_ratio_gt_2"])
        out["aggregate"] = {
            "n_nets": len(records),
            "asm_range": [min(r["asm_total"] for r in records),
                          max(r["asm_total"] for r in records)],
            "ratio_range_exact": [
                str(min(F(r["census"]["ratio_exact"])
                        for r in records)),
                str(max(F(r["census"]["ratio_exact"])
                        for r in records))],
            "wallclock_s": wall,
        }
    fname = ("results-l163-smoke.json" if SMOKE else "results-l163.json")
    tmp = os.path.join(HERE, fname + ".tmp")
    with open(tmp, "w") as fh:
        json.dump(_jex(out), fh, indent=1, sort_keys=True)
        fh.write("\n")
    os.replace(tmp, os.path.join(HERE, fname))
    print(f"atomic write: {fname}", flush=True)
    return out


if __name__ == "__main__":
    run()
