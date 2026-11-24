#!/usr/bin/env python3
"""exp-054 H016B EXECUTOR — the trained-differential certified
additive-separability census (the H ≡ 0 decision procedure on exp-024's
frozen 45-net trained cohort + matched random control).

REGISTERED **NOT LAUNCHED** (2026-11-21, before any census run; the only
execution sanctioned at registration is the §3.4 self-test battery via
`--selftest`).  Frozen prereg:
knowledge/frontiers/FH/PREREGISTRATION-H016B-EXP054.md @ d19659a
(binding; read it first).  The census runs ONLY when the orchestrator
flips LAUNCHED to True (a one-line queue edit after executor review)
and invokes `--launch` (the separate orchestrator launch act).
Serially within itself, best-effort nice; classified LIGHT-MINUTES by
the prereg §5 (first-hand probes at registration confirm: certificate
stages 0.10–0.49 s/net on the wall-rich witness nets).

=====================================================================
THE INSTRUMENT — exp-049's engine, IMPORTED UNMODIFIED (prereg §3.1)
=====================================================================
`run_exp049.py` (the λ85-ACCEPTED frozen instrument) is imported as a
library (first-hand module-safe: module-level count-asserts + frozen
loaders only, `__main__`-guarded) and reused VERBATIM: `net_cells`,
`arrangement_walls`, `strip_cuts`, `refine_certificate`,
`corroboration_slices`, `build_factor`, `factor_encode`,
`wall_hits_open_W`, `rect_family`, `rect_lb`, `FevalCache` (L1 law),
and the full §7.3 battery.  The geometry/certificate engines are NOT
re-derived (recorded reason: λ85-accepted frozen instrument; re-
derivation would FORK the instrument and destroy comparability with
the landed exp-049 random-side values).

The cohort is exp-024's conventions VERBATIM: census.py is imported
as a library (TASKS, ARCHS, TASK_SEED, make_task, train_mlp, rat,
rationalized_net, net_from_float, random_net, f_float, max_drift,
GRID, fix_output_bias; `reps`/`rp`/`tropics` chains verbatim).

Ground truth is `net_eval` (= `rp.forward`, b₃-correct) — NEVER
`route_eval` (prereg §3.2; pinned end-to-end by battery cases B2/B9).

=====================================================================
THE REGISTERED ADAPTATIONS D-A / D-B / D-C (prereg §3.1, ACCEPTED at
freeze d19659a — implemented EXACTLY as frozen)
=====================================================================
D-A (no per-net `reps.build` in the primary path):
  * M / n_cells cross-asserts → FROZEN-RECORD JOINS: the certificate's
    (M, n_cells) must EQUAL results-run3.json's per-net `M_box` /
    `n_cells`, and the rebuild's `final_mse` / `drift_f` must be
    byte-equal to the frozen record.  Stronger than the original
    cross-assert (pins cohort reproducibility); mismatch → assert
    class → VOID (recorded, never patched).
  * Region walls / kink-escape → the ARRANGEMENT wall set (already
    computed by the imported engine): kink-escape := NO ARRANGEMENT
    wall meets open W (subset-conservative; if it flags, f is provably
    affine on W and the D4 consistency assert carries).
  * `bytes_region` → LAZY `reps.build` for SEPARABLE nets ONLY (the
    byte-accounting consumer); the frozen wall-poor actuals govern it
    (each lazy build flagged if it exceeds its frozen `sec_convert`
    actual by > 2×).
D-B (primary normalization ν_H, the H component alone):
  ν_H := (‖H(f)‖∞|W / 4) / 8 = ‖H‖∞|W / 32  (PRIMARY, per-kink);
  β_H := (‖H(f)‖∞|B / 4) / (2M)             (SECONDARY, per-box).
  LB_rect|W is computed ONLY for nets whose lazy build ran (separable
  nets — where it is provably 0, Δ(f) ≡ 0 for separable f: asserted).
  Trained ν_H values are lower bounds of exp-049's full ν (a
  rect-dominant net would be understated); the spectrum ratio r is
  computed over ν_H consistently within the trained spectrum;
  cross-side comparisons carry this asymmetry in their wording.
D-C (cost gate): the 60 s/net cap applies to the CERTIFICATE stages
  (implemented over the whole per-net analysis pass, net_cells →
  factors — a superset of exp-049's stages 2–6, never more
  permissive); near-cap flag at 30 s.  The lazy builds are governed
  by the frozen per-net actuals (D-A), not by the 60 s cap.

=====================================================================
§2.3 THE TRANSFER LEMMA (implemented exactly as frozen-derived)
=====================================================================
Per net with float64-trained weights (each float64 an exact dyadic
rational) and f_rat := the rationalized net: for X = W = [−4,4]²
(ρ = 8) or X = D = [−2,2]² (ρ = 4), all exact Fractions:

    ε₁ := (ρ + 1)/512                       (|rat(v) − v| ≤ 1/512)
    A1_j := max over the 4 corners of X of |w¹_j·x + b¹_j|
    ε₂_k := (1/512)·Σ_j (A1_j + ε₁) + ε₁·Σ_j |w²_float,kj| + 1/512
    A2_k := Σ_j |w²_float,kj|·A1_j + |b²_k|
    δ_X := (1/512)·Σ_k (A2_k + ε₂) + ε₂·Σ_k |w³_k| + 1/512,
           with ε₂ := max_k ε₂_k

Then ‖f_rat − f_float‖∞,X ≤ δ_X (per-layer exact propagation: layer-1
affine sup bound + relu 1-Lipschitz; layer-2 triangle; linear output
— proof in the prereg §2.3, verified by the freeze review and pinned
by the hand-value battery case B3(i)).

Battery face (§2.3): the executor computes per net the EXACT grid
drift d* := max over the frozen 64×64 probe grid of |f_rat − f_float|
(BOTH sides exact: f_rat via net_eval on the rationalized net,
f_float via net_eval on the `net_from_float` net; grid points are
Fractions) and asserts d* ≤ δ_D (violation = arithmetic bug in the
lemma implementation → assert-class → VOID, never patched) and
d* ≤ 1/16 (the exact G-2 face; d* > 1/16 → attrition per the frozen
rule).

§2.4 transfer corollary (per-net OUTPUT, never a bar input):
  H is linear in g, |H(g)(x)| ≤ 4‖g‖∞, and H(s) ≡ 0 for separable s.
  * separable f_rat  ⟹  d_X(f_float) ≤ δ_X (f_rat itself a witness);
  * non-separable    ⟹  d_X(f_float) ≥ ‖H(f_rat)‖∞,X/4 − 2δ_X,
    MEANINGFUL iff h_X := ‖H(f_rat)‖∞,X > 8δ_X (reported per net for
    X ∈ {W, D} with exact values; meaningless recorded as such).

=====================================================================
§3.4 THE BATTERY (all must pass before any census output)
=====================================================================
B1  exp-049's full §7.3 battery VERBATIM (imported, unmodified).
B2  NEW b₃ ≠ 0 controls (mandatory — exp-049's controls all had
    b₃ = 0; NOTE first-hand at registration: 34/36 trained cohort
    nets have rat(b₃) ≠ 0 — xor4-a0-s0 / xor4-a0-s2 rationalize b₃
    to 0 from |b₃| < 1/512 floats; the controls pin the instrument,
    not a cohort claim):
    (i)  f = relu(x1) + relu(x2) + 7/13 CERTIFIED separable with the
         u-factor breakpoints [−M, 0, M] and slopes [0, 1] exactly as
         exp-049's control (i); the b₃ shift rides ONLY in the
         constant (the v-factor intercepts shift by exactly 7/13).
    (ii) the known-NON-separable mixed net + b₃ = 7/13 REJECTED with
         the SAME witness/H values as exp-049's control (ii) — H is
         translation-invariant in the additive constant:
         H(f+c)(x) = (f+c)(x) − (f+c)(x1,0) − (f+c)(0,x2) + (f+c)(0,0)
                   = H(f)(x) + c − c − c + c = H(f)(x).  ∎
B3  Transfer-machinery controls:
    (i)  a hand-built (float, rat) pair with hand-computed δ_D and
         δ_W (independent literal arithmetic in the case) — the
         executor's values must match exactly; plus the per-weight
         |rat(v) − v| ≤ 1/512 bound (achieved exactly on this pair);
         plus a brute exact-grid corroboration |f_rat − f_float| ≤ δ_D.
    (ii) the exact-drift asserts d* ≤ δ_D and d* ≤ 1/16 on ≥ 2 cohort
         nets, run through the SAME production functions the census
         uses.
B4  Cohort-join controls: ≥ 2 cohort nets' (final_mse, drift_f,
    M_box, n_cells) byte-equal to results-run3.json (production
    rebuild + production join path).
B5  Known-answer stratum control: bump-a0-s0 (frozen W = 0, affine)
    must CERTIFY separable with BOTH factors affine (0 interior
    breakpoints) — the C0 classification's end-to-end known answer,
    through the full production analyze (certificate + lazy build +
    byte accounting + W-join + probe-grid grid_check).
B6  Universe count contract (STOP-not-guess): 36 trained + 9 random =
    45; the W = 0 prior recomputed from the frozen record must equal
    the prereg §1 list; the per-net check-count contract machinery
    (the exp-024 G-3 discipline) runs on the battery slice.
B7  PRODUCTION-WRITER control (the exp-051 law): the battery slice
    goes through the SAME write_results_file the census calls, is
    reloaded, and its exact-string fields verified.  Red/green
    demonstrated at registration (deliberate default=str removal →
    TypeError → case fails; restored → green; see the λ96 report).
B8  λ92 routing-fidelity CONFIRMATION (should CONFIRM, not discover,
    the orchestrator's committed screen, c4cfc6b): the λ92
    sufficient-simple detector over the full 45-net cohort → exactly
    {fold-a0-s1} flagged (44/45 no-coincidence); the flagged net gets
    build + fix_output_bias + the frozen 64×64 probe-grid grid_check
    (0 fails expected — the orchestrator verified exactly clean).
B9  Ground-truth face: net_eval == an independent hand forward
    computation (literal Fraction arithmetic) on the b₃ ≠ 0 mixed
    control; and the routed rep WITHOUT fix_output_bias differs from
    net_eval by exactly b₃ (pinning why route_eval is banned).

=====================================================================
§6 THE λ92 RIDER (routing fidelity + the corrupt-net provisional rule)
=====================================================================
1. The PRIMARY certificate path touches reps.py ONLY via
   `canonical_line` (inside the imported arrangement_walls —
   sign-not-scale defect mode, SUPERSET-ERRING, safe per exp-049's
   frozen D1: extra cuts only refine strips) and `net_eval` (=
   rp.forward — ground truth, b₃-correct).  The λ92 defect sites
   (reps.py:185–188 / :198, the gluing adjacency) are NOT on the
   certificate path: certificate verdicts are mechanically
   independent of them.
2. Registered executor reading of §6 item 2 (documented for the
   second hand): the per-net fidelity face is the λ92
   sufficient-simple detector (seconds, all 45 nets) + the frozen
   64×64 probe-grid grid_check on EVERY net whose lazy build runs
   (separable nets) and on every detector-flagged net (build + grid
   check); a literal R.build-per-net reading is the SUPERSEDED
   naive ~7.6 h design the freeze header itself flags, and §5's own
   "≤ ~2 min all 45" cost line excludes it.  The full certified-box
   step-1/2 sweep stays DELEGATED to the exp-042 landing (§1
   companionship, non-duplicated); if a corrupt list exists at run
   time it is cross-referenced per net, else the full-box verdict is
   recorded as pending.
3. Corrupt-net rule (binding): any net flagged corrupt (probe-grid
   grid_check fails, exp-042-landing corrupt list, a C0/W=0
   divergence, or a W-join disagreement) is recorded, never silently
   dropped; ALL of its outputs are PROVISIONAL pending the R1+R3
   machinery repair and the post-repair re-run.  Byte accounting and
   the W=0 prior are the routing-dependent outputs and carry the
   provisional-pending flag per net regardless (expected to survive
   the repair — honest bookkeeping, not doubt in the certificate).
   The certificate verdict is EXPECTED to survive (defect-site-
   independent, item 1).

=====================================================================
§4 THE BARS (frozen; fired at RUN time on census output — the
executor computes and records the inputs, the classification, and
machine-readable branch verdicts; no post-hoc refinement)
=====================================================================
Strata (mechanical, certificate-driven, routing-free):
  C0 = separable AND both factors affine (0 interior breakpoints);
  C1 = separable, not C0, ≤ 1 interior breakpoint per factor
       (exp-049's collapse-explained criterion, verbatim);
  C2 = separable with some factor having ≥ 2 interior breakpoints;
  G  = certified non-separable, with exact witness, ν_H, β_H.
  S₀/S₁/S₂ = C0/C1/C2 counts among trained survivors; S_R =
  separable count among the matched random control (any class).

Gates (§4.2): drift-gate attrition (trained survivors < 24 or random
  survivors < 6 → NOT ANSWERABLE, recorded, parked — no bar
  adjudication over a short denominator); any VOID or CERT-INFEASIBLE
  net → MIXED (gate breach), census completes (safe_analyze rule);
  ≥ 5 trained kink-escapes → the spectrum sub-adjudication is
  un-adjudicable → MIXED; min ν_H = 0 over non-flagged trained G nets
  → ratio undefined → MIXED (no denominator games).

Branches (§4.3, ordered): 1 gate breach → MIXED (gate breach);
2 any matched-random C2 → MIXED (random-pocket new structure;
  random C0/C1 recorded, do not block); 3 S₂ ≥ 1 → MIXED (trained
  new-structure separable; the T1-teacher-is-C2 fact and frozen T1
  final_mse range [0.0132, 1.036] are pre-registered for the
  adjudicator); 4 S₁ ≥ 1 ∧ S₂ = 0 → S′F POCKET-SIDE
  FOLD-CONTINUATION (folds into F-C per the H016 record's
  pre-committed honesty line; NO new frontier); 5 S₁ = 0 ∧ S₂ = 0 →
  F′ sub-adjudication on the non-flagged trained G spectrum,
  r := max ν_H / min ν_H: r ≥ 4 → F′-INFORMATIVE, r < 4 → KILL (the
  one-line negative; H016B closes design-only-to-negative);
  6 any other outcome → MIXED.
Reading note (registered): the §4.3-item-1 "battery failure" sub-
trigger cannot co-occur with census output under the exp-049 G3
house pattern (battery MUST pass before any census output; a failed
battery aborts with nothing to adjudicate) — implemented as the G3
abort; the MIXED (gate breach) branch covers VOID / CERT-INFEASIBLE
and the adjudication-time §4.2 gates.

Registered secondaries (§4.4, reported, NO bars): three-way ν_H
spectrum comparison (trained G vs matched random vs the exp-049
28-net background 484/5) with the D-B asymmetry carried in wording;
per-task/per-arch breakdowns; mse–ν_H descriptive correlation; the
§2.4 transfer corollary per net; byte accounting per separable net
(bytes_sep vs bytes_region_e018_convention via the lazy build).
"""

