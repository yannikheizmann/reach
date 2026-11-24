#!/usr/bin/env python3
# λ227 (unit 243) — W18-A ONE-SEED PLACEMENT CALIBRATION executor.
# Frozen at the skeleton 12beaed (audits/lambda227-placement-calibration/skeleton.md)
# BEFORE this implementation. A FULL REGISTRATION — BOTH LEGS DECIDED BY THE
# FROZEN RECORD (the register's DATED AMENDMENT 1 restructure; the λ212/λ219
# idiom extended to the whole surface, STATED ON THE SURFACE never hidden).
# Modes:
#   smoke227  — the PRODUCTION-PATH BATTERY (pre-registration compute; negative
#               controls + the production census/write paths END-TO-END; system
#               temp only, never committed, charged honestly as bring-up).
#   run227    — THE REGISTERED STAGE (one process, nice 19): the A6 orbit-
#               multiset reproduction (fresh implementation from the λ204
#               grids, byte-equal vs results-l223.json part1.orbit_census) +
#               both p_F re-derived exact (the primary leg, decided) + both
#               q_F computed EXACTLY from the λ223 registered rates (the
#               robustness leg, decided) + the FULL-24-net canonical machinery
#               re-run as the reproduction check (rates byte-equal vs λ223 and
#               λ216; ANY divergence KILL — NEVER a sub-run). results-l227.json
#               (ATOMIC, TIMING-FREE: ints/strings/bools only) + l227-cost.json.
#   wrapper227 — the machine wrapper (skeleton §6): snapshot shas -> isolated
#               mktemp -d sandbox -> the rerun subprocess SINGLE-niced (the
#               wrapper parent itself NOT niced — never double-niced, the
#               macOS EPERM class, the λ223 lesson) -> byte-compare ->
#               structural compare (the COMPLETE measurement-class timing-key
#               set) -> re-hash the registered records -> l227-wrapper.json;
#               verdict DECLARED never silent.
#
# The POOLING BAN (binding): per-family statistics only, never across families.
# The orbit unit binds (the exchangeability model is NEVER shopped mid-run).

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
from itertools import permutations

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))  # .../research (audits/<lane>/)
assert os.path.isdir(os.path.join(REPO, "audits")), "KILL: repo root not found"
L216_DIR = os.path.join(REPO, "audits", "lambda216-t3-significance")
L216_MACHINERY = os.path.join(L216_DIR, "l216_t3_significance.py")
RESULTS_L216 = os.path.join(L216_DIR, "results-l216.json")
L204_DIR = os.path.join(REPO, "audits", "lambda204-cancellation-census")
RESULTS_L204 = os.path.join(L204_DIR, "results-l204.json")
L223_DIR = os.path.join(REPO, "audits", "lambda223-null-arithmetic")
RESULTS_L223 = os.path.join(L223_DIR, "results-l223.json")

# The S2 machinery pin (skeleton §1; re-verified at freeze; asserted at load):
MACHINERY_SHA = "cf54003a84e36cb13c145b52b5e98f7454d4b8c53ba5c5295e7afb8a05bb46db"
# Substrate pins (skeleton §1):
SHA_RESULTS_L204 = "de8ef3144d77ca6da89b5b55212f877ee9b178dbb729bb04d3bffe5760cea02d"
SHA_RESULTS_L216 = "430238b7423d22aa8d72d04887269dbbc10a767eaeddfb18aa27691981efafe6"
SHA_RESULTS_L223 = "77fd9249964f7df71e309dfb24a4fbed126948da1762bab44183f162e9f9fe77"

SEED_PRIMARY = 20261122
D_PRIMARY = 10000
CEILING_CPU_S = 120.0  # <= 2 CPU-min, frozen at the firing prompt
BAR = Fraction(1, 20)

HIT_NETS = ("fold-a0-s0", "xor4-a0-s1")
FAMILIES = ("fold-a0", "xor4-a0")  # the hit families; members <fam>-s0/s1/s2
N_SEEDS = 3

DEFENSE_VERBATIM = (
    "the registered S3 lemma makes the orbit the closed arithmetic unit — "
    "the orderings within an orbit are mechanically co-determined; an "
    "ordered-triple granularity would overstate independence by construction.")

VERDICT_B = (
    "the one-seed concentration is NOT placement-surprising at orbit "
    "granularity: the xor4-side pattern is single-orbit vacuity (a 1-orbit "
    "family necessarily concentrates — zero concentration evidence); the "
    "fold-side placement is chance-level at this sample; LEG-1's surviving "
    "surprise deflates to placement chance.")

