#!/usr/bin/env python3
"""λ234 — the machine wrapper (snapshot → re-run → byte-compare; verdict
DECLARED never silent; the standing process rule binds).

- The rerun subprocess is SINGLE-niced (`nice -n 19` exactly once — never
  double-niced, the macOS EPERM class); the wrapper parent is NOT niced.
- The rerun executes the UNMODIFIED executor into an ISOLATED system-temp
  sandbox; its cost ledger is ISOLATED there (the λ172 stale-ledger lesson) —
  never merged into the lane dir.
- results-l234.json is TIMING-FREE by design: it must be BYTE-IDENTICAL (any
  content diff = FAIL).  l234-cost.json diffs are allowed EXACTLY the declared
  timing keys {process_cpu_s, wall_time_s, utc, maxrss_kb, niceness,
  ceiling_fraction}; any other key differing = FAIL.
- The registered records are re-hashed at the end: byte-unchanged.
- Sandbox artifacts are UNTRACKED (removed; only hashes + verdict enter the
  committed wrapper record).
"""

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
EXECUTOR = os.path.join(HERE, "l234_executor.py")
LANE = os.path.join(HERE, "results-l234.json")
LANE_COST = os.path.join(HERE, "l234-cost.json")
TIMING_KEYS = {"process_cpu_s", "wall_time_s", "utc", "maxrss_kb", "niceness",
               "ceiling_fraction"}


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def main():
    snap_res, snap_cost = sha(LANE), sha(LANE_COST)
    tmp = tempfile.mkdtemp(prefix="l234-wrapper-rerun-",
                           dir="/private/var/folders/r4/s2bx_vy15gn3q577fk3d6pjc0000gn/T/opencode")
    try:
        rerun_dir = os.path.join(tmp, "rerun")
        # SINGLE-niced rerun subprocess; wrapper parent NOT niced
        proc = subprocess.run(["nice", "-n", "19", sys.executable, EXECUTOR, rerun_dir],
                              capture_output=True, text=True)
        rerun_ok = proc.returncode == 0
        r_res = os.path.join(rerun_dir, "results-l234.json")
        r_cost = os.path.join(rerun_dir, "l234-cost.json")
        results_byte_identical = open(LANE, "rb").read() == open(r_res, "rb").read()
        c1 = json.load(open(LANE_COST))
        c2 = json.load(open(r_cost))
        timing_diffs, non_timing_diffs = {}, {}
        for k in sorted(set(c1) | set(c2)):
            if c1.get(k) != c2.get(k):
                (timing_diffs if k in TIMING_KEYS else non_timing_diffs)[k] = \
                    [c1.get(k), c2.get(k)]
        verdict = "PASS" if (rerun_ok and results_byte_identical
                            and not non_timing_diffs) else "FAIL"
        record = {
            "protocol": "snapshot -> single-niced UNMODIFIED-executor re-run in the "
                        "isolated system-temp sandbox -> byte-compare (timing-class "
                        "diffs ONLY); cost ledger ISOLATED in the sandbox; rerun "
                        "artifacts UNTRACKED (sandbox removed)",
            "snapshot": {"results_l234_sha256": snap_res,
                         "l234_cost_sha256": snap_cost},
            "rerun": {"returncode": proc.returncode,
                       "results_byte_identical": results_byte_identical,
                       "cost_timing_class_diffs": timing_diffs,
                       "cost_non_timing_diffs": non_timing_diffs},
            "allowed_timing_keys": sorted(TIMING_KEYS),
            "registered_records_rehashed_byte_unchanged":
                sha(LANE) == snap_res and sha(LANE_COST) == snap_cost,
            "verdict": verdict,
        }
        with open(os.path.join(HERE, "l234-wrapper.json"), "w") as fh:
            json.dump(record, fh, sort_keys=True, indent=1)
            fh.write("\n")
        print("WRAPPER %s — results byte-identical %s — timing diffs %d — "
              "non-timing diffs %d — registered records re-hashed byte-unchanged %s"
              % (verdict, results_byte_identical, len(timing_diffs),
                 len(non_timing_diffs),
                 record["registered_records_rehashed_byte_unchanged"]))
        if verdict != "PASS":
            sys.exit(1)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
