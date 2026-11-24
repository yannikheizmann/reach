#!/usr/bin/env python3
"""λ175 (unit 191) — C-1 GLUE-ANATOMY: the glue phase's internal op
anatomy across the 28 primaries — the NEW-CODE / OUTPUT-COPY /
PROBE-COPY decomposition of the equal-term glue phase, per net, under
BOTH λ158 glue-op conventions (composite/pipeline PRIMARY; census
co-reported), and the declared repeat-attempt memo elimination cut.

PREREGISTRATION: report.md in this directory, frozen at commit a8e7d65
(WRITE-FIRST, committed + PUSHED BEFORE this implementation existed).
The object, the bars VERBATIM both ways (BAR-GLUE-REDUCIBLE /
BAR-GLUE-INTRINSIC), F1 (the 28/28 byte-exact reconciliation vs λ171's
phases_measured.glue, both conventions carried, never silently
normalized), F2 (floats/ENUM_GUARD KILL), F3 (the declared 6-net
stratified descope), the L0 frozen elements — the machinery-line
taxonomy (L1 B-POLY / L2 B-EDGES / L3 B-CKEYS / L4 CAND-POLY /
L5 F-EDGES+F-CKEYS + the SITE lines) with the destiny-resolved class
rules, the DECLARED elimination cut (the repeat-attempt memo,
members-keyed), the dated interpretation note, and the F1 target
clauses — are ALL frozen there.

MACHINERY PROVENANCE (the frozen-substrate pattern; never outcome):
  - λ158's glue machinery IMPORTED PINNED (importlib-direct, sha
    asserted at load; its own L0 pins λ157 module + results): the
    loader anchors (build_stream/parse_stream/reconstruct_gens/
    make_f_stream/gen_battery), derive_structure, composite_skip,
    make_ctx, cell_vertices, build_structure, struct_divergences,
    cfify/uncf/uncf_struct, _tot, ENUM_GUARD, and the SITE/CNT
    instruments.  glue_cells itself is consumed TWO ways: (a) the
    IMPORTED uncut function as the instrument-faithfulness REFERENCE
    (convention-B: my instrumented run's site/cnt/copied/census must
    byte-match it per net); (b) the machinery whose glue_instr below
    is a VERBATIM copy + class counters only.
  - λ171's executor IMPORTED PINNED (importlib-direct, sha asserted;
    its module-level L0 re-asserts the whole substrate chain
    λ169/λ163/λ135/λ115 + the front-load re-derivation, and must
    pass) — the frozen phases_measured.glue column's own lane.
  - probe_pair87.py NEVER imported (declared; no meet-search
    anywhere in this lane).  l78-fg-p1-verify2.py NEVER imported.

THE INSTRUMENT (glue_instr): λ158's glue_cells copied VERBATIM with
(1) per-copied-window line records (the _win/_unwin boundaries
IDENTICAL — only the delta bookkeeping extended; the per-class
copied dict accumulates exactly as λ158's), (2) site-line tags on the
new-code counters (each SITE increment mirrored 1:1 into a tagged
dict — SITE totals byte-identical), (3) the destiny resolution at the
fixpoint (the frozen §5.3 rules), (4) the declared cut (repeat-attempt
memo; on a memo hit NO attempt record, NO window, NO ops — the frozen
λ158 census semantics untouched in the uncut run).  NO counted op is
added or removed: the per-class faithfulness gates (site/cnt/copied
== the imported machinery's own counts, per net, per convention) are
KILL-grade.

EXACTNESS: exact integers and exact Fractions everywhere in counts,
shares and bar decisions (2·class >= total cross-multiplied, never
≈ displays — the λ170 §11.7 rule); zero floating arithmetic in any
counted or decision path (floats survive only in named timing
fields).  ENUM_GUARD snapshotted around every counted pipeline use;
the derive_structure battery-context call recorded per net (fires
cells_of OUTSIDE every counted window, the λ158 precedent).  ALL
RESULTS PROVISIONAL §28.
"""
import hashlib
import importlib.util
import json
import os
import sys
import time
from fractions import Fraction as F

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(HERE, "..", ".."))
L157DIR = os.path.join(R, "audits", "lambda157-derive-skip")
L158DIR = os.path.join(R, "audits", "lambda158-piece-glue")
L171DIR = os.path.join(R, "audits", "lambda171-endtoend")

SMOKE = ("smoke" in sys.argv)
PREREG_COMMIT = "a8e7d65"          # the write-first skeleton commit

PRIMARY = [2, 3, 5, 6, 15, 22, 23, 27, 30, 7, 8, 9, 10, 11, 12, 14,
           16, 17, 18, 19, 20, 21, 24, 26, 29, 1, 4, 25]          # exp-038
CL4 = ("mul", "add", "cmp", "div")
PHASES = ("d2_gens", "walk", "pieces", "glue", "verify", "assembly")

# ---- substrate sha-pins (report §5.1; asserted at load) -------------------
SHA_PINS = {
    os.path.join(L157DIR, "l157_derive_skip.py"):
        "41ba22c0cb66cc00",
    os.path.join(L157DIR, "results-l157.json"):
        "da0f042cf2714abe",
    os.path.join(L158DIR, "l158_piece_glue.py"):
        "8ebc0ea7ee55e255",
    os.path.join(L158DIR, "results-l158.json"):
        "b471a7a30a030324",
    os.path.join(L171DIR, "l171_endtoend.py"):
        "57e700f35f83f643",
    os.path.join(L171DIR, "results-l171.json"):
        "60598af10fab8365",
}

# ---- the L0 front-load pins (documentary arithmetic re-derived from the
#      frozen columns BEFORE any run; the register's grounding) -------------
GLUE_COHORT_PIN = 433143          # Σ composite.phases.glue (== Σ λ171)
SITE_COHORT_PIN = 123400          # Σ composite.site_glue_new
RAND02_A_PIN = {"glue": 32564, "site": 9077}       # convention-A
RAND02_B_PIN = {"total": 57434, "site_new": 9071, "copied": 48363}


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


