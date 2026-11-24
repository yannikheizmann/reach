#!/usr/bin/env python3
"""exp-052 H013 EXECUTOR — the iterative-root Tier-1 factorization census.

STATUS: REGISTERED **NOT LAUNCHED** (LAUNCHED = False below, flipped
ONLY by the orchestrator's launch act — a one-line queue edit after
executor review).  The ONLY execution sanctioned at registration is
the §7 self-test battery via `--selftest` (the §7.3–§7.5 control
table K1–K9/CE/CΔ/CF, the §7.7 FM degenerate units, the §7.6 join,
the END-TO-END production-path cases, loader determinism, and a
seconds-scale single-net cohort smoke on rand02) — NO census, NO
results files.  The census runs ONLY via `--launch` after the
orchestrator flips LAUNCHED = True (the exp-049/050/051 house
pattern, all crash lessons included).

Frozen prereg: knowledge/frontiers/FH/PREREGISTRATION-H013-EXP052.md
(ALL 13 sections binding, especially §13 item 3: D1–D12 approved,
D2 WITHOUT the far leg; §13 item 5: the executor-writer mandates).

=====================================================================
§2.1 THE S2 TIER-1 CRITERION (independent re-derivation, binding)
=====================================================================

For a census-form lift F_h = (f, h): R^2 -> R^2 with f = (W1 = I, b1,
W2, b2, outw) and h in {x1, x2, x1+x2}, F_h is itself a [2,2,2,2]
census-form net whose layer weights are W2 and W3 = rows(outw; h-row);
every piece slope of F_h is W3 D2 W2 D1 with D1, D2 in {0,1}^2
activity diagonals, so (multiplicativity, valid verbatim for singular
factors) det(slope) = det(W3) det(W2) (d-bits) in
{0, det(W3)det(W2)} — ONE sign class.  Hence the EXACT both-ways
criterion (S2; orchestrator- and lambda84-hand-verified):

    KILL  <=>  det(W3)*det(W2) < 0  AND  R := {u > 0 : W2 u + b2 > 0} != empty

(on R the lift is affine with slope J = W3 W2, det J = P < 0; by
M012/S1 F_h is then not the square of any width-2 all-square-layer
ReLU net, any depth).  Conversely a negative-det piece slope must be
the all-active pattern (any zero activity bit forces det 0).

Registered decision tree (fixed order; §2.1):
  P > 0 -> INCONCLUSIVE-POSITIVE   (cert: P; region still REPORTED)
  P = 0 -> INCONCLUSIVE-SINGULAR   (cert: P = 0, the F1 reading)
  P < 0 -> region decision:
           NONEMPTY -> KILL (cert: P, witness, J = W3 W2, det J, the
                            §2.3 two-point endpoint-checked record)
           EMPTY    -> INCONCLUSIVE-EMPTY (cert: the emptiness proof)

=====================================================================
§2.2 THE REGION FEASIBILITY DECISION (exact Fourier-Motzkin)
=====================================================================

R = {u in Q^2 : u1 > 0, u2 > 0, (W2 u + b2)1 > 0, (W2 u + b2)2 > 0}
— four STRICT linear inequalities in two unknowns, written
a1 u1 + a2 u2 > c with exact Fractions (the W2-row constraints are
(W2_r1, W2_r2, -b2_r)).  One elimination pass eliminates u1:

  L = {a1 > 0} gives u1 > (c - a2 u2)/a1  (lower bounds, u2-param)
  U = {a1 < 0} gives u1 < (c - a2 u2)/a1  (upper bounds, u2-param)
  Z = {a1 = 0} gives direct u2-bounds a2 u2 > c

Existence of u1 with lower_l(u2) < u1 < upper_u(u2) requires
strictly lower_l(u2) < upper_u(u2); clearing denominators
(a1L, a1U > 0 resp. < 0 — multiply by a1L*a1U < 0, flipping):

  (a1L*a2U - a1U*a2L) u2 > a1L*cU - a1U*cL     (exact Fractions)

a 1D strict constraint on u2 (coefficient 0 -> the constant case:
0 > c with c >= 0 is a contradiction, c < 0 vacuous).  The 1D system
{u2 > a} ^ {u2 < b} is empty iff max(a) >= min(b); the certificate is
the exhibited contradictory interval (D-E6 exhibition rule below).
Nonempty -> pick u2 strictly inside (back-substitution choice rule),
then u2-fixed bounds on u1 -> pick u1 inside; the witness is then
verified against ALL FOUR original strict inequalities explicitly.

Registered order (D-E2): (i) the zero-row degenerate branches
(W2 row == (0,0): b2_r > 0 -> vacuous, DROP (flagged); b2_r <= 0 ->
trivially false, R = empty, TRIVIAL certificate), (ii) the row-sign
shortcut (row r all entries <= 0 and b2_r < 0 -> (W2 u + b2)_r <
0 for all u >= 0, R = empty, ROWSIGN certificate), (iii) general FM.
Parallel/coincident boundaries are handled by FM verbatim (flagged
informationally when detected).

=====================================================================
LAWS (§2.4b, the exp-049/050/051 crash lessons, binding)
=====================================================================

  L1: NO caches at all (no id() anywhere; nothing is keyed).
  L2: every degenerate case an EXPLICIT FLAGGED BRANCH with a
      self-test (zero-row drop; zero-row trivial; FM constant
      contradiction; parallel/coincident boundaries).
  L3: the battery is the §7 control table END-TO-END and exercises
      BOTH outcome classes (kills K1/CE; no-kills K2-K9/CΔ/CF) plus
      the FM degenerate units plus — the twice-learned exp-050
      lesson — END-TO-END production-path cases: the per-net region
      decision FEEDING the per-lift verdicts, and the output-row
      assembly, not just isolated units.
  The ONLY external import is the frozen exp-028 run_fc1.py LCG
  loader (imported UNMODIFIED via importlib, read-only).  No scratch
  engine, nothing under audits/ is imported or copied (the §7.6 join
  READS the registered JSON as data only).
  Exactness gate: Fractions everywhere; the only floats are the
  clearly-marked _meta timing fields.

=====================================================================
DECISIONS (registered dispositions of frozen-text ambiguities; every
one flagged for orchestrator review before launch; none widens any
claim — the D-pattern)
=====================================================================

  D-E1  FM eliminates u1 FIRST (projecting onto u2).  The prereg's
        certificate spec says "the eliminated contradictory 1D
        interval (u_i > a ...)" without pinning i; §7.5's CF
        expected certificate is the u2-interval (0, inf) ∧ < -1/2,
        so u1-first is the choice that byte-matches the registered
        CF control.
  D-E2  The zero-row degenerate branches are checked BEFORE the
        row-sign shortcut.  A zero row with b2_r < 0 satisfies both
        the trivial certificate and the row-sign condition; the more
        specific degenerate branch (the L2 explicit-branch law) wins
        and is labeled TRIVIAL-ZEROROW.  Row-sign still fires for
        every non-zero all-nonpositive row (rand11 row 0, rand25
        row 1).  FLAGGED AMBIGUITY RESOLUTION.
  D-E3  Witness back-substitution choice rule (the prereg requires
        "a rational witness" without pinning one): with lowers/…
        uppers on the eliminated variable: both present -> midpoint
        (variant 0) or 3/4-point (variant 1); lowers only -> max + 1
        (variant 0) or max + 2 (variant 1); uppers only -> min - 1 /
        min - 2; free -> 1 / 2.  Every witness is explicitly verified
        against all four strict inequalities, so any rule is sound;
        variant 1 supplies the §2.3 SECOND point (distinct by
        construction).
  D-E4  Battery loader-determinism covers netids {1, 2, 11, 25}
        (the three join nets plus one non-subsample net); the FULL
        28-net double-reload determinism gate is census gate 2.
        (The single-net smoke sanction bounds the battery.)
  D-E5  A battery-only boundedness corroboration helper (exact
        recession-cone check on the normalized simplex d1 + d2 = 1)
        exercises §7.7's unbounded/bounded region shapes and the
        D10-adjudicated rand02 recession value W2 (1,1)^T = (2/3, 2).
        It is NOT a registered census output and never gates one.
  D-E6  Emptiness-certificate exhibition rule: if the maximum DIRECT
        lower bound (from Z-classified original constraints, e.g.
        u2 > 0) already contradicts the minimum upper bound, exhibit
        that pair (this byte-matches §7.5's registered CF certificate
        "u2 in (0, inf) ∧ u2 < -1/2"); otherwise exhibit
        (max lower, min upper).  Both are valid certificates (each
        exhibited bound is implied by the system).
  D-E7  Certificate class labels (the prereg labels "which" without
        pinning names): ROWSIGN, TRIVIAL-ZEROROW,
        FM-1D-CONTRACTION, FM-CONST-CONTRACTION, WITNESS (nonempty);
        per-lift cert classes P-POSITIVE, P-SINGULAR,
        REGION-EMPTY:<region class>, KILL-FULL.
  D-E8  Row encodings (fixed-format, identical delimiters "|", "=",
        ",", ";" across all rows of a kind — §3): NET|…, LIFT|…,
        KILLCERT|…, TIME|…, COHORT|… rows as produced by the
        format_row_* functions (timings live ONLY in TIME rows so
        the value rows are byte-assertable).
  D-E9  The H-object secondary census labels its two outcomes
        H=KILL (det W2 < 0, the M012 unconditional certificate) and
        H=NO-KILL (det W2 >= 0; the M012 all-active obstruction does
        not apply — no existence claim in either direction, §4).
  D-E10 The §7.6 join cross-checks the rand11/rand25 infeasibility
        hand proofs by parsing "row 0"/"row 1" from the JSON proof
        strings and comparing to the engine's ROWSIGN row index.
  D-E11 The constructed controls CE/CΔ/CF are run through the FULL
        production 3-lift path (the prereg registers them at h = x2
        only); the other lifts' expected values are hand-derived
        here: CE: x1 -> P = 0 SINGULAR, x1+x2 -> det W3 = o0 - o1 = 1,
        P = -3 KILL (J = [[1,-2],[-1,-1]]); CΔ: all three P = 0
        SINGULAR; CF: x1 -> P = 0 SINGULAR, x1+x2 -> P = -8
        INCONCLUSIVE-EMPTY.  Battery-asserted byte-exact.

=====================================================================
§5 BRANCH ADJUDICATION (in code, pre-committed, frozen §13.4 bars)
=====================================================================

  kappa := # KILL verdicts among the 84 (net, lift) combos.
  any gate breach (VOID / INFEASIBLE / loader nondeterminism /
  join mismatch / control failure)  -> X (forced MIXED)
  kappa >= 9  -> E (OBSTRUCTION-BITES)
  1 <= kappa <= 8  -> M (SPARSE-MAP)
  kappa = 0  -> K (NEVER-FIRES-AT-SCALE)
  The §5 fixed claim wording and §6 consequences are recorded in the
  output verbatim.  MIXED stays MIXED; no post-hoc refinement.
"""