import contextlib
import importlib.util
import io
import json
import os
import sys
import time
from fractions import Fraction as F
from itertools import combinations, product

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
EXP049 = os.path.join(ROOT, "experiments", "exp-049-h016-separability-census")
EXP024 = os.path.join(ROOT, "experiments", "exp-024-trained-net-scale-probe")
RESULTS_DIR = os.path.join(HERE, "results")
RESULTS_PATH = os.path.join(RESULTS_DIR, "results-e054.json")
BATTERY_SLICE_PATH = os.path.join(RESULTS_DIR,
                                  "results-e054-battery-slice.json")
RUN3_PATH = os.path.join(EXP024, "results", "results-run3.json")
PREREG = ("knowledge/frontiers/FH/PREREGISTRATION-H016B-EXP054.md"
          " @ d19659a")

WLO, WHI = F(-4), F(4)          # exp-038's frozen comparability box W
DLO, DHI = F(-2), F(2)          # the data box D (probe grid lives here)
G2_GATE = F(1, 16)              # the frozen G-2 drift gate (exact face)
CAP_SECONDS = 60                # D-C: per-net certificate-stage cap
NEAR_CAP_SECONDS = 30           # D-C: near-cap flag

# THE ORCHESTRATOR'S ONE-LINE FLIP (launch act = flip + `--launch`).
LAUNCHED = False

# the prereg §1 frozen W=0 prior list (cross-asserted against the
# frozen record at import and at census start — STOP, never guess):
PREREG_W0 = ["pwl3-a1-s0", "pwl3-a1-s2", "pwl3-a2-s1", "xor4-a2-s0",
             "xor4-a2-s2", "fold-a1-s1", "bump-a0-s0", "bump-a2-s2"]


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    # census.py reads sys.argv[1] at module level (RUN) — harmless
    # under any argv; exp-049's loader pattern (SystemExit-guarded).
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


# ---------------------------------------------------------------------
# the imported frozen instrument + cohort conventions (VERBATIM)
# ---------------------------------------------------------------------
e49 = _load("e49_lib", os.path.join(EXP049, "run_exp049.py"))
cen = _load("cen_lib", os.path.join(EXP024, "census.py"))
R = cen.R          # the census-chain reps (exp-024's own convention:
                   # build / grid_check / fix_output_bias / route_eval)
rp = e49.rp
net_eval = e49.net_eval   # GROUND TRUTH (b₃-correct); never route_eval

assert all(hasattr(e49, n) for n in (
    "net_cells", "arrangement_walls", "strip_cuts", "refine_certificate",
    "corroboration_slices", "build_factor", "factor_encode",
    "wall_hits_open_W", "rect_family", "rect_lb", "FevalCache",
    "battery", "analyze_net", "control_net_separable",
    "control_net_nonseparable")), "exp-049 engine import incomplete"
assert all(hasattr(cen, n) for n in (
    "TASKS", "ARCHS", "TASK_SEED", "make_task", "train_mlp", "rat",
    "rationalized_net", "net_from_float", "random_net", "f_float",
    "max_drift", "GRID", "fix_output_bias")), \
    "exp-024 census.py import incomplete"


def run3():
    """The frozen exp-024 records (results-run3.json) — module-level
    singleton; battery red/green mutates in-memory COPIES only."""
    global _RUN3
    try:
        return _RUN3
    except NameError:
        _RUN3 = json.load(open(RUN3_PATH))
        return _RUN3


def cohort_spec():
    """The frozen 45-net cohort spec: (tag, stratum, task, ai, si,
    seed) — 36 trained + 9 random, exactly per census.py's loops."""
    out = []
    for ti, task in enumerate(cen.TASKS):
        for ai, sizes in enumerate(cen.ARCHS):
            for si in range(3):
                out.append(("%s-a%d-s%d" % (task, ai, si), "trained",
                            task, ai, si, 1000 + 100 * ti + 10 * ai + si))
    for ai, sizes in enumerate(cen.ARCHS):
        for si in range(3):
            out.append(("rnd-a%d-s%d" % (ai, si), "random",
                        None, ai, si, 7000 + 10 * ai + si))
    return out


# ---------------------------------------------------------------------
# count contract (exp-024 G-3 discipline; prereg §3.4 item 6)
# ---------------------------------------------------------------------
N_CHECKS = [0]
FAILS = []


def check(cond, msg):
    N_CHECKS[0] += 1
    if not cond:
        FAILS.append(msg)
    return cond


def check_raise(cond, msg):
    """Assert-class AND counted: a failing join/coverage/LB-impossibility
    must VOID the affected net (prereg D-A: 'mismatch → assert-class →
    VOID, never patched') while remaining a counted contract check
    (the G-3 discipline).  Increments the count, then raises."""
    N_CHECKS[0] += 1
    if not cond:
        FAILS.append(msg)
        raise AssertionError(msg)
    return True


def expected_checks(records):
    """The per-net check-count contract, recomputed from the code's
    own structure (never guessed).  Counted checks per record:

      trained survivor:  final_mse, drift_f, d*<=delta_D, M, n_cells,
                          coverage = 6   (+1 LB_rect_W==0 if separable)
      random survivor:    drift_f, d*<=delta_D, M, n_cells,
                          coverage = 5   (+1 if separable)
      attrited trained:   final_mse, drift_f, d*<=delta_D = 3
      attrited random:    drift_f, d*<=delta_D = 2
      VOID:               the recorded checks_run (abnormal-path
                          exception, documented: an assert-class
                          divergence terminates the net's pass at the
                          failing check; the count of checks that ran
                          is recorded in the VOID record itself)

    plus the globals: universe counts (1), W0-prior equality (1),
    attrition integrity (1), and the contract check itself (+1).
    """
    exp = 3
    for rec in records:
        if rec.get("status") == "VOID":
            exp += rec.get("checks_run", 0)
            continue
        if rec.get("status") == "ATTRITED":
            exp += 3 if rec["stratum"] == "trained" else 2
            continue
        base = 6 if rec["stratum"] == "trained" else 5
        if rec.get("certificate", {}).get("separable"):
            base += 1
        exp += base
    return exp + 1


