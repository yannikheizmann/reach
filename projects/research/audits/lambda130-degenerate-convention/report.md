# λ130 (unit 146) — Decision memo: the degenerate-pair convention for the gauge-orbit atlas (H021)

**Status: PROPOSAL LANDED — pending orchestrator adjudication.**
**Date opened: 2026-11-21.** This lane proposes; the orchestrator decides.
No frozen record was edited by this lane.

**Lane: λ130 (degenerate-pair atlas-convention decision memo), non-compute, seconds-scale record reads only.**

## The question

The gauge-orbit atlas (H021, the λ109-frozen conventions) classifies residue
pairs among canon states by whether a move-family edit chain connects them
while preserving f|_box. There are 7 DEGENERATE residue pairs — pairs where
f|_box is CONSTANT (the move-family census leaves them unconnected because
no canon meet exists within scope, yet every parameter change between the
two endpoints is trivially f-preserving there). How should the atlas's
connection convention treat these pairs? This memo argues the options and
proposes a dated convention amendment for orchestrator adjudication.

## Evidence plan (read-first; executed, see the dated layer)

1. The λ109-frozen atlas conventions (audits/lambda109-gauge-orbit-atlas —
   the original census + its declared object): the connection notion's
   stated purpose.
2. The residue records: λ117 [R6] (the 7 degenerates) and λ123's L-D
   (degenerates 17, 20, 21, 32, 48, 63 + the 70 note).
3. First-hand per-pair verification from the frozen results (λ117/λ123
   results.json + the λ109 ground truth): f|_box constancy on both sides,
   same vs different constants, and what E3/l78 actually established.

## Commit log

- a502986 — skeleton (question, evidence plan, PENDING), write-first
  mandate honored BEFORE any analysis.
- 51da120 — first-hand per-pair evidence script + run (the 7 pairs, same
  constant on both sides; the 74/91 stratum counts; the pair-70
  cross-reader cancellation).
- 90ef844 — corrected unconnected filter in the verification script
  (witness/degenerate split by constancy) + the full run output.
- This commit — the analysis, options, consequences table, and the
  recommendation (dated layer below).

---

# DATED LAYER 2026-11-21 — the evidence (all first-hand this session; seconds-scale)

## E-0. Prompt anchor / garble check (the λ100/λ101 lesson)

- `audits/lambda109-gauge-orbit-atlas/` (report.md read IN FULL, incl. the
  adjudication; results.json; atlas_census.py targeted reads), λ117
  (report.md IN FULL incl. adjudication + λ122 rider; results.json
  targeted), λ123 (report.md IN FULL incl. adjudication; results.json
  targeted), `hypotheses/H021-gauge-orbit-atlas.md` (read IN FULL) —
  all exist and match the prompt's names. The degenerate lists agree
  across all three records: λ109 verdict field, λ117 [R6], λ123 L-D —
  pairs 17, 20, 21, 32, 48, 63, 70; the λ123 70-note ("direction-essential
  offending unit") is in its `d_residue_structure` first-hand. No garbled
  names found.
- One wording imprecision found IN THE FROZEN λ109 CLAUSE (recorded,
  not corrected — see E-1's nuance note): the clause's parenthetical
  "EVERY parameter change preserves f on the ground-truth box" is
  imprecise as literally written (a parameter change leaving the constant
  level set breaks f); the precise statement is "every parameter change
  between members of the same constant level set preserves f on the
  ground-truth box". The clause's operative content (never a witness;
  inventory-scope artifact) is correct as frozen.
- Process observations recorded honestly: (i) verify_constants.py
  initially executed at import time (no `__main__` guard) — fixed
  in-lane, harmless; (ii) its "unconnected" filter initially matched
  only the 7 UNCONNECTED-DEGENERATE verdicts (the 14 witnesses carry
  `WITNESS-CANDIDATE-(a)`) — corrected and re-run, no substantive number
  affected.

## E-1. The frozen purpose of the connection notion (λ109 + H021)

The declared object (H021 "The object", verbatim in substance): the
gauge-orbit atlas G(N) := the declared inventory of exactly-f-preserving
moves + the canonical form canon_tier + **the orbit-completeness census:
"for the λ78 ground truth (91 arrangement-vertex-proven f-equal pairs),
is every pair connected by a verified atlas chain?"** The census purpose
is thus CONSTRUCTIVE COMPLETENESS: chains are constructive evidence of
orbit membership, and non-connections are read two ways (λ109 §7 frozen
verdict logic): **(a) hidden-symmetry witness** — a missing f-preserving
move family exists (the program's lead-finding engine: the 14 witnesses
produced the R and D families), or **(b) atlas-scope artifact** — a
convention/inventory limitation with an exhibited near-miss. Honest
scoping (H021): "Non-membership is always 'under the DECLARED
inventory'".

**The degenerate-cohort clause (λ109 §5, frozen):** "a pair whose
f|_[−2,2]² is CONSTANT (decided exactly by E3 — all arrangement-vertex
values equal) is flagged DEGENERATE. On that stratum EVERY parameter
change preserves f on the ground-truth box, so a non-connectivity verdict
there is NEVER a hidden-symmetry witness — it is a definitional /
inventory-scope artifact (the finite inventory does not span the full
reparameterization group there), reported as such." (Wording nuance
recorded at E-0.) The clause's rationale, precisely: for a pair whose two
endpoints both compute the same constant c on [−2,2]², the SINGLE
UNCONSTRAINED PARAMETER REWRITE N → N′ is exactly f-preserving on the
ground-truth box — the true (unrestricted) f-preserving edit relation is
the complete graph on the level set {N : f_N|_box ≡ c}, so the pair is
trivially connected there, and any declared-inventory non-connection
measures ONLY inventory scope. That is why the clause forbids the (a)
reading on this stratum.

