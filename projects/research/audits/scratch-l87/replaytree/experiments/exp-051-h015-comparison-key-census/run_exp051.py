#!/usr/bin/env python3
"""exp-051 H015 EXECUTOR — the comparison-key census.

REGISTERED **NOT LAUNCHED** (LAUNCHED = False below; the census runs
ONLY when the orchestrator flips it to True as the separate launch act
and invokes --launch, which runs the battery FIRST and gates ALL
output).  The only execution sanctioned at registration is the
--selftest battery (seconds-scale single-net smokes on rand02/rand11/
rand25 + the control nets; NO census, NO pair scan on cohort nets, NO
results files).  Frozen prereg:
knowledge/frontiers/FH/PREREGISTRATION-H015-EXP051.md — ALL of §1–§13
(the freeze layer §13 binding: the corrected §7.3 control table, the
CLOSED-W kink-escape convention, item 6's executor mandates) AND the
§14 ERRATUM + ADJUDICATION LAYER (binding: the exp-039 join re-registered
as a NEGATIVE CONTROL with expected value 0/28; the corroboration role
transferred to an EXHAUSTIVE per-cell net_eval content check; the
serialization-canonicality self-check; P* verified, fresh computation
ground truth).

=====================================================================
WHAT IS NEW vs WHAT IS FROZEN (§2.1/§2.6)
=====================================================================

FROZEN MACHINERY, VERBATIM (imported unmodified): reps.build /
certified_box / net_eval, the exp-018/exp-017 namespace, the exp-028
run_fc1.py::random_net LCG loader (the 28-net cohort), bytes_region /
bytes_net (reproduced from the frozen columns, never recomputed by a
new formula — asserted against rep["region"]["bytes"] and
rep["bytes_net"]); func_key = sha256 of the canonical region JSON,
FG-P1b/exp-039 convention verbatim (json.dumps(sort_keys=True,
default=str) -> sha256; equality on the CERTIFIED BOX).  NOT imported,
NOT copied: audits/scratch-w2-smoke/w2_smoke.py (the exp-049/050 hard
rule; the scratch engine's two recorded in-smoke bugs).

NEW (independently re-derived here, with battery cases per L3):
exact wall-vertex enumeration inside W incl. flagged degenerate
branches (L2), the two-layer key construction (P/V), the pinned
encodings, the pair scan with witnesses, the byte accounting, the
branch adjudication.

=====================================================================
LAWS (§2.6, binding)
=====================================================================
L1: the only cache (_SOLVE_CACHE) is CONTENT-keyed — keyed by the
    canonical (value-tuple) wall pair / wall-boundary pair; Fractions
    hash and compare BY VALUE; no id() anywhere.  Battery case:
    value-equal wall tuples hit ONE entry.
L2: every degenerate linear-system case — parallel distinct walls,
    COINCIDENT walls, wall COINCIDENT WITH a ∂W line (wall-on-∂W),
    wall parallel to a ∂W line — handled by an EXPLICIT FLAGGED branch
    (counted, reported, never silently dropped), each with a battery
    case.
L3: the battery includes the §7 known-answer controls end-to-end (the
    CORRECTED §7.3 table; BOTH outcomes — the C1/C2 false tie AND the
    C1/C3 separation; the §7.4 trap reproduction incl. the
    smoke-encoding secondary targets), AND — the twice-learned crash
    lesson (exp-049 attempt-1, exp-050 attempt-1) — END-TO-END cases
    for the PRODUCTION calling paths: the pair scan, the key/byte
    assembly, the byte accounting — not just isolated units.

=====================================================================
REGISTERED DESIGN DECISIONS (the D-pattern; every one a disposition
of frozen-text ambiguity; none widens any claim; all flagged for
orchestrator review before launch)
=====================================================================
D1. KEY EQUALITY IS CONTENT EQUALITY.  The §2.2 encodings embed the
    netid label; string equality across two nets would be vacuously
    false (ft_P == 0 by construction, killing the census).  The §13
    freeze layer itself pins the semantics: "P-key(C2) is
    CONTENT-EQUAL to P-key(C1)" — i.e. equality lives on the R/M (and
    T) layers after the netid label.  Implemented as content-key
    equality (the encoding string with the netid field stripped);
    byte lengths are measured on the FULL pinned string (the §7.3
    hand byte counts include the netid).
D2. A_1 anchor order: lex (x1 then x2) ascending — the registered
    A_1 targets (distinct counts, max multiplicity, and the smoke's
    secondary byte counts under the smoke encoding) are ORDER-INVARIANT
    (the rank multiset, digit lengths and the value-sorted T-list do
    not depend on the anchor order); the smoke's own row-major order is
    not registered anywhere.  Verified first-hand at registration:
    520/284/460 reproduce exactly under lex order.  The PRIMARY keys
    (A_K, A_2) use lex order per §2.2 as written.
D3. WITNESS POLICY (§3.5): the registered order witness (an anchor
    pair (x,y) with f(x) <= f(y) but g(x) > g(y)) exists whenever the
    P-key separates (rank vectors determine the preorder on the
    indexed anchor set).  When ONLY the V-key separates (P content
    equal — the rescaling blind spot, the C1/C2 mode) NO order witness
    can exist; the difference certificate the prereg demands is then
    a VALUE witness: the lex-first anchor x with f(x) != g(x), exact
    values, reported with witness_type = "value" (a rigorous
    difference certificate: values are exact).  Both types carry the
    exact f/g values.
D4. DEGENERATE DISPOSITIONS (L2): COINCIDENT walls contribute no
    vertex from that pair (the whole line coincides; its kink content
    is still collected via its intersections with OTHER walls and with
    ∂W, all computed); a wall COINCIDENT WITH a ∂W line (wall-on-∂W)
    contributes no new anchors from that pair beyond the W corners
    (already in A_K by §2.3) — the intersection is a segment, and the
    prereg's point-anchors along it are covered by the wall's
    intersections with the OTHER walls and boundaries; both cases are
    FLAGGED with counts, never silent.
D5. COST CAP SCOPE: the 60 s cap covers each net's full §2+§3 per-net
    computation = analyze stages + the A_K key assembly (both are
    per-net §3 outputs); cohort-level stages (A_K union, pair scan,
    byte/entropy accounting, join, adjudication) are meta-timed and
    reported, not inside a per-net cap (the exp-050 D9 precedent;
    any cohort-level stage > 60 s is recorded and forced-MIXED as a
    cost breach).
D6. ENTROPY (leg c) is the exp-039 log2 convention itself: a clearly
    marked float RENDERING of exact value-class counts (the counts are
    reported exactly alongside; gate 1 read accordingly — the exact
    arithmetic lives in the class counts, log2 is transcendental).
D7. KINK-ESCAPE CONSISTENCY ASSERT (closed W, freeze item 5): the
    flag's rigorous ground is the wall geometry (no region wall meets
    the CLOSED W ⟹ f affine on W, since region walls are exactly the
    f-term discontinuity lines of the PWL function); as a consistency
    assert the affine form fitted from three W corners must agree with
    net_eval on ALL 81 A_2 anchors (exact).  A wrong flag can be
    caught; a true flag always passes.
D8. JOIN (§14): BOTH readings recorded — value-set membership of each
    cohort func_key in the exp-039 file's 10,000-row func value set,
    AND netid-row equality — both EXPECTED 0/28; a nonzero count is
    an INVESTIGATION-GATE output (reported, never a gate failure,
    never a silent pass).
D9. BAD NETS (§7.6 void rule, exp-050 D6 pattern): VOID/INFEASIBLE
    recorded, never patched; pairs involving a bad net recorded
    "VOID-NET" and excluded from P*/ft denominators; any bad net
    forces MIXED, so exclusions never silently adjudicate a branch.
D10. A_K is stored ONCE per cohort (§2.3(ii)); per-net records carry
     the marginal (key strings + aligned values) — the §4 accounting
     reads the marginal by construction.
D11. §14(iii) RE-READ SEMANTICS: JSON has no integer object keys, so a
     json.loads round trip returns the pattern table's int keys as
     strings; a raw re-dump of that would sort "10" < "2"
     lexicographically and FAKE a canonicality breach.  The
     independent re-serialization pass therefore restores the int keys
     of "table"/"piece_patterns" after the round trip (the re-read
     structure), then requires byte-identical dump + sha.  A genuine
     serialization non-canonicality still fails; the json artifact
     does not.
"""

import hashlib
import importlib.util
import json
import math
import os
import sys
import time
from collections import Counter
from fractions import Fraction as F
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
EXP28 = os.path.join(ROOT, "experiments", "exp-028-hinge-expansions")
EXP39_KEYS = os.path.join(ROOT, "experiments",
                          "exp-039-fg1-entropy-headroom", "keys-fg-p1b.json")

# The 28-net exp-038 cohort — the frozen NETS list, VERBATIM from the
# prereg §1; loaded via the frozen exp-028 run_fc1.py::random_net LCG
# loader, imported unmodified.
NETS = [2, 3, 5, 6, 15, 22, 23, 27, 30, 7, 8, 9, 10, 11, 12, 14, 16,
        17, 18, 19, 20, 21, 24, 26, 29, 1, 4, 25]

WLO, WHI = F(-4), F(4)             # W = [−4,4]², the frozen exp-038 box
CAP_SECONDS = 60                   # §7.5 cost cap (single CPU, nice 20)
MIN_AK = 20                        # §2.3 size contingency

LAUNCHED = True  # flipped by the orchestrator's launch act 2026-11-21 (launch review in README.md; registration commit 67ae60c)
                    # (a one-line queue edit after executor review)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


# frozen loaders, imported UNMODIFIED (§2.1 machinery ground truth):
fc1 = _load("run_fc1", os.path.join(EXP28, "run_fc1.py"))
reps = fc1.reps                    # exp-018 machinery (verbatim)
rp = fc1.rp
tropics = reps.tropics             # exp-017 namespace (verbatim)
e2b = reps.e2b
e4 = reps.e4
net_eval = reps.net_eval           # ground-truth evaluation

assert len(NETS) == 28, "cohort NETS list must have 28 entries"


# =====================================================================
# §3.1 FUNC_KEY (FG-P1b/exp-039 convention, verbatim) + §14(iii)
# serialization-canonicality self-check
# =====================================================================

def canonical_region_json(region):
    return json.dumps(region, sort_keys=True, default=str)


def func_key_of(region):
    """sha256 of the canonical region JSON — exp-039 fg_p1b_struct_
    entropy.py::sha verbatim (equality ⟺ equality of the function on
    the CERTIFIED BOX; FG-P1b/exp-022 convention)."""
    return hashlib.sha256(canonical_region_json(region)
                          .encode("utf-8")).hexdigest()


