#!/usr/bin/env python3
"""λ177 (unit 193) — the close wrapper re-run (ORCHESTRATOR-ORDERED per the
§28 CONTINUE instruction at this lane's close; the λ170/λ172/λ175/λ176
precedent). Snapshot → re-run the executor's registered mode (the stage
sequence scan, control, pilot, full, det — each its own nice-19 process,
the registered invocation pattern) → byte-compare vs the snapshots with
the timing-class keys stripped (every stripped key NAME enumerated for
audit) → restore the registered records byte-exact (sha256-verified) →
l177-wrapper.json.

THE COST-LEDGER ISOLATION (the λ172 §12.2 dated lesson, BINDING): this
executor keeps NO persistent cross-stage cost-ledger FILE — each stage
measures its own process_time delta, and the full stage's F2 gate reads
the pilot record's spent_at_pilot, which the wrapper REGENERATES fresh
before the full stage re-runs. No re-run stage can therefore read the
REGISTERED run's accumulated costs: the λ172 stale-ledger artifact
class is structurally excluded (isolated by construction, recorded
here). The declared 300-s DEFECT_RUN_CPU_SEC charge is a CONSTANT
carried identically in both runs' gates — it is not read from any
ledger file.

The gate decisions (which nets measured vs descoped-by-cost) are
NON-timing content: any gate flip between the registered run and this
re-run appears as a non-timing diff and FAILS the comparison — that is
the point of the check. Floats appear ONLY inside the stripped
timing-class keys (the prereg's exactness rule); every decision path
compared here is exact.
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
RECS = ["l177-pin-scan.json", "l177-control.json", "l177-pilot.json",
        "results-l177.json", "l177-det.json"]
STAGES = ["scan", "control", "pilot", "full", "det"]
SNAP = os.path.join(HERE, ".wrapper-snap")

# Timing-class key rule: a key is timing-class if its name carries
# cpu/sec/time (covers times_sec, cpu_sec, *_cpu_sec, cost_ledger_cpu_sec,
# gate_projected_cpu_sec, det_cpu_sec, cpu_sec_all_inclusive_*, …) or is one
# of the explicitly-declared projection/timing fields.
TIMING_EXPLICIT = {"growth_anchors", "spent_at_pilot", "projected",
                   "projected_before"}


def is_timing(k):
    lk = str(k).lower()
    return ("cpu" in lk or "sec" in lk or "time" in lk
            or lk in TIMING_EXPLICIT)


def strip_timing(obj, names, counter):
    if isinstance(obj, dict):
        out = {}
        for k, v in obj.items():
            if is_timing(k):
                names.add(str(k))
                counter[0] += 1
            else:
                out[k] = strip_timing(v, names, counter)
        return out
    if isinstance(obj, list):
        return [strip_timing(v, names, counter) for v in obj]
    return obj


def leaves(obj, path=()):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from leaves(v, path + (str(k),))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from leaves(v, path + (str(i),))
    else:
        yield ("/".join(path), obj)


def sha256(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def main():
    t0 = time.process_time()
    os.makedirs(SNAP, exist_ok=True)
    reg_sha = {}
    for f in RECS:
        shutil.copy2(os.path.join(HERE, f), os.path.join(SNAP, f))
        reg_sha[f] = sha256(os.path.join(HERE, f))
    print("snapshot taken: %s" % {f: s[:16] for f, s in reg_sha.items()},
          flush=True)

    stage_rc = {}
    for stage in STAGES:
        r = subprocess.run(
            ["nice", "-n", "19", sys.executable,
             os.path.join(HERE, "l177_w_tail.py"), stage],
            cwd=HERE)
        stage_rc[stage] = r.returncode
        print("[wrapper] stage %s exit %d" % (stage, r.returncode),
              flush=True)
        if r.returncode != 0:
            print("[wrapper] STAGE FAILED — comparing what is comparable "
                  "and restoring; the failure is recorded never silent",
                  flush=True)

    files = {}
    for f in RECS:
        snap = json.load(open(os.path.join(SNAP, f)))
        try:
            fresh = json.load(open(os.path.join(HERE, f)))
        except Exception as exc:            # a failed stage may leave no file
            files[f] = {"rerun_load_error": repr(exc)}
            continue
        names, cnt = set(), [0]
        a = strip_timing(snap, names, cnt)
        b = strip_timing(fresh, set(), [0])
        equal = a == b
        la, lb = dict(leaves(snap)), dict(leaves(fresh))
        diffs = []
        for p in sorted(set(la) | set(lb)):
            if la.get(p, "<MISSING>") != lb.get(p, "<MISSING>"):
                timing = any(is_timing(c) for c in p.split("/"))
                diffs.append({"path": p, "timing_class": timing})
        n_timing = sum(1 for d in diffs if d["timing_class"])
        files[f] = {
            "registered_sha256": reg_sha[f],
            "rerun_sha256": sha256(os.path.join(HERE, f)),
            "timing_stripped_equal": equal,
            "n_leaf_diffs": len(diffs),
            "n_timing_class_diffs": n_timing,
            "n_non_timing_diffs": len(diffs) - n_timing,
            "non_timing_diff_paths":
                [d["path"] for d in diffs if not d["timing_class"]][:50],
            "stripped_key_names": sorted(names),
            "n_stripped_key_instances": cnt[0]}
    ok = all(v.get("timing_stripped_equal") and
             v.get("n_non_timing_diffs") == 0 for v in files.values())

    for f in RECS:                          # restore, sha-verified
        shutil.copy2(os.path.join(SNAP, f), os.path.join(HERE, f))
        assert sha256(os.path.join(HERE, f)) == reg_sha[f], \
            "restore failed for %s" % f
    shutil.rmtree(SNAP)
    restored = {f: sha256(os.path.join(HERE, f)) for f in RECS}
    assert restored == reg_sha, "restore verification failed"

    wrapper_cpu = time.process_time() - t0
    out = {"date": "2026-11-22",
           "ordered_by": "the orchestrator's §28 CONTINUE instruction at "
                         "the λ177 close",
           "cost_ledger_isolation":
               "NO persistent cross-stage cost-ledger file exists; each "
               "stage measures its own process_time delta and the full "
               "stage's F2 gate reads the pilot record's spent_at_pilot, "
               "REGENERATED fresh by this re-run before the full stage "
               "re-runs — the λ172 stale-ledger artifact class is "
               "structurally excluded (isolated by construction); the "
               "300-s DEFECT_RUN_CPU_SEC charge is a constant carried "
               "identically in both runs' gates",
           "stages_rerun": STAGES,
           "stage_exit_codes": stage_rc,
           "files": files,
           "registered_records_restored_byte_exact": True,
           "restored_shas_equal_registered": True,
           "verdict": ("DETERMINISTIC — every diff timing-class, the "
                       "registered records restored byte-exact"
                       if ok and all(v == 0 for v in stage_rc.values())
                       else "NON-DETERMINISTIC OR STAGE FAILURE — "
                            "recorded, never silent"),
           "wrapper_cpu_sec": wrapper_cpu}
    json.dump(out, open(os.path.join(HERE, "l177-wrapper.json"), "w"),
              indent=1, sort_keys=True)
    print("wrapper done: verdict %s; %d files compared; wrapper cpu %.1fs"
          % (out["verdict"], len(files), wrapper_cpu), flush=True)


if __name__ == "__main__":
    main()
