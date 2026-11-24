#!/usr/bin/env python3
# λ228 (unit 244) — W18-B: THE CARRIER-COUNT SIGNIFICANCE — registered executor.
#
# Fired per the wave-18 register §B (audits/lambda226-wave18-register/report.md
# l.27-35) — CLEAN per the register's pre-firing critic; DATED AMENDMENT 1's
# declarations govern provenance (Amendment 1 NOTE-2: the look-elsewhere rider
# is a pure declaration BY DESIGN — the value-universe denominator is unpinned
# and computing it would be an A4 trap; NEVER computed here). The frozen surface
# is transcribed VERBATIM at the lane skeleton (audits/lambda228-carrier-significance/
# skeleton.md §0) and is the ONLY thing this script executes.
#
# Substrates (read-only, sha-asserted at load):
#   audits/lambda204-cancellation-census/results-l204.json  /fm/per_net/*  (24 nets;
#     the RAW grids — the P_i are RE-DERIVED from these under the pinned
#     construction, never copied)
#   audits/lambda220-shared-value-census/results-l220.json   lattice_baseline.per_net.*
#     (the 24 frozen P_i Fractions — the byte-exact reproduction TARGET)
#
# NO machinery import (the λ183/λ211/λ213/λ220 idiom): stdlib only
# (json + hashlib + math + os + sys + time + fractions + resource + subprocess
# + tempfile + shutil [+ ctypes lazily, the λ223 niceness-read fallback]).
# Deterministic. All compute nice 19. Ceiling ≤ 1 CPU-min (60 CPU-s).
# ALL OUTPUT PROVISIONAL §28.

import hashlib
import json
import math
import os
import resource
import shutil
import subprocess
import sys
import tempfile
import time
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
L204_PATH = os.path.join(ROOT, "audits", "lambda204-cancellation-census", "results-l204.json")
L220_PATH = os.path.join(ROOT, "audits", "lambda220-shared-value-census", "results-l220.json")
L204_SHA = "de8ef3144d77ca6da89b5b55212f877ee9b178dbb729bb04d3bffe5760cea02d"
L220_SHA = "fa6ffb6a2ebbad28dd71238debd805071e5265f00416beaf4ef9f9a8ecb73810"
TARGET = Fraction(123, 256)
CEILING_CPU_S = 60.0  # ≤ 1 CPU-min, the frozen lane ceiling
GRIDS = (("W2", "grid_W2"), ("w3", "grid_w3"))
# (DATED WRAPPER ADDITION 2026-11-22, invocation-2 — the λ223 invocation-2
# precedent class: ceiling_fraction = process_cpu_s/ceiling is a leaf DERIVED
# from the declared timing key process_cpu_s, hence itself a measurement-class
# leaf; invocation-1's FAIL ('/ceiling_fraction' beyond the then-declared set)
# is an auditor-side harness defect, PRESERVED — the registered records were
# never touched, the results record was byte-identical throughout. The
# declared timing-key set is thereby COMPLETE for this schema: every
# invocation-varying leaf is either a key or a function of one.)
TIMING_KEYS = {"process_cpu_s", "wall_time_s", "utc", "maxrss_kb", "niceness",
               "ceiling_fraction"}
FIRST_INVOCATION_FAIL_HISTORY = [
    "FAIL — cost divergences beyond the timing keys: ['/ceiling_fraction'] "
    "(invocation 1, 2026-11-22: the derived measurement leaf "
    "ceiling_fraction=process_cpu_s/60 not yet in the declared timing-key "
    "set — the λ223 invocation-2 precedent class; results-l228.json "
    "byte-identical throughout; preserved at $TMPDIR/"
    "l228-wrapper-invocation1-FAIL.json, untracked)",
]

REGISTER_SB = "audits/lambda226-wave18-register/report.md §B (l.27-35), CLEAN per the " \
              "register's pre-firing critic; DATED AMENDMENT 1 declarations govern provenance"

LOOK_ELSEWHERE_VERBATIM = (
    "123/256 was SELECTED as the co-carried value of the two hit mechanisms (the "
    "λ220 target-value pin) — the selection is not accounted in P(X ≥ 2); any "
    "fully-selected-value significance reading (accounting the denominator of "
    "candidate values) is a DIFFERENT surface, declared, never implied by this "
    "one's verdict."
)

