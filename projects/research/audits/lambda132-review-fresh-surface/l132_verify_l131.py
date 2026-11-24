#!/usr/bin/env python3
"""λ132 — own-code re-derivation of λ131's load-bearing R² values (S2).

Join: census-records-cells.jsonl (the 8,821 clean denominator) ⋈
atlas-join.json by net id. Raw-sum one-way ANOVA SS algebra in exact
Fractions (group-partition by exact value; the λ127 convention):
  SS_total   = Σ c² − (Σc)²/N
  SS_between = Σ_g (Σ_{i∈g} c)²/n_g − (Σc)²/N
  R² = SS_between/SS_total
Kill-bar: R²(c_geo|T) must equal λ127's stored R2_T fraction EXACTLY;
R²(c_geo|M) must equal stored R2_M EXACTLY.
"""
import json
from fractions import Fraction as F

ROOT = "/Users/yannikheizmann/github/research"
OUT = []
def log(*a):
    s = " ".join(str(x) for x in a)
    OUT.append(s); print(s)

# ---- the denominator (census records ARE the clean set; verify) ----
with open(f"{ROOT}/audits/lambda127-cell-census/census-records-cells.jsonl") as f:
    recs = [json.loads(l) for l in f]
log("census records:", len(recs))
assert len(recs) == 8821
assert all(r["status"] == "ok" and r["flagged"] is False for r in recs)
assert len({r["net"] for r in recs}) == 8821

atlas = {r["net"]: r for r in json.load(open(f"{ROOT}/audits/lambda114-stratum-atlas/atlas-join.json"))}
log("atlas rows:", len(atlas))
assert all(r["net"] in atlas for r in recs)

# ---- join rows ----
rows = []
for r in recs:
    a = atlas[r["net"]]
    rows.append({
        "net": r["net"],
        "c": F(r["c_geo"]),
        "T": a["T"],
        "M": a["M"],
        "L1": a["L1"],
        "codes": tuple(sorted(a["codes"])),
        "n_dead": a["n_dead"],
        "n_const_rows": a["n_const_rows"],
        "n_functional": a["n_functional"],
        "n_walls": a["n_walls"],
        "n_lines": r["n_lines"],
        "n_onbox": a["n_onbox"],
        "flat_rich": a["flat_rich"],
        "piece_merge": a["piece_merge"],
        "n_cross": a["n_cross"],
        "n_cells": r["n_cells"],
        "certified_M": F(r["certified_M"]),
        "complete": a["complete"],
        "ks": tuple(a["ks"]),
        "n_states": len(r["per_state"]),
        "n_flats_func": a["n_flats_func"],
        "n_flats_all": a["n_flats_all"],
        "lvl1_kink_present": str(a.get("lvl1_kink_present")),
        "p2a_kappa": str(a.get("p2a_kappa")),
    })
N = len(rows)
SUM = sum(r["c"] for r in rows)
SUMSQ = sum(r["c"] * r["c"] for r in rows)
SS_total = SUMSQ - SUM * SUM / N
log("N =", N, "| Σc =", SUM, "| mean =", SUM / N, "| SS_total =", SS_total,
    "=", float(SS_total))

def R2(keyfn):
    groups = {}
    for r in rows:
        groups.setdefault(keyfn(r), [0, F(0)])
        g = groups[keyfn(r)]
        g[0] += 1
        g[1] += r["c"]
    ssb = F(0)
    for g in groups.values():
        ssb += g[1] * g[1] / g[0]
    ssb -= SUM * SUM / N
    return ssb / SS_total, len(groups)

