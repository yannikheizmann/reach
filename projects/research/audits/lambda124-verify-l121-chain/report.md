# λ124 (unit 140) — FOCUSED ADVERSARIAL VERIFICATION of the λ121 landing chain

Status: PENDING
Date opened: 2026-11-21 (night)
Role: focused second-hand verifier of the λ121 landing chain — the surface
that feeds the exp-042 FINDING-path landing evaluation. The orchestrator
computed the extended comparators itself; this lane's job is to convict them
if they are wrong. Results PROVISIONAL (§28); the orchestrator adjudicates any
catches with first-hand re-verification.

## Constraints acknowledged (binding)

- READ-ONLY on the repo EXCEPT `audits/lambda124-verify-l121-chain/`
  (this directory). No edits to any record, the portfolio, STATE, or the
  λ94 prompt.
- NO heavy compute: seconds-scale recounts only; never launch the repair or
  any minutes-scale run.
- UNTOUCHABLE: `experiments/exp-042-h008-pocket-tilt` (in flight), the λ123
  lane (`audits/lambda123-row-direction/`), and all adjudicated audit
  directories (read freely, write never).
- TARGETED git add only (this directory).
- Commit prefix: "λ124 verify:".

## The verification surface (to be read in full)

1. `audits/lambda121-shallow-cert-repair/report.md` — all layers: the frozen
   skeleton (§4 bars, quoted verbatim in my restatements), D1–D7, and the
   orchestrator adjudication.
2. `hypotheses/H028-certification-extent-repair.md` — every cell of the
   extended-rates table; the scope notes; the §29 debt flag.
3. The H019 dated amendment layer (the three-comparator table's extended
   column) — `hypotheses/H019-flat-expansion-spline-normal-form.md`, the
   layer appended 2026-11-21 night.
4. The λ94 staged prompt's dated note 5c —
   `audits/lambda94-launch-prompt-STAGED.md`.
5. The STATE/PORTFOLIO entries for λ121 (consistency with the underlying
   report).

## Adversarial targets (each to be re-verified FIRST-HAND)

- **T1 — Extended comparator cells (CENTRAL).** Recompute each cell by my
  own code from the frozen census records with λ105's OWN cohort
  definitions: clean = status ok ∧ ¬stratum.flagged; the complete()
  predicate at `base_rate_census.py` l.664; L1/n_dead/n_const_rows from the
  λ114 atlas join. Cells to reproduce:
  - universe 3,902/8,821 = 0.44235
  - LL 3,902/8,216 = 0.47493
  - fully-live 2,805/4,943 = 0.56747
  - complete-only reproductions 3,737/7,754, 3,737/7,396, 2,734/4,644
  - KNOWN TRAP: the atlas join's `status` marks BUILT (9,860), NOT clean
    (8,821). Verify cohort counts against the frozen anchors
    140/9,860/8,821/7,754/1,067 before trusting any rate.
- **T2 — Fully-live definition.** LL ∧ n_dead==0 ∧ n_const_rows==0 must
  reproduce the binding frozen 0.5887 on the complete column (2,734/4,644);
  flag if any other definition matches better.
- **T3 — Flat-rich law on the rescued nets.** The 165 rescued flat-rich
  claimed all-LL (H028's structural note); verify from the join + repaired
  records.
- **T4 — Single-mechanism partition.** Re-derive the mechanism partition on
  the 1,067 from the frozen records' own fields (n_undetermined_walls,
  n_anomalous_subseg, origin_violations, oracle_check,
  census_box_exceeds_certified) — {box_exceeds: 1,067} exactly?
- **T5 — Neutrality/cost claims.** BAR-COST arithmetic (0.573×B vs the
  declared 3.0×B bound; B = 94.197 s) and the sha discipline from the
  artifacts.
- **T6 — Amendment's reading discipline.** Frozen comparators remain the
  preregistered evaluation, extended column strictly ALONGSIDE; hunt
  scope creep or retro-correction framing in the amendment + note 5c
  (the λ118/λ122 lesson).
- **T7 — H028 honesty notes.** The flagged-strata scope-out; the
  k-histogram/29-PM scope statements; the §29 debt flag's correctness.

