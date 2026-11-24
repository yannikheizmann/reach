#!/usr/bin/env python3
"""Positive control for dadd_probe.check_net: inject DADD-stratum-bug
mutants (missing level-2 trans entry / wrong terminal sigma / missing
level-1 trans entries / identity) into the build_dadd_full output layer
and assert the probe's checks FIRE. Frozen machinery untouched (patch is
on loaded module objects, process-local; nothing written to disk).

Expected:
  M0 identity            -> 0 mismatches
  M1 drop one l2 trans    -> >=1 of {cell-uncovered, trans-missing-
                             nonempty-path, grid-path-dim-wrong,
                             path-dim-wrong, fd-parent-without-paths}
  M2 shift terminal bias  -> term-inequality AND net-eval-mismatch
  M3 drop all l1 trans    -> feasible2d-dim2d-conflict
"""
import importlib.util
import json
import os

SCRATCH = "/Users/yannikheizmann/github/research/audits/scratch-dadd-probe"

spec = importlib.util.spec_from_file_location(
    "dadd_probe", os.path.join(SCRATCH, "dadd_probe.py"))
dp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dp)   # loads machinery + scan; run is __main__-guarded

real_e7 = dp.e7.e3.build_dadd_full
real_e15 = dp.e15.e7.e3.build_dadd_full
assert real_e7 is not real_e15  # two separate module instances


def install(fn):
    dp.e7.e3.build_dadd_full = fn
    dp.e15.e7.e3.build_dadd_full = fn


def mutant_identity(net):
    return real_e7(net)


def mutant_drop_l2_trans(net):
    """Drop ALL level-2 trans entries of the k2 reached from the FIRST
    full-dim level-1 parent (a load-bearing joint: its paths are FD)."""
    levels = real_e7(net)
    sigma1 = dp.tropics.net_sigma1(net)
    key1 = dp.e2b.state_key(sigma1)
    bcons = dp.rp.box_constraints(2)
    from itertools import product as _prod
    for s in sorted(_prod((0, 1), repeat=2)):
        cons1 = dp.e2b.unit_cons_from_state(sigma1, s) + bcons
        if dp.e4.dim2d(cons1) != 2:
            continue
        if (key1, s) not in levels[0]["trans"]:
            continue
        k2 = levels[0]["trans"][(key1, s)]
        drop = [kk for kk in levels[1]["trans"] if kk[0] == k2]
        for kk in drop:
            del levels[1]["trans"][kk]
        break
    return levels


def mutant_terminal_bias(net):
    levels = real_e7(net)
    for k, (M, v) in levels[2]["sigmas"].items():
        levels[2]["sigmas"][k] = ([list(r) for r in M],
                                   [x + 1 for x in v])
    return levels


def mutant_drop_l1_trans(net):
    levels = real_e7(net)
    levels[0]["trans"] = {}
    return levels


# test nets: P2a (17, 5287: known reps.build grid-fail nets from lambda92),
# rb2-AneB (968), and the first P2b-tagged net from the scan
p2b = min(n for n, tg in dp.tags_of.items() if "P2b" in tg)
test_nets = [17, 968, 5287, p2b]
print(f"test nets: {test_nets} (P2b first-tagged = {p2b})", flush=True)

results = {}
failures = []

# baseline M0 first (also confirms the chosen nets are otherwise clean)
install(mutant_identity)
for n in test_nets:
    rec = dp.check_net(n)
    results[f"M0-n{n}"] = [m["kind"] for m in rec["mismatches"]]
    if rec["n_mismatches"] != 0:
        failures.append(f"M0 n={n}: expected clean, got {rec['mismatches']}")

for name, fn, expect_any in (
        ("M1", mutant_drop_l2_trans,
         {"cell-uncovered", "trans-missing-nonempty-path",
          "grid-path-dim-wrong", "path-dim-wrong",
          "fd-parent-without-paths"}),
        ("M2", mutant_terminal_bias,
         {"term-inequality", "net-eval-mismatch"}),
        ("M3", mutant_drop_l1_trans,
         {"feasible2d-dim2d-conflict"})):
    install(fn)
    for n in test_nets:
        rec = dp.check_net(n)
        kinds = {m["kind"] for m in rec["mismatches"]}
        results[f"{name}-n{n}"] = sorted(kinds)
        if not kinds:
            failures.append(f"{name} n={n}: NO mismatch detected "
                            f"(positive control failed)")
        elif name == "M2" and not {"term-inequality",
                                   "net-eval-mismatch"} <= kinds:
            failures.append(f"M2 n={n}: kinds {kinds} missing expected "
                            f"term-inequality+net-eval-mismatch")
        elif name == "M3" and "feasible2d-dim2d-conflict" not in kinds:
            failures.append(f"M3 n={n}: kinds {kinds} missing "
                            f"feasible2d-dim2d-conflict")
        elif name == "M1" and not (kinds & expect_any):
            failures.append(f"M1 n={n}: kinds {kinds} intersect "
                            f"{expect_any} empty")

install(mutant_identity)  # restore (process-local anyway)

out = {"test_nets": {str(n): dp.tags_of.get(n, []) for n in test_nets},
       "kinds_by_mutant": results, "failures": failures}
print(json.dumps(out, indent=1))
with open(os.path.join(SCRATCH, "selftest-mutant-results.json"), "w") as fh:
    json.dump(out, fh, indent=1)
print("SELFTEST-" + ("FAIL" if failures else "PASS"), flush=True)
