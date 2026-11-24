#!/usr/bin/env python3
import importlib.util, os
from fractions import Fraction as F
ROOT = "/Users/yannikheizmann/github/research"
def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod
EC = _load("e17_check_mod", os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "e17-check.py"))
T, rp, SMALL = EC.T, EC.rp, EC.SMALL

# G8: level-1 unit 2 is a ZERO form (u2 == 0 identically): both its
# bit values are feasible everywhere -> duplicated parents.
G8 = rp.Net([2, 2, 3, 1], [
    ([[F(1), F(0)], [F(0), F(0)]], [F(0), F(0)]),
    ([[F(1), F(1)], [F(1), F(-1)], [F(0), F(2)]], [F(0), F(-1), F(2)]),
    ([[F(2), F(-1), F(1)]], [F(3)]),
])
# G9: level-1 unit 2 always-DEAD on the small box (u2 = x2 - 7 <= 0
# on [-2,2]^2) but live out at |x2| >= 7 -> exercised on big boxes.
G9 = rp.Net([2, 2, 2, 1], [
    ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(-7)]),
    ([[F(1), F(2)], [F(0), F(1)]], [F(0), F(0)]),
    ([[F(1), F(-1)]], [F(0)]),
])
for tag, net in (("G8-l1zeroform", G8), ("G9-l1alwaysdead", G9)):
    EC.compare_014(net, tag)
    EC.cert_check(net, tag)
    EC.algebra_probe(net, tag)
    prov, absent = EC.machinery_census(net)
    print(f"{tag}: ok (machinery provides {len(prov)}/{2**net.sizes[1]}; absent {absent})")
print(f"FAILS: {EC.FAILS}")
print("AUDIT_SCRIPT_VERDICT: " + ("CLEAN" if not EC.FAILS else "FAIL"))
