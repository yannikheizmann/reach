#!/usr/bin/env python3
# λ209 (unit 225) — W16-A CHURN-ANATOMY — the machine wrapper.
# The standing protocol (λ172 §12.2 / the λ204-adjudicated wrapper-isolated
# reading): snapshot the registered record (sha256) → re-run the executor in
# an ISOLATED $TMPDIR path (the registered record never touched) → leaf
# byte-compare (timing-class diffs ONLY) → re-hash the registered record
# BYTE-UNCHANGED → verdict declared in a committed machine record, never
# prose-only, never silent. The wrapper re-run's cost is charged on the
# ISOLATED $TMPDIR ledger, never the registered ledger.
import hashlib, json, os, resource, subprocess, sys, tempfile, time

LANE_DIR = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(LANE_DIR, "results-l209.json")
REG_COST = os.path.join(LANE_DIR, "l209-cost.json")
EXE = os.path.join(LANE_DIR, "l209_churn_anatomy.py")
# Timing-class leaves: measured CPU/wall + the clock stamp. EVERY other leaf
# must be byte-equal — any non-timing diff = FAIL.
TIMING_KEYS = {"cpu_seconds", "wall_seconds", "registered_stamp"}

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def leaf_diffs(a, b, path="$"):
    out = []
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a: out.append((f"{path}.{k}", "MISSING_IN_REGISTERED", b[k]))
            elif k not in b: out.append((f"{path}.{k}", "MISSING_IN_RERUN", a[k]))
            else: out += leaf_diffs(a[k], b[k], f"{path}.{k}")
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            out.append((path, "LIST_LEN", (len(a), len(b))))
        else:
            for i, (x, y) in enumerate(zip(a, b)):
                out += leaf_diffs(x, y, f"{path}[{i}]")
    else:
        if a != b:
            out.append((path, "LEAF", (a, b)))
    return out

def main():
    t0 = time.process_time()
    snap_reg = sha256(REG)
    snap_cost = sha256(REG_COST)
    tmp = tempfile.mkdtemp(prefix="l209-wrapper-")  # the isolated $TMPDIR ledger
    rerun_out = os.path.join(tmp, "results-l209-rerun.json")
    rerun_cost = os.path.join(tmp, "l209-cost-rerun.json")
    assert os.path.abspath(rerun_out) != os.path.abspath(REG)
    ru0 = resource.getrusage(resource.RUSAGE_CHILDREN)
    r = subprocess.run(["nice", "-n", "19", sys.executable, EXE,
                        "--out", rerun_out, "--cost-out", rerun_cost],
                       capture_output=True, text=True)
    ru1 = resource.getrusage(resource.RUSAGE_CHILDREN)
    assert r.returncode == 0, f"re-run FAILED: {r.stderr}"
    rerun_cpu = (ru1.ru_utime - ru0.ru_utime) + (ru1.ru_stime - ru0.ru_stime)
    reg = json.load(open(REG))
    rer = json.load(open(rerun_out))
    diffs = leaf_diffs(reg, rer)
    timing = [d for d in diffs if d[0].rsplit(".", 1)[-1] in TIMING_KEYS
              or d[0].rsplit(".", 1)[-1] in {"registered_run_cpu_seconds", "registered_run_wall_seconds"}]
    nontiming = [d for d in diffs if d not in timing]
    post_reg = sha256(REG)
    post_cost = sha256(REG_COST)
    byte_unchanged = (snap_reg == post_reg) and (snap_cost == post_cost)
    verdict = "PASS" if (not nontiming and byte_unchanged) else "FAIL"
    wrapper_own_cpu = time.process_time() - t0
    # the ISOLATED $TMPDIR ledger (never the registered ledger)
    iso_ledger = os.path.join(tmp, "l209-wrapper-cost-isolated.json")
    with open(iso_ledger, "w") as f:
        json.dump({"rerun_cpu_seconds": rerun_cpu,
                   "wrapper_own_cpu_seconds": wrapper_own_cpu,
                   "note": "isolated wrapper ledger — never the registered ledger"}, f, indent=1)
    record = {
        "lane": "λ209 (unit 225) W16-A CHURN-ANATOMY — machine wrapper verdict",
        "protocol": "snapshot sha256 → isolated $TMPDIR nice-19 re-run → leaf byte-compare (timing-class only) → registered record re-hashed byte-unchanged",
        "snapshot_sha256_results_l209": snap_reg,
        "snapshot_sha256_l209_cost": snap_cost,
        "rerun_out": rerun_out,
        "n_leaf_diffs_total": len(diffs),
        "n_timing_class_diffs": len(timing),
        "timing_class_diffs": [{"path": d[0], "kind": d[1]} for d in timing],
        "n_nontiming_diffs": len(nontiming),
        "nontiming_diffs": [{"path": d[0], "kind": d[1], "values": [str(x)[:200] for x in d[2]]} for d in nontiming],
        "registered_record_byte_unchanged": byte_unchanged,
        "verdict": verdict,
        "rerun_cpu_seconds_isolated": rerun_cpu,
        "wrapper_own_cpu_seconds": wrapper_own_cpu,
        "isolated_ledger": iso_ledger,
        "cost_note": "the wrapper re-run is post-registration verification compute on the isolated $TMPDIR ledger; the registered l209-cost.json carries registered stamps only",
    }
    with open(os.path.join(LANE_DIR, "results-l209-wrapper.json"), "w") as f:
        json.dump(record, f, indent=1, sort_keys=True)
        f.write("\n")
    print(f"WRAPPER VERDICT: {verdict} | leaf diffs {len(diffs)} (timing {len(timing)} / non-timing {len(nontiming)}) | registered record byte-unchanged: {byte_unchanged}")

if __name__ == "__main__":
    main()
