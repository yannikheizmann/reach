#!/usr/bin/env python3
"""λ203 (unit 219) — W15-A FULL RUN · THE MACHINE WRAPPER.

The λ192/λ193/λ201/λ202 idiom: snapshot → re-run → byte-compare, the
verdict declared NEVER silent.  Steps: (i) snapshot the registered
results + cost-ledger shas; (ii) a fresh nice-19 isolated re-run of
l203_full.py into wrapper-rerun/ (its own output names, its own cost
ledger — structural cost-ledger isolation, the λ172/λ202 rule); (iii) a
TIMING-CLASS-ONLY normalized byte-compare of the two results records
(the pilot's fixed classifier carried: cpu_seconds, wallclock_s,
draw_cpu_s, stages_cpu_s, cpu_s, wall_s, date_stamp, mode, and the
whole timing_derived block are the declared timing/run-class leaves —
the λ201 classifier-defect class pre-empted); (iv) the registered
record re-hashed — it must be BYTE-UNCHANGED; (v) the verdict written
to l203-wrapper.json and declared on stdout.

The re-run's timing-derived leaves (per-draw costs, N re-derivations)
are isolated by construction — never verdict-bearing.
wrapper-rerun/ stays untracked (the λ192/λ193 precedent).
"""
import hashlib
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
REGISTERED = os.path.join(HERE, "results-l203.json")
REGISTERED_LEDGER = os.path.join(HERE, "l203-cost.jsonl")
RERUN_DIR = os.path.join(HERE, "wrapper-rerun")
RERUN_OUT = os.path.join(RERUN_DIR, "results-l203-rerun.json")
RERUN_LEDGER = os.path.join(RERUN_DIR, "l203-cost-rerun.jsonl")

TIMING_KEYS = {
    "date_stamp",        # the clock at compose/run time
    "cpu_seconds",       # whole-process CPU (the λ201 fixed class)
    "wallclock_s",      # whole-process wall
    "draw_cpu_s",        # per-draw CPU
    "stages_cpu_s",     # per-stage CPU map
    "cpu_s",             # control-block CPU leaves (anchors/f1e/ledger)
    "wall_s",            # ledger wall leaves
    "mode",              # run-class: "registered-full-run" vs "rerun"
    "timing_derived",    # the isolated never-verdict-bearing block
}


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def normalize(obj):
    """Recursively drop the declared timing/run-class leaves."""
    if isinstance(obj, dict):
        return {k: normalize(v) for k, v in sorted(obj.items())
                if k not in TIMING_KEYS}
    if isinstance(obj, list):
        return [normalize(v) for v in obj]
    return obj


def divergences(a, b, path="$"):
    """Deep compare; return the list of diverging leaf paths."""
    out = []
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a:
                out.append(f"{path}.{k} <missing-in-registered>")
            elif k not in b:
                out.append(f"{path}.{k} <missing-in-rerun>")
            else:
                out.extend(divergences(a[k], b[k], f"{path}.{k}"))
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            out.append(f"{path} <list-length {len(a)} vs {len(b)}>")
        for i, (x, y) in enumerate(zip(a, b)):
            out.extend(divergences(x, y, f"{path}[{i}]"))
    else:
        if a != b:
            out.append(f"{path} <{json.dumps(a)[:120]} vs "
                       f"{json.dumps(b)[:120]}>")
    return out


def ledger_structure(path):
    """The cost ledger's structural skeleton: stage + notes per line,
    cpu/wall/date stripped (structural cost-ledger isolation)."""
    rows = []
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            r = json.loads(line)
            rows.append({"stage": r["stage"], "notes": r["notes"]})
    return rows


