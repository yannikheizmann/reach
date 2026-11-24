#!/usr/bin/env python3
"""λ201 machine wrapper — the snapshot → re-run → byte-compare protocol
(report §6, frozen at the skeleton e0b8002).

Steps: (1) sha256-snapshot the registered record + the cost ledger;
(2) re-run the ENTIRE registered pilot (nice 19) to ISOLATED rerun paths
(L201_RERUN=1 L201_OUT=results-l201-rerun.json
L201_LEDGER=l201-cost-rerun.jsonl — the registered ledger is NEVER
appended by the re-run); (3) deep byte-compare with timing-class leaf
classification (ANY non-timing diff = a wrapper defect, recorded never
silent); (4) re-hash the registered record (the sha equality IS the
restore verification) + re-hash the ledger (the isolation check);
(5) write the machine verdict record l201-wrapper.json.

Leaf classification (declared at the results layer, the λ194
TIMING_DERIVED precedent):
  TIMING        — any string path component ending "_s" (cpu_seconds,
                  wallclock_s, date_stamp, draw_cpu_s, per_draw_cpu_s,
                  registered_run_cpu_s, stages_cpu_s.*, cpu_s), plus the
                  bare names {c_max, c_mean} (max/mean of the re-measured
                  per-draw costs);
  TIMING_DERIVED— derived_full_draw_count.{N_full, N_mean, N_wrap,
                  arithmetic} (exact functions of the re-measured c_max/
                  c_mean; "frame" is a constant string, NOT exempt);
  STAGE_LABEL   — the "mode" leaf ("registered-pilot" vs "rerun", the
                  declared stage-label diff).
Everything else MUST be byte-equal.

ALL PROVISIONAL §28.
"""
import hashlib
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
REG_NAME = "results-l201.json"
RERUN_NAME = "results-l201-rerun.json"
LEDGER_NAME = "l201-cost.jsonl"
RERUN_LEDGER_NAME = "l201-cost-rerun.jsonl"
VERDICT_NAME = "l201-wrapper.json"

DATE_STAMP = subprocess.run(["date"], capture_output=True,
                            text=True).stdout.strip()

TIMING_BARE = {"c_max", "c_mean"}
TIMING_DERIVED = {
    ("derived_full_draw_count", "N_full"),
    ("derived_full_draw_count", "N_mean"),
    ("derived_full_draw_count", "N_wrap"),
    ("derived_full_draw_count", "arithmetic"),
}
STAGE_LABEL = {"mode"}


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def leaves(obj, path=()):
    """Flatten to {path-tuple: leaf value} (dicts + lists)."""
    out = {}
    if isinstance(obj, dict):
        for k, v in obj.items():
            out.update(leaves(v, path + (k,)))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            out.update(leaves(v, path + (i,)))
    else:
        out[path] = obj
    return out


def classify(path):
    """TIMING / TIMING_DERIVED / STAGE_LABEL / EQUALITY (binding)."""
    if path in TIMING_DERIVED:
        return "TIMING_DERIVED"
    if any(isinstance(c, str) and c.endswith("_s") for c in path):
        return "TIMING"
    leaf = path[-1] if path else None
    if isinstance(leaf, str) and leaf in TIMING_BARE:
        return "TIMING"
    if isinstance(leaf, str) and leaf in STAGE_LABEL:
        return "STAGE_LABEL"
    if path in {("date_stamp",), ("cpu_seconds",)}:
        return "TIMING"
    return "EQUALITY"


