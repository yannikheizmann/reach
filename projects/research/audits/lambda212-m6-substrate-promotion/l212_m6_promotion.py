#!/usr/bin/env python3
"""λ212 (unit 228) — W16-D M6-SUBSTRATE-PROMOTION — the registered probe.

PURE RECORD ANALYSIS (the λ183 no-re-run limit): stdlib only; NO machinery
import; the λ199 corpus pass is NEVER re-run — every number is read from the
frozen machine record audits/lambda199-sebl-corpus-price/results-l199.json
(the λ199 registered run's own measured values, deserialized only).

The promoted clause (register §D bars, VERBATIM frozen at the lane skeleton
f2e0d77; the N2-tightened falsifier gloss GOVERNS):
  every M=6 stored cell <= 68 B (the measured max; any cell > 68 B falsifies
  the promoted clause's RECORDED BOUND) AND the stratum min >= 41 B — the
  promotion registers the stratum clause [41, 68] B at M=6 with the per-cell
  table.

The WIT-MIN per-cell convention (λ193's pin, λ151-descended, ADJUDICATED):
per witness str(Fraction(x))+','+str(Fraction(y))+','+str(Fraction(v)),
2 comma bytes per witness, witnesses ';'-joined, (k-1) separators.

Deterministic record: results-l212.json carries NO timing fields (cost
isolated in l212-cost.json, structural isolation — the λ206 idiom); exact
integers + exact Fractions only in every decision path; floats nowhere in
the record.
"""

import hashlib
import json
import os
import sys
import time
from fractions import Fraction

REPO = "/Users/yannikheizmann/github/research"
SUBSTRATE_REL = "audits/lambda199-sebl-corpus-price/results-l199.json"
SUBSTRATE_SHA = (
    "42cbb516402c64cb901ddd6d4e8e1e843f271b213246a84686c625090133b9fd"
)
BOUND_MAX_B = 68   # the clause's recorded max bound (per_M["6"].max)
BOUND_MIN_B = 41   # the clause's recorded min bound (per_M["6"].min)
BUDGET_112 = 112   # the λ199 co-report budget (context only, never a clause here)
EXPECTED_PAIRS = [5, 7, 8, 16, 31, 71, 78]  # the λ199 record's own M=6 census


def cpu_now():
    return time.process_time()


