#!/usr/bin/env python3
"""Claim-text pass 2: M<4 scope, e028c json contents, rand02 cert,
rand03 L3 forms, run1 tail, extract_certificates C5 note."""
import json, importlib.util, os
from fractions import Fraction as F

HERE = "/Users/yannikheizmann/github/research/experiments/exp-028-hinge-expansions"
R = json.load(open(os.path.join(HERE, "results.json")))
e28c = json.load(open(os.path.join(HERE, "e028c-classification.json")))
cj = json.load(open(os.path.join(HERE, "certificates.json")))
cc = json.load(open(os.path.join(HERE, "certificates-census.json")))

ok = [r for r in R if r.get("consistent")]
core416 = ([r for r in ok if r["class"] in ("family", "six")]
           + [r for r in ok if r["name"] in ("rand13", "rand28")])

print("== M(certified box) < 4 among the 416 ==")
small = [(r["name"], r["M_cert"]) for r in core416 if F(r["M_cert"]) < 4]
print("count:", len(small))
from collections import Counter
print("by class:",
      Counter(r["class"] for r in core416 if F(r["M_cert"]) < 4))
print("M values < 4:", sorted(set(m for _, m in small)))
print("non-family/six members:", [s for s in small
                                  if not s[0].startswith("fam")])

print()
print("== e028c-classification.json ==")
print("top keys:", list(e28c.keys()))
tg = e28c["targets"]
print("targets type:", type(tg).__name__, "n:", len(tg))
for t in (tg if isinstance(tg, list) else [tg]):
    if isinstance(t, dict):
        nm = t.get("name")
        keep = {k: t[k] for k in t
                if k in ("name", "status", "iter", "n_points", "rank",
                         "n_weights", "n_atoms", "verified",
                         "dense_fails", "grid_points", "note")}
        print(" ", keep)
print("dense:", json.dumps(e28c.get("dense"))[:400])
print("verified_randoms:", json.dumps(e28c.get("verified_randoms"))[:400])

print()
print("== certificates.json (rand02) ==")
for k in cj:
    rec = cj[k]
    if isinstance(rec, dict):
        nw = rec.get("n_weights", rec.get("weights") and
                     len([w for w in rec["weights"] if F(w[2]) != 0]))
        print(k, "-> weights:", nw, "atoms:", rec.get("n_atoms"),
              "f_integral:", rec.get("f_integral", rec.get("check")))

print()
print("== weight ranges overall (25 certs) ==")
ws = []
for k in cc:
    ws.append(cc[k]["n_weights"])
print("census-16 range:", min(ws), "-", max(ws))

print()
print("== rand03 L3 forms (README P-FC-4 note) ==")
spec = importlib.util.spec_from_file_location(
    "run_fc1", os.path.join(HERE, "run_fc1.py"))
fc1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fc1)
net, _ = fc1.random_net(3)
forms = fc1.library_forms(net)
l3 = [f for f in forms if f[3].startswith("L3")]
print("rand03 L3 forms:", l3)
print("claim 1 present:", (F(43, 36), F(7, 9), F(-235, 108))
      in [(f[0], f[1], f[2]) for f in l3])
print("claim 2 present:", (F(5, 12), F(2, 3), F(-17, 36))
      in [(f[0], f[1], f[2]) for f in l3])

print()
print("== D1p and an M=2 family net: expansion + f probes ==")
reps = fc1.reps
r_d1p = [r for r in ok if r["name"] == "D1p"][0]
print("D1p expansion:", r_d1p["expansion"])
net16 = fc1.e16.NETS["D1p"]
probes = [(-3, -3), (-3, 3), (3, -3), (3, 3), (0, 0), (2, -2)]
print("D1p f == (x1)+ + (x2)+ :",
      all(reps.net_eval(net16, (F(a), F(b))) ==
          (a if a > 0 else 0) + (b if b > 0 else 0)
          for a, b in probes))
famsmall = [r for r in core416 if r["class"] == "family"
            and F(r["M_cert"]) < 4]
nm = famsmall[0]["name"]
print("example small-M family net:", nm, "M:", famsmall[0]["M_cert"])
r = famsmall[0]
print("  expansion:", r["expansion"])
# parse w,d,nu from name
import re
m = re.match(r"fam_w(-?\d+(?:/\d+)?)_d(-?\d+(?:/\d+)?)_nu(-?\d+(?:/\d+)?)",
             nm)
w = F(m.group(1)); d = F(m.group(2)); nu = F(m.group(3))
ws_l = {F(str(x)) for x in fc1.e13.WS}
ds_l = {F(str(x)) for x in fc1.e13.DS}
nus = {F(str(x)) for x in fc1.e13.NUS}
def near(v, S):
    return min(S, key=lambda s: abs(s - v))
w2, d2, nu2 = near(w, ws_l), near(d, ds_l), near(nu, nus)
netF = fc1.e13.net_wnu(w2, d2, nu2)
print("  f == (x2)+ at probes:",
      all(reps.net_eval(netF, (F(a), F(b))) == (b if b > 0 else 0)
          for a, b in probes))
print("  sizes:", netF.sizes, "b1:", netF.layers[0][1])

print()
print("== run1-output.txt tail (census wall-clock / errors) ==")
lines = open(os.path.join(HERE, "run1-output.txt")).read().strip().splitlines()
print("\n".join(lines[-6:]))
print("ERROR lines in run1-output:",
      sum(1 for l in lines if "ERROR" in l))
print("INCONSISTENT count in output:",
      sum(1 for l in lines if "INCONSISTENT" in l and "<--" in l))

print()
print("== extract_certificates.py: C5 scope note + correction ==")
src = open(os.path.join(HERE, "extract_certificates.py")).read()
import re as _re
for m in _re.finditer(r"C5[^\n]*", src):
    print("C5 mention:", m.group(0)[:160])
idx = src.find("C5")
print("...context...")
print(src[max(0, idx - 300):idx + 400] if idx >= 0 else "NO C5 FOUND")
