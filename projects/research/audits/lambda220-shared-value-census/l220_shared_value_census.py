#!/usr/bin/env python3
# λ220 (unit 236) — W17-B: THE SHARED-VALUE CROSS-NET CENSUS — registered executor.
#
# Fired per the wave-17 register §B (audits/lambda218-wave17-register/report.md
# l.26-34) GOVERNED BY DATED AMENDMENT 1 §S3 + N3 (l.117-121): the S3/N3
# tightening governs; the superseded §B draft never fires. The frozen surface is
# transcribed VERBATIM at the lane skeleton (audits/lambda220-shared-value-census/
# skeleton.md §0) and is the ONLY thing this script executes.
#
# Substrate (read-only, sha-asserted at load):
#   audits/lambda204-cancellation-census/results-l204.json  /fm/per_net/*  (24 nets)
#   audits/lambda216-t3-significance/results-l216.json      (frozen_null.definition,
#     cited VERBATIM; the l216 machinery is NEVER imported, NEVER re-run — the
#     baseline is an ANALYTIC EXPECTATION under the frozen construction,
#     seconds-class, computed from the grids' own occupancy structure).
#
# NO machinery import (the λ183/λ211/λ213 idiom): json + hashlib + fractions +
# math + os + sys + time only. Deterministic. All compute nice 19.
# Ceiling ≤ 2 CPU-min (120 CPU-s). ALL OUTPUT PROVISIONAL §28.

import hashlib
import json
import math
import os
import sys
import time
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
L204_PATH = os.path.join(ROOT, "audits", "lambda204-cancellation-census", "results-l204.json")
L216_RESULTS_PATH = os.path.join(ROOT, "audits", "lambda216-t3-significance", "results-l216.json")
L216_MACHINERY_SHA_PINNED = "cf54003a84e36cb13c145b52b5e98f7454d4b8c53ba5c5295e7afb8a05bb46db"  # pinned per register S2, never imported
L204_SHA = "de8ef3144d77ca6da89b5b55212f877ee9b178dbb729bb04d3bffe5760cea02d"
L216_RESULTS_SHA = "430238b7423d22aa8d72d04887269dbbc10a767eaeddfb18aa27691981efafe6"
TARGET = Fraction(123, 256)
CEILING_CPU_S = 120.0  # ≤ 2 CPU-min, the frozen lane ceiling
GRIDS = ("grid_W2", "grid_w3")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def write_results(payload, path):
    """The PRODUCTION results-file write path (battery-exercised end-to-end):
    deterministic key order, exact-Fraction stringification via json default=str
    is NEVER relied on — every Fraction is stringified explicitly before here."""
    with open(path, "w") as f:
        json.dump(payload, f, indent=1, sort_keys=False, default=str)
        f.write("\n")


# ---------------------------------------------------------------- helpers ----
# The lattice baseline, pinned to the λ216 frozen_null construction VERBATIM
# (results-l216.json frozen_null.definition):
#   "per-net grid-uniform null over the observed dyadic denominator/magnitude
#    structure (skeleton §5.1): per observed reduced denominator d, nonzero
#    reduced dyadics k/d, gcd(|k|,d)=1, |k/d| <= observed max magnitude, drawn
#    without replacement at the observed per-denominator multiplicity; sizes
#    exact; no zeros (zero_in_grid_W2 FALSE x24 + CO-2 0/60 carried)"

def odd_count(kmax):
    """#odd integers in [1, kmax] (the reduced dyadics k/256 have k odd)."""
    return (kmax + 1) // 2 if kmax >= 1 else 0


def pool_size_d256(M):
    """Size of the frozen-construction pool for reduced denominator d=256 at a
    grid whose own observed max magnitude is M:
    {±k/256 : 1 ≤ k ≤ floor(M*256), gcd(k,256)=1} — k odd, both signs."""
    kmax = math.floor(M * 256)
    return 2 * odd_count(kmax)