VERDICT_A = (
    "the one-seed concentration is placement-surprising beyond "
    "seed-exchangeability at orbit granularity; LEG-1's surprise is "
    "calibrated and stands.")

VERDICT_ROBUST_AGREE = (
    "the exchangeability reading is robust: the grid-null concentration rate "
    "agrees the pattern is not seed-rare.")

CLOSURE_NOTE = (
    "on this surface's landing, the one-seed-law agenda's PLACEMENT layer "
    "closes; the remaining layer (the precondition-seed-residual question — "
    "why only one seed per family carries the arithmetic preconditions) "
    "stays gated on training-dynamics surfaces (exp-045-adjacent), never a "
    "census.")


def read_niceness():
    """The cost-ledger niceness leaf. os.nice(0) reads the current niceness
    without change, but macOS rejects the nice() syscall with EPERM when the
    process niceness is above its base; fall back to libc.getpriority, which
    READS and cannot fail (the λ223 invocation-1/2 lesson)."""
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


def canonical_json(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"))


def load_machinery():
    """The S2 pin: sha-assert FIRST, then import the pinned module."""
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


# ------------------------------------------------- the A6 orbit census ------

def orbit_census_per_net(grid_w3, grid_w2):
    """The S3-orbit census of ONE net's observed grid pair (exact Fractions,
    FRESH implementation — never imported): enumerate every zero-sum ordered
    product-VALUE triple (all products nonzero — the dictionary route's own
    exclusion), group under the S3 action, and return the orbit decomposition.
    Same math as the λ223 registered census; byte-compared against the
    registered record by the caller (any divergence KILL)."""
    w3 = [Fraction(s) for s in grid_w3]
    w2 = [Fraction(s) for s in grid_w2]
    assert all(v != 0 for v in w3 + w2), "KILL: zero in grid (lemma premise)"
    mult = {}
    for c in w3:
        for u in w2:
            p = c * u
            assert p != 0, "KILL: zero product (lemma premise)"
            mult[p] = mult.get(p, 0) + 1
    keys = sorted(mult)
    triples = []
    for p0 in keys:
        for p1 in keys:
            s = p0 + p1
            if s == 0:
                continue  # p2 would be 0 — excluded (all products nonzero)
            p2 = -s
            if p2 in mult:
                triples.append((p0, p1, p2, mult[p0] * mult[p1] * mult[p2]))
    perms = list(permutations(range(3)))
    seen = set()
    orbits = []
    for t in triples:
        base = t[:3]
        if base in seen:
            continue
        orb = set()
        for prm in perms:
            orb.add(tuple(base[prm[i]] for i in range(3)))
        seen |= orb
        w = t[3]
        orbits.append({
            "size": len(orb),
            "weight_per_member": w,
            "contribution": len(orb) * w,
            "canonical": [str(x) for x in sorted(base)],
        })
    total = sum(o["contribution"] for o in orbits)
    sizes = sorted(o["size"] for o in orbits)
    return {
        "n_products": len(mult),
        "products_all_distinct": all(v == 1 for v in mult.values()),
        "n_zero_sum_ordered_value_triples": len(triples),
        "orbits": orbits,
        "orbit_size_multiset": sizes,
        "weighted_total": total,
    }


def byte_compare_block(mine, stored):
    """Byte-equal BOTH ways (skeleton §3.1): canonical-JSON serialization
    equality AND deep parsed equality. Returns (ok, my_sha, stored_sha)."""
    my_s = hashlib.sha256(canonical_json(mine).encode()).hexdigest()
    st_s = hashlib.sha256(canonical_json(stored).encode()).hexdigest()
    deep = (mine == stored)
    return (my_s == st_s and deep), my_s, st_s


# ------------------------------------------------- the canonical re-run ----

CENSUS_FIELDS = ("n_draws", "obs_t3", "median", "p95", "p99", "max",
                 "p_ge_obs", "p_ge_1", "n_pos", "cond_p95", "cond_p99",
                 "cond_max", "p_ge_obs_given_pos", "positive_support")

L216_GATE_FIELDS = ("n_draws", "obs_t3", "median", "p95", "p99", "max",
                    "p_ge_obs", "p_ge_1")


def census_re_run(mach, r204, canonical, observed, n_draws):
    """The FULL 24-net canonical protocol (skeleton §1.6): EXACTLY the λ223
    run_conditional_census / λ216 run_nulls loop — ONE shared LCG (seed
    20261122), the record's own canonical order, W2-then-w3 per net,
    denominators ascending, draws 1..n_draws sequential. NEVER a sub-run
    (the non-convergence KILL clause)."""
    lcg = mach.LCG(SEED_PRIMARY)
    per_net = {}
    for net in canonical:
        g = r204["fm"]["per_net"][net]
        w2_classes, _ = mach.build_classes(g["grid_W2"])
        w3_classes, _ = mach.build_classes(g["grid_w3"])
        vals = []
        ge_obs = 0
        ge_1 = 0
        for _ in range(n_draws):
            w2d, w3d = mach.null_draw_pair(lcg, w2_classes, w3_classes)
            t = mach.count_t3_dictionary_int(w3d, w2d)
            vals.append(t)
            if t >= observed[net]:
                ge_obs += 1
            if t >= 1:
                ge_1 += 1
        s = sorted(vals)
        pos = [t for t in s if t > 0]
        n_pos = len(pos)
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
            "cond_p95": (pos[math.ceil(0.95 * n_pos) - 1] if n_pos else None),
            "cond_p99": (pos[math.ceil(0.99 * n_pos) - 1] if n_pos else None),
            "cond_max": (pos[-1] if n_pos else None),
            "p_ge_obs_given_pos": (
                f"{sum(1 for t in pos if t >= observed[net])}/{n_pos}"
                if n_pos else None),
            "positive_support": sorted(set(pos)),
        }
    return per_net