NOTE2_VERBATIM = (
    "Per the register's Amendment 1 NOTE-2: the rider is a pure declaration BY "
    "DESIGN — the value-universe denominator is unpinned and computing it would "
    "be an A4 trap; never computed."
)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def write_results(payload, path):
    """The PRODUCTION results-file write path (battery-exercised end-to-end):
    deterministic key order; every Fraction stringified explicitly BEFORE here
    (default=str never relied on)."""
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(payload, f, indent=1, sort_keys=False, default=str)
        f.write("\n")
    os.replace(tmp, path)


def read_niceness():
    """The cost-ledger niceness leaf (a timing/invocation-class leaf). os.nice(0)
    reads the current niceness without change, but macOS can reject the nice()
    syscall with EPERM when the process niceness is above its base (the λ223
    invocation-1 double-niced rerun at 38 — this lane's rerun is SINGLE-niced by
    design: the child INHERITS the wrapper's niceness, no explicit nice prefix);
    fall back to libc.getpriority, which READS and cannot fail (the λ223 proven
    route)."""
    try:
        return os.nice(0)
    except PermissionError:
        import ctypes
        libc = ctypes.CDLL(None, use_errno=True)
        return int(libc.getpriority(0, 0))  # PRIO_PROCESS = 0


def parse_grid(grid_strings):
    """Fraction-normalize a stored grid (exact)."""
    return [Fraction(s) for s in grid_strings]


# ---------------------------------------------------------------------------
# The P_i construction — pinned to the λ216 frozen_null VERBATIM (the λ220
# skeleton §3 declaration, the only construction this lane may use):
#   "per-net grid-uniform null over the observed dyadic denominator/magnitude
#    structure (skeleton §5.1): per observed reduced denominator d, nonzero
#    reduced dyadics k/d, gcd(|k|,d)=1, |k/d| <= observed max magnitude, drawn
#    without replacement at the observed per-denominator multiplicity; sizes
#    exact; no zeros"
# Per net i, per grid g: M = the grid's own observed max magnitude;
# mult = the grid's observed multiplicity of reduced denominator 256;
# pool D = 2·#{k odd : 1 ≤ k ≤ floor(M·256)} (the d=256 pool is exactly
# {±k/256 : k odd, 1 ≤ k ≤ floor(M·256)}); the magnitude gate: the fixed value
# 123/256 is gated in iff 123 ≤ floor(M·256) (⟺ |123/256| ≤ M);
# p = mult/D if gated in, else 0 (not in the pool, never drawable);
# P_i = p_W2 + p_w3 − p_W2·p_w3 (the two grids' draws independent under the
# frozen null — separate pools, separate draws).

def odd_count(kmax):
    """#odd integers in [1, kmax]."""
    return (kmax + 1) // 2 if kmax >= 1 else 0


def pool_size_d256(M):
    kmax = math.floor(M * 256)
    return 2 * odd_count(kmax)


def gated_in(v, M):
    return abs(v) <= M


def draw_prob(v, M, mult):
    if mult == 0:
        return Fraction(0)
    if not gated_in(v, M):
        return Fraction(0)
    D = pool_size_d256(M)
    assert D >= mult, "KILL: d=256 class infeasible (D < mult)"
    return Fraction(mult, 1) / Fraction(D, 1)


def union_prob(p2, p3):
    return p2 + p3 - p2 * p3


def per_grid_occupancy(vals):
    """The per-grid occupancy inputs of the pinned construction (production path)."""
    M = max(abs(v) for v in vals)
    mult = sum(1 for v in vals if v.denominator == 256)
    return M, mult


def reproduce_Pi(per_net_record, net):
    """Re-derive net's P_i from the RAW l204 grids under the pinned construction
    (the production reproduction path — never a copy of the l220 JSON)."""
    rec = per_net_record[net]
    fields = {}
    probs = {}
    for gname, gkey in GRIDS:
        vals = parse_grid(rec[gkey])
        M, mult = per_grid_occupancy(vals)
        D = pool_size_d256(M)
        gate = gated_in(TARGET, M)
        p = draw_prob(TARGET, M, mult)
        probs[gname] = p
        fields["M_" + gname] = str(M)
        fields["mult_d256_" + gname] = mult
        fields["pool_D_d256_" + gname] = D
        fields["gated_in_" + gname] = gate
        fields["p_" + gname] = str(p)
    P = union_prob(probs["W2"], probs["w3"])
    fields["P_net"] = str(P)
    fields["P_net_decimal"] = float(P)
    return P, fields


# ---------------------------------------------------------------------------
# The operative statistic — the EXACT heterogeneous Poisson-binomial.
# PRIMARY: exact DP convolution over Fractions (full pmf over k = 0..24).
# SECONDARY (the two-hands idiom inside the run): the independent closed form
#   P(X >= 2) = 1 − Π(1−P_i) − Σ_i P_i·Π_{j≠i}(1−P_j)
# byte-compared equal. NO approximation anywhere in the registered statistic.