## E-2. The residue records (λ117 [R6], λ123 L-D)

- **λ117 [R5]/[R6]:** "no degenerate pair connected (their f|_box is
  constant — everything is f-preserving on the box, but the wall-matching
  scope found no canon meet)". First-hand from λ117 results.json: the
  R-bridge found **0 candidates** for all 7 degenerates at all tiers
  (nothing wall-matching to try); post-canon near-miss diffs are
  multi-block (L1 row + column + L2 rows + outw) with active-row
  multisets differing on both sides. Verdicts unchanged from λ109.
- **λ123 L-D (residue re-recorded, 9/14):** the degenerates 17, 20, 21,
  32, 48, 63 "have NO offending direction-absent box-active units —
  their obstruction is not direction-based"; **pair 70 carries an
  additional direction-essential offending unit** (vs unit 0, row
  (−1,−1/2,−1/2), "box-VISIBLE to a live reader"). First-hand from λ123
  results.json `d_bridge`: the D-bridge found MANY admitted moves
  (pair 17: 185 D-admitted at tier C, the 200-check admission cap HIT;
  20: 176, cap hit; 21: 20, no cap; 32: 176, cap hit; 48: 128, cap hit;
  63: 28, no cap; 70: 34 admitted / 166 per-reader rejects, cap hit)
  — **yet no canon meet within the frozen depth-2 scope**: the
  degenerates are admission-clear but canon-unmeeting, the same class as
  witness 87; every verdict carries the (D) sum-cancellation caveat.

## E-3. First-hand per-pair verification (the 7 degenerates)

Method: endpoint nets rebuilt from the pinned LCG streams (copied-verbatim
λ78/λ109 convention; frozen-sub 20261120, fresh 20261122; the stateful
originals never imported), exact Fractions, E3 arrangement-vertex
constancy decision per side + 17×17 grid corroboration + own E3
rep-vs equality recompute. Script + output committed in this directory
(`verify_constants.py`, `verify-output.txt`); deterministic, seconds.

| pair | rep | vs | rep const? | vs const? | constant | same? | E3_equal | l78 | fk_differs | λ117 R-bridge | λ123 D-bridge |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 17 | frozen-sub#197 | frozen-sub#1339 | yes | yes | **2** | yes | True | True | no | 0 candidates | 185 admitted, cap hit, no meet |
| 20 | frozen-sub#197 | fresh#486 | yes | yes | **2** | yes | True | True | no | 0 candidates | 176 admitted, cap hit, no meet |
| 21 | frozen-sub#197 | fresh#488 | yes | yes | **2** | yes | True | True | no | 0 candidates | 20 admitted, no meet |
| 32 | frozen-sub#137 | fresh#796 | yes | yes | **−2** | yes | True | True | no | 0 candidates | 176 admitted, cap hit, no meet |
| 48 | frozen-sub#181 | frozen-sub#1405 | yes | yes | **−1** | yes | True | True | **yes** | 0 candidates | 128 admitted, cap hit, no meet |
| 63 | frozen-sub#372 | fresh#1274 | yes | yes | **−4** | yes | True | True | **yes** | 0 candidates | 28 admitted, no meet |
| 70 | frozen-sub#940 | fresh#185 | yes | yes | **4** | yes | True | True | no | 0 candidates | 34 admitted, cap hit, no meet |

