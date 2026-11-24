#!/usr/bin/env python3
# λ216 (unit 232) — W16-X = C1 T3-SIGNIFICANCE executor.
# Frozen at the skeleton a656c68 (audits/lambda216-t3-significance/report.md,
# §§4-9) BEFORE this implementation. Modes:
#   smoke216    — declared bring-up stage (pre-registration compute; outputs to
#                 the system temp dir, never committed, charged honestly).
#   run216      — THE REGISTERED STAGE (one process, nice 19): LEG-1 seed-stratum
#                 reproduction + registration; LEG-2 per-net grid-uniform null;
#                 the verdict machinery; results-l216.json (ATOMIC, timing-free,
#                 all-exact: ints/strings/bools only) + l216-cost.json.
#   wrapper216  — the machine wrapper (§9): snapshots the registered record shas,
#                 re-runs the FULL registered stage into an ISOLATED $TMPDIR
#                 outdir (a fresh nice-19 subprocess), byte-compares
#                 results-l216.json, structurally compares l216-cost.json
#                 (timing keys excluded), re-hashes the registered records,
#                 writes l216-wrapper.json. The verdict is DECLARED never silent.
#
# F2: exact Fractions in the LEG-1 decision path; the LEG-2 counts in exact
# integer arithmetic (all grid values dyadic with denominators <= 256: scale
# values by 2^8, products by 2^16 — sums exact in Z), smoke-verified against
# the exact-Fraction route. Floats appear ONLY in l216-cost.json, never in
# results-l216.json, never in any decision path.
#
# The POOLING BAN (binding): every count, every null, every statistic is PER
# NET against ITS OWN grids. No union grid, no cohort-level null, no pooled
# count, anywhere.
#
# The ARITHMETIC-vs-ACTIVITY layer distinction (binding): every statistic is
# an arithmetic-layer grid datum — never an activity-layer cancellation claim.

import hashlib
import json
import math
import os
import resource
import subprocess
import sys
import tempfile
import time
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
L204_DIR = os.path.join(REPO, "audits", "lambda204-cancellation-census")
RESULTS_L204 = os.path.join(L204_DIR, "results-l204.json")
RESULTS_L204_COHORT = os.path.join(L204_DIR, "results-l204-cohort.json")
SHA_RESULTS_L204 = "de8ef3144d77ca6da89b5b55212f877ee9b178dbb729bb04d3bffe5760cea02d"
SHA_RESULTS_L204_COHORT = "32210058f7f727460ae87d441bf5d62c4d1049d75762396886c2af5b5c8a32f6"

# The frozen LEG-2 null parameters (skeleton §5.1/§5.3; NEVER shopped):
D_PRIMARY = 10000          # draws per net, primary null
D_ALT = 2000                # draws per net, report-only alternative null
LCG_A = 1664525
LCG_C = 1013904223
LCG_M = 1 << 32
SEED_PRIMARY = 20261122
SEED_ALT = 20261123
SCALE = 256                 # per-value dyadic scale (denominators divide 2^8)

HIT_NETS = ("fold-a0-s0", "xor4-a0-s1")  # the wave-15 headline; never shopped
CEILING_CPU_S = 120.0       # <= 2 CPU-min, frozen


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


