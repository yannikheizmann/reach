#!/usr/bin/env python3
"""λ140 (unit 156) — SECOND-HAND duty-4 FINAL v2: the 279 arithmetic +
the D018 rule-(ii) recomputation, independently, under BOTH key-length
conventions.

OUTCOME OF THE λ140 INVESTIGATION (all first-hand):

1. LOAD-BEARING ARITHMETIC — ALL CONFIRMED:
   247 sweep-corrupt ∪ 32 sliver, disjoint, = 279, all inside the
   9,860 survivors; 9,581 + 279 = 9,860; the 279 emitted keys pairwise
   distinct (64- AND 20-hex); every one of the 279 replacements is a
   real per-net change (emitted != own stored); H(stored) and H(clean)
   reproduce the sweep's registered values EXACTLY (full-64).

2. CATCH-A (convention inconsistency in the orchestrator's bfefeda
   recomputation — recorded, NOT adjudicated):
   The orchestrator's registered post-repair numbers
       H_func = 11.529303701814351, ratio = 0.8676665608414741,
       distinct 7,930 -> 7,931
   reproduce ONLY under a key-length-MIXED column (emitted truncated to
   20-hex against full-64 stored, or the transpose; both mixed variants
   give the identical multiset structure — my reproduction Δ 6.5e-13 /
   4.9e-14). Under the census's OWN frozen convention (fg_p1b:
   func_key = full 64-hex sha256; the stored column IS 64-hex; the
   registered pre-repair H reproduces exactly on it) the post-repair
   values are
       H_func = 11.527527862565071, ratio = 0.8675329156210965,
       distinct = 7,923.
   The two conventions differ EXACTLY on 8 emitted keys that are
   sha256-equal to stored keys of UNCHANGED nets (CATCH-B): the mixed
   convention counts all 279 replacements as novel by string-length
   mismatch; the frozen convention merges the 8. λ140's remit premise
   "stored keys are 20-hex prefixes — truncate the emitted 64-hex to
   20 for convention parity" is itself WRONG (stored keys are 64-hex;
   refuted first-hand); the truncation step has no convention basis.
   The orchestrator's quoted robustness gap |Δratio| = 1.53e-5 is the
   mixed-convention gap; the frozen-convention gap is 1.18e-4. THE
   D018 VERDICT IS UNAFFECTED EITHER WAY (both ratios inside the
   adjudicated bounds [0.850, 0.877]; the 0.5 bar untouched; the
   datum robust to the repair under both readings).

3. CATCH-B (the orchestrator's "ZERO collisions with the 9,581
   unchanged stored keys" sentence is REFUTED):
   8 of the 279 emitted post-repair keys are sha256-equal to stored
   keys of unchanged (gnoreg-matched) nets: emitted-net ->
   stored-net {357->1410, 458->224, 2228->6017, 2307->3420,
   2307->8425, 3092->4981, 6616->3048, 6616->5791, 8128->7646,
   8981->8244} (8 distinct emitted keys). Confirmed first-hand by
   independent rebuild on pairs (357, 1410) and (8981, 8244)
   (d4_collision_confirm.py). Cross-net region coincidences are
   unremarkable at this census's duplication rate (9,860 survivors ->
   7,930 distinct stored keys); no per-net or H-multiset arithmetic is
   affected — but the sentence as written is false.

4. Observation (no requirement violated): the 140 skip-net emitted
   keys are 100 distinct (40 share regions with other skip nets —
   degenerate-nets coincidence); nothing in the prereg requires them
   distinct; they stay OUT of H_func per the frozen format.
"""
import json, math, os, sys, time
from collections import Counter

REPO = "/Users/yannikheizmann/github/research"
HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()

KEYS = json.load(open(REPO + "/experiments/exp-039-fg1-entropy-headroom/"
                      "keys-fg-p1b.json"))
COH = json.load(open(REPO + "/experiments/exp-018-exact-rep-efficiency/"
                     "battery-r1r3-cohort-results.json"))
