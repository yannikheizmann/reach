#!/usr/bin/env python3
"""λ211 — THE MACHINE WRAPPER (the λ192/λ193/λ202/λ203 idiom).

Snapshot the registered record (sha256) → re-run the UNMODIFIED executor
in an ISOLATED system-temp directory (nice 19) → byte-compare. The
registered record's schema is TIMING-FREE BY DESIGN (no date stamps, no
cpu/wall leaves in results-l211.json), so the timing-class clause is
VACUOUS BY DESIGN: byte_identical must be TRUE outright with 0 diverging
keys of ANY class. The cost ledger is compared structurally with the
declared timing keys (cpu_seconds, wall_seconds, max_rss_kb) excluded.
The registered records are re-hashed and must be BYTE-UNCHANGED.
Wrapper-rerun artifacts stay UNTRACKED. Verdict declared, never silent.
"""

import hashlib
import json
import os
import shutil
import subprocess
import sys

LANE_DIR = os.path.dirname(os.path.abspath(__file__))
EXECUTOR = os.path.join(LANE_DIR, "l211_executor.py")
RESULTS = os.path.join(LANE_DIR, "results-l211.json")
COST = os.path.join(LANE_DIR, "l211-cost.json")
RERUN_ROOT = ("/private/var/folders/r4/s2bx_vy15gn3q577fk3d6pjc0000gn/T/"
              "opencode")
TIMING_KEYS = {"cpu_seconds", "wall_seconds", "max_rss_kb"}
# DATED ADDITION 2026-11-22, 09:09 CET (the λ194 first-invocation precedent,
# fired at wrapper invocation 1 — the FAIL record preserved at
# wrapper-rerun/l211-wrapper-invocation1-FAIL.json): ceiling_share_percent
# is a TIMING-DERIVED leaf (100 × cpu_seconds / ceiling), derived wholly
# from the timing-class cpu measurement; the invocation-1 key set omitted
# it and mis-classified the rerun's 0.0017-vs-0.0018 pp cost-share
# rounding as non-timing. The registered record (results-l211.json,
# timing-free, byte-identical both invocations) was NEVER touched; the
# cost ledger's own values are untouched (both invocations' cost files
# stand as written); only the WRAPPER's timing-key classification gains
# this derived leaf. Verdict declared, never silent.
TIMING_KEYS = {"cpu_seconds", "wall_seconds", "max_rss_kb",
               "ceiling_share_percent"}


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def structural_diff(a, b, prefix=""):
    diffs = []
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a:
                diffs.append(f"+{prefix}{k}")
            elif k not in b:
                diffs.append(f"-{prefix}{k}")
            else:
                diffs += structural_diff(a[k], b[k], f"{prefix}{k}.")
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            diffs.append(f"~{prefix}len {len(a)} vs {len(b)}")
        else:
            for i, (x, y) in enumerate(zip(a, b)):
                diffs += structural_diff(x, y, f"{prefix}[{i}].")
    elif a != b:
        diffs.append(f"~{prefix}{a!r} vs {b!r}")
    return diffs


def main():
    # (i) snapshot the registered records
    reg_results_sha = sha256_file(RESULTS)
    reg_cost_sha = sha256_file(COST)

    # (ii) isolated re-run of the UNMODIFIED executor
    rerun_dir = os.path.join(RERUN_ROOT, "l211-wrapper-rerun")
    if os.path.isdir(rerun_dir):
        shutil.rmtree(rerun_dir)
    os.makedirs(rerun_dir, exist_ok=True)
    proc = subprocess.run(
        ["nice", "-n", "19", sys.executable, EXECUTOR, rerun_dir],
        capture_output=True, text=True,
    )
    assert proc.returncode == 0, (
        f"WRAPPED-RUN FAIL: executor exited {proc.returncode}\n"
        f"{proc.stdout}\n{proc.stderr}"
    )
    rerun_results = os.path.join(rerun_dir, "results-l211.json")
    rerun_cost = os.path.join(rerun_dir, "l211-cost.json")

    # (iii) byte-compare
    with open(RESULTS, "rb") as f:
        reg_bytes = f.read()
    with open(rerun_results, "rb") as f:
        rerun_bytes = f.read()
    byte_identical = reg_bytes == rerun_bytes
    diverging_keys = []
    if not byte_identical:
        # classify every divergence; timing-class keys are VACUOUS BY
        # DESIGN here (the schema is timing-free), so ANY divergence is
        # non-timing-class by construction — classify honestly anyway.
        reg_j = json.loads(reg_bytes)
        rerun_j = json.loads(rerun_bytes)
        raw = structural_diff(reg_j, rerun_j)
        diverging_keys = [d for d in raw
                          if not any(k in d for k in TIMING_KEYS)]
        timing_class = [d for d in raw if any(k in d for k in TIMING_KEYS)]
    else:
        timing_class = []

    # cost ledger: structural compare, timing keys excluded
    with open(COST) as f:
        reg_cost = json.load(f)
    with open(rerun_cost) as f:
        rerun_cost = json.load(f)
    cost_raw = structural_diff(reg_cost, rerun_cost)
    cost_timing = [d for d in cost_raw if any(k in d for k in TIMING_KEYS)]
    cost_non_timing = [d for d in cost_raw
                       if not any(k in d for k in TIMING_KEYS)]

    # (iv) registered records re-hashed BYTE-UNCHANGED
    reg_results_sha_after = sha256_file(RESULTS)
    reg_cost_sha_after = sha256_file(COST)
    records_unchanged = ((reg_results_sha == reg_results_sha_after)
                         and (reg_cost_sha == reg_cost_sha_after))

    first_invocation_pass = byte_identical and not diverging_keys \
        and not cost_non_timing and records_unchanged
    verdict = "PASS — WRAPPED-OK" if first_invocation_pass else \
        "FAIL — the λ194 first-invocation precedent fires: a dated " \
        "executor addition NEVER touching the registered record, the " \
        "FAIL record preserved, the verdict declared never silent"

    wrapper = {
        "wrapper": "l211",
        "idiom": "λ192/λ193/λ202/λ203 snapshot → isolated rerun → byte-compare",
        "rerun_dir": rerun_dir,
        "registered_results_sha256": reg_results_sha,
        "rerun_results_sha256": sha256_file(rerun_results),
        "byte_identical": byte_identical,
        "n_diverging_keys_non_timing": len(diverging_keys),
        "diverging_keys_non_timing": diverging_keys,
        "timing_class_clause": "VACUOUS BY DESIGN (timing-free schema)",
        "timing_class_diffs_observed": timing_class,
        "cost_ledger_structurally_identical_modulo_timing":
            not cost_non_timing,
        "cost_timing_class_diffs": sorted(cost_timing),
        "cost_non_timing_diffs": cost_non_timing,
        "registered_records_rehashed_byte_unchanged": records_unchanged,
        "first_invocation": first_invocation_pass,
        "verdict": verdict,
        "rerun_cost_isolated_note": ("the rerun's own cpu/wall cost is "
                                     "charged to the isolated rerun "
                                     "ledger (l211-cost.json in the "
                                     "rerun dir), NEVER merged into the "
                                     "registered record"),
    }
    out = os.path.join(LANE_DIR, "wrapper-rerun", "l211-wrapper.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        json.dump(wrapper, f, indent=1, sort_keys=True)
        f.write("\n")
    print(json.dumps(wrapper, indent=1, sort_keys=True))
    sys.exit(0 if first_invocation_pass else 1)


if __name__ == "__main__":
    main()
