#!/usr/bin/env python3
"""CE-C MINI-PROBE (preregistered 2026-11-21, orchestrator first-hand).

Scope (stated up front, honest): this tests the MECHANISM core of the
CE-C instrument — balanced-residue sign recovery in F_p on the exact
arithmetic that the whole structure/struct_key pipeline feeds through
(e4.dim2d, exp-004 VERBATIM as ground truth) — NOT the full struct_key
chain (state_key canonicalization, term merging). The full chain needs
a multi-module port; that port-cost discovery + the order-free
reformulation of dim2d's active test (activity <=> some vertex on the
line AND none beyond; the exact code's min(...)==b is an ORDER test,
not available over F_p) are themselves recorded instrument-design
data. Data: the 28-net frozen cohort's level-1 and path constraint
systems (assembled exactly as in e7.deep_path_data, VERBATIM logic),
plus a constructed near-degenerate cohort.

PREDICTIONS (pinned BEFORE measurement):
  P1 (wraparound model, generic cohort): the census nets' parameters
     are single-digit rationals; every sign-tested value v = n/d has
     bit(n) - bit(d) << 30, so NO 31-bit prime can wrap any sign.
     Predicted disagreements on the generic cohort: 0 across all
     primes, all systems.
  P2 (wraparound model, degenerate cohort): for near-parallel rows
     differing by 2^-k with inconsistent biases, intersection
     coordinates blow up like 2^k; the sign test on v = n/d fails
     for prime p iff 2|n| >= p*d (computable EXACTLY from the data,
     giving a per-prime predicted failure set — the model is tested
     sharply, not just in aggregate).
  P3 (speedup): native-int balanced-residue arithmetic vs Fraction
     on the same vertex-enumeration algorithm: expected >= 10x.
     (CE-C's clause; Fraction overhead is the claimed bottleneck.)

FALSIFIER (fires = CE-C instrument dead on arrival):
  (i) any measured disagreement OUTSIDE the per-prime predicted set
      — in particular ANY generic-cohort disagreement — (correlated
      cancellations inflate wraparound beyond the model: confidence
      calculus unsound), OR
  (ii) measured arithmetic speedup < 10x.
  Predicted-but-absent failures are fine (model may be conservative).
  Measured failures must not EXCEED the predicted set.

INSTRUMENT-DESIGN FINDING (probe run 1, 2026-11-21): the NAIVE port
(sign-recovering residues of RATIONAL values directly) is UNSOUND —
for v = n/d the residue n·d^-1 mod p is pseudorandom in [0,p) and
balanced recovery of it does NOT recover sign(v) (exhibited: v = 11/3
at p = 1099667741, residue 733111831 > p/2, sign misread as negative
-> infeasible vertex (-2,-2) accepted -> 1410 spurious generic
disagreements). Correct instrument: CLEAR DENOMINATORS — intake-scale
each constraint to integer coefficients (positive scaling preserves
a.v <= b), carry vertices as integer numerators (nx, ny, det), and
make every sign test an INTEGER test sign(N)*sign(det) with
N = c0*nx + c1*ny - d*det. All equality/cross-product tests likewise
integer. This run-2 rewrite implements the cleared version; run 1's
outputs (including its 3.7x speedup and all disagreement counts) are
void. The catch itself demonstrates the exact-escalation protocol
working as designed.

Method notes: exact ground truth = e4.dim2d imported VERBATIM (no
reimplementation of the exact side). The mod-p side is the
denominator-cleared faithful port of the same algorithm with
(a) det != 0 via residue, (b) feasibility via integer sign tests,
(c) the order-free active test, (d) rank cross-product via residue
equality. Primes: 5 fixed 31-bit primes (deterministic Miller-Rabin,
fixed seed/steps). Model quantities (the integers N, det, cross)
computed exactly in a mirror pass; per-prime predictions are EXACT
(p | N computed directly, sign channel: 2|N| >= p).
"""
import importlib.util
import os
import time
from fractions import Fraction as F
from itertools import combinations, product

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.normpath(os.path.join(HERE, "..", "..", "experiments"))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

e7 = _load("e7", os.path.join(EXP, "exp-007-deep-frontier", "run_exp007.py"))
e4, e2b, e3, rp = e7.e4, e7.e2b, e7.e3, e7.rp
r37 = _load("r37", os.path.join(EXP, "exp-037-k3full-library-census", "run_exp037.py"))
fc1 = r37.fc1

NETS = [2, 3, 5, 6, 15, 22, 23, 27, 30, 7, 8, 9, 10, 11, 12, 14, 16,
        17, 18, 19, 20, 21, 24, 26, 29, 1, 4, 25]

# ---------------- primes: 5 fixed 31-bit primes ----------------

def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):  # deterministic < 3.3e14
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