L0 = {"sha_pins": {}, "fails": [], "front_load": []}

for _p, _want in SHA_PINS.items():
    _got = _sha16(_p)
    L0["sha_pins"][os.path.relpath(_p, R)] = _got
    if _got != _want:
        L0["fails"].append(f"sha-pin mismatch: {_p}: {_got} != {_want}")

if L0["fails"]:
    print(json.dumps({"l0": L0}, indent=1))
    raise SystemExit("L0 sha-pin failure (F0-class substrate break)")

# ---- the pinned machinery imports ----------------------------------------
# λ158 first (it pins λ157 + its results at its own L0); then λ171 (its
# module-level L0 re-asserts the whole chain + front-loads, and must pass).
l158 = _load_mod("l158_piece_glue",
                 os.path.join(L158DIR, "l158_piece_glue.py"))
l171 = _load_mod("l171_endtoend",
                 os.path.join(L171DIR, "l171_endtoend.py"))
l157 = l158.L157

R158 = {r["net"]: r for r in _load_json(
    os.path.join(L158DIR, "results-l158.json"))["records"]}
R171 = {r["net"]: r for r in _load_json(
    os.path.join(L171DIR, "results-l171.json"))["records"]}
NETS = ["rand%02d" % k for k in PRIMARY]

# ---- L0: the front-load re-derivation (documentary, exact) ----------------
_glue_sum = sum(R158[n]["composite"]["phases"]["glue"] for n in NETS)
_site_sum = sum(R158[n]["composite"]["site_glue_new"] for n in NETS)
if _glue_sum != GLUE_COHORT_PIN:
    L0["fails"].append(f"glue cohort {_glue_sum} != {GLUE_COHORT_PIN}")
if _site_sum != SITE_COHORT_PIN:
    L0["fails"].append(f"site cohort {_site_sum} != {SITE_COHORT_PIN}")
L0["front_load"].append(f"cohort glue {_glue_sum} / site {_site_sum}")
# the two frozen records' glue columns byte-equal per net (28/28)
for _n in NETS:
    if R158[_n]["composite"]["phases"]["glue"] \
            != R171[_n]["phases_measured"]["glue"]:
        L0["fails"].append(f"λ158/λ171 glue column divergence: {_n}")
# the rand02 convention pins
_r2 = R158["rand02"]
if _r2["composite"]["phases"]["glue"] != RAND02_A_PIN["glue"] \
        or _r2["composite"]["site_glue_new"] != RAND02_A_PIN["site"]:
    L0["fails"].append("rand02 convention-A pin")
if _r2["glue_ops"]["total"] != RAND02_B_PIN["total"] \
        or _r2["glue_ops"]["site_new"] != RAND02_B_PIN["site_new"] \
        or _r2["glue_ops"]["copied"] != RAND02_B_PIN["copied"]:
    L0["fails"].append("rand02 convention-B pin")
L0["front_load"].append(
    "rand02 A {glue %d, site %d} / B {total %d, site_new %d, copied %d}"
    % (_r2["composite"]["phases"]["glue"],
       _r2["composite"]["site_glue_new"], _r2["glue_ops"]["total"],
       _r2["glue_ops"]["site_new"], _r2["glue_ops"]["copied"]))

if L0["fails"]:
    print(json.dumps({"l0": L0}, indent=1))
    raise SystemExit("L0 front-load re-derivation failure (F0-class)")
L0["pred_pin"] = ("PASS (the register's grounding numbers re-derived "
                  "exact from the frozen λ158/λ171 columns)")

# ---- frozen instruments bound from the pinned λ158 module -----------------
fc1 = l158.fc1
reps = l158.reps
R112 = l158.R112
build_stream = l158.build_stream
parse_stream = l158.parse_stream
reconstruct_gens = l158.reconstruct_gens
make_f_stream = l158.make_f_stream
gen_battery = l157.gen_battery
derive_structure = l158.derive_structure
composite_skip = l158.composite_skip
make_ctx = l158.make_ctx
glue_cells_frozen = l158.glue_cells        # the uncut imported reference
cell_vertices = l158.cell_vertices
build_structure = l158.build_structure
struct_divergences = l158.struct_divergences
uncf = l158.uncf
cfify = l158.cfify
_tot = l158._tot
ENUM_GUARD = l158.ENUM_GUARD
SITE = l158.SITE
site_reset = l158.site_reset
site_snap = l158.site_snap
cnt_reset = l158.cnt_reset
cnt_snap = l158.cnt_snap


# =====================================================================
# THE INSTRUMENTED GLUE (λ158 glue_cells VERBATIM + the class counters)
# =====================================================================
WINLOG = []
SITE_LINES = {}
_CUR = [""]


def _sl(tag):
    if tag not in SITE_LINES:
        SITE_LINES[tag] = {k: 0 for k in CL4}
    _CUR[0] = tag


def _sinc(kind):
    """Mirror ONE new-code site op into SITE (the frozen counter) and
    the tagged line dict (the class-census refinement)."""
    SITE[kind] += 1
    SITE_LINES[_CUR[0]][kind] += 1


def _lt(x, y):
    _sinc("cmp")
    return x < y


def _le(x, y):
    _sinc("cmp")
    return x <= y


def _gt(x, y):
    _sinc("cmp")
    return x > y


def _satisfies(cons, p):
    """Inside-or-on the closed H-polygon (λ158 l.165-176 VERBATIM)."""
    for (a, bb) in cons:
        _sinc("mul")
        t = a[0] * p[0]
        _sinc("mul")
        u = a[1] * p[1]
        _sinc("add")
        t = t + u
        if not _le(t, bb):
            return False
    return True


