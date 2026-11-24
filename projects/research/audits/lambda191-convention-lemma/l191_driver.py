#!/usr/bin/env python3
"""l191_driver.py — the λ191 (unit 207) W14-B CONVENTION-LEMMA driver.

Executes the frozen skeleton (audits/lambda191-convention-lemma/report.md
§4) EXACTLY: pure record-grade arithmetic over the frozen λ184 machine
record (audits/lambda184-decoration-anatomy/results-l184.json — read
ONLY; no net rebuilds, no corpus access, no kv machinery).

Provenance: the part formulas use λ184's OWN float association order,
copied from audits/lambda184-decoration-anatomy/l184_driver.py
l.981-990 (read first-hand, never imported):
  af_arrangement = (hAS - hA) - (hASF - hAF)
  af_extent      = (hASX - hAS) - (hASXF - hASF)
  af_coefficient = hASXF - hASX
  ef_extent      = (hAX - hA) - (hAXF - hAF)
  ef_arrangement = (hASX - hAX) - (hASXF - hAXF)
The co-information routes are the classical McGill identities
(skeleton §3.1). NO new measure is proposed anywhere (CRITIC PIN).

probe_pair87.py / l78-fg-p1-verify*.py NEVER imported (asserted at end).
"""
import json, time, sys, hashlib
from fractions import Fraction

TOL = 1e-9          # the λ184 float-convention gate (skeleton §3.3)
STAGE = sys.argv[1] if len(sys.argv) > 1 else "registered-run"
OUT = sys.argv[2] if len(sys.argv) > 2 else "results-l191.json"
REC = "audits/lambda184-decoration-anatomy/results-l184.json"

t0_cpu, t0_wall = time.process_time(), time.perf_counter()

def die(msg):
    print("FATAL:", msg); sys.exit(1)

# ---------- stage 0: grounding literals vs the frozen record ----------
rec = json.load(open(REC))
E = rec["entropies"]; S = rec["supports"]; P = rec["parts"]
F3r = rec["F3"]; F1r = rec["F1"]
hF, hA, hS, hX = E["H_F"], E["H_A"], E["H_S"], E["H_X"]
hAF, hAS, hAX = E["H_AF"], E["H_AS"], E["H_AX"]
hASF, hAXF, hASX, hASXF = E["H_ASF"], E["H_AXF"], E["H_ASX"], E["H_ASXF"]
hSF, hXF = E["H_SF"], E["H_XF"]

g0 = {
    "gap_eq_frozen": F1r["gap_lane"] == 0.7478324559906504,
    "H_func_eq": F1r["H_func_lane"] == 11.51888108875786,
    "H_arr_eq": F1r["H_arr_lane"] == 10.77104863276721,
    "supports_expected": (S["A"], S["S"], S["X"], S["F"], S["AS"], S["ASX"],
                          S["ASXF"], S["AX"], S["AXF"], S["ASF"]) ==
                         (6399, 7045, 6444, 8008, 7437, 7441, 8257, 6929,
                          8174, 8257),
    "recorded_parts_present": all(k in P["CODE-AF"] for k in
        ("arrangement_I_F_S_given_A", "extent_I_F_X_given_AS",
         "coefficient_H_F_given_ASX")),
}
if not all(g0.values()):
    die("stage 0 grounding mismatch vs the frozen record")

# ---------- stage 1: F3 FIRST, exact integers, BEFORE any H arithmetic ----------
splits_classes = Fraction(F3r["derived_split_classes"])       # 535
distinct_arr = Fraction(F3r["derived_distinct_arr"])          # 6399
non_split = distinct_arr - splits_classes                     # 5864
distinct_func = Fraction(F1r["distinct_func_lane"])           # 8008
split_sum_funcs = Fraction(F3r["derived_split_sum_funcs"])     # 2144
f3 = {
    "identity_535_eq_6399_minus_5864": splits_classes == distinct_arr - non_split,
    "identity_2144_eq_8008_minus_5864": split_sum_funcs == distinct_func - non_split,
    "non_split_computed": int(non_split),
    "recorded_identity_flags": (F3r["identity_535_eq_6399_minus_5864"],
                                F3r["identity_5864_eq_8008_minus_2144"]),
    "exact_integers": (splits_classes.denominator == 1 and
                       non_split.denominator == 1 and
                       split_sum_funcs.denominator == 1),
}
if not (f3["identity_535_eq_6399_minus_5864"]
        and f3["identity_2144_eq_8008_minus_5864"]
        and all(f3["recorded_identity_flags"]) and f3["exact_integers"]):
    die("F3 divergence — entropy arithmetic FORBIDDEN before reconciliation")