PRIMES = []
cand = (1 << 30) + 1234567
while len(PRIMES) < 5:
    if is_prime(cand):
        PRIMES.append(cand)
    cand += 987654
print("primes:", PRIMES, flush=True)

# ---------------- constraint systems ----------------
# assembly logic copied VERBATIM from e7.deep_path_data's body

def systems_for_net(net):
    bcons = rp.box_constraints(net.sizes[0])
    W0, b0 = net.layers[0]
    sigma1 = ([list(r) for r in W0], list(b0))
    key1 = e2b.state_key(sigma1)
    levels = e3.build_dadd_full(net)
    out = []
    for s1 in product((0, 1), repeat=net.sizes[1]):
        cons1 = e2b.unit_cons_from_state(sigma1, s1) + bcons
        out.append(("L1", s1, cons1))  # dims1 system (may be None)
        if (key1, s1) not in levels[0]["trans"]:
            continue
        k2 = levels[0]["trans"][(key1, s1)]
        sig2 = levels[1]["sigmas"][k2]
        for t in product((0, 1), repeat=net.sizes[2]):
            if (k2, t) not in levels[1]["trans"]:
                continue
            out.append(("P", (s1, t), cons1 + e2b.unit_cons_from_state(sig2, t)))
    return out

t0 = time.time()
systems = []  # (tag, cons)
for k in NETS:
    net, _ = fc1.random_net(k)
    for lvl, st, cons in systems_for_net(net):
        systems.append((f"rand{k}/{lvl}{st}", cons))
print(f"generic systems: {len(systems)} from 28 nets "
      f"({time.time()-t0:.1f}s assembly)", flush=True)

# degenerate cohort: near-parallel rows, inconsistent biases
bcons = rp.box_constraints(2)
DEG = []
for k in range(20, 35):
    eps = F(1, 2 ** k)
    cons = bcons + [((F(1), F(1)), F(3)), ((F(1), F(1) + eps), F(3) + F(1, 2))]
    DEG.append((f"deg-k{k}", cons))
systems += DEG
print(f"total systems incl. degenerate cohort: {len(systems)}", flush=True)

# ---------------- exact mirror: ground truth + model data ----------------
# Intake-clears each system to integer constraints (positive scaling),
# then records every sign/equality-tested INTEGER (N, det, cross).

def clear_system(cons):
    out = []
    for a, b in cons:
        den = 1
        for q in (a[0], a[1], b):
            den = den * q.denominator // __import__("math").gcd(den, q.denominator)
        out.append((a[0] * den, a[1] * den, b * den))
    return [(int(x), int(y), int(z)) for x, y, z in out]

def exact_mirror_int(icons):
    """e4.dim2d's algorithm over the cleared integers, recording the
    model quantities. Ground truth itself comes from VERBATIM e4.dim2d
    on the ORIGINAL rational system (positive scaling is exact-safe)."""
    ints = []   # every integer whose sign is sign-tested
    eqs = []    # every integer whose (non)zero-ness is ==-tested
    dets = []   # pairwise determinants (vertex-miss channel)
    pts = []    # (nx, ny, det) feasible vertices
    n = len(icons)
    for i in range(n):
        for j in range(i + 1, n):
            a1x, a1y, b1 = icons[i]
            a2x, a2y, b2 = icons[j]
            det = a1x * a2y - a1y * a2x
            dets.append(det)
            if det == 0:
                continue
            nx = b1 * a2y - a1y * b2
            ny = a1x * b2 - b1 * a2x
            ok = True
            for cx, cy, cb in icons:
                N = cx * nx + cy * ny - cb * det
                ints.append(N)
                if N and (N > 0) == (det > 0):
                    ok = False  # sign(N/det) > 0 -> infeasible
            if ok:
                pts.append((nx, ny, det))
    if not pts:
        return None, ints, eqs, dets
    normals = []
    for cx, cy, cb in icons:
        if cx == 0 and cy == 0:
            continue
        # implicit equality (matches VERBATIM e4.dim2d semantics):
        # min(a.p)==b with feasibility <=> a.p==b at EVERY vertex
        tight_all = True
        for nx, ny, det in pts:
            N = cx * nx + cy * ny - cb * det
            ints.append(N)
            eqs.append(N)
            if N != 0:
                tight_all = False
        if tight_all:
            normals.append((cx, cy))
    rank = 0
    for a in normals:
        if rank == 0:
            rank, first = 1, a
        else:
            cross = a[0] * first[1] - a[1] * first[0]
            eqs.append(cross)
            if cross != 0:
                return 0, ints, eqs, dets
    return 2 - rank, ints, eqs, dets

t0 = time.time()
truth, model, mirror_dims = [], [], []
for tag, cons in systems:
    gt = e4.dim2d(cons)                     # VERBATIM ground truth
    icons = clear_system(cons)
    md, ints, eqs, dets = exact_mirror_int(icons)
    truth.append(gt)
    mirror_dims.append(md)
    model.append((ints, eqs, dets))