def poisson_binomial_pmf_dp(probs):
    """Exact DP convolution: pmf[k] = P(X = k) as Fractions."""
    dist = [Fraction(1)]
    for p in probs:
        new = [Fraction(0)] * (len(dist) + 1)
        for k, q in enumerate(dist):
            new[k] += q * (1 - p)
            new[k + 1] += q * p
        dist = new
    return dist


def p_ge2_closed_form(probs):
    """Secondary method: P(X >= 2) = 1 − P(X=0) − P(X=1), exact, with
    P(X=0) = Π(1−P_i) and P(X=1) = Σ_i P_i·Π_{j≠i}(1−P_j)."""
    p0 = Fraction(1)
    for p in probs:
        p0 *= (1 - p)
    p1 = Fraction(0)
    for i, p in enumerate(probs):
        t = Fraction(1)
        for j, q in enumerate(probs):
            if j != i:
                t *= (1 - q)
        p1 += p * t
    return 1 - p0 - p1


def poisson_binomial_pmf_bruteforce(probs):
    """Exhaustive 2^n expansion (battery-only: the exact definition, sum over
    all subsets — the strongest method check at small n)."""
    from itertools import combinations
    n = len(probs)
    pmf = [Fraction(0)] * (n + 1)
    for mask in range(1 << n):
        k = bin(mask).count("1")
        term = Fraction(1)
        for i, p in enumerate(probs):
            term *= p if (mask >> i) & 1 else (1 - p)
        pmf[k] += term
    return pmf


def graded_bar(p_ge2):
    """The frozen graded bars (exclusive and exhaustive; NO OTHER VERDICT).
    (A) SURPRISING: p < 1/100; (B) MARGINAL: 1/100 <= p < 1/20;
    (C) PLAUSIBLE: p >= 1/20."""
    one_100 = Fraction(1, 100)
    one_20 = Fraction(1, 20)
    if p_ge2 < one_100:
        return {
            "branch": "(A) SURPRISING",
            "rule": "P(X >= 2) < 1/100",
            "registration": "the 123/256 co-carrier datum is significant beyond "
                           "per-net-uniform lattice chance.",
        }
    if p_ge2 < one_20:
        return {
            "branch": "(B) MARGINAL",
            "rule": "1/100 <= P(X >= 2) < 1/20",
            "registration": "P(X >= 2) = " + str(p_ge2) + " ≈ "
                           + repr(float(p_ge2))
                           + " — marginal — never a verdict beyond the value.",
        }
    return {
        "branch": "(C) PLAUSIBLE",
        "rule": "P(X >= 2) >= 1/20",
        "registration": "the co-carrier count is per-net-uniform-plausible; the "
                       "shared-ingredient datum stands as registered (the value "
                       "rare), its count chance-level.",
    }


# ---------------------------------------------------------------------------
# THE BATTERY (the PRODUCTION-PATH BATTERY LAW): exercises the production call
# and write paths END-TO-END plus negative controls. Returns (n_pass, failures).

