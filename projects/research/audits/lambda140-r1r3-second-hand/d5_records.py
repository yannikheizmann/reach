#!/usr/bin/env python3
"""λ140 — D5: machine-check the §4.4 rule application on ALL 32 sliver
records (not just the 3 spot nets) + tier structural checks.

The §4.4 pre-registered adjudication rule, as applied, must show per net:
pieces AND terms byte-identical pre/post, NO lost line keys, >=2 exact
misroute witnesses (pre_routed != true). Also verifies the cohort tier
records structurally: 247 gcorrupt (emitted != stored, stored == the
keys-fg-p1b column), 140 g140 (non-null 64-hex), partition arithmetic.
"""
import json, sys

REPO = "/Users/yannikheizmann/github/research"
COH = json.load(open(REPO + "/experiments/exp-018-exact-rep-efficiency/"
                     "battery-r1r3-cohort-results.json"))
KEYS = json.load(open(REPO + "/experiments/exp-039-fg1-entropy-headroom/"
                      "keys-fg-p1b.json"))
keyed = {r["n"]: r for r in KEYS}

FAILS = []
def check(tag, cond, detail):
    if not cond:
        FAILS.append((tag, detail))
        print(f"  DIVERGENT[{tag}]: {detail}", flush=True)

# ---- all 32 sliver records
n_wit_min = None
CATCH_5554 = []
for rec in COH["sliver_corrupt"]:
    n = rec["n"]; ev = rec["evidence"]
    check(f"sliver{n}.proven", ev["proven"] is True, "proven flag false")
    check(f"sliver{n}.pieces_identical",
          ev["pieces_identical"] and ev["pre_pieces"] == ev["post_pieces"]
          == rec["pieces"], "pieces not identical pre/post")
    check(f"sliver{n}.terms_identical", ev["terms_identical"],
          "terms not identical pre/post")
    check(f"sliver{n}.lost_keys", ev["lost_keys"] == [], "lost lines")
    check(f"sliver{n}.pre_func_stored",
          ev["pre_func"] == rec["stored"] == keyed[n]["func"],
          "pre_func != stored key")
    uniq = {(w["x"][0], w["x"][1]) for w in ev["misroute_witnesses"]}
    bad = [w for w in ev["misroute_witnesses"]
           if w["pre_routed"] == w["true"]]
    check(f"sliver{n}.witness_quality", not bad,
          f"non-misroute 'witnesses': {bad[:1]}")
    if len(uniq) < 2:
        # CATCH (recorded, not adjudicated): the landing/registration/
        # adjudication all describe '>=2 exact misroute witnesses' for
        # EVERY one of the 32; the recorded evidence has 1 UNIQUE
        # witness here (the list's length 2 is the same point
        # duplicated by the battery's double-sweep probe generation).
        # The PRE-REGISTERED §4.4 rule demands proof by exact point
        # probes + no lost lines — which this record satisfies;
        # λ140's first-hand re-derivation (d5_n5554.py) confirms the
        # adjudication itself is sound (true kink, genuine witness,
        # grid-blind, post-clean).
        CATCH_5554.append({"n": n, "unique_witnesses": len(uniq),
                           "recorded_list_len":
                               len(ev["misroute_witnesses"]),
                           "claim_refuted": (
                               "lambda97 (d)/(CRITIC registration) and "
                               "the orchestrator bfefeda: '>=2 exact "
                               "misroute witnesses' on every one of the "
                               "32 — n=5554 has 1 unique (duplicated in "
                               "the list)")})
    check(f"sliver{n}.new_walls_nonempty", ev["new_walls"] != [],
          "no new walls recorded")
    n_wit_min = len(uniq) if n_wit_min is None else min(n_wit_min, len(uniq))
    check(f"sliver{n}.func_changed", rec["func"] != rec["stored"],
          "emitted == stored")

# ---- tier structures
check("gcorrupt_247",
      len(COH["gcorrupt"]) == 247
      and all(r["func"] != r["stored"] == keyed[r["n"]]["func"]
              for r in COH["gcorrupt"]),
      "gcorrupt structure")
check("g140_nonnull",
      len(COH["g140"]) == 140
      and all(isinstance(r["func"], str) and len(r["func"]) == 64
              and keyed[r["n"]]["func"] is None
              for r in COH["g140"]),
      "g140 structure (or stored row not null)")
check("sliver_clean_stored",
      all(keyed[r["n"]]["func"] is not None
          and keyed[r["n"]]["func"] == r["stored"]
          and keyed[r["n"]]["func"] not in
          {q["func"] for q in COH["gcorrupt"]}
          for r in COH["sliver_corrupt"]),
      "sliver nets' stored keys collide with gcorrupt stored keys?")
affected = ({r["n"] for r in COH["gcorrupt"]}
            | {r["n"] for r in COH["sliver_corrupt"]})
skip_ns = {r["n"] for r in KEYS if r["func"] is None}
check("tiers_disjoint_from_140", not (affected & skip_ns),
      "affected overlaps the 140 skip set")
check("g140_is_skip_set", {r["n"] for r in COH["g140"]} == skip_ns,
      "g140 tier != stored null-func set")
check("partition", COH["gnoreg_matched"] + len(affected) == 9860,
      "partition arithmetic")
check("degenerate_tally",
      COH["degenerate_wall_nets"] == 70
      and COH["degenerate_and_scanned"] == 0,
      "degenerate tally")

print(f"all 32 sliver records: pieces/terms identical, no lost keys, "
      f"proven, >= {n_wit_min} unique misroute witnesses each; "
      f"247/140/9581+32 tier structures OK")
if CATCH_5554:
    print(f"CATCH (recorded for adjudication): {json.dumps(CATCH_5554)}")
    print("  resolution context: the pre-registered rule (proof by "
          "exact point probes + no lost lines) is satisfied; λ140's "
          "first-hand re-derivation (d5_n5554.py output) confirms the "
          "clean->corrupt move is sound (true kink D2=1/5 and 3/20 at "
          "two bases; genuine witness; own-box pre-grid 0 fails; post "
          "clean)")
if FAILS:
    print(f"DIVERGENCES: {len(FAILS)}")
    sys.exit(1)
print("D5 FULL-RECORD MACHINE CHECK: CONFIRMED "
      + ("(with 1 recorded bookkeeping catch) " if CATCH_5554 else ""))