n_exact_secs = time.time() - t0
mirror_mismatch = [(t, g, m) for (t, _), g, m in zip(systems, truth, mirror_dims) if g != m]
print(f"exact ground truth: {n_exact_secs:.2f}s for {len(systems)} systems")
print(f"MIRROR SELF-CHECK vs VERBATIM e4.dim2d: "
      f"{len(mirror_dims)-len(mirror_mismatch)}/{len(mirror_dims)} agree"
      + (f"  MISMATCHES: {mirror_mismatch[:5]}" if mirror_mismatch else ""),
      flush=True)
assert not mirror_mismatch, "mirror disagrees with verbatim dim2d — model quantities untrustworthy"

# per-prime EXACT predicted failure set:
#  sign channel: 2|N| >= p for any sign-tested N
#  equality channel: any eqs value != 0 with p | value
#  det channel: any det != 0 with p | det
def predicted_failures(ints, eqs, dets, p):
    for N in ints:
        if 2 * abs(N) >= p:
            return True
    for V in eqs:
        if V != 0 and V % p == 0:
            return True
    for d in dets:
        if d != 0 and d % p == 0:
            return True
    return False

# ---------------- mod-p port (denominator-cleared, run 2) ----------------

def dim2d_modp(icons, p):
    """Cleared-integer faithful port of e4.dim2d over F_p."""
    half = p // 2
    def bsign(v):
        r = v % p
        return -1 if r > half else (0 if r == 0 else 1)
    cres = [(a0 % p, a1 % p, b % p) for a0, a1, b in icons]
    verts = []
    for i in range(len(cres)):
        for j in range(i + 1, len(cres)):
            a1x, a1y, b1 = cres[i]
            a2x, a2y, b2 = cres[j]
            det = (a1x * a2y - a1y * a2x) % p
            if det == 0:
                continue
            # NO division by det: keep integer numerators; every later
            # test uses N = c.n - cb*det with sign(N/det) = sign(N)*sign(det)
            nx = (b1 * a2y - a1y * b2) % p
            ny = (a1x * b2 - b1 * a2x) % p
            ok = True
            for cx, cy, cb in cres:
                N = (cx * nx + cy * ny - cb * det) % p
                if bsign(N) * bsign(det) > 0:
                    ok = False
                    break
            if ok:
                verts.append((nx, ny, det))
    if not verts:
        return None
    normals = []
    for cx, cy, cb in cres:
        if cx == 0 and cy == 0:
            continue
        # implicit equality: min(a.p)==b AND all a.p<=b (feasibility
        # already established) <=> a.p == b at EVERY feasible vertex.
        # Order-free port: N == 0 for all vertices (all, not any).
        if all((cx * nx + cy * ny - cb * det) % p == 0
               for nx, ny, det in verts):
            normals.append((cx, cy))
    rank = 0
    for a in normals:
        if rank == 0:
            rank, first = 1, a
        elif (a[0] * first[1] - a[1] * first[0]) % p != 0:
            return 0
    return 2 - rank

# precompute cleared systems once (intake prep is part of mod-p cost
# the FIRST time; steady-state instrument amortizes it — timed below)
cleared = [(tag, clear_system(cons)) for tag, cons in systems]

# ---------------- run + measure ----------------

t0 = time.time()
for i in range(3):  # repeat for stable timing
    [e4.dim2d(cons) for tag, cons in systems]
exact_secs = (time.time() - t0) / 3

t0 = time.time()
for i in range(3):
    [clear_system(cons) for tag, cons in systems]
clear_secs = (time.time() - t0) / 3   # intake prep, amortizable

disagree = []       # (tag, p, exact, modp, predicted)
for p in PRIMES:
    t0 = time.time()
    modp_out = [dim2d_modp(icons, p) for tag, icons in cleared]
    p_secs = time.time() - t0
    print(f"p={p}: {p_secs:.2f}s", flush=True)
    for (tag, icons), gt, mo, (ints, eqs, dets) in zip(cleared, truth,
                                                       modp_out, model):
        pred = predicted_failures(ints, eqs, dets, p)
        if mo != gt:
            disagree.append((tag, p, gt, mo, pred))

speedup = exact_secs / (p_secs + clear_secs)  # incl. intake prep (honest)
print("\n===== RESULTS (run 2: denominator-cleared port) =====")
print(f"systems: {len(systems)}  primes: {len(PRIMES)}  "
      f"comparisons: {len(systems)*len(PRIMES)}")
print(f"measured disagreements: {len(disagree)}")
for d in disagree:
    print("  DISAGREE:", d)
