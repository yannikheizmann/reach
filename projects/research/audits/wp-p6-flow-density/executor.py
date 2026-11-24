#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""executor.py — WP-P6 learned-density → arithmetic-coding lane
(frozen prereg: audits/wp-p6-flow-density/skeleton.md, commits f69a89c
+ dated pre-run corrections 1df216a, BEFORE this run). Implements the
smoke battery (hand cases, RED controls, calibration, determinism)
then the registered run: corpus rebuild via the ADJUDICATED WP-H
loader (imported, never re-transcribed; P1–P4 controls copied), cell /
corpus-level diagonal-Gaussian density fits (rationalized per the
declared rules), exact code lengths by certified rational bounds —
Q(s) via the alternating erf series (s < 7.5) or the rigorous
integration-by-parts Mills ladder (s >= 7.5), exp via interval
squaring, log2 via the ln series with certified ln 2 — NO float
anywhere in a scored value path (declared type guard; RED-verified).
Floats appear ONLY in the fit heuristic sigma_f = float sqrt of the
exact rational variance (declared fit-in-float; the DEPLOYED sigma_hat
is an exact dyadic rational). Certified errors come from the imported
WP-H overlay-vertex instrument and are verified BITWISE against the
frozen row-zero strings (P-E, 36 trained x b in 1..8). ONE process,
nice 19, <= 10 CPU-min. Exit 0 pass, 1 registered FAIL, 2 crash."""

import json
import math
import os
import subprocess
import sys
import time
import traceback
from fractions import Fraction
from math import gcd

F = Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))

# DATED PRE-RUN CORRECTION #4 (instrumentation, 2026-11-22): exact
# dyadic bounds at b=1 reach t ~ 128, so certified tail / log2-series
# rationals legitimately carry denominators of ~2^11800 bits; Python
# 3.12's default 4300-digit int->str limit made str()/f-string
# formatting of CORRECT bounds raise ValueError. No value path and no
# check semantics change: only lift the serialization limit.
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

N_CHECKS = [0]
FAILS = []


def fmt_frac(x, cap=400):
    """Serialize an exact Fraction for the results JSON. Bounds whose
    decimal form would exceed `cap` chars (legitimately huge dyadic
    denominators at small b, e.g. the certified 2^-E tail bound with
    E ~ 11800) are ELIDED to an exact size marker. The scored byte
    counts are computed from the FULL exact bounds BEFORE
    serialization, so nothing scored changes; determinism is kept
    (bit lengths are exact)."""
    if not isinstance(x, Fraction):
        return str(x)
    if x.numerator.bit_length() <= 1200 and \
            x.denominator.bit_length() <= 1200:
        s = str(x)
        if len(s) <= cap:
            return s
    return (f"ELIDED(num={x.numerator.bit_length()}b,"
            f"den={x.denominator.bit_length()}b)")


def check(cond, msg):
    N_CHECKS[0] += 1
    if not cond:
        FAILS.append(msg)
        print(f"  FAIL  {msg}")
    return cond


def _load(name, path):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sys.path.insert(0, os.path.join(ROOT, "audits", "wp-harness-protocol"))
WPH = _load("wph", os.path.join(ROOT, "audits", "wp-harness-protocol",
                                "executor.py"))
CEN = WPH.CEN

RZ = json.load(open(os.path.join(
    ROOT, "audits", "wp-harness-protocol", "results-wph.json")))
RZ_RUN3 = json.load(open(os.path.join(
    ROOT, "experiments", "exp-024-trained-net-scale-probe",
    "results", "results-run3.json")))

SWEEP = [1, 2, 3, 4, 5, 6, 7, 8]
GATES = [F(1, 16), F(1, 256)]
BITS_MU, BITS_SIG = 13, 12            # frozen model-field widths
SIG_FLOOR = F(1, 256)                 # declared sigma floor
T_CLIP = F(12)                        # same-side tail-clip radius (frozen)
SPLIT = F(15, 2)                      # erf-series / ladder regime split
# FROZEN model-cost constants (skeleton §3; verified against the
# corpus: coords 19/20/25 per arch -> C_cell 475/500/625 bits ->
# per-net amortized share 20/21/27 B at K=3, 5/6/7 B at K=12).
# RUN-1 VOID NOTE (2026-11-22): the first registered run priced the
# share from len(model[0]) == 2 (the (mu,sigma) pair) instead of the
# coordinate count len(model) — every share-dependent number in run 1
# is VOID; artifacts kept as results-wpp6.run1-VOID.json. The guards
# below pin the frozen bytes so this cannot silently recur.
N_COORDS = {"0": 19, "1": 20, "2": 25}
SHARE_BYTES_D1 = {"0": 20, "1": 21, "2": 27}
SHARE_BYTES_D1C = {"0": 5, "1": 6, "2": 7}
NONCONST = ["pwl3-a0-s0", "pwl3-a0-s1", "pwl3-a0-s2", "pwl3-a2-s0",
            "pwl3-a2-s2", "xor4-a0-s0", "xor4-a0-s1", "xor4-a0-s2",
            "xor4-a1-s0", "xor4-a1-s2", "xor4-a2-s1", "fold-a0-s0",
            "fold-a0-s1", "fold-a0-s2", "fold-a1-s0", "fold-a1-s2",
            "fold-a2-s0", "fold-a2-s2", "bump-a0-s1", "bump-a1-s0",
            "bump-a1-s1", "bump-a2-s1"]


# ---- value-path guard + declared rationalization rule ----------------

def _F(x):
    """Exact coercion; a float in a value path raises (RED-verified)."""
    if isinstance(x, float):
        raise TypeError(f"float in value path: {x!r}")
    if isinstance(x, Fraction):
        return x
    if isinstance(x, int):
        return F(x)
    raise TypeError(f"non-exact value: {x!r}")


def q_tie(v, g):
    """Census tie rule on the 1/g grid: floor(g*v + 1/2)/g, ties -> +inf.
    Exact Fractions; a float input raises."""
    v = _F(v)
    x = v * g + F(1, 2)
    return F(x.__floor__(), g)


# ---- certified rational constants --------------------------------------
#
# All computed once, in pure integer/Fraction arithmetic, with proved
# two-sided bounds. machin: pi = 16 arctan(1/5) - 4 arctan(1/239),
# alternating series, remainder <= next term. Sqrt via math.isqrt on
# scaled integers (exact integer op, NOT a float).

def _arctan_inv(x, n_terms):
    """arctan(1/x) partial sum + next-term bound (Leibniz):
    arctan(1/x) = sum (-1)^n / ((2n+1) x^{2n+1})."""
    s = F(0)
    x2 = F(x * x)
    t = F(1, x)
    sign = 1
    k = 1
    for _ in range(n_terms):
        s += sign * t / k
        sign = -sign
        t /= x2
        k += 2
    return s, t / k  # |remainder| <= next term


def _consts():
    a1, r1 = _arctan_inv(5, 40)
    a2, r2 = _arctan_inv(239, 20)
    pi_lo = 16 * (a1 - r1) - 4 * (a2 + r2)
    pi_hi = 16 * (a1 + r1) - 4 * (a2 - r2)
    # ln 2 via z-series (z = 1/3), remainder <= 2 z^(2N+3)/((2N+3)(1-z^2))
    z = F(1, 3)
    N = 60
    s = F(0)
    for n in range(N):
        s += 2 * z ** (2 * n + 1) / (2 * n + 1)
    rem = 2 * z ** (2 * N + 1) / ((2 * N + 1) * (1 - z * z))
    ln2_lo = s
    ln2_hi = s + rem
    # 1/sqrt(2 pi) and sqrt(2/pi): certified sqrt brackets
    S = 1 << 64

    def sqrt_brackets(p, q):
        n = math.isqrt(p * q * S * S)
        return F(n, q * S), F(n + 1, q * S)
    x_lo, x_hi = 2 * pi_lo, 2 * pi_hi
    s_lo, s_hi = sqrt_brackets(x_lo.numerator, x_lo.denominator)
    t_lo, t_hi = sqrt_brackets(x_hi.numerator, x_hi.denominator)
    invsqrt2pi_lo = 1 / s_hi          # 1/sqrt(2pi): lower from upper
    invsqrt2pi_hi = 1 / t_lo
    # sqrt(2/pi)
    u = 2 * pi_hi                      # 2/pi in [2/pi_hi, 2/pi_lo]
    v_lo, v_hi = 2 / pi_hi, 2 / pi_lo
    w_lo, w_hi = sqrt_brackets(v_lo.numerator, v_lo.denominator)
    y_lo, y_hi = sqrt_brackets(v_hi.numerator, v_hi.denominator)
    sqrt2opi_lo = w_lo
    sqrt2opi_hi = y_hi
    return {"pi": (pi_lo, pi_hi), "ln2": (ln2_lo, ln2_hi),
            "invsqrt2pi": (invsqrt2pi_lo, invsqrt2pi_hi),
            "sqrt2opi": (sqrt2opi_lo, sqrt2opi_hi)}


CONSTS = _consts()
LN2_LO, LN2_HI = CONSTS["ln2"]
SQ2OPI_LO, SQ2OPI_HI = CONSTS["sqrt2opi"]
INVSQ2PI_LO, INVSQ2PI_HI = CONSTS["invsqrt2pi"]


# ---- certified exp / log2 ----------------------------------------------

def exp_neg_bounds(y):
    """Certified two-sided rational bounds on e^{-y}, y >= 0 rational.
    Interval squaring: y = 2^k z with z <= 2; alternating series for
    e^{-z} (terms decrease from n >= z <= 2; Leibniz remainder <= the
    first omitted term), then k squarings. Exact Fractions."""
    y = _F(y)
    if y == 0:
        return F(1), F(1)
    k = 0
    while y / (1 << k) > 2:
        k += 1
    z = y / (1 << k)
    # alternating series for e^{-z}, z in (0, 2]
    s = F(1)
    t = F(1)
    n = 0
    while True:
        n += 1
        t = t * z / n
        if n >= 45 and t < F(1, 1 << 130):
            break
        if n % 2 == 1:
            s -= t
        else:
            s += t
    # first omitted term = t (break happened before adding it);
    # |e^{-z} - s| <= t (Leibniz, terms decreasing since n >= 2)
    lo, hi = s - t, s + t
    for _ in range(k):
        lo, hi = lo * lo, hi * hi
    return max(lo, F(0)), hi


def log2_bounds(x, abs_target):
    """Certified (lo, hi) with log2(x) in [lo, hi], hi-lo <= abs_target.
    x > 0 rational. Normalizes x = 2^e0 * y, y in [1,2); ln y via the
    positive z-series (z in [0, 1/3), remainder geometrically bounded);
    log2 y = ln y / ln 2 with certified ln 2. Exact Fractions."""
    x = _F(x)
    num, den = x.numerator, x.denominator
    e0 = num.bit_length() - den.bit_length()
    y = x / F(1 << e0) if e0 >= 0 else x * F(1 << -e0)
    while y >= 2:
        y /= 2
        e0 += 1
    while y < 1:
        y *= 2
        e0 -= 1
    if y == 1:
        return F(e0), F(e0)
    z = (y - 1) / (y + 1)
    s = F(0)
    n = 0
    while True:
        term = 2 * z ** (2 * n + 1) / (2 * n + 1)
        s += term
        n += 1
        rem = 2 * z ** (2 * n + 1) / ((2 * n + 1) * (1 - z * z))
        if rem < abs_target * LN2_LO / 4:
            break
    ln_lo = s
    ln_hi = s + rem
    lo = e0 + ln_lo / LN2_HI
    hi = e0 + ln_hi / LN2_LO
    return lo, hi


# ---- certified Q(s) = P(Z > s), s >= 0 ---------------------------------

def _q_erf(s):
    """Q(s) for 0 < s < SPLIT by the alternating erf series:
    erf(s/sqrt2) = sqrt(2/pi) * sum (-1)^n T_n,
    T_n = s^{2n+1} / (2^n n! (2n+1)),
    T_n / T_{n-1} = s^2 (2n-1) / (2 n (2n+1)).
    Terms decrease once s^2 (2n+1) < 2(n+1)(2n+3); Leibniz remainder
    <= first omitted term. Adaptive N: stop when 0.5*|T_next| <=
    max(2^-56, Q_rough * 2^-18). Exact Fractions."""
    s = _F(s)
    c_lo, c_hi = SQ2OPI_LO, SQ2OPI_HI
    T = s
    S = s
    n = 0
    while True:
        ratio = s * s * (2 * n + 1) / (2 * (n + 1) * (2 * n + 3))
        if ratio < 1:
            break
        n += 1
        T = T * s * s * (2 * n - 1) / (2 * n * (2 * n + 1))
        S += T if n % 2 == 0 else -T
        assert n < 50
    # terms now decrease; iterate to target
    while True:
        n += 1
        T = T * s * s * (2 * n - 1) / (2 * n * (2 * n + 1))
        S += T if n % 2 == 0 else -T
        assert n < 500, f"erf series did not converge at s={s}"
        Tn = T * s * s * (2 * n + 1) / (2 * (n + 1) * (2 * n + 3))
        q_rough = F(1, 2) - c_hi * S / 2
        if q_rough > 0:
            target = max(F(1, 1 << 80), q_rough / (1 << 18))
        else:
            target = F(1, 1 << 80)
        if F(1, 2) * Tn <= target:
            break
    s_lo = S - Tn
    s_hi = S + Tn
    erf_lo = c_lo * s_lo
    erf_hi = c_hi * s_hi
    q_lo = (1 - erf_hi) / 2
    q_hi = (1 - erf_lo) / 2
    return q_lo, q_hi


def _q_ladder(s):
    """Q(s) for s >= SPLIT: Q = phi(s) * R(s), R(s) via the rigorous
    integration-by-parts ladder. J_k = int_s^inf phi(t)/t^{2k} dt
    satisfies J_k = phi(s)/s^{2k-1} - (2k-1) J_{k+1}; unrolling gives
    Q = phi * sum_{n<=k} (-1)^n (2n-1)!!/s^{2n+1} + (-1)^{k+1}(2k+1)!!
    J_{k+1}, with |r_k|/phi <= (2k+1)!!/s^{2k+3} (J_{k+1} <= Q/s^{2k+2}
    and R <= 1/s, both proved by the first IBP step). k at the minimum
    term. phi via exp_neg_bounds. Exact Fractions."""
    s = _F(s)
    y = s * s / 2
    e_lo, e_hi = exp_neg_bounds(y)
    phi_lo = INVSQ2PI_LO * e_lo
    phi_hi = INVSQ2PI_HI * e_hi
    # ladder terms t_n = (2n-1)!! / s^{2n+1}; the remainder bound
    # |r_k| <= t_{k+1} holds at ANY k (IBP proof), so truncate at the
    # relative target 2^-18, not at the minimum term (which for large s
    # would be thousands of terms in).
    t = 1 / s
    Ssum = t
    n = 0
    rel_target = F(1, 1 << 18)
    while True:
        t_next = t * (2 * n + 1) / (s * s)
        if t_next >= t:
            break
        if t_next <= Ssum * rel_target:
            break
        t = t_next
        n += 1
        Ssum += t if n % 2 == 0 else -t
    r_lo = Ssum - t_next
    r_hi = Ssum + t_next
    return phi_lo * r_lo, phi_hi * r_hi


def Q_bounds(s):
    """Certified two-sided rational bounds on Q(s) = P(Z > s), s >= 0.
    s >= 15: the certified dyadic tail — Q(s) <= phi(s)/s (one IBP
    step, proved) <= invsqrt2pi_hi * 2^{-E}/s with
    E = floor(s^2/2 / ln2_lo) since e^{-y} = 2^{-y/ln2} <= 2^{-E};
    Q <= 2^-168 there and lo = 0 is safe in every call context (such
    s only appears as a straddle far edge or a far-side subtraction
    term). 0 < s < SPLIT: erf series; else Mills ladder."""
    s = _F(s)
    if s == 0:
        return F(1, 2), F(1, 2)
    if s >= 15:
        y = s * s / 2
        E = (y / LN2_LO).__floor__()
        return F(0), INVSQ2PI_HI / s / F(1 << E)
    if s < SPLIT:
        return _q_erf(s)
    return _q_ladder(s)


def mass_bounds(A, B):
    """Certified bounds on P(a < Z < b) for rationals A < B."""
    A = _F(A)
    B = _F(B)
    if B <= 0:
        q1lo, q1hi = Q_bounds(-B)
        q2lo, q2hi = Q_bounds(-A)
        return q1lo - q2hi, q1hi - q2lo
    if A >= 0:
        q1lo, q1hi = Q_bounds(A)
        q2lo, q2hi = Q_bounds(B)
        return q1lo - q2hi, q1hi - q2lo
    qblo, qbhi = Q_bounds(B)
    qalo, qahi = Q_bounds(-A)
    return 1 - qbhi - qahi, 1 - qblo - qalo


# ---- density fit + rationalized deployment -----------------------------

def flat(layers):
    out = []
    for (W, b) in layers:
        for row in W:
            out.extend(row)
        out.extend(b)
    return out


def fit_cell(vectors):
    """Per-coordinate (mu_hat, sigma_hat) from the exact rational seed
    vectors: mu_hat = census tie rule at 1/256 of the exact mean;
    sigma_hat = same rule at 1/256 of the float64 sqrt of the exact
    population variance (FIT IN FLOAT, declared), floored at 1/256.
    Deployed parameters are exact dyadic rationals."""
    n = len(vectors)
    np_ = len(vectors[0])
    model = []
    for i in range(np_):
        col = [v[i] for v in vectors]
        assert all(isinstance(c, Fraction) for c in col)
        mu = sum(col, F(0)) / n
        muhat = q_tie(mu, 256)
        var = sum(((c - mu) ** 2 for c in col), F(0)) / n
        sig_f = math.sqrt(float(var))       # FIT ONLY (declared)
        sighat = max(q_tie(F(sig_f), 256), SIG_FLOOR)
        assert isinstance(sighat, Fraction) and sighat >= SIG_FLOOR
        model.append((muhat, sighat))
    return model


def code_coord(mc, c, b, log2_target):
    """Exact code-length bounds (Llo, Lhi) for coded value c (a
    multiple of 1/2^b... a rational) under (mu_hat, sigma_hat), bin
    half-width 2^{-b-1}. Returns None for a same-side beyond-12-sigma
    ESCAPE (declared rule). Exact Fractions."""
    muhat, sighat = mc
    c = _F(c)
    half = F(1, 2 ** (b + 1))
    A = (c - half - muhat) / sighat
    B = (c + half - muhat) / sighat
    if (A > 0 or B < 0) and min(abs(A), abs(B)) > T_CLIP:
        return None
    mlo, mhi = mass_bounds(A, B)
    if mlo <= 0:
        raise RuntimeError(
            f"mass lower bound nonpositive: {float(mlo)} "
            f"(A={float(A)}, B={float(B)})")
    lhi_lo, lhi_hi = log2_bounds(mhi, log2_target)
    llo_lo, llo_hi = log2_bounds(mlo, log2_target)
    return -lhi_hi, -llo_lo


def code_vector(model, values, b, log2_target):
    """Sum bounds over all coordinates; returns (lo, hi, escapes)."""
    lo = hi = F(0)
    esc = []
    for i, c in enumerate(values):
        r = code_coord(model[i], c, b, log2_target)
        if r is None:
            esc.append(i)
            continue
        lo += r[0]
        hi += r[1]
    return lo, hi, esc


def ceil_frac(x):
    return -((-x.numerator) // x.denominator) if isinstance(x, Fraction) \
        else math.ceil(x)


# ---- loader-divergence controls (P1-P4, the WP-H discipline copied) ----

def my_loader_controls(frozen, trained, random):
    ft, fr = frozen["trained"], frozen["random"]
    check(set(trained.keys()) == set(ft.keys()),
          "P1a: trained key set != frozen")
    check(set(random.keys()) == set(fr.keys()),
          "P1b: random key set != frozen")
    for tag, rec in trained.items():
        check(rec["sizes"] == ft[tag]["sizes"], f"P2: {tag} sizes")
        check(rec["drift"] == ft[tag]["drift_f"],
              f"P3: {tag} drift != frozen")
        check(rec["drift"] <= 1.0 / 16.0, f"P3b: {tag} drift > 1/16")
        check(rec["mse"] == ft[tag]["final_mse"], f"P4: {tag} mse")
    for tag, rec in random.items():
        check(rec["sizes"] == fr[tag]["sizes"], f"P2: {tag} sizes")
        check(rec["drift"] == fr[tag]["drift_f"],
              f"P3: {tag} drift != frozen")
        check(rec["drift"] <= 1.0 / 16.0, f"P3b: {tag} drift > 1/16")


# ---- smoke battery -------------------------------------------------------

def battery():
    """Hand cases + RED controls; returns a JSON-serializable dict."""
    res = {}
    # 1. hand case: central bin mass at (mu=0, sigma=1/256), b=8 bin
    #    [-1/512, 1/512] -> standardized [-1/2, 1/2]
    mlo, mhi = mass_bounds(F(-1, 2), F(1, 2))
    check(F(38292, 100000) <= mlo and mhi <= F(38293, 100000),
          f"HC1 mass [{mlo},{mhi}] not in [0.38292,0.38293]")
    res["HC1_mass"] = [str(mlo), str(mhi)]
    # (DATED PRE-RUN CORRECTION 3: the frozen draft's pencil interval
    # [1.385, 1.387] for -log2 was an arithmetic slip; the certified
    # value is 1.3848665… — interval [1.3848, 1.3850])
    llo, lhi = log2_bounds(mlo, F(1, 4096)), log2_bounds(mhi, F(1, 4096))
    L = (-lhi[1] - llo[0]) / 2
    check(F(13848, 10000) <= L <= F(13850, 10000),
          f"HC1 -log2 mass {float(L)} not in [1.3848,1.3850]")
    res["HC1_L"] = str(L)
    # 2. Q tails
    q8 = Q_bounds(F(8))
    check(F(622, 10 ** 18) <= q8[0] and q8[1] <= F(623, 10 ** 18),
          f"HC2 Q(8) [{float(q8[0]):.3e},{float(q8[1]):.3e}]")
    q65 = Q_bounds(F(13, 2))
    check(F(40, 10 ** 12) <= q65[0] and q65[1] <= F(41, 10 ** 12),
          f"HC3 Q(6.5) [{float(q65[0]):.3e},{float(q65[1]):.3e}]")
    res["HC2_Q8"] = [str(q8[0]), str(q8[1])]
    res["HC3_Q65"] = [str(q65[0]), str(q65[1])]
    # 3. cell {(0, 0, 3/256)}: mu = 1/256 -> mu_hat = 1/256;
    #    sigma_f = sqrt(1/32768) ~ 0.005524 -> sigma_hat = 1/256;
    #    coded 3/256 at b=8: t-edges 3/2, 5/2; mass = Q(3/2)-Q(5/2)
    model = fit_cell([[F(0)], [F(0)], [F(3, 256)]])
    check(model[0] == (F(1, 256), F(1, 256)),
          f"HC4 fit {model[0]} != (1/256, 1/256)")
    r = code_coord(model[0], F(3, 256), 8, F(1, 4096))
    mid = (r[0] + r[1]) / 2
    check(F(4044, 1000) <= mid <= F(4046, 1000),
          f"HC4 code bits {float(mid)} not in [4.044,4.046]")
    res["HC4_fit"] = [str(model[0][0]), str(model[0][1])]
    res["HC4_bits"] = [str(r[0]), str(r[1])]
    # 4. model-cost pencil: share 475/3 + 100 code bits -> 33 B
    tot = F(475, 3) + 100
    check(ceil_frac(tot / 8) == 33, "HC5 model-cost pencil != 33 B")
    res["HC5_bytes"] = 33
    # 5. tie rules
    check(q_tie(F(1, 768), 256) == 0, "HC6a q(1/768) != 0")
    check(q_tie(F(-1, 768), 256) == 0, "HC6b q(-1/768) != 0")
    res["HC6"] = "pass"
    # 6. R-uniform: log2 of a power of two is EXACT under the machinery
    lo, hi = log2_bounds(F(4096), F(1, 1 << 20))
    check(lo == hi == 12, f"R-uniform log2(4096) = [{lo},{hi}] != 12")
    res["R_uniform"] = "exact 12"
    # 7. R-calib: exact coder under per-layer empirical p-hat at b=8
    #    reproduces frozen row-zero ent_bits within 1e-5 on all 45
    frozen, trained, random = WPH.rebuild_corpus()
    my_loader_controls(frozen, trained, random)
    res["calib"] = calibrate(trained, random)
    # 8. R-corrupt: swapping two sigma_hats changes the code bits
    cell = fit_cell([flat(trained["pwl3-a0-s0"]["net"].layers),
                     flat(trained["pwl3-a0-s1"]["net"].layers),
                     flat(trained["pwl3-a0-s2"]["net"].layers)])
    vals = flat(WPH.quantize_layers(
        trained["pwl3-a0-s0"]["net"].layers, 8))
    lo0, hi0, e0 = code_vector(cell, vals, 8, F(1, 4096))
    cellc = list(cell)
    cellc[0], cellc[1] = cellc[1], cellc[0]
    lo1, hi1, e1 = code_vector(cellc, vals, 8, F(1, 4096))
    check(abs(float((lo0 + hi0) / 2 - (lo1 + hi1) / 2)) > 1e-6,
          "R-corrupt: swapped sigma_hats did not change code bits")
    res["R_corrupt"] = "fired"
    # 9. R-float: floats in value paths raise
    for fn in (lambda: q_tie(0.5, 256),
               lambda: log2_bounds(0.5, F(1, 4096)),
               lambda: mass_bounds(0.5, 1),
               lambda: exp_neg_bounds(0.5),
               lambda: code_coord(cell[0], 0.25, 8, F(1, 4096))):
        try:
            fn()
            check(False, "R-float: float in value path did not raise")
        except TypeError:
            check(True, "")
    res["R_float"] = "raised"
    # 10. R-escape: a same-side beyond-12-sigma coordinate -> None
    r = code_coord((F(0), F(1, 256)), F(1), 8, F(1, 4096))
    check(r is None, "R-escape: far coordinate not recorded as escape")
    # ... and a huge STRADDLING bin (c = mu_hat at b=1, tiny sigma) is
    # coded near-free (mass ~ 1), never clipped
    r2 = code_coord((F(0), F(1, 256)), F(0), 1, F(1, 4096))
    check(r2 is not None and r2[1] < F(1, 64),
          "R-escape: straddling bin not coded near-free")
    res["R_escape"] = "recorded"
    return res


def calibrate(trained, random):
    """R-calib: reproduce row zero's per-layer empirical entropy with
    the exact rational coder (b=8), |delta| <= 1e-5 bits per net; byte
    knife-edges reported."""
    out = {"max_delta_bits": 0.0, "byte_mismatch": [], "n": 0}
    for pop, d in (("trained", trained), ("random", random)):
        for tag, rec in sorted(d.items()):
            ql = WPH.quantize_layers(rec["net"].layers, 8)
            bits = F(0)
            for (W, b) in ql:
                syms = []
                for row in W:
                    for x in row:
                        t = x * 256
                        assert t.denominator == 1
                        syms.append(int(t))
                for x in b:
                    t = x * 256
                    assert t.denominator == 1
                    syms.append(int(t))
                n = len(syms)
                cnt = {}
                for s in syms:
                    cnt[s] = cnt.get(s, 0) + 1
                for c in cnt.values():
                    lo, hi = log2_bounds(F(n, c), F(1, 1 << 30))
                    bits += c * (lo + hi) / 2
            key = "trained" if pop == "trained" else "random"
            frozen_bits = RZ[key][tag]["curve"][8]["ent_bits"]
            delta = abs(float(bits) - frozen_bits)
            out["max_delta_bits"] = max(out["max_delta_bits"], delta)
            out["n"] += 1
            if not check(delta <= 1e-5,
                         f"R-calib {tag}: |{float(bits)} - "
                         f"{frozen_bits}| = {delta} > 1e-5"):
                pass
            my_bytes = ceil_frac(bits / 8)
            if my_bytes != RZ[key][tag]["curve"][8]["ent_bytes"]:
                out["byte_mismatch"].append(
                    [tag, my_bytes, RZ[key][tag]["curve"][8]["ent_bytes"]])
    return out


# ---- registered production ----------------------------------------------

def production():
    frozen, trained, random = WPH.rebuild_corpus()
    my_loader_controls(frozen, trained, random)
    rec = {"trained": {}, "random": {}}

    # model fits: D1 per (task,arch) cell over 3 seeds (K=3);
    # D1c per (arch, coord) pooled over 12 (K=12); random per arch.
    cells = {}
    pooled = {}
    rndcells = {}
    for tag, r in trained.items():
        task, arch = tag.rsplit("-a", 1)[0], tag.split("-a")[1][0]
        cells.setdefault((task, arch), []).append(
            flat(r["net"].layers))
        pooled.setdefault(arch, []).append(flat(r["net"].layers))
    for tag, r in random.items():
        arch = tag.split("-a")[1][0]
        rndcells.setdefault(arch, []).append(flat(r["net"].layers))
    d1 = {k: fit_cell(v) for k, v in sorted(cells.items())}
    d1c = {k: fit_cell(v) for k, v in sorted(pooled.items())}
    rmod = {k: fit_cell(v) for k, v in sorted(rndcells.items())}

    pe_fails = []
    for tag, r in sorted(trained.items()):
        task, arch = tag.rsplit("-a", 1)[0], tag.split("-a")[1][0]
        np_ = len(d1[(task, arch)])
        # guards: the frozen model-cost constants (run-1 bug pinned)
        check(np_ == N_COORDS[arch],
              f"model-cost: {tag} coords {np_} != frozen "
              f"{N_COORDS[arch]}")
        share_d1 = F(np_ * (BITS_MU + BITS_SIG), 3)
        share_d1c = F(np_ * (BITS_MU + BITS_SIG), 12)
        check(ceil_frac(share_d1 / 8) == SHARE_BYTES_D1[arch],
              f"model-cost: {tag} share_d1 "
              f"{ceil_frac(share_d1 / 8)} != frozen "
              f"{SHARE_BYTES_D1[arch]} B")
        check(ceil_frac(share_d1c / 8) == SHARE_BYTES_D1C[arch],
              f"model-cost: {tag} share_d1c "
              f"{ceil_frac(share_d1c / 8)} != frozen "
              f"{SHARE_BYTES_D1C[arch]} B")
        A_ip = WPH.build_ipnet(r["net"].sizes, r["net"].layers)
        curve_d1, curve_d1c = [], []
        grid_ok = True
        for b in SWEEP:
            ql = WPH.quantize_layers(r["net"].layers, b)
            # coded datum = 2^b-grid bin center; identity on dyadic nets
            coded = [([[q_tie(x, 256) for x in row] for row in W],
                      [q_tie(x, 256) for x in bb]) for (W, bb) in ql]
            for (W, bb) in coded:
                for row in W:
                    for x in row:
                        if isinstance(x, float) or \
                                not isinstance(x, Fraction):
                            grid_ok = False
            B_ip = WPH.build_ipnet(r["net"].sizes, coded)
            err, arg = WPH.certified_error(A_ip, B_ip)
            if str(err) != RZ["trained"][tag]["curve"][b]["err"]:
                pe_fails.append((tag, b))
            vals = flat(coded)
            # check 1/256 rounding is the identity on trained (dyadic)
            for (W, bb), (Wq, bbq) in zip(coded, ql):
                for r1, r2 in zip(W, Wq):
                    for x1, x2 in zip(r1, r2):
                        if x1 != x2:
                            grid_ok = False
                for x1, x2 in zip(bb, bbq):
                    if x1 != x2:
                        grid_ok = False
            for share, model, curve in ((share_d1, d1[(task, arch)],
                                        curve_d1),
                                        (share_d1c, d1c[arch],
                                         curve_d1c)):
                entry = sweep_point(model, vals, b, share, err)
                curve.append(entry)
        check(grid_ok, f"P-grid: {tag} 1/256 rounding not identity")
        rec["trained"][tag] = {
            "sizes": r["sizes"], "params": np_,
            "share_bits_d1": str(share_d1),
            "share_bits_d1c": str(share_d1c),
            "share_bytes_d1": ceil_frac(share_d1 / 8),
            "curve_d1": curve_d1, "curve_d1c": curve_d1c,
        }
    check(not pe_fails, f"P-E: {len(pe_fails)} certified-error string "
                        f"mismatches vs frozen row zero "
                        f"(sample {pe_fails[:4]})")
    # P5/E0': b=8 identity
    for tag in sorted(trained):
        c = rec["trained"][tag]["curve_d1"][7]
        check(F(c["err"]) == 0, f"P5/E0': {tag} b=8 identity error")
        c2 = rec["trained"][tag]["curve_d1c"][7]
        check(F(c2["err"]) == 0, f"P5/E0': {tag} b=8 identity (D1c)")

    for tag, r in sorted(random.items()):
        arch = tag.split("-a")[1][0]
        np_ = len(rmod[arch])
        check(np_ == N_COORDS[arch],
              f"model-cost (random): {tag} coords {np_} != frozen "
              f"{N_COORDS[arch]}")
        share = F(np_ * (BITS_MU + BITS_SIG), 3)
        check(ceil_frac(share / 8) == SHARE_BYTES_D1[arch],
              f"model-cost (random): {tag} share "
              f"{ceil_frac(share / 8)} != frozen "
              f"{SHARE_BYTES_D1[arch]} B")
        A_ip = WPH.build_ipnet(r["net"].sizes, r["net"].layers)
        curve = []
        for b in SWEEP:
            ql = WPH.quantize_layers(r["net"].layers, b)
            coded = [([[q_tie(x, 256) for x in row] for row in W],
                      [q_tie(x, 256) for x in bb]) for (W, bb) in ql]
            B_ip = WPH.build_ipnet(r["net"].sizes, coded)
            err, arg = WPH.certified_error(A_ip, B_ip)
            vals = flat(coded)
            curve.append(sweep_point(rmod[arch], vals, b, share, err))
        rec["random"][tag] = {
            "sizes": r["sizes"], "params": np_,
            "share_bits_d1": str(share),
            "share_bytes_d1": ceil_frac(share / 8),
            "curve_d1": curve,
        }

    # gates + floors + bars
    for pop in ("trained", "random"):
        for tag, r in rec[pop].items():
            for key in ("curve_d1", "curve_d1c"):
                if key not in r:
                    continue
                suffix = "_d1" if key == "curve_d1" else "_d1c"
                for g in GATES:
                    gkey = (f"bytes_star_{g.numerator}_{g.denominator}"
                            + suffix)
                    r[gkey] = bytes_star(r[key], g)
            r["free_bytes_star_1_16"] = bytes_star(
                r["curve_d1"], F(1, 16), free=True)
    bars = compute_bars(rec)
    rec["bars"] = bars
    return rec


def sweep_point(model, vals, b, share_bits, err):
    """One (net, b, model) point: exact code-length bounds with the
    deterministic refinement loop; byte brackets both ways (total incl
    the amortized model share, and model-cost-EXCLUDED steelman)."""
    target = F(1, 4096)
    out = None
    for attempt in range(4):
        lo, hi, esc = code_vector(model, vals, b, target)
        if esc:
            out = {
                "b": b, "err": str(err), "escape": esc,
                "code_bits_lo": None, "code_bits_hi": None,
                "share_bits": str(share_bits),
                "lo_bytes": None, "hi_bytes": None, "bytes": None,
                "free_lo_bytes": None, "free_hi_bytes": None,
                "pinned": False,
            }
            break
        tot_lo = share_bits + lo
        tot_hi = share_bits + hi
        lo_b = ceil_frac(tot_lo / 8)
        hi_b = ceil_frac(tot_hi / 8)
        flo_b = ceil_frac(lo / 8)
        fhi_b = ceil_frac(hi / 8)
        pinned = lo_b == hi_b
        out = {
            "b": b, "err": str(err), "escape": None,
            "code_bits_lo": fmt_frac(lo), "code_bits_hi": fmt_frac(hi),
            "share_bits": str(share_bits),
            "lo_bytes": lo_b, "hi_bytes": hi_b,
            "bytes": lo_b if pinned else hi_b,
            "free_lo_bytes": flo_b, "free_hi_bytes": fhi_b,
            "pinned": pinned,
        }
        if pinned or attempt == 3:
            break
        target = target / 16
    return out


def bytes_star(curve, gate, free=False):
    """min feasible non-escaped bytes over the sweep; None if empty.
    free=True: the model-cost-EXCLUDED steelman byte count. Unpinned
    points use the conservative upper bracket."""
    best = None
    for c in curve:
        if F(c["err"]) > gate or c["escape"]:
            continue
        if free:
            v = c["free_hi_bytes"]
        else:
            v = c["bytes"]
        if v is None:
            continue
        if best is None or v < best:
            best = v
    return best


def free_lo_min(curve, gate):
    """min over feasible b of the code-only LOWER byte bracket (the
    steelman kill side: even the free model's best case)."""
    best = None
    for c in curve:
        if F(c["err"]) > gate or c["escape"]:
            continue
        v = c["free_lo_bytes"]
        if v is None:
            continue
        if best is None or v < best:
            best = v
    return best


def compute_bars(rec):
    """Frozen skeleton §4 bars. Population: the 22 exact-nonconstant
    trained nets; threshold 'half' = 11."""
    gates = {"1_16": F(1, 16), "1_256": F(1, 256)}
    rows = {}
    n = 0
    hits = {"BAR_1": 0, "BAR_2": 0, "BAR_1c": 0, "KILL": 0,
            "KILL_STRONG": 0}
    ratios = []
    cells_gain = {}
    for tag in NONCONST:
        r = rec["trained"][tag]
        rz = RZ["trained"][tag]["bytes_star_1_16"]
        d1 = r["bytes_star_1_16_d1"]
        d1c = r["bytes_star_1_16_d1c"]
        free = r["free_bytes_star_1_16"]
        free_lo = free_lo_min(r["curve_d1"], F(1, 16))
        share_b = r["share_bytes_d1"]
        n += 1
        if d1 is not None and 4 * d1 <= 3 * rz:
            hits["BAR_1"] += 1
        if d1 is not None and d1 < rz:
            hits["BAR_2"] += 1
        if d1c is not None and 4 * d1c <= 3 * rz:
            hits["BAR_1c"] += 1
        if share_b >= rz:
            hits["KILL"] += 1
        if free_lo is not None and free_lo >= rz:
            hits["KILL_STRONG"] += 1
        ratio = (d1 / rz) if (d1 is not None and rz) else None
        if ratio is not None:
            ratios.append(ratio)
        task, arch = tag.rsplit("-a", 1)[0], tag.split("-a")[1][0]
        cells_gain.setdefault((task, arch), []).append(
            None if d1 is None else rz - d1)
        rows[tag] = {"rz": rz, "d1": d1, "d1c": d1c, "free": free,
                     "free_lo": free_lo, "share": share_b,
                     "ratio": ratio}
    ratios.sort()
    if ratios:
        med = (ratios[len(ratios) // 2 - 1]
               + ratios[len(ratios) // 2]) / 2 \
            if len(ratios) % 2 == 0 else ratios[len(ratios) // 2]
    else:
        med = None
    # BAR-L3: per cell K* = C_cell / (8 * gain) where gain > 0
    l3 = []
    for (task, arch), gains in sorted(cells_gain.items()):
        np_ = {0: 19, 1: 20, 2: 25}[int(arch)]
        c_cell = np_ * (BITS_MU + BITS_SIG)
        pos = [g for g in gains if g is not None and g > 0]
        if pos:
            kstar = max(F(c_cell, 8 * g) for g in pos)
        else:
            kstar = None
        l3.append({"cell": f"{task}-a{arch}", "kstar": str(kstar),
                   "n_positive": len(pos)})
    bars = {
        "BAR_1": {"hits": hits["BAR_1"], "n": n, "threshold": 11,
                  "verdict": "REGISTERS" if hits["BAR_1"] >= 11
                  else "DOES NOT REGISTER"},
        "BAR_2": {"strict_wins": hits["BAR_2"],
                  "verdict": "REGISTERS" if hits["BAR_2"] >= 1
                  else "DOES NOT REGISTER"},
        "BAR_1c": {"hits": hits["BAR_1c"], "n": n, "threshold": 11,
                   "verdict": "REGISTERS" if hits["BAR_1c"] >= 11
                   else "DOES NOT REGISTER"},
        "BAR_KILL": {"hits": hits["KILL"], "n": n, "threshold": 11,
                     "verdict": "REGISTERS (L2 structural kill)"
                     if hits["KILL"] >= 11 else "DOES NOT REGISTER"},
        "BAR_KILL_STRONG": {"hits": hits["KILL_STRONG"], "n": n,
                            "threshold": 11,
                            "verdict": "REGISTERS (free model loses)"
                            if hits["KILL_STRONG"] >= 11
                            else "DOES NOT REGISTER"},
        "BAR_L3": {"cells": l3,
                   "verdict": "REFUTED at K=3 (no positive-gain cell)"
                   if all(c["kstar"] == "None" for c in l3)
                   else "POSITIVE-GAIN CELL EXISTS"},
        "median_ratio_1_16": str(med),
        "D2": "skipped-by-rule (BAR-1 did not register)"
        if hits["BAR_1"] < 11 else "D2 REQUIRED",
        "per_net": rows,
    }
    return bars


def writer(rec, meta):
    """Serialize with type asserts (K3-style): every certified error
    string parses as an exact Fraction and round-trips; every bits
    bound parses as a Fraction; bytes are ints or None."""
    for pop in ("trained", "random"):
        for tag, r in rec[pop].items():
            for key in ("curve_d1", "curve_d1c"):
                if key not in r:
                    continue
                for c in r[key]:
                    e = F(c["err"])
                    assert isinstance(e, Fraction)
                    assert c["err"] == str(e)
                    for bk in ("code_bits_lo", "code_bits_hi"):
                        if c[bk] is not None:
                            s = c[bk]
                            if s.startswith("ELIDED("):
                                # serialization-elided giant bound
                                # (fmt_frac); validate marker format
                                assert s.endswith("b)") and \
                                    "num=" in s and "den=" in s, s
                            else:
                                assert isinstance(F(s), Fraction)
                    for bk in ("lo_bytes", "hi_bytes", "bytes",
                               "free_lo_bytes", "free_hi_bytes"):
                        assert c[bk] is None or isinstance(c[bk], int)
    out = {"meta": meta}
    out.update(rec)
    return json.dumps(out, indent=1, sort_keys=True)


def main():
    t0 = time.time()
    date0 = subprocess.run(["date"], capture_output=True,
                           text=True).stdout.strip()
    print(f"WP-P6 executor — start {date0}")
    print(f"python {sys.version.split()[0]}")

    print("SMOKE BATTERY")
    b1 = battery()
    b2 = battery()
    d1 = json.dumps(b1, sort_keys=True, default=str)
    d2 = json.dumps(b2, sort_keys=True, default=str)
    check(d1 == d2, "battery determinism: not byte-identical")
    print(f"smoke done: {N_CHECKS[0]} checks, {len(FAILS)} fails")
    if FAILS:
        print("SMOKE FAILED — registered run NOT performed")
        sys.exit(1)

    print("REGISTERED RUN (pass 1)")
    rec1 = production()
    ser1 = writer(rec1, {})
    print("determinism pass 2 ...")
    rec2 = production()
    ser2 = writer(rec2, {})
    check(ser1 == ser2, "P7: production not byte-identical")

    date1 = subprocess.run(["date"], capture_output=True,
                           text=True).stdout.strip()
    meta = {
        "start_date": date0, "end_date": date1,
        "wall_sec": round(time.time() - t0, 1),
        "checks": N_CHECKS[0], "fails": len(FAILS),
        "sweep": SWEEP, "gates": ["1/16", "1/256"],
        "bits_mu": BITS_MU, "bits_sig": BITS_SIG,
        "skeleton_commits": ["f69a89c", "1df216a", "0dffadd",
                            "7a7bbea"],
        "run_note": ("RUN 2. Run 1 (2026-11-22 14:11:29-14:17:50 CET, "
                     "1039 checks/0 fails, ALL PASS) is VOID: the "
                     "executor priced the model share from "
                     "len(model[0])==2 instead of the coordinate "
                     "count, so every share-dependent number (BAR_1, "
                     "BAR_1c, BAR_2, BAR_KILL, median ratio, L3) was "
                     "wrong; artifacts preserved as "
                     "results-wpp6.run1-VOID.json + "
                     "registered-run-log.run1-VOID.txt. Share-"
                     "independent machinery (fits, code lengths, P-E "
                     "bitwise, R-calib, escapes, BAR_KILL_STRONG) was "
                     "unaffected. This run implements the frozen "
                     "model cost correctly (guards added). An "
                     "earlier attempt of this run (14:20:28 CET) "
                     "crashed in the writer serialization assert on "
                     "the ELIDED marker (exit 2, no results "
                     "written); log kept as "
                     "registered-run-log.run2-attempt1-CRASH.txt."),
        "smoke": b1,
    }
    final = writer(rec1, meta)
    path = os.path.join(HERE, "results-wpp6.json")
    with open(path, "w") as fh:
        fh.write(final)
    reparsed = json.load(open(path))
    check(reparsed == json.loads(final), "production write round-trip")

    print()
    print("=" * 64)
    bars = rec1["bars"]
    for k in ("BAR_1", "BAR_2", "BAR_1c", "BAR_KILL",
              "BAR_KILL_STRONG", "BAR_L3"):
        print(f"{k}: {bars[k]['verdict']}")
    print(f"median ratio (D1 vs rz at 1/16): {bars['median_ratio_1_16']}")
    print(f"D2: {bars['D2']}")
    print(f"TOTAL checks {N_CHECKS[0]}, FAILS {len(FAILS)}")
    print(f"end {date1}  wall {time.time() - t0:.1f}s")
    if FAILS:
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception:
        crash = traceback.format_exc()
        print(crash)
        with open(os.path.join(HERE, "executor-CRASH.txt"), "w") as fh:
            fh.write(crash)
        sys.exit(2)
