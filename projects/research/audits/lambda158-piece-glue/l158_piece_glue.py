#!/usr/bin/env python3
"""λ158 (unit 174) — H024 PIECE-LEVEL VARIANT: glue equal-term CELLS in
the λ135-derived location structure over the SAME region representation —
the compile-PRODUCT granularity attack on λ135's registered 1.21×
per-query gap.

PREREGISTRATION: report.md in this directory, frozen at commit 48ef5e8
BEFORE this implementation existed.  The object + operationalization
(§1: equal-term = identical canonical term triple; adjacent = shared
boundary segment of positive length; merge only when the union is a
single convex H-polygon in the λ115 impl-A convention), the bars
(§2: BAR-GLUE-RECOVERS R1 ≥ 20/28 glued_mean ≤ frozen S mean /
R2 ≥ 20/28 narrowing ν ≥ 1/2, both with product-identity clean;
BAR-GLUE-NOGAIN structural arm census 0 on 28/28 / cost arm ≥ 20/28
glued_mean ≥ 49/50·S′; graded middle pre-committed), the composite
branch (§2.2: glued product compiled by λ157's walk, non-gating),
falsifiers F1/F2/F3, the glue algorithm GA1–GA8 (§4), the verification
battery (§7), and the op convention are all frozen there.  This file
implements exactly that prereg.

MACHINERY PROVENANCE: the frozen λ157 module is IMPORTED (pinned,
prereg §4.2 — import side effects read first-hand: main-guarded at
l.2206; module-level execution read-only; sha asserted at load):
  - derive_structure / build_stream / parse_stream / reconstruct_gens /
    make_f_stream / walk_cells / derive_pieces / verify_cells /
    _counted_fstr / gen_battery: the copied λ135/λ157 machinery, used
    VERBATIM.
  - cell_vertices / build_structure / eval_S / eval_D / make_queries /
    rederive_cells / box_cons: the copied λ115 machinery (the λ135-dated
    merge-fix included).
  - CF / cfify / uncf / OPS / CNT / SITE + resets/snaps / mean_frac /
    struct_divergences / uncf_struct / _tot / ENUM_GUARD: the frozen
    op-accounting instruments.
  - run_fc1.py loaded transitively at the λ157 import (main-guard
    l.595, re-verified).  probe_pair87.py NEVER imported (declared at
    the skeleton; no meet-search anywhere in this lane).

NEW CODE (this lane): GA1–GA8 glue (adjacency, equal-term grouping,
exact convex-union merge with the area+containment validity check,
deterministic merge loop + GLUE-FP gate), the census, the composite
pipeline (λ157 derive_skip with the dated declared glue insertion),
the per-query glued columns + batteries (GLUE-COV, refinement
consistency, red/green), the ADJ mechanism battery, the bars.

EXACTNESS: exact Fractions everywhere in values, structures, and bar
comparisons; zero floating arithmetic in any decision path (F1).  The
NEW glue sites (adjacency interval overlaps, containment checks, shoelace
areas) carry SITE counters mirroring the CF arithmetic counter exactly
(F2); the COPIED-convention shares (cell_vertices, the GA2 edge-matching
and canonicalization) are CF-only, identified by counted sub-windows
(the λ157 _counted_fstr pattern).  Canonical line keys and equal-term
determination are data lookups on stored values (uncounted, the CF.__eq__
convention).  No rational sort anywhere in new code (all orderings
structural).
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
L157PATH = os.path.join(R, "audits", "lambda157-derive-skip",
                        "l157_derive_skip.py")
L157JSON = os.path.join(R, "audits", "lambda157-derive-skip",
                        "results-l157.json")

SMOKE = ("smoke" in sys.argv)
PRIMARY = [2, 3, 5, 6, 15, 22, 23, 27, 30, 7, 8, 9, 10, 11, 12, 14,
           16, 17, 18, 19, 20, 21, 24, 26, 29, 1, 4, 25]          # exp-038

PINS = {
    "l157_module":
        "41ba22c0cb66cc003b52a0022f3bcc288b37ccdf17df21ddeef5cda53b393f38",
    "results-l157.json":
        "da0f042cf2714abef59c68b6aee03b7f52d25c1e397f7df6256303fa0bc5e651",
}


def _sha(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


assert _sha(L157PATH) == PINS["l157_module"], "λ157 module sha pin"
assert _sha(L157JSON) == PINS["results-l157.json"], "λ157 results sha pin"

_spec = importlib.util.spec_from_file_location("l157_derive_skip",
                                               L157PATH)
L157 = importlib.util.module_from_spec(_spec)
try:
    _spec.loader.exec_module(L157)
except SystemExit:
    pass

# ---- frozen instruments bound from the pinned module
fc1 = L157.fc1
reps = L157.reps
R112 = L157.R112
R115 = L157.R115
R135 = L157.R135
build_stream = L157.build_stream
parse_stream = L157.parse_stream
reconstruct_gens = L157.reconstruct_gens
make_f_stream = L157.make_f_stream
derive_structure = L157.derive_structure
walk_cells = L157.walk_cells
derive_pieces = L157.derive_pieces
verify_cells = L157.verify_cells
_counted_fstr = L157._counted_fstr
cell_vertices = L157.cell_vertices
build_structure = L157.build_structure
eval_S = L157.eval_S
eval_D = L157.eval_D
make_queries = L157.make_queries
rederive_cells = L157.rederive_cells
box_cons = L157.box_cons
mean_frac = L157.mean_frac
struct_divergences = L157.struct_divergences
uncf_struct = L157.uncf_struct
cfify = L157.cfify
uncf = L157.uncf
CF = L157.CF
OPS = L157.OPS
CNT = L157.CNT
ops_reset = L157.ops_reset
ops_snap = L157.ops_snap
cnt_reset = L157.cnt_reset
cnt_snap = L157.cnt_snap
site_reset = L157.site_reset
site_snap = L157.site_snap
SITE = L157.SITE
_tot = L157._tot
ENUM_GUARD = L157.ENUM_GUARD

with open(L157JSON) as fh:
    R157 = {r["net"]: r for r in json.load(fh)["records"]}

CTX_PLAIN = None


# =====================================================================
# NEW GLUE CODE (prereg §4 GA1–GA8)
# =====================================================================
def _lt(x, y):
    SITE["cmp"] += 1
    return x < y


def _le(x, y):
    SITE["cmp"] += 1
    return x <= y


def _gt(x, y):
    SITE["cmp"] += 1
    return x > y


def _satisfies(cons, p):
    """Inside-or-on the closed H-polygon (NEW code; site+CF dual)."""
    for (a, bb) in cons:
        t = a[0] * p[0]
        SITE["mul"] += 1
        u = a[1] * p[1]
        SITE["mul"] += 1
        t = t + u
        SITE["add"] += 1
        if not _le(t, bb):
            return False
    return True


def _area2(poly):
    """Twice the CCW shoelace area (NEW code; site+CF dual).  The
    polygon must be a CCW boundary cycle; positivity asserted."""
    n = len(poly)
    p = poly[0]
    q = poly[1]
    acc = p[0] * q[1]
    SITE["mul"] += 1
    t = p[1] * q[0]
    SITE["mul"] += 1
    acc = acc - t
    SITE["add"] += 1
    for i in range(1, n):
        p = poly[i]
        q = poly[(i + 1) % n]
        t = p[0] * q[1]
        SITE["mul"] += 1
        acc = acc + t
        SITE["add"] += 1
        t = p[1] * q[0]
        SITE["mul"] += 1
        acc = acc - t
        SITE["add"] += 1
    assert _gt(acc, 0), "non-CCW / degenerate polygon in _area2"
    return acc


def _canon_key_nc(a, b, c):
    """Sign-canonical line key, COPIED-convention (no site counters; the
    CF counter prices it inside the copied sub-window).  Key equality
    == same geometric line (covers coincident walls under either sign
    or scale)."""
    if a < 0 or (a == 0 and b < 0):
        return (-a, -b, -c)
    return (a, b, c)


def _edges_of(cell):
    """GA2 (COPIED-convention — dated variant of the λ115
    cell_edge_pieces matching loop): per polygon edge, the carrying
    constraint line's canonical key and the edge's parameter interval
    (x-extent, or y-extent on vertical lines)."""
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
    """Per-entry canonical line keys (COPIED-convention; computed in
    the same copied sub-window as the edges)."""
    return [_canon_key_nc(a[0], a[1], -bb) for (a, bb) in cell["cons"]]


def _shared_segment(eA, eB):
    """GA3: a shared boundary segment of positive length (NEW code)."""
    for (ka, la, ha) in eA:
        for (kb, lb, hb) in eB:
            if ka != kb:                          # uncounted data ==
                continue
            if _lt(la, hb) and _lt(lb, ha):
                return ka
    return None


def _pair_record(ka, key2walls, gammas, flats_by_wall):
    """Census record for a shared line (plain data; JSON-safe)."""
    ws = key2walls[ka]
    return {"walls": list(ws),
            "gammas": [str(gammas[w]) for w in ws],
            "flats": {str(w): sorted(flats_by_wall.get(w, []))
                      for w in ws}}


def glue_cells(cells, ctx, wrap):
    """GA1–GA6 + GA8: the deterministic equal-term gluing loop with the
    exact convex-union validity check, the original-subdivision census,
    and the GLUE-FP fixpoint gate.  cells: [{cons, combo, term} ...]
    (+ optional maintained 'poly'); ctx: the per-net wall/box key
    context (plain Fractions, uncounted).  wrap=False: plain product
    run with SITE counters on the new code; wrap=True: CF-wrapped cost
    run (the F2 assert compares SITE against CF minus the copied
    shares).  Returns (glued, census, counts)."""
    n_walls = ctx["n_walls"]
    wall_keys = ctx["wall_keys"]
    box_keys = ctx["box_keys"]
    key2walls = ctx["key2walls"]
    gammas = ctx["gammas"]
    flats_by_wall = ctx["flats_by_wall"]

    site_reset()
    if wrap:
        cnt_reset()
    copied = {"mul": 0, "add": 0, "cmp": 0, "div": 0}

    def _win():
        return dict(cnt_snap()) if wrap else None

    def _unwin(pre):
        if wrap:
            cur = cnt_snap()
            for k in copied:
                copied[k] += cur[k] - pre[k]

    # ---- GA1 + GA2 (copied sub-windows): polygons, edge tables,
    #      per-entry canonical keys
    live = []

    def _build(c, members):
        d = {"cons": c["cons"], "combo": c["combo"],
             "term": c["term"], "members": members}
        if "poly" in c:
            d["poly"] = c["poly"]
        else:
            pre = _win()
            d["poly"] = cell_vertices(d)
            _unwin(pre)
        pre = _win()
        d["edges"] = _edges_of(d)
        d["ckeys"] = _ckeys_of(d)
        _unwin(pre)
        return d

    for i, c in enumerate(cells):
        live.append(_build(c, (i,)))
    # structural layout asserts (uncounted data ==): canonical layout
    for d in live:
        assert len(d["cons"]) == n_walls + 4, "cons layout"
        assert d["ckeys"][:n_walls] == wall_keys, "cons wall layout"
        assert d["ckeys"][n_walls:] == box_keys, "cons box layout"
    # ---- GA8 census on the ORIGINAL subdivision
    census = {"n_adj_pairs": 0, "n_equalterm_pairs": 0,
              "equalterm_pairs": [], "n_merge_attempts": 0,
              "n_merges_done": 0, "n_merges_blocked": 0,
              "merge_records": []}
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

    # ---- GA5 the merge (validity: containment + twice-area equality)
    # DATED BRING-UP NOTE (2026-11-22, before any primary data ran): the
    # frozen GA5 candidate text ("wall w's entry with the common sign,
    # for every wall w whose line != l" + the 4 box entries) is literal
    # for ORIGINAL cells (every wall present, both sides).  Transitive
    # merges make a live region DROP entries, so a pair can be
    # asymmetric on an off-l wall line: one side spans it (entry
    # dropped), the other still carries it.  The union spans such a
    # line, so it contributes NO constraint: candidate := the COMMON
    # off-line entries, in the stored (canonical wall-then-box) order.
    # For original-cell pairs this is IDENTICAL to the frozen text.
    # Toy 1's hand-derived census (3 merges, 2 L-shaped blocks, 1 glued
    # cell) was computed under exactly this construction.  Two facts
    # keep it rigorous (both proven, both asserted below): (a) an
    # off-l DISAGREEMENT — both sides carrying the same line with
    # opposite half-planes — is geometrically impossible for
    # interior-disjoint convex regions sharing a positive-length
    # segment of l; (b) no BOX entry is ever dropped (box lines are
    # always carried by both sides).
    def _try_merge(A, B, ka):
        assert ka in key2walls, "GA3: shared line carries no wall"
        assert ka not in box_keys, \
            "shared line is a box line (impossible)"
        assert A["term"] == B["term"], "F3-i: unequal-term merge"
        entA = list(zip(A["cons"], A["ckeys"]))
        entB = list(zip(B["cons"], B["ckeys"]))
        # the last 4 entries of any live region are always the box
        # (never dropped; order preserved)          # uncounted data ==
        assert A["ckeys"][-4:] == box_keys, "GA5: A box tail"
        assert B["ckeys"][-4:] == box_keys, "GA5: B box tail"
        bbyk = {}
        for (e, k) in entB:
            bbyk.setdefault(k, []).append(e)
        # agreement off the shared line: every line key carried by BOTH
        # regions carries IDENTICAL entries incl. sign (the frozen GA5
        # assertion, layout-free; a violation is proven impossible)
        for (e, k) in entA:
            if k == ka:
                continue
            for e2 in bbyk.get(k, ()):
                assert e == e2, \
                    "adjacent cells disagree off the shared line"
        # candidate: the COMMON off-line entries in A's stored order;
        # a line carried by only one side is spanned by the union and
        # contributes no constraint
        setB = set(entB)
        cand = [e for (e, k) in entA if k != ka and (e, k) in setB]
        # F3-iii: every dropped entry is on the shared line or a WALL
        # line spanned by the union; a dropped BOX entry aborts
        setA = set(entA)
        for (e, k) in entA:
            if k != ka and (e, k) not in setB:
                assert k not in box_keys, "F3-iii: dropped box entry"
        for (e, k) in entB:
            if k != ka and (e, k) not in setA:
                assert k not in box_keys, "F3-iii: dropped box entry"
        candcell = {"cons": cand, "term": A["term"]}
        pre = _win()
        candcell["poly"] = cell_vertices(candcell)
        _unwin(pre)
        # (i) A ∪ B ⊆ candidate
        for v in A["poly"] + B["poly"]:
            if not _satisfies(cand, v):
                return None
        # (ii) area equality (A, B interior-disjoint)
        aA = _area2(A["poly"])
        aB = _area2(B["poly"])
        SITE["add"] += 1
        if _area2(candcell["poly"]) != aA + aB:          # uncounted !=
            return None
        candcell["combo"] = tuple(sorted(A["members"] + B["members"]))
        candcell["members"] = A["members"] + B["members"]
        return candcell

    def _finalize(M):
        pre = _win()
        M["edges"] = _edges_of(M)
        M["ckeys"] = _ckeys_of(M)
        _unwin(pre)
        return M

    # ---- GA6 the deterministic loop
    changed = True
    while changed:
        changed = False
        i = 0
        while i < len(live):
            j = i + 1
            while j < len(live):
                A = live[i]
                B = live[j]
                ka = _shared_segment(A["edges"], B["edges"])
                if ka is None or A["term"] != B["term"]:
                    j += 1
                    continue
                census["n_merge_attempts"] += 1
                M = _try_merge(A, B, ka)
                rec = _pair_record(ka, key2walls, gammas, flats_by_wall)
                if M is None:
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
            ka = _shared_segment(A["edges"], B["edges"])
            if ka is None or A["term"] != B["term"]:
                continue
            census["n_merge_attempts"] += 1
            M = _try_merge(A, B, ka)
            assert M is None, "GLUE-FP violated: a valid merge remains"
    census["n_glued_cells"] = len(live)
    counts = {"site": site_snap(),
              "cnt": cnt_snap() if wrap else None,
              "copied": copied if wrap else None}
    glued = [{"cons": d["cons"], "combo": d["combo"], "term": d["term"],
              "poly": d["poly"], "members": d["members"]} for d in live]
    return glued, census, counts


def make_ctx(st):
    """Per-net wall/box key context (plain Fractions, computed OUTSIDE
    any counted window — frozen stream data, uncounted)."""
    n_walls = len(st["walls"])
    wall_keys = []
    for (a, b, c) in st["walls"]:
        if a < 0 or (a == 0 and b < 0):
            wall_keys.append((-a, -b, -c))
        else:
            wall_keys.append((a, b, c))
    box = box_cons(st["M"])
    # box_cons yields (A,B,C) triples (A*x+B*y+C >= 0); the cells' cons
    # carry the equivalent pair form ((-A,-B), C) (fit_terms l.1086), whose
    # canonical key is exactly _canon_key_nc(A, B, C).
    box_keys = [_canon_key_nc(A, B, C) for (A, B, C) in box]
    key2walls = {}
    for w, k in enumerate(wall_keys):
        key2walls.setdefault(k, []).append(w)
    flats_by_wall = {}
    for e, (i, j, m, b) in enumerate(st["entries"]):
        for w in (i, j, m):
            flats_by_wall.setdefault(w, []).append(e)
    return {"n_walls": n_walls, "wall_keys": wall_keys,
            "box_keys": box_keys, "key2walls": key2walls,
            "gammas": list(st["hinges"]),
            "flats_by_wall": flats_by_wall}


def composite_skip(st, wrap=False):
    """The composite pipeline (prereg §2.2): λ157's derive_skip VERBATIM
    with ONE dated declared insertion — the GLUE phase after pieces;
    verify over the GLUED cells; assembly over the GLUED cells.  A-RIDE
    dropped (declared at the skeleton).  Returns the phase table, the
    glued structure, the glued cells, the walked cells, and the pieces
    table (for the ADJ battery)."""
    phases = {}
    if wrap:
        st = {"nid": st["nid"], "M": CF(st["M"]),
              "walls": cfify(st["walls"]), "aff": cfify(st["aff"]),
              "hinges": cfify(st["hinges"]),
              "entries": [(i, j, m, CF(b))
                          for (i, j, m, b) in st["entries"]]}
        box = cfify(box_cons(st["M"]))
    else:
        box = box_cons(st["M"])
    ctx = CTX_PLAIN            # keys are plain (uncounted data lookups)
    # -- d2_gens (copied; CF-only)
    if wrap:
        cnt_reset()
    gens, gparams = reconstruct_gens(st)
    if wrap:
        for pd in gparams:
            pd["li"] = CF(pd["li"])
            pd["lj"] = CF(pd["lj"])
            pd["kappa"] = CF(pd["kappa"])
            pd["ngi"] = tuple(CF(v) for v in pd["ngi"])
            pd["ngj"] = tuple(CF(v) for v in pd["ngj"])
            pd["ngm"] = tuple(CF(v) for v in pd["ngm"])
    phases["d2_gens"] = {"cnt": cnt_snap() if wrap else None}
    # -- walk (NEW λ157 code; site + CF dual)
    site_reset()
    if wrap:
        cnt_reset()
    walked, wmeta = walk_cells(st, box)
    ph = {"site": site_snap()}
    if wrap:
        ph["cnt"] = cnt_snap()
    phases["walk"] = ph
    # -- pieces (NEW λ157 code; site + CF dual)
    site_reset()
    if wrap:
        cnt_reset()
    pre = derive_pieces(st, gparams, walked)
    ph = {"site": site_snap()}
    if wrap:
        ph["cnt"] = cnt_snap()
    phases["pieces"] = ph
    # -- GLUE (NEW λ158 code; site + CF dual with copied shares)
    gcounts = glue_cells(walked, ctx, wrap)
    phases["glue"] = {"site": gcounts[2]["site"],
                     "cnt": gcounts[2]["cnt"],
                     "copied": gcounts[2]["copied"]}
    glued = gcounts[0]
    # -- verify over the GLUED cells (NEW λ157 code + copied fstr; the
    #    fstr shares identified exactly, the λ157 pattern)
    site_reset()
    if wrap:
        cnt_reset()
    fstr = make_f_stream(st, gens)
    fb = cnt_snap() if wrap else None
    fshr = None
    if wrap:
        fstr_w, fshr = _counted_fstr(fstr)
        n_vpts = verify_cells(fstr_w, glued)
    else:
        n_vpts = verify_cells(fstr, glued)
    ph = {"site": site_snap(), "fstr_build": fb, "fstr_share": fshr}
    if wrap:
        ph["cnt"] = cnt_snap()
    phases["verify"] = ph
    # -- assembly over the GLUED cells (copied; CF-only)
    can_cells = [{"cons": c["cons"], "combo": c["combo"],
                  "term": c["term"]} for c in glued]
    if wrap:
        cnt_reset()
    struct = build_structure(can_cells, st["M"])
    phases["assembly"] = {"cnt": cnt_snap() if wrap else None}
    # -- F2 asserts (the λ157 discipline)
    if wrap:
        for k in ("mul", "add", "cmp", "div"):
            assert phases["walk"]["site"][k] == phases["walk"]["cnt"][k], \
                "F2 composite walk disagreement (%s)" % k
            assert phases["pieces"]["site"][k] == \
                phases["pieces"]["cnt"][k], "F2 composite pieces (%s)" % k
            assert phases["glue"]["site"][k] == \
                phases["glue"]["cnt"][k] - phases["glue"]["copied"][k], \
                "F2 composite glue (%s)" % k
            assert phases["verify"]["site"][k] == \
                phases["verify"]["cnt"][k] - fb[k] - fshr[k], \
                "F2 composite verify (%s)" % k
        phases["composite_skip_total"] = sum(
            _tot(phases[p]["cnt"])
            for p in ("d2_gens", "walk", "pieces", "glue", "verify",
                      "assembly"))
    else:
        phases["composite_skip_site_total"] = sum(
            _tot(phases[p]["site"])
            for p in ("walk", "pieces", "glue", "verify"))
    return {"struct": struct, "glued": glued, "walked": walked,
            "phases": phases, "wmeta": wmeta, "pre": pre,
            "n_vpts": n_vpts}


def _piece_of(pd, combo):
    """The entry's active affine branch on a cell (integer control
    flow, uncounted; the λ157 derive_pieces selection rule)."""
    su = pd["ei"] * pd["sgi"] * (2 * combo[pd["gi"]] - 1)
    sv = pd["ej"] * pd["sgj"] * (2 * combo[pd["gj"]] - 1)
    if su < 0 and sv < 0:
        return (F(0), F(0), F(0))
    if su > 0 and sv < 0:
        return pd["pU"]
    if su < 0 and sv > 0:
        return pd["pV"]
    tm = pd["sgm"] * (2 * combo[pd["gm"]] - 1)
    if (tm > 0) == pd["dpos"]:
        return pd["pU"]
    return pd["pV"]


def _edges_of_plain(cell):
    """GA2 on plain data, uncounted (battery context)."""
    vs = cell["poly"]
    cons = cell["cons"]
    out = []
    n = len(vs)
    for t in range(n):
        p = vs[t]
        q = vs[(t + 1) % n]
        for (a, bb) in cons:
            if a[0] * p[0] + a[1] * p[1] == bb and \
                    a[0] * q[0] + a[1] * q[1] == bb:
                c = -bb
                if a[0] < 0 or (a[0] == 0 and a[1] < 0):
                    key = (-a[0], -a[1], -c)
                else:
                    key = (a[0], a[1], c)
                if a[1] != 0:
                    lo, hi = (p[0], q[0]) if p[0] < q[0] \
                        else (q[0], p[0])
                else:
                    lo, hi = (p[1], q[1]) if p[1] < q[1] \
                        else (q[1], p[1])
                out.append((key, lo, hi))
                break
    return out


def _shared_plain(eA, eB):
    for (ka, la, ha) in eA:
        for (kb, lb, hb) in eB:
            if ka == kb and la < hb and lb < ha:
                return ka
    return None


def _satisfies_plain(cons, p):
    for (a, bb) in cons:
        if a[0] * p[0] + a[1] * p[1] > bb:
            return False
    return True


def _on_boundary(cell, p):
    """p on the cell's polygon boundary (NEW, uncounted exact test;
    the polygon recomputed from cons via the copied cell_vertices)."""
    poly = cell_vertices({"cons": cell["cons"]})
    n = len(poly)
    for t in range(n):
        a = poly[t]
        b = poly[(t + 1) % n]
        cross = ((b[0] - a[0]) * (p[1] - a[1])
                 - (b[1] - a[1]) * (p[0] - a[0]))
        if cross != 0:
            continue
        if min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and \
                min(a[1], b[1]) <= p[1] <= max(a[1], b[1]):
            return True
    return False


def adj_battery(st, walked, pre, ctx):
    """ADJ (uncounted, plain context): for every adjacent pair of the
    walked subdivision, the composed term difference equals the
    coefficient-side prediction  −2·Σ_{w on line} ε_w(A)·γ_w·ℓ_w +
    Σ_e β_e·(piece_e(B) − piece_e(A));  and the pair's bit-difference is
    exactly the walls on the shared line (the arrangement fact)."""
    walls = st["walls"]
    gammas = st["hinges"]
    live = []
    for c in walked:
        d = {"cons": c["cons"], "combo": c["combo"], "term": c["term"],
             "poly": c["poly"]}
        d["edges"] = _edges_of_plain(d)
        live.append(d)
    n_checked = 0
    for i in range(len(live)):
        for j in range(i + 1, len(live)):
            ka = _shared_plain(live[i]["edges"], live[j]["edges"])
            if ka is None:
                continue
            A, B = live[i], live[j]
            ws = ctx["key2walls"][ka]
            diff = {w for w in range(len(walls))
                    if A["combo"][w] != B["combo"][w]}
            assert diff == set(ws), "ADJ: bit-difference != line walls"
            dh = [F(0), F(0), F(0)]
            for w in ws:
                ea = 2 * A["combo"][w] - 1
                g = gammas[w]
                (a_, b_, c_) = walls[w]
                dh[0] -= 2 * ea * g * a_
                dh[1] -= 2 * ea * g * b_
                dh[2] -= 2 * ea * g * c_
            dp = [F(0), F(0), F(0)]
            for pd in pre:
                trip = {pd["gi"], pd["gj"], pd["gm"]}
                if not (trip & set(ws)):
                    continue
                pa = _piece_of(pd, A["combo"])
                pb = _piece_of(pd, B["combo"])
                beta = pd["beta"]
                dp[0] += beta * (pb[0] - pa[0])
                dp[1] += beta * (pb[1] - pa[1])
                dp[2] += beta * (pb[2] - pa[2])
            pred = ((dh[0] + dp[0], dh[1] + dp[1]), dh[2] + dp[2])
            got = ((B["term"][0][0] - A["term"][0][0],
                    B["term"][0][1] - A["term"][0][1]),
                   B["term"][1] - A["term"][1])
            assert got == pred, "ADJ: term difference != prediction"
            n_checked += 1
    return n_checked


# =====================================================================
# per-net processing
# =====================================================================
def process_net(k):
    nid = "rand%02d" % k
    global CTX_PLAIN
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
    r135 = R135[nid]
    fr = R115[nid]
    r157 = R157[nid]
    ctx = make_ctx(st)
    CTX_PLAIN = ctx
    n_walls = len(st["walls"])
    zero_hinge = [w for w in range(n_walls) if st["hinges"][w] == 0]
    rec = {"net": nid, "k": k, "n_walls": n_walls,
           "n_flats": len(st["entries"]),
           "zero_hinge_walls": zero_hinge}
    # ---- G0 sweep (uncounted)
    gens0, gp0 = reconstruct_gens(st)
    fstr0 = make_f_stream(st, gens0)
    for i in range(9):
        for j in range(9):
            px = st["M"] * F(i - 4, 4)
            py = st["M"] * F(j - 4, 4)
            assert fstr0(px, py) == reps.net_eval(net, (px, py)), "G0"
    L157.gen_battery(st, gens0, gp0)
    # ---- PRIMARY product source: the λ135 machinery (battery
    #      context: cells_of fires here, OUTSIDE every counted pipeline)
    g0 = ENUM_GUARD["cells_of_calls"]
    struct135, gens135, fstr135, n_combos = derive_structure(st)
    batt_calls = ENUM_GUARD["cells_of_calls"] - g0
    cells135 = struct135["cells"]
    n135 = len(cells135)
    assert n135 == rec112["n_cells_dimS"] == r135["derived_cells"], "R4"
    # ---- Q(net) + R2
    cells115, M115 = rederive_cells(net)
    assert len(cells115) == fr["n_cells"], "R2 cell count"
    assert str(M115) == str(M), "R2 box"
    Q, qmeta = make_queries(cells115, M)
    assert qmeta == fr["q_counts"], "R2 q_counts"
    assert len(Q) == fr["n_query"], "R2 n_query"
    rec["q_counts"] = qmeta
    rec["n_query"] = len(Q)
    # ---- glue (PRIMARY): plain product run + CF cost run
    gluedP, census, gP = glue_cells(
        [{"cons": c["cons"], "combo": c["combo"], "term": c["term"]}
         for c in cells135], ctx, wrap=False)
    cells135cf = [{"cons": cfify(c["cons"]), "combo": c["combo"],
                   "term": cfify(c["term"])} for c in cells135]
    gluedC, censusC, gC = glue_cells(cells135cf, ctx, wrap=True)
    # F2: site (plain) == site (CF) == CF − copied
    for kk in ("mul", "add", "cmp", "div"):
        assert gP["site"][kk] == gC["site"][kk], \
            "F2 glue site drift (%s)" % kk
        assert gC["site"][kk] == gC["cnt"][kk] - gC["copied"][kk], \
            "F2 glue dual-counter disagreement (%s)" % kk
    # census structural agreement plain vs CF
    assert censusC["n_adj_pairs"] == census["n_adj_pairs"]
    assert censusC["n_equalterm_pairs"] == census["n_equalterm_pairs"]
    assert censusC["n_merges_done"] == census["n_merges_done"]
    assert censusC["n_merges_blocked"] == census["n_merges_blocked"]
    assert censusC["n_glued_cells"] == census["n_glued_cells"]
    rec["census"] = census
    rec["n_cells135"] = n135
    rec["n_glued_cells"] = census["n_glued_cells"]
    # ---- glued structures (plain product + CF cost)
    structP = build_structure(
        [{"cons": c["cons"], "combo": c["combo"], "term": c["term"]}
         for c in gluedP], M)
    cnt_reset()
    structC = build_structure(
        [{"cons": c["cons"], "combo": c["combo"], "term": c["term"]}
         for c in gluedC], CF(M))
    assembly_glued_ops = cnt_snap()
    glue_ops = {"total": _tot(gC["cnt"]),
                "site_new": _tot(gC["site"]),
                "copied": _tot(gC["copied"])}
    # F1 gate (f): plain vs CF glued structures byte-equal
    divPC = struct_divergences(uncf_struct(structC), structP)
    rec["pi_divergences_plain_cf"] = divPC
    assert not divPC, "F1: plain vs CF glued structure divergence"
    # no-merge self-check: glued == derived structurally
    if census["n_merges_done"] == 0:
        assert census["n_glued_cells"] == n135
    # ---- per-query pass (plain): struct135 + glued + D
    zero = F(0)
    perq135 = []
    perqG = []
    perqD = []
    valsG = []
    mismG = mism135 = mismD = cov_bad = refine_bad = cov_ties = 0
    for (x1, x2) in Q:
        f_net = reps.net_eval(net, (x1, x2))
        ops_reset()
        v135, _, _ = eval_S(struct135, x1, x2, zero)
        perq135.append(list(ops_snap()))
        ops_reset()
        gv, gj, gc_ = eval_S(structP, x1, x2, zero)
        perqG.append(list(ops_snap()))
        valsG.append(gv)
        ops_reset()
        dv = eval_D(net.layers, x1, x2, zero)
        perqD.append(list(ops_snap()))
        if v135 != f_net:
            mism135 += 1
        if gv != f_net:
            mismG += 1
        if dv != f_net:
            mismD += 1
        if gv != v135:
            refine_bad += 1
        # GLUE-COV (uncounted): the located glued region contains the
        # query; closed-region boundary ties — the frozen Q sets carry
        # every original cell VERTEX, and a vertex/edge point of the
        # subdivision necessarily satisfies every closed region whose
        # boundary contains it — are legitimate exactly when no two
        # hit regions both contain the query in their INTERIOR
        # (interior overlap = partition defect, KILL-grade; locate
        # divergence = KILL-grade; ties are counted and reported as
        # census).  Bring-up adjudication (2026-11-22, smoke only,
        # before any registered run) of the frozen "UNIQUE
        # cons-satisfying region" text against the frozen
        # vertex-carrying Q sets: uniqueness is geometrically possible
        # only OFF the glued-region boundaries; the literal len==1
        # reading is unsatisfiable on the frozen Q and cannot have
        # been the frozen intent.
        hits = [ci for ci, c in enumerate(structP["cells"])
                if _satisfies_plain(c["cons"], (x1, x2))]
        if gc_ not in hits:
            cov_bad += 1
        elif len(hits) > 1:
            n_int = 0
            for ci in hits:
                if not _on_boundary(structP["cells"][ci], (x1, x2)):
                    n_int += 1
            if n_int > 1:
                cov_bad += 1
            else:
                cov_ties += 1
    # R3 + PI (b/b2): the product source IS the frozen product
    assert perqD == fr["perq_ops"]["D"], "R3 frozen D column"
    mean_D = mean_frac([t[0] + t[1] + t[2] for t in perqD])
    if "mean_D_frozen_exact" in r135:
        assert mean_D == F(r135["mean_D_frozen_exact"]), "R3b mean_D"
    assert perq135 == r135["perq_ops_S"], "PI-b: ops' != frozen column"
    mean135 = mean_frac([t[0] + t[1] + t[2] for t in perq135])
    assert mean135 == F(r135["mean_S_derived"]), "PI-b2 mean_S'"
    assert mism135 == 0, "G1: λ135 structure != net"
    assert mismD == 0, "G1: direct eval != net"
    meanG = mean_frac([t[0] + t[1] + t[2] for t in perqG])
    rec["perq_glued_max"] = max(t[0] + t[1] + t[2] for t in perqG)
    pi_clean = (mismG == 0 and refine_bad == 0 and cov_bad == 0)
    rec["g1"] = {"mism_glued": mismG, "mism_135": mism135,
                 "mism_D": mismD, "refine_bad": refine_bad,
                 "cov_bad": cov_bad, "cov_ties": cov_ties,
                 "n_query": len(Q)}
    # ---- G1.2: CF dual counters per query over the glued structure
    cf_zero = CF(0)
    dual_bad = 0
    for qi, (x1, x2) in enumerate(Q):
        cnt_reset()
        ops_reset()
        val, _, _ = eval_S(structC, CF(x1), CF(x2), cf_zero)
        arith = (CNT["mul"], CNT["add"], CNT["cmp"])
        if ops_snap() != arith:
            dual_bad += 1
        assert uncf(val) == valsG[qi], "G1.2: CF eval value drift"
    assert dual_bad == 0, "G1.2: dual-counter disagreement"
    rec["g1"]["dual_bad"] = dual_bad
    # ---- G1.3 red/green (all glued terms perturbed)
    red_cells = [{"cons": c["cons"], "combo": c["combo"],
                  "term": ((c["term"][0][0], c["term"][0][1]),
                           c["term"][1] + 1)} for c in structP["cells"]]
    struct_red = dict(structP)
    struct_red["cells"] = red_cells
    mism_red = 0
    for (x1, x2) in Q:
        f_net = reps.net_eval(net, (x1, x2))
        ops_reset()
        sv, _, _ = eval_S(struct_red, x1, x2, zero)
        if sv != f_net:
            mism_red += 1
    assert mism_red == len(Q), "G1.3 red: corruption NOT detected"
    rec["g1"]["red_fired"] = mism_red
    rec["g1"]["green"] = 0
    # ---- the composite (glued product compiled by the walk)
    g1 = ENUM_GUARD["cells_of_calls"]
    compP = composite_skip(st, wrap=False)
    assert ENUM_GUARD["cells_of_calls"] == g1, \
        "F3: enumeration fired inside the composite (plain)"
    compC = composite_skip(st, wrap=True)
    assert ENUM_GUARD["cells_of_calls"] == g1, \
        "F3: enumeration fired inside the composite (CF)"
    # composite PI vs the primary glued structure (F1-grade)
    divX = struct_divergences(compP["struct"], structP)
    divCC = struct_divergences(uncf_struct(compC["struct"]),
                               compP["struct"])
    rec["composite_pi_divergences"] = divX
    rec["composite_plain_cf_divergences"] = divCC
    assert not divX, "F1: composite glued != primary glued"
    assert not divCC, "F2: composite plain vs CF divergence"
    # composite G1 (uncounted 9x9 sweep)
    for i in range(9):
        for j in range(9):
            px = st["M"] * F(i - 4, 4)
            py = st["M"] * F(j - 4, 4)
            sv, _, _ = eval_S(compP["struct"], px, py, zero)
            assert sv == reps.net_eval(net, (px, py)), "composite G1"
    # ADJ mechanism battery (plain composite context)
    n_adj = adj_battery(st, compP["walked"], compP["pre"], ctx)
    rec["adj_battery_checked"] = n_adj
    # composite cost columns vs the frozen λ157 columns
    comp_total = compC["phases"]["composite_skip_total"]
    rec["composite"] = {
        "phases": {p: _tot(compC["phases"][p]["cnt"])
                   for p in ("d2_gens", "walk", "pieces", "glue",
                             "verify", "assembly")},
        "total": comp_total,
        "site_glue_new": _tot(compC["phases"]["glue"]["site"]),
        "n_vpts": compP["n_vpts"],
        "derive_skip_total_frozen": r157["derive_skip_ops_total"],
        "derive_skip_phases_frozen":
            dict(r157["derive_skip_phase_totals"]),
        "ratio_vs_derive_skip": str(F(comp_total)
                                    / F(r157["derive_skip_ops_total"])),
    }
    rec["glue_ops"] = glue_ops
    rec["assembly_glued_ops"] = _tot(assembly_glued_ops)
    # ---- the bars (exact Fractions)
    S_mean = F(r135["mean_S_frozen_exact"])
    assert F(r135["lambda115_refixed_mean_S"]) == S_mean, "S column xchk"
    Sprime_mean = F(r135["mean_S_derived"])
    assert mean135 == Sprime_mean
    denom = Sprime_mean - S_mean
    assert denom > 0, "frozen gap non-positive?!"
    nu = (Sprime_mean - meanG) / denom
    r1 = meanG <= S_mean
    r2 = nu >= F(1, 2)
    nogain_cost = meanG >= Sprime_mean * F(49, 50)
    census_zero = (census["n_equalterm_pairs"] == 0
                   and census["n_merges_done"] == 0)
    rec["means"] = {"glued_exact": str(meanG),
                    "S135_exact": str(mean135),
                    "S_frozen_exact": str(S_mean),
                    "D_exact": str(mean_D),
                    "nu_exact": str(nu),
                    "glued_over_S": str(meanG / S_mean),
                    "Sprime_over_S": str(Sprime_mean / S_mean),
                    "glued_over_Sprime": str(meanG / Sprime_mean)}
    rec["bars_net"] = {"recovers_r1": r1, "recovers_r2": r2,
                       "nogain_cost": nogain_cost,
                       "census_zero": census_zero}
    if not pi_clean:
        rec["status"] = "KILL_F1_PRODUCT_IDENTITY"
    else:
        rec["status"] = "OK"
    rec["battery_cells_of_calls"] = batt_calls
    rec["times_sec"] = {"total": time.time() - t_net0}
    return rec


def self_test():
    """Toys (uncounted): the transitive merge chain, the blocked
    non-convex merge, equal-term discrimination, and the glued
    structure's evaluation."""
    global CTX_PLAIN
    # ---- toy 1: two zero-hinge axes, no flats -> all four quadrant
    #      cells share the term -> ONE glued cell (the box), with the
    #      L-shaped intermediate attempts honestly BLOCKED en route
    st = {"nid": "toy1", "M": F(4),
          "walls": [(F(1), F(0), F(0)), (F(0), F(1), F(0))],
          "aff": [F(0), F(1), F(-1)], "hinges": [F(0), F(0)],
          "entries": []}
    ctx = make_ctx(st)
    CTX_PLAIN = ctx
    walked, _ = walk_cells(st, box_cons(st["M"]))
    derive_pieces(st, [], walked)
    assert len(walked) == 4, "toy1: 4 quadrants"
    glued, cen, _ = glue_cells(walked, ctx, wrap=False)
    assert cen["n_equalterm_pairs"] == 4, "toy1: 4 adjacent pairs"
    assert cen["n_merges_done"] == 3, "toy1: 3 merges"
    assert cen["n_merges_blocked"] == 2, "toy1: L-shaped blocks"
    assert cen["n_glued_cells"] == 1, "toy1: expect 1 glued cell"
    assert len(glued[0]["cons"]) == 4, "toy1: box cons only"
    # determinism: a second run is identical
    walked2, _ = walk_cells(st, box_cons(st["M"]))
    derive_pieces(st, [], walked2)
    glued2, cen2, _ = glue_cells(walked2, ctx, wrap=False)
    assert [g["cons"] for g in glued2] == [g["cons"] for g in glued]
    assert cen2 == cen, "toy1: census not deterministic"
    # ---- toy 2: x=0 (γ=0), y=x (γ=1), y=2 (γ=1): equal-term adjacency
    #      exists ONLY across x=0.  Bring-up hand re-derivation (2026-11-22,
    #      the original expectation of a non-convex block was a hand error —
    #      it assumed the y=x entry gets dropped from the C∪F candidate,
    #      but BOTH sides carry it with the common sign, so GA5 KEEPS it
    #      and the candidate {y≥x, y≥2}∩box is convex, area 6+8=14 exact):
    #      7 walked cells, 3 equal-term pairs (A–D, B–E, C–F, all across
    #      x=0), ALL THREE merges valid (each union = two half-planes ∩
    #      box), 0 blocked, 4 glued cells (the three strips + the G wedge).
    st = {"nid": "toy2", "M": F(4),
          "walls": [(F(1), F(0), F(0)), (F(1), F(-1), F(0)),
                    (F(0), F(1), F(-2))],
          "aff": [F(0), F(1), F(-1)],
          "hinges": [F(0), F(1), F(1)], "entries": []}
    ctx = make_ctx(st)
    CTX_PLAIN = ctx
    walked, _ = walk_cells(st, box_cons(st["M"]))
    derive_pieces(st, [], walked)
    assert len(walked) == 7, "toy2: 7 cells (incl. the G wedge)"
    glued, cen, _ = glue_cells(walked, ctx, wrap=False)
    assert cen["n_equalterm_pairs"] == 3, \
        "toy2: 3 equal-term adjacencies (across x=0)"
    assert cen["n_merges_done"] == 3, "toy2: 3 valid merges"
    assert cen["n_merges_blocked"] == 0, "toy2: no block (C∪F is convex)"
    assert cen["n_glued_cells"] == 4, "toy2: expect 4 glued cells"
    donerecs = [r for r in cen["merge_records"] if not r["blocked"]]
    assert len(donerecs) == 3, "toy2: 3 merge records"
    for r in donerecs:
        assert r["walls"] == [0], "toy2: every merge across wall 0"
        assert F(r["gammas"][0]) == 0, "toy2: the zero-hinge wall"
        assert r["zero_hinge"] and not r["flat_cancel"], \
            "toy2: zero-hinge mechanism flags"
    assert len({g["term"] for g in glued}) == 4, \
        "toy2: survivors carry 4 distinct terms"
    # ---- toy 3: hinge discrimination — γ=1 on x=0, γ=0 on y=0:
    #      quadrants merge across y=0 only -> 2 glued cells
    st = {"nid": "toy3", "M": F(4),
          "walls": [(F(1), F(0), F(0)), (F(0), F(1), F(0))],
          "aff": [F(0), F(1), F(-1)],
          "hinges": [F(1), F(0)], "entries": []}
    ctx = make_ctx(st)
    CTX_PLAIN = ctx
    walked, _ = walk_cells(st, box_cons(st["M"]))
    derive_pieces(st, [], walked)
    glued, cen, _ = glue_cells(walked, ctx, wrap=False)
    assert cen["n_equalterm_pairs"] == 2, "toy3: y=0 pairs only"
    assert cen["n_merges_done"] == 2, "toy3: 2 merges"
    assert cen["n_glued_cells"] == 2, "toy3: expect 2 glued cells"
    assert glued[0]["term"] != glued[1]["term"], \
        "toy3: survivors carry different terms"
    # ---- toy 4: the glued structure evaluates f = x − y + |x| on a
    #      grid (BG2/BG3 asserted inside build_structure)
    M = F(4)
    struct = build_structure(
        [{"cons": c["cons"], "combo": c["combo"], "term": c["term"]}
         for c in glued], M)
    zero = F(0)
    for i in range(9):
        for j in range(9):
            px = M * F(i - 4, 4)
            py = M * F(j - 4, 4)
            if abs(px) > M or abs(py) > M:
                continue
            v, _, ci = eval_S(struct, px, py, zero)
            assert v == px - py + abs(px), "toy4: glued eval != f"
            assert _satisfies_plain(struct["cells"][ci]["cons"],
                                    (px, py)), "toy4: located cell"
    print("[λ158] self_test OK", flush=True)