def _area2(poly):
    """Twice the CCW shoelace area (λ158 l.179-203 VERBATIM)."""
    n = len(poly)
    p = poly[0]
    q = poly[1]
    _sinc("mul")
    acc = p[0] * q[1]
    _sinc("mul")
    t = p[1] * q[0]
    _sinc("add")
    acc = acc - t
    for i in range(1, n):
        p = poly[i]
        q = poly[(i + 1) % n]
        _sinc("mul")
        t = p[0] * q[1]
        _sinc("add")
        acc = acc + t
        _sinc("mul")
        t = p[1] * q[0]
        _sinc("add")
        acc = acc - t
    assert _gt(acc, 0), "non-CCW / degenerate polygon in _area2"
    return acc


def _canon_key_nc(a, b, c):
    """Sign-canonical line key (λ158 l.206-213 VERBATIM, copied-window
    code — its CF ops land inside the caller's window)."""
    if a < 0 or (a == 0 and b < 0):
        return (-a, -b, -c)
    return (a, b, c)


def _edges_of(cell):
    """GA2 (λ158 l.216-248 VERBATIM, copied-window code)."""
    vs = cell["poly"]
    cons = cell["cons"]
    out = []
    n = len(vs)
    for t in range(n):
        p = vs[t]
        q = vs[(t + 1) % n]
        line = None
        for (a, bb) in cons:
            if a[0] * p[0] + a[1] * p[1] == bb and \
                    a[0] * q[0] + a[1] * q[1] == bb:
                line = (a, bb)
                break
        assert line is not None, "GA2: edge not on a constraint line"
        (a, bb) = line
        key = _canon_key_nc(a[0], a[1], -bb)
        if a[1] != 0:
            if p[0] < q[0]:
                lo, hi = p[0], q[0]
            else:
                lo, hi = q[0], p[0]
        else:
            if p[1] < q[1]:
                lo, hi = p[1], q[1]
            else:
                lo, hi = q[1], p[1]
        out.append((key, lo, hi))
    return out


def _ckeys_of(cell):
    """Per-entry canonical line keys (λ158 l.251-254 VERBATIM)."""
    return [_canon_key_nc(a[0], a[1], -bb) for (a, bb) in cell["cons"]]


def _shared_segment(eA, eB):
    """GA3 (λ158 l.257-265 VERBATIM; the _lt calls carry the caller's
    site-line tag)."""
    for (ka, la, ha) in eA:
        for (kb, lb, hb) in eB:
            if ka != kb:                          # uncounted data ==
                continue
            if _lt(la, hb) and _lt(lb, ha):
                return ka
    return None


def _pair_record(ka, key2walls, gammas, flats_by_wall):
    """Census record for a shared line (λ158 l.268-274 VERBATIM)."""
    ws = key2walls[ka]
    return {"walls": list(ws),
            "gammas": [str(gammas[w]) for w in ws],
            "flats": {str(w): sorted(flats_by_wall.get(w, []))
                      for w in ws}}