# ---------------------------------------------------------------------
# §2.3 the transfer machinery (exact Fractions throughout)
# ---------------------------------------------------------------------
def _corners(lo, hi):
    return ((lo, lo), (lo, hi), (hi, lo), (hi, hi))


def transfer_constants(Ws, bs, lo, hi):
    """The frozen §2.3 per-layer propagation constants for the box
    [lo,hi]², all exact Fractions from the FLOAT weights (each
    float64 an exact dyadic rational; F(float) is exact)."""
    rho = 2 * F(hi)                    # sup(|x1|+|x2|) = hi + hi
    eps1 = (rho + 1) / 512
    W1 = [[F(float(x)) for x in r] for r in Ws[0]]
    b1 = [F(float(x)) for x in bs[0]]
    A1 = []
    for j in range(len(W1)):
        best = F(0)
        for (cx, cy) in _corners(lo, hi):
            v = W1[j][0] * cx + W1[j][1] * cy + b1[j]
            if v < 0:
                v = -v
            if v > best:
                best = v
        A1.append(best)
    W2 = [[F(float(x)) for x in r] for r in Ws[1]]
    b2 = [F(float(x)) for x in bs[1]]
    eps2_k, A2 = [], []
    for k in range(len(W2)):
        s = sum(A1[j] + eps1 for j in range(len(W1)))
        eps2_k.append(s / 512
                      + eps1 * sum(abs(W2[k][j]) for j in range(len(W1)))
                      + F(1, 512))
        A2.append(sum(abs(W2[k][j]) * A1[j] for j in range(len(W1)))
                  + abs(b2[k]))
    eps2 = max(eps2_k)
    W3 = [F(float(x)) for x in Ws[2][0]]
    delta = (sum(A2[k] + eps2 for k in range(len(W2))) / 512
             + eps2 * sum(abs(w) for w in W3) + F(1, 512))
    return {"rho": rho, "eps1": eps1, "A1": A1, "eps2_k": eps2_k,
            "A2": A2, "eps2": eps2, "delta": delta}


def delta_box(Ws, bs, lo, hi):
    """δ_X (the production entry point — patchable, battery-pinned)."""
    return transfer_constants(Ws, bs, lo, hi)["delta"]


def exact_grid_drift(net_rat, net_float):
    """d* := max over the frozen 64×64 probe grid of |f_rat − f_float|,
    BOTH sides exact (net_eval on both nets; grid points Fractions)."""
    return max(abs(net_eval(net_rat, (a, b)) - net_eval(net_float, (a, b)))
               for a in cen.GRID for b in cen.GRID)


# ---------------------------------------------------------------------
# §2.4 corollary support: ‖H‖∞ over an arbitrary origin-symmetric
# box (vertex-exact on the refinement clipped to the box — the same
# argument as exp-049's hsup_W face, on the imported geometry engines)
# ---------------------------------------------------------------------
def h_sup_over_box(cells, U, V, fev, f00, lo, hi):
    """Exact ‖H‖∞ over [lo,hi]²: H is affine on every full-dim
    (cell × u-strip × v-strip) subregion; the sup of an affine
    function over a compact convex polygon is at a vertex; clip each
    subregion to the box (exact Sutherland–Hodgman, imported) and
    evaluate H at every vertex."""
    uc, vc = {}, {}

    def u(x):
        r = uc.get(x)
        if r is None:
            r = fev(x, F(0))
            uc[x] = r
        return r

    def v(y):
        r = vc.get(y)
        if r is None:
            r = fev(F(0), y)
            vc[y] = r
        return r

    hsup = F(0)
    for cons in cells:
        base = e49.ccw_order(e49.poly_vertices(cons))
        xs = [p[0] for p in base]
        ys = [p[1] for p in base]
        xmin, xmax = min(xs), max(xs)
        ymin, ymax = min(ys), max(ys)
        for i in range(len(U) - 1):
            if U[i + 1] < xmin or U[i] > xmax:
                continue
            for j in range(len(V) - 1):
                if V[j + 1] < ymin or V[j] > ymax:
                    continue
                q = e49.clip_halfplane(base, F(1), F(0), U[i + 1])
                q = e49.clip_halfplane(q, -F(1), F(0), -U[i])
                q = e49.clip_halfplane(q, F(0), F(1), V[j + 1])
                q = e49.clip_halfplane(q, F(0), -F(1), -V[j])
                q = e49.clip_halfplane(q, F(1), F(0), hi)
                q = e49.clip_halfplane(q, -F(1), F(0), -lo)
                q = e49.clip_halfplane(q, F(0), F(1), hi)
                q = e49.clip_halfplane(q, F(0), -F(1), -lo)
                if not e49.full_dim(q):
                    continue
                for p in q:
                    h = (fev(p[0], p[1]) - u(p[0]) - v(p[1]) + f00)
                    if h < 0:
                        h = -h
                    if h > hsup:
                        hsup = h
    return hsup


# ---------------------------------------------------------------------
# the λ92 sufficient-simple coincidence detector (template:
# audits/scratch-exp042-landing/detector-screen-45.py, generalized
# detectors re-implemented verbatim-in-content for the fidelity face)
# ---------------------------------------------------------------------
def _prop_ratio(t1, t2):
    lams = set()
    for a, b in zip(t1, t2):
        if a == 0:
            if b != 0:
                return None
            continue
        if b == 0:
            return None
        lams.add(b / a)
    return lams.pop() if len(lams) == 1 else None


def _masked_forms(W1, b1, W2, b2, s):
    forms = []
    for j in range(len(W2)):
        r0 = r1 = bb = F(0)
        for i in range(len(W1)):
            if s[i] == 1:
                w = W2[j][i]
                r0 += w * W1[i][0]
                r1 += w * W1[i][1]
                bb += w * b1[i]
        forms.append((r0, r1, bb + b2[j]))
    return forms


def detect_coincidences(net):
    """λ92 coincidence configurations of one net: (a) level-2
    proportional-DISTINCT masked-form pairs (regime-B class lines)
    with nonzero outw on both; (b) level-1 proportional rows (P2a)
    or zero rows (P2b).  NO coincidence ⇒ the region build is
    correct by the λ92 §2.5 sufficient-simple condition."""
    (W1, b1), (W2, b2), ([outw], _) = net.layers
    W1 = [[F(x) for x in r] for r in W1]
    b1 = [F(x) for x in b1]
    W2 = [[F(x) for x in r] for r in W2]
    b2 = [F(x) for x in b2]
    outw = [F(x) for x in outw]
    n1, n2 = len(W1), len(W2)
    rec = {"rb2": [], "lvl1": []}
    for s in product((0, 1), repeat=n1):
        fs = _masked_forms(W1, b1, W2, b2, s)
        for j, k in combinations(range(n2), 2):
            fj, fk = fs[j], fs[k]
            if (fj[0], fj[1]) == (0, 0) or (fk[0], fk[1]) == (0, 0):
                continue
            if outw[j] == 0 or outw[k] == 0:
                continue
            lam = _prop_ratio(fj, fk)
            if lam is not None and lam != 1:
                cs = [(outw[j], F(1)), (outw[k], lam)]
                A = sum(w * c for (w, c) in cs if c > 0)
                B = sum(w * c for (w, c) in cs if c < 0)
                rec["rb2"].append({"state": list(s), "pair": [j, k],
                                   "lam": str(lam), "A_eq_B": A == B})
    rows = [(F(W1[i][0]), F(W1[i][1]), F(b1[i])) for i in range(n1)]
    for i, k in combinations(range(n1), 2):
        ri, rk = rows[i], rows[k]
        if all(x == 0 for x in ri) or all(x == 0 for x in rk):
            rec["lvl1"].append({"pair": [i, k], "type": "P2b-zero-row"})
            continue
        if (ri[0], ri[1]) == (0, 0) or (rk[0], rk[1]) == (0, 0):
            continue
        kap = _prop_ratio(ri, rk)
        if kap is not None:
            rec["lvl1"].append({"pair": [i, k],
                                "type": "P2a kappa=%s" % kap})
    return rec


def exp042_corrupt_list():
    """Cross-reference hook (§6 item 2): if the exp-042 landing sweep
    has produced its corrupt list before exp-054 fires, return its
    parsed contents; else None (the full-box verdict stays pending,
    delegated to the exp-042 landing)."""
    for path in (
            os.path.join(ROOT, "experiments", "exp-042-h008-pocket-tilt",
                        "results", "exp042-results.json"),
            os.path.join(ROOT, "experiments", "exp-042-h008-pocket-tilt",
                        "exp042-results.json"),
            os.path.join(ROOT, "audits", "scratch-exp042-landing",
                         "corrupt-list.json"),
            os.path.join(ROOT, "audits", "scratch-exp042-landing",
                         "corrupt-list-45.json")):
        if os.path.exists(path):
            try:
                data = json.load(open(path))
                cl = data.get("corrupt_nets", data.get("corrupt", None))
                if cl is not None:
                    return {"path": path, "corrupt": cl}
            except Exception:
                continue
    return None


# ---------------------------------------------------------------------
# per-net PRODUCTION analysis (D-A/D-B/D-C; stages mirror exp-049's
# analyze_net with the registered substitutions)
# ---------------------------------------------------------------------
class CertInfeasible(Exception):
    """D-C: the per-net certificate-stage cap was exceeded."""
    def __init__(self, name, secs):
        Exception.__init__(self, "%s exceeded the %.0fs certificate "
                           "cap (%.1fs)" % (name, CAP_SECONDS, secs))
        self.name, self.secs = name, secs


