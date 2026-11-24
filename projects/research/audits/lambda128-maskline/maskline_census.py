#!/usr/bin/env python3
"""λ128 (unit 144) — H021 follow-on #3: the COMPENSATED/MASK-LINE
family M(i; a′, b′; θ) at [2,2,2,1] — the Kahlert–Chua re-kinking
mechanism (λ123 §4(β)'s registered next family): a direction change on
unit i ABSORBED by a per-reader compensation θ_j = (c′_j, d′_j, β′_j)
(the reader's full row on both L1 units + its own bias).  The exact
admission characterization C-M (report.md §5: ADM-M decoupled
per-reader PWL equality + ABS the exact Θ_j disjunctive-linear-system
absorbability decision + the KINK-visibility necessity KV with the
pure-reader re-kinking refinement + KV′ + SAT + the (D) caveat), the
extended atlas admission (§7), and the 91-pair census re-run against
the direction-essential core (88, 70) + the masked-but-unmeeting 87
under the frozen both-way bars (§8: BAR-CHARACTERIZATION / BAR-KILL-3 /
BAR-RESIDUE-3).

Preregistration: report.md in this directory (skeleton + family +
conjecture C-M IN FULL + frozen bars at commit 8aa03b2, BEFORE any
machine work; this implementation is the first post-freeze artifact).

Provenance (2026-11-21 late night, all read-only):
- ALL λ123 census machinery below is COPIED VERBATIM from
  audits/lambda123-row-direction/rowdir_census.py (commit 56b20a7 of
  the λ123 lane; which itself copies λ117/λ109/λ78 verbatim — the
  nested provenance notes preserved at each block): lcg/make_net/net_n,
  BOXLINES/line_point/exactly_equal, sha, pc/ser/deser/mk_net/
  net_to_params/first_nonzero, sigma/f_eval, kink_lines/box_lines/
  arrangement_vertices/e3_equal/e3_equal_box/e3_constant, l1_maxz/
  l2_vertex_set/l2_inactive_with/l2_inactive/l2_hmax, certified_M,
  rec/move_a1/move_a2/swap_l1/swap_l2/row3_l1/col_l1/row3_l2,
  _pipeline_round/pipeline/canon, invert_log/invert_log_keep_r/
  grid_points/verify_step/verify_chain, b_edges/bfs, load_pairs/
  build_params_of, battery (canon stability), r_move/neg_enters/
  cr_checkset/cr_eval/cr_star/tier_box/admit_R, wall_betas/
  BridgeBudget/r_bridge, active_dirs/all_dirs.
- REMOVED from the λ123 copy (recorded, per the λ128 skeleton §6): the
  λ123 derivation batteries battery_TP1..TP6 and the λ123 D-stream
  battery — λ123-specific verification batteries, superseded here by
  the λ128 batteries (T1″–T6″) and the λ128 M-stream battery; the λ123
  R+D machinery itself is re-verified in THIS run via the frozen
  baseline reproduction gates (report.md §7: the R-only census statuses
  must byte-reproduce λ117's 37/40/14, strict-54 5, kills 7/14 AND the
  R+D statuses must byte-reproduce λ123's 37/45/9, connected@2 82,
  kills 12/14, before any M-bridge result is read).
- l78-fg-p1-verify2.py and probe_l92.py are NEVER imported (stateful
  module-level execution); profile.py (λ99) is imported read-only via
  importlib for par_key/build_params (explicitly SAFE per the λ109
  prompt); build_params() is called ONCE and the result indexed (the
  SINGLE-CALL rule).
- NEW in this lane (marked "NEW λ128"): the M-family block (m_move,
  the generalized cell decomposition over the union arrangement of the
  old reader's kink lines + the new wall, the Θ_j per-reader
  absorbability decision as an EXACT rational linear system (the L-M
  per-cell collapse: A_C ≢ 0 cells force P = A_C, A_C ≡ 0 cells force
  P ≤ 0 — a single polyhedron in θ_j ∈ ℚ³, decided by exact Gaussian
  elimination + Fourier–Motzkin with a declared canonical witness
  rule), the KINK-visibility classifier (kvis segments on the old and
  new walls with the purity test — L-KV), the M-bridge (§7 frozen
  scope: M-KILL + M-MATCH candidates with SOLVED compensations alongside
  the λ117 wall-matching R and λ123 D-KILL/D-MATCH candidates, depth
  ≤ 2, caps), the batteries T1″–T6″ (positive control first), the M
  stream battery with the declared pilot/fallback, the extended census
  + the λ117 R-only AND λ123 R+D baseline gates + the frozen bar
  reading.
- IMPLEMENTATION STATUS (2026-11-21 night, PHASE B4 of the split
  M-family core): PHASE B1 (m_move + adm_m, the (ADM-M) decoupled
  admission check), PHASE B2 (the Θ_j ABS absorbability decision —
  §5 clause (ABS): _arrangement_cells builds the θ-free cell
  decomposition of 𝒜 ∩ B, theta_j_system builds §4's Lemma-L-M
  per-cell disjunctive linear system VERBATIM, _eq_solve/_fm_point
  decide it EXACTLY — rational Gaussian elimination on the
  (K)-equalities + Fourier–Motzkin on the remaining unknowns with a
  CONSTRUCTED exact rational witness, never approximated;
  theta_j_absorb decides one reader (c_j = 0 readers trivially
  absorb with θ_j = identity), absorb_m runs every outw-live reader)
  AND PHASE B3 (the kink-visibility classifiers + the saturated-remix
  stratum handler — §5 clauses (KV)/(KV′)/(SAT) + §4 L-KV/L-KV′/
  L-SAT: kvis_old / kvis_new decide the KINK-visibility sets
  KVis_old(j) := {x ∈ int(B) : z = 0 ∧ u_j > 0} and
  KVis_new(j; θ_j) := {x ∈ int(B) : z′ = 0 ∧ u′_j > 0} exactly by
  rational wall parametrization + per-piece affine sign analysis,
  with the skeleton's purity test evaluated VERBATIM at a generic
  rational witness point off the excluded lines, and the L-KV/L-KV′
  clause records; sat_stratum decides L-SAT's four clean premises
  exactly (corner minima + the λ123 l2_vertex_set box-saturation
  pattern) with the span condition z ∈ span{z′, w, 1} by the exact
  3×3 solve; m_stratum_tag combines them into the B3 recognition)
  AND PHASE B4 (the M-bridge — §7's frozen bridge-scope extension:
  m_candidates emits the M-KILL/M-MATCH positions (the λ123
  d_candidates inventory, VERBATIM positions, relabeled), m_canon_
  witness solves the §7 canonical witness θ_j per outw-live reader
  (the declared ladder: identity FIRST — decided by the independent
  λ123 d_admit_reader path, no L-M dependence — then the
  minimal-support d′_j = d_j pin strata, then the unique Θ_j point /
  the declared B2-FM pivoting-order vertex; every witness
  belt-and-braces re-checked by d_admit_reader), m_admit_candidate
  runs the per-reader Θ_j decisions with the L-M-exactness
  cross-check (Θ_j feasible per reader ⟹ (ADM-M) admits, else a
  loud machinery FAIL), m_bridge is the §7 census bridge extension
  (R + D + M candidates all explored alongside, both sides,
  source states {raw, canon}, depth ≤ 2, the λ117 caps via
  BridgeBudget), verify_m_records machine-re-checks every M / inv:M
  record's C-M certificate from the serialized before-params at the
  FORWARD before-state — the inv:R/inv:D lesson, applied))
  are IMPLEMENTED and wiring-self-tested (scratch mode:
  L128_SELFTEST=1, all four phase records) AND PHASE B5 (the formal
  M-family batteries of section 6, POSITIVE CONTROL FIRST:
  battery_TM1 through battery_TM6 + run_batteries_M, each
  battery's assertion + control cases + pass/fail recorded into
  BATTM (the results structure the census phase will emit); the
  section-6 'hand-solved at implementation time' declarations of
  T3 and T6 DISCHARGED with the hand analyses recorded FIRST in
  the battery docstrings, the machinery deciding after, both
  recorded (T3: Theta_0 = EMPTY by two independent cell
  contradictions - the (a) y-coefficient contradiction across
  the {y=0}-split {x>0} cells plus the (b) dead-corner cell
  around (1/2,-2); T6: Theta_0 = Theta_1 = EMPTY, x-dependence
  unreproducible from y-only sources, with the joint identity
  compensation preserving f identically 0); the section-6
  design-time slips (the T1 '1-dimensional' solution-set note,
  the T3 'Expected FEASIBLE' and T6 'per-reader FEASIBLE'
  parentheticals) recorded honestly alongside the machinery
  verdicts; the batteries T1″–T6″
  are IMPLEMENTED and ALL SIX PASS in the scratch mode (the four
  B1-B4 selftest records unchanged and still OK; the λ123
  batteries/stream/main below remain the λ123 base machinery,
  unchanged) AND PHASE B6 (the M stream battery - m_stream_battery,
  the λ123 d_stream_battery pattern with the skeleton's section-6
  gates VERBATIM: the declared scope (nets, units, the 4 target
  directions minus non-genuine skipped+counted, the 4 declared
  biases, boxes M in {2,4}), per-instance Theta_j per live reader
  + canonical witness + ADM-M + stratum tag, the E1 9x9 grid
  corroboration + E2 spot-sample every 25th, the (KV) classifier
  gate (the non-degenerate admitted set recorded as the stronger
  outcome), the rejection-certificate inventory ((KV) witness or
  the exact Theta_j elimination record) + the arrangement-vertex
  necessity scan vs the declared canonical identity-member sample,
  the declared (D) detector (box-constant f AND all live readers
  unabsorbable) with the 500-escalation cap and the
  outside-detector cancellation class recorded separately loud,
  the involution sample every 97th admitted instance re-checked at
  the FORWARD before-state; the standalone FOREGROUND runner
  run_m_stream_foreground via L128_MSTREAM=1 builds the stream
  ONCE (SINGLE-CALL rule) + the 10000/10000 par_key fidelity gate
  and writes mstream-run.json) is IMPLEMENTED and RUN at the
  declared scope with the DECLARED FALLBACK FIRED (pilot 12.3s /
  2640 instances -> projection 492s > 480s for n in [1,2000]; scope
  n in [1,500], full run 123.6s / 24312 instances, total 26952):
  admitted 8792 (vacuous 928; tags SATURATED-REMIX 2485 / MASKED
  2960 / OFF-BOX-KILL 1007 / REVIVAL 1376 / VACUOUS 928 /
  KINK-VISIBLE-NON-PURE 36), rejected 18160, skipped 631;
  corroboration failures 0; E2 28431/0; involution 90 checks /
  0 fails (64 byte-back); rejection certificates: kv-witness
  14412, missing 0; necessity vertex mismatches 18124; (D) 12
  counterexamples (all n=152) + 24 outside-detector cancellations
  (all n=247) + 36 (KV)-gate stronger-outcome admissions (all
  n=233, the coincident-wall stratum) - ALL recorded loud, never
  silenced; AND PHASE B7 (the FINAL phase: the extended census + the
  frozen section-8 bar reading) is IMPLEMENTED and RUN (496s, nice
  19): main() now folds run_batteries_M() + m_stream_battery in,
  loads the frozen lambda117/lambda123 results files read-only, and
  runs the census in TWO PASSES - pass 1 the lambda123 census
  VERBATIM (R+D, per-tier rd_only_connected flags) with BOTH
  baseline gates read BEFORE any M-bridge result (lambda117 R-only
  37/40/14, strict-54 5, kills 7/74,76,77,80,83,84,89 - REPRODUCES;
  lambda123 R+D 37/45/9, connected@2 82, kills 12/14
  74,76,77,79,80,82,83,84,85,86,89,90, residue
  17,20,21,32,48,63,70,87,88 - REPRODUCES; per-pair
  lambda109/lambda117/lambda123 flags byte-reproduced, 0 hard
  failures), then pass 2 the M-bridge extension (115 calls, caps
  loud never silent) with chain verification (E1+E2+E3 per step)
  + verify_m_records at FORWARD before-states + R/D re-checks, the
  extended R+D+M verdicts each non-connection carrying the frozen
  (D) caveat, and the M-residue re-record (obstruction types by the
  EXACT Theta_j certificates, never the refuted (KV) clause; the
  A-130.3 informative/constancy split + the A-130.4 pair-70 note
  recorded).  RESULTS: R+D+M connected@C 38 (pair 79 gains
  Atlas-C), scope@C 45, unconnected@C 8, connected@2 83; TWO
  verified M-chains, one M-step each: pair 79 @C (7 steps, M-MATCH
  unit 0 -> (-1,-2), b'=2, two-reader compensation
  theta={0:(0,1,-1), 1:(-1,-2,-1)}) and pair 88 @2 (13 steps,
  M-MATCH unit 0 -> (-1,0), b'=-1, theta_1=(2,0,-1)); both
  certificates re-checked (admitted + after-net byte-reproduced +
  canonical theta reproduced).  THE FROZEN BARS, READ EXACTLY AS
  FROZEN: BAR-CHARACTERIZATION NOT AS DECLARED (gates 1/2/4 + the
  T1\" positive control ALL hold; gate 3's NON-DEGENERATE admitted
  set NOT EMPTY - 36 coincident-wall counterexamples -> the frozen
  parenthetical's STRONGER OUTCOME: C-M's (KV) clause refuted;
  stream scope the section-6 declared fallback n in [1,500]);
  BAR-KILL-3 FIRES (pair 88 CONNECTS at tier 2 - the (V)-immune
  core begins to dissolve via the Kahlert-Chua re-kinking
  mechanism; pair 70 does not connect, caps exhausted at all three
  tiers); BAR-RESIDUE-3 FIRES (residue 8/9:
  17,20,21,32,48,63,70,87 - informative [87] vs constancy
  [17,20,21,32,48,63,70], every verdict with the explicit (D)
  caveat, the residue re-recorded exactly).  The census record is
  in results.json (the lane's own; the B6 sidecar mstream-run.json
  unchanged) (the status recorded honestly per the durability
  mandate).

All arithmetic EXACT (fractions.Fraction). No floats in any verdict
path. CPU only. Read-only on the repo except this directory.
"""

import importlib.util
import itertools
import json
import hashlib
import time
import traceback
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product

R = "/Users/yannikheizmann/github/research"
OUTD = R + "/audits/lambda128-maskline"
SMOKE = __import__("os").environ.get("L128_SMOKE", "") == "1"

# ----------------------------------------------------------------------
# Machinery + profile loading (read-only importlib, the λ78 pattern)
# [copied verbatim from atlas_census.py l.46–64]
# ----------------------------------------------------------------------

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod

t0 = time.time()
fd27 = _load("fd27", R + "/experiments/exp-027-reduced-wall-dags/run_fd27.py")
rp = fd27.rp
reps = fd27.reps
tropics = reps.tropics
print(f"[{time.time()-t0:.1f}s] machinery loaded (rp, reps, tropics)", flush=True)

profile = _load("profile_l99",
                R + "/audits/lambda99-h017-profile-seed/profile.py")
print(f"[{time.time()-t0:.1f}s] λ99 profile.py imported (par_key, build_params)", flush=True)

# ----------------------------------------------------------------------
# COPIED VERBATIM from audits/l78-fg-p1-verify2.py l.26–45 via
# atlas_census.py l.72–91 (λ78 stream convention; frozen-sub seed
# 20261120, fresh seed 20261122; raw 1-based index; module-level-
# executing original NEVER imported) — 2026-11-21.
# ----------------------------------------------------------------------

def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x

def make_net(g):
    def v(): return F(next(g) % 5 - 2)
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    return rp.Net([2, 2, 2, 1],
                  [(W1, b1), (W2, b2), ([outw], [F(0)])])

def net_n(seed, n):
    g = lcg(seed)
    net = None
    for i in range(1, n + 1):
        net = make_net(g)
    return net

# COPIED VERBATIM from audits/l78-fg-p1-verify2.py l.47–68 via
# atlas_census.py l.95–116 (λ78 exact machinery arrangement-vertex
# equality decision on [-2,2]^2) — E4. Line tuples (a,b,c) denote
# a·x + b·y + c = 0. — 2026-11-21.
BOXLINES = [(F(1), F(0), F(2)), (F(-1), F(0), F(2)),
            (F(0), F(1), F(2)), (F(0), F(-1), F(2))]

def line_point(p1, p2):
    (a1, b1, c1), (a2, b2, c2) = p1, p2
    det = a1 * b2 - a2 * b1
    if det == 0: return None
    return ((b1 * c2 - b2 * c1) / det, (a2 * c1 - a1 * c2) / det)

def exactly_equal(n1, n2, w1=None, w2=None):
    if w1 is None: w1 = [tuple(x) for x in reps.build(n1)["region"]["walls"]]
    if w2 is None: w2 = [tuple(x) for x in reps.build(n2)["region"]["walls"]]
    lines = set(w1) | set(w2) | set(BOXLINES)
    seen = set()
    for p, q in combinations(lines, 2):
        pt = line_point(p, q)
        if pt is None or pt in seen: continue
        if any(abs(v) > 2 for v in pt): continue
        seen.add(pt)
        if rp.forward(n1, pt)[0][0] != rp.forward(n2, pt)[0][0]:
            return False, str(pt)
    return True, len(seen)

# COPIED VERBATIM from audits/l78-fg-p1-audit.py via atlas_census.py
# l.118–121 (λ78 func_key sha). — 2026-11-21.
def sha(obj):
    s = json.dumps(obj, sort_keys=True, default=str)
    return hashlib.sha256(s.encode()).hexdigest()

# ----------------------------------------------------------------------
# Params representation: (W1, b1, W2, b2, outw) — nested lists of F.
# [copied verbatim from atlas_census.py l.127–159]
# ----------------------------------------------------------------------

def pc(p):
    W1, b1, W2, b2, outw = p
    return [[[x for x in r] for r in W1], [x for x in b1],
            [[x for x in r] for r in W2], [x for x in b2], [x for x in outw]]

def ser(p):
    return json.dumps([list(x) if not isinstance(x, list) else x for x in p], default=str)

def deser(s):
    def conv(o):
        if isinstance(o, list):
            return [conv(x) for x in o]
        return F(o)
    return tuple(conv(json.loads(s)))

def mk_net(p):
    W1, b1, W2, b2, outw = p
    return rp.Net([2, 2, 2, 1],
                  [([[F(x) for x in r] for r in W1], [F(x) for x in b1]),
                   ([[F(x) for x in r] for r in W2], [F(x) for x in b2]),
                   ([[F(x) for x in outw]], [F(0)])])

def net_to_params(net):
    (W1, b1), (W2, b2), (outw_rows, ob) = net.layers
    return ([[F(x) for x in r] for r in W1], [F(x) for x in b1],
            [[F(x) for x in r] for r in W2], [F(x) for x in b2],
            [F(x) for x in outw_rows[0]])

def first_nonzero(u):
    for k in range(len(u)):
        if u[k] != 0:
            return k
    return None

# ----------------------------------------------------------------------
# Engine E1: this lane's own exact forward evaluator (independent).
# [copied verbatim from atlas_census.py l.165–172]
# ----------------------------------------------------------------------

def sigma(z):
    return z if z > 0 else F(0)

def f_eval(p, x):
    W1, b1, W2, b2, outw = p
    h = [sigma(W1[i][0] * x[0] + W1[i][1] * x[1] + b1[i]) for i in range(2)]
    g = [sigma(W2[j][0] * h[0] + W2[j][1] * h[1] + b2[j]) for j in range(2)]
    return outw[0] * g[0] + outw[1] * g[1]

# ----------------------------------------------------------------------
# Engine E3: independent exact on-box decision (arrangement-vertex
# test; reimplemented from the λ78 argument).
# [copied verbatim from atlas_census.py l.179–238; e3_equal_box is the
#  same argument generalized to [-L,L]^2 (NEW λ117), used only for
#  declared battery global checks]
# ----------------------------------------------------------------------

def kink_lines(p):
    """All kink lines of the composite: L1 rows' lines + per-L1-state
    masked L2 lines (global affine functions whose zero lines refine
    the arrangement; f is affine on every cell)."""
    W1, b1, W2, b2, outw = p
    lines = []
    for i in range(2):
        a1, a2 = W1[i]
        if (a1, a2) != (0, 0):
            lines.append((a1, a2, b1[i]))
    for s in ((0, 0), (0, 1), (1, 0), (1, 1)):
        for j in range(2):
            ae0 = ae1 = F(0)
            c = b2[j]
            for i in range(2):
                if s[i]:
                    ae0 += W2[j][i] * W1[i][0]
                    ae1 += W2[j][i] * W1[i][1]
                    c += W2[j][i] * b1[i]
            if (ae0, ae1) != (0, 0):
                lines.append((ae0, ae1, c))
    return lines

def box_lines(L):
    return [(F(1), F(0), L), (F(-1), F(0), L),
            (F(0), F(1), L), (F(0), F(-1), L)]

def arrangement_vertices(lines, L):
    pts = []
    seen = set()
    all_lines = list(lines) + box_lines(L)
    for a, b in combinations(all_lines, 2):
        pt = line_point(a, b)
        if pt is None:
            continue
        if abs(pt[0]) > L or abs(pt[1]) > L:
            continue
        if pt in seen:
            continue
        seen.add(pt)
        pts.append(pt)
    return pts

def e3_equal(p1, p2):
    """Exact f1 = f2 decision on the closed [-2,2]^2 (λ78 argument:
    f1-f2 affine on each arrangement cell; every 2D cell has >= 3
    non-collinear vertices among the in-box pairwise intersections).
    Returns (bool, n_vertices, values)."""
    lines = kink_lines(p1) + kink_lines(p2)
    pts = arrangement_vertices(lines, F(2))
    vals = [f_eval(p1, x) for x in pts]
    ok = all(f_eval(p1, x) == f_eval(p2, x) for x in pts)
    return ok, len(pts), vals

def e3_equal_box(p1, p2, L):
    """NEW λ117: the same exact decision on the closed [-L,L]^2 (the
    argument is box-size independent: every cell of the arrangement
    restricted to the box has its vertices among the in-box pairwise
    line intersections, box edges included as lines)."""
    lines = kink_lines(p1) + kink_lines(p2)
    pts = arrangement_vertices(lines, F(L))
    ok = all(f_eval(p1, x) == f_eval(p2, x) for x in pts)
    return ok, len(pts)

def e3_constant(p):
    """f|_box constant decision (degenerate cohort flag), from E3's
    vertex values of a single net."""
    pts = arrangement_vertices(kink_lines(p), F(2))
    vals = [f_eval(p, x) for x in pts]
    return all(v == vals[0] for v in vals), len(pts)

# ----------------------------------------------------------------------
# Exact box-activity certificates.
# [copied verbatim from atlas_census.py l.245–278]
# ----------------------------------------------------------------------

def l1_maxz(row3, Mt):
    """max over the closed box [-Mt,Mt]^2 of a.x + b (attained at a
    corner): Mt*(|a1|+|a2|)+b."""
    return Mt * (abs(row3[0]) + abs(row3[1])) + row3[2]

def l2_vertex_set(p, Mt):
    """Vertices of the L1-arrangement ∩ box subdivision (z_j is PWL
    with kinks only on L1 lines ⇒ its box max is attained here)."""
    W1, b1, W2, b2, outw = p
    lines = []
    for i in range(2):
        a1, a2 = W1[i]
        if (a1, a2) != (0, 0):
            lines.append((a1, a2, b1[i]))
    return arrangement_vertices(lines, Mt)

def l2_inactive_with(p, row2, b2v, Mt):
    """Is the L2 unit with row (w0,w1) and bias b2v inactive on
    [-Mt,Mt]^2 in the context of p's L1? Exact vertex evaluation."""
    W1, b1 = p[0], p[1]
    for (x1, x2) in l2_vertex_set(p, Mt):
        h = [sigma(W1[i][0] * x1 + W1[i][1] * x2 + b1[i]) for i in range(2)]
        z = row2[0] * h[0] + row2[1] * h[1] + b2v
        if z > 0:
            return False
    return True

def l2_inactive(p, j, Mt):
    return l2_inactive_with(p, (p[2][j][0], p[2][j][1]), p[3][j], Mt)

def l2_hmax(p, i, Mt):
    """max over box of h_i (for canonical B2 revival targets)."""
    W1, b1 = p[0], p[1]
    m = l1_maxz((W1[i][0], W1[i][1], b1[i]), Mt)
    return m if m > 0 else F(0)

# ----------------------------------------------------------------------
# Certified box (tropics) — memoized. Returns scalar M (SECOND element
# of tropics.certified_box(net) = (constraints, M)).
# [copied verbatim from atlas_census.py l.285–291]
# ----------------------------------------------------------------------

_Mc_cache = {}

def certified_M(p):
    s = ser(p)
    if s not in _Mc_cache:
        _Mc_cache[s] = tropics.certified_box(mk_net(p))[1]
    return _Mc_cache[s]

# ----------------------------------------------------------------------
# The atlas move inventory (λ109 declared moves; see λ109 report §4).
# [copied verbatim from atlas_census.py l.299–341]
# ----------------------------------------------------------------------

def rec(t, desc, pb, pa):
    return {"t": t, "desc": desc, "b": ser(pb), "a": ser(pa)}

def move_a1(p, i, c):
    """L1 positive rescale: row i *= c, column i /= c. Global."""
    q = pc(p)
    q[0][i] = [c * q[0][i][0], c * q[0][i][1]]
    q[1][i] = c * q[1][i]
    q[2][0][i] = q[2][0][i] / c
    q[2][1][i] = q[2][1][i] / c
    return q

def move_a2(p, j, d):
    """L2 positive rescale: row j *= d, outw[j] /= d. Global."""
    q = pc(p)
    q[2][j] = [d * q[2][j][0], d * q[2][j][1]]
    q[3][j] = d * q[3][j]
    q[4][j] = q[4][j] / d
    return q

def swap_l1(p):
    q = pc(p)
    q[0] = [q[0][1], q[0][0]]
    q[1] = [q[1][1], q[1][0]]
    q[2][0] = [q[2][0][1], q[2][0][0]]
    q[2][1] = [q[2][1][1], q[2][1][0]]
    return q

def swap_l2(p):
    q = pc(p)
    q[2] = [q[2][1], q[2][0]]
    q[3] = [q[3][1], q[3][0]]
    q[4] = [q[4][1], q[4][0]]
    return q

def row3_l1(p, i):
    return (p[0][i][0], p[0][i][1], p[1][i])

def col_l1(p, i):
    return (p[2][0][i], p[2][1][i])

def row3_l2(p, j):
    return (p[2][j][0], p[2][j][1], p[3][j])

# ----------------------------------------------------------------------
# canon_tier: the canonicalization pipeline (λ109 report §5 + L-A).
# [copied verbatim from atlas_census.py l.347–496]
# ----------------------------------------------------------------------

def _pipeline_round(p, Mt):
    """One canonicalization round under the declared moves, with every
    transformation logged. Returns (new_params, log)."""
    log = []

    def step(newp, t, desc):
        log.append(rec(t, desc, p_cur[0], newp))
        p_cur[0] = newp
    p_cur = [p]

    # Stage 1: A1 — L1 row normalization (first nonzero -> +/-1)
    for i in range(2):
        u = row3_l1(p_cur[0], i)
        k = first_nonzero(u)
        if k is not None:
            c = F(1) / abs(u[k])
            if c != 1:
                step(move_a1(p_cur[0], i, c), "A1", f"L1 rescale unit {i} by {c}")
    # Stage 2: A6 — const-dead L1 unification (0,0,b<=0) -> dead
    for i in range(2):
        q0 = p_cur[0]
        if (q0[0][i][0], q0[0][i][1]) == (0, 0) and q0[1][i] < 0:
            q = pc(q0); q[1][i] = F(0)
            step(q, "A6", f"L1 unit {i} const-dead b={q0[1][i]} -> dead")
    # Stage 3: A5 — dead L1 column freedom -> 0
    for i in range(2):
        q0 = p_cur[0]
        if row3_l1(q0, i) == (0, 0, 0) and col_l1(q0, i) != (0, 0):
            q = pc(q0); q[2][0][i] = F(0); q[2][1][i] = F(0)
            step(q, "A5", f"L1 dead unit {i} column -> 0")
    # Stage 4: A7 — tied L1 rows (raw kappa>0 stratum; identical after
    # stage 1): merge, zeroing unit 1's column (global: h1 = h0).
    q0 = p_cur[0]
    if (row3_l1(q0, 0) == row3_l1(q0, 1) and row3_l1(q0, 0) != (0, 0, 0)
            and col_l1(q0, 1) != (0, 0)):
        q = pc(q0)
        for j in range(2):
            q[2][j][0] = q[2][j][0] + q[2][j][1]
            q[2][j][1] = F(0)
        step(q, "A7", "L1 tied rows: shear merge, column 1 -> 0")
    # Stage 5 (L-A): A12 — zero-column LIVE L1 unit: row globally free
    # -> dead.
    for i in range(2):
        q0 = p_cur[0]
        if (col_l1(q0, i) == (0, 0) and row3_l1(q0, i) != (0, 0, 0)):
            q = pc(q0); q[0][i] = [F(0), F(0)]; q[1][i] = F(0)
            step(q, "A12", f"L1 unit {i} zero column: row -> dead")
    # Stage 6: B1 — tier-box-inactive L1 unit -> dead (+ column 0)
    for i in range(2):
        q0 = p_cur[0]
        u = row3_l1(q0, i)
        if u != (0, 0, 0) and l1_maxz(u, Mt) <= 0:
            q = pc(q0)
            q[0][i] = [F(0), F(0)]; q[1][i] = F(0)
            q[2][0][i] = F(0); q[2][1][i] = F(0)
            step(q, "B1", f"L1 unit {i} tier-inactive (maxz={l1_maxz(u, Mt)}) -> dead")
    # Stage 7: A2 — L2 row normalization
    for j in range(2):
        q0 = p_cur[0]
        w = row3_l2(q0, j)
        k = first_nonzero(w)
        if k is not None:
            d = F(1) / abs(w[k])
            if d != 1:
                step(move_a2(q0, j, d), "A2", f"L2 rescale unit {j} by {d}")
    # Stage 8: A9 (const-dead L2 unify), A8 (dead L2 outw -> 0),
    #          A11 (non-live L2: outw=0 -> row/bias globally free -> 0)
    for j in range(2):
        q0 = p_cur[0]
        if (q0[2][j][0], q0[2][j][1]) == (0, 0) and q0[3][j] < 0:
            q = pc(q0); q[3][j] = F(0)
            step(q, "A9", f"L2 unit {j} const-dead b={q0[3][j]} -> dead")
    for j in range(2):
        q0 = p_cur[0]
        if row3_l2(q0, j) == (0, 0, 0) and q0[4][j] != 0:
            q = pc(q0); q[4][j] = F(0)
            step(q, "A8", f"L2 dead unit {j} outw -> 0")
    for j in range(2):
        q0 = p_cur[0]
        if q0[4][j] == 0 and row3_l2(q0, j) != (0, 0, 0):
            q = pc(q0); q[2][j] = [F(0), F(0)]; q[3][j] = F(0)
            step(q, "A11", f"L2 unit {j} non-live (outw=0): row -> dead")
    # Stage 9: B2 — tier-box-inactive L2 unit -> dead (+ outw 0)
    for j in range(2):
        q0 = p_cur[0]
        if row3_l2(q0, j) != (0, 0, 0) and l2_inactive(q0, j, Mt):
            q = pc(q0)
            q[2][j] = [F(0), F(0)]; q[3][j] = F(0); q[4][j] = F(0)
            step(q, "B2", f"L2 unit {j} tier-inactive -> dead")
    # Stage 10: A10 — tied L2 rows (kappa>0): merge outw, outw[1] -> 0
    q0 = p_cur[0]
    if (row3_l2(q0, 0) == row3_l2(q0, 1) and row3_l2(q0, 0) != (0, 0, 0)
            and q0[4][1] != 0):
        q = pc(q0)
        q[4][0] = q[4][0] + q[4][1]
        q[4][1] = F(0)
        step(q, "A10", "L2 tied rows: outw merge, outw[1] -> 0")
    # Stage 11: A3 — L1 sort by (row3, column)
    order = sorted([0, 1], key=lambda i: (row3_l1(p_cur[0], i),
                                          col_l1(p_cur[0], i)))
    if order != [0, 1]:
        step(swap_l1(p_cur[0]), "A3", "L1 unit sort (swap)")
    # Stage 12: A4 — L2 sort by (row3, outw)
    order = sorted([0, 1], key=lambda j: (row3_l2(p_cur[0], j), p_cur[0][4][j]))
    if order != [0, 1]:
        step(swap_l2(p_cur[0]), "A4", "L2 unit sort (swap)")
    return p_cur[0], log

def pipeline(p0, Mt, tier):
    """Canonicalization to a FIXPOINT (idempotent by construction):
    the L2 stages (A11/B2/A8) can re-zero L1 columns, requiring the
    L1 block (A12/A5) to re-run; bounded rounds, loud failure if no
    fixpoint is reached."""
    p = pc(p0)
    log = []
    for _ in range(6):
        q, lg = _pipeline_round(p, Mt)
        log.extend(lg)
        if ser(q) == ser(p):
            return p, log
        p = q
    raise RuntimeError(f"canon fixpoint not reached in 6 rounds: {ser(p0)[:100]}")

def canon(p, tier):
    """Canonical form at the tier. For tier C the admission box is the
    certified box of the INPUT net (preregistered: computed once).
    Enumerates the <=2 L2 gauge permutations (belt-and-braces closure
    of the L1-sort <-> L2-perm interaction) and keeps the lex-min
    serialization."""
    if tier == "C":
        Mt = certified_M(p)
    elif tier == "4":
        Mt = F(4)
    elif tier == "2":
        Mt = F(2)
    else:
        raise ValueError(tier)
    best = None
    for variant in ("id", "swap"):
        log = []
        p0 = pc(p)
        if variant == "swap":
            p0 = swap_l2(p0)
            log.append(rec("A4", "L2 gauge permutation preamble", p, p0))
        q, lg = pipeline(p0, Mt, tier)
        log.extend(lg)
        s = ser(q)
        if best is None or s < best[2]:
            best = (q, log, s)
    return best  # (params, log, serial)

# ----------------------------------------------------------------------
# Chain assembly + step verification (E1/E2/E3; report §7; the λ109
# standard, binding). [verify_step/verify_chain copied verbatim from
# atlas_census.py l.503–559]
# ----------------------------------------------------------------------

def invert_log(log):
    out = []
    for r in reversed(log):
        out.append({"t": "inv:" + r["t"], "desc": "inverse of " + r["desc"],
                    "b": r["a"], "a": r["b"]})
    return out

# NEW λ117: R records carry the C-R* certificate + (unit, β); the inverse
# of an R step is certified VIA THE INVOLUTION at the forward move's
# before-state, so the inverted record must KEEP the forward metadata
# (the λ109 invert_log, verbatim above, drops unknown keys).
# NEW λ123: D records carry the C-D* certificate + (unit, a′, b′) with the
# same involution convention (the pure D admission decision is symmetric:
# g_j = g_j′ — the inverse's certificate is the forward certificate).
# NEW λ128: M records carry the C-M certificate + (unit, a′, b′, θ) with
# the same convention (ADM-M is symmetric in (N, N′): the inverse
# M(i; a, b; θ_old) is admitted at N′ iff M(i; a′, b′; θ) is admitted at
# N — the inverse's certificate is the forward certificate, re-checked
# at the forward before-state; the inv:R/inv:D lesson, applied as inv:M).
def invert_log_keep_r(log):
    out = []
    for r in reversed(log):
        ir = {"t": "inv:" + r["t"], "desc": "inverse of " + r["desc"],
              "b": r["a"], "a": r["b"]}
        if r["t"] == "R":
            ir["unit"] = r["unit"]
            ir["beta"] = r["beta"]
            ir["cert"] = r["cert"]
        if r["t"] == "D":
            ir["unit"] = r["unit"]
            ir["ap"] = r["ap"]
            ir["bp"] = r["bp"]
            ir["cert"] = r["cert"]
        if r["t"] == "M":
            ir["unit"] = r["unit"]
            ir["ap"] = r["ap"]
            ir["bp"] = r["bp"]
            ir["theta"] = r["theta"]
            ir["cert"] = r["cert"]
        out.append(ir)
    return out

def grid_points(M, n):
    step = 2 * M / F(n - 1)
    return [(F(-M) + i * step, F(-M) + j * step)
            for i in range(n) for j in range(n)]

def verify_step(rb, ra, tier):
    """Verify one chain step: f(before) = f(after) EXACTLY on the step's
    admission box (E1 own evaluator grids + E2 machinery grid) and on
    the ground-truth box (E3 exact arrangement decision)."""
    if tier == "C":
        Mt = certified_M(rb)
    elif tier == "4":
        Mt = F(4)
    else:
        Mt = F(2)
    res = {"tier": tier, "Mt": str(Mt)}
    pts = grid_points(Mt, 17) + grid_points(Mt, 33)
    e1 = sum(1 for x in pts if f_eval(rb, x) != f_eval(ra, x))
    res["E1_grid_mismatch"] = e1
    nb, na = mk_net(rb), mk_net(ra)
    e2 = dis = 0
    for x in grid_points(Mt, 17):
        vb = rp.forward(nb, x)[0][0]
        va = rp.forward(na, x)[0][0]
        if vb != va:
            e2 += 1
        if vb != f_eval(rb, x) or va != f_eval(ra, x):
            dis += 1
    res["E2_grid_mismatch"] = e2
    res["E2_engine_disagree"] = dis
    ok3, nv, _ = e3_equal(rb, ra)
    res["E3_box_equal"] = bool(ok3)
    res["E3_vertices"] = nv
    res["data_mismatch_4box_17"] = sum(
        1 for x in grid_points(4, 17) if f_eval(rb, x) != f_eval(ra, x))
    ok = (e1 == 0 and e2 == 0 and dis == 0 and ok3)
    return ok, res

def verify_chain(chain, tier):
    """chain: list of records with b/a serialized params. Returns
    (all_ok, per-step results)."""
    steps = []
    ok_all = True
    for r in chain:
        pb = deser(r["b"]); pa = deser(r["a"])
        ok, res = verify_step(pb, pa, tier)
        res["move"] = r["t"]; res["desc"] = r["desc"]
        steps.append(res)
        ok_all = ok_all and ok
    return ok_all, steps

# ----------------------------------------------------------------------
# Bounded status-move BFS (λ109 report §5).
# [copied verbatim from atlas_census.py l.568–668]
# ----------------------------------------------------------------------

def b_edges(sp, other, tier):
    """Admissible B-family edges from canonical state sp toward the
    other side's canon 'other'. Returns (target_params, record,
    invertible_at_tier)."""
    out = []
    if tier == "C":
        Mt = certified_M(sp)
    elif tier == "4":
        Mt = F(4)
    else:
        Mt = F(2)
    # --- L1 units
    for i in range(2):
        u = row3_l1(sp, i)
        dead = (u == (0, 0, 0))
        inactive = dead or l1_maxz(u, Mt) <= 0
        if not inactive:
            continue
        if not dead:
            q = pc(sp)
            q[0][i] = [F(0), F(0)]; q[1][i] = F(0)
            q[2][0][i] = F(0); q[2][1][i] = F(0)
            out.append((q, {"t": "B1-kill", "desc": f"BFS B1 kill L1 unit {i}",
                            "b": ser(sp), "a": ser(q)}, True))
        # targeted revivals (other side's rows, if inactive on THIS box)
        for i2 in range(2):
            orow = row3_l1(other, i2)
            if orow == (0, 0, 0):
                continue
            if l1_maxz(orow, Mt) > 0:
                continue
            q = pc(sp)
            q[0][i] = [orow[0], orow[1]]; q[1][i] = orow[2]
            q[2][0][i] = other[2][0][i2]; q[2][1][i] = other[2][1][i2]
            out.append((q, {"t": "B1-revive-to",
                            "desc": f"BFS B1 revive L1 unit {i} to other's unit {i2}",
                            "b": ser(sp), "a": ser(q)}, False))
        # canonical revival (column 0)
        q = pc(sp)
        q[0][i] = [F(1), F(0)]; q[1][i] = -(Mt + 1)
        q[2][0][i] = F(0); q[2][1][i] = F(0)
        out.append((q, {"t": "B1-revive",
                        "desc": f"BFS B1 canonical revival L1 unit {i}",
                        "b": ser(sp), "a": ser(q)}, False))
    # --- L2 units
    for j in range(2):
        if not l2_inactive(sp, j, Mt):
            continue
        if row3_l2(sp, j) != (0, 0, 0):
            q = pc(sp)
            q[2][j] = [F(0), F(0)]; q[3][j] = F(0); q[4][j] = F(0)
            out.append((q, {"t": "B2-kill", "desc": f"BFS B2 kill L2 unit {j}",
                            "b": ser(sp), "a": ser(q)}, True))
        for j2 in range(2):
            orow2 = (other[2][j2][0], other[2][j2][1])
            ob2 = other[3][j2]
            if (orow2, ob2) == ((0, 0), 0):
                continue
            if not l2_inactive_with(sp, orow2, ob2, Mt):
                continue
            q = pc(sp)
            q[2][j] = [orow2[0], orow2[1]]; q[3][j] = ob2
            q[4][j] = other[4][j2]
            out.append((q, {"t": "B2-revive-to",
                            "desc": f"BFS B2 revive L2 unit {j} to other's unit {j2}",
                            "b": ser(sp), "a": ser(q)}, False))
        # canonical L2 revival (outw 0)
        H = max(l2_hmax(sp, 0, Mt), l2_hmax(sp, 1, Mt))
        q = pc(sp)
        q[2][j] = [F(1), F(0)]; q[3][j] = -(H + 1); q[4][j] = F(0)
        out.append((q, {"t": "B2-revive",
                        "desc": f"BFS B2 canonical revival L2 unit {j}",
                        "b": ser(sp), "a": ser(q)}, False))
    return out

def bfs(start_params, other_params, tier, invertible_only, max_depth=3, cap=500):
    """Forward BFS over B-edges. Returns {canonical_serial: path} for
    all states within depth max_depth (path = list of records)."""
    c0, log0, s0 = canon(start_params, tier)
    found = {s0: []}
    frontier = [(c0, [])]
    explored = 0
    for depth in range(max_depth):
        nxt = []
        for (sp, path) in frontier:
            for (q, r, inv) in b_edges(sp, other_params, tier):
                if invertible_only and not inv:
                    continue
                cq, clog, cs = canon(q, tier)
                if cs in found:
                    continue
                full = path + [r] + clog
                found[cs] = full
                explored += 1
                nxt.append((cq, full))
                if explored >= cap:
                    return found, True
        frontier = nxt
        if not frontier:
            break
    return found, False

# ----------------------------------------------------------------------
# Ground truth loading. [copied verbatim from atlas_census.py l.674–687]
# ----------------------------------------------------------------------

def load_pairs():
    hunt = json.load(open(R + "/audits/l78-fg-p1-audit-results.json"))["hunt"]
    splits = sorted(hunt["split_groups_equal_fp_diff_fk"], key=lambda g: -g["size"])
    pairs = []
    for grp in splits[:12]:
        members = grp["members"]
        rep = members[0]
        for m in members[1:12]:
            pairs.append({"fp": grp["fp"], "rep": rep, "vs": m})
    return pairs

def build_params_of(src, n):
    seed = 20261120 if src == "frozen-sub" else 20261122
    return net_to_params(net_n(seed, n))

# ----------------------------------------------------------------------
# Canon stability battery (λ109 integrity gate).
# [copied verbatim from atlas_census.py l.693–812]
# ----------------------------------------------------------------------

def battery():
    """canon(T(N)) must byte-equal canon(N) for every declared move T
    on strata covering all move types. Any failure is a loud FAIL."""
    results = []
    fails = 0
    # strata samples: a few frozen nets + synthetic degenerate cases
    samples = [build_params_of("frozen-sub", n) for n in (7, 197, 137, 542, 44)]
    # synthetic: dead row + proper row (P2b), tied rows (kappa>0),
    # const-dead, grazing row, non-live L2, zero-column L1.
    base = samples[0]
    p2b = pc(base); p2b[0][1] = [F(0), F(0)]; p2b[1][1] = F(0)
    tied = pc(base); tied[0][1] = [2 * base[0][0][0], 2 * base[0][0][1]]
    tied[1][1] = 2 * base[1][0]
    cdead = pc(base); cdead[0][1] = [F(0), F(0)]; cdead[1][1] = F(-1)
    graz = pc(base); graz[0][1] = [F(1), F(0)]; graz[1][1] = F(-2)
    nlive = pc(base); nlive[4][1] = F(0); nlive[2][1] = [F(3), F(-1)]
    zcol = pc(base); zcol[2][0][1] = F(0); zcol[2][1][1] = F(0)
    H2 = l2_hmax(base, 0, F(2))
    l2inact = pc(base)
    l2inact[2][1] = [F(1), F(0)]; l2inact[3][1] = -(H2 + 1); l2inact[4][1] = F(5)
    samples += [p2b, tied, cdead, graz, nlive, zcol, l2inact]

    def check(p, tier, desc):
        nonlocal fails
        c = canon(p, tier)[2]
        results.append((desc, tier, c[:16]))
        return c

    for idx, s in enumerate(samples):
        for tier in ("C", "4", "2"):
            c0 = check(s, tier, f"sample{idx}")
            # A1 positive rescales
            for (i, c) in ((0, F(3)), (1, F(1, 3)), (1, F(5, 7))):
                if row3_l1(s, i) != (0, 0, 0):
                    g = move_a1(s, i, c)
                    if canon(g, tier)[2] != c0:
                        fails += 1
                        print(f"  BATTERY FAIL: A1 sample{idx} tier{tier} unit{i} c={c}", flush=True)
            # A2 rescales
            for (j, d) in ((0, F(2)), (1, F(1, 5))):
                g = move_a2(s, j, d)
                if canon(g, tier)[2] != c0:
                    fails += 1
                    print(f"  BATTERY FAIL: A2 sample{idx} tier{tier} unit{j} d={d}", flush=True)
            # A3/A4 permutations
            if canon(swap_l1(s), tier)[2] != c0:
                fails += 1; print(f"  BATTERY FAIL: A3 sample{idx} tier{tier}", flush=True)
            if canon(swap_l2(s), tier)[2] != c0:
                fails += 1; print(f"  BATTERY FAIL: A4 sample{idx} tier{tier}", flush=True)
            # A5: dead-unit column (p2b sample)
            if s is p2b or (s[0][1] == [0, 0] and s[1][1] == 0):
                g = pc(s); g[2][0][1] = F(2); g[2][1][1] = F(-1)
                if canon(g, tier)[2] != c0:
                    fails += 1; print(f"  BATTERY FAIL: A5 sample{idx} tier{tier}", flush=True)
            # A6: const-dead -> dead
            if s is cdead or ((s[0][1][0], s[0][1][1]) == (0, 0) and s[1][1] < 0):
                g = pc(s); g[1][1] = F(0)
                if canon(g, tier)[2] != c0:
                    fails += 1; print(f"  BATTERY FAIL: A6 sample{idx} tier{tier}", flush=True)
            # A7 shear on raw kappa>0 proportional rows (t, -t/kappa)
            u0 = row3_l1(s, 0); u1 = row3_l1(s, 1)
            if u0 != (0, 0, 0) and u1 != (0, 0, 0):
                k = first_nonzero(u0)
                if u1[k] != 0:
                    kap = u1[k] / u0[k]
                    if kap > 0 and all(u1[i] == kap * u0[i] for i in range(3)):
                        g = pc(s)
                        t = F(2)
                        for j in range(2):
                            g[2][j][0] = g[2][j][0] + t
                            g[2][j][1] = g[2][j][1] - t / kap
                        if canon(g, tier)[2] != c0:
                            fails += 1
                            print(f"  BATTERY FAIL: A7 sample{idx} tier{tier}", flush=True)
            # A11: non-live L2 row change
            if s is nlive or s[4][1] == 0:
                g = pc(s); g[2][1] = [F(7), F(-3)]; g[3][1] = F(2)
                if canon(g, tier)[2] != c0:
                    fails += 1; print(f"  BATTERY FAIL: A11 sample{idx} tier{tier}", flush=True)
            # A12: zero-column L1 row change
            if s is zcol or col_l1(s, 1) == (0, 0):
                g = pc(s); g[0][1] = [F(2), F(1)]; g[1][1] = F(1)
                if canon(g, tier)[2] != c0:
                    fails += 1; print(f"  BATTERY FAIL: A12 sample{idx} tier{tier}", flush=True)
            # A8/A9: dead/const-dead L2 outw and bias
            g = pc(s)
            if (g[2][1][0], g[2][1][1]) == (0, 0) and g[3][1] <= 0 and g[4][1] != 0:
                h = pc(g); h[4][1] = F(4)  # A8 direction on a dead unit: outw change
                if canon(h, tier)[2] != c0:
                    fails += 1; print(f"  BATTERY FAIL: A8 sample{idx} tier{tier}", flush=True)
            # A10: tied L2 rows shear (construct kappa=2 tied pair, then
            # outw shear (outw0+t, outw1-t/2) — f-preserving, canon stable)
            g = pc(s)
            g[2][1] = [2 * g[2][0][0], 2 * g[2][0][1]]; g[3][1] = 2 * g[3][0]
            h = pc(g); t = F(1)
            h[4][0] = g[4][0] + t; h[4][1] = g[4][1] - t / 2
            if canon(h, tier)[2] != canon(g, tier)[2]:
                fails += 1; print(f"  BATTERY FAIL: A10 sample{idx} tier{tier}", flush=True)
            # B1 tier moves: grazing sample at tier 2 (kill + column freedom)
            if s is graz and tier == "2":
                g = pc(s); g[2][0][1] = F(5); g[2][1][1] = F(-2)  # column over grazing
                if canon(g, "2")[2] != c0:
                    fails += 1; print("  BATTERY FAIL: B1-column sample graz tier2", flush=True)
                k = pc(s); k[0][1] = [F(0), F(0)]; k[1][1] = F(0)
                k[2][0][1] = F(0); k[2][1][1] = F(0)
                if canon(k, "2")[2] != c0:
                    fails += 1; print("  BATTERY FAIL: B1-kill sample graz tier2", flush=True)
            # B2 tier move: tier-inactive L2 unit (synthetic, tier 2)
            if tier == "2":
                H = l2_hmax(s, 0, F(2))
                g = pc(s)
                g[2][1] = [F(1), F(0)]; g[3][1] = -(H + 1); g[4][1] = F(5)
                if canon(g, "2")[2] != c0:
                    # only a legal B2 inactivity if outw[1] unit is inactive
                    # in BOTH configurations — verify before declaring FAIL
                    if l2_inactive(g, 1, F(2)) and l2_inactive(s, 1, F(2)):
                        fails += 1
                        print(f"  BATTERY FAIL: B2 sample{idx} tier2", flush=True)
    print(f"battery: {len(samples)} samples x 3 tiers, FAILS = {fails}", flush=True)
    return fails

# ======================================================================
# NEW λ117 — THE R-FAMILY BLOCK (report.md §3, §5; C-R* per L-B)
# ======================================================================

def r_move(p, i, beta):
    """R(i, β) (§3): b1[i] → b1[i]+β; b2[j] → b2[j] − W2[j][i]·β for
    BOTH j. Nothing else changes (the compensation amount is forced by
    the R+ identity (I))."""
    q = pc(p)
    q[1][i] = q[1][i] + beta
    for j in range(2):
        q[3][j] = q[3][j] - q[2][j][i] * beta
    return q

def neg_enters(v, a, Mt):
    """L-B exact tangent-cone test: does the {z<0} side ENTER the box
    [−Mt,Mt]² at the z=0 point v (row a ≠ (0,0))?  v ∈ closure({z<0}∩B)
    iff some tangent direction u of B at v has a·u < 0; per coordinate:
    v_k = Mt ⇒ u_k ≤ 0 (enters iff a_k > 0); v_k = −Mt ⇒ u_k ≥ 0
    (enters iff a_k < 0); otherwise u_k free (enters iff a_k ≠ 0)."""
    for k in range(2):
        ak = a[k]; vk = v[k]
        if vk == Mt:
            if ak > 0:
                return True
        elif vk == -Mt:
            if ak < 0:
                return True
        else:
            if ak != 0:
                return True
    return False

def cr_checkset(p, i, beta, Mt, closure=True):
    """The exact arrangement-vertex check set: vertices of
    closure({z<0}∩[−Mt,Mt]²) (C-R*, L-B) — closure=False gives the
    frozen §5 closed-domain set {z≤0}∩box (kept for the L-B
    falsification record).  Lines (a,b,c) denote a·x + b·y + c = 0
    (the λ78/λ109 convention, verified here first-hand)."""
    W1, b1 = p[0], p[1]
    a0, a1 = W1[i][0], W1[i][1]
    lines = []
    if (a0, a1) != (0, 0):
        lines.append((a0, a1, b1[i]))            # z = 0 wall
        if beta != 0:
            lines.append((a0, a1, b1[i] + beta))  # z = −β wall
    oa0, oa1 = W1[1 - i][0], W1[1 - i][1]
    if (oa0, oa1) != (0, 0):
        lines.append((oa0, oa1, b1[1 - i]))       # the (1−i)-unit wall
    sel = []
    for v in arrangement_vertices(lines, Mt):
        z = a0 * v[0] + a1 * v[1] + b1[i]
        if z < 0:
            sel.append(v)
        elif z == 0 and (a0, a1) != (0, 0):
            if (not closure) or neg_enters(v, (a0, a1), Mt):
                sel.append(v)
    return sel

def cr_eval(p, i, j, beta, v):
    """(s_j, F2_j, z) at point v (F2 = s_j + c_j·(σ(z+β)−β), the new
    pre-activation on {z ≤ 0})."""
    W1, b1, W2, b2, outw = p
    z_oth = W1[1 - i][0] * v[0] + W1[1 - i][1] * v[1] + b1[1 - i]
    s = W2[j][1 - i] * sigma(z_oth) + b2[j]
    z = W1[i][0] * v[0] + W1[i][1] * v[1] + b1[i]
    f2 = s + W2[j][i] * (sigma(z + beta) - beta)
    return s, f2, z

def cr_star(p, i, beta, Mt, closure=True):
    """C-R* admission decision for β ≥ 0 at box [−Mt,Mt]² (§5 + L-B):
    R(i,β) preserves f on B iff for every LIVE reader j (outw[j]≠0,
    c_j=W2[j][i]≠0) both (1) s_j ≤ 0 and (2) s_j + c_j(σ(z+β)−β) ≤ 0
    hold on closure({z<0}∩B); decided exactly at the arrangement
    vertices.  closure=False runs the frozen §5 closed-domain form
    (the L-B record).  Returns (admitted, cert)."""
    assert beta >= 0
    W1, b1, W2, b2, outw = p
    pts = cr_checkset(p, i, beta, Mt, closure)
    cert = {"unit": i, "beta": str(beta), "Mt": str(Mt),
            "n_check": len(pts), "readers": {},
            "domain": "closure{z<0} (C-R*)" if closure else "closed{z<=0} (frozen C-R)"}
    admitted = True
    any_live = False
    for j in range(2):
        c_j = W2[j][i]
        if outw[j] == 0 or c_j == 0:
            continue
        any_live = True
        max_s = max_f2 = None
        arg = None
        arg_z = None
        arg_s = None
        arg_s_z = None
        for v in pts:
            s, f2, z = cr_eval(p, i, j, beta, v)
            if max_s is None or s > max_s:
                max_s = s; arg_s = v; arg_s_z = z
            if max_f2 is None or f2 > max_f2:
                max_f2 = f2; arg = v; arg_z = z
        viol = bool(pts) and (max_s > 0 or max_f2 > 0)
        clause = None
        if viol:
            admitted = False
            clause = "(1) s_j>0" if max_s > 0 else "(2) s_j+c_j(σ(z+β)−β)>0"
        cert["readers"][str(j)] = {
            "c": str(c_j),
            "max_s": None if max_s is None else str(max_s),
            "max_f2": None if max_f2 is None else str(max_f2),
            "violated": viol, "clause": clause,
            "argmax": None if arg is None else [str(arg[0]), str(arg[1])],
            "argmax_z": None if arg_z is None else str(arg_z),
            "argmax_s": None if arg_s is None else [str(arg_s[0]), str(arg_s[1])],
            "argmax_s_z": None if arg_s_z is None else str(arg_s_z),
        }
    cert["vacuous"] = (not any_live) or (not pts)
    cert["any_live_reader"] = any_live
    return admitted, cert

def tier_box(p, tier):
    if tier == "C":
        return certified_M(p)
    if tier == "4":
        return F(4)
    if tier == "2":
        return F(2)
    raise ValueError(tier)

def admit_R(p, i, beta, box):
    """Admission of R(i, β) under C-R* (§7).  box: a Fraction M (fixed
    box) or a tier name; at tier C the box is certified_M(p) — the
    admission box of the PRE-MOVE net (the λ109 step convention, also
    the box verify_step uses; with a fixed box the involution (S2) is
    then exact: f(p)=f(p·R) on B ⟺ C-R* for −β at p·R on B).
    β < 0 is decided by evaluating C-R* for −β at p·R(i,β) (the frozen
    §7 involution clause).  Returns (admitted, cert)."""
    if isinstance(box, str):
        Mt = tier_box(p, box)
    else:
        Mt = F(box)
    if beta >= 0:
        ok, cert = cr_star(p, i, beta, Mt)
        cert["direction"] = "direct"
        cert["evaluated_at"] = ser(p)
    else:
        q = r_move(p, i, beta)
        ok, cert = cr_star(q, i, -beta, Mt)
        cert["direction"] = "involution (S2)"
        cert["evaluated_at"] = ser(q)
    cert["before"] = ser(p)
    cert["box"] = str(Mt)
    return ok, cert

# ======================================================================
# NEW λ117 — the wall-matching bridge search (§7 frozen scope)
# ======================================================================

def wall_betas(src, tgt):
    """Wall-matching candidates (§7): slide a source unit's wall LINE
    onto a wall line of a unit of the target state.  Direction parts
    proportional with μ (target row = μ·source row, componentwise);
    β = b_target/μ − b_source (the skeleton's formula, verified here:
    source wall {a_s·x + b_s + β = 0} = {a_t·x + b_t = 0} needs
    (b_s+β)/μ = b_t).  β = 0 skipped.  Returns [(i, beta, target_k)]."""
    out = []
    for i in range(2):
        sa = (src[0][i][0], src[0][i][1])
        if sa == (0, 0):
            continue
        sb = src[1][i]
        for k in range(2):
            ta = (tgt[0][k][0], tgt[0][k][1])
            if ta == (0, 0):
                continue
            tb = tgt[1][k]
            mu = None
            okp = True
            for c in range(2):
                if sa[c] != 0:
                    m = ta[c] / sa[c]
                    if mu is None:
                        mu = m
                    elif mu != m:
                        okp = False
                        break
                else:
                    if ta[c] != 0:
                        okp = False
                        break
            if not okp or mu is None or mu == 0:
                continue
            beta = tb / mu - sb
            if beta == 0:
                continue
            out.append((i, beta, k))
    return out

class BridgeBudget:
    """Loud, never-silent caps (§7): ≤200 admission checks, ≤60 canon
    calls, ≤12 explored states per level per (pair, tier, side)."""
    def __init__(self):
        self.adm = 0
        self.canon = 0
        self.ADM_CAP = 200
        self.CANON_CAP = 60
        self.adm_capped = False
        self.canon_capped = False
        self.state_capped = {"A": False, "B": False}

def r_bridge(pa, pb, tier):
    """The §7 frozen-scope R-bridge search between sides A (params pa)
    and B (params pb) at the tier.  Levels 0/1/2 per side; level-0 states
    = {raw, canon}; level-1 targets = the other side's level-0 states;
    level-2 targets = the other side's level-1 (raw + canon) states
    ("the other side's depth-1 bridged canonical states' walls").
    Meet = equality of canonical forms (or raw params).  Returns
    (found, chain_or_None, info)."""
    bud = BridgeBudget()
    info = {"admission_checks": 0, "canon_calls": 0, "candidates": 0,
            "admitted_moves": 0, "clause1_rejects": 0, "clause2_rejects": 0,
            "adm_capped": False, "canon_capped": False,
            "state_capped_A": False, "state_capped_B": False,
            "levels": {}}

    def canon_counted(p):
        if bud.canon >= bud.CANON_CAP:
            bud.canon_capped = True
            return None
        bud.canon += 1
        info["canon_calls"] = bud.canon
        return canon(p, tier)

    sides = {}
    for side, p0 in (("A", pa), ("B", pb)):
        c = canon_counted(p0)
        if c is None:
            info["canon_capped"] = True
            return False, None, info
        # level-0 source states = {raw, canon} — BOTH are R-move sources
        raw_node = {"raw": p0, "path": [], "cser": c[2], "cpath": list(c[1])}
        nodes = [raw_node]
        if c[2] != ser(p0):
            canon_node = {"raw": c[0], "path": list(c[1]),
                          "cser": c[2], "cpath": []}
            nodes.append(canon_node)
        sides[side] = {"level": [nodes], "seen_raw": {ser(p0), c[2]},
                       "all": list(nodes)}

    def meet_check():
        for na in sides["A"]["all"]:
            for nb in sides["B"]["all"]:
                if na["cser"] is not None and na["cser"] == nb["cser"]:
                    return ("canon", na, nb)
                if ser(na["raw"]) == ser(nb["raw"]):
                    return ("raw", na, nb)
        return None

    def expand(side, other, src_nodes, tgt_nodes):
        """One level of R-moves. Returns new nodes (raw + canon)."""
        new = []
        for node in src_nodes:
            for tgt in tgt_nodes:
                for (i, beta, k) in wall_betas(node["raw"], tgt["raw"]):
                    info["candidates"] += 1
                    if bud.adm >= bud.ADM_CAP:
                        bud.adm_capped = True
                        return new
                    bud.adm += 1
                    info["admission_checks"] = bud.adm
                    ok, cert = admit_R(node["raw"], i, beta, tier)
                    if not ok:
                        for rj in cert["readers"].values():
                            if rj["violated"]:
                                if rj["clause"] and rj["clause"].startswith("(1)"):
                                    info["clause1_rejects"] += 1
                                else:
                                    info["clause2_rejects"] += 1
                        continue
                    info["admitted_moves"] += 1
                    q = r_move(node["raw"], i, beta)
                    qs = ser(q)
                    if qs in sides[side]["seen_raw"]:
                        continue
                    rrec = {"t": "R", "desc": f"R(unit {i}, beta {beta}) "
                            f"[wall-matching onto other unit {k}]",
                            "b": ser(node["raw"]), "a": qs,
                            "unit": i, "beta": str(beta), "cert": cert}
                    cq = canon_counted(q)
                    if cq is None:
                        # canon budget exhausted: keep the raw node only
                        nn = {"raw": q, "path": node["path"] + [rrec],
                              "cser": None, "cpath": None}
                        new.append(nn)
                        continue
                    sides[side]["seen_raw"].add(qs)
                    nn = {"raw": q, "path": node["path"] + [rrec],
                          "cser": cq[2], "cpath": list(cq[1])}
                    sides[side]["seen_raw"].add(cq[2])
                    new.append(nn)
                    if len(new) >= 12:
                        bud.state_capped[side] = True
                        info["state_capped_" + side] = True
                        return new
        return new

    for level in (1, 2):
        for side, other in (("A", "B"), ("B", "A")):
            src = sides[side]["level"][-1]
            tgt = sides[other]["all"]
            new = expand(side, other, src, tgt)
            if new:
                sides[side]["level"].append(new)
                sides[side]["all"].extend(new)
            info["levels"][f"L{level}{side}"] = len(new)
        m = meet_check()
        if m is not None:
            kind, na, nb = m
            if kind == "canon":
                chainA = na["path"] + list(na["cpath"])
                chainB = nb["path"] + list(nb["cpath"])
            else:
                chainA = list(na["path"])
                chainB = list(nb["path"])
            chain = chainA + invert_log_keep_r(chainB)
            for k2 in range(len(chain) - 1):
                if chain[k2]["a"] != chain[k2 + 1]["b"]:
                    info["CONTIGUITY_FAIL"] = f"step {k2}"
                    return False, None, info
            info["adm_capped"] = bud.adm_capped
            info["canon_capped"] = bud.canon_capped
            return True, chain, info

    info["adm_capped"] = bud.adm_capped
    info["canon_capped"] = bud.canon_capped
    return False, None, info


def active_dirs(p, Mt):
    """Normalized DIRECTION multiset of the box-active L1 rows (the
    λ109 obstruction witness engine, direction-only variant)."""
    def norm_shape(u):
        k = first_nonzero(u)
        if k is None:
            return u
        c = F(1) / abs(u[k])
        return tuple(c * x for x in u)
    return sorted(norm_shape((p[0][i][0], p[0][i][1])) for i in range(2)
                  if (p[0][i][0], p[0][i][1]) != (0, 0)
                  and l1_maxz(row3_l1(p, i), Mt) > 0)

def all_dirs(*ps):
    """All nonzero row directions of the given states (normalized)."""
    def norm_shape(u):
        k = first_nonzero(u)
        if k is None:
            return u
        c = F(1) / abs(u[k])
        return tuple(c * x for x in u)
    out = set()
    for p in ps:
        for i in range(2):
            a = (p[0][i][0], p[0][i][1])
            if a != (0, 0):
                out.add(norm_shape(a))
    return out

# ======================================================================
# NEW λ123 — THE D-FAMILY BLOCK (report.md §3–§7; C-D* per §5)
# ======================================================================

def d_move(p, i, ap, bp):
    """D(i; a′, b′) (§3): (W1[i], b1[i]) := (a′, b′); NOTHING else
    changes (the pure form — c_j and s_j are move-invariant)."""
    q = pc(p)
    q[0][i] = [F(ap[0]), F(ap[1])]
    q[1][i] = F(bp)
    return q

def rows_parallel(a, b):
    return a[0] * b[1] - a[1] * b[0] == 0

def genuine_dir_change(p, i, ap):
    """The declared genuineness test (§3): a′ ≠ (0,0) and a′ not a
    scalar multiple of a (the a = (0,0) revival case is genuine)."""
    ap = (F(ap[0]), F(ap[1]))
    if ap == (F(0), F(0)):
        return False
    a = (p[0][i][0], p[0][i][1])
    if a == (F(0), F(0)):
        return True
    return not rows_parallel(a, ap)

def reader_lines(p, j):
    """Kink lines of the reader function g_j (§4): the two L1 walls +
    the composed σ-mask lines (the kink_lines pattern, per reader)."""
    W1, b1, W2, b2, outw = p
    lines = []
    for i in range(2):
        a1, a2 = W1[i]
        if (a1, a2) != (0, 0):
            lines.append((a1, a2, b1[i]))
    for s in ((0, 0), (0, 1), (1, 0), (1, 1)):
        ae0 = ae1 = F(0)
        c = b2[j]
        for i in range(2):
            if s[i]:
                ae0 += W2[j][i] * W1[i][0]
                ae1 += W2[j][i] * W1[i][1]
                c += W2[j][i] * b1[i]
        if (ae0, ae1) != (0, 0):
            lines.append((ae0, ae1, c))
    return lines

def g_eval(p, j, x):
    W1, b1, W2, b2, outw = p
    h = [sigma(W1[k][0] * x[0] + W1[k][1] * x[1] + b1[k]) for k in range(2)]
    return sigma(W2[j][0] * h[0] + W2[j][1] * h[1] + b2[j])

def d_admit_reader(p, q, j, Mt):
    """C-D* (ADM) clause for one live reader j: g_j = g_j′ on
    [−Mt,Mt]², decided exactly at the arrangement vertices of the
    combined reader kink lines (both states) ∩ box (the λ78/λ109 E3
    argument per reader: the difference is affine per cell, so it
    vanishes on the box iff it vanishes at all in-box vertices)."""
    lines = reader_lines(p, j) + reader_lines(q, j)
    pts = arrangement_vertices(lines, Mt)
    bad = None
    for x in pts:
        if g_eval(p, j, x) != g_eval(q, j, x):
            bad = x
            break
    return bad is None, len(pts), bad

def d_admit(p, i, ap, bp, box):
    """C-D* (ADM) admission of D(i; a′, b′) at the box (a Fraction M or
    a tier name; tier C: the PRE-move net's certified box, the λ109
    convention).  The decision is symmetric (g_j = g_j′), hence an
    involution: the inverse move's certificate is the forward one,
    re-checked at the forward before-state (the inv:R lesson, inv:D)."""
    if isinstance(box, str):
        Mt = tier_box(p, box)
    else:
        Mt = F(box)
    q = d_move(p, i, ap, bp)
    W1, b1, W2, b2, outw = p
    cert = {"unit": i, "ap": [str(ap[0]), str(ap[1])], "bp": str(bp),
            "Mt": str(Mt), "readers": {}, "live_readers": 0,
            "n_check": 0, "kind": None}
    admitted = True
    for j in range(2):
        c_j = W2[j][i]
        if outw[j] == 0 or c_j == 0:
            continue
        cert["live_readers"] += 1
        ok, nv, bad = d_admit_reader(p, q, j, Mt)
        cert["readers"][str(j)] = {
            "c": str(c_j), "equal": bool(ok), "n_vertices": nv,
            "bad_vertex": None if bad is None else [str(bad[0]), str(bad[1])]}
        cert["n_check"] += nv
        if not ok:
            admitted = False
    cert["vacuous"] = cert["live_readers"] == 0
    cert["before"] = ser(p)
    cert["box"] = str(Mt)
    return admitted, cert

# --- exact convex-polygon utilities for the (V)-classifier (§4/§5) ---

def _clip_halfplane(poly, ln):
    """Sutherland–Hodgman clip of convex poly (vertex list) by
    {a·x + b·y + c >= 0} for ln = (a, b, c). Exact Fractions."""
    (a, b, c) = ln
    if not poly:
        return []
    out = []
    n = len(poly)
    for k in range(n):
        cur, nxt = poly[k], poly[(k + 1) % n]
        dc = a * cur[0] + b * cur[1] + c
        dn = a * nxt[0] + b * nxt[1] + c
        if dc >= 0:
            out.append(cur)
        if (dc > 0 and dn < 0) or (dc < 0 and dn > 0):
            t = dc / (dc - dn)
            out.append((cur[0] + t * (nxt[0] - cur[0]),
                        cur[1] + t * (nxt[1] - cur[1])))
    res = []
    for v in out:
        if not res or v != res[-1]:
            res.append(v)
    if len(res) > 1 and res[0] == res[-1]:
        res.pop()
    return res

def _poly_area(poly):
    """|Signed area| (shoelace), exact."""
    if len(poly) < 3:
        return F(0)
    s = F(0)
    n = len(poly)
    for k in range(n):
        x1, y1 = poly[k]
        x2, y2 = poly[(k + 1) % n]
        s += x1 * y2 - x2 * y1
    return abs(s) / 2

def _box_poly(Mt):
    M = F(Mt)
    return [(M, M), (M, -M), (-M, -M), (-M, M)]

def _cells(p, i, Mt):
    """2D cells of the arrangement {L1 walls} ∩ [−Mt,Mt]² as convex
    polygons, with the activity signs (s_0, s_1) at the cell centroid
    (exact).  The reader pre-activation is affine on each cell."""
    W1, b1 = p[0], p[1]
    cuts = []
    for k in range(2):
        a1, a2 = W1[k]
        if (a1, a2) != (0, 0):
            cuts.append((a1, a2, b1[k]))
    polys = [_box_poly(Mt)]
    for ln in cuts:
        nxt = []
        for poly in polys:
            nxt.append(_clip_halfplane(poly, ln))
            nxt.append(_clip_halfplane(poly, (-ln[0], -ln[1], -ln[2])))
        polys = [q for q in nxt if len(q) >= 3 and _poly_area(q) != 0]
    cells = []
    for poly in polys:
        n = len(poly)
        cx = sum(v[0] for v in poly) / n
        cy = sum(v[1] for v in poly) / n
        signs = []
        for k in range(2):
            a1, a2 = W1[k]
            if (a1, a2) == (0, 0):
                signs.append(1 if b1[k] > 0 else 0)
            else:
                signs.append(1 if a1 * cx + a2 * cy + b1[k] > 0 else 0)
        cells.append((poly, tuple(signs)))
    return cells

def _pre_affine(p, j, signs):
    """The reader-j pre-activation's affine piece for the activity
    signs: u(x) = u0·x + u1·y + u_const.  pre = Σ_k W2[j][k]·σ(z_k)
    + b2[j]; on the cell σ(z_k) = z_k exactly for the active k, so the
    bias b2[j] enters ONLY the constant term (DEBUG FIX 2026-11-21
    night: u0/u1 previously initialized to b2[j] — the stream gate-3
    false positives, caught by the smoke run, diagnosed in
    _debug_v.py/_debug_v2.py before any full run)."""
    W1, b1, W2, b2, outw = p
    u0 = F(0)
    u1 = F(0)
    uc = b2[j]
    for k in range(2):
        if signs[k]:
            u0 += W2[j][k] * W1[k][0]
            u1 += W2[j][k] * W1[k][1]
            uc += W2[j][k] * b1[k]
    return (u0, u1, uc)

def vis_nonempty(p, i, j, Mt):
    """The exact (V)-classifier (report.md §4/§5): is the unit-i active
    side VISIBLE to live reader j on the box in state p, i.e.
    Vis = {x ∈ int(B) : pre_j(x) > 0 ∧ z_i(x) > 0} ≠ ∅?
    Per cell of {L1 walls} ∩ box: Q := cell ∩ {pre ≥ 0} ∩ {z_i ≥ 0};
    Vis ≠ ∅ iff some Q is 2-dimensional and one of its vertices has
    pre > 0.  (Proof §4: 2D Q ⇒ {pre > 0}∩rel-int(Q) is a nonempty
    plane-open subset of int(B), and z_i > 0 somewhere in it because an
    affine z_i ≡ 0 on a 2D set forces a = (0,0); a 1D/0D Q lies on the
    constraint lines ⇒ no strict point.  The L-B tangent strata are
    handled by the STRICT min formulation: {pre > 0 ∧ z > 0} is open,
    so any witness — even on the wall or box edge — carries a 2D open
    neighborhood inside int(B).)"""
    W1, b1, W2, b2, outw = p
    a0, a1 = W1[i][0], W1[i][1]
    if (a0, a1) == (0, 0):
        return False  # no active side in this state
    zline = (a0, a1, b1[i])
    for (poly, signs) in _cells(p, i, Mt):
        u = _pre_affine(p, j, signs)
        Q = _clip_halfplane(poly, zline)   # z_i >= 0
        Q = _clip_halfplane(Q, u)          # pre >= 0
        if len(Q) < 3 or _poly_area(Q) == 0:
            continue
        for v in Q:
            if u[0] * v[0] + u[1] * v[1] + u[2] > 0:
                return True
    return False

def d_vis_fail(p, q, i, Mt):
    """Gate-3 check for an ADMITTED instance: does ANY live reader see
    the unit's active side on the box, in EITHER state? (Must be False
    — the central conjecture's characterization.)"""
    W1, b1, W2, b2, outw = p
    for j in range(2):
        if outw[j] == 0 or W2[j][i] == 0:
            continue
        if vis_nonempty(p, i, j, Mt) or vis_nonempty(q, i, j, Mt):
            return j
    return None

def d_candidates(src, tgt, Mt):
    """The §7 frozen D-candidates for source state src toward target
    state tgt at box [−Mt,Mt]²: D-KILL (canonical off-box kill
    positions, B1-killable after the move) + D-MATCH (transfer the
    other side's unit-k row-3 onto this unit's row+bi — dissolves the
    direction obstruction the other way), genuine direction changes
    only."""
    out = []
    for i in range(2):
        a = (src[0][i][0], src[0][i][1])
        if a == (F(0), F(0)):
            continue
        for ap in ((F(1), F(0)), (F(0), F(1))):
            if not genuine_dir_change(src, i, ap):
                continue
            out.append((i, ap, -(Mt + 1), "D-KILL", None))
        for k in range(2):
            ta = (tgt[0][k][0], tgt[0][k][1])
            if ta == (F(0), F(0)):
                continue
            if not genuine_dir_change(src, i, ta):
                continue
            out.append((i, ta, tgt[1][k], "D-MATCH", k))
    return out

def d_bridge(pa, pb, tier):
    """NEW λ123 — the §7 frozen-scope D-extended bridge search between
    sides A (params pa) and B (params pb) at the tier: the λ117
    wall-matching R candidates PLUS the λ123 D-KILL / D-MATCH
    candidates, both sides, levels 1/2, the λ117 budget caps (≤200
    admission checks, ≤60 canon calls, ≤12 explored states per level
    per side), meet = canon/raw equality. Returns (found, chain, info)."""
    bud = BridgeBudget()
    info = {"admission_checks": 0, "canon_calls": 0, "candidates": 0,
            "admitted_moves": 0, "d_admitted": 0, "r_admitted": 0,
            "d_rejects": 0, "clause1_rejects": 0, "clause2_rejects": 0,
            "adm_capped": False, "canon_capped": False,
            "state_capped_A": False, "state_capped_B": False,
            "levels": {}}

    def canon_counted(p):
        if bud.canon >= bud.CANON_CAP:
            bud.canon_capped = True
            return None
        bud.canon += 1
        info["canon_calls"] = bud.canon
        return canon(p, tier)

    sides = {}
    for side, p0 in (("A", pa), ("B", pb)):
        c = canon_counted(p0)
        if c is None:
            info["canon_capped"] = True
            return False, None, info
        raw_node = {"raw": p0, "path": [], "cser": c[2], "cpath": list(c[1])}
        nodes = [raw_node]
        if c[2] != ser(p0):
            canon_node = {"raw": c[0], "path": list(c[1]),
                          "cser": c[2], "cpath": []}
            nodes.append(canon_node)
        sides[side] = {"level": [nodes], "seen_raw": {ser(p0), c[2]},
                       "all": list(nodes)}

    def meet_check():
        for na in sides["A"]["all"]:
            for nb in sides["B"]["all"]:
                if na["cser"] is not None and na["cser"] == nb["cser"]:
                    return ("canon", na, nb)
                if ser(na["raw"]) == ser(nb["raw"]):
                    return ("raw", na, nb)
        return None

    def expand(side, other, src_nodes, tgt_nodes):
        new = []
        for node in src_nodes:
            for tgt in tgt_nodes:
                Mt = tier_box(node["raw"], tier)
                cands = []
                for (i, beta, k) in wall_betas(node["raw"], tgt["raw"]):
                    cands.append(("R", i, beta, k))
                for (i, ap, bp, kind, k) in d_candidates(
                        node["raw"], tgt["raw"], Mt):
                    cands.append((kind, i, ap, bp, k))
                for cand in cands:
                    info["candidates"] += 1
                    if bud.adm >= bud.ADM_CAP:
                        bud.adm_capped = True
                        return new
                    bud.adm += 1
                    info["admission_checks"] = bud.adm
                    if cand[0] == "R":
                        i, beta, k = cand[1], cand[2], cand[3]
                        ok, cert = admit_R(node["raw"], i, beta, tier)
                        if not ok:
                            for rj in cert["readers"].values():
                                if rj["violated"]:
                                    if rj["clause"] and rj["clause"].startswith("(1)"):
                                        info["clause1_rejects"] += 1
                                    else:
                                        info["clause2_rejects"] += 1
                            continue
                        info["admitted_moves"] += 1
                        info["r_admitted"] += 1
                        q = r_move(node["raw"], i, beta)
                        rrec = {"t": "R",
                                "desc": f"R(unit {i}, beta {beta}) "
                                f"[wall-matching onto other unit {k}]",
                                "b": ser(node["raw"]), "a": ser(q),
                                "unit": i, "beta": str(beta), "cert": cert}
                    else:
                        kind, i, ap, bp, k = cand
                        ok, cert = d_admit(node["raw"], i, ap, bp, tier)
                        if not ok:
                            info["d_rejects"] += 1
                            continue
                        info["admitted_moves"] += 1
                        info["d_admitted"] += 1
                        cert["kind"] = kind
                        q = d_move(node["raw"], i, ap, bp)
                        tgt_desc = "" if k is None else f" onto other unit {k} wall"
                        rrec = {"t": "D",
                                "desc": f"D(unit {i} -> ({ap[0]},{ap[1]}), "
                                f"b'={bp}) [{kind}{tgt_desc}]",
                                "b": ser(node["raw"]), "a": ser(q),
                                "unit": i, "ap": [str(ap[0]), str(ap[1])],
                                "bp": str(bp), "cert": cert}
                    qs = ser(q)
                    if qs in sides[side]["seen_raw"]:
                        continue
                    cq = canon_counted(q)
                    if cq is None:
                        nn = {"raw": q, "path": node["path"] + [rrec],
                              "cser": None, "cpath": None}
                        new.append(nn)
                        continue
                    sides[side]["seen_raw"].add(qs)
                    nn = {"raw": q, "path": node["path"] + [rrec],
                          "cser": cq[2], "cpath": list(cq[1])}
                    sides[side]["seen_raw"].add(cq[2])
                    new.append(nn)
                    if len(new) >= 12:
                        bud.state_capped[side] = True
                        info["state_capped_" + side] = True
                        return new
        return new

    for level in (1, 2):
        for side, other in (("A", "B"), ("B", "A")):
            src = sides[side]["level"][-1]
            tgt = sides[other]["all"]
            new = expand(side, other, src, tgt)
            if new:
                sides[side]["level"].append(new)
                sides[side]["all"].extend(new)
            info["levels"][f"L{level}{side}"] = len(new)
        m = meet_check()
        if m is not None:
            kind, na, nb = m
            if kind == "canon":
                chainA = na["path"] + list(na["cpath"])
                chainB = nb["path"] + list(nb["cpath"])
            else:
                chainA = list(na["path"])
                chainB = list(nb["path"])
            chain = chainA + invert_log_keep_r(chainB)
            for k2 in range(len(chain) - 1):
                if chain[k2]["a"] != chain[k2 + 1]["b"]:
                    info["CONTIGUITY_FAIL"] = f"step {k2}"
                    return False, None, info
            info["adm_capped"] = bud.adm_capped
            info["canon_capped"] = bud.canon_capped
            return True, chain, info

    info["adm_capped"] = bud.adm_capped
    info["canon_capped"] = bud.canon_capped
    return False, None, info

# ======================================================================
# NEW λ128 (PHASE B1) — THE M-FAMILY CORE: m_move + the (ADM-M)
# decoupled admission check (report.md §3 the frozen family definition
# + §5 clause (ADM-M), frozen at commit 8aa03b2).  LATER PHASES, NOT
# in this layer (recorded per the durability mandate): the Θ_j ABS
# absorbability solver (the §4 L-M disjunctive-linear-system decision,
# exact rational solve + Fourier–Motzkin), the (KV)/(KV′)/(SAT)
# classifiers, the M-bridge (M-KILL/M-MATCH), the batteries T1″–T6″,
# the M stream battery, the extended census + the frozen bar reading.
# ======================================================================

def m_move(p, i, ap, bp, theta=None):
    """M(i; a′, b′; θ) — the compensated/mask-line move, §3's FROZEN
    definition copied, not re-derived.  The move replaces:
      (direction change)  (W1[i], b1[i]) → (a′, b′)   [the D-family
                          move of λ123], and
      (compensation)      for EACH reader j ∈ {0,1} the reader's FULL
                          row on both L1 units + its own bias:
                          (W2[j][i], W2[j][1−i], b2[j]) → (c′_j, d′_j, β′_j),
    with θ_j := (c′_j, d′_j, β′_j) ∈ ℚ³ (§3).  NOTHING ELSE changes:
    outw, (W1[1−i], b1[1−i]) and the output-bias-0 convention are
    FROZEN (true by construction here; cross-checked in adm_m).

    PROVENANCE NOTE on the ONE ordering adjustment (recorded; no
    formula re-derived): §3 writes the compensation tuple as
    "(W2[j][0], W2[j][1], b2[j]) → (c′_j, d′_j, β′_j)", while §3's
    BINDING reader notation defines "c_j := W2[j][i], d_j := W2[j][1−i],
    β_j := b2[j]" — c is the coefficient on σ(z) (the MOVING unit i's
    column), d the coefficient on σ(w) (the other unit's column).  The
    reader notation is the definition the whole §4 derivation and the
    §5 conjecture C-M use, so c′_j is written into column i and d′_j
    into column 1−i.

    theta: {j: (c′_j, d′_j, β′_j)} (dict) or a per-reader list/tuple
    [θ_0, θ_1]; a reader ABSENT from a dict theta keeps its OWN row and
    bias (θ_j = identity — §3/§5: "a reader with c_j = 0 still enters f
    and is subject to admission — its trivial compensation is
    θ_j = identity"); theta=None = identity for BOTH readers, i.e. the
    pure D-move D(i; a′, b′) is exactly M(i; a′, b′; identity)."""
    q = pc(p)
    q[0][i] = [F(ap[0]), F(ap[1])]
    q[1][i] = F(bp)
    if theta is not None:
        if isinstance(theta, dict):
            items = list(theta.items())
        else:
            items = list(enumerate(theta))
            assert len(items) == 2, "theta list form must be [θ_0, θ_1]"
        for j, th_j in items:
            assert j in (0, 1), f"reader index {j} out of range"
            cp, dp, bpc = th_j
            q[2][j][i] = F(cp)
            q[2][j][1 - i] = F(dp)
            q[3][j] = F(bpc)
    return q

def adm_m(p, q, i, box):
    """(ADM-M) — §5's decoupled admission check, FROZEN: for an
    M-candidate after-net q (any q claimed to be N·M(i; a′, b′; θ)),
    M preserves f on the box B iff EVERY outw-LIVE reader j
    (outw[j] ≠ 0) satisfies

      g_j(x)  = σ(c_j·σ(z(x)) + d_j·σ(w(x)) + β_j)
              = σ(c′_j·σ(z′(x)) + d′_j·σ(w(x)) + β′_j) = g_j′(x)
                                                            for all x ∈ B

    (§5 (ADM-M) verbatim), decided EXACTLY by fresh-point evaluation at
    the arrangement vertices of (reader j's kink lines in BOTH states)
    ∩ B — the E3 argument: g_j − g_j′ is affine on each cell of that
    arrangement, so it vanishes on B iff it vanishes at every in-box
    vertex.

    MACHINERY REUSE (provenance): the vertex decision itself is λ123's
    d_admit_reader VERBATIM (the C-D* (ADM)-clause machinery copied
    above from rowdir_census.py) — the per-reader statement of C-D* and
    clause (ADM-M) of C-M are the SAME g_j = g_j′ equality and the
    conventions match exactly (same reader_lines construction, same
    box handling, same exact Fractions).  ONE ADJUSTMENT, recorded
    here: the LIVE-READER SET.  λ123's d_admit additionally requires
    c_j = W2[j][i] ≠ 0 (the pure family's convention — a reader that
    does not read unit i cannot be affected by a PURE D-move); C-M §3
    explicitly INCLUDES such readers ("a reader with c_j = 0 still
    enters f and is subject to admission"), because a compensated move
    rewrites the reader's FULL row.  adm_m therefore checks EVERY
    reader with outw[j] ≠ 0, outw read from the PRE-move net p (outw
    is frozen by the move; cross-checked below).

    box: a Fraction M, or a tier name ("C"/"4"/"2") — tier C uses the
    PRE-move net's certified box, the λ109 admission-box convention
    (exactly as admit_R/d_admit).

    (D)-caveat detector (the λ117/λ123 record-never-silence
    convention; §5 clause (D)): the f-equality of p and q on the SAME
    box is decided exactly (e3_equal_box) for EVERY instance — a
    REJECTED instance with f exactly equal on the box carries
    d_case=True in the certificate (per-reader REJECTED yet f
    preserved: cross-reader sum cancellation, OUTSIDE (ADM-M) —
    recorded, never silenced); an ADMITTED instance must have
    f_equal_box=True (the (⇒) direction of (ADM-M)), and a mismatch is
    recorded as an (ADM-M) sufficiency corroboration failure
    (adm_m_sufficiency_fail), never silenced.  M-form check (recorded
    metadata): outw and the OTHER unit's row/bias must be unchanged by
    the move; a violation is recorded (m_form_ok=False) — the admission
    decision itself remains exactly the frozen per-reader clause.
    Returns (admitted, cert)."""
    if isinstance(box, str):
        Mt = tier_box(p, box)
    else:
        Mt = F(box)
    W1, b1, W2, b2, outw = p
    cert = {"unit": i, "Mt": str(Mt), "readers": {}, "live_readers": 0,
            "n_check": 0, "kind": "ADM-M"}
    # M-form check (recorded, never silenced): the §3 frozen fields
    form_ok = (list(outw) == list(q[4])
               and list(W1[1 - i]) == list(q[0][1 - i])
               and b1[1 - i] == q[1][1 - i])
    cert["m_form_ok"] = bool(form_ok)
    if not form_ok:
        cert["m_form_violation"] = {
            "outw_changed": list(outw) != list(q[4]),
            "other_row_changed": list(W1[1 - i]) != list(q[0][1 - i]),
            "other_bias_changed": b1[1 - i] != q[1][1 - i]}
    # (ADM-M): every outw-live reader, exactly at the fresh vertices
    admitted = True
    for j in range(2):
        if outw[j] == 0:
            continue
        cert["live_readers"] += 1
        ok, nv, bad = d_admit_reader(p, q, j, Mt)
        cert["readers"][str(j)] = {
            "c": str(W2[j][i]),
            "equal": bool(ok), "n_vertices": nv,
            "bad_vertex": None if bad is None else [str(bad[0]), str(bad[1])]}
        cert["n_check"] += nv
        if not ok:
            admitted = False
    cert["vacuous"] = cert["live_readers"] == 0
    # f-equality on the SAME box (exact): the (⇒) direction for
    # admitted instances; the (D)-type record for rejected ones.
    feq, nfv = e3_equal_box(p, q, Mt)
    cert["f_equal_box"] = bool(feq)
    cert["f_check_vertices"] = nfv
    if not admitted and feq:
        cert["d_case"] = True  # recorded, never silenced (§5 clause (D))
    if admitted and not feq:
        cert["adm_m_sufficiency_fail"] = True  # loud, never silenced
    cert["before"] = ser(p)
    cert["after"] = ser(q)
    cert["box"] = str(Mt)
    return admitted, cert

def _selftest_m():
    """PHASE B1 wiring self-test (a scratch-mode smoke, NOT a battery,
    NO bars read — the formal batteries T1″–T6″ are a LATER phase):
    proves m_move + adm_m EXECUTE and reproduce the skeleton's
    hand-verified §6 T1″ values.  SINGLE-CALL rule respected:
    profile.build_params() is NOT called here at all; the stream net
    comes from build_params_of (the λ78/λ109 lcg constructor copied
    above — an independent generator per call, the same constructor
    battery()/main() use).  Run:
      L128_SELFTEST=1 python3 audits/lambda128-maskline/maskline_census.py
    """
    out = {}
    # (a) T1″ — the skeleton's §6 hand-verified positive control (the
    #     saturated-remix instance, values frozen BEFORE any
    #     machinery): M(0; (2,1), 8; θ_0 = (1,0,2)), reader 1 identity.
    N = ([[F(1), F(0)], [F(1), F(1)]], [F(3), F(7)],
         [[F(1), F(1)], [F(0), F(0)]], [F(0), F(0)], [F(1), F(0)])
    q = m_move(N, 0, (F(2), F(1)), F(8), {0: (F(1), F(0), F(2))})
    expect = ([[F(2), F(1)], [F(1), F(1)]], [F(8), F(7)],
              [[F(1), F(0)], [F(0), F(0)]], [F(2), F(0)], [F(1), F(0)])
    same = ser(q) == ser(expect)
    mism = sum(1 for x in grid_points(2, 9)
               if f_eval(N, x) != f_eval(q, x))
    ok, cert = adm_m(N, q, 0, F(2))
    # the PURE move (θ = identity) must still REJECT with the frozen
    # mismatch at (2,2): f_old = 16, f_new = 25 (§6 T1″ / λ123 L-A.3)
    qd = m_move(N, 0, (F(2), F(1)), F(8))       # theta=None: pure D
    pure_is_d = ser(qd) == ser(d_move(N, 0, (F(2), F(1)), F(8)))
    okd, certd = adm_m(N, qd, 0, F(2))
    m22 = (f_eval(N, (F(2), F(2))), f_eval(qd, (F(2), F(2))))
    out["T1dp"] = {
        "m_move_matches_hand_frozen_after": bool(same),
        "grid_mismatch_9x9": mism,
        "adm_m_admitted": bool(ok), "live_readers": cert["live_readers"],
        "cert_f_equal_box": cert["f_equal_box"],
        "cert_m_form_ok": cert["m_form_ok"],
        "pure_theta_identity_equals_d_move": bool(pure_is_d),
        "pure_adm_m_admitted": bool(okd),
        "pure_mismatch_(2,2)": [str(m22[0]), str(m22[1])],
        "pure_f_equal_box": certd["f_equal_box"],
        "pure_d_case": certd.get("d_case", False)}
    # (b) (D)-type detector wiring: the λ123 T6′ net (identical live
    #     readers, cancelling outw), pure D via m_move identity θ —
    #     per-reader REJECTED yet f exactly equal on the box.
    N2 = ([[F(1), F(0)], [F(0), F(0)]], [F(0), F(0)],
          [[F(1), F(0)], [F(1), F(0)]], [F(1), F(1)], [F(1), F(-1)])
    q2 = m_move(N2, 0, (F(0), F(1)), F(0))
    ok2, cert2 = adm_m(N2, q2, 0, F(2))
    out["D_detector"] = {
        "adm_m_admitted": bool(ok2),
        "f_equal_box": cert2["f_equal_box"],
        "d_case": cert2.get("d_case", False),
        "violated_readers": [j for j, r in cert2["readers"].items()
                             if not r["equal"]]}
    # (c) one frozen-sub stream net (via build_params_of, NOT
    #     profile.build_params()): the wiring executes on stream data;
    #     the admission outcome is PRINTED, not asserted.
    N3 = build_params_of("frozen-sub", 7)
    pick = None
    for i in range(2):
        for ap in ((F(1), F(0)), (F(0), F(1)),
                   (F(1), F(1)), (F(1), F(-1))):
            if genuine_dir_change(N3, i, ap):
                pick = (i, ap)
                break
        if pick:
            break
    assert pick is not None, "no genuine direction found (unexpected)"
    i3, ap3 = pick
    q3 = m_move(N3, i3, ap3, N3[1][i3] + 1)      # identity θ (pure D)
    ok3, cert3 = adm_m(N3, q3, i3, F(2))
    out["stream_net"] = {
        "src": "frozen-sub", "n": 7, "unit": i3,
        "ap": [str(ap3[0]), str(ap3[1])],
        "adm_m_admitted": bool(ok3),
        "live_readers": cert3["live_readers"],
        "f_equal_box": cert3["f_equal_box"],
        "d_case": cert3.get("d_case", False),
        "m_form_ok": cert3["m_form_ok"],
        "equals_d_move": ser(q3) == ser(d_move(N3, i3, ap3,
                                               N3[1][i3] + 1))}
    allok = (same and mism == 0 and ok and cert["f_equal_box"]
             and cert["m_form_ok"] and pure_is_d and (not okd)
             and m22 == (F(16), F(25)) and (not certd["f_equal_box"])
             and (not certd.get("d_case", False))
             and (not ok2) and cert2["f_equal_box"]
             and cert2.get("d_case", False) and len(out["D_detector"]["violated_readers"]) == 2
             and cert3["m_form_ok"] and out["stream_net"]["equals_d_move"])
    out["ALL_OK"] = bool(allok)
    print(json.dumps(out, indent=1, default=str))
    print(f"λ128 PHASE B1 SELFTEST: {'OK' if allok else 'PROBLEM (see record above)'}",
          flush=True)
    return out

# ======================================================================
# NEW λ128 (PHASE B2) — THE Θ_j ABS ABSORBABILITY DECISION (report.md
# §4 Lemma L-M + §5 clause (ABS), frozen at commit 8aa03b2): for a
# candidate compensated move M(i; a′, b′; ·) on net p, the EXACT
# decidable answer to whether a per-reader row/bias compensation
# θ_j = (c′, d′, β′) ∈ ℚ³ exists that absorbs the direction change
# (g_j′(·, θ_j) = g_j on B) — the disjunctive linear system over the
# reader's kink geometry, the machinery that separates the
# compensated family's admissible from non-admissible direction
# changes on VISIBLE units (the kink-visibility conjecture's test).
# The skeleton pins the SEMANTICS (Θ_j := {θ_j ∈ ℚ³ : g_j′(·, θ_j) =
# g_j on B}, decided exactly); the chosen ENUMERATION PROCEDURE
# (documented here per the continuation's guidance): constraints are
# imposed on the CLOSED 2D cells of 𝒜 ∩ B (they cover B, so the
# skeleton's edge/vertex cells are implied), and L-M's per-cell
# disjunction is emitted as the skeleton's own §4 structure — cells
# with A_C ≢ 0 force branch (K) (branch (S) is infeasible there);
# cells with A_C ≡ 0 contribute only the (S) sign constraints (branch
# (K) there requires P_s ≡ 0 on C, which IMPLIES the (S) sign
# constraint) — so the ≤ 2^(#cells) union of the skeleton's general
# statement collapses to a SINGLE rational polyhedron in θ_j ∈ ℚ³,
# decided by Gaussian elimination on the (K)-equality rows +
# Fourier–Motzkin elimination on the remaining unknowns.  Exact
# Fractions throughout; the feasible witness is CONSTRUCTED exactly
# (deterministic declared choice), never approximated.  MACHINERY
# REUSE (provenance): the cell decomposition reuses λ123's
# _clip_halfplane/_poly_area/_box_poly (the (V)-classifier utilities,
# VERBATIM), reader_lines + _pre_affine (λ123, VERBATIM, the L-A.2
# bias-pollution fix included), d_admit_reader (λ123, VERBATIM — the
# independent belt-and-braces witness re-check), m_move/adm_m (B1),
# tier_box (λ117).  LATER PHASES, NOT in this layer (recorded per the
# durability mandate): the (KV)/(KV′)/(SAT) classifiers, the M-bridge
# (M-KILL/M-MATCH with the §7 canonical-witness rule), the formal
# batteries T1″–T6″, the M stream battery, the extended census + the
# frozen bar reading.
# ======================================================================

def _arrangement_cells(lines, Mt):
    """The 2D cells of the arrangement 𝒜 ∩ [−Mt,Mt]² (§4): lines
    (a,b,c) denote a·x + b·y + c = 0 (the λ78/λ109 convention), the
    box edges via _box_poly.  Convex polygons, exact Fractions,
    Sutherland–Hodgman clip by each line's BOTH closed sides
    (machinery reuse: λ123's (V)-classifier utilities, VERBATIM).
    Only full-dimensional cells are kept (≥ 3 vertices, nonzero
    shoelace area).  Chosen enumeration note (recorded; no formula
    re-derived): the closed 2D cells COVER the box, so the L-M
    constraints on them decide B exactly — the skeleton's edge/vertex
    cells lie in their closures, their constraints implied."""
    ded = []
    seen = set()
    for ln in lines:
        if ln in seen or (ln[0], ln[1]) == (F(0), F(0)):
            continue
        seen.add(ln)
        ded.append(ln)
    polys = [_box_poly(Mt)]
    for ln in ded:
        nxt = []
        for poly in polys:
            nxt.append(_clip_halfplane(poly, ln))
            nxt.append(_clip_halfplane(poly, (-ln[0], -ln[1], -ln[2])))
        polys = [q for q in nxt if len(q) >= 3 and _poly_area(q) != 0]
    return polys


def theta_j_system(p, i, ap, bp, j, Mt):
    """§4's Θ_j disjunctive-linear-system BUILD (Lemma L-M, frozen
    VERBATIM; the skeleton's formulas, not re-derived).  The
    arrangement 𝒜 := the old reader's kink lines (reader_lines(p, j):
    both propagated walls {z = 0}, {w = 0} + the composed σ-mask
    lines per L1-activity state) PLUS the new wall {z′ = 0} PLUS the
    box edges — 𝒜's lines do NOT depend on θ.  On each cell C of
    𝒜 ∩ B:
      - the old reader is a single affine piece A_C, reconstructed
        per the λ123 _pre_affine pattern with the L-A.2
        bias-pollution lesson applied (linear coefficients from the
        cell's constant old state s, constant term β_j); the
        sign-split at C's vertices gives A_C(x) = c_j s_i z(x) +
        d_j s_{1−i} w(x) + β_j where u ≥ 0 on C, and A_C ≡ 0 where
        u ≤ 0 on C (masked; mixed vertex signs are impossible — the
        mask line is a clip line — asserted loudly);
      - the NEW state s′ := (sign z′, sign w) is constant on C, so
        g_j′|_C = σ(P_s) with P_s(x, θ_j) := c′ s′_i z′(x) +
        d′ s′_{1−i} w(x) + β′ — affine in x, LINEAR in θ_j, with NO
        θ-dependent lines inside C;
    and L-M: σ(P_s) = A_C on the closed cell C ⟺ (K) [P_s ≥ 0 on C
    AND P_s = A_C on C] ∨ (S) [P_s ≤ 0 on C AND A_C ≡ 0 on C] —
    extrema and equality decided at C's vertices; 2D pointwise
    equality = affine-function equality.
    STRUCTURE (skeleton §4 verbatim, exploited): every cell with
    A_C ≢ 0 forces branch (K) (branch (S) is infeasible there), whose
    equalities pin θ_j (typically uniquely); cells with A_C ≡ 0
    contribute only sign constraints; if ALL cells have A_C ≡ 0 then
    g_j ≡ 0 on B and Θ_j = {θ_j : P_s ≤ 0 on every cell} (pure LP
    feasibility).  The emitted system is the SINGLE conjunctive
    rational polyhedron of the chosen enumeration (header note).
    Returns (eq_rows, le_rows, meta): eq_rows = [((a0,a1,a2), rhs)]
    with coeffs·θ_j = rhs; le_rows = [((a0,a1,a2), rhs)] with
    coeffs·θ_j ≤ rhs; all Fractions, deduplicated."""
    W1, b1, W2, b2, outw = p
    k = 1 - i
    ap = (F(ap[0]), F(ap[1]))
    bp = F(bp)
    wrow = (W1[k][0], W1[k][1])
    lines = list(reader_lines(p, j))
    if ap != (F(0), F(0)):
        lines.append((ap[0], ap[1], bp))     # the new wall {z' = 0}
    eq_rows = []
    le_rows = []
    cells_meta = []
    n_K = n_S = 0
    for poly in _arrangement_cells(lines, Mt):
        n = len(poly)
        cx = sum(v[0] for v in poly) / n
        cy = sum(v[1] for v in poly) / n
        # the cell's constant OLD state s (strict signs at the
        # interior centroid; zero-row units: the constant's sign)
        signs = []
        for m in range(2):
            if (W1[m][0], W1[m][1]) == (F(0), F(0)):
                signs.append(1 if b1[m] > 0 else 0)
            else:
                signs.append(1 if W1[m][0] * cx + W1[m][1] * cy + b1[m] > 0 else 0)
        u = _pre_affine(p, j, signs)
        vals = [u[0] * v[0] + u[1] * v[1] + u[2] for v in poly]
        if all(x <= 0 for x in vals):
            masked = True                     # A_C ≡ 0 on C (the (S) rows)
        elif all(x >= 0 for x in vals):
            masked = False                     # A_C = u ≢ 0 (the (K) rows)
        else:
            raise RuntimeError(
                "λ128 Θ_j cell with mixed mask sign — impossible (the "
                "mask line is a clip line); machinery bug, never silenced")
        # the cell's constant NEW state s' = (sign z', sign w)
        sp_i = 1 if ap[0] * cx + ap[1] * cy + bp > 0 else 0
        s_w = 1 if wrow[0] * cx + wrow[1] * cy + b1[k] > 0 else 0
        # P_s(v, θ_j) = (s'_i·z'(v))·c' + (s̄·w(v))·d' + 1·β' — the
        # per-vertex rows of the (K)/(S) sign constraints
        for v in poly:
            zv = ap[0] * v[0] + ap[1] * v[1] + bp
            wv = wrow[0] * v[0] + wrow[1] * v[1] + b1[k]
            coeff = (sp_i * zv, s_w * wv, F(1))
            if masked:
                le_rows.append((coeff, F(0)))               # P_s(v) <= 0
            else:
                le_rows.append(((-coeff[0], -coeff[1], -coeff[2]),
                                F(0)))                      # P_s(v) >= 0
        if masked:
            n_S += 1
        else:
            n_K += 1
            # (K) equalities: P_s = A_C as affine functions (2D
            # pointwise equality = affine-function equality)
            eq_rows.append(((sp_i * ap[0], s_w * wrow[0], F(0)), u[0]))
            eq_rows.append(((sp_i * ap[1], s_w * wrow[1], F(0)), u[1]))
            eq_rows.append(((sp_i * bp, s_w * b1[k], F(1)), u[2]))
        cells_meta.append({"old_state": list(signs),
                           "new_state": [sp_i, s_w],
                           "masked": bool(masked)})
    def _dd(rows):
        seen = set()
        out_rows = []
        for (c, r) in rows:
            key = (tuple(c), r)
            if key not in seen:
                seen.add(key)
                out_rows.append((c, r))
        return out_rows
    eq_rows = _dd(eq_rows)
    le_rows = _dd(le_rows)
    meta = {"n_cells": n_K + n_S, "n_K_cells": n_K, "n_S_cells": n_S,
            "g_j_zero_on_box": bool(n_K == 0),
            "n_eq_rows": len(eq_rows), "n_le_rows": len(le_rows),
            "cells": cells_meta}
    return eq_rows, le_rows, meta


def _eq_solve(rows):
    """Exact Gaussian elimination (RREF) over the three unknowns
    θ_j = (c′, d′, β′) for rows = [((a0,a1,a2), rhs)] (coeffs·θ = rhs).
    Returns (True, particular, nullspace) — particular a length-3
    list of Fractions (free variables 0), nullspace a list of
    rational length-3 basis vectors — or (False, bad_row, None) with
    bad_row the exact infeasibility record: the contradictory RREF
    row [0,0,0 | r≠0], a rational linear combination of the
    (K)-equalities."""
    aug = [list(c) + [r] for (c, r) in rows]
    pivots = []
    r = 0
    for col in range(3):
        pr = None
        for rr in range(r, len(aug)):
            if aug[rr][col] != 0:
                pr = rr
                break
        if pr is None:
            continue
        aug[r], aug[pr] = aug[pr], aug[r]
        pv = aug[r][col]
        aug[r] = [x / pv for x in aug[r]]
        for rr in range(len(aug)):
            if rr != r and aug[rr][col] != 0:
                f = aug[rr][col]
                aug[rr] = [x - f * y for x, y in zip(aug[rr], aug[r])]
        pivots.append(col)
        r += 1
    for rr in range(len(pivots), len(aug)):
        if any(aug[rr][c] != 0 for c in range(3)):
            raise RuntimeError(
                "λ128 _eq_solve RREF invariant broken — machinery bug, "
                "never silenced")
        if aug[rr][3] != 0:
            return False, [aug[rr][0], aug[rr][1], aug[rr][2],
                           aug[rr][3]], None
    theta0 = [F(0), F(0), F(0)]
    for rowidx, col in enumerate(pivots):
        theta0[col] = aug[rowidx][3]
    free = [c for c in range(3) if c not in pivots]
    ns = []
    for fc in free:
        vec = [F(0), F(0), F(0)]
        vec[fc] = F(1)
        for rowidx, col in enumerate(pivots):
            vec[col] = -aug[rowidx][fc]
        ns.append(vec)
    return True, theta0, ns


def _fm_point(cons, nv):
    """Exact Fourier–Motzkin feasibility decision + CONSTRUCTED
    rational witness for cons = [((a_0..a_{nv-1}), rhs)] with
    coeffs·t ≤ rhs, nv ≤ 3 unknowns.  Non-strict rational LP: the FM
    projection is exact, and a nonempty rational polyhedron contains
    rational points — so FEASIBLE over ℚ iff feasible at all.  The
    witness is constructed by back-substitution with the deterministic
    declared choice: the max finite lower bound, else the min finite
    upper bound, else 0.  Returns (True, t_list, None) or
    (False, None, trace) with trace the exact infeasibility record
    (a trivially infeasible row, or the empty variable interval with
    its exact lo/hi bounds)."""
    def _norm(rows):
        seen = set()
        out_rows = []
        for (a, r) in rows:
            key = (tuple(a), r)
            if key in seen:
                continue
            seen.add(key)
            if all(x == 0 for x in a):
                if r < 0:
                    return None, (a, r)      # 0 <= r < 0: infeasible
                continue                     # trivially satisfied
            out_rows.append((list(a), r))
        return out_rows, None
    stages = []
    cur, bad = _norm(cons)
    if bad is not None:
        return False, None, {"kind": "trivially_infeasible_row",
                             "row": [str(x) for x in bad[0]] + [str(bad[1])]}
    stages.append(cur)
    for v in range(nv - 1):
        pos = [c for c in cur if c[0][v] > 0]
        neg = [c for c in cur if c[0][v] < 0]
        zer = [c for c in cur if c[0][v] == 0]
        nxt = list(zer)
        for (ap_, rp) in pos:
            for (an, rn) in neg:
                f1 = -an                   # > 0
                f2 = ap_                   # > 0
                nxt.append(([f1 * x + f2 * y for x, y in zip(ap_, an)],
                            f1 * rp + f2 * rn))
        cur, bad = _norm(nxt)
        if bad is not None:
            return False, None, {"kind": "trivially_infeasible_row",
                                 "row": [str(x) for x in bad[0]] +
                                        [str(bad[1])]}
        stages.append(cur)
    t = [F(0)] * nv
    for v in range(nv - 1, -1, -1):
        lo = None
        hi = None
        for (a, r) in stages[v]:
            rp = r - sum(a[c] * t[c] for c in range(v + 1, nv))
            av = a[v]
            if av == 0:
                if rp < 0:
                    raise RuntimeError(
                        "λ128 Θ_j FM back-substitution constant row "
                        "violated — machinery bug, never silenced")
                continue
            bnd = rp / av
            if av > 0:
                hi = bnd if hi is None or bnd < hi else hi
            else:
                lo = bnd if lo is None or bnd > lo else lo
        if lo is not None and hi is not None and lo > hi:
            return False, None, {"kind": "fm_empty_interval",
                                 "free_var_index": v,
                                 "lo": str(lo), "hi": str(hi)}
        t[v] = lo if lo is not None else (hi if hi is not None else F(0))
    return True, t, None


def theta_j_absorb(p, i, ap, bp, j, Mt):
    """§5 clause (ABS), the Θ_j absorbability decision for ONE reader
    j of the candidate compensated move M(i; a′, b′; ·) on p at the
    box [−Mt,Mt]² — FROZEN verbatim: 'for every outw-live reader j
    with c_j ≠ 0, a compensation θ_j exists with (ADM-M) holding for
    reader j IF AND ONLY IF the disjunctive linear system Θ_j of §4
    (Lemma L-M's per-cell constraints over the cells of 𝒜 ∩ B) is
    FEASIBLE over ℚ³ — exactly decidable by rational linear algebra +
    Fourier–Motzkin elimination in the three unknowns (c′_j, d′_j,
    β′_j), with an exact rational witness constructible when
    feasible.  Readers with c_j = 0 are trivially absorbable (θ_j =
    identity).'  Returns (feasible, witness, cert): witness =
    (c′, d′, β′) Fractions when feasible (identity for a c_j = 0
    reader), else None.  BELT-AND-BRACES (recorded, never silenced):
    every feasible witness is RE-CHECKED by the INDEPENDENT λ123
    d_admit_reader path (E3-style fresh-vertex equality) on the
    after-net m_move(p, i, a′, b′; {j: witness}); a mismatch raises
    (a loud machinery FAIL)."""
    W1, b1, W2, b2, outw = p
    c_j = W2[j][i]
    d_j = W2[j][1 - i]
    beta_j = b2[j]
    cert = {"unit": i, "ap": [str(ap[0]), str(ap[1])], "bp": str(bp),
            "reader": j, "c": str(c_j), "d": str(d_j),
            "beta": str(beta_j), "Mt": str(Mt), "before": ser(p),
            "feasible": None}
    if c_j == 0:
        # §5 verbatim: trivially absorbable, θ_j = identity
        wit = (c_j, d_j, beta_j)
        q = m_move(p, i, ap, bp, {j: wit})
        okr, _, _ = d_admit_reader(p, q, j, Mt)
        if not okr:
            raise RuntimeError(
                "λ128 Θ_j TRIVIAL c_j=0 IDENTITY WITNESS FAILED its "
                "d_admit_reader re-check — machinery bug, never silenced")
        cert.update({"feasible": True, "trivial_c0": True,
                     "witness": [str(x) for x in wit]})
        return True, wit, cert
    eq_rows, le_rows, meta = theta_j_system(p, i, ap, bp, j, Mt)
    cert.update(meta)
    cert["eq_rows"] = [[[str(x) for x in c], str(r)] for (c, r) in eq_rows]
    ok_eq, theta0_or_bad, ns = _eq_solve(eq_rows)
    if not ok_eq:
        cert["infeasibility"] = {"kind": "equality_contradiction",
                                 "rref_row": [str(x)
                                              for x in theta0_or_bad]}
        cert["feasible"] = False
        return False, None, cert
    free_dim = len(ns)
    cert["free_dim"] = free_dim
    if free_dim == 0:
        wit = tuple(theta0_or_bad)
        for (a, r) in le_rows:
            val = a[0] * wit[0] + a[1] * wit[1] + a[2] * wit[2]
            if val > r:
                cert["infeasibility"] = {
                    "kind": "pinned_inequality_violation",
                    "row": [str(x) for x in a] + [str(r)],
                    "value": str(val)}
                cert["feasible"] = False
                return False, None, cert
    else:
        cons = []
        for (a, r) in le_rows:
            co = [sum(a[c] * ns[f][c] for c in range(3))
                  for f in range(free_dim)]
            rr = r - (a[0] * theta0_or_bad[0] + a[1] * theta0_or_bad[1]
                      + a[2] * theta0_or_bad[2])
            cons.append((co, rr))
        feas_fm, twit, trace = _fm_point(cons, free_dim)
        if not feas_fm:
            cert["infeasibility"] = trace
            cert["feasible"] = False
            return False, None, cert
        wit = tuple(theta0_or_bad[c] + sum(twit[f] * ns[f][c]
                                           for f in range(free_dim))
                    for c in range(3))
        # belt-and-braces: the FM witness must satisfy every original row
        for (a, r) in le_rows:
            if a[0] * wit[0] + a[1] * wit[1] + a[2] * wit[2] > r:
                raise RuntimeError(
                    "λ128 Θ_j FM witness fails an original Θ_j row — "
                    "machinery bug, never silenced")
    # the INDEPENDENT witness re-check (fresh arrangement vertices)
    q = m_move(p, i, ap, bp, {j: wit})
    okr, _, bad_v = d_admit_reader(p, q, j, Mt)
    if not okr:
        raise RuntimeError(
            f"λ128 Θ_j witness {[str(x) for x in wit]} FAILED its "
            f"independent d_admit_reader re-check (bad vertex {bad_v}) "
            "— machinery bug, never silenced")
    cert["feasible"] = True
    cert["witness"] = [str(x) for x in wit]
    return True, wit, cert


def absorb_m(p, i, ap, bp, box):
    """The move-level reading of §5 (ABS): 'The move M(i; a′, b′; θ)
    is ADMITTED iff every outw-live reader is absorbed by its θ_j' —
    the per-reader Θ_j decisions for every reader with outw[j] ≠ 0
    (outw read from the PRE-move net p; outw is frozen by the move).
    box: a Fraction M, or a tier name ("C"/"4"/"2") — tier C uses the
    PRE-move net's certified box (the λ109 convention, exactly as
    admit_R/d_admit/adm_m).  Returns (absorbed, thetas, cert):
    thetas = {j: (c′, d′, β′)} with an EXACT rational witness per
    outw-live reader when absorbed (identity for c_j = 0 readers),
    None otherwise; cert carries the per-reader Θ_j certificates
    (each with its feasibility record and — when infeasible — the
    exact infeasibility certificate: the contradictory
    (K)-equality RREF combination, the pinned-row violation, or the
    Fourier–Motzkin empty-interval record).  NOTE (recorded): the §7
    canonical-witness rule for UNDERDETERMINED Θ_j (minimal-support /
    d′_j = d_j when feasible, else the lex-first vertex under a
    declared pivoting order) is a BRIDGE-phase declaration — this
    phase returns A deterministic exact witness (the declared FM
    back-substitution choice), which is all the DECISION needs."""
    if isinstance(box, str):
        Mt = tier_box(p, box)
    else:
        Mt = F(box)
    outw = p[4]
    thetas = {}
    readers = {}
    absorbed = True
    for j in range(2):
        if outw[j] == 0:
            continue                      # readers enter f by outw only
        feas, wit, cjt = theta_j_absorb(p, i, ap, bp, j, Mt)
        readers[str(j)] = cjt
        if feas:
            thetas[j] = wit
        else:
            absorbed = False
    cert = {"unit": i, "ap": [str(ap[0]), str(ap[1])], "bp": str(bp),
            "Mt": str(Mt), "before": ser(p),
            "live_readers": sorted(str(j) for j in range(2) if outw[j] != 0),
            "readers": readers, "absorbed": bool(absorbed)}
    return absorbed, (thetas if absorbed else None), cert


def _selftest_abs():
    """PHASE B2 wiring self-test (scratch mode, NOT a battery, NO bars
    read — the formal batteries T1″–T6″ are a LATER phase): proves the
    Θ_j ABS decision EXECUTES and returns the hand-expected answers
    on the designed instances already in the file's data.  The
    SINGLE-CALL rule for profile.build_params() is respected (not
    called here at all).  Run (AFTER the PHASE B1 record):
      L128_SELFTEST=1 python3 audits/lambda128-maskline/maskline_census.py
    """
    out = {}
    # (a) FEASIBLE — the skeleton §6 T1″ saturated-remix instance (the
    #     λ123 T4′ designed positive control's net, already the data
    #     of _selftest_m/battery_TP4).  HAND-FROZEN expectation: no 𝒜
    #     line crosses [−2,2]² (walls x=−3, x+y=−7, masks 2x+y=−10,
    #     new wall 2x+y=−8 all off-box), so B is ONE cell, old state
    #     (1,1) with u = 2x+y+10 ≥ 4 > 0 (A_C ≢ 0 ⇒ (K)), new state
    #     (1,1); Θ_0 is the affine re-mix c′z′ + d′w + β′ = 2x+y+10,
    #     i.e. 2c′+d′=2, c′+d′=1, 8c′+7d′+β′=10 — the UNIQUE solution
    #     θ_0 = (1,0,2) (the designed compensation).
    N = ([[F(1), F(0)], [F(1), F(1)]], [F(3), F(7)],
         [[F(1), F(1)], [F(0), F(0)]], [F(0), F(0)], [F(1), F(0)])
    feas, wit, cert = theta_j_absorb(N, 0, (F(2), F(1)), F(8), 0, F(2))
    q = m_move(N, 0, (F(2), F(1)), F(8), {0: wit})
    okA, certA = adm_m(N, q, 0, F(2))
    abs_all, thetas, _ = absorb_m(N, 0, (F(2), F(1)), F(8), F(2))
    out["T1dp_sat_remix"] = {
        "theta0_feasible": bool(feas),
        "witness": None if wit is None else [str(x) for x in wit],
        "witness_is_designed_(1,0,2)": bool(wit == (F(1), F(0), F(2))),
        "n_cells": cert.get("n_cells"), "n_K_cells": cert.get("n_K_cells"),
        "free_dim": cert.get("free_dim"),
        "adm_m_admits_witness_move": bool(okA),
        "adm_m_f_equal_box": certA.get("f_equal_box"),
        "adm_m_m_form_ok": certA.get("m_form_ok"),
        "absorb_m_absorbed": bool(abs_all),
        "absorb_m_theta0": None if not thetas or 0 not in thetas
                           else [str(x) for x in thetas[0]],
    }
    # (b) INFEASIBLE — the skeleton §6 T2″ kink-visibility instance
    #     (the (V)-necessity intuition: reader 0 NON-PURE — residual
    #     σ(y)+1 ≢ 0 — with a box-visible old-wall kink {x = 0}):
    #     Θ_0 = ∅ constructively (L-KV).  HAND expectation: on the
    #     y<0 cells the new state is (0,0) (z′ = y = w), so P = β′
    #     there, while the old pieces A_C = 1 (state (0,0)) and
    #     A_C = x+1 (state (1,0)) both force (K) — the x-coefficient
    #     row (0,0,0)·θ = 1 is the exact contradiction.
    N2 = ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)],
          [[F(1), F(1)], [F(0), F(0)]], [F(1), F(0)], [F(1), F(0)])
    feas2, wit2, cert2 = theta_j_absorb(N2, 0, (F(0), F(1)), F(0), 0, F(2))
    # declared brute corroboration scan (skeleton §6 T2″'s declared
    # set): c′, d′, β′ ∈ {−2,−1,−1/2,0,1/2,1,2}³ = 343 candidates,
    # each checked by the INDEPENDENT d_admit_reader path — NONE may
    # absorb.
    SCAN = [F(-2), F(-1), F(-1, 2), F(0), F(1, 2), F(1), F(2)]
    absorbing = []
    n_scan = 0
    for cp in SCAN:
        for dp in SCAN:
            for bpc in SCAN:
                n_scan += 1
                qb = m_move(N2, 0, (F(0), F(1)), F(0), {0: (cp, dp, bpc)})
                okr, _, _ = d_admit_reader(N2, qb, 0, F(2))
                if okr:
                    absorbing.append([str(cp), str(dp), str(bpc)])
    abs_all2, _, _ = absorb_m(N2, 0, (F(0), F(1)), F(0), F(2))
    out["T2dp_kink_visible"] = {
        "theta0_feasible": bool(feas2),
        "infeasibility_kind": (cert2.get("infeasibility") or {}).get("kind"),
        "infeasibility_record": cert2.get("infeasibility"),
        "n_cells": cert2.get("n_cells"), "n_K_cells": cert2.get("n_K_cells"),
        "brute_scan_candidates": n_scan,
        "brute_scan_absorbing": absorbing,
        "absorb_m_absorbed": bool(abs_all2),
    }
    # (c) the ALL-MASKED degenerate stratum (§4: g_j ≡ 0 on B ⇒ Θ_j =
    #     {θ_j : P_s ≤ 0 on every cell}, pure LP feasibility — the
    #     Fourier–Motzkin path): u_0 = σ(x)+σ(y)−10 ≤ −8 < 0 on B.
    N3 = ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)],
          [[F(1), F(1)], [F(0), F(0)]], [F(-10), F(0)], [F(1), F(0)])
    feas3, wit3, cert3 = theta_j_absorb(N3, 0, (F(0), F(1)), F(0), 0, F(2))
    out["masked_LP_stratum"] = {
        "theta0_feasible": bool(feas3),
        "g_j_zero_on_box": cert3.get("g_j_zero_on_box"),
        "n_K_cells": cert3.get("n_K_cells"),
        "free_dim": cert3.get("free_dim"),
        "witness": None if wit3 is None else [str(x) for x in wit3],
    }
    # (d) a c_j = 0 outw-live reader — §5: trivially absorbable with
    #     θ_j = identity (reader 1 reads only unit 1).
    N4 = ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)],
          [[F(1), F(1)], [F(0), F(0)]], [F(0), F(0)], [F(1), F(1)])
    feas4, wit4, cert4 = theta_j_absorb(N4, 0, (F(0), F(1)), F(0), 1, F(2))
    out["trivial_c0_reader"] = {
        "theta1_feasible": bool(feas4),
        "trivial_c0": cert4.get("trivial_c0"),
        "witness_is_identity": bool(
            wit4 == (N4[2][1][0], N4[2][1][1], N4[3][1])),
    }
    allok = (feas and wit == (F(1), F(0), F(2))
             and out["T1dp_sat_remix"]["adm_m_admits_witness_move"]
             and certA["f_equal_box"] and certA["m_form_ok"]
             and not certA.get("adm_m_sufficiency_fail")
             and abs_all and thetas and thetas.get(0) == (F(1), F(0), F(2))
             and (not feas2) and wit2 is None
             and (cert2.get("infeasibility") or {}).get("kind")
                 == "equality_contradiction"
             and n_scan == 343 and not absorbing and (not abs_all2)
             and feas3 and wit3 is not None
             and cert3.get("g_j_zero_on_box")
             and cert3.get("n_K_cells") == 0
             and feas4 and cert4.get("trivial_c0")
             and out["trivial_c0_reader"]["witness_is_identity"])
    out["ALL_OK"] = bool(allok)
    print(json.dumps(out, indent=1, default=str))
    print(f"λ128 PHASE B2 SELFTEST: {'OK' if allok else 'PROBLEM (see record above)'}",
          flush=True)
    return out

# ======================================================================
# NEW λ128 PHASE B3 — the KV / KV′ kink-visibility classifiers + the
# SAT saturated-remix stratum handler (§4 L-KV / L-KV′ / L-SAT and §5
# clauses (KV) / (KV′) / (SAT), copied VERBATIM from the frozen
# skeleton — the FORMULAS are the skeleton's, frozen; the exact
# enumeration procedure below is this file's declared choice,
# documented per function)
# ======================================================================

def _wall_param(a1, a2, b, Mt):
    """A rational parametrization x(t) = p0 + t·d of the line
    {a1·x + a2·y + b = 0}, clipped to the closed box [−Mt, Mt]²:
    returns (p0, d, t_lo, t_hi) with the wall-in-box segment exactly
    {x(t) : t ∈ [t_lo, t_hi]}, or None if the line misses the box or
    the clipped segment is empty (t_lo > t_hi; a corner touch gives
    t_lo = t_hi, returned as-is — callers treat it as degenerate).
    DECLARED ENUMERATION (this file's choice, exact): p0 = the axis
    intercept (−b/a1, 0) when a1 ≠ 0, else (0, −b/a2); d = (−a2, a1)
    (nonzero whenever (a1, a2) ≠ (0, 0) — checked); each coordinate's
    constraint −Mt ≤ p0[k] + t·d[k] ≤ Mt is either vacuous (d[k] = 0:
    checked |p0[k]| ≤ Mt, else the line misses the box) or the closed
    interval between (−Mt − p0[k])/d[k] and (Mt − p0[k])/d[k]; t_lo /
    t_hi are the exact min / max endpoints.  All values Fractions."""
    if (a1, a2) == (0, 0):
        return None                      # not a line (never reached for walls)
    if a1 != 0:
        p0 = (F(-b) / a1, F(0))
    else:
        p0 = (F(0), F(-b) / a2)
    d = (F(-a2), a1)
    lo = None
    hi = None
    for k in range(2):
        dk, pk = d[k], p0[k]
        if dk == 0:
            if abs(pk) > Mt:
                return None              # parallel to a box edge and outside
            continue                     # constraint vacuous
        c1 = (-Mt - pk) / dk
        c2 = (Mt - pk) / dk
        l, h = (c1, c2) if c1 <= c2 else (c2, c1)
        lo = l if lo is None or l > lo else lo
        hi = h if hi is None or h < hi else hi
    if lo is None or hi is None or lo > hi:
        return None
    return p0, d, lo, hi


def _wall_pt(par, t):
    """The point x(t) of a _wall_param parametrization (Fractions)."""
    return (par[0][0] + t * par[1][0], par[0][1] + t * par[1][1])


def _kvis_wall_segments(a1, a2, b, Mt, ej, beta, wrow, wb):
    """The KINK-visibility segments on ONE wall — the shared exact core
    of (KV)/(KV′) (skeleton §4 L-KV / L-KV′, the set formula VERBATIM;
    the enumeration below is this file's declared choice).  For a
    reader whose pre-activation ON the wall {a1·x + a2·y + b = 0}
    reduces to e·σ(w(x)) + β — the moving unit's σ term VANISHES on
    its own wall (σ(z) = σ(0) = 0 there; likewise σ(z′) on the new
    wall) — returns the nonempty OPEN sub-intervals of the
    wall-in-box segment on which e·σ(w) + β > 0 STRICTLY, i.e. the
    pieces of KVis(j) = {x ∈ int(B) : wall(x) = 0 ∧ u(x) > 0} on this
    wall (the nonzero-gradient-jump condition c·a ≠ 0 is the
    CALLER's, per the skeleton).  EXACT, Fractions only: the wall's
    rational parametrization (_wall_param); w(x(t)) is affine,
    w₀ + t·w_s, with its single kink at t_w = −w₀/w_s (when w_s ≠ 0);
    the breakpoints {t_lo, t_hi, t_w ∩ (t_lo, t_hi)} cut the wall
    into ≤ 3 pieces on each of which w has CONSTANT strict sign, so
    σ(w(x(t))) is exactly affine per piece; {u > 0} is then an open
    interval (the zero-crossing half-line intersected with the open
    piece, or the whole piece when u is constant > 0).  The int(B)
    test: a wall running ALONG a box edge has NO interior points —
    excluded exactly by requiring the interval's midpoint STRICTLY
    interior (|x| < Mt ∧ |y| < Mt; for a transversal wall every t
    strictly between t_lo and t_hi is strictly interior to every
    coordinate constraint interval, so the midpoint test is exact).
    Returns (segments, info): segments = [(lo, hi, mid_point)];
    info = {"par", "w0", "ws", "tw"} for the caller's witness
    construction (par = None when the wall misses the box)."""
    par = _wall_param(a1, a2, b, Mt)
    if par is None:
        return [], {"par": None, "w0": None, "ws": None, "tw": None,
                    "wall": "misses-box"}
    p0, dv, tlo, thi = par
    if thi <= tlo:
        return [], {"par": par, "w0": None, "ws": None, "tw": None,
                    "wall": "corner-touch-only"}
    w0 = wrow[0] * p0[0] + wrow[1] * p0[1] + wb
    ws = wrow[0] * dv[0] + wrow[1] * dv[1]
    tw = None
    pts = [tlo, thi]
    if ws != 0:
        tw = -w0 / ws
        if tlo < tw < thi:
            pts.append(tw)
    pts = sorted(set(pts))
    segs = []
    for k in range(len(pts) - 1):
        s1, s2 = pts[k], pts[k + 1]
        if s2 <= s1:
            continue
        tm = (s1 + s2) / 2
        wm = w0 + tm * ws
        if wm > 0:
            # σ(w) = w on the OPEN piece (w's kink is a breakpoint):
            u0 = ej * w0 + beta             # u(t) = e·(w0 + t·ws) + β
            us = ej * ws
        else:
            # σ(w) = 0 on the open piece (w < 0 there, constant sign)
            u0 = beta                       # u(t) = β, constant
            us = F(0)
        lo, hi = s1, s2
        if us == 0:
            if u0 <= 0:
                continue                    # u constant ≤ 0 on the piece
        else:
            tz = -u0 / us                   # u(tz) = 0; {u > 0} is open
            if us > 0:
                if tz > lo:
                    lo = tz
            else:
                if tz < hi:
                    hi = tz
            if not (lo < hi):
                continue
        m = (lo + hi) / 2
        pm = _wall_pt(par, m)
        if abs(pm[0]) >= Mt or abs(pm[1]) >= Mt:
            continue                        # along-edge wall: no interior
        segs.append((lo, hi, pm))
    return segs, {"par": par, "w0": w0, "ws": ws, "tw": tw}


def _kvis_witness(par, lo, hi, excl):
    """A GENERIC rational point of the open wall segment (lo, hi), off
    the excluded t-values — skeleton L-KV VERBATIM: 'take a generic
    x₀ ∈ Σ off the {z′ = 0} and {w = 0} lines (exists: Σ is a nonempty
    open segment, the excluded lines meet it in ≤ 2 points each)'.
    Each excluded line meets the wall in ≤ 1 point, so ≤ 2 excluded
    t-values.  DECLARED choice: the five DISTINCT dyadic interior
    candidates mid, ¼, ¾, ⅛, ⅞ — at most two can be excluded, so one
    survives; returns its t.  A None-survivor is a machinery bug and
    raises (loud, never silenced)."""
    cands = ((lo + hi) / 2, (3 * lo + hi) / 4, (lo + 3 * hi) / 4,
             (7 * lo + hi) / 8, (lo + 7 * hi) / 8)
    for t in cands:
        if t not in excl:
            return t
    raise RuntimeError(
        "λ128 _kvis_witness: all five candidates excluded — machinery "
        "bug (at most 2 exclusion values may exist), never silenced")


def kvis_old(p, i, ap, bp, j, Mt):
    """§5 clause (KV) + §4 L-KV — the OLD-wall KINK-visibility
    classifier for outw-live reader j at the candidate move
    M(i; a′, b′; ·) on p, box [−Mt, Mt]².  Skeleton VERBATIM:

      KVis_old(j) := {x ∈ int(B) : z(x) = 0 AND u_j(x) > 0}

    '(a relatively open subset of the wall line = the union of the
    wall segments where the propagated kink of unit i is LIVE in g_j
    with nonzero gradient jump c_j·a — the KINK of unit i, old wall,
    box-visible with nonzero jump in reader j)'.  Purity VERBATIM:
    '"pure" meaning the residual contribution d_j·σ(w) + β_j vanishes
    identically on a neighborhood of Σ (⟺ β_j = 0 AND [w < 0 near Σ
    OR d_j = 0])'.  L-KV: 'if KVis_old(j) contains a nonempty open
    segment Σ with reader j NOT PURE at Σ ... then Θ_j = ∅ (NO
    compensation exists), constructively' — the verdict
    'kink-visible-non-pure' predicts UNABSORBABLE and must COHERE
    with the B2 theta_j_absorb decision (INFEASIBLE).

    EXACT (Fractions only; enumeration declared in
    _kvis_wall_segments): the nonzero-jump condition c_j·a ≠ 0
    (c_j = 0 ⇒ no propagated kink ⇒ invisible); the on-wall
    reduction u_j = d_j·σ(w) + β_j; per visible segment a GENERIC
    rational witness point off the {z′ = 0} and {w = 0} lines (the
    L-KV excluded lines; a wall lying INSIDE an excluded line is a
    recorded structural coincidence — the corresponding exclusion is
    skipped, never approximated); the purity test evaluated at the
    witness VERBATIM (β_j = 0 AND [w(x_wit) < 0 OR d_j = 0]).

    NOTE (recorded honestly; machine-checkable from the frozen
    formulas, not a re-derivation the verdict relies on): a PURE
    reader has residual ≡ 0 near the wall, hence u_j ≡ 0 ON the
    wall — so NO strictly-live segment can be pure; the machine
    evaluates the skeleton's formula verbatim per segment and every
    visible segment is expected (and observed) NON-pure: the (KV)
    clause's pure branch is vacuous at strictly-live segments and
    the clause collapses to 'admitted ⟹ KVis_old(j) = ∅ for every
    live c_j ≠ 0 reader' (matching L-KV's conjecture structure).  The
    PURE-READER MASK-KINK stratum (§4's REFINEMENT — the
    Kahlert–Chua mask-line re-kinking, g_j = c_j·σ(z) locally: a kink
    of g_j ON the old wall with u_j ≡ 0 there) is OUTSIDE strict
    KVis_old; its premises are recorded as the AUXILIARY
    pure_rekink_candidate flag (verbatim: pure residual near the
    in-box wall AND a live c_j·a jump AND the wall crossing int(B)),
    and its absorbability is decided by Θ_j (B2) exactly.

    Returns (verdict, cert): verdict ∈ {"kink-invisible",
    "kink-visible-non-pure" (L-KV obstruction — Θ_j = ∅ predicted),
    "kink-visible-pure" (vacuous at live segments, kept for
    honesty), "no-old-wall" (a = (0,0): §3 revival, tagged)}."""
    W1, b1, W2, b2, outw = p
    a = (F(W1[i][0]), F(W1[i][1]))
    bb = F(b1[i])
    c_j = F(W2[j][i])
    d_j = F(W2[j][1 - i])
    beta_j = F(b2[j])
    wrow = (F(W1[1 - i][0]), F(W1[1 - i][1]))
    wb = F(b1[1 - i])
    cert = {"reader": j, "unit": i, "Mt": str(Mt),
            "c": str(c_j), "d": str(d_j), "beta": str(beta_j),
            "wall_row": [str(a[0]), str(a[1])], "wall_b": str(bb),
            "segments": []}
    if a == (F(0), F(0)):
        cert["note"] = "no old wall (a = (0,0) — §3 revival, tagged)"
        return "no-old-wall", cert
    if c_j == 0:
        # the propagated kink of unit i has ZERO gradient jump c_j·a
        # in reader j — no kink of unit i in g_j, visible or not
        cert["jump_zero"] = True
        cert["n_segments"] = 0
        return "kink-invisible", cert
    segs, info = _kvis_wall_segments(a[0], a[1], bb, Mt, d_j, beta_j,
                                     wrow, wb)
    cert["n_segments"] = len(segs)
    # §4's REFINEMENT premises (VERBATIM), recorded as an auxiliary
    # flag: pure residual near the in-box wall (β_j = 0 AND [w < 0
    # there OR d_j = 0], evaluated at the wall-in-box midpoint — the
    # declared B3 reading of "locally dead or unread there"; the
    # battery phase may refine the locality) AND the live jump — the
    # pure-reader mask-kink stratum candidate, OUTSIDE strict KVis_old
    prc = False
    if info["par"] is not None:
        p0_, dv_, tlo_, thi_ = info["par"]
        if thi_ > tlo_:
            mid = _wall_pt(info["par"], (tlo_ + thi_) / 2)
            if abs(mid[0]) < Mt and abs(mid[1]) < Mt:
                w_mid = wrow[0] * mid[0] + wrow[1] * mid[1] + wb
                pure_mid = bool(beta_j == 0 and (d_j == 0 or w_mid < 0))
                cert["pure_rekink_detail"] = {
                    "wall_midpoint": [str(mid[0]), str(mid[1])],
                    "w_at_mid": str(w_mid), "pure_at_mid": pure_mid}
                prc = bool(pure_mid and c_j != 0)
    cert["pure_rekink_candidate"] = prc
    if not segs:
        return "kink-invisible", cert
    par = info["par"]
    p0, dv, tlo, thi = par
    # the L-KV excluded lines {w = 0}, {z′ = 0} as t-values on the wall
    excl = set()
    notes = []
    w_coincident = (info["ws"] == 0 and info["w0"] == 0)
    if w_coincident:
        notes.append("old wall lies inside {w=0}: the {w=0} exclusion "
                     "is structurally impossible (recorded, skipped)")
    elif info["tw"] is not None:
        excl.add(info["tw"])
    apv = (F(ap[0]), F(ap[1]))
    if apv != (F(0), F(0)):
        zp0 = apv[0] * p0[0] + apv[1] * p0[1] + F(bp)
        zps = apv[0] * dv[0] + apv[1] * dv[1]
        if zps == 0:
            if zp0 == 0:
                notes.append("old wall lies inside {z'=0} (a' ∥ a, "
                             "non-genuine): exclusion impossible")
        else:
            excl.add(-zp0 / zps)
    if notes:
        cert["exclusion_notes"] = notes
    for (lo, hi, _pm) in segs:
        t_wit = _kvis_witness(par, lo, hi, excl)
        x_wit = _wall_pt(par, t_wit)
        # BELT-AND-BRACES: the witness must satisfy the KVis_old
        # conditions exactly (a loud machinery FAIL otherwise)
        if (a[0] * x_wit[0] + a[1] * x_wit[1] + bb != 0
                or abs(x_wit[0]) >= Mt or abs(x_wit[1]) >= Mt):
            raise RuntimeError(
                "λ128 kvis_old witness off-wall/off-box at reader "
                f"{j} — machinery bug, never silenced")
        w_at = wrow[0] * x_wit[0] + wrow[1] * x_wit[1] + wb
        u_at = sigma(w_at) * d_j + beta_j   # u_j ON the wall, VERBATIM
        if u_at <= 0:
            raise RuntimeError(
                "λ128 kvis_old witness not in {u_j > 0} at reader "
                f"{j} — machinery bug, never silenced")
        pure = bool(beta_j == 0 and (d_j == 0 or w_at < 0))
        cert["segments"].append({
            "t_interval": [str(lo), str(hi)],
            "witness": [str(x_wit[0]), str(x_wit[1])],
            "u_at_witness": str(u_at), "w_at_witness": str(w_at),
            "pure": pure})
    if any(not s["pure"] for s in cert["segments"]):
        cert["lkv_unabsorbable_predicted"] = True
        cert["lkv_note"] = ("L-KV: a non-pure live visible segment "
                            "forces Θ_j = ∅ — must COHERE with the B2 "
                            "theta_j_absorb decision (INFEASIBLE)")
        return "kink-visible-non-pure", cert
    return "kink-visible-pure", cert


def kvis_new(p, i, ap, bp, theta_j, j, Mt):
    """§5 clause (KV′) + §4 L-KV′ — the NEW-wall classifier for
    outw-live reader j under a compensation θ_j = (c′, d′, β′)
    (theta_j = None means the IDENTITY compensation
    (c_j, d_j, β_j)).  Skeleton L-KV′ VERBATIM: 'if a θ_j makes the
    new reader saturated at a crossing of the NEW wall ({z′ = 0} ∩
    int(B), u′_j > 0 on an open segment Σ′), then the OLD g_j must
    carry the same kink at Σ′, which (same proof, roles swapped)
    forces the OLD reader to be PURE at Σ′ (d_j σ(w) + β_j ≡ 0 near
    Σ′) with its kink exactly there — i.e. compensations creating
    visible new-wall kinks exist only in the pure-reader strata;
    the decision procedure (Θ_j) enforces this automatically'.  The
    machine set (the (KV)-symmetric formula, frozen):

      KVis_new(j; θ_j) := {x ∈ int(B) : z′(x) = 0 AND u′_j(x) > 0}

    with the on-wall reduction u′_j = d′·σ(w) + β′ (the moved unit's
    σ term vanishes on its own new wall) and the nonzero-jump
    condition c′·a′ ≠ 0 (c′ = 0 ⇒ invisible).  Per visible segment
    the frozen clause is operationalized and RECORDED (the skeleton's
    own predicates, evaluated exactly at a generic rational witness
    point off the {z = 0} and {w = 0} lines — roles swapped vs
    kvis_old; structural coincidences recorded, never approximated):

      clause_ok = OLD-reader-pure at Σ′ (the skeleton's formula with
                  the OLD parameters: β_j = 0 AND [w(x_wit) < 0 OR
                  d_j = 0]) AND the old kink EXACTLY there (the old
                  reader's local pre-activation piece A = λ·z′ as
                  affine functions, λ ≠ 0 — the old σ-mask line
                  exactly on the new wall).

    The NEW reader's own purity at Σ′ (the roles-swapped reading,
    β′ = 0 AND [w(x_wit) < 0 OR d′ = 0]) is recorded as AUXILIARY
    data, not the verdict predicate.  TENSION RECORDED HONESTLY
    (machine-checkable from the frozen formulas, both-way
    convention): old-pure ∧ A = λz′ is JOINTLY UNSATISFIABLE with the
    visibility premise at Σ′ — old-pure makes the old local piece
    A = c_j·s_i·z (residual ≡ 0), so A = λz′ needs the old wall
    parallel to the new (excluded in the family); and even
    granting A = λz′, matching σ(A) = (λz′)⁺ to the saturated-through
    new reader (pieces c′z′ + R′ / R′, R′ = d′s̄w + β′ = u′_j on the
    wall) forces R′ ≡ 0 on a half-neighborhood, contradicting
    u′_j > 0 ON Σ′ for BOTH signs of λ — so in an ABSORBED instance
    KVis_new = ∅ holds AUTOMATICALLY, and a visible live new-wall
    segment in an absorbed instance is an ANOMALY (recorded loudly,
    never silenced).  In a not-yet-absorbed instance (e.g. the
    identity compensation) the per-segment record is structural
    data.  'Enforced exactly by Θ_j' — the B2 decision remains the
    authority, exactly as the skeleton states.

    Returns (verdict, cert): verdict ∈ {"kink-invisible-new-wall",
    "kink-visible-new-wall", "no-new-wall" (a′ = (0,0))}."""
    W1, b1, W2, b2, outw = p
    apv = (F(ap[0]), F(ap[1]))
    bpv = F(bp)
    a = (F(W1[i][0]), F(W1[i][1]))
    bb = F(b1[i])
    c_j = F(W2[j][i])
    d_j = F(W2[j][1 - i])
    beta_j = F(b2[j])
    wrow = (F(W1[1 - i][0]), F(W1[1 - i][1]))
    wb = F(b1[1 - i])
    if theta_j is None:
        cp, dp, betap = c_j, d_j, beta_j      # identity compensation
    else:
        cp, dp, betap = F(theta_j[0]), F(theta_j[1]), F(theta_j[2])
    cert = {"reader": j, "unit": i, "Mt": str(Mt),
            "cp": str(cp), "dp": str(dp), "betap": str(betap),
            "theta_is_identity": bool(theta_j is None),
            "wall_row": [str(apv[0]), str(apv[1])], "wall_b": str(bpv),
            "segments": []}
    if apv == (F(0), F(0)):
        cert["note"] = "no new wall (a' = (0,0))"
        return "no-new-wall", cert
    if cp == 0:
        cert["jump_zero"] = True
        cert["n_segments"] = 0
        return "kink-invisible-new-wall", cert
    segs, info = _kvis_wall_segments(apv[0], apv[1], bpv, Mt, dp, betap,
                                     wrow, wb)
    cert["n_segments"] = len(segs)
    if not segs:
        return "kink-invisible-new-wall", cert
    par = info["par"]
    p0, dv, tlo, thi = par
    # excluded lines {w = 0}, {z = 0} (roles swapped vs kvis_old)
    excl = set()
    notes = []
    w_coincident = (info["ws"] == 0 and info["w0"] == 0)
    if w_coincident:
        notes.append("new wall lies inside {w=0}: the {w=0} exclusion "
                     "is structurally impossible (recorded, skipped)")
    elif info["tw"] is not None:
        excl.add(info["tw"])
    if a != (F(0), F(0)):
        zc0 = a[0] * p0[0] + a[1] * p0[1] + bb
        zcs = a[0] * dv[0] + a[1] * dv[1]
        if zcs == 0:
            if zc0 == 0:
                notes.append("new wall lies inside {z=0} (a' ∥ a, "
                             "non-genuine): exclusion impossible")
        else:
            excl.add(-zc0 / zcs)
    if notes:
        cert["exclusion_notes"] = notes
    for (lo, hi, _pm) in segs:
        t_wit = _kvis_witness(par, lo, hi, excl)
        x_wit = _wall_pt(par, t_wit)
        if (apv[0] * x_wit[0] + apv[1] * x_wit[1] + bpv != 0
                or abs(x_wit[0]) >= Mt or abs(x_wit[1]) >= Mt):
            raise RuntimeError(
                "λ128 kvis_new witness off-wall/off-box at reader "
                f"{j} — machinery bug, never silenced")
        w_at = wrow[0] * x_wit[0] + wrow[1] * x_wit[1] + wb
        up_at = sigma(w_at) * dp + betap  # u′_j ON the wall, VERBATIM
        if up_at <= 0:
            raise RuntimeError(
                "λ128 kvis_new witness not in {u'_j > 0} at reader "
                f"{j} — machinery bug, never silenced")
        old_pure = bool(beta_j == 0 and (d_j == 0 or w_at < 0))
        new_pure = bool(betap == 0 and (dp == 0 or w_at < 0))
        # the OLD reader's local pre-activation piece A at the witness
        # (states of z, w there; the witness is off {z = 0} unless the
        # wall lies inside it — recorded), and the old kink EXACTLY
        # there check: A = λ·z′ as affine functions, λ ≠ 0
        z_at = a[0] * x_wit[0] + a[1] * x_wit[1] + bb
        s_i = 1 if z_at > 0 else 0
        s_w = 0 if w_coincident else (1 if w_at > 0 else 0)
        signs = [0, 0]
        signs[i] = s_i
        signs[1 - i] = s_w
        A = _pre_affine(p, j, signs)        # λ123 machinery VERBATIM
        lam = None
        prop = False
        if apv[0] != 0:
            lam = A[0] / apv[0]
            prop = (A[1] == lam * apv[1] and A[2] == lam * bpv)
        elif apv[1] != 0:
            lam = A[1] / apv[1]
            prop = (A[0] == lam * apv[0] and A[2] == lam * bpv)
        kink_there = bool(prop and lam != 0
                          and (A[0], A[1]) != (F(0), F(0)))
        seg_rec = {"t_interval": [str(lo), str(hi)],
                   "witness": [str(x_wit[0]), str(x_wit[1])],
                   "up_at_witness": str(up_at),
                   "w_at_witness": str(w_at),
                   "old_pure_at_Sigma_prime": old_pure,
                   "new_pure_auxiliary": new_pure,
                   "old_kink_exactly_there": kink_there,
                   "clause_ok": bool(old_pure and kink_there)}
        if w_coincident:
            seg_rec["w_state_ambiguous"] = (
                "the new wall lies inside {w=0}; the w-state chosen 0, "
                "the A-piece evaluation recorded with it")
        cert["segments"].append(seg_rec)
    cert["kvprime_note"] = (
        "L-KV′: a visible new-wall segment with clause_ok False in an "
        "ABSORBED instance is an ANOMALY (recorded, never silenced; "
        "the clause's premises are jointly unsatisfiable with the "
        "visibility premise — see the docstring); in a not-yet-"
        "absorbed instance (e.g. identity θ) the record is structural "
        "data.  'Enforced exactly by Θ_j' — the B2 decision is the "
        "authority.")
    return "kink-visible-new-wall", cert


def sat_stratum(p, i, ap, bp, j, Mt):
    """§5 clause (SAT) + §4 L-SAT — the saturated-remix stratum
    handler for ONE outw-live reader j at the candidate move
    M(i; a′, b′; ·), box [−Mt, Mt]².  Skeleton L-SAT VERBATIM: 'If
    z > 0 on B and z′ > 0 on B (both walls off-box: unit i
    const-box-active in both states — NO kink of unit i in the box,
    old or new) and the reader is box-saturated (u_j > 0 on B) with
    w > 0 on B, then g_j = c_j z + d_j w + β_j (affine) and
    absorption reduces to the linear solve c′ z′ + d′ w + β′ =
    c_j z + d_j w + β_j — feasible iff z ∈ span{z′, w, 1}, which
    holds GENERICALLY: it fails only when a′ ∥ a_oth (then
    span{z′, w, 1} = span{z′, 1}, needing a ∥ a′ — excluded).  With
    w crossing B the same span conditions apply per state; the Θ_j
    decision covers all cases exactly.'

    All four clean premises decided EXACTLY (Fractions only): the
    affine z, z′, w box minima at the corners (min = b − Mt·(|a₁| +
    |a₂|), the l1_maxz pattern); the box-saturation min of the PWL
    u_j attained at the L1-arrangement ∩ box vertices (the λ123
    l2_vertex_set pattern, machinery VERBATIM — u_j is PWL with
    kinks only on L1 lines, so its box minimum is achieved at the
    arrangement vertices; the l2_inactive_with evaluation pattern
    VERBATIM).  The span condition by the exact 3×3 solve of the
    affine-function equality c′ z′ + d′ w + β′ = c_j z + d_j w + β_j
    (rows: x-coeff, y-coeff, constant; the B2 _eq_solve, VERBATIM
    reuse) — feasible iff z ∈ span{z′, w, 1}; when unique, the
    particular solution is the L-SAT remix witness candidate (the §7
    canonical-witness rule for underdetermined systems is a
    BRIDGE-phase declaration, recorded).  The ABSORPTION decision
    itself remains Θ_j's (B2), exactly as the skeleton states.

    Returns (sat_clean, cert): sat_clean = all four L-SAT premises;
    cert carries the premise values, the span record (feasible, the
    free dimension, the remix witness candidate when unique or the
    exact infeasibility row when not)."""
    W1, b1, W2, b2, outw = p
    a = (F(W1[i][0]), F(W1[i][1]))
    bb = F(b1[i])
    apv = (F(ap[0]), F(ap[1]))
    bpv = F(bp)
    c_j = F(W2[j][i])
    d_j = F(W2[j][1 - i])
    beta_j = F(b2[j])
    wrow = (F(W1[1 - i][0]), F(W1[1 - i][1]))
    wb = F(b1[1 - i])
    # affine box minima (corner-attained, exact)
    z_min = bb - Mt * (abs(a[0]) + abs(a[1]))
    zp_min = bpv - Mt * (abs(apv[0]) + abs(apv[1]))
    w_min = wb - Mt * (abs(wrow[0]) + abs(wrow[1]))
    # box-saturation: exact min of the PWL u_j over the box at the
    # L1-arrangement vertices (the λ123 l2_vertex_set pattern)
    u_min = None
    for v in l2_vertex_set(p, Mt):
        h = [sigma(W1[k][0] * v[0] + W1[k][1] * v[1] + b1[k])
             for k in range(2)]
        uv = W2[j][0] * h[0] + W2[j][1] * h[1] + b2[j]
        if u_min is None or uv < u_min:
            u_min = uv
    premises = {"z_pos_on_box": bool(z_min > 0),
                "zp_pos_on_box": bool(zp_min > 0),
                "w_pos_on_box": bool(w_min > 0),
                "reader_box_saturated": bool(u_min is not None
                                             and u_min > 0)}
    sat_clean = bool(all(premises.values()))
    # the L-SAT linear solve: c′ z′ + d′ w + β′ = c_j z + d_j w + β_j
    # as an affine-function equality — feasible iff
    # z ∈ span{z′, w, 1} (the exact 3×3 solve, B2 _eq_solve VERBATIM)
    rhs = (c_j * a[0] + d_j * wrow[0],
           c_j * a[1] + d_j * wrow[1],
           c_j * bb + d_j * wb + beta_j)
    rows = [((apv[0], wrow[0], F(0)), rhs[0]),
            ((apv[1], wrow[1], F(0)), rhs[1]),
            ((bpv, wb, F(1)), rhs[2])]
    ok_eq, part_or_bad, ns = _eq_solve(rows)
    cert = {"reader": j, "unit": i, "Mt": str(Mt),
            "z_min_on_box": str(z_min), "zp_min_on_box": str(zp_min),
            "w_min_on_box": str(w_min),
            "u_min_on_box": None if u_min is None else str(u_min),
            "premises": premises, "sat_clean": sat_clean,
            "span_z_in_span_zp_w_1": bool(ok_eq),
            "span_free_dim": (len(ns) if ok_eq else None)}
    if ok_eq:
        cert["remix_witness_candidate"] = [str(x) for x in part_or_bad]
        cert["remix_witness_unique"] = bool(len(ns) == 0)
    else:
        cert["span_infeasible_row"] = [str(x) for x in part_or_bad]
    return sat_clean, cert


def m_stratum_tag(p, i, ap, bp, theta, box):
    """The move-level B3 STRATUM RECOGNITION combining (KV)/(KV′)/
    (SAT) — the tag inventory of the skeleton's clauses; the FORMAL
    battery tagging (T1″–T6″, the M stream battery) is a LATER phase
    and may refine the boundaries (recorded).  theta: {j: (c′, d′,
    β′)} (a witness dict, e.g. absorb_m's) or None (the identity
    compensation reading).  box: a Fraction M or a tier name (the
    λ109 convention, as absorb_m).  Declared precedence (this
    phase's combination of the frozen clauses, honest and total):

      VACUOUS                — no outw-live reader (§5 (ADM-M): no
                               condition enters);
      REVIVAL                — a = (0,0) (§3, tagged);
      OFF-BOX-KILL           — the after-state unit box-inactive
                               (max z′ ≤ 0 on B: σ(z′) ≡ 0 — the
                               B1-killable kill stratum, λ123 type
                               (ii));
      KINK-VISIBLE-NON-PURE  — some live reader with a visible
                               non-pure old-wall segment (L-KV: the
                               unabsorbable obstruction record);
      PURE-RE-KINK           — some live reader strictly
                               kink-visible-pure (vacuous at live
                               segments per kvis_old's note — kept
                               for honesty);
      MASKED                 — every live reader g_j ≡ 0 on B (the
                               B2 theta_j_system meta — the pure-LP
                               stratum; the (SAT) clause's 'or all
                               crossings masked' route, tagged
                               separately);
      SATURATED-REMIX         — the (SAT) clause: no kink of unit i
                               (old wall or new wall) box-visible in
                               any outw-live reader — every live
                               reader L-SAT-clean ('both walls off
                               the box interior') or kink-invisible
                               on both walls under θ ('all
                               crossings masked');
      MIXED-OTHER            — anything else (recorded honestly; the
                               battery phase refines).

    Returns (tag, cert) with the per-reader records."""
    if isinstance(box, str):
        Mt = tier_box(p, box)
    else:
        Mt = F(box)
    W1, b1, W2, b2, outw = p
    a = (F(W1[i][0]), F(W1[i][1]))
    apv = (F(ap[0]), F(ap[1]))
    bpv = F(bp)
    live = [j for j in range(2) if outw[j] != 0]
    cert = {"unit": i, "ap": [str(apv[0]), str(apv[1])],
            "bp": str(bpv), "Mt": str(Mt), "live_readers": live,
            "readers": {}}
    if not live:
        cert["tag_route"] = "no live readers"
        return "VACUOUS", cert
    if a == (F(0), F(0)):
        cert["tag_route"] = "a = (0,0)"
        return "REVIVAL", cert
    if l1_maxz((apv[0], apv[1], bpv), Mt) <= 0:
        cert["tag_route"] = "max z' <= 0 on B (after-state box-inactive)"
        cert["zp_max_on_box"] = str(l1_maxz((apv[0], apv[1], bpv), Mt))
        return "OFF-BOX-KILL", cert
    any_nonpure = False
    any_pure = False
    any_kvis_new = False
    all_masked = True
    all_sat_clean = True
    all_crossings_masked = True
    for j in live:
        v_old, c_old = kvis_old(p, i, apv, bpv, j, Mt)
        th_j = (theta or {}).get(j)
        v_new, c_new = kvis_new(p, i, apv, bpv, th_j, j, Mt)
        satok, c_sat = sat_stratum(p, i, apv, bpv, j, Mt)
        _, _, meta = theta_j_system(p, i, apv, bpv, j, Mt)
        cert["readers"][str(j)] = {
            "kvis_old": v_old, "kvis_new": v_new,
            "sat_clean": satok,
            "g_j_zero_on_box": meta["g_j_zero_on_box"]}
        if v_old == "kink-visible-non-pure":
            any_nonpure = True
        if v_old == "kink-visible-pure":
            any_pure = True
        if v_old.startswith("kink-visible"):
            all_crossings_masked = False
        if v_new == "kink-visible-new-wall":
            any_kvis_new = True
        if not meta["g_j_zero_on_box"]:
            all_masked = False
        if not satok:
            all_sat_clean = False
    if any_nonpure:
        cert["tag_route"] = "L-KV obstruction (visible non-pure)"
        return "KINK-VISIBLE-NON-PURE", cert
    if any_pure:
        cert["tag_route"] = "strictly-live pure segment (vacuous-kept)"
        return "PURE-RE-KINK", cert
    if all_masked:
        cert["tag_route"] = "all live readers masked (pure LP)"
        return "MASKED", cert
    if all_sat_clean:
        cert["tag_route"] = "L-SAT clean premises (walls off-box)"
        return "SATURATED-REMIX", cert
    if all_crossings_masked and not any_kvis_new:
        cert["tag_route"] = ("no live kink of unit i visible on "
                             "either wall under θ (crossings masked)")
        return "SATURATED-REMIX", cert
    cert["tag_route"] = "none of the declared routes (recorded honestly)"
    return "MIXED-OTHER", cert


def _selftest_kv():
    """PHASE B3 wiring self-test (scratch mode, NOT a battery, NO
    bars read — the formal batteries T1″–T6″ are a LATER phase):
    proves the (KV)/(KV′)/(SAT) classifiers EXECUTE and return the
    hand-expected answers on the designed instances already in the
    file's data.  The SINGLE-CALL rule for profile.build_params() is
    respected (not called; the nets below are hand-frozen literals
    from the skeleton's §6 designs, exactly as the B1/B2 records)."""
    out = {}
    # (a) T1″ SATURATED-REMIX (the §6 hand-frozen positive control's
    #     stratum): the L-SAT clean premises all hold; the span
    #     solve returns the UNIQUE remix witness (1,0,2) — the
    #     designed absorption; KVis_old = KVis_new = ∅ (both walls
    #     off-box); the stratum tag SATURATED-REMIX; and the λ123
    #     (V)-classifier flags the unit CONTRIBUTION-visible
    #     (vis_nonempty True) while KV says kink-INVISIBLE — the
    #     skeleton's (SAT) dissolution of 'direction-essential'
    #     into 'kink-essential', machine-exhibited; coherence with
    #     the B2 Θ_0 FEASIBLE decision.
    N = ([[F(1), F(0)], [F(1), F(1)]], [F(3), F(7)],
         [[F(1), F(1)], [F(0), F(0)]], [F(0), F(0)], [F(1), F(0)])
    satok, csat = sat_stratum(N, 0, (F(2), F(1)), F(8), 0, F(2))
    vo, co = kvis_old(N, 0, (F(2), F(1)), F(8), 0, F(2))
    vn, cn = kvis_new(N, 0, (F(2), F(1)), F(8), (F(1), F(0), F(2)),
                      0, F(2))
    tag, ctag = m_stratum_tag(N, 0, (F(2), F(1)), F(8),
                              {0: (F(1), F(0), F(2))}, F(2))
    vis = vis_nonempty(N, 0, 0, F(2))     # λ123 (V)-classifier VERBATIM
    feas, wit, _ = theta_j_absorb(N, 0, (F(2), F(1)), F(8), 0, F(2))
    out["T1dp_sat_remix"] = {
        "sat_clean": bool(satok), "premises": csat["premises"],
        "span_ok": csat["span_z_in_span_zp_w_1"],
        "span_free_dim": csat["span_free_dim"],
        "remix_witness_candidate": csat.get("remix_witness_candidate"),
        "remix_witness_is_designed_(1,0,2)":
            csat.get("remix_witness_candidate") == ["1", "0", "2"],
        "kvis_old": vo, "kvis_new": vn, "stratum_tag": tag,
        "V_classifier_contribution_visible": bool(vis),
        "theta0_feasible_B2": bool(feas)}
    # (b) T2″ KINK-VISIBLE-NON-PURE (the B2 infeasible anchor): the
    #     old wall {x = 0} is live through the box (u = σ(y) + 1 > 0
    #     on it), the reader NOT pure (β_j = 1 ≠ 0) — two visible
    #     segments with generic rational witnesses; the L-KV
    #     prediction Θ_j = ∅ must COHERE with the B2 ABS decision
    #     (INFEASIBLE) — the skeleton's conjecture structure,
    #     necessity side.  The identity compensation leaves a LIVE
    #     visible NEW-wall segment ({y = 0} = {w = 0}, u′ = β′ = 1 >
    #     0, jump c′a′ ≠ 0, the {w=0}-coincidence recorded) with the
    #     frozen (KV′) clause NOT satisfied (old reader non-pure, old
    #     kink not exactly there) — the (KV′) machinery records it
    #     (the instance is not absorbed, so it is structural data,
    #     not an anomaly).
    N2 = ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)],
          [[F(1), F(1)], [F(0), F(0)]], [F(1), F(0)], [F(1), F(0)])
    vo2, co2 = kvis_old(N2, 0, (F(0), F(1)), F(0), 0, F(2))
    feas2, _, _ = theta_j_absorb(N2, 0, (F(0), F(1)), F(0), 0, F(2))
    vn2, cn2 = kvis_new(N2, 0, (F(0), F(1)), F(0), None, 0, F(2))
    tag2, _ = m_stratum_tag(N2, 0, (F(0), F(1)), F(0), None, F(2))
    out["T2dp_kink_visible"] = {
        "kvis_old": vo2, "n_segments": co2["n_segments"],
        "witnesses": [s["witness"] for s in co2["segments"]],
        "segments_pure": [s["pure"] for s in co2["segments"]],
        "lkv_coheres_with_abs":
            bool(vo2 == "kink-visible-non-pure" and not feas2),
        "kvis_new_identity": vn2,
        "kvis_new_n_segments": cn2["n_segments"],
        "kvis_new_clause_ok": [s.get("clause_ok")
                               for s in cn2["segments"]],
        "kvis_new_w_coincidence_recorded": bool(
            cn2.get("exclusion_notes")),
        "stratum_tag": tag2}
    # (c) the all-masked reader (B2 self-test (c)'s net): kink-
    #     invisible (the old-wall crossing masked: u = σ(x) + σ(y) −
    #     10 < 0 at the wall) and the stratum tag MASKED (g_j ≡ 0 on
    #     B — the pure-LP stratum, the (SAT) clause's 'all crossings
    #     masked' route tagged separately); Θ_0 FEASIBLE — coherence.
    N3 = ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)],
          [[F(1), F(1)], [F(0), F(0)]], [F(-10), F(0)], [F(1), F(0)])
    vo3, co3 = kvis_old(N3, 0, (F(0), F(1)), F(0), 0, F(2))
    feas3, _, _ = theta_j_absorb(N3, 0, (F(0), F(1)), F(0), 0, F(2))
    tag3, _ = m_stratum_tag(N3, 0, (F(0), F(1)), F(0), None, F(2))
    out["masked_case"] = {
        "kvis_old": vo3, "theta0_feasible_B2": bool(feas3),
        "stratum_tag": tag3}
    allok = (satok and csat["span_z_in_span_zp_w_1"]
             and csat.get("span_free_dim") == 0
             and csat.get("remix_witness_candidate") == ["1", "0", "2"]
             and csat["premises"]["z_pos_on_box"]
             and csat["premises"]["zp_pos_on_box"]
             and csat["premises"]["w_pos_on_box"]
             and csat["premises"]["reader_box_saturated"]
             and vo == "kink-invisible"
             and vn == "kink-invisible-new-wall"
             and tag == "SATURATED-REMIX"
             and vis and feas
             and vo2 == "kink-visible-non-pure"
             and co2["n_segments"] == 2
             and all(not s["pure"] for s in co2["segments"])
             and all(len(s["witness"]) == 2 for s in co2["segments"])
             and not feas2
             and vn2 == "kink-visible-new-wall"
             and cn2["n_segments"] == 1
             and cn2["segments"][0]["clause_ok"] is False
             and cn2["segments"][0]["old_pure_at_Sigma_prime"] is False
             and cn2["segments"][0]["old_kink_exactly_there"] is False
             and tag2 == "KINK-VISIBLE-NON-PURE"
             and vo3 == "kink-invisible" and feas3
             and tag3 == "MASKED")
    out["ALL_OK"] = bool(allok)
    print(json.dumps(out, indent=1, default=str))
    print(f"λ128 PHASE B3 SELFTEST: {'OK' if allok else 'PROBLEM (see record above)'}",
          flush=True)
    return out

# ======================================================================
# NEW λ128 PHASE B4 — THE M-BRIDGE (§7's frozen bridge-scope extension:
# M-KILL / M-MATCH candidates with the compensation SOLVED via Θ_j,
# the §7 canonical-witness rule, and the census bridge extension
# composed with the λ117 R / λ123 D machinery toward canon states;
# frozen at commit 8aa03b2, copied verbatim — the skeleton pins the
# scope and the canonical preferences, the exact procedures are this
# file's declared choices, documented per function)
# ======================================================================

def m_candidates(src, tgt, Mt):
    """The §7 frozen M-candidate POSITIONS for source state src
    toward target state tgt at box [−Mt,Mt]² — VERBATIM: 'M-KILL: the
    D-KILL positions (a′, b′) ∈ {(1, 0, −(Mt+1)), (0, 1, −(Mt+1))}
    with the compensation SOLVED via Θ_j'; 'M-MATCH: the D-MATCH
    positions (a′, b′) (other side's unit-k row-3 vectors, genuine)
    with the compensation solved via Θ_j per outw-live reader'.  The
    position inventory is EXACTLY the λ123 d_candidates generator
    (VERBATIM reuse — same row ≠ (0,0) filter, same
    genuine_dir_change filter, same kill/match positions); the M
    reading (attempt each position WITH a solved compensation) is
    applied by m_admit_candidate.  A pure-D-admissible position is
    the special case θ = identity of its M-candidate."""
    return [(i, ap, bp, "M-" + kind.split("-")[1], k)
            for (i, ap, bp, kind, k) in d_candidates(src, tgt, Mt)]


def m_canon_witness(p, i, ap, bp, j, Mt):
    """The §7 canonical-witness solver for ONE outw-live reader j's
    Θ_j at the candidate M(i; a′, b′; ·) on p, box [−Mt, Mt]² — the
    frozen rule VERBATIM: 'solve a witness θ (exact rational solve;
    when Θ_j is underdetermined the declared canonical witness: the
    minimal-support solution with d′_j = d_j when feasible, else the
    lexicographically-first rational vertex of the Θ_j polyhedron
    under a declared pivoting order — recorded exactly in the
    implementation)'.

    RECORDED EXACTLY (this implementation's declared procedure — the
    skeleton pins the preferences, the procedure is ours, the
    continuation convention; every level is an exact rational
    solve over the B2 Θ_j rows):
      route "identity(trivial c_j=0)" — §5 VERBATIM: readers with
                           c_j = 0 are trivially absorbable, θ_j =
                           identity;
      route "identity"     — θ_j = identity (support 0, d′_j = d_j):
                           decided FIRST and by the INDEPENDENT λ123
                           d_admit_reader path directly (no L-M
                           dependence — the minimal-support solution
                           with d′_j = d_j can never be missed);
      route "pin-d-c"      — d′_j = d_j AND c′_j = c_j pinned (the
                           support ⊆ {β} stratum);
      route "pin-d-b"      — d′_j = d_j AND β′_j = β_j pinned
                           (support ⊆ {c}; the β-before-c order is
                           the DECLARED tie-break between the two
                           singleton supports);
      route "pin-d"        — d′_j = d_j pinned (support ⊆ {c, β});
      route "unique"       — no d′_j = d_j solution exists and Θ_j
                           has a single point (free_dim 0): that
                           point (no choice);
      route "fm-vertex"    — Θ_j underdetermined with no d′_j = d_j
                           solution: the declared pivoting-order
                           rational point — operationalized EXACTLY
                           as the B2 deterministic Fourier–Motzkin
                           construction (per free variable in
                           nullspace order: the max finite lower
                           bound, else the min finite upper bound,
                           else 0 — the declared pivoting order; the
                           skeleton's 'lexicographically-first
                           rational vertex' read as this declared
                           order, honestly recorded);
      route "infeasible"   — Θ_j = ∅ (the candidate is dead for this
                           reader; the exact infeasibility
                           certificate returned).
    Within a feasible pin level with remaining freedom, the point is
    chosen by the same B2 declared FM construction.  BELT-AND-BRACES
    (never silenced): every returned witness is RE-CHECKED by the
    INDEPENDENT λ123 d_admit_reader path on m_move(p, i, a′, b′;
    {j: witness}) — a mismatch raises (loud machinery FAIL).

    Returns (feasible, witness, record)."""
    W1, b1, W2, b2, outw = p
    c_j = F(W2[j][i])
    d_j = F(W2[j][1 - i])
    beta_j = F(b2[j])
    ident = (c_j, d_j, beta_j)

    def _recheck(wit, route):
        q = m_move(p, i, ap, bp, {j: wit})
        ok, _, _ = d_admit_reader(p, q, j, Mt)
        if not ok:
            raise RuntimeError(
                "λ128 m_canon_witness: route '" + route + "' witness "
                f"failed its independent d_admit_reader re-check at "
                f"reader {j} — machinery bug, never silenced")
        return wit

    if c_j == 0:
        # §5 VERBATIM: trivially absorbable, θ_j = identity
        return True, ident, {"route": "identity(trivial c_j=0)",
                            "theta_j": [str(x) for x in ident]}
    # route "identity": decided by the independent λ123 path
    # directly (also guarantees the minimal-support route is never
    # missed, independent of the L-M system build)
    ok_id, _, _ = d_admit_reader(p, m_move(p, i, ap, bp, {j: ident}),
                                 j, Mt)
    if ok_id:
        return True, ident, {"route": "identity",
                            "theta_j": [str(x) for x in ident]}
    # Θ_j (the B2 build, VERBATIM reuse)
    eq_rows, le_rows, meta = theta_j_system(p, i, ap, bp, j, Mt)

    def _decide(pins):
        """Solve eq_rows + the pin rows exactly (B2 _eq_solve); decide
        the ≤-rows at the point when pinned-unique, else by the B2
        Fourier–Motzkin path with its declared witness construction.
        Returns (status, witness, note): status ∈ {"feasible",
        "eq_contradiction", "le_violation", "fm_infeasible"}."""
        rows = list(eq_rows)
        for (idx, val) in pins:
            co = [F(0), F(0), F(0)]
            co[idx] = F(1)
            rows.append((tuple(co), F(val)))
        ok, part, ns = _eq_solve(rows)
        if not ok:
            return "eq_contradiction", None, {
                "kind": "equality_contradiction",
                "rref_row": [str(x) for x in part]}
        if len(ns) == 0:
            wit = tuple(part)
            for (a, r) in le_rows:
                val = a[0] * wit[0] + a[1] * wit[1] + a[2] * wit[2]
                if val > r:
                    return "le_violation", None, {
                        "kind": "pinned_inequality_violation",
                        "row": [str(x) for x in a] + [str(r)],
                        "value": str(val)}
            return "feasible", wit, {"free_dim": 0}
        cons = []
        for (a, r) in le_rows:
            co = [sum(a[c] * ns[f][c] for c in range(3))
                  for f in range(len(ns))]
            rr = r - (a[0] * part[0] + a[1] * part[1]
                      + a[2] * part[2])
            cons.append((co, rr))
        feas, twit, trace = _fm_point(cons, len(ns))
        if not feas:
            return "fm_infeasible", None, trace
        wit = tuple(part[c] + sum(twit[f] * ns[f][c] for f in range(len(ns)))
                   for c in range(3))
        return "feasible", wit, {"free_dim": len(ns)}

    ladder = (
        ([(0, c_j), (1, d_j)], "pin-d-c (support ⊆ {β})"),
        ([(1, d_j), (2, beta_j)], "pin-d-b (support ⊆ {c})"),
        ([(1, d_j)], "pin-d (support ⊆ {c,β})"),
    )
    levels = []
    for pins, route in ladder:
        status, wit, note = _decide(pins)
        levels.append({"route": route, "status": status})
        if status == "feasible":
            rec = {"route": route, "theta_j": [str(x) for x in wit],
                   "free_dim": note.get("free_dim"), "ladder": levels}
            rec.update({k: meta[k] for k in ("n_cells", "n_K_cells")})
            return True, _recheck(wit, route), rec
    # no d′_j = d_j solution: the full Θ_j polyhedron
    status, wit, note = _decide([])
    levels.append({"route": "full", "status": status})
    if status == "feasible":
        fd = note.get("free_dim")
        route = ("unique" if fd == 0 else
                 "fm-vertex (declared B2 FM pivoting order)")
        rec = {"route": route, "theta_j": [str(x) for x in wit],
               "free_dim": fd, "ladder": levels}
        rec.update({k: meta[k] for k in ("n_cells", "n_K_cells")})
        return True, _recheck(wit, route), rec
    rec = {"route": "infeasible", "ladder": levels}
    rec.update({k: meta[k] for k in ("n_cells", "n_K_cells")})
    rec["infeasibility"] = note
    return False, None, rec


def m_admit_candidate(p, i, ap, bp, box):
    """The §7 frozen M-candidate admission procedure VERBATIM: 'per-
    reader Θ_j decision; if any outw-live reader unabsorbable →
    candidate dead (certificate recorded); else solve a witness θ
    (exact rational solve; when Θ_j is underdetermined the declared
    canonical witness: ...), then ADMIT the full move (ADM-M), apply,
    re-run canon, meets as before'.  box: a Fraction M or a tier
    name ("C"/"4"/"2", the λ109 pre-move-net convention).

    Per outw-live reader j (outw from the PRE-move net p, frozen by
    the move): the Θ_j decision + the §7 canonical witness
    (m_canon_witness).  Any unabsorbable live reader → the candidate
    is DEAD with the per-reader certificates recorded.  Else the
    full move is admitted via adm_m ((ADM-M), the B1 machinery) on
    q = m_move(p, i, a′, b′; θ).

    BELT-AND-BRACES (never silenced): every reader's canonical
    witness is re-checked by the INDEPENDENT λ123 d_admit_reader
    path (inside m_canon_witness), and adm_m's (ADM-M) decision must
    AGREE with the per-reader Θ_j decisions — Θ_j feasible per live
    reader ⟹ (ADM-M) admits the witness move (Lemma L-M's
    exactness); a disagreement raises (loud machinery FAIL).

    Returns (admitted, q, theta, cert): q = the after-net (None when
    dead), theta = {j: (c′_j, d′_j, β′_j)} (None when dead); cert =
    the C-M certificate per §7's chain-verification standard (unit,
    a′, b′, θ, the per-reader Θ_j feasibility record + the
    canonical-witness route, the (ADM-M) vertex decision)."""
    if isinstance(box, str):
        Mt = tier_box(p, box)
    else:
        Mt = F(box)
    outw = p[4]
    theta = {}
    readers = {}
    dead = False
    for j in range(2):
        if outw[j] == 0:
            continue                      # readers enter f by outw only
        feas, wit, rec = m_canon_witness(p, i, ap, bp, j, Mt)
        rec["feasible"] = bool(feas)
        readers[str(j)] = rec
        if feas:
            theta[j] = wit
        else:
            dead = True
    cert = {"kind": "C-M", "unit": i,
            "ap": [str(ap[0]), str(ap[1])], "bp": str(bp),
            "Mt": str(Mt), "before": ser(p),
            "readers_theta": readers,
            "theta": {str(j): [str(x) for x in theta[j]]
                      for j in sorted(theta)}}
    if dead:
        # §7 VERBATIM: 'if any outw-live reader unabsorbable →
        # candidate dead (certificate recorded)'
        cert["candidate_dead"] = True
        return False, None, None, cert
    q = m_move(p, i, ap, bp, theta)
    admitted, acert = adm_m(p, q, i, Mt)
    cert["adm_m"] = acert
    if not admitted:
        raise RuntimeError(
            "λ128 m_admit_candidate: Θ_j feasible per outw-live reader "
            "but (ADM-M) REJECTED the witness move — Lemma L-M's "
            "exactness violated (Θ_j feasible ⟹ admitted); loud "
            "machinery FAIL, never silenced")
    return True, q, theta, cert


def verify_m_records(chain, tier):
    """§7 chain verification for M-steps, the binding standard
    VERBATIM: 'M-steps ADDITIONALLY carry their C-M certificate
    (unit, a′, b′, θ, the per-reader Θ_j feasibility record + the
    vertex decision), machine-RE-CHECKED from the serialized
    before-params at the FORWARD before-state; inverted M records
    (inv:M) keep the forward metadata and are re-checked there (the
    inv:R/inv:D lesson, applied)'.

    For t = "M" the forward before-state is the record's own "b";
    for t = "inv:M" (b/a swapped by invert_log_keep_r, the forward
    metadata kept) it is the record's "a".  The re-check re-runs
    m_admit_candidate at the forward before-params with the record's
    (unit, a′, b′) at the tier and requires ALL of: admitted; the
    after-net reproduced byte-exactly; the canonical witness θ
    reproduced EXACTLY (the declared canonical rule is
    deterministic).  Returns (ok, per-record results)."""
    results = []
    ok_all = True
    for r in chain:
        if r["t"] == "M":
            fwd_before = deser(r["b"])
            fwd_after = deser(r["a"])
        elif r["t"] == "inv:M":
            fwd_before = deser(r["a"])
            fwd_after = deser(r["b"])
        else:
            continue
        admitted, q, theta, _mcert = m_admit_candidate(
            fwd_before, r["unit"],
            (F(r["ap"][0]), F(r["ap"][1])), F(r["bp"]), tier)
        res = {"t": r["t"], "desc": r["desc"],
               "recheck_admitted": bool(admitted)}
        if not admitted:
            res["fail"] = "forward re-check NOT admitted"
            ok_all = False
            results.append(res)
            continue
        res["after_reproduced"] = bool(ser(q) == ser(fwd_after))
        th_rec = {str(j): list(v) for j, v in r.get("theta", {}).items()}
        th_new = {str(j): [str(x) for x in theta[j]] for j in theta}
        res["theta_reproduced"] = bool(th_rec == th_new)
        if not (res["after_reproduced"] and res["theta_reproduced"]):
            ok_all = False
        results.append(res)
    return ok_all, results


def m_bridge(pa, pb, tier):
    """NEW λ128 (PHASE B4) — the §7 frozen-scope M-extended bridge
    search (the census bridge extension) between sides A (params pa)
    and B (params pb) at the tier — the frozen scope VERBATIM: 'the
    λ123 scope + M candidates, both sides, depth ≤ 2 per side,
    levels as in λ117's r_bridge with source states {raw, canon} and
    the other side's reached states as targets'; the candidates 'the
    λ123 candidates: D-KILL ...; D-MATCH ...; the λ117 wall-matching
    R candidates — all explored alongside; M-KILL ...; M-MATCH ...';
    the caps '≤ 200 admission checks, ≤ 60 canon calls, ≤ 12
    explored states per level per (pair, tier, side); early exit on
    first verified meet' (the λ117 BridgeBudget, VERBATIM reuse).
    Structure: the λ123 d_bridge pattern VERBATIM (same node/meet/
    contiguity conventions, provenance noted) with the M branch
    added.  M steps carry their C-M certificate + θ (chain records
    t = "M"; invert_log_keep_r keeps the forward metadata for
    inv:M); a pure-D-admissible position is admitted by the D branch
    first and its duplicate M candidate is dropped by the seen-set
    (so M records surface exactly when a compensation is REQUIRED).
    Returns (found, chain, info)."""
    bud = BridgeBudget()
    info = {"admission_checks": 0, "canon_calls": 0, "candidates": 0,
            "admitted_moves": 0, "r_admitted": 0, "d_admitted": 0,
            "m_admitted": 0, "d_rejects": 0, "m_dead": 0,
            "clause1_rejects": 0, "clause2_rejects": 0,
            "adm_capped": False, "canon_capped": False,
            "state_capped_A": False, "state_capped_B": False,
            "levels": {}}

    def canon_counted(p):
        if bud.canon >= bud.CANON_CAP:
            bud.canon_capped = True
            return None
        bud.canon += 1
        info["canon_calls"] = bud.canon
        return canon(p, tier)

    sides = {}
    for side, p0 in (("A", pa), ("B", pb)):
        c = canon_counted(p0)
        if c is None:
            info["canon_capped"] = True
            return False, None, info
        raw_node = {"raw": p0, "path": [], "cser": c[2], "cpath": list(c[1])}
        nodes = [raw_node]
        if c[2] != ser(p0):
            canon_node = {"raw": c[0], "path": list(c[1]),
                          "cser": c[2], "cpath": []}
            nodes.append(canon_node)
        sides[side] = {"level": [nodes], "seen_raw": {ser(p0), c[2]},
                       "all": list(nodes)}

    def meet_check():
        for na in sides["A"]["all"]:
            for nb in sides["B"]["all"]:
                if na["cser"] is not None and na["cser"] == nb["cser"]:
                    return ("canon", na, nb)
                if ser(na["raw"]) == ser(nb["raw"]):
                    return ("raw", na, nb)
        return None

    def expand(side, other, src_nodes, tgt_nodes):
        new = []
        for node in src_nodes:
            for tgt in tgt_nodes:
                Mt = tier_box(node["raw"], tier)
                cands = []
                for (i, beta, k) in wall_betas(node["raw"], tgt["raw"]):
                    cands.append(("R", i, beta, k))
                for (i, ap, bp, kind, k) in d_candidates(
                        node["raw"], tgt["raw"], Mt):
                    cands.append((kind, i, ap, bp, k))
                for (i, ap, bp, kind, k) in m_candidates(
                        node["raw"], tgt["raw"], Mt):
                    cands.append((kind, i, ap, bp, k))
                for cand in cands:
                    info["candidates"] += 1
                    if bud.adm >= bud.ADM_CAP:
                        bud.adm_capped = True
                        return new
                    bud.adm += 1
                    info["admission_checks"] = bud.adm
                    if cand[0] == "R":
                        i, beta, k = cand[1], cand[2], cand[3]
                        ok, cert = admit_R(node["raw"], i, beta, tier)
                        if not ok:
                            for rj in cert["readers"].values():
                                if rj["violated"]:
                                    if rj["clause"] and rj["clause"].startswith("(1)"):
                                        info["clause1_rejects"] += 1
                                    else:
                                        info["clause2_rejects"] += 1
                            continue
                        info["admitted_moves"] += 1
                        info["r_admitted"] += 1
                        q = r_move(node["raw"], i, beta)
                        rrec = {"t": "R",
                                "desc": f"R(unit {i}, beta {beta}) "
                                f"[wall-matching onto other unit {k}]",
                                "b": ser(node["raw"]), "a": ser(q),
                                "unit": i, "beta": str(beta), "cert": cert}
                    elif cand[0] in ("D-KILL", "D-MATCH"):
                        kind, i, ap, bp, k = cand
                        ok, cert = d_admit(node["raw"], i, ap, bp, tier)
                        if not ok:
                            info["d_rejects"] += 1
                            continue
                        info["admitted_moves"] += 1
                        info["d_admitted"] += 1
                        cert["kind"] = kind
                        q = d_move(node["raw"], i, ap, bp)
                        tgt_desc = "" if k is None else f" onto other unit {k} wall"
                        rrec = {"t": "D",
                                "desc": f"D(unit {i} -> ({ap[0]},{ap[1]}), "
                                f"b'={bp}) [{kind}{tgt_desc}]",
                                "b": ser(node["raw"]), "a": ser(q),
                                "unit": i, "ap": [str(ap[0]), str(ap[1])],
                                "bp": str(bp), "cert": cert}
                    else:
                        # M-KILL / M-MATCH: the position with the
                        # compensation SOLVED via Θ_j (§7 VERBATIM)
                        kind, i, ap, bp, k = cand
                        admitted, q, theta, mcert = m_admit_candidate(
                            node["raw"], i, ap, bp, Mt)
                        if not admitted:
                            info["m_dead"] += 1
                            continue
                        info["admitted_moves"] += 1
                        info["m_admitted"] += 1
                        tgt_desc = "" if k is None else f" onto other unit {k} row"
                        rrec = {"t": "M",
                                "desc": f"M(unit {i} -> ({ap[0]},{ap[1]}), "
                                f"b'={bp}) [{kind}{tgt_desc}]",
                                "b": ser(node["raw"]), "a": ser(q),
                                "unit": i, "ap": [str(ap[0]), str(ap[1])],
                                "bp": str(bp),
                                "theta": {str(j): [str(x) for x in theta[j]]
                                          for j in sorted(theta)},
                                "cert": mcert}
                    qs = ser(q)
                    if qs in sides[side]["seen_raw"]:
                        continue
                    cq = canon_counted(q)
                    if cq is None:
                        nn = {"raw": q, "path": node["path"] + [rrec],
                              "cser": None, "cpath": None}
                        new.append(nn)
                        continue
                    sides[side]["seen_raw"].add(qs)
                    nn = {"raw": q, "path": node["path"] + [rrec],
                          "cser": cq[2], "cpath": list(cq[1])}
                    sides[side]["seen_raw"].add(cq[2])
                    new.append(nn)
                    if len(new) >= 12:
                        bud.state_capped[side] = True
                        info["state_capped_" + side] = True
                        return new
        return new

    for level in (1, 2):
        for side, other in (("A", "B"), ("B", "A")):
            src = sides[side]["level"][-1]
            tgt = sides[other]["all"]
            new = expand(side, other, src, tgt)
            if new:
                sides[side]["level"].append(new)
                sides[side]["all"].extend(new)
            info["levels"][f"L{level}{side}"] = len(new)
        m = meet_check()
        if m is not None:
            kind, na, nb = m
            if kind == "canon":
                chainA = na["path"] + list(na["cpath"])
                chainB = nb["path"] + list(nb["cpath"])
            else:
                chainA = list(na["path"])
                chainB = list(nb["path"])
            chain = chainA + invert_log_keep_r(chainB)
            for k2 in range(len(chain) - 1):
                if chain[k2]["a"] != chain[k2 + 1]["b"]:
                    info["CONTIGUITY_FAIL"] = f"step {k2}"
                    return False, None, info
            info["adm_capped"] = bud.adm_capped
            info["canon_capped"] = bud.canon_capped
            return True, chain, info

    info["adm_capped"] = bud.adm_capped
    info["canon_capped"] = bud.canon_capped
    return False, None, info


def _selftest_mbridge():
    """PHASE B4 wiring self-test (scratch mode, NOT the census, NO
    bars read): proves the M-bridge machinery EXECUTES and returns
    the hand-expected answers on the designed anchor (the §6 T1″
    instance's net).  The SINGLE-CALL rule for profile.build_params()
    is respected (not called; the nets below are hand-frozen literals,
    exactly as the B1/B2/B3 records)."""
    out = {}
    # The T1″ before-net and its hand-frozen witness after-net (the
    # B1 record's qc, byte-equal to λ123 T4′(b)'s):
    N = ([[F(1), F(0)], [F(1), F(1)]], [F(3), F(7)],
         [[F(1), F(1)], [F(0), F(0)]], [F(0), F(0)], [F(1), F(0)])
    NB = ([[F(2), F(1)], [F(1), F(1)]], [F(8), F(7)],
          [[F(1), F(0)], [F(0), F(0)]], [F(2), F(0)], [F(1), F(0)])
    # (a) the M-candidate end-to-end on the T1″ anchor: the M-MATCH
    #     position (unit 0 → the after-net's row (2,1), b′ = 8) is
    #     admitted with the canonical witness θ_0 = (1,0,2) — Θ_0's
    #     UNIQUE point (the B2 record; no d′ = d_j solution exists:
    #     the ladder falls through to route "unique") — the after-net
    #     byte-equal to the hand after-net; the chain step verified
    #     TWO-ENGINE (E1 own grids + E2 machinery grid + E3 exact
    #     arrangement — the λ117/λ123 verify_step standard); the C-M
    #     certificate machine-RE-CHECKED from the serialized
    #     before-params (verify_m_records) per §7.
    ok_a, q, theta, cert = m_admit_candidate(N, 0, (F(2), F(1)), F(8),
                                             F(2))
    route0 = cert["readers_theta"]["0"]["route"]
    ok_step, step_res = verify_step(N, q, "2")
    mrec = {"t": "M",
            "desc": "M(unit 0 -> (2,1), b'=8) [selftest M-MATCH]",
            "b": ser(N), "a": ser(q), "unit": 0,
            "ap": ["2", "1"], "bp": "8",
            "theta": {"0": ["1", "0", "2"]}, "cert": cert}
    ok_m, mres = verify_m_records([mrec], "2")
    out["m_candidate_T1dp"] = {
        "admitted": bool(ok_a),
        "after_is_hand_after_net": bool(ser(q) == ser(NB)),
        "theta": {str(j): [str(x) for x in theta[j]] for j in theta},
        "witness_route": route0,
        "two_engine_step_ok": bool(ok_step),
        "E1_grid_mismatch": step_res["E1_grid_mismatch"],
        "E2_grid_mismatch": step_res["E2_grid_mismatch"],
        "E2_engine_disagree": step_res["E2_engine_disagree"],
        "E3_box_equal": bool(step_res["E3_box_equal"]),
        "cert_recheck_ok": bool(ok_m),
        "cert_recheck": mres}
    # (b) the m_bridge traversal between the T1″ before-net and its
    #     witness after-net at tier 2 (the λ123 scope + M candidates,
    #     both sides, the λ117 caps): FOUND — the only routes to a
    #     meet are compensations (every pure R/D candidate on both
    #     sides breaks f), so the chain exercises the M path (hand
    #     pre-verification: side A's M-MATCH (0,(2,1),8) is admitted
    #     with θ_0 = (1,0,2) → NB; side B's M-MATCH (0,(1,0),3) is
    #     admitted with θ_0 = (1,1,0) → N; the kill positions are
    #     dead with exact Θ_j certificates — the reader cannot absorb
    #     the loss of the unit's box-live contribution); the chain
    #     verified E1+E2+E3 per step and every M/inv:M certificate
    #     re-checked at the forward before-state.
    found, chain, info = m_bridge(N, NB, "2")
    ok_chain, _steps = verify_chain(chain, "2")
    ok_mrec, mrecs = verify_m_records(chain, "2")
    types = sorted(set(r["t"] for r in chain))
    out["m_bridge_T1dp"] = {
        "found": bool(found), "chain_len": len(chain),
        "move_types": types, "chain_verified": bool(ok_chain),
        "m_cert_recheck_ok": bool(ok_mrec),
        "m_cert_rechecks": mrecs,
        "m_admitted": info.get("m_admitted"),
        "m_dead": info.get("m_dead"),
        "admission_checks": info.get("admission_checks"),
        "adm_capped": info.get("adm_capped"),
        "canon_calls": info.get("canon_calls"),
        "canon_capped": info.get("canon_capped")}
    # (c) the identity/trivial route in the candidate path: at NB a
    #     unit-1 M-MATCH the live reader does not READ (c_j = 0 on
    #     the moved unit) — §5's trivial compensation θ_j = identity,
    #     the candidate admitted with the after-net byte-equal to the
    #     pure D-move's (the compensation-free special case).
    ok_c, q_c, theta_c, cert_c = m_admit_candidate(
        NB, 1, (F(1), F(0)), F(3), F(2))
    route_c = cert_c["readers_theta"]["0"]["route"]
    out["trivial_identity_route"] = {
        "admitted": bool(ok_c),
        "after_is_pure_d_move": bool(
            ser(q_c) == ser(d_move(NB, 1, (F(1), F(0)), F(3)))),
        "theta": {str(j): [str(x) for x in theta_c[j]] for j in theta_c},
        "witness_route": route_c}
    allok = (ok_a and ser(q) == ser(NB)
             and theta.get(0) == (F(1), F(0), F(2))
             and route0 == "unique"
             and ok_step
             and step_res["E1_grid_mismatch"] == 0
             and step_res["E2_grid_mismatch"] == 0
             and step_res["E2_engine_disagree"] == 0
             and step_res["E3_box_equal"]
             and ok_m
             and found and ok_chain and ok_mrec
             and ("M" in types or "inv:M" in types)
             and info.get("m_admitted", 0) >= 1
             and info.get("m_dead", 0) >= 1
             and ok_c
             and theta_c.get(0) == (F(0), F(1), F(2))
             and route_c == "identity(trivial c_j=0)")
    out["ALL_OK"] = bool(allok)
    print(json.dumps(out, indent=1, default=str))
    print(f"λ128 PHASE B4 SELFTEST: {'OK' if allok else 'PROBLEM (see record above)'}",
          flush=True)
    return out

# ======================================================================
# NEW λ123 — the batteries (§6; POSITIVE CONTROL FIRST)
# ======================================================================

BATT = {}

def _fail(name, msg):
    print(f"  BATTERY {name}: FAIL — {msg}", flush=True)
    BATT.setdefault("FAILS", []).append(f"{name}: {msg}")

def _pass(name, msg):
    print(f"  BATTERY {name}: PASS — {msg}", flush=True)

def battery_TP1():
    """T1′ — THE POSITIVE CONTROL (hand-verified in the skeleton §6
    BEFORE this machinery ran): an off-box-kill D-move of a box-live
    but reader-masked unit."""
    name = "T1'"
    rec_ = {}
    N = ([[F(1), F(0)], [F(0), F(0)]], [F(0), F(0)],
         [[F(1), F(0)], [F(0), F(0)]], [F(-5), F(0)], [F(1), F(0)])
    q = d_move(N, 0, (F(0), F(1)), F(-3))
    pts = grid_points(2, 9)
    mism = sum(1 for x in pts if f_eval(N, x) != f_eval(q, x))
    zero = all(f_eval(N, x) == 0 for x in pts)
    ok3, _, _ = e3_equal(N, q)
    rec_["f_equal_and_zero"] = {"grid_mismatch": mism, "all_zero": bool(zero),
                                "E3_2": bool(ok3)}
    ok, cert = d_admit(N, 0, (F(0), F(1)), F(-3), F(2))
    gen = genuine_dir_change(N, 0, (F(0), F(1)))
    after_inactive = l1_maxz((q[0][0][0], q[0][0][1], q[1][0]), F(2)) <= 0
    before_active = l1_maxz(row3_l1(N, 0), F(2)) > 0
    visj = d_vis_fail(N, q, 0, F(2))
    rec_["admission"] = {"admitted": bool(ok), "genuine": bool(gen),
                         "live_readers": cert["live_readers"],
                         "after_box_inactive": bool(after_inactive),
                         "before_box_active": bool(before_active),
                         "vis_fail_reader": visj}
    if (mism == 0 and zero and ok3 and ok and gen and after_inactive
            and before_active and visj is None):
        _pass(name, "off-box-kill D-move of a box-live-but-masked unit: ADMITTED, genuine, type (ii) (after-state B1-killable), (V) clean, f ≡ 0 on both sides — the hand-verified positive control reproduces")
    else:
        _fail(name, f"mism={mism} zero={zero} E3={ok3} ok={ok} gen={gen} "
              f"inactive={after_inactive} active={before_active} vis={visj}")
    BATT["T1'"] = rec_

def battery_TP2():
    """T2′ — necessity control: a VISIBLE unit must break
    constructively under any direction change."""
    name = "T2'"
    rec_ = {}
    N = ([[F(1), F(0)], [F(0), F(0)]], [F(0), F(0)],
         [[F(1), F(0)], [F(0), F(0)]], [F(0), F(0)], [F(1), F(0)])
    # (a) D(0; (0,1), −3) — new wall off-box
    q = d_move(N, 0, (F(0), F(1)), F(-3))
    ok, cert = d_admit(N, 0, (F(0), F(1)), F(-3), F(2))
    m10 = (f_eval(N, (F(1), F(0))), f_eval(q, (F(1), F(0))))
    visold = vis_nonempty(N, 0, 0, F(2))
    rec_["a"] = {"admitted": bool(ok),
                 "mismatch_(1,0)": [str(m10[0]), str(m10[1])],
                 "vis_old_nonempty": bool(visold)}
    # (b) D(0; (1,1), 0) — both walls crossing the box
    q2 = d_move(N, 0, (F(1), F(1)), F(0))
    ok2, cert2 = d_admit(N, 0, (F(1), F(1)), F(0), F(2))
    m1m1 = (f_eval(N, (F(1), F(-1))), f_eval(q2, (F(1), F(-1))))
    visnew = vis_nonempty(q2, 0, 0, F(2))
    rec_["b"] = {"admitted": bool(ok2),
                 "mismatch_(1,-1)": [str(m1m1[0]), str(m1m1[1])],
                 "vis_new_nonempty": bool(visnew)}
    # (c) NONZERO-BIAS visibility control (the regression witness added
    # 2026-11-21 night: the smoke run exposed a bias-pollution bug in
    # the (V)-classifier's affine-piece reconstruction — every earlier
    # control had b2 = 0, which masked it; this one has b2[0] = 1 and
    # the reader active on a 2D region, so a polluted reconstruction
    # flips the classifier)
    N3 = ([[F(1), F(0)], [F(0), F(0)]], [F(0), F(0)],
          [[F(1), F(0)], [F(0), F(0)]], [F(1), F(0)], [F(1), F(0)])
    q3 = d_move(N3, 0, (F(0), F(1)), F(-3))
    ok3b, cert3b = d_admit(N3, 0, (F(0), F(1)), F(-3), F(2))
    m13 = (f_eval(N3, (F(1), F(0))), f_eval(q3, (F(1), F(0))))
    vis3 = vis_nonempty(N3, 0, 0, F(2))
    rec_["c"] = {"admitted": bool(ok3b),
                 "mismatch_(1,0)": [str(m13[0]), str(m13[1])],
                 "vis_old_nonempty": bool(vis3)}
    if ((not ok) and m10 == (F(1), F(0)) and visold
            and (not ok2) and m1m1[0] != m1m1[1] and visnew
            and (not ok3b) and m13 == (F(2), F(1)) and vis3):
        _pass(name, "VISIBLE unit: all three direction changes REJECTED with the frozen constructive mismatches ((1,0): f_old=1≠0=f_new; (1,−1) mismatch; (c): f_old=2≠1=f_new) and the (V) classifier flags visibility on the correct side — necessity corroborated incl. the nonzero-bias regression control")
    else:
        _fail(name, f"a: ok={ok} m={m10} vis={visold}; "
              f"b: ok={ok2} m={m1m1} vis={visnew}; "
              f"c: ok={ok3b} m={m13} vis={vis3}")
    BATT["T2'"] = rec_

def battery_TP3():
    """T3′ — type-(i) masked-active tag: an admitted direction change
    where the unit stays box-ACTIVE (wall crossing) in both states."""
    name = "T3'"
    rec_ = {}
    N = ([[F(1), F(0)], [F(0), F(0)]], [F(0), F(0)],
         [[F(1), F(0)], [F(0), F(0)]], [F(-5), F(0)], [F(1), F(0)])
    q = d_move(N, 0, (F(0), F(1)), F(0))
    ok, cert = d_admit(N, 0, (F(0), F(1)), F(0), F(2))
    after_active = l1_maxz(row3_l1(q, 0), F(2)) > 0
    before_active = l1_maxz(row3_l1(N, 0), F(2)) > 0
    visj = d_vis_fail(N, q, 0, F(2))
    pts = grid_points(2, 9)
    mism = sum(1 for x in pts if f_eval(N, x) != f_eval(q, x))
    ok3, _, _ = e3_equal(N, q)
    rec_ = {"admitted": bool(ok), "after_box_active": bool(after_active),
            "before_box_active": bool(before_active),
            "vis_fail_reader": visj, "grid_mismatch": mism,
            "E3_2": bool(ok3)}
    if ok and after_active and before_active and visj is None and mism == 0 and ok3:
        _pass(name, "masked-active instance: ADMITTED, unit box-active in BOTH states (walls x=0 and y=0 cross the box), (V) clean, f ≡ 0 — tagged type (i) const-on-box/masked")
    else:
        _fail(name, f"ok={ok} active={after_active} vis={visj} mism={mism} E3={ok3}")
    BATT["T3'"] = rec_

def battery_TP4():
    """T4′ — the saturated-remix OUT-OF-FAMILY probe + the lemma (α)
    spot-check (bias/column-i compensation cannot absorb a direction
    change of a visible unit)."""
    name = "T4'"
    rec_ = {}
    N = ([[F(1), F(0)], [F(1), F(1)]], [F(3), F(7)],
         [[F(1), F(1)], [F(0), F(0)]], [F(0), F(0)], [F(1), F(0)])
    # saturations on [−2,2]²: z0 = x+3 ∈ [1,7]; z1 = x+y+7 ∈ [3,11];
    # pre0 = 2x+y+10 ∈ [4,18] — everything affine on the box, f = 2x+y+10.
    # (a) the PURE move: REJECTED with a constructive mismatch.
    #     (CORRECTION, recorded as dated layer L-A in report.md BEFORE
    #     the full run: the skeleton §6 T4' hand value f_old(2,2)=18 was
    #     an arithmetic slip — 2·2+2+10 = 16; the machine value 16 is
    #     correct and the mismatch conclusion (16 ≠ 25) is unchanged.)
    q = d_move(N, 0, (F(2), F(1)), F(8))   # z' = 2x+y+8 ∈ [2,16] > 0
    ok, cert = d_admit(N, 0, (F(2), F(1)), F(8), F(2))
    m22 = (f_eval(N, (F(2), F(2))), f_eval(q, (F(2), F(2))))
    visold = vis_nonempty(N, 0, 0, F(2))
    rec_["pure"] = {"admitted": bool(ok),
                    "mismatch_(2,2)": [str(m22[0]), str(m22[1])],
                    "vis_old_nonempty": bool(visold)}
    # (b) the designed COMPENSATED variant (out-of-family record): the
    # other unit's column re-mix absorbs the change ON THE BOX ONLY.
    qc = pc(q); qc[2][0] = [F(1), F(0)]; qc[3][0] = F(2)
    feqc, nv = e3_equal_box(N, qc, F(2))
    feqc16, _ = e3_equal_box(N, qc, F(16))
    rec_["compensated_out_of_family"] = {
        "f_equal_box2": bool(feqc), "f_equal_box16": bool(feqc16),
        "note": "the saturated-remix stratum: direction change absorbed "
                "by the OTHER unit's column + bias, on the box only — "
                "OUTSIDE the frozen pure family (report.md §4(β)); the "
                "pure move on the same instance is REJECTED"}
    # (c) lemma (α) spot-check: bias + column-i compensation only.
    alpha_bad = []
    alpha_tried = 0
    for b2v in (F(-2), F(-1), F(0), F(1), F(2), F(3)):
        for c0 in (F(1), F(2), F(-1), F(1, 2)):
            h = pc(q)
            h[3][0] = b2v
            h[2][0][0] = c0
            alpha_tried += 1
            okc, _ = e3_equal_box(N, h, F(2))
            if okc:
                alpha_bad.append({"b2": str(b2v), "c0": str(c0)})
    rec_["lemma_alpha"] = {"tried": alpha_tried, "f_equal_found": alpha_bad}
    if ((not ok) and m22 == (F(16), F(25)) and visold and feqc
            and (not feqc16) and not alpha_bad):
        _pass(name, "saturated-remix probe: the PURE move REJECTED (mismatch (2,2): 16 ≠ 25 [corrected hand value, dated layer L-A]; visibility flagged) while the compensated variant is box-f-equal (off-box divergent) — the out-of-family boundary recorded; lemma (α): 0/24 bias+column-i compensations absorb it")
    else:
        _fail(name, f"ok={ok} m={m22} vis={visold} feqc={feqc} "
              f"feqc16={feqc16} alpha_bad={alpha_bad}")
    BATT["T4'"] = rec_

def battery_TP5():
    """T5′ — dead-row revival control: a dead unit revived into an
    off-box position (globally f-irrelevant before; masked after)."""
    name = "T5'"
    rec_ = {}
    N = ([[F(0), F(0)], [F(0), F(0)]], [F(-1), F(0)],
         [[F(1), F(0)], [F(0), F(0)]], [F(-5), F(0)], [F(1), F(0)])
    q = d_move(N, 0, (F(1), F(0)), F(-3))
    ok, cert = d_admit(N, 0, (F(1), F(0)), F(-3), F(2))
    gen = genuine_dir_change(N, 0, (F(1), F(0)))
    after_inactive = l1_maxz(row3_l1(q, 0), F(2)) <= 0
    pts = grid_points(2, 9)
    mism = sum(1 for x in pts if f_eval(N, x) != f_eval(q, x))
    ok3, _, _ = e3_equal(N, q)
    visj = d_vis_fail(N, q, 0, F(2))
    rec_ = {"admitted": bool(ok), "genuine_revival": bool(gen),
            "after_box_inactive": bool(after_inactive),
            "grid_mismatch": mism, "E3_2": bool(ok3),
            "vis_fail_reader": visj}
    if ok and gen and after_inactive and mism == 0 and ok3 and visj is None:
        _pass(name, "dead-row revival into an off-box kill position: ADMITTED (unit globally f-irrelevant before, masked after), tagged revival")
    else:
        _fail(name, f"ok={ok} gen={gen} inactive={after_inactive} "
              f"mism={mism} E3={ok3} vis={visj}")
    BATT["T5'"] = rec_

def battery_TP6():
    """T6′ — the (D) designed family (type iii): identical live readers
    with cancelling outw; the D-move is per-reader REJECTED yet f is
    exactly preserved on the box (cross-reader sum cancellation)."""
    name = "T6'"
    rec_ = {}
    N = ([[F(1), F(0)], [F(0), F(0)]], [F(0), F(0)],
         [[F(1), F(0)], [F(1), F(0)]], [F(1), F(1)], [F(1), F(-1)])
    q = d_move(N, 0, (F(0), F(1)), F(0))
    ok, cert = d_admit(N, 0, (F(0), F(1)), F(0), F(2))
    g0 = (g_eval(N, 0, (F(1), F(-1))), g_eval(q, 0, (F(1), F(-1))))
    feq, _ = e3_equal_box(N, q, F(2))
    rec_ = {"admitted": bool(ok),
            "violated_readers": [j for j, r in cert["readers"].items()
                                 if not r["equal"]],
            "g0_at_(1,-1)": [str(g0[0]), str(g0[1])],
            "f_equal_box": bool(feq)}
    if (not ok) and g0 == (F(2), F(1)) and feq:
        _pass(name, "(D) DECOUPLING COUNTEREXAMPLE machine-verified — per-reader REJECTED (reader 0 at (1,−1): g=2 vs g′=1) yet f ≡ 0 exactly on the box (identical readers, cancelling outw (1,−1)) — recorded, never silenced (type iii)")
    else:
        _fail(name, f"ok={ok} g0={g0} feq={feq}")
    BATT["T6'"] = rec_

# ======================================================================
# NEW λ128 PHASE B5 — THE FORMAL M-FAMILY BATTERIES T1″–T6″ (§6 frozen;
# POSITIVE CONTROL FIRST).  The λ123 battery pattern (BATT/_pass/_fail,
# records into the results structure the census phase will emit)
# carried over; every battery's nets are HAND-FROZEN LITERALS from the
# skeleton's §6 designs (no profile.build_params() call anywhere in
# scratch mode — the SINGLE-CALL rule respected by not calling it at
# all), and every §6 'hand-solved at implementation time' declaration
# (T3″, T6″) is DISCHARGED HERE: the hand analysis is recorded FIRST
# (in the battery docstring, before the machinery run), the machinery
# then decides, BOTH are recorded, and a disagreement is a LOUD
# battery FAIL — a real finding, never silenced (§6/§8 discipline).
# ======================================================================

BATTM = {}

def _mpass(name, msg):
    print(f"  M-BATTERY {name}: PASS — {msg}", flush=True)

def _mfail(name, msg):
    print(f"  M-BATTERY {name}: FAIL — {msg}", flush=True)
    BATTM.setdefault("FAILS", []).append(f"{name}: {msg}")


def _u_reader_eval(p, j, x, y):
    """E1-style OWN evaluator for the reader pre-composition
    u_j(x,y) = Σ_m W2[j][m]·σ(z_m(x,y)) + b2[j] (exact Fractions) —
    the battery belt-and-braces INDEPENDENT of the Θ_j/arrangement
    machinery (fresh-point evaluation, the λ78 E1 pattern)."""
    W1, b1, W2, b2, outw = p
    u = F(b2[j])
    for m in range(2):
        z = W1[m][0] * x + W1[m][1] * y + b1[m]
        u += W2[j][m] * sigma(z)
    return u


def battery_TM1():
    """T1″ — THE POSITIVE CONTROL (§6 frozen, hand-verified in the
    skeleton BEFORE any machinery ran; every value below is the §6
    text, copied not re-derived): the saturated-remix instance —
    λ123's T4′ designed probe, admitted exactly as designed.

    N := W1 = [[1,0],[1,1]], b1 = [3,7], W2 = [[1,1],[0,0]], b2 =
    [0,0], outw = [1,0]; B = [−2,2]².  Both L1 units and the live
    reader everywhere-active on B (z = x+3 ∈ [1,7]; w = x+y+7 ∈
    [3,11]; u_0 = 2x+y+10 ∈ [4,18]) — f = 2x+y+10 on B, the unit
    VISIBLE (λ123's hard case).  The compensated move M(0; (2,1), 8;
    θ_0 = (1,0,2)) — the direction change D(0; (2,1), 8) plus the
    compensation W2[0] → (1,0), b2[0] → 2, λ123's T4′(b) record:
    z′ = 2x+y+8 ∈ [2,16] > 0 on B; u′_0 = z′+2 = 2x+y+10 = f_old on
    B — f preserved EXACTLY.

    §6 FROZEN ASSERTIONS (not weakened): the machinery must ADMIT it;
    solve the compensation θ_0 = (1,0,2) via Θ_0 (the §6 text says the
    L-SAT linear solve's solution set is '1-dimensional, (1,0,2)
    among the witnesses' — the B2 machine found Θ_0 = {(1,0,2)}
    UNIQUE, free_dim 0: recorded as the §6 design-time slip; the pass
    condition is the §6 requirement itself — θ_0 = (1,0,2) is solved
    via Θ_0 and admitted, uniqueness recorded alongside); tag it
    SATURATED-REMIX with KVis_old(j) = KVis_new(j) = ∅; and the PURE
    move D(0; (2,1), 8) alone must still REJECT with the constructive
    mismatch at (2,2): f_old = 16, f_new = 25 (λ123 L-A.3's corrected
    values)."""
    name = 'T1"'
    N = ([[F(1), F(0)], [F(1), F(1)]], [F(3), F(7)],
         [[F(1), F(1)], [F(0), F(0)]], [F(0), F(0)], [F(1), F(0)])
    Mt = F(2)
    # the §7 full admission: per-reader Θ_j + canonical witness + ADM-M
    admitted, q, theta, cert = m_admit_candidate(
        N, 0, (F(2), F(1)), F(8), Mt)
    wit_canon = theta[0] if theta else None
    route = cert["readers_theta"]["0"].get("route")
    # the Θ_0 solve (B2): feasible with the witness (1,0,2)
    feas, wit_abs, cert_abs = theta_j_absorb(
        N, 0, (F(2), F(1)), F(8), 0, Mt)
    # the DESIGNED θ_0 = (1,0,2) re-checked by the INDEPENDENT λ123
    # reader path (E3-style equality) — it must absorb reader 0 alone
    q_des = m_move(N, 0, (F(2), F(1)), F(8), {0: (F(1), F(0), F(2))})
    ok_des, _, _ = d_admit_reader(N, q_des, 0, Mt)
    # the L-SAT remix solve: the span witness candidate (1,0,2)
    satok, csat = sat_stratum(N, 0, (F(2), F(1)), F(8), 0, Mt)
    # the (KV)/(KV′) records + the stratum tag
    vo, _ = kvis_old(N, 0, (F(2), F(1)), F(8), 0, Mt)
    vn, _ = kvis_new(N, 0, (F(2), F(1)), F(8), (F(1), F(0), F(2)), 0, Mt)
    tag, _ = m_stratum_tag(N, 0, (F(2), F(1)), F(8),
                           {0: (F(1), F(0), F(2))}, Mt)
    # λ123's (V)-classifier: the unit CONTRIBUTION-visible while
    # kink-INVISIBLE — §6's 'direction-essential dissolves into
    # kink-essential' exhibit
    vis = vis_nonempty(N, 0, 0, Mt)
    # f preserved EXACTLY: E1 own-evaluator grid + E3 arrangement
    pts = grid_points(2, 9)
    mism = sum(1 for x in pts if f_eval(N, x) != f_eval(q, x))
    ok3, _, _ = e3_equal(N, q)
    # the PURE move D(0; (2,1), 8) alone: REJECT + the frozen mismatch
    okd, _ = d_admit(N, 0, (F(2), F(1)), F(8), Mt)
    m22 = (f_eval(N, (F(2), F(2))),
           f_eval(m_move(N, 0, (F(2), F(1)), F(8)), (F(2), F(2))))
    rec_ = {"admitted": bool(admitted),
            "canonical_witness": None if wit_canon is None
            else [str(x) for x in wit_canon], "route": route,
            "theta0_feasible_B2": bool(feas),
            "theta0_witness_B2": None if wit_abs is None
            else [str(x) for x in wit_abs],
            "theta0_free_dim": cert_abs.get("free_dim"),
            "designed_theta_recheck_independent": bool(ok_des),
            "sat_clean": bool(satok),
            "sat_premises": csat["premises"],
            "span_ok": csat["span_z_in_span_zp_w_1"],
            "remix_witness_candidate": csat.get("remix_witness_candidate"),
            "kvis_old": vo, "kvis_new": vn, "stratum_tag": tag,
            "V_classifier_contribution_visible": bool(vis),
            "grid_mismatch_9x9": mism, "E3_2": bool(ok3),
            "pure_d_admitted": bool(okd),
            "pure_mismatch_(2,2)": [str(m22[0]), str(m22[1])]}
    if (admitted and wit_canon == (F(1), F(0), F(2))
            and feas and wit_abs == (F(1), F(0), F(2)) and ok_des
            and satok and all(csat["premises"].values())
            and csat["span_z_in_span_zp_w_1"]
            and csat.get("remix_witness_candidate") == ["1", "0", "2"]
            and vo == "kink-invisible"
            and vn == "kink-invisible-new-wall"
            and tag == "SATURATED-REMIX" and vis
            and mism == 0 and ok3 and (not okd) and m22 == (F(16), F(25))):
        _mpass(name, "saturated-remix positive control: M(0; (2,1), 8; θ_0=(1,0,2)) ADMITTED, θ_0 = (1,0,2) solved via Θ_0 (B2 free_dim 0 — the §6 '1-dimensional' slip recorded), tagged SATURATED-REMIX with KVis_old = KVis_new = ∅, f preserved exactly (grid 0/81 + E3), the unit (V)-visible yet kink-invisible, and the PURE move still REJECTS with the frozen (2,2) mismatch f_old=16 vs f_new=25 — the hand-verified control reproduces")
    else:
        _mfail(name, f"admitted={admitted} wit={wit_canon} feas={feas} "
              f"witabs={wit_abs} okdes={ok_des} sat={satok} "
              f"prem={csat['premises']} remix="
              f"{csat.get('remix_witness_candidate')} vo={vo} vn={vn} "
              f"tag={tag} vis={vis} mism={mism} E3={ok3} okd={okd} "
              f"m22={m22}")
    BATTM[name] = rec_


def battery_TM2():
    """T2″ — the KINK-visibility necessity control (§6 frozen: 'a
    kink-visible non-pure reader must be UNABSORBABLE,
    constructively').  N := W1 = [[1,0],[0,1]], b1 = [0,0], W2 =
    [[1,1],[0,0]], b2 = [1,0], outw = [1,0]; B = [−2,2]².  Reader 0:
    u_0 = σ(z_0) + σ(z_1) + 1, residual R = σ(y) + 1 ≢ 0 — NON-PURE
    (β_j = 1 ≠ 0); KVis_old(0) ⊇ {x = 0} ∩ int(B) (u_0(0,y) = σ(y) + 1
    ≥ 1 > 0 ✓).  The direction change D(0; (0,1), 0).  §6 FROZEN
    ASSERTIONS: the machinery must find Θ_0 = ∅ (UNABSORBABLE for
    EVERY θ_0) with the L-KV certificate (a generic rational point of
    KVis_old, e.g. (0, 1/2) — the machine's own declared witness
    choice is recorded, each witness belt-and-braces re-checked ON the
    wall, strictly interior, and LIVE by the own evaluator); and a
    declared brute-force rational θ_0-scan (declared set: c′, d′, β′ ∈
    {−2,−1,−1/2,0,1/2,1,2}³, 343 candidates × E3-box equality via the
    INDEPENDENT λ123 reader path) must find NO absorbing θ_0 — the
    necessity-side corroboration."""
    name = 'T2"'
    N = ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)],
         [[F(1), F(1)], [F(0), F(0)]], [F(1), F(0)], [F(1), F(0)])
    Mt = F(2)
    vo, co = kvis_old(N, 0, (F(0), F(1)), F(0), 0, Mt)
    # independent belt-and-braces: every machine witness is ON the
    # old wall {x = 0}, strictly inside the box, and the reader is
    # LIVE there (u_0(0,y) = σ(y) + 1 ≥ 1 > 0 — the §6 hand fact,
    # re-evaluated by the own evaluator), and the segment is non-pure
    wit_ok = []
    for s in co["segments"]:
        wx, wy = F(s["witness"][0]), F(s["witness"][1])
        u_at = _u_reader_eval(N, 0, wx, wy)
        wit_ok.append(bool(wx == 0 and abs(wx) < Mt and abs(wy) < Mt
                           and u_at > 0 and not s["pure"]))
    # the Θ_0 decision: INFEASIBLE with the exact certificate
    feas, _, cert_abs = theta_j_absorb(N, 0, (F(0), F(1)), F(0), 0, Mt)
    # the declared brute-force rational θ_0-scan: 343 candidates
    SCAN = [F(-2), F(-1), F(-1, 2), F(0), F(1, 2), F(1), F(2)]
    scan_absorbing = []
    n_scan = 0
    for cp in SCAN:
        for dp in SCAN:
            for b2_ in SCAN:
                n_scan += 1
                q = m_move(N, 0, (F(0), F(1)), F(0), {0: (cp, dp, b2_)})
                okr, _, _ = d_admit_reader(N, q, 0, Mt)
                if okr:
                    scan_absorbing.append([str(cp), str(dp), str(b2_)])
    rec_ = {"kvis_old": vo, "n_segments": co["n_segments"],
            "witnesses": [s["witness"] for s in co["segments"]],
            "witness_belt_braces": wit_ok,
            "theta0_feasible_B2": bool(feas),
            "infeasibility": cert_abs.get("infeasibility"),
            "scan_candidates": n_scan,
            "scan_absorbing": scan_absorbing}
    if (vo == "kink-visible-non-pure" and co["n_segments"] >= 1
            and all(wit_ok) and (not feas)
            and cert_abs.get("infeasibility", {}).get("kind")
                == "equality_contradiction"
            and n_scan == 343 and not scan_absorbing):
        _mpass(name, "kink-visibility necessity: the non-pure live wall segments (machine witnesses re-checked live/on-wall) force Θ_0 = ∅ (equality_contradiction certificate) and the declared 343-candidate brute θ_0-scan finds NO absorbing θ_0 — L-KV's obstruction machine-verified")
    else:
        _mfail(name, f"vo={vo} nseg={co['n_segments']} witok={wit_ok} "
              f"feas={feas} infeas={cert_abs.get('infeasibility')} "
              f"scan={n_scan} absorbing={scan_absorbing}")
    BATTM[name] = rec_


def battery_TM3():
    """T3″ — the PURE-reader re-kinking control (§6 frozen, WITH the
    §6 'hand-solved at implementation time and frozen in the smoke
    gate BEFORE the official run' declaration DISCHARGED HERE — the
    hand analysis recorded FIRST, the machinery decides, both
    recorded; the battery PASSES iff they are CONSISTENT, both
    outcomes being §6-corroboration per the frozen text):

    HAND ANALYSIS FIRST (the declared design: W1 = [[1,0],[0,1]],
    b1 = [0,0], W2 = [[1,0],[0,0]], b2 = [0,0], outw = [1,0]:
    reader 0 = σ(σ(x)) = σ(x) — PURE (reads only unit i, β_j = 0,
    d_j = 0), kink at {x = 0}; the move D(0; (1,1), 1): z′ = x+y+1,
    w = y crossing the box): Θ_0 = ∅ — UNABSORBABLE, by TWO
    independent cell contradictions:
      (a) the cell {x > 0, y ≥ 0} (old z > 0, new z′ > 0, w > 0)
          forces (K) P = c′(x+y+1) + d′y + β′ = x, i.e.
          (c′, d′, β′) = (1, −1, −1); the cell {x > 0, y < 0, z′ > 0}
          (w dead there) forces (K) P = c′(x+y+1) + β′ = x, i.e.
          c′ = 1 (x-coefficient) AND c′ = 0 (y-coefficient) —
          CONTRADICTORY with (a);
      (b) the corner cell {0 < x < 1, −2 ≤ y < −x−1} (nonempty, e.g.
          (1/2, −2): z′ = −1/2 < 0, w = −2 < 0 — BOTH new sources
          dead) has u′ ≡ β′ constant while g = σ(x) = x varies — no
          θ_0 can absorb it.
    The §6 local expectation ('Expected FEASIBLE via mask-on-old-
    wall: P must equal λx in the local state near generic points of
    {x = 0}') holds ONLY locally near {x = 0, y > 0} (P = x via
    (1,−1,−1) there); the GLOBAL Θ_0 cell system is the authority and
    kills it — the §6 parenthetical expectation is recorded as the
    design-time slip (like T1″'s '1-dimensional'), the machinery's
    decision recorded alongside.

    AUXILIARY (a) — the §6 FIRST design (the locally-dead degeneracy
    of §4, kept as a designed probe per the §6 text): W1 =
    [[1,0],[0,1]], b1 = [0,−5], W2 = [[1,1],[0,0]], b2 = [0,0],
    outw = [1,0] — reader u_0 = σ(x) + σ(y−5) = σ(x) on B (the other
    unit box-DEAD); the move D(0; (1,1), 0).  HAND: Θ_0 = ∅ — the
    cell {x > 0, x+y > 0} forces (K) c′(x+y) + β′ = x (c′ = 1
    x-coefficient, c′ = 0 y-coefficient — contradiction) AND the
    dead corner {x > 0, x+y < 0} (nonempty, e.g. (1/2, −2)) has
    u′ ≡ β′ vs g = x — §4's span degeneracy (span{z′, 1} ∌ z with w
    locally dead) machine-exhibited.  The pure-reader mask-kink
    stratum (§4's refinement) is recognized by the auxiliary
    pure_rekink_candidate flag in BOTH probes — and BOTH fail
    absorption: the pure-reader premise alone does NOT make Θ_j
    feasible; Θ_j decides (recorded, the honest reading of §4)."""
    name = 'T3"'
    Mt = F(2)
    # (main) the declared T3″ design
    N = ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)],
         [[F(1), F(0)], [F(0), F(0)]], [F(0), F(0)], [F(1), F(0)])
    feas, _, cert_abs = theta_j_absorb(N, 0, (F(1), F(1)), F(1), 0, Mt)
    vo, co = kvis_old(N, 0, (F(1), F(1)), F(1), 0, Mt)
    tag, _ = m_stratum_tag(N, 0, (F(1), F(1)), F(1), None, Mt)
    # the corner-cell hand certificate point, re-evaluated by the own
    # evaluator: at (1/2, −2) both NEW sources are dead while g > 0
    xc, yc = F(1, 2), F(-2)
    corner = {"point": [str(xc), str(yc)],
              "zp_at": str(xc + yc + 1),
              "g_old_at": str(g_eval(N, 0, (xc, yc)))}
    # (aux a) the §4 locally-dead first design
    Na = ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(-5)],
          [[F(1), F(1)], [F(0), F(0)]], [F(0), F(0)], [F(1), F(0)])
    feas_a, _, cert_a = theta_j_absorb(Na, 0, (F(1), F(1)), F(0), 0, Mt)
    vo_a, co_a = kvis_old(Na, 0, (F(1), F(1)), F(0), 0, Mt)
    rec_ = {"hand_analysis": "Theta_0 = EMPTY (both designs) — the "
            "cell contradictions (a)/(b) recorded in the docstring "
            "BEFORE the machinery run; the section-6 'Expected "
            "FEASIBLE' local expectation recorded as the design-time "
            "slip",
            "theta0_feasible": bool(feas),
            "infeasibility": cert_abs.get("infeasibility"),
            "kvis_old": vo,
            "pure_rekink_candidate": co["pure_rekink_candidate"],
            "pure_rekink_detail": co.get("pure_rekink_detail"),
            "stratum_tag_recorded": tag,
            "corner_hand_point": corner,
            "aux_locally_dead": {
                "theta0_feasible": bool(feas_a),
                "infeasibility": cert_a.get("infeasibility"),
                "kvis_old": vo_a,
                "pure_rekink_candidate":
                    co_a["pure_rekink_candidate"]}}
    if ((not feas)
            and cert_abs.get("infeasibility", {}).get("kind")
                == "equality_contradiction"
            and vo == "kink-invisible"
            and co["pure_rekink_candidate"]
            and corner["zp_at"] == str(F(-1, 2))
            and corner["g_old_at"] == str(F(1, 2))
            and (not feas_a)
            and cert_a.get("infeasibility", {}).get("kind")
                == "equality_contradiction"):
        _mpass(name, "pure-reader re-kinking control: the hand analysis (Θ_0 = ∅, recorded first — the (a) y-coefficient contradiction across the {y=0}-split cells plus the (b) dead-corner cell (1/2,−2)) is CONFIRMED by the machinery: both the declared design and the §4 locally-dead first design are UNABSORBABLE with equality_contradiction certificates, the pure-reader mask-kink stratum flagged (pure_rekink_candidate) yet Θ_j decides infeasible — the §6 'Expected FEASIBLE' local expectation recorded as the design-time slip, both outcomes corroborating C-M per the frozen declaration")
    else:
        _mfail(name, f"feas={feas} infeas={cert_abs.get('infeasibility')} "
              f"vo={vo} prc={co['pure_rekink_candidate']} "
              f"corner={corner} feas_a={feas_a} "
              f"infeas_a={cert_a.get('infeasibility')} "
              f"vo_a={vo_a} prc_a={co_a['pure_rekink_candidate']}")
    BATTM[name] = rec_


def battery_TM4():
    """T4″ — lemma-(α′) spot-check (§6 frozen: 'bounded compensation
    cannot escape KINK-visibility'), the two declared designed probes:

    (i) the saturated-remix net of T1″ with the reader NOT saturated
        (b2[0] = −20: masked reader): the direction change must be
        absorbed TRIVIALLY (masked stratum) for every a′ —
        corroboration that masking also absorbs.  DECLARED
        ENUMERATION (recorded): a′ over the §6 stream battery's four
        target directions {(1,0),(0,1),(1,1),(1,−1)} minus
        non-genuine (skipped, counted — the stream convention; (1,0)
        is non-genuine here: unit 0's row is (1,0)), b′ over the
        stream battery's declared bias set {b+1, b−1, b+2, −(M+1)}
        with b = b1[0] = 3, at the T1″ net's declared box M = 2 ONLY
        (at M = 4 the reader is NOT masked — max u_0 = 7 + 15 − 20 =
        2 > 0 — so the 'masked stratum' premise fails there and
        M = 4 is OUT of this probe's declared scope, recorded).
        Per instance: Θ_0 FEASIBLE with the g_j ≡ 0-on-B record (the
        masked-reader stratum), the full move ADMITTED
        (m_admit_candidate: canonical witness + ADM-M), f EXACTLY
        preserved (E1 9×9 grid), and the B3 stratum tag —
        hand-derived per the tagger's declared precedence: OFF-BOX-
        KILL where the after-state unit is box-inactive (max z′ ≤ 0
        on B — exactly a′ = (0,1), b′ = −(M+1) = −3 here), MASKED
        otherwise.

    (ii) the T2″ net with β′-only compensation allowed (c′ = c,
        d′ = d fixed): must remain unabsorbable — a designed
        sub-family scan, 7 β′ values (the §6 declared set), each
        candidate θ_0 = (c_j, d_j, β′) = (1, 1, β′) checked by the
        INDEPENDENT λ123 reader path; all 7 must FAIL (β′-only
        compensation cannot escape the kink-visibility obstruction —
        the T2″ record coheres)."""
    name = 'T4"'
    Mt = F(2)
    # (i) the masked-reader remix net
    Ni = ([[F(1), F(0)], [F(1), F(1)]], [F(3), F(7)],
          [[F(1), F(1)], [F(0), F(0)]], [F(-20), F(0)], [F(1), F(0)])
    DIRS = [(F(1), F(0)), (F(0), F(1)), (F(1), F(1)), (F(1), F(-1))]
    b = Ni[1][0]
    inst = []
    n_skip = 0
    all_ok_i = True
    for ap in DIRS:
        if not genuine_dir_change(Ni, 0, ap):
            n_skip += 1                      # skipped, counted
            continue
        for bp in (b + 1, b - 1, b + 2, -(Mt + 1)):
            feas, _, crec = theta_j_absorb(Ni, 0, ap, bp, 0, Mt)
            admitted, q, theta, ccert = m_admit_candidate(
                Ni, 0, ap, bp, Mt)
            tag, _ = m_stratum_tag(Ni, 0, ap, bp, theta, Mt)
            mism = sum(1 for x in grid_points(2, 9)
                       if f_eval(Ni, x) != f_eval(q, x))
            exp_tag = ("OFF-BOX-KILL"
                       if l1_maxz((ap[0], ap[1], bp), Mt) <= 0
                       else "MASKED")
            okk = bool(feas and crec["g_j_zero_on_box"] and admitted
                       and mism == 0 and tag == exp_tag)
            all_ok_i = all_ok_i and okk
            inst.append({"ap": [str(ap[0]), str(ap[1])],
                         "bp": str(bp),
                         "route": ccert["readers_theta"]["0"].get("route"),
                         "absorbed": bool(feas),
                         "g_j_zero_on_box": crec["g_j_zero_on_box"],
                         "admitted": bool(admitted),
                         "grid_mismatch": mism, "tag": tag,
                         "expected_tag": exp_tag, "ok": okk})
    # (ii) the β′-only sub-family on the T2″ net
    Nii = ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)],
           [[F(1), F(1)], [F(0), F(0)]], [F(1), F(0)], [F(1), F(0)])
    SCAN = [F(-2), F(-1), F(-1, 2), F(0), F(1, 2), F(1), F(2)]
    c_j, d_j = Nii[2][0][0], Nii[2][0][1]
    beta_absorbing = []
    for b2_ in SCAN:
        q = m_move(Nii, 0, (F(0), F(1)), F(0), {0: (c_j, d_j, b2_)})
        okr, _, _ = d_admit_reader(Nii, q, 0, Mt)
        if okr:
            beta_absorbing.append(str(b2_))
    rec_ = {"masked_scan": {"n_skipped_nongenuine": n_skip,
                           "n_instances": len(inst),
                           "all_ok": bool(all_ok_i),
                           "instances": inst},
            "beta_only_scan": {"n_candidates": len(SCAN),
                               "absorbing": beta_absorbing}}
    if (all_ok_i and n_skip == 1 and len(inst) == 12
            and not beta_absorbing):
        _mpass(name, "lemma-(α′) spot-check: all 12 masked-reader instances (3 genuine a′ × 4 declared b′, M = 2; (1,0) skipped as non-genuine, counted) ABSORBED + ADMITTED with g_j ≡ 0 on B, f exactly preserved, tags as hand-derived (MASKED; OFF-BOX-KILL at a′=(0,1), b′=−3) — masking absorbs; and all 7 β′-only candidates on the T2″ net FAIL — bounded c′/d′-fixed compensation cannot escape the kink-visibility obstruction")
    else:
        bad = [i for i in inst if not i["ok"]]
        _mfail(name, f"all_ok_i={all_ok_i} nskip={n_skip} "
              f"n={len(inst)} bad={bad} "
              f"beta_absorbing={beta_absorbing}")
    BATTM[name] = rec_


def battery_TM5():
    """T5″ — dead-row revival control (§6 frozen): 'W1[0] = (0,0),
    b1[0] = −1; M(0; (1,0), −3; θ = identity) to an off-box position
    with a masked reader must ADMIT (revival-kill, tagged; the λ123
    T5′ analog).'  The λ123 T5′ net carried over VERBATIM (the
    analog's own designed instance): N := W1 = [[0,0],[0,0]], b1 =
    [−1,0], W2 = [[1,0],[0,0]], b2 = [−5,0], outw = [1,0] — unit 0 a
    DEAD row with bias −1, reader 0 masked (u_0 = σ(0) + 0 − 5 =
    −5 < 0 on B); the M-move M(0; (1,0), −3; θ = identity) revives
    the unit into z′ = x − 3 ≤ −1 < 0 on B (an off-box KILL position).
    Assertions: ADMITTED with θ = identity (the canon ladder's
    identity route); genuine revival; after-state box-inactive;
    tagged REVIVAL; f preserved EXACTLY (E1 grid + E3); and the
    identity compensation byte-equal to the pure D-move (θ =
    identity ⟹ M ≡ D)."""
    name = 'T5"'
    N = ([[F(0), F(0)], [F(0), F(0)]], [F(-1), F(0)],
         [[F(1), F(0)], [F(0), F(0)]], [F(-5), F(0)], [F(1), F(0)])
    Mt = F(2)
    admitted, q, theta, cert = m_admit_candidate(
        N, 0, (F(1), F(0)), F(-3), Mt)
    wit = theta[0] if theta else None
    route = cert["readers_theta"]["0"].get("route")
    gen = genuine_dir_change(N, 0, (F(1), F(0)))
    after_inactive = l1_maxz(row3_l1(q, 0), Mt) <= 0
    tag, _ = m_stratum_tag(N, 0, (F(1), F(0)), F(-3), theta, Mt)
    pts = grid_points(2, 9)
    mism = sum(1 for x in pts if f_eval(N, x) != f_eval(q, x))
    ok3, _, _ = e3_equal(N, q)
    qd = d_move(N, 0, (F(1), F(0)), F(-3))
    id_is_d = ser(q) == ser(qd)
    rec_ = {"admitted": bool(admitted),
            "witness": None if wit is None else [str(x) for x in wit],
            "route": route, "genuine_revival": bool(gen),
            "after_box_inactive": bool(after_inactive),
            "stratum_tag": tag, "grid_mismatch": mism,
            "E3_2": bool(ok3), "identity_equals_d_move": bool(id_is_d)}
    if (admitted and wit == (F(1), F(0), F(-5)) and route == "identity"
            and gen and after_inactive and tag == "REVIVAL"
            and mism == 0 and ok3 and id_is_d):
        _mpass(name, "dead-row revival: M(0; (1,0), −3; θ = identity) on the masked-reader net ADMITTED via the identity route, genuine revival into an off-box kill position (z′ = x−3 ≤ −1 < 0 on B), tagged REVIVAL, f preserved exactly (grid 0/81 + E3), identity compensation byte-equal to the pure D-move — the λ123 T5′ analog reproduces")
    else:
        _mfail(name, f"admitted={admitted} wit={wit} route={route} "
              f"gen={gen} inactive={after_inactive} tag={tag} "
              f"mism={mism} E3={ok3} idd={id_is_d}")
    BATTM[name] = rec_


def battery_TM6():
    """T6″ — the (D) designed family (type iii) (§6 frozen, WITH the
    'designed at implementation' declaration DISCHARGED HERE — hand
    analysis recorded FIRST, machinery decides, both recorded):

    The λ117 T6 net: W1 = [[1,0],[0,0]], b1 = [0,0], W2 = [[1,0],
    [1,0]], b2 = [1,1], outw = [1,−1] (f ≡ 0 — identical live readers
    with cancelling outw).  The direction change D(0; (0,1), 0).
    HAND ANALYSIS: reader j: u_j = σ(x) + 1 (unit 1 is the zero row,
    w ≡ 0, so σ(w) = 0) — g_j = σ(x)+1 is x-DEPENDENT; after the move
    both new sources are y-dependent only (z′ = y, w ≡ 0), so u′_j =
    c′σ(y) + β′ is x-FREE and Θ_j = ∅ for BOTH readers (the (K)
    equality on the cell {x > 0, y > 0} is the row (0,0,0 | 1):
    P_s has no x-coefficient, A_C = x+1 does).  The §6 parenthetical
    'expected per-reader absorption FEASIBLE (identical readers:
    each absorbs via its own θ_j)' is recorded as the design-time
    slip — no θ_j can recreate x-dependence from y-only sources; the
    (D) structure is exactly what this net exhibits: the JOINT
    compensation θ_0 = θ_1 = identity preserves f ≡ 0 (identical
    readers stay identical — cross-reader cancellation THROUGH
    compensation) while every reader is individually UNABSORBABLE.
    §6 FROZEN DECLARATION: 'a machine-verified instance where Θ_0 =
    Θ_1 = ∅ yet a joint θ preserves f on B exists, recorded never
    silenced' — satisfied by THIS net.  Assertions: Θ_0 = Θ_1 = ∅
    (machine, exact certificates); the identity-compensated move
    f-equal on B (E3 + E1 grid); adm_m per-reader REJECTED yet
    d_case (f preserved) — the (D) counterexample machine-verified,
    recorded never silenced; the constructive reader-0 mismatch at
    (1,−1): g = 2 vs g′ = 1 (the λ123 T6′ record values).

    The §6 ALTERNATE designed probe (mirrored readers): W2 =
    [[1,0],[−1,0]], b2 = [1,1], outw = [1,−1].  HAND: Θ_0 = Θ_1 = ∅
    (reader 0 = σ(x)+1, reader 1 = σ(1−σ(x)) — both x-dependent, the
    new sources x-free); and NO joint θ exists EITHER (f is
    x-dependent — f(1,−1) = 2, f(−1,−1) = 0 — while every
    compensated f′ is x-free), so the attempted mirrored design does
    NOT exhibit the (D) structure: recorded honestly per the §6
    frozen fallback ('if the designed net does not exhibit it, the
    attempted design is recorded and the (D) scan relies on the
    stream battery + the λ117 designed family carried over') — the
    (D) witness is the identical-reader net above."""
    name = 'T6"'
    Mt = F(2)
    # part 1 — the λ117 T6 net (identical readers): the (D) witness
    N = ([[F(1), F(0)], [F(0), F(0)]], [F(0), F(0)],
         [[F(1), F(0)], [F(1), F(0)]], [F(1), F(1)], [F(1), F(-1)])
    th = {0: (F(1), F(0), F(1)), 1: (F(1), F(0), F(1))}
    feas0, _, c0 = theta_j_absorb(N, 0, (F(0), F(1)), F(0), 0, Mt)
    feas1, _, c1 = theta_j_absorb(N, 0, (F(0), F(1)), F(0), 1, Mt)
    q = m_move(N, 0, (F(0), F(1)), F(0), th)
    feq, nfv = e3_equal_box(N, q, Mt)
    mism = sum(1 for x in grid_points(2, 9)
               if f_eval(N, x) != f_eval(q, x))
    ok, cert = adm_m(N, q, 0, Mt)
    g0 = (g_eval(N, 0, (F(1), F(-1))), g_eval(q, 0, (F(1), F(-1))))
    # part 2 — the attempted mirrored design (recorded honestly)
    Nb = ([[F(1), F(0)], [F(0), F(0)]], [F(0), F(0)],
          [[F(1), F(0)], [F(-1), F(0)]], [F(1), F(1)], [F(1), F(-1)])
    thb = {0: (F(1), F(0), F(1)), 1: (F(-1), F(0), F(1))}
    feas0b, _, c0b = theta_j_absorb(Nb, 0, (F(0), F(1)), F(0), 0, Mt)
    feas1b, _, c1b = theta_j_absorb(Nb, 0, (F(0), F(1)), F(0), 1, Mt)
    qb = m_move(Nb, 0, (F(0), F(1)), F(0), thb)
    feqb, _ = e3_equal_box(Nb, qb, Mt)
    f_pt = (f_eval(Nb, (F(1), F(-1))), f_eval(qb, (F(1), F(-1))))
    rec_ = {"identical_readers": {
                "theta0_feasible": bool(feas0),
                "theta0_infeasibility": c0.get("infeasibility"),
                "theta1_feasible": bool(feas1),
                "theta1_infeasibility": c1.get("infeasibility"),
                "joint_identity_f_equal_box": bool(feq),
                "f_check_vertices": nfv,
                "grid_mismatch_9x9": mism,
                "adm_m_admitted": bool(ok),
                "adm_m_f_equal_box": cert["f_equal_box"],
                "adm_m_d_case": bool(cert.get("d_case")),
                "violated_readers": [j for j, r
                                     in cert["readers"].items()
                                     if not r["equal"]],
                "g0_at_(1,-1)": [str(g0[0]), str(g0[1])]},
            "mirrored_attempt": {
                "theta0_feasible": bool(feas0b),
                "theta1_feasible": bool(feas1b),
                "joint_identity_f_equal_box": bool(feqb),
                "f_at_(1,-1)": [str(f_pt[0]), str(f_pt[1])],
                "exhibits_D": bool((not feas0b) and (not feas1b)
                                   and feqb)},
            "section6_slip_recorded": "the 'expected per-reader "
            "absorption FEASIBLE' parenthetical is a design-time "
            "slip — the hand analysis (recorded first) and the "
            "machinery agree: Θ_j = ∅ for both readers of both nets; "
            "the (D) witness is the identical-reader net (part 1)"}
    if ((not feas0) and (not feas1)
            and c0.get("infeasibility", {}).get("kind")
                == "equality_contradiction"
            and c1.get("infeasibility", {}).get("kind")
                == "equality_contradiction"
            and feq and mism == 0 and (not ok)
            and cert["f_equal_box"] and cert.get("d_case")
            and g0 == (F(2), F(1))
            and (not feas0b) and (not feas1b)
            and (not feqb) and f_pt == (F(2), F(0))):
        _mpass(name, "(D) designed family: the identical-reader net machine-verifies the §6 declaration — Θ_0 = Θ_1 = ∅ (equality_contradiction) YET the joint identity compensation preserves f ≡ 0 exactly (E3 + grid 0/81), adm_m per-reader REJECTED with d_case recorded never silenced (reader 0 at (1,−1): g=2 vs g′=1); the attempted mirrored design recorded honestly (Θ_∅∧Θ_∅ but NOT jointly f-equal: f(1,−1)=2 vs f′=0) — the (D) scan relies on the stream battery + the λ117 family carried over, per the frozen fallback")
    else:
        _mfail(name, f"f0={feas0} f1={feas1} feq={feq} mism={mism} "
              f"ok={ok} dcase={cert.get('d_case')} g0={g0} "
              f"f0b={feas0b} f1b={feas1b} feqb={feqb} fpt={f_pt}")
    BATTM[name] = rec_


def run_batteries_M():
    """§6's formal M-family batteries T1″–T6″ in the frozen order
    (POSITIVE CONTROL FIRST).  Each battery prints its outcome and
    records its full evidence into BATTM (the results structure the
    census phase will emit); a FAIL is LOUD and stays in
    BATTM['FAILS'] (the §6/§8 discipline: a failing battery is a
    real finding, decided at the census — never silenced).  Scratch
    mode:
      L128_SELFTEST=1 python3 audits/lambda128-maskline/maskline_census.py
    (the official census run folds this in when the M stream battery
    phase lands, per the phase plan)."""
    battery_TM1()
    battery_TM2()
    battery_TM3()
    battery_TM4()
    battery_TM5()
    battery_TM6()
    order = ['T1"', 'T2"', 'T3"', 'T4"', 'T5"', 'T6"']
    fails = BATTM.get("FAILS", [])
    summ = {nm: ("FAIL" if any(f.startswith(nm + ":") for f in fails)
                 else "PASS") for nm in order}
    BATTM["SUMMARY"] = summ
    print("λ128 M-BATTERIES T1″–T6″: " + json.dumps(summ), flush=True)
    print("λ128 M-BATTERIES: " + ("ALL PASS" if not fails else
          f"{len(fails)} FAIL(S) — see the FAIL records above"),
          flush=True)
    return BATTM

# ======================================================================
# NEW λ128 PHASE B6 — THE M STREAM BATTERY (§6 frozen stream-scale
# corroboration of C-M; the λ123 d_stream_battery pattern carried over,
# the skeleton's gate definitions copied VERBATIM, never weakened).
#
# DECLARED READINGS (this implementation's declared choices, recorded
# — the skeleton pins the gates, the enumeration is ours): the
# "declared canonical after-net family sample" for the E3 escalation
# of a dead M-candidate is the θ = identity member q_d = d_move(p,
# i, a′, b′) of the after-net family {m_move(p, i, a′, b′; θ)}_θ (the
# canonical point of the family, and exactly the λ123 necessity-scan
# net); the involution sample is every 97th ADMITTED instance and the
# E2 spot-sample every 25th (the λ123 numbers, recorded); the
# necessity-side corroboration is the λ117/λ123 arrangement-vertex
# mismatch scan (exact rational vertices, f−f′ affine per cell —
# complete) of the before-net vs the declared sample; the (D)
# detector is the skeleton's declared one VERBATIM (box-constant f
# AND all live readers unabsorbable), and an f-equal escalation
# OUTSIDE that detector is recorded in a separate loud anomaly class
# (cross-reader cancellation the declared detector does not
# classify — a real finding, never silenced).
# ======================================================================

STREAMM = {}

def m_stream_battery(params_all):
    """The C-M machine verification at stream scale (report.md §6,
    frozen): per frozen-stream net n ∈ [1, 2000] from the SINGLE
    build_params() call, each unit i, target directions a′ ∈
    {(1,0),(0,1),(1,1),(1,−1)} minus non-genuine (skipped, counted),
    biases b′ ∈ {b+1, b−1, b+2, −(M+1)}, boxes M ∈ {2,4}: ≤ 64
    instances/net.  Per instance: the Θ_j absorbability decision per
    outw-live reader (exact); when every reader absorbs, SOLVE a
    witness θ exactly, ADMIT the full move (ADM-M vertex check), tag
    the stratum (SATURATED-REMIX / PURE-RE-KINK / MASKED / VACUOUS /
    REVIVAL / OFF-BOX-KILL); when some reader does not absorb: the
    rejection record carries the certificate ((KV)-witness point +
    non-purity, or the exact infeasibility elimination record), and
    the instance is E3-escalated (exact f equality of before vs the
    DECLARED canonical after-net family sample — the θ = identity
    member, recorded above; the (D) detector = instances with
    box-constant f where all readers are unabsorbable; cap 500
    escalations, loud).  Corroboration gates (the
    BAR-CHARACTERIZATION evidence): every ADMITTED instance f-equal
    on its box (E1 9×9 grid, 0 failures; E2 spot-sample every 25th);
    every REJECTED instance carries a constructive certificate ((KV)
    witness or exact infeasibility) or is a recorded (D)
    counterexample; every admitted instance passes the (KV)
    classifier (no non-degenerate kink-visible absorption — the
    NON-DEGENERATE admitted set is EMPTY or the counterexamples are
    recorded as the stronger outcome).  Involution sample-check:
    admission symmetric on a declared sample (the inverse move
    re-checked at the forward before-state — every 97th admitted
    instance: the canonical inverse candidate m_admit_candidate(q,
    i, a, b, Mt) must ADMIT, the exact re-inverse θ_inv(j) = (c_j,
    d_j, β_j) must absorb per live reader with its after-net
    byte-equal to the forward before-net — the inv:R/inv:D lesson).
    Pilot n ∈ [1, 50], projection; declared fallback: if the
    projection for 2000 exceeds 480 s, the scope drops to n ∈
    [1, 500] and is recorded as such (never silently truncated).
    The L-M exactness cross-check inside m_admit_candidate raises
    LOUDLY on any Θ_j-feasible-but-(ADM-M)-rejected disagreement —
    never silenced, never caught here."""
    DIRS = [(F(1), F(0)), (F(0), F(1)), (F(1), F(1)), (F(1), F(-1))]
    BOXES = [F(2), F(4)]
    n_admit = n_rej = n_vac = n_skip = n_revival = 0
    corrob_fail = kv_fails = kv_pure_admits = 0
    nec_vertex = nec_scan_notequal = 0
    rej_cert_missing = rej_kv_witness = rej_reader_deaths = 0
    d_cand = d_escal = d_outside = 0
    d_counterexamples = []
    d_outside_records = []
    inv_checks = inv_fails = inv_byte_back = inv_exact_fail = 0
    e2_checks = e2_dis = 0
    cap_d = 500
    d_cap_hit = False
    tags = defaultdict(int)
    adm_routes = defaultdict(int)

    def run_range(n_lo, n_hi):
        nonlocal n_admit, n_rej, n_vac, n_skip, n_revival
        nonlocal corrob_fail, kv_fails, kv_pure_admits
        nonlocal nec_vertex, nec_scan_notequal
        nonlocal rej_cert_missing, rej_kv_witness, rej_reader_deaths
        nonlocal d_cand, d_escal, d_outside, d_cap_hit
        nonlocal inv_checks, inv_fails, inv_byte_back, inv_exact_fail
        nonlocal e2_checks, e2_dis
        t_start = time.time()
        n_done = 0
        for n in range(n_lo, n_hi + 1):
            p = params_all[n - 1]
            for i in range(2):
                a = (p[0][i][0], p[0][i][1])
                b = p[1][i]
                revival = (a == (F(0), F(0)))
                for ap in DIRS:
                    if (not revival) and (not genuine_dir_change(p, i, ap)):
                        n_skip += 1
                        continue
                    for Mt in BOXES:
                        for bp in (b + 1, b - 1, b + 2, -(Mt + 1)):
                            # §7 per-instance: Θ_j per live reader +
                            # canonical witness + ADM-M (L-M cross-check
                            # inside, loud on disagreement)
                            ok, q, theta, cert = m_admit_candidate(
                                p, i, ap, bp, Mt)
                            live = [j for j in range(2) if p[4][j] != 0]
                            if revival:
                                n_revival += 1
                            if ok:
                                n_admit += 1
                                tag, ctag = m_stratum_tag(
                                    p, i, ap, bp, theta, Mt)
                                tags[tag] += 1
                                for rc in cert["readers_theta"].values():
                                    adm_routes[rc.get("route")] += 1
                                if cert["adm_m"]["vacuous"]:
                                    n_vac += 1
                                # GATE 1 (E1): f equal on the box
                                mism = sum(1 for x in grid_points(Mt, 9)
                                           if f_eval(p, x)
                                           != f_eval(q, x))
                                if mism:
                                    corrob_fail += 1
                                    print(f"  M-STREAM CORROBORATION "
                                          f"FAIL: n={n} unit={i} "
                                          f"ap=({ap[0]},{ap[1]}) "
                                          f"bp={bp} M={Mt} "
                                          f"mism={mism}", flush=True)
                                # GATE 3 ((KV)): no non-degenerate
                                # kink-visible absorption
                                knp = any(
                                    r["kvis_old"]
                                    == "kink-visible-non-pure"
                                    for r in ctag["readers"].values())
                                kp = any(
                                    r["kvis_old"] == "kink-visible-pure"
                                    for r in ctag["readers"].values())
                                if knp:
                                    kv_fails += 1
                                    print(f"  M-STREAM (KV) FAILURE "
                                          f"(C-M gate 3 — NON-DEGENERATE "
                                          f"KINK-VISIBLE ADMISSION): "
                                          f"n={n} unit={i} "
                                          f"ap=({ap[0]},{ap[1]}) "
                                          f"bp={bp} M={Mt} — the stronger "
                                          f"outcome RECORDED, never "
                                          f"silenced", flush=True)
                                if kp:
                                    kv_pure_admits += 1
                                # E2 spot-sample every 25th
                                if n_admit % 25 == 0:
                                    nb, nq = mk_net(p), mk_net(q)
                                    for x in grid_points(Mt, 9):
                                        e2_checks += 1
                                        if (rp.forward(nb, x)[0][0]
                                                != rp.forward(nq, x)[0][0]):
                                            e2_dis += 1
                                            print(f"  M-STREAM E2 FAIL: "
                                                  f"n={n} unit={i} "
                                                  f"ap=({ap[0]},{ap[1]}) "
                                                  f"M={Mt}", flush=True)
                                # involution sample every 97th: the
                                # inverse move re-checked at the
                                # FORWARD before-state
                                if n_admit % 97 == 0:
                                    inv_checks += 1
                                    oki, qi, _, _ = m_admit_candidate(
                                        q, i, a, b, Mt)
                                    if not oki:
                                        inv_fails += 1
                                        print(f"  M-STREAM INVOLUTION "
                                              f"FAIL (admission not "
                                              f"symmetric): n={n} "
                                              f"unit={i} "
                                              f"ap=({ap[0]},{ap[1]}) "
                                              f"bp={bp} M={Mt}",
                                              flush=True)
                                    elif ser(qi) == ser(p):
                                        inv_byte_back += 1
                                    theta_inv = {
                                        j: (p[2][j][i], p[2][j][1 - i],
                                            p[3][j]) for j in live}
                                    qe = m_move(q, i, a, b, theta_inv)
                                    if ser(qe) != ser(p):
                                        inv_exact_fail += 1
                                        print(f"  M-STREAM INVOLUTION "
                                              f"EXACT-RE-INVERSE FAIL "
                                              f"(byte): n={n} unit={i} "
                                              f"ap=({ap[0]},{ap[1]}) "
                                              f"bp={bp} M={Mt}",
                                              flush=True)
                                    else:
                                        for j in live:
                                            oke, _, _ = d_admit_reader(
                                                q, qe, j, Mt)
                                            if not oke:
                                                inv_exact_fail += 1
                                                print(
                                                    f"  M-STREAM "
                                                    f"INVOLUTION "
                                                    f"EXACT-RE-INVERSE "
                                                    f"FAIL (reader "
                                                    f"{j}): n={n} "
                                                    f"unit={i} "
                                                    f"ap=({ap[0]},"
                                                    f"{ap[1]}) bp={bp} "
                                                    f"M={Mt}",
                                                    flush=True)
                                                break
                            else:
                                n_rej += 1
                                # GATE 2: the rejection record's
                                # certificate inventory — every dead
                                # live reader carries the exact Θ_j
                                # elimination record (by construction;
                                # counted, a miss is a loud machinery
                                # FAIL class)
                                rth = cert["readers_theta"]
                                deads = [j for j in live
                                         if not rth[str(j)]["feasible"]]
                                rej_reader_deaths += len(deads)
                                if (not deads) or any(
                                        "infeasibility" not in rth[str(j)]
                                        for j in deads):
                                    rej_cert_missing += 1
                                    print(f"  M-STREAM REJECTION WITHOUT "
                                          f"CERTIFICATE: n={n} unit={i} "
                                          f"ap=({ap[0]},{ap[1]}) bp={bp} "
                                          f"M={Mt} — machinery bug "
                                          f"class, loud", flush=True)
                                # the (KV) side of the certificate:
                                # a kink-visible non-pure live reader
                                # gives the L-KV witness obstruction
                                kv_here = False
                                for j in live:
                                    if p[2][j][i] == 0:
                                        continue
                                    vo, _ = kvis_old(p, i, ap, bp, j, Mt)
                                    if vo == "kink-visible-non-pure":
                                        kv_here = True
                                if kv_here:
                                    rej_kv_witness += 1
                                # necessity-side corroboration: the
                                # λ117/λ123 arrangement-vertex mismatch
                                # scan vs the DECLARED canonical family
                                # sample (the θ = identity member)
                                qd = d_move(p, i, ap, bp)
                                bad = None
                                lines = kink_lines(p) + kink_lines(qd)
                                for x in arrangement_vertices(lines, Mt):
                                    if f_eval(p, x) != f_eval(qd, x):
                                        bad = x
                                        break
                                if bad is not None:
                                    nec_vertex += 1
                                else:
                                    d_cand += 1
                                    if d_escal >= cap_d:
                                        d_cap_hit = True
                                    else:
                                        d_escal += 1
                                        oke, _ = e3_equal_box(p, qd, Mt)
                                        if oke:
                                            # the DECLARED (D) detector:
                                            # box-constant f ∧ all live
                                            # readers unabsorbable
                                            all_unabs = all(
                                                not rth[str(j)]["feasible"]
                                                for j in live)
                                            fconst = (
                                                len({f_eval(p, v)
                                                     for v in
                                                     arrangement_vertices(
                                                         kink_lines(p),
                                                         Mt)}) == 1)
                                            if all_unabs and fconst:
                                                d_counterexamples.append({
                                                    "n": n, "unit": i,
                                                    "ap": [str(ap[0]),
                                                           str(ap[1])],
                                                    "bp": str(bp),
                                                    "Mt": str(Mt),
                                                    "unabsorbable":
                                                        [str(j)
                                                         for j in deads],
                                                    "params": ser(p)})
                                                print(
                                                    f"  M-STREAM (D) "
                                                    f"COUNTEREXAMPLE: "
                                                    f"n={n} unit={i} "
                                                    f"ap=({ap[0]},"
                                                    f"{ap[1]}) bp={bp} "
                                                    f"M={Mt} — all live "
                                                    f"readers unabsorbable, "
                                                    f"box-constant f, "
                                                    f"f exactly equal "
                                                    f"on the box for the "
                                                    f"declared sample "
                                                    f"(recorded, never "
                                                    f"silenced)",
                                                    flush=True)
                                            else:
                                                d_outside += 1
                                                if len(d_outside_records) < 100:
                                                    d_outside_records.append({
                                                        "n": n, "unit": i,
                                                        "ap": [str(ap[0]),
                                                               str(ap[1])],
                                                        "bp": str(bp),
                                                        "Mt": str(Mt)})
                                                print(
                                                    f"  M-STREAM "
                                                    f"CANCELLATION "
                                                    f"OUTSIDE THE "
                                                    f"DECLARED (D) "
                                                    f"DETECTOR: n={n} "
                                                    f"unit={i} "
                                                    f"ap=({ap[0]},"
                                                    f"{ap[1]}) bp={bp} "
                                                    f"M={Mt} — the "
                                                    f"declared sample "
                                                    f"f-equal but the "
                                                    f"detector premise "
                                                    f"fails (all_unabs="
                                                    f"{all_unabs}, "
                                                    f"f_const={fconst}) "
                                                    f"— RECORDED, never "
                                                    f"silenced", flush=True)
                                        else:
                                            nec_scan_notequal += 1
                                            print(f"  M-STREAM VERTEX-SCAN "
                                                  f"INCOMPLETENESS: n={n} "
                                                  f"unit={i} "
                                                  f"ap=({ap[0]},{ap[1]}) "
                                                  f"bp={bp} M={Mt} — E3 "
                                                  f"mismatch with no "
                                                  f"vertex mismatch "
                                                  f"(machinery bug class, "
                                                  f"loud)", flush=True)
                            n_done += 1
            if n % 50 == 0:
                print(f"[{time.time()-t0:.1f}s] M-stream progress: "
                      f"n={n} done={n_done} admit={n_admit} "
                      f"rej={n_rej}", flush=True)
        return time.time() - t_start, n_done

    t_pilot, n_pilot = run_range(1, 50)
    per_inst = t_pilot / max(n_pilot, 1)
    proj2000 = per_inst * (n_pilot * 40)
    if SMOKE:
        N_MAX = 60
        fallback = "SMOKE"
    elif proj2000 > 480:
        N_MAX = 500
        fallback = ("DECLARED FALLBACK FIRED: pilot projected "
                    f"{proj2000:.0f}s > 480s for n ∈ [1,2000]; scope "
                    "dropped to n ∈ [1,500] per §6 (recorded, never "
                    "silent)")
    else:
        N_MAX = 2000
        fallback = (f"full scope n ∈ [1,2000] (pilot projected "
                    f"{proj2000:.0f}s ≤ 480s)")
    print(f"[{time.time()-t0:.1f}s] M-stream pilot: {t_pilot:.1f}s / "
          f"{n_pilot} inst -> projection {proj2000:.0f}s; {fallback}",
          flush=True)
    t_full, n_full = run_range(51, N_MAX)
    STREAMM.update({
        "pilot_seconds": t_pilot, "pilot_instances": n_pilot,
        "projection_seconds_2000": proj2000, "fallback": fallback,
        "n_max": N_MAX, "full_seconds": t_full, "full_instances": n_full,
        "admitted": n_admit, "rejected": n_rej,
        "vacuous_admissions": n_vac, "skipped_parallel": n_skip,
        "revival_instances": n_revival,
        "tags": dict(tags), "admitted_reader_routes": dict(adm_routes),
        "corroboration_failures": corrob_fail,
        "kv_gate_failures": kv_fails,
        "kv_pure_admits_degenerate": kv_pure_admits,
        "rejection_certificate_missing": rej_cert_missing,
        "rejection_kv_witness": rej_kv_witness,
        "rejection_reader_deaths": rej_reader_deaths,
        "necessity_mismatch_at_vertex": nec_vertex,
        "necessity_scan_notequal": nec_scan_notequal,
        "d_candidates": d_cand, "d_escalations": d_escal,
        "d_escalation_cap_hit": d_cap_hit,
        "d_counterexamples": d_counterexamples,
        "d_outside_detector": d_outside,
        "d_outside_records": d_outside_records,
        "involution_checks": inv_checks,
        "involution_fails": inv_fails,
        "involution_byte_back": inv_byte_back,
        "involution_exact_fail": inv_exact_fail,
        "E2_checks": e2_checks, "E2_disagreements": e2_dis,
    })
    print(f"[{time.time()-t0:.1f}s] M-stream battery: admitted={n_admit} "
          f"rejected={n_rej} (vacuous {n_vac}, tags {dict(tags)}, "
          f"routes {dict(adm_routes)}); corroboration failures="
          f"{corrob_fail}; (KV) failures={kv_fails} (pure-degenerate "
          f"{kv_pure_admits}); rejection certificates: kv-witness "
          f"{rej_kv_witness}, missing {rej_cert_missing} (reader "
          f"deaths {rej_reader_deaths}); necessity vertex mismatches="
          f"{nec_vertex}; (D) candidates={d_cand} counterexamples="
          f"{len(d_counterexamples)} (escalations {d_escal}, outside-"
          f"detector {d_outside}, cap hit: {d_cap_hit}); involution: "
          f"checks={inv_checks} fails={inv_fails} byte-back="
          f"{inv_byte_back} exact-fails={inv_exact_fail}; "
          f"E2={e2_checks}/{e2_dis}; scope n ∈ [1,{N_MAX}] "
          f"({fallback})", flush=True)


def run_m_stream_foreground():
    """PHASE B6 standalone FOREGROUND runner (the stream battery's own
    verification run — the census phase re-runs everything via main()):
    builds the frozen stream ONCE (profile.build_params() — the
    SINGLE-CALL rule: exactly one call per process, as main()), then
    byte-checks the stream fidelity against keys-fg-p1b.json (the
    λ104/λ99 gate — 10,000/10,000 par_keys — so this run provably
    runs the census's frozen stream), then runs m_stream_battery at
    the declared scope with the declared pilot/projection/fallback,
    and writes the full STREAMM record to
    audits/lambda128-maskline/mstream-run.json (reproducibility: the
    census cross-checks against it).  A mid-run machinery raise (the
    L-M cross-check class) is caught here ONLY to record it — printed
    in full + written to the sidecar as "fatal" — never silenced."""
    print("λ128 M-STREAM FOREGROUND RUN (PHASE B6; nice 19; the frozen "
          "pilot/projection/fallback of §6; caps loud, never silent)",
          flush=True)
    keys = json.load(open(R + "/experiments/exp-039-fg1-entropy-headroom/"
                             "keys-fg-p1b.json"))
    params_all = profile.build_params()          # SINGLE CALL (the rule)
    match = mismatch = 0
    for rec_ in keys:
        n = rec_["n"]
        W1, b1, W2, b2, outw = params_all[n - 1]
        if profile.par_key(W1, b1, W2, b2, outw) == rec_["par"]:
            match += 1
        else:
            mismatch += 1
    print(f"[{time.time()-t0:.1f}s] fidelity: {match}/{match+mismatch} "
          f"par_keys byte-match keys-fg-p1b.json", flush=True)
    assert mismatch == 0, "STREAM FIDELITY FAILURE"
    try:
        m_stream_battery(params_all)
        out = {"fidelity": {"par_key_matches": match,
                            "mismatches": mismatch},
               "stream": STREAMM}
    except Exception:
        print("M-STREAM FATAL:\n" + traceback.format_exc(), flush=True)
        out = {"fidelity": {"par_key_matches": match,
                            "mismatches": mismatch},
               "fatal": traceback.format_exc()}
    with open(OUTD + "/mstream-run.json", "w") as fh:
        json.dump(out, fh, indent=1, default=str)
    print(f"[{time.time()-t0:.1f}s] M-STREAM RUN DONE — record written "
          f"to audits/lambda128-maskline/mstream-run.json", flush=True)

# ======================================================================
# NEW λ123 — the D stream battery (§6; pilot + declared fallback)
# ======================================================================

STREAMD = {}

def d_stream_battery(params_all):
    """The C-D* machine verification at stream scale (report.md §6,
    frozen): per frozen-stream net n, unit i, declared directions and
    biases, boxes M ∈ {2,4}.  Gates: (1) every admitted instance
    f-equal on its box; (2) every rejected instance either exhibits a
    constructive f-mismatch point (exact arrangement-vertex scan —
    complete: f−f′ is affine per cell) or is a recorded (D)
    counterexample (f-equal with a live-reader violation); (3) every
    admitted instance passes the (V) classifier (0 non-vacuous
    admissions) and is tagged; (4) E2 spot-sample + involution
    symmetry sample."""
    DIRS = [(F(1), F(0)), (F(0), F(1)), (F(1), F(1)), (F(1), F(-1))]
    BOXES = [F(2), F(4)]
    n_admit = n_rej = n_vac = n_skip = n_revival = 0
    corrob_fail = vis_fails = 0
    nec_vertex = 0
    d_cand = d_escal = 0
    d_counterexamples = []
    S_bad = 0
    e2_checks = e2_dis = 0
    cap_d = 500
    d_cap_hit = False
    tags = defaultdict(int)

    def classify(p, q, i, Mt):
        after_inactive = l1_maxz(row3_l1(q, i), Mt) <= 0
        a = (p[0][i][0], p[0][i][1])
        if a == (F(0), F(0)):
            return "revival-kill" if after_inactive else "revival-active"
        return "ii-off-box-kill" if after_inactive else "i-masked"

    def run_range(n_lo, n_hi):
        nonlocal n_admit, n_rej, n_vac, n_skip, n_revival
        nonlocal corrob_fail, vis_fails, nec_vertex
        nonlocal d_cand, d_escal, S_bad, e2_checks, e2_dis, d_cap_hit
        t_start = time.time()
        n_done = 0
        for n in range(n_lo, n_hi + 1):
            p = params_all[n - 1]
            for i in range(2):
                a = (p[0][i][0], p[0][i][1])
                revival = (a == (F(0), F(0)))
                for ap in DIRS:
                    if (not revival) and (not genuine_dir_change(p, i, ap)):
                        n_skip += 1
                        continue
                    b = p[1][i]
                    for Mt in BOXES:
                        for bp in (b + 1, b - 1, b + 2, -(Mt + 1)):
                            ok, cert = d_admit(p, i, ap, bp, Mt)
                            q = d_move(p, i, ap, bp)
                            if revival:
                                n_revival += 1
                            if ok:
                                n_admit += 1
                                tags[classify(p, q, i, Mt)] += 1
                                if cert["vacuous"]:
                                    n_vac += 1
                                mism = sum(1 for x in grid_points(Mt, 9)
                                           if f_eval(p, x) != f_eval(q, x))
                                if mism:
                                    corrob_fail += 1
                                    print(f"  D-STREAM CORROBORATION FAIL: "
                                          f"n={n} unit={i} ap={ap} bp={bp} "
                                          f"M={Mt} mism={mism}", flush=True)
                                vj = d_vis_fail(p, q, i, Mt)
                                if vj is not None:
                                    vis_fails += 1
                                    print(f"  D-STREAM (V) FAILURE (C-D* "
                                          f"gate 3 — NON-VACUOUS ADMISSION): "
                                          f"n={n} unit={i} ap={ap} bp={bp} "
                                          f"M={Mt} reader={vj} — RECORDED, "
                                          f"never silenced", flush=True)
                                if n_admit % 25 == 0:
                                    nb, nq = mk_net(p), mk_net(q)
                                    for x in grid_points(Mt, 9):
                                        e2_checks += 1
                                        if rp.forward(nb, x)[0][0] != rp.forward(nq, x)[0][0]:
                                            e2_dis += 1
                                            print(f"  D-STREAM E2 FAIL: n={n} "
                                                  f"unit={i} ap={ap} M={Mt}",
                                                  flush=True)
                                if n_admit % 97 == 0:
                                    ok2, _ = d_admit(q, i, a, b, Mt)
                                    if not ok2:
                                        S_bad += 1
                                        print(f"  D-STREAM INVOLUTION FAIL: "
                                              f"n={n} unit={i} ap={ap} "
                                              f"M={Mt}", flush=True)
                            else:
                                n_rej += 1
                                bad = None
                                lines = kink_lines(p) + kink_lines(q)
                                for x in arrangement_vertices(lines, Mt):
                                    if f_eval(p, x) != f_eval(q, x):
                                        bad = x
                                        break
                                if bad is not None:
                                    nec_vertex += 1
                                else:
                                    d_cand += 1
                                    if d_escal >= cap_d:
                                        d_cap_hit = True
                                        continue
                                    d_escal += 1
                                    oke, _ = e3_equal_box(p, q, Mt)
                                    if oke:
                                        d_counterexamples.append(
                                            {"n": n, "unit": i,
                                             "ap": [str(ap[0]), str(ap[1])],
                                             "bp": str(bp), "Mt": str(Mt),
                                             "params": ser(p)})
                                        print(f"  D-STREAM (D) COUNTEREXAMPLE: "
                                              f"n={n} unit={i} ap={ap} bp={bp} "
                                              f"M={Mt} — per-reader REJECTED, "
                                              f"f exactly equal on the box "
                                              f"(recorded, never silenced)",
                                              flush=True)
                            n_done += 1
        return time.time() - t_start, n_done

    t_pilot, n_pilot = run_range(1, 50)
    per_inst = t_pilot / max(n_pilot, 1)
    proj2000 = per_inst * (n_pilot * 40)
    if SMOKE:
        N_MAX = 60
        fallback = "SMOKE"
    elif proj2000 > 480:
        N_MAX = 500
        fallback = ("DECLARED FALLBACK FIRED: pilot projected "
                    f"{proj2000:.0f}s > 480s for n ∈ [1,2000]; scope "
                    "dropped to n ∈ [1,500] per §6 (recorded, never "
                    "silent)")
    else:
        N_MAX = 2000
        fallback = (f"full scope n ∈ [1,2000] (pilot projected "
                    f"{proj2000:.0f}s ≤ 480s)")
    print(f"[{time.time()-t0:.1f}s] D-stream pilot: {t_pilot:.1f}s / "
          f"{n_pilot} inst -> projection {proj2000:.0f}s; {fallback}",
          flush=True)
    t_full, n_full = run_range(51, N_MAX)
    STREAMD.update({
        "pilot_seconds": t_pilot, "pilot_instances": n_pilot,
        "projection_seconds_2000": proj2000, "fallback": fallback,
        "n_max": N_MAX, "full_seconds": t_full, "full_instances": n_full,
        "admitted": n_admit, "rejected": n_rej,
        "vacuous_admissions": n_vac, "skipped_parallel": n_skip,
        "revival_instances": n_revival,
        "tags": dict(tags),
        "corroboration_failures": corrob_fail,
        "vis_failures": vis_fails,
        "necessity_mismatch_at_vertex": nec_vertex,
        "d_candidates": d_cand, "d_escalations": d_escal,
        "d_escalation_cap_hit": d_cap_hit,
        "d_counterexamples": d_counterexamples,
        "involution_symmetry_fails": S_bad,
        "E2_checks": e2_checks, "E2_disagreements": e2_dis,
    })
    print(f"[{time.time()-t0:.1f}s] D-stream battery: admitted={n_admit} "
          f"rejected={n_rej} (vacuous {n_vac}, tags {dict(tags)}); "
          f"corroboration failures={corrob_fail}; (V) failures={vis_fails}; "
          f"necessity vertex mismatches={nec_vertex}; (D) candidates={d_cand} "
          f"counterexamples={len(d_counterexamples)} (escalations {d_escal}, "
          f"cap hit: {d_cap_hit}); involution fails={S_bad}", flush=True)

# ======================================================================
# NEW λ123 — the extended census (§7–§9; λ117 §7–§9 machinery, D-extended)
# ======================================================================

def main():
    T = time.time()
    RES = {"meta": {}, "fidelity": {}, "battery": {}, "batteries": {},
           "stream": {}, "pairs": [], "summary": {}, "bars": {}}
    fail_hard = []

    # ---- stream fidelity: 10,000/10,000 par_key byte-match (λ104/λ99)
    keys = json.load(open(R + "/experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json"))
    params_all = profile.build_params()          # SINGLE CALL (the rule)
    match = mismatch = 0
    for rec_ in keys:
        n = rec_["n"]
        W1, b1, W2, b2, outw = params_all[n - 1]
        if profile.par_key(W1, b1, W2, b2, outw) == rec_["par"]:
            match += 1
        else:
            mismatch += 1
    print(f"[{time.time()-t0:.1f}s] fidelity: {match}/{match+mismatch} par_keys "
          f"byte-match keys-fg-p1b.json", flush=True)
    RES["fidelity"] = {"par_key_matches": match, "mismatches": mismatch,
                       "total": match + mismatch}
    assert mismatch == 0, "STREAM FIDELITY FAILURE"

    # ---- canon stability battery (λ109 integrity gate, re-run)
    bfails = battery()
    RES["battery"] = {"fails": bfails}
    assert bfails == 0, "CANON BATTERY FAILURE"

    # ---- E1 vs machinery engine cross-check (λ109 gate, re-run)
    s = build_params_of("frozen-sub", 7)
    nb = mk_net(s)
    dis = 0
    for x in grid_points(4, 17):
        if rp.forward(nb, x)[0][0] != f_eval(s, x):
            dis += 1
    print(f"[{time.time()-t0:.1f}s] engine cross-check (f_eval vs rp.forward, "
          f"17x17 on [-4,4]^2): disagreements = {dis}", flush=True)
    RES["meta"]["engine_cross_check_disagreements"] = dis
    assert dis == 0, "ENGINE DISAGREEMENT"

    # ---- the λ123 batteries (§6; positive control FIRST)
    print(f"[{time.time()-t0:.1f}s] === BATTERIES (positive control FIRST) ===", flush=True)
    for fn in (battery_TP1, battery_TP2, battery_TP3, battery_TP4,
               battery_TP5, battery_TP6):
        try:
            fn()
        except Exception:
            fail_hard.append((fn.__name__, traceback.format_exc()))
            print(f"  BATTERY {fn.__name__}: EXCEPTION\n{traceback.format_exc()}", flush=True)
    RES["batteries"] = BATT
    RES["battery_hard_failures"] = [f[0] for f in fail_hard]

    # ---- the D stream battery (§6 + declared fallback)
    print(f"[{time.time()-t0:.1f}s] === D STREAM BATTERY ===", flush=True)
    try:
        d_stream_battery(params_all)
    except Exception:
        fail_hard.append(("stream", traceback.format_exc()))
        print(f"  STREAM EXCEPTION\n{traceback.format_exc()}", flush=True)
    RES["stream"] = STREAMD

    # ---- NEW λ128 (B7): the M-family batteries T1″–T6″ (§6, the
    # positive control FIRST; BATTM — a FAIL is loud and stays in
    # BATTM['FAILS'], decided at the bars, never silenced)
    print(f"[{time.time()-t0:.1f}s] === M BATTERIES (positive control "
          f"FIRST) ===", flush=True)
    try:
        run_batteries_M()
    except Exception:
        fail_hard.append(("batteries_M", traceback.format_exc()))
        print(f"  M BATTERIES EXCEPTION\n{traceback.format_exc()}",
              flush=True)
    RES["batteries_M"] = BATTM

    # ---- NEW λ128 (B7): the M stream battery (§6 + the declared
    # pilot/projection/fallback, self-contained)
    print(f"[{time.time()-t0:.1f}s] === M STREAM BATTERY ===", flush=True)
    try:
        m_stream_battery(params_all)
    except Exception:
        fail_hard.append(("stream_M", traceback.format_exc()))
        print(f"  M STREAM EXCEPTION\n{traceback.format_exc()}", flush=True)
    RES["stream_M"] = STREAMM

    # ---- ground truth
    pairs = load_pairs()
    print(f"[{time.time()-t0:.1f}s] ground truth loaded: {len(pairs)} pairs "
          f"across 12 groups", flush=True)
    assert len(pairs) == 91, "GROUND TRUTH SIZE MISMATCH"

    # ---- λ109 frozen records (read-only cross-check)
    l109 = json.load(open(R + "/audits/lambda109-gauge-orbit-atlas/results.json"))
    l109_pairs = l109["pairs"]
    assert len(l109_pairs) == 91
    for k2 in range(91):
        if (list(l109_pairs[k2]["rep"]) != list(pairs[k2]["rep"])
                or list(l109_pairs[k2]["vs"]) != list(pairs[k2]["vs"])):
            fail_hard.append(("l109_index_mismatch", f"pair {k2}"))
            print(f"  L109 INDEX MISMATCH at pair {k2}", flush=True)

    # ---- NEW λ123: the frozen λ117 records (read-only; the R-only
    # baseline cross-check, report.md §7 — the λ117 census numbers MUST
    # reproduce from the identical R-only machinery before any D-bridge
    # result is read)
    l117 = json.load(open(R + "/audits/lambda117-wall-repositioning/results.json"))
    l117_pairs = l117["pairs"]
    assert len(l117_pairs) == 91

    # ---- NEW λ128 (B7): the frozen λ123 records (read-only; the R+D
    # baseline cross-check, §7 — the λ123 census numbers MUST
    # reproduce from the identical R+D machinery BEFORE any M-bridge
    # result is read)
    l123 = json.load(open(R + "/audits/lambda123-row-direction/results.json"))
    l123_pairs = l123["pairs"]
    assert len(l123_pairs) == 91

    # cache endpoint builds (fk, region, E4)
    endpoint_cache = {}

    def endpoint(src, n):
        key = (src, n)
        if key not in endpoint_cache:
            p = build_params_of(src, n)
            rec_ = {"params": p, "ser": ser(p)}
            try:
                rep = reps.build(mk_net(p))
                region = rep["region"]
                rec_["fk"] = sha(region)
                rec_["M"] = str(rep["M"])
                rec_["route_check_fails"] = len(reps.grid_check(
                    mk_net(p), rep, F(-2), F(2), F(1, 8)))
                rec_["build_ok"] = True
            except AssertionError as e:
                rec_["build_ok"] = False
                rec_["build_err"] = str(e)
            endpoint_cache[key] = rec_
        return endpoint_cache[key]

    # frozen-endpoint build_params cross-check (λ92 convention)
    bp_cross = 0
    for (src, n) in set([tuple(p["rep"]) for p in pairs] +
                        [tuple(p["vs"]) for p in pairs]):
        if src == "frozen-sub":
            e = endpoint(src, n)
            W1, b1, W2, b2, outw = params_all[n - 1]
            if ser(e["params"]) == ser((W1, b1, W2, b2, outw)):
                bp_cross += 1
    print(f"[{time.time()-t0:.1f}s] build_params()[n-1] cross-check: "
          f"{bp_cross} frozen endpoints byte-equal", flush=True)
    RES["meta"]["frozen_cross_check_equal"] = bp_cross

    if SMOKE:
        pairs = pairs[:6]

    stats = defaultdict(int)
    chain_lengths = []
    move_census = defaultdict(int)
    hardest = None
    bridge_move_census = defaultdict(int)

    for idx, pr in enumerate(pairs):
        rep = pr["rep"]; vs = pr["vs"]
        ea, eb = endpoint(*rep), endpoint(*vs)
        pa, pb = ea["params"], eb["params"]

        rec_ = {"i": idx, "fp": pr["fp"], "rep": list(rep), "vs": list(vs)}

        # ---- ground-truth re-verification (λ78)
        ok3, nv, vals = e3_equal(pa, pb)
        eq_l78, info_l78 = exactly_equal(mk_net(pa), mk_net(pb))
        fk_diff = ea.get("fk") != eb.get("fk")
        const, _ = e3_constant(pa)
        rec_.update({
            "E3_equal": bool(ok3), "E3_vertices": nv,
            "l78_exactly_equal": bool(eq_l78), "l78_info": str(info_l78),
            "fk_rep": ea.get("fk"), "fk_vs": eb.get("fk"),
            "fk_differs": bool(fk_diff),
            "build_ok_rep": ea["build_ok"], "build_ok_vs": eb["build_ok"],
            "M_rep": ea.get("M"), "M_vs": eb.get("M"),
            "route_check_fails_rep": ea.get("route_check_fails"),
            "route_check_fails_vs": eb.get("route_check_fails"),
            "f_box_constant": bool(const),
        })
        # cross-check against λ109's frozen per-pair flags
        l9 = l109_pairs[idx]
        if (bool(l9["fk_differs"]) != bool(fk_diff)
                or bool(l9["E3_equal"]) != bool(ok3)
                or bool(l9["l78_exactly_equal"]) != bool(eq_l78)
                or bool(l9["f_box_constant"]) != bool(const)):
            rec_["L109_FLAG_MISMATCH"] = True
            print(f"  L109 FLAG MISMATCH at pair {idx}", flush=True)
            fail_hard.append(("l109_flags", f"pair {idx}"))

        # ---- census per tier (λ109 decision, then the R-bridge)
        tiers = {}
        canonA = {}; canonB = {}
        for tier in ("C", "4", "2"):
            cA = canon(pa, tier)
            cB = canon(pb, tier)
            canonA[tier] = cA; canonB[tier] = cB
            tv = {"canon_equal": cA[2] == cB[2]}
            if tv["canon_equal"]:
                chain = cA[1] + invert_log(cB[1])
                okc, steps = verify_chain(chain, tier)
                tv.update({"connected": True, "via": "canon", "verified": okc,
                           "chain_len": len(chain),
                           "r_steps": 0,
                           "step_fail_moves": [st["move"] for st in steps
                                               if not (st["E1_grid_mismatch"] == 0
                                                       and st["E2_grid_mismatch"] == 0
                                                       and st["E2_engine_disagree"] == 0
                                                       and st["E3_box_equal"])]})
                if okc:
                    chain_lengths.append((len(chain), idx, tier))
                    for st in steps:
                        move_census[st["move"]] += 1
                    if hardest is None or len(chain) > hardest[0]:
                        hardest = (len(chain), idx, tier)
                else:
                    stats[f"UNVERIFIED@{tier}"] += 1
            else:
                # bounded BFS (λ109 path, re-run)
                fa, capa = bfs(pa, pb, tier, invertible_only=False)
                fb, capb = bfs(pb, pa, tier, invertible_only=True)
                meet = None
                for sser in fa:
                    if sser in fb:
                        meet = sser
                        break
                if meet is not None:
                    mid = fa[meet] + invert_log(fb[meet])
                    chain = cA[1] + mid + invert_log(cB[1])
                    okc, steps = verify_chain(chain, tier)
                    tv.update({"connected": True, "via": "BFS", "verified": okc,
                               "chain_len": len(chain), "r_steps": 0})
                else:
                    # ---- NEW λ117: the §7 R-bridge search
                    found, chain, binfo = r_bridge(pa, pb, tier)
                    tv["bridge"] = binfo
                    if found:
                        # the bridge chain runs pa -> ... -> pb (r_bridge
                        # paths always start at the raw endpoint states;
                        # canon steps inside are logged by r_bridge)
                        okc, steps = verify_chain(chain, tier)
                        # re-check every R-step's C-R* certificate from
                        # the serialized params (the §7 standard).
                        # B-side R-moves appear INVERTED in the assembled
                        # chain (t = "inv:R"): their certificate is the
                        # involution at the FORWARD move's before-state,
                        # which is the inverse step's "a" params.
                        rsteps = [r for r in chain if r["t"] in ("R", "inv:R")]
                        certs_ok = True
                        for r2 in rsteps:
                            src = deser(r2["b"]) if r2["t"] == "R" else deser(r2["a"])
                            ok2, cert2 = admit_R(src, r2["unit"], F(r2["beta"]), tier)
                            r2["recheck"] = {"admitted": bool(ok2),
                                             "via": r2["t"],
                                             "recheck_cert": cert2}
                            if not ok2:
                                certs_ok = False
                        full = chain
                        tv.update({"connected": True, "via": "rbridge",
                                   "verified": okc and certs_ok,
                                   "chain_len": len(full), "r_steps": len(rsteps)})
                        if okc and certs_ok:
                            chain_lengths.append((len(full), idx, tier))
                            for st in steps:
                                move_census[st["move"]] += 1
                                if st["move"] in ("R", "inv:R"):
                                    bridge_move_census[st["move"]] += 1
                            if hardest is None or len(full) > hardest[0]:
                                hardest = (len(full), idx, tier)
                            rec_["chain_rbridge_" + tier] = full
                    else:
                        # ---- NEW λ123: the §7 D-extended bridge search
                        # (D-KILL + D-MATCH candidates alongside the λ117
                        # wall-matching R candidates, both sides, levels
                        # 1/2, the λ117 caps; meet = canon/raw equality)
                        dfound, dchain, dinfo = d_bridge(pa, pb, tier)
                        tv["d_bridge"] = dinfo
                        if dfound:
                            # chain runs pa -> ... -> pb; verify every step
                            # with the two-engine standard (E1+E2 at the
                            # tier box + E3 on [−2,2]²)
                            okc, steps = verify_chain(dchain, tier)
                            # re-check every D-step's C-D* certificate from
                            # the serialized params at the FORWARD
                            # before-state (the inv:R lesson, applied as
                            # inv:D: an inverted record's certificate is
                            # the forward certificate, re-checked at the
                            # inverse step's "a" params)
                            dsteps = [r for r in dchain
                                      if r["t"] in ("D", "inv:D")]
                            certs_ok = True
                            for r2 in dsteps:
                                src = (deser(r2["b"]) if r2["t"] == "D"
                                       else deser(r2["a"]))
                                ok2, cert2 = d_admit(
                                    src, r2["unit"],
                                    (F(r2["ap"][0]), F(r2["ap"][1])),
                                    F(r2["bp"]), tier)
                                r2["recheck"] = {"admitted": bool(ok2),
                                                 "via": r2["t"],
                                                 "recheck_cert": cert2}
                                if not ok2:
                                    certs_ok = False
                            # R-steps inside a d_bridge chain are
                            # re-checked under C-R* as in λ117
                            rsteps_in = [r for r in dchain
                                         if r["t"] in ("R", "inv:R")]
                            for r2 in rsteps_in:
                                src = (deser(r2["b"]) if r2["t"] == "R"
                                       else deser(r2["a"]))
                                ok2, cert2 = admit_R(src, r2["unit"],
                                                     F(r2["beta"]), tier)
                                r2["recheck"] = {"admitted": bool(ok2),
                                                 "via": r2["t"],
                                                 "recheck_cert": cert2}
                                if not ok2:
                                    certs_ok = False
                            full = dchain
                            tv.update({"connected": True, "via": "dbridge",
                                       "verified": okc and certs_ok,
                                       "chain_len": len(full),
                                       "r_steps": len(rsteps_in),
                                       "d_steps": len(dsteps)})
                            if okc and certs_ok:
                                chain_lengths.append((len(full), idx, tier))
                                for st in steps:
                                    move_census[st["move"]] += 1
                                    if st["move"] in ("R", "inv:R", "D", "inv:D"):
                                        bridge_move_census[st["move"]] += 1
                                if hardest is None or len(full) > hardest[0]:
                                    hardest = (len(full), idx, tier)
                                rec_["chain_dbridge_" + tier] = full
                        else:
                            tv.update({"connected": False,
                                       "bfs_states_A": len(fa),
                                       "bfs_states_B": len(fb),
                                       "bfs_capped": bool(capa or capb)})
            tv["r_only_connected"] = bool(
                tv.get("canon_equal") or tv.get("via") in ("BFS", "rbridge"))
            # NEW λ128 (B7): the R+D decision (pre-M) recorded per tier
            # — the λ123 baseline gate reads ONLY these flags, never
            # any M-bridge result
            tv["rd_only_connected"] = bool(
                tv.get("canon_equal") or tv.get("via") in
                ("BFS", "rbridge", "dbridge"))
            tiers[tier] = tv
        rec_["tiers"] = tiers

        # ---- NEW λ123: the λ117 R-only baseline per-pair cross-check
        # (the frozen λ117 connected flags vs THIS run's R-only
        # statuses — canon/BFS/r-bridge decisions must byte-reproduce
        # λ117 before any D-bridge result is read)
        l11p = l117_pairs[idx]
        rec_["l117_r_only_mismatch"] = []
        for t in ("C", "4", "2"):
            frozen_conn = bool(l11p["tiers"][t].get("connected"))
            mine = bool(rec_["tiers"][t].get("r_only_connected"))
            if frozen_conn != mine:
                rec_["l117_r_only_mismatch"].append(t)
                print(f"  L117 R-ONLY BASELINE MISMATCH at pair {idx} "
                      f"tier {t}: frozen={frozen_conn} mine={mine}", flush=True)
                fail_hard.append(("l117_baseline", f"pair {idx} tier {t}"))
        rec_["l117_extended_verdict"] = l11p.get("extended_verdict")

        # ---- near-miss diff at the widest declared tier (canon_2)
        if not tiers["2"]["canon_equal"]:
            cA, cB = canonA["2"][0], canonB["2"][0]
            diff = []
            for i in range(2):
                if row3_l1(cA, i) != row3_l1(cB, i):
                    diff.append(f"L1row{i}")
                if col_l1(cA, i) != col_l1(cB, i):
                    diff.append(f"L1col{i}")
            for j in range(2):
                if row3_l2(cA, j) != row3_l2(cB, j):
                    diff.append(f"L2row{j}")
                if cA[4][j] != cB[4][j]:
                    diff.append(f"outw{j}")

            def norm_shape(u):
                k = first_nonzero(u)
                if k is None:
                    return u
                c = F(1) / abs(u[k])
                return tuple(c * x for x in u)

            def act_rows(p):
                return sorted(norm_shape(row3_l1(p, i)) for i in range(2)
                              if row3_l1(p, i) != (0, 0, 0)
                              and l1_maxz(row3_l1(p, i), F(2)) > 0)
            rec_["near_miss_diff_blocks"] = diff
            rec_["active_rows_rep"] = [list(map(str, r)) for r in act_rows(pa)]
            rec_["active_rows_vs"] = [list(map(str, r)) for r in act_rows(pb)]
            rec_["active_rows_differ"] = act_rows(pa) != act_rows(pb)
            # NEW λ117: the direction-level residue structure (§9)
            dA = all_dirs(pa, canonA["2"][0])
            dB = all_dirs(pb, canonB["2"][0])
            aA = active_dirs(canonA["2"][0], F(2))
            aB = active_dirs(canonB["2"][0], F(2))
            rec_["direction_structure"] = {
                "canon2_active_dirs_rep": [list(map(str, d)) for d in aA],
                "canon2_active_dirs_vs": [list(map(str, d)) for d in aB],
                "rep_active_dirs_absent_in_vs": [list(map(str, d)) for d in aA if d not in dB],
                "vs_active_dirs_absent_in_rep": [list(map(str, d)) for d in aB if d not in dA],
            }

        # ---- classification per the frozen verdict logic (extended)
        connC = tiers["C"].get("connected") and tiers["C"].get("verified", False)
        conn4 = tiers["4"].get("connected") and tiers["4"].get("verified", False)
        conn2 = tiers["2"].get("connected") and tiers["2"].get("verified", False)
        if connC:
            rec_["extended_verdict"] = "CONNECTED-ALL-TIERS"
            stats["CONNECTED@C"] += 1
        elif conn4 or conn2:
            rec_["extended_verdict"] = "SCOPE-ARTIFACT-(b)"
            rec_["wider_tier_chain"] = "tier4" if conn4 else "tier2"
            stats["SCOPE-ARTIFACT@C"] += 1
        else:
            if rec_["f_box_constant"]:
                rec_["extended_verdict"] = "UNCONNECTED-DEGENERATE (never a witness)"
            else:
                rec_["extended_verdict"] = "WITNESS-CANDIDATE-(a)"
            stats["UNCONNECTED@C"] += 1
        if tiers["2"].get("connected"):
            stats["CONNECTED@2"] += 1
        # λ109 frozen classification (cohort identity, read-only)
        rec_["l109_verdict"] = l109_pairs[idx].get("verdict")
        rec_["r_used"] = {t: (tiers[t].get("r_steps") or 0) for t in ("C", "4", "2")}
        rec_["d_used"] = {t: (tiers[t].get("d_steps") or 0) for t in ("C", "4", "2")}

        # ---- NEW λ123: the D-residue structure re-recording (§8
        # BAR-RESIDUE-2: for every pair still unconnected at ALL tiers
        # under the D-extended inventory, record per offending unit —
        # a box-active canon direction absent from the other side's
        # reachable states — whether the unit's active side is
        # box-VISIBLE to a live reader (direction-essential: no pure
        # D-move can touch its contribution) or masked.
        if not (connC or conn4 or conn2):

            def _nd(u):
                k = first_nonzero(u)
                if k is None:
                    return tuple(u)
                c = F(1) / abs(u[k])
                return tuple(c * x for x in u)

            dres = []
            MtR = F(2)
            for side, cstate, odirs in (
                    ("rep", canonA["2"][0], all_dirs(pb, canonB["2"][0])),
                    ("vs", canonB["2"][0], all_dirs(pa, canonA["2"][0]))):
                for i in range(2):
                    a = (cstate[0][i][0], cstate[0][i][1])
                    if a == (F(0), F(0)):
                        continue
                    if l1_maxz(row3_l1(cstate, i), MtR) <= 0:
                        continue  # not box-active at the ground-truth box
                    if _nd(a) in odirs:
                        continue  # direction reachable on the other side
                    vis = False
                    for j in range(2):
                        if cstate[4][j] == 0 or cstate[2][j][i] == 0:
                            continue
                        if vis_nonempty(cstate, i, j, MtR):
                            vis = True
                            break
                    dres.append({
                        "side": side, "unit": i,
                        "row3": [str(v) for v in row3_l1(cstate, i)],
                        "dir": [str(v) for v in _nd(a)],
                        "visible_to_live_reader_at_2": bool(vis),
                        "obstruction": ("direction-essential (offending unit "
                                        "box-VISIBLE to a live reader: no pure "
                                        "D-move can touch its contribution)"
                                        if vis else
                                        "masked (D-KILL/D-MATCH admissible in "
                                        "principle; no verified meet within "
                                        "the frozen bridge scope)")})
            rec_["d_residue_structure"] = dres

        # ---- NEW λ128 (B7): the λ123 R+D baseline per-pair
        # cross-check (§7 — the frozen λ123 verdicts + per-tier R+D
        # statuses byte-reproduced against the frozen results file,
        # read-only, BEFORE any M-bridge result is read)
        l12p = l123_pairs[idx]
        rec_["l123_rd_mismatch"] = []
        for t in ("C", "4", "2"):
            frozen_conn = bool(l12p["tiers"][t].get("connected"))
            mine = bool(rec_["tiers"][t].get("rd_only_connected"))
            if frozen_conn != mine:
                rec_["l123_rd_mismatch"].append(t)
                print(f"  L123 R+D BASELINE MISMATCH at pair {idx} tier {t}: "
                      f"frozen={frozen_conn} mine={mine}", flush=True)
                fail_hard.append(("l123_baseline", f"pair {idx} tier {t}"))
        if (l12p.get("extended_verdict") or "") != (rec_.get("extended_verdict") or ""):
            rec_["l123_verdict_mismatch"] = True
            print(f"  L123 VERDICT MISMATCH at pair {idx}: "
                  f"frozen={l12p.get('extended_verdict')} "
                  f"mine={rec_.get('extended_verdict')}", flush=True)
            fail_hard.append(("l123_verdict", f"pair {idx}"))
        RES["pairs"].append(rec_)

        if (idx + 1) % 10 == 0:
            print(f"[{time.time()-t0:.1f}s] pair {idx+1}/{len(pairs)} processed "
                  f"(connected@C so far: {stats['CONNECTED@C']})", flush=True)

    # ---- summary + the frozen bars (§9), read exactly as frozen
    RES["summary"] = {
        "pairs": len(pairs),
        "connected_atlasC": stats["CONNECTED@C"],
        "connected_atlas2": stats["CONNECTED@2"],
        "unconnected_atlasC": stats["UNCONNECTED@C"],
        "scope_artifact_atlasC": stats["SCOPE-ARTIFACT@C"],
        "stats": dict(stats),
        "chain_move_census": dict(move_census),
        "bridge_R_D_uses": dict(bridge_move_census),
        "hardest_chain": None if hardest is None else
            {"len": hardest[0], "pair_index": hardest[1], "tier": hardest[2]},
    }
    lens = [c[0] for c in chain_lengths]
    RES["summary"]["chain_lengths"] = {
        "min": min(lens) if lens else None, "max": max(lens) if lens else None,
        "mean": (sum(lens) / len(lens)) if lens else None,
    }

    # cohorts (λ109 frozen membership, cross-checked)
    strict = [r for r in RES["pairs"] if r["fk_differs"]]
    witnesses = [r for r in RES["pairs"]
                 if r["l109_verdict"] == "WITNESS-CANDIDATE-(a)"]
    degenerate = [r for r in RES["pairs"]
                  if (r["l109_verdict"] or "").startswith("UNCONNECTED-DEGENERATE")]
    unconnected21 = witnesses + degenerate
    RES["summary"]["cohorts"] = {
        "strict54": len(strict), "witnesses14": len(witnesses),
        "degenerate7": len(degenerate), "unconnected21": len(unconnected21),
    }
    print(f"cohorts: strict={len(strict)} witnesses={len(witnesses)} "
          f"degenerate={len(degenerate)}", flush=True)

    # ---- NEW λ123: the R-only λ117-baseline reproduction numbers (§7
    # gate; MUST equal the frozen λ117 numbers from the identical R-only
    # machinery: connected@C 37, scope@C 40, unconnected@C 14,
    # strict-54 5, witness kills 7/14 at 74,76,77,80,83,84,89)
    def _r_conn_v(r, t):
        tv = r["tiers"][t]
        return bool(tv.get("r_only_connected") and tv.get("verified", False)
                    and tv.get("via") in ("canon", "BFS", "rbridge"))

    r_connC = len([r for r in RES["pairs"] if _r_conn_v(r, "C")])
    r_scopeC = len([r for r in RES["pairs"]
                    if (not _r_conn_v(r, "C"))
                    and (_r_conn_v(r, "4") or _r_conn_v(r, "2"))])
    r_unconnC = len(RES["pairs"]) - r_connC - r_scopeC
    r_strictC = len([r for r in strict if _r_conn_v(r, "C")])
    r_wit_killed = sorted(r["i"] for r in witnesses if any(
        r["tiers"][t].get("via") == "rbridge"
        and r["tiers"][t].get("verified")
        and (r["tiers"][t].get("r_steps") or 0) >= 1
        for t in ("C", "4", "2")))
    l117_expected = {"connected_atlasC": 37, "scope_artifact_atlasC": 40,
                     "unconnected_atlasC": 14, "strict54": 5,
                     "witness_kills": [74, 76, 77, 80, 83, 84, 89]}
    l117_baseline_ok = (r_connC == 37 and r_scopeC == 40 and r_unconnC == 14
                        and r_strictC == 5
                        and r_wit_killed == l117_expected["witness_kills"])
    if not SMOKE and not l117_baseline_ok:
        print("  L117 BASELINE NUMBERS DO NOT REPRODUCE — LOUD FAIL: "
              f"connected@C={r_connC} scope@C={r_scopeC} "
              f"unconnected@C={r_unconnC} strict54={r_strictC} "
              f"kills={r_wit_killed}", flush=True)
        fail_hard.append(("l117_baseline_numbers",
                          f"C={r_connC} scope={r_scopeC} "
                          f"unconn={r_unconnC} strict={r_strictC} "
                          f"kills={r_wit_killed}"))
    elif SMOKE:
        print("  (SMOKE: partial pair set — the λ117 baseline numbers "
              "are only checkable in the full run)", flush=True)
    RES["summary"]["r_only_baseline_lambda117"] = {
        "connected_atlasC": r_connC, "scope_artifact_atlasC": r_scopeC,
        "unconnected_atlasC": r_unconnC,
        "strict54_connected_atlasC": r_strictC,
        "witness_kills": r_wit_killed, "expected": l117_expected,
        "reproduces": bool(l117_baseline_ok),
    }

    # ---- NEW λ128 (B7): the R+D λ123-baseline reproduction numbers
    # (§7 BINDING gate; MUST equal the frozen λ123 numbers from the
    # identical R+D machinery — connected@C 37, scope@C 45,
    # unconnected@C 9, connected@2 82, witness kills 12/14 — read
    # BEFORE any M-bridge result; also byte-checked against the
    # frozen λ123 results file, read-only)
    def _rd_conn_v(r, t):
        tv = r["tiers"][t]
        return bool(tv.get("rd_only_connected")
                    and tv.get("verified", False)
                    and tv.get("via") in ("canon", "BFS", "rbridge",
                                          "dbridge"))

    rd_connC = len([r for r in RES["pairs"] if _rd_conn_v(r, "C")])
    rd_scopeC = len([r for r in RES["pairs"]
                     if (not _rd_conn_v(r, "C"))
                     and (_rd_conn_v(r, "4") or _rd_conn_v(r, "2"))])
    rd_unconnC = len(RES["pairs"]) - rd_connC - rd_scopeC
    rd_conn2 = len([r for r in RES["pairs"] if _rd_conn_v(r, "2")])
    rd_wit_killed = sorted(r["i"] for r in witnesses if any(
        r["tiers"][t].get("rd_only_connected")
        and r["tiers"][t].get("verified", False)
        for t in ("C", "4", "2")))
    rd_residue = sorted(r["i"] for r in RES["pairs"] if not any(
        r["tiers"][t].get("rd_only_connected")
        and r["tiers"][t].get("verified", False)
        for t in ("C", "4", "2")))
    l123_expected = {
        "connected_atlasC": 37, "scope_artifact_atlasC": 45,
        "unconnected_atlasC": 9, "connected_atlas2": 82,
        "witness_kills": [74, 76, 77, 79, 80, 82, 83, 84, 85, 86, 89, 90],
        "residue": [17, 20, 21, 32, 48, 63, 70, 87, 88]}
    l123_file = {
        "connected_atlasC": l123["summary"]["connected_atlasC"],
        "scope_artifact_atlasC": l123["summary"]["scope_artifact_atlasC"],
        "unconnected_atlasC": l123["summary"]["unconnected_atlasC"],
        "connected_atlas2": l123["summary"]["connected_atlas2"]}
    l123_baseline_ok = (
        rd_connC == 37 and rd_scopeC == 45 and rd_unconnC == 9
        and rd_conn2 == 82 and rd_wit_killed == l123_expected["witness_kills"]
        and rd_residue == l123_expected["residue"]
        and all(l123_file[k] == l123_expected[k] for k in l123_file))
    if not SMOKE and not l123_baseline_ok:
        print("  L123 R+D BASELINE NUMBERS DO NOT REPRODUCE — LOUD FAIL: "
              f"connected@C={rd_connC} scope@C={rd_scopeC} "
              f"unconnected@C={rd_unconnC} connected@2={rd_conn2} "
              f"kills={rd_wit_killed} residue={rd_residue}", flush=True)
        fail_hard.append(("l123_baseline_numbers",
                          f"C={rd_connC} scope={rd_scopeC} "
                          f"unconn={rd_unconnC} conn2={rd_conn2} "
                          f"kills={rd_wit_killed} residue={rd_residue}"))
    elif SMOKE:
        print("  (SMOKE: partial pair set — the λ123 R+D baseline numbers "
              "are only checkable in the full run)", flush=True)
    RES["summary"]["rd_baseline_lambda123"] = {
        "connected_atlasC": rd_connC, "scope_artifact_atlasC": rd_scopeC,
        "unconnected_atlasC": rd_unconnC, "connected_atlas2": rd_conn2,
        "witness_kills": rd_wit_killed, "residue": rd_residue,
        "expected": l123_expected, "frozen_file": l123_file,
        "reproduces": bool(l123_baseline_ok),
    }

    # BAR-VACUOUS-CHARACTERIZATION (§8, four gates, stream + batteries)
    st = STREAMD
    stream_ok = not any(f[0] == "stream" for f in fail_hard)
    gate1 = stream_ok and st.get("corroboration_failures") == 0
    n_rej = st.get("rejected", 0)
    n_dcx = len(st.get("d_counterexamples", []))
    n_unres = st.get("d_candidates", 0) - st.get("d_escalations", 0)
    gate2 = stream_ok and n_unres == 0 and (
        (st.get("necessity_mismatch_at_vertex", 0) + n_dcx) == n_rej)
    gate3 = stream_ok and st.get("vis_failures") == 0
    gate4 = (not BATT.get("FAILS")) and (not RES.get("battery_hard_failures"))
    BAR_VAC = bool(gate1 and gate2 and gate3 and gate4)

    # BAR-KILL-2 (fires iff >= 1 of the two direction-obstructed pairs
    # (86, 88) connects at any declared tier, chain verified)
    kill2 = {}
    for r in RES["pairs"]:
        if r["i"] in (86, 88):
            kill2[str(r["i"])] = {t: {
                "connected": bool(r["tiers"][t].get("connected")),
                "verified": bool(r["tiers"][t].get("verified")),
                "via": r["tiers"][t].get("via")}
                for t in ("C", "4", "2")}
    kill2_hit = [i for i in (86, 88) if str(i) in kill2 and any(
        kill2[str(i)][t]["connected"] and kill2[str(i)][t]["verified"]
        for t in ("C", "4", "2"))]
    BAR_KILL2 = bool(len(kill2_hit) >= 1)

    # BAR-RESIDUE-2 (fires iff >= 1 of the λ117 residue pairs remains
    # unconnected at ALL declared tiers under the D-extended inventory;
    # "connected" = the census convention: connected AND two-engine
    # verified; found-but-unverified chains are recorded loudly, never
    # silently dropped)
    residue2 = [r["i"] for r in unconnected21 if not any(
        (r["tiers"][t].get("connected")
         and r["tiers"][t].get("verified", False))
        for t in ("C", "4", "2"))]
    residue2_found_unverified = [r["i"] for r in unconnected21 if (
        not any((r["tiers"][t].get("connected")
                 and r["tiers"][t].get("verified", False))
                for t in ("C", "4", "2")))
        and any(r["tiers"][t].get("connected") for t in ("C", "4", "2"))]
    if residue2_found_unverified:
        print(f"  RESIDUE NOTE: found-but-UNVERIFIED D-bridge chains at "
              f"pairs {residue2_found_unverified} — recorded loudly, not "
              f"counted as connected (the census convention)", flush=True)
    BAR_RES2 = bool(len(residue2) >= 1)

    RES["bars"] = {
        "BAR-VACUOUS-CHARACTERIZATION": {
            "FIRES": BAR_VAC,
            "gates": {
                "gate1_admitted_f_equal": {
                    "corroboration_failures": st.get("corroboration_failures"),
                    "ok": bool(gate1)},
                "gate2_rejected_mismatch_or_D": {
                    "rejected": n_rej,
                    "necessity_vertex_mismatches":
                        st.get("necessity_mismatch_at_vertex"),
                    "d_counterexamples": n_dcx,
                    "unresolved_capped": n_unres,
                    "d_escalations": st.get("d_escalations"),
                    "ok": bool(gate2)},
                "gate3_admitted_pass_V": {
                    "vis_failures": st.get("vis_failures"),
                    "admission_tags": st.get("tags"),
                    "ok": bool(gate3)},
                "gate4_batteries": {
                    "battery_fails": BATT.get("FAILS", []),
                    "hard_failures": RES.get("battery_hard_failures", []),
                    "ok": bool(gate4)},
                "stream_ok": stream_ok,
            },
            "reading": "fires iff the C-D* characterization is machine-verified "
                       "at stream scale on the declared scope: ALL FOUR gates "
                       "hold — (1) every admitted instance f-equal on its box: "
                       "0 corroboration failures; (2) every rejected instance "
                       "exhibits a constructive f-mismatch point OR is a "
                       "recorded (D) counterexample (f-equal with per-reader "
                       "violation); (3) every admitted instance passes the (V) "
                       "classifier — the NON-VACUOUS admission set is EMPTY, "
                       "each tagged type (i) or (ii); (4) all batteries "
                       "T1'-T6' pass; falsified iff any gate fails (a gate-3 "
                       "failure = a genuinely nontrivial admission = C-D* "
                       "refuted = a new phenomenon, reported as the stronger "
                       "outcome)",
        },
        "BAR-KILL-2": {
            "FIRES": BAR_KILL2, "hit_indices": kill2_hit,
            "per_pair": kill2,
            "reading": "fires iff >= 1 of the two direction-obstructed pairs "
                       "(86, 88) connects under the extended inventory "
                       "(D-family + the λ117 R-family + the λ109 inventory) at "
                       "any declared tier (Atlas-C / 4 / 2), every chain step "
                       "two-engine-verified (0 disagreements), every D-step "
                       "certificate re-checked at the forward before-state; "
                       "falsified iff neither connects",
        },
        "BAR-RESIDUE-2": {
            "FIRES": BAR_RES2, "count": len(residue2),
            "residue_indices": residue2,
            "found_but_unverified": residue2_found_unverified,
            "d_residue_structures": {str(r["i"]): r.get("d_residue_structure")
                                      for r in RES["pairs"]
                                      if r["i"] in residue2
                                      and r.get("d_residue_structure")},
            "reading": "fires iff >= 1 of the 14 λ117 residue pairs (79, 82, "
                       "85, 86, 87, 88, 90 + 17, 20, 21, 32, 48, 63, 70) "
                       "remains unconnected at ALL declared tiers under the "
                       "extended inventory within the frozen bridge scope; the "
                       "residue structure is re-recorded exactly "
                       "(direction-essential vs masked per offending unit); "
                       "every residue verdict carries the explicit (D) caveat "
                       "that sum-cancelling moves are outside the declared "
                       "decoupled admission; falsified iff the residue is 0",
        },
        "verdict_order": "VACUOUS-CHARACTERIZATION (the characterization), "
                         "KILL-2 (the residue attack), RESIDUE-2 (the "
                         "program continuation)",
    }

    # ---- NEW λ128 (B7): PASS 2 — the M-bridge census extension (§7
    # frozen): the census connectivity test per (pair, tier) is NOW
    # canon-equal OR λ109 BFS-meet OR λ117 R-bridge OR λ123 D-bridge
    # OR M-bridge, within the frozen scopes.  Runs ONLY at (pair,
    # tier) where the R+D census is unconnected — the λ117/λ123
    # baselines already gated above, so NO M-bridge result has been
    # read until here.  Caps loud, never silent; every found chain
    # two-engine-verified (E1+E2+E3 per step, verify_chain); every
    # M-step's C-M certificate machine-RE-CHECKED from the serialized
    # before-params at the FORWARD before-state (verify_m_records —
    # the inv:R/inv:D lesson applied as inv:M); R/D steps inside
    # re-checked as in pass 1.
    print(f"[{time.time()-t0:.1f}s] === PASS 2: THE M-BRIDGE EXTENSION "
          f"(the R+D+M census) ===", flush=True)
    m_bridge_calls = 0
    for idx2, pr2 in enumerate(pairs):
        rec_2 = RES["pairs"][idx2]
        ea2, eb2 = endpoint(*pr2["rep"]), endpoint(*pr2["vs"])
        pa2, pb2 = ea2["params"], eb2["params"]
        for tier in ("C", "4", "2"):
            tv = rec_2["tiers"][tier]
            if (tv.get("rd_only_connected")
                    and tv.get("verified", False)):
                continue
            mfound, mchain, minfo = m_bridge(pa2, pb2, tier)
            m_bridge_calls += 1
            tv["m_bridge"] = minfo
            if (minfo.get("adm_capped") or minfo.get("canon_capped")
                    or minfo.get("state_capped_A")
                    or minfo.get("state_capped_B")):
                print(f"  M-BRIDGE CAP (loud, never silent): pair "
                      f"{rec_2['i']} tier {tier}: "
                      f"adm={minfo.get('admission_checks')} "
                      f"(capped={minfo.get('adm_capped')}) "
                      f"canon={minfo.get('canon_calls')} "
                      f"(capped={minfo.get('canon_capped')}) "
                      f"state-capped A/B="
                      f"{minfo.get('state_capped_A')}/"
                      f"{minfo.get('state_capped_B')} "
                      f"m_admitted={minfo.get('m_admitted')} "
                      f"m_dead={minfo.get('m_dead')}", flush=True)
            if mfound:
                okc, steps = verify_chain(mchain, tier)
                okm, mrecs = verify_m_records(mchain, tier)
                rec_2["m_bridge_record_rechecks_" + tier] = mrecs
                certs_ok = True
                for r2 in mchain:
                    if r2["t"] in ("R", "inv:R"):
                        src = (deser(r2["b"]) if r2["t"] == "R"
                               else deser(r2["a"]))
                        ok2, _ = admit_R(src, r2["unit"], F(r2["beta"]),
                                         tier)
                        r2["recheck"] = {"admitted": bool(ok2),
                                         "via": r2["t"]}
                        if not ok2:
                            certs_ok = False
                    elif r2["t"] in ("D", "inv:D"):
                        src = (deser(r2["b"]) if r2["t"] == "D"
                               else deser(r2["a"]))
                        ok2, _ = d_admit(src, r2["unit"],
                                         (F(r2["ap"][0]), F(r2["ap"][1])),
                                         F(r2["bp"]), tier)
                        r2["recheck"] = {"admitted": bool(ok2),
                                         "via": r2["t"]}
                        if not ok2:
                            certs_ok = False
                msteps_n = len([r for r in mchain
                                if r["t"] in ("M", "inv:M")])
                tv.update({"connected": True, "via": "mbridge",
                           "verified": bool(okc and okm and certs_ok),
                           "chain_len": len(mchain),
                           "m_steps": msteps_n})
                if okc and okm and certs_ok:
                    chain_lengths.append((len(mchain), rec_2["i"], tier))
                    for st in steps:
                        move_census[st["move"]] += 1
                        if st["move"] in ("M", "inv:M", "R", "inv:R",
                                          "D", "inv:D"):
                            bridge_move_census[st["move"]] += 1
                    if hardest is None or len(mchain) > hardest[0]:
                        hardest = (len(mchain), rec_2["i"], tier)
                    rec_2["chain_mbridge_" + tier] = mchain
                else:
                    print(f"  M-BRIDGE CHAIN FAILED VERIFICATION (loud, "
                          f"recorded, NOT counted as connected — the "
                          f"census convention): pair {rec_2['i']} tier "
                          f"{tier}: chain_ok={okc} m_certs_ok={okm} "
                          f"rd_certs_ok={certs_ok}", flush=True)
        if (idx2 + 1) % 10 == 0:
            print(f"[{time.time()-t0:.1f}s] M-bridge pass 2: pair "
                  f"{idx2+1}/{len(pairs)} done ({m_bridge_calls} bridge "
                  f"calls so far)", flush=True)

    # ---- NEW λ128 (B7): the EXTENDED census verdicts (R+D+M) — §7
    # frozen: every non-connection verdict is the frozen wording with
    # the explicit (D) caveat
    D_CAVEAT = ("not connected within the declared extended inventory + "
                "frozen bridge scope, modulo the (D) admission gap "
                "(machine-established for R and D in λ117/λ123; the "
                "designed probes of T6″ target it for M)")
    mstats = defaultdict(int)
    for r in RES["pairs"]:
        for t in ("C", "4", "2"):
            if not r["tiers"][t].get("connected"):
                r["tiers"][t]["non_connection_verdict"] = D_CAVEAT
        connC = (r["tiers"]["C"].get("connected")
                 and r["tiers"]["C"].get("verified", False))
        conn4 = (r["tiers"]["4"].get("connected")
                 and r["tiers"]["4"].get("verified", False))
        conn2 = (r["tiers"]["2"].get("connected")
                 and r["tiers"]["2"].get("verified", False))
        if connC:
            r["m_extended_verdict"] = "CONNECTED-ALL-TIERS"
            mstats["CONNECTED@C"] += 1
        elif conn4 or conn2:
            r["m_extended_verdict"] = "SCOPE-ARTIFACT-(b)"
            mstats["SCOPE-ARTIFACT@C"] += 1
        else:
            r["m_extended_verdict"] = D_CAVEAT
            r["m_unconnected_class"] = (
                "UNCONNECTED-DEGENERATE (never a witness)"
                if r["f_box_constant"] else "WITNESS-CANDIDATE-(a)")
            mstats["UNCONNECTED@C"] += 1
        if r["tiers"]["2"].get("connected"):
            mstats["CONNECTED@2"] += 1

    # ---- NEW λ128 (B7): the M-residue re-record (§8 BAR-RESIDUE-3):
    # every pair unconnected at ALL tiers under the extended
    # inventory (R+D+M) within the frozen bridge scope — which pairs,
    # which obstruction type NOW: kink-essential (provably immune to
    # the compensated family too: the exact Θ_j infeasibility
    # certificates) vs unabsorbable-degenerate vs canon-unmeeting vs
    # non-directional; every residue verdict carrying the explicit
    # (D) caveat.  DECLARED PROCEDURE (recorded): kink-essential is
    # decided by the EXACT Θ_j certificates at the declared
    # M-candidate positions from the canon-2 state — NEVER by the
    # (KV) clause, which the B6 stream battery refuted on the
    # coincident-wall stratum.  The A-130.3 residue split (informative
    # non-constant stratum vs constancy-stratum) is recorded
    # alongside the frozen 9-residue record (a reporting layer only —
    # the frozen bar reading is untouched).
    FROZEN_RESIDUE9 = [17, 20, 21, 32, 48, 63, 70, 87, 88]
    m_residue = sorted(r["i"] for r in RES["pairs"] if not any(
        r["tiers"][t].get("connected")
        and r["tiers"][t].get("verified", False)
        for t in ("C", "4", "2")))
    m_residue_outside9 = [i for i in m_residue
                          if i not in FROZEN_RESIDUE9]
    if m_residue_outside9:
        print(f"  M-RESIDUE NOTE (loud): pairs {m_residue_outside9} "
              f"OUTSIDE the frozen λ123 residue 9 are unconnected under "
              f"R+D+M — recorded, never silenced", flush=True)
    MtR = F(2)
    for r in RES["pairs"]:
        if r["i"] not in m_residue:
            continue
        r["constancy_stratum"] = bool(r["f_box_constant"])   # A-130.3
        if r["f_box_constant"]:
            r["m_residue_obstruction"] = (
                "unabsorbable-degenerate (never a witness; f "
                "box-constant — the constancy stratum)")
            if r["i"] == 70:
                r["note_A130_4"] = (
                    "pair 70's 'direction-essential' tag is a "
                    "declared-inventory datum (A-130.4): pair 70 is "
                    "constancy-stratum (f box-constant); its per-reader "
                    "tag never certifies f-level non-membership, exactly "
                    "as the standing (D) caveat requires")
            continue
        # informative stratum: per offending unit, the machine record
        pr3 = pairs[r["i"]]
        ea3, eb3 = endpoint(*pr3["rep"]), endpoint(*pr3["vs"])
        pa3, pb3 = ea3["params"], eb3["params"]
        ca3 = canon(pa3, "2")
        cb3 = canon(pb3, "2")

        def _nd3(u):
            k = first_nonzero(u)
            if k is None:
                return tuple(u)
            c = F(1) / abs(u[k])
            return tuple(c * x for x in u)

        mres_units = []
        for side, cstate, ostate, oparams in (
                ("rep", ca3[0], cb3[0], pb3),
                ("vs", cb3[0], ca3[0], pa3)):
            odirs = all_dirs(oparams, ostate)
            for i in range(2):
                a = (cstate[0][i][0], cstate[0][i][1])
                if a == (F(0), F(0)):
                    continue
                if l1_maxz(row3_l1(cstate, i), MtR) <= 0:
                    continue
                if _nd3(a) in odirs:
                    continue
                vis = any(cstate[4][j] != 0 and cstate[2][j][i] != 0
                          and vis_nonempty(cstate, i, j, MtR)
                          for j in range(2))
                kink_vis = []
                for j in range(2):
                    if cstate[4][j] == 0 or cstate[2][j][i] == 0:
                        continue
                    for (ap, bp) in (((F(1), F(0)), -(MtR + 1)),
                                     ((F(0), F(1)), -(MtR + 1))):
                        vo, _ = kvis_old(cstate, i, ap, bp, j, MtR)
                        if vo.startswith("kink-visible"):
                            kink_vis.append({
                                "reader": j, "verdict": vo,
                                "ap": [str(ap[0]), str(ap[1])],
                                "bp": str(bp)})
                            break
                cand_out = []
                any_feasible = False
                for (i2, ap, bp, kind, k) in m_candidates(cstate, ostate,
                                                          MtR):
                    if i2 != i:
                        continue
                    admitted, _, _, mcert = m_admit_candidate(
                        cstate, i2, ap, bp, MtR)
                    rth = mcert.get("readers_theta", {})
                    deads = {}
                    for j in range(2):
                        if (str(j) in rth
                                and not rth[str(j)].get("feasible")):
                            deads[str(j)] = (rth[str(j)]
                                             .get("infeasibility", {})
                                             .get("kind"))
                    cand_out.append({
                        "kind": kind,
                        "ap": [str(ap[0]), str(ap[1])], "bp": str(bp),
                        "admitted": bool(admitted),
                        "dead_readers": deads})
                    if admitted:
                        any_feasible = True
                if not vis:
                    obstruction = (
                        "canon-unmeeting (masked: no live reader sees "
                        "the offending unit — moves admissible in "
                        "principle; no verified meet within the frozen "
                        "bridge scope)")
                elif any_feasible:
                    obstruction = (
                        "contribution-visible-only (absorbable — the "
                        "registered escape live; no verified meet "
                        "within the frozen bridge scope)")
                else:
                    obstruction = (
                        "kink-essential (provably immune to the "
                        "compensated family too at the declared "
                        "candidate positions: every M-candidate dead "
                        "with the exact Θ_j infeasibility certificates "
                        "recorded)")
                mres_units.append({
                    "side": side, "unit": i,
                    "row3": [str(v) for v in row3_l1(cstate, i)],
                    "dir": [str(v) for v in _nd3(a)],
                    "visible_to_live_reader_at_2": bool(vis),
                    "kink_visible_readers": kink_vis,
                    "m_candidate_outcomes": cand_out,
                    "obstruction": obstruction})
        if mres_units:
            r["m_residue_structure"] = mres_units
        else:
            r["m_residue_obstruction"] = (
                "non-directional (no box-active canon direction absent "
                "on the other side within the declared inventory)")

    # ---- NEW λ128 (B7): the frozen §8 bars, read EXACTLY as frozen
    # (never re-worded); the three bars read independently at the
    # frozen thresholds; the headline order CHARACTERIZATION, KILL-3,
    # RESIDUE-3
    stm = STREAMM
    streamM_ok = not any(f[0] == "stream_M" for f in fail_hard)
    m_g1 = bool(streamM_ok and stm.get("corroboration_failures") == 0)
    n_rej_M = stm.get("rejected", 0)
    n_dcx_M = len(stm.get("d_counterexamples", []))
    n_out_M = stm.get("d_outside_detector", 0)
    m_g2 = bool(streamM_ok
                and stm.get("rejection_certificate_missing") == 0
                and (stm.get("necessity_mismatch_at_vertex", 0)
                     + n_dcx_M + n_out_M) == n_rej_M
                and sum(stm.get("tags", {}).values())
                == stm.get("admitted", 0))
    m_g3_empty = bool(streamM_ok and stm.get("kv_gate_failures") == 0)
    m_g4 = bool((not BATTM.get("FAILS"))
                and not any(f[0] == "batteries_M" for f in fail_hard))
    pos_control = bool(BATTM.get("SUMMARY", {}).get('T1"') == "PASS")
    BAR_CHAR_FIRES = bool(m_g1 and m_g2 and m_g3_empty and m_g4
                          and pos_control)

    kill3 = {}
    for r in RES["pairs"]:
        if r["i"] in (88, 70):
            kill3[str(r["i"])] = {t: {
                "connected": bool(r["tiers"][t].get("connected")),
                "verified": bool(r["tiers"][t].get("verified")),
                "via": r["tiers"][t].get("via")}
                for t in ("C", "4", "2")}
    kill3_hit = [i for i in (88, 70) if str(i) in kill3 and any(
        kill3[str(i)][t]["connected"] and kill3[str(i)][t]["verified"]
        for t in ("C", "4", "2"))]
    BAR_KILL3_FIRES = bool(len(kill3_hit) >= 1)

    residue3 = [i for i in m_residue if i in FROZEN_RESIDUE9]
    residue3_found_unverified = [
        r["i"] for r in RES["pairs"]
        if r["i"] in FROZEN_RESIDUE9
        and not any(r["tiers"][t].get("connected")
                    and r["tiers"][t].get("verified", False)
                    for t in ("C", "4", "2"))
        and any(r["tiers"][t].get("connected")
                for t in ("C", "4", "2"))]
    if residue3_found_unverified:
        print(f"  RESIDUE NOTE: found-but-UNVERIFIED chains at pairs "
              f"{residue3_found_unverified} — recorded loudly, NOT "
              f"counted as connected (the census convention)",
              flush=True)

    def _rrec(i):
        rr = next(r for r in RES["pairs"] if r["i"] == i)
        return rr

    residue3_split = {
        "informative_nonconstant": [
            i for i in residue3 if not _rrec(i)["f_box_constant"]],
        "constancy_stratum": [
            i for i in residue3 if _rrec(i)["f_box_constant"]]}
    BAR_RES3_FIRES = bool(len(residue3) >= 1)

    RES["bars"]["lambda128"] = {
        "BAR-CHARACTERIZATION": {
            "FIRES": BAR_CHAR_FIRES,
            "gates": {
                "gate1_admitted_f_equal": {
                    "corroboration_failures":
                        stm.get("corroboration_failures"),
                    "ok": m_g1},
                "gate2_rejected_certified_or_D": {
                    "rejected": n_rej_M,
                    "necessity_vertex_mismatches":
                        stm.get("necessity_mismatch_at_vertex"),
                    "d_counterexamples": n_dcx_M,
                    "d_outside_detector": n_out_M,
                    "rejection_certificate_missing":
                        stm.get("rejection_certificate_missing"),
                    "ok": m_g2},
                "gate3_KV_classifier": {
                    "kv_gate_failures": stm.get("kv_gate_failures"),
                    "non_degenerate_admitted_set_empty": m_g3_empty,
                    "ok": m_g3_empty,
                    "stronger_outcome_branch": (None if m_g3_empty else {
                        "count": stm.get("kv_gate_failures"),
                        "coincident_wall_stratum": True,
                        "reported_as": (
                            "the stronger outcome per the frozen "
                            "parenthetical: C-M's (KV) clause refuted "
                            "(the B6 coincident-wall stratum, "
                            "characterized in the dated layer)")})},
                "gate4_batteries_T1pp_T6pp": {
                    "summary": BATTM.get("SUMMARY"),
                    "fails": BATTM.get("FAILS", []),
                    "ok": m_g4},
                "positive_control_T1pp": {
                    "admitted_as_designed": pos_control,
                    "ok": pos_control},
                "stream_ok": streamM_ok,
                "stream_scope": stm.get("fallback"),
            },
            "reading": "fires iff: the compensated admission conditions "
                       "(C-M: ADM-M + ABS, with the structural KV/KV′/SAT "
                       "clauses) are machine-corroborated at stream "
                       "scale on the declared scope (§6): ALL "
                       "corroboration gates hold — (gate 1) every "
                       "admitted instance f-equal on its box: 0 "
                       "corroboration failures; (gate 2) every rejected "
                       "instance carries a constructive certificate "
                       "((KV) witness point with non-purity, or the "
                       "exact Θ_j infeasibility record) or is a recorded "
                       "(D) counterexample; (gate 3) the (KV) classifier "
                       "holds: the NON-DEGENERATE admitted set (admitted "
                       "instances with a nonempty KVis_old in a non-pure "
                       "outw-live reader) is EMPTY, every admitted "
                       "instance tagged with its stratum (SATURATED-REMIX "
                       "/ PURE-RE-KINK / MASKED / VACUOUS / REVIVAL / "
                       "OFF-BOX-KILL); (gate 4) all batteries T1″–T6″ "
                       "pass with their frozen expectations — AND the "
                       "saturated-remix positive control (T1″) is "
                       "admitted EXACTLY AS DESIGNED (the λ123 T4′(b) "
                       "instance absorbed with the designed compensation "
                       "among the solved witnesses). Falsified by any "
                       "admitted instance violating f-equality, or any "
                       "characterized subclass failing a designed probe, "
                       "or the positive control not admitted as "
                       "designed. (A gate-3 counterexample is recorded "
                       "honestly and reported as the stronger outcome per "
                       "the both-way convention: C-M's (KV) clause "
                       "refuted.)",
        },
        "BAR-KILL-3": {
            "FIRES": BAR_KILL3_FIRES, "hit_indices": kill3_hit,
            "per_pair": kill3,
            "reading": "fires iff: ≥ 1 of the DIRECTION-ESSENTIAL pairs "
                       "(88, 70) CONNECTS under the extended inventory "
                       "(R + D + M) at any declared tier (Atlas-C / 4 / "
                       "2), every chain step two-engine-verified (0 "
                       "disagreements), every M-step's C-M certificate "
                       "re-checked at the forward before-state → the "
                       "(V)-immune core begins to dissolve via the "
                       "Kahlert–Chua re-kinking mechanism. Falsified iff "
                       "neither connects.",
        },
        "BAR-RESIDUE-3": {
            "FIRES": BAR_RES3_FIRES, "count": len(residue3),
            "residue_indices": residue3,
            "found_but_unverified": residue3_found_unverified,
            "residue_split_A130_3": residue3_split,
            "residue_records": {str(i): {
                "verdict": _rrec(i).get("m_extended_verdict"),
                "class": _rrec(i).get("m_unconnected_class"),
                "constancy_stratum": _rrec(i).get("constancy_stratum"),
                "obstruction": _rrec(i).get("m_residue_obstruction"),
                "units": _rrec(i).get("m_residue_structure"),
                "D_caveat": D_CAVEAT,
                "note_A130_4": _rrec(i).get("note_A130_4")}
                for i in residue3},
            "reading": "fires iff: ≥ 1 of the λ123 residue pairs (the 9: "
                       "87, 88, 17, 20, 21, 32, 48, 63, 70) remains "
                       "UNCONNECTED at ALL declared tiers under the "
                       "extended inventory within the frozen bridge "
                       "scope → the program-continuation reading; the "
                       "residue is RE-RECORDED exactly (which pairs, "
                       "which obstruction type NOW — kink-essential "
                       "(provably immune to the compensated family too: "
                       "the exact Θ_j infeasibility certificates) vs "
                       "unabsorbable-degenerate vs canon-unmeeting vs "
                       "non-directional), every residue verdict carrying "
                       "the explicit (D) caveat. Falsified iff the "
                       "residue is 0 (recorded as the stronger outcome; "
                       "the bar as declared then fails and the failure is "
                       "reported as such).",
        },
        "verdict_order": "CHARACTERIZATION (the family's exactness), "
                         "KILL-3 (the direction-essential attack), "
                         "RESIDUE-3 (the program continuation)",
    }
    RES["summary"]["m_extended"] = {
        "stats": dict(mstats),
        "m_residue": m_residue,
        "m_residue_outside_frozen9": m_residue_outside9,
        "m_bridge_calls": m_bridge_calls,
        "m_bridge_move_census": dict(bridge_move_census),
        "m_bridge_hard_chain": None if hardest is None else
            {"len": hardest[0], "pair_index": hardest[1],
             "tier": hardest[2]},
    }
    RES["meta"]["bars_lambda128_frozen_at_commit"] = "8aa03b2"
    RES["meta"].update({
        "date": "2026-11-21", "seconds": time.time() - T,
        "bars_frozen_at_commit": "15f9073",
        "hard_failures": fail_hard,
        "smoke": SMOKE,
    })
    json.dump(RES, open(OUTD + "/results.json", "w"), indent=1, default=str)

    print("\n===== λ123 EXTENDED CENSUS SUMMARY (frozen bars, read exactly as frozen) =====")
    print(f"pairs: {len(pairs)}  connected@C: {stats['CONNECTED@C']}  "
          f"scope@C: {stats['SCOPE-ARTIFACT@C']}  "
          f"unconnected@C: {stats['UNCONNECTED@C']}  "
          f"connected@2: {stats['CONNECTED@2']}")
    print(f"R-only baseline (λ117 reproduction): connected@C={r_connC} "
          f"scope@C={r_scopeC} unconnected@C={r_unconnC} strict54={r_strictC} "
          f"kills={len(r_wit_killed)}/14 -> "
          f"{'REPRODUCES' if l117_baseline_ok else 'DOES NOT REPRODUCE (LOUD FAIL)'}")
    print(f"BAR-VACUOUS-CHARACTERIZATION: {'FIRES' if BAR_VAC else 'FALSIFIED'} "
          f"(gates g1={gate1} g2={gate2} g3={gate3} g4={gate4} "
          f"stream_ok={stream_ok})")
    print(f"BAR-KILL-2: {'FIRES' if BAR_KILL2 else 'FALSIFIED'} "
          f"(86/88 hits: {kill2_hit})")
    print(f"BAR-RESIDUE-2: {'FIRES' if BAR_RES2 else 'FALSIFIED'} "
          f"(residue {len(residue2)}/14: {residue2}; found-but-unverified: "
          f"{residue2_found_unverified})")

    # ---- NEW λ128 (B7): the extended census summary + the frozen §8
    # bars (headline order: CHARACTERIZATION, KILL-3, RESIDUE-3)
    rd_repro = ("REPRODUCES" if l123_baseline_ok
                else "DOES NOT REPRODUCE (LOUD FAIL)")
    print("\n===== λ128 EXTENDED CENSUS SUMMARY (R+D+M; the frozen §8 "
          "bars, read exactly as frozen) =====")
    print(f"R+D+M: connected@C: {mstats['CONNECTED@C']}  "
          f"scope@C: {mstats['SCOPE-ARTIFACT@C']}  "
          f"unconnected@C: {mstats['UNCONNECTED@C']}  "
          f"connected@2: {mstats['CONNECTED@2']}  "
          f"(m_bridge calls: {m_bridge_calls})")
    print(f"R+D baseline (λ123 reproduction): connected@C={rd_connC} "
          f"scope@C={rd_scopeC} unconnected@C={rd_unconnC} "
          f"connected@2={rd_conn2} kills={len(rd_wit_killed)}/14 "
          f"residue={rd_residue} -> {rd_repro}")
    print(f"BAR-CHARACTERIZATION: "
          f"{'FIRES' if BAR_CHAR_FIRES else 'NOT AS DECLARED'} "
          f"(gates g1={m_g1} g2={m_g2} g3-empty={m_g3_empty} "
          f"g4={m_g4} positive-control={pos_control}; stream scope: "
          f"{stm.get('fallback')})"
          + ("" if m_g3_empty else
             " — gate 3 took the STRONGER-OUTCOME branch: C-M's (KV) "
             "clause refuted on the coincident-wall stratum, "
             f"{stm.get('kv_gate_failures')} counterexamples recorded "
             f"honestly, never silenced (the frozen parenthetical)"))
    print(f"BAR-KILL-3: {'FIRES' if BAR_KILL3_FIRES else 'FALSIFIED'} "
          f"(88/70 hits: {kill3_hit})")
    print(f"BAR-RESIDUE-3: {'FIRES' if BAR_RES3_FIRES else 'FALSIFIED'} "
          f"(residue {len(residue3)}/9: {residue3}; A-130.3 split — "
          f"informative {residue3_split['informative_nonconstant']} vs "
          f"constancy {residue3_split['constancy_stratum']}; "
          f"found-but-unverified: {residue3_found_unverified})")
    for i in residue3:
        rr = _rrec(i)
        print(f"  residue pair {i}: "
              f"{rr.get('m_residue_obstruction') or '(per-unit: see below)'}"
              + (f" | note A-130.4: {rr['note_A130_4']}"
                 if rr.get("note_A130_4") else ""))
        for u in (rr.get("m_residue_structure") or []):
            print(f"    unit {u['side']}/{u['unit']}: visible="
                  f"{u['visible_to_live_reader_at_2']} "
                  f"kink_visible={bool(u['kink_visible_readers'])} "
                  f"->{u['obstruction']}")
    print(f"hard failures: {fail_hard}")
    print(f"DONE {time.time()-T:.0f}s (total {time.time()-t0:.0f}s)", flush=True)

if __name__ == "__main__":
    if __import__("os").environ.get("L128_SELFTEST", "") == "1":
        # PHASE B1 scratch mode: the tiny m_move/adm_m wiring self-test
        # ONLY (no batteries, no census, no bars read).
        _selftest_m()
        # PHASE B2: the Θ_j ABS decision wiring self-test (after the
        # B1 record; still no batteries, no census, no bars read).
        _selftest_abs()
        # PHASE B3: the KV/KV′/SAT wiring self-test (after the B1/B2
        # records; still no batteries, no census, no bars read).
        _selftest_kv()
        # PHASE B4: the M-bridge wiring self-test (after the B1/B2/B3
        # records; still no batteries, no census, no bars read).
        _selftest_mbridge()
        # PHASE B5: the formal M-family batteries T1″–T6″ (§6 frozen,
        # positive control first; still no census, no bars read).
        run_batteries_M()
    elif __import__("os").environ.get("L128_MSTREAM", "") == "1":
        # PHASE B6: the M stream battery's standalone FOREGROUND run
        # (§6 declared scope + pilot/projection/fallback; its OWN
        # process so the SINGLE-CALL rule holds — build_params() is
        # called exactly once, here; no census, no bars read).
        run_m_stream_foreground()
    else:
        try:
            main()
        except Exception:
            print("FATAL:\n" + traceback.format_exc(), flush=True)
            raise