def glue_instr(cells, ctx, wrap, cut=False):
    """GA1-GA8 (λ158 glue_cells l.277-483) VERBATIM + the class
    counters.  cut=False: the uncut instrumented run (must byte-match
    the imported machinery's counts).  cut=True: the DECLARED
    repeat-attempt memo cut (skeleton §5.4) — a memo hit records NO
    attempt, NO window, NO ops (the frozen census semantics belong to
    the uncut run; the cut's census co-reports n_memo_hits).
    Returns (glued, census, counts, taxonomy)."""
    n_walls = ctx["n_walls"]
    wall_keys = ctx["wall_keys"]
    box_keys = ctx["box_keys"]
    key2walls = ctx["key2walls"]
    gammas = ctx["gammas"]
    flats_by_wall = ctx["flats_by_wall"]

    site_reset()
    if wrap:
        cnt_reset()
    copied = {k: 0 for k in CL4}
    WINLOG.clear()
    SITE_LINES.clear()
    _sl("ga8_scan")
    memo = {} if cut else None
    memo_hits = [0]

    def _wopen():
        return dict(cnt_snap()) if wrap else None

    def _wclose(tag, meta, pre):
        if wrap:
            cur = cnt_snap()
            ops = {k: cur[k] - pre[k] for k in CL4}
            for k in CL4:
                copied[k] += ops[k]
            WINLOG.append(dict(tag=tag, ops=ops, cls="probe", **meta))
        else:
            WINLOG.append(dict(tag=tag, ops=None, cls="probe", **meta))

    # ---- GA1 + GA2 (copied sub-windows, per-line recorded)
    live = []

    def _build(c, members):
        d = {"cons": c["cons"], "combo": c["combo"],
             "term": c["term"], "members": members}
        if "poly" in c:
            d["poly"] = c["poly"]
        else:
            pre = _wopen()
            d["poly"] = cell_vertices(d)
            _wclose("L1_BPOLY", {"cell": members[0],
                                 "success": False, "members": None}, pre)
        pre = _wopen()
        d["edges"] = _edges_of(d)
        _wclose("L2_BEDGES", {"cell": members[0],
                              "success": False, "members": None}, pre)
        pre = _wopen()
        d["ckeys"] = _ckeys_of(d)
        _wclose("L3_BCKEYS", {"cell": members[0],
                              "success": False, "members": None}, pre)
        return d

    for i, c in enumerate(cells):
        live.append(_build(c, (i,)))
    # structural layout asserts (uncounted data ==): canonical layout
    for d in live:
        assert len(d["cons"]) == n_walls + 4, "cons layout"
        assert d["ckeys"][:n_walls] == wall_keys, "cons wall layout"
        assert d["ckeys"][n_walls:] == box_keys, "cons box layout"
    # ---- GA8 census on the ORIGINAL subdivision
    # (census shape: λ158's EXACT 8 keys — the frozen record byte-match
    # is an F1 clause; the memo-hit counter lives OUTSIDE it)
    census = {"n_adj_pairs": 0, "n_equalterm_pairs": 0,
              "equalterm_pairs": [], "n_merge_attempts": 0,
              "n_merges_done": 0, "n_merges_blocked": 0,
              "merge_records": []}
    _sl("ga8_scan")
    for i in range(len(live)):
        for j in range(i + 1, len(live)):
            ka = _shared_segment(live[i]["edges"], live[j]["edges"])
            if ka is None:
                continue
            census["n_adj_pairs"] += 1
            if live[i]["term"] == live[j]["term"]:      # uncounted data
                census["n_equalterm_pairs"] += 1
                rec = _pair_record(ka, key2walls, gammas, flats_by_wall)
                rec["cells"] = [i, j]
                census["equalterm_pairs"].append(rec)

    # ---- GA5 the merge (λ158 l.369-422 VERBATIM + the L4 window record)
    def _try_merge(A, B, ka, ptag):
        assert ka in key2walls, "GA3: shared line carries no wall"
        assert ka not in box_keys, \
            "shared line is a box line (impossible)"
        assert A["term"] == B["term"], "F3-i: unequal-term merge"
        entA = list(zip(A["cons"], A["ckeys"]))
        entB = list(zip(B["cons"], B["ckeys"]))
        # the last 4 entries of any live region are always the box
        assert A["ckeys"][-4:] == box_keys, "GA5: A box tail"
        assert B["ckeys"][-4:] == box_keys, "GA5: B box tail"
        bbyk = {}
        for (e, k) in entB:
            bbyk.setdefault(k, []).append(e)
        # agreement off the shared line (the frozen GA5 assertion)
        for (e, k) in entA:
            if k == ka:
                continue
            for e2 in bbyk.get(k, ()):
                assert e == e2, \
                    "adjacent cells disagree off the shared line"
        # candidate: the COMMON off-line entries in A's stored order
        setB = set(entB)
        cand = [e for (e, k) in entA if k != ka and (e, k) in setB]
        # F3-iii: no dropped BOX entry
        setA = set(entA)
        for (e, k) in entA:
            if k != ka and (e, k) not in setB:
                assert k not in box_keys, "F3-iii: dropped box entry"
        for (e, k) in entB:
            if k != ka and (e, k) not in setA:
                assert k not in box_keys, "F3-iii: dropped box entry"
        candcell = {"cons": cand, "term": A["term"]}
        pre = _wopen()
        candcell["poly"] = cell_vertices(candcell)
        _wclose("L4_CANDPOLY", {"pair": (A["members"], B["members"]),
                                "success": False, "members": None}, pre)
        widx = len(WINLOG) - 1
        # (i) A ∪ B ⊆ candidate
        _sl(ptag + "_contain")
        for v in A["poly"] + B["poly"]:
            if not _satisfies(cand, v):
                return None, widx
        # (ii) area equality (A, B interior-disjoint)
        _sl(ptag + "_area")
        aA = _area2(A["poly"])
        aB = _area2(B["poly"])
        _sinc("add")
        if _area2(candcell["poly"]) != aA + aB:        # uncounted !=
            return None, widx
        candcell["combo"] = tuple(sorted(A["members"] + B["members"]))
        candcell["members"] = A["members"] + B["members"]
        WINLOG[widx]["success"] = True
        WINLOG[widx]["members"] = candcell["members"]
        return candcell, widx

    def _finalize(M):
        pre = _wopen()
        M["edges"] = _edges_of(M)
        _wclose("L5A_FEDGES", {"cell": None,
                               "success": False, "members": M["members"]},
                pre)
        pre = _wopen()
        M["ckeys"] = _ckeys_of(M)
        _wclose("L5B_FCKEYS", {"cell": None,
                               "success": False, "members": M["members"]},
                pre)
        return M

    # ---- GA6 the deterministic loop (λ158 l.431-465 VERBATIM + memo)
    changed = True
    while changed:
        changed = False
        i = 0
        while i < len(live):
            j = i + 1
            while j < len(live):
                A = live[i]
                B = live[j]
                _sl("ga6_scan")
                ka = _shared_segment(A["edges"], B["edges"])
                if ka is None or A["term"] != B["term"]:
                    j += 1
                    continue
                if cut and (A["members"], B["members"], ka) in memo:
                    memo_hits[0] += 1
                    j += 1
                    continue
                census["n_merge_attempts"] += 1
                M, _w = _try_merge(A, B, ka, "ga5")
                rec = _pair_record(ka, key2walls, gammas, flats_by_wall)
                if M is None:
                    if cut:
                        memo[(A["members"], B["members"], ka)] = True
                    census["n_merges_blocked"] += 1
                    rec["blocked"] = True
                    rec["members"] = list(A["members"] + B["members"])
                    census["merge_records"].append(rec)
                    j += 1
                    continue
                census["n_merges_done"] += 1
                rec["blocked"] = False
                rec["members"] = list(M["members"])
                gams = [F(g) for g in rec["gammas"]]
                rec["zero_hinge"] = any(g == 0 for g in gams)
                rec["flat_cancel"] = all(g != 0 for g in gams)
                census["merge_records"].append(rec)
                live[i] = _finalize(M)
                del live[j]
                changed = True
            i += 1
    # ---- GLUE-FP fixpoint gate: no valid equal-term merge remains
    for i in range(len(live)):
        for j in range(i + 1, len(live)):
            A = live[i]
            B = live[j]
            _sl("fp_scan")
            ka = _shared_segment(A["edges"], B["edges"])
            if ka is None or A["term"] != B["term"]:
                continue
            if cut and (A["members"], B["members"], ka) in memo:
                memo_hits[0] += 1
                continue          # the memoized result is provably None
            census["n_merge_attempts"] += 1
            M, _w = _try_merge(A, B, ka, "fp")
            if cut and M is None:
                memo[(A["members"], B["members"], ka)] = True
            assert M is None, "GLUE-FP violated: a valid merge remains"
    census["n_glued_cells"] = len(live)
    counts = {"site": site_snap(),
              "cnt": cnt_snap() if wrap else None,
              "copied": dict(copied)}
    # ---- the destiny resolution (the frozen §5.3 class rules)
    for w in WINLOG:
        w["cls"] = "probe"
    l1 = {w["cell"]: w for w in WINLOG if w["tag"] == "L1_BPOLY"}
    l4 = {w["members"]: w for w in WINLOG
          if w["tag"] == "L4_CANDPOLY" and w["success"]}
    n_output_windows = 0
    for d in live:
        m = d["members"]
        if len(m) == 1:
            w = l1.get(m[0])
            if w is not None:
                w["cls"] = "output"
                n_output_windows += 1
        else:
            w = l4.get(m)
            if w is not None:
                w["cls"] = "output"
                n_output_windows += 1
    # ---- the class sums (wrap runs carry the ops)
    cls_tot = {c: {k: 0 for k in CL4}
               for c in ("new", "output", "probe")}
    for tag, dd in SITE_LINES.items():
        for k in CL4:
            cls_tot["new"][k] += dd[k]
    for w in WINLOG:
        if w["ops"] is not None:
            for k in CL4:
                cls_tot[w["cls"]][k] += w["ops"][k]
    # ---- the exhaustive-decomposition gate (F1 clause 5, KILL-grade)
    if wrap:
        for k in CL4:
            _n = cls_tot["new"][k]
            _o = cls_tot["output"][k]
            _p = cls_tot["probe"][k]
            assert _n + _o + _p == counts["cnt"][k], \
                f"class-sum identity broken ({k})"
            assert _n == counts["site"][k], \
                f"new == site broken ({k})"
            assert _o + _p == counts["copied"][k], \
                f"output+probe == copied broken ({k})"
            assert counts["site"][k] == \
                counts["cnt"][k] - counts["copied"][k], \
                f"F2 site == cnt - copied broken ({k})"
    # ---- the per-line class table (tag:cls keyed — mixed lines split)
    line_tab2 = {}
    for w in WINLOG:
        e = line_tab2.setdefault(
            w["tag"] + ":" + w["cls"],
            {"n_windows": 0, "ops": {k: 0 for k in CL4}})
        e["n_windows"] += 1
        if w["ops"] is not None:
            for k in CL4:
                e["ops"][k] += w["ops"][k]
    glued = [{"cons": d["cons"], "combo": d["combo"], "term": d["term"],
              "poly": d["poly"], "members": d["members"]} for d in live]
    taxonomy = {"cls_tot": cls_tot,
                "site_lines": {t: dict(d) for t, d in SITE_LINES.items()},
                "lines_cls": {t: e for t, e in line_tab2.items()},
                "n_windows": len(WINLOG),
                "n_output_windows": n_output_windows,
                "n_memo_hits": memo_hits[0]}
    return glued, census, counts, taxonomy