import importlib.util
import json
import os
import re
import sys
import time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
EXP28 = os.path.join(ROOT, "experiments", "exp-028-hinge-expansions")
JOIN_PATH = os.path.join(ROOT, "audits", "scratch-h013-repair",
                         "h013_repair_checks_output.json")

# The 28-net exp-038 cohort — the frozen NETS list, VERBATIM (prereg
# §1 / run_exp038.py line 52); loaded via the frozen exp-028
# run_fc1.py::random_net LCG loader, imported UNMODIFIED.
NETS = [2, 3, 5, 6, 15, 22, 23, 27, 30, 7, 8, 9, 10, 11, 12, 14, 16,
        17, 18, 19, 20, 21, 24, 26, 29, 1, 4, 25]

LIFTS = (("x1", (F(1), F(0))),
         ("x2", (F(0), F(1))),
         ("x1+x2", (F(1), F(1))))

CAP_SECONDS = 60                   # §7.1 gate 4 (single CPU, nice 20)

LAUNCHED = True  # flipped by the orchestrator's launch act 2026-11-21 (launch review in README.md; registration commit 0fc3873)

assert len(NETS) == 28 and len(set(NETS)) == 28, \
    "cohort NETS list must have 28 distinct entries"
assert len(NETS) * len(LIFTS) == 84, "84 = 28 x 3 combos (D12)"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


# The ONLY external import: the frozen exp-028 LCG loader (§2.4b).
fc1 = _load("run_fc1", os.path.join(EXP28, "run_fc1.py"))


# =====================================================================
# EXACT LINEAR ALGEBRA (Fractions; no caches — L1)
# =====================================================================

def det2x2(M):
    return M[0][0] * M[1][1] - M[0][1] * M[1][0]


def mat_mul(A, B):
    return ((A[0][0] * B[0][0] + A[0][1] * B[1][0],
             A[0][0] * B[0][1] + A[0][1] * B[1][1]),
            (A[1][0] * B[0][0] + A[1][1] * B[1][0],
             A[1][0] * B[0][1] + A[1][1] * B[1][1]))


def mat_vec(M, v):
    return (M[0][0] * v[0] + M[0][1] * v[1],
            M[1][0] * v[0] + M[1][1] * v[1])


def fs(v):
    """Canonical lowest-terms Fraction string."""
    return str(F(v))


def vec_str(t):
    return "%s,%s" % (fs(t[0]), fs(t[1]))


def mat_str(M):
    return "%s;%s" % (vec_str(M[0]), vec_str(M[1]))


def params_from_strings(pars):
    """Loader string-dict -> exact params dict."""
    return {"b1": tuple(F(v) for v in pars["b1"]),
            "W2": tuple(tuple(F(v) for v in row) for row in pars["W2"]),
            "b2": tuple(F(v) for v in pars["b2"]),
            "outw": tuple(F(v) for v in pars["outw"])}


def P(b1, W2, b2, outw):
    """Constructed-net params helper (exact)."""
    return {"b1": tuple(F(v) for v in b1),
            "W2": tuple(tuple(F(v) for v in r) for r in W2),
            "b2": tuple(F(v) for v in b2),
            "outw": tuple(F(v) for v in outw)}


def detW3_identity(hname, outw):
    """§2.4: det W3(h) by the registered identity."""
    if hname == "x1":
        return -outw[1]
    if hname == "x2":
        return outw[0]
    if hname == "x1+x2":
        return outw[0] - outw[1]
    raise AssertionError("unknown lift %r" % hname)


def W3_of(outw, hrow):
    return ((outw[0], outw[1]), (hrow[0], hrow[1]))


# =====================================================================
# §2.2 THE REGION DECISION (row-sign shortcut; zero-row degenerate
# branches; exact Fourier-Motzkin; L2 explicit flagged branches)
# =====================================================================

def verify_region(W2, b2, u):
    """All FOUR original strict inequalities, explicitly.  Returns
    the preactivations W2 u + b2; raises on any non-strictly-feasible
    component (fail-loud)."""
    pre = (W2[0][0] * u[0] + W2[0][1] * u[1] + b2[0],
           W2[1][0] * u[0] + W2[1][1] * u[1] + b2[1])
    assert u[0] > 0 and u[1] > 0, \
        "witness %s violates u > 0" % (u,)
    assert pre[0] > 0 and pre[1] > 0, \
        "witness %s violates W2 u + b2 > 0 (got %s)" % (u, pre)
    return pre


def _choose(lowers, uppers, variant):
    """D-E3 witness back-substitution choice (strict bounds)."""
    if lowers and uppers:
        lo, hi = max(lowers), min(uppers)
        assert lo < hi, "choice rule invoked on empty open interval"
        return (lo + hi) / 2 if variant == 0 else (3 * lo + hi) / 4
    if lowers:
        return max(lowers) + (1 if variant == 0 else 2)
    if uppers:
        return min(uppers) - (1 if variant == 0 else 2)
    return F(1) if variant == 0 else F(2)


