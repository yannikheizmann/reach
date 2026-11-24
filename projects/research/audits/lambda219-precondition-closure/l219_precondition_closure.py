#!/usr/bin/env python3
"""λ219 (unit 235) — W17-A THE PRECONDITION-CLOSURE REGISTRATION (the executor).

Fired per the wave-17 register DATED AMENDMENT 1 K1 (the amendment GOVERNS;
the superseded register §A draft never fires). The λ212/W16-D
decided-by-the-frozen-record idiom: a REGISTRATION, decided by the frozen
record, STATED ON THE SURFACE never hidden.

Deliverables (frozen at skeleton.md §0/§1, never shopped):
  (i)   the MULTIPLICITY-FREE CENSUS — per net, exact Fractions: grid_W2 and
        grid_w3 each contain no repeated value, and the union of the two
        grids (WITHIN the net only — the POOLING BAN bars cross-net unions)
        contains no repeated value. Registered as: the repeated-value
        precondition class NEVER fires on this substrate.
  (ii)  the XOR4-SIDE CIRCULARITY LIMIT — the web-block field inventory at
        results-l214.json (all fields defined ON the hits or the P1-family
        fold observable; NO hit-free web predicate), the slot-reuse fact
        (123/256 and 41/256 each ONCE in their grids, each in TWO of the
        three hit products), and the coextensiveness-by-construction
        statement.
  (iii) the FOLD-SIDE ROW CARRIED — the per-net ratio-(−2) pair
        reproduction, byte-compared against results-l214.json
        cohort_corollary.per_net_ratio_minus_2_pairs (any divergence KILL).

NO machinery import: stdlib json + fractions + hashlib + argparse + os +
sys + time ONLY — asserted BEFORE the record write (the λ183/λ211/λ213/λ214
idiom). Substrates READ-ONLY, sha-asserted at load. results-l219.json is
TIMING-FREE by design (cost isolated in l219-cost.json). Deterministic:
sorted iteration, sort_keys, no clocks in the registered record.
"""

import argparse
import hashlib
import json
import os
import sys
import time
from fractions import Fraction

# ---------------------------------------------------------------- pins ----
L204_PATH = "audits/lambda204-cancellation-census/results-l204.json"
L214_PATH = "audits/lambda214-t15-structure/results-l214.json"
L204_SHA = ("de8ef3144d77ca6da89b5b55212f877ee9b178dbb729bb04d3bffe5760cea02d")
L214_SHA = ("83e9952435ac879273ddcae43666f23b0a3f0055e4d99387656cb5d92b188eb2")

HIT_NETS = ("fold-a0-s0", "xor4-a0-s1")  # the λ214 record's own hit nets
XOR4_NET = "xor4-a0-s1"
FOLD_NET = "fold-a0-s0"

REGISTERED_OUTCOME = (
    "the precondition-seed co-location question CLOSES MIXED: fold-side "
    "CO-LOCATED (carried); xor4-side UNANSWERABLE BY GRID CONTENT (the "
    "circularity limit); the corpus's grids multiplicity-free — the "
    "one-seed law's xor4-side concentration remains seed-residual with no "
    "arithmetic handle at this substrate."
)
COEXTENSIVENESS_STATEMENT = (
    "a 'web' is definable only over hit triples (the recorded vocabulary "
    "has no hit-free web predicate), hence a grid-content census CANNOT "
    "separate precondition from hit on the xor4 side at this substrate."
)
C1_LIMIT_RIDER = (
    "this registration co-locates/carries preconditions with hits; it "
    "does NOT calibrate the one-seed law against a seed null."
)

# The declared observable set — CLOSED at freeze (the shopping guard, §3.3):
# nothing outside this set is computed, claimed, or glossed as separable
# from T3.
DECLARED_OBSERVABLE_SET = [
    "multiplicity_within_grid_W2",
    "multiplicity_within_grid_w3",
    "multiplicity_within_net_joint_union",
    "per_net_ratio_minus_2_pairs_in_grid_W2 (reproduction check ONLY)",
    "xor4_shared_factor_web field inventory READ AT the λ214 record",
    "slot_reuse counts of 123/256 and 41/256 (per net, from own census)",
    "zero_in_grid_W2 re-derivation (the degenerate v=0 pair never fires)",
    "per-net T3 context counts read from the λ214 record (context only)",
]

