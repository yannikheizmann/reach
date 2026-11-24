#!/usr/bin/env python3
"""λ129 FIRST-HAND INDEPENDENT RECOUNTS from the frozen artifacts (seconds-scale;
own code throughout — no lane module imported for any count):

A. λ121/λ124 extended comparator cells + the frozen anchors, with λ105's OWN
   cohort definitions (clean = status ok ∧ ¬stratum.flagged; complete() as at
   base_rate_census.py l.664, read first-hand):
   anchors 140/9,860/8,821/7,754/1,067; cells 3,902/8,821, 3,902/8,216,
   2,805/4,943 + complete-only 3,737/7,754, 3,737/7,396, 2,734/4,644;
   the mechanism partition {box_exceeds: 1,067}; BAR-COST B = 94.197 s;
   the 165 rescued flat-rich all-LL; enrichment 2.07× / 2.26×.
B. λ126 bar counts from results-l126.json per-net records (lose 26/28,
   upset 2/28 w/ rand11 22<24 rand14 23<24; trained win 11/36, lose 25/36
   = 23 strict + 2 ties xor4-a1-s1 33==33 / fold-a0-s1 31==31; sensitivity
   5/28 + 15/36; medians 47 / 40.5 / supp 6.0; crossover structure: LCG
   wins supp∈{2,3}; trained wins supp {0×8, 2×2, 6×1}; DEADWIN dead>=2
   on 11/11, 8/11 all-dead; ops_SC1=4 on the 8 supp=0 nets).
C. λ127 headline aggregates from census-records-cells.jsonl with my own
   ANOVA R²(λ114 T coding) raw-sum recompute (independent of both the
   lane's mode_analyze and verify-analysis.py): N, mean 53550/8821,
   c_geo>=6 4,164, n_cells>=6 4,736, min 1 max 27.
"""
import json
from fractions import Fraction as F

R = "/Users/yannikheizmann/github/research"

def frac_str(x):
    return f"{F(x).numerator}/{F(x).denominator}" if F(x).denominator != 1 else f"{F(x).numerator}"

print("="*70)
print("A. λ121/λ124 extended comparator cells + anchors (own code)")
print("="*70)

recs = [json.loads(l) for l in open(R + "/audits/lambda105-census-base-rate/census-records.jsonl")]
atlas = {a["net"]: a for a in json.load(open(R + "/audits/lambda114-stratum-atlas/atlas-join.json"))}

ok = [r for r in recs if r["status"] == "ok"]
clean = [r for r in ok if not r["stratum"]["flagged"]]
flagged_ok = [r for r in ok if r["stratum"]["flagged"]]

def complete(r):
    cc = r["census"]
    oc = cc["oracle_check"]
    return (cc["n_anomalous_subseg"] == 0
            and cc["n_undetermined_walls"] == 0
            and not cc["origin_violations"]
            and oc["n_checked"] >= 8
            and oc["n_match"] == oc["n_checked"]
            and not cc["census_box_exceeds_certified"])

n_buildfail = sum(1 for r in recs if r["status"] != "ok")
print(f"anchors: build_fail {n_buildfail} (expect 140); built ok {len(ok)} (9,860); "
      f"clean {len(clean)} (8,821); complete-clean {sum(1 for r in clean if complete(r))} (7,754); "
      f"incomplete-clean {sum(1 for r in clean if not complete(r))} (1,067)")

# mechanism partition on the 1,067
inc = [r for r in clean if not complete(r)]
mech = {"box_exceeds": 0, "undetermined": 0, "anomalous": 0, "origin": 0, "oracle_depth": 0, "oracle_mismatch": 0}
for r in inc:
    cc = r["census"]; oc = cc["oracle_check"]
    if cc["census_box_exceeds_certified"]: mech["box_exceeds"] += 1
    if cc["n_undetermined_walls"]: mech["undetermined"] += 1
    if cc["n_anomalous_subseg"]: mech["anomalous"] += 1
    if cc["origin_violations"]: mech["origin"] += 1
    if oc["n_checked"] < 8: mech["oracle_depth"] += 1
    if oc["n_match"] != oc["n_checked"]: mech["oracle_mismatch"] += 1
oracle10 = sum(1 for r in inc if r["census"]["oracle_check"]["n_checked"] == 10)
print(f"mechanism partition over 1,067: {mech} (expect box_exceeds 1067, others 0); oracle n_checked==10 on {oracle10}")

# BAR-COST baseline B
B = F(0)
for r in inc:
    B += F(str(r["census"]["build_seconds"])) + F(str(r["census"]["census_seconds"]))
print(f"BAR-COST B = {float(B):.3f} s (expect 94.197); 54.0/B = {float(F(5400,100)/B):.4f} (expect 0.573); 3B = {float(3*B):.1f} (expect 282.6)")

