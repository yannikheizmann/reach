#!/usr/bin/env python3
# λ187 (unit 203) — C-6 TRAJECTORY-WITNESS machine wrapper (the
# l178-wrapper.json pattern; the λ176 §12.4(a) prose-only-wrapper gap never
# repeats). Protocol (skeleton §7, binding):
#   snapshot (registered results + cost ledger, sha) -> fresh nice-19 re-run
#   of the FULL registered stage to the ISOLATED outdir (wrapper-rerun/;
#   the registered record NEVER overwritten; structural cost-ledger
#   isolation) -> byte-compare normalized on timing-class fields ONLY
#   (meta.seconds, meta.cpu_seconds) -> the registered record re-hashed
#   byte-unchanged (the sha equality IS the restore verification) -> the
#   registered cost ledger re-hashed byte-unchanged (ISOLATED on the re-run)
#   -> verdict l187-wrapper.json.

import hashlib, json, os, shutil, subprocess, time

LANE = "/Users/yannikheizmann/github/research/audits/lambda187-trajectory-witness"
REG = LANE + "/results-l187.json"
REGCOST = LANE + "/l187-cost.json"
RERUN = LANE + "/wrapper-rerun"
PROBE = LANE + "/probe_l187.py"
OUT = LANE + "/l187-wrapper.json"

def sha256f(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

t0 = time.time()
verdict = {"protocol": "snapshot -> nice-19 isolated re-run -> timing-class-only "
                       "byte-compare -> registered-record sha re-verify -> "
                       "cost-ledger isolation re-verify",
           "normalization_rule": "meta.seconds, meta.cpu_seconds removed "
                                 "(timing-class ONLY); every other leaf must "
                                 "be byte-equal"}

# 1) snapshot the registered artifacts
reg_sha = sha256f(REG)
regcost_sha = sha256f(REGCOST)
verdict["registered_record_sha256"] = reg_sha
verdict["registered_cost_ledger_sha256"] = regcost_sha
print(f"[wrapper] snapshot: results-l187.json sha {reg_sha[:16]}…; "
      f"l187-cost.json sha {regcost_sha[:16]}…", flush=True)

# 2) fresh nice-19 re-run into the ISOLATED outdir
if os.path.exists(RERUN):
    shutil.rmtree(RERUN)
os.makedirs(RERUN)
t1 = time.time()
r = subprocess.run(["nice", "-n", "19", "python3", PROBE, "--outdir", RERUN],
                   capture_output=True, text=True)
wall = time.time() - t1
verdict["rerun"] = {"returncode": r.returncode, "wall_s": round(wall, 2)}
with open(RERUN + "/run-output-l187.txt", "w") as f:
    f.write(r.stdout + "\n[stderr]\n" + r.stderr)
print(f"[wrapper] re-run: returncode {r.returncode}, {wall:.1f}s wall "
      f"(nice 19)", flush=True)
assert r.returncode == 0, f"wrapper re-run FAILED: {r.stderr[-2000:]}"

# 3) byte-compare, timing-class-only normalization
a = json.load(open(REG)); b = json.load(open(RERUN + "/results-l187.json"))
TIMING = ("meta",)
def strip_timing(d):
    out = json.loads(json.dumps(d))
    for k in ("seconds", "cpu_seconds"):
        out.get("meta", {}).pop(k, None)
    return out
sa, sb = strip_timing(a), strip_timing(b)

def leaf_diffs(x, y, path=""):
    diffs = []
    if isinstance(x, dict) and isinstance(y, dict):
        for k in set(x) | set(y):
            if k not in x: diffs.append(f"{path}.{k}: MISSING_IN_REGISTERED")
            elif k not in y: diffs.append(f"{path}.{k}: MISSING_IN_RERUN")
            else: diffs += leaf_diffs(x[k], y[k], f"{path}.{k}")
    elif isinstance(x, list) and isinstance(y, list):
        if len(x) != len(y):
            diffs.append(f"{path}: LEN {len(x)} vs {len(y)}")
        for i, (xa, ya) in enumerate(zip(x, y)):
            diffs += leaf_diffs(xa, ya, f"{path}[{i}]")
    else:
        if json.dumps(x, sort_keys=True, default=str) != json.dumps(y, sort_keys=True, default=str):
            diffs.append(f"{path}: {x!r} vs {y!r}")
    return diffs

diffs = leaf_diffs(sa, sb)
timing_only = all(d.split(":")[0].endswith(("seconds", "cpu_seconds")) or
                  ".meta.seconds" in d or ".meta.cpu_seconds" in d for d in diffs)
# every diff must live under meta timing keys:
allowed = [d for d in diffs if d.startswith("meta.")]
verdict["byte_compare"] = {"n_leaf_diffs": len(diffs), "diffs": diffs[:50],
                           "all_timing_class": len(diffs) == 0 or
                           all(d.startswith("meta.") for d in diffs)}

# 4) restore verification: the registered record byte-unchanged
reg_sha2 = sha256f(REG)
# 5) cost-ledger isolation: the registered ledger byte-unchanged; the
#    re-run's ledger lives in its OWN outdir
regcost_sha2 = sha256f(REGCOST)
rerun_cost = json.load(open(RERUN + "/l187-cost.json"))
verdict["restore_verified"] = (reg_sha2 == reg_sha)
verdict["cost_ledger_isolated"] = (regcost_sha2 == regcost_sha
                                    and rerun_cost["runs"][0]["stage"] == "wrapper-rerun")

verdict["verdict"] = "PASS" if (r.returncode == 0
                                and verdict["byte_compare"]["all_timing_class"]
                                and verdict["restore_verified"]
                                and verdict["cost_ledger_isolated"]) else "FAIL"
verdict["wall_s_total"] = round(time.time() - t0, 2)
with open(OUT + ".tmp", "w") as f:
    json.dump(verdict, f, indent=1, sort_keys=True)
os.replace(OUT + ".tmp", OUT)
print(f"[wrapper] VERDICT: {verdict['verdict']} "
      f"({verdict['byte_compare']['n_leaf_diffs']} leaf diffs, all timing-class: "
      f"{verdict['byte_compare']['all_timing_class']}; restore byte-exact: "
      f"{verdict['restore_verified']}; cost ledger isolated: "
      f"{verdict['cost_ledger_isolated']})", flush=True)