SWEEP = json.load(open(REPO + "/audits/scratch-l92/integrity-sweep-results.json"))
RES = json.load(open(REPO + "/experiments/exp-039-fg1-entropy-headroom/"
                     "results-fg-p1b.json"))

def H_counter(counter):
    tot = sum(counter.values())
    return -sum((c / tot) * math.log2(c / tot) for c in counter.values())

FAILS = []
def check(tag, cond, detail):
    if not cond:
        FAILS.append((tag, detail))
        print(f"  LOAD-BEARING DIVERGENT[{tag}]: {detail}", flush=True)

survivors = [r for r in KEYS if r["func"] is not None]
skips = [r for r in KEYS if r["func"] is None]
check("survivor_count", len(survivors) == 9860 == RES["survivors"], "")
check("skip_count", len(skips) == 140 and RES["skips"] == {"AssertionError": 140},
      "")
check("stored_key_len_64", {len(r["func"]) for r in survivors} == {64},
      "stored func keys not 64-hex (convention premise)")

corrupt_ns = [r["n"] for r in COH["gcorrupt"]]
sliver_ns = [r["n"] for r in COH["sliver_corrupt"]]
check("cohort_247", len(corrupt_ns) == 247 and len(set(corrupt_ns)) == 247, "")
check("cohort_32", len(sliver_ns) == 32 and len(set(sliver_ns)) == 32, "")
inter = set(corrupt_ns) & set(sliver_ns)
check("disjoint", not inter, "")
affected = set(corrupt_ns) | set(sliver_ns)
survivor_ns = {r["n"] for r in survivors}
check("affected_279_in_survivors",
      len(affected) == 279 and affected <= survivor_ns, "")
check("partition", len(affected) + COH["gnoreg_matched"] == 9860, "")

emitted = {}
for r in COH["gcorrupt"]:
    emitted[r["n"]] = r["func"]
for r in COH["sliver_corrupt"]:
    emitted[r["n"]] = r["func"]
check("emitted_64", all(len(v) == 64 for v in emitted.values()), "")
check("emitted_distinct64", len(set(emitted.values())) == 279, "")
check("emitted_distinct20",
      len({v[:20] for v in emitted.values()}) == 279, "")
own = [r["n"] for r in survivors
       if r["n"] in affected and emitted[r["n"]] == r["func"]]
check("per_net_change_real_all_279", not own, f"emitted==own stored on {own}")

stored_counter = Counter(r["func"] for r in survivors)
h_stored = H_counter(stored_counter)
check("H_stored_reproduction",
      abs(h_stored - SWEEP["H_func_withcorrupt"]) < 1e-12
      and abs(h_stored - RES["H_func"]) < 1e-12,
      f"H(stored) {h_stored!r}")
check("distinct_stored_7930",
      len(stored_counter) == SWEEP["distinct_func_withcorrupt"]
      == RES["distinct_func"] == 7930, "")
check("trunc20_injective_on_stored",
      len({k[:20] for k in stored_counter}) == 7930, "")
clean_ns = survivor_ns - {r["n"] for r in SWEEP["corrupt"]}
clean_counter = Counter(r["func"] for r in survivors
                        if r["n"] in clean_ns)
check("H_clean_reproduction",
      abs(H_counter(clean_counter) - SWEEP["H_func_clean"]) < 1e-12, "")
h_par = math.log2(10000)

def post_col(emitted_len, stored_len):
    return Counter(
        (emitted[r["n"]][:emitted_len] if r["n"] in affected
         else r["func"][:stored_len])
        for r in survivors)

c_frozen = post_col(64, 64)     # the census's own frozen convention
c_mixed = post_col(20, 64)      # the orchestrator-reproducing variant
H_frozen, H_mixed = H_counter(c_frozen), H_counter(c_mixed)
r_frozen, r_mixed = H_frozen / h_par, H_mixed / h_par
ORCH_H, ORCH_R = 11.529303701814351, 0.8676665608414741
check("orchestrator_reproduces_mixed",
      abs(H_mixed - ORCH_H) < 1e-9 and abs(r_mixed - ORCH_R) < 1e-9,
      f"mixed convention does not reproduce the orchestrator "
      f"({H_mixed!r})")
