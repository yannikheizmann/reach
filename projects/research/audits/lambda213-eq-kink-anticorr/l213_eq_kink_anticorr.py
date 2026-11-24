#!/usr/bin/env python3
"""λ213 (unit 229) — W16-E EQ-KINK-ANTICORR: the registered probe.

Pure record analysis (the λ183 no-re-run limit): JSON loads + exact
Fraction arithmetic ONLY; NO machinery import of any kind; every number
read from the two pinned frozen records:
  - audits/lambda192-ghost-atlas/results-l192.json (per-net census columns)
  - audits/lambda206-eqterm-discipline-table/results-l206.json (per-net EQ shares
    + the pooled adjudicated kink co-report values)
The test: A_n := [s_eq(glue) > s_eq(walk)] AND [s_kink(walk) > s_kink(glue)]
per net over the 19 nonzero-share line-hosting nets; thresholds pinned at the
wave-16 register DATED AMENDMENT 1 §D: >=16/19 corpus law, <=12/19 artifact,
13-15 explicit-open middle. The POOLING BAN: pooled values are the F2
reproduction check ONLY; the test uses per-net values only, never pooled.
Timing-free results schema (cost isolated in l213-cost.json; the wrapper
timing-class normalization clause thereby vacuous by design, the λ206 idiom).
"""

import hashlib
import json
import os
import sys
import time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
L192 = os.path.join(HERE, "..", "lambda192-ghost-atlas", "results-l192.json")
L206 = os.path.join(HERE, "..", "lambda206-eqterm-discipline-table", "results-l206.json")
RESULTS = os.path.join(HERE, "results-l213.json")

SHA_L192 = "42a0772b733c494e1efea1332a3adbfa99210cc200da6e17896e93a494eda0a7"
SHA_L206 = "962100c773e9f25cc95b16a8c9894da59b8d46babb6b3547422653bf3d755c8a"

OPS = ["mul", "add", "cmp"]  # div co-reported NEVER folded (the λ192/λ206 pin)
DIV = "div"
WALK_CLASSES = ["residual_eq", "residual_kink", "residual_exc", "l1", "other"]
GLUE_CLASSES = ["residual_eq", "residual_kink", "l1_eq", "l1_kink", "other_eq", "other_kink"]
KINK3_GLUE = ["residual_kink", "l1_kink", "other_kink"]  # the competing class-set reading

# the pinned adjudicated pooled values (the wave-16 register AMENDMENT 1 §D)
TARGET_WALK = F(34173269, 164654280)
TARGET_GLUE = F(169, 64419)

cost = {}


def stage(name, t0):
    cost[name] = round(time.process_time() - t0, 6)
    return time.process_time()


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fr(x):
    return F(x) if x not in ("", None) else F(0)


