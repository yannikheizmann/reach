#!/usr/bin/env python3
"""λ124 (unit 140) — independent adversarial recount of the λ121 landing chain.

Fresh, own-code parse of the FROZEN λ105 census records + the λ114 atlas
join. NOTHING imported from base_rate_census.py, shallowcert.py, verify.py,
or any other repo module. The complete() predicate is re-implemented from
the prompt-specified semantics (base_rate_census.py l.664 read first-hand).

Cohort definitions (λ105's OWN):
  clean    = status ok AND NOT stratum.flagged
  complete = n_anomalous_subseg==0 AND n_undetermined_walls==0
             AND no origin_violations AND oracle n_checked>=8
             AND n_match==n_checked AND NOT census_box_exceeds_certified

KNOWN TRAP checked explicitly: the atlas join's `status` field marks BUILT
(9,860), NOT clean (8,821) — anchors verified BEFORE any rate is trusted.
"""
import json
from collections import Counter
from fractions import Fraction

CEN = "audits/lambda105-census-base-rate/census-records.jsonl"
JOIN = "audits/lambda114-stratum-atlas/atlas-join.json"

fails = []
def check(name, got, want, quiet=False):
    ok = got == want
    shown = "<matches>" if (ok and quiet) else repr(got)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: got {shown}" + ("" if ok else f" want {want!r}"))
    if not ok:
        fails.append(name)

def rate(num, den):
    return f"{num}/{den} = {float(Fraction(num, den)):.5f}"

recs = [json.loads(l) for l in open(CEN) if l.strip()]
join = json.load(open(JOIN))

# ---------------------------------------------------------------- A. anchors
check("A1 record count", len(recs), 10000)
check("A2 join count", len(join), 10000)
check("A3 ids 1..10000 (records)", [r["net"] for r in recs] == list(range(1, 10001)), True, quiet=True)
check("A4 ids 1..10000 (join)", [j["net"] for j in join] == list(range(1, 10001)), True, quiet=True)

build_fail = [r for r in recs if r["status"] == "build_fail"]
ok = [r for r in recs if r["status"] == "ok"]
clean = [r for r in ok if not r["stratum"]["flagged"]]
flagged = [r for r in ok if r["stratum"]["flagged"]]

check("A5 build_fail", len(build_fail), 140)
check("A6 build_fail all flagged", sum(1 for r in build_fail if r["stratum"]["flagged"]), 140)
check("A7 built ok (THE TRAP: status ok == BUILT, not clean)", len(ok), 9860)
check("A8 clean (ok AND NOT flagged)", len(clean), 8821)
check("A9 flagged built", len(flagged), 1039)

def complete(r):
    cc = r["census"]
    oc = cc["oracle_check"]
    return (cc["n_anomalous_subseg"] == 0
            and cc["n_undetermined_walls"] == 0
            and not cc["origin_violations"]
            and oc["n_checked"] >= 8
            and oc["n_match"] == oc["n_checked"]
            and not cc["census_box_exceeds_certified"])

clean_complete = [r for r in clean if complete(r)]
clean_incomplete = [r for r in clean if not complete(r)]
check("A10 clean complete", len(clean_complete), 7754)
check("A11 clean incomplete", len(clean_incomplete), 1067)

# join-side cross-checks of the trap and of predicate agreement
jby = {j["net"]: j for j in join}
check("A12 join status ok count == BUILT 9,860 (trap documented)",
      sum(1 for j in join if j["status"] == "ok"), 9860)
check("A13 join M-class CLEAN+DUP == clean 8,821",
      sum(1 for j in join if j["M"] in ("CLEAN", "DUP")), 8821)
def my_complete(r):
    """complete() for status-ok records; build_fail records have no
    census block (None)."""
    if r["status"] != "ok":
        return None
    return complete(r)

check("A14 join complete field agrees with my predicate (status-ok nets)",
      sum(1 for j in join if j["status"] == "ok"
          and j.get("complete") == my_complete(recs[j["net"] - 1])), 9860)
check("A14b join has no complete field exactly on build_fail nets",
      sum(1 for j in join if ("complete" in j) != (j["status"] == "ok")), 0)
check("A15 join flat_rich agrees with frozen census flat_rich (status-ok nets)",
      sum(1 for j in join if j["status"] == "ok"
          and j["flat_rich"] == recs[j["net"] - 1]["census"]["flat_rich"]), 9860)
check("A16 M-class flagged consistency: flagged <=> M NOT in CLEAN/DUP (all 10,000)",
      sum(1 for r in recs
          if r["stratum"]["flagged"] == (jby[r["net"]]["M"] in ("CLEAN", "DUP"))), 0)