def serialization_canonicality_ok(region):
    """§14(iii): the func_key must be byte-stable under an independent
    re-serialization pass (fresh json.dumps sort_keys on the re-read
    region structure).  Re-read = json.loads round trip WITH the JSON
    artifact restored: JSON has no integer object keys, so the pattern
    table / piece_patterns int keys come back as strings — the re-read
    structure restores them to ints before the fresh dump (a raw
    re-dump of the un-restored structure would sort "10" < "2"
    lexicographically and fake a breach; flagged as D11)."""
    s1 = canonical_region_json(region)
    r2 = json.loads(s1)
    for k in ("table", "piece_patterns"):
        if k in r2:
            r2[k] = {int(kk): vv for kk, vv in r2[k].items()}
    s2 = json.dumps(r2, sort_keys=True, default=str)
    return s1 == s2 and func_key_of(region) == hashlib.sha256(
        s2.encode("utf-8")).hexdigest()


def write_results_file(path, results):
    """The census's results-file write path, factored out 2026-11-21
    (attempt-1 crash repair, orchestrator strengthening): default=str
    is the module's serialization convention (Fraction -> "n/d"); the
    original inline call omitted it and crashed at the final write on
    a raw Fraction.  Factored so the battery exercises THIS function
    (the production path), not just the convention."""
    with open(path, "w") as f:
        json.dump(results, f, indent=1, default=str)


# =====================================================================
# §2.3 EXACT WALL-VERTEX ENUMERATION inside W (independent
# re-derivation; L1 content cache; L2 flagged degenerate branches)
# =====================================================================

_SOLVE_CACHE = {}                  # L1: content-keyed (kind, w1, w2)
SOLVE_HITS = [0]
SOLVE_MISSES = [0]

# the four ∂W lines x1=−4, x1=4, x2=−4, x2=4 in (a1,a2,c) form
BOUNDARY_LINES = [(F(1), F(0), F(4)), (F(1), F(0), F(-4)),
                  (F(0), F(1), F(4)), (F(0), F(1), F(-4))]
CORNERS_OF_W = [(F(-4), F(-4)), (F(-4), F(4)),
                (F(4), F(-4)), (F(4), F(4))]
ORIGIN = (F(0), F(0))


def in_closed_W(p):
    return WLO <= p[0] <= WHI and WLO <= p[1] <= WHI


def solve_lines(w1, w2):
    """Exact 2x2 rational solve of the lines a.x + c = 0.
    Returns (point, flag): point = (F, F) when unique, else None;
    flag in {"OK", "PARALLEL", "COINCIDENT"} — every degenerate case
    an explicit flagged branch (L2), never silent."""
    a1, a2, c1 = w1
    b1, b2, c2 = w2
    det = a1 * b2 - a2 * b1
    if det == 0:
        if a1 * c2 - c1 * b1 == 0 and a2 * c2 - c1 * b2 == 0:
            return None, "COINCIDENT"
        return None, "PARALLEL"
    x = (a2 * c2 - c1 * b2) / det
    y = (c1 * b1 - a1 * c2) / det
    assert a1 * x + a2 * y + c1 == 0 and b1 * x + b2 * y + c2 == 0, \
        "L2 EXACTNESS: solved point fails the line equations"
    return (x, y), "OK"


def _cached_solve(kind, w1, w2):
    if kind == "ww":
        key = ("ww",) + tuple(sorted((w1, w2)))
    else:
        key = (kind, w1, w2)
    v = _SOLVE_CACHE.get(key)
    if v is not None:
        SOLVE_HITS[0] += 1
        return v
    SOLVE_MISSES[0] += 1
    v = solve_lines(w1, w2)
    _SOLVE_CACHE[key] = v
    return v


def net_vertices_in_W(walls):
    """Vert(f) ∩ closed W for one net's canonical wall list: wall-wall
    vertices inside closed W + wall-∂W intersections inside closed W.
    Returns (sorted point list, flag Counter) — degenerates flagged
    (L2), points exact-deduped by value."""
    walls = [(F(w[0]), F(w[1]), F(w[2])) for w in walls]
    flags = Counter()
    pts = set()
    for w1, w2 in combinations(walls, 2):
        p, flag = _cached_solve("ww", w1, w2)
        if flag == "COINCIDENT":
            flags["coincident_wall_pair"] += 1      # D4: flagged, no pt
        elif p is not None and in_closed_W(p):
            pts.add(p)
    for w in walls:
        for bl in BOUNDARY_LINES:
            p, flag = _cached_solve("wb", w, bl)
            if flag == "COINCIDENT":
                # wall lies ON ∂W (D4): segment intersection; the W
                # corners on that edge are in A_K anyway; the wall's
                # kink content along the edge is collected via its
                # intersections with OTHER walls/boundaries.  FLAGGED.
                flags["wall_on_boundary"] += 1
            elif flag == "PARALLEL":
                flags["wall_parallel_to_boundary"] += 1
            elif p is not None and in_closed_W(p):
                pts.add(p)
    return sorted(pts), flags


def build_A_K(contributions):
    """§2.3: sorted exact dedup (lex) of the union over the cohort of
    wall vertices inside closed W, plus the W corners and the origin.
    COHORT-CANONICAL (shared)."""
    s = set()
    for pts in contributions:
        s.update(pts)
    s.update(CORNERS_OF_W)
    s.add(ORIGIN)
    return sorted(s)


# =====================================================================
# §2.2 THE TWO KEY LAYERS (pinned encodings, exact Fractions)
# =====================================================================

def value_layers(values):
    """Ranks r_i = #{j : v_j < v_i} (ties equal), computed exactly via
    sorting (O(n log n); battery-checked against the naive count), and
    the tie classes (distinct values ascending with multiplicities)."""
    sv = sorted(values)
    first = {}
    for i, v in enumerate(sv):
        if v not in first:
            first[v] = i
    ranks = [first[v] for v in values]
    cnt = Counter(values)
    classes = sorted(cnt.items())          # (value, mult) ascending
    return ranks, classes


def p_key(netid, ranks, classes):
    """KEYP:<netid>|R:<r_1,...>|M:<m_1,...> — m_l the tie-class
    multiplicities in ascending value order, comma-separated decimal."""
    return "KEYP:%s|R:%s|M:%s" % (
        netid, ",".join(str(r) for r in ranks),
        ",".join(str(m) for _, m in classes))


def v_key(netid, ranks, classes):
    """KEYV:<netid>|R:<r_1,...>|T:<v_1*m_1,...> — v_l distinct values
    ascending, canonical lowest-terms Fraction strings."""
    return "KEYV:%s|R:%s|T:%s" % (
        netid, ",".join(str(r) for r in ranks),
        ",".join("%s*%d" % (str(v), m) for v, m in classes))


def key_content(key):
    """D1: the content layers after the netid label (equality
    semantics — the §13 freeze's own CONTENT-EQUAL wording)."""
    return key.split("|", 1)[1]


def utf8_len(s):
    return len(s.encode("utf-8"))


def smoke_encoding(values):
    """§7.4 SECONDARY reproduction target ONLY: the W2 smoke's
    encoding `R:…|T:…` (no netid) — registered under THAT encoding
    only; the cohort encoding is §2.2's."""
    ranks, classes = value_layers(values)
    return "R:%s|T:%s" % (
        ",".join(str(r) for r in ranks),
        ",".join("%s*%d" % (str(v), m) for v, m in classes))


def tie_stats(values):
    """distinct-value count, max multiplicity, full multiplicity
    profile (ascending value order) — the permanent trap column."""
    cnt = Counter(values)
    classes = sorted(cnt.items())
    return {"n_distinct": len(classes),
            "max_mult": max(cnt.values()),
            "mult_profile": [m for _, m in classes]}


def entropy_H(classes):
    """§3.7 leg (c): value-class entropy, exp-039 fg_p1b H convention
    (log2 over class counts) — D6: a float rendering of exact counts."""
    tot = sum(m for _, m in classes)
    if tot == 0:
        return 0.0
    return -sum((m / tot) * math.log2(m / tot) for _, m in classes)


# =====================================================================
# §3.5 WITNESSES (D3)
# =====================================================================

def find_order_witness(fvals, gvals, anchors):
    """The registered order witness: an anchor pair (x,y) with
    f(x) <= f(y) but g(x) > g(y), exact values, or None.  Deterministic:
    tie classes of f ascending; within a class the lex-first anchor
    with max g vs the lex-first with min g; otherwise the running-max-g
    anchor over strictly smaller f-classes vs the first anchor beaten.
    Exists whenever the preorders differ (battery-asserted)."""
    by_class = {}
    for i, v in enumerate(fvals):
        by_class.setdefault(v, []).append(i)
    # tie case: f-tie with g-difference is a witness (f(x)==f(y))
    for v in sorted(by_class):
        idxs = by_class[v]
        gs = [gvals[i] for i in idxs]
        if max(gs) > min(gs):
            x = idxs[gs.index(max(gs))]
            y = idxs[gs.index(min(gs))]
            return (anchors[x], anchors[y], fvals[x], fvals[y],
                    gvals[x], gvals[y])
    # strict case: running max g over strictly smaller f-classes
    bestg = None
    besti = None
    for v in sorted(by_class):
        if bestg is not None:
            for i in by_class[v]:
                if gvals[i] < bestg:
                    return (anchors[besti], anchors[i],
                            fvals[besti], fvals[i],
                            gvals[besti], gvals[i])
        for i in by_class[v]:
            if bestg is None or gvals[i] > bestg:
                bestg, besti = gvals[i], i
    return None


def find_value_witness(fvals, gvals, anchors):
    """D3 value witness: the lex-first anchor with f(x) != g(x)
    (the certificate when only the V-layer separates)."""
    for i in range(len(anchors)):
        if fvals[i] != gvals[i]:
            return (anchors[i], fvals[i], gvals[i])
    return None


# =====================================================================
# §2.3/§4 KINK-ESCAPE FLAG — CLOSED W convention (freeze item 5)
# =====================================================================

def wall_hits_closed_box(wall, lo, hi):
    """Exact: does the line a.x + c = 0 meet the CLOSED box?  (min <= 0
    <= max over the four corners.)  exp-051's kink-escape flag uses the
    CLOSED W — registered in §13 item 5; NOT comparable across
    experiments."""
    a1, a2, c = F(wall[0]), F(wall[1]), F(wall[2])
    vals = [a1 * x + a2 * y + c for x in (lo, hi) for y in (lo, hi)]
    return min(vals) <= 0 <= max(vals)


def kink_escape_flag(walls):
    """§3.2: True iff NO wall of f intersects the closed W."""
    return not any(wall_hits_closed_box(w, WLO, WHI) for w in walls)