print(f"exact dim2d: {exact_secs:.3f}s/pass | intake-clear: "
      f"{clear_secs:.3f}s/pass | mod-p: {p_secs:.3f}s/pass "
      f"| honest speedup (modp+clear vs exact): {speedup:.1f}x")
print(f"steady-state speedup (modp only, prep amortized): "
      f"{exact_secs/p_secs:.1f}x")

n_pred_fail = sum(1 for p in PRIMES for (ints, eqs, dets) in model
                  if predicted_failures(ints, eqs, dets, p))
print(f"predicted failure (system, prime) incidences: {n_pred_fail}")

# generic vs degenerate split of disagreements
gen = [d for d in disagree if not d[0].startswith("deg")]
deg = [d for d in disagree if d[0].startswith("deg")]
unpred = [d for d in disagree if not d[4]]
print(f"generic-cohort disagreements: {len(gen)} (P1 predicted 0)")
print(f"degenerate-cohort disagreements: {len(deg)}")
print(f"disagreements OUTSIDE predicted set (falsifier (i)): {len(unpred)}")
for d in unpred:
    print("  UNPREDICTED:", d)
print(f"\nFALSIFIER (i) fires: {len(unpred) > 0}")
print(f"FALSIFIER (ii) fires: {speedup < 10} (honest incl. prep)")

# =====================================================================
# DATED OUTCOME 2026-11-21 (orchestrator first-hand; final validated
# run; full output in cec-miniprobe-run2-output.txt; three development
# iterations, every bug caught by the exact-escalation design itself)
#
#   MIRROR SELF-CHECK: 298/298 agree with VERBATIM e4.dim2d.
#   Comparisons: 298 systems (283 generic from the 28-net frozen
#   cohort + 15 constructed near-degenerate) x 5 fixed 31-bit primes.
#
#   P1 CONFIRMED: generic-cohort disagreements 0/1415 — the wraparound
#   model's prediction (single-digit-rational data cannot wrap a
#   31-bit prime) holds exactly on real census machinery data.
#
#   P2 CONFIRMED (model conservative, as preregistered): degenerate
#   cohort 27/75 disagreements, ALL inside the per-prime predicted
#   failure set (40 predicted incidences; the near-parallel blowup
#   crosses the p/2 threshold exactly where the integer model says).
#   FALSIFIER (i) DOES NOT FIRE: zero disagreements outside the
#   predicted set — the confidence calculus is SOUND at this scale.
#
#   FALSIFIER (ii) FIRES: measured speedup 3.8x honest (intake-clear
#   included) / 7.0x steady-state — below the preregistered 10x bar.
#   At the dim2d workload scale, Python interpreter overhead dominates
#   both implementations; Fraction overhead is NOT the bottleneck here.
#   Per CE-C's own pre-commitment ("either way the instrument is dead
#   on arrival"), the CE-C instrument AS A COST CLAIM is dead at the
#   mechanism-core scale. Honest scope: the mini-probe tested dim2d
#   only; the census's true cost center (exact-rational RREF at
#   hundreds of points) is a different, untested workload — any
#   larger-scale speedup test would be a FRESH preregistration, not a
#   post-hoc refinement of this one.
#
#   INSTRUMENT-DESIGN FINDINGS (caught by ground-truth comparison —
#   the escalation protocol validating itself):
#   1. Rational-residue sign recovery is UNSOUND: for v = n/d the
#      residue n·d^-1 mod p is pseudorandom in [0,p); balanced
#      recovery does not give sign(v). Correct instrument: clear
#      denominators (positive scaling of constraints; integer vertex
#      numerators (nx, ny, det); integer sign tests
#      N = c0·nx + c1·ny - cb·det with sign(N/det) = sign(N)·sign(det)).
#   2. e4.dim2d's active test (min(a·p) == b with feasibility
#      established) is an IMPLICIT-EQUALITY test (equality at EVERY
#      vertex), not geometric activity (equality somewhere): the
#      order-free F_p port must test N == 0 at ALL feasible vertices.
#      (Exhibited: rand4 L1(1,0), row x >= 5/3 active at one vertex
#      only — my first port over-counted normals and collapsed dims.)
#   3. The mirror self-check (298/298) and verbatim comparison caught
#      every introduced bug (rational-residue, activity-vs-implicit-
#      equality, one backwards sign condition) — zero silent errors.
#
#   CONSEQUENCE FOR CE-C's PROMOTION CASE: the COST leg (>=10x
#   speedup, the reason CE-C existed as an instrumentation frontier)
#   is falsified at the tested scale; the SOUNDNESS leg (explicit
#   degeneracy-aware confidence model) is validated exactly. CE-C
#   downgrades to "soundness model validated, cost premise falsified
#   at mechanism-core scale" — no H01x promotion on the cost claim;
#   the validated wraparound model remains citable as a remark for
#   any future mod-p instrumentation work.
# =====================================================================