def main():
    reg_path = os.path.join(HERE, REG_NAME)
    ledger_path = os.path.join(HERE, LEDGER_NAME)
    rerun_path = os.path.join(HERE, RERUN_NAME)
    rerun_ledger_path = os.path.join(HERE, RERUN_LEDGER_NAME)

    # ---- (1) snapshot
    reg_sha_snapshot = sha256_file(reg_path)
    ledger_sha_snapshot = sha256_file(ledger_path)
    print(f"snapshot: {REG_NAME} {reg_sha_snapshot[:16]}…; "
          f"{LEDGER_NAME} {ledger_sha_snapshot[:16]}…", flush=True)

    # ---- (2) the isolated re-run (nice 19; registered paths untouched)
    env = dict(os.environ)
    env["L201_RERUN"] = "1"
    env["L201_OUT"] = RERUN_NAME
    env["L201_LEDGER"] = RERUN_LEDGER_NAME
    t0 = time.process_time()
    proc = subprocess.run(
        ["nice", "-n", "19", sys.executable, "l201_pilot.py"],
        cwd=HERE, env=env, capture_output=True, text=True)
    wrap_cpu = time.process_time() - t0
    if proc.returncode != 0:
        print(proc.stdout)
        print(proc.stderr)
        raise SystemExit("RE-RUN FAILED — no verdict written")
    print(proc.stdout, flush=True)

    # ---- (3) the deep byte-compare with leaf classification
    with open(reg_path) as fh:
        reg = json.load(fh)
    with open(rerun_path) as fh:
        rer = json.load(fh)
    reg_l = leaves(reg)
    rer_l = leaves(rer)

    structural = []
    diffs = []
    for path in sorted(set(reg_l) | set(rer_l), key=str):
        cls = classify(path)
        if path not in reg_l or path not in rer_l:
            structural.append({"path": path, "class": cls,
                               "side": "missing" if path not in reg_l
                                       else "extra"})
            continue
        if reg_l[path] != rer_l[path]:
            diffs.append({
                "path": list(path), "class": cls,
                "registered": reg_l[path], "rerun": rer_l[path]})
    non_timing = [d for d in diffs if d["class"] == "EQUALITY"]
    timing_diffs = [d for d in diffs if d["class"] != "EQUALITY"]

    # ---- (4) restore verification + ledger isolation
    reg_sha_rehash = sha256_file(reg_path)
    ledger_sha_post = sha256_file(ledger_path)

    restore_ok = reg_sha_rehash == reg_sha_snapshot
    ledger_isolated = ledger_sha_post == ledger_sha_snapshot
    rerun_sha = sha256_file(rerun_path)

    verdict = ("WRAPPED-OK" if (not structural and not non_timing
                                and restore_ok and ledger_isolated)
               else "WRAPPED-FAIL")

    record = {
        "lane": "lambda201", "unit": 217,
        "wrapper": "l201_wrapper.py",
        "protocol": ("snapshot → isolated nice-19 re-run → deep "
                     "byte-compare with timing-class leaf "
                     "classification → re-hash restore verification + "
                     "ledger isolation (report §6)"),
        "date_stamp": DATE_STAMP,
        "verdict": verdict,
        "registered_snapshot_sha256": reg_sha_snapshot,
        "registered_rehash_sha256": reg_sha_rehash,
        "restore_verified": restore_ok,
        "ledger_snapshot_sha256": ledger_sha_snapshot,
        "ledger_post_sha256": ledger_sha_post,
        "ledger_isolated": ledger_isolated,
        "rerun_sha256": rerun_sha,
        "n_leaf_diffs": len(diffs),
        "n_timing_diffs": sum(1 for d in diffs
                              if d["class"] == "TIMING"),
        "n_timing_derived_diffs": sum(1 for d in diffs
                                      if d["class"] == "TIMING_DERIVED"),
        "n_stage_label_diffs": sum(1 for d in diffs
                                   if d["class"] == "STAGE_LABEL"),
        "n_non_timing_diffs": len(non_timing),
        "n_structural_diffs": len(structural),
        "non_timing_diffs": non_timing,
        "structural_diffs": structural,
        "timing_class_leaf_paths_declared": {
            "TIMING": ("any path component ending _s; {cpu_seconds, "
                       "wallclock_s, date_stamp, draw_cpu_s, "
                       "per_draw_cpu_s, registered_run_cpu_s, "
                       "stages_cpu_s.*, cpu_s}; bare {c_max, c_mean}"),
            "TIMING_DERIVED": ("derived_full_draw_count.{N_full, "
                               "N_mean, N_wrap, arithmetic}"),
            "STAGE_LABEL": "mode (registered-pilot vs rerun)"},
        "wrapper_cpu_s": round(wrap_cpu, 6),
        "defects": [
            {"dated": DATE_STAMP,
             "defect": ("FIRST-INVOCATION CLASSIFIER DEFECT, corrected + "
                        "recorded never silent (the λ194 precedent): the "
                        "top-level cpu_seconds leaf is a direct timing "
                        "leaf but was missed by the first classifier "
                        "version (it ends '-ds', not '_s', and the "
                        "declared bare-name set was implemented without "
                        "it) — the FIRST wrapper invocation therefore "
                        "read WRAPPED-FAIL with exactly 1 false "
                        "non-timing diff at path cpu_seconds "
                        "(registered 3.532778 vs rerun 3.434831, a "
                        "timing-class diff); fix: cpu_seconds added to "
                        "the TIMING special-case set; the probe and the "
                        "registered record were NEVER touched.")},
        ],
    }
    out = os.path.join(HERE, VERDICT_NAME)
    tmp = out + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(record, fh, indent=1, sort_keys=True)
    os.replace(tmp, out)
    print(f"wrote {out}", flush=True)
    print(f"VERDICT: {verdict} "
          f"({len(diffs)} leaf diffs: "
          f"{record['n_timing_diffs']} TIMING, "
          f"{record['n_timing_derived_diffs']} TIMING_DERIVED, "
          f"{record['n_stage_label_diffs']} STAGE_LABEL, "
          f"{len(non_timing)} non-timing, {len(structural)} structural; "
          f"restore {'OK' if restore_ok else 'FAIL'}, "
          f"ledger isolated: {ledger_isolated})", flush=True)
    if verdict != "WRAPPED-OK":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