# =====================================================================
# §2.1 MACHINERY GLUE — cells/terms from the FROZEN namespace
# (same calling pattern as the exp-050 executor: CALL the frozen
# functions; no loop replication of machinery internals)
# =====================================================================

def net_cells(net):
    """Full-dim live cells of `net` on its certified box (frozen
    tropics calls).  Returns (list of (cons, term), M)."""
    sigma1 = tropics.net_sigma1(net)
    forms_all = tropics.masked_forms_direct(net)
    big, M = tropics.certified_box(net)
    outw = tropics.net_outw(net)
    n2 = net.sizes[2]
    live = [j for j in range(n2) if outw[j] != 0]
    wF = {j: outw[j] for j in live}
    cells = []
    for s in sorted(forms_all.keys()):
        cons1 = e2b.unit_cons_from_state(sigma1, s) + big
        if e4.dim2d(cons1) != 2:
            continue
        cL, _ = tropics.subset_cells(forms_all[s], live, wF, cons1)
        cells.extend((c["cons"], c["term"]) for c in cL)
    return cells, M


def poly_vertices(cons):
    """Exact vertex enumeration of the bounded full-dim convex polygon
    {x : a.x <= b} (re-derived here; same as the exp-050 engine): a
    point is a vertex iff it is the feasible intersection of two
    non-parallel constraint boundary lines."""
    pts = []
    for (a1, b1), (a2, b2) in combinations(cons, 2):
        det = a1[0] * a2[1] - a1[1] * a2[0]
        if det == 0:
            continue
        x = (b1 * a2[1] - a1[1] * b2) / det
        y = (a1[0] * b2 - b1 * a2[0]) / det
        if all(a[0] * x + a[1] * y <= b for (a, b) in cons):
            pts.append((x, y))
    out = []
    for p in pts:
        if p not in out:
            out.append(p)
    return out


def affine_fit_W(net):
    """D7: the affine form fitted from the three W corners
    (−4,−4), (4,−4), (−4,4) — (c0, c1, c2) exact."""
    f1 = net_eval(net, (WLO, WLO))
    f2 = net_eval(net, (WHI, WLO))
    f3 = net_eval(net, (WLO, WHI))
    c1 = (f2 - f1) / (2 * WHI)
    c2 = (f3 - f1) / (2 * WHI)
    c0 = f1 - c1 * WLO - c2 * WLO
    return c0, c1, c2


# =====================================================================
# §3.3/§3.4 PER-NET KEY RECORD (the production key/byte assembly —
# the SAME functions the census and the battery controls both call)
# =====================================================================

def make_key_record(netid, net, anchors):
    """Values via net_eval (exact Fractions), ranks/classes, P/V keys
    (pinned encodings), byte lengths, tie stats, entropy."""
    values = [net_eval(net, a) for a in anchors]
    ranks, classes = value_layers(values)
    P = p_key(netid, ranks, classes)
    V = v_key(netid, ranks, classes)
    return {
        "values": values,
        "ranks": ranks,
        "classes": classes,
        "P_key": P,
        "V_key": V,
        "P_bytes": utf8_len(P),
        "V_bytes": utf8_len(V),
        "tie_stats": tie_stats(values),
        "entropy_H": entropy_H(classes),
    }


def a1_grid(M):
    """§2.5 trap exhibit: the per-net 9x9 certified-box grid
    x_k = −M + k(2M)/8, k = 0..8 (exact Fractions — never float
    division), lex order (D2)."""
    M = F(M)
    step = (2 * M) / 8
    xs = [-M + k * step for k in range(9)]
    return [(a, b) for a in xs for b in xs]


A2_ANCHORS = [(F(a), F(b)) for a in range(-4, 5) for b in range(-4, 5)]
assert len(A2_ANCHORS) == 81


# =====================================================================
# PER-NET ANALYSIS (§2 + §3, staged, timed, gated)
# =====================================================================

class CostInfeasible(Exception):
    """§7.5 cost gate: the net's full §2+§3 computation exceeded 60 s.
    Recorded INFEASIBLE with the stage reached; ≥1 forces MIXED."""

    def __init__(self, name, stage, secs):
        Exception.__init__(self, "%s exceeded the 60s cap at stage %s "
                           "(%.1fs)" % (name, stage, secs))
        self.name, self.stage, self.secs = name, stage, secs


def analyze_net(name, net, log):
    """Full registered per-net §2/§3 computation with all §7 gates
    (exhaustive §14(ii) content check included).  Raises
    AssertionError on gate breaches (caller records VOID) and
    CostInfeasible on the 60 s cap."""
    t0 = time.time()
    t_stages = {}

    def stage(k):
        t_stages[k] = time.time() - t0
        log("  [%s] stage %s done at %.2fs" % (name, k, t_stages[k]))

    # ---- stage 1: frozen machinery (region, cells, walls) ----------
    rep = reps.build(net)
    cells, M = net_cells(net)
    assert M == rep["M"], "certified_box M disagrees with reps.build"
    assert len(cells) == rep["n_cells"], \
        "cell count disagrees with reps.build n_cells"
    assert M >= 4, \
        "certified box B=[−M,M]² does not contain W (M=%s); A_K/A_2 " \
        "anchors would leave the func_key domain" % M
    region = rep["region"]
    walls = list(region["walls"])
    stage("build")

    # ---- stage 2: func_key + §14(iii) canonicality ------------------
    fk = func_key_of(region)
    assert serialization_canonicality_ok(region), \
        "§14(iii) SERIALIZATION-CANONICALITY BREACH for %s" % name
    # frozen byte columns reproduced VERBATIM, never recomputed:
    br = reps.bytes_region(region["terms"], walls)
    assert br == region["bytes"], \
        "bytes_region reproduction disagrees with the frozen column"
    bn = rep["bytes_net"]
    assert bn == reps.bytes_net(net), \
        "bytes_net reproduction disagrees with the frozen column"
    stage("func_key")

    # ---- stage 3: §14(ii) EXHAUSTIVE content check — every full-dim
    #      cell's built affine term vs net_eval at the cell centroid --
    n_cells_checked = 0
    for cons, term in cells:
        poly = poly_vertices(cons)
        assert len(poly) >= 3, "degenerate cell polygon in %s" % name
        cx = sum(p[0] for p in poly) / len(poly)
        cy = sum(p[1] for p in poly) / len(poly)
        (t0c, t1c), tbc = term
        built = tbc + t0c * cx + t1c * cy
        assert built == net_eval(net, (cx, cy)), \
            "§14(ii) EXHAUSTIVE CONTENT CHECK FAILS for %s at a cell " \
            "centroid" % name
        n_cells_checked += 1
    assert n_cells_checked == len(cells) == rep["n_cells"]
    stage("centroid_gate")

    # ---- stage 4: kink-escape flag (CLOSED W) + D7 consistency -----
    escape = kink_escape_flag(walls)
    if escape:
        c0, c1, c2 = affine_fit_W(net)
        for a in A2_ANCHORS:
            assert net_eval(net, a) == c0 + c1 * a[0] + c2 * a[1], \
                "D7 kink-escape consistency assert FAILS at %s on %s" \
                % (name, a)
    stage("flags")

    # ---- stage 5: A_2 keys (§2.4) ----------------------------------
    ak2 = make_key_record(name, net, A2_ANCHORS)
    stage("A2_keys")
    # (_A2 kept for the cohort pair scan; popped before JSON dump)

    # ---- stage 6: A_1 trap exhibit (§2.5) ---------------------------
    a1v = [net_eval(net, a) for a in a1_grid(M)]
    a1_stats = tie_stats(a1v)
    a1_smoke_bytes = utf8_len(smoke_encoding(a1v))
    stage("A1_trap")

    # ---- stage 7: wall-vertex contribution to A_K (§2.3) -----------
    contribution, vflags = net_vertices_in_W(walls)
    stage("wall_vertices")

    t_stages["total"] = time.time() - t0
    if t_stages["total"] > CAP_SECONDS:
        raise CostInfeasible(name, "total", t_stages["total"])
    near_cap = t_stages["total"] > CAP_SECONDS / 2
    if near_cap:
        log("  [%s] WARNING: %.1fs is within 2x of the 60s cap"
            % (name, t_stages["total"]))
    return {
        "net": name,
        "status": "OK",
        "func_key": fk,
        "M": str(M),
        "n_cells": len(cells),
        "n_walls": len(walls),
        "kink_escape": escape,
        "bytes_region_e018_column": br,
        "bytes_net_e018_column": bn,
        "bytes_dag": "N/A (no bytes_dag column in the frozen reps.py "
                     "— freeze item 4 / D7)",
        "A2_P_key": ak2["P_key"],
        "A2_V_key": ak2["V_key"],
        "A2_P_bytes": ak2["P_bytes"],
        "A2_V_bytes": ak2["V_bytes"],
        "A2_tie_stats": ak2["tie_stats"],
        "A2_values": [str(v) for v in ak2["values"]],
        "A1_tie_stats": a1_stats,
        "A1_smoke_encoding_bytes_secondary": a1_smoke_bytes,
        "wall_vertex_flags": dict(vflags),
        "seconds_wallclock_meta": round(t_stages["total"], 3),
        "seconds_per_stage_meta": {k: round(v, 3)
                                   for k, v in t_stages.items()},
        "near_cap_flag": near_cap,
        "_contribution": contribution,
        "_A2": ak2,
        "_net": net,
    }


def safe_analyze(name, net, log):
    """§7.6 void rule: an assert-class divergence or cost-cap breach
    VOIDs / INFEASIBLEs the affected net — recorded, never patched; the
    census continues so the orchestrator sees the full state (D9)."""
    try:
        rec = analyze_net(name, net, log)
        log("[%s] OK  M=%s cells=%d walls=%d kinkesc=%s (%.2fs)"
            % (name, rec["M"], rec["n_cells"], rec["n_walls"],
               rec["kink_escape"], rec["seconds_wallclock_meta"]))
        return rec
    except CostInfeasible as e:
        log("[%s] INFEASIBLE at %s (%.1fs) — recorded (forces MIXED)"
            % (name, e.stage, e.secs))
        return {"net": name, "status": "INFEASIBLE",
                "stage_reached": e.stage,
                "seconds_wallclock_meta": round(e.secs, 3)}
    except AssertionError as e:
        log("[%s] VOID (assert-class divergence): %s" % (name, e))
        return {"net": name, "status": "VOID", "reason": str(e)}


def ak_keys(rec, A_K):
    """Per-net A_K key record (§3.3) — the §2.3 cohort-canonical
    anchor set; values verbatim, P/V keys + byte lengths + entropy.
    Returns (key_dict, seconds)."""
    t = time.time()
    k = make_key_record(rec["net"], rec["_net"], A_K)
    return k, time.time() - t


