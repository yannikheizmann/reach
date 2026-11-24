#!/usr/bin/env python3
"""(λ61) FIRST-HAND RE-VERIFICATION of the second hand's REFUTED
verdict on exp-025 REGISTRATION.md R-1 (all-ν L2 visibility).

PRE-REGISTERED BEFORE THIS RUN (the protocol: predictions first).
Machinery: exp-022 probe.py imported VERBATIM via importlib for
L, rp, struct_key (import-safe, __main__-guarded). net_T3,
walls_on_line, fine, bracket_matches copied VERBATIM from
exp-025 probe.py with provenance. Exact Fractions; no rounding.

THE CANDIDATE LAWS ADJUDICATED HERE (wall sets for ν>0, scan
range δ₁ ∈ [−6,7]; L1 = {−4,−3,3,4}; L2(ν≤0) = ∅):

  MINE (first-hand hand re-derivation, this window):
      WALLS(ν) = L1 ∪ {min(−3, 2ν−4) : ν>0} ∪ {max(3, 6ν) : ν>0}
  λ61-literal (their report line 228):
      WALLS(ν) = L1 ∪ {max(−3, 2ν−4) : ν>0} ∪ {max(3, 6ν) : ν>0}
  R-1-registered (the audit target, "6ν visible iff ν>0",
      "2ν−4 always shadowed"):
      WALLS(ν) = L1 ∪ {6ν : ν>0}

PRE-REGISTERED PREDICTED SETS (MINE) per test ν:
  ν = 1/4  : {−4, −7/2, −3, 3, 4}     (birth 2ν−4 = −7/2 visible)
  ν = 1/3  : {−4, −10/3, −3, 3, 4}    (birth 2ν−4 = −10/3 visible)
  ν = 1/5  : {−4, −18/5, −3, 3, 4}    (fresh interval point)
  ν = 7/12 : {−4, −3, 3, 7/2, 4}      (death 6ν = 7/2 visible; 2ν−4
                                        = −17/6 > −3 absorbed at −3)
  ν = 1/2  : {−4, −3, 3, 4}           (both components coincide L1)
  ν = 2/3  : {−4, −3, 3, 4}           (death 6ν = 4 compounds +4;
                                        birth absorbed at −3. The
                                        λ61-LITERAL law instead pre-
                                        dicts a PHANTOM wall at
                                        max(−3,−8/3) = −8/3.)
  ν = 7/2  : {−4, −3, 3, 4}           (death 6ν = 21 out of range)
  ν = −1/5 : {−4, −3, 3, 4}           (ν ≤ 0: L2 = ∅)

DISCRIMINATING RAW CROSSINGS also point-checked directly:
  6ν at ν=1/4 (3/2): R-1-registered says WALL; MINE says NO WALL.
  6ν at ν=1/3 (2):   R-1-registered says WALL; MINE says NO WALL.
  2ν−4 at ν=2/3 (−8/3): λ61-literal says WALL; MINE says NO WALL.

DECISION RULE: for each ν, the measured wall set (full bracket
scan, every bracket must match a predicted locus; every predicted
visible locus must have ≥1 bracket) must equal MINE's predicted
set. Any mismatch = refutation candidate for the adjudicated
winner. Point checks (k(p−1/100), k(p), k(p+1/100)) corroborate
at ±1/100 resolution.

MECHANISM CHECK (corroborating λ61's attribution): at ν=1/4,
δ₁=−7/2: the (s=(1,1))-parent's t-paths with last bit 1 gain dims
across the locus and ((1,1),(1,1,1)) enters the FD set (FD count
10 → 11) — the t-pocket birth, W1 type, at the registered fixed
vertex (2,2) (m₁(2,2) = δ₁+4−2ν crosses 0 strictly).
"""

import importlib.util
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/yannikheizmann/github/research"
E22 = os.path.join(ROOT, "experiments", "exp-022-general-unit-walls")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


P = _load("e22probe", os.path.join(E22, "probe.py"))
L, rp = P.L, P.rp
struct_key = P.struct_key

VERDICTS = []


def check(name, ok, detail=""):
    VERDICTS.append((name, bool(ok), detail))
    print("[%s] %s%s" % ("PASS" if ok else "FAIL", name,
                         (" — " + detail) if detail else ""),
          flush=True)