def analyze_net_054(name, net, log, frozen=None, Ws=None, bs=None,
                    float_net=None, d_star=None, rec=None):
    """Full registered §2+§4 certification for one net through the
    D-A path: net_cells (imported engine) + frozen-record joins (no
    reps.build in the primary path), the imported certificate, the
    D-B normalizations, the §2.4 transfer outputs, and — for
    separable nets ONLY — the lazy build (byte accounting + LB_rect|W
    == 0 assert + W-join + probe-grid grid_check).

    Check semantics (frozen): the counted joins / coverage / LB-
    impossibility checks are ASSERT-CLASS — a failure VOIDs the net
    (prereg D-A), and is still a counted contract check; the engine
    impossibility asserts (corroboration slices, kink-escape
    consistency, factor reconstruction) are plain assert-class and
    uncounted.  Raises AssertionError (caller records VOID) or
    CertInfeasible (D-C cap)."""
    t0 = time.time()

    def elapsed():
        return time.time() - t0

    if rec is None:
        rec = {"net": name, "checks_run": 0, "certificate": {},
               "transfer": {}, "routing": {}}
    for _k in ("certificate", "transfer", "routing"):
        rec.setdefault(_k, {})

    def cnt(cond, msg):
        rec["checks_run"] += 1
        return check_raise(cond, msg)

    # ---- stage A: cells + frozen-record joins (D-A) ---------------
    cells, M = e49.net_cells(net)
    arr_walls = e49.arrangement_walls(cells)
    if frozen is not None:
        cnt(M == F(frozen["M_box"]),
            "%s: M join FAILED (%s != frozen %s)"
            % (name, M, frozen["M_box"]))
        cnt(len(cells) == frozen["n_cells"],
            "%s: n_cells join FAILED (%d != frozen %d)"
            % (name, len(cells), frozen["n_cells"]))
    rec["certificate"].update({
        "M": str(M), "n_cells": len(cells),
        "n_walls_arrangement": len(arr_walls)})

    # ---- stage B: strips + certificate + coverage (imported) ------
    U = e49.strip_cuts(arr_walls, M, 0)
    V = e49.strip_cuts(arr_walls, M, 1)
    fev = e49.FevalCache(net)
    f00 = fev(F(0), F(0))
    e49.corroboration_slices(U, V, fev)      # assert-class → VOID
    ref = e49.refine_certificate(cells, U, V, M, fev, f00)
    cnt(ref["area_total"] == (2 * M) ** 2,
        "%s: COVERAGE GATE area %s != (2M)^2"
        % (name, ref["area_total"]))
    separable = ref["witness"] is None

    # ---- stage C: D-B bounds + kink-escape (arrangement-based) ----
    lb_h = ref["hsup"] / 4
    lb_h_w = ref["hsup_w"] / 4
    nu_H = lb_h_w / 8                          # = ‖H‖∞|W / 32 (D-B)
    beta_H = lb_h / (2 * M)
    kink_escape = not any(e49.wall_hits_open_W(w) for w in arr_walls)
    if kink_escape:
        # D4 consistency (D-A): f affine on W ⇒ both |W maxima vanish
        assert lb_h_w == 0 and nu_H == 0, \
            "kink-escape flag inconsistent with nonzero |W H-bound"
    # §2.4 corollary support: h_W from the imported engine; h_D via
    # the exact clipped-vertex sup (h_W cross-checked in the battery)
    h_W = ref["hsup_w"]
    h_D = h_sup_over_box(cells, U, V, fev, f00, DLO, DHI)
    cert = rec["certificate"]
    cert.update({
        "separable": separable,
        "n_subregions_checked": ref["n_sub"],
        "strip_counts": {"U": len(U), "V": len(V)},
        "coverage_area_sum": str(ref["area_total"]),
        "coverage_ok": True,
        "hsup_B": str(ref["hsup"]), "hsup_W": str(ref["hsup_w"]),
        "hsup_D": str(h_D),
        "nu_H_per_kink_PRIMARY": str(nu_H),
        "beta_H_per_box_secondary": str(beta_H),
        "nu_H_approx": float(nu_H), "beta_H_approx": float(beta_H),
        "kink_escape": kink_escape})
    if not separable:
        (p, h) = ref["witness"]
        cert["witness"] = {"point": [str(p[0]), str(p[1])],
                           "H_value": str(h)}
        cert["witness_H_value_approx"] = float(h)

    # ---- stage D: factors + stratum class (separable only) ---------
    if separable:
        bpu, slu, icu = e49.build_factor(U, lambda x: fev(x, F(0)))
        bpv, slv, icv = e49.build_factor(V, lambda y: fev(F(0), y))
        for cuts, gg, (bps, sls, ics) in (
                (U, lambda x: fev(x, F(0)), (bpu, slu, icu)),
                (V, lambda y: fev(F(0), y), (bpv, slv, icv))):
            for i in range(len(cuts) - 1):
                for t in (F(0), F(1, 2), F(1)):
                    xx = cuts[i] + t * (cuts[i + 1] - cuts[i])
                    k = max(k2 for k2 in range(len(bps) - 1)
                            if bps[k2] <= xx <= bps[k2 + 1])
                    assert sls[k] * xx + ics[k] == gg(xx), \
                        "factor reconstruction failure at %s" % xx
        iu, iv = len(bpu) - 2, len(bpv) - 2
        cert["factors"] = {
            "u": {"breakpoints": [str(b) for b in bpu],
                  "slopes": [str(s) for s in slu],
                  "intercepts": [str(c) for c in icu]},
            "v": {"breakpoints": [str(b) for b in bpv],
                  "slopes": [str(s) for s in slv],
                  "intercepts": [str(c) for c in icv]}}
        cert["interior_breakpoints"] = {"u": iu, "v": iv}
        if iu == 0 and iv == 0:
            cls = "C0"
        elif iu <= 1 and iv <= 1:
            cls = "C1"                     # exp-049 collapse-explained
        else:
            cls = "C2"
        sep_str = ("add2d[" + e49.factor_encode(bpu, slu, icu)
                   + "][" + e49.factor_encode(bpv, slv, icv) + "]")
        cert["bytes_sep_encoding"] = sep_str
        cert["bytes_sep"] = len(sep_str.encode("utf-8"))
    else:
        cls = "G"
    rec["stratum_class"] = cls

    # ---- stage E: LAZY build (separable nets ONLY — D-A) -----------
    if separable:
        t_b = time.time()
        rep = R.build(net)
        cen.fix_output_bias(net, rep)
        build_s = time.time() - t_b
        cert["bytes_region_e018_convention"] = rep["region"]["bytes"]
        cert["bytes_ratio_sep_over_region"] = str(
            F(cert["bytes_sep"], rep["region"]["bytes"]))
        cert["bytes_ratio_approx"] = float(
            F(cert["bytes_sep"], rep["region"]["bytes"]))
        # LB_rect|W computed ONLY here (provably 0 for separable f)
        px, py = e49.rect_family(list(rep["region"]["walls"]), M, U, V)
        lbrw, _ = e49.rect_lb(px, py, fev, in_w=True)
        cnt(lbrw == F(0),
            "%s: LB_rect|W = %s != 0 on a SEPARABLE net (impossible)"
            % (name, lbrw))
        # W-join (routing-dependent prior; disagreement → recorded
        # divergence + PROVISIONAL, never silently reclassified)
        if frozen is not None:
            w_join = (len(rep["region"]["walls"]) == frozen["W"])
            rec["routing"]["W_join_eq"] = w_join
        # routing fidelity: the frozen 64×64 probe-grid grid_check
        fails = R.grid_check(net, rep, DLO, DHI, F(4, 63))
        rec["routing"]["probe_grid_check_fails"] = len(fails)
        rec["routing"]["lazy_build_seconds_meta"] = round(build_s, 3)
        if frozen is not None:
            fa = frozen.get("sec_convert")
            if fa is not None and build_s > 2.0 * fa:
                rec["routing"]["lazy_build_over_2x_frozen_actual"] = True

    # ---- transfer outputs (§2.3/§2.4) ------------------------------
    if Ws is not None and bs is not None:
        dW_c = transfer_constants(Ws, bs, WLO, WHI)
        dD_c = transfer_constants(Ws, bs, DLO, DHI)
        tr = rec["transfer"]
        tr["delta_W"] = str(dW_c["delta"])
        tr["delta_D"] = str(dD_c["delta"])
        tr["delta_W_approx"] = float(dW_c["delta"])
        tr["delta_D_approx"] = float(dD_c["delta"])
        if float_net is not None:
            dst = exact_grid_drift(net, float_net)
            cnt(dst <= dD_c["delta"],
                "%s: d* = %s EXCEEDS delta_D = %s (lemma arithmetic "
                "bug — assert class)" % (name, dst, dD_c["delta"]))
            tr["d_star_exact"] = str(dst)
            tr["d_star_approx"] = float(dst)
            tr["d_star_le_delta_D"] = True
            # the exact G-2 face (attrition gate, NOT a count check):
            tr["d_star_le_G2"] = bool(dst <= G2_GATE)
        # §2.4 corollary per net (recorded, never massaged)
        for tag, h_X, d_X in (("W", h_W, dW_c["delta"]),
                              ("D", h_D, dD_c["delta"])):
            tr["h_" + tag] = str(h_X)
            tr["corollary_" + tag] = {
                "separable_case_d_X_le_delta": separable,
                "nonseparable_case_d_X_ge_h_over_4_minus_2delta":
                    (None if separable
                     else str(h_X / 4 - 2 * d_X)),
                "meaningful_h_gt_8delta": bool(h_X > 8 * d_X)}

    # ---- D-C cost gate over the certificate-stage pass -------------
    total_s = elapsed()
    rec["seconds_wallclock_meta"] = round(total_s, 3)
    if total_s > CAP_SECONDS:
        raise CertInfeasible(name, total_s)
    if total_s > NEAR_CAP_SECONDS:
        rec["near_cap_flag"] = True
        log("  [%s] WARNING: %.1fs is within 2x of the 60s cap"
            % (name, total_s))
    return rec


# ---------------------------------------------------------------------
# cohort rebuild (exp-024 conventions VERBATIM) + per-net census step
# ---------------------------------------------------------------------
def rebuild_net(tag, stratum, task, ai, si, seed):
    """Deterministic rebuild of one cohort net (exp-024 conventions
    verbatim): trained → train_mlp + rationalized_net (+ final_mse,
    float weights); random → random_net (exact by construction)."""
    sizes = cen.ARCHS[ai]
    if stratum == "trained":
        X, y = cen.make_task(task, 300, cen.TASK_SEED[task])
        Ws, bs = cen.train_mlp(sizes, X, y, seed)
        net = cen.rationalized_net(sizes, Ws, bs)
        fm = float(((cen.f_float(Ws, bs, X).ravel() - y) ** 2).mean())
        float_net = cen.net_from_float(sizes, Ws, bs)
        return net, Ws, bs, fm, float_net
    net = cen.random_net(sizes, seed)
    Ws = [np.array([[float(x) for x in row] for row in W])
          for (W, b) in net.layers]
    bs = [np.array([float(x) for x in b]) for (W, b) in net.layers]
    float_net = cen.net_from_float(sizes, Ws, bs)
    return net, Ws, bs, None, float_net


def drift_f_for(stratum, net, Ws, bs):
    """The frozen float64 drift convention byte-for-byte (census.py's
    own max_drift call sites: trained nets pass the raw trained
    arrays; random nets pass the float-converted net layers)."""
    return cen.max_drift(net, Ws, bs)