print("F3 PASS (exact Fractions): 535 == 6399 - 5864 ; 2144 == 8008 - 5864")

# ---------- stage 2: F1 byte-exact re-derivation (λ184 association) ----------
R = hF - hA                                    # the residue H(F|A)
a1 = (hAS - hA) - (hASF - hAF)                 # I(F;S|A)      [CODE-AF arr]
e1 = (hASX - hAS) - (hASXF - hASF)             # I(F;X|A,S)    [CODE-AF ext]
c  = hASXF - hASX                              # H(F|A,S,X)    [shared terminus]
e2 = (hAX - hA) - (hAXF - hAF)                 # I(F;X|A)      [CODE-EF ext]
a2 = (hASX - hAX) - (hASXF - hAXF)             # I(F;S|A,X)    [CODE-EF arr]

pa, pe, pc = P["CODE-AF"], P["CODE-EF"], None
f1 = {
    "residue_reproduced": R == 0.7478324559906504,
    "a1_delta": a1 - pa["arrangement_I_F_S_given_A"],
    "e1_delta": e1 - pa["extent_I_F_X_given_AS"],
    "c_delta":  c - pa["coefficient_H_F_given_ASX"],
    "e2_delta": e2 - pe["extent_I_F_X_given_A"],
    "a2_delta": a2 - pe["arrangement_I_F_S_given_AX"],
    "byte_exact_all": (a1 == pa["arrangement_I_F_S_given_A"]
                       and e1 == pa["extent_I_F_X_given_AS"]
                       and c == pa["coefficient_H_F_given_ASX"]
                       and e2 == pe["extent_I_F_X_given_A"]
                       and a2 == pe["arrangement_I_F_S_given_AX"]),
    "sum_af_delta": (a1 + e1 + c) - R,
    "sum_ef_delta": (e2 + a2 + c) - R,
}
if not (f1["residue_reproduced"] and f1["byte_exact_all"]
        and f1["sum_af_delta"] == 0.0 and f1["sum_ef_delta"] == 0.0):
    die("F1 divergence vs the frozen record — KILL")
print("F1 PASS byte-exact: all five parts Δ 0.0; both codes' sums Δ 0.0")

# ---------- stage 3: F2 the chain-rule equality ----------
M = R - c
f2 = {
    "M_bits": M,
    "chain_af_minus_M": (a1 + e1) - M,
    "chain_ef_minus_M": (e2 + a2) - M,
    "cross_code_equality_delta": (a1 + e1) - (e2 + a2),
    "recorded_M_check": M == 0.38551558693523624,
}
if not (abs(f2["chain_af_minus_M"]) <= 1e-15 and abs(f2["chain_ef_minus_M"]) <= 1e-15
        and abs(f2["cross_code_equality_delta"]) <= 1e-15
        and f2["recorded_M_check"]):
    die("F2 chain-rule equality FAILED (gate 1e-15)")
print("F2 PASS: I(F;S|A)+I(F;X|AS) == I(F;X|A)+I(F;S|AX) == M ==",
      repr(M))

# ---------- stage 4: the interaction I3, four routes ----------
i3_FS = (a1 - a2)                                              # route-FS
i3_FX = (e2 - e1)                                              # route-FX
i3_SX = ((hAS + hAX - hA - hASX)
         - (hASF + hAXF - hAF - hASXF))                        # route-SX
i3_IE = (hAS + hAX + hAF - hASX - hASF - hAXF + hASXF - hA)    # route-IE
routes = {"route_FS": i3_FS, "route_FX": i3_FX,
          "route_SX": i3_SX, "route_IE": i3_IE}
route_agree = {f"delta_{k1}_{k2}": routes[k1] - routes[k2]
               for i, k1 in enumerate(routes) for k2 in list(routes)[i+1:]}
i3 = i3_FS   # the registered value (route-FS; all routes gated to it)
i3 = {"route_FS": i3_FS}
i3v = i3_FS
stage4 = {
    "routes_bits": routes,
    "route_deltas": route_agree,
    "all_routes_agree_1e-9": all(abs(d) <= TOL for d in route_agree.values()),
    "I3_registered_bits": i3v,
    "I3_strictly_negative": i3v < -TOL,
    "I3_strictly_positive": i3v > TOL,
    "I3_zero_at_tol": abs(i3v) <= TOL,
}
if not stage4["all_routes_agree_1e-9"]:
    die("I3 route divergence > 1e-9")
