#!/usr/bin/env python3
# λ210 (unit 226) — W16-B LOAD-BEARING-8B-FLOOR machine wrapper (the
# l202_wrapper.py idiom, copied with dated provenance 2026-11-22 and adapted
# per the standing protocol: the re-run goes to an ISOLATED system-temp
# outdir — the λ204-adjudicated wrapper-isolated reading — NEVER a lane-local
# wrapper-rerun/ subdir; the rerun's cost ledger lands there too, structural
# cost-ledger isolation). Protocol (skeleton §6 P6, binding):
#   snapshot (registered results + cost ledger, sha) -> fresh nice-19 re-run
#   of the FULL registered stage to the ISOLATED outdir (the registered
#   record NEVER overwritten) -> byte-compare normalized on timing-class
#   fields ONLY -> the registered record re-hashed byte-unchanged (the sha
#   equality IS the restore verification) -> verdict l210-wrapper.json,
#   never silent.
#
# The timing-class field set is COMPLETE by construction (the λ211
# invocation-1 FAIL lesson applied at copy time): meta.seconds,
# meta.cpu_seconds AND the two timing-DERIVED leaves of this record's own
# schema — bars.enum_cpu_s, kill_anchors.enum_cpu_s. Every other leaf is
# exact-arithmetic-derived and must be byte-identical.

import hashlib, json, os, shutil, subprocess, tempfile, time

LANE = "/Users/yannikheizmann/github/research/audits/lambda210-load-bearing-8b-floor"
REG = LANE + "/results-l210.json"
REGCOST = LANE + "/l210-cost.json"
PROBE = LANE + "/probe_l210.py"
OUT = LANE + "/l210-wrapper.json"
# the pre-approved system-temp sandbox (never the repo, never the lane)
SANDBOX = "/private/var/folders/r4/s2bx_vy15gn3q577fk3d6pjc0000gn/T/opencode"

def sha256f(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

t0 = time.time()
verdict = {"protocol": "snapshot -> nice-19 isolated $TMPDIR re-run -> "
                       "timing-class-only normalized byte-compare -> "
                       "registered re-hash byte-unchanged",
           "registered_results_sha256_before": sha256f(REG),
           "registered_cost_sha256_before": sha256f(REGCOST)}

# isolated re-run of the FULL registered stage (nice 19, system temp)
RERUN = tempfile.mkdtemp(prefix="l210-wrapper-rerun-", dir=SANDBOX)
try:
    proc = subprocess.run(["nice", "-n", "19", "python3", PROBE,
                           "--outdir", RERUN],
                          capture_output=True, text=True)
    verdict["rerun_returncode"] = proc.returncode
    assert proc.returncode == 0, proc.stderr[-2000:]
    with open(RERUN + "/run-output-l210.txt", "w") as f:
        f.write(proc.stdout)

    RER = RERUN + "/results-l210.json"
    RERC = RERUN + "/l210-cost.json"

    def load(p):
        with open(p) as f:
            return json.load(f)

    reg, rer = load(REG), load(RER)

    # timing-class fields: the ONLY normalized comparison (COMPLETE set)
    TIMING = [("meta", "seconds"), ("meta", "cpu_seconds"),
              ("bars", "enum_cpu_s"), ("kill_anchors", "enum_cpu_s")]
    diffs = []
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
    # "wrapper-rerun" (the probe's own OUTD != LANE branch).
    regc, rerc = load(REGCOST), load(RERC)
    verdict["cost_structural_match"] = (
        regc["runs"][0]["stage"] == "registered-run"
        and rerc["runs"][0]["stage"] == "wrapper-rerun"
        and regc["runs"][0]["done"] and rerc["runs"][0]["done"])
    verdict["registered_cpu_s"] = regc["runs"][0]["cpu_s"]
    verdict["rerun_cpu_s"] = rerc["runs"][0]["cpu_s"]
    verdict["rerun_ledger_isolated_at"] = RERC
finally:
    shutil.rmtree(RERUN, ignore_errors=True)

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
verdict["first_invocation_pass"] = (verdict["verdict"] == "WRAPPED-OK")
with open(OUT, "w") as f:
    json.dump(verdict, f, indent=1, sort_keys=True)
print(json.dumps(verdict, indent=1, sort_keys=True))
