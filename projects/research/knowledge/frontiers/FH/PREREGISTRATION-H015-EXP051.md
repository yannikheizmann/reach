# PREREGISTRATION — H015 / exp-051: the comparison-key census

**Status: FROZEN 2026-11-21 — the orchestrator's freeze act; the
first-hand review layer is §13 (§7.3 control-table arithmetic
corrected pre-freeze — multiplicities and the C3 value vector;
D1–D10 approved; bars confirmed at the drafted numbers).** Drafted
2026-11-21 by the H015 prereg-drafter lane
(NON-compute: reading + drafting + seconds-scale design self-checks only;
NO census run). Executor: TO BE WRITTEN only after freezing, as
`experiments/exp-051-h015-comparison-key-census/run_exp051.py`,
registered NOT LAUNCHED and appended to the frozen serial queue tail
(house pattern). Results PROVISIONAL until a NEW λ-numbered second hand
(rule 13). Sources read first-hand for this draft:
hypotheses/H015-comparison-key-order-type.md (all dated layers: the
record, the SCAN-AMEND, the W2 smoke note),
audits/scratch-w2-smoke/W2-SMOKE-REPORT-2026-11-21.md §H015,
PREREGISTRATION-H016-EXP049.md (house format; frozen layer included),
PREREGISTRATION-H014-EXP050.md (§13 freeze layer included),
PREREGISTRATION-H004-EXP048.md incl. the λ82 correction layer
(vacuity/denominator lessons), GOAL.md §26–§27 (rule 8: both-way
falsifiable bars, pre-committed), the frozen exp-018 byte columns
(`reps.py::bytes_region`, `bytes_net`, read first-hand), the exp-039
entropy-tooling convention (`fg_p1_entropy.py::H`, log2, read
first-hand).

## §0 The central design problem, stated up front (do not paper over)

The W2 smoke found the GRID-COarsENING TRAP LIVE and quantified
(smoke §H015): on certified-box-scaled 9×9 grids the order key is
mostly a far-field ranking with massive ties (up to 59/81 anchors in
one value class on rand11); the key's content is extremely sensitive
to the anchor-set choice. The record itself pre-registers the
cousin: the E-028-d grid-coarsening trap, and mandates that lossiness
be scoped honestly. This prereg therefore does THREE things, none of
which hides the trap:

1. **It fixes the anchor-set rule to KINK STRUCTURE, not the box**
   (the smoke's registered requirement): the primary anchor set A_K
   (§2.3) is built from the cohort's certified wall geometry inside
   the frozen working box W = [−4, 4]², exactly.
2. **It labels every instrument with its exact epistemic grade**:
   the order key on ANY finite anchor set is a FINITE/SAMPLING
   instrument for the FUNCTION — a one-sided distinction filter that
   can NEVER certify equality (§9's law) — while every reported
   NUMBER is exact-arithmetic (Fractions throughout; ties counted,
   never averaged away). The 59/81 lesson is built in as a permanent
   reported column (tie statistics per net per anchor set), and the
   smoke's per-certified-box grid is retained as a REGISTERED TRAP
   EXHIBIT (§2.5), not as an instrument.
3. **It grounds all separation questions in the exact incumbent**:
   the frozen func_key (sha256 of the canonical region JSON,
   FG-P1b/exp-022 convention — equality on the CERTIFIED BOX) is the
   ground-truth comparison instrument, run verbatim. The
   exact-comparison question is thereby ALREADY SOLVED by incumbent
   machinery; exp-051's delta is honestly thin (§9, §12): the
   human-facing ranking object, the filter-power/byte-cost question,
   and the trap census itself. A scoped negative is a fully
   legitimate outcome and the prereg's bars let it fire (§5 K/D
   branches — the record's own "lossier AND bigger" killer).

**ARITHMETIC FLAG (for the orchestrator; the exp-050 §13 standard
applied here):** the orchestrator's brief, the frozen
PREREGISTRATION-H014-EXP050 (§1, §2.4), and the H014 record all say
"276 pairs" for the 28-net cohort. 28·27/2 = **378** (hand-derived;
276 = 24·23/2 is the pair count of a 24-net cohort). exp-051
registers **378 unordered pairs** throughout. The 276/378 discrepancy
in the frozen exp-050 does not affect that prereg's bars (they read
M\* and a byte fraction, not a pair count) but should be recorded as
an erratum note by the orchestrator; this draft does not edit any
other file.

## §1 The object

The comparison-key census on the 28-net exp-038 cohort. For a PWL net
f on its certified box B_f = [−M_f, M_f]² and a finite exact-rational
anchor set A, the **order key** of f on A is the induced total
preorder ⪯_f on A (x ⪯ y ⟺ f(x) ≤ f(y), exact Fractions), stored as
two canonical layers (§2.2): the pure **P-key** (ranks +
multiplicities — the record's "induced total preorder" object,
invariant under strictly increasing transforms of f) and the
**V-key** (ranks + exact values — the object that can actually answer
threshold/comparison queries on A, i.e. the record's stored
representation). Cohort-wide questions, all on the 378 pairs:

- **(a) SEPARATION POWER (the primary question):** how many of the
  378 pairs does the order key on A_K separate, vs. the ground-truth
  func_key; the certified **false-tie** list (pairs with equal keys
  but distinct func_keys); the same on the shared sampling grid A_2
  (the kink-tied vs grid Δ is itself a reported output) and, per net,
  the trap-exhibit statistics on A_1 (§2.5).
- **(b) BYTE COST:** the canonical V-key encoding vs. the frozen
  bytes_region column (and bytes_net as secondary), on the
  non-kink-escape denominator with the W-scope bias registered
  (§4).
- **(c) COMPRESSIBILITY (reported, no branch — D8):** per-net
  value-class entropy of the key on A_K and cohort key-class counts,
  with the exp-039 log2 convention.

Cohort: the full 28-net exp-038 cohort (NETS list verbatim: [2, 3, 5,
6, 15, 22, 23, 27, 30, 7, 8, 9, 10, 11, 12, 14, 16, 17, 18, 19, 20,
21, 24, 26, 29, 1, 4, 25], loaded via the frozen
`exp-028 run_fc1.py::random_net` LCG loader, imported unmodified).
No trained differential, no degenerate-family stratum at exp-051 —
follow-up prereg objects only if a branch fires that motivates them
(the exp-050 pattern; bars never pre-committed for unrun strata).

**Epistemic scoping (from the record, binding):** lossless BY
CONSTRUCTION only for threshold/comparison queries ON A; NOT lossless
for the function. Any results layer must carry this sentence.

## §2 The registered instruments

### 2.1 Machinery ground truth

The frozen census machinery is used VERBATIM: `reps.build` (walls,
canonical pieces, pattern tables), `certified_box`, `net_eval`,
the exp-018/exp-017 namespace, imported unmodified. func_key :=
sha256 of the canonical region JSON (FG-P1b convention; the exp-022
precedent: equality of func_keys ⟺ equality of the function on the
CERTIFIED BOX — λ83-anchored, serialization-canonical). New code is
ONLY: exact wall-vertex enumeration inside W (§2.3), key construction,
canonical encodings, and the pair scans — all under §2.6's
re-derivation mandate. The executor must NOT import or copy
`audits/scratch-w2-smoke/w2_smoke.py` (the exp-049/050 hard rule; the
scratch engine had two recorded in-smoke bugs).

### 2.2 The two key layers (pre-committed encodings)

Anchor canonical order: lexicographic (x₁, then x₂) ascending, exact
Fraction comparison — total, deterministic. Rank of anchor a_i:
**r_i := #{j : f(a_j) < f(a_i)}** (ties get equal ranks; the strict
order information lives in the multiplicity/value layers).

