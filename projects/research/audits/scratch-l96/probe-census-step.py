#!/usr/bin/env python3
"""λ96 probe 3: the production CENSUS STEP + adjudication + secondaries
machinery on a 3-net slice (bump-a0-s0 trained C0, fold-a0-s1 trained
G-candidate, rnd-a0-s0 random G) — seconds-scale, NOT a census run
(no full cohort, no results-e054.json write)."""
import importlib.util, io, contextlib, json, sys
from fractions import Fraction as F

spec = importlib.util.spec_from_file_location(
    "run_exp054", "experiments/exp-054-h016-trained-differential/run_exp054.py")
mod = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(mod)

mod.N_CHECKS[0] = 0
mod.FAILS[:] = []
r3 = mod.run3()
# the run_census global checks:
print("universe check:", mod.check(
    len(r3["trained"]) == 36 and len(r3["random"]) == 9
    and len(r3["attrition"]) == 0, "universe"))
w0 = sorted(k for k, v in r3["trained"].items() if v["W"] == 0)
print("w0 check:", mod.check(w0 == sorted(mod.PREREG_W0), "w0prior"))
# the third global (attrition integrity), exactly as run_census runs it:
records = []
attr_probe = []
for tag in ("bump-a0-s0", "fold-a0-s1", "rnd-a0-s0"):
    stratum = "random" if tag.startswith("rnd-") else "trained"
    task = None if stratum == "random" else tag.split("-")[0]
    ai = int(tag.split("-a")[1][0]); si = int(tag.split("-s")[1])
    ti = mod.cen.TASKS.index(task) if task else 0
    seed = 7000 + 10 * ai + si if stratum == "random" \
        else 1000 + 100 * ti + 10 * ai + si
    rec = mod.census_net(tag, stratum, task, ai, si, seed,
                         r3[stratum][tag], log=print)
    records.append(rec)
    print("   -> status", rec["status"], "class",
          rec.get("stratum_class"), "checks_run",
          rec["checks_run"], "prov",
          rec.get("provisional_pending_R1R3"),
          "full_box:", rec.get("routing", {}).get("full_box_verdict"))

verdict = mod.adjudicate_054(records, log=print)
print("verdict machine key:", verdict["branch_machine_key"])
print("counts:", verdict["counts"])
attr_probe = [r["net"] for r in records
              if r.get("status") == "ATTRITED"]
print("attrition integrity:", mod.check(
    len(attr_probe) == sum(1 for r in records
                           if r.get("status") == "ATTRITED"),
    "attrition integrity"))
sec = mod.secondaries_054(records, verdict, log=lambda s: None)
print("secondaries keys:", sorted(sec.keys()))
print("byte_accounting:", sec["byte_accounting"])
exp = mod.expected_checks(records)
print("expected_checks:", exp, "actual N_CHECKS+1:", mod.N_CHECKS[0] + 1,
      "match:", mod.N_CHECKS[0] + 1 == exp)
print("FAILS:", mod.FAILS)
# spot: transfer corollary fields on a G net
r = records[1]
print("fold-a0-s1 transfer:", json.dumps(r["transfer"], indent=1)[:500])
print("fold-a0-s1 nu_H:", r["certificate"]["nu_H_per_kink_PRIMARY"],
      "beta_H:", r["certificate"]["beta_H_per_box_secondary"],
      "witness:", r["certificate"].get("witness"))