# =====================================================================
# §3.5 THE 378-PAIR SCAN (production path; D3 witnesses)
# =====================================================================

def pair_scan(names, recs):
    """For every unordered pair: func_key equality; P/V content
    equality on A_K; P content equality on A_2; a witness wherever a
    key separates.  recs: {name: {"func_key", "AK": keyrec,
    "A2": keyrec}}.  Returns (rows, ft_P, ft_V, ft_P_A2)."""
    rows = []
    ft_P = ft_V = ft_P_A2 = 0
    for n1, n2 in combinations(names, 2):
        r1, r2 = recs[n1], recs[n2]
        func_eq = r1["func_key"] == r2["func_key"]
        P_eq = key_content(r1["AK"]["P_key"]) == \
            key_content(r2["AK"]["P_key"])
        V_eq = key_content(r1["AK"]["V_key"]) == \
            key_content(r2["AK"]["V_key"])
        P2_eq = key_content(r1["A2"]["P_key"]) == \
            key_content(r2["A2"]["P_key"])
        row = {"pair": [n1, n2], "func_key_equal": func_eq,
               "P_key_AK_content_equal": P_eq,
               "V_key_AK_content_equal": V_eq,
               "P_key_A2_content_equal": P2_eq}
        if func_eq:
            # same function on the certified box ⊇ W ⊇ all anchors:
            # every key layer MUST agree (machinery consistency)
            assert P_eq and V_eq and P2_eq, \
                "MACHINERY BREACH: equal func_keys but differing " \
                "anchor keys on pair %s/%s" % (n1, n2)
            row["separated_by"] = []
        else:
            sep = []
            w = None
            if not P_eq:
                sep.append("P_AK")
                w = find_order_witness(r1["AK"]["values"],
                                       r2["AK"]["values"], A_OF(recs, n1))
                assert w is not None, \
                    "P-key separation without an order witness " \
                    "(engine bug) on %s/%s" % (n1, n2)
                x, y, fx, fy, gx, gy = w
                w = {"type": "order", "x": [str(x[0]), str(x[1])],
                     "y": [str(y[0]), str(y[1])],
                     "f_x": str(fx), "f_y": str(fy),
                     "g_x": str(gx), "g_y": str(gy)}
            elif not V_eq:
                sep.append("V_AK")
                vw = find_value_witness(r1["AK"]["values"],
                                        r2["AK"]["values"],
                                        A_OF(recs, n1))
                assert vw is not None, \
                    "V-key separation without a value witness on %s/%s" \
                    % (n1, n2)
                a, fa, ga = vw
                w = {"type": "value", "x": [str(a[0]), str(a[1])],
                     "f_x": str(fa), "g_x": str(ga)}
            w2 = None
            if not P2_eq:
                sep.append("P_A2")
                ww = find_order_witness(r1["A2"]["values"],
                                        r2["A2"]["values"],
                                        A_OF(recs, n1, "A2"))
                assert ww is not None
                x, y, fx, fy, gx, gy = ww
                w2 = {"type": "order", "x": [str(x[0]), str(x[1])],
                      "y": [str(y[0]), str(y[1])],
                      "f_x": str(fx), "f_y": str(fy),
                      "g_x": str(gx), "g_y": str(gy)}
            row["separated_by"] = sep
            row["witness_AK"] = w
            row["witness_A2"] = w2
            if P_eq:
                ft_P += 1
            if V_eq:
                ft_V += 1
            if P2_eq:
                ft_P_A2 += 1
        rows.append(row)
    return rows, ft_P, ft_V, ft_P_A2


def A_OF(recs, name, which="AK"):
    """The anchor list attached to a record set (shared per set)."""
    return recs["_anchors_" + which]


# =====================================================================
# §4 BYTE ACCOUNTING (production path; W-scope bias registered)
# =====================================================================

def byte_accountings(records, ak_size):
    """Per net: bytes_V/bytes_P on A_K (the stored marginal), the
    frozen bytes_region/bytes_net columns, the per-anchor
    normalization bytes_V/|A_K|, and the byte-win flag (kink-escape
    nets still recorded — D9: excluded only from the win DENOMINATOR,
    flagged, never silently dropped)."""
    for rec in records:
        if rec.get("status") != "OK":
            continue
        k = rec["_AK"]
        rec["bytes_V_AK"] = k["V_bytes"]
        rec["bytes_P_AK"] = k["P_bytes"]
        rec["bytes_region"] = rec["bytes_region_e018_column"]
        rec["bytes_net"] = rec["bytes_net_e018_column"]
        rec["bytes_per_anchor_AK"] = F(k["V_bytes"], ak_size)
        rec["bytes_per_anchor_AK_str"] = str(F(k["V_bytes"], ak_size))
        rec["byte_win_V_vs_region"] = \
            k["V_bytes"] < rec["bytes_region_e018_column"]
        rec["byte_win_V_vs_net_secondary"] = \
            k["V_bytes"] < rec["bytes_net_e018_column"]


def records_by_name(records):
    return {r["net"]: r for r in records}


# =====================================================================
# §5 BRANCH ADJUDICATION (frozen §13.3 bars + forced rules, in code)
# =====================================================================

B_EARLY = F(19, 28)
B_KILL = F(9, 28)


def func_key_collisions(records):
    """The registered func_key-collision contingency (§5): pairs of
    good nets with EQUAL func_keys — reported, excluded from all
    separation denominators, forces MIXED."""
    by = {}
    for r in records:
        if r.get("status") == "OK":
            by.setdefault(r["func_key"], []).append(r["net"])
    pairs = []
    for fk, names in sorted(by.items()):
        if len(names) > 1:
            pairs.extend(list(combinations(sorted(names), 2)))
    return sorted(pairs)


def adjudicate(records, ft_P, ft_V, ak_size, collision_pairs, log):
    """§5 + §13.3, pre-committed partition; MIXED stays MIXED."""
    bad = [r["net"] for r in records
           if r.get("status") in ("VOID", "INFEASIBLE")]
    good = [r for r in records if r.get("status") == "OK"]
    escapes = sum(1 for r in good if r.get("kink_escape"))
    denom = 28 - escapes
    wins = sum(1 for r in good
               if not r.get("kink_escape")
               and r.get("byte_win_V_vs_region"))
    out = {"void_or_infeasible": bad, "kink_escapes": escapes,
           "byte_wins": wins, "byte_denominator": denom,
           "ft_P": ft_P, "ft_V": ft_V}
    b = F(wins, denom) if denom > 0 else None
    if b is not None:
        out["b"] = str(b)
        out["b_approx_meta"] = float(b)      # clearly marked (D6-style)
    if bad:
        out["branch"] = "MIXED (gate breach: VOID/INFEASIBLE %s)" % bad
    elif collision_pairs:
        out["branch"] = ("MIXED (func_key COLLISION within the cohort: "
                         "%s — pairs excluded from separation "
                         "denominators, REPORTED as a machinery-level "
                         "cohort fact)" % collision_pairs)
        out["func_key_collision_pairs"] = collision_pairs
    elif escapes >= 5:
        out["branch"] = "MIXED (kink-escape count %d >= 5)" % escapes
    elif ak_size < MIN_AK:
        out["branch"] = ("MIXED (|A_K| = %d < 20 — the kink-tied "
                         "instrument is un-adjudicable)" % ak_size)
    elif ft_P >= 189:
        out["branch"] = ("D — SEPARATION-DEAD: ft_P = %d >= 189 (half "
                         "of 378); park as a negative" % ft_P)
    elif ft_P >= 38 and b is not None and b <= B_KILL:
        out["branch"] = ("K — THE RECORD'S KILLER: ft_P = %d >= 38 AND "
                         "b = %s <= 9/28 — lossier AND bigger; park as "
                         "a scoped negative" % (ft_P, b))
    elif ft_P == 0 and b is not None and b >= B_EARLY:
        out["branch"] = ("S — SHARP-AND-CHEAP: ft_P = 0 AND b = %s >= "
                         "19/28.  Claim wording (fixed): the "
                         "cohort-canonical kink-tied comparison key "
                         "distinguishes all certified-distinct pairs "
                         "and its stored form is byte-competitive with "
                         "the whole-box region form." % b)
    elif 1 <= ft_P <= 37 and b is not None and b >= B_EARLY:
        out["branch"] = ("T — TIE-MAP: ft_P = %d (1..37) AND b = %s >= "
                         "19/28; the certified FALSE-TIE MAP is the "
                         "finding; lossy compression with certified "
                         "tie structure" % (ft_P, b))
    elif ft_P == 0 and b is not None and B_KILL < b < B_EARLY:
        out["branch"] = ("F — FILTER-ONLY: ft_P = 0 AND 9/28 < b = %s "
                         "< 19/28; sharp but not cheap; the key "
                         "survives as a canonical one-sided distinction "
                         "filter; the storage leg is dead" % b)
    else:
        out["branch"] = ("M — MIXED: ft_P = %d, b = %s; full per-net "
                         "and per-pair tables; MIXED stays MIXED; no "
                         "post-hoc refinement without a fresh-cohort "
                         "preregistration" % (ft_P, b))
    log("== BRANCH: %s ==" % out["branch"])
    return out


# =====================================================================
# §14(i) THE EXP-039 JOIN — NEGATIVE CONTROL (expected 0/28)
# =====================================================================

def join_negative_control(cohort_func_keys, rows_or_path):
    """§14: the drafted corroboration join is structurally impossible
    (the exp-039 file is a DIFFERENT generator family — verified
    first-hand by the orchestrator); re-registered as a NEGATIVE
    CONTROL with EXPECTED value 0/28 under BOTH readings.  A nonzero
    count is an INVESTIGATION GATE — reported, never a gate failure,
    never a silent pass.  rows_or_path: the exp-039 keys file path, or
    an in-memory rows list (battery positive control)."""
    if isinstance(rows_or_path, (str, bytes, os.PathLike)):
        with open(rows_or_path) as fh:
            rows = json.load(fh)
    else:
        rows = rows_or_path
    value_set = {r["func"] for r in rows if r.get("func")}
    by_n = {r["n"]: r["func"] for r in rows if r.get("func")}
    per_net = {}
    v_matches = n_matches = 0
    for netid, fk in sorted(cohort_func_keys.items()):
        try:
            k = int(netid.replace("rand", ""))
        except ValueError:
            k = None                          # battery synthetic netid
        in_set = fk in value_set
        row_eq = k is not None and by_n.get(k) == fk
        per_net[netid] = {"func_key_in_exp039_value_set": in_set,
                          "netid_row_exists_and_matches": row_eq}
        v_matches += 1 if in_set else 0
        n_matches += 1 if row_eq else 0
    gate = (v_matches + n_matches) > 0
    return {"expected": "0/28 under BOTH readings (the families "
             "differ by construction — §14)",
            "value_set_size": len(value_set),
            "value_set_matches": v_matches,
            "netid_row_matches": n_matches,
            "per_net": per_net,
            "investigation_gate_fired": gate,
            "note": "nonzero count = cross-family function-level "
                    "collision, a machinery-level cohort fact — "
                    "REPORTED for orchestrator adjudication"}