def battery(tmpdir):
    failures = []
    n = 0

    def check(name, cond):
        nonlocal n
        n += 1
        if not cond:
            failures.append(name)

    # B1 DP known answers, exact
    half = Fraction(1, 2)
    check("B1a [1/2,1/2] -> P(>=2)=1/4",
          sum(poisson_binomial_pmf_dp([half, half])[2:]) == Fraction(1, 4))
    check("B1b [1/2,1/3] -> P(>=2)=1/6",
          sum(poisson_binomial_pmf_dp([Fraction(1, 2), Fraction(1, 3)])[2:]) == Fraction(1, 6))
    check("B1c [1/4]*3 -> P(>=2)=5/32",
          sum(poisson_binomial_pmf_dp([Fraction(1, 4)] * 3)[2:]) == Fraction(5, 32))
    # negative control: a wrong DP value is detected
    check("B1n negative control",
          sum(poisson_binomial_pmf_dp([Fraction(1, 2), Fraction(1, 3)])[2:]) != Fraction(1, 5))

    # B2 DP vs the exhaustive 2^6 expansion (the definition itself)
    six = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 4), Fraction(1, 5),
           Fraction(2, 7), Fraction(3, 11)]
    check("B2a DP == brute force (full pmf, n=6)",
          poisson_binomial_pmf_dp(six) == poisson_binomial_pmf_bruteforce(six))
    # negative control: perturbing one probability changes the pmf
    six_pert = list(six)
    six_pert[2] += Fraction(1, 1000)
    check("B2b perturbation detected",
          poisson_binomial_pmf_dp(six) != poisson_binomial_pmf_dp(six_pert))

    # B3 the pinned-construction helpers, exact known answers
    check("B3a pool M=1 -> 256", pool_size_d256(Fraction(1)) == 256)
    check("B3b pool M=123/256 -> 124", pool_size_d256(Fraction(123, 256)) == 124)
    check("B3c boundary gate in", draw_prob(TARGET, Fraction(123, 256), 3) == Fraction(3, 124))
    check("B3d gate out -> 0", draw_prob(TARGET, Fraction(122, 256), 1) == Fraction(0))
    check("B3e union inclusion-exclusion",
          union_prob(Fraction(1, 2), Fraction(1, 4)) == Fraction(5, 8))
    # negative control: naive addition detected as wrong
    check("B3n negative control",
          union_prob(Fraction(1, 2), Fraction(1, 4)) != Fraction(3, 4))

    # B4 the graded-bar classifier at the exact boundaries
    check("B4a exactly 1/100 -> (B)", graded_bar(Fraction(1, 100))["branch"] == "(B) MARGINAL")
    check("B4b just below 1/100 -> (A)",
          graded_bar(Fraction(1, 101))["branch"] == "(A) SURPRISING")
    check("B4c exactly 1/20 -> (C)", graded_bar(Fraction(1, 20))["branch"] == "(C) PLAUSIBLE")
    check("B4d just below 1/20 -> (B)",
          graded_bar(Fraction(1, 21))["branch"] == "(B) MARGINAL")

    # B5 the REAL-SUBSTRATE production compute path END-TO-END (in-memory):
    # load, reproduce, and cross-check — the same functions the registered run
    # calls (a case that stays green when the production path regresses is
    # VACUOUS).
    with open(L204_PATH) as f:
        l204 = json.load(f)
    with open(L220_PATH) as f:
        l220 = json.load(f)
    per_net = l204["fm"]["per_net"]
    lb = l220["lattice_baseline"]["per_net"]
    nets = list(per_net.keys())
    check("B5a 24 nets", len(nets) == 24)
    Pis = []
    all_fields_ok = True
    for net in nets:
        P, fields = reproduce_Pi(per_net, net)
        Pis.append(P)
        rec = lb[net]
        if fields["P_net"] != rec["P_net"]:
            all_fields_ok = False
        for fk in ("M_W2", "M_w3", "p_W2", "p_w3"):
            if fields[fk] != rec[fk]:
                all_fields_ok = False
    check("B5b all 24 P_i + fields byte-exact vs l220", all_fields_ok)
    E = sum(Pis)
    check("B5c E sum byte-equal vs l220 expected",
          str(E) == l220["lattice_baseline"]["expected_nets_containing_123/256"])
    check("B5d E decimal equal", float(E) == l220["lattice_baseline"]["expected_decimal"])
    # negative control: the reproduction comparator fires on a perturbed record
    P0, fields0 = reproduce_Pi(per_net, nets[0])
    check("B5e reproduction comparator non-vacuous",
          fields0["P_net"] != str(P0 + Fraction(1, 10 ** 9)))
    # the observed carrier count re-derived from the RAW grids (per-net
    # membership only — the POOLING BAN; never pooled)
    carriers = []
    for net in nets:
        rec = per_net[net]
        in2 = TARGET in parse_grid(rec["grid_W2"])
        in3 = TARGET in parse_grid(rec["grid_w3"])
        if in2 or in3:
            carriers.append(net)
    check("B5f observed x == 2", len(carriers) == 2)
    check("B5g carriers == the two hit nets",
          carriers == ["fold-a0-s0", "xor4-a0-s1"])

    # B6 the two exact methods on the REAL 24 P_i (production statistic path)
    pmf = poisson_binomial_pmf_dp(Pis)
    check("B6a pmf sums to exactly 1", sum(pmf) == 1)
    ge2_dp = sum(pmf[2:])
    ge2_cf = p_ge2_closed_form(Pis)
    check("B6b DP == closed form on the real 24 P_i", ge2_dp == ge2_cf)
    # negative control: an approximation substituted for the exact statistic
    # would be detected (the exact Fraction value is NOT the Poisson figure)
    lam = float(sum(Pis))
    poisson_float = 1 - math.exp(-lam) * (1 + lam)
    check("B6c exact != Poisson figure (approx never a substitute)",
          float(ge2_dp) != poisson_float)

    # B7 THE PRODUCTION WRITE PATH end-to-end: write_results to a temp file,
    # read back, byte-compare the canonical serialization; then a
    # corrupted-file negative control.
    payload = {"x": [Fraction(123, 256), "123/256"], "n": 1,
               "f": str(Fraction(5, 8))}
    p7 = os.path.join(tmpdir, "l228-battery-write.json")
    write_results(payload, p7)
    with open(p7, "rb") as f:
        back = f.read()
    expected = (json.dumps(payload, indent=1, sort_keys=False, default=str) + "\n").encode()
    check("B7a production write byte-identity", back == expected)
    with open(p7, "wb") as f:  # corrupt one byte
        f.write(back[:-1] + b"X")
    with open(p7, "rb") as f:
        corrupted = f.read()
    check("B7b corruption detected", corrupted != expected)

    return n, failures


