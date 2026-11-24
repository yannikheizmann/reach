#!/usr/bin/env python3
# λ209 (unit 225) — W16-A CHURN-ANATOMY — the registered executor.
# Pure record analysis (the λ183/λ206 no-re-run limit class): NO machinery
# import; the three frozen substrates are READ-ONLY and sha-asserted at load.
# The derivation, the margin construction, the KILL guards, and the
# deliverable are frozen at the skeleton (audits/lambda209-churn-anatomy/
# report.md §1–§5, commit 449d937) BEFORE this implementation.
# Governing text: wave-16 register DATED AMENDMENT 1 §A (never shopped here).
import argparse, hashlib, json, os, subprocess, sys, time
from fractions import Fraction
from math import comb

LANE_DIR = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(LANE_DIR))
SUB_L181 = os.path.join(REPO, "audits/lambda181-value-ladder4b/l181-grid-l1-lines.jsonl")
SUB_L200L = os.path.join(REPO, "audits/lambda200-carrier-persistence/l200-combined3000-l1-lines.jsonl")
SUB_L200R = os.path.join(REPO, "audits/lambda200-carrier-persistence/results-l200.json")
SHA_PINS = {
    SUB_L181: "c0ddfcee29b97abc7315e4811f5adee66b82b20041c2c5c36b8a125856c268bd",
    SUB_L200L: "c2b4aa0a83f2a8fd8c90fdd940abc2b1e68ae387ee65e1a1f910320132d3729e",
    SUB_L200R: "ac19c0f27802bc3a835f07d80add71d3051f9cae4cbc0e150fdd017bab35254e",
}
# The frozen anchors (register AMENDMENT 1 §A KILL guards) — any divergence a KILL.
KILL_ANCHORS = {"T1": 609, "T2": 607, "S_433": 433, "T3": 633,
                "T1capT2capT3": 388, "churned": 45}
CLASS_DICT_PIN = {4: 28, 5: 54, 6: 58, 7: 72, 8: 54, 9: 58, 10: 35,
                  11: 16, 12: 15, 13: 11, 14: 10}
N_CLASSES_PIN = 26          # the Bonferroni denominator (reproduces exactly)
SMALL_MEASURED = 15         # the MEASURED small-class count (declared divergence
                            # vs the amendment's prose glosses "16"/"18" at §3)
RAW_ALPHA = Fraction(1, 20)             # 0.05
BON_ALPHA = Fraction(1, 520)            # 0.05/26 exactly (the "≈ 0.00192" pin)

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def load_lines(path):
    recs = {}
    with open(path, "r") as f:  # read-only
        for ln in f:
            ln = ln.strip()
            if not ln:
                continue
            r = json.loads(ln)
            recs[tuple(r["line"])] = r  # `classes` field IGNORED per the re-pin
    return recs

def in_blk(nets, lo, hi):
    return sum(1 for i in nets if lo <= i <= hi)

def hyp_pmf(k, n, K, N):
    if k < 0 or k > n or k > K or (n - k) > (N - K):
        return Fraction(0)
    return Fraction(comb(K, k) * comb(N - K, n - k), comb(N, n))

def p_doubled_min_tail(k, n, K, N):
    """The PINNED two-sided convention: doubled-min-tail, capped at 1."""
    ple = sum((hyp_pmf(i, n, K, N) for i in range(0, k + 1)), Fraction(0))
    pge = sum((hyp_pmf(i, n, K, N) for i in range(k, n + 1)), Fraction(0))
    return min(Fraction(1), 2 * min(ple, pge))