# flat-rich helpers
def flat_rich(r):
    return bool(r["census"]["flat_rich"])

fr_complete = [r for r in clean if complete(r) and flat_rich(r)]
fr_all = [r for r in clean if flat_rich(r)]
print(f"flat-rich: complete {len(fr_complete)} (3,737); all clean built {len(fr_all)} (3,902)")
u = F(len(fr_all), len(clean)); print(f"universe extended = {len(fr_all)}/{len(clean)} = {float(u):.5f} (0.44235); "
      f"complete-only = {len(fr_complete)}/7754 = {float(F(len(fr_complete),7754)):.5f} (0.48194)")

# LL stratum: from atlas join. Need the LL class definition — λ114's L1 field?
# Check available fields on a sample atlas row:
sample = atlas[1]
print("atlas row fields:", {k: sample[k] for k in list(sample.keys())[:12]})

# LL stratum cells (clean ∧ L1=='LL'), fully-live (LL ∧ n_dead==0 ∧ n_const_rows==0)
def arow(r): return atlas[r["net"]]
ll = [r for r in clean if arow(r)["L1"] == "LL"]
fl = [r for r in ll if arow(r)["n_dead"] == 0 and arow(r)["n_const_rows"] == 0]
ll_c = [r for r in ll if complete(r)]
fl_c = [r for r in fl if complete(r)]
print(f"LL stratum: {len(ll)} (8,216); fully-live: {len(fl)} (4,943)")
print(f"LL flat-rich: {sum(1 for r in ll if flat_rich(r))}/8,216 = {float(F(sum(1 for r in ll if flat_rich(r)),len(ll))):.5f} (0.47493); "
      f"complete-only {sum(1 for r in ll_c if flat_rich(r))}/7,396 = {float(F(sum(1 for r in ll_c if flat_rich(r)),7396)):.5f} (0.50527)")
print(f"fully-live flat-rich: {sum(1 for r in fl if flat_rich(r))}/4,943 = {float(F(sum(1 for r in fl if flat_rich(r)),len(fl))):.5f} (0.56747); "
      f"complete-only {sum(1 for r in fl_c if flat_rich(r))}/4,644 = {float(F(sum(1 for r in fl_c if flat_rich(r)),4644)):.5f} (0.58872)")
print(f"complete counts: LL-complete {len(ll_c)} (7,396); fully-live-complete {len(fl_c)} (4,644)")

# the 165 rescued flat-rich: all-LL? all k=3 flats?
rescued_fr = [r for r in inc if flat_rich(r)]
nonll = [r for r in rescued_fr if arow(r)["L1"] != "LL"]
print(f"rescued (incomplete) flat-rich: {len(rescued_fr)} (165); non-LL among them: {len(nonll)} (expect 0)")
# every flat-rich clean net is LL (the H019 structural datum on the extended cohort)
nonll_all = [r for r in clean if flat_rich(r) and arow(r)["L1"] != "LL"]
print(f"flat-rich clean built nets that are NOT LL: {len(nonll_all)} (expect 0)")
# enrichment
print(f"enrichment: 1/0.48194 = {float(1/F(len(fr_complete),7754)):.4f} (2.07); 1/0.44235 = {float(1/F(len(fr_all),len(clean))):.4f} (2.26)")

print()
print("="*70)
print("B. λ126 bar counts from results-l126.json per-net records (own code)")
print("="*70)
d = json.load(open(R + "/audits/lambda126-canon-eval/results-l126.json"))
lcg = d["legs"]["lcg"]; trained = d["legs"]["trained"]
lcg_lose = [k for k,v in lcg.items() if F(str(v["ops_sc1"])) > F(str(v["ops_d"]))]
lcg_upset = [k for k,v in lcg.items() if F(str(v["ops_sc1"])) < F(str(v["ops_d"]))]
lcg_tie = [k for k,v in lcg.items() if F(str(v["ops_sc1"])) == F(str(v["ops_d"]))]
print(f"LCG: lose {len(lcg_lose)}/28 (26); upset {len(lcg_upset)}/28 (2): {sorted(lcg_upset)}; ties {len(lcg_tie)} (0)")
for k in sorted(lcg_upset):
    print(f"  {k}: ops_SC1 {lcg[k]['ops_sc1']} < ops_D {lcg[k]['ops_d']}, supp {lcg[k]['supp']} (claim rand11 22<24 supp 3; rand14 23<24 supp 2)")
supp_lcg = sorted(F(str(v["supp"])) for v in lcg.values())
print(f"LCG supp median {supp_lcg[len(supp_lcg)//2] if len(supp_lcg)%2 else (supp_lcg[13]+supp_lcg[14])/2} (6.0); "
      f"ops_SC1 median {sorted(F(str(v['ops_sc1'])) for v in lcg.values())[14]} (47)")
