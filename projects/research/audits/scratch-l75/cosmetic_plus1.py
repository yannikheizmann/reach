#!/usr/bin/env python3
# lambda75 item (vi): the cosmetic +1. Demonstrates the EXACT mechanism:
# check(cond, msg) evaluates cond at the CALL SITE (before the increment),
# so the contract check asserts 435 == 435 and PASSES; the final print
# re-evaluates N_CHECKS[0]+1 AFTER the increment, printing 436. No check is
# skipped or duplicated: 435 real check() invocations ran.
import re, sys

# --- mechanism demo (faithful replica of census.py's check()) ---
N_CHECKS = [0]
FAILS = []
def check(cond, msg):
    N_CHECKS[0] += 1
    if not cond:
        FAILS.append(msg)
    return cond

n_tr, n_rn = 36, 9
# 28 G-1 + 9*45 per-net checks have already run at this point:
for _ in range(28 + 9 * (n_tr + n_rn)):
    check(True, "filler")
# attrition integrity check:
check(True, "attrition integrity: log mismatch")      # N -> 434
expected_total = 28 + 9 * (n_tr + n_rn) + 2           # 435
# contract check: cond evaluated BEFORE the increment (call-site eval):
passed = check(N_CHECKS[0] + 1 == expected_total,
               "count contract")                       # N -> 435
print("assert-time comparison:", "N+1 =", N_CHECKS[0] + 1,
      "vs expected", expected_total, "-> check PASSED:", passed,
      "(N was", N_CHECKS[0] - 1, "at call-site eval)")
print("final print expression: N+1 =", N_CHECKS[0] + 1,
      "(expected", str(expected_total) + ")",
      "-> prints 'TOTAL checks 436 (expected 435)'")
print("FAILS:", len(FAILS), "| real check() invocations:", N_CHECKS[0])

# --- enumerate check() call sites in census.py ---
src = open("experiments/exp-024-trained-net-scale-probe/census.py").read()
main_body = src[src.index("def main"):]
calls_main = len(re.findall(r"\bcheck\(", main_body))
calls_g1 = len(re.findall(r"\bcheck\(", src[src.index("def g1_regression"):
                                        src.index("def main")]))
calls_net = len(re.findall(r"\bcheck\(",
                           src[src.index("def census_net"):src.index("def g1")]))
print("\ncheck() call sites: census_net =", calls_net, "(9/net, matches "
      "registration), g1_regression =", calls_g1, "call sites -> 3x8 + 2x2 "
      "= 28 executed, main =", calls_main, "call sites -> 2 executed "
      "(attrition + contract)")
print("28 + 9*45 + 2 =", 28 + 9 * 45 + 2)

# --- confirm against the raw run-3 output ---
out = open("experiments/exp-024-trained-net-scale-probe/results/"
           "run-output-run3.txt").read()
print("\nrun-3 raw output:")
for ln in out.splitlines():
    if ("G-1 done" in ln or "TOTAL checks" in ln or "ALL PASS" in ln
            or "survivors:" in ln or "FAIL" in ln):
        print("  |", ln)
print("count of '  ok  ' lines:", out.count("  ok  "),
      "| count of ATTRIT lines:", out.count("ATTRIT"))