# =====================================================================
# per-net processing
# =====================================================================
def _glued_key(cells):
    """JSON-comparable projection of a glued product (plain values)."""
    return [{"cons": [tuple(c0) for c0 in c["cons"]],
             "combo": tuple(c["combo"]),
             "term": (tuple(c["term"][0]), c["term"][1]),
             "poly": [tuple(p) for p in c["poly"]],
             "members": tuple(c["members"])} for c in cells]


def _cls_json(tax):
    """JSON-safe class summary."""
    return {"new": sum(tax["cls_tot"]["new"].values()),
            "output": sum(tax["cls_tot"]["output"].values()),
            "probe": sum(tax["cls_tot"]["probe"].values()),
            "per_class": {c: dict(tax["cls_tot"][c])
                          for c in ("new", "output", "probe")},
            "site_lines": {t: sum(d.values())
                           for t, d in tax["site_lines"].items()},
            "lines_cls": {t: {"n_windows": e["n_windows"],
                              "ops": sum(e["ops"].values())}
                          for t, e in tax["lines_cls"].items()},
            "n_output_windows": tax["n_output_windows"]}


def process_net(k):
    nid = "rand%02d" % k
    t_net0 = time.time()
    net = fc1.random_net(k)[0]
    rep = reps.build(net)
    M = rep["M"]
    walls = [tuple(F(v) for v in w) for w in rep["region"]["walls"]]
    rec112 = R112[nid]
    srec = build_stream(nid, rec112, walls, M)      # R1 anchors inside
    st = parse_stream(srec["s"])                    # D1
    assert st["walls"] == walls
    assert st["aff"] == [F(s) for s in rec112["coeffs"]["affine"]]
    assert st["hinges"] == [F(s) for s in rec112["coeffs"]["hinges"]]
    assert str(M) == str(st["M"])
    r158 = R158[nid]
    r171 = R171[nid]
    # ---- G0 sweep (uncounted control, the λ158 preamble)
    gens0, gp0 = reconstruct_gens(st)
    fstr0 = make_f_stream(st, gens0)
    for i in range(9):
        for j in range(9):
            px = st["M"] * F(i - 4, 4)
            py = st["M"] * F(j - 4, 4)
            assert fstr0(px, py) == reps.net_eval(net, (px, py)), "G0"
    gen_battery(st, gens0, gp0)
    # ---- convention-B input: cells135 (battery context; ENUM_GUARD
    #      recorded — OUTSIDE every counted pipeline)
    g0 = ENUM_GUARD["cells_of_calls"]
    struct135, gens135, fstr135, n_combos = derive_structure(st)
    battery_cells_calls = ENUM_GUARD["cells_of_calls"] - g0
    cells135 = struct135["cells"]
    n135 = len(cells135)
    assert n135 == rec112["n_cells_dimS"], "R4"
    ctx = make_ctx(st)
    l158.CTX_PLAIN = ctx            # composite_skip's frozen context
    # ---- convention-A: the frozen composite, plain + CF (uncut refs)
    ga = ENUM_GUARD["cells_of_calls"]
    compP = composite_skip(st, wrap=False)
    assert ENUM_GUARD["cells_of_calls"] == ga, \
        "F3: enumeration fired inside the composite (plain)"
    compC = composite_skip(st, wrap=True)
    assert ENUM_GUARD["cells_of_calls"] == ga, \
        "F3: enumeration fired inside the composite (CF)"
    # control: all six phase totals byte-equal the frozen λ158 columns
    # (machinery-necessity re-execution, NEVER a new measurement)
    for p in PHASES:
        assert _tot(compC["phases"][p]["cnt"]) \
            == r158["composite"]["phases"][p], f"R-158 control: {p}"
    assert compC["phases"]["composite_skip_total"] \
        == r158["composite"]["total"], "R-158 control: total"
    # F1 clauses 1+2 (convention-A):
    gA = compC["phases"]["glue"]
    glue_frozen = r171["phases_measured"]["glue"]
    assert _tot(gA["cnt"]) == glue_frozen \
        == r158["composite"]["phases"]["glue"], \
        f"F1: glue total {nid}"
    assert _tot(gA["site"]) == r158["composite"]["site_glue_new"], \
        f"F1: site total {nid}"
    # ---- MY instrumented convention-A runs
    walkedP = compP["walked"]
    walkedC = compC["walked"]
    gluedA_p, cenA_p, cA_p, taxA_p = glue_instr(walkedP, ctx, wrap=False)
    gluedA_c, cenA_c, cA_c, taxA_c = glue_instr(walkedC, ctx, wrap=True)
    # instrument faithfulness vs the frozen machinery's own counters
    for kk in CL4:
        assert cA_c["site"][kk] == gA["site"][kk] == \
            gA["cnt"][kk] - gA["copied"][kk], \
            f"F2/instr: glue site {kk} {nid}"
        assert cA_c["cnt"][kk] == gA["cnt"][kk], \
            f"instr: glue cnt {kk} {nid}"
        assert cA_c["copied"][kk] == gA["copied"][kk], \
            f"instr: glue copied {kk} {nid}"
        assert cA_p["site"][kk] == cA_c["site"][kk], \
            f"F2: glue site plain-vs-CF {kk} {nid}"
    # census agreement plain vs CF (the λ158 four fields)
    for fld in ("n_adj_pairs", "n_equalterm_pairs", "n_merges_done",
                "n_merges_blocked", "n_glued_cells"):
        assert cenA_c[fld] == cenA_p[fld], f"census drift {fld} {nid}"
    # product identity (F1 clause 7): my product == the composite's own
    assert len(gluedA_p) == len(compP["glued"]) == len(gluedA_c), \
        f"PI: n_glued {nid}"
    for mine, ref in zip(gluedA_p, compP["glued"]):
        assert mine["combo"] == ref["combo"], "PI: combo"
        assert mine["cons"] == ref["cons"], "PI: cons"
        assert mine["term"] == ref["term"], "PI: term"
        assert mine["poly"] == ref["poly"], "PI: poly"
        assert mine["members"] == ref["members"], "PI: members"
    for minec, ref in zip(gluedA_c, compP["glued"]):
        assert uncf(minec["cons"]) == ref["cons"], "PI: CF cons"
        assert uncf(minec["term"]) == ref["term"], "PI: CF term"
        assert [tuple(p) for p in uncf(minec["poly"])] \
            == [tuple(p) for p in ref["poly"]], "PI: CF poly"
        assert minec["members"] == ref["members"], "PI: CF members"
    gb = ENUM_GUARD["cells_of_calls"]
    my_struct = build_structure(
        [{"cons": c["cons"], "combo": c["combo"], "term": c["term"]}
         for c in gluedA_p], M)
    assert ENUM_GUARD["cells_of_calls"] == gb, "build_structure enumerated"
    divSA = struct_divergences(my_struct, compP["struct"])
    assert not divSA, f"PI: struct divergences {nid}: {divSA}"
    assert my_struct == compP["struct"], f"PI: struct equality {nid}"
    # ---- the DECLARED cut (convention-A): repeat-attempt memo
    gluedCut_p, cenCut_p, cCut_p, taxCut_p = glue_instr(
        walkedP, ctx, wrap=False, cut=True)
    gluedCut_c, cenCut_c, cCut_c, taxCut_c = glue_instr(
        walkedC, ctx, wrap=True, cut=True)
    # the bar's clause 2: product identity under the cut, 28/28
    assert _glued_key(gluedCut_p) == _glued_key(gluedA_p), \
        f"CUT PI: plain product {nid}"
    for minec, ref in zip(gluedCut_c, gluedA_c):
        assert uncf(minec["cons"]) == uncf(ref["cons"]), "CUT PI: cons"
        assert uncf(minec["term"]) == uncf(ref["term"]), "CUT PI: term"
    my_struct_cut = build_structure(
        [{"cons": c["cons"], "combo": c["combo"], "term": c["term"]}
         for c in gluedCut_p], M)
    assert struct_divergences(my_struct_cut, compP["struct"]) == [], \
        f"CUT PI: struct divergences {nid}"
    assert my_struct_cut == compP["struct"], f"CUT PI: struct {nid}"
    assert ENUM_GUARD["cells_of_calls"] == gb, "cut build enumerated"
    # the cut's savings (exact; per class + per counter family)
    sav_cnt = {kk: cA_c["cnt"][kk] - cCut_c["cnt"][kk] for kk in CL4}
    sav_site = {kk: cA_c["site"][kk] - cCut_c["site"][kk] for kk in CL4}
    sav_copied = {kk: cA_c["copied"][kk] - cCut_c["copied"][kk]
                  for kk in CL4}
    assert all(v >= 0 for v in list(sav_cnt.values())
               + list(sav_site.values())
               + list(sav_copied.values())), f"cut savings negative {nid}"
    # ---- convention-B: the imported UNcut reference + my instrumented
    cellsB = [{"cons": c["cons"], "combo": c["combo"],
               "term": c["term"]} for c in cells135]
    cellsBcf = [{"cons": cfify(c["cons"]), "combo": c["combo"],
                 "term": cfify(c["term"])} for c in cellsB]
    gBp_ref, cenB_ref, cBp_ref = glue_cells_frozen(cellsB, ctx, wrap=False)
    gBc_ref, cenBc_ref, cBc_ref = glue_cells_frozen(cellsBcf, ctx,
                                                    wrap=True)
    gluedB_p, cenB_p, cB_p, taxB_p = glue_instr(cellsB, ctx, wrap=False)
    gluedB_c, cenB_c, cB_c, taxB_c = glue_instr(cellsBcf, ctx, wrap=True)
    for kk in CL4:
        assert cB_c["site"][kk] == cBc_ref["site"][kk] == \
            cBc_ref["cnt"][kk] - cBc_ref["copied"][kk], \
            f"F2/instr-B: site {kk} {nid}"
        assert cB_c["cnt"][kk] == cBc_ref["cnt"][kk], \
            f"instr-B: cnt {kk} {nid}"
        assert cB_c["copied"][kk] == cBc_ref["copied"][kk], \
            f"instr-B: copied {kk} {nid}"
        assert cB_p["site"][kk] == cB_c["site"][kk], \
            f"F2-B: site plain-vs-CF {kk} {nid}"
    assert _glued_key(gluedB_p) == _glued_key(gBp_ref), \
        f"instr-B: plain product {nid}"
    # census byte-match the frozen record census (F1 clause 6)
    cenB_json = json.loads(json.dumps(cenB_p, sort_keys=True))
    assert cenB_json == r158["census"], f"F1: census byte-match {nid}"
    # the λ158 F1 gate (f) leg: the conv-B product == the composite
    my_structB = build_structure(
        [{"cons": c["cons"], "combo": c["combo"], "term": c["term"]}
         for c in gluedB_p], M)
    assert struct_divergences(my_structB, compP["struct"]) == [], \
        f"PI-B: struct divergences {nid}"
    assert my_structB == compP["struct"], f"PI-B: struct equality {nid}"
    assert ENUM_GUARD["cells_of_calls"] == gb, "B build enumerated"
    # convention-B totals vs the frozen record column
    assert _tot(cB_c["cnt"]) == r158["glue_ops"]["total"], \
        f"F1-B: total {nid}"
    assert _tot(cB_c["site"]) == r158["glue_ops"]["site_new"], \
        f"F1-B: site_new {nid}"
    assert _tot(cB_c["copied"]) == r158["glue_ops"]["copied"], \
        f"F1-B: copied {nid}"
    # ---- the class table + the bars (exact integers/Fractions)
    A_total = _tot(cA_c["cnt"])
    A_new = sum(taxA_c["cls_tot"]["new"].values())
    A_out = sum(taxA_c["cls_tot"]["output"].values())
    A_probe = sum(taxA_c["cls_tot"]["probe"].values())
    B_total = _tot(cB_c["cnt"])
    B_new = sum(taxB_c["cls_tot"]["new"].values())
    B_out = sum(taxB_c["cls_tot"]["output"].values())
    B_probe = sum(taxB_c["cls_tot"]["probe"].values())
    assert A_new + A_out + A_probe == A_total, "A class-sum total"
    assert B_new + B_out + B_probe == B_total, "B class-sum total"
    rec = {
        "net": nid, "k": k, "n_walls": len(st["walls"]),
        "n_walked": len(walkedP), "n_cells135": n135,
        "n_glued": len(gluedA_p),
        "convA": {
            "glue_total": A_total, "site_new": _tot(cA_c["site"]),
            "copied": _tot(cA_c["copied"]),
            "classes": {"new": A_new, "output": A_out, "probe": A_probe},
            "shares_exact": {"new": str(F(A_new, A_total)),
                             "output": str(F(A_out, A_total)),
                             "probe": str(F(A_probe, A_total))},
            "probe_ge_half": 2 * A_probe >= A_total,
            "output_ge_half": 2 * A_out >= A_total,
            "taxonomy": _cls_json(taxA_c),
            "census": {"n_adj_pairs": cenA_p["n_adj_pairs"],
                       "n_equalterm_pairs":
                           cenA_p["n_equalterm_pairs"],
                       "n_merge_attempts": cenA_p["n_merge_attempts"],
                       "n_merges_done": cenA_p["n_merges_done"],
                       "n_merges_blocked": cenA_p["n_merges_blocked"],
                       "n_glued_cells": cenA_p["n_glued_cells"]},
            "f1_glue_match_171": _tot(gA["cnt"]) == glue_frozen,
        },
        "convB": {
            "glue_total": B_total, "site_new": _tot(cB_c["site"]),
            "copied": _tot(cB_c["copied"]),
            "classes": {"new": B_new, "output": B_out, "probe": B_probe},
            "shares_exact": {"new": str(F(B_new, B_total)),
                             "output": str(F(B_out, B_total)),
                             "probe": str(F(B_probe, B_total))},
            "probe_ge_half": 2 * B_probe >= B_total,
            "output_ge_half": 2 * B_out >= B_total,
            "taxonomy": _cls_json(taxB_c),
            "frozen_ops_match": (
                _tot(cB_c["cnt"]) == r158["glue_ops"]["total"]
                and _tot(cB_c["site"]) == r158["glue_ops"]["site_new"]
                and _tot(cB_c["copied"]) == r158["glue_ops"]["copied"]),
            "census_byte_match": True,
        },
        "cut": {
            "applied": True,
            "memo_hits": taxCut_c["n_memo_hits"],
            "attempts_uncut": cenA_c["n_merge_attempts"],
            "attempts_fresh": cenCut_c["n_merge_attempts"],
            "savings_cnt": sav_cnt, "savings_cnt_tot": sum(sav_cnt.values()),
            "savings_site": sav_site, "savings_site_tot":
                sum(sav_site.values()),
            "savings_copied": sav_copied,
            "savings_copied_tot": sum(sav_copied.values()),
            "cut_total": _tot(cCut_c["cnt"]),
            "product_identity": True,
            "struct_identity": True,
        },
        "floor": {
            "new_glue_floor": A_total - A_probe,
            "memo_cut_floor": _tot(cCut_c["cnt"]),
            "probe_share_floor_exact": str(F(A_total - A_probe,
                                             A_total)),
        },
        "guards": {"battery_cells_of_calls": battery_cells_calls,
                   "enum_guard_clean": True},
        "times_sec": {"total": time.time() - t_net0},
    }
    return rec