def decide_region(W2, b2, variant=0):
    """The §2.2 exact decision.  Returns
    {"verdict": "NONEMPTY"|"EMPTY", "class": ..., "cert": str,
     "witness": (u1,u2)|None, "preacts": (p1,p2)|None, "flags": [...]}.
    Registered order (D-E2): zero-row branches, row-sign, FM."""
    flags = []

    # ---- (i) zero-row degenerate branches (L2 explicit, flagged) ---
    kept = [(F(1), F(0), F(0)), (F(0), F(1), F(0))]
    for r in (0, 1):
        if W2[r][0] == 0 and W2[r][1] == 0:
            if b2[r] > 0:
                flags.append("ZERO-ROW-VACUOUS-DROP row %d (b2=%s > 0: "
                             "constraint 0*u + %s > 0 always true)"
                             % (r, fs(b2[r]), fs(b2[r])))
            else:
                return {"verdict": "EMPTY", "class": "TRIVIAL-ZEROROW",
                        "cert": "trivial certificate: row %d of W2 == "
                                "(0,0) and b2[%d] = %s <= 0, so the "
                                "constraint 0*u + %s > 0 is trivially "
                                "false; R = empty" % (r, r, fs(b2[r]),
                                                      fs(b2[r])),
                        "witness": None, "preacts": None, "flags": flags}
        else:
            kept.append((W2[r][0], W2[r][1], -b2[r]))

    # ---- (ii) row-sign shortcut (sufficient emptiness certificate) -
    for r in (0, 1):
        row = W2[r]
        if row[0] == 0 and row[1] == 0:
            continue                       # handled above
        if row[0] <= 0 and row[1] <= 0 and b2[r] < 0:
            return {"verdict": "EMPTY", "class": "ROWSIGN",
                    "cert": "row-sign certificate: row %d of W2 = "
                            "(%s,%s), all entries <= 0, b2[%d] = %s < 0 "
                            "=> (W2 u + b2)_%d <= %s < 0 for all "
                            "u >= 0; R = empty"
                            % (r, fs(row[0]), fs(row[1]), r,
                               fs(b2[r]), r, fs(b2[r])),
                    "witness": None, "preacts": None, "flags": flags}

    # ---- parallel/coincident boundary flag (informational; FM
    #      handles them verbatim — L2) -------------------------------
    for r in (0, 1):
        if W2[r][0] == 0 and W2[r][1] != 0:
            flags.append("BOUNDARY-PARALLEL-TO-u1-AXIS row %d" % r)
        if W2[r][1] == 0 and W2[r][0] != 0:
            flags.append("BOUNDARY-PARALLEL-TO-u2-AXIS row %d" % r)
    if (W2[0][0] * W2[1][1] - W2[0][1] * W2[1][0] == 0):
        flags.append("PARALLEL-COINCIDENT-W2-BOUNDARIES")

    # ---- (iii) exact Fourier-Motzkin, eliminate u1 (D-E1) ---------
    Ls, Us, Zs = [], [], []
    for con in kept:
        a1 = con[0]
        if a1 > 0:
            Ls.append(con)
        elif a1 < 0:
            Us.append(con)
        else:
            Zs.append(con)
    direct_lowers = []                     # D-E6: direct u2 bounds
    oneD = []                              # (coef on u2, rhs)
    for (a1, a2, c) in Zs:
        assert a2 != 0, "zero row reached FM (impossible: handled)"
        oneD.append((a2, c))
        if a2 > 0:
            direct_lowers.append(c / a2)
    for (l1, l2, lc) in Ls:
        for (u1_, u2_, uc) in Us:
            A = l1 * u2_ - u1_ * l2         # coefficient on u2
            c = l1 * uc - u1_ * lc
            if A == 0:
                if c >= 0:                  # constant contradiction
                    return {"verdict": "EMPTY",
                            "class": "FM-CONST-CONTRACTION",
                            "cert": "FM constant contradiction: "
                                    "eliminating u1 yields 0 > %s "
                                    "with %s >= 0; R = empty"
                                    % (fs(c), fs(c)),
                            "witness": None, "preacts": None,
                            "flags": flags}
                # c < 0: vacuous, dropped
            else:
                oneD.append((A, c))
    lowers = [c / A for (A, c) in oneD if A > 0]
    uppers = [c / A for (A, c) in oneD if A < 0]
    if lowers and uppers and max(lowers) >= min(uppers):
        # D-E6 exhibition rule: prefer the max DIRECT lower if it
        # already contradicts (byte-matches the registered CF
        # certificate); otherwise the standard (max, min) pair.
        if direct_lowers and max(direct_lowers) >= min(uppers):
            a, b = max(direct_lowers), min(uppers)
        else:
            a, b = max(lowers), min(uppers)
        return {"verdict": "EMPTY", "class": "FM-1D-CONTRACTION",
                "cert": "FM 1D contradiction: eliminating u1 yields "
                        "u2 > %s AND u2 < %s with %s >= %s; R = empty"
                        % (fs(a), fs(b), fs(a), fs(b)),
                "witness": None, "preacts": None, "flags": flags}

    # ---- nonempty: rational witness by back-substitution ----------
    u2 = _choose(lowers, uppers, variant)
    lo1, hi1 = [], []
    for (a1, a2, c) in kept:
        if a1 > 0:
            lo1.append((c - a2 * u2) / a1)
        elif a1 < 0:
            hi1.append((c - a2 * u2) / a1)
    u1 = _choose(lo1, hi1, variant)
    pre = verify_region(W2, b2, (u1, u2))  # all four, explicit
    return {"verdict": "NONEMPTY", "class": "WITNESS",
            "cert": "rational witness by back-substitution; all four "
                    "strict inequalities verified",
            "witness": (u1, u2), "preacts": pre, "flags": flags}


# =====================================================================
# §2.3 KILL VALIDATION (endpoint-checked two-point record)
# =====================================================================

def eval_lift(params, hrow, x):
    """Direct nested evaluation of F_h at x (exact)."""
    b1, W2, b2, outw = (params["b1"], params["W2"],
                        params["b2"], params["outw"])
    z1 = (x[0] + b1[0], x[1] + b1[1])
    a1 = (z1[0] if z1[0] > 0 else F(0), z1[1] if z1[1] > 0 else F(0))
    z2 = (W2[0][0] * a1[0] + W2[0][1] * a1[1] + b2[0],
          W2[1][0] * a1[0] + W2[1][1] * a1[1] + b2[1])
    a2 = (z2[0] if z2[0] > 0 else F(0), z2[1] if z2[1] > 0 else F(0))
    return (outw[0] * a2[0] + outw[1] * a2[1],
            hrow[0] * a2[0] + hrow[1] * a2[1])


def two_point_validation(params, hrow, J, u0, u1):
    """§2.3: both points strictly feasible (preactivation signs
    confirmed AT BOTH endpoints), F evaluated at x_i = u_i - b1 by
    direct nested evaluation, (F(u1)-F(u0)) == J (u1-u0) exactly.
    Fail-loud.  Returns the validation record."""
    b1, W2, b2 = params["b1"], params["W2"], params["b2"]
    assert u0 != u1, "two-point validation needs DISTINCT points"
    preacts = []
    for u in (u0, u1):
        # endpoint-checked preactivation signs:
        assert u[0] > 0 and u[1] > 0, "layer-1 preact sign breach"
        pre = (W2[0][0] * u[0] + W2[0][1] * u[1] + b2[0],
               W2[1][0] * u[0] + W2[1][1] * u[1] + b2[1])
        assert pre[0] > 0 and pre[1] > 0, "layer-2 preact sign breach"
        preacts.append(pre)
    x0 = (u0[0] - b1[0], u0[1] - b1[1])
    x1 = (u1[0] - b1[0], u1[1] - b1[1])
    F0 = eval_lift(params, hrow, x0)
    F1 = eval_lift(params, hrow, x1)
    d = (u1[0] - u0[0], u1[1] - u0[1])
    want = mat_vec(J, d)
    assert F1[0] - F0[0] == want[0] and F1[1] - F0[1] == want[1], \
        "two-point identity FAILS: dF = %s, J du = %s" \
        % ((F1[0] - F0[0], F1[1] - F0[1]), want)
    return {"u0": [fs(u0[0]), fs(u0[1])],
            "u1": [fs(u1[0]), fs(u1[1])],
            "preacts0": [fs(p) for p in preacts[0]],
            "preacts1": [fs(p) for p in preacts[1]],
            "check": "PASS"}


# =====================================================================
# §2.1/§3 PER-NET PRODUCTION ANALYSIS (the per-net region decision
# FEEDING the per-lift verdicts — the production path the battery
# exercises END-TO-END)
# =====================================================================

class CostInfeasible(Exception):
    """§7.1 gate 4: the net's full §2+§3 computation exceeded 60 s.
    Recorded INFEASIBLE with the stage reached; >= 1 forces X."""
    def __init__(self, netid, stage, secs):
        Exception.__init__(self, "%s exceeded the 60s cap at stage %s "
                           "(%.1fs)" % (netid, stage, secs))
        self.netid, self.stage, self.secs = netid, stage, secs