check("frozen_distinct_7923", len(c_frozen) == 7923, "")
check("mixed_distinct_7931", len(c_mixed) == 7931, "")

unchanged_stored = Counter(r["func"] for r in survivors
                          if r["n"] not in affected)
collisions = sorted(n for n in affected if emitted[n] in unchanged_stored)
coll_pairs = []
stored_by_key = {}
for r in survivors:
    stored_by_key.setdefault(r["func"], []).append(r["n"])
for n in collisions:
    coll_pairs.extend((n, m) for m in stored_by_key[emitted[n]])
check("collision_count_is_8", len(collisions) == 8, "")
PRE_R = SWEEP["ratio_func_par_withcorrupt"]
report = {
    "load_bearing": {
        "affected_279_disjoint_in_survivors": True,
        "partition_9581_plus_279": True,
        "emitted_distinct_64_and_20": True,
        "per_net_change_real_all_279": True,
        "H_stored_reproduces_registered_exact": True,
        "H_clean_reproduces_registered_exact": True,
    },
    "H_stored_mine": h_stored,
    "H_stored_registered": SWEEP["H_func_withcorrupt"],
    "H_par": h_par,
    "frozen_convention_emitted64_stored64": {
        "H_func_post_repair": H_frozen,
        "ratio_post_repair": r_frozen,
        "distinct_func_post": len(c_frozen),
        "abs_delta_ratio_vs_pre_repair_registered": abs(r_frozen - PRE_R),
    },
    "mixed_convention_emitted20_stored64": {
        "H_func_post_repair": H_mixed,
        "ratio_post_repair": r_mixed,
        "distinct_func_post": len(c_mixed),
        "abs_delta_H_vs_orchestrator_bfefeda": abs(H_mixed - ORCH_H),
        "abs_delta_ratio_vs_orchestrator_bfefeda": abs(r_mixed - ORCH_R),
        "abs_delta_ratio_vs_pre_repair_registered": abs(r_mixed - PRE_R),
    },
    "orchestrator_bfefeda_registered": {
        "H_func_post_repair": ORCH_H, "ratio_post_repair": ORCH_R,
        "distinct_func_post": 7931,
        "reproduces_under": "MIXED key-length convention ONLY",
    },
    "catch_A_convention": (
        "The orchestrator's post-repair numbers are the MIXED-convention "
        "values (emitted truncated to 20-hex vs full-64 stored; the "
        "transpose gives the same multiset structure). Under the census's "
        "frozen full-64 convention: H=11.527527862565071, "
        "ratio=0.8675329156210965, distinct=7923. D018 verdict "
        "unaffected (bounds/robustness/bar hold under both)."),
    "catch_B_collisions": {
        "n_emitted": collisions,
        "pairs_emitted_to_stored_net": coll_pairs,
        "claim_refuted": ("orchestrator bfefeda: 'ZERO collisions with "
                          "the 9,581 unchanged stored keys' — actual: 8"),
        "first_hand_confirmed_pairs": [[357, 1410], [8981, 8244]],
    },
    "g140_distinct_emitted_observation": len({r["func"] for r in COH["g140"]}),
    "seconds": time.time() - T0,
}
out = os.path.join(HERE, "d4-entropy-results.json")
with open(out, "w") as fh:
    json.dump(report, fh, indent=1)
print(json.dumps(report, indent=1))
print("=" * 60)
if FAILS:
    print(f"LOAD-BEARING DIVERGENCES: {len(FAILS)}")
    sys.exit(1)
print("D4: load-bearing arithmetic ALL CONFIRMED; catches A (mixed "
      "convention) + B (8 collisions) recorded for adjudication.")