def main():
    t0 = time.process_time()
    out = {}
    out["lane"] = "λ213 / unit 229 — W16-E EQ-KINK-ANTICORR (wave-16 register DATED AMENDMENT 1 §D)"
    out["mode"] = "pure record analysis; exact Fractions; no machinery import; per-net values only in the test path (the pooling ban)"

    # ---------- load + sha pins ----------
    s192, s206 = sha256(L192), sha256(L206)
    assert s192 == SHA_L192, f"KILL: results-l192.json sha divergence {s192}"
    assert s206 == SHA_L206, f"KILL: results-l206.json sha divergence {s206}"
    out["substrates"] = {"results-l192.json": s192, "results-l206.json": s206}
    d192 = json.load(open(L192))
    d206 = json.load(open(L206))
    nets_all = sorted(d192["nets"].keys())
    assert nets_all == sorted(d206["per_net_shares"].keys()), "KILL: record net-set divergence"
    t0 = stage("load", t0)

    # ---------- F1: substrate + population legs ----------
    f1 = {}
    # (b) population re-enumeration, both routes
    pop_nonzero = sorted(t for t in nets_all
                         if F(d206["per_net_shares"][t]["s_walk"]) > 0
                         or F(d206["per_net_shares"][t]["s_glue"]) > 0)
    pop_linehost = sorted(t for t in nets_all
                          if d192["nets"][t]["census"]["n_equalterm_pairs"] > 0)
    f1["population_nonzero_share"] = pop_nonzero
    f1["population_line_hosting"] = pop_linehost
    f1["population_set_equality"] = pop_nonzero == pop_linehost
    f1["population_count"] = len(pop_nonzero)
    f1["population_descope"] = len(pop_nonzero) != 19  # KILL-class if True
    zero_line_complement = sorted(set(nets_all) - set(pop_nonzero))
    f1["five_net_zero_line_complement"] = zero_line_complement
    f1["complement_matches_lambda192_vocabulary"] = zero_line_complement == [
        "bump-a0-s0", "fold-a0-s0", "fold-a1-s1", "pwl3-a1-s0", "pwl3-a1-s2"]

    # (c) per-net column extraction + cross-record identities
    cols = {}
    k0_add_cohort = F(0)
    k0_other_nonzero = []
    recordless_nets = []
    fold0_remainder_cmp = None
    eq_share_mismatch = []
    for t in nets_all:
        n = d192["nets"][t]
        w = n["atlas"]["census"]["walk"]
        g = n["atlas"]["census"]["glue"]
        cw, lw, ct = w["count_share"], w["len_share"], g["class_totals"]
        row = {}
        # walk: count + len conventions, all classes, mul+add+cmp (+div co-read)
        row["D_walk_count"] = sum(fr(cw[c][op]) for c in WALK_CLASSES for op in OPS)
        row["N_walk_count_rk"] = sum(fr(cw["residual_kink"][op]) for op in OPS)
        row["N_walk_count_req"] = sum(fr(cw["residual_eq"][op]) for op in OPS)
        row["D_walk_len"] = sum(fr(lw[c][op]) for c in WALK_CLASSES for op in OPS)
        row["N_walk_len_rk"] = sum(fr(lw["residual_kink"][op]) for op in OPS)
        row["div_walk_coshare"] = sum(fr(cw[c][DIV]) for c in WALK_CLASSES)  # never folded
        # glue: class_totals under both class-set readings
        row["D_glue"] = sum(fr(ct[c][op]) for c in GLUE_CLASSES for op in OPS)
        row["N_glue_res"] = sum(fr(ct["residual_kink"][op]) for op in OPS)
        row["N_glue_3kink"] = sum(fr(ct[c][op]) for c in KINK3_GLUE for op in OPS)
        row["N_glue_req"] = sum(fr(ct["residual_eq"][op]) for op in OPS)
        row["div_glue_coshare"] = sum(fr(ct[c][DIV]) for c in GLUE_CLASSES)  # never folded
        # (d) the λ192 convention facts re-asserted (the λ206 F1 legs)
        #  walk: Σ_c count_share == prefix_total − k0 baseline, per op
        for op in OPS + [DIV]:
            s_c = sum(fr(cw[c][op]) for c in WALK_CLASSES)
            k0 = fr(w["prefix_total"][op]) - s_c
            assert k0 >= 0, f"KILL: negative k0 baseline {t} {op}"
            if op == "add":
                k0_add_cohort += k0
            elif k0 != 0:
                k0_other_nonzero.append([t, op, str(k0)])
        #  glue: Σ_c class_totals == enum_ops + remainder_attr (the definition)
        for op in OPS + [DIV]:
            s_ct = sum(fr(ct[c][op]) for c in GLUE_CLASSES)
            s_en = sum(fr(g["enum_ops"][c][op]) for c in GLUE_CLASSES)
            s_ra = sum(fr(g["remainder_attr"][c][op]) for c in GLUE_CLASSES)
            assert s_ct == s_en + s_ra, f"KILL: class_totals definition divergence {t} {op}"
        #  glue: merge-record vs recordless identity against glue_site
        mrc = sum(g["merge_record_class_counts"].values())
        recless = mrc == 0
        if recless:
            recordless_nets.append(t)
            if t == "fold-a0-s0":
                fold0_remainder_cmp = fr(g["remainder"]["cmp"])
            for op in OPS + [DIV]:
                s_ct = sum(fr(ct[c][op]) for c in GLUE_CLASSES)
                assert s_ct == fr(n["glue_site"][op]) - fr(g["remainder"][op]), \
                    f"KILL: recordless glue identity divergence {t} {op}"
        else:
            for op in OPS + [DIV]:
                s_ct = sum(fr(ct[c][op]) for c in GLUE_CLASSES)
                assert s_ct == fr(n["glue_site"][op]), \
                    f"KILL: merge-record glue identity divergence {t} {op}"
        # (e) cross-record eq-share identity vs l206 (the shared substrate)
        se_w = d206["per_net_shares"][t]["s_walk"]
        se_g = d206["per_net_shares"][t]["s_glue"]
        calc_w = row["N_walk_count_req"] / row["D_walk_count"] if row["D_walk_count"] else F(0)
        calc_g = row["N_glue_req"] / row["D_glue"] if row["D_glue"] else F(0)
        if F(se_w) != calc_w or F(se_g) != calc_g:
            eq_share_mismatch.append(t)
        cols[t] = row
    f1["k0_baseline_add_cohort"] = str(k0_add_cohort)
    f1["k0_baseline_other_ops_nonzero"] = k0_other_nonzero
    f1["k0_anchor_216_add_holds"] = k0_add_cohort == 216
    f1["recordless_nets"] = recordless_nets
    f1["fold_a0_s0_remainder_cmp"] = str(fold0_remainder_cmp) if fold0_remainder_cmp is not None else None
    f1["fold_a0_s0_remainder_77_holds"] = fold0_remainder_cmp == 77
    f1["eq_share_cross_identity_mismatch_nets"] = eq_share_mismatch
    f1["clean"] = (f1["population_set_equality"] and not f1["population_descope"]
                   and f1["complement_matches_lambda192_vocabulary"]
                   and f1["k0_anchor_216_add_holds"] and not k0_other_nonzero
                   and f1["fold_a0_s0_remainder_77_holds"] and not eq_share_mismatch)
    out["f1"] = f1
    t0 = stage("f1", t0)

    # ---------- F2: THE REPRODUCTION KILL CLAUSE (the statistic pin) ----------
    f2 = {}
    # cohort basis (the adjudicated pooled values' own basis, λ206's computation basis)
    SNw = sum(cols[t]["N_walk_count_rk"] for t in nets_all)
    SDw = sum(cols[t]["D_walk_count"] for t in nets_all)
    SNg = sum(cols[t]["N_glue_res"] for t in nets_all)
    SDg = sum(cols[t]["D_glue"] for t in nets_all)
    pooled_walk = SNw / SDw
    pooled_glue = SNg / SDg
    f2["cohort_basis"] = {
        "walk_sum_N": str(SNw), "walk_sum_D": str(SDw), "walk_pooled": str(pooled_walk),
        "walk_target": str(TARGET_WALK), "walk_reproduced_exact": pooled_walk == TARGET_WALK,
        "glue_sum_N": str(SNg), "glue_sum_D": str(SDg), "glue_pooled": str(pooled_glue),
        "glue_target": str(TARGET_GLUE), "glue_reproduced_exact": pooled_glue == TARGET_GLUE}
    # the competing conventions, computed + recorded (the clause's own arbiter)
    SNw_len = sum(cols[t]["N_walk_len_rk"] for t in nets_all)
    SDw_len = sum(cols[t]["D_walk_len"] for t in nets_all)
    f2["len_convention_walk_pooled"] = str(SNw_len / SDw_len)
    f2["len_convention_walk_reproduces"] = (SNw_len / SDw_len) == TARGET_WALK
    SNg3 = sum(cols[t]["N_glue_3kink"] for t in nets_all)
    f2["three_kink_class_glue_pooled"] = str(SNg3 / SDg)
    f2["three_kink_class_glue_reproduces"] = (SNg3 / SDg) == TARGET_GLUE
    # the 19-net pooled co-values (the §3.2a dated discrepancy note's data)
    SNw19 = sum(cols[t]["N_walk_count_rk"] for t in pop_nonzero)
    SDw19 = sum(cols[t]["D_walk_count"] for t in pop_nonzero)
    SNg19 = sum(cols[t]["N_glue_res"] for t in pop_nonzero)
    SDg19 = sum(cols[t]["D_glue"] for t in pop_nonzero)
    f2["population19_basis"] = {
        "walk_sum_N": str(SNw19), "walk_sum_D": str(SDw19),
        "walk_pooled": str(SNw19 / SDw19), "walk_numerators_identical": SNw19 == SNw,
        "glue_sum_N": str(SNg19), "glue_sum_D": str(SDg19),
        "glue_pooled": str(SNg19 / SDg19), "glue_numerators_identical": SNg19 == SNg,
        "fold_a0_s0_denominator_contributions": {
            "walk_D": str(cols["fold-a0-s0"]["D_walk_count"]),
            "glue_D": str(cols["fold-a0-s0"]["D_glue"]),
            "walk_residual_kink_N": str(cols["fold-a0-s0"]["N_walk_count_rk"]),
            "glue_residual_kink_N": str(cols["fold-a0-s0"]["N_glue_res"]),
            "glue_l1_kink_N": str(sum(fr(d192["nets"]["fold-a0-s0"]["atlas"]["census"]["glue"]["class_totals"]["l1_kink"][op]) for op in OPS))}}
    f2["governing_convention"] = ("count_share/class_totals residual_kink extent class, mul+add+cmp, "
                                  "div never folded (the λ206 co-report convention = the λ192 headline's "
                                  "own residual_kink extent class)")
    f2["kill_fired"] = not (f2["cohort_basis"]["walk_reproduced_exact"]
                            and f2["cohort_basis"]["glue_reproduced_exact"])
    f2["note"] = ("the reproduction is discharged at the ADJUDICATED VALUES' OWN BASIS (the 24-net "
                  "cohort) — the only non-vacuous reading: on the 19-net test-population basis NO "
                  "convention can reproduce the cohort-level adjudicated values (fold-a0-s0 carries "
                  "attributed denominators, zero residual_kink numerators); the lane skeleton §3.2a "
                  "dated discrepancy note governs; the orchestrator adjudicates (§28)")
    out["f2_reproduction"] = f2
    t0 = stage("f2", t0)

    # ---------- F3: THE TEST (per-net values ONLY — the pooling ban) ----------
    f3 = {}
    per_net = {}
    exclusions = []
    ties = []
    undefined = []
    A_count = 0
    for t in pop_nonzero:
        row = cols[t]
        se_w = F(d206["per_net_shares"][t]["s_walk"])
        se_g = F(d206["per_net_shares"][t]["s_glue"])
        Dw, Dg = row["D_walk_count"], row["D_glue"]
        if Dw == 0 or Dg == 0:
            undefined.append(t)
            sk_w = sk_g = None
        else:
            sk_w = row["N_walk_count_rk"] / Dw
            sk_g = row["N_glue_res"] / Dg
        rec = {"s_eq_walk": str(se_w), "s_eq_glue": str(se_g),
               "s_kink_walk": str(sk_w) if sk_w is not None else None,
               "s_kink_glue": str(sk_g) if sk_g is not None else None,
               "s_eq_walk_pp": round(float(se_w) * 100, 4),
               "s_eq_glue_pp": round(float(se_g) * 100, 4),
               "s_kink_walk_pp": round(float(sk_w) * 100, 4) if sk_w is not None else None,
               "s_kink_glue_pp": round(float(sk_g) * 100, 4) if sk_g is not None else None,
               "div_walk_coshare": str(row["div_walk_coshare"]),
               "div_glue_coshare": str(row["div_glue_coshare"])}
        # the pinned exclusion: both kink shares ZERO ⇒ excluded, denominator adjusted
        if sk_w == 0 and sk_g == 0:
            exclusions.append(t)
            rec["A_n"] = None
            rec["excluded_both_kink_zero"] = True
        else:
            eq_leg = se_g > se_w
            kink_leg = (sk_w is not None and sk_g is not None and sk_w > sk_g)
            # the pinned tie rules: a strict share tie (equal nonzero) = NOT anti-correlated
            if se_g == se_w and se_g != 0:
                ties.append([t, "eq"])
                eq_leg = False
            if sk_w is not None and sk_g is not None and sk_w == sk_g and sk_w != 0:
                ties.append([t, "kink"])
                kink_leg = False
            A = eq_leg and kink_leg
            rec["eq_leg"] = eq_leg
            rec["kink_leg"] = kink_leg
            rec["A_n"] = A
            if A:
                A_count += 1
        per_net[t] = rec
    denominator = 19 - len(exclusions)
    if A_count >= 16:
        verdict = "PER-NET CORPUS LAW (A_n on {} of {} ≥ 16)".format(A_count, denominator)
    elif A_count <= 12:
        verdict = "AGGREGATION ARTIFACT (A_n on {} of {} ≤ 12)".format(A_count, denominator)
    else:
        verdict = "EXPLICIT-OPEN MIDDLE (A_n on {} of {}; 13–15, registered never silently classified)".format(A_count, denominator)
    f3["population"] = pop_nonzero
    f3["per_net"] = per_net
    f3["exclusions_both_kink_zero"] = exclusions
    f3["ties"] = ties
    f3["undefined_cells"] = undefined
    f3["A_count"] = A_count
    f3["denominator"] = denominator
    f3["verdict"] = verdict
    f3["non_firing_nets"] = {t: {"eq_leg": per_net[t]["eq_leg"], "kink_leg": per_net[t]["kink_leg"]}
                             for t in pop_nonzero if per_net[t].get("A_n") is False}
    out["f3_test"] = f3
    t0 = stage("f3", t0)

    # ---------- F4: the POOLING BAN, asserted ----------
    out["f4_pooling_ban"] = {
        "declaration": ("the pooled values of f2 are the REPRODUCTION CHECK ONLY; the A_n test, its "
                        "thresholds, and the verdict are computed from PER-NET values only — no pooled "
                        "cell enters the test path anywhere (the wave-16 register AMENDMENT 1 §D rider)"),
        "structural_note": ("the F3 loop reads exclusively the per-net columns cols[t] and the per-net "
                          "l206 shares; no f2 value is referenced in the F3 path"),
        "asserted": True}
    t0 = stage("f4", t0)

    # ---------- riders + write ----------
    out["riders"] = ["λ192 riders verbatim: op-axis (COST-grade op-count shares); all-19, cap 19; "
                     "the SC1-exclusion on byte restatements (NO byte restatement made anywhere in this lane)",
                     "the POOLING BAN (reproduction check only; per-net values in the test)",
                     "λ187 at-this-sample scope (the frozen λ192/λ206 trained cohort; never a corpus-general claim)",
                     "identity-grade ≠ cost-grade (λ190)",
                     "f226537 never-structural-identity (byte-identity claims against pinned files only)"]
    out["provisional"] = True
    tmp = RESULTS + ".tmp"
    with open(tmp, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
        f.write("\n")
    os.replace(tmp, RESULTS)
    stage("write", t0)
    # the cost ledger (isolated; the results record carries NO timing fields)
    with open(os.path.join(HERE, "l213-cost.json"), "w") as f:
        json.dump({"stages": cost, "total_cpu_s": round(sum(cost.values()), 6),
                   "note": "process_time (CPU-s), one process, nice 19; isolated from results-l213.json "
                           "(timing-free schema; the wrapper timing-class normalization clause vacuous by design)"},
                  f, indent=1, sort_keys=True)
    # no machinery import assertion (the λ183 no-re-run limit)
    loaded = [m for m in sys.modules if m.startswith(("l1", "l7", "l17", "l18", "l19", "l20"))]
    print(json.dumps({"f1_clean": f1["clean"], "kill_fired": f2["kill_fired"],
                      "A_count": A_count, "denominator": denominator, "verdict": verdict,
                      "machinery_modules_loaded": loaded, "cost": cost}, indent=1))


if __name__ == "__main__":
    main()