# ---- net_T3, walls_on_line, fine, bracket_matches: VERBATIM from
# ---- exp-025 probe.py (provenance: the registered instrument) ---

def net_T3(d1, nu):
    return rp.Net([2, 2, 3, 1], [
        ([[F(1), F(1)], [F(2), F(-1)]], [F(d1), F(0)]),
        ([[F(1), F(-nu)], [F(1), F(-nu)], [F(0), F(1)]],
         [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def key_at(d1, nu):
    st = L.structure(net_T3(d1, nu))
    return struct_key(st)


def structure_at(d1, nu):
    return L.structure(net_T3(d1, nu))


def walls_on_line(samples, key_at_nu, depth=20):
    keys = [key_at_nu(x) for x in samples]
    brackets = []
    for i in range(1, len(samples)):
        lo, hi = samples[i - 1], samples[i]
        klo, khi = keys[i - 1], keys[i]
        if klo == khi:
            continue
        for _ in range(depth):
            mid = (lo + hi) / 2
            km = key_at_nu(mid)
            if km == klo:
                lo = mid
            else:
                hi = mid
        brackets.append((lo, hi))
    return brackets


def bracket_matches(br, p):
    lo, hi = br
    return lo <= p <= hi


def fine(a, b, n):
    return [a + (b - a) * F(i, n) for i in range(n + 1)]


# ---- the three laws ---------------------------------------------------------

L1 = {F(-4), F(-3), F(3), F(4)}


SCAN_LO, SCAN_HI = F(-6), F(7)


def _in_range(s):
    return {p for p in s if SCAN_LO <= p <= SCAN_HI}


def mine(nu):
    if nu <= 0:
        return set(L1)
    s = set(L1)
    s.add(min(F(-3), 2 * nu - 4))
    s.add(max(F(3), 6 * nu))
    return _in_range(s)


def lam61_literal(nu):
    if nu <= 0:
        return set(L1)
    s = set(L1)
    s.add(max(F(-3), 2 * nu - 4))
    s.add(max(F(3), 6 * nu))
    return _in_range(s)


def r1_registered(nu):
    if nu <= 0:
        return set(L1)
    s = set(L1)
    s.add(6 * nu)   # "6ν visible iff ν>0"; 2ν−4 shadowed (REFUTED claim)
    return _in_range(s)


# ---- pre-registered predicted sets (MINE) -----------------------------------

NUS = [F(1, 4), F(1, 3), F(1, 5), F(7, 12), F(1, 2), F(2, 3),
       F(7, 2), F(-1, 5)]
PREDICTED = {
    F(1, 4):  {F(-4), F(-7, 2), F(-3), F(3), F(4)},
    F(1, 3):  {F(-4), F(-10, 3), F(-3), F(3), F(4)},
    F(1, 5):  {F(-4), F(-18, 5), F(-3), F(3), F(4)},
    F(7, 12): {F(-4), F(-3), F(3), F(7, 2), F(4)},
    F(1, 2):  {F(-4), F(-3), F(3), F(4)},
    F(2, 3):  {F(-4), F(-3), F(3), F(4)},
    F(7, 2):  {F(-4), F(-3), F(3), F(4)},
    F(-1, 5): {F(-4), F(-3), F(3), F(4)},
}
# sanity: PREDICTED == mine(ν) at every test ν
for nu in NUS:
    assert PREDICTED[nu] == mine(nu), (nu, PREDICTED[nu], mine(nu))
print("Pre-registered predicted sets == MINE law at all test ν. "
      "Laws differ as expected at:", flush=True)
for nu in (F(1, 4), F(1, 3), F(2, 3)):
    print("  ν=%s: MINE=%s | λ61-literal=%s | R-1-reg=%s" %
          (nu, sorted(mine(nu)), sorted(lam61_literal(nu)),
           sorted(r1_registered(nu))), flush=True)

SAMPLES = fine(F(-6), F(7), 26)

# ---- per-ν adjudication ------------------------------------------------------

for nu in NUS:
    print("\n== ν = %s ==" % nu, flush=True)
    pred = PREDICTED[nu]
    brackets = walls_on_line(SAMPLES, lambda d, nu=nu: key_at(d, nu))
    # every bracket must match a predicted locus
    unmatched = [br for br in brackets
                 if not any(bracket_matches(br, p) for p in pred)]
    # every predicted locus (in scan range) must have >=1 bracket
    missing = [p for p in pred if SCAN_LO <= p <= SCAN_HI
               and not any(bracket_matches(br, p) for br in brackets)]
    check("V-SET-%s" % nu,
          not unmatched and not missing,
          "brackets=%d unmatched=%d missing=%s"
          % (len(brackets), len(unmatched), sorted(missing)))
    # law discrimination at this ν
    print("   MINE ok | λ61-literal would predict: %s | R-1-reg: %s"
          % (sorted(lam61_literal(nu)), sorted(r1_registered(nu))),
          flush=True)

# ---- point checks at the discriminating raw crossings ------------------------

POINT_CHECKS = [
    # (ν, point, IS-WALL per MINE, note)
    (F(1, 4), 6 * F(1, 4), False, "6ν=3/2: R-1-reg says WALL (refuted claim)"),
    (F(1, 3), 6 * F(1, 3), False, "6ν=2: R-1-reg says WALL (refuted claim)"),
    (F(2, 3), 2 * F(2, 3) - 4, False, "2ν−4=−8/3: λ61-LITERAL says WALL"),
    (F(1, 4), 2 * F(1, 4) - 4, True, "2ν−4=−7/2: MINE says WALL"),
    (F(1, 3), 2 * F(1, 3) - 4, True, "2ν−4=−10/3: MINE says WALL"),
    (F(1, 5), 2 * F(1, 5) - 4, True, "2ν−4=−18/5: MINE says WALL"),
    (F(7, 12), 6 * F(7, 12), True, "6ν=7/2: MINE says WALL"),
    (F(7, 2), 6 * F(7, 2), False, "6ν=21 out of range; ±1/100 window on 7"),
]
for nu, p, expect_wall, note in POINT_CHECKS:
    if not (F(-6) <= p <= F(7)):
        print("   [SKIP] ν=%s p=%s out of scan range (%s)" % (nu, p, note),
              flush=True)
        continue
    eps = F(1, 100)
    km_, k0, kp = (key_at(p - eps, nu), key_at(p, nu),
                   key_at(p + eps, nu))
    is_wall = not (km_ == k0 == kp)
    check("V-PT-%s@%s" % (nu, p), is_wall == expect_wall,
          "wall=%s expected=%s — %s" % (is_wall, expect_wall, note))

# ---- mechanism corroboration at ν=1/4, δ₁=−7/2 -------------------------------

nu = F(1, 4)
locus = F(-7, 2)
eps = F(1, 100)
print("\n== mechanism dump: ν=1/4, δ₁=−7/2 (pocket birth) ==", flush=True)
prev_fd = None
for tag, d1 in (("below", locus - eps), ("at", locus),
                ("above", locus + eps)):
    st = structure_at(d1, nu)
    p11 = sorted((t, dim) for (s, t), dim in sorted(st["paths"].items())
                 if tuple(s) == (1, 1))
    fd = st["fd"]
    star = " <-- FD gain" if (prev_fd is not None
                              and len(fd) > prev_fd) else ""
    print("  %6s δ₁=%s: (1,1)-paths %s; FD count %d%s"
          % (tag, d1, p11, len(fd), star), flush=True)
    if tuple((1, 1)) in [tuple(s) for s in []]:
        pass
    # explicit FD-membership probe for ((1,1),(1,1,1))
    hit = any(tuple(s) == (1, 1) and tuple(t) == (1, 1, 1) for (s, t) in fd)
    print("         ((1,1),(1,1,1)) in FD: %s" % hit, flush=True)
    prev_fd = len(fd)

# m1(2,2) crossing witness
for d1 in (locus - eps, locus, locus + eps):
    m1_22 = (F(1) - 2 * nu) * F(2) + (F(1) + nu) * F(2) + d1
    print("  m1(2,2) at δ₁=%s : %s" % (d1, m1_22), flush=True)
check("V-MECH-FD-GAIN", prev_fd == 11,
      "FD count above the locus = %d (expected 11)" % prev_fd)

print("\n==== SUMMARY ====", flush=True)
npass = sum(1 for _, ok, _ in VERDICTS if ok)
print("%d/%d checks passed" % (npass, len(VERDICTS)), flush=True)
for name, ok, detail in VERDICTS:
    if not ok:
        print("FAILED: %s — %s" % (name, detail), flush=True)