class LCG:
    """The pinned deterministic LCG (skeleton §5.1): state = (a*state + c) mod m."""

    def __init__(self, seed):
        self.state = seed % LCG_M
        self.calls = 0

    def next32(self):
        self.state = (LCG_A * self.state + LCG_C) % LCG_M
        self.calls += 1
        return self.state

    def uniform_index(self, n):
        """Exactly-uniform index in range(n): rejection on the full 32-bit range
        (limit = (2^32 // n) * n; draws r >= limit are redrawn — no modulo bias)."""
        limit = (LCG_M // n) * n
        while True:
            r = self.next32()
            if r < limit:
                return r % n

    def sample_without_replacement(self, values, k):
        """k distinct values drawn uniformly without replacement (rejection on
        used indices; the declared draw order)."""
        n = len(values)
        used = set()
        out = []
        while len(out) < k:
            idx = self.uniform_index(n)
            if idx not in used:
                used.add(idx)
                out.append(values[idx])
        return out


def load_pinned():
    s1 = sha256_file(RESULTS_L204)
    s2 = sha256_file(RESULTS_L204_COHORT)
    assert s1 == SHA_RESULTS_L204, f"F1 KILL: results-l204.json sha divergence {s1}"
    assert s2 == SHA_RESULTS_L204_COHORT, f"F1 KILL: cohort sha divergence {s2}"
    with open(RESULTS_L204) as f:
        r = json.load(f)
    with open(RESULTS_L204_COHORT) as f:
        c = json.load(f)
    return r, c


# ---------------------------------------------------------------- LEG-1 ----

def count_t3_bruteforce_fractions(grid_w3, grid_w2):
    """The LEG-1 route A: full ordered-tuple enumeration in exact Fractions —
    the frozen prose semantics (Sigma c_k*u_k = 0 AND all three products != 0).
    Independent of the dictionary route; the two must agree on all 24 nets."""
    w3 = [Fraction(s) for s in grid_w3]
    w2 = [Fraction(s) for s in grid_w2]
    # products[i][j] = w3[i]*w2[j], all nonzero checked per net by the caller
    prod = [[ci * uj for uj in w2] for ci in w3]
    n = 0
    for i0, i1, i2 in product(range(len(w3)), repeat=3):
        p0 = prod[i0]
        p1 = prod[i1]
        p2 = prod[i2]
        for j0 in range(len(w2)):
            a = p0[j0]
            for j1 in range(len(w2)):
                b = a + p1[j1]
                for j2 in range(len(w2)):
                    if b + p2[j2] == 0:
                        n += 1
    return n


def count_t3_dictionary_int(w3_scaled, w2_scaled):
    """The LEG-1 route B + the LEG-2 per-draw null statistic: the frozen FM-3
    method (the artifact's own semantics_note), exact integer arithmetic.
    w3_scaled/w2_scaled: integer-scaled grid values (value*256). Products live
    at scale 256^2; sums are exact in Z. Assumes (and asserts) no zeros."""
    cnt = {}
    for c in w3_scaled:
        for u in w2_scaled:
            p = c * u
            if p == 0:
                raise AssertionError("F2 KILL: zero product in the dictionary route")
            cnt[p] = cnt.get(p, 0) + 1
    keys = sorted(cnt)
    get = cnt.get
    n = 0
    for p0 in keys:
        c0 = cnt[p0]
        for p1 in keys:
            s = p0 + p1
            if s == 0:
                continue  # p2 would be 0 — excluded (all products nonzero)
            m = get(-s)
            if m:
                n += c0 * cnt[p1] * m
    return n


def leg1(r, c):
    """LEG-1 (skeleton §4): the reproduction pin + the family-level registration."""
    fm = r["fm"]
    per_net = fm["per_net"]          # the grids (grid_W2/grid_w3/grid_sizes/properties)
    fm3_pn = fm["fm3"]["per_net"]    # the recorded T3 table + zero_in_grid_W2
    cohort_nets = c["nets"]
    canonical = list(per_net.keys())  # the record's own order (frozen artifact)
    assert len(canonical) == 24 and len(fm3_pn) == 24 and len(cohort_nets) == 24

    reproduced = {}
    record = {}
    route_agreement = {}
    zero_prop_record = {}
    zero_rederived = {}
    for net in canonical:
        g = per_net[net]
        grid_w2 = g["grid_W2"]
        grid_w3 = g["grid_w3"]
        assert len(grid_w2) == g["grid_sizes"]["W2"], f"KILL: {net} W2 size"
        assert len(grid_w3) == g["grid_sizes"]["w3"], f"KILL: {net} w3 size"
        rec_t3 = fm3_pn[net]["T3"]
        rec_zero = fm3_pn[net]["zero_in_grid_W2"]
        # CO-2 precondition re-verified BOTH ways (record + re-derived):
        zero_prop_record[net] = bool(rec_zero)
        zero_rederived[net] = any(Fraction(s) == 0 for s in grid_w2 + grid_w3)
        # route A: exact-Fraction brute force (the prose semantics)
        t3_a = count_t3_bruteforce_fractions(grid_w3, grid_w2)
        # route B: the integer dictionary route (the method semantics)
        w3s = [Fraction(s) * SCALE for s in grid_w3]
        w2s = [Fraction(s) * SCALE for s in grid_w2]
        assert all(v == int(v) for v in w3s + w2s), f"KILL: {net} non-dyadic scale"
        t3_b = count_t3_dictionary_int([int(v) for v in w3s], [int(v) for v in w2s])
        route_agreement[net] = (t3_a == t3_b)
        reproduced[net] = t3_a
        record[net] = rec_t3

    byte_exact = reproduced == record  # byte-exact reproduction of the T3 table
    tally = sum(reproduced.values())
    tally_match = (tally == fm["fm3"]["tally"] == r["bars"]["LEG1-FM-COUNT"]["T"])
    hit_nets = {net: t for net, t in reproduced.items() if t > 0}
    n_hit = len(hit_nets)
    # the family-level registration, from the cohort record's own seed/name fields
    fam = {}
    for fam_name in ("fold-a0", "xor4-a0"):
        rows = {}
        for s_idx, sname in enumerate(("s0", "s1", "s2")):
            net = f"{fam_name}-{sname}"
            rows[sname] = {
                "T3": reproduced[net],
                "seed": cohort_nets[net]["seed"],
            }
        hits = {k: v["T3"] for k, v in rows.items() if v["T3"] > 0}
        fam[fam_name] = {
            "per_seed_T3": rows,
            "n_hit_seeds": len(hits),
            "one_seed_concentration": len(hits) == 1,
        }
    fam_reg = (
        fam["fold-a0"]["per_seed_T3"]["s0"]["T3"] == 9
        and fam["fold-a0"]["per_seed_T3"]["s1"]["T3"] == 0
        and fam["fold-a0"]["per_seed_T3"]["s2"]["T3"] == 0
        and fam["xor4-a0"]["per_seed_T3"]["s1"]["T3"] == 6
        and fam["xor4-a0"]["per_seed_T3"]["s0"]["T3"] == 0
        and fam["xor4-a0"]["per_seed_T3"]["s2"]["T3"] == 0
    )
    ok = (
        byte_exact
        and tally_match
        and all(route_agreement.values())
        and not any(zero_prop_record.values())
        and not any(zero_rederived.values())
        and n_hit == 2
        and hit_nets == {"fold-a0-s0": 9, "xor4-a0-s1": 6}
        and all(v["one_seed_concentration"] for v in fam.values())
        and fam_reg
    )
    return {
        "ok": ok,
        "reproduction_byte_exact": byte_exact,
        "route_agreement_all_nets": all(route_agreement.values()),
        "t3_table_reproduced": reproduced,
        "sum_t3": tally,
        "record_tally_match": tally_match,
        "n_hit_bearing_nets": n_hit,
        "hit_bearing_nets": hit_nets,
        "zero_in_grid_W2_record_all_false": not any(zero_prop_record.values()),
        "zero_in_grid_W2_rederived_all_false": not any(zero_rederived.values()),
        "family_registration": fam,
        "family_registration_ok": bool(fam_reg),
    }


# ---------------------------------------------------------------- LEG-2 ----

def grid_denominator_multiset(grid_strings):
    vals = [Fraction(s) for s in grid_strings]
    m = max(abs(v) for v in vals)
    mult = Counter(v.denominator for v in vals)
    return vals, m, mult


def build_classes(grid_strings):
    """The frozen null lattice classes (skeleton §5.1): per observed reduced
    denominator d (with the observed multiplicity), the class of nonzero
    reduced dyadics k/d, gcd(|k|,d)=1, 1 <= |k| <= floor(M*d), scaled by 256.
    Returns (list of (d, mult, scaled_values_sorted), M)."""
    vals, m, mult = grid_denominator_multiset(grid_strings)
    classes = []
    for d in sorted(mult):
        kmax = math.floor(m * d)
        step = SCALE // d
        assert step * d == SCALE, f"KILL: denominator {d} does not divide 256"
        scaled = []
        for k in range(1, kmax + 1):
            if gcd(k, d) == 1:
                scaled.append(k * step)
                scaled.append(-k * step)
        scaled.sort()
        assert len(scaled) >= mult[d], f"KILL: class {d} infeasible"
        classes.append((d, mult[d], scaled))
    return classes, m


def build_flat_class(grid_strings):
    """The alternative-null lattice (skeleton §5.3, REPORT-ONLY): the flat
    rat()-quantized class {k/256 : 1 <= |k| <= floor(M*256)}, single class,
    multiplicity = the observed grid size."""
    vals, m, _ = grid_denominator_multiset(grid_strings)
    kmax = math.floor(m * SCALE)
    scaled = sorted([k for k in range(-kmax, kmax + 1) if k != 0])
    return [(SCALE, len(vals), scaled)], m


def null_draw_pair(lcg, w2_classes, w3_classes):
    """One grid-pair draw, the declared order: W2 grid first, denominators
    ascending; then the w3 grid. Sizes + denominator composition = observed."""
    w2_draw = []
    for _d, mult, vals in w2_classes:
        w2_draw.extend(lcg.sample_without_replacement(vals, mult))
    w3_draw = []
    for _d, mult, vals in w3_classes:
        w3_draw.extend(lcg.sample_without_replacement(vals, mult))
    return w2_draw, w3_draw


def run_nulls(per_net_record, canonical, observed, build, seed, n_draws):
    """One pass per net (canonical order, the shared pinned stream, draws
    1..n_draws sequential — skeleton §5.1): all statistics computed from the
    SAME draw multiset (median/p95/p99/max + the exact exceedance tallies)."""
    """One pass per net computing all statistics, keeping the draw counts."""
    lcg = LCG(seed)
    out = {}
    for net in canonical:
        g = per_net_record[net]
        w2_classes, _ = build(g["grid_W2"])
        w3_classes, _ = build(g["grid_w3"])
        ge_obs = 0
        ge_1 = 0
        vals = []
        for _ in range(n_draws):
            w2d, w3d = null_draw_pair(lcg, w2_classes, w3_classes)
            t = count_t3_dictionary_int(w3d, w2d)
            vals.append(t)
            if t >= observed[net]:
                ge_obs += 1
            if t >= 1:
                ge_1 += 1
        s = sorted(vals)
        out[net] = {
            "n_draws": n_draws,
            "obs_t3": observed[net],
            "median": s[math.ceil(0.5 * n_draws) - 1],
            "p95": s[math.ceil(0.95 * n_draws) - 1],
            "p99": s[math.ceil(0.99 * n_draws) - 1],
            "max": s[-1],
            "p_ge_obs": f"{ge_obs}/{n_draws}",
            "p_ge_1": f"{ge_1}/{n_draws}",
        }
    return out


def verdict_machine(stats):
    """The frozen operative two-way clause (skeleton §5.2), pinned exactly:
    [STRUCTURED] both hit-nets' T3 EXCEED their per-net null 99th percentile;
    [NOT-STRUCTURED] at least one hit-net BELOW its null 95th percentile;
    [EXPLICIT-OPEN MIDDLE] otherwise. Priority pinned: STRUCTURED first."""
    fold = stats["fold-a0-s0"]
    xor = stats["xor4-a0-s1"]
    structured = (9 > fold["p99"]) and (6 > xor["p99"])
    not_structured = (9 < fold["p95"]) or (6 < xor["p95"])
    assert not (structured and not_structured), "KILL: clause arithmetic"
    if structured:
        v = "STRUCTURED"
    elif not_structured:
        v = "NOT-STRUCTURED"
    else:
        v = "EXPLICIT-OPEN MIDDLE"
    return {
        "verdict": v,
        "structured_branch": bool(structured),
        "not_structured_branch": bool(not_structured),
        "explicit_open_middle_branch": v == "EXPLICIT-OPEN MIDDLE",
        "fold_a0_s0": {"T3_obs": 9, "null_p95": fold["p95"], "null_p99": fold["p99"],
                       "exceeds_99p": bool(9 > fold["p99"]),
                       "below_95p": bool(9 < fold["p95"]),
                       "in_middle_band": bool(fold["p95"] <= 9 < fold["p99"])},
        "xor4_a0_s1": {"T3_obs": 6, "null_p95": xor["p95"], "null_p99": xor["p99"],
                       "exceeds_99p": bool(6 > xor["p99"]),
                       "below_95p": bool(6 < xor["p95"]),
                       "in_middle_band": bool(xor["p95"] <= 6 < xor["p99"])},
    }


def third_reading(stats, canonical):
    """The report-level third reading (skeleton §5.2): per zero-net comparison
    of ITS OWN null median vs its observed 0 — per-net, never pooled; the
    tally of per-net outcomes is the summary form."""
    per_net = {}
    n_gt = 0
    for net in canonical:
        if net in HIT_NETS:
            continue
        med = stats[net]["median"]
        exceeds = bool(med > 0)
        per_net[net] = {"obs_t3": 0, "null_median": med,
                        "null_median_exceeds_obs": exceeds}
        if exceeds:
            n_gt += 1
    return {"per_net": per_net, "n_null_median_exceeds_obs_of_22": n_gt}


# ------------------------------------------------------------- the stage ----

def write_json_atomic(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(obj, f, indent=1, sort_keys=True)
        f.write("\n")
    os.replace(tmp, path)


def stage_run(outdir, smoke=False):
    """The registered stage (mode run216) or its smoke cut-down (mode smoke216,
    D reduced + Fraction cross-checks; pre-registration compute only)."""
    t0 = time.process_time()
    w0 = time.time()
    ru0 = resource.getrusage(resource.RUSAGE_SELF)
    r, c = load_pinned()
    canonical = list(r["fm"]["per_net"].keys())
    leg1_res = leg1(r, c)
    observed = leg1_res["t3_table_reproduced"]
    d_primary = 50 if smoke else D_PRIMARY
    d_alt = 20 if smoke else D_ALT
    stats = run_nulls(r["fm"]["per_net"], canonical, observed,
                     build_classes, SEED_PRIMARY, d_primary)
    if smoke:
        # the Fraction cross-check on declared null draws (5 draws, fold-a0-s0):
        lcg = LCG(SEED_PRIMARY)
        w2_classes, _ = build_classes(r["fm"]["per_net"]["fold-a0-s0"]["grid_W2"])
        w3_classes, _ = build_classes(r["fm"]["per_net"]["fold-a0-s0"]["grid_w3"])
        for i in range(5):
            w2d, w3d = null_draw_pair(lcg, w2_classes, w3_classes)
            ti = count_t3_dictionary_int(w3d, w2d)
            tf = count_t3_bruteforce_fractions(
                [str(Fraction(v, SCALE)) for v in w3d],
                [str(Fraction(v, SCALE)) for v in w2d])
            assert ti == tf, f"SMOKE KILL: dictionary vs Fractions on null draw {i}"
    alt = run_nulls(r["fm"]["per_net"], canonical, observed,
                    build_flat_class, SEED_ALT, d_alt)
    verdict = verdict_machine(stats)
    third = third_reading(stats, canonical)
    third["operative_inside_not_structured"] = verdict["verdict"] == "NOT-STRUCTURED"
    cpu = time.process_time() - t0
    wall = time.time() - w0
    ru = resource.getrusage(resource.RUSAGE_SELF)
    proc_cpu = (ru.ru_utime + ru.ru_stime) - (ru0.ru_utime + ru0.ru_stime)
    return {
        "lane": "lambda216/unit 232 — W16-X C1 T3-SIGNIFICANCE",
        "mode": "smoke216" if smoke else "run216",
        "sha_pins": {"results-l204.json": SHA_RESULTS_L204,
                     "results-l204-cohort.json": SHA_RESULTS_L204_COHORT},
        "frozen_null": {
            "definition": "per-net grid-uniform null over the observed dyadic "
                          "denominator/magnitude structure (skeleton §5.1): per "
                          "observed reduced denominator d, nonzero reduced dyadics "
                          "k/d, gcd(|k|,d)=1, |k/d| <= observed max magnitude, "
                          "drawn without replacement at the observed per-"
                          "denominator multiplicity; sizes exact; no zeros "
                          "(zero_in_grid_W2 FALSE x24 + CO-2 0/60 carried)",
            "semantics": "the frozen FM-3 three_counts method (the artifact's own "
                         "semantics_note): ordered product triples from grid_w3^3 x "
                         "grid_W2^3 with sum zero and all products nonzero; per-draw "
                         "EXACT enumeration, never MC-approximated",
            "draw_count_per_net": D_PRIMARY,
            "lcg": {"a": LCG_A, "c": LCG_C, "mod": LCG_M, "seed": SEED_PRIMARY,
                    "draw_order": "nets canonical (record order); per net W2 then "
                                  "w3; denominators ascending; draws 1..10000 "
                                  "sequential; exactly-uniform index rejection "
                                  "(no modulo bias)"},
            "percentile_convention": "nearest-rank: the ceil(p*D)-th smallest draw",
            "full_enumeration_infeasible_declared": True,
            "ensemble_cardinality_order": "~10^20 per net",
        },
        "leg1": leg1_res,
        "leg2": {
            "per_net": stats,
            "verdict": verdict,
            "third_reading": third,
        },
        "alt_null_report_only": {
            "definition": "flat rat()-quantized null {k/256, 1<=|k|<=floor(M*256)} "
                          "(skeleton §5.3); REPORT-ONLY, never the verdict's basis",
            "draw_count_per_net": D_ALT,
            "lcg_seed": SEED_ALT,
            "per_net": alt,
        },
        "riders": [
            "ARITHMETIC-vs-ACTIVITY layer distinction (binding — never an "
            "activity-layer cancellation claim)",
            "POOLING BAN (per-net nulls, per-net counts, never pooled — each net "
            "calibrated against ITS OWN grid)",
            "the lambda195 CO-2 precondition carried (zero_in_grid_W2 FALSE x24 "
            "re-verified record + re-derived; w3 grids carry no zeros)",
            "lambda187 AT-THIS-SAMPLE scope rider",
            "f226537 never-structural-identity",
        ],
        "kill": [] if (leg1_res["ok"]) else ["leg1 reproduction failure"],
    }, {
        "stage": "smoke216" if smoke else "run216",
        "process_cpu_s": proc_cpu,
        "process_time_module_s": cpu,
        "wall_s": wall,
        "maxrss_kb": ru.ru_maxrss,
        "niceness": os.nice(0),
        "draws_primary": d_primary,
        "draws_alt": d_alt,
        "ceiling_cpu_s": CEILING_CPU_S,
        "python": sys.version.split()[0],
    }


def mode_smoke(outdir):
    results, cost = stage_run(outdir, smoke=True)
    path = os.path.join(outdir, "l216-smoke.json")
    write_json_atomic(path, results)
    write_json_atomic(os.path.join(outdir, "l216-smoke-cost.json"), cost)
    ok = results["leg1"]["ok"] and not results["kill"]
    print("SMOKE204-STYLE VERDICT: SMOKE216 " + ("ALL GREEN" if ok else "KILL"))
    print(json.dumps(cost, indent=1))
    return 0 if ok else 1


def mode_run(outdir):
    results, cost = stage_run(outdir, smoke=False)
    write_json_atomic(os.path.join(outdir, "results-l216.json"), results)
    write_json_atomic(os.path.join(outdir, "l216-cost.json"), cost)
    v = results["leg2"]["verdict"]["verdict"]
    print("LEG216 VERDICT:", v)
    print("leg1 ok:", results["leg1"]["ok"])
    print("process CPU s:", cost["process_cpu_s"], "of ceiling", CEILING_CPU_S)
    return 0 if results["leg1"]["ok"] else 1


def mode_wrapper():
    """The machine wrapper (§9). Snapshot shas -> fresh nice-19 subprocess re-run
    into an ISOLATED $TMPDIR outdir -> byte-compare results-l216.json ->
    structural compare l216-cost.json (timing keys excluded) -> re-hash the
    registered records -> l216-wrapper.json; the verdict DECLARED never silent."""
    t0 = time.process_time()
    reg_results = os.path.join(HERE, "results-l216.json")
    reg_cost = os.path.join(HERE, "l216-cost.json")
    sha_reg_results = sha256_file(reg_results)
    sha_reg_cost = sha256_file(reg_cost)
    rerun_dir = os.path.join(tempfile.gettempdir(), "l216-wrapper-rerun")
    os.makedirs(rerun_dir, exist_ok=True)
    for stale in ("results-l216.json", "l216-cost.json"):
        p = os.path.join(rerun_dir, stale)
        if os.path.exists(p):
            os.remove(p)
    env = dict(os.environ)
    env["L216_OUTDIR"] = rerun_dir
    proc = subprocess.run(
        ["nice", "-n", "19", sys.executable, os.path.abspath(__file__),
         "--mode", "run216", "--outdir", rerun_dir],
        cwd=HERE, env=env, capture_output=True, text=True)
    rr_results = os.path.join(rerun_dir, "results-l216.json")
    rr_cost = os.path.join(rerun_dir, "l216-cost.json")
    assert proc.returncode == 0, "WRAPPER KILL: rerun returncode " + str(proc.returncode)
    assert os.path.exists(rr_results) and os.path.exists(rr_cost), \
        "WRAPPER KILL: rerun outputs missing"
    sha_rr_results = sha256_file(rr_results)
    sha_rr_cost = sha256_file(rr_cost)
    # (a) byte-compare the results record — byte-identity expected (the schema
    # is timing-free BY DESIGN; the timing-class clause is VACUOUS on it):
    with open(reg_results, "rb") as f:
        b_reg = f.read()
    with open(rr_results, "rb") as f:
        b_rr = f.read()
    results_byte_identical = (b_reg == b_rr)
    n_diverging_keys = 0 if results_byte_identical else -1  # -1 = bytes differ
    # (b) structural compare of the cost ledger: timing/cost keys excluded:
    with open(reg_cost) as f:
        c_reg = json.load(f)
    with open(rr_cost) as f:
        c_rr = json.load(f)
    TIMING_KEYS = {"process_cpu_s", "process_time_module_s", "wall_s",
                   "maxrss_kb", "niceness"}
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
        elif a != b:
            diffs.append(path)

    structural(c_reg, c_rr, "")
    # (c) re-hash the registered records (the sha equality IS the restore
    # verification — the wrapper never writes the registered files):
    sha_reg_results_2 = sha256_file(reg_results)
    sha_reg_cost_2 = sha256_file(reg_cost)
    restored = (sha_reg_results == sha_reg_results_2
                and sha_reg_cost == sha_reg_cost_2)
    wrapper_cpu = time.process_time() - t0
    rr_cost_cpu = c_rr.get("process_cpu_s")
    verdict_pass = (results_byte_identical and not diffs and restored)
    out = {
        "lane": "lambda216/unit 232 — W16-X C1 T3-SIGNIFICANCE wrapper",
        "protocol": "snapshot sha256 -> isolated $TMPDIR nice-19 re-run -> "
                    "byte-compare results-l216.json (byte-identity expected: "
                    "the results schema is timing-free BY DESIGN, the "
                    "timing-class clause VACUOUS on it) -> structural compare "
                    "l216-cost.json (timing keys excluded) -> re-hash the "
                    "registered records -> verdict declared never silent",
        "snapshot_shas": {"results-l216.json": sha_reg_results,
                          "l216-cost.json": sha_reg_cost},
        "rerun_shas": {"results-l216.json": sha_rr_results,
                       "l216-cost.json": sha_rr_cost},
        "results_byte_identical": results_byte_identical,
        "n_diverging_keys_on_results": n_diverging_keys,
        "cost_ledger_structural_diffs": diffs,
        "cost_ledger_timing_keys_excluded": sorted(TIMING_KEYS),
        "registered_records_rehashed_byte_unchanged": restored,
        "rerun_dir": rerun_dir,
        "rerun_process_cpu_s": rr_cost_cpu,
        "wrapper_parent_cpu_s": wrapper_cpu,
        "cost_isolation": "the rerun's cost entries landed in the ISOLATED "
                          "rerun dir's own l216-cost.json, never the registered "
                          "ledger; post-registration verification compute, "
                          "recorded never silent",
        "verdict": "PASS" if verdict_pass else "FAIL",
        "first_invocation_note": "first invocation of this wrapper; a FAIL on a "
                                 "timing-class leaf would be corrected by a DATED "
                                 "executor addition never touching the registered "
                                 "record, the FAIL record preserved (lambda194 "
                                 "precedent)",
    }
    write_json_atomic(os.path.join(HERE, "l216-wrapper.json"), out)
    print("WRAPPER216 VERDICT:", out["verdict"])
    if not results_byte_identical:
        print("  results bytes DIFFER")
    if diffs:
        print("  cost structural diffs:", diffs[:10])
    print("  registered re-hashed byte-unchanged:", restored)
    return 0 if verdict_pass else 1


def main(argv):
    mode = "run216"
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
        outdir = os.environ.get("L216_OUTDIR", HERE)
    os.makedirs(outdir, exist_ok=True)
    if mode == "smoke216":
        return mode_smoke(outdir)
    if mode == "run216":
        return mode_run(outdir)
    if mode == "wrapper216":
        return mode_wrapper()
    print("unknown mode", mode)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
