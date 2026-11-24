#!/usr/bin/env python3
# λ202 (unit 218) — W15-D CLOSURE-LEMMA machine wrapper (the l193-wrapper
# idiom via the λ178/l187 pattern, copied with dated provenance 2026-11-22;
# the λ193 wrapper's own cost-stage erratum corrected at copy time — the
# structural check expects the isolated re-run's "wrapper-rerun" stage
# label). Protocol (skeleton §6 P6, binding):
#   snapshot (registered results + cost ledger, sha) -> fresh nice-19 re-run
#   of the FULL registered stage to the ISOLATED outdir (wrapper-rerun/;
#   the registered record NEVER overwritten; structural cost-ledger
#   isolation — the re-run writes its OWN l202-cost.json there) ->
#   byte-compare normalized on timing-class fields ONLY (meta.seconds,
#   meta.cpu_seconds; the cost ledger compared structurally: stage, done)
#   -> the registered record re-hashed byte-unchanged (the sha equality IS
#   the restore verification) -> verdict l202-wrapper.json, never silent.

import hashlib, json, os, shutil, subprocess, time

LANE = "/Users/yannikheizmann/github/research/audits/lambda202-closure-lemma"
REG = LANE + "/results-l202.json"
REGCOST = LANE + "/l202-cost.json"
RERUN = LANE + "/wrapper-rerun"
PROBE = LANE + "/probe_l202.py"
OUT = LANE + "/l202-wrapper.json"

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
with open(RERUN + "/run-output-l202.txt", "w") as f:
    f.write(proc.stdout)

RER = RERUN + "/results-l202.json"
RERC = RERUN + "/l202-cost.json"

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
# done flags; never timing). The isolated re-run labels its stage
# "wrapper-rerun" (the λ193 wrapper erratum corrected at copy time).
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