def die(msg):
    print("KILL: " + msg)
    sys.exit(1)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    outdir = sys.argv[sys.argv.index("--outdir") + 1] if "--outdir" in sys.argv \
        else os.path.join(REPO, "audits", "lambda212-m6-substrate-promotion")
    substrate_path = os.path.join(REPO, SUBSTRATE_REL)

    ledger = {"lane": "lambda212-m6-substrate-promotion", "stages": {}}

    # ---------------- load + sha-pin (F1a) ----------------
    t0 = cpu_now()
    measured_sha = sha256_file(substrate_path)
    if measured_sha != SUBSTRATE_SHA:
        die("F1a substrate sha-pin divergence: %s != %s" % (measured_sha, SUBSTRATE_SHA))
    with open(substrate_path) as f:
        rec = json.load(f)
    t1 = cpu_now()
    ledger["stages"]["load_sha_pin"] = round(t1 - t0, 6)

    # ---------------- F1 legs (record-consistency; KILL on divergence) ----------------
    f1 = {}

    # F1b: the main cells array — M == "6" filter yields exactly 24 cells
    cells = rec["cells"]
    m6_main = [c for c in cells if c["M"] == "6"]
    if len(m6_main) != 24:
        die("F1b main-array M=6 filter yields %d cells, expected 24" % len(m6_main))
    keys_main = sorted((c["pair"], c["step"]) for c in m6_main)
    mro = rec["m6_report_only"]["cells"]
    keys_mro = sorted((c["pair"], c["step"]) for c in mro)
    if keys_main != keys_mro:
        die("F1b (pair,step) key sets diverge between cells[] and m6_report_only.cells")

    # F1e: wit_min byte-equal key-by-key across the two carriers
    wit_main = {(c["pair"], c["step"]): c["wit_min"] for c in m6_main}
    wit_mro = {(c["pair"], c["step"]): c["wit_min"] for c in mro}
    if wit_main != wit_mro:
        die("F1e wit_min values diverge between the two per-cell carriers")

    # F1d: over_112 flags all false; mism all 0; pair set exact; every row tier C
    if any(c["over_112"] for c in m6_main):
        die("F1d an M=6 row carries over_112 true in the λ199 record")
    if any(c["mism"] != 0 for c in m6_main):
        die("F1d an M=6 row carries mism != 0")
    pairs_measured = sorted(set(c["pair"] for c in m6_main))
    if pairs_measured != EXPECTED_PAIRS:
        die("F1d pair set diverges: %s != %s" % (pairs_measured, EXPECTED_PAIRS))
    if any(c["tier"] != "C" for c in m6_main):
        die("F1d a non-tier-C row in the M=6 stratum")

    # F1c: per_M["6"] re-derived from the 24 per-cell rows — every field byte-equal
    wits = sorted(Fraction(c["wit_min"]) for c in m6_main)
    n = len(wits)
    median = (wits[n // 2 - 1] + wits[n // 2]) / 2  # n even (24): exact Fraction
    # the λ199 record's own median-string convention: "num/den" ALWAYS (e.g. "61/1",
    # "45/1", "21489/413") — NOT str(Fraction) (which renders integers bare, "61").
    # Caught by this probe's own F1c KILL at the pre-registration smoke (defect #1,
    # recorded at the results layer); the fix mirrors the record's convention.
    median_str = "%d/%d" % (median.numerator, median.denominator)
    rederived = {
        "k_move_max": max(c["k_move"] for c in m6_main),
        "k_move_min": min(c["k_move"] for c in m6_main),
        "max": int(wits[-1]),
        "median": median_str,
        "min": int(wits[0]),
        "n": n,
        "n_over_112": sum(1 for w in wits if w > BUDGET_112),
    }
    per_m6 = rec["per_M"]["6"]
    if rederived != per_m6:
        die("F1c per_M[\"6\"] re-derivation diverges from the record's own block: "
            "%s != %s" % (json.dumps(rederived, sort_keys=True),
                          json.dumps(per_m6, sort_keys=True)))
    f1["legs"] = {
        "f1a_sha_pin": "PASS",
        "f1b_24_cells_two_carriers_keymatch": "PASS",
        "f1c_per_m6_rederived_byte_equal": "PASS",
        "f1d_flags_mism_pairs_tierc": "PASS",
        "f1e_wit_min_key_by_key": "PASS",
    }
    f1["per_m6_rederived"] = rederived
    f1["per_m6_record"] = per_m6
    f1["pairs"] = pairs_measured
    f1["tiers"] = sorted(set(c["tier"] for c in m6_main))
    t2 = cpu_now()
    ledger["stages"]["f1_record_consistency"] = round(t2 - t1, 6)

    # ---------------- F2: THE PROMOTED CLAUSE (the registered read) ----------------
    max_b = int(wits[-1])
    min_b = int(wits[0])
    n_over_68 = sum(1 for w in wits if w > BOUND_MAX_B)
    n_under_41 = sum(1 for w in wits if w < BOUND_MIN_B)
    bar_max_le_68 = n_over_68 == 0
    bar_min_ge_41 = n_under_41 == 0
    falsifier_fired = not (bar_max_le_68 and bar_min_ge_41)
    clause = {
        "m_equals": "6",
        "stratum_clause_B": [BOUND_MIN_B, BOUND_MAX_B],
        "n_cells": n,
        "max_wit_min_B": max_b,
        "min_wit_min_B": min_b,
        "median_wit_min_B": median_str,
        "bar_max_le_68": bar_max_le_68,
        "bar_min_ge_41": bar_min_ge_41,
        "n_over_68": n_over_68,
        "n_under_41": n_under_41,
        "falsifier_fired": falsifier_fired,
        "registered": not falsifier_fired,
        "falsifier_gloss_n2": (
            "the falsifier tests the promoted clause's RECORDED BOUND "
            "(per_M[\"6\"]'s [41, 68]), never 'the stratum reading' as a "
            "free-floating object"
        ),
        "n_over_112_lambda199_budget_context_only": rederived["n_over_112"],
    }
    t3 = cpu_now()
    ledger["stages"]["f2_clause_read"] = round(t3 - t2, 6)

    # ---------------- the per-cell table (the deliverable) ----------------
    per_cell_table = [
        {
            "pair": c["pair"],
            "step": c["step"],
            "tier": c["tier"],
            "k": c["k"],
            "k_move": c["k_move"],
            "mism": c["mism"],
            "wit_min_B": c["wit_min"],
        }
        for c in sorted(m6_main, key=lambda c: (c["pair"], c["step"]))
    ]

    # ---------------- the record (NO timing fields — structural isolation) ----------------
    result = {
        "lane": "lambda212-m6-substrate-promotion",
        "label": "λ212 / unit 228",
        "surface": "W16-D M6-SUBSTRATE-PROMOTION (wave-16 register §D + AMENDMENT 1 §H N2)",
        "substrate": {
            "path": SUBSTRATE_REL,
            "sha256": SUBSTRATE_SHA,
            "record": "the λ199 (unit 215) ADJUDICATED registered run — read-only, never re-run",
        },
        "f1": f1,
        "clause": clause,
        "per_cell_table": per_cell_table,
        "convention": (
            "per-cell WIT-MIN bytes under the λ151-descended ADJUDICATED "
            "convention (λ193's pin): per witness "
            "str(Fraction(x))+','+str(Fraction(y))+','+str(Fraction(v)), "
            "2 comma bytes per witness, witnesses ';'-joined, (k-1) separators"
        ),
        "quarantine_supersession": {
            "superseded": "the λ199 adjudication's REPORT-ONLY quarantine of the 24-cell M=6 corpus datum",
            "route": "the λ199 adjudication's own promotion clause — its own dated register surface",
            "this_surface": "W16-D, λ212/228, dated 2026-11-22 (this record's dated layer)",
            "never_silent": True,
        },
        "riders": [
            "WIT-MIN per-cell convention (λ193's pin) — stated on every byte figure",
            "λ142 byte conventions on every byte restatement (convention-sensitivity datum carried; "
            "CH-MIN UNADJUDICATED-FLAGGED rides CH-MIN-lineage constants only — none appear here)",
            "per-cell counts only, never pooled (no cross-M aggregate computed anywhere)",
            "the M=6 register premise's own quarantine history stated (promotion supersedes quarantine, dated)",
            "f226537 never-structural-identity (cost-grade measurements under the pinned convention)",
            "identity-grade != cost-grade (λ190)",
            "λ187 no-general-statement scope rider (this substrate, this family, these conventions)",
        ],
    }
    t4 = cpu_now()
    ledger["stages"]["table_compose"] = round(t4 - t3, 6)

    # forbidden-import assertion (run end)
    banned = [m for m in sys.modules
              if m.startswith("probe_pair87") or m.startswith("l78-fg-p1-verify")]
    if banned:
        die("forbidden import detected: %s" % banned)
    assert not any("lambda199" in m or "probe_l199" in m for m in sys.modules), \
        "machinery import detected"

    os.makedirs(outdir, exist_ok=True)
    results_path = os.path.join(outdir, "results-l212.json")
    with open(results_path, "w") as f:
        json.dump(result, f, sort_keys=True, indent=1)
        f.write("\n")
    t5 = cpu_now()
    ledger["stages"]["write"] = round(t5 - t4, 6)
    ledger["stages"]["total"] = round(t5 - t0, 6)
    ledger["verdict"] = {
        "falsifier_fired": falsifier_fired,
        "registered": not falsifier_fired,
        "stratum_clause_B": [min_b, max_b],
        "record_sha256": sha256_file(results_path),
    }
    with open(os.path.join(outdir, "l212-cost.json"), "w") as f:
        json.dump(ledger, f, sort_keys=True, indent=1)
        f.write("\n")

    print("λ212 registered run complete:")
    print("  F1 legs: 5/5 PASS (sha-pin; 24 cells two-carrier keymatch; per_M[6] "
          "re-derived byte-equal; flags/mism/pairs/tier-C; wit_min key-by-key)")
    print("  F2 clause: n=24, min=%d B, max=%d B, median=%s, n_over_68=%d, "
          "n_under_41=%d" % (min_b, max_b, str(median), n_over_68, n_under_41))
    print("  stratum clause [%d, %d] B at M=6: %s" % (
        min_b, max_b, "REGISTERED" if not falsifier_fired else "FALSIFIER FIRED (KILL)"))
    print("  record: %s (sha256 %s)" % (results_path, ledger["verdict"]["record_sha256"]))
    print("  cost: %s CPU-s" % ledger["stages"]["total"])


if __name__ == "__main__":
    main()