## Plan

1. Read every layer of the surface in full (files above).
2. Locate the frozen census records + the λ114 atlas join; read λ105's own
   cohort definitions (clean; complete() at base_rate_census.py l.664).
3. Write an own-code recount script (seconds-scale) under this directory;
   anchor-check the cohorts (140/9,860/8,821/7,754/1,067) BEFORE computing
   any rate.
4. Recompute all six extended comparator cells (T1); verify T2, T3, T4
   from the same join.
5. Verify T5 (BAR-COST arithmetic, sha discipline) from the λ121 artifacts.
6. Read-discipline review (T6) sentence by sentence over the H019 amendment
   + λ94 note 5c; H028 notes review (T7).
7. Check STATE/PORTFOLIO consistency with the underlying report.
8. Write the verdict per claim (VERIFIED / FLAW / QUESTION / PARTIAL) with
   evidence; end with the concise catch register or a clean-sweep
   attestation with the recounted cells.

## Verdict

**CLOSED (2026-11-21 night).** See the results layer below. Summary: every
extended comparator cell and every anchor REPRODUCES EXACTLY from my own
code (60/60 checks PASS, `recount.py` + `recount-output.txt`); ONE
substantive catch (a directionally inverted a fortiori sentence in the H019
amendment's binding reading-discipline paragraph — no number is wrong, but
it pre-commits a wrong inference rule to the exp-042 landing evaluation);
one MINOR record-precision catch (H028's census box stated as [−2,2]²; the
frozen machinery's census box is [−4,4]²); two cosmetic notes. Full catch
register in the results layer.

---

## Dated results layer (2026-11-21 night)

**Method.** Own-code recount (`recount.py`; no repo module imported — a
fresh parse of the frozen `census-records.jsonl` + the λ114
`atlas-join.json`, with the complete() predicate re-implemented from
`base_rate_census.py` l.664 read first-hand, and the clean cohort defined
λ105's way: status ok ∧ ¬stratum.flagged). Seconds-scale (a single
JSON-parse + exact-Fraction counting pass, ~5 s); the repair was NEVER
launched; every path outside this directory read-only; targeted git add
only. Prompt-garble check (λ100/λ101): no garbles found — the launch prompt
was precise.

### T1 — The extended comparator cells: ALL REPRODUCE EXACTLY (60/60 PASS)

Anchor discipline first (mandated): the frozen anchors were verified
BEFORE any rate was computed — build_fail 140 (all flagged); built ok
9,860; **clean (ok ∧ ¬flagged) 8,821**; census-complete 7,754; incomplete
1,067. The known trap is real and documented: the join's `status` field
marks BUILT — `status=="ok"` selects 9,860, not the clean 8,821; clean
must come from ok ∧ ¬flagged (equivalently join M ∈ {CLEAN, DUP} — the
two agree on all 10,000 nets). Counterfactual (documentation): under the
wrong built-not-clean cohort the universe cells would be 4,064/8,414 and
4,295/9,860 — the registered cells reproduce ONLY under the correct clean
cohort, so the orchestrator's final numbers did not fall into the trap.

My recounted cells (own code, exact fractions):

| cell | frozen (complete-only) | EXTENDED | claim | verdict |
|---|---|---|---|---|
| universe (clean built) | 3,737/7,754 = 0.48194 | **3,902/8,821 = 0.44235** | λ121 D6, H019, H028, λ94 5c | ✅ VERIFIED |
| matched LL stratum | 3,737/7,396 = 0.50527 | **3,902/8,216 = 0.47493** | λ121 adj., H019, H028, λ94 5c | ✅ VERIFIED |
| fully-live (LL ∧ n_dead==0 ∧ n_const_rows==0) | 2,734/4,644 = 0.58872 | **2,805/4,943 = 0.56747** | λ121 adj., H019, H028, λ94 5c | ✅ VERIFIED |

Cross-consistency: the join's own `complete`/`flat_rich` fields agree with
my independently recomputed predicate/values on all 9,860 status-ok nets;
all four layers (λ121 adjudication, H019 amendment, H028, λ94 note 5c) +
STATE + PORTFOLIO state the same six cells with the same denominators —
no propagation drift anywhere (the λ118/λ122 propagation failure mode did
NOT recur on the numbers).

### T2 — The fully-live definition: CONFIRMED, with an honest non-uniqueness note

LL ∧ n_dead==0 ∧ n_const_rows==0 reproduces the binding frozen 0.5887 on
the complete column (2,734/4,644 = 0.58872) AND the extended cell
(2,805/4,943). Probe of neighboring definitions: `LL ∧ n_dead==0` (without
the const-rows conjunct) gives IDENTICAL cells on BOTH columns — on the
clean LL stratum n_dead==0 already implies n_const_rows==0 — while
`LL ∧ n_const_rows==0` and `LL ∧ n_dead_on_box==0` do not match. So no
other definition matches BETTER, and the stated definition's cells are
unambiguous; the const-rows conjunct is simply non-discriminating on this
cohort (informational, not a catch).

### T3 — The 165 rescued flat-rich all-LL: CONFIRMED (and all k=3)

165 of the 1,067 are flat-rich (stored field, already determined per the
mechanism partition); every one of the 165 is LL-class (0 non-LL); every
flat of every one is k=3 (211 k-entries, all 3; tuple census
{(3,): 126, (3,3): 35, (3,3,3): 2, (3,3,3,3): 1, (3,3,3,3,3): 1}).
Furthermore every flat-rich clean built net is LL (0 counterexamples
among all 3,902, and 0 among the 3,737 complete) — the H019 structural
datum reproduces on the extended cohort too.

### T4 — The single-mechanism partition: CONFIRMED EXACTLY

From the frozen records' own fields, the partition over the 1,067 is
**{box_exceeds: 1,067}** — zero incidence of undetermined walls, anomalous
subsegments, origin violations, oracle depth < 8, oracle mismatch; oracle
n_checked == 10 on all 1,067 (histogram {10: 1067}). M-class split among
the 1,067: CLEAN 1,036 / DUP 31 (the λ114 anchors, exact).

### T5 — BAR-COST arithmetic + sha discipline: VERIFIED

B = 94.197 s (my own sum of stored build+census seconds over the same
1,067 — exact match to characterize-output.txt); repair CPU 54.0 s →
54.0/94.197 = 0.5733 → the reported 0.573×B; 3.0×B = 282.6 s as reported;
0.573×B ≤ 3.0×B fires; wall 54.0 ≤ 900 fires. Sha discipline: the
recorded sha256 of the frozen census-records.jsonl
(`8b45c625…26fdd`) matches the actual file first-hand (shasum -a 256), and
appears consistently in the λ121 report, verify-output.txt, and the
artifacts. Enrichment arithmetic: 1/0.48194 = 2.0749 → "2.07×";
1/0.44235 = 2.2606 → "2.26×" — both reproduce. k-histogram
{3: 5,625, 4: 35} reproduced from the frozen records; the 29 PM
counterexample ids (λ105 summary.json, 29 ids) are all clean
census-COMPLETE nets — the extension cannot touch them, exactly as H028's
scope note claims.

### T6 — The amendment's reading discipline: ONE SUBSTANTIVE CATCH (CATCH-1)

The frozen comparators do remain the preregistered evaluation in every
layer (the amendment's binding paragraph, note 5c, H028, STATE,
PORTFOLIO — all explicit; no retro-correction framing of the numbers;
the 0.4819 figure is nowhere invalidated). BUT the amendment's a fortiori
sentence is directionally inverted for the registered cross-prediction —
see CATCH-1 below.

### T7 — H028's honesty notes: verified, with one MINOR catch

The flagged-strata scope-out is present and correct; the §29 debt flag
matches the λ121 adjudication's flag verbatim in substance and is
correctly scoped (headline elevation of the extended rate only); the
k-histogram/29-PM scope statements verify (T5 above). CATCH-2: the claim
section misstates the census box.

---

## CATCH REGISTER

**CATCH-1 (MAJOR — the landing-evaluation surface, no number wrong).**
Locator: `hypotheses/H019-flat-expansion-spline-normal-form.md`, DATED
AMENDMENT LAYER, reading-discipline paragraph (l.788–794):
"Since all three extended comparators are strictly LOWER, any
cross-prediction margin that clears the frozen comparators clears the
extended ones a fortiori."
Evidence: the registered exp-042 cross-prediction is TRAINED-BELOW — the
H019 interpretation rider (l.706–714, the binding source for the landing)
defines the discriminative legs as "sitting BELOW the matched stratum
rates 0.5053/0.5887" (and the loosest leg below the universe 0.4819). For
a below-direction prediction, a LOWER comparator is a TIGHTER bar:
clearing the extended (e.g. trained < 0.47493) implies clearing the frozen
(< 0.5053) a fortiori — NOT the converse. A trained cohort landing at,
e.g., 0.49 flat-rich clears the frozen LL comparator but NOT the extended
one; the sentence as written would wrongly license reading both legs as
cleared. (The sentence is true only for the ABOVE-direction legs — the
λ105 LCG-cohort enrichment story, 1.00 vs the comparators, 2.07×→2.26×.)
The same one-sided phrasing is mirrored at: H028's "Binding consequence"
("Since all three extended comparators are LOWER, the discriminative legs
only strengthen") and λ94 note 5c ("so the discriminative legs only
strengthen"); the λ121 adjudication item 4's "every discriminative margin
in the λ105/H019 story STRENGTHENS" is true for the λ105 enrichment legs
but not for the H019 trained-below legs (their margins shrink by exactly
the comparator drops).
Proposed fix (orchestrator's hand — this lane is read-only elsewhere): a
dated correction on the H019 amendment replacing the sentence with the
two-directional truth — (i) for any cohort sitting ABOVE a comparator
(the LCG-cohort enrichment legs), extended margins are larger and
frozen-clearance implies extended-clearance a fortiori; (ii) for the
exp-042 trained cohort predicted BELOW the comparators, the extended
column is the TIGHTER bar: extended-clearance implies frozen-clearance,
and a trained rate between the two columns (0.44235 < r < 0.4819 universe
/ 0.47493 < r < 0.50527 LL / 0.56747 < r < 0.58872 fully-live) must be
reported as clearing the frozen column ONLY. One-line dated pointers on
H028's binding consequence and λ94 note 5c (e.g. "legs only strengthen
for above-direction (LCG-enrichment) readings; the exp-042
trained-below legs have the extended column as the tighter bar — see the
H019 amendment correction"). This matters precisely because exp-042 is in
flight and the landing layer + the λ94 second hand will read these
sentences.

**CATCH-2 (MINOR — record precision).** Locator:
`hypotheses/H028-certification-extent-repair.md`, "The claim (as
landed)", l.12–13: "the census box [−2,2]² exceeded the certified box".
Evidence: the frozen λ105 census box is [−4,4]² — `base_rate_census.py`
l.87 (`M_BOX = F(4)  # census box [-4,4]^2`), the λ105 report l.109
("Census box: [−4,4]²"), the λ121 report §1/§3 (deepening target
[−4,4]²), and the λ105 adjudicated quote carried in λ121 §2 ("does not
cover the [−4,4]² census box"). [−2,2]² is the exp-042 pipeline's box (a
different object) and also the containment interval of the certified
structure (C2: [−(M0+M2), M0+M2]² ⊂ (−2,2)²), which is the likely
conflation. No number is affected. Proposed fix: dated correction of the
one token ([−2,2]² → [−4,4]²) on H028.

**Cosmetic (non-blocking, recorded for completeness):**
1. H028 l.10: "1,067/8,821 = 12.09%" is a truncation — the value is
   12.0963%, which rounds to 12.10%. Floor-style truncation, not a wrong
   number.
2. PORTFOLIO.md l.667 drops the "clean-built" qualifier inside the quoted
   phrase "the true flat-rich base rate is 0.44235" (the scope IS stated
   in the same sentence: "the λ105 primary denominator extends to all
   8,821 clean built nets"); the λ121 adjudication's own phrasing
   ("the true clean-built flat-rich base rate") is the tighter one.
   Presentation-only, λ122-class.

**Informational (no action):** the fully-live const-rows conjunct is
non-discriminating on the clean LL cohort (n_dead==0 implies
n_const_rows==0 there, both columns) — the definition is confirmed and
its cells unambiguous (T2).

---

## Clean-sweep attestation on the central targets

Every extended comparator cell was recomputed by my own code from the
frozen records with λ105's own cohort definitions and reproduces exactly:
**3,902/8,821 = 0.44235; 3,902/8,216 = 0.47493; 2,805/4,943 = 0.56747;
3,737/7,754 = 0.48194; 3,737/7,396 = 0.50527; 2,734/4,644 = 0.58872**,
with the anchors 140/9,860/8,821/7,754/1,067 verified first and the
built-vs-clean trap excluded by counterfactual. The mechanism partition
is exactly {box_exceeds: 1,067}; the 165 rescued flat-rich are all-LL and
all k=3; BAR-COST (B = 94.197 s, 0.573×B vs 3.0×B = 282.6 s) and the sha
discipline verify; H028's scope notes verify except the one misstated
census-box token (CATCH-2); the amendment's reading discipline is
faithful EXCEPT the inverted a fortiori sentence (CATCH-1). Results are
PROVISIONAL (§28); the orchestrator adjudicates the two catches with
first-hand re-verification.


---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (night): ACCEPT — the clean-sweep attestation stands (60/60 cells verified first-hand by the orchestrator's own earlier recomputation AND the lane's independent recount); CATCH-1 (MAJOR) CONFIRMED and corrected — a genuine direction error in the orchestrator's own load-bearing prose, caught before exp-042 landed on it; CATCH-2 (MINOR) CONFIRMED and corrected

First-hand re-verification before acceptance:

1. **CATCH-1 (MAJOR) — CONFIRMED by reading the H019 record's
   own registered direction:** l.710–712 — "sitting below the
   matched stratum rates 0.5053/0.5887 is the substantive
   discriminative reading." The substantive leg is
   trained-BELOW; the orchestrator's amendment-layer sentence
   ("any cross-prediction margin that clears the frozen
   comparators clears the extended ones a fortiori") is valid
   only for above-direction legs. For the below leg the lower
   extended column is the TIGHTER bar (extended ⟹ frozen, not
   the converse; the intervals (0.47493, 0.5053] and
   (0.56747, 0.5887] are frozen-only clearance). The
   orchestrator's own "every discriminative margin strengthens"
   (also echoed in H028 and note 5c) was likewise wrong for the
   below leg — under the extended column its margin NARROWS.
   Dated correction riders landed on H019 (the binding
   two-directional landing discipline), H028, and the λ94
   staged prompt (note 5c-erratum). **This catch matters
   precisely because the exp-042 landing layer and λ94 would
   have read the single-direction sentence as license to read
   frozen-only clearance as full clearance on the substantive
   leg.**
2. **CATCH-2 (MINOR) — CONFIRMED first-hand:** the census box
   is [−4,4]² (base_rate_census.py M_BOX = F(4)); the H028
   layer's "[−2,2]²" was a conflation with the exp-042
   pipeline's box. Dated correction on H028 (the per-net
   certified-extent relationship stated correctly).
3. **The 60/60 attestation — corroborated:** the orchestrator
   had independently recomputed every cell before firing this
   lane (including falling into and recovering from the same
   built-vs-clean trap the lane's counterfactual documents);
   the lane's recount agrees cell-for-cell. The extended
   comparator table stands as registered.
4. **The informational non-uniqueness** (n_dead==0 alone
   matching the fully-live cells on both columns) recorded;
   the definition is pinned by reproducing the frozen 0.5887
   and by the λ114 lineage — no action.

**VERDICT: ACCEPT — the λ121 landing chain's numbers are
doubly-verified and stand; the direction error in the
orchestrator's surrounding prose is the fourth catch on the
orchestrator's own work across λ106/λ118/λ122/λ124, all of the
same species: prose written faster than the verification
beneath it. The correction riders are binding on the exp-042
landing layer.**
