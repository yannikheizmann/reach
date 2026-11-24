#!/usr/bin/env python3
# λ235 (unit 251) — W19-C PER-NET NULL ORBIT-COMPOSITION executor.
# Frozen at the skeleton 54ad6d0 (audits/lambda235-orbit-composition/skeleton.md)
# BEFORE this implementation. Modes:
#   smoke235  — the PRODUCTION-PATH BATTERY (pre-registration compute; negative
#               controls + the production census/search/write paths END-TO-END;
#               outputs to the system temp dir, never committed, charged
#               honestly).
#   run235    — THE REGISTERED STAGE (one process, nice 19): LEG-A the FULL
#               24-net 10,000-draw reproduction chain (byte-equal vs
#               results-l223.json part2.per_net_conditional, KILL on
#               divergence); LEG-B the per-net constructive odd-T3 search
#               (three phases, declared budgets, early exit); LEG-C the
#               per-draw orbit-composition census (CORROBORATION ONLY, never
#               law-grounding). results-l235.json (ATOMIC, TIMING-FREE:
#               ints/strings/bools only) + l235-cost.json.
#   wrapper235 — the machine wrapper (skeleton §0a): snapshot shas -> isolated
#               system-temp sandbox -> the UNMODIFIED executor re-run with the
#               rerun subprocess SINGLE-niced (never double-niced — the macOS
#               EPERM class) -> byte-compare results-l235.json -> structural
#               compare l235-cost.json (timing-class keys ONLY) -> re-hash the
#               registered records -> l235-wrapper.json; verdict DECLARED
#               never silent.
#
# The POOLING BAN (binding): every count, every search, every census PER NET
# against ITS OWN class pools. No union grid, no pooled statement anywhere.
# The rider verbatim: the sampled supports NEVER ground the law — every
# feasibility claim rests on constructive exhibits (validated draws), never
# on LEG-C statistics.

import datetime
import hashlib
import importlib.util
import json
import math
import os
import resource
import subprocess
import sys
import tempfile
import time
from fractions import Fraction
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
L216_DIR = os.path.join(REPO, "audits", "lambda216-t3-significance")
L216_MACHINERY = os.path.join(L216_DIR, "l216_t3_significance.py")
RESULTS_L216 = os.path.join(L216_DIR, "results-l216.json")
L223_DIR = os.path.join(REPO, "audits", "lambda223-null-arithmetic")
RESULTS_L223 = os.path.join(L223_DIR, "results-l223.json")
L204_DIR = os.path.join(REPO, "audits", "lambda204-cancellation-census")
RESULTS_L204 = os.path.join(L204_DIR, "results-l204.json")

# The machinery pin (register §C as amended; re-verified at freeze; asserted
# at load and at every wrapper re-hash):
MACHINERY_SHA = "cf54003a84e36cb13c145b52b5e98f7454d4b8c53ba5c5295e7afb8a05bb46db"
SHA_RESULTS_L204 = "de8ef3144d77ca6da89b5b55212f877ee9b178dbb729bb04d3bffe5760cea02d"
SHA_RESULTS_L216 = "430238b7423d22aa8d72d04887269dbbc10a767eaeddfb18aa27691981efafe6"
SHA_RESULTS_L223 = "77fd9249964f7df71e309dfb24a4fbed126948da1762bab44183f162e9f9fe77"

SEED_PRIMARY = 20261122          # the frozen protocol stream (LEG-A)
D_PRIMARY = 10000
CEILING_CPU_S = 300.0           # <= 5 CPU-min, frozen at the firing prompt

# The declared LEG-B search budgets (skeleton §2; never trimmed silently):
N1_RANDOM = 40000               # phase 1: uniform valid draws per net
N2_PAIR = 150000                # phase 2: structured pair-class candidates
N3_TWOPAIR = 50000              # phase 3: two-pair structured candidates
N4_SIZE6 = 50000                # the structured size-6 family budget
# Declared deterministic search seeds (fresh streams, independent of LEG-A):
def seed_for(kind, idx):
    return 235235000 + kind * 7919 + idx      # kind: 1,2,3,4

SCALE = 256
PROD_UNIT = SCALE * SCALE        # products live at scale 256^2