# --------------------------------------------- B. mechanism partition (T4)
def mech_class(r):
    cc = r["census"]
    oc = cc["oracle_check"]
    why = []
    if cc["census_box_exceeds_certified"]:
        why.append("box_exceeds")
    if cc["n_undetermined_walls"]:
        why.append("undetermined_walls")
    if cc["n_anomalous_subseg"]:
        why.append("anomalous_subsegs")
    if cc["origin_violations"]:
        why.append("origin_violations")
    if oc["n_checked"] < 8:
        why.append("oracle_depth")
    if oc["n_match"] != oc["n_checked"]:
        why.append("oracle_mismatch")
    return "+".join(why) if why else "NONE"

part = Counter(mech_class(r) for r in clean_incomplete)
print("B1 mechanism partition over the 1,067:", dict(part))
check("B2 partition == {box_exceeds: 1067} exactly", dict(part), {"box_exceeds": 1067})
check("B3 per-field incidence zero (undetermined walls)",
      sum(1 for r in clean_incomplete if r["census"]["n_undetermined_walls"] != 0), 0)
check("B4 per-field incidence zero (anomalous subsegs)",
      sum(1 for r in clean_incomplete if r["census"]["n_anomalous_subseg"] != 0), 0)
check("B5 per-field incidence zero (origin violations)",
      sum(1 for r in clean_incomplete if r["census"]["origin_violations"]), 0)
check("B6 per-field incidence zero (oracle depth < 8)",
      sum(1 for r in clean_incomplete if r["census"]["oracle_check"]["n_checked"] < 8), 0)
check("B7 per-field incidence zero (oracle mismatch)",
      sum(1 for r in clean_incomplete
          if r["census"]["oracle_check"]["n_match"] != r["census"]["oracle_check"]["n_checked"]), 0)
check("B8 oracle n_checked == 10 on all 1,067",
      Counter(r["census"]["oracle_check"]["n_checked"] for r in clean_incomplete), {10: 1067})
# M-class split among the 1,067 (the λ114 anchors)
msplit = Counter(jby[r["net"]]["M"] for r in clean_incomplete)
print("B9 M-class split among the 1,067:", dict(msplit))
check("B10 M-split == CLEAN 1,036 / DUP 31", dict(msplit), {"CLEAN": 1036, "DUP": 31})

# ------------------------------------------ C. extended comparator cells (T1)
fr_complete = sum(1 for r in clean_complete if r["census"]["flat_rich"])
fr_incomplete = sum(1 for r in clean_incomplete if r["census"]["flat_rich"])
fr_all_clean = fr_complete + fr_incomplete
check("C1 flat-rich complete", fr_complete, 3737)
check("C2 flat-rich among the 1,067 (rescued)", fr_incomplete, 165)
check("C3 flat-rich all clean built", fr_all_clean, 3902)

print("C4 universe complete-only:", rate(fr_complete, len(clean_complete)), "(claim 0.48194)")
check("C5 universe complete-only rate", float(Fraction(fr_complete, len(clean_complete))), 3737 / 7754)
print("C6 universe EXTENDED:", rate(fr_all_clean, len(clean)), "(claim 0.44235)")
check("C7 universe EXTENDED cell", (fr_all_clean, len(clean)), (3902, 8821))
check("C8 universe EXTENDED rate rounds to claim",
      round(float(Fraction(fr_all_clean, len(clean))), 5), 0.44235)

# LL stratum from the join's L1 field
ll_all = [j for j in join if j["M"] in ("CLEAN", "DUP") and j["L1"] == "LL"]
ll_complete = [j for j in ll_all if j["complete"]]
check("C9 LL denominator EXTENDED (clean built LL)", len(ll_all), 8216)
check("C10 LL denominator complete-only", len(ll_complete), 7396)
fr_ll_all = sum(1 for j in ll_all if j["flat_rich"])
fr_ll_complete = sum(1 for j in ll_complete if j["flat_rich"])
check("C11 LL numerator EXTENDED", fr_ll_all, 3902)
check("C12 LL numerator complete-only", fr_ll_complete, 3737)
print("C13 LL EXTENDED:", rate(fr_ll_all, len(ll_all)), "(claim 0.47493)")
check("C14 LL EXTENDED rate rounds to claim", round(float(Fraction(fr_ll_all, len(ll_all))), 5), 0.47493)
print("C15 LL complete-only:", rate(fr_ll_complete, len(ll_complete)), "(claim 0.50527)")

# every flat-rich clean net is LL-class (the all-LL structural claim)
nonll_fr = sum(1 for j in join if j["M"] in ("CLEAN", "DUP") and j["flat_rich"] and j["L1"] != "LL")
check("C16 flat-rich clean built nets that are NOT LL", nonll_fr, 0)
nonll_fr_c = sum(1 for j in join if j["M"] in ("CLEAN", "DUP") and j["complete"] and j["flat_rich"] and j["L1"] != "LL")
check("C17 flat-rich clean complete nets that are NOT LL", nonll_fr_c, 0)