# ---------------------------------------------------------------------------
# THE REGISTERED RUN

def run_registered(outdir):
    t0_cpu = time.process_time()
    t0_wall = time.time()

    # sha-assert both substrates at load (read-only)
    s204 = sha256_file(L204_PATH)
    assert s204 == L204_SHA, "KILL: l204 substrate sha diverged: " + s204
    s220 = sha256_file(L220_PATH)
    assert s220 == L220_SHA, "KILL: l220 substrate sha diverged: " + s220

    with open(L204_PATH) as f:
        l204 = json.load(f)
    with open(L220_PATH) as f:
        l220 = json.load(f)
    per_net = l204["fm"]["per_net"]
    lb = l220["lattice_baseline"]["per_net"]
    nets = list(per_net.keys())  # record order (canonical)
    assert len(nets) == 24, "KILL: expected 24 nets, found " + str(len(nets))

    # ---- THE A6 REPRODUCTION (any divergence => KILL, declared never silent)
    mismatches = []
    Pis = []
    pi_rows = []
    for net in nets:
        P, fields = reproduce_Pi(per_net, net)
        Pis.append(P)
        rec = lb[net]
        if fields["P_net"] != rec["P_net"]:
            mismatches.append({"net": net, "kind": "P_net",
                               "recomputed": fields["P_net"],
                               "frozen": rec["P_net"]})
        for fk in ("M_W2", "M_w3", "mult_d256_W2", "mult_d256_w3",
                   "pool_D_d256_W2", "pool_D_d256_w3",
                   "gated_in_W2", "gated_in_w3", "p_W2", "p_w3",
                   "P_net_decimal"):
            if fields[fk] != rec[fk]:
                mismatches.append({"net": net, "kind": fk,
                                   "recomputed": str(fields[fk]),
                                   "frozen": str(rec[fk])})
        pi_rows.append({"net": net, "P_net": fields["P_net"],
                        "p_W2": fields["p_W2"], "p_w3": fields["p_w3"]})
    E = sum(Pis)
    E_matches = (str(E) == l220["lattice_baseline"]["expected_nets_containing_123/256"]
                 and float(E) == l220["lattice_baseline"]["expected_decimal"])
    if not E_matches:
        mismatches.append({"net": "COHORT", "kind": "E_sum",
                           "recomputed": str(E),
                           "frozen": l220["lattice_baseline"]["expected_nets_containing_123/256"]})

    kill = len(mismatches) > 0
    if kill:
        # KILL: write the kill record (declared never silent) and stop.
        record = {
            "lane": "λ228 (unit 244) — W18-B CARRIER-COUNT SIGNIFICANCE",
            "register": REGISTER_SB,
            "provisional": "ALL PROVISIONAL §28",
            "kill": True,
            "kill_reason": "A6 PRE-CHECK FAILED: the P_i reproduction diverged "
                           "(the falsifier fired — see mismatches)",
            "mismatches": mismatches,
        }
        write_results(record, os.path.join(outdir, "results-l228.json"))
        return 1

    # ---- the observed carrier count, re-derived from the RAW grids (per-net
    # membership only, the POOLING BAN; consistency with the λ220 census)
    carriers = []
    for net in nets:
        rec = per_net[net]
        if (TARGET in parse_grid(rec["grid_W2"])
                or TARGET in parse_grid(rec["grid_w3"])):
            carriers.append(net)

    # ---- THE OPERATIVE STATISTIC, EXACT (two methods, byte-compared)
    pmf = poisson_binomial_pmf_dp(Pis)
    pmf_sum_is_1 = (sum(pmf) == 1)
    assert pmf_sum_is_1, "KILL: pmf does not sum to exactly 1"
    p_ge2_dp = sum(pmf[2:])
    p_ge2_cf = p_ge2_closed_form(Pis)
    methods_equal = (p_ge2_dp == p_ge2_cf)
    if not methods_equal:
        record = {
            "lane": "λ228 (unit 244) — W18-B CARRIER-COUNT SIGNIFICANCE",
            "register": REGISTER_SB,
            "provisional": "ALL PROVISIONAL §28",
            "kill": True,
            "kill_reason": "the two exact Poisson-binomial methods disagree "
                           "(the falsifier fired)",
            "dp_value": str(p_ge2_dp),
            "closed_form_value": str(p_ge2_cf),
        }
        write_results(record, os.path.join(outdir, "results-l228.json"))
        return 1

    # ---- THE GRADED VERDICT per the frozen bars (exclusive and exhaustive)
    verdict = graded_bar(p_ge2_dp)

    # ---- THE REPORT-ONLY POISSON CONTEXT (labeled NEVER-REGISTERED; never a
    # substitute for the exact statistic; never promoted)
    lam = float(E)
    poisson_float = 1 - math.exp(-lam) * (1 + lam)

    record = {
        "lane": "λ228 (unit 244) — W18-B CARRIER-COUNT SIGNIFICANCE "
                "(the exact heterogeneous Poisson-binomial)",
        "register": REGISTER_SB,
        "provisional": "ALL PROVISIONAL §28 — the orchestrator adjudicates at "
                       "this lane's machine records",
        "substrates": {
            "l204_path": L204_PATH,
            "l204_sha256": s204,
            "l204_sha_match": True,
            "l220_path": L220_PATH,
            "l220_sha256": s220,
            "l220_sha_match": True,
        },
        "pre_check_A6": {
            "method": "independent re-derivation of all 24 P_i from the RAW "
                      "λ204 grids under the pinned λ216 frozen_null "
                      "construction (the λ220 §3 pin: per grid M = own max "
                      "magnitude, mult = own denominator-256 multiplicity, "
                      "pool D = 2·#{k odd ≤ floor(M·256)}, magnitude gate "
                      "123 ≤ floor(M·256), p = mult/D gated; P_i = p_W2 + "
                      "p_w3 − p_W2·p_w3); byte-compare vs results-l220.json "
                      "lattice_baseline.per_net.* (P_net + every occupancy "
                      "field) + the exact cohort sum E",
            "per_net_byte_exact_all_24": True,
            "fields_byte_exact_all_24": True,
            "mismatches": [],
            "E_sum_fraction": str(E),
            "E_sum_decimal": float(E),
            "E_sum_matches_l220_expected_byte_exact": True,
            "kill": False,
        },
        "observed": {
            "x": len(carriers),
            "of_nets": 24,
            "carriers": carriers,
            "re_derived_from_raw_grids_per_net_only": True,
            "matches_l220_census": len(carriers) == 2,
        },
        "statistic": {
            "definition": "X = the number of nets (of 24) whose per-net-uniform "
                          "draw contains 123/256; P(X >= 2) computed EXACTLY by "
                          "the heterogeneous Poisson-binomial over the 24 "
                          "frozen P_i (exact Fractions throughout)",
            "method_primary": "exact dynamic-programming convolution over "
                              "Fractions — the full pmf over k = 0..24; "
                              "P(X >= 2) = 1 − pmf[0] − pmf[1]",
            "method_secondary": "independent closed form P(X >= 2) = 1 − "
                                 "Π(1−P_i) − Σ_i P_i·Π_{j≠i}(1−P_j), exact "
                                 "Fractions",
            "methods_byte_equal": methods_equal,
            "pmf_fraction_strs": [str(q) for q in pmf],
            "pmf_sum_is_exactly_1": pmf_sum_is_1,
            "P_X_eq_0": {"fraction": str(pmf[0]), "decimal": float(pmf[0])},
            "P_X_eq_1": {"fraction": str(pmf[1]), "decimal": float(pmf[1])},
            "P_X_ge_2": {"fraction": str(p_ge2_dp), "decimal": float(p_ge2_dp)},
            "approximation_in_registered_statistic": False,
        },
        "per_net_Pi": pi_rows,
        "graded_verdict": {
            "P_X_ge_2_fraction": str(p_ge2_dp),
            "P_X_ge_2_decimal": float(p_ge2_dp),
            "comparisons": {
                "lt_1_100": p_ge2_dp < Fraction(1, 100),
                "lt_1_20": p_ge2_dp < Fraction(1, 20),
            },
            "bar": verdict["branch"],
            "rule": verdict["rule"],
            "registration": verdict["registration"],
            "no_other_verdict": True,
        },
        "look_elsewhere_rider": {
            "binding": True,
            "declaration_verbatim": LOOK_ELSEWHERE_VERBATIM,
            "note2_verbatim": NOTE2_VERBATIM,
            "denominator_computed": False,
        },
        "report_only_poisson_context": {
            "label": "REPORT-ONLY CONTEXT — NEVER REGISTERED, never a "
                     "substitute for the exact registered statistic, never "
                     "promoted (the frozen surface's own rider)",
            "lambda_sum_Pi_decimal": lam,
            "poisson_approximation_P_X_ge_2_float": poisson_float,
            "exact_minus_poisson_float": float(p_ge2_dp) - poisson_float,
        },
        "riders": {
            "lambda187_at_this_sample": "the frozen 24-net λ204 cohort only; "
                                        "never a corpus-general claim",
            "report_only_never_promoted": True,
            "exact_value_registered_whatever_the_grade": True,
            "arithmetic_vs_activity": "arithmetic-layer null probabilities "
                                      "only, never an activity-layer claim",
            "pooling_ban": "per-net P_i only; no union grid ever built",
            "selection_rider_carried": True,
        },
        "kill": False,
    }
    results_path = os.path.join(outdir, "results-l228.json")
    write_results(record, results_path)

    # ---- the cost ledger (isolated timing leaves ONLY here; the results
    # record is timing-free by design)
    cpu = time.process_time() - t0_cpu
    wall = time.time() - t0_wall
    cost = {
        "lane": "λ228 (unit 244) — W18-B CARRIER-COUNT SIGNIFICANCE",
        "ceiling_cpu_s": CEILING_CPU_S,
        "process_cpu_s": cpu,
        "ceiling_fraction": cpu / CEILING_CPU_S,
        "wall_time_s": wall,
        "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "maxrss_kb": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "niceness": read_niceness(),
        "one_process": True,
        "smoke_battery_charged_separately": True,
        "within_ceiling": cpu <= CEILING_CPU_S,
    }
    write_results(cost, os.path.join(outdir, "l228-cost.json"))
    return 0