def analyze_net(netid, params, log=lambda s: None):
    """The registered per-net computation: det W2, the H-object
    secondary verdict (D3), the §2.2 region decision ONCE, then the
    three per-lift §2.1 tree decisions.  Gates: §2.4 identity (gate 5,
    fail-loud), det J == P, two-point §2.3, 60 s cap.  Returns the
    per-net §3 record; raises AssertionError / CostInfeasible."""
    t0 = time.time()
    t_stages = {}
    b1, W2, b2, outw = (params["b1"], params["W2"], params["b2"],
                        params["outw"])

    # ---- stage 1: det W2 + H-object secondary census (D3) ----------
    detW2 = det2x2(W2)
    if detW2 < 0:
        h_verdict = "KILL"
        h_cert = ("M012 unconditional certificate: det W2 = %s < 0, "
                  "and the all-active far cone is a translated open "
                  "quadrant (always realized), so H is not the "
                  "square of any width-2 all-square-layer ReLU net "
                  "(any depth)" % fs(detW2))
    else:
        h_verdict = "NO-KILL"
        h_cert = ("det W2 = %s >= 0: the M012 all-active determinant "
                  "obstruction does not apply (no existence claim "
                  "either way — §4 one-sidedness law)" % fs(detW2))

    # ---- stage 2: the §2.2 region decision (ONCE per net) ----------
    region = decide_region(W2, b2, variant=0)
    t_stages["region"] = time.time() - t0
    log("  [%s] stage region done at %.4fs (%s/%s)"
        % (netid, t_stages["region"], region["verdict"],
           region["class"]))

    # ---- stage 3: the three per-lift §2.1 tree decisions ----------
    lifts = {}
    for hname, hrow in LIFTS:
        W3 = W3_of(outw, hrow)
        d_id = detW3_identity(hname, outw)
        d_dir = det2x2(W3)
        assert d_id == d_dir, (                     # gate 5
            "gate 5 identity breach %s/%s: detW3 identity %s != direct "
            "%s" % (netid, hname, d_id, d_dir))
        Pval = d_id * detW2
        rec = {"detW3_identity": fs(d_id), "detW3_direct": fs(d_dir),
               "P": fs(Pval), "J": None, "detJ": None,
               "two_point": None}
        if Pval > 0:
            rec["verdict"] = "INCONCLUSIVE-POSITIVE"
            rec["cert_class"] = "P-POSITIVE"
            rec["cert"] = ("P = det(W3) det(W2) = %s > 0: no negative "
                           "piece slope is possible AT ALL (one sign "
                           "class; §2.1)" % fs(Pval))
        elif Pval == 0:
            rec["verdict"] = "INCONCLUSIVE-SINGULAR"
            rec["cert_class"] = "P-SINGULAR"
            rec["cert"] = ("P = 0 => every piece slope W3 D2 W2 D1 of "
                           "F_h is singular (the F1 reading); the "
                           "battery can never fire at P = 0")
        else:
            if region["verdict"] == "NONEMPTY":
                rec["verdict"] = "KILL"
                rec["cert_class"] = "KILL-FULL"
                u0 = region["witness"]
                reg1 = decide_region(W2, b2, variant=1)
                assert reg1["verdict"] == "NONEMPTY", \
                    "region verdict changed between variants (bug)"
                u1 = reg1["witness"]
                J = mat_mul(W3, W2)
                detJ = det2x2(J)
                assert detJ == Pval, \
                    "det J != P (slope algebra breach) %s/%s" \
                    % (netid, hname)
                tp = two_point_validation(params, hrow, J, u0, u1)
                rec["J"] = [[fs(J[0][0]), fs(J[0][1])],
                            [fs(J[1][0]), fs(J[1][1])]]
                rec["detJ"] = fs(detJ)
                rec["two_point"] = tp
                rec["cert"] = ("KILL: P = %s < 0 and the fully-active "
                               "region is nonempty (witness %s); on "
                               "it F_h is affine with slope J = W3 W2, "
                               "det J = %s = P; by M012/S1 F_h is not "
                               "the square of any width-2 all-square-"
                               "layer ReLU net (any depth). Two-point "
                               "endpoint-checked validation PASS."
                               % (fs(Pval), "(%s,%s)" % (fs(u0[0]),
                                                         fs(u0[1])),
                                  fs(detJ)))
            else:
                rec["verdict"] = "INCONCLUSIVE-EMPTY"
                rec["cert_class"] = "REGION-EMPTY:" + region["class"]
                rec["cert"] = ("P = %s < 0 but the fully-active region "
                               "is EMPTY (%s): the all-active pattern "
                               "is unrealizable, so no negative-det "
                               "piece slope is realized; the kill must "
                               "NOT fire. %s"
                               % (fs(Pval), region["class"],
                                  region["cert"]))
        lifts[hname] = rec
    t_stages["lifts"] = time.time() - t0 - t_stages["region"]
    t_stages["total"] = time.time() - t0
    if t_stages["total"] > CAP_SECONDS:
        raise CostInfeasible(netid, "total", t_stages["total"])
    near_cap = t_stages["total"] > CAP_SECONDS / 2
    if near_cap:
        log("  [%s] WARNING: %.1fs is within 2x of the 60s cap"
            % (netid, t_stages["total"]))
    return {"netid": netid, "status": "OK",
            "params": {"b1": [fs(v) for v in b1],
                       "W2": [[fs(v) for v in r] for r in W2],
                       "b2": [fs(v) for v in b2],
                       "outw": [fs(v) for v in outw]},
            "detW2": fs(detW2),
            "h_verdict": h_verdict, "h_cert": h_cert,
            "region": {"verdict": region["verdict"],
                       "class": region["class"],
                       "cert": region["cert"],
                       "witness": (None if region["witness"] is None
                                   else [fs(v) for v in
                                         region["witness"]]),
                       "preacts": (None if region["preacts"] is None
                                   else [fs(v) for v in
                                         region["preacts"]]),
                       "flags": region["flags"]},
            "lifts": lifts,
            "seconds_meta": {k: round(v, 4)
                             for k, v in t_stages.items()},
            "near_cap_flag": near_cap}


def safe_analyze(netid, params, log):
    """§7.1 gate 6 void rule: an assert-class divergence or cost-cap
    breach VOIDs / INFEASIBLEs the affected net — recorded, never
    patched; the census continues so the orchestrator sees the full
    state.  Any bad net forces X (forced MIXED)."""
    try:
        return analyze_net(netid, params, log)
    except CostInfeasible as e:
        log("[%s] INFEASIBLE at %s (%.1fs) — recorded (forces X)"
            % (netid, e.stage, e.secs))
        return {"netid": netid, "status": "INFEASIBLE",
                "stage_reached": e.stage,
                "seconds_meta": round(e.secs, 4)}
    except AssertionError as e:
        log("[%s] VOID (assert-class divergence): %s" % (netid, e))
        return {"netid": netid, "status": "VOID", "reason": str(e)}


# =====================================================================
# §3 OUTPUT-ROW ASSEMBLY (fixed-format; identical delimiters; D-E8)
# =====================================================================

def format_net_row(rec):
    p = rec["params"]
    reg = rec["region"]
    if reg["verdict"] == "NONEMPTY":
        ev = "witness=(%s);preacts=(%s)" % (
            ",".join(reg["witness"]), ",".join(reg["preacts"]))
    else:
        ev = "cert=%s" % reg["cert"]
    return ("NET|{nid}|b1={b1}|W2={W2}|b2={b2}|outw={ow}|detW2={dw2}"
            "|H={h}|REGION={rv}|REGIONCERT={rc}|REGIONEV={ev}").format(
        nid=rec["netid"], b1=",".join(p["b1"]),
        W2="%s;%s" % (",".join(p["W2"][0]), ",".join(p["W2"][1])),
        b2=",".join(p["b2"]), ow=",".join(p["outw"]),
        dw2=rec["detW2"], h=rec["h_verdict"], rv=reg["verdict"],
        rc=reg["class"], ev=ev)


def format_lift_row(netid, hname, lrec):
    return ("LIFT|{nid}|{h}|DETW3ID={a}|DETW3DIRECT={b}|P={p}"
            "|VERDICT={v}|CERTCLASS={c}").format(
        nid=netid, h=hname, a=lrec["detW3_identity"],
        b=lrec["detW3_direct"], p=lrec["P"], v=lrec["verdict"],
        c=lrec["cert_class"])


def format_killcert_row(netid, hname, lrec):
    tp = lrec["two_point"]
    return ("KILLCERT|{nid}|{h}|J={j}|DETJ={d}|U0={u0}|U1={u1}"
            "|PREACTS0={p0}|PREACTS1={p1}|TWOPT={t}").format(
        nid=netid, h=hname,
        j="%s;%s" % (",".join(lrec["J"][0]), ",".join(lrec["J"][1])),
        d=lrec["detJ"], u0=",".join(tp["u0"]), u1=",".join(tp["u1"]),
        p0=",".join(tp["preacts0"]), p1=",".join(tp["preacts1"]),
        t=tp["check"])


def format_time_row(netid, rec):
    t = rec["seconds_meta"]
    return ("TIME|{nid}|secs_total={a}|secs_region={b}|secs_lifts={c}"
            "|near_cap={nc}").format(
        nid=netid, a=t["total"], b=t["region"], c=t["lifts"],
        nc=rec["near_cap_flag"])


def all_rows(rec):
    """The production per-net row block: NET row, three LIFT rows,
    one KILLCERT row per kill, TIME row (the battery asserts these
    byte-exact on the mini-cohort — the END-TO-END assembly case)."""
    rows = [format_net_row(rec)]
    for hname, _ in LIFTS:
        lrec = rec["lifts"][hname]
        rows.append(format_lift_row(rec["netid"], hname, lrec))
        if lrec["verdict"] == "KILL":
            rows.append(format_killcert_row(rec["netid"], hname, lrec))
    rows.append(format_time_row(rec["netid"], rec))
    return rows


# =====================================================================
# COHORT TALLIES + §5 ADJUDICATION (frozen bars; §6 consequences)
# =====================================================================

def cohort_tallies(records):
    kappa = 0
    per_net = {}
    kill_map = []
    eps = tau = 0
    verdict_map = []
    for r in records:
        if r.get("status") != "OK":
            continue
        kn = 0
        for hname, _ in LIFTS:
            v = r["lifts"][hname]["verdict"]
            verdict_map.append((r["netid"], hname, v))
            if v == "KILL":
                kn += 1
                kill_map.append((r["netid"], hname))
        per_net[r["netid"]] = kn
        kappa += kn
        if r["region"]["verdict"] == "EMPTY":
            eps += 1
        if F(r["detW2"]) < 0:
            tau += 1
    return {"kappa": kappa, "per_net_kill_counts": per_net,
            "epsilon": eps, "tau": tau, "kill_map": kill_map,
            "verdict_map": verdict_map}