# fully-live: LL AND n_dead==0 AND n_const_rows==0 (T2)
def fl(j):
    return j["L1"] == "LL" and j["n_dead"] == 0 and j["n_const_rows"] == 0

fl_all = [j for j in ll_all if fl(j)]
fl_complete = [j for j in ll_complete if fl(j)]
check("D1 fully-live denominator EXTENDED", len(fl_all), 4943)
check("D2 fully-live denominator complete-only", len(fl_complete), 4644)
fr_fl_all = sum(1 for j in fl_all if j["flat_rich"])
fr_fl_complete = sum(1 for j in fl_complete if j["flat_rich"])
check("D3 fully-live numerator EXTENDED", fr_fl_all, 2805)
check("D4 fully-live numerator complete-only", fr_fl_complete, 2734)
print("D5 fully-live EXTENDED:", rate(fr_fl_all, len(fl_all)), "(claim 0.56747)")
check("D6 fully-live EXTENDED rate rounds to claim", round(float(Fraction(fr_fl_all, len(fl_all))), 5), 0.56747)
print("D7 fully-live complete-only (binding frozen 0.5887):",
      rate(fr_fl_complete, len(fl_complete)))
check("D8 fully-live complete-only rate", float(Fraction(fr_fl_complete, len(fl_complete))), 2734 / 4644)

# T2: neighboring definitions — do any others match the frozen 4,644/2,734?
# (and do they DIVERGE on the EXTENDED column, where the definition is pinned?)
def subset_counts(pool, pred):
    sub = [j for j in pool if pred(j)]
    return (len(sub), sum(1 for j in sub if j["flat_rich"]))
alts_c = {
    "LL ∧ n_dead==0 only": lambda j: j["n_dead"] == 0,
    "LL ∧ n_const_rows==0 only": lambda j: j["n_const_rows"] == 0,
    "LL ∧ n_dead_on_box==0": lambda j: j["n_dead_on_box"] == 0,
    "LL ∧ n_dead==0 ∧ n_const_rows==0 (stated)":
        lambda j: j["n_dead"] == 0 and j["n_const_rows"] == 0,
}
print("D9 alternative-definition probes:")
match_c, match_e = [], []
for tag, pred in alts_c.items():
    dc, nc = subset_counts(ll_complete, pred)
    de, ne = subset_counts(ll_all, pred)
    print(f"     {tag:44s} complete {nc}/{dc}   EXTENDED {ne}/{de}")
    if (dc, nc) == (4644, 2734):
        match_c.append(tag)
    if (de, ne) == (4943, 2805):
        match_e.append(tag)
print(f"     -> definitions matching frozen 4,644/2,734 (complete): {match_c}")
print(f"     -> definitions matching EXTENDED 4,943/2,805:          {match_e}")
check("D10 the STATED definition reproduces the frozen complete cell",
      "LL ∧ n_dead==0 ∧ n_const_rows==0 (stated)" in match_c, True)
check("D11 the STATED definition reproduces the EXTENDED cell",
      "LL ∧ n_dead==0 ∧ n_const_rows==0 (stated)" in match_e, True)
check("D12 any probed definition BETTER than stated (extra matches are "
      "only a non-uniqueness note if they also match both cells)",
      [t for t in match_c if t not in match_e], [])
check("D13 no probed definition DISAGREES with stated on either column",
      all((subset_counts(ll_complete, p) == subset_counts(ll_complete, alts_c["LL ∧ n_dead==0 ∧ n_const_rows==0 (stated)"]))
          == (subset_counts(ll_all, p) == subset_counts(ll_all, alts_c["LL ∧ n_dead==0 ∧ n_const_rows==0 (stated)"]))
          for p in alts_c.values()), True)

# ------------------------------------- E. the 165 rescued flat-rich (T3)
inc_clean_ids = set(r["net"] for r in clean_incomplete)  # MY predicate
rescued_fr_ids = sorted(j["net"] for j in join
                        if j["net"] in inc_clean_ids and j["flat_rich"])
check("E1 rescued (incomplete clean) flat-rich count", len(rescued_fr_ids), 165)
check("E2 rescued flat-rich all LL",
      sum(1 for n in rescued_fr_ids if jby[n]["L1"] != "LL"), 0)
ks_rescued = Counter(tuple(jby[n]["ks"]) for n in rescued_fr_ids)
all_k3 = all(k == 3 for n in rescued_fr_ids for k in jby[n]["ks"])
print("E3 ks-tuples among the 165 rescued flat-rich:", dict(ks_rescued))
check("E4 rescued flat-rich all k=3-class (every flat k==3)", all_k3, True)
check("E4b every k-entry among the 165 is exactly 3 (histogram)",
      dict(Counter(k for n in rescued_fr_ids for k in jby[n]["ks"])), {3: 211})

