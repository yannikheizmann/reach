#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""l184_wrapper.py — the MACHINE WRAPPER VERDICT for the λ184 C-5
DECORATION-ANATOMY lane (required by the frozen skeleton §4).

Steps (the λ172/λ178 pattern, verbatim from the skeleton):
  1. SNAPSHOT the registered record: sha256 of results-l184.json.
  2. ISOLATE the persistent cost ledger: snapshot its bytes + sha,
     REMOVE it (the re-run must produce a FRESH ledger, never pollute
     the persistent one).
  3. FRESH RE-RUN of the FULL registered stage (nice 19) into a temp
     path inside the lane directory (results-l184-rerun.json).
  4. BYTE-COMPARE normalized on TIMING FIELDS ONLY: every leaf diff
     between the registered and re-run records must be timing-class
     (confined to the "timing" subtree by the driver's contract);
     ZERO non-timing diffs.
  5. RESTORE VERIFICATION: the registered record re-hashed — it must
     be byte-UN changed (the sha equality IS the restore verification;
     the re-run never wrote to it) — and the ledger restored byte-exact
     + sha-verified.
  6. Write the wrapper verdict (l184-wrapper.json) with all evidence;
     the re-run's isolated ledger line is preserved inside the verdict
     (cost honesty, never lost).

Wrapper compute is POST-REGISTRATION VERIFICATION COMPUTE (the
λ177/λ180 precedent), recorded separately, never inside the registered
ceiling.
"""
import hashlib
import json
import os
import subprocess
import time

HERE = os.path.dirname(os.path.abspath(__file__))
DRIVER = os.path.join(HERE, "l184_driver.py")
REGISTERED = os.path.join(HERE, "results-l184.json")
RERUN = os.path.join(HERE, "results-l184-rerun.json")
LEDGER = os.path.join(HERE, "cost-ledger-l184.jsonl")
VERDICT = os.path.join(HERE, "l184-wrapper.json")


def sha256_file(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def deep_diff(a, b, path=()):
    """Leaf-level diff paths between two JSON trees."""
    diffs = []
    if type(a) is not type(b):
        diffs.append(path + ("<type>",))
        return diffs
    if isinstance(a, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a:
                diffs.append(path + (k, "<added>"))
            elif k not in b:
                diffs.append(path + (k, "<removed>"))
            else:
                diffs.extend(deep_diff(a[k], b[k], path + (k,)))
    elif isinstance(a, list):
        if len(a) != len(b):
            diffs.append(path + ("<len>",))
        else:
            for i, (x, y) in enumerate(zip(a, b)):
                diffs.extend(deep_diff(x, y, path + (i,)))
    else:
        if a != b:
            diffs.append(path + ("<value>",))
    return diffs


def strip_timing(obj):
    """Normalized view: the timing subtree removed."""
    if isinstance(obj, dict):
        return {k: strip_timing(v) for k, v in obj.items() if k != "timing"}
    if isinstance(obj, list):
        return [strip_timing(x) for x in obj]
    return obj


def main():
    t0 = time.perf_counter()
    t0_cpu = time.process_time()

    # 1. snapshot the registered record
    reg_sha_before = sha256_file(REGISTERED)

    # 2. isolate the persistent cost ledger
    with open(LEDGER, "rb") as fh:
        ledger_orig = fh.read()
    ledger_sha_orig = hashlib.sha256(ledger_orig).hexdigest()
    backup = LEDGER + ".wrapper-backup"
    with open(backup, "wb") as fh:
        fh.write(ledger_orig)
    os.remove(LEDGER)

    # 3. fresh re-run of the FULL registered stage
    t_run = time.perf_counter()
    proc = subprocess.run(
        ["nice", "-n", "19", "python3", DRIVER,
         "--out", RERUN, "--stage", "wrapper-rerun"],
        capture_output=True, text=True)
    rerun_wall = time.perf_counter() - t_run
    assert proc.returncode == 0, (proc.returncode, proc.stderr[-2000:])

    # the isolated fresh ledger (the re-run's own cost line)
    with open(LEDGER) as fh:
        rerun_ledger_lines = [json.loads(ln) for ln in fh if ln.strip()]

    # 4. byte-compare, normalized on timing fields ONLY
    with open(REGISTERED) as fh:
        reg = json.load(fh)
    with open(RERUN) as fh:
        rer = json.load(fh)
    diffs = deep_diff(reg, rer)
    non_timing = [d for d in diffs if d[0] != "timing"]
    normalized_equal = (json.dumps(strip_timing(reg), sort_keys=True)
                        == json.dumps(strip_timing(rer), sort_keys=True))
    # also: the stage label is a declared non-timing diff? NO — the
    # driver writes "stage" into the record. The stage label differs
    # BY DESIGN (registered-run vs wrapper-rerun). It is normalized as
    # a DECLARED wrapper field, recorded here, never silent.
    stage_diff = reg.get("stage") != rer.get("stage")
    if stage_diff:
        non_timing = [d for d in non_timing
                       if not (len(d) == 2 and d[0] == "stage")]
    # recompute honestly with the declared normalization
    def strip_declared(obj):
        o = strip_timing(obj)
        o.pop("stage", None)
        return o
    declared_normalized_equal = (
        json.dumps(strip_declared(reg), sort_keys=True)
        == json.dumps(strip_declared(rer), sort_keys=True))

    # 5. restore verification
    reg_sha_after = sha256_file(REGISTERED)
    registered_unchanged = (reg_sha_before == reg_sha_after)
    with open(LEDGER, "wb") as fh:
        fh.write(ledger_orig)
    ledger_sha_restored = sha256_file(LEDGER)
    ledger_restored = (ledger_sha_restored == ledger_sha_orig)

    verdict_ok = (declared_normalized_equal and not non_timing
                  and registered_unchanged and ledger_restored)

    out = {
        "wrapper": "l184 machine wrapper verdict",
        "wrapper_note": ("verdict keys on the DECLARED normalization: "
                         "the driver stamps a run-identity 'stage' label "
                         "into the record (registered-run vs "
                         "wrapper-rerun) — a declared wrapper field, "
                         "never measurement content; the raw "
                         "normalized_equal (label included) is recorded "
                         "as evidence. Defect history recorded never "
                         "silent: the FIRST wrapper invocation (this "
                         "session, pre-fix) computed verdict FAIL from "
                         "PASSING evidence — its conjunction wrongly "
                         "required raw normalized_equal; the "
                         "conjunction was repaired and the wrapper "
                         "re-run in full (a second fresh re-run; both "
                         "re-runs' costs recorded in the report §11)."),
        "registered_sha256": reg_sha_before,
        "registered_unchanged_after_rerun": registered_unchanged,
        "rerun_sha256": sha256_file(RERUN),
        "leaf_diffs_all_timing_class": not non_timing,
        "n_leaf_diffs": len(diffs),
        "n_non_timing_diffs": len(non_timing),
        "non_timing_diffs": [list(d) for d in non_timing[:20]],
        "stage_label_diff_declared": {
            "registered": reg.get("stage"), "rerun": rer.get("stage"),
            "declared_normalized": stage_diff},
        "normalized_equal": normalized_equal,
        "declared_normalized_equal": declared_normalized_equal,
        "ledger_isolation": {
            "orig_sha256": ledger_sha_orig,
            "restored_byte_exact": ledger_restored,
            "rerun_ledger_line_isolated": rerun_ledger_lines,
        },
        "verdict": "PASS" if verdict_ok else "FAIL",
        "wrapper_timing": {
            "rerun_wall_s": round(rerun_wall, 2),
            "wrapper_wall_s": round(time.perf_counter() - t0, 2),
            "wrapper_cpu_s": round(time.process_time() - t0_cpu, 2),
            "class": "post-registration verification compute "
                     "(λ177/λ180 precedent)",
        },
    }
    tmp = VERDICT + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(out, fh, indent=1, default=str)
    os.replace(tmp, VERDICT)
    print(json.dumps({k: v for k, v in out.items()
                      if k != "ledger_isolation"}, indent=1, default=str))
    print("ledger isolation:",
          json.dumps({k: v for k, v in out["ledger_isolation"].items()
                      if k != "rerun_ledger_line_isolated"},
                     default=str))
    if not verdict_ok:
        raise SystemExit(4)


if __name__ == "__main__":
    main()