E_CLAIM = ("E — OBSTRUCTION-BITES: the width-2 all-square determinant "
           "obstruction (M012/S1) bites at cohort scale on the "
           "registered lift family: kappa/84 certified exclusions "
           "(each an unconditional theorem-instance per combo); Tier "
           "1 is a practical first-pass instrument for H013's census "
           "programme.")
E_CONS = ("§6 E: Tier 1 remains a registered battery leg; follow-up "
          "(a future prereg) may extend the lift family (general "
          "affine h) or attack the N1/N2 legs; the §29 status stays "
          "worker-grade.")
M_CLAIM = ("M — SPARSE-MAP: the obstruction bites only sparsely "
           "(kappa/84); the registered finding is the scoped kill map "
           "— each kill a certified unconditional exclusion — plus "
           "the structural map of where the obstruction CAN bite "
           "(per-net det products and region feasibility); Tier 1 is "
           "an exact but sparse instrument on this family.")
M_CONS = ("§6 M: the map is the finding; H013's boundary-theory leg "
          "proceeds with Tier 1 registered as a cheap exact "
          "first-pass, sparse; no storage-leg revival (no G existence "
          "is claimed or implied).")
K_CLAIM = ("K — NEVER-FIRES-AT-SCALE: on the exp-038 cohort's "
           "registered lift family, the Tier-1 determinant kill "
           "fires on 0/84 combinations: the M012 obstruction, though "
           "PROVEN, does not bite at cohort scale for the lift "
           "factorization question. Tier 1 is not a practical "
           "instrument on this family and is retired from the H013 "
           "battery; the census's finding is the structural map "
           "(per-net det products, region feasibility strata). H013's "
           "boundary leg must proceed via the N1/N2-type wall "
           "conditions; the storage leg stays dead at cohort scale.")
K_CONS = ("§6 K: Tier 1 is RETIRED from the H013 battery for this "
          "family (recorded with the map); H013's leg 1 (boundary "
          "theory) proceeds via wall-preimage/slope-factorization "
          "conditions (the record's registered-design queue items "
          "4-5); the storage leg stays dead at cohort scale per the "
          "record's own honesty line. A K landing is a RESULT, "
          "recorded with equal prominence.")
X_CLAIM = ("X — forced MIXED: a gate breach occurred (VOID/INFEASIBLE "
           "net, loader nondeterminism, join mismatch, or control "
           "failure). MIXED stays MIXED; full tables; no post-hoc "
           "refinement without a fresh preregistration.")
X_CONS = ("§7.1 gate 6 void rule: the affected output is voided; "
          "re-registration, never silent patching.")


def adjudicate(kappa, gate_breach, log=lambda s: None):
    """§5 + §13.4, pre-committed at the frozen bars."""
    if gate_breach:
        out = {"kappa": kappa, "branch": "X", "claim_wording": X_CLAIM,
               "consequence": X_CONS}
    elif kappa >= 9:
        out = {"kappa": kappa, "branch": "E", "claim_wording": E_CLAIM,
               "consequence": E_CONS}
    elif kappa >= 1:
        out = {"kappa": kappa, "branch": "M", "claim_wording": M_CLAIM,
               "consequence": M_CONS}
    else:
        out = {"kappa": kappa, "branch": "K", "claim_wording": K_CLAIM,
               "consequence": K_CONS}
    log("== BRANCH: %s (kappa = %d) ==" % (out["branch"], kappa))
    return out


# =====================================================================
# §7.7 battery-only boundedness corroboration (D-E5)
# =====================================================================

def region_bounded(W2, b2):
    """Exact: is R = {u > 0 : W2 u + b2 > 0} BOUNDED?  R's recession
    cone is {d >= 0 : W2 d >= 0}; it is nontrivial iff the normalized
    system {d1 + d2 = 1, d >= 0, W2 d >= 0} is feasible.  Substituting
    d2 = 1 - d1 gives a 1D exact interval intersection on d1 in
    [0,1].  Battery-only corroboration (D-E5), never a census gate."""
    lo, hi = F(0), F(1)
    for r in (0, 1):
        a, c = W2[r][0], W2[r][1]
        A, B = a - c, -c            # a d1 + c (1 - d1) >= 0
        if A > 0:
            lo = max(lo, B / A)
        elif A < 0:
            hi = min(hi, B / A)
        else:
            if B > 0:
                return True         # infeasible -> cone = {0}
    return lo > hi                  # empty segment -> cone = {0}


# =====================================================================
# §7 SELF-TEST BATTERY (the launch gate; L3; the exp-049/050 lessons)
# =====================================================================

# ---- the §7.3 record-anchored control table (hand-derived in the
#      frozen prereg §7.3; verified by the §13 freeze layer) --------
CTRL_DET_W2 = {"rand02": F(-29, 9), "rand11": F(-8, 9),
               "rand25": F(-37, 18)}
CTRL_DET_W3 = {("rand02", "x1"): F(3, 2), ("rand02", "x2"): F(-11, 6),
               ("rand02", "x1+x2"): F(-1, 3),
               ("rand11", "x1"): F(-7, 6), ("rand11", "x2"): F(2, 3),
               ("rand11", "x1+x2"): F(-1, 2),
               ("rand25", "x1"): F(-1, 3), ("rand25", "x2"): F(-4, 3),
               ("rand25", "x1+x2"): F(-5, 3)}
CTRL_P = {("rand02", "x1"): F(-29, 6), ("rand02", "x2"): F(319, 54),
          ("rand02", "x1+x2"): F(29, 27),
          ("rand11", "x1"): F(28, 27), ("rand11", "x2"): F(-16, 27),
          ("rand11", "x1+x2"): F(4, 9),
          ("rand25", "x1"): F(37, 54), ("rand25", "x2"): F(74, 27),
          ("rand25", "x1+x2"): F(185, 54)}
CTRL_VERDICT = {("rand02", "x1"): "KILL",
                ("rand02", "x2"): "INCONCLUSIVE-POSITIVE",
                ("rand02", "x1+x2"): "INCONCLUSIVE-POSITIVE",
                ("rand11", "x1"): "INCONCLUSIVE-POSITIVE",
                ("rand11", "x2"): "INCONCLUSIVE-EMPTY",
                ("rand11", "x1+x2"): "INCONCLUSIVE-POSITIVE",
                ("rand25", "x1"): "INCONCLUSIVE-POSITIVE",
                ("rand25", "x2"): "INCONCLUSIVE-POSITIVE",
                ("rand25", "x1+x2"): "INCONCLUSIVE-POSITIVE"}
SUBNETS = (("rand02", 2), ("rand11", 11), ("rand25", 25))

# ---- the §7.4/§7.5 constructed controls (params per the prereg) ---
CE = P((0, 0), ((1, -2), (-2, 1)), (3, 3), (1, 0))
CDELTA = P((0, 0), ((1, 2), (2, 4)), (-1, -1), (1, 0))
CF = P((0, 0), ((1, -3), (-3, 1)), (-1, -1), (1, 0))