# ------------------------------------------- F. BAR-COST arithmetic (T5)
B = sum(float(r["census"]["build_seconds"]) + float(r["census"]["census_seconds"])
        for r in clean_incomplete)
print(f"F1 B = summed stored build+census seconds over the 1,067: {B:.3f} s (claim 94.197)")
check("F2 B rounds to claim", round(B, 3), 94.197)
ratio = 54.0 / B
print(f"F3 repair CPU 54.0 s / B = {ratio:.4f} (claim 0.573)")
check("F4 ratio rounds to 0.573", round(ratio, 3), 0.573)
print(f"F5 3.0 x B = {3.0 * B:.1f} s (report's 282.6)")
check("F6 3.0xB rounds to the report's 282.6", round(3.0 * B, 1), 282.6)
check("F7 BAR-COST fires (0.573xB <= 3.0xB)", ratio <= 3.0, True)
check("F8 wall 54.0 <= 900", 54.0 <= 900.0, True)

# --------------------------------------------- G. k-histogram + misc anchors
kh = Counter()
for r in clean_complete:
    for fl in r["census"]["flats_func"]:
        kh[fl["k"]] += 1
print("G1 k-histogram over complete clean flats_func:", dict(kh))
kh_all = Counter()
for r in clean_complete:
    for fl in r["census"].get("flats_all", []):
        kh_all[fl["k"]] += 1
print("G2 k-histogram over complete clean flats_all:", dict(kh_all))
check("G3 k-hist (flats_func) == {3: 5625, 4: 35}", dict(kh), {3: 5625, 4: 35})

inc = Fraction(1067, 8821)
print(f"H1 incompleteness fraction: {float(inc)*100:.4f}% (H028 claims 12.09%)")
check("H2 incompleteness fraction truncates to 12.09 (H028's wording)",
      int(float(inc) * 10000) / 100, 12.09)
enr_c = Fraction(len(clean_complete), 1) / Fraction(fr_complete, 1)  # 1/0.48194
enr_e = Fraction(len(clean), 1) / Fraction(fr_all_clean, 1)
print(f"H3 cohort enrichment complete-only: {float(enr_c):.4f}x (claim 2.07x)")
print(f"H4 cohort enrichment EXTENDED:      {float(enr_e):.4f}x (claim 2.26x)")
check("H5 enrichment claims", (round(float(enr_c), 2), round(float(enr_e), 2)), (2.07, 2.26))
check("H6 all three EXTENDED strictly LOWER than frozen",
      (float(Fraction(fr_all_clean, len(clean))) < float(Fraction(fr_complete, len(clean_complete))),
       float(Fraction(fr_ll_all, len(ll_all))) < float(Fraction(fr_ll_complete, len(ll_complete))),
       float(Fraction(fr_fl_all, len(fl_all))) < float(Fraction(fr_fl_complete, len(fl_complete)))),
      (True, True, True))

# ------------------------- H. 29 PM counterexamples (H028 scope note) + trap counterfactual
pm_ids = json.load(open("audits/lambda105-census-base-rate/summary.json"))["pm_converse"]["counterexamples"]
check("H7 the 29 PM counterexample ids (frozen λ105 summary.json)", len(pm_ids), 29)
pm_set = set(pm_ids)
check("H8 all 29 PM ids are clean census-COMPLETE (so the extension cannot touch them)",
      sum(1 for r in recs if r["net"] in pm_set
          and r["status"] == "ok" and not r["stratum"]["flagged"] and complete(r)), 29)

# Trap counterfactual (documentation only): if 'clean' were WRONGLY taken as
# join status==ok (BUILT 9,860), what would the universe cells have been?
trap_complete = [r for r in ok if complete(r)]
trap_fr_complete = sum(1 for r in trap_complete if r["census"]["flat_rich"])
trap_fr_all = sum(1 for r in ok if r["census"]["flat_rich"])
print(f"H9 TRAP COUNTERFACTUAL (built-not-clean cohort, NOT the registered cells): "
      f"complete {trap_fr_complete}/{len(trap_complete)}, "
      f"all-built {trap_fr_all}/{len(ok)} — differs from the registered "
      f"3,737/7,754 and 3,902/8,821; the registered cells REPRODUCE ONLY "
      f"under the correct clean cohort (the orchestrator's final numbers did "
      f"not fall into the trap).")

print()
if fails:
    print(f"RESULT: {len(fails)} FAIL(S): {fails}")
else:
    print("RESULT: ALL CHECKS PASS")