ALLOWED_TOPLEVEL_IMPORTS = {
    "argparse", "hashlib", "json", "os", "sys", "time", "fractions", "__future__",
}


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def fstr(x):
    """The λ214 Fraction-string convention (str(Fraction))."""
    return str(x)


def ratio_pairs(gW2):
    """All unordered pairs {v, −2v} fully contained in G_W2 (per net).

    The λ214 convention reproduced FRESH (never imported): set of
    tuple(sorted([v, −2v])), sorted. The degenerate v = 0 case (0 ∈ G_W2)
    never fires on this cohort (zero_in_grid_W2 FALSE ×24, re-derived
    below); it is handled identically to λ214's own code (a (0,0) pair
    would be recorded, never silently dropped).
    """
    s = set(gW2)
    pairs = set()
    for v in s:
        w = -2 * v
        if w in s:
            pairs.add(tuple(sorted([v, w])))
    return sorted(pairs)


def repeats_report(values):
    """Multiplicity report for one grid: counts of each exact-Fraction value."""
    counts = {}
    for v in values:
        counts[v] = counts.get(v, 0) + 1
    repeated = [
        {"value": fstr(v), "count": c}
        for v, c in sorted(counts.items())
        if c >= 2
    ]
    return {
        "total": len(values),
        "distinct": len(counts),
        "repeated_values": repeated,
        "multiplicity_free": len(repeated) == 0,
    }