def census_net(tag, stratum, task, ai, si, seed, frozen, log):
    """The full per-net census step: rebuild, byte-equality joins
    (assert-class → VOID per D-A), the exact G-2 attrition gate, the
    production analyze (D-A/D-B/D-C, VOID/CERT-INFEASIBLE-safe), the
    λ92 detector + provisional bookkeeping.  The per-net record
    carries its own accurate check count (checks_run) so the G-3
    count contract holds on every path, including VOID."""
    net, Ws, bs, fm, float_net = rebuild_net(tag, stratum, task, ai,
                                             si, seed)
    t0 = time.time()
    rec = {"net": tag, "stratum": stratum, "task": task, "arch": ai,
           "seed_idx": si, "seed": seed, "sizes": list(cen.ARCHS[ai]),
           "status": "OK", "checks_run": 0}

    def cnt(cond, msg):
        rec["checks_run"] += 1
        return check_raise(cond, msg)

    try:
        # ---- byte-equality joins (D-A; mismatch → VOID) ------------
        if stratum == "trained":
            cnt(fm == frozen["final_mse"],
                "%s: final_mse join FAILED (%r != frozen %r)"
                % (tag, fm, frozen["final_mse"]))
            rec["final_mse"] = fm
        else:
            rec["final_mse"] = None
        drift = drift_f_for(stratum, net, Ws, bs)
        cnt(drift == frozen["drift_f"],
            "%s: drift_f join FAILED (%r != frozen %r)"
            % (tag, drift, frozen["drift_f"]))
        rec["drift_f"] = drift
        # ---- d* + the exact G-2 gate (§2.3, the census face) --------
        dst = exact_grid_drift(net, float_net)
        dD_c = transfer_constants(Ws, bs, DLO, DHI)
        cnt(dst <= dD_c["delta"],
            "%s: d* = %s EXCEEDS delta_D = %s (lemma arithmetic bug)"
            % (tag, dst, dD_c["delta"]))
        rec["transfer"] = {"d_star_exact": str(dst),
                           "d_star_approx": float(dst),
                           "d_star_le_delta_D": True,
                           "delta_D": str(dD_c["delta"])}
        if dst > G2_GATE:
            # the frozen attrition rule (recorded + excluded; NOT a
            # failing check and NOT a VOID)
            rec["status"] = "ATTRITED"
            rec["attrition_reason"] = "exact G-2 face: d* > 1/16"
            log("[%s] ATTRITED (exact G-2 face): d* = %s"
                % (tag, dst))
            return rec
        rec["transfer"]["d_star_le_G2"] = True
        # ---- the production analysis (D-A/D-B/D-C), VOID-safe -------
        t0 = time.time()
        analyze_net_054(tag, net, log, frozen=frozen, Ws=Ws, bs=bs,
                        rec=rec)
        log("[%s] separable=%s class=%s nu_H=%s (%.2fs)"
            % (tag, rec["certificate"]["separable"],
               rec["stratum_class"],
               rec["certificate"]["nu_H_per_kink_PRIMARY"],
               time.time() - t0))
    except CertInfeasible as e:
        rec["status"] = "CERT-INFEASIBLE"
        rec["reason"] = str(e)
        rec["seconds_wallclock_meta"] = round(e.secs, 3)
        log("[%s] CERT-INFEASIBLE (%.1fs) — recorded"
            % (tag, e.secs))
        return rec
    except AssertionError as e:
        rec["status"] = "VOID"
        rec["reason"] = str(e)
        rec["seconds_wallclock_meta"] = round(time.time() - t0, 3)
        log("[%s] VOID (assert-class divergence): %s" % (tag, e))
        return rec
    # ---- λ92 detector + provisional bookkeeping (§6) ---------------
    det = detect_coincidences(net)
    rec["routing"]["detector_flagged"] = bool(det["rb2"] or det["lvl1"])
    if det["rb2"] or det["lvl1"]:
        rec["routing"]["detector_record"] = det
    corrupt = (rec["routing"].get("probe_grid_check_fails", 0) > 0
               or rec["routing"].get("W_join_eq") is False)
    x42 = exp042_corrupt_list()
    if x42 is not None and tag in x42["corrupt"]:
        corrupt = True
        rec["routing"]["exp042_corrupt_listed"] = True
    rec["routing"]["full_box_verdict"] = (
        "cross-referenced vs exp-042 landing (%s)" % x42["path"]
        if x42 is not None else
        "pending (delegated to the exp-042 landing per prereg §6)")
    # §4.1 C0-divergence: certificate C0 outside the W=0 prior, or a
    # non-separable verdict inside it → RECORDED DIVERGENCE → routed
    # to the provisional machinery, never silently reclassified.
    in_w0_prior = tag in PREREG_W0
    c0 = rec["stratum_class"] == "C0"
    div = (c0 and not in_w0_prior) or \
          (in_w0_prior and rec["stratum_class"] != "C0")
    rec["routing"]["c0_w0_prior_divergence"] = bool(div)
    if div:
        log("[%s] RECORDED DIVERGENCE: certificate class %s vs "
            "W=0 prior membership %s — PROVISIONAL" %
            (tag, rec["stratum_class"], in_w0_prior))
    rec["provisional_pending_R1R3"] = bool(corrupt or div)
    # byte accounting + the W prior are routing-dependent outputs:
    # the provisional flag is carried per net regardless (§6 item 4).
    if rec["stratum_class"] in ("C0", "C1", "C2"):
        rec["byte_accounting_provisional_pending_R1R3"] = True
        rec["w_prior_provisional_pending_R1R3"] = True
    return rec


# ---------------------------------------------------------------------
# §4 BRANCH ADJUDICATION (frozen bars; machine-readable verdicts)
# ---------------------------------------------------------------------
def adjudicate_054(records, log):
    """The §4.3 frozen ordered branches + §4.2 gates.  Returns a
    machine-readable verdict dict; the fired branch's wording is
    fixed by the prereg and remains PROVISIONAL until the second
    hand."""
    def ok(r):
        return r.get("status") == "OK"

    def sep(r):
        return ok(r) and r["certificate"]["separable"]

    trained = [r for r in records if r["stratum"] == "trained"]
    random = [r for r in records if r["stratum"] == "random"]
    surv_tr = [r for r in trained if r.get("status") != "ATTRITED"]
    surv_rn = [r for r in random if r.get("status") != "ATTRITED"]
    bad = [r["net"] for r in records
           if r.get("status") in ("VOID", "CERT-INFEASIBLE")]
    attrited = [r["net"] for r in records
                if r.get("status") == "ATTRITED"]
    S = {"C0": 0, "C1": 0, "C2": 0}
    for r in trained:
        if ok(r) and r["stratum_class"] in S:
            S[r["stratum_class"]] += 1
    S0, S1, S2 = S["C0"], S["C1"], S["C2"]
    rnd_classes = {"C0": 0, "C1": 0, "C2": 0, "G": 0}
    for r in random:
        if ok(r):
            rnd_classes[r["stratum_class"]] += 1
    SR = sum(v for k, v in rnd_classes.items() if k != "G")
    esc = sum(1 for r in trained
              if ok(r) and r["certificate"]["kink_escape"])
    flagged = [r["net"] for r in trained
               if ok(r) and r["certificate"]["kink_escape"]]
    c0_div = [r["net"] for r in records
              if r.get("routing", {}).get("c0_w0_prior_divergence")]
    corrupt = [r["net"] for r in records
               if r.get("provisional_pending_R1R3")]
    out = {"counts": {"S0_trained_C0": S0, "S1_trained_C1": S1,
                      "S2_trained_C2": S2,
                      "SR_random_separable": SR,
                      "random_by_class": rnd_classes,
                      "trained_survivors": len(surv_tr),
                      "random_survivors": len(surv_rn)},
           "gates": {"attrition": attrited, "void_or_cert_infeasible":
                     bad, "kink_escape_count": esc,
                     "kink_escape_nets": flagged,
                     "c0_w0_divergences": c0_div,
                     "provisional_pending_R1R3": corrupt},
           "branch_machine_key": None, "branch": None}
    # ---- §4.2 answerability gate (attrition denominators) ----------
    if len(surv_tr) < 24 or len(surv_rn) < 6:
        out["branch_machine_key"] = "NOT_ANSWERABLE_ATTRITION"
        out["branch"] = ("NOT ANSWERABLE (attrition denominator "
                        "gate: trained %d/36, random %d/9 survivors "
                        "< 24/6) — recorded and parked; no bar "
                        "adjudication proceeds over a short "
                        "denominator" % (len(surv_tr), len(surv_rn)))
        log("== BRANCH: %s ==" % out["branch"])
        return out
    # ---- §4.3 branch 1: gate breach -------------------------------
    if bad:
        out["branch_machine_key"] = "MIXED_GATE_BREACH"
        out["branch"] = ("MIXED (gate breach: VOID/CERT-INFEASIBLE "
                        "nets %s; full per-net table to the "
                        "orchestrator)" % bad)
    # ---- branch 2: random-side new structure -----------------------
    elif rnd_classes["C2"] >= 1:
        out["branch_machine_key"] = "MIXED_RANDOM_C2"
        out["branch"] = ("MIXED (random-pocket new structure: %d "
                        "matched-random net(s) of class C2 — a "
                        "separable random net beyond the collapse "
                        "criterion; boundary-theory material for "
                        "the orchestrator)"
                        % rnd_classes["C2"])
    # ---- branch 3: trained-side new structure ----------------------
    elif S2 >= 1:
        out["branch_machine_key"] = "MIXED_TRAINED_C2"
        out["branch"] = ("MIXED (trained new-structure separable: "
                        "S2 = %d.  PRE-REGISTERED FACT for the "
                        "adjudicator: T1's teacher is itself "
                        "separable with a TWO-interior-breakpoint "
                        "u-factor (f* = relu(x1+1) - relu(x1-1) + "
                        "x2/2), so an exactly-learned T1 net would "
                        "be C2 BY DEFINITION — a C2 verdict is only "
                        "'new frontier structure' if it is NOT the "
                        "teacher's own separable structure learned; "
                        "adjudicate with the per-net mse values on "
                        "the table (frozen T1 final_mse range "
                        "[0.0132, 1.036] — exact T1 learning is "
                        "NOT the expected regime). No post-hoc "
                        "refinement without a fresh prereg.)" % S2)
    # ---- branch 4: pocket-side fold-continuation (S'F) --------------
    elif S1 >= 1 and S2 == 0:
        out["branch_machine_key"] = "S_PRIME_F_FOLD_CONTINUATION"
        out["branch"] = ("POCKET-SIDE FOLD-CONTINUATION (S'F): S1 = "
                        "%d, S2 = 0 — training produced NON-TRIVIAL "
                        "separable nets and every one is "
                        "collapse-explained (<= 1 interior "
                        "breakpoint per factor).  The result FOLDS "
                        "into F-C boundary theory per the H016 "
                        "record's pre-committed honesty line (the "
                        "pocket = the degeneracy pocket — now with "
                        "trained-side instances: training enters the "
                        "pocket exactly along the collapse boundary "
                        "and never beyond it).  NO new frontier.  "
                        "The G-stratum's nu_H spectrum is the "
                        "certified non-separability boundary "
                        "material.  The FOLD act is the "
                        "ORCHESTRATOR's." % S1)
    # ---- branch 5: F' (empty non-trivial pocket) + spectrum ---------
    elif S1 == 0 and S2 == 0:
        g_nus = [(F(r["certificate"]["nu_H_per_kink_PRIMARY"]), r["net"])
                 for r in trained
                 if ok(r) and r["stratum_class"] == "G"
                 and not r["certificate"]["kink_escape"]]
        if esc >= 5:
            out["branch_machine_key"] = "MIXED_KINK_ESCAPE_SPECTRUM"
            out["branch"] = ("MIXED (spectrum sub-adjudication "
                            "un-adjudicable: %d trained kink-escape "
                            "nets >= 5; flagged nets excluded from "
                            "the spectrum ratio and recorded, never "
                            "silently dropped)" % esc)
        elif not g_nus:
            out["branch_machine_key"] = "MIXED_EMPTY_SPECTRUM"
            out["branch"] = ("MIXED (F' with an empty non-flagged "
                            "trained G spectrum — no denominator; "
                            "recorded, orchestrator, full table)")
        elif F(0) in [nu for (nu, _) in g_nus]:
            out["branch_machine_key"] = "MIXED_ZERO_NU_SPECTRUM"
            out["branch"] = ("MIXED (zero nu_H in the spectrum "
                            "denominator — a non-separable net "
                            "whose H-support avoids W without being "
                            "a kink-escape; ratio undefined, no "
                            "denominator games)")
        else:
            nus = [nu for (nu, _) in g_nus]
            r_ratio = max(nus) / min(nus)
            out["spectrum_r"] = str(r_ratio)
            out["spectrum_r_approx"] = float(r_ratio)
            out["spectrum_nu_H"] = {nm: str(nu)
                                    for (nu, nm) in g_nus}
            if r_ratio >= 4:
                out["branch_machine_key"] = "F_PRIME_INFORMATIVE"
                out["branch"] = ("F'-INFORMATIVE (F'): S1 = S2 = 0 "
                                "and r = %s >= 4 — the trained "
                                "pocket is EXACTLY the trivial-"
                                "collapse (affine) stratum; training "
                                "reaches separability only by FULL "
                                "collapse, never by non-trivial "
                                "decomposition; the non-collapsed "
                                "trained nets stay generic with an "
                                "informative certified "
                                "non-separability spectrum (the "
                                "trained-side boundary anchor for "
                                "the folded F-C theory)." % r_ratio)
            else:
                out["branch_machine_key"] = "KILL"
                out["branch"] = ("KILL: r = %s < 4 — 0 non-trivial "
                                "separable trained nets AND a "
                                "degenerate spectrum; park as a "
                                "one-line negative (the trained "
                                "differential is uninformative at "
                                "this scale: no pocket, no structure "
                                "in the distances); H016B closes "
                                "design-only-to-negative with no "
                                "further work." % r_ratio)
    # ---- branch 6: any other outcome --------------------------------
    else:
        out["branch_machine_key"] = "MIXED_OTHER"
        out["branch"] = ("MIXED (any other outcome — recorded, "
                        "orchestrator, full per-net table)")
    log("== BRANCH: %s ==" % out["branch"])
    return out


