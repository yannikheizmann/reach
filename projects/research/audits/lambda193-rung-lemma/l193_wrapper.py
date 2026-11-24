#!/usr/bin/env python3
# λ193 (unit 209) — W14-D RUNG-LEMMA machine wrapper (the l178-wrapper.json
# pattern via the λ187 l187_wrapper.py idiom, copied with dated provenance
# 2026-11-22). Protocol (skeleton §10 item 4, binding):
#   snapshot (registered results + cost ledger, sha) -> fresh nice-19 re-run
#   of the FULL registered stage to the ISOLATED outdir (wrapper-rerun/;
#   the registered record NEVER overwritten; structural cost-ledger
#   isolation — the re-run writes its OWN l193-cost.json there) ->
#   byte-compare normalized on timing-class fields ONLY (meta.seconds,
#   meta.cpu_seconds; the cost ledger is compared structurally: stage,
#   done) -> the registered record re-hashed byte-unchanged (the sha
#   equality IS the restore verification) -> verdict l193-wrapper.json.

import hashlib, json, os, shutil, subprocess, time

LANE = "/Users/yannikheizmann/github/research/audits/lambda193-rung-lemma"
REG = LANE + "/results-l193.json"
REGCOST = LANE + "/l193-cost.json"
RERUN = LANE + "/wrapper-rerun"
PROBE = LANE + "/probe_l193.py"
OUT = LANE + "/l193-wrapper.json"

def sha256f(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

t0 = time.time()
verdict = {"protocol": "snapshot -> nice-19 isolated re-run -> timing-class-only "
                       "normalized byte-compare -> registered re-hash byte-unchanged",
           "registered_results_sha256_before": sha256f(REG),
           "registered_cost_sha256_before": sha256f(REGCOST)}

# isolated re-run of the FULL registered stage (nice 19)
if os.path.isdir(RERUN):
    shutil.rmtree(RERUN)
os.makedirs(RERUN)
proc = subprocess.run(["nice", "-n", "19", "python3", PROBE, "--outdir", RERUN],
                      capture_output=True, text=True)
verdict["rerun_returncode"] = proc.returncode
assert proc.returncode == 0, proc.stderr[-2000:]
with open(RERUN + "/run-output-l193.txt", "w") as f:
    f.write(proc.stdout)

RER = RERUN + "/results-l193.json"
RERC = RERUN + "/l193-cost.json"

def load(p):
    with open(p) as f:
        return json.load(f)

reg, rer = load(REG), load(RER)

# timing-class fields: the ONLY normalized comparison
TIMING = [("meta", "seconds"), ("meta", "cpu_seconds")]
diffs, norm = [], []
def strip_timing(d):
    d = json.loads(json.dumps(d))  # deep copy
    for path in TIMING:
        node = d
        for k in path[:-1]:
            node = node[k]
        node.pop(path[-1], None)
    return d
if strip_timing(reg) != strip_timing(rer):
    # locate the divergence for the verdict record
    for k in sorted(set(reg) | set(rer)):
        if strip_timing(reg).get(k) != strip_timing(rer).get(k):
            diffs.append(k)
verdict["timing_class_fields_normalized"] = ["/".join(p) for p in TIMING]
verdict["byte_identical_after_normalization"] = (not diffs)
verdict["diverging_keys"] = diffs

# cost ledger: structural compare (stage labels match their run context +
# done flags; never timing). NOTE (wrapper erratum, recorded never silent):
# the first wrapper invocation asserted stage == "registered-run" for BOTH
# ledgers, contradicting the probe's own structural-isolation design (the
# isolated re-run labels its stage "wrapper-rerun"); the results byte-compare
# and the registered re-hash PASSED in that invocation — only this internal
# check was wrong. Fixed; wrapper re-run (verdict file rewritten in full).
regc, rerc = load(REGCOST), load(RERC)
verdict["cost_structural_match"] = (
    regc["runs"][0]["stage"] == "registered-run"
    and rerc["runs"][0]["stage"] == "wrapper-rerun"
    and regc["runs"][0]["done"] and rerc["runs"][0]["done"])
verdict["registered_cpu_s"] = regc["runs"][0]["cpu_s"]
verdict["rerun_cpu_s"] = rerc["runs"][0]["cpu_s"]

# the registered record re-hashed byte-unchanged (restore verification)
verdict["registered_results_sha256_after"] = sha256f(REG)
verdict["registered_cost_sha256_after"] = sha256f(REGCOST)
verdict["registered_byte_unchanged"] = (
    verdict["registered_results_sha256_before"] == verdict["registered_results_sha256_after"]
    and verdict["registered_cost_sha256_before"] == verdict["registered_cost_sha256_after"])

verdict["wrapper_cpu_s"] = time.process_time()
verdict["wrapper_wall_s"] = round(time.time() - t0, 3)
verdict["verdict"] = ("WRAPPED-OK" if (verdict["byte_identical_after_normalization"]
                                       and verdict["cost_structural_match"]
                                       and verdict["registered_byte_unchanged"])
                      else "WRAP-DIVERGENCE")
with open(OUT, "w") as f:
    json.dump(verdict, f, indent=1, sort_keys=True)
print(json.dumps(verdict, indent=1, sort_keys=True))