def atomic_write_json(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(obj, f, indent=1, sort_keys=True)
        f.write("\n")
    os.replace(tmp, path)


def main():
    t0_wall = time.perf_counter()
    t0_cpu = time.process_time()

    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--out-dir",
        default=os.path.dirname(os.path.abspath(__file__)),
        help="output directory (the wrapper re-run points this at an "
             "isolated sandbox; the registered run uses the lane dir)",
    )
    args = ap.parse_args()

    # ---------------- substrate pins (read-only, sha-asserted at load) ----
    sha_l204 = sha256_file(L204_PATH)
    sha_l214 = sha256_file(L214_PATH)
    assert sha_l204 == L204_SHA, f"l204 substrate sha diverged: {sha_l204}"
    assert sha_l214 == L214_SHA, f"l214 substrate sha diverged: {sha_l214}"

    with open(L204_PATH) as f:
        l204 = json.load(f)
    with open(L214_PATH) as f:
        l214 = json.load(f)

    per_net_rec = l204["fm"]["per_net"]
    nets = sorted(per_net_rec.keys())
    assert len(nets) == 24, f"expected 24 nets, got {len(nets)}"

    # ------------- deliverable (i): the multiplicity-free census ----------
    multiplicity_census = {}
    size_distribution = {}
    zero_recheck = {}
    all_free = True
    p1_mine = {}
    for n in nets:
        rec = per_net_rec[n]
        gW2 = [Fraction(s) for s in rec["grid_W2"]]
        gw3 = [Fraction(s) for s in rec["grid_w3"]]

        # sizes read PER NET (the K2 lesson — recorded vs actual, never
        # assumed 6/3)
        sizes_record = {"W2": rec["grid_sizes"]["W2"], "w3": rec["grid_sizes"]["w3"]}
        sizes_actual = {"W2": len(gW2), "w3": len(gw3)}
        key = f"{sizes_actual['W2']},{sizes_actual['w3']}"
        size_distribution[key] = size_distribution.get(key, 0) + 1

        rep_W2 = repeats_report(gW2)
        rep_w3 = repeats_report(gw3)
        rep_joint = repeats_report(gW2 + gw3)  # WITHIN this net ONLY (POOLING BAN)
        free = rep_W2["multiplicity_free"] and rep_w3["multiplicity_free"] \
            and rep_joint["multiplicity_free"]
        all_free = all_free and free

        # zero re-derivation (the record's stored property vs re-derived)
        zero_derived = Fraction(0) in set(gW2)
        zero_recheck[n] = {
            "record_zero_in_grid_W2": rec["zero_in_grid_W2"],
            "rederived_zero_in_grid_W2": zero_derived,
            "coincides": rec["zero_in_grid_W2"] == zero_derived,
        }

        multiplicity_census[n] = {
            "grid_sizes_record": sizes_record,
            "grid_sizes_actual": sizes_actual,
            "sizes_match": sizes_record == sizes_actual,
            "grid_W2": rep_W2,
            "grid_w3": rep_w3,
            "joint_union_within_net": rep_joint,
            "multiplicity_free": free,
        }

        # deliverable (iii) — the P1 reproduction column (CHECK ONLY)
        p1_mine[n] = [[fstr(x) for x in p] for p in ratio_pairs(gW2)]

    # --------- deliverable (iii): the byte-compare vs the λ214 record -----
    p1_expected = l214["cohort_corollary"]["per_net_ratio_minus_2_pairs"]
    assert sorted(p1_expected.keys()) == nets, "λ214 P1 column net set diverged"
    canon_mine = json.dumps(p1_mine, sort_keys=True).encode()
    canon_expected = json.dumps(p1_expected, sort_keys=True).encode()
    p1_byte_equal = canon_mine == canon_expected
    p1_deep_equal = p1_mine == p1_expected
    p1_divergences = [
        n for n in nets if p1_mine[n] != p1_expected[n]
    ]
    nets_with_pairs = sorted(n for n in nets if p1_mine[n])

    # ---- deliverable (ii)(a): the web-block field inventory, AT the record
    web = l214["xor4_shared_factor_web"]
    web_field_names = sorted(web.keys())
    xor4_hits = l214["hits"][XOR4_NET]
    HIT_DEFINED_FIELDS = [
        "ordered_hits_found",
        "product_to_unique_grid_pair",
        "single_product_multiset",
        "each_product_unique_pair",
        "integer_identity_123_9_41_eq_150_41",
        "orderings_expected_3_factorial",
        "identity_as_integers",  # the integer-identity gloss over the hit values
    ]
    P1_FAMILY_FIELDS = [
        "ratio_minus_2_pairs_in_xor4_W2",
        "no_ratio_minus_2_pair_in_xor4_W2",
    ]
    field_classes = {}
    for k in web_field_names:
        if k in HIT_DEFINED_FIELDS:
            field_classes[k] = "hit_defined"
        elif k in P1_FAMILY_FIELDS:
            field_classes[k] = (
                "p1_family_observable (the FOLD-side precondition observable "
                "read on the xor4 net; grid-content, hit-free, NEVER a web "
                "predicate)"
            )
        else:
            field_classes[k] = "UNCLASSIFIED — shopping-guard alarm"
    hit_free_web_predicate_fields = [
        k for k in web_field_names
        if k not in HIT_DEFINED_FIELDS and k not in P1_FAMILY_FIELDS
    ]

    # the named-field verifications, AT the frozen records:
    x_gW2 = [Fraction(s) for s in per_net_rec[XOR4_NET]["grid_W2"]]
    x_gw3 = [Fraction(s) for s in per_net_rec[XOR4_NET]["grid_w3"]]

    v_ordered_hits = (
        web["ordered_hits_found"] == len(xor4_hits) == 6
    )
    v_orderings = (
        web["orderings_expected_3_factorial"] == 6
    )
    # single_product_multiset verified at the record: all ordered hits share
    # ONE products_sorted multiset
    hit_product_tuples = {tuple(h["products_sorted"]) for h in xor4_hits}
    v_single_multiset = (
        (len(hit_product_tuples) == 1) and (web["single_product_multiset"] is True)
    )
    # product_to_unique_grid_pair over the hit products: the keys are the
    # hit products; each pair's values lie in the xor4 grids with c·u == p
    # (exact); each product has EXACTLY ONE grid pair (each_product_unique_pair)
    hit_products_set = sorted({p for h in xor4_hits for p in h["products"]})
    p2p = web["product_to_unique_grid_pair"]
    v_p2p_keys = sorted(p2p.keys()) == hit_products_set
    v_p2p_values_exact = True
    v_p2p_unique_recompute = True
    for p_str, pair in sorted(p2p.items()):
        c, u = Fraction(pair[0]), Fraction(pair[1])
        if c not in x_gw3 or u not in x_gW2 or c * u != Fraction(p_str):
            v_p2p_values_exact = False
        n_found = sum(
            1 for cc in x_gw3 for uu in x_gW2 if cc * uu == Fraction(p_str)
        )
        if n_found != 1:
            v_p2p_unique_recompute = False
    v_each_unique_pair = (
        web["each_product_unique_pair"] is True
        and v_p2p_unique_recompute
    )
    # the integer identity, exact
    v_integer_identity = (
        (123 * (9 + 41) == 6150) and (150 * 41 == 6150)
        and web["integer_identity_123_9_41_eq_150_41"] is True
    )

    web_field_inventory = {
        "fields": {k: web[k] for k in web_field_names},
        "field_classes": field_classes,
        "hit_defined_fields": sorted(
            k for k in web_field_names if field_classes[k] == "hit_defined"
        ),
        "p1_family_fields": sorted(
            k for k in web_field_names if k in P1_FAMILY_FIELDS
        ),
        "hit_free_web_predicate_fields": hit_free_web_predicate_fields,
        "hit_free_web_predicate_in_recorded_vocabulary": (
            len(hit_free_web_predicate_fields) == 0
        ),
        "named_field_verifications": {
            "ordered_hits_found_eq_record_hit_count_eq_6": v_ordered_hits,
            "orderings_expected_3_factorial_eq_6": v_orderings,
            "single_product_multiset_verified_at_record": v_single_multiset,
            "product_to_unique_grid_pair_keys_are_hit_products": v_p2p_keys,
            "product_pairs_exact_in_xor4_grids": v_p2p_values_exact,
            "each_product_unique_pair_recomputed_exact": v_p2p_unique_recompute,
            "each_product_unique_pair_record_true": v_each_unique_pair,
            "integer_identity_123_9_41_eq_150_41_exact": v_integer_identity,
        },
        "all_named_fields_defined_on_the_hits": (
            v_ordered_hits and v_orderings and v_single_multiset
            and v_p2p_keys and v_p2p_values_exact and v_p2p_unique_recompute
            and v_integer_identity
        ),
    }

    # ---- deliverable (ii)(b): the slot-reuse fact (own census + record) ---
    def grid_counts(value_str, net):
        w2c = sum(1 for s in per_net_rec[net]["grid_W2"] if s == value_str)
        w3c = sum(1 for s in per_net_rec[net]["grid_w3"] if s == value_str)
        return {"in_grid_W2": w2c, "in_grid_w3": w3c, "joint_within_net": w2c + w3c}

    counts_123 = grid_counts("123/256", XOR4_NET)
    counts_41 = grid_counts("41/256", XOR4_NET)
    # participation across the three hit products, from the record's own
    # product_to_unique_grid_pair (per product: which of the two shared
    # factors appear)
    participation = {v: 0 for v in ("123/256", "41/256", "9/256", "-75/128")}
    for p_str, pair in sorted(p2p.items()):
        for v in pair:
            if v in participation:
                participation[v] += 1
    slot_reuse_fact = {
        "counts_123_over_256_in_xor4_net": counts_123,
        "counts_41_over_256_in_xor4_net": counts_41,
        "participation_in_hit_products_per_record": participation,
        "each_occurs_once_in_its_grid": (
            counts_123["joint_within_net"] == 1
            and counts_41["joint_within_net"] == 1
        ),
        "each_participates_in_two_of_three_hit_products": (
            participation["123/256"] == 2 and participation["41/256"] == 2
        ),
        "gloss": (
            "slot reuse in the ordered product triples, never grid "
            "multiplicity — 123/256 (once, in grid_w3) and 41/256 (once, "
            "in grid_W2) each participate in TWO of the three hit products "
            "per the record's product_to_unique_grid_pair"
        ),
    }
    v_slot_reuse = (
        slot_reuse_fact["each_occurs_once_in_its_grid"]
        and slot_reuse_fact["each_participates_in_two_of_three_hit_products"]
    )

    # ---- per-net T3 context (read from the λ214 record, context only) -----
    reenum = l214["reenumeration_per_net"]
    t3_context = {n: reenum[n]["T3_reenum"] for n in nets}
    xor4_a0_seed_concentration = {
        "xor4-a0-s0": t3_context["xor4-a0-s0"],
        "xor4-a0-s1": t3_context["xor4-a0-s1"],
        "xor4-a0-s2": t3_context["xor4-a0-s2"],
    }
    fold_a0_seed_concentration = {
        "fold-a0-s0": t3_context["fold-a0-s0"],
        "fold-a0-s1": t3_context["fold-a0-s1"],
        "fold-a0-s2": t3_context["fold-a0-s2"],
    }

    # ------------------------------- KILL block ---------------------------
    kill_multiplicity = not all_free
    kill_p1 = not (p1_byte_equal and p1_deep_equal)
    kill_shopping = (
        len(hit_free_web_predicate_fields) > 0
        or any("UNCLASSIFIED" in c for c in field_classes.values())
    )
    any_kill = kill_multiplicity or kill_p1 or kill_shopping

    # ---------------- no-repo-imports assert, BEFORE the record write -----
    # PROVENANCE-ANCHED (the run-1 fix, dated in the report): the first
    # invocation's name-collision assert falsely flagged the STDLIB `math`
    # transitively loaded by `fractions` (the script dir is sys.path[0] —
    # the repo's math/ notes dir was never importable). The correct check
    # is load PROVENANCE: no module in sys.modules may be loaded from the
    # repo tree, and the λ214 executor name must never appear.
    repo_root = os.path.dirname(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    )
    repo_modules = sorted(
        name for name, mod in sys.modules.items()
        if name != "__main__"  # the executor itself lives in the repo, expected
        and getattr(mod, "__file__", None)
        and os.path.abspath(mod.__file__).startswith(repo_root + os.sep)
    )
    assert not repo_modules, f"repo imports detected: {repo_modules}"
    assert "l214_t15_structure" not in sys.modules, "λ214 machinery imported"
    own_module_names = {
        name for name, val in globals().items()
        if type(val).__name__ == "module"
        and not name.startswith("_")  # __builtins__ etc. — interpreter dunders
    }
    forbidden = sorted(own_module_names - ALLOWED_TOPLEVEL_IMPORTS)
    assert not forbidden, f"non-declared imports: {forbidden}"

    # --------------------------- the registered record --------------------
    results = {
        "lane": "λ219 (unit 235) W17-A — the precondition-closure registration",
        "idiom": (
            "the λ212/W16-D decided-by-the-frozen-record idiom — a "
            "REGISTRATION, decided by the frozen record, STATED ON THE "
            "SURFACE never hidden"
        ),
        "substrate": {
            "l204_path": L204_PATH,
            "l204_sha256": sha_l204,
            "l204_sha_pin": L204_SHA,
            "l204_sha_matches": sha_l204 == L204_SHA,
            "l214_path": L214_PATH,
            "l214_sha256": sha_l214,
            "l214_sha_pin": L214_SHA,
            "l214_sha_matches": sha_l214 == L214_SHA,
            "read_only": True,
        },
        "declared_observable_set": DECLARED_OBSERVABLE_SET,
        "cohort": {
            "nets": nets,
            "net_count": len(nets),
            "size_distribution_actual": dict(sorted(size_distribution.items())),
            "size_distribution_expected": {"6,3": 12, "6,2": 11, "5,2": 1},
            "size_distribution_matches": (
                dict(sorted(size_distribution.items()))
                == {"6,3": 12, "6,2": 11, "5,2": 1}
            ),
            "the_5_2_net": sorted(
                n for n in nets
                if multiplicity_census[n]["grid_sizes_actual"] == {"W2": 5, "w3": 2}
            ),
        },
        "deliverable_i_multiplicity_census": {
            "per_net": multiplicity_census,
            "all_24_multiplicity_free_single_and_joint": all_free,
            "nets_with_any_repeat": sorted(
                n for n in nets if not multiplicity_census[n]["multiplicity_free"]
            ),
            "registered_as": (
                "the repeated-value precondition class NEVER fires on this "
                "substrate — any future precondition talk must mean "
                "cross-value structure, never multiplicity"
            ),
            "reproduces_the_twice_first_hand_verification": all_free,
        },
        "deliverable_ii_xor4_circularity_limit": {
            "web_field_inventory": web_field_inventory,
            "slot_reuse_fact": slot_reuse_fact,
            "coextensiveness_by_construction": COEXTENSIVENESS_STATEMENT,
            "coextensiveness_verified": (
                web_field_inventory[
                    "hit_free_web_predicate_in_recorded_vocabulary"
                ]
                and web_field_inventory["all_named_fields_defined_on_the_hits"]
                and v_slot_reuse
            ),
            "xor4_a0_seed_concentration": xor4_a0_seed_concentration,
            "registered_as": (
                "the only grid-content observable proximate to the xor4 "
                "mechanism (web participation) is coextensive with the hit "
                "definition — the xor4-side seed concentration (xor4-a0 "
                "seeds 0/6/0) has NO grid-content handle at this "
                "substrate; any explanation must come from a later surface "
                "(a seed-null calibration or a training-dynamics surface), "
                "never from a grid census"
            ),
        },
        "deliverable_iii_p1_reproduction": {
            "per_net_ratio_minus_2_pairs": p1_mine,
            "expected_source": "results-l214.json cohort_corollary.per_net_ratio_minus_2_pairs",
            "canonical_sha256_mine": hashlib.sha256(canon_mine).hexdigest(),
            "canonical_sha256_expected": hashlib.sha256(canon_expected).hexdigest(),
            "byte_equal": p1_byte_equal,
            "deep_equal": p1_deep_equal,
            "divergent_nets": p1_divergences,
            "nets_with_ratio_pairs": nets_with_pairs,
            "fold_side_row": (
                "λ214's corollary carried: fold-a0-s0 the only carrier of "
                "24, the sibling seeds empty — CO-LOCATED (carried)"
                if nets_with_pairs == [FOLD_NET]
                else "DIVERGED — see divergent_nets"
            ),
        },
        "t3_context_per_net": t3_context,
        "fold_a0_seed_concentration": fold_a0_seed_concentration,
        "zero_in_grid_W2_recheck": {
            "all_coincide": all(z["coincides"] for z in zero_recheck.values()),
            "all_false": all(
                (not z["rederived_zero_in_grid_W2"]) for z in zero_recheck.values()
            ),
            "note": (
                "zero_in_grid_W2 FALSE ×24 re-derived — the degenerate "
                "v = 0 ratio pair never fires on this cohort"
            ),
        },
        "registered_outcome": REGISTERED_OUTCOME,
        "outcome_class": "MIXED-CLOSE (pre-declared at the skeleton §2; decided by the frozen record)",
        "kill_block": {
            "kill_multiplicity_census_failing_to_reproduce": kill_multiplicity,
            "kill_l214_p1_column_diverging": kill_p1,
            "kill_shopping_guard_new_undeclared_observable": kill_shopping,
            "any_kill_fired": any_kill,
        },
        "c1_limit_rider_verbatim": C1_LIMIT_RIDER,
        "riders": {
            "per_net_counts_only": True,
            "pooling_ban": (
                "no union grids across nets, never merge — the joint union "
                "is WITHIN one net only"
            ),
            "lambda187_at_this_sample": True,
            "arithmetic_vs_activity": (
                "arithmetic-layer content only, never an activity-layer claim"
            ),
            "f226537": "never-structural-identity",
        },
        "provisional": "ALL REGISTERED OUTPUT PROVISIONAL §28 — the orchestrator adjudicates at the machine records",
        "no_repo_imports_asserted": True,
        "results_timing_free": True,
    }

    out_dir = os.path.abspath(args.out_dir)
    atomic_write_json(os.path.join(out_dir, "results-l219.json"), results)

    cpu = time.process_time() - t0_cpu
    wall = time.perf_counter() - t0_wall
    atomic_write_json(os.path.join(out_dir, "l219-cost.json"), {
        "cpu_time_s": cpu,
        "wall_time_s": wall,
        "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "note": (
            "ONE process (invoked under nice -n 19 by the registering "
            "shell); pure artifact read; ceiling ≤ 1 CPU-min"
        ),
    })

    print(json.dumps({
        "all_24_multiplicity_free": all_free,
        "p1_byte_equal": p1_byte_equal,
        "p1_deep_equal": p1_deep_equal,
        "p1_divergences": p1_divergences,
        "nets_with_ratio_pairs": nets_with_pairs,
        "hit_free_web_predicate": len(hit_free_web_predicate_fields),
        "all_named_fields_defined_on_the_hits": web_field_inventory[
            "all_named_fields_defined_on_the_hits"
        ],
        "slot_reuse_each_once_and_two_of_three": v_slot_reuse,
        "any_kill_fired": any_kill,
        "cpu_time_s": cpu,
    }, indent=1))


if __name__ == "__main__":
    main()