def main():
    t0 = time.process_time()
    date_stamp = subprocess.run(["date"], capture_output=True,
                                text=True).stdout.strip()
    print(f"λ203 wrapper — date stamp: {date_stamp}", flush=True)

    # (i) snapshot the registered record + ledger
    sha_reg = sha256_file(REGISTERED)
    sha_led = sha256_file(REGISTERED_LEDGER)
    print(f"snapshot: results-l203.json {sha_reg[:16]}…, "
          f"l203-cost.jsonl {sha_led[:16]}…", flush=True)

    # (ii) the isolated re-run (nice 19, its own outputs)
    os.makedirs(RERUN_DIR, exist_ok=True)
    env = dict(os.environ)
    env["L203_RERUN"] = "1"
    env["L203_OUT"] = RERUN_OUT
    env["L203_LEDGER"] = RERUN_LEDGER
    t_wall0 = time.time()
    proc = subprocess.run(
        ["nice", "-n", "19", sys.executable,
         os.path.join(HERE, "l203_full.py")],
        env=env, cwd=HERE, capture_output=True, text=True)
    wall_re = time.time() - t_wall0
    if proc.returncode != 0:
        print("RE-RUN FAILED — verdict WRAPPED-DEFECT", flush=True)
        print(proc.stdout[-2000:], flush=True)
        print(proc.stderr[-2000:], flush=True)
        sys.exit(1)
    print(f"re-run complete ({wall_re:.1f} s wall; isolated outputs in "
          f"wrapper-rerun/)", flush=True)

    # (iii) the timing-class-only normalized byte-compare
    with open(REGISTERED) as fh:
        reg = json.load(fh)
    with open(RERUN_OUT) as fh:
        rer = json.load(fh)
    diffs = divergences(normalize(reg), normalize(rer))
    n_draws_reg = len(reg["draws"])
    n_draws_rer = len(rer["draws"])
    byte_identical = not diffs
    print(f"normalized byte-compare: byte_identical={byte_identical} "
          f"({len(diffs)} diverging keys; draws {n_draws_reg} vs "
          f"{n_draws_rer})", flush=True)

    # the cost ledger's structural match (isolated timing leaves)
    led_reg = ledger_structure(REGISTERED_LEDGER)
    led_rer = ledger_structure(RERUN_LEDGER)
    led_match = led_reg == led_rer
    print(f"cost-ledger structural match: {led_match} "
          f"({len(led_reg)} vs {len(led_rer)} rows)", flush=True)
    if not led_match:
        for i, (x, y) in enumerate(zip(led_reg, led_rer)):
            if x != y:
                print(f"  first ledger divergence at row {i}: "
                      f"{x} vs {y}", flush=True)
                break

    # (iv) the registered record re-hashed — must be BYTE-UNCHANGED
    sha_reg_after = sha256_file(REGISTERED)
    sha_led_after = sha256_file(REGISTERED_LEDGER)
    unchanged = (sha_reg_after == sha_reg) and (sha_led_after == sha_led)
    print(f"registered record re-hash BYTE-UNCHANGED: {unchanged}",
          flush=True)

    # (v) the verdict — declared never silent
    verdict = ("WRAPPED-OK" if (byte_identical and led_match and unchanged)
               else "WRAPPED-DEFECT")
    record = {
        "lane": "lambda203", "unit": 219,
        "verdict": verdict,
        "date_stamp": date_stamp,
        "snapshot": {"results_l203_sha256": sha_reg,
                     "cost_ledger_sha256": sha_led},
        "rerun": {"results_sha256": sha256_file(RERUN_OUT),
                  "cost_ledger_sha256": sha256_file(RERUN_LEDGER),
                  "wallclock_s": round(wall_re, 3),
                  "nice": 19},
        "normalized_byte_compare": {
            "byte_identical": byte_identical,
            "n_diverging_keys": len(diffs),
            "diverging_keys": diffs[:50],
            "timing_class_leaves": sorted(TIMING_KEYS),
            "n_draws_registered": n_draws_reg,
            "n_draws_rerun": n_draws_rer,
        },
        "cost_ledger_structural_match": {
            "match": led_match,
            "n_rows_registered": len(led_reg),
            "n_rows_rerun": len(led_rer),
        },
        "registered_record_byte_unchanged": unchanged,
        "cpu_seconds": round(time.process_time() - t0, 6),
    }
    with open(os.path.join(HERE, "l203-wrapper.json"), "w") as fh:
        json.dump(record, fh, indent=1, sort_keys=True)
    print(f"VERDICT: {verdict} (wrote l203-wrapper.json)", flush=True)
    sys.exit(0 if verdict == "WRAPPED-OK" else 1)


if __name__ == "__main__":
    main()
