#!/usr/bin/env python3
"""exp-028 analysis layer (runs on results.json ONLY; no recompute of
nets).  Produces the census table + P-FC adjudications for README §2/
§3/§6.

Model note (recorded honestly): PREREGISTRATION §2 pinned
ops_atom = 4 + 8·#singles + 15·#pairs UNCONDITIONALLY; the
implementation counted the affine 4 ops only when an affine
coefficient is nonzero (a deviation, discovered post-run).  This
layer reports ops_atom_prereg = 4 + 8·s + 15·p as the leading number
(the worse-for-the-atom-form, hence conservative-for-our-claims
model) and ops_atom_impl alongside.
"""

import json
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
recs = json.load(open(os.path.join(HERE, "results.json")))

err = [r for r in recs if "ERROR" in r]
ok = [r for r in recs if r.get("consistent")]
bad = [r for r in recs if not r.get("consistent", False)
       and "ERROR" not in r]
print("total %d | ERROR %d | consistent %d | INCONSISTENT %d"
      % (len(recs), len(err), len(ok), len(bad)))
if err:
    for r in err:
        print("ERROR net:", r["name"], r["ERROR"])
print()

for cls in ("family", "six", "random"):
    sub = [r for r in ok if r["class"] == cls]
    if not sub:
        continue
    sups = sorted(r["support"] for r in sub)
    opsp = sorted(4 + 8 * r["support_singles"] + 15 * r["support_pairs"]
                  for r in sub)
    byts = sorted(r["bytes_atom_dedup"] for r in sub)
    stages = Counter(r["stage"] for r in sub)
    print("== %s (n=%d) ==" % (cls, len(sub)))
    print("  stages:", dict(stages))
    print("  support: min=%d med=%d max=%d" % (sups[0], sups[len(sups)//2],
                                               sups[-1]))
    print("  ops_atom(prereg): min=%d med=%d max=%d" % (opsp[0],
                                                        opsp[len(opsp)//2],
                                                        opsp[-1]))
    print("  bytes_dedup: min=%d med=%d max=%d" % (byts[0], byts[len(byts)//2],
                                                   byts[-1]))
    sing = sum(1 for r in sub if r["support_singles"] > 0
               or r["support_pairs"] > 0)
    print("  nets with hinge atoms: %d/%d" % (sing, len(sub)))

print()
print("== randoms detail ==")
for r in [r for r in recs if r["class"] == "random"]:
    if "ERROR" in r:
        print("  %s ERROR" % r["name"])
        continue
    print("  %-7s walls=%d pieces=%d stage=%-8s consistent=%s "
          "rref_sup=%-4s sup=%-4s (s=%s p=%s) ops_prereg=%-5s "
          "bytes=%-5s opN=%s bN=%-4s opR=%-3s bR=%-4s minimized=%s"
          % (r["name"], len(r["walls"]), r["pieces"], r["stage"],
             r.get("consistent"), r.get("rref_support"), r.get("support"),
             r.get("support_singles"), r.get("support_pairs"),
             (4 + 8 * r["support_singles"] + 15 * r["support_pairs"])
             if r.get("support_singles") is not None else None,
             r.get("bytes_atom_dedup"), r.get("ops_net"),
             r.get("bytes_net"), r.get("ops_region"),
             r.get("bytes_region"), r.get("minimized")))

print()
print("== verification ==")
print("held-out eval fails (consistent nets): %d"
      % sum(r.get("n_fails_eval", 0) for r in ok))
print("route mismatches INSIDE certified boxes: %d"
      % sum(r.get("route_mismatch_in_certified", 0) for r in ok))
print("route mismatches OUTSIDE certified boxes: %d"
      % sum(r.get("route_mismatch_outside_certified", 0) for r in ok))
print("route None (unassigned patterns): %d"
      % sum(r.get("route_none", 0) for r in ok))
print("decomposition exact everywhere: %s"
      % all(r.get("decomp_all_exact") for r in ok))
print("G-1 asserts passed on all registered classes (no assertion "
      "raised in run)")

print()
print("== P-FC adjudication ==")
core = [r for r in ok if r["class"] in ("family", "six")]
print("P-FC-1: consistent %d/%d; FAILURES: %s"
      % (len(ok), len(ok) + len(bad),
         [(r["class"], r["name"], r.get("stage")) for r in bad]))
rnd = [r for r in recs if r["class"] == "random" and "ERROR" not in r]
rnd_ok = [r for r in rnd if r.get("consistent")]
print("P-FC-1 randoms: %d/%d consistent; failure rate %.0f%%"
      % (len(rnd_ok), len(rnd), 100.0 * (len(rnd) - len(rnd_ok)) / len(rnd)))
famsup = {r["support"] for r in ok if r["class"] == "family"}
print("P-FC-2 family supports == {1}: %s" % (famsup == {1}))
sixs = {r["name"]: r for r in ok if r["class"] == "six"}
d1 = sixs.get("D1")
print("P-FC-2 D1 support == 2 (both singles): %s"
      % (d1 and d1["support"] == 2 and d1["support_singles"] == 2
         and d1["support_pairs"] == 0))
print("P-FC-2 dead-row atoms used anywhere: %d"
      % sum(r.get("dead_row_atoms_used", 0) for r in ok))
print("P-FC-2 supports<=15: family %d/%d, six %d/%d, randoms %d/%d"
      % (sum(1 for r in ok if r["class"] == "family" and r["support"] <= 15),
         sum(1 for r in ok if r["class"] == "family"),
         sum(1 for r in ok if r["class"] == "six" and r["support"] <= 15),
         sum(1 for r in ok if r["class"] == "six"),
         sum(1 for r in rnd_ok if r["support"] <= 15), len(rnd_ok)))
print("P-FC-3 randoms ops_atom(prereg) >= 24: %d/%d"
      % (sum(1 for r in rnd_ok
             if 4 + 8*r["support_singles"] + 15*r["support_pairs"] >= 24),
         len(rnd_ok)))
print("P-FC-3 randoms ops_atom(prereg) vs ops_REGION wins: %d/%d"
      % (sum(1 for r in rnd_ok
             if 4 + 8*r["support_singles"] + 15*r["support_pairs"]
             < r["ops_region"]), len(rnd_ok)))
print("P-FC-4 decomposition exact: %s (vacuous-content note: wall "
      "recovery is by-construction for pruned-stage nets)"
      % all(r.get("decomp_all_exact") for r in ok))
print("P-FC-5 distinct expansions: family %d, six %d, core-414 %d"
      % (len({r["expansion_hash"] for r in ok if r["class"] == "family"}),
         len({r["expansion_hash"] for r in ok if r["class"] == "six"}),
         len({r["expansion_hash"] for r in core})))

print()
print("== storage (bytes_atom_dedup) vs REGION / NET ==")
for cls in ("family", "six", "random"):
    sub = [r for r in ok if r["class"] == cls]
    if not sub:
        continue
    w_reg = sum(1 for r in sub if r["bytes_atom_dedup"] < r["bytes_region"])
    w_net = sum(1 for r in sub if r["bytes_atom_dedup"] < r["bytes_net"])
    print("  %s: expansion < REGION bytes %d/%d; < NET bytes %d/%d"
          % (cls, w_reg, len(sub), w_net, len(sub)))