tr_win = [k for k,v in trained.items() if F(str(v["ops_sc1"])) < F(str(v["ops_d"]))]
tr_strictlose = [k for k,v in trained.items() if F(str(v["ops_sc1"])) > F(str(v["ops_d"]))]
tr_tie = [k for k,v in trained.items() if F(str(v["ops_sc1"])) == F(str(v["ops_d"]))]
print(f"trained: win {len(tr_win)}/36 (11); strict lose {len(tr_strictlose)} (23); ties {len(tr_tie)} (2): {sorted(tr_tie)}")
for k in sorted(tr_tie):
    print(f"  {k}: {trained[k]['ops_sc1']}=={trained[k]['ops_d']} (claim xor4-a1-s1 33==33, fold-a0-s1 31==31)")
tr_lose_ge = len(tr_strictlose) + len(tr_tie)
print(f"trained lose (>=) {tr_lose_ge}/36 (25); DEADWIN falsified at {len(tr_win)} < 12; DEADLOSE falsified at {tr_lose_ge} < 30")
wsupp = sorted((F(str(trained[k]["supp"])), k) for k in tr_win)
print(f"trained wins by supp: {[(str(s), k) for s,k in wsupp]} (claim 0x8, 2x2, 6x1)")
dead_ok = all(int(trained[k]["n_dead_units"]) >= 2 for k in tr_win)
alldead8 = sum(1 for k in tr_win if F(str(trained[k]["supp"])) == 0)
print(f"all 11 wins have >=2 dead units: {dead_ok}; supp=0 among wins: {alldead8} (8); "
      f"ops_SC1 on those: {sorted(set(str(trained[k]['ops_sc1']) for k in tr_win if F(str(trained[k]['supp']))==0))} (4)")
fl62 = [k for k,v in trained.items() if F(str(v["ops_sc1_sens"])) < F(str(v["ops_d"]))]
lcg_sens = [k for k,v in lcg.items() if F(str(v["ops_sc1_sens"])) < F(str(v["ops_d"]))]
print(f"sensitivity column: LCG {len(lcg_sens)}/28 (5); trained {len(fl62)}/36 (15)")
mism = sum(int(v["g1_mismatches"]) for v in list(lcg.values()) + list(trained.values()))
g1n = sum(int(v["n_query"]) for v in list(lcg.values()) + list(trained.values()))
f2 = sum(int(v["f2_sc1"]) for v in list(lcg.values())+list(trained.values())) + \
     sum(int(v["f2_d"]) for v in list(lcg.values())+list(trained.values()))
print(f"G1 mismatches sum (per-net query sets): {mism} (0); F2 disagreements sum: {f2} (0)")

print()
print("="*70)
print("C. λ127 aggregates + own ANOVA R² from census-records-cells.jsonl (own code)")
print("="*70)
rows = [json.loads(l) for l in open(R + "/audits/lambda127-cell-census/census-records-cells.jsonl")]
den = [r for r in rows if not r["flagged"]]
print(f"denominator {len(den)} (8,821)")
cgeo = [r["c_geo"] for r in den]; ncell = [r["n_cells"] for r in den]
print(f"c_geo min {min(cgeo)} max {max(cgeo)} (1/27); mean {sum(cgeo)}/{len(den)} = {float(F(sum(cgeo),len(den))):.4f} (53550/8821 ≈ 6.0707)")
print(f"c_geo >= 6: {sum(1 for c in cgeo if c >= 6)}/8,821 (4,164); n_cells >= 6: {sum(1 for c in ncell if c >= 6)}/8,821 (4,736)")
# own ANOVA R² on the λ114 T coding, raw-sum identity
groups = {}
for r in den:
    groups.setdefault(atlas[r["net"]]["T"], []).append(r["c_geo"])
S = sum(cgeo); N = len(den)
SSb = sum(F(sum(g))**2 / len(g) for g in groups.values())
SSt = F(S)**2 / N
SStot = sum(F(c)**2 for c in cgeo) - SSt
R2 = (SSb - SSt) / SStot
print(f"my R²(T) = {float(R2):.6f} (claim ≈ 0.441579); exact match to the lane fraction: "
      f"{R2 == F(2146013060871195648930966507703063013, 4859862958106398896573140177057106720)}")
print(f"#T-types in denominator: {len(groups)} (24)")
# gap join
gapneg = sum(1 for r in den if r["c_geo"] - r["n_cells"] < 0)
gapzero = sum(1 for r in den if r["c_geo"] - r["n_cells"] == 0)
print(f"gap join: negative {gapneg} (3,605); zero {gapzero} (2,067)")
print()
print("L129 RECOUNT COMPLETE")