R2_T, nT = R2(lambda r: r["T"])
R2_M, nM = R2(lambda r: r["M"])
R2_nf, gnf = R2(lambda r: r["n_functional"])
R2_Tnf, gTnf = R2(lambda r: (r["T"], r["n_functional"]))
R2_codes, gcodes = R2(lambda r: r["codes"])
R2_cM, gcM = R2(lambda r: r["certified_M"])
R2_nd, gnd = R2(lambda r: r["n_dead"])
R2_fr, gfr = R2(lambda r: r["flat_rich"])
R2_pm, gpm = R2(lambda r: r["piece_merge"])
R2_walls, gw = R2(lambda r: r["n_walls"])
R2_lines, gl = R2(lambda r: r["n_lines"])
R2_L1, gL1 = R2(lambda r: r["L1"])
R2_ncr, gncr = R2(lambda r: r["n_const_rows"])
R2_kappa, gk = R2(lambda r: r["p2a_kappa"])
R2_lvl1, glv = R2(lambda r: r["lvl1_kink_present"])

log("\n--- kill-bar (must be Fraction-identical to λ127's stored values) ---")
stored_R2_T = F("2146013060871195648930966507703063013/4859862958106398896573140177057106720")
stored_R2_M = F("618323133131/496818966181020")
log("R²(T)      =", R2_T, "≈", float(R2_T), "| groups:", nT,
    "| == stored:", R2_T == stored_R2_T)
log("R²(M-code) =", R2_M, "≈", float(R2_M), "| groups:", nM,
    "| == stored:", R2_M == stored_R2_M)

log("\n--- λ131 headline values (mine vs the lane's committed) ---")
log("R²(n_functional)        =", float(R2_nf), "(lane 0.972808) groups", gnf)
log("R²(T×n_functional)      =", float(R2_Tnf), "(lane 0.976026) groups", gTnf)
log("R²(codes sorted tuple)  =", float(R2_codes), "(lane 0.441561) groups", gcodes)
log("R²(certified_M)         =", float(R2_cM), "(lane 0.209827) groups", gcM)
log("R²(n_dead)              =", float(R2_nd), "(lane 0.130559) groups", gnd)
log("R²(flat_rich)           =", float(R2_fr), "(lane 0.639092) groups", gfr)
log("R²(piece_merge)         =", float(R2_pm), "(lane 0.635266) groups", gpm)
log("R²(n_walls)             =", float(R2_walls), "(lane 0.950944) groups", gw)
log("R²(n_lines)             =", float(R2_lines), "(lane 0.955335) groups", gl)

log("\n--- the parameter-side ≤ baseline claim ---")
base = float(stored_R2_T)
param = [("T (class)", float(R2_T)), ("codes", float(R2_codes)),
         ("certified_M", float(R2_cM)), ("n_dead", float(R2_nd)),
         ("L1", float(R2_L1)), ("n_const_rows", float(R2_ncr)),
         ("M-code", float(R2_M)), ("p2a_kappa", float(R2_kappa)),
         ("lvl1_kink_present", float(R2_lvl1))]
for name, v in param:
    log(f"  PARAM {name}: {v:.6f}  ≤ baseline {base:.6f}: {v <= base}")

# the exact pair fraction the lane committed
PAIR_EXPECT = F("42918370503077386665698813169102665857282551486913/43972557681737094148998722080112577912628231633200")
log("\nR²(T×n_functional) == lane's committed exact fraction:",
    R2_Tnf == PAIR_EXPECT)
NF_EXPECT = None  # lane's results JSON carries the exact n_functional fraction; read it:
res = json.load(open(f"{ROOT}/audits/lambda131-kc-residual/results-l131.json"))
log("lane results-l131.json keys:", list(res.keys())[:20])
singles = res.get("features") or res.get("singles") or {}
log("(exact-fraction comparison against the lane's stored singles below)")
for k, v in (singles.items() if isinstance(singles, dict) else []):
    if isinstance(v, dict) and "R2_exact" in v:
        log("  lane", k, "R2_exact ==", v["R2_exact"][:80])

with open(f"{ROOT}/audits/lambda132-review-fresh-surface/verify-l131-output.txt", "w") as fh:
    fh.write("\n".join(OUT) + "\n")
