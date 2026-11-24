#!/usr/bin/env python3
"""(iii)+(iv) Claim-text adjudication data pull: every number quoted in
exp-028 README/prereg re-checked against results.json,
e028c-classification.json, certificates*.json, run1-output.txt."""
import json, importlib.util, os
from fractions import Fraction as F

HERE = "/Users/yannikheizmann/github/research/experiments/exp-028-hinge-expansions"
R = json.load(open(os.path.join(HERE, "results.json")))
e28c = json.load(open(os.path.join(HERE, "e028c-classification.json")))
cc = json.load(open(os.path.join(HERE, "certificates-census.json")))
cj = json.load(open(os.path.join(HERE, "certificates.json")))

print("== census totals ==")
print("total:", len(R), "| ERROR records:",
      sum(1 for r in R if "ERROR" in r))
ok = [r for r in R if r.get("consistent")]
bad = [r for r in R if not r.get("consistent", False)]
print("consistent:", len(ok), "| inconsistent:", len(bad))
rnd_ok = [r for r in ok if r["class"] == "random"]
rnd_bad = [r for r in bad if r["class"] == "random"]
print("randoms consistent:", [r["name"] for r in rnd_ok])
print("randoms inconsistent:", len(rnd_bad))
stages = {}
for r in rnd_bad:
    stages[r["stage"]] = stages.get(r["stage"], 0) + 1
print("inconsistent random stages:", stages)
print("=> grid-solve-inconsistent (stage 'full'):",
      stages.get("full", 0),
      "| escalated-heldout:", stages.get("full-escalated-heldout", 0))

print()
print("== held-out fails inside consistent cohort ==")
tot = sum(r.get("n_fails_eval", 0) for r in ok)
print("sum n_fails_eval over consistent:", tot, "(README claims 132)")
failing = [(r["name"], r["stage"], r["n_fails_eval"])
           for r in ok if r.get("n_fails_eval")]
print("consistent nets with fails:", failing)
full_unverified = [r["name"] for r in rnd_ok
                   if r["stage"] == "full" and r["n_fails_eval"] > 0]
print("stage=full randoms recorded consistent WITH fails (README: 6):",
      len(full_unverified), full_unverified)

print()
print("== final classification arithmetic ==")
names_full_bad = {r["name"] for r in rnd_bad if r["stage"] == "full"}
proven8 = [k for k in e28c if isinstance(e28c, dict)]
# structure of e28c:
print("e028c keys:", list(e28c.keys())[:12] if isinstance(e28c, dict)
      else "list of %d" % len(e28c))

print()
print("== family claims ==")
fam = [r for r in ok if r["class"] == "family"]
print("family n:", len(fam), "| supports set:",
      {r["support"] for r in fam})
print("distinct expansion hashes:", len({r["expansion_hash"] for r in fam}))
print("one family expansion record:", fam[0]["expansion"])
print("family ops/bytes atom/region/net:",
      fam[0]["ops_atom"], fam[0]["bytes_atom_dedup"],
      fam[0]["ops_region"], fam[0]["bytes_region"],
      fam[0]["ops_net"], fam[0]["bytes_net"])
print("family M_cert min:", min(F(r["M_cert"]) for r in fam))
# verify f = (x2)+ coefficient 1 against the net directly
spec = importlib.util.spec_from_file_location(
    "run_fc1", os.path.join(HERE, "run_fc1.py"))
fc1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fc1)
reps = fc1.reps
w, d, nu = fc1.e13.WS[0], fc1.e13.DS[0], fc1.e13.NUS[0]
net = fc1.e13.net_wnu(w, d, nu)
W1, b1 = net.layers[0]
print("family net sizes:", net.sizes, "W1:", W1, "b1:", b1)
checks = [((F(-1), F(-2)), F(0)), ((F(-1), F(3)), F(3)),
          ((F(2), F(-3)), F(0)), ((F(5, 2), F(7, 3)), F(7, 3))]
print("f == (x2)+ at probes:",
      all(reps.net_eval(net, p) == v for p, v in checks))