def gate(mine, stored, fields):
    diffs = []
    for net in stored:
        for k in fields:
            if mine[net][k] != stored[net][k]:
                diffs.append((net, k, mine[net][k], stored[net][k]))
    return diffs


# ------------------------------------------------- the decided statistics ---

def p_placement(n_orbits, n_seeds=N_SEEDS):
    """p_F = P(all orbits sit on a single seed | the orbits exchangeable
    uniformly over the family's FULL n_seeds seed set) = n_seeds·(1/n_seeds)^k.
    Exact Fractions; derivation string shown."""
    p = Fraction(n_seeds) * Fraction(1, n_seeds) ** n_orbits
    derivation = (f"{n_seeds}*(1/{n_seeds})^{n_orbits} = "
                  f"{n_seeds}/{n_seeds ** n_orbits} = {p}")
    return p, derivation


def q_exactly_one_positive(rates):
    """q_F = P(exactly one of the three seeds draws T3 > 0, the other two
    draw 0 | the seeds' independent per-net grid-nulls). Exact Fractions;
    per-term derivation strings shown."""
    q = Fraction(0)
    terms = []
    for i in range(len(rates)):
        term = rates[i]
        rest = []
        for j in range(len(rates)):
            if j != i:
                term *= (1 - rates[j])
                rest.append(1 - rates[j])
        q += term
        terms.append(f"({rates[i]})*({rest[0]})*({rest[1]}) = {term}")
    return q, terms


# ------------------------------------------------- the stage ---------------