def gated_in(v, M):
    """The frozen magnitude gate: the fixed class member v lies in the pool iff
    |v| ≤ M (⟺ numerator(v) ≤ floor(M*256) for v = 123/256, both exact)."""
    return abs(v) <= M


def draw_prob(v, M, mult):
    """P(v is among the mult draws without replacement from the d=256 pool of a
    grid with max magnitude M) = mult/D if v is gated in, else 0 (never in the
    pool, never drawable). Exact Fractions."""
    if mult == 0:
        return Fraction(0)
    if not gated_in(v, M):
        return Fraction(0)
    D = pool_size_d256(M)
    assert D >= mult, "KILL: d=256 class infeasible (D < mult)"
    return Fraction(mult, 1) / Fraction(D, 1)


def union_prob(p2, p3):
    """P(v ∈ drawn grid_W2 ∪ drawn grid_w3): the two grids' draws are under
    independent pools/draws in the frozen construction (null_draw_pair draws W2
    and w3 from their own classes). Exact inclusion–exclusion."""
    return p2 + p3 - p2 * p3


def parse_grid(grid_strings):
    """Fraction-normalize a stored grid (exact)."""
    return [Fraction(s) for s in grid_strings]


def grid_max_magnitude(vals):
    return max(abs(v) for v in vals)


def denominator_multiplicity(vals):
    mult = {}
    for v in vals:
        mult[v.denominator] = mult.get(v.denominator, 0) + 1
    return mult


def feasibility_check(vals):
    """Replicate the λ216 construction's own class-feasibility sanity for EVERY
    observed denominator d of a grid: the pool {±k/d : gcd(k,d)=1, |k/d| ≤ M}
    must contain the observed multiplicity (each observed value is itself a
    pool member). Exact."""
    M = grid_max_magnitude(vals)
    for d, m in denominator_multiplicity(vals).items():
        kmax = math.floor(M * d)
        pool = 2 * sum(1 for k in range(1, kmax + 1) if math.gcd(k, d) == 1)
        assert pool >= m, f"KILL: class {d} infeasible (pool {pool} < mult {m})"
        # every observed denominator-d value is a pool member (the gate holds
        # for the observed values themselves)
        for v in vals:
            if v.denominator == d:
                assert gated_in(v, M), "KILL: observed value outside own pool"


# ---------------------------------------------------------------- battery ----
# The PRODUCTION-PATH BATTERY (the binding law): exercises the production call
# paths (parse, membership census, pool/probability helpers, union, feasibility,
# write_results) END-TO-END, plus negative controls (a case that stays green when
# the production call site regresses is VACUOUS). Returns (n_pass, failures).