def secondaries_054(records, verdict, log):
    """§4.4 registered secondaries (reported, NO bars — n is small;
    descriptive only)."""
    def ok(r):
        return r.get("status") == "OK"

    trained = [r for r in records if r["stratum"] == "trained" and ok(r)]
    random = [r for r in records if r["stratum"] == "random" and ok(r)]

    def nu_Hs(recs, g_only=True):
        out = {}
        for r in recs:
            if g_only and r["stratum_class"] != "G":
                continue
            out[r["net"]] = F(r["certificate"]["nu_H_per_kink_PRIMARY"])
        return out

    t_nu = nu_Hs(trained)
    r_nu = nu_Hs(random)
    t_nu_all = nu_Hs(trained, g_only=False)
    t1_nu = {k: v for k, v in t_nu_all.items()
             if k.startswith("pwl3")}
    rest_nu = {k: v for k, v in t_nu_all.items()
               if not k.startswith("pwl3")}
    sec = {"nu_H_spectrum_comparison": {
        "trained_G": {k: str(v) for k, v in sorted(t_nu.items())},
        "matched_random_G": {k: str(v)
                             for k, v in sorted(r_nu.items())},
        "exp049_28net_background_ratio": "484/5",
        "d_b_asymmetry_note": ("trained nu_H values are LOWER "
                              "BOUNDS of exp-049's full nu (the "
                              "LB_rect|W component is not computed "
                              "in the primary path; on the landed "
                              "exp-049 cohort LB_rect|W never "
                              "strictly dominated ||H||inf|W/4 — "
                              "0/28 strict rect wins, 3 ties; "
                              "recomputed first-hand at registration "
                              "from results-e049.json)")},
        "per_task": {}, "per_arch": {},
        "t1_separable_teacher_stratum": {
            "t1_nu_H": {k: str(v) for k, v in sorted(t1_nu.items())},
            "rest_nu_H": {k: str(v) for k, v in sorted(rest_nu.items())},
            "note": ("does training toward a separable teacher move "
                     "nets measurably closer to the additive family "
                     "even without reaching it — descriptive only")},
        "c0_task_distribution": sorted(
            r["task"] for r in trained
            if r["stratum_class"] == "C0"),
        "transfer_corollary": {
            "trained": {r["net"]: {
                "delta_W": r["transfer"]["delta_W"],
                "delta_D": r["transfer"]["delta_D"],
                "d_star": r["transfer"]["d_star_exact"],
                "meaningful_W": r["transfer"]["corollary_W"]
                    ["meaningful_h_gt_8delta"],
                "meaningful_D": r["transfer"]["corollary_D"]
                    ["meaningful_h_gt_8delta"],
                "separable_case": r["transfer"]["corollary_W"]
                    ["separable_case_d_X_le_delta"]}
                for r in trained if "transfer" in r},
            "random": {r["net"]: {
                "delta_W": r["transfer"]["delta_W"],
                "delta_D": r["transfer"]["delta_D"],
                "d_star": r["transfer"]["d_star_exact"]}
                for r in random if "transfer" in r},
            "note": ("a per-net honest datum, expected mostly vacuous "
                     "given 4*delta << h is needed; recorded, never "
                     "massaged")},
        }
    for task in cen.TASKS:
        sub = [r for r in trained if r["task"] == task]
        sec["per_task"][task] = {
            "n": len(sub),
            "classes": {c: sum(1 for r in sub
                               if r["stratum_class"] == c)
                        for c in ("C0", "C1", "C2", "G")},
            "mse_range": ([min(r["final_mse"] for r in sub
                               if r["final_mse"] is not None),
                           max(r["final_mse"] for r in sub
                               if r["final_mse"] is not None)]
                          if sub else None)}
    for ai in range(len(cen.ARCHS)):
        sub = [r for r in trained if r["arch"] == ai]
        sec["per_arch"]["a%d" % ai] = {
            "n": len(sub),
            "classes": {c: sum(1 for r in sub
                               if r["stratum_class"] == c)
                        for c in ("C0", "C1", "C2", "G")}}
    # mse-nu_H descriptive correlation within task (§4.4): exact
    # Spearman is overkill for n=9; record the per-task paired lists.
    sec["mse_nu_H_by_task"] = {
        task: [{"net": r["net"], "final_mse": r["final_mse"],
                "nu_H": r["certificate"]["nu_H_per_kink_PRIMARY"]}
               for r in trained if r["task"] == task
               and r["stratum_class"] == "G"]
        for task in cen.TASKS}
    # byte accounting per separable net (§4.4; via the lazy build)
    sec["byte_accounting"] = {
        r["net"]: {"bytes_sep": r["certificate"]["bytes_sep"],
                   "bytes_region_e018_convention":
                       r["certificate"]["bytes_region_e018_convention"],
                   "ratio": r["certificate"]["bytes_ratio_sep_over_region"],
                   "provisional_pending_R1R3":
                       r.get("provisional_pending_R1R3", False)}
        for r in records if ok(r)
        and r.get("certificate", {}).get("separable")}
    return sec