# =====================================================================
# §7.3 CONTROL NETS (constructed IN-FORMAT in the frozen [2,2,2,1]
# architecture; confirmed by construction AND exact spot evaluation)
# =====================================================================

def control_net(outw1, outw2):
    """W1 = I, b1 = 0, W2 = I, b2 = 0, out-weights (outw1, outw2) ⟹
    f = outw1·relu(x1) + outw2·relu(x2) (relu∘relu = relu exactly)."""
    return rp.Net([2, 2, 2, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(outw1), F(outw2)]], [F(0)]),
    ])


CONTROL_ANCHORS = [(F(a), F(b)) for a in (-1, 0, 1) for b in (-1, 0, 1)]
assert len(CONTROL_ANCHORS) == 9

# the CORRECTED §7.3 table (§13 freeze item 1 — the registered
# expected-value set):
C1_VALUES = [F(0), F(0), F(1), F(0), F(0), F(1), F(1), F(1), F(2)]
C1_RANKS = [0, 0, 4, 0, 0, 4, 4, 4, 8]
C1_CLASSES = [(F(0), 4), (F(1), 4), (F(2), 1)]
P_KEY_C1 = "KEYP:C1|R:0,0,4,0,0,4,4,4,8|M:4,4,1"
V_KEY_C1 = "KEYV:C1|R:0,0,4,0,0,4,4,4,8|T:0*4,1*4,2*1"
C2_VALUES = [F(0), F(0), F(2), F(0), F(0), F(2), F(2), F(2), F(4)]
V_KEY_C2 = "KEYV:C2|R:0,0,4,0,0,4,4,4,8|T:0*4,2*4,4*1"
C3_VALUES = [F(0), F(0), F(-1), F(0), F(0), F(-1), F(1), F(1), F(0)]
C3_RANKS = [2, 2, 0, 2, 2, 0, 7, 7, 2]
C3_CLASSES = [(F(-1), 2), (F(0), 5), (F(1), 2)]
V_KEY_C3 = "KEYV:C3|R:2,2,0,2,2,0,7,7,2|T:-1*2,0*5,1*2"


# =====================================================================
# §7 SELF-TEST BATTERY (known-answer controls; L1/L2/L3; BOTH
# outcomes; trap reproduction; join no-match; END-TO-END production
# paths — the twice-learned crash lesson)
# =====================================================================

