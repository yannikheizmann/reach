#!/usr/bin/env python3
"""λ147-C (unit 163, second successor) — C-3 C-Δ probe, STEP 4: D2, the
pair-87 slot transplant (skeleton §4.3 D2, frozen; hand analysis recorded
in the skeleton BEFORE any run), under the orchestrator's DATED ADJUDICATION
(commit 86aac55: D1-LINEAGE operative; steps 4-11 proceed).

D2 (frozen): rep := frozen-sub #223 raw params (F2-gated below); the
pair-rewrite q := both slots ← vs #1705's slots ((W2, b2, outw) ← vs's
values), L1 frozen.  Hand analysis: ADMIT (GENUINE + DEAD-COMPLETED) at
boxes 2 and 3; REJECT at 4, 9/2, 6; Δ₀ = −2g₀^rep ≢ 0, Δ₁ = g₁^q ≢ 0,
witnesses (−2,−2): ∓10, sum ≡ 0; the transplant's f-preservation box is
EXACTLY the pair's equality box [−3,3]² (machine-confirmed below via the
λ136 scan set).

F2 (formal, per the firing mandate: the frozen-params byte-match gate
BEFORE anything else on the census object): #223/#1705 raw params
byte-matched against the λ105 census records, the inline LCG replication,
the λ128 pair-87 record identity/M, and the λ136 record's own F2 layer
(the import-time λ136 run re-executed its full F2 gate — any mismatch
would have exited loud).

All arithmetic EXACT (fractions.Fraction).
"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import machinery as MW                                    # noqa: E402
import cdelta as CD                                       # noqa: E402

mod = CD.mod
F = mod.F
RES = MW.RES


def census_rec(n):
    return mod.params_from_census(n)


def census_params(rec):
    def conv(o):
        if isinstance(o, list):
            return [conv(x) for x in o]
        return F(o)
    return tuple(conv(rec["params"]))


if __name__ == "__main__":
    out = {}

    # ---------------- F2: the formal frozen-params byte-match gate --------
    c223, c1705 = census_rec(223), census_rec(1705)
    p_rep, p_vs = census_params(c223), census_params(c1705)
    stream = mod.lcg_params_upto(1705)
    l128 = json.load(open(
        "/Users/yannikheizmann/github/research/audits/lambda128-maskline/"
        "results.json"))["pairs"][87]
    f2 = {
        "gate": "F2 formal (step 4): census = inline-LCG = module = "
                "λ128-record identity/M; the λ136 import-time F2 re-run "
                "all-equal",
        "census_byte_equal_lcg_223": mod.ser(stream[222]) == mod.ser(p_rep),
        "census_byte_equal_lcg_1705": mod.ser(stream[1704]) == mod.ser(p_vs),
        "module_byte_equal_223": mod.ser(mod.p_rep) == mod.ser(p_rep),
        "module_byte_equal_1705": mod.ser(mod.p_vs) == mod.ser(p_vs),
        "par_key_equal_223": mod.par_key(*p_rep) == c223["par_key"],
        "par_key_equal_1705": mod.par_key(*p_vs) == c1705["par_key"],
        "l128_pair_identity": {"rep": l128["rep"], "vs": l128["vs"],
                               "M_rep": l128["M_rep"], "M_vs": l128["M_vs"]},
        "census_certified_M": {"223": c223["census"]["certified_M"],
                               "1705": c1705["census"]["certified_M"]},
        "identity_ok": (l128["rep"] == ["frozen-sub", 223]
                        and l128["vs"] == ["frozen-sub", 1705]),
        "M_ok": (str(l128["M_rep"]) == c223["census"]["certified_M"]
                 and str(l128["M_vs"]) == c1705["census"]["certified_M"]),
        "l136_import_F2_mismatches": mod.RES.get("F2", {}).get("mismatches"),
    }
    f2["F2_ok"] = (f2["census_byte_equal_lcg_223"]
                   and f2["census_byte_equal_lcg_1705"]
                   and f2["module_byte_equal_223"]
                   and f2["module_byte_equal_1705"]
                   and f2["par_key_equal_223"] and f2["par_key_equal_1705"]
                   and f2["identity_ok"] and f2["M_ok"]
                   and f2["l136_import_F2_mismatches"] == [])
    out["F2"] = f2
    print(f"[d2] F2 formal gate: {'PASS' if f2['F2_ok'] else 'FAIL'}",
          flush=True)
    if not f2["F2_ok"]:
        raise SystemExit(1)

    # ---------------- D2: the slot transplant -----------------------------
    q_d2 = mod.pc(mod.p_rep)                       # L1 frozen
    q_d2[2] = [[F(x) for x in r] for r in mod.p_vs[2]]
    q_d2[3] = [F(x) for x in mod.p_vs[3]]
    q_d2[4] = [F(x) for x in mod.p_vs[4]]
    d2 = {"pre_params": mod.ser(mod.p_rep),
          "post_params": mod.ser(q_d2),
          "rewrite": "both slots <- vs #1705 slots; L1 frozen"}
    per_box = {}
    for M in (2, 3, 4, F(9, 2), 6):
        r = CD.cdelta_admit(mod.p_rep, q_d2, "2", M=M)
        per_box[str(M)] = r
    d2["admission_per_box"] = per_box
    # the predicted verdicts, checked exactly:
    d2["machine_matches_hand_analysis"] = {
        "admit@2": per_box["2"]["admitted"],
        "admit@3": per_box["3"]["admitted"],
        "reject@4": not per_box["4"]["admitted"],
        "reject@9/2": not per_box["9/2"]["admitted"],
        "reject@6": not per_box["6"]["admitted"],
        "GENUINE@2": per_box["2"]["tags"]["GENUINE"],
        "DEAD-COMPLETED@2": per_box["2"]["tags"]["DEAD-COMPLETED"],
        "delta_witnesses_first_vertex@box2": {
            "note": "the machinery reports its first nonzero-delta "
                    "arrangement vertex; the hand's exact witness point "
                    "(−2,−2) is evaluated separately below",
            "Delta_0": per_box["2"]["delta_0"]["witness"],
            "Delta_1": per_box["2"]["delta_1"]["witness"]},
    }
    # the hand's EXACT witness point (−2,−2), evaluated first-hand:
    # Δ₀ = outw_q[0]·g₀^q − outw_p[0]·g₀^p and Δ₁ likewise, must be ∓10
    xh = (F(-2), F(-2))
    dh0 = (q_d2[4][0] * mod.g_eval(q_d2, 0, xh)
           - mod.p_rep[4][0] * mod.g_eval(mod.p_rep, 0, xh))
    dh1 = (q_d2[4][1] * mod.g_eval(q_d2, 1, xh)
           - mod.p_rep[4][1] * mod.g_eval(mod.p_rep, 1, xh))
    d2["hand_point_(−2,−2)"] = {"Delta_0": str(dh0), "Delta_1": str(dh1),
                                "sum": str(dh0 + dh1)}
    d2["machine_matches_hand_analysis"]["hand_witness_values_∓10"] = (
        dh0 == F(-10) and dh1 == F(10) and dh0 + dh1 == 0)
    # the equality-box scan (the λ136 scan set): the transplant's
    # f-preservation box must be EXACTLY the pair's equality box [−3,3]²
    scan_q, scan_pair = {}, {}
    for M in (2, 3, F(13, 4), F(7, 2), 4, F(9, 2), 6):
        okq, nvq = mod.e3_equal_box(mod.p_rep, q_d2, M)
        okp, nvp = mod.e3_equal_box(mod.p_rep, mod.p_vs, M)
        scan_q[str(M)] = {"f_equal": bool(okq), "n_vertices": nvq}
        scan_pair[str(M)] = {"f_equal": bool(okp), "n_vertices": nvp,
                             "matches_l136_record": None}
    rec136 = json.load(open(
        "/Users/yannikheizmann/github/research/audits/lambda136-pair87-"
        "anatomy/results-l136.json"))["L3"]["equality_box_scan"]
    for M in scan_pair:
        scan_pair[M]["matches_l136_record"] = (
            scan_pair[M]["f_equal"] == rec136[M]["f_equal"])
    d2["equality_box_scan_transplant"] = scan_q
    d2["equality_box_scan_pair_l136"] = scan_pair
    d2["transplant_box_is_exactly_pair_equality_box"] = all(
        scan_q[M]["f_equal"] == scan_pair[M]["f_equal"] for M in scan_q)
    d2["equal_boxes"] = sorted(M for M in scan_q if scan_q[M]["f_equal"])
    out["D2"] = d2
    RES["step4_d2"] = out
    MW.dump()

    mh = d2["machine_matches_hand_analysis"]
    print(f"[d2] D2: ADMIT@2={mh['admit@2']} ADMIT@3={mh['admit@3']} "
          f"REJECT@4={mh['reject@4']} REJECT@9/2={mh['reject@9/2']} "
          f"REJECT@6={mh['reject@6']}", flush=True)
    print(f"[d2] tags@2: {per_box['2']['tags']}; hand point (−2,−2): "
          f"{d2['hand_point_(−2,−2)']}", flush=True)
    print(f"[d2] transplant f-preservation box = {d2['equal_boxes']} "
          f"(pair equality box reproduced: "
          f"{d2['transplant_box_is_exactly_pair_equality_box']}; λ136 scan "
          f"record matched: "
          f"{all(v['matches_l136_record'] for v in scan_pair.values())})",
          flush=True)
    ok = (f2["F2_ok"] and mh["admit@2"] and mh["admit@3"]
          and mh["reject@4"] and mh["reject@9/2"] and mh["reject@6"]
          and mh["GENUINE@2"] and mh["DEAD-COMPLETED@2"]
          and mh["hand_witness_values_∓10"]
          and d2["transplant_box_is_exactly_pair_equality_box"]
          and all(v["matches_l136_record"] for v in scan_pair.values()))
    verdict = ("PASS — machine matches the recorded hand analysis on "
               "every point" if ok else "MISMATCH — F1-class, inspect")
    print(f"[d2] STEP 4: {verdict}", flush=True)
    if not ok:
        raise SystemExit(1)