def stage_run(smoke=False):
    t0 = time.process_time()
    w0 = time.time()
    mach = load_machinery()
    r204, r216, r223 = load_substrates()
    canonical = list(r204["fm"]["per_net"].keys())
    assert len(canonical) == 24, "KILL: cohort size"
    observed = {net: r216["leg1"]["t3_table_reproduced"][net]
                for net in canonical}

    # ---- the A6 pre-check: the orbit-multiset reproduction ----
    reproduced_hit = {}
    hit_compare = {}
    tally = {}
    for net in canonical:
        g = r204["fm"]["per_net"][net]
        c = orbit_census_per_net(g["grid_w3"], g["grid_W2"])
        for size in c["orbit_size_multiset"]:
            tally[size] = tally.get(size, 0) + 1
        assert c["weighted_total"] == observed[net], \
            f"KILL: {net} orbit total {c['weighted_total']} != observed " \
            f"{observed[net]}"
        if net in HIT_NETS:
            reproduced_hit[net] = c
    stored_hit = r223["part1"]["orbit_census"]["hit_nets"]
    for net in HIT_NETS:
        ok, my_s, st_s = byte_compare_block(reproduced_hit[net], stored_hit[net])
        hit_compare[net] = {
            "canonical_json_sha256_mine": my_s,
            "canonical_json_sha256_stored": st_s,
            "byte_equal_both_ways": ok,
        }
    stored_tally = {int(k): v for k, v in
                    r223["part1"]["orbit_census"]["orbit_size_tally_cohort"].items()}
    tally_ok = (tally == stored_tally)
    a6_ok = all(v["byte_equal_both_ways"] for v in hit_compare.values()) \
        and tally_ok

    # ---- the family structure (per-family; the POOLING BAN) ----
    fam_blocks = {}
    for fam in FAMILIES:
        members = [f"{fam}-s{i}" for i in range(N_SEEDS)]
        assert all(m in canonical for m in members), f"KILL: family {fam}"
        per_seed_T3 = {m: observed[m] for m in members}
        n_hit = sum(1 for v in per_seed_T3.values() if v > 0)
        fam_blocks[fam] = {
            "members": members,
            "per_seed_observed_T3": per_seed_T3,
            "n_hit_seeds": n_hit,
            "one_seed_concentration": n_hit == 1,
        }

    # ---- THE PRIMARY LEG: both p_F re-derived from THIS run's reproduction --
    primary_families = {}
    for fam in FAMILIES:
        hit_net = next(m for m in fam_blocks[fam]["members"]
                       if observed[m] > 0)
        k = len(reproduced_hit[hit_net]["orbit_size_multiset"])
        p, derivation = p_placement(k)
        primary_families[fam] = {
            "hit_net": hit_net,
            "orbit_size_multiset": reproduced_hit[hit_net]["orbit_size_multiset"],
            "n_orbits": k,
            "n_seeds": N_SEEDS,
            "derivation": derivation,
            "p_F": str(p),
            "p_F_decimal": str(float(p)),
            "ge_bar_1_over_20": p >= BAR,
        }
    any_p_below = any(not v["ge_bar_1_over_20"]
                      for v in primary_families.values())

    # ---- the ordered-triple reading: REPORT-ONLY context, never the rule ----
    ordered_report_only = {
        "note": "REPORT-ONLY context, never the rule (the λ220 lattice-"
                "baseline idiom): the ordered-triple granularity treats each "
                "ordered zero-sum tuple as an independent exchangeable unit "
                "(fold 9, xor4 6) — the reading that OVERSTATES independence "
                "by construction; the orbit unit binds (the S3-lemma defense).",
        "defense_verbatim": DEFENSE_VERBATIM,
        "families": {},
    }
    for fam in FAMILIES:
        hit_net = primary_families[fam]["hit_net"]
        n_tuples = reproduced_hit[hit_net]["weighted_total"]
        po = Fraction(N_SEEDS) * Fraction(1, N_SEEDS) ** n_tuples
        ordered_report_only["families"][fam] = {
            "n_ordered_tuples": n_tuples,
            "derivation": (f"{N_SEEDS}*(1/{N_SEEDS})^{n_tuples} = "
                           f"{N_SEEDS}/{N_SEEDS ** n_tuples} = {po}"),
            "p_ordered": str(po),
            "below_bar_1_over_20": po < BAR,
        }

    # ---- THE ROBUSTNESS LEG: both q_F EXACT from the λ223 registered rates --
    robustness_families = {}
    q_from_stored = {}
    for fam in FAMILIES:
        members = fam_blocks[fam]["members"]
        rates = [Fraction(r223["part2"]["per_net_conditional"][m]["n_pos"],
                          D_PRIMARY) for m in members]
        q, terms = q_exactly_one_positive(rates)
        q_from_stored[fam] = q
        robustness_families[fam] = {
            "seeds": members,
            "rates_n_pos_over_10000": [str(r) for r in rates],
            "terms": terms,
            "q_F": str(q),
            "q_F_decimal": str(float(q)),
            "ge_bar_1_over_20": q >= BAR,
        }
    any_q_below = any(not v["ge_bar_1_over_20"]
                      for v in robustness_families.values())

    # ---- the reproduction check: the FULL 24-net canonical protocol ----
    n_draws = 400 if smoke else D_PRIMARY
    nets_for_run = canonical
    my_stats = census_re_run(mach, r204, nets_for_run,
                             {n: observed[n] for n in nets_for_run}, n_draws)
    diffs_223 = gate(my_stats, r223["part2"]["per_net_conditional"],
                     CENSUS_FIELDS) if not smoke else []
    diffs_216 = gate(my_stats, r216["leg2"]["per_net"], L216_GATE_FIELDS) \
        if not smoke else []
    # the q_F cross-check from the re-run's OWN rates (must be identical —
    # the gate already guarantees it; asserted anyway, never assumed):
    q_rerun_identical = True
    if not smoke:
        for fam in FAMILIES:
            members = fam_blocks[fam]["members"]
            rates = [Fraction(my_stats[m]["n_pos"], D_PRIMARY)
                     for m in members]
            q2, _ = q_exactly_one_positive(rates)
            if q2 != q_from_stored[fam]:
                q_rerun_identical = False

    if smoke:
        return smoke_checks(mach, my_stats, reproduced_hit, stored_hit,
                            primary_families, robustness_families,
                            q_from_stored, canonical)

    kill = []
    if not a6_ok:
        kill.append("orbit-multiset reproduction divergence")
    if diffs_223:
        kill.append(f"full-protocol rates divergence vs l223: {diffs_223[:5]}")
    if diffs_216:
        kill.append(f"l216 gate divergence: {diffs_216[:5]}")
    if not q_rerun_identical:
        kill.append("q_F from the re-run's rates != q_F from the stored rates")
    verdict_primary = ("(A) CALIBRATED-SURPRISING" if any_p_below
                       else "(B) PLACEMENT-CHANCE")
    verdict_robust = ("ROBUST-DIVERGE" if any_q_below else "ROBUST-AGREE")
    primary_outcome = VERDICT_A if any_p_below else VERDICT_B
    robust_outcome = VERDICT_ROBUST_AGREE if not any_q_below else (
        "the grid-null concentration rate is seed-rarer than the "
        "exchangeability reading — the primary registration stands; the "
        "divergence registered as a constraint on the exchangeability model.")

    results = {
        "lane": "lambda227/unit 243 — W18-A ONE-SEED PLACEMENT CALIBRATION",
        "mode": "run227",
        "registration_idiom": "a FULL REGISTRATION — BOTH LEGS DECIDED BY THE "
                              "FROZEN RECORD (the register's DATED AMENDMENT "
                              "1 KILL-1 restructure; the λ212/λ219 idiom "
                              "extended to the whole surface, STATED ON THE "
                              "SURFACE never hidden); ALL REGISTERED OUTPUT "
                              "PROVISIONAL §28",
        "sha_pins": {
            "l216_t3_significance.py (the S2 machinery pin)": MACHINERY_SHA,
            "results-l204.json": SHA_RESULTS_L204,
            "results-l216.json": SHA_RESULTS_L216,
            "results-l223.json": SHA_RESULTS_L223,
        },
        "pre_check_orbit_reproduction": {
            "stored_record": "results-l223.json part1.orbit_census",
            "reproduced_from": "results-l204.json fm.per_net grids "
                               "(FRESH implementation, never imported)",
            "hit_nets_reproduced": reproduced_hit,
            "hit_net_byte_comparisons": hit_compare,
            "cohort_orbit_size_tally_mine": {str(k): v for k, v in
                                             sorted(tally.items())},
            "cohort_orbit_size_tally_stored": r223["part1"]["orbit_census"]
                                               ["orbit_size_tally_cohort"],
            "tally_byte_equal": tally_ok,
            "per_net_weighted_total_equals_observed_T3_all_24": True,
            "verdict": "BYTE-EXACT BOTH WAYS (canonical-JSON + deep parsed)"
                       if a6_ok else "DIVERGENT",
        },
        "family_structure": fam_blocks,
        "primary_leg": {
            "statistic": "p_F = P(all orbits of M_F sit on a single seed | "
                         "M_F, the orbits exchangeable uniformly over the "
                         "family's 3 seeds — the FULL seed set of the family, "
                         "the hit seed included)",
            "exchangeability_unit": "the orbit",
            "defense_verbatim": DEFENSE_VERBATIM,
            "bar": str(BAR),
            "families": primary_families,
            "any_p_below_bar": any_p_below,
            "decided_at": "the register's DATED AMENDMENT 1 (the frozen "
                          "record); re-derived here from THIS run's own "
                          "byte-exact reproduction, never from prose",
            "verdict": verdict_primary,
            "registered_outcome_verbatim": primary_outcome,
            "counterfactual_branch": ("(A) CALIBRATED-SURPRISING — "
                                       "unattainable under the frozen record, "
                                       "kept per the registration idiom's "
                                       "both-way formality"
                                       if not any_p_below else "FIRED"),
        },
        "ordered_triple_report_only": ordered_report_only,
        "robustness_leg": {
            "statistic": "q_F = P(exactly one of the family's three seeds "
                         "draws T3 > 0, the other two draw 0 | the seeds' "
                         "independent per-net grid-nulls)",
            "protocol": "q_F computed EXACTLY (Fractions) from the λ223 "
                        "registered per-net rates (results-l223.json "
                        "part2.per_net_conditional.*.n_pos over 10,000 "
                        "draws); the FULL 24-net canonical machinery re-run "
                        "as the reproduction check — NEVER a 6-net sub-run "
                        "(the machinery's ONE shared LCG stream across nets "
                        "makes sub-runs non-convergent)",
            "bar": str(BAR),
            "families": robustness_families,
            "any_q_below_bar": any_q_below,
            "decided_at": "the register's DATED AMENDMENT 1 (the frozen "
                          "record); recomputed here exactly from the stored "
                          "rates, never from prose",
            "verdict": verdict_robust,
            "registered_outcome_verbatim": robust_outcome,
            "counterfactual_branch": ("ROBUST-DIVERGE — unattainable under "
                                      "the frozen record, kept per the "
                                      "registration idiom's both-way "
                                      "formality"
                                      if not any_q_below else "FIRED"),
            "primary_never_overridden": True,
        },
        "reproduction_check": {
            "protocol": "the FULL 24-net canonical protocol: ONE shared LCG "
                        "(seed 20261122), the λ204 record's own canonical "
                        "order, W2-then-w3 per net, denominators ascending, "
                        "draws 1..10000 sequential (the λ223/λ216 idiom)",
            "n_nets": 24,
            "n_draws_per_net": D_PRIMARY,
            "fields_compared_vs_l223": list(CENSUS_FIELDS),
            "byte_match_all_nets_vs_l223": not diffs_223,
            "divergences_vs_l223": diffs_223,
            "fields_compared_vs_l216_leg2": list(L216_GATE_FIELDS),
            "byte_match_all_nets_vs_l216": not diffs_216,
            "divergences_vs_l216": diffs_216,
            "q_F_from_rerun_rates_identical": q_rerun_identical,
            "verdict": "RATES BYTE-EQUAL (both records)" if (
                not diffs_223 and not diffs_216) else "DIVERGENT",
        },
        "closure_note_verbatim": CLOSURE_NOTE,
        "riders": [
            "per-family statistics only (the POOLING BAN — never across "
            "families)",
            "lambda187 AT THIS SAMPLE (the frozen 24-net cohort and its "
            "sibling-seed structure — never a corpus-general claim)",
            "ARITHMETIC-vs-ACTIVITY (the exchangeability null is "
            "arithmetic-layer; never an activity-layer claim)",
            "the closed lambda204/lambda216/lambda223 substrates READ-ONLY "
            "(sha-asserted at load, never written, never staged)",
        ],
        "kill": kill,
    }
    cost = {
        "stage": "run227",
        "process_cpu_s": time.process_time() - t0,
        "wall_time_s": time.time() - w0,
        "utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "niceness": read_niceness(),
        "python": sys.version.split()[0],
        "ceiling_cpu_s": CEILING_CPU_S,
        "draws_per_net": D_PRIMARY,
        "maxrss_kb": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
    }
    return results, cost