- **P-key** (the pure comparison object; separation bars read this):
  `KEYP:<netid>|R:<r_1,...,r_|A|>|M:<m_1,...,m_k>` — m_l the tie-class
  multiplicities in ascending value order, comma-separated decimal.
- **V-key** (the stored representation; byte bars read this):
  `KEYV:<netid>|R:<r_1,...,r_|A|>|T:<v_1*m_1,...,v_k*m_k>` — v_l the
  distinct values ascending, canonical lowest-terms Fraction strings.
  UTF-8 byte lengths recorded. Fixed format, identical delimiters
  across all nets (no encoding slack; second-hand item 5 attacks
  this).

P-key equality implies nothing about values (invariant under
strictly increasing transforms — the §7.3 rescaling control is the
registered witness); V-key equality implies P-key equality. Hence
false ties satisfy ft_P ≤ ft_V (both reported).

### 2.3 The primary anchor set A_K (kink-tied, shared, cohort-canonical)

A_K := sorted exact dedup (lex order) of

  A_K := ⋃_{f ∈ cohort} Vert(f) ∪ {(0,0)} ∪ {corners of W},

where Vert(f) := {p ∈ W closed : p = intersection of two distinct
walls of f} ∪ {p ∈ ∂W : p = intersection of a wall of f with ∂W}, all
computed as exact 2×2 rational solves from the frozen wall lists.
W := [−4, 4]² (the frozen exp-038 comparability box; BOXLO/BOXHI
convention). Rationale (smoke's registered requirement): the anchor
set is tied to KINK STRUCTURE, not the box scale; W-local because
the smoke's witnesses and kink structure are near-field while
certified boxes are huge (M = 81, 595/2, 521/66 on the subsample).
A_K is SHARED across the cohort — required, because a preorder
comparison is only meaningful on a common anchor set (a per-net
anchor set makes cross-net keys incomparable; see §2.5's demotion of
the smoke's reading). Consequences registered honestly: (i) A_K is
COHORT-canonical — each net's key depends on the other 27 nets' kink
points (a representation-caveat flagged in D2, and a reason the
S branch's claim wording is fixed in §5); (ii) A_K is stored once per
cohort; per-net marginal storage is the key string (§4's accounting
reads the marginal). Degeneracies: anchors lying ON walls are
well-defined (f continuous, net_eval exact — the exp-049
anchor-on-wall note); coincident/parallel walls must be flagged by
the solver, never silently dropped (§2.6 law, §10 item 2). Size
contingency: if |A_K| < 20 the kink-tied instrument is
un-adjudicable → forced MIXED (§5).

### 2.4 The shared sampling grid A_2

A_2 := {−4, …, 4}² (81 integer anchors, 9×9 on W, the smoke's grid
rule transplanted from the certified box to the comparability box).
A SHARED set, hence a valid separation instrument — but a SAMPLING
instrument for the function, labeled as such everywhere; its tie
multiplicities are reported per net (the honest 59/81-style column).
The reported Δ(ft_P on A_2 − ft_P on A_K) quantifies what
kink-tiedness buys over a plain grid.

### 2.5 The trap exhibit A_1 (registered NEGATIVE CONTROL of the trap, not an instrument)

A_1(f) := the smoke's per-net 9×9 certified-box grid
(x_k = −M_f + k(2M_f)/8, k = 0..8). REGISTERED FINDINGS OF FACT from
the smoke, to be reproduced exactly (§7.4): massive far-field ties.
Per-net tie statistics (distinct-value count, max multiplicity)
reported as the permanent trap column. DESIGN CORRECTION registered
against the smoke's leg-(a) reading: A_1 grids DIFFER per net (each
net has its own M_f), so "the three order keys differ pairwise" is a
comparison of encodings on DIFFERENT anchor sets — not a separation
certificate and not a valid instrument for the 378-pair question.
A_1 is retained solely as the trap exhibit + reproduction control
(D3).

### 2.6 HARD REQUIREMENT — independent re-derivation (binding)

The executor re-derives the new components (exact wall-vertex
enumeration incl. the degenerate-wall cases; key construction;
encodings) independently with its own self-tests, per the exp-049/050
laws: **(L1)** no `id()`-keyed caches anywhere (content-keyed only);
**(L2)** every degenerate linear-system case (parallel, coincident,
wall-on-∂W) handled by an explicit flagged branch with a self-test;
**(L3)** the self-test battery includes the §7 known-answer controls
end-to-end. Exact Fractions everywhere in reported values; floats
ONLY as clearly-marked decimal renderings of exact values (E-028-d
discipline).

## §3 Registered outputs (per net, all exact)

1. func_key (frozen machinery, verbatim); corroboration join
   against `exp-039 keys-fg-p1b.json` rows for the cohort's net ids
   (fail-loud on mismatch; the join is corroboration, not
   ground truth — the fresh computation is).
2. n_cells, n_walls, M_f; the kink-escape flag (no wall of f
   intersects the closed W).
3. P-key and V-key on A_K (verbatim strings + byte lengths);
   |A_K| and the per-net anchor-value vectors (exact Fractions).
4. P/V keys on A_2; tie statistics on A_2 and on A_1(f) (distinct
   counts, max multiplicity, full multiplicity profile).
5. Pair-level (378 rows): per pair — func_key equality; P-key
   equality on A_K; V-key equality on A_K; P-key equality on A_2;
   if any key separates, a WITNESS (an anchor pair (x,y) with
   f(x) ≤ f(y) but g(x) > g(y), exact values) — a rigorous
   difference certificate.
6. Byte accountings (§4): bytes_V(f), bytes_P(f), bytes_region(f)
   (frozen column, verbatim), bytes_net(f) (secondary), plus the
   per-anchor normalization bytes_V/|A_K|.
7. Leg (c): per-net value-class entropy on A_K (log2, exp-039
   convention) and the cohort key-class collision counts (how many
   of the 28 P-keys / V-keys coincide as encodings).
8. Wall-clock seconds per net and per stage.

## §4 The byte accounting — and the W-scope bias, registered

- Primary comparison: bytes_V(f) vs. bytes_region(f) (frozen formula,
  read first-hand: `16·3·(#pieces + #walls) + 2^{#walls} + 8`), reproduced
  verbatim per net, never recomputed by a new formula. bytes_net(f)
  (= 16·net_params + 16) reported as the parameter-count fallback.
- **Registered bias, carried into any claim layer:** the key side is
  W-scoped (A_K ⊂ W by construction) while bytes_region covers the
  whole certified box — the comparison favors the key on scope. The
  registered mitigation: the per-anchor normalization (output 6) and
  the fixed claim wording (§5): a byte win is a win against the
  incumbent WHOLE-BOX region form, nothing stronger.
- bytes_dag: the H015 record's probe mentions it, but NO bytes_dag
  column exists in the frozen `reps.py` (read first-hand; D7). The
  executor records bytes_dag = N/A unless another frozen column is
  located; the orchestrator should adjudicate the record's mention.
- Denominator discipline (the exp-049/050 law): kink-escape nets
  (affine on all of W — their keys are affine-determined
  weak-content objects) are EXCLUDED from the byte-win-fraction
  denominator, flagged, never silently dropped. If ≥ 5 of 28 nets
  are kink-escapes, the byte sub-adjudication is un-adjudicable →
  forced MIXED (the λ82 no-denominator-games lesson).

## §5 Registered predictions and bars (both ways; DRAFT numbers,
## pre-committed at freeze; no post-hoc refinement without a fresh
## prereg — §27 rule 8)

Denote by P\* := # func_key-distinct pairs (expected 378; verified,
not assumed — a func_key collision is a registered contingency,
below). Let **ft_P** := #{pairs : func_keys distinct ∧ P-keys equal
on A_K} (the certified false-tie count); ft_V likewise (reported).
Let **b** := #{f not kink-escape : bytes_V(f) < bytes_region(f)} /
(28 − #kink-escapes).

- **S — SHARP-AND-CHEAP:** ft_P = 0 AND b ≥ 19/28. Claim wording
  (fixed): "the cohort-canonical kink-tied comparison key
  distinguishes all 378 certified-distinct pairs and its stored
  form is byte-competitive with the whole-box region form." The
  representation leg is LIVE; the finding is the key table + the
  byte comparison + the A_2 Δ.
- **T — TIE-MAP:** 1 ≤ ft_P ≤ 37 AND b ≥ 19/28. Cheap but lossy:
  the certified FALSE-TIE MAP is the finding (which pairs tie,
  with per-pair analysis of whether the miss is anchor-set
  (W-locality) or transform-invariance); the object is demoted to
  "lossy compression with certified tie structure"; the
  orchestrator decides representation status.
- **F — FILTER-ONLY:** ft_P = 0 AND 9/28 < b < 19/28. Sharp but
  not cheap: the key survives as a canonical one-sided distinction
  filter; the storage leg is dead (the exp-050 filter-only
  demotion pattern).
- **K — THE RECORD'S KILLER:** ft_P ≥ 38 AND b ≤ 9/28. "Lossier
  AND bigger": the H015 record's own honesty line fires — park as
  a scoped negative, no frontier.
- **D — SEPARATION-DEAD:** ft_P ≥ 189 (half of 378). The key
  misses ≥ half the certified-distinct pairs: dead as a comparison
  instrument regardless of bytes; park as a negative.
- **M — MIXED (forced):** any other outcome; and FORCED by: any
  §7 gate breach; kink-escape count ≥ 5; |A_K| < 20; any single
  net exceeding the 60 s cost cap; a func_key collision within the
  cohort (the pair is excluded from all separation denominators,
  REPORTED as a machinery-level cohort fact, and the run goes
  MIXED to the orchestrator). MIXED stays MIXED; full per-net and
  per-pair tables; no post-hoc refinement without a fresh-cohort
  preregistration.

Bar-number rationale (flagged, D5): ft_P = 0 is the literal "as
sharply as func_key"; 38/378 ≈ 10% (a filter missing more than 1 in
10 true differences is not a candidate representation); 189 = half
(the honest death of a comparison instrument); 19/28 and 9/28 are
the house thresholds (exp-048/exp-050). Every branch can genuinely
fire: the smoke says nothing about A_K (untested by design — the
smoke tested only box-grids, and its 3-net keys separated, pointing
away from D); the W-scope and |A_K|-size unknowns keep both byte
directions open (the record's own live risk is K).

Exploratory expectation (honesty, no claim): the trap says A_2 will
tie more than A_K; the rescaling blind spot cannot fire within the
cohort (all nets have distinct func_keys, but rescaling-equivalent
pairs would be CERTIFIED false ties — genuinely possible); the byte
side is open with a recorded lean toward "bigger" (rank vectors on
a shared kink-tied anchor set are verbose). The census decides.

## §6 Kill and fold rules (pre-committed)

- K or D → H015 parks as a scoped negative per its own honesty line
  ("the order key is both lossier AND bigger"); findings (the
  certified tie map, trap statistics) preserved frozen.
- No fold into an incumbent frontier is pre-committed (H015 is its
  own family); a negative landing is PARKED with full tables.
- The func_key ground-truth leg is exp-022-anchored machinery, not
  a new claim — no fold arises from it.

## §7 Gates (pre-committed; λ82 + exp-049/050 lessons)

1. **Exactness gate:** every reported value (ranks, values, keys,
   byte lengths, tie counts, entropies) exact-arithmetic; any
   sampling-derived or float-derived value in the results layer is
   a breach. (The INSTRUMENT may be finite/sampling-grade; the
   NUMBERS are exact — the registered distinction, §0.)
2. **Ground-truth gate:** func_keys computed by the frozen
   machinery verbatim; the exp-039 keys-file join must match
   fail-loud where rows exist; P\* verified, not assumed.
3. **Corroboration spot-check (per ≥ 3 nets):** 3 sampled cells'
   affine terms agree with `net_eval` at the cell centroid (the
   smoke's 3/3 check, retained as corroboration only — the frozen
   machinery is ground truth, not the object of validation).
4. **Known-answer controls (scope gates to what can actually fail —
   the λ82 lesson; all expected values HAND-COMPUTED here, the
   exp-050 §13 standard):**

   **7.1 Control nets (constructed explicitly in the frozen
   [2,2,2,1] architecture, confirmed by construction AND exact
   spot evaluation).** C1: W1 = I, b1 = 0, W2 = I, b2 = 0,
   out-weights (1,1) ⟹ c = relu(x₁) + relu(x₂). C2: same with
   out-weights (2,2) ⟹ d = 2c. C3: same with out-weights (1,−1)
   ⟹ e = relu(x₁) − relu(x₂). Structural known-answer: C1 on the
   control box [−1, 1]² has exactly 4 cells and exactly 2 walls
   (x₁ = 0, x₂ = 0) — the exp-050 control, reused.

   **7.2 Control anchor set Ā := {−1, 0, 1}²** (9 anchors, lex
   order; an independent control domain — the control byte counts
   validate the encoding arithmetic ONLY and are not comparable to
   cohort bars).

   **7.3 Hand-computed expected values (derivations shown, in the
   draft, for the second hand to attack):**

   Values of c on Ā (lex order): relu(x₁)+relu(x₂) at
   (−1,−1),(−1,0),(−1,1),(0,−1),(0,0),(0,1),(1,−1),(1,0),(1,1)
   = 0, 0, 1, 0, 0, 1, 1, 1, 2.
   Ranks (r_i = #{j : v_j < v_i}): value 0 → 0 (4 anchors), value 1
   → 4 (4 anchors), value 2 → 8 (1 anchor).
   **Rank vector: 0,0,4,0,0,4,4,4,8. Multiplicities: 4,4,1.**
   - P-key(C1) := `KEYP:C1|R:0,0,4,0,0,4,4,4,8|M:4,4,1`
     — byte count BY HAND: 8 (`KEYP:C1|`) + 2 (`R:`) + 17 (9 digits
     + 8 commas) + 1 (`|`) + 2 (`M:`) + 5 (`4,4,1`) = **35 bytes**.
   - V-key(C1) := `KEYV:C1|R:0,0,4,0,0,4,4,4,8|T:0*4,1*4,2*1`
     — 8 + 2 + 17 + 1 + 2 + 11 (`0*4`,`1*4`,`2*1` with commas) =
     **41 bytes**.

   Values of d = 2c on Ā: 0, 0, 2, 0, 0, 2, 2, 2, 4. Ranks
   IDENTICAL (0,0,4,0,0,4,4,4,8), multiplicities IDENTICAL (4,4,1).
   - **P-key(C2) is CONTENT-EQUAL to P-key(C1) — the registered
     FALSE-TIE control:** two distinct functions (distinct
     func_keys — expected inequality, confirmed by machinery; d's
     affine terms are 2× c's, so the canonical region JSONs differ)
     with identical pure comparison keys. This exercises the
     instrument's FAILURE MODE — the λ82 lesson that a battery
     which only ever sees successes validates nothing.
   - V-key(C2) := `KEYV:C2|R:0,0,4,0,0,4,4,4,8|T:0*4,2*4,4*1`
     — **41 bytes, and NOT content-equal to V-key(C1)** (values
     differ): the V-layer detects what the P-layer cannot.

   Values of e on Ā: relu(x₁) − relu(x₂) at the lex order =
   0, 0, −1, 0, 0, −1, 1, 1, 0. Ranks: value −1 → 0 (2 anchors),
   0 → 2 (5 anchors), 1 → 7 (2 anchors).
   **Rank vector: 2,2,0,2,2,0,7,7,2. Multiplicities: 2,5,2.**
   - P-key(C3) ≠ P-key(C1), V-key(C3) ≠ V-key(C1): **the registered
     SEPARATION control** — the instrument must certify the pair
     distinct, with witness comparison ((0,1), (1,0)): under c,
     values 1 vs 1 (TIE); under e, −1 vs 1 (STRICT) — the preorders
     differ. V-key(C3) :=
     `KEYV:C3|R:2,2,0,2,2,0,7,7,2|T:-1*2,0*5,1*2` — byte count BY
     HAND: 8 + 2 + 17 + 1 + 2 + 12 (`−1*2` = 4 chars, `0*5` = 3,
     `1*2` = 3, two commas) = **42 bytes**. P-key(C3) = 35 bytes
     (same arithmetic as C1).

   **7.4 Trap reproduction controls (provenance-flagged: recorded
   values from the W2 smoke's post-fix scratch engine — the
   executor reproduces them; any divergence is an investigation
   gate, not a silent pass):** on A_1(f) per-net grids — rand02: 25
   distinct values among 81, max tie multiplicity 25; rand11: 9
   distinct, max multiplicity 59; rand25: 21 distinct, max
   multiplicity 30. (The smoke's byte counts 520/284/460 used a
   DIFFERENT encoding (`R:…|T:…`, no netid) and are registered as
   secondary reproduction targets under the smoke encoding only;
   the registered cohort encoding is §2.2's.)

   **7.5 Control battery scope (the λ82 rule):** the battery must
   exercise BOTH outcomes — separation (C1 vs C3) and false tie
   (C1 vs C2) — and the trap reproduction. A battery passing only
   separations validates nothing about ft_P.

5. **Cost gate:** any single net whose full §2+§3 computation
   exceeds **60 s** (single CPU, nice 20) is recorded INFEASIBLE
   with the stage reached; ≥ 1 such net FORCES MIXED. Any net
   within 2× of the cap is flagged regardless.
6. **Void rule:** any assert-class divergence from the frozen
   conventions, or any gate 1–5 breach, voids the affected output;
   re-registration, never silent patching.

## §8 Cost honesty (registered; first-hand sizing where stated)

- Smoke (provenance): order keys < 0.01 s/net; the whole 4-battery
  smoke 0.38 s. exp-049's first-hand sizing for the full
  reps.build-based design: 0.1–0.3 s/net on the smoke nets; exp-049
  ran the 28-net census at seconds scale (exp-049's frozen
  projection ≈ 3–10 s).
- exp-051 adds: exact wall-vertex enumeration (|walls|² trivial
  2×2 solves per net, |walls| ≤ ~30), 378 pair scans (exact
  Fraction vector comparisons), string encodings. Projected: well
  under 1 s/net, whole census < 60 s single-CPU serial at nice 20 —
  LIGHT compute under the CPU policy's seconds-scale clause; the
  60 s/net cap leaves ≥ two orders of margin. The executor reports
  per-net and per-stage actuals.
- The |A_K|-size unknown is a REPORTED first output (its
  computation is itself seconds-scale); the |A_K| < 20 contingency
  is a cost-adjacent design gate, not a compute risk.

## §9 Scope and novelty boundary (from the H015 record's verified
## anchors — binding on any claim layer)

- **Occupied territory (cited, never claimed):** Goodman–Pollack
  order types (point configurations/realizability — not
  function-induced orders on fixed anchors); the Probability
  Ranking Principle (Maron–Spärck Jones lineage — ranks from
  scores; never the induced order as a stored representation) —
  re-anchored per the record's SCAN-AMEND; **Anchor Points:
  Benchmarking Models with Much Fewer Examples, Vivek, Ethayarajh,
  Yang, Kiela, EACL 2024, aclanthology.org/2024.eacl-long.95 —
  bibliographic form PINNED here (the SCAN-AMEND obligation,
  discharged by the drafting lane via first-hand web verification
  of the anthology record); opposite direction (compresses the
  benchmark, not the function); Bayes-sufficient representations
  (arXiv:2606.04045 — the abstract ℓ-sufficiency framing
  neighbor).**
- **The delta (all novelty is scoped to this):** the
  function-induced comparison order on a kink-tied canonical anchor
  set as a STORED representation object with exact byte accounting;
  the certified false-tie census against exact PWL identity
  (func_key); the grid-trap census (A_1/A_2 vs A_K). Worker-grade
  scan verdict stands: scoped-novel at scan level (re-audit before
  any FINDING-level claim, rules 15–17).
- **Classical-math status, BOTH ways (stated as a law):** the
  induced preorder on a finite set is elementary; and **NO
  finite-anchor key can EVER certify functional equality** —
  strictly increasing transforms (the C1/C2 control) and
  differences outside the anchor set are structural blind spots.
  The key is a ONE-SIDED distinction filter + ranking interface,
  forever; func_key (exact PWL equality on the certified box)
  remains the only equality certificate in the programme. No
  results layer may state or imply otherwise.
- **Merge-or-kill honesty (mandated consideration, answered):** the
  EXACT-comparison half of H015's question is already solved by the
  exp-022 func_key machinery, and this prereg USES it as ground
  truth rather than duplicating it — the merge has happened at the
  instrument level. The residual delta (ranking object, filter
  power, byte cost, trap census) is thin but real, seconds-cheap,
  and pre-committed to honest negative branches (K/D). NOT a
  kill-or-merge recommendation: run it as scoped; if K or D fires,
  H015 parks as the record's own predicted negative — a legitimate
  landing.

## §10 Second hand

A NEW λ-number (assigned at launch from the free sequence — NOT any
staged designation; rule 13). Mandated adversarial items:

1. **Soundness lemma:** re-derive independently — differing
   preorders on a shared anchor set ⟹ distinct functions (a
   differing comparison is a rigorous witness); attempt a
   counterexample. Then attack the CONVERSE failure: beyond the
   registered rescaling blind spot, construct (or rule out, for the
   cohort) further false-tie mechanisms — in particular pairs of
   cohort nets that provably agree on all of W (A_K is W-local by
   construction; such a pair is a CERTIFIED false tie no anchor-set
   refinement inside W can fix).
2. **The anchor-set rule:** verify A_K's determinism (frozen cohort
   + frozen walls + exact solves ⟹ unique set); attack the
   degenerate-wall handling (coincident walls, wall-on-∂W, parallel
   walls); verify anchors on walls are handled per the registered
   note; attempt to exhibit a distinct pair A_K provably cannot
   separate.
3. **Hand-recomputation of the §7.3 control tables BY HAND,
   independently of this draft's arithmetic** (the exp-050 §13
   precedent — that freeze caught a control-table sum error); any
   disagreement is a drafting bug to be corrected BEFORE freezing.
4. **Reproduction:** re-run ≥ 3 cohort nets end-to-end; confirm
   keys, byte counts, tie statistics, and the §7.4 smoke
   reproduction numbers exactly.
5. **Encoding attack:** verify the §2.2 encodings are fixed-format
   (no per-net slack); test whether branch adjudication would FLIP
   under a delimiter perturbation (it must not — any flip is an
   encoding-fragility bug); verify bytes_region/bytes_net reproduced
   verbatim from the frozen columns.
6. **Adjudication:** re-adjudicate the branch against the §5 bars as
   frozen; scrutinize the W-scope bias wording (§4) in any
   byte-winning claim; MIXED stays MIXED.

## §11 Design decisions flagged for orchestrator review (the
## D-pattern; every call made on the orchestrator's mandates)

- **D1 — two-layer key.** P-key (pure preorder, the record's
  object) primary for separation bars; V-key (values annotated,
  the actually-storable query-answering object) primary for byte
  bars. Resolves the rescaling definitional trap the smoke did not
  hit: the pure order object is transform-invariant BY DESIGN, so
  false ties on it are honest instrument limits, not encoding
  accidents.
- **D2 — A_K is cohort-canonical (kink-tied, shared, W-local).**
  Mandated by the smoke (kink not box) and by comparability
  (shared anchors). Honest caveat registered: each net's key
  depends on the cohort's kinks; the S-branch claim wording is
  fixed accordingly (§5).
- **D3 — A_1 demoted to trap exhibit.** Per-net certified-box grids
  are NOT a cross-net instrument (different anchor sets per net);
  the smoke's "keys differ pairwise" reading is corrected here. A_2
  retained as the shared sampling instrument; the A_2−A_K Δ is a
  reported output.
- **D4 — func_key as ground truth; the merge answered at the
  instrument level** (§9). The exact-equality question is not
  re-asked; the prereg measures the NEW object against the
  incumbent.
- **D5 — bar numbers:** ft_P = 0 / ≥ 38 (≈10%) / ≥ 189 (half);
  b ≥ 19/28, ≤ 9/28 (house thresholds). Each branch fireable;
  dead branches pre-committed (K, D).
- **D6 — control design:** Ā = {−1,0,1}², nets C1/C2/C3 in the
  frozen architecture, hand-derived expected keys (§7.3), incl. the
  registered false-tie control (C1 vs C2 — λ82: exercise the
  failure mode) and the smoke reproduction controls (§7.4,
  provenance-flagged).
- **D7 — bytes_dag unresolved in the frozen columns** (record's
  mention vs. `reps.py` first-hand read); bytes_region primary,
  bytes_net secondary, bytes_dag = N/A unless located.
- **D8 — leg (c) carries no branch.** No principled both-way bar
  exists for entropy/compressibility at n = 28; attaching an
  arbitrary number would be dishonest. Reported outputs only; the
  record's killer lives on legs (a)+(b), which is the record's own
  structure.
- **D9 — forced-MIXED rules:** gates 1–5 breaches; kink-escape
  count ≥ 5 (byte denominator); |A_K| < 20; func_key collision
  within the cohort; any cost-cap breach.
- **D10 — 378, not 276.** Hand-derived pair count (28·27/2); the
  276 in the orchestrator's brief / frozen exp-050 / H014's record
  is C(24,2) — flagged in §0 for orchestrator adjudication (an
  exp-050 erratum candidate; exp-051's own bars are unaffected by
  that prereg's wording).

## §12 Draft status

This file is a DRAFT for orchestrator review. Nothing is frozen; the
bars and numbers above are DRAFT pre-commitments; freezing (with any
orchestrator edits folded as the frozen text) is an orchestrator act.
Exploratory observations cited (the smoke's trap numbers and 3-net
key separation; the exp-049 sizing) carry NO claim status (GOAL.md
§18) and inform expectation only — the census decides. The drafting
lane's honest overall read, recorded for the orchestrator: the
delta over incumbent machinery is thin (D4); the design's best-case
is a modest representation-interface finding (S/T), its likely-case
is a filter-only or tie-map demotion (F/T), and its worst-case is
the record's own predicted negative (K/D) — all pre-committed so the
census can land honestly in any of them. No STATE.md, hypothesis
file, or other knowledge file was touched by this drafting lane.

## §13 FREEZE LAYER (orchestrator, 2026-11-21 — supersedes the §12
## draft status)

**FROZEN.** Orchestrator review complete, first-hand:

1. **The §7.3 control table: arithmetic errors corrected
   pre-freeze** (the exp-050 §13 precedent, second occurrence — the
   drafter's own §10.3 mandate: "any disagreement is a drafting bug
   to be corrected BEFORE freezing"; the orchestrator re-derived
   every entry by hand):
   - **C1:** the drafted multiplicities (5,3,1) contradicted the
     draft's own (correct) value vector 0,0,1,0,0,1,1,1,2, which
     has value 0 at FOUR anchors and value 1 at FOUR. Corrected:
     multiplicities **4,4,1**, rank vector **0,0,4,0,0,4,4,4,8**.
   - **C2:** ranks/multiplicities "identical to C1's" ✓ (true after
     the C1 correction — transform-invariance); the T-list
     corrected to 0*4,2*4,4*1.
   - **C3:** the drafted value vector (−1,0,−1,−1,0,−1,0,1,0) and
     multiset {−1:4, 0:4, 1:1} were WRONG OUTRIGHT. True values in
     lex order: **0,0,−1,0,0,−1,1,1,0** (−1 exactly at x₁ ∈ {−1,0}
     ∧ x₂ = 1: 2 anchors; +1 at x₁ = 1 ∧ x₂ ∈ {−1,0}: 2 anchors;
     0 at the remaining 5). Corrected: multiplicities **2,5,2**,
     rank vector **2,2,0,2,2,0,7,7,2**, V-key
     `KEYV:C3|R:2,2,0,2,2,0,7,7,2|T:-1*2,0*5,1*2`.
   - All three byte counts (35/41/42) SURVIVE the corrections
     (single-digit-length coincidences), re-verified against the
     corrected strings; the witness ((0,1),(1,0)) and BOTH control
     claims (P(C1)=P(C2) the false tie; P(C3)≠P(C1) the
     separation) stand. The CORRECTED table is the registered
     expected-value set.
2. **D1–D10 ALL APPROVED as drafted** (the two-layer key; the
   cohort-canonical kink-tied A_K with its registered caveat; the
   A_1 demotion to trap exhibit — the smoke leg-(a) correction is
   right; func_key as ground truth with the merge answered at the
   instrument level; the bar numbers; the control design; the
   D8 no-branch leg (c); the forced-MIXED rules; the 378 pair
   count — already adjudicated: dated errata applied to the frozen
   exp-050 prereg and the H014 record; exp-050's registered
   outcomes were unaffected — its scan covered all 378).
3. **Bars CONFIRMED at the drafted numbers:** S (ft_P = 0 ∧ b ≥
   19/28), T (1–37 ∧ b ≥ 19/28), F (ft_P = 0 ∧ 9/28 < b < 19/28),
   K (ft_P ≥ 38 ∧ b ≤ 9/28), D (ft_P ≥ 189), M otherwise + the
   forced rules. Verified as a PARTITION of the outcome space with
   M as catch-all; every branch genuinely fireable.
4. **D7 verified first-hand by the orchestrator:** no bytes_dag
   column exists in the frozen reps.py; bytes_dag = N/A stands
   (the H015 record's mention is a record-level loose end for the
   hypothesis file, not for this prereg). The §4 formula notation
   corrected to 2^{#walls} (matches reps.py::bytes_region
   verbatim: 16·3·(#pieces+#walls) + 2^{#walls} + 8).
5. **Kink-escape convention NOTE (registered):** exp-051's flag
   uses the CLOSED W (consistent with its closed-W anchor set);
   exp-050's used the OPEN W. Both are per-instrument conventions,
   each registered in its own prereg; no cross-experiment
   comparability of that flag is claimed.
6. **Executor-writer mandates (binding):** registered LAUNCHED =
   False; --selftest battery first (launch gates on it); the
   battery MUST exercise BOTH outcomes (the C1/C2 false tie AND
   the C3 separation) AND the trap reproduction AND — the exp-050
   attempt-1 lesson, now twice-learned — END-TO-END cases for the
   PRODUCTION calling paths (the pair scan, the key/byte
   assembly), not just isolated units; independent re-derivation
   of the wall-vertex enumeration and key construction (L1/L2/L3;
   no w2_smoke import); exact Fractions everywhere; the |A_K| < 20
   and func_key-collision contingencies coded as registered;
   per-stage timing; 60 s/net cap.

Executor: to be written per the house pattern — the launch is a
separate orchestrator act after writer review (the exp-049/050
pattern, both crash lessons included).

## §14 ERRATUM + ADJUDICATION LAYER (orchestrator, 2026-11-21 —
## dated layer, NO retro-edit; PRE-LAUNCH: no census data exists;
## the exp-050 §5-gap-fill precedent)

**The §3 item 1 / §7 gate 2 corroboration join is structurally
impossible as drafted — caught by the executor-writer lane BEFORE
any code was written (it STOPPED rather than guess; nothing was
written; the stop was exactly the registered good outcome).**

1. **First-hand evidence (orchestrator, re-verified with exp-039's
   own sha convention verbatim — `json.dumps(sort_keys=True,
   default=str)` → sha256 of `reps.build(net)["region"]` — against
   the frozen exp-028 cohort loader):** the exp-039
   `keys-fg-p1b.json` is the FG-P1b 10,000-net ENSEMBLE — a
   different generator family (random W1, LCG seed 20261120, values
   mod 5−2) from the 28-net exp-038 cohort (W1 = I, LCG seeds
   1000k+7, values mod 25−12). The netid-keyed join matches **0/28**;
   and NO cohort func_key appears anywhere in the file's 10,000-row
   value set (**0/28**). The drafted "rows for the cohort's net ids"
   were ensemble indices conflated with cohort ids — a drafting
   error by the H015 drafter lane, propagated through the freeze
   review (the orchestrator verified the §7.3 control arithmetic but
   not the join target's provenance — honest review gap, second of
   the wave).

2. **Disposition — the join is RE-REGISTERED (not forced, not
   voided):**
   - **(i) The join is RETAINED as a NEGATIVE CONTROL:** the
     executor runs it and records the match count as a REGISTERED
     OUTPUT with EXPECTED value **0/28** (the families differ by
     construction). A nonzero count is an INVESTIGATION GATE —
     report it (it would be a cross-family function-level
     collision, a machinery-level cohort fact per the §5
     contingency style); never a silent pass or a gate failure.
   - **(ii) The corroboration ROLE transfers to an EXHAUSTIVE
     content check:** gate 3 is UPGRADED from a 3-cells/≥3-nets
     spot-check to **EVERY net × EVERY full-dim cell** of its
     certified region — the built affine term must match net_eval
     at the cell centroid, exact (28 nets × ≤ ~9 cells;
     seconds-scale; strictly stronger for the gate's purpose —
     catching a broken loader/build — than an external sha
     equality on a different family).
   - **(iii) Serialization-canonicality self-check:** each net's
     func_key must be byte-stable under an independent
     re-serialization pass (fresh json.dumps sort_keys on the
     re-read region structure).
   - **(iv)** Gate 2's remaining semantics unchanged: P\* is
     verified, not assumed; the fresh computation remains ground
     truth; the fail-loud join implementation itself gets its
     battery case (it must correctly report "no match" — a join
     that can only say "match" is untested).

All other registered text stands. The executor-writer mandate is
otherwise unchanged; the lane CONTINUES (same session) with this
layer as binding.

## §15 ERRATUM LAYER (orchestrator, 2026-11-21 — the λ78 C2
## spill-over; dated layer, NO retro-edit; binding on the second
## hand and every successor)

**The §2.1 func_key description's biconditional is WRONG in one
direction.** The registered wording "equality ⟺ equality of the
function on the CERTIFIED BOX" holds only as ⟹: func_key EQUALITY
certifies on-box functional equality (same region JSON ⟹ same
function, by region soundness). The converse FAILS: λ78 (the
FG-P1 second hand, first-hand re-verified by the orchestrator)
proved equal functions can carry DIFFERENT func_keys — the region
JSON is a construction-dependent decomposition (net-specific
certified box; construction-order dependence), not a canonical
form. So **func_key INEQUALITY certifies NOTHING** (it can split
equal functions); func_key-based "distinct pairs" counts are
class counts, upper bounds on true function-class distinctions.

**This exp-051 landing is UNAFFECTED:** every one of the 378
pairs carries a DIRECT functional-difference certificate
independent of func_key — the pair-table witnesses (exact
differing values at shared anchors; and for the C1/C2-type
rescaling mode, the value witnesses) — so P* = 378 holds on
direct evidence, not on func_key distinctness. The §14 join
negative-control reading also survives: a func_key MATCH still
implies equality, so "a nonzero join count would be a genuine
cross-family collision" remains sound. The func_key-collision
contingency (§5) remains meaningful in the safe direction
(collision ⟹ equal function, still worth reporting).

Binding on successors: any future instrument that uses func_key
as a DISTINCTNESS certificate must be corrected the same way;
func_key may serve as an EQUALITY certificate only.

## §16 ERRATUM LAYER (orchestrator, 2026-11-21 — the λ87 second
## hand ACCEPT, CATCH-1 + NOTE-1; dated layer, NO retro-edit)

λ87 (audits/critique-l87-exp051-comparison-key-census.md) ACCEPTED
the landing (deterministic replay identical; three-layer repair
audit confirmed both halves of the orchestrator's strengthening
critique by red/green; fully independent engine reproduced 28/28
nets' keys/values/bytes/func_keys and ft_P = ft_V = ft_P(A_2) = 0;
the 605-byte minimum gap; trap numbers exact; counterexample
search empty). Two registered dispositions:

**CATCH-1 (latent, non-firing, fail-loud): the D3 order-witness
existence lemma is FALSE in general.** "A P-key separation implies
an order witness exists" fails: counterexample (machine-verified
by the orchestrator) f = (0,1,2), g = (0,1,1) — rank vectors
(0,1,2) vs (0,1,1) separate, but NO pair (x,y) has f(x) ≤ f(y)
∧ g(x) > g(y). The executor's witness search would CRASH (an
uncaught assert) on such a pair rather than misreport; it did
not fire (all 378 pairs on this cohort have order witnesses).
Pin for successors: the order-witness search must be guarded —
when P-keys separate but no order witness exists, the pair is
separated by a RANK-STRUCTURE difference only, and the recorded
certificate is the value-witness form; no assert may depend on
the false lemma. **No edit to the landed artifacts is demanded;
the registered outcome stands.**

**NOTE-1 (latent, unpinned in the frozen text): the K∩D bar
overlap** (ft_P ≥ 189 ∧ b ≤ 9/28) is resolved D-FIRST in code.
Pinned retrospectively as the registered reading (identical kill
semantics either way — D at ≥189 fires before K's both-conditions
test; non-firing on this cohort).