def main():
    nets = [2, 14] if SMOKE else PRIMARY
    records = []
    for k in nets:
        print("[λ175] processing rand%02d ..." % k, flush=True)
        t0 = time.time()
        rec = process_net(k)
        records.append(rec)
        ca = rec["convA"]
        print("    A: total=%d new=%d out=%d probe=%d probe>=1/2:%s "
              "| B: total=%d probe=%d | cut saved=%d hits=%d"
              % (ca["glue_total"], ca["classes"]["new"],
                 ca["classes"]["output"], ca["classes"]["probe"],
                 ca["probe_ge_half"], rec["convB"]["glue_total"],
                 rec["convB"]["classes"]["probe"],
                 rec["cut"]["savings_cnt_tot"], rec["cut"]["memo_hits"]),
              flush=True)
    # ---- the bars (exact; conv-A PRIMARY, conv-B co-reported)
    n = len(records)
    probe_count = sum(1 for r in records if r["convA"]["probe_ge_half"])
    output_count = sum(1 for r in records
                       if r["convA"]["output_ge_half"])
    probe_count_B = sum(1 for r in records
                        if r["convB"]["probe_ge_half"])
    output_count_B = sum(1 for r in records
                          if r["convB"]["output_ge_half"])
    cut_pi_all = all(r["cut"]["product_identity"]
                     and r["cut"]["struct_identity"] for r in records)
    bar_reducible_c1 = probe_count >= 20
    bar_reducible = bar_reducible_c1 and cut_pi_all
    bar_intrinsic = output_count >= 20
    A_tot_cohort = sum(r["convA"]["glue_total"] for r in records)
    A_new_cohort = sum(r["convA"]["classes"]["new"] for r in records)
    A_out_cohort = sum(r["convA"]["classes"]["output"] for r in records)
    A_probe_cohort = sum(r["convA"]["classes"]["probe"]
                         for r in records)
    B_tot_cohort = sum(r["convB"]["glue_total"] for r in records)
    B_probe_cohort = sum(r["convB"]["classes"]["probe"] for r in records)
    B_out_cohort = sum(r["convB"]["classes"]["output"] for r in records)
    sav_cohort = sum(r["cut"]["savings_cnt_tot"] for r in records)
    agg = {
        "n_nets": n,
        "bars": {
            "BAR_GLUE_REDUCIBLE": {
                "clause1_probe_ge_half_count": probe_count,
                "clause1_threshold": ">= 20/28",
                "clause1_fires": bar_reducible_c1,
                "clause2_cut_product_identity":
                    "28/28 (all nets where applied)"
                    if cut_pi_all else "FAILED",
                "clause2_fires": cut_pi_all,
                "fires": bar_reducible,
            },
            "BAR_GLUE_INTRINSIC": {
                "output_ge_half_count": output_count,
                "threshold": ">= 20/28",
                "fires": bar_intrinsic,
            },
            "graded_middle": bool(
                not bar_reducible and not bar_intrinsic),
        },
        "cohort_taxonomy": {
            "convA_probe_count": probe_count,
            "convA_output_count": output_count,
            "convB_probe_count": probe_count_B,
            "convB_output_count": output_count_B,
        },
        "cohort_sums": {
            "convA": {"total": A_tot_cohort, "new": A_new_cohort,
                      "output": A_out_cohort, "probe": A_probe_cohort,
                      "probe_share_exact":
                          str(F(A_probe_cohort, A_tot_cohort)),
                      "output_share_exact":
                          str(F(A_out_cohort, A_tot_cohort)),
                      "new_share_exact":
                          str(F(A_new_cohort, A_tot_cohort))},
            "convB": {"total": B_tot_cohort, "probe": B_probe_cohort,
                      "output": B_out_cohort,
                      "probe_share_exact":
                          str(F(B_probe_cohort, B_tot_cohort)),
                      "output_share_exact":
                          str(F(B_out_cohort, B_tot_cohort))},
            "cut_savings_total": sav_cohort,
            "cut_savings_share_exact":
                str(F(sav_cohort, A_tot_cohort)),
            "new_glue_floor_cohort": A_tot_cohort - A_probe_cohort,
        },
        "f1_reconciliation": "28/28 CLEAN"
        if all(r["convA"]["f1_glue_match_171"]
               and r["convB"]["frozen_ops_match"] for r in records)
        else "FAILED",
    }
    fn = os.path.join(HERE, "results-l175-smoke.json" if SMOKE
                      else "results-l175.json")
    tmp = fn + ".tmp"
    with open(tmp, "w") as fh:
        json.dump({"probe": "lambda175-glue-anatomy", "unit": 191,
                   "date": "2026-11-23", "smoke": SMOKE,
                   "prereg_commit": PREREG_COMMIT,
                   "l0": L0, "aggregate": agg, "records": records},
                  fh, indent=1, sort_keys=True)
        fh.write("\n")
    os.replace(tmp, fn)
    print("[λ175] aggregate:", json.dumps(agg, sort_keys=True), flush=True)
    print("[λ175] written:", fn, flush=True)


if __name__ == "__main__":
    main()