# ---------------------------------------------------------------------
# PRODUCTION results writer (the exp-051 law: ONE writer, used by BOTH
# the census and the battery — same call convention at both sites)
# ---------------------------------------------------------------------
def write_results_file(results, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(results, f, indent=1, default=str)
        f.write("\n")
    return path


# ---------------------------------------------------------------------
# THE CENSUS (runs ONLY on the orchestrator's LAUNCHED=True + --launch)
# ---------------------------------------------------------------------
def run_census():
    try:
        os.nice(10)                       # best-effort, serially nice
    except Exception:
        pass
    out = open(os.path.join(HERE, "run-output.txt"), "w")

    def log(s):
        print(s, flush=True)
        out.write(s + "\n")
        out.flush()

    # §3.4: the battery runs FIRST and must pass before any census
    # output is reported (G3 — a failed battery aborts with NO
    # census output to adjudicate; see the docstring reading note).
    assert battery(log), "battery must pass before any census output"
    # the battery itself exercises counted production checks; the
    # census's own G-3 count contract starts from a clean counter:
    N_CHECKS[0] = 0
    FAILS[:] = []
    t0 = time.time()
    log("exp-054 H016B trained-differential additive-separability "
        "census (frozen prereg %s)" % PREREG)
    frozen_all = run3()
    check(len(frozen_all["trained"]) == 36
          and len(frozen_all["random"]) == 9
          and len(frozen_all["attrition"]) == 0,
          "universe count contract: frozen record must be 36+9 "
          "with attrition 0")
    w0_json = sorted(k for k, v in frozen_all["trained"].items()
                     if v["W"] == 0)
    check(w0_json == sorted(PREREG_W0),
          "W=0 prior: frozen record %s != prereg list %s"
          % (w0_json, sorted(PREREG_W0)))

    records = []
    for (tag, stratum, task, ai, si, seed) in cohort_spec():
        log("== %s (%s) ==" % (tag, stratum))
        frozen = frozen_all[stratum][tag]
        records.append(census_net(tag, stratum, task, ai, si, seed,
                                  frozen, log))
    attrition_list = [r["net"] for r in records
                      if r.get("status") == "ATTRITED"]
    check(len(attrition_list) == sum(
        1 for r in records if r.get("status") == "ATTRITED"),
        "attrition integrity: log mismatch")
    verdict = adjudicate_054(records, log)
    sec = secondaries_054(records, verdict, log)
    expected = expected_checks(records)
    check(N_CHECKS[0] + 1 == expected,
          "count contract: ran %d, expected %d"
          % (N_CHECKS[0] + 1, expected))
    results = {
        "prereg": PREREG,
        "launched": LAUNCHED,
        "selftest_battery_passed": True,
        "cohort_records": {r["net"]: r for r in records},
        "adjudication": verdict,
        "secondaries": sec,
        "counts": {"checks": N_CHECKS[0] + 1, "expected": expected,
                   "fails": len(FAILS)},
        "total_seconds_wallclock_meta": round(time.time() - t0, 1),
    }
    write_results_file(results, RESULTS_PATH)
    log("results -> %s" % RESULTS_PATH)
    log("TOTAL checks %d (expected %d), FAILS %d"
        % (N_CHECKS[0] + 1, expected, len(FAILS)))
    if FAILS:
        for m in FAILS:
            log("  FAIL: %s" % m)
        log("CENSUS COMPLETED WITH FAILING CHECKS — records preserved "
            "verbatim; branch %s" % verdict["branch_machine_key"])
    else:
        log("ALL CHECKS PASS; total wall-clock %.1fs"
            % (time.time() - t0))


# ---------------------------------------------------------------------
# §3.4 SELF-TEST BATTERY (production paths end-to-end; every case
# red/green-verified at registration — see audits/lambda96 report)
# ---------------------------------------------------------------------
def control_net_separable_b3():
    """B2(i): f = relu(x1) + relu(x2) + 7/13 (b₃ ≠ 0)."""
    return rp.Net([2, 2, 2, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(1), F(1)]], [F(7, 13)]),
    ])


def control_net_nonseparable_b3():
    """B2(ii): the known-NON-separable mixed net + b₃ = 7/13:
    f = relu(x1 + x2) + relu(x1 - x2) + 7/13."""
    return rp.Net([2, 2, 2, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(1), F(1)], [F(1), F(-1)]], [F(0), F(0)]),
        ([[F(1), F(1)]], [F(7, 13)]),
    ])


def _hand_forward_mixed_b3(pt):
    """Independent hand forward computation of control (ii) at pt
    (literal Fraction arithmetic; B9): relu(x1+x2) + relu(x1-x2)
    + 7/13 with the registered layer weights."""
    x1, x2 = pt
    h11 = x1 if x1 > 0 else F(0)        # relu(x1) via W1 row 0
    h12 = x2 if x2 > 0 else F(0)        # relu(x2)
    z21 = h11 + h12                     # relu(x1+x2)
    z22 = h11 - h12                     # relu(x1-x2)
    return (z21 if z21 > 0 else F(0)) + \
           (z22 if z22 > 0 else F(0)) + F(7, 13)


