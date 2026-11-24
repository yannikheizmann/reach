#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""λ173 (unit 189) — C-5 TRAINED-GLUE executor: the equal-term glue
census + recovery frame on the exp-024 frozen-cohort TRAINED nets.

PREREGISTRATION: report.md in this directory, frozen at commit c3633bc
BEFORE this implementation existed (the write-first mandate).  Every
operational decision below is the skeleton §3.1/§4 verbatim; the dated
adaptations are the ones the skeleton itself declares and are marked
DATED inline.

MACHINERY PROVENANCE (the skeleton's L0 pins, asserted at load):
  - census.py  sha cdf43bcbbe707bcb37830479dbbbd746b7d823d851108956073ecef8ae330c9c
    consumed importlib-direct (the registered teachers/seeds/train rule,
    the rat() tie rule, max_drift, dead_units, my_ops_net, ARCHS,
    make_task, fix_output_bias).
  - the λ157 module sha 41ba22c0cb66cc003b52a0022f3bcc288b37ccdf17df21ddeef5cda53b393f38
    imported for its frozen instruments ONLY (box_cons, cons_for,
    cells_of, cell_vertices, build_structure, eval_S, make_queries,
    rederive_cells, fit_terms, mean_frac, struct_divergences,
    uncf_struct, cfify, uncf, CF, OPS/CNT/SITE, ENUM_GUARD); its import
    side effects are read-only (verified: run_fc1.py is main-guarded;
    the λ112/λ115/λ135 JSONs are read-only).
  - the λ158 GA1–GA8 glue ALGORITHM transcribed (its module NOT
    imported — corpus-anchored import graph; the transcription is the
    declared consumption of the CLASS, sha 8ebc0ea7ee55e255… recorded).

DATED ADAPTATIONS (each declared in the skeleton):
  1. walk_cells transcribed VERBATIM MINUS the hinge accumulator
     (skeleton §3.1.5): the accumulator's γ/aff are λ103 stream
     coefficients — corpus-frozen, not architecture-generic.
  2. The terms are FIT from f = reps.net_eval by the λ135 D5 class
     fit_terms, VERBATIM (skeleton §3.1.6), full affinity verification.
  3. The merge-record γ/β classification (zero_hinge/flat_cancel) is
     corpus-only; the mechanism split is re-registered at the NEW
     cohort's conventions (skeleton §3.1.8): per-line live-kink
     adjacency stats + the same-piece functional read.
  4. The output-bias dated convention (census.py's own fix_output_bias,
     the exp-024 G-1 catch): reps.build / subset_cells terms exclude
     b3, so the COMPILED-side cells' terms get tb+b3 — the derived
     side fits from net_eval and carries b3 natively; all three
     structures (S, S', glued) evaluate f itself (battery (a) is
     against net_eval).
  5. The GA8 census dict uses the skeleton's column names
     (n_merges_blocked_nonconvex).

EXACTNESS: exact Fractions in every decision path; floats ONLY in the
quarantined training/drift step + timing records (F3).  Op convention:
the λ115 convention VERBATIM (1 unit per exact rational mul / add-sub /
cmp; integer/index control flow uncounted); per-net cost = MEAN over
Q(net) of eval_S totals; dual counters (plain OPS + CF) must agree PER
QUERY (F2-grade).

HYGIENE: single process, nice 19, __main__-guarded; results written
with a single json.dump; probe_pair87.py / l78-fg-p1-verify2.py /
l78-fg-p1-verify.py NEVER imported (asserted at run end); exp-045
(PID 55101) never touched; λ170/λ172 files never opened; no 2^W
enumeration inside any counted pipeline (cells_of fires in the
BATTERY only, 1 call/net — the ENUM_GUARD audits it).

Usage:
  l173_trained_glue.py smoke TAG   (bring-up; output to $TMPDIR)
  l173_trained_glue.py pilot       (the 3 declared pilot nets + F2 projection)
  l173_trained_glue.py run [--cohort a0]   (the registered L1 cohort)
  l173_trained_glue.py det         (2 representative nets, timing stripped)

BRING-UP LOG (dated 2026-11-22, all found by the smoke run on
pwl3-a0-s1 BEFORE any registered run, fixed and re-smoked):
  1. The CF dual pass compared `uncf(val)` where val was the WHOLE
     eval_S return tuple (v, j, cell) — the λ158 pattern is
     `val, _, _ = eval_S(...)`; the comparison failed 3·n_query/n_net
     times, 100% spurious.  Fixed to the unpacked value.
  2. aggregate() crashed on an all-exceptions cohort (mean-of-means
     over an empty list → ZeroDivision).  Guarded (None when empty).
  3. The equalterm/merge records' wall lookup compared the record's
     wall-INDEX list against the wall-key tuples ("wall": null on
     every record).  _pair_record_173's "walls" field IS the wall
     index list (exactly one entry, asserted); fixed to read it
     directly, and the per-line stats now carry the wall index.
"""
import hashlib
import importlib.util
import json
import os
import sys
import time
from fractions import Fraction as F
from math import gcd

sys.dont_write_bytecode = True
os.nice(19)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
E024 = os.path.join(ROOT, "experiments",
                    "exp-024-trained-net-scale-probe")
FROZEN = os.path.join(E024, "results", "results-run3.json")
L157PATH = os.path.join(ROOT, "audits", "lambda157-derive-skip",
                        "l157_derive_skip.py")

NEVER_IMPORT = ("probe_pair87", "l78-fg-p1-verify2", "l78-fg-p1-verify")

SHA_CENSUS = ("cdf43bcbbe707bcb37830479dbbbd746b7d823d851108956073"
              "ecef8ae330c9c")
SHA_L157 = ("41ba22c0cb66cc003b52a0022f3bcc288b37ccdf17df21ddeef5c"
            "da53b393f38")
# λ158 module pin (recorded, NOT imported — the transcription is the
# declared consumption of the class):
SHA_L158 = ("8ebc0ea7ee55e255ff5bfdaf96132b7df43514e0be59df3ad3e18"
            "67b48aeccc1")


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for blk in iter(lambda: fh.read(65536), b""):
            h.update(blk)
    return h.hexdigest()


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


# ---- pins + the frozen instruments -----------------------------------
assert _sha256(os.path.join(E024, "census.py")) == SHA_CENSUS, \
    "L0 PIN: census.py drifted"
assert _sha256(L157PATH) == SHA_L157, "L0 PIN: the λ157 module drifted"

census = _load("census_e024", os.path.join(E024, "census.py"))
L157 = _load("l157_pinned", L157PATH)
R = census.R                      # the exp-018 reps stack (exp-024's own)
tropics = census.tropics

box_cons = L157.box_cons
cons_for = L157.cons_for
cells_of = L157.cells_of
cell_vertices = L157.cell_vertices
build_structure = L157.build_structure
eval_S = L157.eval_S
make_queries = L157.make_queries
rederive_cells = L157.rederive_cells
fit_terms = L157.fit_terms
mean_frac = L157.mean_frac
struct_divergences = L157.struct_divergences
uncf_struct = L157.uncf_struct
cfify = L157.cfify
uncf = L157.uncf
CF = L157.CF
OPS = L157.OPS
CNT = L157.CNT
SITE = L157.SITE
ENUM_GUARD = L157.ENUM_GUARD
ops_reset = L157.ops_reset
ops_snap = L157.ops_snap
cnt_reset = L157.cnt_reset
cnt_snap = L157.cnt_snap
site_reset = L157.site_reset
site_snap = L157.site_snap
_tot = L157._tot
e4 = L157.e4

TASKS = census.TASKS
ARCHS = census.ARCHS
TASK_SEED = census.TASK_SEED


class F1Divergence(Exception):
    """The F1 substrate-rebuild control diverged — the KILL (the whole
    probe void; recorded per net with the diverging column, never
    patched)."""

    def __init__(self, tag, column, detail):
        super().__init__(
            f"F1 KILL {tag}: {column} diverged — {detail}")
        self.tag = tag
        self.column = column
        self.detail = detail


# =====================================================================
# WALK (skeleton §3.1.5): λ157 walk_cells transcribed VERBATIM minus
# the hinge accumulator (DATED, declared): st["hinges"]/st["aff"] and
# the per-child h updates removed — the accumulator needs the λ103
# expansion coefficients, corpus-frozen stream machinery.  Everything
# else — stored-order insertion, per-vertex sign classification,
# strict-opposite-sign crossings, closed children, dedup + area2 kill,
# the W3 canonical cons layout == cons_for, the SITE counters, meta —
# is line-for-line the pinned module.
# =====================================================================
def walk_cells_173(st, box):
    walls = st["walls"]
    M = st["M"]
    nM = -M                                              # SITE: 1 add
    SITE["add"] += 1
    poly0 = [(nM, nM), (M, nM), (M, M), (nM, M)]
    cells = [{"poly": poly0, "signs": ()}]
    meta = {"created": 1, "killed": 0, "clip_tests": 0, "crossings": 0}
    for w, (a, b, c) in enumerate(walls):
        newcells = []
        for cell in cells:
            poly = cell["poly"]
            n = len(poly)
            # per-vertex line values (site-counted; mirrors CF)
            ls = []
            for (px, py) in poly:
                t1 = a * px
                SITE["mul"] += 1
                t2 = b * py
                SITE["mul"] += 1
                lv = t1 + t2
                SITE["add"] += 1
                lv = lv + c
                SITE["add"] += 1
                ls.append(lv)
            sg = []
            for lv in ls:
                if lv > 0:
                    SITE["cmp"] += 1
                    sg.append(1)
                elif lv < 0:
                    SITE["cmp"] += 2
                    sg.append(-1)
                else:
                    SITE["cmp"] += 2
                    sg.append(0)
            # exact split: closed children; crossing only on strictly
            # opposite endpoint signs (touches keep the shared vertex)
            plus = []
            minus = []
            for i in range(n):
                p = poly[i]
                q = poly[(i + 1) % n]
                lp = ls[i]
                lq = ls[(i + 1) % n]
                if sg[i] >= 0:
                    plus.append(p)
                if sg[i] <= 0:
                    minus.append(p)
                if sg[i] * sg[(i + 1) % n] == -1:
                    d = lp - lq
                    SITE["add"] += 1
                    t = lp / d
                    SITE["div"] += 1
                    dqx = q[0] - p[0]
                    SITE["add"] += 1
                    dqy = q[1] - p[1]
                    SITE["add"] += 1
                    tx = t * dqx
                    SITE["mul"] += 1
                    ty = t * dqy
                    SITE["mul"] += 1
                    rx = p[0] + tx
                    SITE["add"] += 1
                    ry = p[1] + ty
                    SITE["add"] += 1
                    r = (rx, ry)
                    plus.append(r)
                    minus.append(r)
                    meta["crossings"] += 1
                meta["clip_tests"] += 1

            def dedup(pp):
                out = []
                for v in pp:
                    if not out or out[-1] != v:
                        out.append(v)
                while len(out) > 1 and out[0] == out[-1]:
                    out.pop()
                return out

            def area2(pp):
                m = len(pp)
                acc = pp[0][0] * pp[1][1]
                SITE["mul"] += 1
                acc2 = pp[0][1] * pp[1][0]
                SITE["mul"] += 1
                tot = acc - acc2
                SITE["add"] += 1
                for i2 in range(1, m):
                    p2 = pp[i2]
                    q2 = pp[(i2 + 1) % m]
                    t1 = p2[0] * q2[1]
                    SITE["mul"] += 1
                    t2 = p2[1] * q2[0]
                    SITE["mul"] += 1
                    tot = tot + t1
                    SITE["add"] += 1
                    tot = tot - t2
                    SITE["add"] += 1
                return tot

            children = []
            for (pp, sbit) in ((plus, 1), (minus, 0)):
                pp = dedup(pp)
                if len(pp) < 3:
                    meta["killed"] += 1
                    continue
                if area2(pp) == 0:
                    meta["killed"] += 1
                    continue
                children.append({"poly": pp,
                                 "signs": cell["signs"] + (sbit,)})
                meta["created"] += 1
            newcells.extend(children)
        cells = newcells
    # W3: canonical λ135 cell dicts (combo-sorted; cons in the frozen
    # wall-order + box construction, site-counted mirror of cons_for)
    out = []
    for cell in cells:
        combo = cell["signs"]
        cons3 = []
        for ((a, b, c), s) in zip(walls, combo):
            if s:
                cons3.append((a, b, c))
            else:
                na = -a
                nb = -b
                nc = -c
                SITE["add"] += 3
                cons3.append((na, nb, nc))
        cons3 = cons3 + list(box)
        cons = []
        for (A, B, C) in cons3:
            nA = -A
            nB = -B
            SITE["add"] += 2
            cons.append(((nA, nB), C))
        out.append({"cons": cons, "combo": combo,
                    "poly": cell["poly"]})
    out.sort(key=lambda cc_: cc_["combo"])
    return out, meta


# =====================================================================
# GLUE (skeleton §3.1.7): the λ158 GA1–GA8 class transcribed VERBATIM.
# DATED, declared adaptations (the skeleton's own re-registration):
#  - _pair_record drops the corpus γ/β fields (gammas/flats are λ103
#    stream data); the extent-class anatomy is computed in the census
#    loops and recorded per line / per record.
#  - per-line adjacency stats accumulated in the GA8 census (the
#    live-kink vs kink-absent segment split).
#  - the CF-wrap cost instrumentation of the corpus lane is not a λ173
#    requirement (λ173's F2 dual-counter discipline is the PER-QUERY
#    eval_S pass, §3.1.10); the plain path + SITE counters kept.
# Every algorithm convention is line-for-line: edge-interval overlap,
# vertex-touching excluded, non-adjacent never merged, blocked never
# forced, the exact representability check, GLUE-FP.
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
    """Inside-or-on the closed H-polygon (site-counted)."""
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
    """Twice the CCW shoelace area; positivity asserted."""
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
    """Sign-canonical line key; key equality == same geometric line
    (covers coincident walls under either sign)."""
    if a < 0 or (a == 0 and b < 0):
        return (-a, -b, -c)
    return (a, b, c)


def _edges_of(cell):
    """GA2: per polygon edge, the carrying constraint line's canonical
    key and the edge's parameter interval (x-extent, or y-extent on
    vertical lines)."""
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
    """Per-entry canonical line keys."""
    return [_canon_key_nc(a[0], a[1], -bb) for (a, bb) in cell["cons"]]


def _shared_segment(eA, eB):
    """GA3: a shared boundary segment of positive length."""
    for (ka, la, ha) in eA:
        for (kb, lb, hb) in eB:
            if ka != kb:                          # uncounted data ==
                continue
            if _lt(la, hb) and _lt(lb, ha):
                return ka
    return None


def _pair_record_173(ka, key2walls):
    """Census record for a shared line (plain data; DATED: the corpus
    γ/β fields dropped — the extent-class anatomy is attached by the
    census loops)."""
    return {"walls": list(key2walls[ka])}


def glue_cells_173(cells, ctx):
    """GA1–GA6 + GA8: the deterministic equal-term gluing loop with
    the exact convex-union validity check, the original-subdivision
    census + the per-line live-kink stats, and the GLUE-FP fixpoint
    gate.  Returns (glued, census, site_snapshot)."""
    n_walls = ctx["n_walls"]
    wall_keys = ctx["wall_keys"]
    box_keys = ctx["box_keys"]
    key2walls = ctx["key2walls"]

    site_reset()

    # ---- GA1 + GA2: polygons, edge tables, per-entry canonical keys
    live = []

    def _build(c, members):
        d = {"cons": c["cons"], "combo": c["combo"],
             "term": c["term"], "members": members}
        if "poly" in c:
            d["poly"] = c["poly"]
        else:
            d["poly"] = cell_vertices(d)
        d["edges"] = _edges_of(d)
        d["ckeys"] = _ckeys_of(d)
        return d

    for i, c in enumerate(cells):
        live.append(_build(c, (i,)))
    # structural layout asserts (uncounted data ==)
    for d in live:
        assert len(d["cons"]) == n_walls + 4, "cons layout"
        assert d["ckeys"][:n_walls] == wall_keys, "cons wall layout"
        assert d["ckeys"][n_walls:] == box_keys, "cons box layout"
    # ---- GA8 census on the ORIGINAL subdivision (+ per-line stats)
    census = {"n_adj_pairs": 0, "n_equalterm_pairs": 0,
              "equalterm_pairs": [], "n_merge_attempts": 0,
              "n_merges_done": 0, "n_merges_blocked_nonconvex": 0,
              "merge_records": [], "line_stats": {}}
    for i in range(len(live)):
        for j in range(i + 1, len(live)):
            ka = _shared_segment(live[i]["edges"], live[j]["edges"])
            if ka is None:
                continue
            census["n_adj_pairs"] += 1
            st = census["line_stats"].setdefault(
                ka, {"wall": key2walls[ka][0], "adjacent_pairs": 0,
                     "equalterm_pairs": 0, "kink_live_pairs": 0})
            st["adjacent_pairs"] += 1
            if live[i]["term"] == live[j]["term"]:     # uncounted data
                census["n_equalterm_pairs"] += 1
                st["equalterm_pairs"] += 1
                rec = _pair_record_173(ka, key2walls)
                rec["cells"] = [i, j]
                census["equalterm_pairs"].append(rec)
            else:
                st["kink_live_pairs"] += 1

    # ---- GA5 the merge (validity: containment + twice-area equality)
    # [the λ158 dated bring-up note carried VERBATIM: the candidate :=
    # the COMMON off-line entries, in the stored (canonical
    # wall-then-box) order; for original-cell pairs this is IDENTICAL
    # to the frozen text; the two impossibility facts are asserted.]
    def _try_merge(A, B, ka):
        assert ka in key2walls, "GA3: shared line carries no wall"
        assert ka not in box_keys, \
            "shared line is a box line (impossible)"
        assert A["term"] == B["term"], "F3-i: unequal-term merge"
        entA = list(zip(A["cons"], A["ckeys"]))
        entB = list(zip(B["cons"], B["ckeys"]))
        assert A["ckeys"][-4:] == box_keys, "GA5: A box tail"
        assert B["ckeys"][-4:] == box_keys, "GA5: B box tail"
        bbyk = {}
        for (e, k) in entB:
            bbyk.setdefault(k, []).append(e)
        for (e, k) in entA:
            if k == ka:
                continue
            for e2 in bbyk.get(k, ()):
                assert e == e2, \
                    "adjacent cells disagree off the shared line"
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
        candcell["poly"] = cell_vertices(candcell)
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
        M["edges"] = _edges_of(M)
        M["ckeys"] = _ckeys_of(M)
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
                rec = _pair_record_173(ka, key2walls)
                if M is None:
                    census["n_merges_blocked_nonconvex"] += 1
                    rec["blocked"] = True
                    rec["members"] = list(A["members"] + B["members"])
                    census["merge_records"].append(rec)
                    j += 1
                    continue
                census["n_merges_done"] += 1
                rec["blocked"] = False
                rec["members"] = list(M["members"])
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
    site = site_snap()
    glued = [{"cons": d["cons"], "combo": d["combo"], "term": d["term"],
              "poly": d["poly"], "members": d["members"]} for d in live]
    return glued, census, site


def make_ctx_173(st):
    """Per-net wall/box key context (plain Fractions, computed OUTSIDE
    any counted window — uncounted).  DATED: no gammas/flats (the
    corpus stream data); every shared line carries exactly ONE stored
    wall (the reps.build line_norm dedup) — asserted."""
    walls = st["walls"]
    n_walls = len(walls)
    wall_keys = []
    for (a, b, c) in walls:
        if a < 0 or (a == 0 and b < 0):
            wall_keys.append((-a, -b, -c))
        else:
            wall_keys.append((a, b, c))
    box = box_cons(st["M"])
    box_keys = [_canon_key_nc(A, B, C) for (A, B, C) in box]
    key2walls = {}
    for w, k in enumerate(wall_keys):
        key2walls.setdefault(k, []).append(w)
    assert all(len(v) == 1 for v in key2walls.values()), \
        "line inventory: a shared line carries != 1 stored wall"
    return {"n_walls": n_walls, "wall_keys": wall_keys,
            "box_keys": box_keys, "key2walls": key2walls}


# =====================================================================
# BATTERY HELPERS (λ158's uncounted plain-context instruments,
# transcribed verbatim)
# =====================================================================
def _satisfies_plain(cons, p):
    for (a, bb) in cons:
        if a[0] * p[0] + a[1] * p[1] > bb:
            return False
    return True


def _on_boundary(cell, p):
    """p on the cell's polygon boundary (exact; the polygon recomputed
    from cons via the pinned cell_vertices)."""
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


# =====================================================================
# ANATOMY (skeleton §3.1.8(ii) same-piece read + §3.1.9 the
# denominators' census — battery context, plain, uncounted)
# =====================================================================
def pieces_of_cells(cells):
    """Pieces = the reps.build/tropics gluing criterion VERBATIM over
    the net's own (compiled) cells: union-find by equal term with
    dim2d(consA+consB) in {1, 2}.  Returns (piece_id per cell,
    piece terms, n_pieces)."""
    n = len(cells)
    uf = list(range(n))

    def find(a):
        while uf[a] != a:
            uf[a] = uf[uf[a]]
            a = uf[a]
        return a

    for a in range(n):
        for b in range(a + 1, n):
            if cells[a]["term"] != cells[b]["term"]:
                continue
            if e4.dim2d(cells[a]["cons"] + cells[b]["cons"]) in (1, 2):
                ra, rb = find(a), find(b)
                if ra != rb:
                    uf[ra] = rb
    roots = [find(i) for i in range(n)]
    comps = sorted(set(roots))
    cid = {r: i for i, r in enumerate(comps)}
    ids = [cid[r] for r in roots]
    terms = []
    for r in comps:
        ts = {cells[i]["term"] for i in range(n) if roots[i] == r}
        assert len(ts) == 1, "piece with != 1 terms?!"
        terms.append(next(iter(ts)))
    return ids, terms, len(comps)


def _strict_interior(cons, p):
    """Strictly inside the open cell (a·x < bb for every closed con)."""
    for (a, bb) in cons:
        if a[0] * p[0] + a[1] * p[1] >= bb:
            return False
    return True


def piece_of_derived(cell, compiled_cells, piece_ids):
    """The same-piece functional read's locator: the derived cell lies
    inside ONE region-rep piece (the R3 wall-completeness invariant);
    find its piece via interior samples (centroid, centroid-vertex
    midpoints, edge midpoints — the fit_terms sample family)."""
    poly = cell_vertices(cell)
    n = len(poly)
    accx = poly[0][0]
    for p in poly[1:]:
        accx = accx + p[0]
    accy = poly[0][1]
    for p in poly[1:]:
        accy = accy + p[1]
    cx = accx / n
    cy = accy / n
    samples = [(cx, cy)]
    for t in range(n):
        p = poly[t]
        q = poly[(t + 1) % n]
        samples.append(((cx + p[0]) * F(1, 2), (cy + p[1]) * F(1, 2)))
        samples.append(((p[0] + q[0]) * F(1, 2), (p[1] + q[1]) * F(1, 2)))
    got = None
    for s in samples:
        for ci, cc in enumerate(compiled_cells):
            if _strict_interior(cc["cons"], s):
                pid = piece_ids[ci]
                if got is not None and got != pid:
                    raise AssertionError(
                        "SAME-PIECE: interior samples of one derived "
                        "cell hit different pieces")
                got = pid
        if got is not None:
            return got
    raise AssertionError(
        "SAME-PIECE: no interior sample strictly inside a compiled cell")


def denominators_anatomy(net):
    """§3.1.9: the value-coincidence census from the net's own data +
    the rationalized weights' k/256 encoding profile."""
    forms_all = tropics.masked_forms_direct(net)
    distinct_forms = set()
    nonzero_forms = set()
    n_states_dup = 0
    n_dup_pairs = 0
    for s in sorted(forms_all.keys()):
        forms = forms_all[s]
        seen = {}
        for (r, bb) in forms:
            key = (tuple(r), bb)
            distinct_forms.add(key)
            if r != (0, 0):
                nonzero_forms.add(key)
            if key in seen:
                pass
            seen[key] = seen.get(key, 0) + 1
        cnts = {}
        for (r, bb) in forms:
            cnts[(tuple(r), bb)] = cnts.get((tuple(r), bb), 0) + 1
        dups = [c for c in cnts.values() if c > 1]
        if dups:
            n_states_dup += 1
            n_dup_pairs += sum(c * (c - 1) // 2 for c in dups)
    # distinct geometric lines / directions of the nonzero forms
    lines = set()
    dirs = set()
    for ((r0, r1), bb) in nonzero_forms:
        lines.add(R.canonical_line(r0, r1, bb))
        g = r0 if r0 != 0 else r1
        dirs.add((r0 / g, r1 / g))
    # the k/256 encoding profile (every rationalized weight is k/256
    # by the frozen tie rule)
    numerators = []
    for (W, b) in net.layers:
        for row in W:
            for v in row:
                numerators.append(int(F(v) * 256))
        for v in b:
            numerators.append(int(F(v) * 256))
    g = 0
    for k in numerators:
        g = gcd(g, abs(k))
    return {
        "n_states": len(forms_all),
        "n_distinct_forms": len(distinct_forms),
        "n_distinct_nonzero_forms": len(nonzero_forms),
        "n_distinct_lines": len(lines),
        "n_distinct_directions": len(dirs),
        "proportional_line_coincidences":
            len(nonzero_forms) - len(lines),
        "parallel_distinct_line_pairs":
            len(lines) - len(dirs),
        "n_states_with_dup_rows": n_states_dup,
        "n_dup_form_pairs": n_dup_pairs,
        "weights": {
            "n": len(numerators),
            "n_distinct_values": len(set(numerators)),
            "numerators_gcd": g,
            "distinct_numerators": sorted(set(numerators)),
        },
    }


# =====================================================================
# THE PER-NET FRAME (skeleton §3.1, all 12 steps)
# =====================================================================
def cohort_tags(which="a0a1"):
    tags = []
    archs = [0, 1] if which == "a0a1" else [0]
    for ti, task in enumerate(TASKS):
        for ai in archs:
            for si in range(3):
                tags.append((f"{task}-a{ai}-s{si}", ti, ai, si))
    return tags


def parse_tag(tag):
    task, a, si = tag.split("-")
    return task, int(a[1:]), int(si[1:])


def frame(tag, frozen_rec):
    """The full per-net frame (§3.1.1–3.1.12).  Raises F1Divergence on
    the substrate-rebuild control divergence (the KILL); other
    AssertionErrors propagate to the caller's named-exception handler
    (§3.3)."""
    task, ai, si = parse_tag(tag)
    ti = TASKS.index(task)
    sizes = ARCHS[ai]
    seed = 1000 + 100 * ti + 10 * ai + si
    rec = {"tag": tag, "sizes": sizes, "seed": seed}
    times = {}

    # ---- 3.1.1 rebuild (FLOAT QUARANTINE: train_mlp + the drift gate)
    t0 = time.perf_counter()
    X, y = census.make_task(task, 300, TASK_SEED[task])
    Ws, bs = census.train_mlp(sizes, X, y, seed)
    net = census.rationalized_net(sizes, Ws, bs)
    drift = census.max_drift(net, Ws, bs)
    times["train_drift"] = time.perf_counter() - t0
    rec["drift_f"] = drift
    rec["drift_frozen"] = frozen_rec["drift_f"]
    # ---- 3.1.2 drift gate (G-2)
    if not drift <= 1.0 / 16.0:
        raise F1Divergence(
            tag, "drift_gate",
            f"rebuilt drift {drift} > 1/16 (the frozen record passed)")
    b3 = net.layers[2][1][0]
    rec["b3"] = str(b3)

    # ---- 3.1.3 the F1 substrate-rebuild control (DECISIVE)
    t0 = time.perf_counter()
    rep = R.build(net)
    census.fix_output_bias(net, rep)     # dated convention (b3)
    times["convert"] = time.perf_counter() - t0
    walls = [tuple(F(v) for v in w) for w in rep["region"]["walls"]]
    W = len(walls)
    n_cells = rep["n_cells"]
    if W != frozen_rec["W"]:
        raise F1Divergence(tag, "W",
                           f"rebuilt {W} != frozen {frozen_rec['W']}")
    if n_cells != frozen_rec["n_cells"]:
        raise F1Divergence(tag, "n_cells",
                           f"rebuilt {n_cells} != frozen "
                           f"{frozen_rec['n_cells']}")
    if rep["ops_net"] != frozen_rec["ops_net"]:
        raise F1Divergence(tag, "ops_net",
                           f"rebuilt {rep['ops_net']} != frozen "
                           f"{frozen_rec['ops_net']}")
    assert rep["ops_net"] == census.my_ops_net(sizes), \
        "ops_net vs census.my_ops_net cross-check"
    t0 = time.perf_counter()
    du = census.dead_units(net)
    times["dead_units"] = time.perf_counter() - t0
    du_frozen = [tuple(x) for x in frozen_rec["dead_units"]]
    du_built = [tuple(x) for x in du]
    if du_built != du_frozen:
        raise F1Divergence(tag, "dead_units",
                           f"rebuilt {du_built} != frozen {du_frozen}")
    rec["f1_control"] = {
        "W": W, "n_cells": n_cells, "ops_net": rep["ops_net"],
        "dead_units": [list(x) for x in du], "P": rep["region"]["pieces"],
        "M_box": str(rep["M"]), "clean": True,
    }
    # wall-inventory invariants (skeleton §3.1.5): canonical sign, no
    # degenerate (a,b)=(0,0), line_norm-deduped
    seen_keys = set()
    for (a, b, c) in walls:
        assert (a, b) != (0, 0), "degenerate (a,b)=(0,0) wall tuple"
        assert a > 0 or (a == 0 and b > 0), "wall not sign-canonical"
        key = R.line_norm(a, b, c)
        assert key not in seen_keys, "wall line_norm dedup violated"
        seen_keys.add(key)

    # ---- 3.1.4 the compiled side S + Q(net)
    t0 = time.perf_counter()
    cells_c, Mc = rederive_cells(net)
    assert str(Mc) == str(rep["M"]), "certified box mismatch"
    for c in cells_c:
        # DATED (declared): the census.py output-bias dated convention
        # applied to the compiled cells' terms (subset_cells terms
        # exclude b3); all three structures evaluate f itself.
        c["term"] = (c["term"][0], c["term"][1] + b3)
    assert len(cells_c) == n_cells, "rederived cell count != rep n_cells"
    M = rep["M"]
    S = build_structure(
        [{"cons": c["cons"], "combo": c["combo"], "term": c["term"]}
         for c in cells_c], M)
    Q, qmeta = make_queries(cells_c, M)
    times["compiled"] = time.perf_counter() - t0
    rec["q_counts"] = qmeta
    rec["n_query"] = len(Q)

    # ---- 3.1.5 + 3.1.6 the derive route + the D5 fit
    t0 = time.perf_counter()
    st173 = {"walls": walls, "M": M}
    box = box_cons(M)
    site_reset()
    walked, wmeta = walk_cells_173(st173, box)
    rec["walk_site"] = site_snap()
    rec["walk_meta"] = wmeta
    fnet = lambda x, y: R.net_eval(net, (x, y))      # noqa: E731
    fitted = fit_terms(st173, fnet, [c["combo"] for c in walked])
    # walked vs fitted: same combos, same cons (the W3 layout check)
    assert len(fitted) == len(walked), "fit_terms dropped/added cells"
    for wcell, fcell in zip(walked, fitted):
        assert wcell["combo"] == fcell["combo"], "combo drift walk/fit"
        assert wcell["cons"] == fcell["cons"], "cons drift walk/fit"
    n_derived = len(fitted)
    Sp = build_structure(
        [{"cons": c["cons"], "combo": c["combo"], "term": c["term"]}
         for c in fitted], M)
    times["derive_fit"] = time.perf_counter() - t0
    rec["n_derived_cells"] = n_derived

    # ---- 3.1.7 the equal-term census + gluing (GA1–GA8)
    t0 = time.perf_counter()
    ctx = make_ctx_173(st173)
    glued, cens, gl_site = glue_cells_173(
        [{"cons": c["cons"], "combo": c["combo"], "term": c["term"]}
         for c in fitted], ctx)
    times["glue"] = time.perf_counter() - t0
    rec["glue_site"] = gl_site
    rec["census"] = {
        "n_adj_pairs": cens["n_adj_pairs"],
        "n_equalterm_pairs": cens["n_equalterm_pairs"],
        "n_merge_attempts": cens["n_merge_attempts"],
        "n_merges_done": cens["n_merges_done"],
        "n_merges_blocked_nonconvex":
            cens["n_merges_blocked_nonconvex"],
        "n_glued_cells": cens["n_glued_cells"],
    }
    structG = build_structure(
        [{"cons": c["cons"], "combo": c["combo"], "term": c["term"]}
         for c in glued], M)
    rec["n_glued_cells"] = cens["n_glued_cells"]

    # ---- 3.1.8 the mechanism split (battery context, plain)
    t0 = time.perf_counter()
    piece_ids, piece_terms, n_pieces = pieces_of_cells(cells_c)
    assert n_pieces == rep["region"]["pieces"], \
        "piece recomputation != rep P column"
    # the pieces' pairwise equal-term census (§3.1.9 iii)
    n_eq_pieces = 0
    for a in range(n_pieces):
        for b in range(a + 1, n_pieces):
            if piece_terms[a] == piece_terms[b]:
                n_eq_pieces += 1
    rec["n_pieces"] = n_pieces
    rec["n_equalterm_piece_pairs"] = n_eq_pieces
    # per-record anatomy: line stats + the same-piece functional read
    line_stats_str = {}
    for ka, st in cens["line_stats"].items():
        line_stats_str[";".join(str(v) for v in ka)] = st
    rec["line_stats"] = line_stats_str
    pids_cache = {}

    def pid_of(i):
        if i not in pids_cache:
            pids_cache[i] = piece_of_derived(
                {"cons": fitted[i]["cons"]}, cells_c, piece_ids)
        return pids_cache[i]

    eq_recs = []
    for pr in cens["equalterm_pairs"]:
        i, j = pr["cells"]
        # _pair_record_173's "walls" field = the wall INDICES carrying
        # the shared line key (exactly one — asserted in make_ctx_173)
        assert len(pr["walls"]) == 1
        wall_idx = pr["walls"][0]
        pi_, pj_ = pid_of(i), pid_of(j)
        same = (pi_ == pj_)
        term_i = fitted[i]["term"]
        assert piece_terms[pi_] == term_i, \
            "SAME-PIECE: piece term != derived term (side i)"
        assert piece_terms[pj_] == term_i, \
            "SAME-PIECE: piece term != derived term (side j)"
        if not same:
            raise AssertionError(
                f"SAME-PIECE violated: equal-term adjacent derived pair "
                f"({i},{j}) spans pieces {pi_}/{pj_}")
        eq_recs.append({
            "cells": [i, j], "wall": wall_idx, "same_piece": True,
            "piece": pi_,
            "term": [str(term_i[0][0]), str(term_i[0][1]),
                     str(term_i[1])],
        })
    rec["equalterm_pairs"] = eq_recs
    merge_recs = []
    for mr in cens["merge_records"]:
        assert len(mr["walls"]) == 1
        merge_recs.append({"wall": mr["walls"][0],
                           "blocked": mr["blocked"],
                           "members": mr["members"]})
    rec["merge_records"] = merge_recs
    # ---- 3.1.9 the denominators' anatomy (delivered either way)
    rec["anatomy"] = denominators_anatomy(net)
    times["mechanism"] = time.perf_counter() - t0

    # ---- 3.1.10 + 3.1.11 the per-query comparison + the PI battery
    t0 = time.perf_counter()
    zero = F(0)
    perq = {"S": [], "Sp": [], "G": []}
    vals = {"S": [], "Sp": [], "G": []}
    mism = {"S": 0, "Sp": 0, "G": 0}
    refine_bad = 0
    cov_bad = 0
    cov_ties = 0
    for qi, (x1, x2) in enumerate(Q):
        f_net = R.net_eval(net, (x1, x2))
        for name, st_ in (("S", S), ("Sp", Sp), ("G", structG)):
            ops_reset()
            v, _, ci_ = eval_S(st_, x1, x2, zero)
            perq[name].append(list(ops_snap()))
            vals[name].append(v)
            if v != f_net:
                mism[name] += 1
        if vals["G"][qi] != vals["Sp"][qi]:
            refine_bad += 1
        # (d) GLUE-COV (the λ158 adjudicated reading: uniqueness
        # geometrically possible only off boundaries; interior overlap
        # = partition defect; ties counted)
        hits = [ci for ci, c in enumerate(structG["cells"])
                if _satisfies_plain(c["cons"], (x1, x2))]
        if ci_ not in hits:
            cov_bad += 1
        elif len(hits) > 1:
            n_int = sum(
                1 for ci in hits
                if not _on_boundary(structG["cells"][ci], (x1, x2)))
            if n_int > 1:
                cov_bad += 1
            else:
                cov_ties += 1
    # the CF dual pass (per-query F2 discipline)
    cf_zero = CF(0)
    structs_cf = {}
    assembly_cf = {}
    for name, cells_ in (("S", cells_c), ("Sp", fitted),
                         ("G", glued)):
        cnt_reset()
        structs_cf[name] = build_structure(
            [{"cons": cfify(c["cons"]), "combo": c["combo"],
              "term": cfify(c["term"])} for c in cells_], CF(M))
        assembly_cf[name] = cnt_snap()
    dual_bad = 0
    dual_val_bad = 0
    for qi, (x1, x2) in enumerate(Q):
        for name in ("S", "Sp", "G"):
            cnt_reset()
            ops_reset()
            val, _, _ = eval_S(structs_cf[name], CF(x1), CF(x2),
                              cf_zero)
            if ops_snap() != (CNT["mul"], CNT["add"], CNT["cmp"]):
                dual_bad += 1
            if uncf(val) != vals[name][qi]:
                dual_val_bad += 1
    # (f) plain vs CF structures byte-equal
    div_cf = {}
    for name, plain in (("S", S), ("Sp", Sp), ("G", structG)):
        d = struct_divergences(uncf_struct(structs_cf[name]), plain)
        div_cf[name] = d
        assert not d, f"PI (f): plain vs CF divergence ({name})"
    # (e) red/green: all glued terms perturbed (+1 on tb)
    red_cells = [{"cons": c["cons"], "combo": c["combo"],
                  "term": ((c["term"][0][0], c["term"][0][1]),
                           c["term"][1] + 1)}
                 for c in structG["cells"]]
    struct_red = dict(structG)
    struct_red["cells"] = red_cells
    mism_red = 0
    for qi, (x1, x2) in enumerate(Q):
        f_net = R.net_eval(net, (x1, x2))
        ops_reset()
        sv, _, _ = eval_S(struct_red, x1, x2, zero)
        if sv != f_net:
            mism_red += 1
    assert mism_red == len(Q), \
        "PI (e) red: corruption NOT detected (RUN-INVALID)"
    times["queries_battery"] = time.perf_counter() - t0
    # battery (c) the derive control (cells_of in the BATTERY only)
    t0 = time.perf_counter()
    g0 = ENUM_GUARD["cells_of_calls"]
    enum_combos = cells_of(walls, box)
    batt_calls = ENUM_GUARD["cells_of_calls"] - g0
    assert batt_calls == 1, "cells_of fired != once in the battery"
    assert sorted(enum_combos) == sorted(c["combo"] for c in fitted), \
        "PI (c): walked combo set != enumerated combo set"
    for c in fitted:
        assert c["cons"] == [
            ((-A, -B), C)
            for (A, B, C) in cons_for(walls, c["combo"], box)], \
            "PI (c): per-cell cons != cons_for VERBATIM"
    enum_fitted = fit_terms(st173, fnet, enum_combos)
    enum_struct = build_structure(
        [{"cons": c["cons"], "combo": c["combo"], "term": c["term"]}
         for c in enum_fitted], M)
    div_c = struct_divergences(Sp, enum_struct)
    assert not div_c, "PI (c): walked-fitted != enumerated-fitted"
    rec["battery_cells_of_calls"] = batt_calls
    times["battery_c"] = time.perf_counter() - t0

    # ---- 3.1.12 the recovery reads (exact Fractions)
    S_mean = mean_frac([t[0] + t[1] + t[2] for t in perq["S"]])
    Sp_mean = mean_frac([t[0] + t[1] + t[2] for t in perq["Sp"]])
    G_mean = mean_frac([t[0] + t[1] + t[2] for t in perq["G"]])
    gap = Sp_mean - S_mean
    no_gap = gap <= 0
    if no_gap:
        nu = None
        r2 = True          # the declared no-gap convention (recorded)
    else:
        nu = (Sp_mean - G_mean) / gap
        r2 = nu >= F(1, 2)
    r1 = G_mean <= S_mean
    rec["perq_totals"] = {name: [t[0] + t[1] + t[2] for t in perq[name]]
                          for name in ("S", "Sp", "G")}
    rec["perq_max"] = {name: max(rec["perq_totals"][name])
                       for name in ("S", "Sp", "G")}
    rec["ops_totals"] = {name: sum(rec["perq_totals"][name])
                         for name in ("S", "Sp", "G")}
    rec["means"] = {
        "S_exact": str(S_mean), "Sp_exact": str(Sp_mean),
        "glued_exact": str(G_mean),
        "gap_exact": str(gap), "no_gap": no_gap,
        "nu_exact": (str(nu) if nu is not None else None),
    }
    rec["battery"] = {
        "mism_S": mism["S"], "mism_Sp": mism["Sp"],
        "mism_glued": mism["G"], "refine_bad": refine_bad,
        "cov_bad": cov_bad, "cov_ties": cov_ties,
        "dual_bad": dual_bad, "dual_val_bad": dual_val_bad,
        "red_fired": mism_red, "n_query": len(Q),
        "div_cf": div_cf, "div_battery_c": div_c,
    }
    # (a) is the product-identity gate: glued eval == net_eval, 0 mism
    assert mism["G"] == 0, \
        "PI (a): glued eval != net_eval (product identity broken)"
    assert mism["Sp"] == 0, "PI: derived eval != net_eval"
    assert mism["S"] == 0, "PI: compiled eval != net_eval"
    assert refine_bad == 0, "PI (b): glued != derived per query"
    assert cov_bad == 0, "PI (d): GLUE-COV violation"
    assert dual_bad == 0, \
        f"PI (F2): per-query dual-counter disagreement ({dual_bad})"
    assert dual_val_bad == 0, \
        f"PI (F2): CF eval value drift ({dual_val_bad})"
    rec["bars_net"] = {"recovers_r1": r1, "recovers_r2": r2,
                       "no_gap": no_gap}
    rec["times"] = {k: round(v, 4) for k, v in times.items()}
    rec["times"]["total"] = round(sum(times.values()), 4)
    rec["status"] = "OK"
    return rec


# =====================================================================
# COHORT AGGREGATION + THE BARS (skeleton §3.2, exact arithmetic)
# =====================================================================
def aggregate(nets, cohort):
    ok = {t: r for t, r in nets.items() if r.get("status") == "OK"}
    exc = {t: r for t, r in nets.items()
           if r.get("status") in ("EXCEPTION",)}
    walled = [t for t in ok if ok[t]["f1_control"]["W"] >= 1]
    n_walled = len(walled)
    pairs_nets = [t for t in walled
                  if ok[t]["census"]["n_equalterm_pairs"] >= 1]
    n_p = len(pairs_nets)
    merges_nets = [t for t in walled
                   if ok[t]["census"]["n_merges_done"] >= 1]
    prod_id_clean = all(ok[t]["battery"]["mism_glued"] == 0
                        for t in merges_nets)
    recovered = [t for t in pairs_nets if ok[t]["bars_net"]["recovers_r2"]]
    n_rec = len(recovered)
    gapped = [t for t in pairs_nets if not ok[t]["means"]["no_gap"]]
    nu_ratio_num = sum(
        (F(ok[t]["means"]["Sp_exact"]) - F(ok[t]["means"]["glued_exact"]))
        for t in gapped)
    nu_ratio_den = sum(
        (F(ok[t]["means"]["Sp_exact"]) - F(ok[t]["means"]["S_exact"]))
        for t in gapped)
    nu_bar = (nu_ratio_num / nu_ratio_den) if nu_ratio_den != 0 else None
    mean_of_nu = None
    if gapped:
        nus = [F(ok[t]["means"]["nu_exact"]) for t in gapped]
        mean_of_nu = mean_frac(nus)
    agg = {
        "cohort": cohort, "n_processed": len(nets),
        "n_ok": len(ok), "n_exceptions": len(exc),
        "exceptions": sorted(exc.keys()),
        "n_walled": n_walled, "walled_nets": sorted(walled),
        "n_pairs_nets": n_p, "pairs_nets": sorted(pairs_nets),
        "n_merges_nets": len(merges_nets),
        "merges_nets": sorted(merges_nets),
        "prod_identity_clean": prod_id_clean,
        "n_recovered": n_rec, "recovered_nets": sorted(recovered),
        "n_gapped": len(gapped), "gapped_nets": sorted(gapped),
        "nu_bar_ratio_of_means": (str(nu_bar)
                                  if nu_bar is not None else None),
        "mean_of_per_net_nu": (str(mean_of_nu)
                               if mean_of_nu is not None else None),
        "mean_of_means": {
            name: (str(mean_frac([F(ok[t]["means"][f"{name}_exact"])
                                  for t in ok])) if ok else None)
            for name in ("S", "Sp", "glued")},
        "total_adj_pairs": sum(ok[t]["census"]["n_adj_pairs"]
                                for t in ok),
        "total_equalterm_pairs": sum(
            ok[t]["census"]["n_equalterm_pairs"] for t in ok),
        "total_merges_done": sum(ok[t]["census"]["n_merges_done"]
                                 for t in ok),
        "total_merges_blocked": sum(
            ok[t]["census"]["n_merges_blocked_nonconvex"] for t in ok),
    }
    # ---- the bars, VERBATIM both ways (exact integer arithmetic)
    bar_glue = (n_walled > 0 and 3 * n_p >= 2 * n_walled
                and prod_id_clean and n_p > 0 and 3 * n_rec >= 2 * n_p)
    bar_thin = (n_walled > 0 and 3 * n_p < n_walled)
    agg["bars"] = {
        "BAR-TRAINED-GLUE": {
            "fires": bar_glue,
            "clause1_pairs_on_2_3_walled": {
                "n_pairs_nets": n_p, "n_walled": n_walled,
                "comparison": f"3*{n_p} >= 2*{n_walled}",
                "holds": 3 * n_p >= 2 * n_walled},
            "clause2_product_identity_every_glued_net": prod_id_clean,
            "clause3_nu_half_on_2_3_pairs_nets": {
                "n_recovered": n_rec, "n_p": n_p,
                "comparison": f"3*{n_rec} >= 2*{n_p}",
                "holds": 3 * n_rec >= 2 * n_p},
        },
        "BAR-TRAINED-THIN": {
            "fires": bar_thin,
            "n_pairs_nets": n_p, "n_walled": n_walled,
            "comparison": f"3*{n_p} < {n_walled}",
        },
        "graded_middle": (not bar_glue and not bar_thin),
    }
    return agg


def run_nets(tags, frozen, out_path, mode, cohort_label):
    nets = {}
    kill = None
    for tag in tags:
        t0 = time.perf_counter()
        try:
            nets[tag] = frame(tag, frozen[tag])
            print(f"  ok  {tag}  W={nets[tag]['f1_control']['W']} "
                  f"pairs={nets[tag]['census']['n_equalterm_pairs']} "
                  f"merges={nets[tag]['census']['n_merges_done']} "
                  f"{time.perf_counter() - t0:.1f}s", flush=True)
        except F1Divergence as e:
            kill = {"tag": e.tag, "column": e.column,
                    "detail": str(e)}
            print(f"  F1 KILL  {tag}: {e}", flush=True)
            break
        except (AssertionError, Exception) as e:      # noqa: B014
            nets[tag] = {
                "tag": tag, "status": "EXCEPTION",
                "gate": type(e).__name__,
                "witness": str(e)[:400],
                "times": {"total": round(time.perf_counter() - t0, 4)},
            }
            print(f"  EXC  {tag}: {type(e).__name__}: {str(e)[:120]}",
                  flush=True)
    out = {"mode": mode, "cohort": cohort_label,
           "sha_pins": {"census.py": SHA_CENSUS, "l157": SHA_L157,
                        "l158_recorded": SHA_L158},
           "nets": nets, "kill": kill}
    if kill is None:
        out["aggregates"] = aggregate(nets, cohort_label)
        if mode == "pilot":
            ok = {t: r for t, r in nets.items()
                  if r.get("status") == "OK"}
            conv = frozen_conv_sum(cohort_label)
            overheads = [r["times"]["total"] - r["times"]["convert"]
                         for r in ok.values()]
            mean_overhead = (sum(overheads) / len(overheads)
                             if overheads else None)
            projected = (conv + 24 * mean_overhead
                         if mean_overhead is not None else None)
            out["f2"] = {
                "frozen_conversion_precedent_sec": conv,
                "cohort_size": 24,
                "pilot_overheads_sec": overheads,
                "mean_overhead_sec": mean_overhead,
                "projected_total_sec": projected,
                "threshold_sec": 810.0,
                "f2_fires": (projected is not None
                             and projected > 810.0),
                "fallback": "the a0 12-net class" if (
                    projected is not None and projected > 810.0
                ) else None,
            }
    # run-end hygiene asserts (the never-import list)
    for bad in NEVER_IMPORT:
        assert not any(bad in k for k in sys.modules), \
            f"HYGIENE KILL: {bad} was imported"
    out["enum_guard_total"] = ENUM_GUARD["cells_of_calls"]
    with open(out_path, "w") as fh:
        json.dump(out, fh, indent=1, default=str)
    return out


def frozen_conv_sum(cohort_label):
    frozen = json.load(open(FROZEN))["trained"]
    if cohort_label == "a0a1":
        tags = [t for t, _, _, _ in cohort_tags("a0a1")]
    else:
        tags = [t for t, _, _, _ in cohort_tags("a0")]
    return sum(frozen[t]["sec_convert"] for t in tags)


PILOT_TAGS = ["pwl3-a0-s1", "bump-a1-s2", "bump-a1-s0"]
DET_TAGS = ["pwl3-a0-s1", "bump-a1-s2"]


def strip_timing(rec):
    """Deep copy of a per-net record with every timing field stripped
    (the det byte-match convention)."""
    r = json.loads(json.dumps(rec, default=str))
    r.pop("times", None)
    r.pop("drift_f", None)
    r.pop("drift_frozen", None)
    return r


def main(argv):
    mode = argv[1] if len(argv) > 1 else "run"
    frozen = json.load(open(FROZEN))["trained"]
    if mode == "smoke":
        tag = argv[2]
        out = run_nets([tag], frozen,
                       os.path.join(os.environ.get("TMPDIR", "/tmp"),
                                    f"l173-smoke-{tag}.json"),
                       "smoke", "smoke")
        r = out["nets"][tag]
        if r.get("status") == "OK":
            print(f"SMOKE OK: W={r['f1_control']['W']} "
                  f"pairs={r['census']['n_equalterm_pairs']} "
                  f"merges={r['census']['n_merges_done']} "
                  f"nu={r['means']['nu_exact']} "
                  f"no_gap={r['means']['no_gap']}")
        else:
            print("SMOKE FAILED")
            sys.exit(1)
        return
    if mode == "pilot":
        out_path = os.path.join(HERE, "l173-pilot.json")
        out = run_nets(PILOT_TAGS, frozen, out_path, "pilot", "a0a1")
        f2 = out.get("f2", {})
        print(f"PILOT done. projected="
              f"{f2.get('projected_total_sec')} "
              f"F2 fires: {f2.get('f2_fires')}")
        if out["kill"] is not None:
            sys.exit(2)
        return
    if mode == "run":
        cohort = "a0" if ("--cohort" in argv
                          and argv[argv.index("--cohort") + 1] == "a0"
                          ) else "a0a1"
        tags = [t for t, _, _, _ in cohort_tags(cohort)]
        out_path = os.path.join(HERE, "results-l173.json")
        out = run_nets(tags, frozen, out_path, "run", cohort)
        agg = out.get("aggregates", {})
        bars = agg.get("bars", {})
        print(f"RUN done ({cohort}): ok={agg.get('n_ok')} "
              f"exc={agg.get('n_exceptions')} "
              f"walled={agg.get('n_walled')} "
              f"pairs_nets={agg.get('n_pairs_nets')} "
              f"GLUE={bars.get('BAR-TRAINED-GLUE', {}).get('fires')} "
              f"THIN={bars.get('BAR-TRAINED-THIN', {}).get('fires')} "
              f"middle={bars.get('graded_middle')}")
        if out["kill"] is not None:
            sys.exit(2)
        return
    if mode == "det":
        main_run_path = os.path.join(HERE, "results-l173.json")
        main_run = json.load(open(main_run_path))
        frozen2 = json.load(open(FROZEN))["trained"]
        out = run_nets(DET_TAGS, frozen2,
                       os.path.join(HERE, "l173-det.json"),
                       "det", main_run["cohort"])
        mismatch = []
        for tag in DET_TAGS:
            a = strip_timing(main_run["nets"][tag])
            b = strip_timing(out["nets"][tag])
            if json.dumps(a, sort_keys=True) != \
                    json.dumps(b, sort_keys=True):
                mismatch.append(tag)
        out["det_byte_match"] = {"tags": DET_TAGS,
                                 "mismatch": mismatch,
                                 "clean": not mismatch}
        with open(os.path.join(HERE, "l173-det.json"), "w") as fh:
            json.dump(out, fh, indent=1, default=str)
        print(f"DET: byte-match clean = {not mismatch} "
              f"({', '.join(DET_TAGS)})")
        if mismatch:
            sys.exit(1)
        return
    raise SystemExit(f"unknown mode {mode}")


if __name__ == "__main__":
    main(sys.argv)