print()
print("== six claims ==")
six = {r["name"]: r for r in ok if r["class"] == "six"}
for nm in ("D1", "D1p", "D2", "D3", "D4", "D5"):
    r = six[nm]
    print(nm, "support", r["support"], "expansion", r["expansion"],
          "ops_atom", r["ops_atom"], "bytes", r["bytes_atom_dedup"],
          "opsR", r["ops_region"], "bytesR", r["bytes_region"],
          "opsN", r["ops_net"], "bytesN", r["bytes_net"],
          "M", r["M_cert"])
print("six distinct expansions:", len({six[n]["expansion_hash"]
                                       for n in six}))
core = fam + [six[n] for n in six]
print("core-414 distinct expansions:",
      len({r["expansion_hash"] for r in core}), "(README: 5)")
print("D1 expansion == (u1)+ + (u2)+ with coeffs (1,1):",
      sorted(six["D1"]["expansion"]))

print()
print("== rand13/28 claims ==")
for nm in ("rand13", "rand28"):
    r = [x for x in ok if x["name"] == nm][0]
    print(nm, "support", r["support"], "expansion", r["expansion"],
          "ops_atom", r["ops_atom"], "bytes", r["bytes_atom_dedup"],
          "opsR", r["ops_region"], "bytesR", r["bytes_region"],
          "opsN", r["ops_net"], "bytesN", r["bytes_net"])

print()
print("== compute: atom vs REGION wins among the 416 ==")
wins = [(r["name"], r["ops_atom"], r["ops_region"])
        for r in core + [x for x in ok if x["name"] in ("rand13", "rand28")]
        if r["ops_atom"] < r["ops_region"]]
print("atom-form compute WINS vs REGION:", wins, "(README S3 '0 wins "
      "ANYWHERE'; README S6 'D5 alone wins by 1 op')")
print("D5:", six["D5"]["ops_atom"], "vs", six["D5"]["ops_region"])
print("F-28.6 'compute always loses to REGION' -- counterexample above"
      " if nonempty")

print()
print("== storage claims (416/416) ==")
rep416 = core + [x for x in ok if x["name"] in ("rand13", "rand28")]
print("n:", len(rep416))
print("expansion < REGION bytes:",
      sum(1 for r in rep416 if r["bytes_atom_dedup"] < r["bytes_region"]))
print("expansion < NET bytes:",
      sum(1 for r in rep416 if r["bytes_atom_dedup"] < r["bytes_net"]))
print("M_cert min over 416:", min(F(r["M_cert"]) for r in rep416))
print("pair atoms in any of the 416 supports:",
      sum(r.get("support_pairs", 0) for r in rep416))

print()
print("== dead rows ==")
print("dead-row atoms used anywhere (consistent nets):",
      sum(r.get("dead_row_atoms_used", 0) for r in ok))

print()
print("== P-FC-2 census claim: randoms 5/9 support <= 15 ==")
print("census-consistent random supports:",
      [(r["name"], r["support"]) for r in rnd_ok])
print("<=15:", sum(1 for r in rnd_ok if r["support"] <= 15), "/",
      len(rnd_ok))

print()
print("== trio status (e028c records) ==")
if isinstance(e28c, dict):
    for nm in ("rand01", "rand04", "rand25", "rand13", "rand28"):
        if nm in e28c:
            rec = e28c[nm]
            print(nm, "->", {k: rec[k] for k in list(rec)[:8]})
    keys = [k for k in e28c if k.startswith("rand")]
    print("e028c members:", keys)

print()
print("== certificate weight ranges ==")
if isinstance(cc, dict):
    names = [k for k in cc]
    ws = [len([w for w in cc[k]["weights"] if F(w[2]) != 0])
          if isinstance(cc[k], dict) and "weights" in cc[k] else None
          for k in cc]
    print("certificates-census members:", names[:20], "n=", len(names))
    for k in cc:
        rec = cc[k]
        if isinstance(rec, dict):
            nw = rec.get("n_weights") or (
                len([w for w in rec.get("weights", [])
                     if F(w[2]) != 0]) if "weights" in rec else None)
            print(" ", k, "weights:", nw, "atoms:", rec.get("n_atoms"))
print("certificates.json keys:", list(cj.keys()) if isinstance(cj, dict)
      else len(cj))
