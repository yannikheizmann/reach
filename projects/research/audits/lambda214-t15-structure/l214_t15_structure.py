#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""l214_t15_structure.py — λ214 (unit 230) W16-F T15-STRUCTURE executor.

The registered executor for the wave-16 register DATED AMENDMENT 1 §E lane
(audits/lambda214-t15-structure/report.md — the skeleton GOVERNS):

  * re-enumerates the λ204 T = 15 full-matrix |A| = 3 zero-sum product
    triples from the STORED grid strings (grid_W2 / grid_w3, exact
    Fractions, ≤ 5,832 ordered tuples/net) — the reproduction clause;
  * classifies every hit's identity vs the λ204-recorded structures
    (fold-a0-s0: (−2a, a, a) at a = c·123/256; xor4-a0-s1:
    {−3075/32768, 1107/65536, 5043/65536}) — the KILL clauses;
  * corroborates the frozen Lemma F (forced (−2a, a, a) stratum from a
    ratio-(−2) pair in G_W2): M1 the ratio pair, M2 the 3·|G_w3| forced
    hits present with the exact family products, M3 completeness (the
    family IS the net's whole hit set);
  * corroborates the xor4 shared-factor web (123·(9+41) = 150·41) and the
    cohort-wide Lemma-F-contrapositive corollary (zero-hit nets carry no
    ratio-(−2) W2 pair);
  * writes results-l214.json (ATOMIC, TIMING-FREE BY DESIGN — byte
    comparable under the wrapper) + l214-cost.json (the isolated cost
    ledger; the timing keys are declared inside it).

Pure stdlib (json + fractions); the λ204 substrate record is sha-pinned
at load; NO repo imports (asserted at run end). One process, nice 19.
"""

import argparse
import hashlib
import itertools
import json
import os
import sys
import time
from fractions import Fraction

LANE = "λ214 (unit 230) W16-F T15-STRUCTURE"
SUBSTRATE_REL = os.path.join(
    "audits", "lambda204-cancellation-census", "results-l204.json"
)
SUBSTRATE_SHA256 = (
    "de8ef3144d77ca6da89b5b55212f877ee9b178dbb729bb04d3bffe5760cea02d"
)
FOLD = "fold-a0-s0"
XOR4 = "xor4-a0-s1"
FOLD_V = Fraction(123, 256)  # the ratio-pair seed v (−2v = −123/128)
XOR4_TARGET_PRODUCTS = sorted(
    [Fraction(-3075, 32768), Fraction(1107, 65536), Fraction(5043, 65536)]
)
# the co1 min|Σ| cells recorded in the λ204 record (the §14 surprise input)
CO1_CELLS = ["xor4-a0-s1|15,19", "xor4-a0-s1|16,20"]

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(os.path.dirname(SCRIPT_DIR))

CAUTIONARY_PREMISE = (
    "C1 T3-SIGNIFICANCE (λ216/232) LANDED and was ADJUDICATED (d5b9612): "
    "NOT-STRUCTURED — the T=15 coincidences calibrate as GRID-CHANCE at "
    "the per-net grid-uniform null (xor4-a0-s1's 6 below its p95 of 9; "
    "fold's 9 in the explicit-open middle band; the alternative null "
    "agrees). The mechanism derivation proceeds under the GRID-CHANCE "
    "PRIOR, never an enrichment premise. Lemma F registers a deterministic "
    "grid-level mechanism for the hits' FAMILY FORM — compatible with, and "
    "explanatory of, C1's calibration; it does NOT claim the ratio pair is "
    "rare, trained-forced, or task-caused. C1's LEG-1 datum is the standing "
    "context (the family one-seed concentration — seed-specific, never "
    "task-forced). C1's null is NEVER re-derived here."
)

RIDERS = {
    "arithmetic_layer_only": (
        "the FM legs measure the ARITHMETIC layer ONLY — never an "
        "activity-layer cancellation claim (λ204's binding distinction)"
    ),
    "site_class_rider": (
        "neither the W13-C kink-site L2 class nor the combo-site L1 "
        "class — arithmetic value-grid coincidences, no site class at all"
    ),
    "per_net_counts_only_pooling_ban": (
        "per-net counts only; NO union grid, NO pooled count, NO "
        "cross-net identity anywhere (the λ195 cohort-union caution)"
    ),
    "lambda187_at_this_sample": (
        "cohort-scoped (the frozen 24-net frame) and grid-scoped (the "
        "stored grids); never a general statement beyond the frame"
    ),
    "identity_grade_not_cost_grade": (
        "λ190: identity-grade is not cost-grade; f226537: byte-identity "
        "claims against pinned files only"
    ),
}


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def fstr(x):
    return str(x)


def parse_grid(strings):
    return [Fraction(s) for s in strings]


def reenumerate(gw3, gW2):
    """The frozen FM-3 prose semantics: ALL ordered tuples
    (c0,c1,c2,u0,u1,u2) ∈ G_w3³ × G_W2³; keep those with ALL products
    c_k·u_k ≠ 0 AND Σ_k c_k·u_k = 0. Exact Fractions throughout."""
    hits = []
    n_checked = 0
    n_nonzero_products = 0
    for c in itertools.product(gw3, repeat=3):
        for u in itertools.product(gW2, repeat=3):
            n_checked += 1
            p0 = c[0] * u[0]
            p1 = c[1] * u[1]
            p2 = c[2] * u[2]
            if p0 == 0 or p1 == 0 or p2 == 0:
                continue
            n_nonzero_products += 1
            if p0 + p1 + p2 == 0:
                hits.append((c, u, (p0, p1, p2)))
    return hits, n_checked, n_nonzero_products


def ratio_pairs(gW2):
    """All unordered pairs {v, −2v} fully contained in G_W2 (per net)."""
    s = set(gW2)
    pairs = set()
    for v in s:
        w = -2 * v
        if w in s:
            pairs.add(tuple(sorted([v, w])))
    return sorted(pairs)


def forced_family_tuples(gw3, v):
    """Lemma F's forced family on (gw3, v): every c ∈ G_w3 with the three
    placements of (−2v, v, v) across the u-slots → 3·|G_w3| ordered hits,
    products (−2a, a, a) at a = c·v."""
    fam = {}
    placements = sorted(set(itertools.permutations((-2 * v, v, v))))
    for c in gw3:
        a = c * v
        for u in placements:
            fam[((c, c, c), u)] = a
    return fam, placements


def hit_key(c, u):
    return (tuple(fstr(x) for x in c), tuple(fstr(x) for x in u))


def classify_fold_hit(products, gw3, v):
    """K-identity-fold: products multiset exactly (−2a, a, a) with
    a = c·v for some c ∈ gw3."""
    ps = sorted(products)
    for c in gw3:
        a = c * v
        if ps == sorted([-2 * a, a, a]):
            return True, a
    return False, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--outdir",
        default=SCRIPT_DIR,
        help="output directory (default: the lane directory)",
    )
    ap.add_argument(
        "--smoke",
        action="store_true",
        help="1-net bring-up check (fold-a0-s0 only, scratch, NO writes)",
    )
    args = ap.parse_args()

    t0_cpu = time.process_time()
    t0_wall = time.monotonic()

    # --- load + sha-assert the substrate (READ-ONLY, never written) ---
    substrate_path = os.path.join(REPO_ROOT, SUBSTRATE_REL)
    actual_sha = sha256_file(substrate_path)
    if actual_sha != SUBSTRATE_SHA256:
        sys.exit("FATAL: substrate sha mismatch: %s" % actual_sha)
    with open(substrate_path, "r") as f:
        rec = json.load(f)
    fm = rec["fm"]
    per_net = fm["per_net"]
    fm3_per_net = fm["fm3"]["per_net"]
    nets = sorted(per_net.keys())
    if len(nets) != 24 or sorted(fm3_per_net.keys()) != nets:
        sys.exit("FATAL: unexpected cohort shape")

    grids = {}
    zero_rederived = {}
    record_zero = {}
    for n in nets:
        block = per_net[n]
        gw3 = parse_grid(block["grid_w3"])
        gW2 = parse_grid(block["grid_W2"])
        grids[n] = (gw3, gW2)
        zero_rederived[n] = any(x == 0 for x in gW2)
        record_zero[n] = block.get("zero_in_grid_W2")

    # --- the smoke bring-up (fold-a0-s0 ONLY, scratch, NO writes) ---
    if args.smoke:
        gw3, gW2 = grids[FOLD]
        hits, n_checked, _ = reenumerate(gw3, gW2)
        all_in = all(classify_fold_hit(p, gw3, FOLD_V)[0] for _, _, p in hits)
        fam, _ = forced_family_tuples(gw3, FOLD_V)
        forced_keys = {hit_key(c, u) for (c, u) in fam.keys()}
        hit_keys = {hit_key(c, u) for c, u, _ in hits}
        complete = hit_keys == forced_keys
        ok = len(hits) == 9 and all_in and complete
        print(
            "SMOKE fold-a0-s0: tuples_checked=%d T3_reenum=%d "
            "all_in_family=%s M3_complete=%s"
            % (n_checked, len(hits), all_in, complete)
        )
        print("SMOKE %s" % ("PASS" if ok else "FAIL"))
        assert_no_repo_imports()
        sys.exit(0 if ok else 1)

    # --- the 24-net re-enumeration (K-count) ---
    reenum = {}
    hits_by_net = {}
    for n in nets:
        gw3, gW2 = grids[n]
        hits, n_checked, n_nz = reenumerate(gw3, gW2)
        hits_by_net[n] = hits
        rec_T3 = fm3_per_net[n]["T3"]
        reenum[n] = {
            "T3_reenum": len(hits),
            "record_T3": rec_T3,
            "matches": len(hits) == rec_T3,
            "tuples_checked": n_checked,
            "tuples_all_products_nonzero": n_nz,
        }
    sum_reenum = sum(reenum[n]["T3_reenum"] for n in nets)
    all_per_net_match = all(reenum[n]["matches"] for n in nets)
    k_count_kill = (sum_reenum != 15) or (not all_per_net_match)

    # --- zero_in_grid_W2 re-derivation (the semantics-coincidence leg) ---
    zero_semantics = {
        n: {
            "rederived_zero_in_grid_W2": zero_rederived[n],
            "record_zero_in_grid_W2": record_zero[n],
            "coincides": (zero_rederived[n] == record_zero[n]),
        }
        for n in nets
    }
    zero_all_false = all(not zero_rederived[n] for n in nets)
    zero_all_coincide = all(zero_semantics[n]["coincides"] for n in nets)

    kill = None

    # --- fold-a0-s0 identity classification (K-identity-fold) ---
    fold_gw3, fold_gW2 = grids[FOLD]
    fold_hits = hits_by_net[FOLD]
    fold_class = []
    fold_all_in_family = True
    for c, u, p in fold_hits:
        ok, a = classify_fold_hit(p, fold_gw3, FOLD_V)
        fold_class.append(
            {
                "c": [fstr(x) for x in c],
                "u": [fstr(x) for x in u],
                "products": [fstr(x) for x in p],
                "products_sorted": [fstr(x) for x in sorted(p)],
                "in_family": ok,
                "a": fstr(a) if ok else None,
            }
        )
    fold_all_in_family = all(h["in_family"] for h in fold_class)
    k_identity_fold_kill = not fold_all_in_family

    # --- xor4-a0-s1 identity classification (K-identity-xor4) ---
    xor4_gw3, xor4_gW2 = grids[XOR4]
    xor4_hits = hits_by_net[XOR4]
    target_sorted = [fstr(x) for x in XOR4_TARGET_PRODUCTS]
    xor4_class = []
    xor4_all_in_web = True
    for c, u, p in xor4_hits:
        ps = [fstr(x) for x in sorted(p)]
        ok = ps == target_sorted
        xor4_class.append(
            {
                "c": [fstr(x) for x in c],
                "u": [fstr(x) for x in u],
                "products": [fstr(x) for x in p],
                "products_sorted": ps,
                "in_recorded_web": ok,
            }
        )
    xor4_all_in_web = all(h["in_recorded_web"] for h in xor4_class)
    k_identity_xor4_kill = not xor4_all_in_web

    if k_count_kill:
        kill = "K-count: sum=%d (≠ 15) or per-net mismatch" % sum_reenum
    elif k_identity_fold_kill:
        kill = "K-identity-fold: a fold-a0-s0 hit outside the (−2a,a,a) family"
    elif k_identity_xor4_kill:
        kill = "K-identity-xor4: an xor4-a0-s1 hit outside the recorded web"

    # --- Lemma F corroboration (M1 / M2 / M3) ---
    fold_pairs = ratio_pairs(fold_gW2)
    m1_pair_present = any(
        sorted([FOLD_V, -2 * FOLD_V]) == list(p) for p in fold_pairs
    )
    m1_pair_unique = len(fold_pairs) == 1
    fam, placements = forced_family_tuples(fold_gw3, FOLD_V)
    forced_count = len(fam)  # 3 · |G_w3|
    m2_expected = 3 * len(fold_gw3)
    hit_set = {hit_key(c, u) for c, u, _ in fold_hits}
    forced_keys = {hit_key(c, u) for (c, u) in fam.keys()}
    m2_all_present = forced_keys <= hit_set
    # every forced hit's products are exactly (−2a, a, a) at a = c·v
    m2_products_exact = True
    for c, u, p in fold_hits:
        if hit_key(c, u) in forced_keys:
            cc = c[0]
            a = cc * FOLD_V
            if sorted(p) != sorted([-2 * a, a, a]):
                m2_products_exact = False
    m3_complete = hit_set == forced_keys
    m3_outside = len(hit_set - forced_keys)

    lemma_F = {
        "statement": (
            "If ∃ v ∈ G_W2 with −2v ∈ G_W2, then for every c ∈ G_w3 and "
            "every placement of (−2v, v, v) across the three u-slots: "
            "Σ_k c·u_k = c·(−2v+v+v) = 0 with all products nonzero — "
            "≥ 3·|G_w3| ordered hits, all in the (−2a, a, a) family at "
            "a = c·v. Proof: distributivity in Q — one line, exact."
        ),
        "M1_ratio_pair": {
            "v": fstr(FOLD_V),
            "minus_2v": fstr(-2 * FOLD_V),
            "present_in_grid_W2": m1_pair_present,
            "unique_ratio_pair_on_net": m1_pair_unique,
            "ratio_pairs_on_net": [[fstr(x) for x in p] for p in fold_pairs],
        },
        "M2_forced_hits": {
            "forced_count_expected": m2_expected,
            "forced_count_found": forced_count,
            "all_forced_tuples_present_in_reenum": m2_all_present,
            "forced_products_exactly_family": m2_products_exact,
        },
        "M3_completeness": {
            "hit_set_equals_family": m3_complete,
            "hits_outside_family": m3_outside,
        },
    }
    lemma_F_verified = (
        m1_pair_present
        and m1_pair_unique
        and (forced_count == m2_expected)
        and m2_all_present
        and m2_products_exact
        and m3_complete
        and (m3_outside == 0)
    )

    # --- the xor4 shared-factor web corroboration (reproduction-grade) ---
    web_identity = 123 * (9 + 41) == 150 * 41  # exact integers
    # each recorded product ↔ a unique (c,u) grid pair on the stored grids
    pair_for_product = {}
    unique_pairs = True
    for p_target in XOR4_TARGET_PRODUCTS:
        found = [
            (c, u)
            for c in xor4_gw3
            for u in xor4_gW2
            if c * u == p_target
        ]
        if len(found) != 1:
            unique_pairs = False
        pair_for_product[fstr(p_target)] = (
            [fstr(x) for x in found[0]] if len(found) == 1 else None
        )
    xor4_product_multisets = {
        tuple(h["products_sorted"]) for h in xor4_class
    }
    xor4_one_multiset = len(xor4_product_multisets) == 1
    xor4_orderings = len(xor4_class)
    xor4_pairs = ratio_pairs(xor4_gW2)
    xor4_web = {
        "integer_identity_123_9_41_eq_150_41": web_identity,
        "identity_as_integers": "123*(9+41) = 6150 = 150*41",
        "product_to_unique_grid_pair": pair_for_product,
        "each_product_unique_pair": unique_pairs,
        "single_product_multiset": xor4_one_multiset,
        "ordered_hits_found": xor4_orderings,
        "orderings_expected_3_factorial": 6,
        "ratio_minus_2_pairs_in_xor4_W2": [
            [fstr(x) for x in p] for p in xor4_pairs
        ],
        "no_ratio_minus_2_pair_in_xor4_W2": len(xor4_pairs) == 0,
    }
    xor4_web_verified = (
        web_identity
        and unique_pairs
        and xor4_one_multiset
        and xor4_orderings == 6
        and len(xor4_pairs) == 0
    )

    # --- cohort-wide Lemma-F-contrapositive corollary (per net) ---
    per_net_pairs = {}
    corollary_holds = True
    for n in nets:
        pairs = ratio_pairs(grids[n][1])
        per_net_pairs[n] = [[fstr(x) for x in p] for p in pairs]
        # Lemma F contrapositive: a zero-hit net cannot carry a ratio pair
        if reenum[n]["T3_reenum"] == 0 and len(pairs) > 0:
            corollary_holds = False
        # and any ratio-pair net must host ≥ 3·|G_w3| hits
        if len(pairs) > 0 and reenum[n]["T3_reenum"] < 3 * len(grids[n][0]):
            corollary_holds = False
    nets_with_pairs = sorted(n for n in nets if per_net_pairs[n])

    # --- observations (recorded never pooled, never verdict-bearing) ---
    observations = {
        "shared_value_123_256": (
            "123/256 appears in fold-a0-s0's grid_W2 AND xor4-a0-s1's "
            "grid_w3 — a cross-net shared lattice value, RECORDED as an "
            "observation only, never pooled (POOLING BAN)"
        ),
        "co1_min_abs_coincidence": {
            "note": (
                "the re-derived xor4 hit-product −3075/32768 coincides "
                "with the record's co1 per_pair_min_abs cells — the "
                "λ204 record's OWN CO-1 min|Σ| slice; recorded as the "
                "skeleton §14 surprise, never silent, never pooled"
            ),
            "co1_cells": {
                k: rec["co1"]["route_record"]["per_pair_min_abs"][k]
                for k in CO1_CELLS
                if k in rec["co1"]["route_record"]["per_pair_min_abs"]
            },
        },
    }

    # --- the bars block (frozen §1 + §4 outcome rule) ---
    reproduction_pass = kill is None
    if reproduction_pass and lemma_F_verified:
        mechanism = "MECHANISM-PROVED"
    else:
        mechanism = "NOT-FOUND"
    bars = {
        "object": (
            "the 15 full-matrix |A|≥2 zero-sum triples' structure (λ204): "
            "parametrize fold-a0-s0's 9 and xor4-a0-s1's 6; test "
            "PARAMETRIZED STRATUM vs scattered accident"
        ),
        "REPRODUCTION": "PASS" if reproduction_pass else "KILL",
        "REPRODUCTION_detail": {
            "K_count_sum_reenum": sum_reenum,
            "K_count_all_per_net_match": all_per_net_match,
            "K_identity_fold_all_in_family": fold_all_in_family,
            "K_identity_xor4_all_in_web": xor4_all_in_web,
            "zero_in_grid_W2_rederived_false_x24": zero_all_false,
            "zero_in_grid_W2_all_coincide_with_record": zero_all_coincide,
            "kill": kill,
        },
        "MECHANISM": mechanism,
        "MECHANISM_detail": {
            "outcome_rule": (
                "(i) MECHANISM-PROVED iff Lemma F's hypothesis and "
                "conclusion verify EXACTLY on the stored grids (the "
                "ratio pair present; all 3·|G_w3| = 9 forced hits present "
                "with products exactly (−2a,a,a) at a = c·123/256) — the "
                "family derivable from the stored grids' dyadic structure "
                "by exact arithmetic, a forced-structure lemma with "
                "completeness; (ii) NOT-FOUND otherwise (any KILL fired "
                "or the forced family fails to verify)"
            ),
            "lemma_F_verified": lemma_F_verified,
            "honest_scoping": (
                "forced-AT-THE-GRID-LEVEL: given the net's realized dyadic "
                "values the hits follow by arithmetic necessity; the grids' "
                "ratio CONTENT from dyadic membership alone is the "
                "ENRICHMENT premise, EXCLUDED by the C1 grid-chance prior"
            ),
        },
        "cautionary_premise": CAUTIONARY_PREMISE,
        "riders": RIDERS,
        "ceiling": "≤ 4 CPU-min all-in (240 CPU-s), nice 19, one process",
    }

    # --- the results record (TIMING-FREE BY DESIGN; atomic write) ---
    results = {
        "lane": LANE,
        "substrate": {
            "path": SUBSTRATE_REL,
            "sha256": actual_sha,
            "sha_pinned": SUBSTRATE_SHA256,
            "sha_matches": actual_sha == SUBSTRATE_SHA256,
        },
        "semantics": {
            "definition": (
                "ordered tuples (c0,c1,c2,u0,u1,u2) ∈ G_w3³ × G_W2³ from "
                "the STORED grid strings parsed as exact Fractions; keep "
                "all c_k·u_k ≠ 0 AND Σ_k c_k·u_k = 0 (the frozen FM-3 "
                "prose semantics)"
            ),
            "coincidence_note": (
                "the λ204 method's third-slot-only convention coincides "
                "with the frozen prose IFF 0 ∉ G_n(W2); zero_in_grid_W2 "
                "re-derived FALSE ×24 from the grids and matching the "
                "record's stored property — the two readings coincide "
                "cohort-wide"
            ),
        },
        "reenumeration_per_net": reenum,
        "zero_in_grid_W2_recheck": zero_semantics,
        "hits": {
            FOLD: sorted(
                fold_class,
                key=lambda h: (tuple(h["c"]), tuple(h["u"])),
            ),
            XOR4: sorted(
                xor4_class,
                key=lambda h: (tuple(h["c"]), tuple(h["u"])),
            ),
        },
        "lemma_F": lemma_F,
        "xor4_shared_factor_web": xor4_web,
        "cohort_corollary": {
            "statement": (
                "by Lemma F's contrapositive at the stored grids: every "
                "net with a ratio-(−2) W2 pair must host ≥ 3·|G_w3| "
                "hits; the zero-hit nets therefore carry no ratio-(−2) "
                "W2 pair — checked mechanically PER NET, never pooled"
            ),
            "per_net_ratio_minus_2_pairs": per_net_pairs,
            "nets_with_ratio_pairs": nets_with_pairs,
            "corollary_holds": corollary_holds,
        },
        "observations": observations,
        "bars": bars,
        "kill": kill,
        "no_repo_imports_asserted": True,  # asserted BEFORE this write, below
    }

    # NO repo imports — asserted BEFORE the record is written (a failure
    # aborts with no results record on disk; the flag above is then honest)
    assert_no_repo_imports()

    outdir = os.path.abspath(args.outdir)
    os.makedirs(outdir, exist_ok=True)
    results_path = os.path.join(outdir, "results-l214.json")
    tmp_path = results_path + ".tmp"
    with open(tmp_path, "w") as f:
        json.dump(results, f, indent=2, sort_keys=True)
        f.write("\n")
    os.replace(tmp_path, results_path)

    # --- the cost ledger (isolated; the ONLY timing-bearing record) ---
    t1_cpu = time.process_time()
    t1_wall = time.monotonic()
    cost = {
        "lane": LANE,
        "stage": "registered run (one process)",
        "cpu_time_s": round(t1_cpu - t0_cpu, 6),
        "wall_time_s": round(t1_wall - t0_wall, 6),
        "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "nice": os.nice(0),
        "ceiling_cpu_s": 240,
        "ceiling_note": "≤ 4 CPU-min all-in, nice 19, one process",
        "timing_class_keys": [
            "cpu_time_s",
            "wall_time_s",
            "utc",
        ],
    }
    cost_path = os.path.join(outdir, "l214-cost.json")
    tmp_path = cost_path + ".tmp"
    with open(tmp_path, "w") as f:
        json.dump(cost, f, indent=2, sort_keys=True)
        f.write("\n")
    os.replace(tmp_path, cost_path)

    assert_no_repo_imports()

    print("results: %s" % results_path)
    print("REPRODUCTION=%s MECHANISM=%s kill=%s" % (
        bars["REPRODUCTION"], bars["MECHANISM"], kill))
    print("cpu_time_s=%.6f" % cost["cpu_time_s"])


def assert_no_repo_imports():
    """Assert NO repo module was imported (pure stdlib only). __main__
    itself (this script) is the sole permitted repo file."""
    for name, mod in sorted(sys.modules.items()):
        if name == "__main__":
            continue
        path = getattr(mod, "__file__", None)
        if not path:
            continue
        if os.path.abspath(path).startswith(REPO_ROOT + os.sep):
            sys.exit("FATAL: repo module imported: %s (%s)" % (name, path))


if __name__ == "__main__":
    main()
