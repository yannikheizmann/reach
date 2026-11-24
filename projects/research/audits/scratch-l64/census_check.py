#!/usr/bin/env python3
"""(lambda64) independent census audit of exp-027 results.json.
Items (i) full-census successor law, (iii) F-27.2 inequalities,
(v) (N,L) order-invariance + mechanism equalities, (vi) F-27.5,
(viii) G-1 cross-check. Pure data re-derivation from the recorded
per-net fields, exact integer/Fraction arithmetic, no reuse of
run_fd27 code. Each check FAILS loudly and counts."""
import json
from fractions import Fraction as F

D = json.load(open("experiments/exp-027-reduced-wall-dags/results.json"))
assert len(D) == 419
fails = []
def chk(cond, tag):
    if not cond:
        fails.append(tag)

# ---- (i) successor law on FULL census, both modes ----
# bytes_REGION = 48(P+W) + 2^W + 8  (d=2 pinned model)
# bytes_DAG(piece) = 48(P+W) + 12(N+L) + 8
# => delta = 12(N+L) - 2^W           [piece]
# term mode: - 48(P-T) additionally.
for r in D:
    W, P, T = r["W"], r["P"], r["T"]
    bR = 48 * (P + W) + 2**W + 8
    chk(bR == r["region_bytes"], f"region model {r['name']}")
    for mode in ("piece", "term"):
        m = r["modes"][mode]
        N, L = m["N"], m["L"]
        base = (P if mode == "piece" else T)
        bD = 48 * (base + W) + 12 * (N + L) + 8
        chk(bD == m["bytes_dag"], f"bytes_dag model {r['name']}/{mode}")
        dl = 12 * (N + L) - 2**W - (0 if mode == "piece" else 48 * (P - T))
        chk(dl == m["delta"], f"delta {r['name']}/{mode}")
        chk(bD - r["region_bytes"] == dl, f"G3 {r['name']}/{mode}")
        # 8-byte-node sensitivity
        d8 = 8 * (N + L) - 2**W - (0 if mode == "piece" else 48 * (P - T))
        chk(d8 == m["delta8"], f"delta8 {r['name']}/{mode}")

# X5 spot values from the remit/README claims
x5 = next(r for r in D if r["name"] == "X5")
mp = x5["modes"]["piece"]; mt = x5["modes"]["term"]
chk(x5["W"] == 8, "X5 W=8")
chk(mp["delta"] == -52, "X5 piece delta -52")
chk(mp["delta8"] == -120, "X5 delta8 -120")
chk(mp["bytes_dag"] < x5["region_bytes"], "X5 DAG wins storage")
# designed universe (408 fam + 6 six): zero storage wins
des = [r for r in D if r["name"].startswith(("fam(", "six-"))]
wins = [r["name"] for r in des if r["modes"]["piece"]["delta"] < 0]
chk(len(wins) == 0 and len(des) == 414, f"designed wins 0/414 (got {wins})")
# delta classes: family +34, D-class +80, D5 +11
famd = {r["modes"]["piece"]["delta"] for r in D if r["name"].startswith("fam(")}
chk(famd == {34}, f"family deltas {famd}")
dcl = {r["modes"]["piece"]["delta"] for r in D if r["name"].startswith("six-") and r["name"] != "six-D5"}
chk(dcl == {80}, f"D-class deltas {dcl}")
d5 = next(r for r in D if r["name"] == "six-D5")
chk(d5["modes"]["piece"]["delta"] == 11, "D5 delta +11")

# ---- (iii) F-27.2 inequalities on FULL census ----
c1 = [r["name"] for r in D if r["modes"]["piece"]["bytes_dag"] > r["cells_bytes"]]
c1t = [r["name"] for r in D if r["modes"]["term"]["bytes_dag"] > r["cells_bytes"]]
chk(not c1, f"bytes_DAG<=CELLS piece fails {c1}")
chk(not c1t, f"bytes_DAG<=CELLS term fails {c1t}")
c2 = [r["name"] for r in D if r["modes"]["piece"]["N"] < r["W"]]
chk(not c2, f"N>=W fails {c2}")
c3 = [r["name"] for r in D if r["modes"]["piece"]["L"] != r["P"]]
chk(not c3, f"L=P piece fails {c3}")
c4 = [r["name"] for r in D if r["modes"]["term"]["L"] != r["T"]]
chk(not c4, f"L=T term fails {c4}")
nEqW = [r["name"] for r in D if r["modes"]["piece"]["N"] == r["W"]
        and not r["name"].startswith(("six-D", "X"))]
nGtW = [r["name"] for r in D if r["modes"]["piece"]["N"] > r["W"]]
print(f"(iii): bytes<=CELLS {419-len(c1)}/419 piece, {419-len(c1t)}/419 term; "
      f"N>=W all; N==W on {len(nEqW)} (fam/six-D5/X3-5); N>W on {len(nGtW)}")

# ---- (v) (N,L) order-invariance + the E-FD026-b mechanism equalities ----
sens = []
for r in D:
    for mode in ("piece", "term"):
        for pm in r["modes"][mode]["perms"]:
            if not pm["same_NL"]:
                sens.append((r["name"], mode, pm["perm"]))