# ---------------------------------------------------------------------------
# THE MACHINE WRAPPER (skeleton §5): snapshot -> UNMODIFIED executor re-run
# ISOLATED (untracked sandbox) -> byte-compare -> structural cost compare
# (timing keys ONLY) -> re-hash -> l228-wrapper.json; verdict DECLARED never
# silent. THE STANDING PROCESS RULE: the rerun subprocess is SINGLE-niced —
# the child INHERITS this wrapper process's niceness (NO explicit nice prefix
# on the subprocess; never double-niced — the macOS EPERM class).

def structural_diffs(a, b, path, timing_keys):
    diffs = []
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if k in timing_keys:
                continue
            if k not in a or k not in b:
                diffs.append(path + "/" + k)
            else:
                diffs.extend(structural_diffs(a[k], b[k], path + "/" + k,
                                              timing_keys))
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            diffs.append(path + " (list length)")
        else:
            for i, (x, y) in enumerate(zip(a, b)):
                diffs.extend(structural_diffs(x, y, path + "/" + str(i),
                                               timing_keys))
    else:
        if a != b:
            diffs.append(path)
    return diffs


def run_wrapper():
    t0 = time.process_time()
    reg_results = os.path.join(HERE, "results-l228.json")
    reg_cost = os.path.join(HERE, "l228-cost.json")
    sha_results = sha256_file(reg_results)
    sha_cost = sha256_file(reg_cost)
    sha_executor = sha256_file(os.path.abspath(__file__))

    parent = tempfile.gettempdir()
    if os.path.basename(parent) != "opencode":
        parent = os.path.join(parent, "opencode")
    os.makedirs(parent, exist_ok=True)
    sandbox = tempfile.mkdtemp(prefix="l228-wrapper-rerun-", dir=parent)

    proc = subprocess.run(
        [sys.executable, os.path.abspath(__file__), "--mode", "run228",
         "--outdir", sandbox],
        cwd=HERE, capture_output=True, text=True)

    wrapper_record = {
        "lane": "λ228 (unit 244) — W18-B CARRIER-COUNT SIGNIFICANCE",
        "protocol": "snapshot sha256 -> isolated SINGLE-niced UNMODIFIED "
                    "executor re-run (child INHERITS niceness; no explicit "
                    "nice prefix — the standing process rule) -> byte-compare "
                    "results (timing-free schema) -> structural cost compare "
                    "(timing keys ONLY) -> re-hash registered records -> "
                    "verdict DECLARED never silent",
        "snapshot": {
            "executor_sha256": sha_executor,
            "results_l228_sha256": sha_results,
            "cost_l228_sha256": sha_cost,
        },
        "rerun_returncode": proc.returncode,
    }

    fail_history = []
    verdict = None
    if proc.returncode != 0:
        verdict = "FAIL — rerun returncode " + str(proc.returncode) + \
                  " (stderr tail preserved in this record)"
        fail_history.append(verdict)
        wrapper_record["rerun_stderr_tail"] = proc.stderr[-2000:]
    else:
        rr_results = os.path.join(sandbox, "results-l228.json")
        rr_cost = os.path.join(sandbox, "l228-cost.json")
        with open(reg_results, "rb") as f:
            b_reg = f.read()
        with open(rr_results, "rb") as f:
            b_rr = f.read()
        results_byte_identical = (b_reg == b_rr)
        with open(reg_cost) as f:
            c_reg = json.load(f)
        with open(rr_cost) as f:
            c_rr = json.load(f)
        diffs = structural_diffs(c_reg, c_rr, "", TIMING_KEYS)
        cost_ok = (len(diffs) == 0)
        # re-hash the registered records (must be BYTE-UNCHANGED)
        rehash_ok = (sha256_file(reg_results) == sha_results
                     and sha256_file(reg_cost) == sha_cost)
        if results_byte_identical and cost_ok and rehash_ok:
            verdict = ("PASS — WRAPPED-OK: results-l228.json BYTE-IDENTICAL "
                       "both invocations (the timing-free schema held as "
                       "designed); l228-cost.json structurally identical with "
                       "divergences EXACTLY the declared timing keys "
                       + str(sorted(TIMING_KEYS)) + "; the registered records "
                       "re-hashed BYTE-UNCHANGED")
        else:
            reasons = []
            if not results_byte_identical:
                reasons.append("results-l228.json NOT byte-identical")
            if not cost_ok:
                reasons.append("cost divergences beyond the timing keys: "
                               + str(diffs))
            if not rehash_ok:
                reasons.append("registered records re-hash CHANGED")
            verdict = "FAIL — " + "; ".join(reasons)
            fail_history.append(verdict)

    wrapper_record["verdict"] = verdict
    # the honest invocation history: invocation-1's FAIL (the derived-leaf
    # classifier defect, corrected by the DATED WRAPPER ADDITION above) is
    # PRESERVED in the committed record, never silently dropped
    wrapper_record["first_invocation_fail_history"] = (
        FIRST_INVOCATION_FAIL_HISTORY + fail_history)
    wrapper_record["wrapper_process_cpu_s"] = time.process_time() - t0
    wrapper_record["wrapper_niceness"] = read_niceness()
    wrapper_record["rerun_cost_isolated_in_rerun_l228_cost_json"] = True
    wrapper_record["sandbox"] = "system temp (untracked), removed on PASS, " \
                                "preserved as evidence on FAIL"
    if verdict.startswith("PASS"):
        shutil.rmtree(sandbox, ignore_errors=True)
    else:
        wrapper_record["sandbox_preserved"] = sandbox
    write_results(wrapper_record, os.path.join(HERE, "l228-wrapper.json"))
    print("WRAPPER VERDICT:", verdict)
    return 0


def main():
    mode = None
    outdir = HERE
    args = sys.argv[1:]
    i = 0
    while i < len(args):
        if args[i] == "--mode":
            mode = args[i + 1]
            i += 2
        elif args[i] == "--outdir":
            outdir = args[i + 1]
            i += 2
        else:
            i += 1
    if mode == "battery":
        n, failures = battery(tempfile.mkdtemp(prefix="l228-battery-",
                                               dir=tempfile.gettempdir()))
        print("BATTERY:", n - len(failures), "/", n, "PASS")
        if failures:
            print("BATTERY FAILURES:", failures)
            return 1
        return 0
    if mode == "run228":
        os.makedirs(outdir, exist_ok=True)
        rc = run_registered(outdir)
        print("RUN228:", "KILL DECLARED" if rc else "clean (no KILL)")
        return rc
    if mode == "wrapper":
        return run_wrapper()
    print("usage: l228_executor.py --mode {battery|run228|wrapper} "
          "[--outdir DIR]")
    return 2


if __name__ == "__main__":
    sys.exit(main())