def battery(log=print):
    """The §3.4 battery (B1–B9).  ALL cases must pass before any
    census output (launch mode runs this first).  Exercises the
    PRODUCTION paths end-to-end: the imported engine, the transfer
    machinery, the frozen-record joins, the production analyze
    (analyze_net_054 with frozen records), and the production writer
    (write_results_file)."""
    N_BAT = [0]

    def case(name, cond):
        N_BAT[0] += 1
        log("[%s] %s" % ("PASS" if cond else "FAIL", name))
        assert cond, "SELF-TEST BATTERY FAILURE: %s" % name
        return True

    # ---- B1: exp-049's full §7.3 battery VERBATIM ------------------
    e49_lines = []
    case("B1: exp-049 §7.3 battery verbatim (imported) passes",
         e49.battery(log=e49_lines.append) is True)

    frozen_all = run3()

    # ---- B2: NEW b₃ ≠ 0 controls (prereg §3.4 item 2) ---------------
    net_i = control_net_separable_b3()
    case("B2 pre: control (i) really has b3 != 0",
         net_i.layers[2][1][0] == F(7, 13))
    rec_i = analyze_net_054("control-separable-b3", net_i,
                            log=lambda s: None)
    M_i = F(rec_i["certificate"]["M"])
    fu = rec_i["certificate"]["factors"]["u"]
    fv = rec_i["certificate"]["factors"]["v"]
    case("B2(i): relu(x1)+relu(x2)+7/13 CERTIFIED separable",
         rec_i["certificate"]["separable"] is True
         and rec_i["certificate"]["coverage_ok"])
    case("B2(i): u factor breakpoints [-M,0,M] slopes [0,1]",
         [F(x) for x in fu["breakpoints"]]
         == [-M_i, F(0), M_i]
         and [F(x) for x in fu["slopes"]] == [F(0), F(1)])
    # the b₃ shift rides ONLY in the constant: the v-factor
    # intercepts equal exp-049 control (i)'s + exactly 7/13
    rec_i0 = e49.analyze_net("control-separable", e49.control_net_separable(),
                             lambda s: None)
    fv0 = rec_i0["factors"]["v"]
    case("B2(i): the b3 shift rides only in the constant "
         "(v intercepts shift by exactly 7/13)",
         all(F(a) == F(b) + F(7, 13)
             for a, b in zip(fv["intercepts"], fv0["intercepts"]))
         and all(F(a) == F(b) for a, b in zip(fv["slopes"],
                                              fv0["slopes"])))
    case("B2(i): byte accounting present via the lazy build",
         rec_i["certificate"]["bytes_sep"] > 0
         and rec_i["certificate"]["bytes_region_e018_convention"] > 0)
    net_ii = control_net_nonseparable_b3()
    case("B2 pre: control (ii) really has b3 != 0",
         net_ii.layers[2][1][0] == F(7, 13))
    rec_ii = analyze_net_054("control-nonseparable-b3", net_ii,
                             log=lambda s: None)
    rec_ii0 = e49.analyze_net("control-nonseparable",
                              e49.control_net_nonseparable(),
                              lambda s: None)
    case("B2(ii): mixed net + b3 REJECTED",
         rec_ii["certificate"]["separable"] is False)
    case("B2(ii): SAME witness H value as exp-049 control (ii) "
         "(H translation-invariant in the additive constant)",
         rec_ii["certificate"]["witness"]["H_value"]
         == rec_ii0["witness"]["H_value"]
         and F(rec_ii["certificate"]["witness"]["H_value"]) != 0
         and rec_ii["certificate"]["witness"]["point"]
         == rec_ii0["witness"]["point"])

    # ---- B3: transfer-machinery controls (§3.4 item 3) --------------
    # (i) the hand-built pair: sizes [2,1,1,1], all float weights
    # dyadic OFF the 1/256 grid (so rat() moves every one):
    WsH = [np.array([[3 / 512, 5 / 512]]), np.array([[7 / 512]]),
           np.array([[11 / 512]])]
    bsH = [np.array([1 / 512]), np.array([0]),
           np.array([13 / 512])]
    per_w = [abs(cen.rat(float(x)) - F(float(x)))
             for W, b in zip(WsH, bsH) for x in list(W.ravel())
             + list(b)]
    per_w_nz = [d for d in per_w if d != 0]   # the b2 = 0 bias is
    # trivially on-grid (rat(0) = 0); every NONZERO hand weight is an
    # odd multiple of 1/512 — an exact tie, resolved toward +inf:
    case("B3(i): per-weight |rat(v)-v| <= 1/512, bound ACHIEVED "
         "(every nonzero hand weight exactly at 1/512)",
         max(per_w) == F(1, 512)
         and all(d == F(1, 512) for d in per_w_nz)
         and len(per_w_nz) == 6)
    # independent hand arithmetic (literal, no transfer_constants):
    h_eps1 = F(5, 512)                       # (rho+1)/512, rho = 4
    h_A1 = [F(17, 512)]                      # max|3x1+5x2+1|/512
    h_e2k = [F(22, 262144) + F(35, 262144) + F(1, 512)]
    h_A2 = [F(119, 262144)]                   # (7/512)(17/512)
    h_e2 = h_e2k[0]
    h_dD = (h_A2[0] + h_e2) / 512 + h_e2 * F(11, 512) + F(1, 512)
    hw_eps1 = F(9, 512)                       # rho = 8
    hw_A1 = [F(33, 512)]
    hw_e2k = [F(42, 262144) + F(63, 262144) + F(1, 512)]
    hw_A2 = [F(231, 262144)]
    hw_e2 = hw_e2k[0]
    h_dW = (hw_A2[0] + hw_e2) / 512 + hw_e2 * F(11, 512) + F(1, 512)
    dD_impl = delta_box(WsH, bsH, DLO, DHI)
    dW_impl = delta_box(WsH, bsH, WLO, WHI)
    case("B3(i): executor delta_D == hand value %s" % h_dD,
         dD_impl == h_dD == F(269091, 134217728))
    case("B3(i): executor delta_W == hand value %s" % h_dW,
         dW_impl == h_dW == F(269779, 134217728))
    sizesH = [2, 1, 1, 1]
    nfH = cen.net_from_float(sizesH, WsH, bsH)
    nrH = cen.rationalized_net(sizesH, WsH, bsH)
    brute = max(abs(net_eval(nrH, (a, b)) - net_eval(nfH, (a, b)))
                for a in cen.GRID for b in cen.GRID)
    case("B3(i): brute exact-grid |f_rat - f_float| <= delta_D",
         brute <= dD_impl)
    # (ii) d* on >= 2 cohort nets through the production functions:
    for tag in ("bump-a0-s0", "pwl3-a0-s0"):
        task = tag.split("-")[0]
        ai = int(tag.split("-a")[1][0])
        si = int(tag.split("-s")[1])
        ti = cen.TASKS.index(task)
        X, y = cen.make_task(task, 300, cen.TASK_SEED[task])
        Ws, bs = cen.train_mlp(cen.ARCHS[ai], X, y,
                               1000 + 100 * ti + 10 * ai + si)
        net = cen.rationalized_net(cen.ARCHS[ai], Ws, bs)
        nfloat = cen.net_from_float(cen.ARCHS[ai], Ws, bs)
        dst = exact_grid_drift(net, nfloat)
        dD = delta_box(Ws, bs, DLO, DHI)
        fr = frozen_all["trained"][tag]
        case("B3(ii)/B4: %s d* <= delta_D and d* <= 1/16 "
             "(d* = %s)" % (tag, dst),
             dst <= dD and dst <= G2_GATE)
        # ---- B4: the byte-equality joins (production path) ----------
        fm = float(((cen.f_float(Ws, bs, X).ravel() - y) ** 2).mean())
        dr = cen.max_drift(net, Ws, bs)
        cells, M = e49.net_cells(net)
        case("B4: %s (final_mse, drift_f, M_box, n_cells) byte-equal "
             "to results-run3.json" % tag,
             fm == fr["final_mse"] and dr == fr["drift_f"]
             and M == F(fr["M_box"])
             and len(cells) == fr["n_cells"])

    # ---- B5: known-answer stratum control (§3.4 item 5) -------------
    X, y = cen.make_task("bump", 300, cen.TASK_SEED["bump"])
    WsB, bsB = cen.train_mlp(cen.ARCHS[0], X, y, 1000 + 300 + 0)
    netB = cen.rationalized_net(cen.ARCHS[0], WsB, bsB)
    nfloatB = cen.net_from_float(cen.ARCHS[0], WsB, bsB)
    recB = analyze_net_054("bump-a0-s0", netB, log=lambda s: None,
                           frozen=frozen_all["trained"]["bump-a0-s0"],
                           Ws=WsB, bs=bsB, float_net=nfloatB)
    case("B5: bump-a0-s0 (frozen W=0) CERTIFIES separable with BOTH "
         "factors affine (C0 end-to-end known answer)",
         recB["certificate"]["separable"] is True
         and recB["stratum_class"] == "C0"
         and recB["certificate"]["interior_breakpoints"]
         == {"u": 0, "v": 0}
         and recB["certificate"]["coverage_ok"]
         and recB["routing"]["W_join_eq"] is True
         and recB["routing"]["probe_grid_check_fails"] == 0
         and F(recB["certificate"]["nu_H_per_kink_PRIMARY"]) == 0)

    # ---- B6: universe count contract (§3.4 item 6) ------------------
    case("B6: universe 36 trained + 9 random = 45 in the frozen "
         "record, attrition 0",
         len(frozen_all["trained"]) == 36
         and len(frozen_all["random"]) == 9
         and len(frozen_all["attrition"]) == 0)
    w0_json = sorted(k for k, v in frozen_all["trained"].items()
                     if v["W"] == 0)
    case("B6: W=0 prior recomputed from the frozen record == the "
         "prereg §1 list", w0_json == sorted(PREREG_W0))
    slice_records = [
        {"net": "bump-a0-s0", "stratum": "trained", "status": "OK",
         "certificate": {"separable": True},
         "stratum_class": "C0"},
        {"net": "pwl3-a0-s0", "stratum": "trained", "status": "OK",
         "certificate": {"separable": False},
         "stratum_class": "G"}]
    case("B6: check-count contract machinery recomputes the slice "
         "(2 trained survivors, 1 separable -> 6+1+6 = 13 + globals)",
         expected_checks(slice_records) == 3 + 7 + 6 + 1)

    # ---- B8: λ92 fidelity CONFIRMATION (§6; c4cfc6b) -----------------
    flagged = {}
    n_screen = 0
    for (tag, stratum, task, ai, si, seed) in cohort_spec():
        net, _, _, _, _ = rebuild_net(tag, stratum, task, ai, si, seed)
        n_screen += 1
        det = detect_coincidences(net)
        if det["rb2"] or det["lvl1"]:
            flagged[tag] = det
    case("B8: λ92 detector screen over the 45-net cohort flags "
         "EXACTLY {fold-a0-s1} (44/45 no-coincidence — CONFIRMS the "
         "orchestrator's committed screen c4cfc6b)",
         n_screen == 45 and sorted(flagged) == ["fold-a0-s1"])
    det_f = flagged.get("fold-a0-s1", {})
    case("B8: fold-a0-s1's flags are the two committed A!=B "
         "regime-B classes (lam=1/70, lam=-272/223)",
         len(det_f.get("rb2", [])) == 2
         and sorted(c["lam"] for c in det_f["rb2"])
         == ["-272/223", "1/70"]
         and all(c["A_eq_B"] is False for c in det_f["rb2"])
         and not det_f.get("lvl1"))
    # the flagged net: build + fix_output_bias + the frozen probe-grid
    # grid_check (the §6 face; the orchestrator verified exactly clean)
    netF, WsF, bsF, fmF, _ = rebuild_net("fold-a0-s1", "trained",
                                         "fold", 0, 1, 1201)
    repF = R.build(netF)
    cen.fix_output_bias(netF, repF)
    failsF = R.grid_check(netF, repF, DLO, DHI, F(4, 63))
    frF = frozen_all["trained"]["fold-a0-s1"]
    case("B8: fold-a0-s1 build+fix_output_bias: probe-grid "
         "grid_check 0 fails; W/n_cells/M joins byte-equal",
         len(failsF) == 0
         and len(repF["region"]["walls"]) == frF["W"]
         and repF["n_cells"] == frF["n_cells"]
         and str(repF["M"]) == frF["M_box"])

    # ---- B9: ground-truth face (net_eval, NEVER route_eval) ----------
    pt = (F(3, 2), F(-7, 3))
    case("B9: net_eval == independent hand forward on the b3!=0 "
         "mixed control at (3/2, -7/3)",
         net_eval(net_ii, pt) == _hand_forward_mixed_b3(pt))
    rep_ii = R.build(net_ii)               # NOT bias-fixed yet
    routed_raw = R.route_eval(net_ii, rep_ii, pt)
    case("B9: the unfixed routed rep differs from net_eval by "
         "EXACTLY b3 = 7/13 (pinning why route_eval is banned)",
         routed_raw is not None
         and net_eval(net_ii, pt) - routed_raw == F(7, 13))
    cen.fix_output_bias(net_ii, rep_ii)
    case("B9: after fix_output_bias the routed rep agrees exactly",
         R.route_eval(net_ii, rep_ii, pt) == net_eval(net_ii, pt))

    # ---- h_D glue cross-check (new code vs the imported engine) ------
    cells_i, M_i2 = e49.net_cells(net_i)
    arrw = e49.arrangement_walls(cells_i)
    U_i = e49.strip_cuts(arrw, M_i2, 0)
    V_i = e49.strip_cuts(arrw, M_i2, 1)
    fev_i = e49.FevalCache(net_i)
    f00_i = fev_i(F(0), F(0))
    case("h_sup_over_box glue: reproduces the imported engine's "
         "hsup_W on the W box for control (i)",
         h_sup_over_box(cells_i, U_i, V_i, fev_i, f00_i, WLO, WHI)
         == F(rec_i["certificate"]["hsup_W"]))
    ref_i = e49.refine_certificate(cells_i, U_i, V_i, M_i2, fev_i,
                                   f00_i)
    case("h_sup_over_box glue: h_D == 0 on separable control (i)",
         h_sup_over_box(cells_i, U_i, V_i, fev_i, f00_i, DLO, DHI)
         == F(0) and ref_i["hsup_w"] == F(rec_i["certificate"]["hsup_W"]))

    # ---- B7: PRODUCTION-WRITER control (the exp-051 law) ------------
    # The slice carries, alongside the production-shaped records, a
    # RAW-FRACTION sentinel (the writer's default=str robustness net —
    # the exact exp-051 failure mode; found VACUOUS by the λ96 red
    # test on 2026-11-21 and made non-vacuous by this sentinel).
    slice_results = {
        "prereg": PREREG,
        "launched": LAUNCHED,
        "battery_slice": True,
        "slice_note": ("BATTERY SLICE — NOT CENSUS OUTPUT; written by "
                       "the PRODUCTION write_results_file at battery "
                       "time per the production-path battery law."),
        "writer_sentinel_exact_fraction_raw": F(269091, 134217728),
        "cohort_records": {"bump-a0-s0": recB, "pwl3-a0-s0": None},
        "adjudication": None,
        "counts": {"battery_cases": N_BAT[0] + 1},
    }
    # exercise the SAME writer the census calls, same convention:
    write_results_file(slice_results, BATTERY_SLICE_PATH)
    reread = json.load(open(BATTERY_SLICE_PATH))
    case("B7: battery slice written by the PRODUCTION writer and "
         "reloads byte-consistent (launched=%s, exact strings + raw "
         "sentinel rendered intact)" % LAUNCHED,
         reread["launched"] is False
         and reread["prereg"] == PREREG
         and reread["writer_sentinel_exact_fraction_raw"]
         == "269091/134217728"
         and reread["cohort_records"]["bump-a0-s0"]["certificate"]
         ["M"] == recB["certificate"]["M"]
         and reread["cohort_records"]["bump-a0-s0"]["certificate"]
         ["nu_H_per_kink_PRIMARY"]
         == recB["certificate"]["nu_H_per_kink_PRIMARY"])

    log("== SELF-TEST BATTERY: %d cases PASS ==" % N_BAT[0])
    return N_BAT[0] > 0 and not FAILS


# ---------------------------------------------------------------------
# MAIN / CLI
# ---------------------------------------------------------------------
def main():
    if "--selftest" in sys.argv:
        ok = battery()
        print("BATTERY DONE: %d census-path checks, %d FAILS"
              % (N_CHECKS[0], len(FAILS)))
        if not ok or FAILS:
            for m in FAILS:
                print("  FAIL: %s" % m)
            raise SystemExit(
                "SELF-TEST BATTERY FAILURE (%d FAILS) — no census "
                "output reported" % len(FAILS))
        return
    if "--launch" in sys.argv:
        if not LAUNCHED:
            raise SystemExit(
                "exp-054 executor is REGISTERED NOT LAUNCHED.  The "
                "census is the orchestrator's launch act: flip "
                "LAUNCHED = True in run_exp054.py as a one-line queue "
                "edit after executor review, then re-run --launch.  "
                "Refusing.")
        run_census()
        return
    raise SystemExit(
        "exp-054 H016B executor is REGISTERED NOT LAUNCHED.  Modes: "
        "--selftest (the §3.4 battery; sanctioned at registration), "
        "--launch (census; requires the orchestrator's LAUNCHED=True "
        "launch act).")


if __name__ == "__main__":
    main()