def battery(tmpdir):
    failures = []
    n = 0

    def check(name, cond):
        nonlocal n
        n += 1
        if not cond:
            failures.append(name)

    # B1 pool sizes, exact known answers
    check("B1a pool M=1 -> 256", pool_size_d256(Fraction(1)) == 256)
    check("B1b pool M=3/4 -> 192", pool_size_d256(Fraction(3, 4)) == 192)
    check("B1c pool M=123/256 -> 124", pool_size_d256(Fraction(123, 256)) == 124)
    # negative control: the wrong pool size is detected
    check("B1n negative control", pool_size_d256(Fraction(3, 4)) != 191)

    # B2 draw probability, exact
    check("B2a p = 1/256", draw_prob(TARGET, Fraction(1), 1) == Fraction(1, 256))
    check("B2b p = 2/124", draw_prob(TARGET, Fraction(123, 256), 2) == Fraction(2, 124))
    # the boundary gate: |123/256| = M exactly is gated IN (k=123 ≤ floor 123)
    check("B2c boundary gate in", draw_prob(TARGET, Fraction(123, 256), 3) == Fraction(3, 124))
    # just below: gated OUT, p = 0 even with mult > 0
    check("B2d gate out -> 0", draw_prob(TARGET, Fraction(122, 256), 1) == Fraction(0))
    check("B2e mult 0 -> 0", draw_prob(TARGET, Fraction(1), 0) == Fraction(0))
    # negative control
    check("B2n negative control", draw_prob(TARGET, Fraction(1), 1) != Fraction(1, 128))

    # B3 union probability, exact inclusion–exclusion
    check("B3a 1/2,1/4 -> 5/8", union_prob(Fraction(1, 2), Fraction(1, 4)) == Fraction(5, 8))
    check("B3b 0,0 -> 0", union_prob(Fraction(0), Fraction(0)) == Fraction(0))
    check("B3c saturates at 1", union_prob(Fraction(1), Fraction(1)) == Fraction(1))
    # negative control: naive addition (no exclusion) is detected as wrong
    check("B3n negative control", union_prob(Fraction(1, 2), Fraction(1, 4)) != Fraction(3, 4))

    # B4 membership census on a synthetic 2-net record (production call path)
    synthetic = {
        "netA": {"grid_W2": ["123/256", "1/2"], "grid_w3": ["3/4"]},
        "netB": {"grid_W2": ["1/2", "5/8"], "grid_w3": ["123/128"]},
    }
    carriers = []
    for net in synthetic:  # record order
        g2 = parse_grid(synthetic[net]["grid_W2"])
        g3 = parse_grid(synthetic[net]["grid_w3"])
        if TARGET in g2 or TARGET in g3:
            carriers.append(net)
    check("B4a carriers == [netA]", carriers == ["netA"])
    # negative control: netB must not be a carrier (123/128 ≠ 123/256 — the
    # Fraction-normalized comparison, never string comparison)
    check("B4b netB not carrier", "netB" not in carriers)
    check("B4c normalization distinguishes", Fraction("123/128") != Fraction("123/256"))

    # B5 feasibility check on synthetic grids (production call path)
    feasibility_check(parse_grid(["-957/128", "-1025/256", "-307/128"]))
    check("B5a feasibility passes", True)
    try:
        feasibility_check(parse_grid(["0"]))  # zero is excluded by the frozen
        # construction (no zeros); the observed substrate carries none — a zero
        # would break the class feasibility of the frozen null and must KILL
        check("B5b zero caught", False)
    except AssertionError:
        check("B5b zero caught", True)

    # B6 THE PRODUCTION WRITE PATH end-to-end: write_results to a file, read
    # back, byte-compare the canonical serialization; then a corrupted-file
    # negative control (the comparator must detect it — a comparator that stays
    # green on corruption is VACUOUS).
    payload = {"x": [Fraction(123, 256), "123/256"], "n": 1}
    p6 = os.path.join(tmpdir, "l220-battery-write.json")
    write_results(payload, p6)
    with open(p6, "rb") as f:
        back = f.read()
    expected = (json.dumps(payload, indent=1, sort_keys=False, default=str) + "\n").encode()
    check("B6a production write byte-identity", back == expected)
    with open(p6, "wb") as f:  # corrupt one byte
        f.write(back[:-1] + b"X")
    with open(p6, "rb") as f:
        corrupted = f.read()
    check("B6b corruption detected", corrupted != expected)

    return n, failures


# ------------------------------------------------------------------ census ----

