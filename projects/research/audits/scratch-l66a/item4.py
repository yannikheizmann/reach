#!/usr/bin/env python3
# λ66 chunk A, item (4) — BBOX bug-containment claim:
#  (a) usage grep of BBOX in run_exp029.py (claim: calibration print,
#      joint_cons, dims1 confinement check ONLY);
#  (b) run-2 vs run-3 census halves identical.
import json, re

P = "experiments/exp-029-terminal-sheaf-census"
src = open(f"{P}/run_exp029.py").read().splitlines()
print("=== (4a) BBOX usage grep in run_exp029.py ===")
for i, ln in enumerate(src, 1):
    if "BBOX" in ln:
        print(f"  L{i}: {ln.strip()}")

print("\n=== (4b) run-2 vs run-3 per-member comparison ===")
r2 = json.load(open(f"{P}/results-e029-run2-CONF-BUG.json"))
r3 = json.load(open(f"{P}/results-e029.json"))
print("record counts:", len(r2["records"]), len(r3["records"]),
      "| gfe2_fails:", r2["gfe2_fails"], r3["gfe2_fails"],
      "| gfe3_fails:", r2["gfe3_fails"], r3["gfe3_fails"])

CENSUS = ["member", "class", "on_wall", "nu_wall", "delta_on_wall",
          "wall_set", "d_min", "eps", "n_cells2", "n_cells1", "n_cells0",
          "split_events", "degenerate_facets", "Gamma_TTheta",
          "Gamma_TAff", "S_Theta", "S_Aff", "stalk_census"]
diffs = {}
for a, b in zip(r2["records"], r3["records"]):
    assert a["member"] == b["member"]
    nm = a["member"]
    d = [k for k in CENSUS if a.get(k) != b.get(k)]
    # pert_eps: (i)/(ii)/(iii) half — compare minus nothing (uses no BBOX)
    pa, pb = a.get("pert_eps", {}), b.get("pert_eps", {})
    for k in pa:
        if k in ("comb",):
            continue
        if pa.get(k) != pb.get(k):
            d.append(f"pert_eps.{k}")
    # pert_cross: confinement fields legitimately differ (BBOX fix + FIX-2);
    # everything else must be identical
    xa, xb = a.get("pert_cross"), b.get("pert_cross")
    if xa is not None:
        for k in xa:
            if k in ("confinement_bad", "confinement_bad_strict"):
                continue
            if xa.get(k) != xb.get(k):
                d.append(f"pert_cross.{k}")
    for tag in ("pert_plus", "pert_minus"):
        if tag in a:
            for k in a[tag]:
                if k == "comb":
                    continue
                if a[tag].get(k) != b[tag].get(k):
                    d.append(f"{tag}.{k}")
    if d:
        diffs[nm] = d
print("members with census-half differences:",
      len(diffs) if diffs else "NONE")
for nm, d in list(diffs.items())[:10]:
    print("  ", nm, d)

# confinement-half difference sanity: run2 bad > run3 bad (bug effect)
n_bad2 = sum(len(r.get("pert_cross", {}).get("confinement_bad", []))
             for r in r2["records"])
n_bad3 = sum(len(r.get("pert_cross", {}).get("confinement_bad", []))
             for r in r3["records"])
print(f"confinement_bad totals: run2={n_bad2} run3={n_bad3} "
      f"(expected: run2 spuriously huge, run3 = 17*changed entries)")