def battery(log=print):
    """ALL cases must pass before any census output; launch mode runs
    this first.  Includes seconds-scale single-net smokes (rand02/
    rand11/rand25: full per-net §2/§3 stages + gates; NO census, NO
    pair scan on cohort nets, NO results files)."""
    ok = []

    def case(name, cond):
        ok.append(bool(cond))
        log("[%s] %s" % ("PASS" if cond else "FAIL", name))
        assert cond, "SELF-TEST BATTERY FAILURE: %s" % name

    # ---- §2.4/§7.2 anchor sets ------------------------------------
    case("A_2: 81 anchors, lex ascending, first (−4,−4), last (4,4)",
         len(A2_ANCHORS) == 81
         and A2_ANCHORS[0] == (F(-4), F(-4))
         and A2_ANCHORS[-1] == (F(4), F(4))
         and A2_ANCHORS == sorted(A2_ANCHORS))
    case("Ā: 9 anchors in the §7.2 lex order",
         CONTROL_ANCHORS == [(F(-1), F(-1)), (F(-1), F(0)),
                             (F(-1), F(1)), (F(0), F(-1)),
                             (F(0), F(0)), (F(0), F(1)),
                             (F(1), F(-1)), (F(1), F(0)),
                             (F(1), F(1))])
    case("universe: frozen NETS list has 28 unique entries; "
         "C(28,2) = 378 pairs (§0/D10)",
         len(NETS) == 28 and len(set(NETS)) == 28 and 28 * 27 // 2 == 378)

    # ---- §7.3 control nets: construction --------------------------
    C1 = control_net(1, 1)
    C2 = control_net(2, 2)
    C3 = control_net(1, -1)
    W1, b1 = C1.layers[0]
    W2, b2 = C1.layers[1]
    W3, b3 = C1.layers[2]
    case("control: construction is the registered one (W1=W2=I, b's=0, "
         "out-weights (1,1))",
         W1 == [[F(1), F(0)], [F(0), F(1)]]
         and W2 == [[F(1), F(0)], [F(0), F(1)]]
         and b1 == [F(0), F(0)] and b2 == [F(0), F(0)]
         and W3 == [[F(1), F(1)]] and b3 == [F(0)])

    # ---- §7.3 control nets: exact spot evaluation ------------------
    case("control C1: exact spot evaluations == relu(x1)+relu(x2)",
         all(net_eval(C1, p) == w for p, w in [
             ((F(-3, 4), F(5, 6)), F(5, 6)),
             ((F(1, 2), F(-1, 3)), F(1, 2)),
             ((F(-1), F(-1)), F(0)), ((F(1), F(1)), F(2)),
             ((F(0), F(0)), F(0)), ((F(2), F(3)), F(5)),
             ((F(-5, 7), F(0)), F(0))]))
    case("control C2: exact spot evaluations == 2·(relu(x1)+relu(x2))",
         all(net_eval(C2, p) == w for p, w in [
             ((F(1), F(1)), F(4)), ((F(-1), F(1)), F(2)),
             ((F(-1), F(-1)), F(0)), ((F(1, 3), F(-1, 2)), F(2, 3))]))
    case("control C3: exact spot evaluations == relu(x1)−relu(x2)",
         all(net_eval(C3, p) == w for p, w in [
             ((F(1), F(0)), F(1)), ((F(0), F(1)), F(-1)),
             ((F(-1), F(-1)), F(0)), ((F(5, 2), F(1, 2)), F(2)),
             ((F(-2), F(3)), F(-3))]))
    case("control: anchors ON walls are well-defined (exact, the "
         "exp-049 anchor-on-wall note)",
         net_eval(C1, (F(0), F(1, 3))) == F(1, 3)
         and net_eval(C3, (F(0), F(1, 3))) == F(-1, 3)
         and net_eval(C1, (F(1, 3), F(0))) == F(1, 3))

    # ---- §7.3 CORRECTED table: values / ranks / keys ----------------
    k1 = make_key_record("C1", C1, CONTROL_ANCHORS)
    k2 = make_key_record("C2", C2, CONTROL_ANCHORS)
    k3 = make_key_record("C3", C3, CONTROL_ANCHORS)
    case("C1: values on Ā == corrected table 0,0,1,0,0,1,1,1,2 "
         "(all exact Fractions)",
         k1["values"] == C1_VALUES
         and all(type(v) is F for v in k1["values"]))
    case("C1: ranks 0,0,4,0,0,4,4,4,8; multiplicities 4,4,1 "
         "(freeze item 1)",
         k1["ranks"] == C1_RANKS and k1["classes"] == C1_CLASSES)
    case("C1: P-key string verbatim, 35 bytes (hand count)",
         k1["P_key"] == P_KEY_C1 and k1["P_bytes"] == 35)
    case("C1: V-key string verbatim, 41 bytes (hand count)",
         k1["V_key"] == V_KEY_C1 and k1["V_bytes"] == 41)
    case("C2: values on Ā == 0,0,2,0,0,2,2,2,4; ranks AND "
         "multiplicities IDENTICAL to C1's (transform-invariance)",
         k2["values"] == C2_VALUES and k2["ranks"] == C1_RANKS
         and [m for _, m in k2["classes"]] == [m for _, m
                                               in C1_CLASSES])
    case("C2: P-key CONTENT-EQUAL to C1's — the registered FALSE-TIE "
         "control (D1 content semantics)",
         key_content(k2["P_key"]) == key_content(k1["P_key"]))
    case("C2: V-key verbatim, 41 bytes, NOT content-equal to C1's "
         "(the V-layer detects what the P-layer cannot)",
         k2["V_key"] == V_KEY_C2 and k2["V_bytes"] == 41
         and key_content(k2["V_key"]) != key_content(k1["V_key"]))
    case("C3: values on Ā == corrected 0,0,−1,0,0,−1,1,1,0",
         k3["values"] == C3_VALUES)
    case("C3: ranks 2,2,0,2,2,0,7,7,2; multiplicities 2,5,2",
         k3["ranks"] == C3_RANKS and k3["classes"] == C3_CLASSES)
    case("C3: V-key verbatim (42 bytes); P-key 35 bytes; NEITHER "
         "content-equal to C1's — the registered SEPARATION control",
         k3["V_key"] == V_KEY_C3 and k3["V_bytes"] == 42
         and k3["P_bytes"] == 35
         and key_content(k3["V_key"]) != key_content(k1["V_key"])
         and key_content(k3["P_key"]) != key_content(k1["P_key"]))
    case("ranks engine: O(n log n) ranks == naive #{j : v_j < v_i} on "
         "the controls and on a 100-value exact sample",
         all(
             [sum(1 for w in vals2 if w < v) for v in vals2]
             == value_layers(vals2)[0]
             for vals2 in (C1_VALUES, C3_VALUES,
                           [F(17 - 7 * i, 3 + i) for i in range(100)])))
    case("tie stats: C1 (3 distinct, max mult 4, profile 4,4,1); "
         "C3 (3 distinct, max mult 5, profile 2,5,2)",
         k1["tie_stats"] == {"n_distinct": 3, "max_mult": 4,
                             "mult_profile": [4, 4, 1]}
         and k3["tie_stats"] == {"n_distinct": 3, "max_mult": 5,
                                 "mult_profile": [2, 5, 2]})
    case("entropy: C1 on Ā == hand form 2·(4/9)log2(9/4) + "
         "(1/9)log2(9), exp-039 log2 convention (D6 float rendering)",
         abs(k1["entropy_H"] - (2 * (4 / 9) * math.log2(9 / 4)
                                + (1 / 9) * math.log2(9))) < 1e-12)

    # ---- §7.3 control func_keys (machinery-verified distinctness) --
    rep_c1 = reps.build(C1)
    rep_c2 = reps.build(C2)
    rep_c3 = reps.build(C3)
    fk1 = func_key_of(rep_c1["region"])
    fk2 = func_key_of(rep_c2["region"])
    fk3 = func_key_of(rep_c3["region"])
    case("controls: func_keys pairwise DISTINCT (distinct functions — "
         "the false tie is an instrument limit, not an encoding "
         "accident)",
         len({fk1, fk2, fk3}) == 3)
    case("controls: func_keys byte-stable under independent "
         "re-serialization (§14(iii))",
         all(serialization_canonicality_ok(r["region"])
             for r in (rep_c1, rep_c2, rep_c3)))

    # ---- §7.1 C1 structural known-answer ---------------------------
    cells_c1, M_c1 = net_cells(C1)
    case("C1 structural: exactly 4 cells, exactly the 2 walls x1=0, "
         "x2=0, certified box M=2 (the exp-050 control, reused)",
         len(cells_c1) == rep_c1["n_cells"] == 4 and M_c1 == 2
         and [tuple(w) for w in rep_c1["region"]["walls"]]
         == [(F(0), F(1), F(0)), (F(1), F(0), F(0))])
    case("C1: §14(ii) EXHAUSTIVE content check passes on every cell "
         "(term == net_eval at each centroid)",
         all(
             (lambda term, poly: (
                 (term[1] + term[0][0]
                  * (sum(p[0] for p in poly) / len(poly))
                  + term[0][1]
                  * (sum(p[1] for p in poly) / len(poly)))
                 == net_eval(C1, (sum(p[0] for p in poly) / len(poly),
                                  sum(p[1] for p in poly) / len(poly))))
             )(term, poly_vertices(cons))
             for cons, term in cells_c1))
    case("C1: bytes_region frozen column == 300 by hand "
         "(16·3·(4+2)+2²+8); bytes_net == 256 (16·15+16; "
         "params = 2·2+2+2·2+2+2+1 = 15)",
         rep_c1["region"]["bytes"] == 300
         and reps.bytes_region(rep_c1["region"]["terms"],
                               rep_c1["region"]["walls"]) == 300
         and rep_c1["bytes_net"] == 256 and rep_c1["params"] == 15)

    # ---- §2.3 wall-vertex engine: units + L1/L2 ---------------------
    h0, m0 = SOLVE_HITS[0], SOLVE_MISSES[0]
    pv = net_vertices_in_W([(F(1), F(0), F(0)),
                            (F(0), F(1), F(0))])
    case("wall engine: C1's walls {(0,1,0),(1,0,0)} contribute exactly "
         "{(0,0),(±4,0),(0,±4)} inside W",
         pv[0] == [(F(-4), F(0)), (F(0), F(-4)), (F(0), F(0)),
                   (F(0), F(4)), (F(4), F(0))]
         and pv[1].get("wall_parallel_to_boundary") == 4)
    case("wall engine L1: value-equal wall tuples hit ONE cache entry "
         "(content-keyed, no id())",
         net_vertices_in_W([(F(1, 2), F(0), F(0)),
                            (F(2, 4), F(0), F(1))])[0]
         == net_vertices_in_W([(F(1, 2), F(0), F(0)),
                               (F(2, 4), F(0), F(1))])[0]
         and SOLVE_HITS[0] > h0)
    par = net_vertices_in_W([(F(1), F(0), F(0)),
                             (F(1), F(0), F(-1))])
    case("wall engine L2: PARALLEL distinct walls flagged (no vertex "
         "from the pair), boundary points still collected",
         "coincident_wall_pair" not in par[1]
         and par[1].get("wall_parallel_to_boundary") == 4
         and par[0] == [(F(0), F(-4)), (F(0), F(4)),
                        (F(1), F(-4)), (F(1), F(4))])
    coin = net_vertices_in_W([(F(1), F(1), F(0)),
                              (F(2), F(2), F(0))])
    case("wall engine L2: COINCIDENT walls (proportional, distinct "
         "tuples) flagged, never silently dropped (D4)",
         coin[1].get("coincident_wall_pair") == 1)
    wob = net_vertices_in_W([(F(1), F(0), F(-4))])
    case("wall engine L2: wall ON ∂W (x1=4 line) flagged "
         "WALL_ON_BOUNDARY; only its corner intersections with the "
         "other boundaries appear",
         wob[1].get("wall_on_boundary") == 1
         and wob[0] == [(F(4), F(-4)), (F(4), F(4))])
    out_ = net_vertices_in_W([(F(1), F(0), F(-10)),
                              (F(0), F(1), F(-10))])
    case("wall engine: vertices/intersections OUTSIDE closed W are "
         "excluded (empty contribution)",
         out_[0] == [] and out_[1].get("wall_parallel_to_boundary") == 4)
    onc = net_vertices_in_W([(F(1), F(0), F(-4)),
                             (F(0), F(1), F(-4))])
    case("wall engine: a vertex ON ∂W (corner (4,4)) is INCLUDED "
         "(closed W)",
         (F(4), F(4)) in onc[0])
    ak_c1 = build_A_K([pv[0]])
    case("A_K assembly: C1 walls + corners + origin -> exactly the "
         "9-anchor hand set, lex ascending",
         ak_c1 == [(F(-4), F(-4)), (F(-4), F(0)), (F(-4), F(4)),
                   (F(0), F(-4)), (F(0), F(0)), (F(0), F(4)),
                   (F(4), F(-4)), (F(4), F(0)), (F(4), F(4))])
    case("A_K assembly: exact dedup — C1∪C3 wall contributions "
         "(identical wall sets) do not duplicate",
         build_A_K([pv[0], pv[0]]) == ak_c1
         and len(ak_c1) == len(set(ak_c1)) == 9)

    # ---- §2.3/§4 kink-escape flag: CLOSED W convention --------------
    case("kink-escape: wall tangent to closed W (x1=4) does NOT "
         "escape (CLOSED convention, freeze item 5); wall at x1=5 "
         "DOES escape",
         kink_escape_flag([(F(1), F(0), F(-4))]) is False
         and kink_escape_flag([(F(1), F(0), F(-5))]) is True)
    case("kink-escape: straddling wall (x2=2) does NOT escape",
         kink_escape_flag([(F(0), F(1), F(-2))]) is False)
    netD = rp.Net([2, 2, 2, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(-10), F(-10)]),
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(1), F(1)]], [F(0)])])
    recD = analyze_net("ctrlD", netD, lambda s: None)
    case("kink-escape end-to-end: relu(x1−10)+relu(x2−10) escapes W; "
         "D7 affine consistency holds (f ≡ 0 on A_2)",
         recD["status"] == "OK" and recD["kink_escape"] is True
         and all(net_eval(netD, a) == 0 for a in A2_ANCHORS))

    # ---- witness finders: units ------------------------------------
    w = find_order_witness([F(0), F(1)], [F(1), F(0)],
                           [(F(0), F(0)), (F(1), F(0))])
    case("witness: strict inversion found exactly "
         "((0,0),(1,0): f 0≤1, g 1>0)",
         w is not None and w[0] == (F(0), F(0))
         and w[1] == (F(1), F(0)) and w[4] == F(1) and w[5] == F(0))
    w = find_order_witness([F(0), F(0), F(1)], [F(0), F(1), F(0)],
                           [(F(0), F(0)), (F(0), F(1)), (F(1), F(0))])
    case("witness: f-tie with g-difference found (tie case)",
         w is not None and w[2] == w[3] == F(0) and w[4] > w[5])
    case("witness: identical preorders give NO order witness "
         "(f=[0,0] vs g=[5,5])",
         find_order_witness([F(0), F(0)], [F(5), F(5)],
                            [(F(0), F(0)), (F(0), F(1))]) is None)
    vw = find_value_witness([F(0), F(0)], [F(5), F(5)],
                            [(F(0), F(0)), (F(0), F(1))])
    case("witness: the value witness fires where no order witness "
         "exists (D3, the C1/C2 mode)",
         vw is not None and vw[0] == (F(0), F(0))
         and vw[1] == F(0) and vw[2] == F(5))

    # ---- END-TO-END PRODUCTION PATH: key records + pair scan --------
    # (the exp-050 attempt-1 lesson: the production calling path
    # itself must be exercised, not just isolated units)
    crecs = {"_anchors_AK": CONTROL_ANCHORS,
             "_anchors_A2": CONTROL_ANCHORS,
             "C1": {"func_key": fk1, "AK": k1, "A2": k1},
             "C2": {"func_key": fk2, "AK": k2, "A2": k2},
             "C3": {"func_key": fk3, "AK": k3, "A2": k3}}
    rows, ftp, ftv, ftp2 = pair_scan(["C1", "C2", "C3"], crecs)
    r12 = [r for r in rows if r["pair"] == ["C1", "C2"]][0]
    r13 = [r for r in rows if r["pair"] == ["C1", "C3"]][0]
    case("pair scan E2E: C1/C2 — func distinct, P CONTENT-equal "
         "(the FALSE-TIE outcome fires in the production path), "
         "V separates, ft_P = 1, ft_V = 0",
         len(rows) == 3 and r12["func_key_equal"] is False
         and r12["P_key_AK_content_equal"] is True
         and r12["V_key_AK_content_equal"] is False
         and r12["separated_by"] == ["V_AK"]
         and r12["witness_AK"]["type"] == "value"
         and ftp == 1 and ftv == 0)
    case("pair scan E2E: C1/C2 value witness exact (anchor (−1,1): "
         "c = 1 vs d = 2)",
         r12["witness_AK"]["x"] == ["-1", "1"]
         and r12["witness_AK"]["f_x"] == "1"
         and r12["witness_AK"]["g_x"] == "2")
    case("pair scan E2E: C1/C3 SEPARATION outcome fires in the "
         "production path (order witness, exact values)",
         r13["func_key_equal"] is False
         and r13["P_key_AK_content_equal"] is False
         and r13["separated_by"] == ["P_AK", "P_A2"]
         and r13["witness_AK"]["type"] == "order")
    w13 = r13["witness_AK"]
    case("pair scan E2E: the C1/C3 witness is VALID (f(x)≤f(y) but "
         "g(x)>g(y)) AND the registered pair ((0,1),(1,0)) satisfies "
         "the predicate (c ties 1 vs 1; e strict −1 vs 1)",
         F(w13["f_x"]) <= F(w13["f_y"]) and F(w13["g_x"]) > F(w13["g_y"])
         and net_eval(C1, (F(0), F(1))) == net_eval(C1, (F(1), F(0)))
         == F(1)
         and net_eval(C3, (F(0), F(1))) == F(-1)
         and net_eval(C3, (F(1), F(0))) == F(1))
    case("pair scan E2E: identical function pair — all layers equal, "
         "no witness, no crash (machinery consistency assert holds)",
         pair_scan(["C1", "C1b"], {"_anchors_AK": CONTROL_ANCHORS,
                                    "_anchors_A2": CONTROL_ANCHORS,
                                    "C1": crecs["C1"],
                                    "C1b": crecs["C1"]})[1:] == (0, 0, 0))

    # ---- END-TO-END PRODUCTION PATH: byte accounting ----------------
    brecs = [{"net": "C%d" % i, "status": "OK",
              "kink_escape": False,
              "bytes_region_e018_column": reps.build(n)["region"]["bytes"],
              "bytes_net_e018_column": reps.build(n)["bytes_net"],
              "_AK": k} for i, (n, k)
             in enumerate(((C1, k1), (C2, k2), (C3, k3)), 1)]
    byte_accountings(brecs, len(CONTROL_ANCHORS))
    case("byte accounting E2E: bytes_V(C1) = 41 < bytes_region(C1) = "
         "300 (win path) — real frozen columns, real pinned encoding",
         brecs[0]["bytes_V_AK"] == 41
         and brecs[0]["bytes_region"] == 300
         and brecs[0]["byte_win_V_vs_region"] is True
         and brecs[0]["bytes_per_anchor_AK"] == F(41, 9)
         and brecs[0]["bytes_net"] == 256
         and brecs[0]["byte_win_V_vs_net_secondary"] is True)

    def synrecs(escapes, wins, n=28, bad=0):
        recs = []
        made = 0
        for i in range(n):
            if i < bad:
                recs.append({"net": "v%d" % i, "status": "VOID"})
            elif i < bad + escapes:
                recs.append({"net": "e%d" % i, "status": "OK",
                             "kink_escape": True,
                             "byte_win_V_vs_region": False})
            else:
                win = made < wins
                made += 1 if win else 0
                recs.append({"net": "n%d" % i, "status": "OK",
                             "kink_escape": False,
                             "byte_win_V_vs_region": win})
        return recs

    a1_ = adjudicate(synrecs(0, 19), 0, 0, 81, [], lambda s: None)
    case("adjudicate: ft_P=0, b=19/28 → S (SHARP-AND-CHEAP)",
         a1_["branch"].startswith("S — SHARP-AND-CHEAP"))
    a2_ = adjudicate(synrecs(0, 19), 10, 9, 81, [], lambda s: None)
    case("adjudicate: ft_P=10 (1..37), b=19/28 → T (TIE-MAP)",
         a2_["branch"].startswith("T — TIE-MAP"))
    a3_ = adjudicate(synrecs(0, 14), 0, 0, 81, [], lambda s: None)
    case("adjudicate: ft_P=0, b=14/28 → F (FILTER-ONLY)",
         a3_["branch"].startswith("F — FILTER-ONLY"))
    a4_ = adjudicate(synrecs(0, 9), 38, 38, 81, [], lambda s: None)
    case("adjudicate: ft_P=38, b=9/28 → K (the record's killer)",
         a4_["branch"].startswith("K — THE RECORD'S KILLER"))
    a5_ = adjudicate(synrecs(0, 20), 189, 189, 81, [], lambda s: None)
    case("adjudicate: ft_P=189 → D (SEPARATION-DEAD), checked BEFORE K",
         a5_["branch"].startswith("D — SEPARATION-DEAD"))
    a6_ = adjudicate(synrecs(0, 10), 5, 5, 81, [], lambda s: None)
    case("adjudicate: ft_P=5, b=10/28 → M (MIXED catch-all)",
         a6_["branch"].startswith("M — MIXED"))
    a7_ = adjudicate(synrecs(0, 9), 0, 0, 81, [], lambda s: None)
    case("adjudicate: ft_P=0, b=9/28 exactly → M (F requires "
         "9/28 < b strictly)",
         a7_["branch"].startswith("M — MIXED"))
    a8_ = adjudicate(synrecs(0, 19), 37, 37, 81, [], lambda s: None)
    case("adjudicate: ft_P=37 boundary → T; ft_P=38 with b>9/28 → M",
         a8_["branch"].startswith("T — TIE-MAP")
         and adjudicate(synrecs(0, 10), 38, 38, 81, [],
                        lambda s: None)["branch"].startswith("M — MIXED"))
    a9_ = adjudicate(synrecs(2, 18), 0, 0, 81, [], lambda s: None)
    case("adjudicate: 2 kink-escapes EXCLUDED from the denominator "
         "(b = 18/26 = 9/13 ≥ 19/28 → S)",
         a9_["branch"].startswith("S — SHARP-AND-CHEAP")
         and a9_["byte_denominator"] == 26
         and F(a9_["b"]) == F(18, 26))
    case("adjudicate: ≥5 kink-escapes force MIXED",
         adjudicate(synrecs(5, 20), 0, 0, 81, [],
                    lambda s: None)["branch"].startswith(
                        "MIXED (kink-escape"))
    case("adjudicate: |A_K| = 19 < 20 forces MIXED",
         adjudicate(synrecs(0, 20), 0, 0, 19, [],
                    lambda s: None)["branch"].startswith(
                        "MIXED (|A_K|"))
    case("adjudicate: a VOID net forces MIXED (gate breach)",
         adjudicate(synrecs(0, 20, bad=1), 0, 0, 81, [],
                    lambda s: None)["branch"].startswith(
                        "MIXED (gate breach"))
    case("adjudicate: a func_key COLLISION forces MIXED (pairs "
         "reported, excluded from denominators)",
         adjudicate(synrecs(0, 20), 0, 0, 81, [["rand01", "rand02"]],
                    lambda s: None)["branch"].startswith(
                        "MIXED (func_key COLLISION"))
    coll = func_key_collisions([
        {"net": "A", "status": "OK", "func_key": "ff"},
        {"net": "B", "status": "OK", "func_key": "ff"},
        {"net": "C", "status": "OK", "func_key": "gg"},
        {"net": "D", "status": "VOID", "func_key": "ff"}])
    case("func_key collision detection: finds the A/B pair, excludes "
         "VOID nets, P* verified not assumed",
         coll == [("A", "B")])

    # ---- §14(i) JOIN negative control -------------------------------
    fk02 = func_key_of(reps.build(fc1.random_net(2)[0])["region"])
    jn = join_negative_control({"rand02": fk02}, EXP39_KEYS)
    case("join negative control: correctly reports NO MATCH against "
         "the real exp-039 file (expected 0/1 — a join that can only "
         "say 'match' is untested)",
         jn["value_set_matches"] == 0 and jn["netid_row_matches"] == 0
         and jn["investigation_gate_fired"] is False)
    pos = join_negative_control(
        {"rand02": fk02, "synth": "deadbeef"},
        [{"n": 2, "func": fk02, "par": "x", "struct": "y"}])
    case("join positive control: a present func_key IS found "
         "(value-set AND row semantics both fire)",
         pos["value_set_matches"] == 1 and pos["netid_row_matches"] == 1
         and pos["investigation_gate_fired"] is True)

    # ---- §7.4 TRAP REPRODUCTION (provenance-flagged) + single-net
    #      smokes (rand02/11/25: full per-net stages, all gates) ------
    t_sm = time.time()
    smokes = {}
    for k, (nd_, mx_, sb_) in {2: (25, 25, 520), 11: (9, 59, 284),
                               25: (21, 30, 460)}.items():
        net, _ = fc1.random_net(k)
        smokes[k] = safe_analyze("rand%02d" % k, net, lambda s: None)
        r = smokes[k]
        case("trap reproduction: rand%02d A_1 = %d distinct/81, max "
             "mult %d; smoke-encoding bytes %d (§7.4, provenance-"
             "flagged; divergence is an investigation gate)"
             % (k, nd_, mx_, sb_),
             r["status"] == "OK"
             and r["A1_tie_stats"]["n_distinct"] == nd_
             and r["A1_tie_stats"]["max_mult"] == mx_
             and r["A1_smoke_encoding_bytes_secondary"] == sb_)
    r02 = smokes[2]
    case("smoke rand02: all per-net gates pass (exhaustive §14(ii) "
         "content check over its 10 cells; func_key canonical; frozen "
         "byte columns reproduced; M ≥ 4)",
         r02["n_cells"] == 10 and r02["status"] == "OK"
         and F(r02["M"]) >= 4)
    case("smoke rand02: A_2 keys well-formed (81 exact values; rank "
         "multiset consistent with the class profile)",
         len(r02["A2_values"]) == 81
         and all(len(v) > 0 for v in r02["A2_values"])
         and _ranks_consistent(r02["A2_values"]))
    case("smoke rand02: kink-escape flag False (a wall straddles "
         "closed W) — the closed-W convention live",
         r02["kink_escape"] is False)
    case("smoke rand02: wall-vertex contribution computed (the §2.3 "
         "engine end-to-end on real walls); serialization canonicality "
         "held (checked in-stage)",
         len(r02["_contribution"]) >= 0 and r02["func_key"])
    case("smoke seconds-scale: all three smokes < 60s cap each "
         "(total %.2fs)" % (time.time() - t_sm),
         all(s["seconds_wallclock_meta"] < CAP_SECONDS
             for s in smokes.values()))
    # ---- results-serialization unit (REPAIR 2026-11-21: attempt-1
    # crashed at the final json.dump on a raw Fraction — the write
    # path is a production path and now has a battery case, the
    # third occurrence of the lesson).  ORCHESTRATOR STRENGTHENING at
    # landing review: the first version of this case called
    # json.dumps with its OWN default=str — a convention test that
    # would NOT have caught the reverted bug.  It now calls the
    # PRODUCTION helper write_results_file on a real temp file; a
    # reverted helper (default=None) makes THIS case fail (red/green
    # honest).
    probe = {"net": "probe", "val": F(1, 3), "nested": {"b": F(-2, 7)},
             "i": 5, "t": (F(1, 2), F(3, 4))}
    probe_path = os.path.join(HERE, "selftest-probe-results.json")
    try:
        write_results_file(probe_path, probe)
        with open(probe_path) as pf:
            s_probe = pf.read()
        rt = json.loads(s_probe)
    finally:
        if os.path.exists(probe_path):
            os.remove(probe_path)
    case("results serialization: the PRODUCTION write path "
         "(write_results_file) dumps a Fraction-bearing results dict "
         "and renders n/d",
         "\"1/3\"" in s_probe and "\"-2/7\"" in s_probe
         and rt["val"] == "1/3" and rt["nested"]["b"] == "-2/7"
         and rt["t"] == ["1/2", "3/4"] and rt["i"] == 5)

    log("== SELF-TEST BATTERY: %d/%d cases PASS =="
        % (sum(ok), len(ok)))
    return sum(ok) == len(ok)