# ------------------------------------------------- the smoke battery -------

def smoke_checks(mach, my_stats, reproduced_hit, stored_hit,
                 primary_families, robustness_families, q_from_stored,
                 canonical):
    """The PRODUCTION-PATH BATTERY (skeleton §1.8): negative controls that
    must fire RED + the production census/write paths END-TO-END. Temp only,
    never committed, charged honestly as bring-up."""
    t0 = time.process_time()
    w0 = time.time()
    checks = []
    # (i) negative control — the orbit gate MUST flag a perturbed multiset:
    bad = dict(reproduced_hit["fold-a0-s0"])
    bad["orbit_size_multiset"] = [6, 3, 3]
    ok_bad, _, _ = byte_compare_block(bad, stored_hit["fold-a0-s0"])
    ok_good, _, _ = byte_compare_block(reproduced_hit["fold-a0-s0"],
                                       stored_hit["fold-a0-s0"])
    checks.append(("negative-control-orbit-gate-red",
                  (not ok_bad) and ok_good))
    # (ii) negative control — the rates gate MUST flag a perturbed n_pos:
    m = dict(my_stats["fold-a0-s0"])
    perturbed = {"fold-a0-s0": dict(m, n_pos=m["n_pos"] + 1)}
    mine = {"fold-a0-s0": dict(m)}
    d = gate(mine, perturbed, CENSUS_FIELDS)
    checks.append(("negative-control-rates-gate-red",
                   d == [("fold-a0-s0", "n_pos", m["n_pos"],
                          m["n_pos"] + 1)]))
    # (iii) known answer — the p placement statistic (k=2 over 3 seeds):
    p2, _ = p_placement(2)
    checks.append(("known-answer-p-k2", p2 == Fraction(1, 3)))
    # (iv) known answer — the q statistic (three independent 1/2 coins):
    q, terms = q_exactly_one_positive([Fraction(1, 2)] * 3)
    checks.append(("known-answer-q-half-coins",
                   q == Fraction(3, 8) and len(terms) == 3))
    # (v) the bar comparator MUST trip below 1/20 and hold at 1/20:
    checks.append(("bar-comparator-red-green",
                   (Fraction(1, 100) < BAR) and (Fraction(1, 20) >= BAR)))
    # (vi) the production census loop END-TO-END (already run above through
    #      the SAME production function, full canonical order, D=400):
    ok_census = (len(my_stats) == 24 and
                 all(v["n_draws"] == 400 for v in my_stats.values()))
    checks.append(("production-census-loop-end-to-end", ok_census))
    # (vii) the production write path END-TO-END: write -> read-back ->
    #      canonical-JSON equality (the production schema's own semantics):
    outdir = tempfile.mkdtemp(prefix="l227-smoke-",
                              dir=tempfile.gettempdir())
    payload = {"pre_check_orbit_reproduction": {"hit_nets_reproduced":
                                                 reproduced_hit},
               "primary_leg": {"families": primary_families},
               "robustness_leg": {"families": robustness_families}}
    path = os.path.join(outdir, "results-l227-smoke.json")
    write_json_atomic(path, payload)
    with open(path) as f:
        back = json.load(f)
    expected = json.loads(json.dumps(payload))
    checks.append(("production-write-end-to-end",
                   back == expected and os.path.exists(path)))
    # (viii) the p/q production values land where the frozen record decides:
    checks.append(("decided-values-reproduced",
                   primary_families["fold-a0"]["p_F"] == "1/9"
                   and primary_families["xor4-a0"]["p_F"] == "1"
                   and robustness_families["fold-a0"]["q_F"]
                   == "40740947333/250000000000"
                   and robustness_families["xor4-a0"]["q_F"]
                   == "12571389677/50000000000"))
    ok = all(v for _, v in checks)
    cost = {
        "stage": "smoke227",
        "process_cpu_s": time.process_time() - t0,
        "wall_time_s": time.time() - w0,
        "utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "niceness": read_niceness(),
        "python": sys.version.split()[0],
    }
    return {"smoke_checks": checks, "smoke_ok": ok}, cost