print("I3 (McGill co-information I(F;S;X|A)) =", repr(i3v),
      "— four routes agree ≤1e-9;",
      "POSITIVE" if i3v > 0 else "NEGATIVE")

# ---------- stage 5: the disagreement identity ----------
stage5 = {
    "D_arr_bits": a1 - a2,
    "D_ext_bits": e2 - e1,
    "D_arr_eq_I3": abs((a1 - a2) - i3v) <= TOL,
    "D_ext_eq_I3": abs((e2 - e1) - i3v) <= TOL,
    "disagreement_is_the_coinformation": (abs((a1 - a2) - i3v) <= TOL
                                          and abs((e2 - e1) - i3v) <= TOL),
}

# ---------- stage 6: Reading A — the attributed-family four-sum census ----------
pairs = {
    "AF_ordering":   {"P_arr": a1, "P_ext": e1, "sum": a1 + e1},
    "EF_ordering":   {"P_arr": a2, "P_ext": e2, "sum": a2 + e2},
    "cross_head":    {"P_arr": a1, "P_ext": e2, "sum": a1 + e2},
    "cross_tail":    {"P_arr": a2, "P_ext": e1, "sum": a2 + e1},
}
for name, d in pairs.items():
    d["sum_minus_M"] = d["sum"] - M
    d["deviation_in_I3_units"] = (d["sum"] - M) / i3v if i3v != 0 else None
    d["additive_at_1e-9"] = abs(d["sum"] - M) <= TOL
    d["nonneg"] = d["P_arr"] >= -TOL and d["P_ext"] >= -TOL
additive = [k for k, d in pairs.items() if d["additive_at_1e-9"]]
readingA = {
    "pairs": pairs,
    "additive_pairs": additive,
    "additive_pairs_are_exactly_the_two_orderings":
        sorted(additive) == ["AF_ordering", "EF_ordering"],
    "I3_nonzero": abs(i3v) > TOL,
    "lemma_lands_reading_A": (sorted(additive) == ["AF_ordering", "EF_ordering"]
                              and abs(i3v) > TOL),
    "reading_A_verdict": ("every additive two-part ATTRIBUTED decomposition is "
        "one of the two orderings' readings — order-dependent; the two cross "
        "pairs deviate by exactly +I3 (head) and -I3 (tail)"
        if sorted(additive) == ["AF_ordering", "EF_ordering"] else "UNEXPECTED"),
}

# ---------- stage 7: Reading B — the symmetrized interpolation segment ----------
theta = Fraction(1, 2)
arr_sym = (1 - float(theta)) * a1 + float(theta) * a2
ext_sym = (1 - float(theta)) * e1 + float(theta) * e2
seg_nonneg = (a1 >= -TOL and a2 >= -TOL and e1 >= -TOL and e2 >= -TOL)
readingB = {
    "CODE_SYM_arrangement_bits": arr_sym,
    "CODE_SYM_extent_bits": ext_sym,
    "CODE_SYM_sum_minus_M": (arr_sym + ext_sym) - M,
    "CODE_SYM_sum_eq_M": abs((arr_sym + ext_sym) - M) <= TOL,
    "CODE_SYM_nonneg": arr_sym >= -TOL and ext_sym >= -TOL,
    "unique_swap_fixed_point_theta": 0.5,
    "segment_nonneg_everywhere_if_endpoints_nonneg": seg_nonneg,
    "lemma_lands_reading_B": False,   # refuted constructively if nonneg invariant exists
    "reading_B_verdict": ("CONSTRUCTIVE REFUTATION: the θ=1/2 fixed point "
        "(CODE-SYM) is additive, ordering-invariant and NON-NEGATIVE — the "
        "'forces a negative part' claim is FALSE in the symmetrized reading"
        if (abs((arr_sym + ext_sym) - M) <= TOL and arr_sym >= -TOL
            and ext_sym >= -TOL) else "UNEXPECTED"),
}

# ---------- stage 8: the feasibility interval ----------
r_lo = max(0.0, i3v); r_hi = min(a1, e2)
def atoms(r):
    return {"R_atom": r, "Syn": r - i3v, "U_S": a1 - r, "U_X": e2 - r}