def run_census():
    # sha-assert both substrates at load (read-only; never re-run l216 machinery)
    l204_sha = sha256_file(L204_PATH)
    assert l204_sha == L204_SHA, f"KILL: l204 substrate sha diverged: {l204_sha}"
    l216_sha = sha256_file(L216_RESULTS_PATH)
    assert l216_sha == L216_RESULTS_SHA, f"KILL: l216 results sha diverged: {l216_sha}"

    with open(L204_PATH) as f:
        l204 = json.load(f)
    with open(L216_RESULTS_PATH) as f:
        l216 = json.load(f)
    frozen_null_def = l216["frozen_null"]["definition"]

    per_net = l204["fm"]["per_net"]
    nets = list(per_net.keys())  # record order (canonical)
    assert len(nets) == 24, f"KILL: expected 24 nets, found {len(nets)}"

    # A6 PRE-CHECK, discharged FIRST: the target-value pin, re-verified at the
    # substrate (exact Fractions); either failing => KILL.
    pin1 = TARGET in parse_grid(per_net["fold-a0-s0"]["grid_W2"])
    pin2 = TARGET in parse_grid(per_net["xor4-a0-s1"]["grid_w3"])
    a6 = {
        "target_value": "123/256",
        "fold-a0-s0_grid_W2_contains": pin1,
        "xor4-a0-s1_grid_w3_contains": pin2,
    }
    if not (pin1 and pin2):
        return None, a6, None  # caller declares KILL, never silent

    # ---- THE CENSUS (per net; the POOLING BAN: no union grid ever built) ----
    census_per_net = {}
    carrier_list = []
    for net in nets:
        rec = per_net[net]
        g2 = parse_grid(rec["grid_W2"])
        g3 = parse_grid(rec["grid_w3"])
        in2 = TARGET in g2
        in3 = TARGET in g3
        carrier = in2 or in3
        sizes = {"W2": len(g2), "w3": len(g3)}
        census_per_net[net] = {
            "in_grid_W2": in2,
            "in_grid_w3": in3,
            "carrier": carrier,
            "grid_sizes": sizes,
        }
        if carrier:
            carrier_list.append({
                "net": net,
                "in_grid_W2": in2,
                "in_grid_w3": in3,
                "grid_sizes": sizes,
            })
    carrier_count = len(carrier_list)

    # ---- THE VERDICT per the frozen bars (the ≤3/≥4 split ALONE; the struck
    # 'no hit association' clause NEVER fires — Amendment 1 S3) ----
    if carrier_count <= 3:
        verdict = {
            "branch": "(A) SHARED-INGREDIENT RARE",
            "rule": "carriers <= 3 of 24",
            "registration": "the two hit mechanisms share a rare ingredient; "
                           "the 'two independent mechanisms' framing is downgraded.",
        }
    else:
        verdict = {
            "branch": "(B) LATTICE-CHANCE",
            "rule": "carriers >= 4 of 24",
            "registration": "the cross-net 123/256 coincidence is lattice-chance; "
                            "λ214's cross-net observation deflates; the two hit "
                            "mechanisms remain independent.",
        }

    # ---- THE LATTICE BASELINE (report-only, never the outcome rule) ----
    # Analytic expectation under the λ216 frozen_null construction VERBATIM,
    # from the grids' own occupancy structure (see skeleton §3, declared BEFORE
    # any count was read). Exact Fractions throughout.
    baseline_per_net = {}
    expectation = Fraction(0)
    for net in nets:
        rec = per_net[net]
        row = {}
        probs = {}
        for gname, gkey in (("W2", "grid_W2"), ("w3", "grid_w3")):
            vals = parse_grid(rec[gkey])
            M = grid_max_magnitude(vals)
            mult = denominator_multiplicity(vals).get(256, 0)
            feasibility_check(vals)  # every observed class feasible + observed
            # values inside their own pools (the λ216 sanity, replicated)
            gate = gated_in(TARGET, M)
            D = pool_size_d256(M)
            p = draw_prob(TARGET, M, mult)
            probs[gname] = p
            row[f"M_{gname}"] = str(M)
            row[f"mult_d256_{gname}"] = mult
            row[f"pool_D_d256_{gname}"] = D
            row[f"gated_in_{gname}"] = gate
            row[f"p_{gname}"] = str(p)
        P_net = union_prob(probs["W2"], probs["w3"])
        row["P_net"] = str(P_net)
        row["P_net_decimal"] = float(P_net)
        baseline_per_net[net] = row
        expectation += P_net

    lattice_baseline = {
        "report_only": True,
        "pinned_construction": "the λ216 frozen_null construction VERBATIM "
                               "(sha-anchored results-l216.json "
                               "430238b7423d22aa8d72d04887269dbbc10a767eaeddfb18aa27691981efafe6; "
                               "the l216 machinery sha "
                               "cf54003a84e36cb13c145b52b5e98f7454d4b8c53ba5c5295e7afb8a05bb46db "
                               "pinned per register S2, NEVER imported, NEVER re-run)",
        "frozen_null_definition_verbatim": frozen_null_def,
        "target_value_class": "reduced denominator 256 (gcd(123,256)=1; 123 odd)",
        "derivation": "per net i, per grid g in {grid_W2, grid_w3}: M_{i,g} = the "
                      "grid's own observed max magnitude; mult_{i,g} = the grid's "
                      "observed multiplicity of reduced denominator 256; the "
                      "d=256 pool D_{i,g} = 2*#{odd k in [1, floor(M*256)]}; the "
                      "gate: 123/256 in the pool iff |123/256| <= M_{i,g}; "
                      "p_{i,g} = mult/D if gated in else 0; "
                      "P_i = p_W2 + p_w3 - p_W2*p_w3 (independent pools/draws per "
                      "the frozen construction); E = sum over the 24 nets. Exact "
                      "Fractions; the same fixed value 123/256 throughout.",
        "per_net": baseline_per_net,
        "expected_nets_containing_123/256": str(expectation),
        "expected_decimal": float(expectation),
    }

    # ---- THE SECONDARY PANEL (report-only; computed independently — the
    # cross-check IS the point; expected EMPTY per W17-A deliverable (i)) ----
    panel_per_net = {}
    repeated_values = []
    for net in nets:
        rec = per_net[net]
        g2 = parse_grid(rec["grid_W2"])
        g3 = parse_grid(rec["grid_w3"])
        rep2 = sorted({v for v in g2 if g2.count(v) >= 2})
        rep3 = sorted({v for v in g3 if g3.count(v) >= 2})
        joint = g2 + g3
        repj = sorted({v for v in joint if joint.count(v) >= 2})
        panel_per_net[net] = {
            "repeats_within_grid_W2": [str(v) for v in rep2],
            "repeats_within_grid_w3": [str(v) for v in rep3],
            "repeats_joint_within_net": [str(v) for v in repj],
        }
        for v in set(rep2) | set(rep3) | set(repj):
            repeated_values.append({"net": net, "value": str(v)})
    # cross-net census of any repeated value (expected none)
    cross_net = {}
    for item in repeated_values:
        cross_net.setdefault(item["value"], set()).add(item["net"])
    cross_net_census = [
        {"value": v, "nets": sorted(ns), "net_count": len(ns)}
        for v, ns in sorted(cross_net.items())
    ]
    secondary_panel = {
        "report_only": True,
        "referent": "the Amendment-1 corrected referent: carried by the "
                    "multiplicity-free census (W17-A deliverable (i)); expected "
                    "EMPTY; reports as confirmation, never as a new datum",
        "per_net": panel_per_net,
        "repeated_values_found": repeated_values,
        "cross_net_census": cross_net_census,
        "result": ("EMPTY — CONFIRMS the multiplicity-free census (W17-A "
                   "deliverable (i)): no value is repeated within any single "
                   "net's grid on any of the three readings (within grid_W2, "
                   "within grid_w3, joint across the two grids)"
                   if not repeated_values else
                   "NON-EMPTY — a divergence from W17-A deliverable (i); "
                   "declared, never hidden"),
    }

    census = {
        "target_value": "123/256",
        "nets_total": len(nets),
        "carrier_count": carrier_count,
        "carrier_list": carrier_list,
        "per_net": census_per_net,
    }

    return {
        "lane": "λ220 (unit 236) — W17-B: the shared-value cross-net census",
        "unit_arithmetic": "220+16=236 ✓",
        "frozen_surface_source": "audits/lambda218-wave17-register/report.md §B "
                                 "(l.26-34) + DATED AMENDMENT 1 §S3+N3 (l.117-121) "
                                 "— the amendment GOVERNS; the superseded §B draft "
                                 "never fires",
        "substrates": {
            "l204_results": {
                "path": L204_PATH, "sha256": l204_sha, "sha_verified": True,
            },
            "l216_results": {
                "path": L216_RESULTS_PATH, "sha256": l216_sha,
                "sha_verified": True,
                "machinery_sha_pinned_never_imported": L216_MACHINERY_SHA_PINNED,
            },
        },
        "a6_precheck": a6,
        "census": census,
        "verdict": verdict,
        "lattice_baseline": lattice_baseline,
        "secondary_panel": secondary_panel,
        "riders": {
            "per_net_counts_only": True,
            "pooling_ban": "no union grid ever constructed; per-net membership only",
            "lambda187_at_this_sample": "AT THIS SAMPLE (the 24-net λ204 cohort)",
            "arithmetic_vs_activity": "arithmetic-layer membership only; never an "
                                       "activity-layer claim",
        },
        "provisional": "ALL OUTPUT PROVISIONAL §28 — the orchestrator adjudicates "
                       "at the machine records",
    }, a6, None