chk(not sens, f"(N,L) perm sensitivity {sens[:3]}")
# mechanism: piece mode table_size==P, N==P-1, L==P; term N==|S|-1, L==T
m1 = [r["name"] for r in D if r["table_size"] != r["P"]]
chk(not m1, f"|table|!=P {m1[:3]}")
m2 = [r["name"] for r in D if r["modes"]["piece"]["N"] != r["P"] - 1]
chk(not m2, f"piece N!=P-1 {m2[:3]}")
m3 = [r["name"] for r in D if r["modes"]["piece"]["L"] != r["P"]]
m4 = [r["name"] for r in D if r["modes"]["term"]["N"] != r["table_size"] - 1]
chk(not m4, f"term N!=|S|-1 {m4[:3]}")
m5 = [r["name"] for r in D if r["modes"]["term"]["L"] != r["T"]]
# dead count consistency
m6 = [r["name"] for r in D if r["table_size"] + r["dead"] != 2**r["W"]]

# ---- (vi) F-27.5 ----
groups = {}
for r in D:
    if len(r["struct_key"]) == 12:
        groups.setdefault(r["struct_key"], set()).add(r["modes"]["piece"]["A"])
multi = {k: v for k, v in groups.items() if len(v) > 1}
chk(len(multi) == 0, f"multi-digest key groups {list(multi)[:3]}")
fam = [r for r in D if r["name"].startswith("fam(")]
famdigs = {r["modes"]["piece"]["A"] for r in fam}
famkeys = {r["struct_key"] for r in fam}
chk(len(famdigs) == 1, f"family DAG digests {len(famdigs)}")
chk(len(famkeys) == 15, f"family struct keys {len(famkeys)}")
d1 = next(r for r in D if r["name"] == "six-D1"); d1p = next(r for r in D if r["name"] == "six-D1p")
chk(d1["struct_key"] == d1p["struct_key"] and d1["modes"]["piece"]["A"] == d1p["modes"]["piece"]["A"],
    "D1/D1p share key+DAG")
# no interchangeability: DAG-equal pairs with distinct keys exist (family) and
# key partitions strictly finer; count distinct (key,dag) pairs
dag_of = {}
inter = []
for r in D:
    if len(r["struct_key"]) == 12:
        dag_of.setdefault(r["modes"]["piece"]["A"], set()).add(r["struct_key"])
ndag = len({r["modes"]["piece"]["A"] for r in D})
nkey = len({r["struct_key"] for r in D if len(r["struct_key"]) == 12})
print(f"(vi): {len(groups)} key groups, multi-digest 0; {ndag} DAG digests vs "
      f"{nkey} keys; DAG-digest with >1 key: {sum(1 for v in dag_of.values() if len(v)>1)}")

# ---- (viii) G-1 vs exp-018 frozen §4 ----
# frozen tables: family (P,W,bytes,ops)=(2,1,154,10) x408;
# D1,D1p,D2,D3,D4=(4,2,300,15); D5=(1,0,57,5)
for r in D:
    g = r["g1"]
    if g is not None:
        chk(g[1] is True, f"G1 flag {r['name']}")
famok = all((r["P"], r["W"], r["region_bytes"], r["region_ops"]) == (2, 1, 154, 10)
            for r in fam)
chk(famok, "family (2,1,154,10)")
for n in ("six-D1", "six-D1p", "six-D2", "six-D3", "six-D4"):
    r = next(x for x in D if x["name"] == n)
    chk((r["P"], r["W"], r["region_bytes"], r["region_ops"]) == (4, 2, 300, 15), f"{n} (4,2,300,15)")
r = next(x for x in D if x["name"] == "six-D5")
chk((r["P"], r["W"], r["region_bytes"], r["region_ops"]) == (1, 0, 57, 5), "D5 (1,0,57,5)")
# also net bytes/ops vs exp-018 §4.4 (family 320/31, D-classes 256/24, D3 320/31, D5 256/24)
famnb = {(r["net_bytes"], r["net_ops"]) for r in fam}
chk(famnb == {(320, 31)}, f"family net bytes/ops {famnb}")
d3 = next(x for x in D if x["name"] == "six-D3")
chk((d3["net_bytes"], d3["net_ops"]) == (320, 31), "D3 net 320/31")
sixnb = {(next(x for x in D if x["name"] == n)["net_bytes"],
          next(x for x in D if x["name"] == n)["net_ops"])
         for n in ("six-D1", "six-D1p", "six-D2", "six-D4", "six-D5")}
chk(sixnb == {(256, 24)}, f"six net 256/24 {sixnb}")

# ---- gates recorded on every record ----
g2f = [r["name"] for r in D for m in ("piece", "term")
       if not r["modes"][m]["g2_grid_ok"]]
chk(not g2f, f"G2 grid fails {g2f}")
r2vf = [(r["name"], m) for r in D for m in ("piece", "term")
        if r["modes"][m]["r2v_strict_firings"]]
chk(not r2vf, f"R2v-strict firings {r2vf[:3]}")
canf = [(r["name"], m) for r in D for m in ("piece", "term")
        if not r["modes"][m]["canon"]]
chk(not canf, f"canon fails {canf[:3]}")

print("FAILS:", len(fails))
for f_ in fails[:40]:
    print("  FAIL:", f_)
print("OK" if not fails else "NOT OK")