Answers to the prompt's three careful questions:

1. **Is f|_box constant on BOTH sides?** Yes — all 7, both sides, exact
   (arrangement-vertex decision + 17×17 grid: single value per side).
   Note the frozen `f_box_constant` flag is computed on the REP side
   (λ109 `e3_constant(pa)`); two-sided constancy follows from the E3
   ground truth and is verified here first-hand per side.
2. **Same constant or different?** **SAME, all 7** — necessarily: E3
   (λ109's independent arrangement-vertex engine) and λ78's
   `exactly_equal` both established EXACT POINTWISE f-equality on
   [−2,2]² for all 91 pairs (both True for all 7), so a differing
   constant is impossible WITHIN the census universe; the λ78 ground-
   truth gate would have excluded such a pair before any census. The
   constants are 2, 2, 2, −2, −1, −4, 4.
3. **What did E3/l78 actually establish for these pairs?** Full pointwise
   on-box equality of the two endpoints' functions (two independent
   engines) — NOT merely "each side constant". The degenerates are fully
   legitimate members of the f-equal ground truth; the E3 gate never
   excluded them (there was no non-constancy requirement anywhere in the
   λ78 hunt or the λ109 census). Consequently: the single unconstrained
   parameter rewrite rep→vs is exactly f-preserving on the ground-truth
   box for each of the 7 — the trivial connection the frozen clause
   already implies.

**The stratum structure (first-hand from the frozen λ109/λ117/λ123
per-pair flags — a datum NOT stated in any frozen report; this lane's
observation):** the constant flag covers **74/91** pairs of the census
sample (0 mismatches vs the frozen flags on my independent recount), and
the census outcome is completely stratified by it:

| stratum | n | connected-all-tiers | scope-artifact | witness | degenerate |
|---|---|---|---|---|---|
| constant (f_box_constant) | 74 | 28 | **39** | **0** | 7 |
| non-constant | 17 | 3 | 0 | **14** | 0 |

ALL 14 witnesses are non-constant; ALL 39 scope-artifacts are constant;
constant ∧ strict-54 = 42. The witness class — the programme's lead
finding — lives entirely in the tiny non-constant stratum (17/91); the
constant stratum is 81% of the sample (an artifact of the λ78 hunt's
largest-group sampling: constant functions cluster into the largest
equal-fp/diff-fk split groups). 67 of the 74 constant pairs ARE connected
by genuine declared-inventory chains (28 at all tiers + 39 at tier 2) —
constancy does not block the census; it only makes NON-connection
uninformative.

