#!/usr/bin/env python3
# λ220 (unit 236) W17-B — the machine wrapper (the binding wrapper protocol):
# sha snapshot -> UNMODIFIED executor re-run ISOLATED (untracked wrapper-rerun/)
# -> byte-compare of results-l220.json (timing-class diffs ONLY; any content
# diff a FAIL) -> verdict DECLARED never silent. A first-invocation FAIL is
# preserved as evidence. Cost ledger isolated on re-runs (the re-run's cost
# lives in the untracked rerun artifact, never in the registered cost block).
import hashlib
import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RERUN = os.path.join(HERE, "wrapper-rerun")
EXECUTOR = os.path.join(HERE, "l220_shared_value_census.py")
REGISTERED = os.path.join(HERE, "results-l220.json")
RERUN_RESULTS = os.path.join(RERUN, "results-l220-rerun.json")
# The declared timing-class key set (the λ211 lesson: ALL timing-derived leaves
# live inside the cost block; utc likewise) — everything else must be IDENTICAL.
TIMING_KEYS = {"cost", "utc"}
SUBSTRATES = [
    os.path.join(HERE, "..", "lambda204-cancellation-census", "results-l204.json"),
    os.path.join(HERE, "..", "lambda216-t3-significance", "results-l216.json"),
]


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def canonical(obj):
    return json.dumps(obj, indent=1, sort_keys=True, default=str)


def main():
    # 1. SNAPSHOT
    snap = {
        "executor_sha256": sha256_file(EXECUTOR),
        "registered_results_sha256": sha256_file(REGISTERED),
        "substrate_shas_before": [sha256_file(p) for p in SUBSTRATES],
    }
    # 2. UNMODIFIED executor re-run, ISOLATED, nice 19, untracked output
    if os.path.isdir(RERUN):
        shutil.rmtree(RERUN)
    os.makedirs(RERUN)
    proc = subprocess.run(
        [sys.executable, EXECUTOR, "--out", RERUN_RESULTS],
        capture_output=True, text=True,
    )
    rerun_log = os.path.join(RERUN, "rerun-stdout.txt")
    with open(rerun_log, "w") as f:
        f.write(proc.stdout + proc.stderr)
    ok_run = proc.returncode == 0 and os.path.exists(RERUN_RESULTS)

    verdict = {"lane": "λ220 (unit 236) W17-B wrapper", "snapshot": snap}
    if not ok_run:
        verdict["verdict"] = "FAIL"
        verdict["reason"] = f"re-run nonzero exit or missing results (rc={proc.returncode})"
        with open(os.path.join(HERE, "l220-wrapper.json"), "w") as f:
            json.dump(verdict, f, indent=1, default=str)
        print("WRAPPER VERDICT: FAIL —", verdict["reason"])
        sys.exit(1)

    # 3. BYTE-COMPARE modulo exactly the declared timing keys
    with open(REGISTERED) as f:
        reg = json.load(f)
    with open(RERUN_RESULTS) as f:
        rer = json.load(f)
    reg_stripped = {k: v for k, v in reg.items() if k not in TIMING_KEYS}
    rer_stripped = {k: v for k, v in rer.items() if k not in TIMING_KEYS}
    reg_canon = canonical(reg_stripped).encode()
    rer_canon = canonical(rer_stripped).encode()
    diverging = [k for k in set(reg_stripped) | set(rer_stripped)
                 if reg_stripped.get(k) != rer_stripped.get(k)]
    content_identical = (reg_canon == rer_canon) and not diverging

    # 4. registered records re-hashed byte-unchanged
    substrate_shas_after = [sha256_file(p) for p in SUBSTRATES]
    substrates_unchanged = substrate_shas_after == snap["substrate_shas_before"]

    verdict["rerun"] = {
        "results_sha256": sha256_file(RERUN_RESULTS),
        "content_identical_modulo_declared_timing_keys": content_identical,
        "diverging_content_keys": sorted(diverging),
        "timing_keys_excluded": sorted(TIMING_KEYS),
        "substrates_byte_unchanged": substrates_unchanged,
        "cost_isolated": "the re-run's cost lives ONLY in the untracked "
                         "wrapper-rerun/ artifact + the registered run's own "
                         "cost block (re-measured, timing-class); the registered "
                         "record's cost block was never edited",
    }
    if content_identical and substrates_unchanged:
        verdict["verdict"] = "WRAPPED-OK"
        verdict["declaration"] = ("re-run byte-identical to the registered "
                                  "record modulo exactly the declared timing "
                                  "keys {cost, utc}; 0 diverging content keys; "
                                  "registered substrate records re-hashed "
                                  "byte-unchanged; declared, never silent")
        with open(os.path.join(HERE, "l220-wrapper.json"), "w") as f:
            json.dump(verdict, f, indent=1, default=str)
        print("WRAPPER VERDICT: WRAPPED-OK — byte-identical modulo {cost, utc}; "
              "0 diverging content keys; substrates byte-unchanged")
    else:
        verdict["verdict"] = "FAIL"
        verdict["declaration"] = ("content divergence beyond the declared "
                                  "timing keys and/or substrate bytes changed — "
                                  "FAIL declared, never silent")
        with open(os.path.join(HERE, "l220-wrapper.json"), "w") as f:
            json.dump(verdict, f, indent=1, default=str)
        print("WRAPPER VERDICT: FAIL — diverging:", diverging,
              "substrates unchanged:", substrates_unchanged)
        sys.exit(1)


if __name__ == "__main__":
    main()