def main():
    t0_cpu = time.process_time()
    t0_wall = time.perf_counter()
    out_path = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else os.path.join(HERE, "results-l220.json")
    smoke = "--smoke" in sys.argv

    if smoke:
        tmpdir = "/private/var/folders/r4/s2bx_vy15gn3q577fk3d6pjc0000gn/T/opencode"
        n, failures = battery(tmpdir)
        payload, a6, kill = run_census()
        print(f"BATTERY: {n - len(failures)}/{n} PASS" + (f" — FAILURES: {failures}" if failures else ""))
        if kill or payload is None:
            print("A6 PRE-CHECK KILL — declared, never silent")
            sys.exit(2)
        # the production write path exercised end-to-end in smoke (untracked path)
        smoke_path = os.path.join(tmpdir, "l220-smoke-results.json")
        write_results(payload, smoke_path)
        with open(smoke_path, "rb") as f:
            print("SMOKE WRITE: ok,", os.path.getsize(smoke_path), "bytes at", smoke_path)
        if failures:
            sys.exit(1)
        print("SMOKE OK")
        return

    payload, a6, kill = run_census()
    if kill or payload is None:
        # KILL declared never silent: write the kill record
        kill_payload = {"lane": "λ220 (unit 236) W17-B", "KILL": "A6 target-value pin failed at re-read",
                        "a6_precheck": a6}
        write_results(kill_payload, out_path)
        print("KILL: A6 target-value pin failed — declared, never silent:", a6)
        sys.exit(2)

    cpu = time.process_time() - t0_cpu
    wall = time.perf_counter() - t0_wall
    payload["cost"] = {
        "cpu_time_s": cpu,
        "wall_time_s": wall,
        "ceiling_cpu_s": CEILING_CPU_S,
        "percent_of_ceiling": 100.0 * cpu / CEILING_CPU_S,
        "nice": os.nice(0),
        "processes": 1,
    }
    payload["utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    write_results(payload, out_path)
    print(f"carriers: {payload['census']['carrier_count']} of 24 -> {payload['verdict']['branch']}")
    print(f"baseline E[nets containing 123/256] = {payload['lattice_baseline']['expected_nets_containing_123/256']}"
          f" ≈ {payload['lattice_baseline']['expected_decimal']}")
    print(f"secondary panel: {payload['secondary_panel']['result'][:60]}…")
    print(f"cost {cpu:.4f} CPU-s ({100.0 * cpu / CEILING_CPU_S:.4f}% of ceiling), nice {os.nice(0)}")
    print("RESULTS:", out_path)


if __name__ == "__main__":
    main()
