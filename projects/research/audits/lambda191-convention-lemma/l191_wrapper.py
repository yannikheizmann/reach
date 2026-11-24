#!/usr/bin/env python3
"""l191_wrapper.py — the λ191 machine wrapper (the λ172/λ178/λ184 idiom).

Snapshot the registered record → fresh nice-19 re-run of the FULL
registered stage to an ISOLATED temp path → byte-compare the two
records normalized on TIMING-CLASS fields ONLY (+ the ONE declared
run-identity 'stage' label, the λ184 precedent) → assert ZERO
non-timing measurement diffs → re-hash the registered record
byte-unchanged (the sha equality IS the restore verification) →
the persistent cost ledger ISOLATED on the re-run (snapshot + remove →
restore byte-exact + sha). Verdict record: l191-wrapper.json.
"""
import json, hashlib, subprocess, sys, shutil, time

REG = "audits/lambda191-convention-lemma/results-l191.json"
RERUN = "audits/lambda191-convention-lemma/results-l191-rerun.json"
LEDGER = "audits/lambda191-convention-lemma/cost-ledger-l191.jsonl"
LEDGER_SNAP = LEDGER + ".wrapper-backup"
DRV = "audits/lambda191-convention-lemma/l191_driver.py"

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

# 1. snapshot
reg_sha = sha(REG)
led_sha = sha(LEDGER)
shutil.copy2(LEDGER, LEDGER_SNAP)
import os
os.remove(LEDGER)   # ledger ISOLATED on the re-run (the driver never
                    # writes it — belt-and-braces per the λ172 rule)

# 2. fresh re-run, nice 19, isolated out-path
t0 = time.process_time()
r = subprocess.run(["nice", "-n", "19", sys.executable, DRV,
                    "wrapper-rerun", RERUN],
                   capture_output=True, text=True)
t_wrap = time.process_time() - t0
assert r.returncode == 0, r.stderr[-2000:]

# 3. byte-compare normalized on timing-class ONLY (+ declared stage label)
reg = json.load(open(REG)); rer = json.load(open(RERUN))
diffs = []
def walk(a, b, p=""):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a: diffs.append((p + "/" + k, "<absent>", b[k])); continue
            if k not in b: diffs.append((p + "/" + k, a[k], "<absent>")); continue
            walk(a[k], b[k], p + "/" + k)
    elif a != b:
        diffs.append((p, a, b))
walk(reg, rer)
TIMING = lambda p: p.startswith("/timing") or p == "/stage"
non_timing = [d for d in diffs if not TIMING(d[0])]

# 4. restore verification: the registered record re-hashed byte-unchanged
reg_sha_after = sha(REG)
led_sha_after = sha(LEDGER) if os.path.exists(LEDGER) else None
shutil.copy2(LEDGER_SNAP, LEDGER)          # restore the original ledger
led_restored = sha(LEDGER)
verdict = {
    "wrapper": "l191 machine wrapper (λ172/λ178/λ184 idiom)",
    "registered_record_sha256": reg_sha,
    "registered_record_sha256_after_rerun": reg_sha_after,
    "registered_unchanged_after_rerun": reg_sha == reg_sha_after,
    "rerun_record": RERUN,
    "leaf_diffs": [{"path": p, "registered": a, "rerun": b} for p, a, b in diffs],
    "n_leaf_diffs": len(diffs),
    "all_diffs_timing_or_declared_stage_label": all(TIMING(d[0]) for d in diffs),
    "non_timing_diffs": non_timing,
    "n_non_timing_diffs": len(non_timing),
    "normalization_rule": ("timing-class fields (/timing/*) + the ONE "
        "declared run-identity 'stage' label (the λ184 precedent; "
        "wrapper bookkeeping, never measurement content)"),
    "ledger_isolated": {"snapshot_sha": led_sha, "restored_sha": led_restored,
                        "restored_byte_exact": led_sha == led_restored,
                        "note": "the driver never writes the ledger; "
                                "isolation executed anyway per the λ172 rule"},
    "wrapper_cpu_s": t_wrap,
    "VERDICT": "PASS" if (reg_sha == reg_sha_after and len(diffs) > 0
                          and all(TIMING(d[0]) for d in diffs)
                          and len(non_timing) == 0
                          and led_sha == led_restored) else "FAIL",
}
with open("audits/lambda191-convention-lemma/l191-wrapper.json", "w") as f:
    json.dump(verdict, f, indent=1, sort_keys=True); f.write("\n")
print(json.dumps(verdict, indent=1)[:2200])