def main():
    self_test()
    nets = [2, 11] if SMOKE else PRIMARY
    records = []
    for k in nets:
        print("[λ158] processing rand%02d ..." % k, flush=True)
        t0 = time.time()
        rec = process_net(k)
        rec["time_total_sec"] = time.time() - t0
        records.append(rec)
        print("    cells=%d glued=%d merges=%d blocked=%d "
              "meanG=%s S=%s S'=%s r1=%s r2=%s pi=%s"
              % (rec["n_cells135"], rec["n_glued_cells"],
                 rec["census"]["n_merges_done"],
                 rec["census"]["n_merges_blocked"],
                 rec["means"]["glued_exact"][:10],
                 rec["means"]["S_frozen_exact"][:10],
                 rec["means"]["S135_exact"][:10],
                 rec["bars_net"]["recovers_r1"],
                 rec["bars_net"]["recovers_r2"],
                 rec["status"]), flush=True)
    # ---- aggregates + the bar read (exact, never shopped)
    n = len(records)
    pi_all = all(r["status"] == "OK" for r in records)
    r1_count = sum(1 for r in records if r["bars_net"]["recovers_r1"])
    r2_count = sum(1 for r in records if r["bars_net"]["recovers_r2"])
    nogain_count = sum(1 for r in records
                       if r["bars_net"]["nogain_cost"])
    census_zero_count = sum(1 for r in records
                            if r["bars_net"]["census_zero"])
    # c*'' (descriptive): smallest glued-cell count such that every
    # net with n_glued >= c has glued_mean < frozen S_mean
    def beats_S(r):
        return F(r["means"]["glued_exact"]) < \
            F(r["means"]["S_frozen_exact"])
    counts = sorted({r["n_glued_cells"] for r in records})
    c_star2 = None
    for c in [1] + counts:
        tail = [r for r in records if r["n_glued_cells"] >= c]
        if tail and all(beats_S(r) for r in tail):
            c_star2 = c
            break
    agg = {
        "n_nets": n, "pi_clean_all": pi_all,
        "recovers_r1_count": r1_count, "recovers_r2_count": r2_count,
        "nogain_cost_count": nogain_count,
        "census_zero_count": census_zero_count,
        "c_star2": c_star2,
        "bar_glue_recovers": bool(pi_all and (r1_count >= 20
                                              or r2_count >= 20)),
        "bar_glue_nogain": bool(census_zero_count == n
                                or nogain_count >= 20),
        "mean_of_means": {
            "glued": str(mean_frac([F(r["means"]["glued_exact"])
                                    for r in records])),
            "S_frozen": str(mean_frac(
                [F(r["means"]["S_frozen_exact"]) for r in records])),
            "S135": str(mean_frac([F(r["means"]["S135_exact"])
                                   for r in records]))},
        "merges_total": sum(r["census"]["n_merges_done"]
                            for r in records),
        "blocked_total": sum(r["census"]["n_merges_blocked"]
                             for r in records),
        "equalterm_pairs_total": sum(r["census"]["n_equalterm_pairs"]
                                     for r in records),
    }
    agg["graded_middle"] = bool(
        not agg["bar_glue_recovers"] and not agg["bar_glue_nogain"]
        and pi_all)
    fn = os.path.join(HERE, "results-l158-smoke.json" if SMOKE
                      else "results-l158.json")
    tmp = fn + ".tmp"
    with open(tmp, "w") as fh:
        json.dump({"probe": "lambda158-piece-glue", "unit": 174,
                   "date": "2026-11-22", "smoke": SMOKE,
                   "prereg_commit": "48ef5e8",
                   "aggregate": agg, "records": records},
                  fh, indent=1, sort_keys=True)
    os.replace(tmp, fn)
    print("[λ158] aggregate:", json.dumps(agg, sort_keys=True))
    print("[λ158] written:", fn)


if __name__ == "__main__":
    main()