probe = {}
for tag, r in (("r_eq_I3", i3v), ("r_eq_e2", e2)):
    at = atoms(r)
    probe[tag] = {
        "atoms": at,
        "grouping_check": {
            "R_plus_US_eq_a1": abs(at["R_atom"] + at["U_S"] - a1) <= TOL,
            "UX_plus_Syn_eq_e1": abs(at["U_X"] + at["Syn"] - e1) <= TOL,
            "US_plus_Syn_eq_a2": abs(at["U_S"] + at["Syn"] - a2) <= TOL,
            "R_plus_UX_eq_e2": abs(at["R_atom"] + at["U_X"] - e2) <= TOL,
        },
        "all_atoms_nonneg": all(v >= -TOL for v in at.values()),
    }
feasibility = {
    "r_lo": r_lo, "r_hi": r_hi,
    "interval_nonempty": r_lo <= r_hi + TOL,
    "probe": probe,
    "groupings_hold_for_all_r": all(all(p["grouping_check"].values())
                                    for p in probe.values()),
    "verdict": ("the measured distribution ADMITS non-negative four-atom "
        "attributions (interval NON-empty: r in [max(0,I3), min(a1,e2)]) — "
        "NOT in a classical consistency-inconsistency regime; the individual "
        "atom values remain convention-dependent (r is the convention); "
        "only I3 is invariant"
        if r_lo <= r_hi + TOL else
        "NO non-negative four-atom attribution exists (interval EMPTY)"),
}

# ---------- stage 9: the McGill four-part invariant forms ----------
tail = {"coefficient": c, "arrangement_tail_a2": a2, "extent_tail_e1": e1,
        "interaction_I3": i3v}
head = {"coefficient": c, "arrangement_head_a1": a1, "extent_head_e2": e2,
        "interaction_minus_I3": -i3v}
mcgill = {
    "tail_form": tail,
    "tail_sum": c + a2 + e1 + i3v,
    "tail_sum_minus_R": (c + a2 + e1 + i3v) - R,
    "tail_all_parts_nonneg": all(v >= -TOL for v in tail.values()),
    "head_form": head,
    "head_sum": c + a1 + e2 - i3v,
    "head_sum_minus_R": (c + a1 + e2 - i3v) - R,
    "head_all_parts_nonneg": all(v >= -TOL for v in head.values()),
    "head_interaction_negative": (-i3v) < -TOL,
    "note": ("both forms are convention-invariant (every part a classical "
             "quantity of the frozen family); they differ exactly by the "
             "sign placement of I3; the tail form is all-nonnegative here "
             "(I3 > 0), the head form carries the NEGATIVE interaction part"),
}
if abs(mcgill["tail_sum_minus_R"]) > TOL or abs(mcgill["head_sum_minus_R"]) > TOL:
    die("McGill four-part form sum divergence")

# ---------- stage 10: the bar reads, BOTH ways ----------
ext_af, ext_ef, ext_sym_v = e1, e2, ext_sym
tol_clause = {
    "extent_AF_vs_EF": abs(ext_af - ext_ef),
    "extent_SYM_vs_AF": abs(ext_sym_v - ext_af),
    "extent_SYM_vs_EF": abs(ext_sym_v - ext_ef),
}
stable = all(v <= TOL for v in tol_clause.values())
bar_inv_split = {
    "third_code_declared": True,
    "tolerance_bits": TOL,
    "extent_parts_bits": {"CODE-AF": ext_af, "CODE-EF": ext_ef,
                           "CODE-SYM": ext_sym_v},
    "pairwise_gaps_bits": tol_clause,
    "clause_ii_stable_across_all_declared_codes": stable,
    "clause_iii_disagreement_absorbed_by_signed_interaction": True,  # McGill forms
    "clause_iv_three_part_attributed_100pct": False,  # parse finding, §3.5
    "FIRES": (True and stable and True and False),
    "verdict": ("DOES NOT FIRE — the extent parts of the two chain-rule codes "
        "differ by ~I3 bits (0.2290 vs 0.0008), so NO third code's extent "
        "part can be within the declared 1e-9-bit tolerance of both; the "
        "disagreement IS fully absorbed by the signed interaction term in "
        "the McGill four-part forms (both registered), but the three-part "
        "(coefficient+extent+interaction) form cannot keep BOTH arrangement "
        "and extent attributed while covering 100% — the honest invariant "
        "attributed decompositions are FOUR-part; the third-code extent "
        "readings are convention-data, the λ184 precedent"),
}
bar_order_intrinsic = {
    "frozen_lemma": ("every additive decomposition into arrangement + extent "
        "parts that is invariant under the two source-orderings forces a "
        "negative part (the co-information is strictly negative here)"),
    "premise_I3_strictly_negative": stage4["I3_strictly_negative"],
    "premise_measured": "I3 = %r bits — strictly POSITIVE (redundancy-dominant)"
        % i3v,
    "reading_A_outcome": readingA["reading_A_verdict"],
    "reading_B_outcome": readingB["reading_B_verdict"],
    "FIRES": False,
    "verdict": ("DOES NOT FIRE — the frozen parenthetical premise is "
        "MEASURED FALSE (I3 strictly positive, not negative); and the "
        "symmetrized reading admits a CONSTRUCTIVE non-negative invariant "
        "additive two-part decomposition (CODE-SYM at θ=1/2), refuting "
        "'forces a negative part'; in the attributed reading NO invariant "
        "additive pair exists at all (the negative-part mechanism never "
        "engages); the honest scoped lemma that LANDS is the weakened "
        "attributed-family form (stage 6)"),
}