def battery(log=print):
    """The FULL §7 control battery (the launch gate, §7.1 gate 3).
    ALL cases must pass before any census output exists; launch mode
    runs this FIRST (the lambda82 both-outcomes law: kills K1/CE AND
    no-kills K2-K9/CΔ/CF; the FM degenerate units; the END-TO-END
    production paths; the §7.6 join; loader determinism; the
    single-net smoke).  NO census, NO results files."""
    ok = []

    def case(name, cond):
        ok.append(bool(cond))
        log("[%s] %s" % ("PASS" if cond else "FAIL", name))
        assert cond, "SELF-TEST BATTERY FAILURE: %s" % name

    # ---- universe (D12) ------------------------------------------
    case("universe: NETS == the frozen 28-net list, verbatim",
         NETS == [2, 3, 5, 6, 15, 22, 23, 27, 30, 7, 8, 9, 10, 11, 12,
                  14, 16, 17, 18, 19, 20, 21, 24, 26, 29, 1, 4, 25]
         and len(set(NETS)) == 28)
    case("universe: 84 = 28 nets x 3 lifts; no pair scan exists",
         len(NETS) * 3 == 84)

    # ---- loader determinism (battery scope D-E4) ------------------
    for k in (1, 2, 11, 25):
        _, pa = fc1.random_net(k)
        _, pb = fc1.random_net(k)
        case("loader determinism: rand%02d double reload byte-equal"
             % k, pa == pb)

    # ---- §7.6 the corroboration join (fail-loud) ------------------
    with open(JOIN_PATH) as f:
        join = json.load(f)["cohort"]
    sub_params = {}
    for name, k in SUBNETS:
        _, pars = fc1.random_net(k)
        sub_params[name] = params_from_strings(pars)
        j = join[name]["params_firsthand"]
        case("join %s: loaded params BYTE-EQUAL to JSON "
             "params_firsthand (b1, W2, b2, outw)"
             % name,
             pars["b1"] == j["b1"] and pars["W2"] == j["W2"]
             and pars["b2"] == j["b2"] and pars["outw"] == j["outw"])

    # ---- §7.3 K1-K9 END-TO-END through the production path --------
    # (analyze_net: per-net region decision FEEDS the per-lift
    #  verdicts — the exp-050 twice-learned lesson)
    sub_recs = {}
    for name, k in SUBNETS:
        rec = analyze_net(name, sub_params[name], lambda s: None)
        sub_recs[name] = rec
        case("control %s: det W2 == %s (own computation; JSON "
             "byte-equal)" % (name, fs(CTRL_DET_W2[name])),
             F(rec["detW2"]) == CTRL_DET_W2[name]
             and rec["detW2"] == join[name]["detW2"])
        for hname, _ in LIFTS:
            lrec = rec["lifts"][hname]
            jl = join[name]["lifts"][hname]
            case("control %s/%s: det W3 == %s (identity == direct, "
                 "gate 5; JSON byte-equal)"
                 % (name, hname, fs(CTRL_DET_W3[(name, hname)])),
                 lrec["detW3_identity"] == lrec["detW3_direct"]
                 and F(lrec["detW3_identity"])
                 == CTRL_DET_W3[(name, hname)]
                 and lrec["detW3_identity"] == jl["detW3"])
            case("control %s/%s: P == %s (JSON byte-equal); verdict "
                 "== %s" % (name, hname, fs(CTRL_P[(name, hname)]),
                            CTRL_VERDICT[(name, hname)]),
                 F(lrec["P"]) == CTRL_P[(name, hname)]
                 and lrec["P"] == jl["detW3*detW2"]
                 and lrec["verdict"] == CTRL_VERDICT[(name, hname)])

    # ---- K1: THE known-answer KILL, full certificate ---------------
    r02 = sub_recs["rand02"]
    k1 = r02["lifts"]["x1"]
    case("K1: KILL with J == [[-11/12,-119/36],[-1,5/3]] exactly",
         k1["J"] == [["-11/12", "-119/36"], ["-1", "5/3"]])
    case("K1: det J == -29/6 == P (byte-matching the record's "
         "realized far slope)",
         k1["detJ"] == "-29/6" and k1["detJ"] == k1["P"])
    case("K1: two-point endpoint-checked validation PASS with "
         "DISTINCT strictly feasible points",
         k1["two_point"]["check"] == "PASS"
         and k1["two_point"]["u0"] != k1["two_point"]["u1"])
    case("K1: region NONEMPTY; prereg witness (1/6,19/3) verifies with "
         "preacts EXACTLY (157/18, 1/36) (hand-derived)",
         r02["region"]["verdict"] == "NONEMPTY"
         and verify_region(sub_params["rand02"]["W2"],
                           sub_params["rand02"]["b2"],
                           (F(1, 6), F(19, 3))) == (F(157, 18),
                                                    F(1, 36)))
    case("K1: engine's own witness verifies (all four strict "
         "inequalities explicit)",
         verify_region(sub_params["rand02"]["W2"],
                       sub_params["rand02"]["b2"],
                       tuple(F(v) for v in r02["region"]["witness"]))
         is not None)

    # ---- K4: the P<0-but-EMPTY case (kill must NOT fire) -----------
    r11 = sub_recs["rand11"]
    case("K4: P = -16/27 < 0 but region EMPTY via ROWSIGN row 0 -> "
         "INCONCLUSIVE-EMPTY; the kill must NOT fire",
         r11["lifts"]["x2"]["verdict"] == "INCONCLUSIVE-EMPTY"
         and r11["region"]["verdict"] == "EMPTY"
         and r11["region"]["class"] == "ROWSIGN"
         and "row 0" in r11["region"]["cert"]
         and r11["lifts"]["x2"]["cert_class"]
         == "REGION-EMPTY:ROWSIGN")

    # ---- rand25: secondary structure certificate -------------------
    r25 = sub_recs["rand25"]
    case("rand25: region EMPTY via ROWSIGN row 1 (secondary "
         "structure; primary certs are the positive products)",
         r25["region"]["verdict"] == "EMPTY"
         and r25["region"]["class"] == "ROWSIGN"
         and "row 1" in r25["region"]["cert"]
         and all(r25["lifts"][h]["verdict"]
                 == "INCONCLUSIVE-POSITIVE" for h, _ in LIFTS))

    # ---- join: rand11/rand25 hand-proof ROW INDEX agreement (D-E10) -
    for name, rowidx in (("rand11", 0), ("rand25", 1)):
        proof = join[name]["fully_active_infeasibility_hand_proof"]
        m = re.search(r"row (\d)", proof)
        case("join %s: JSON hand proof is a row-%d row-sign proof "
             "agreeing with the engine" % (name, rowidx),
             proof is not None and m is not None
             and int(m.group(1)) == rowidx
             and sub_recs[name]["region"]["class"] == "ROWSIGN")

    # ---- join: rand02 witness agrees nonnull ------------------------
    case("join rand02: JSON fully_active_region_witness (1/6,19/3) is "
         "nonnull and strictly feasible per the engine",
         join["rand02"]["fully_active_region_witness"] == ["1/6", "19/3"]
         and sub_recs["rand02"]["region"]["verdict"] == "NONEMPTY")

    # ---- the subsample tally (byte-matching the record) -------------
    tally = sum(1 for r in sub_recs.values() for h, _ in LIFTS
                if r["lifts"][h]["verdict"] == "KILL")
    case("subsample control tally: 1 KILL / 8 INCONCLUSIVE "
         "byte-matches the record", tally == 1)
    case("subsample H-object: det W2 < 0 on 3/3 -> H=KILL 3/3 "
         "(the M012 secondary census)",
         all(r["h_verdict"] == "KILL" for r in sub_recs.values()))

    # ---- §7.4 CE: the constructed KILL (bounded region) -------------
    ce = analyze_net("CE", CE, lambda s: None)
    case("CE: det W2 = -3, det W3 = 1 (W3 = I), P = -3 < 0",
         ce["detW2"] == "-3" and ce["lifts"]["x2"]["P"] == "-3")
    case("CE: region NONEMPTY; prereg witness (1/2,1/2) verifies "
         "with preacts EXACTLY (5/2,5/2)",
         ce["region"]["verdict"] == "NONEMPTY"
         and verify_region(CE["W2"], CE["b2"], (F(1, 2), F(1, 2)))
         == (F(5, 2), F(5, 2)))
    case("CE: prereg second validation point (1/2,1/4) verifies with "
         "preacts EXACTLY (3, 9/4)",
         verify_region(CE["W2"], CE["b2"], (F(1, 2), F(1, 4)))
         == (F(3), F(9, 4)))
    case("CE: h=x2 KILL with J == W2 == [[1,-2],[-2,1]], det J = -3",
         ce["lifts"]["x2"]["verdict"] == "KILL"
         and ce["lifts"]["x2"]["J"] == [["1", "-2"], ["-2", "1"]]
         and ce["lifts"]["x2"]["detJ"] == "-3")
    case("CE: two-point identity on the PREREG's points (1/2,1/2),"
         "(1/2,1/4) holds exactly (own machinery)",
         two_point_validation(CE, (F(1), F(1)),
                              ((F(1), F(-2)), (F(-1), F(-1))),
                              (F(1, 2), F(1, 2)),
                              (F(1, 2), F(1, 4)))["check"] == "PASS")
    case("CE: region BOUNDED (recession cone {0}; battery-only "
         "corroboration D-E5) — the bounded-nonempty §7.7 shape",
         region_bounded(CE["W2"], CE["b2"]) is True)
    case("CE production 3-lift (D-E11): x1 P=0 SINGULAR; x2 KILL; "
         "x1+x2 KILL with J == [[1,-2],[-1,-1]], det J = -3",
         ce["lifts"]["x1"]["verdict"] == "INCONCLUSIVE-SINGULAR"
         and ce["lifts"]["x1"]["P"] == "0"
         and ce["lifts"]["x1+x2"]["verdict"] == "KILL"
         and ce["lifts"]["x1+x2"]["J"] == [["1", "-2"], ["-1", "-1"]]
         and ce["lifts"]["x1+x2"]["detJ"] == "-3")

    # ---- §7.5 CΔ: P = 0 with NONEMPTY region (must NOT kill) --------
    cdel = analyze_net("CDELTA", CDELTA, lambda s: None)
    case("CΔ: det W2 = 0, det W3 = 1, P = 0; region NONEMPTY; all "
         "three lifts INCONCLUSIVE-SINGULAR (never kill at P = 0)",
         cdel["detW2"] == "0"
         and cdel["region"]["verdict"] == "NONEMPTY"
         and all(cdel["lifts"][h]["verdict"]
                 == "INCONCLUSIVE-SINGULAR"
                 and cdel["lifts"][h]["P"] == "0" for h, _ in LIFTS))
    case("CΔ: prereg witness (1/2,1/2) verifies with preacts EXACTLY "
         "(1/2, 2)",
         verify_region(CDELTA["W2"], CDELTA["b2"],
                       (F(1, 2), F(1, 2))) == (F(1, 2), F(2)))
    case("CΔ: H = NO-KILL (det W2 = 0 >= 0; no existence claim)",
         cdel["h_verdict"] == "NO-KILL")

    # ---- §7.5 CF: FM-only emptiness (row-sign does NOT apply) ------
    cfreg = decide_region(CF["W2"], CF["b2"])
    case("CF: row-sign shortcut does NOT apply (both rows have a "
         "positive entry)", cfreg["class"] != "ROWSIGN")
    case("CF: EMPTY via FM with the certificate EXACTLY the "
         "registered u2-interval 'u2 > 0 AND u2 < -1/2 with 0 >= -1/2'",
         cfreg["verdict"] == "EMPTY"
         and cfreg["class"] == "FM-1D-CONTRACTION"
         and cfreg["cert"] == ("FM 1D contradiction: eliminating u1 "
                               "yields u2 > 0 AND u2 < -1/2 with "
                               "0 >= -1/2; R = empty"))
    cfr = analyze_net("CF", CF, lambda s: None)
    case("CF: det W2 = -8; h=x2 P = -8 < 0 -> INCONCLUSIVE-EMPTY "
         "(kill must NOT fire); h=x1 P = 0 SINGULAR; h=x1+x2 "
         "P = -8 INCONCLUSIVE-EMPTY",
         cfr["detW2"] == "-8"
         and cfr["lifts"]["x2"]["verdict"] == "INCONCLUSIVE-EMPTY"
         and cfr["lifts"]["x1"]["verdict"] == "INCONCLUSIVE-SINGULAR"
         and cfr["lifts"]["x1+x2"]["verdict"]
         == "INCONCLUSIVE-EMPTY"
         and cfr["lifts"]["x1+x2"]["P"] == "-8")

    # ---- §7.7 FM degenerate-branch units (L2 explicit, each tested) -
    zr_drop = decide_region(((F(1), F(0)), (F(0), F(0))),
                            (F(-1), F(5)))
    case("FM unit: zero W2 row with b2 = 5 > 0 -> vacuous DROP "
         "(flagged), region NONEMPTY, witness (2,1) verifies",
         zr_drop["verdict"] == "NONEMPTY"
         and any("ZERO-ROW-VACUOUS-DROP row 1" in f
                 for f in zr_drop["flags"])
         and zr_drop["witness"] == (F(2), F(1))
         and verify_region(((F(1), F(0)), (F(0), F(0))),
                           (F(-1), F(5)), zr_drop["witness"])
         == (F(1), F(5)))
    zr_triv = decide_region(((F(1), F(0)), (F(0), F(0))),
                            (F(-1), F(0)))
    zr_triv2 = decide_region(((F(1), F(0)), (F(0), F(0))),
                              (F(-1), F(-7, 6)))
    case("FM unit: zero W2 row with b2 <= 0 (0 and -7/6) -> EMPTY "
         "TRIVIAL-ZEROROW (D-E2: the specific degenerate branch, "
         "not row-sign)",
         zr_triv["verdict"] == "EMPTY"
         and zr_triv["class"] == "TRIVIAL-ZEROROW"
         and zr_triv2["verdict"] == "EMPTY"
         and zr_triv2["class"] == "TRIVIAL-ZEROROW")
    cc = decide_region(((F(1), F(2)), (F(-1), F(-2))),
                       (F(-2), F(2)))
    case("FM unit: coincident contradictory strict boundaries "
         "(u1+2u2 > 2 from b2[0]=-2 AND u1+2u2 < 2 from b2[1]=+2; "
         "rows (1,2)/(-1,-2)) -> EMPTY FM-CONST-CONTRACTION, "
         "certificate '0 > 0 with 0 >= 0' (row-sign does NOT fire: "
         "b2[1] = 2 > 0)",
         cc["verdict"] == "EMPTY"
         and cc["class"] == "FM-CONST-CONTRACTION"
         and cc["cert"].endswith("0 > 0 with 0 >= 0; R = empty")
         and any("PARALLEL-COINCIDENT-W2-BOUNDARIES" in f
                 for f in cc["flags"]))
    par = decide_region(((F(1), F(1)), (F(2), F(2))), (F(0), F(-4)))
    case("FM unit: parallel redundant boundaries (rows (1,1)/(2,2)) "
         "-> NONEMPTY (FM verbatim; parallel flag), witness (2,1) "
         "verifies",
         par["verdict"] == "NONEMPTY"
         and any("PARALLEL-COINCIDENT-W2-BOUNDARIES" in f
                 for f in par["flags"])
         and par["witness"] == (F(2), F(1))
         and verify_region(((F(1), F(1)), (F(2), F(2))),
                           (F(0), F(-4)), par["witness"])
         == (F(3), F(2)))
    case("§7.7 shapes: rand02 UNBOUNDED-nonempty; CE BOUNDED-"
         "nonempty (all four region shapes exercised)",
         region_bounded(sub_params["rand02"]["W2"],
                        sub_params["rand02"]["b2"]) is False
         and region_bounded(CE["W2"], CE["b2"]) is True)
    case("D10 (freeze-adjudicated): rand02 recession direction (1,1) "
         "gives W2 (1,1)^T == (2/3, 2) exactly (the corrected value)",
         mat_vec(sub_params["rand02"]["W2"], (F(1), F(1)))
         == (F(2, 3), F(2)))

    # ---- END-TO-END: output-row assembly (byte-exact; D-E8) -------
    expected_rows = [
        "NET|CE|b1=0,0|W2=1,-2;-2,1|b2=3,3|outw=1,0|detW2=-3|H=KILL"
        "|REGION=NONEMPTY|REGIONCERT=WITNESS"
        "|REGIONEV=witness=(9/8,3/2);preacts=(9/8,9/4)",
        "LIFT|CE|x1|DETW3ID=0|DETW3DIRECT=0|P=0"
        "|VERDICT=INCONCLUSIVE-SINGULAR|CERTCLASS=P-SINGULAR",
        "LIFT|CE|x2|DETW3ID=1|DETW3DIRECT=1|P=-3|VERDICT=KILL"
        "|CERTCLASS=KILL-FULL",
        "KILLCERT|CE|x2|J=1,-2;-2,1|DETJ=-3|U0=9/8,3/2|U1=15/32,3/4"
        "|PREACTS0=9/8,9/4|PREACTS1=63/32,45/16|TWOPT=PASS",
        "LIFT|CE|x1+x2|DETW3ID=1|DETW3DIRECT=1|P=-3|VERDICT=KILL"
        "|CERTCLASS=KILL-FULL",
        "KILLCERT|CE|x1+x2|J=1,-2;-1,-1|DETJ=-3|U0=9/8,3/2"
        "|U1=15/32,3/4|PREACTS0=9/8,9/4|PREACTS1=63/32,45/16"
        "|TWOPT=PASS",
        "NET|CDELTA|b1=0,0|W2=1,2;2,4|b2=-1,-1|outw=1,0|detW2=0"
        "|H=NO-KILL|REGION=NONEMPTY|REGIONCERT=WITNESS"
        "|REGIONEV=witness=(1,1);preacts=(2,5)",
        "LIFT|CDELTA|x1|DETW3ID=0|DETW3DIRECT=0|P=0"
        "|VERDICT=INCONCLUSIVE-SINGULAR|CERTCLASS=P-SINGULAR",
        "LIFT|CDELTA|x2|DETW3ID=1|DETW3DIRECT=1|P=0"
        "|VERDICT=INCONCLUSIVE-SINGULAR|CERTCLASS=P-SINGULAR",
        "LIFT|CDELTA|x1+x2|DETW3ID=1|DETW3DIRECT=1|P=0"
        "|VERDICT=INCONCLUSIVE-SINGULAR|CERTCLASS=P-SINGULAR",
        "NET|CF|b1=0,0|W2=1,-3;-3,1|b2=-1,-1|outw=1,0|detW2=-8"
        "|H=KILL|REGION=EMPTY|REGIONCERT=FM-1D-CONTRACTION"
        "|REGIONEV=cert=FM 1D contradiction: eliminating u1 yields "
        "u2 > 0 AND u2 < -1/2 with 0 >= -1/2; R = empty",
        "LIFT|CF|x1|DETW3ID=0|DETW3DIRECT=0|P=0"
        "|VERDICT=INCONCLUSIVE-SINGULAR|CERTCLASS=P-SINGULAR",
        "LIFT|CF|x2|DETW3ID=1|DETW3DIRECT=1|P=-8"
        "|VERDICT=INCONCLUSIVE-EMPTY"
        "|CERTCLASS=REGION-EMPTY:FM-1D-CONTRACTION",
        "LIFT|CF|x1+x2|DETW3ID=1|DETW3DIRECT=1|P=-8"
        "|VERDICT=INCONCLUSIVE-EMPTY"
        "|CERTCLASS=REGION-EMPTY:FM-1D-CONTRACTION",
    ]
    got_rows = []
    for rec in (ce, cdel, cfr):
        rows = all_rows(rec)
        got_rows.extend(rows[:-1])         # TIME rows checked below
        trow = rows[-1]
        case("row assembly: %s TIME row well-formed (secs floats "
             "clearly _meta-marked field names, near_cap flag)"
             % rec["netid"],
             trow.startswith("TIME|%s|secs_total=" % rec["netid"])
             and trow.endswith(
                 "|near_cap=%s" % rec["near_cap_flag"]))
    case("row assembly: mini-cohort NET/LIFT/KILLCERT rows "
         "BYTE-EXACT vs the hand-derived expected encodings "
         "(fixed format, identical delimiters)",
         got_rows == expected_rows)

    # ---- END-TO-END: cohort tallies + adjudication on the
    #      mini-cohort (production calling path) ---------------------
    tal = cohort_tallies([ce, cdel, cfr])
    case("mini-cohort tallies: kappa = 2 (CE x2, CE x1+x2), "
         "epsilon = 1 (CF), tau = 2 (CE, CF)",
         tal["kappa"] == 2 and tal["epsilon"] == 1 and tal["tau"] == 2
         and tal["per_net_kill_counts"]
         == {"CE": 2, "CDELTA": 0, "CF": 0}
         and sorted(tal["kill_map"])
         == [("CE", "x1+x2"), ("CE", "x2")])
    adj = adjudicate(tal["kappa"], False, lambda s: None)
    case("adjudicate: kappa = 2 -> M (SPARSE-MAP) with the §5 fixed "
         "wording and §6 consequence",
         adj["branch"] == "M" and adj["claim_wording"].startswith(
             "M — SPARSE-MAP") and adj["consequence"].startswith(
             "§6 M"))
    case("adjudicate: kappa = 9 -> E at the bar (>= 9)",
         adjudicate(9, False, lambda s: None)["branch"] == "E")
    case("adjudicate: kappa = 8 -> M (strictly below the E bar)",
         adjudicate(8, False, lambda s: None)["branch"] == "M")
    case("adjudicate: kappa = 1 -> M",
         adjudicate(1, False, lambda s: None)["branch"] == "M")
    case("adjudicate: kappa = 0 -> K (NEVER-FIRES-AT-SCALE) with the "
         "§6 retirement consequence",
         adjudicate(0, False, lambda s: None)["branch"] == "K")
    case("adjudicate: any gate breach -> X (forced MIXED); X stays X",
         adjudicate(0, True, lambda s: None)["branch"] == "X"
         and adjudicate(9, True, lambda s: None)["branch"] == "X")

    # ---- seconds-scale single-net cohort smoke (rand02; the FULL
    #      production per-net path on a REAL cohort net; no census,
    #      no results files) -----------------------------------------
    t0 = time.time()
    _, pars02 = fc1.random_net(2)
    smoke = analyze_net("rand02", params_from_strings(pars02),
                        lambda s: None)
    case("smoke rand02: production path end-to-end — region NONEMPTY "
         "feeding x1 KILL / x2 and x1+x2 INCONCLUSIVE-POSITIVE; "
         "H=KILL; all gates pass",
         smoke["region"]["verdict"] == "NONEMPTY"
         and smoke["lifts"]["x1"]["verdict"] == "KILL"
         and smoke["lifts"]["x2"]["verdict"]
         == "INCONCLUSIVE-POSITIVE"
         and smoke["lifts"]["x1+x2"]["verdict"]
         == "INCONCLUSIVE-POSITIVE"
         and smoke["h_verdict"] == "KILL")
    case("smoke rand02: seconds-scale (%.3fs << 60s cap; within-2x "
         "flag off)" % smoke["seconds_meta"]["total"],
         smoke["seconds_meta"]["total"] < CAP_SECONDS
         and smoke["near_cap_flag"] is False)
    log("  [smoke rand02] stages: %s" % smoke["seconds_meta"])
    log("  [smoke rand02] battery wall for the smoke: %.3fs"
        % (time.time() - t0))

    log("== SELF-TEST BATTERY: %d/%d cases PASS =="
        % (sum(ok), len(ok)))
    return sum(ok) == len(ok)