def mode_smoke():
    results, cost = stage_run(smoke=True)
    print("SMOKE227 VERDICT:", "ALL GREEN" if results["smoke_ok"] else "RED")
    for name, v in results["smoke_checks"]:
        print(" ", name, v)
    print(json.dumps(cost, indent=1))
    return 0 if results["smoke_ok"] else 1


def mode_run(outdir):
    results, cost = stage_run()
    write_json_atomic(os.path.join(outdir, "results-l227.json"), results)
    write_json_atomic(os.path.join(outdir, "l227-cost.json"), cost)
    print("L227 A6 ORBIT REPRODUCTION:",
          results["pre_check_orbit_reproduction"]["verdict"])
    for fam in ("fold-a0", "xor4-a0"):
        pf = results["primary_leg"]["families"][fam]
        print(f"  p_{fam} =", pf["p_F"], "=", pf["derivation"],
              "ge_bar:", pf["ge_bar_1_over_20"])
        qf = results["robustness_leg"]["families"][fam]
        print(f"  q_{fam} =", qf["q_F"], "ge_bar:", qf["ge_bar_1_over_20"])
    print("L227 PRIMARY VERDICT:", results["primary_leg"]["verdict"])
    print("L227 ROBUSTNESS VERDICT:", results["robustness_leg"]["verdict"])
    print("L227 REPRODUCTION CHECK:",
          results["reproduction_check"]["verdict"])
    print("KILL:", results["kill"])
    print("process CPU s:", cost["process_cpu_s"], "of ceiling",
          CEILING_CPU_S)
    return 0 if not results["kill"] else 1