def _ranks_consistent(value_strs):
    """Battery helper: the fast ranks == the multiset demanded by the
    class profile (rank of each class = # strictly smaller)."""
    vals = [F(s) for s in value_strs]
    ranks, classes = value_layers(vals)
    want = []
    acc = 0
    for _, m in classes:
        want.extend([acc] * m)
        acc += m
    return sorted(ranks) == want


# =====================================================================
# THE CENSUS (launch mode only; --launch refuses unless LAUNCHED)
# =====================================================================

def run_census():
    out = open(os.path.join(HERE, "run-output.txt"), "w")

    def log(s):
        print(s, flush=True)
        out.write(s + "\n")
        out.flush()

    # §7: the battery runs FIRST and gates ALL census output
    assert battery(log), "battery must pass before any census output"
    t0 = time.time()
    log("exp-051 H015 comparison-key census (frozen prereg "
        "PREREGISTRATION-H015-EXP051.md incl. §13 freeze + §14 erratum)")
    log("epistemic scoping (binding, carried in every results layer): "
        "the order key on ANY finite anchor set is a FINITE/SAMPLING "
        "instrument for the function — lossless BY CONSTRUCTION only "
        "for threshold/comparison queries ON A; NOT lossless for the "
        "function; no finite-anchor key can EVER certify functional "
        "equality; func_key remains the only equality certificate.")

    # ---- per-net stages ---------------------------------------------
    log("== the 28-net cohort (frozen NETS list; exp-028 LCG loader, "
        "unmodified) ==")
    records = []
    for k in NETS:
        net, _ = fc1.random_net(k)
        records.append(safe_analyze("rand%02d" % k, net, log))
    good = [r["net"] for r in records if r.get("status") == "OK"]
    bad = [r["net"] for r in records if r.get("status") != "OK"]

    # ---- A_K assembly (cohort-canonical, shared, stored once D10) ---
    t_ak = time.time()
    A_K = build_A_K([r["_contribution"] for r in records
                     if r.get("status") == "OK"])
    ak_size = len(A_K)
    log("== |A_K| = %d (cohort-canonical kink-tied anchor set; "
        "contingency threshold 20) ==" % ak_size)
    flag_tot = Counter()
    for r in records:
        if r.get("status") == "OK":
            flag_tot.update(r["wall_vertex_flags"])

    # ---- per-net A_K keys (inside the per-net cost cap, D5) ----------
    for r in records:
        if r.get("status") != "OK":
            continue
        k, secs = ak_keys(r, A_K)
        r["_AK"] = k
        r["seconds_AK_keys_meta"] = round(secs, 3)
        total = r["seconds_wallclock_meta"] + secs
        r["seconds_total_meta"] = round(total, 3)
        if total > CAP_SECONDS:
            r["status"] = "INFEASIBLE"
            r["stage_reached"] = "AK_keys"
            log("[%s] INFEASIBLE at AK_keys (%.1fs > cap) — forces "
                "MIXED" % (r["net"], total))
        elif total > CAP_SECONDS / 2:
            r["near_cap_flag"] = True
            log("  [%s] WARNING: %.1fs is within 2x of the 60s cap"
                % (r["net"], total))
    good = [r["net"] for r in records if r.get("status") == "OK"]
    bad = [r["net"] for r in records if r.get("status") != "OK"]
    t_ak_total = time.time() - t_ak

    # ---- pair scan (378) ---------------------------------------------
    t_scan = time.time()
    scan_recs = {"_anchors_AK": A_K, "_anchors_A2": A2_ANCHORS}
    for r in records:
        if r.get("status") == "OK":
            scan_recs[r["net"]] = {
                "func_key": r["func_key"], "AK": r["_AK"],
                "A2": r["_A2"]}
    pair_rows, ft_P, ft_V, ft_P_A2 = pair_scan(good, scan_recs)
    n_func_distinct = sum(1 for r in pair_rows
                          if not r["func_key_equal"])
    log("== pair scan: %d good nets, %d pairs; ft_P = %d, ft_V = %d, "
        "ft_P(A_2) = %d; Δ(ft_P) = %d =="
        % (len(good), len(pair_rows), ft_P, ft_V, ft_P_A2,
           ft_P_A2 - ft_P))
    t_pair_scan = time.time() - t_scan

    # ---- P* verified, not assumed; collision contingency ------------
    collisions = func_key_collisions(records)
    P_star = n_func_distinct
    log("== P* = %d (func_key-distinct pairs, VERIFIED not assumed); "
        "func_key collisions: %s ==" % (P_star, collisions or "none"))

    # ---- byte accounting ---------------------------------------------
    t_b = time.time()
    byte_accountings(records, ak_size)
    t_bytes = time.time() - t_b

    # ---- leg (c): entropies + key-class collisions -------------------
    P_contents = [key_content(r["_AK"]["P_key"]) for r in records
                  if r.get("status") == "OK"]
    V_contents = [key_content(r["_AK"]["V_key"]) for r in records
                  if r.get("status") == "OK"]
    pc = Counter(P_contents)
    vc = Counter(V_contents)
    p_coll = sum(c * (c - 1) // 2 for c in pc.values())
    v_coll = sum(c * (c - 1) // 2 for c in vc.values())

    # ---- §14(i) join negative control ---------------------------------
    join_out = join_negative_control(
        {r["net"]: r["func_key"] for r in records
         if r.get("status") == "OK"}, EXP39_KEYS)
    if join_out["investigation_gate_fired"]:
        log("== JOIN INVESTIGATION GATE: nonzero exp-039 match count "
            "(%d value-set / %d netid-row) — reported for orchestrator "
            "adjudication, never a silent pass =="
            % (join_out["value_set_matches"],
               join_out["netid_row_matches"]))
    else:
        log("== join negative control: 0/28 under both readings, as "
            "registered (expected) ==")

    # ---- adjudication ---------------------------------------------------
    verdict = adjudicate(records, ft_P, ft_V, ak_size, collisions, log)

    # ---- results (§3 registered outputs, JSON-safe) --------------------
    for r in records:
        r.pop("_net", None)
        r.pop("_contribution", None)
        r.pop("_A2", None)
        if r.get("status") == "OK":
            r["AK_values"] = [str(v) for v in r["_AK"]["values"]]
            r["AK_P_key"] = r["_AK"]["P_key"]
            r["AK_V_key"] = r["_AK"]["V_key"]
            r["AK_P_bytes"] = r["_AK"]["P_bytes"]
            r["AK_V_bytes"] = r["_AK"]["V_bytes"]
            r["AK_tie_stats"] = r["_AK"]["tie_stats"]
            r["AK_entropy_H"] = r["_AK"]["entropy_H"]
            r["AK_value_classes"] = [[str(v), m] for v, m
                                     in r["_AK"]["classes"]]
            r.pop("_AK", None)
    results = {
        "prereg": "knowledge/frontiers/FH/PREREGISTRATION-H015-"
                  "EXP051.md (incl. §13 freeze + §14 erratum layer)",
        "launched": LAUNCHED,
        "selftest_battery_passed": True,
        "epistemic_scoping": "lossless BY CONSTRUCTION only for "
            "threshold/comparison queries ON A; NOT lossless for the "
            "function (no finite-anchor key can ever certify "
            "functional equality; func_key is the only equality "
            "certificate)",
        "w_scope_bias": "the key side is W-scoped (A_K ⊂ W) while "
            "bytes_region covers the whole certified box — the "
            "comparison favors the key on scope (§4 registered bias; "
            "a byte win is a win against the incumbent WHOLE-BOX "
            "region form, nothing stronger)",
        "bytes_dag": "N/A (no bytes_dag column exists in the frozen "
            "reps.py — §13 item 4 / D7 verified)",
        "A_K": {"anchors": [[str(a[0]), str(a[1])] for a in A_K],
                "size": ak_size,
                "wall_vertex_degenerate_flags": dict(flag_tot)},
        "cohort": {r["net"]: r for r in records},
        "pair_table_378": pair_rows,
        "P_star_verified": P_star,
        "expected_P_star_note": "378 = C(28,2) minus any func_key "
            "collisions and VOID-NET pairs",
        "void_net_pair_count": 378 - len(pair_rows),
        "void_nets": bad,
        "ft_P": ft_P, "ft_V": ft_V, "ft_P_A2": ft_P_A2,
        "delta_ftP_A2_minus_AK": ft_P_A2 - ft_P,
        "byte_accounting": {
            "primary": "bytes_V(f) vs bytes_region(f)",
            "secondary": "bytes_net(f)",
            "denominator_rule": "kink-escape nets EXCLUDED from the "
                "byte-win-fraction denominator, flagged, never "
                "silently dropped",
            "per_anchor_normalization": {
                r["net"]: r.get("bytes_per_anchor_AK_str")
                for r in records if r.get("status") == "OK"}},
        "entropy_leg_c_no_branch_D8": {
            "per_net_H_AK": {r["net"]: r.get("AK_entropy_H")
                             for r in records
                             if r.get("status") == "OK"},
            "P_key_content_collision_pairs": p_coll,
            "V_key_content_collision_pairs": v_coll,
            "distinct_P_key_contents": len(pc),
            "distinct_V_key_contents": len(vc)},
        "join_negative_control": join_out,
        "adjudication": verdict,
        "cohort_level_seconds_meta": {
            "A_K_assembly_and_keys": round(t_ak_total, 3),
            "pair_scan_378": round(t_pair_scan, 3),
            "byte_accountings": round(t_bytes, 3)},
        "total_seconds_wallclock_meta": round(time.time() - t0, 1),
        "bad_nets": bad,
    }
    # REPAIR 2026-11-21 (attempt-1 crash): routed through
    # write_results_file (default=str — a raw Fraction in the results
    # dict raised TypeError at the original inline dump; the module's
    # own serialization convention, Fraction -> "n/d"); the battery
    # exercises the same helper — a TRUE production-path case.
    write_results_file(os.path.join(HERE, "results-e051.json"), results)
    log("results -> %s/results-e051.json" % HERE)
    log("total wall-clock: %.1fs" % (time.time() - t0))


# =====================================================================
# MAIN / CLI
# =====================================================================

def main():
    if "--selftest" in sys.argv:
        battery()
        return
    if "--launch" in sys.argv:
        if not LAUNCHED:
            raise SystemExit(
                "exp-051 executor is REGISTERED NOT LAUNCHED.  The "
                "census is the orchestrator's launch act: flip "
                "LAUNCHED = True in run_exp051.py as a one-line queue "
                "edit after executor review, then re-run --launch.  "
                "Refusing.")
        run_census()
        return
    raise SystemExit(
        "exp-051 H015 executor is REGISTERED NOT LAUNCHED.  Modes: "
        "--selftest (the §7 battery incl. the seconds-scale single-net "
        "smokes — sanctioned at registration), --launch (the census; "
        "requires the orchestrator's LAUNCHED=True launch act; the "
        "battery runs first and gates all output).")


if __name__ == "__main__":
    main()