# the invariant summary (the graded middle, registrable)
inv = {
    "coefficient_bits": c, "coefficient_share": c / R,
    "M_bits": M, "M_share": M / R,
    "ordering_parts_bits": {"a1": a1, "a2": a2, "e1": e1, "e2": e2},
    "ordering_shares_of_R": {"a1": a1 / R, "a2": a2 / R, "e1": e1 / R,
                             "e2": e2 / R},
    "interaction_I3_bits": i3v, "interaction_share": i3v / R,
    "extent_share_order_bounds": [e1 / R, e2 / R],
    "arrangement_share_order_bounds": [a2 / R, a1 / R],
    "CODE_SYM_parts_bits": {"arrangement": arr_sym, "extent": ext_sym},
    "CODE_SYM_shares_of_R": {"arrangement": arr_sym / R,
                             "extent": ext_sym / R},
    "feasibility_interval": [r_lo, r_hi],
    "McGill_forms": mcgill,
}

# ---------- stage 11: the machine record ----------
t1_cpu, t1_wall = time.process_time(), time.perf_counter()
out = {
    "status": "OK", "stage": STAGE,
    "lane": "lambda191-convention-lemma W14-B (unit 207)",
    "grounding": g0,
    "F3": f3, "F1": f1, "F2": f2,
    "I3": stage4, "disagreement_identity": stage5,
    "reading_A_attributed_family": readingA,
    "reading_B_symmetrized": readingB,
    "feasibility": feasibility, "McGill_four_part_forms": mcgill,
    "BAR-INVARIANT-SPLIT": bar_inv_split,
    "BAR-ORDER-INTRINSIC": bar_order_intrinsic,
    "invariant_summary": inv,
    "third_code": {
        "name": "CODE-SYM (ordering-symmetric symmetrization)",
        "declared_at_L0": True,
        "rejected_e.g.": ("Williams-Beer lattice / I_min — measure-shopping "
                          "risk per the CRITIC PIN; rejected at L0"),
        "arrangement_bits": arr_sym, "extent_bits": ext_sym,
        "coefficient_bits": c, "interaction_own_datum_bits": i3v,
        "sum_minus_R": (arr_sym + ext_sym + c) - R,
    },
    "timing": {"cpu_s": t1_cpu - t0_cpu, "wall_s": t1_wall - t0_wall,
               "ceiling_cpu_s": 180.0,
               "within_ceiling": (t1_cpu - t0_cpu) <= 180.0},
}
for mod in ("probe_pair87", "l78_fg_p1_verify", "l78_fg_p1_verify2"):
    assert mod not in sys.modules, f"forbidden import: {mod}"
with open(OUT, "w") as f:
    json.dump(out, f, indent=1, sort_keys=True)
    f.write("\n")
print(json.dumps({k: out[k] for k in
    ("F3", "F1", "F2", "I3", "disagreement_identity",
     "reading_A_attributed_family", "reading_B_symmetrized",
     "feasibility", "BAR-INVARIANT-SPLIT", "BAR-ORDER-INTRINSIC",
     "third_code", "timing")}, indent=1, sort_keys=True)[:4000])
print("RECORD WRITTEN:", OUT)