**The pair-70 nuance (first-hand):** its vs net (fresh#185) has
W1=(−2,−1)/(0,0), b1=(−1,0), W2 rows (2,1)/(1,0), b2=(0,2), outw=(−1,2):
h₁ ≡ 0 (dead), so g₀ = 2h₀, g₁ = h₀+2, and **f = −g₀ + 2g₁ = −2h₀ +
2(h₀+2) ≡ 4** — a live cross-reader cancellation. The λ123
"direction-essential / box-VISIBLE" tag on this unit is correct PER-READER
(both readers genuinely see the unit), but on the constant stratum the
(D) sum-cancellation gap is not an edge case — it is the defining
structure — so per-reader obstruction tags there describe the declared
DECOUPLED inventory only and can never certify f-level non-membership
(λ123's own (D) caveat already says this; the constancy stratum is where
that caveat is the whole story).

---

# DATED LAYER 2026-11-21 — the options, argued from the atlas's frozen purpose

The frozen purpose (E-1): constructive completeness — chains as
constructive orbit evidence; non-connections either name a missing move
family (witness) or a scope artifact. The frozen clause already
quarantines the constant stratum from the witness reading. The question
is whether the RECORD should go further than the flag.

## (a) A constancy-equivalence tier

**As stated in the prompt:** degenerate pairs with matching box constants
get a separate declared relation ("connected-by-constancy"), reported
separately from the move-family connections; the census excludes them
from its denominator ("they test nothing about the move families").

**For:** it is exactly what the frozen clause already knows, made
explicit in the record. The true edit relation on the constant level set
is the complete graph (single-rewrite connection, E-3), so a
declared-inventory non-connection there is pure inventory-scope datum —
carrying it in the same residue basket as witnesses 87/88 dilutes the
residue's meaning: BAR-RESIDUE's program-continuation reading ("the
residue NAMES the next missing family") is structurally unfulfillable on
the constant stratum — no family ever found there could be a hidden
symmetry, and no family ever needed there: the trivial connection already
exists. Interpretive gain: the residue splits into 2 informative pairs
(87 masked-but-unmeeting, 88 direction-essential — both non-constant,
both carrying genuine next-family content) + 7 constancy-tier pairs.

**Against (as literally stated):** "exclude them from its denominator"
is too blunt. First, the natural criterion (f|_box constant on both
sides) identifies **74** pairs, not 7 — excluding them collapses the
census universe to 17 pairs and discards 67 genuine verified chains,
including the entire 39-pair scope-artifact class (the
admission-box/grazing-family convention datum — a registered finding)
and 28 connected-all-tiers chains. Second, connected constant pairs DO
test the atlas: a verified declared-inventory chain between two
level-set members is a constructive "the inventory suffices here" datum
— the census's positive results are informative on every stratum. It is
only the NEGATIVE verdicts that are uninformative on the constant
stratum. Third, any denominator change retro-touches the frozen bars
(BAR-CONNECT's "ALL 91", the 91/54 tables) — append-only violation
unless handled as a new layer with new, explicitly-stratified bars.

**Verdict:** right idea, wrong scope. Refined into the proposal (d).

## (b) Census exclusion with a frozen criterion

Drop degenerate pairs from the pair universe (criterion frozen:
f|_box constant on both sides).

**For:** maximally simple record; the witness/kill program is untouched
(witnesses are all non-constant); future residues never carry the 7.

**Against:** with the honest criterion, exclusion removes 74/91 of the
sample (not 7 — the 7 are only identifiable as "degenerate residue"
AFTER the census runs; the flag itself is census-independent). The
universe collapses 91 → 17; strict-54 → 12; the 12/14 kill bars keep
their denominator but lose their context; the scope-artifact finding
(39 pairs) and 28 constructive chains are deleted from the census
record; every frozen number (91, 54, 14, 12/14, 9-residue, 31/37/70,
37/45/9, 82/91) becomes unspeakable without a re-basing layer. This is
strictly dominated by (a)-refined: same interpretive benefit on the
residue, catastrophic information loss elsewhere, and maximal
retro-pressure on the frozen record. Rejected.

## (c) Status quo

Leave them in the residue with the recorded structure.

**For:** zero append-only risk; the frozen clause already prevents
witness-promotion; λ123 already re-records them as "non-directional"
with the (D) caveat; the per-pair residue structure is fully recorded.

**Against:** the residue (now 9: 87, 88 + the 7) is the program's
forward pointer — "the residue NAMES the next missing family" — and 7 of
its 9 members are pairs for which no missing family is even coherent
(the trivial connection exists; any declared-inventory gap there is a
scope datum by the frozen clause's own logic). Every future census
re-run re-derives the 7 as "residue", every future BAR-RESIDUE-style bar
counts them, and every reader must re-derive the stratification by hand
(each of λ117, λ123 had to append its own degenerate explanation
paragraph). The record already pays a recurring interpretive tax that a
one-line declared tier eliminates. Also the (D) caveat's weight is
misleading on this stratum: there it is not a caveat but the mechanism.

**Verdict:** survivable but strictly worse than (d): it leaves the
atlas's completeness claim stratification-implicit when the stratification
is exact, machine-checkable, and already computed.

## (d) The proposal: a declared CONSTANCY TIER (option (a), rescoped to the residue treatment)

Everything the frozen clause already implies, made an explicit dated
convention layer, with the scope fixed to where constancy actually
matters:

1. **A frozen stratum criterion** (the existing flag, stated two-sidedly):
   constancy of f|_[−2,2]², decided exactly by the λ109 e3_constant
   arrangement-vertex convention; within the census universe, two-sided
   with the same constant is automatic from the E3 ground truth.
2. **A declared relation CONNECTED-BY-CONSTANCY** for residue degenerates:
   the pair is connected in the unrestricted ground-truth-box f-preserving
   edit relation by the single unconstrained parameter rewrite (provable
   from frozen flags alone: f_box_constant ∧ E3_equal ∧ l78 — no new
   compute). Recorded ALONGSIDE, never replacing, the declared-inventory
   status (unconnected within inventory + bridge scope, with the recorded
   per-pair bridge data) — the inventory-scope datum stays.
3. **A reporting convention**: future residue readings report the split —
   informative residue (non-constant stratum) vs constancy residue — and
   future bars declare their strata/denominators explicitly. Constructive
   connections on the constant stratum (28 + 39 chains) REMAIN
   first-class census results; nothing is excluded, nothing retro-edited.
4. **A context note for obstruction tags**: per-reader classification
   (λ123 visibility/direction-essential) on constancy-stratum pairs
   describes the declared decoupled inventory only (pair 70 first-hand:
   f ≡ 4 via live cross-reader cancellation).

**Why this survives the frozen purpose test:** the atlas's purpose is
constructive completeness with honest non-connection semantics. The
amendment does not change a single verdict, bar reading, or frozen
number (checked below); it makes the non-connection SEMANTICS on the
constant stratum explicit in the record — which the frozen clause
already mandates ("reported as such") — and it sharpens the residue into
exactly the pairs that can actually name a missing family. The
completeness claims become stratum-explicit ("82/84 informative at
tier 2; 2 informative residue; 7 constancy-tier connected-by-constancy
in the unrestricted relation") instead of mixed ("82/91; residue 9").

**Consequences for the frozen numbers (all four lanes' checks):**

| frozen number | (a) literal | (b) exclusion | (c) status quo | (d) PROPOSAL |
|---|---|---|---|---|
| 91-pair universe | denominator shrinks (ambiguously) | **destroyed** (→17; needs full re-basing layer) | unchanged | **unchanged** — the tier is a classification layer, not membership |
| strict-54 cohort | shrinks | **destroyed** (→12) | unchanged | **unchanged** (the 2 strict degenerates 48, 63 stay; their residue entries gain the constancy tag) |
| 12/14 witness kills | unchanged (witnesses non-constant) | unchanged | unchanged | **unchanged** — kill bars' denominators were witnesses-only; no degenerate was ever a kill candidate |
| 9-residue reading (87, 88 + 7) | re-described | → 2 | mixed 2+7 | **re-described as 2 + 7** with the 7 explicitly constancy-tier; the frozen 9/14 reading itself stands as the λ123 record |
| BAR-CONNECT / BAR-WITNESS / KILL / RESIDUE / RESIDUE-2 readings | retro-pressure on 91/21/14 | massive re-basing needed | unchanged | **all unchanged** — verified: every bar's fired/falsified status is invariant under the split (CONNECT was falsified by the witnesses too; RESIDUE/RESIDUE-2 fire on ≥1, still fire on the informative residue alone; kill bars never touched the degenerates) |
| λ109 append-only discipline | risks silent denominator change | requires re-declaring everything | honored | **honored**: a DATED layer appended to the convention record; zero retro-edits; future bars declare strata |
| interpretive stakes | constructive evidence loss (67 chains) | catastrophic loss (39-pair scope finding, 28 chains) | recurring residue-dilution tax | **completeness claims become stratum-explicit; residue = exactly the informative pairs; nothing lost** |

---

# DATED LAYER 2026-11-21 — THE RECOMMENDATION

**Adopt option (d)** — the constancy tier, as a dated amendment layer.
The orchestrator decides where it lands (the H021 record and/or a λ109
amendment layer); this lane does not edit frozen records.

## The proposed amendment's exact text

> **DATED CONVENTION AMENDMENT A-130 (proposed by the λ130 lane,
> 2026-11-21; pending orchestrator adjudication) — the constancy tier
> of the gauge-orbit atlas.**
>
> **A-130.1 (constancy stratum; frozen criterion).** A pair (N, N′) of
> the census universe is CONSTANCY-STRATUM iff f_N|_[−2,2]² is constant,
> decided exactly by the λ109 e3_constant convention (all
> arrangement-vertex values equal; the frozen per-pair flag
> f_box_constant). Within the census universe this is equivalent to the
> same holding for N′ with the SAME constant, since every universe pair
> is arrangement-vertex-proven f-equal on [−2,2]² (the λ78/λ109 ground
> truth, two engines). On the 2026-11-21 census: 74/91 pairs
> (constant-stratum), incl. all 39 scope-artifacts and the 7 residue
> degenerates; all 14 witnesses and all 3 remaining connected pairs are
> non-constant.
>
> **A-130.2 (the declared relation CONNECTED-BY-CONSTANCY).** A
> constancy-stratum pair is CONNECTED-BY-CONSTANCY: the single
> unconstrained parameter rewrite N → N′ is exactly f-preserving on the
> ground-truth box (both endpoints compute the same constant there). The
> relation is declared SEPARATE from the move-family connection
> relation. For residue degenerates it is recorded alongside — never
> replacing — the declared-inventory status, which remains an
> inventory-scope datum per the frozen λ109 §5 degenerate-cohort clause
> (never a hidden-symmetry witness). Wording precision, recorded here:
> the λ109 clause's "every parameter change preserves f on the
> ground-truth box" reads precisely as "every parameter change between
> members of the same constant level set {N : f_N|_box ≡ c} preserves f
> on the ground-truth box".
>
> **A-130.3 (reporting convention).** Henceforth every residue reading
> reports the split: the INFORMATIVE residue (non-constant stratum —
> pairs whose non-connection can name a missing move family) and the
> CONSTANCY residue (connected-by-constancy in the unrestricted
> relation; declared-inventory non-connection recorded as the scope
> datum). Constructive connections on the constant stratum remain
> first-class census results. No frozen number is re-read: the 91-pair
> universe, the strict-54 cohort, the 12/14 kills, the 9-residue
> reading, and every bar verdict stand exactly as frozen; this
> amendment is a dated layer, and future bars declare their strata and
> denominators explicitly.
>
> **A-130.4 (obstruction-tag context).** Per-reader classification
> (the λ123 visibility / direction-essential taxonomy) computed on
> constancy-stratum pairs describes the DECLARED DECOUPLED inventory
> only. On this stratum cross-reader sum-cancellation (the (D)
> phenomenon) is a defining structure, not an edge case (first-hand:
> residue pair 70's vs net computes f ≡ 4 as −g₀ + 2g₁ with both live
> readers seeing the unit), so per-reader obstruction tags never
> certify f-level non-membership there — exactly as the standing (D)
> caveat already requires.

## The falsifiable checks the orchestrator should run BEFORE adopting

All seconds-scale; the first two from frozen records alone, the third
from this lane's committed script:

1. **Frozen-flag check (JSON read):** for all 7 residue degenerates
   {17, 20, 21, 32, 48, 63, 70}: f_box_constant ∧ E3_equal ∧
   l78_exactly_equal all True in λ109/λ117/λ123 results.json (the
   connected-by-constancy admission conditions). **Falsifier:** any of
   the 7 failing any of the three flags.
2. **Stratification check (JSON read):** in the λ109 per-pair records,
   no WITNESS-CANDIDATE-(a) pair is constant-flagged (14/14
   non-constant), every SCOPE-ARTIFACT-(b) pair is constant-flagged
   (39/39), counts 74/17, constant ∧ strict-54 = 42. **Falsifier:** any
   counterexample — it would break the amendment's clean-separation
   premise (a constant-flagged witness would make the constancy tier
   witness-relevant, and A-130.2's trivial-connection logic would then
   collide with a genuine obstruction).
3. **Same-constant check (re-run `audits/lambda130-degenerate-convention/verify_constants.py`,
   deterministic, no stateful imports):** all 7 pairs constant on BOTH
   sides with the SAME constant (2, 2, 2, −2, −1, −4, 4), 0 mismatches
   vs the frozen flags on the full-91 recount. **Falsifier:** any pair
   with differing side-constants (impossible within the E3-equal
   universe — which is itself the check: it would falsify the λ78/λ109
   ground truth, not just this amendment).
4. **Hand spot-check of the trivial-connection witness (one pair):**
   e.g. pair 48 — replace all of #1405's parameters by #181's; f is −1
   on [−2,2]² before and after (both frozen facts, two engines); the
   rewrite is f-preserving on the ground-truth box by construction.
   **Falsifier:** inability to exhibit the rewrite (it cannot fail
   given check 3; listed for the two-hands discipline).

## Honest limits of this memo

- Non-compute lane: no census re-run, no bridge search, no new
  move-family mathematics. The trivial-connection claim is a one-line
  consequence of frozen facts (E3-equality + constancy), not a new
  computation; it was verified only at the flag/constant level.
- The 74/91 stratum datum and the full stratification table are this
  lane's first-hand observations from the frozen records; they are NOT
  stated in any frozen report and should be independently re-derived at
  adjudication (check 2).
- This memo proposes; the orchestrator adjudicates. Nothing outside
  audits/lambda130-degenerate-convention/ was written; no frozen record
  was edited; exp-042 and the λ128 lane were not touched.

---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (night): ACCEPT — the recommendation is ADOPTED; amendment A-130 lands as a dated convention layer on H021; ALL FOUR pre-adoption falsifiable checks run first-hand by the orchestrator and PASS exactly

First-hand re-verification performed before adoption:

1. **CHECK 1 (frozen flags) PASS:** all 7 residue degenerates
   {17, 20, 21, 32, 48, 63, 70} carry f_box_constant ∧ E3_equal ∧
   l78_exactly_equal = True in the frozen λ123 per-pair records.
2. **CHECK 2 (stratification) PASS exactly:** recomputed with the
   census's own cohort definitions (the λ109 frozen verdict field):
   witnesses 14/14 non-constant; scope-artifacts 39/39 constant;
   connected 28 constant + 3 non-constant; degenerates 7/7 constant;
   total constant 74/91; constant ∧ strict-54 = 42 — every number in
   the memo's table reproduced. (The memo's class labels are the λ109
   verdict classes; the 14-member witness cohort spans post-kill
   verdict classes — definitional subtlety verified, not a
   discrepancy.)
3. **CHECK 3 (same constants) PASS:** the orchestrator's own re-run
   of verify_constants.py — all 7 pairs constant on BOTH sides with
   the SAME constant (2, 2, 2, −2, −1, −4, 4); the full-91 recount
   with 0 flag mismatches vs the frozen records.
4. **CHECK 4 (pair-48 hand spot-check) PASS:** the orchestrator's own
   exact grid evaluation (289 points, step 1/4) — both endpoints of
   pair 48 compute f ≡ −1 on [−2,2]²; the single unconstrained
   parameter rewrite is f-preserving on the ground-truth box by
   construction.

**Adjudication notes:**

- **The memo's A-130.2 wording-precision point is a REAL catch**
  (a small one, recorded as part of the amendment): the λ109
  degenerate-cohort clause's literal "every parameter change
  preserves f on the ground-truth box" is FALSE as written for a
  single constant net (an arbitrary parameter change can leave the
  constant level set); the intended and correct reading is the
  LEVEL-SET one ("every parameter change between members of the same
  constant level set"), which A-130.2 states precisely.
- **Option (d) over (b) is correct:** exclusion would have collapsed
  the 91-pair universe to 17 and destroyed the 39-pair
  scope-artifact finding — the memo's consequences table is verified
  sound.
- **The interpretive payoff is adopted:** the residue reading is
  henceforth "2 informative (87, 88) + 7 constancy-tier"; the
  completeness claim becomes stratum-explicit ("82/84 informative
  connected at tier 2; 2 informative residue; 7 connected-by-constancy
  in the unrestricted relation"). No frozen number changes; every bar
  verdict is invariant under the split (verified in the memo and
  spot-confirmed here: the kill bars never touched the degenerates;
  the RESIDUE bars fire on the informative residue alone).

**VERDICT: ACCEPT — A-130 ADOPTED as a dated convention amendment
layer on H021. The lane's new stratum datum (74/91 constant; the
witness class entirely within the 17-pair non-constant stratum; the
pair-70 cross-reader cancellation) enters the record as first-class.**