def read_niceness():
    """The cost-ledger niceness leaf, read post-set via the implemented
    getpriority route (the λ223 idiom): os.nice(0) reads without change, but
    macOS rejects the nice() syscall with EPERM above the process base (the
    double-niced invocation class); fall back to libc.getpriority which READS
    and cannot fail."""
    try:
        return os.nice(0)
    except PermissionError:
        import ctypes
        libc = ctypes.CDLL(None, use_errno=True)
        return int(libc.getpriority(0, 0))  # PRIO_PROCESS = 0


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def write_json_atomic(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(obj, f, indent=1, sort_keys=True)
        f.write("\n")
    os.replace(tmp, path)


def load_machinery():
    sha = sha256_file(L216_MACHINERY)
    assert sha == MACHINERY_SHA, f"KILL: machinery sha divergence {sha}"
    spec = importlib.util.spec_from_file_location("l216_t3_significance_pinned",
                                                  L216_MACHINERY)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def load_substrates():
    s204 = sha256_file(RESULTS_L204)
    assert s204 == SHA_RESULTS_L204, f"KILL: results-l204.json sha divergence {s204}"
    s216 = sha256_file(RESULTS_L216)
    assert s216 == SHA_RESULTS_L216, f"KILL: results-l216.json sha divergence {s216}"
    s223 = sha256_file(RESULTS_L223)
    assert s223 == SHA_RESULTS_L223, f"KILL: results-l223.json sha divergence {s223}"
    with open(RESULTS_L204) as f:
        r204 = json.load(f)
    with open(RESULTS_L216) as f:
        r216 = json.load(f)
    with open(RESULTS_L223) as f:
        r223 = json.load(f)
    return r204, r216, r223


# ------------------------------------------------------- the orbit algebra --
#
# The parity pin (skeleton §1, stated BEFORE the run): with mult(v) the
# product-VALUE multiplicities of a draw, the pinned T3 satisfies
#   T3 = 3*W + 6*D
# where W = sum_a mult(a)^2 * mult(-2a) over product values a with -2a present
# (the two-equal-slot orbits (a, a, -2a); each contributes 3*mult(a)^2*mult(-2a)
# ordered cell-triples — the SHARPEN-3(b) product-collision WEIGHTS extension)
# and D = sum over all-distinct zero-sum value-triples (each contributing
# 6*mult(a)*mult(b)*mult(c)). The all-equal orbit is excluded (3a = 0 forces
# a = 0 — the λ223 lemma's own premise). Hence
#   T3 ≡ 3 (mod 6)  ⟺  W odd  ⟺  an odd number of values a with BOTH mult(a)
#   and mult(-2a) odd.
# Every decomposition below byte-matches the pinned count_t3_dictionary_int
# (asserted on every constructed draw — the frozen KILL clause).

def product_mult(w3_scaled, w2_scaled):
    mult = {}
    for c in w3_scaled:
        for u in w2_scaled:
            p = c * u
            assert p != 0, "KILL: zero product (lemma premise)"
            mult[p] = mult.get(p, 0) + 1
    return mult


def two_equal_weight(mult):
    """W = sum_a mult(a)^2 * mult(-2a) (over a with -2a present)."""
    w = 0
    for a in mult:
        neg2 = -2 * a
        if neg2 in mult:
            w += mult[a] * mult[a] * mult[neg2]
    return w


def decompose(w3_scaled, w2_scaled):
    """The WEIGHTED orbit decomposition (exact integer arithmetic; products at
    scale 256^2). Returns dict with orbits (deterministic order), W, D, T3,
    sizes; the caller asserts T3 == the machinery count."""
    mult = product_mult(w3_scaled, w2_scaled)
    keys = sorted(mult)
    orbits = []
    w_sum = 0
    for a in keys:
        neg2 = -2 * a
        if neg2 in mult:
            wgt = mult[a] * mult[a] * mult[neg2]
            w_sum += wgt
            orbits.append({
                "type": "two_equal",
                "canonical": [str(Fraction(a, PROD_UNIT)),
                              str(Fraction(a, PROD_UNIT)),
                              str(Fraction(neg2, PROD_UNIT))],
                "size": 3,
                "cells_weight": wgt,
                "contribution": 3 * wgt,
            })
    d_sum = 0
    for t in combinations(keys, 3):
        if t[0] + t[1] + t[2] == 0:
            wgt = mult[t[0]] * mult[t[1]] * mult[t[2]]
            d_sum += wgt
            orbits.append({
                "type": "all_distinct",
                "canonical": [str(Fraction(v, PROD_UNIT)) for v in t],
                "size": 6,
                "cells_weight": wgt,
                "contribution": 6 * wgt,
            })
    orbits.sort(key=lambda o: (o["canonical"], o["type"]))
    total = sum(o["contribution"] for o in orbits)
    sizes = sorted(o["size"] for o in orbits)
    return {
        "orbits": orbits,
        "W": w_sum,
        "D": d_sum,
        "T3_decomposed": total,
        "orbit_size_multiset": sizes,
        "n_products": len(mult),
        "products_all_distinct": all(v == 1 for v in mult.values()),
        "colliding_values": sorted(str(Fraction(v, PROD_UNIT))
                                   for v in mult if mult[v] > 1),
    }


# ------------------------------------------------------- draw validity ------

def observed_grid_facts(grid_strings):
    """The observed grid's own facts (the draw-validity pin's referents):
    per reduced denominator d the observed multiplicity mult[d], and M the
    grid's own max magnitude."""
    vals = [Fraction(s) for s in grid_strings]
    assert all(v != 0 for v in vals), "KILL: zero in observed grid"
    mult = {}
    for v in vals:
        mult[v.denominator] = mult.get(v.denominator, 0) + 1
    return vals, mult, max(abs(v) for v in vals)


def validate_draw(grid_strings, draw_scaled):
    """THE DRAW-VALIDITY PIN (Amendment 1 SHARPEN-3(c), verified at the
    source): a draw is λ216-valid iff, per denominator class d of the net's
    observed grids, exactly mult[d] DISTINCT values of form k/d with
    gcd(k,d)=1 and |value| <= M (the grid's own max magnitude). The scaled
    values are k*(256/d) with gcd(k,d)=1 by the reduced-form construction of
    the pinned class pools; membership in the class pool IS the form+magnitude
    check. Returns (ok, details)."""
    obs_vals, obs_mult, obs_M = observed_grid_facts(grid_strings)
    if len(draw_scaled) != len(obs_vals):
        return False, {"reason": "size", "observed": len(obs_vals),
                      "draw": len(draw_scaled)}
    draw_vals = [Fraction(s, SCALE) for s in draw_scaled]
    seen = {}
    for v in draw_vals:
        if abs(v) > obs_M:
            return False, {"reason": "magnitude", "value": str(v),
                           "M": str(obs_M)}
        d = v.denominator                     # reduced form ⇒ gcd(k,d)=1
        seen.setdefault(d, []).append(v)
    for d, vals in seen.items():
        if len(vals) != obs_mult.get(d, 0):
            return False, {"reason": "per_class_multiplicity", "d": d,
                           "draw_count": len(vals),
                           "observed_mult": obs_mult.get(d, 0)}
        if len(set(vals)) != len(vals):
            return False, {"reason": "per_class_distinctness", "d": d}
    for d, m in obs_mult.items():
        if d not in seen:
            return False, {"reason": "missing_class", "d": d, "mult": m}
    return True, {"per_class_multiplicity_match": True,
                  "values_distinct_per_class": True,
                  "reduced_form_gcd1": True,
                  "magnitude_within_M": True}


# ------------------------------------------------------- LEG-A (reproduction)

def run_conditional_census(mach, r204, observed, n_draws):
    """EXACTLY the pinned LEG-2 primary-null structure (ONE shared LCG seed
    20261122, canonical order, per net W2-then-w3, denominators ascending,
    draws 1..n_draws sequential), replicating the λ223 lane's own
    run_conditional_census semantics field-for-field (the byte-equality
    target: results-l223.json part2.per_net_conditional). Also retains the
    positive draws' raw values (for the LEG-C census + the size-6 datum)."""
    lcg = mach.LCG(SEED_PRIMARY)
    per_net = {}
    positive_draws = {}
    for net in observed:
        g = r204["fm"]["per_net"][net]
        w2_classes, _ = mach.build_classes(g["grid_W2"])
        w3_classes, _ = mach.build_classes(g["grid_w3"])
        vals = []
        ge_obs = 0
        ge_1 = 0
        pos_list = []
        for _ in range(n_draws):
            w2d, w3d = mach.null_draw_pair(lcg, w2_classes, w3_classes)
            t = mach.count_t3_dictionary_int(w3d, w2d)
            vals.append(t)
            if t >= observed[net]:
                ge_obs += 1
            if t >= 1:
                ge_1 += 1
                pos_list.append((list(w2d), list(w3d), t))
        s = sorted(vals)
        pos = [t for t in s if t > 0]
        n_pos = len(pos)
        assert n_pos > 0, f"KILL: {net} conditional denominator 0"
        cp95 = pos[math.ceil(0.95 * n_pos) - 1]
        cp99 = pos[math.ceil(0.99 * n_pos) - 1]
        ge_obs_pos = sum(1 for t in pos if t >= observed[net])
        per_net[net] = {
            "n_draws": n_draws,
            "obs_t3": observed[net],
            "median": s[math.ceil(0.5 * n_draws) - 1],
            "p95": s[math.ceil(0.95 * n_draws) - 1],
            "p99": s[math.ceil(0.99 * n_draws) - 1],
            "max": s[-1],
            "p_ge_obs": f"{ge_obs}/{n_draws}",
            "p_ge_1": f"{ge_1}/{n_draws}",
            "n_pos": n_pos,
            "cond_p95": cp95,
            "cond_p99": cp99,
            "cond_max": pos[-1],
            "p_ge_obs_given_pos": f"{ge_obs_pos}/{n_pos}",
            "positive_support": sorted(set(pos)),
        }
        positive_draws[net] = pos_list
    return per_net, positive_draws


PNC_FIELDS = ["n_draws", "obs_t3", "median", "p95", "p99", "max", "p_ge_obs",
              "p_ge_1", "n_pos", "cond_p95", "cond_p99", "cond_max",
              "p_ge_obs_given_pos", "positive_support"]


def reproduction_gate(my_stats, stored_stats):
    """The byte-gate vs results-l223.json part2.per_net_conditional: ALL 14
    fields on ALL 24 nets must be equal. Any divergence is a draw-sequence
    divergence → KILL."""
    diffs = []
    for net, stored in stored_stats.items():
        mine = my_stats[net]
        for k in PNC_FIELDS:
            if mine[k] != stored[k]:
                diffs.append((net, k, mine[k], stored[k]))
    return diffs


# ------------------------------------------------------- LEG-B (the search)

def pool_position(classes):
    """value -> class index for one grid's class pools."""
    pos = {}
    for ci, (_d, _m, vals) in enumerate(classes):
        for v in vals:
            pos[v] = ci
    return pos


def fill_remaining(lcg, classes, pos, chosen):
    """Complete a valid draw for one grid given pre-seeded scaled values
    (respecting per-class multiplicity + per-class distinctness); None if the
    pre-seed is infeasible."""
    used = {}
    for s in chosen:
        ci = pos.get(s)
        if ci is None:
            return None
        used.setdefault(ci, set()).add(s)
    out = list(chosen)
    for ci, (_d, mult, vals) in enumerate(classes):
        u = used.get(ci, set())
        if len(u) > mult:
            return None
        need = mult - len(u)
        if need == 0:
            continue
        avail = [v for v in vals if v not in u]
        if len(avail) < need:
            return None
        picked = set()
        while len(picked) < need:
            picked.add(avail[lcg.uniform_index(len(avail))])
        out.extend(sorted(picked))
    return out


def draw_grid_uniform(lcg, classes):
    """One full uniform valid draw for one grid (the pinned per-class
    without-replacement semantics, mirroring null_draw_pair's single-grid
    part)."""
    out = []
    for _d, mult, vals in classes:
        picked = set()
        while len(picked) < mult:
            picked.add(vals[lcg.uniform_index(len(vals))])
        out.extend(sorted(picked))
    return out


def odd_w_of(w3s, w2s):
    """The parity test: W odd ⟺ T3 ≡ 3 (mod 6)."""
    return two_equal_weight(product_mult(w3s, w2s)) % 2 == 1


def exhibit(net, g, w2_draw, w3_draw, mach, tally):
    """Validate + fully decompose one candidate draw; returns the registered
    per-net constructive block (or None if any check fails — a failed check on
    an EXHIBITED draw is a KILL, but validity is enforced upstream, so None is
    unreachable in practice; kept defensive)."""
    ok2, det2 = validate_draw(g["grid_W2"], w2_draw)
    ok3, det3 = validate_draw(g["grid_w3"], w3_draw)
    assert ok2 and ok3, f"KILL: exhibited draw invalid for {net}: {det2} {det3}"
    t_dict = mach.count_t3_dictionary_int(w3_draw, w2_draw)
    t_bf = mach.count_t3_bruteforce_fractions(
        [str(Fraction(v, SCALE)) for v in w3_draw],
        [str(Fraction(v, SCALE)) for v in w2_draw])
    assert t_dict == t_bf, f"KILL: {net} route disagreement {t_dict} {t_bf}"
    dec = decompose(w3_draw, w2_draw)
    assert dec["T3_decomposed"] == t_dict, \
        f"KILL: {net} decomposition {dec['T3_decomposed']} != machinery {t_dict}"
    assert t_dict % 6 == (3 * (dec["W"] % 2)) % 6, f"KILL: {net} parity pin"
    return {
        "odd_t3_status": "constructive-yes",
        "exhibited_draw": {
            "W2": [str(Fraction(v, SCALE)) for v in sorted(w2_draw)],
            "w3": [str(Fraction(v, SCALE)) for v in sorted(w3_draw)],
        },
        "draw_validity": {
            "W2": det2, "w3": det3,
            "pin": "Amendment 1 SHARPEN-3(c): per observed denominator class "
                   "d exactly mult[d] DISTINCT values k/d, gcd(k,d)=1, "
                   "|value| <= M — checked against the net's own observed "
                   "grids",
        },
        "T3": t_dict,
        "T3_mod_6": t_dict % 6,
        "routes_agree": True,
        "weighted_orbit_decomposition": dec["orbits"],
        "orbit_size_multiset": dec["orbit_size_multiset"],
        "n_products": dec["n_products"],
        "products_all_distinct": dec["products_all_distinct"],
        "colliding_values": dec["colliding_values"],
        "W_two_equal_weight": dec["W"],
        "D_distinct_weight": dec["D"],
        "search_tally": tally,
    }


def search_odd(net, idx, g, mach, budgets):
    """The per-net three-phase constructive search for a λ216-valid draw
    with ODD W (T3 ≡ 3 mod 6). Deterministic; declared budgets; early exit."""
    w2_classes, _ = mach.build_classes(g["grid_W2"])
    w3_classes, _ = mach.build_classes(g["grid_w3"])
    w2_pos = pool_position(w2_classes)
    all_w2 = sorted(w2_pos)
    nw3 = sum(m for _d, m, _v in w3_classes)

    # ---- phase 1: uniform valid draws (fresh declared stream) ----
    lcg = mach.LCG(seed_for(1, idx))
    t1 = 0
    for _ in range(budgets["n1"]):
        w2d = draw_grid_uniform(lcg, w2_classes)
        w3d = draw_grid_uniform(lcg, w3_classes)
        t1 += 1
        if odd_w_of(w3d, w2d):
            return exhibit(net, g, w2d, w3d, mach,
                           {"phase1_draws_tested": t1,
                            "phase1_success": True,
                            "phase2_candidates_tested": 0,
                            "phase3_candidates_tested": 0,
                            "phases_used": 1})

    # ---- phase 2: structured pair-class candidates ----
    # A W2 pair {u, -2u}: every w3 value c spawns an orbit at c*u with
    # -2*(c*u) = c*(-2u) present. For |w3| = 2 nets the two spawned orbits
    # both carry odd weight, so a parity-breaking collision is added: the
    # value w = c1*(-2u)/c2 (making mult(c1*(-2u)) = 2, realized by both
    # (c1, -2u) and (c2, w)) — the probe-instantiated algebra, derived from
    # the parity pin at the skeleton, never copied as a result.
    lcg = mach.LCG(seed_for(2, idx))
    t2 = 0
    while t2 < budgets["n2"]:
        w3d = draw_grid_uniform(lcg, w3_classes)
        u = all_w2[lcg.uniform_index(len(all_w2))]
        neg2u = -2 * u
        if neg2u not in w2_pos or neg2u == u:
            t2 += 1
            continue
        chosen = [u, neg2u]
        if nw3 == 2:
            c1, c2 = w3d[0], w3d[1]
            num = c1 * neg2u
            if num % c2 == 0:
                w = num // c2
                if w in w2_pos and w != u and w != neg2u:
                    chosen.append(w)
        w2d = fill_remaining(lcg, w2_classes, w2_pos, chosen)
        t2 += 1
        if w2d is None:
            continue
        if odd_w_of(w3d, w2d):
            return exhibit(net, g, w2d, w3d, mach,
                           {"phase1_draws_tested": t1,
                            "phase1_success": False,
                            "phase2_candidates_tested": t2,
                            "phase3_candidates_tested": 0,
                            "phases_used": 2})

    # ---- phase 3: two-pair structured candidates ----
    lcg = mach.LCG(seed_for(3, idx))
    t3 = 0
    while t3 < budgets["n3"]:
        w3d = draw_grid_uniform(lcg, w3_classes)
        chosen = []
        ok = True
        for _ in range(2):
            u = all_w2[lcg.uniform_index(len(all_w2))]
            neg2u = -2 * u
            if neg2u not in w2_pos or neg2u == u or u in chosen \
                    or neg2u in chosen:
                ok = False
                break
            chosen.extend([u, neg2u])
        t3 += 1
        if not ok:
            continue
        w2d = fill_remaining(lcg, w2_classes, w2_pos, chosen)
        if w2d is None:
            continue
        if odd_w_of(w3d, w2d):
            return exhibit(net, g, w2d, w3d, mach,
                           {"phase1_draws_tested": t1,
                            "phase1_success": False,
                            "phase2_candidates_tested": t2,
                            "phase2_success": False,
                            "phase3_candidates_tested": t3,
                            "phases_used": 3})
    return {
        "odd_t3_status": "unresolved-after-declared-budget",
        "search_tally": {"phase1_draws_tested": t1,
                         "phase1_success": False,
                         "phase2_candidates_tested": t2,
                         "phase2_success": False,
                         "phase3_candidates_tested": t3,
                         "phase3_success": False,
                         "phases_used": 3},
    }


def search_size6(net, idx, g, mach, census_first, budgets):
    """The SEPARATE size-6-orbit datum (never the (A) predicate): an
    exhibited valid draw whose decomposition contains an all-distinct orbit.
    Census-first (the LEG-A stream's positive draws — each a valid draw by the
    pinned construction), then the structured distinct-triple family
    {v, w, -v-w} in W2."""
    # (a) census-first: the first positive protocol draw containing a 6-orbit
    for w2d, w3d, t in census_first:
        dec = decompose(w3d, w2d)
        assert dec["T3_decomposed"] == t, f"KILL: {net} census decomposition"
        if 6 in dec["orbit_size_multiset"]:
            blk = exhibit(net, g, w2d, w3d, mach, {"source": "census_stream"})
            blk["size6_orbit_status"] = "constructive-yes"
            return blk
    # (b) the structured distinct-triple family
    w2_classes, _ = mach.build_classes(g["grid_W2"])
    w3_classes, _ = mach.build_classes(g["grid_w3"])
    w2_pos = pool_position(w2_classes)
    all_w2 = sorted(w2_pos)
    lcg = mach.LCG(seed_for(4, idx))
    t = 0
    while t < budgets["n4"]:
        w3d = draw_grid_uniform(lcg, w3_classes)
        v = all_w2[lcg.uniform_index(len(all_w2))]
        w = all_w2[lcg.uniform_index(len(all_w2))]
        s = -(v + w)
        if v == w or s == v or s == w or s not in w2_pos or s == 0:
            t += 1
            continue
        w2d = fill_remaining(lcg, w2_classes, w2_pos, [v, w, s])
        t += 1
        if w2d is None:
            continue
        dec = decompose(w3d, w2d)
        if 6 in dec["orbit_size_multiset"] and dec["T3_decomposed"] > 0:
            blk = exhibit(net, g, w2d, w3d, mach,
                          {"source": "structured_distinct_triple_family",
                           "candidates_tested": t})
            blk["size6_orbit_status"] = "constructive-yes"
            return blk
    return {"size6_orbit_status": "unresolved-after-declared-budget",
            "search_tally": {"source": "census_then_structured",
                             "candidates_tested": t}}


# ------------------------------------------------------- the stage ----------

def stage_run(outdir, smoke=False):
    t0 = time.process_time()
    w0 = time.time()
    mach = load_machinery()
    r204, r216, r223 = load_substrates()
    canonical = list(r204["fm"]["per_net"].keys())
    assert len(canonical) == 24, "KILL: cohort size"
    observed = {net: r216["leg1"]["t3_table_reproduced"][net]
                for net in canonical}
    budgets = {"n1": 400 if smoke else N1_RANDOM,
               "n2": 2000 if smoke else N2_PAIR,
               "n3": 1000 if smoke else N3_TWOPAIR,
               "n4": 1000 if smoke else N4_SIZE6}

    # ---- LEG-A: the FULL 24-net reproduction chain (production path even in
    # smoke — a sub-run would diverge by construction; the register's
    # "never a sub-run" pin) ----
    ta = time.process_time()
    my_stats, positive_draws = run_conditional_census(
        mach, r204, observed, D_PRIMARY)
    leg_a_cpu = time.process_time() - ta
    diffs = reproduction_gate(my_stats, r223["part2"]["per_net_conditional"])
    assert not diffs, f"KILL: reproduction chain divergence {diffs[:5]}"

    # ---- LEG-B: the per-net constructive odd-T3 search ----
    tb = time.process_time()
    per_net_constructive = {}
    for idx, net in enumerate(canonical):
        g = r204["fm"]["per_net"][net]
        per_net_constructive[net] = search_odd(net, idx, g, mach, budgets)
    leg_b_cpu = time.process_time() - tb

    # ---- LEG-C: the per-draw orbit-composition census (CORROBORATION ONLY)
    # + the separate size-3/size-6 datums ----
    tc = time.process_time()
    census = {}
    size_datum = {}
    nets_census = canonical[:2] if smoke else canonical
    for idx, net in enumerate(canonical):
        g = r204["fm"]["per_net"][net]
        odd_block = per_net_constructive[net]
        # the separate size-3 datum: any odd-W draw NECESSARILY contains a
        # size-3 orbit with odd weight (asserted when constructive)
        if odd_block["odd_t3_status"] == "constructive-yes":
            assert 3 in odd_block["orbit_size_multiset"], \
                f"KILL: {net} odd-W draw without a size-3 orbit"
            size3 = True
        else:
            size3 = None
        if net in nets_census:
            n_odd = 0
            n_pos_even = 0
            n_zero = 0
            odd_support = set()
            min_odd = None
            max_odd = None
            ms_tally = {}
            divisibility_counterexamples = []
            census_first = []
            for w2d, w3d, t in positive_draws[net]:
                if t % 3 != 0:
                    divisibility_counterexamples.append((net, t))
                if t == 0:
                    n_zero += 1
                    continue
                n_pos_even += 1
                if t % 6 == 3:
                    n_odd += 1
                    odd_support.add(t)
                    min_odd = t if min_odd is None else min(min_odd, t)
                    max_odd = t if max_odd is None else max(max_odd, t)
                dec = decompose(w3d, w2d)
                assert dec["T3_decomposed"] == t, \
                    f"KILL: {net} census decomposition {dec['T3_decomposed']} != {t}"
                key = tuple(dec["orbit_size_multiset"])
                ms_tally[key] = ms_tally.get(key, 0) + 1
                if 6 in key and len(census_first) == 0:
                    census_first.append((w2d, w3d, t))
            assert not divisibility_counterexamples, \
                f"KILL: λ223 lemma counterexample {divisibility_counterexamples[:3]}"
            census[net] = {
                "role": "CORROBORATION ONLY — the sampled supports NEVER "
                        "ground the law (the register's rider verbatim); "
                        "every feasibility claim rests on the constructive "
                        "exhibits, never on this census",
                "n_draws": D_PRIMARY,
                "n_zero": n_zero,
                "n_positive": n_pos_even,
                "n_odd_mod6_draws": n_odd,
                "odd_support_observed": sorted(odd_support),
                "min_odd_T3_observed": min_odd,
                "max_odd_T3_observed": max_odd,
                "orbit_multiset_tally_positive_draws": {
                    ",".join(str(x) for x in k): v
                    for k, v in sorted(ms_tally.items())},
            }
            sd = search_size6(net, idx, g, mach, census_first, budgets)
        else:
            sd = {"size6_orbit_status": "not-computed-in-smoke"}
        sd["size3_orbit_in_odd_draw"] = size3
        sd["size3_size6_note"] = (
            "SEPARATE datum, never the (A) predicate (Amendment 1 "
            "SHARPEN-3(a): bar (A) is 'no λ216-valid draw with odd T3', "
            "never 'no size-3-orbit feasible' — a size-3 orbit contributes "
            "3 ordered triples; two of them give 6)")
        size_datum[net] = sd
    leg_c_cpu = time.process_time() - tc

    # ---- the verdict (the frozen (A)/(B)/(M) bars) ----
    n_yes = sum(1 for net in canonical
                if per_net_constructive[net]["odd_t3_status"]
                == "constructive-yes")
    unresolved = [net for net in canonical
                  if per_net_constructive[net]["odd_t3_status"]
                  != "constructive-yes"]
    if n_yes == 24:
        verdict = "(B) HOMOGENEOUS"
        verdict_text = ("ALL 24 nets have CONSTRUCTIVE valid odd-T3 draws "
                        "→ the lemma stays global-only; the observed support "
                        "differences are rate effects, not structure.")
    else:
        verdict = "(M) EXPLICIT-OPEN MIDDLE"
        verdict_text = ("otherwise → the per-net status table "
                        "(constructive-yes / unresolved) with the open "
                        "middle declared. The (A) STRUCTURED bar was NOT "
                        "fired: no net is PROVEN 6ℤ-latticed (no exhaustive "
                        "enumeration — the ~10^20 space is intractable at "
                        "this ceiling — and no invariant argument in hand; "
                        "declared at the skeleton §3).")

    results = {
        "lane": "lambda235/unit 251 — W19-C PER-NET NULL ORBIT-COMPOSITION",
        "mode": "smoke235" if smoke else "run235",
        "sha_pins": {
            "l216_t3_significance.py (the machinery pin)": MACHINERY_SHA,
            "results-l204.json": SHA_RESULTS_L204,
            "results-l216.json": SHA_RESULTS_L216,
            "results-l223.json (the reproduction target)": SHA_RESULTS_L223,
        },
        "frozen_null_verbatim": r216["frozen_null"]["definition"],
        "draw_validity_pin":
            "Amendment 1 SHARPEN-3(c), verified at the source: a draw is "
            "λ216-valid iff per denominator class d of the net's observed "
            "grids, exactly mult[d] DISTINCT values of form k/d with "
            "gcd(k,d)=1 and |value| <= M (the net's own max magnitude) — "
            "the per-class without-replacement semantics of the pinned "
            "null_draw_pair construction",
        "parity_pin":
            "stated at the skeleton §1 BEFORE the run: T3 = 3·W + 6·D with "
            "W = Σ_a mult(a)²·mult(−2a) (two-equal orbits (a,a,−2a), the "
            "SHARPEN-3(b) product-collision weights: a value-orbit realized "
            "by w cells contributes its ordered-triple count with weight w) "
            "and D = Σ over all-distinct zero-sum value-triples; the "
            "all-equal orbit excluded (3a=0 forces a=0); T3 ≡ 3 (mod 6) ⟺ "
            "W odd ⟺ an odd number of product values a with both mult(a) "
            "and mult(−2a) odd",
        "reproduction_chain": {
            "stored_record": "results-l223.json part2.per_net_conditional",
            "protocol": "the FULL 24-net canonical protocol ONLY — ONE shared "
                        "LCG (seed 20261122), the λ204 record's own "
                        "canonical order, 10,000 draws/net — never a sub-run",
            "n_nets_compared": 24,
            "fields_compared": PNC_FIELDS,
            "byte_match_all_nets": not diffs,
            "divergences": diffs,
        },
        "per_net_constructive": per_net_constructive,
        "separate_orbit_size_datum": size_datum,
        "corroborative_census": census,
        "scope_label":
            "SCOPED READOUT (declared at the skeleton §2, the scope-label "
            "rule): the FULL per-net achievable-T3-set characterization is "
            "NOT computed at this ceiling (the valid-draw space is ~10^20 "
            "per net — exhaustive enumeration intractable, declared); the "
            "registered orbit-sum feasibility readout is scoped to the "
            "pinned constructive questions (odd-T3 achievability per net + "
            "the separate size-3/size-6 orbit datums + the achieved "
            "orbit-size multisets per exhibited draw — constructive lower "
            "bounds on the realizable sets, never claimed exhaustive)",
        "verdict": verdict,
        "verdict_text": verdict_text,
        "n_constructive_yes": n_yes,
        "unresolved_nets": unresolved,
        "verdict_rule":
            "the frozen (A)/(B)/(M) bars (Amendment 1 SHARPEN-3(d), the "
            "λ216 explicit-open-middle idiom, exhaustive): (A) STRUCTURED — "
            "some net PROVEN 6ℤ-latticed (proof route declared; none in "
            "hand — never fired); (B) HOMOGENEOUS — ALL 24 nets "
            "CONSTRUCTIVE valid odd-T3 draws; (M) EXPLICIT-OPEN MIDDLE — "
            "otherwise, the per-net status table with the open middle "
            "declared. NO OTHER VERDICT",
        "riders": [
            "λ187 (AT THIS SAMPLE — the frozen 24-net λ204 cohort, this "
            "null construction, this machinery)",
            "THE INSURANCE FRAMING (binding): this surface SHARPENS λ223, "
            "never flips it",
            "the null-side-arithmetic-only rider (the λ223 rider verbatim): "
            "the one-seed calibration agenda untouched — nothing here is a "
            "trained-cohort calibration",
            "POOLING BAN (per-net searches, per-net censuses, never a "
            "pooled statement)",
            "the sampled supports NEVER ground the law (the register's rider "
            "verbatim) — every feasibility claim rests on constructive "
            "exhibits only",
        ],
        "kill": [],
    }
    cpu = time.process_time() - t0
    cost = {
        "stage": "smoke235" if smoke else "run235",
        "process_cpu_s": cpu,
        "wall_time_s": time.time() - w0,
        "utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "niceness": read_niceness(),
        "python": sys.version.split()[0],
        "ceiling_cpu_s": CEILING_CPU_S,
        "ceiling_fraction": cpu / CEILING_CPU_S,
        "leg_a_cpu_s": leg_a_cpu,
        "leg_b_cpu_s": leg_b_cpu,
        "leg_c_cpu_s": leg_c_cpu,
        "maxrss_kb": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "draws_per_net": D_PRIMARY,
        "search_budgets": budgets,
    }
    return results, cost


# ------------------------------------------------------- the battery -------

def smoke_battery(mach):
    """The PRODUCTION-PATH BATTERY (skeleton §0a; the standing binding rule):
    negative controls that must fire RED + the production census/search/
    write paths END-TO-END. Temp only; never committed; charged honestly."""
    t0 = time.process_time()
    w0 = time.time()
    checks = []
    # (i) machinery-sha RED control: a perturbed pin must trip the assert.
    tripped = False
    try:
        bad = MACHINERY_SHA[:-1] + ("0" if MACHINERY_SHA[-1] != "0" else "1")
        assert bad == MACHINERY_SHA, "expected trip"
    except AssertionError:
        tripped = True
    checks.append(("negative-control-machinery-sha-red", tripped))
    # (ii) reproduction-gate RED control (production call path): a perturbed
    # per-net block must trip the gate at exactly the targeted leaf.
    with open(RESULTS_L223) as f:
        r223 = json.load(f)
    stored = r223["part2"]["per_net_conditional"]["fold-a0-s0"]
    perturbed = {n: dict(v) for n, v in
                 r223["part2"]["per_net_conditional"].items()}
    perturbed["fold-a0-s0"]["cond_p95"] = stored["cond_p95"] + 3
    mine = {n: dict(v) for n, v in
            r223["part2"]["per_net_conditional"].items()}
    d = reproduction_gate(mine, perturbed)
    checks.append(("negative-control-reproduction-gate-red",
                  d == [("fold-a0-s0", "cond_p95",
                         stored["cond_p95"], stored["cond_p95"] + 3)]))
    # (iii) draw-validity RED controls (the pin's own checker, production
    # path): three invalid draws must be rejected for exactly the declared
    # reason.
    g = json.load(open(RESULTS_L204))["fm"]["per_net"]["bump-a1-s1"]
    okb, _ = validate_draw(g["grid_W2"], [256, 3, -1, 53, -6, 32])
    checks.append(("validity-green-control-valid-draw", okb))
    ok, det = validate_draw(g["grid_W2"], [256, 3, 3, 53, -6, 32])
    checks.append(("negative-control-validity-distinctness-red",
                  (not ok) and det["reason"] == "per_class_distinctness"))
    ok, det = validate_draw(g["grid_W2"], [3, -1, 53, -6, 32])
    checks.append(("negative-control-validity-size-red",
                  (not ok) and det["reason"] == "size"))
    ok, det = validate_draw(g["grid_W2"], [256, 3, -1, 53, -6, 20000])
    checks.append(("negative-control-validity-magnitude-red",
                  (not ok) and det["reason"] == "magnitude"))
    # size-correct (6) but class counts shifted: the d=1 entry replaced by a
    # fourth d=256 value (-53, odd k, |k/256| <= M) => d=256 carries 4 draws
    # against the observed multiplicity 3 — trips per_class_multiplicity
    # (NOT the size gate, which the size control already covers).
    ok, det = validate_draw(g["grid_W2"], [-53, 3, -1, 53, -6, 32])
    checks.append(("negative-control-validity-class-count-red",
                  (not ok) and det["reason"] == "per_class_multiplicity"
                  and det.get("d") == 256 and det.get("draw_count") == 4))
    # (iv) the known-answer decomposition (hand-derived at the skeleton §1,
    # the lane's OWN example — never the probe's draw): w3 = {1, 2, 6},
    # W2 = {1, −2, 5, 7, 9, 11} (exact integers): products distinct;
    # two-equal orbits at a ∈ {1, 2, 6} (weights 1) → W = 3; distinct
    # zero-sum triples {−12,−2,14}, {−12,1,11}, {−12,2,10}, {−12,5,7},
    # {−4,−2,6} → D = 5; T3 = 3·3 + 6·5 = 39; orbit multiset [3,3,3,6,6,6,6,6].
    w3s = [1 * SCALE, 2 * SCALE, 6 * SCALE]
    w2s = [1 * SCALE, -2 * SCALE, 5 * SCALE, 7 * SCALE, 9 * SCALE,
           11 * SCALE]
    t_dict = mach.count_t3_dictionary_int(w3s, w2s)
    dec = decompose(w3s, w2s)
    t_bf = mach.count_t3_bruteforce_fractions(
        [str(Fraction(v, SCALE)) for v in w3s],
        [str(Fraction(v, SCALE)) for v in w2s])
    checks.append(("known-answer-T3-39",
                  t_dict == 39 and dec["T3_decomposed"] == 39 and t_bf == 39))
    checks.append(("known-answer-W-3-odd", dec["W"] == 3 and dec["W"] % 2 == 1))
    checks.append(("known-answer-D-5", dec["D"] == 5))
    checks.append(("known-answer-orbit-multiset",
                  dec["orbit_size_multiset"] == [3, 3, 3, 6, 6, 6, 6, 6]))
    # (v) the parity pin cross-check: W parity ⟺ T3 mod 6 over a batch of
    # randomized synthetic draws (the two independent routes must agree).
    rng = mach.LCG(235235999)
    agree = True
    for _ in range(300):
        w3r = [rng.uniform_index(15) - 7 or 1 for _ in range(3)]
        w2r = [rng.uniform_index(15) - 7 or 2 for _ in range(6)]
        if len(set(w3r)) != 3 or len(set(w2r)) != 6 or 0 in w3r + w2r:
            continue
        t = mach.count_t3_dictionary_int(w3r, w2r)
        W = two_equal_weight(product_mult(w3r, w2r))
        if t % 6 != (3 * (W % 2)) % 6:
            agree = False
            break
    checks.append(("parity-pin-vs-machinery-crosscheck-300", agree))
    # (vi) decomposition RED control: dropping one orbit must fail the
    # sum-check (the weights-extension falsifier).
    bad_dec = dec["orbits"][:-1]
    checks.append(("negative-control-decomposition-sum-red",
                  sum(o["contribution"] for o in bad_dec) != 39))
    # (vii) the production stage END-TO-END at smoke budgets (the FULL
    # LEG-A reproduction included — a sub-run would diverge by construction),
    # written through the production writer, read back, JSON-normalized.
    outdir = tempfile.mkdtemp(prefix="l235-smoke-", dir=tempfile.gettempdir())
    r1, c1 = stage_run(outdir, smoke=True)
    path = os.path.join(outdir, "results-l235.json")
    write_json_atomic(path, r1)
    back = json.load(open(path))
    checks.append(("production-write-end-to-end",
                  back == json.loads(json.dumps(r1))))
    # (viii) production determinism: a second full smoke stage must produce a
    # BYTE-IDENTICAL results record.
    r2, _ = stage_run(outdir, smoke=True)
    checks.append(("production-determinism", r1 == r2))
    # (ix) the exhibit-path block shape: the constructive block carries every
    # declared field on at least one constructive-yes net (or, at smoke
    # budgets, the unresolved status carries the honest tally).
    shape_ok = True
    for net, blk in r1["per_net_constructive"].items():
        if blk["odd_t3_status"] == "constructive-yes":
            for f in ("exhibited_draw", "draw_validity", "T3", "T3_mod_6",
                      "weighted_orbit_decomposition", "orbit_size_multiset",
                      "W_two_equal_weight", "D_distinct_weight",
                      "search_tally"):
                if f not in blk:
                    shape_ok = False
        if blk["odd_t3_status"] == "constructive-yes" and blk["T3"] % 6 != 3:
            shape_ok = False
    checks.append(("exhibit-block-shape", shape_ok))
    ok = all(v for _, v in checks)
    cost = {
        "stage": "smoke235",
        "process_cpu_s": time.process_time() - t0,
        "wall_time_s": time.time() - w0,
        "utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "niceness": read_niceness(),
        "python": sys.version.split()[0],
    }
    return {"smoke_checks": checks, "smoke_ok": ok}, cost


# ------------------------------------------------------- the modes ----------

def mode_smoke():
    mach = load_machinery()
    results, cost = smoke_battery(mach)
    print("SMOKE235 VERDICT:", "ALL GREEN" if results["smoke_ok"] else "RED")
    for name, v in results["smoke_checks"]:
        print(" ", name, v)
    print(json.dumps(cost, indent=1))
    return 0 if results["smoke_ok"] else 1


def mode_run(outdir):
    results, cost = stage_run(outdir)
    write_json_atomic(os.path.join(outdir, "results-l235.json"), results)
    write_json_atomic(os.path.join(outdir, "l235-cost.json"), cost)
    print("LEG235 VERDICT:", results["verdict"])
    print("reproduction chain byte-match all nets:",
          results["reproduction_chain"]["byte_match_all_nets"])
    for net, blk in results["per_net_constructive"].items():
        t3 = blk.get("T3")
        tally = blk["search_tally"]
        print(f"  {net:12s} {blk['odd_t3_status']:34s}",
              f"T3={t3}" if t3 is not None else "",
              "phases_used", tally.get("phases_used"),
              "p1", tally.get("phase1_draws_tested"),
              "p2", tally.get("phase2_candidates_tested"),
              "p3", tally.get("phase3_candidates_tested"))
    print("process CPU s:", cost["process_cpu_s"], "of ceiling",
          CEILING_CPU_S)
    return 0 if not results["kill"] else 1


def mode_wrapper():
    """The machine wrapper (skeleton §0a). Snapshot shas (executor + results
    + cost) -> isolated system-temp sandbox -> the UNMODIFIED executor re-run
    with the rerun subprocess SINGLE-niced (never double-niced — the macOS
    EPERM class) -> byte-compare results-l235.json -> structural compare
    l235-cost.json (timing-class keys ONLY) -> re-hash the registered records
    -> l235-wrapper.json; verdict DECLARED never silent."""
    t0 = time.process_time()
    reg_results = os.path.join(HERE, "results-l235.json")
    reg_cost = os.path.join(HERE, "l235-cost.json")
    executor = os.path.abspath(__file__)
    sha_exec = sha256_file(executor)
    sha_reg_results = sha256_file(reg_results)
    sha_reg_cost = sha256_file(reg_cost)
    sandbox = tempfile.mkdtemp(prefix="l235-wrapper-rerun-",
                               dir=tempfile.gettempdir())
    # SINGLE-niced rerun subprocess: the wrapper parent is NOT niced; exactly
    # one nice prefix (the standing process rule).
    proc = subprocess.run(
        ["nice", "-n", "19", sys.executable, executor,
         "--mode", "run235", "--outdir", sandbox],
        cwd=HERE, capture_output=True, text=True)
    assert proc.returncode == 0, "WRAPPER KILL: rerun returncode " \
        + str(proc.returncode) + " stderr: " + proc.stderr[-2000:]
    rr_results = os.path.join(sandbox, "results-l235.json")
    rr_cost = os.path.join(sandbox, "l235-cost.json")
    assert os.path.exists(rr_results) and os.path.exists(rr_cost), \
        "WRAPPER KILL: rerun outputs missing"
    sha_rr_results = sha256_file(rr_results)
    sha_rr_cost = sha256_file(rr_cost)
    with open(reg_results, "rb") as f:
        b_reg = f.read()
    with open(rr_results, "rb") as f:
        b_rr = f.read()
    results_byte_identical = (b_reg == b_rr)
    n_diverging_keys = 0 if results_byte_identical else -1
    with open(reg_cost) as f:
        c_reg = json.load(f)
    with open(rr_cost) as f:
        c_rr = json.load(f)
    TIMING_KEYS = {"process_cpu_s", "wall_time_s", "utc", "maxrss_kb",
                   "niceness", "ceiling_fraction", "leg_a_cpu_s",
                   "leg_b_cpu_s", "leg_c_cpu_s"}
    diffs = []

    def structural(a, b, path):
        if isinstance(a, dict) and isinstance(b, dict):
            for k in sorted(set(a) | set(b)):
                if k in TIMING_KEYS:
                    continue
                if k not in a or k not in b:
                    diffs.append(path + "/" + k)
                else:
                    structural(a[k], b[k], path + "/" + k)
        elif isinstance(a, list) and isinstance(b, list):
            if len(a) != len(b):
                diffs.append(path + "/len")
            else:
                for i, (x, y) in enumerate(zip(a, b)):
                    structural(x, y, path + "/" + str(i))
        elif a != b:
            diffs.append(path)

    structural(c_reg, c_rr, "")
    sha_reg_results_2 = sha256_file(reg_results)
    sha_reg_cost_2 = sha256_file(reg_cost)
    restored = (sha_reg_results == sha_reg_results_2
                and sha_reg_cost == sha_reg_cost_2)
    verdict_pass = (results_byte_identical and not diffs and restored)
    out = {
        "lane": "lambda235/unit 251 — W19-C PER-NET NULL ORBIT-COMPOSITION "
                "wrapper",
        "protocol": "snapshot shas (executor + results + cost) -> isolated "
                    "system-temp sandbox -> the UNMODIFIED executor re-run, "
                    "the rerun subprocess SINGLE-niced (never double-niced — "
                    "the macOS EPERM class; the wrapper parent NOT niced) -> "
                    "byte-compare results-l235.json (byte-identity expected: "
                    "the results schema is timing-free BY DESIGN) -> "
                    "structural compare l235-cost.json (divergences allowed "
                    "ONLY on the declared timing-class keys) -> re-hash the "
                    "registered records -> verdict declared never silent",
        "snapshot_shas": {"executor": sha_exec,
                           "results-l235.json": sha_reg_results,
                           "l235-cost.json": sha_reg_cost},
        "rerun_shas": {"results-l235.json": sha_rr_results,
                       "l235-cost.json": sha_rr_cost},
        "results_byte_identical": results_byte_identical,
        "n_diverging_keys_on_results": n_diverging_keys,
        "cost_ledger_structural_diffs": diffs,
        "cost_ledger_timing_keys_excluded": sorted(TIMING_KEYS),
        "registered_records_rehashed_byte_unchanged": restored,
        "rerun_dir": sandbox,
        "rerun_process_cpu_s": c_rr.get("process_cpu_s"),
        "rerun_niceness": c_rr.get("niceness"),
        "wrapper_parent_cpu_s": time.process_time() - t0,
        "cost_isolation": "the rerun's cost entries landed in the ISOLATED "
                          "sandbox's own l235-cost.json, never the registered "
                          "ledger; the sandbox is removed after the "
                          "comparison — nothing untracked added to the repo",
        "verdict": "PASS" if verdict_pass else "FAIL",
        "first_invocation_note": "first invocation of this wrapper; a FAIL "
                                 "on a timing-class leaf would be corrected "
                                 "by a DATED wrapper addition never touching "
                                 "the registered record, the FAIL record "
                                 "preserved (the λ194/λ223 precedent)",
    }
    write_json_atomic(os.path.join(HERE, "l235-wrapper.json"), out)
    import shutil
    shutil.rmtree(sandbox, ignore_errors=True)
    print("WRAPPER235 VERDICT:", out["verdict"])
    if not results_byte_identical:
        print("  results bytes DIFFER")
    if diffs:
        print("  cost structural diffs:", diffs[:10])
    print("  registered re-hashed byte-unchanged:", restored)
    print("  rerun niceness (getpriority route):", out["rerun_niceness"])
    return 0 if verdict_pass else 1


def main(argv):
    mode = "run235"
    outdir = None
    i = 1
    while i < len(argv):
        if argv[i] == "--mode":
            mode = argv[i + 1]
            i += 2
        elif argv[i] == "--outdir":
            outdir = argv[i + 1]
            i += 2
        else:
            i += 1
    if outdir is None:
        outdir = os.environ.get("L235_OUTDIR", HERE)
    os.makedirs(outdir, exist_ok=True)
    if mode == "smoke235":
        return mode_smoke()
    if mode == "run235":
        return mode_run(outdir)
    if mode == "wrapper235":
        return mode_wrapper()
    print("unknown mode", mode)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