# =====================================================================
# THE CENSUS (launch mode only)
# =====================================================================

def run_census():
    out = open(os.path.join(HERE, "run-output.txt"), "w")

    def log(s):
        print(s, flush=True)
        out.write(s + "\n")
        out.flush()

    # §7.1 gate 3: the battery runs FIRST and gates ALL census output
    assert battery(log), "battery must pass before any census output"
    t0 = time.time()
    log("exp-052 H013 iterative-root Tier-1 factorization census "
        "(frozen prereg PREREGISTRATION-H013-EXP052.md, incl. §13)")
    log("== the 28-net cohort (frozen NETS list; exp-028 LCG loader "
        "unmodified) x 3 lifts = 84 combos ==")

    records = []
    breach = False
    for k in NETS:
        netid = "rand%02d" % k
        # §7.1 gate 2: loader determinism, per net, double reload
        _, pa = fc1.random_net(k)
        _, pb = fc1.random_net(k)
        det_ok = (pa == pb)
        if not det_ok:
            breach = True
            log("[%s] LOADER NONDETERMINISM (forces X)" % netid)
        rec = safe_analyze(netid, params_from_strings(pa), log)
        rec["determinism_byte_equal"] = det_ok
        records.append(rec)
        if rec.get("status") != "OK":
            breach = True
        else:
            for row in all_rows(rec):
                log(row)
            log("  [%s] detOK=%s kappa_net=%d (%.4fs)"
                % (netid, det_ok,
                   cohort_tallies([rec])["per_net_kill_counts"][netid],
                   rec["seconds_meta"]["total"]))

    good = [r for r in records if r.get("status") == "OK"]
    tal = cohort_tallies(good)
    t_cohort = time.time() - t0

    log("== COHORT SUMMARY ==")
    log("COHORT|kappa=%d|epsilon=%d|tau=%d|combos=%d"
        % (tal["kappa"], tal["epsilon"], tal["tau"], 3 * len(good)))
    log("kill map (net, lift): %s" % sorted(tal["kill_map"]))
    log("per-net kill counts: %s"
        % {n: tal["per_net_kill_counts"][n] for n in
           sorted(tal["per_net_kill_counts"])})
    log("region verdicts: %s"
        % {r["netid"]: "%s/%s" % (r["region"]["verdict"],
                                   r["region"]["class"])
           for r in good})
    verdict_counts = {}
    for (_, _, v) in tal["verdict_map"]:
        verdict_counts[v] = verdict_counts.get(v, 0) + 1
    log("verdict counts: %s" % sorted(verdict_counts.items()))
    log("cohort compute seconds_meta: %.3f" % t_cohort)

    verdict = adjudicate(tal["kappa"], breach, log)
    log("== §5 CLAIM (fixed wording) ==")
    log(verdict["claim_wording"])
    log("== §6 CONSEQUENCE ==")
    log(verdict["consequence"])
    log("one-sidedness law (§4): a KILL excludes factorization "
        "in-family; an INCONCLUSIVE excludes NOTHING. INCONCLUSIVE "
        "is not 'is a square'.")

    results = {
        "prereg": ("knowledge/frontiers/FH/"
                   "PREREGISTRATION-H013-EXP052.md (incl. §13 freeze)"),
        "launched": LAUNCHED,
        "selftest_battery_passed": True,
        "cohort_size": len(NETS),
        "combos": 3 * len(good),
        "nets": {r["netid"]: r for r in records},
        "kappa": tal["kappa"],
        "per_net_kill_counts": tal["per_net_kill_counts"],
        "epsilon": tal["epsilon"],
        "tau": tal["tau"],
        "kill_map": ["%s|%s" % kv for kv in sorted(tal["kill_map"])],
        "verdict_map": ["%s|%s|%s" % kv
                        for kv in sorted(tal["verdict_map"])],
        "gate_breach": breach,
        "adjudication": verdict,
        "cohort_compute_seconds_meta": round(t_cohort, 3),
        "total_seconds_wallclock_meta": round(time.time() - t0, 3),
    }
    with open(os.path.join(HERE, "results-e052.json"), "w") as f:
        json.dump(results, f, indent=1)
    log("results -> %s/results-e052.json" % HERE)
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
                "exp-052 executor is REGISTERED NOT LAUNCHED.  The "
                "census is the orchestrator's launch act: flip "
                "LAUNCHED = True in run_exp052.py as a one-line "
                "queue edit after executor review, then re-run "
                "--launch.  Refusing.")
        run_census()
        return
    raise SystemExit(
        "exp-052 H013 executor is REGISTERED NOT LAUNCHED.  Modes: "
        "--selftest (the §7 battery, sanctioned at registration), "
        "--launch (census; requires the orchestrator's LAUNCHED=True "
        "launch act).")


if __name__ == "__main__":
    main()