def band(n, K, N, alpha):
    """Acceptance band {k : p(k) > alpha} as [lo, hi]; contiguity asserted."""
    ks = [k for k in range(0, n + 1) if p_doubled_min_tail(k, n, K, N) > alpha]
    if not ks:
        return None  # impossible for these sizes (the mode is always accepted); asserted by caller
    assert ks == list(range(ks[0], ks[-1] + 1)), f"non-contiguous band n={n}"
    return [ks[0], ks[-1]]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(LANE_DIR, "results-l209.json"))
    ap.add_argument("--cost-out", default=os.path.join(LANE_DIR, "l209-cost.json"))
    args = ap.parse_args()
    # The registered record + cost ledger must never be a frozen substrate path.
    for outp in (args.out, args.cost_out):
        for sub in (SUB_L181, SUB_L200L, SUB_L200R):
            assert os.path.abspath(outp) != os.path.abspath(sub), "output path must differ from frozen substrates"
    t0 = time.process_time()
    w0 = time.perf_counter()
    stamps = {}
    stamps["pre_freeze_reads"] = "git/grep/date/file reads + the read-only freeze-time derivation only (skeleton §3); zero registered compute before this run"

    # 1. Substrate shas asserted at load (read-only).
    shas = {os.path.basename(p): sha256(p) for p in (SUB_L181, SUB_L200L, SUB_L200R)}
    for p, want in SHA_PINS.items():
        assert shas[os.path.basename(p)] == want, f"substrate sha KILL: {p}"

    # 2. The derivation (skeleton §2.1, the amendment's RE-PIN verbatim).
    l181 = load_lines(SUB_L181)   # the 2,000-net combined table (945 records)
    l200l = load_lines(SUB_L200L) # the 3,000-net combined table (1,262 records)
    frame = json.load(open(SUB_L200R, "r"))["pinned_frame"]["id_blocks"]
    b1lo, b1hi = frame["block1"]; b2lo, b2hi = frame["block2"]; b3lo, b3hi = frame["extension_block"]
    assert (b1lo, b1hi, b2lo, b2hi, b3lo, b3hi) == (1, 1000, 1001, 2000, 2001, 3000)
    assert len(l181) == 945 and len(l200l) == 1262, "record-count KILL"
    T1 = {k for k, r in l181.items() if in_blk(r["nets"], b1lo, b1hi) >= 2}
    T2 = {k for k, r in l181.items() if in_blk(r["nets"], b2lo, b2hi) >= 2}
    T3 = {k for k, r in l200l.items() if in_blk(r["nets"], b3lo, b3hi) >= 2}
    S433 = T1 & T2
    persistent = S433 & T3
    churned_set = S433 - T3
    derived = {"T1": len(T1), "T2": len(T2), "S_433": len(S433), "T3": len(T3),
               "T1capT2capT3": len(persistent), "churned": len(churned_set)}
    # KILL guards (any divergence a KILL, never a re-shopped derivation).
    for name, want in KILL_ANCHORS.items():
        assert derived[name] == want, f"ANCHOR KILL: {name} derived {derived[name]} != {want}"
    # Cross-checks vs the frozen λ200 record's own fields.
    l200rec = json.load(open(SUB_L200R, "r"))
    a = l200rec["anchors"]
    assert a["T1"] == len(T1) and a["T2"] == len(T2) and a["S_433"] == len(S433)
    assert l200rec["block3"]["recurrence_lines"] == len(T3) == 633
    assert l200rec["bar_c_CHURN"]["persistence_count_433capT3"] == len(persistent) == 388

    # 3. The mass cohort (the 2,000-net combined n_nets) + the 26 classes.
    mass = {k: l181[k]["n_nets"] for k in S433}
    assert all(isinstance(v, int) and v >= 4 for v in mass.values())
    classes = {}  # mass -> set of identities
    for ident, m in mass.items():
        classes.setdefault(m, set()).add(ident)
    sizes = {m: len(s) for m, s in classes.items()}
    for m, want in CLASS_DICT_PIN.items():  # the dict KILL guard
        assert sizes.get(m) == want, f"CLASS-DICT KILL: mass {m} size {sizes.get(m)} != {want}"
    assert len(sizes) == N_CLASSES_PIN, f"N-CLASSES KILL: {len(sizes)}"
    assert sum(sizes.values()) == 433
    small = {m for m, s in sizes.items() if s <= 4}
    n_small_measured = len(small)
    assert n_small_measured == SMALL_MEASURED, f"SMALL-COUNT KILL: {n_small_measured}"

    # 4. The margin construction (K2 pin): per-class exact hypergeometric.
    N, K = 433, len(churned_set)
    per_class = []
    for m in sorted(sizes):
        n_c = sizes[m]
        k_c = len(churned_set & classes[m])
        p = p_doubled_min_tail(k_c, n_c, K, N)
        rb = band(n_c, K, N, RAW_ALPHA)
        bb = band(n_c, K, N, BON_ALPHA)
        assert rb is not None and bb is not None
        tested = n_c > 4  # the executable frozen rule: size ≤ 4 carried, never tested
        per_class.append({
            "mass": m, "n_c": n_c, "churned": k_c,
            "p_dmt_exact": f"{p.numerator}/{p.denominator}",
            "p_dmt_float": float(p),
            "raw95_band": rb, "bonferroni_band": bb,
            "tested": tested,
            "fires_raw95": bool(p <= RAW_ALPHA),
            "fires_bonferroni": bool(p <= BON_ALPHA),
        })
    assert sum(e["churned"] for e in per_class) == 45
    testable = [e for e in per_class if e["tested"]]
    fired = [e for e in testable if e["fires_bonferroni"]]
    verdict = "STRUCTURE" if fired else "STRUCTURE-FREE"
    min_p = min(testable, key=lambda e: e["p_dmt_float"])
    raw_fired = [e for e in testable if e["fires_raw95"]]

    # 5. The m=6 REPORT-ONLY co-datum (convention-dependence stated).
    m6 = next(e for e in per_class if e["mass"] == 6)
    n6, k6 = m6["n_c"], m6["churned"]
    pge = sum((hyp_pmf(i, n6, K, N) for i in range(k6, n6 + 1)), Fraction(0))
    pmf_k6 = hyp_pmf(k6, n6, K, N)
    p_central = sum((hyp_pmf(i, n6, K, N) for i in range(0, n6 + 1)
                     if hyp_pmf(i, n6, K, N) <= pmf_k6), Fraction(0))
    m6_codatum = {
        "report_only": True, "mass": 6, "n_c": n6, "churned": k6,
        "p_doubled_min_tail_exact": m6["p_dmt_exact"],
        "p_doubled_min_tail_float": float(m6["p_dmt_float"]) if False else float(m6["p_dmt_float"]),
        "p_central_exact": f"{p_central.numerator}/{p_central.denominator}",
        "p_central_float": float(p_central),
        "p_one_sided_upper_float": float(pge),
        "convention_dependence": ("raw two-sided p is CONVENTION-DEPENDENT: the pinned "
                                  "doubled-min-tail gives 0.0498087…, the central (point-mass) "
                                  "convention gives 0.0342837… — the amendment's frozen range "
                                  "≈ 0.034–0.050 reproduced at BOTH ends; at the 0.05 boundary"),
        "fires_raw95": m6["fires_raw95"], "fires_bonferroni": m6["fires_bonferroni"],
        "never_a_structure_verdict": True,
    }

    # 6. Band-inexpressibility measured (the §3 declared gloss divergences).
    small_entries = [e for e in per_class if not e["tested"]]
    bonf_inexp = [e for e in small_entries if e["bonferroni_band"] == [0, e["n_c"]]]
    raw_inexp = [e for e in small_entries if e["raw95_band"] == [0, e["n_c"]]]

    # 7. The per-identity churned list (the named-follow-up deliverable).
    churned_list = [{"line": list(ident), "mass": mass[ident]}
                    for ident in sorted(churned_set, key=lambda k: (-mass[k], k))]

    cpu = Fraction(time.process_time() - t0).limit_denominator(10**9)
    wall = time.perf_counter() - w0
    date_out = subprocess.run(["date"], capture_output=True, text=True).stdout.strip()
    record = {
        "lane": "λ209 (unit 225) W16-A CHURN-ANATOMY — the per-identity churn anatomy of λ200's 45 churned shared-table identities, registered under the pinned Bonferroni construction",
        "governing_text": "wave-16 register DATED AMENDMENT 1 §A (audits/lambda208-wave16-register/report.md l.75–76); the amendment GOVERNS, never shopped",
        "registered_stamp": date_out,
        "cpu_seconds": float(cpu),
        "wall_seconds": round(wall, 6),
        "substrate_shas": shas,
        "anchors": {
            "T1": len(T1), "T2": len(T2), "S_433": len(S433), "T3": len(T3),
            "T1capT2capT3": len(persistent), "churned": len(churned_set),
            "all_six_exact": True,
            "cross_checks_vs_results_l200": "T1/T2/S_433 anchors + block3.recurrence_lines 633 + bar_c_CHURN.persistence_count_433capT3 388 — ALL MATCH",
        },
        "derivation": {
            "churned_def": "S_433 \\ T3 (register AMENDMENT 1 §A); S_433 = T1∩T2",
            "T1_def": "lines with ≥2 block-1 (ids 1..1000) carriers in the 2,000-net combined table",
            "T2_def": "lines with ≥2 block-2 (ids 1001..2000) carriers in the 2,000-net combined table",
            "T3_def": "lines with ≥2 block-3 (ids 2001..3000) carriers in the 3,000-net combined table",
            "mass_def": "the 2,000-net combined n_nets (the mass cohort PINNED)",
            "id_blocks": {"block1": [1, 1000], "block2": [1001, 2000], "extension_block": [2001, 3000]},
            "classes_field_ignored": "the spanning-lines block name REMOVED from the pin per the amendment (class names, not multiplicities)",
        },
        "class_size_table": {str(m): sizes[m] for m in sorted(sizes)},
        "n_mass_classes": len(sizes),
        "class_dict_reproduced_exact": True,
        "small_class_rule": {"rule": "classes of size ≤ 4 → carried in the table, NEVER TESTED (executable as frozen)",
                              "measured_small_class_count": n_small_measured,
                              "amendment_gloss_kill_guard_tail": "16 (register-prose count defect — declared at skeleton §3, off by measured count)",
                              "amendment_gloss_margin_construction": "18 of 26 (register-prose count defect — declared at skeleton §3, off by measured count)",
                              "measured": "15 of 26",
                              "verdict_robust_under_every_gloss": "all 15 small classes observe k_c = 0, inside every band at both levels; the m=6 testable p 0.0498 ≫ 1/520"},
        "margin_construction": {
            "population_N": 433, "churned_K": 45,
            "family_alpha": "1/20 (0.05)",
            "bonferroni_classes": 26,
            "per_class_alpha_exact": "1/520 = 0.001923076923… (the amendment's ≈ 0.00192)",
            "two_sided_convention": "doubled-min-tail, p(k) = min(1, 2·min(P(X≤k), P(X≥k))), exact Fractions",
            "band_def": "{k ∈ [0, n_c] : p(k) > α}, contiguity machine-asserted",
        },
        "per_class_table": per_class,
        "governing_test": {
            "testable_classes": len(testable), "carried_never_tested": len(small_entries),
            "fired_at_bonferroni": len(fired),
            "verdict": verdict,
            "registered_verdict_matches_amendment": verdict == "STRUCTURE-FREE",
            "min_p_testable": {"mass": min_p["mass"], "n_c": min_p["n_c"], "churned": min_p["churned"],
                                "p_dmt_float": min_p["p_dmt_float"], "p_dmt_exact": min_p["p_dmt_exact"]},
            "raw95_flags_testable": [{"mass": e["mass"], "k_c": e["churned"], "n_c": e["n_c"],
                                       "p_dmt_float": e["p_dmt_float"]} for e in raw_fired],
        },
        "m6_co_datum_report_only": m6_codatum,
        "band_inexpressibility_measured": {
            "at_bonferroni_[0,n_c]_of_small": f"{len(bonf_inexp)} of {len(small_entries)}",
            "at_raw95_[0,n_c]_of_small": f"{len(raw_inexp)} of {len(small_entries)}",
            "note": ("the amendment's justification 'bands [0, n_c] at any conventional level' is "
                     "measured IMPRECISE: at the governing Bonferroni level the size-4 class (mass 15) "
                     "has band [0,3] (k=4 p = 0.000206 < 1/520); at raw-95 only the size-1 classes are "
                     "[0, n_c] — the actual bands are carried in the table; the RULE governs the testing"),
        },
        "churned_identities": churned_list,
        "surprises": [
            "S1: the amendment's small-class prose glosses are count-defective — measured 15 classes of size ≤ 4 (15 of 26) vs the KILL-guard tail gloss '16' and the margin-construction gloss '(18 of 26)'; the dict, the 26-class Bonferroni denominator, and the m=6 headline all reproduce EXACTLY; declared at the skeleton §3 before the run, recorded never silent, flagged for adjudication (the register is orchestrator text correctable by dated amendment; this lane never edits it)",
            "S2: the 'band-inexpressible at any conventional level' justification is imprecise for 1 of the 15 small classes at Bonferroni (mass 15, size 4: band [0,3]) and for sizes 2–4 at raw-95 — the actual band columns carry the truth; verdict unaffected (all small classes k_c = 0)",
            "S3: the churned 45 span 9 of the 26 mass classes with k_c > 0 — churn is NOT concentrated in the light classes (λ200's surprise (iii) quantified per-identity: every mass class 4..11 and 13 carries churn, the heaviest churned identity has mass 13, none of the 15 small classes (mass ≥ 15) churned)",
        ],
        "riders": {
            "lambda181_split": "sub-extensivity extends undiluted (1,262 ≪ 1,849 at 3,000 nets; LIVE universality 2,121/2,121 = 100%); saturation falsified — the 433 a two-block snapshot",
            "per_identity_never_pooled": "every statistic is a per-identity count over the 433-cohort; classes are level-sets of per-identity mass; NO union grid, NO pooled identity",
            "lambda187_scope": "at this sample only (the pinned 433-cohort at the pinned id-block frame); no asymptotic claim, no family law",
            "mixed_convention_axis": "the same fourth convention (11-int) artifacts read; never a new convention",
            "incumbent_cap": "incumbent-family named follow-up, adjudication-licensed closeout — NO NEW INCUMBENT CLAIM",
        },
        "cost_note": "registered stamps only in l209-cost.json; the wrapper re-run is costed on the isolated $TMPDIR ledger per the standing protocol (λ172 §12.2)",
    }
    with open(args.out, "w") as f:
        json.dump(record, f, indent=1, sort_keys=True)
        f.write("\n")
    with open(args.cost_out, "w") as f:
        json.dump({"registered_run_cpu_seconds": float(cpu),
                   "registered_run_wall_seconds": round(wall, 6),
                   "ceiling_cpu_seconds": 180,
                   "note": "registered stamps only; wrapper isolated"}, f, indent=1, sort_keys=True)
        f.write("\n")
    print(f"VERDICT: {verdict} | anchors all six exact | {len(per_class)} classes "
          f"({len(testable)} tested / {len(small_entries)} carried) | cpu {float(cpu):.6f}s")

if __name__ == "__main__":
    main()