def mode_wrapper():
    """The machine wrapper (skeleton §6). Snapshot shas -> isolated mktemp -d
    sandbox -> the rerun subprocess SINGLE-niced (this parent NOT niced) ->
    byte-compare results-l227.json -> structural compare l227-cost.json
    (divergences allowed ONLY on the COMPLETE measurement-class timing-key
    set) -> re-hash the registered records -> l227-wrapper.json; verdict
    DECLARED never silent."""
    t0 = time.process_time()
    reg_results = os.path.join(HERE, "results-l227.json")
    reg_cost = os.path.join(HERE, "l227-cost.json")
    sha_reg_results = sha256_file(reg_results)
    sha_reg_cost = sha256_file(reg_cost)
    sandbox = tempfile.mkdtemp(prefix="l227-wrapper-rerun-",
                               dir=tempfile.gettempdir())
    proc = subprocess.run(
        ["nice", "-n", "19", sys.executable, os.path.abspath(__file__),
         "--mode", "run227", "--outdir", sandbox],
        cwd=HERE, capture_output=True, text=True)
    assert proc.returncode == 0, "WRAPPER KILL: rerun returncode " \
        + str(proc.returncode) + " stderr: " + proc.stderr[-2000:]
    rr_results = os.path.join(sandbox, "results-l227.json")
    rr_cost = os.path.join(sandbox, "l227-cost.json")
    assert os.path.exists(rr_results) and os.path.exists(rr_cost), \
        "WRAPPER KILL: rerun outputs missing"
    sha_rr_results = sha256_file(rr_results)
    sha_rr_cost = sha256_file(rr_cost)
    with open(reg_results, "rb") as f:
        b_reg = f.read()
    with open(rr_results, "rb") as f:
        b_rr = f.read()
    results_byte_identical = (b_reg == b_rr)
    with open(reg_cost) as f:
        c_reg = json.load(f)
    with open(rr_cost) as f:
        c_rr = json.load(f)
    # the COMPLETE measurement-class leaf set (the λ223 invocation-2 lesson):
    TIMING_KEYS = {"process_cpu_s", "wall_time_s", "utc", "maxrss_kb",
                   "niceness"}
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
        "lane": "lambda227/unit 243 — W18-A ONE-SEED PLACEMENT CALIBRATION "
                "wrapper",
        "protocol": "snapshot sha256 -> isolated mktemp -d sandbox -> the "
                    "rerun subprocess SINGLE-niced (the wrapper parent NOT "
                    "niced — never double-niced, the macOS EPERM class, the "
                    "λ223 lesson) -> byte-compare results-l227.json "
                    "(byte-identity expected: the results schema is "
                    "timing-free BY DESIGN) -> structural compare "
                    "l227-cost.json (divergences allowed ONLY on the declared "
                    "timing keys) -> re-hash the registered records -> "
                    "verdict declared never silent",
        "snapshot_shas": {"results-l227.json": sha_reg_results,
                          "l227-cost.json": sha_reg_cost},
        "rerun_shas": {"results-l227.json": sha_rr_results,
                       "l227-cost.json": sha_rr_cost},
        "results_byte_identical": results_byte_identical,
        "cost_ledger_structural_diffs": diffs,
        "cost_ledger_timing_keys_excluded": sorted(TIMING_KEYS),
        "registered_records_rehashed_byte_unchanged": restored,
        "rerun_dir": sandbox,
        "rerun_process_cpu_s": c_rr.get("process_cpu_s"),
        "wrapper_parent_cpu_s": time.process_time() - t0,
        "cost_isolation": "the rerun's cost entries landed in the ISOLATED "
                          "sandbox's own l227-cost.json, never the "
                          "registered ledger; the sandbox is removed after "
                          "the comparison — nothing untracked added to the "
                          "repo",
        "verdict": "PASS" if verdict_pass else "FAIL",
        "first_invocation_note": "first invocation of this wrapper record",
    }
    write_json_atomic(os.path.join(HERE, "l227-wrapper.json"), out)
    import shutil
    shutil.rmtree(sandbox, ignore_errors=True)
    print("WRAPPER227 VERDICT:", out["verdict"])
    if not results_byte_identical:
        print("  results bytes DIFFER")
    if diffs:
        print("  cost structural diffs:", diffs[:10])
    print("  registered re-hashed byte-unchanged:", restored)
    return 0 if verdict_pass else 1


def main(argv):
    mode = "run227"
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
        outdir = os.environ.get("L227_OUTDIR", HERE)
    os.makedirs(outdir, exist_ok=True)
    if mode == "smoke227":
        return mode_smoke()
    if mode == "run227":
        return mode_run(outdir)
    if mode == "wrapper227":
        return mode_wrapper()
    print("unknown mode", mode)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
