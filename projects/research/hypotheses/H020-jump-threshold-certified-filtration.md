# H020 — The jump-threshold filtration: certified-approximate canonical
## skeletons (wall-subsegment deletion with exact sup-distance
## certificates, no fitting, no probe data)

Status: **SEEDED (registered)** — orchestrator ADJUDICATION 2026-11-21
late (creative wave 3, λ98, fired 2026-11-21 per GOAL.md §7/§28 rule
14; exploratory per GOAL.md §18 — not a research result; adjudicated:
PROMOTED from SEEDED-DRAFT after first-hand review — see the
adjudication layer in audits/lambda98-creative-wave3/report.md; the
pre-committed H004-adjacency question is RULED: NO FOLD — the delta
(canonical projection of the exact representation, no fitting/search)
is sufficient; H020's zero-jump join results feed H004's development
when both develop). Family: **certified approximation
(ε-exact hybrid)** — outside the pure exact-representation family; a
MEDIUM-risk candidate. Seeded by exp-041/D023 (functional extents,
dead walls, coupon census), the Kahlert–Chua jump formalism [C-28],
and λ92's non-kink strata.

## Central insight

exp-041/D023 measured that the wall-line arrangement OVERSHOOTS the
function's kink structure in a fully quantified way: 2/154 walls are
dead (zero jump everywhere, verified exactly — experiments/
exp-041-fg2-jumpvector-skeleton/README.md l.35–41), piece-merge
(zero-jump subsegments ON functional walls) fires on 28/28 nets
(l.44–59, l.201–215), a third of wall extent carries no jump
signature (F7 census, l.123–144), and the three coupon-model misses
concentrated exactly at the smallest functional extents (l.216–257).
λ92 says the same from the parameter side (A==B non-kink classes: f is
affine across a coincident line). So the walls of a net are canonically
WEIGHTED by exact per-subsegment jump data ([C-28]: the function-side
jump object is Kahlert–Chua's), and — the candidate's mechanism — the
sup-distance induced by deleting a wall's small-jump subsegment is
computable in closed exact form: the induced error is bounded by
|jump-normal component| × (perpendicular reach into the adjacent
cells), every factor an exact rational from the arrangement, and the
true sup of the difference (a PWL function) is attained at a vertex of
the refined complex — the existing zero-certificate machinery's vertex
enumeration. This yields a canonical CERTIFIED-ε hierarchy between
"exact" and "empirically accurate" with no fitting, no search, no
probe batch: the tier the compression literature visibly lacks.

## The proposed representation (the mathematical object)

For a net f with certified wall arrangement on box B and per-wall
subsegment jump data (the frozen census objects):

**The jump-threshold filtration** := the family {(f_τ, d_τ)} where, at
tolerance τ (a rational grid value, preregistered):
- f_τ is the canonical coarsening of f: every wall subsegment whose
  jump magnitude is < τ (including all zero-jump extents) is glued
  (deleted as a kink), the induced complex re-glued per the
  equal-term criterion (the λ92-registered gluing semantics), with
  f_τ defined on each coarsened cell by the deletion operation —
  candidate definitions, to be pinned at derivation: (D-i) explicit
  hinge-subtraction (subtract the deleted subsegment's jump term;
  exact PWL operation) vs (D-ii) affine re-interpolation on the
  coarsened complex at its vertices. D-i and D-ii coincide on
  zero-jump extents (d_τ = 0 exactly) and may differ for small
  nonzero jumps — a definitional risk flagged below.
- d_τ := sup_B |f − f_τ|, computed EXACTLY (the difference is PWL;
  vertex-sup via the refined complex).

The object is the FILTRATION (the whole curve τ ↦ (#walls, #pieces,
d_τ)) plus any single chosen (f_τ, d_τ) as a stored certified-
approximate representation.

## Mechanism (what structure is exploited, and what it buys)

- **Interpretability:** a certified "main skeleton at resolution τ":
  the claim "these kinks matter more than τ" is exact and
  machine-checkable, not visual; the τ-skeleton is precisely the
  structure a bounded-resolution observer can see (exp-041's coupon
  census gives the detection side; the certificate gives the
  faithfulness side).
- **Boundary theory (§27 leg ii, the primary goal-leg):** the per-net
  trade-off curve (walls removed, pieces removed) vs d_τ is the
  when-is-exactness-cheap boundary made constructive — a net whose
  curve drops steeply has cheap approximations and expensive
  exactness; the curve shape is a new per-net invariant.
- **Storage (scoped, tiny nets):** at a chosen tolerance, the
  τ-skeleton's byte count vs bytes_region — decoration removed WITH a
  certificate instead of an entropy argument (H007's decoration gap
  becomes certified-prunable or certified-irreducible).

Scope: [2,2,2,1]–[2,4,2,1] exact-Fraction nets, boxes [−2,2]²/[−4,4]²,
frozen cohorts (exp-038 28-net, exp-024 45-net) and the stored exp-041
subsegment data. NO inference-efficiency claim at trained scale (§27
binding amendment — the compute currency here is certified error, not
speed).

## Relevant prior work + suspected novelty (§29-style, scan-grade)

1. **Region-reduced ReLU networks** (arXiv:2609.31380, 2026;
   websearch 2026-11-21): stabilizes and merges neurons to REDUCE
   LINEAR REGIONS, accuracy checked empirically on probe batches with
   error compensation. Delta: H020 operates on the FUNCTION's kink
   complex (canonical, architecture-agnostic), no probe data, no
   fitting — and carries exact rational sup-distance certificates.
2. **LEO / equivalent-and-approximate transformations**
   (arXiv:1905.11428; arXiv:2001.00218; websearch 2026-11-21):
   exact (lossless) removals of stable units, local equivalence on a
   domain; their "global linear approximation" tier carries no
   certificates. Delta: H020 is the certified-ε tier BETWEEN exact
   equality and empirical approximation — exactly the gap they leave
   open, filled with exact constants.
3. **Internal — H004 (distill-to-structure, certified sup-residual
   per cell):** the nearest internal neighbor and the anticipated
   orchestrator question. Delta (pre-committed): H004 FITS a separate
   surrogate family and certifies the residual; H020 PROJECTS the
   canonical exact representation itself (delete subsegments of
   walls) — canonical, no search, immediate inheritance of the
   gluing/vertex machinery. If the orchestrator judges the delta
   insufficient at the filter, this record pre-commits to folding
   into H004's development rather than contesting it.
   Also recorded: the self-simplifying machine (arXiv:2012.01293 —
   prune small-output-weight neurons, re-fit; empirical); internal
   [C-26] (arXiv:2410.04907 — convex coarsest complex, exact-equality
   based coarsening, not certified ε). Verdict: **scoped-novel at
   scan level** — certified-ε simplification of a PWL function's own
   kink complex with exact closed certificates appears unclaimed;
   worker-grade, first-hand re-audit owed.

## Required assumptions

1. The deletion operation is CANONICAL: D-i/D-ii must either
   coincide or a principled choice must exist (the main technical
   risk; on the zero-jump stratum both give d = 0, so the risk is
   confined to small-nonzero jumps).
2. Exact vertex-sup computation is available at [2,4,2,1] scale
   within the seconds–minutes budget (existing machinery; the exp-054
   cost lesson says beware pathological nets).
3. τ-grid preregistration (canonical rational values; no post-hoc τ
   tuning to flatter curves — §20 discipline).
4. Wall/jump data is the λ92-correct canonical set (same companion
   screen as H019).

## Expected failure cases

- Non-canonicity for nonzero jumps (D-i ≠ D-ii with no principled
  fix → restrict to the zero-jump stratum: then H020 = the piece-merge
  census restated as d = 0 gluing — real but much smaller; the record
  self-demotes).
- Degenerate trade-off: no useful middle tier (any nonzero deletion
  costs d ≫ jump — the curve jumps from exact to gross; the
  certified-approximation family is empty in practice).
- The most decorated nets (e.g. net 11, functional-extent fraction
  0.303) may be decoration-RICH but jump-POOR: pieces vanish only at
  large d.
- H004-adjacency ruling (see prior work item 3).

## Cheapest falsifiable test (seconds–minutes; frozen artifacts only)

(a) **The zero-jump join (nearly free):** for every zero-jump
subsegment in the stored exp-041 per-subsegment data, perform the
glue and verify d = 0 EXACTLY — a pure join, no new geometry; the
piece-merge census becomes a constructive simplification count.
(b) **The definitional probe (decisive):** net 2 wall 4 (the cohort's
rank-1 coupon wall, ℓ_func = 1.0, full 8.0 — l.221–224): compute the
exact d under D-i and D-ii for its deletion; if they differ, the
non-canonicity risk is confirmed and recorded at seed.
(c) **One trade-off curve:** net 11 (min extent fraction 0.303) — the
full τ-curve over its walls, seconds-scale. Kill condition visible
in seconds: (a) fails on any subsegment (the glue is not exact —
machinery conflict), or (b) shows definitional divergence with no
principled tie-break, or (c) shows the curve is a two-point jump
(no middle tier anywhere).

## Support / weaken / refute

- Support: (a) 100% clean zero-jump join + (b) canonical deletion +
  (c) a nontrivial middle tier (e.g. ≥ 30% of pieces removed at
  d_τ ≤ a small fixed fraction of the box-scale function range) on at
  least one net.
- Weaken: zero-jump stratum only (self-demoted scope — a certified
  piece-merge census + negative on the middle tier).
- Refute: a wrong certificate (machine-checked grid point with
  |f − f_τ| > d_τ — the certificate machinery's own failure), or
  (a) fails.

## Broader consequences if it succeeds

The programme's first certified-approximate representation tier,
bridging the exact family and the §28 outside-the-family mandate with
a new currency (exact certified error). The trade-off curves are the
constructive form of the when-is-exactness-cheap boundary theory; the
τ-skeleton at the observer's detection resolution is the
representation ALIGNED with what passive probes see (exp-041's
coupon model), closing the loop between the identification lane (H003/
H012) and the storage lane with an exact object. If it fails, the
negative is itself boundary-theoretic: the exact representation's
decoration is certified-irreducible at every tolerance — sharp
evidence for H005/H007-style storage floors.

## Not a rehash

Not H004 (no surrogate family, no fitting — canonical projection of
the exact rep; fold pre-committed if judged adjacent); not H006
(jump-sheaf stores the exact function; H020 stores certified
coarsenings); not H007/H005 (entropy floors vs certified curves);
not H012 (identification cost, not representation); not exp-041
(measurement vs representation family); not the region-reduction
literature (kink-complex side, canonical, certified).

---

## DATED RESULTS LAYER 2026-11-21 (night): part (a) zero-jump join — 100% CLEAN, 231/231, first-hand

Run: audits/scratch-h020-zeroseg-join/h020_zero_jump_join.py
(seconds; pure join against the frozen exp-041 artifacts). Each of
the 28 cohort nets reconstructed through the PRODUCTION PATH
(fc1.random_net, the pinned exp-038 stream) and its rep rebuilt;
the stored wall lists reproduce the rebuilt rep wall lists EXACTLY
IN ORDER (an additional order-level byte-join certificate, J1,
28/28). For EVERY stored zero-jump subsegment (any_nonzero ==
False — identification cross-checked: the per-wall counts
n_zero_jump_subseg match the any_nonzero=False census exactly on
every wall of every net):

- J2: the subsegment midpoint's other-wall sign pattern identifies
  both adjacent cells in the rep table (both patterns present),
- J3: the gradient jump RE-DERIVED from the rep's own affine terms
  is EXACTLY (0,0) — independently confirming exp-041's stored
  zero-jump census entry, and
- J4: the two adjacent cells' affine terms are FULLY IDENTICAL
  ((t0, t1, tb) all equal) — so the glue is a certified no-op:
  the coarsened representation computes the same function,
  d = 0 EXACTLY (two affine pieces agreeing in gradient and on a
  shared segment are the same function).

**RESULT: 231/231 zero-jump subsegments across 28/28 nets verify;
0 failures.** The registered kill condition (any subsegment fails ⟹
machinery conflict) does NOT fire. The piece-merge census is
confirmed a CONSTRUCTIVE SIMPLIFICATION COUNT: every measured
zero-jump extent is exactly deletable with no function change.
Parts (b) (the definitional probe: net 2 wall 4, the rank-1
coupon wall, D-i vs D-ii) and (c) (net 11's full τ-curve) remain
owed. Seed grade; no FINDING-level claim made.

---

## DATED RESULTS LAYER 2026-11-21 (night): part (b) definitional probe — NON-CANONICITY CONFIRMED AND QUANTIFIED; part (c) — the canonical τ-curve is a two-point jump BY DEFINITIONAL NECESSITY; H020 self-demotes to the zero-jump stratum per its own Weaken clause

**Part (b) run:** audits/scratch-h020-zeroseg-join/
h020_definitional_probe.py — P1–P5 ALL PASS at exact arithmetic
on net 2 wall 4 (x = 5/3; subsegments [−4,2] zero, [2,3] zero,
[3,4] NONZERO with jump (11/6, 0); the partial-extent coupon
wall, ℓ_func = 1.0 of 8.0):

- The two adjacent cells across the functional extent: patterns
  0110000/0110100, pieces A_L = ((0,−55/18), 55/6), A_R =
  ((11/6,−55/18), 55/9); jump affine A_R − A_L = (11/6)(x−5/3),
  vanishing on the line (continuity exact-checked).
- **D-ii is NOT WELL-DEFINED**: the coarsened cell C (arrangement
  minus wall 4; pentagon with vertices (−4,3), (5/3,3),
  (395/174, 195/58), (73/33,4), (−4,4) — note wall 6, not wall 5,
  binds the top-right; the orchestrator's first-pass hand
  derivation had this WRONG and the machine caught it) admits NO
  affine function interpolating f's five vertex values (exact rank
  certificate; e.g. the candidate through the three left-part
  vertices fails the other two).
- **D-i (hinge subtraction) does not define a coarsening either**:
  the global form f − (11/6)max(0, x−5/3) is continuous but
  retains a PHANTOM KINK of exactly 11/6 across x = 5/3 on the
  ZERO-jump extent (verified at y = 5/2: f's own jump there is
  (0,0)); the local truncated form is discontinuous at the
  strip's side boundaries (by argument).
- **The coarsening choice is quantified**: left-extension
  (g = A_L) gives d = 385/348; right-extension (g = A_R) gives
  d = 187/18; spread ratio 986/105 ≈ 9.4×.

**Part (c) reading (machine-supported by the stored net 11 wall
data):** all three of net 11's functional walls are PARTIAL-EXTENT
(each has one zero-jump and one nonzero-jump subsegment) — the
cohort contains NO full-extent functional wall, so every τ beyond
the zero-jump stratum enters the (b)-confirmed non-canonical
territory. The canonical τ-curve is therefore a two-point jump BY
DEFINITIONAL NECESSITY (the middle tier is UNDEFINED, not absent);
the registered kill phrasing "two-point jump with no middle tier"
fires in its defanged form.

**VERDICT AT SEED (per the record's own pre-registered fix and
Weaken clause):** H020's general-τ filtration is NOT canonically
definable with the registered D-i/D-ii — both fail on
partial-extent walls. The pre-registered principled tie-break
applies: RESTRICT TO THE ZERO-JUMP STRATUM, where part (a)
certified d = 0 exactly on 231/231 subsegments. H020 SURVIVES
SELF-DEMOTED: its canonical content = the constructive
simplification count (the piece-merge census made constructive),
feeding H004's development as registered. A principled future
candidate noted but NOT adopted at seed: the minimax affine
coarsening (f_τ|C := argmin_g sup_C|f − g|, computable exactly
via the refined-vertex LP structure) would make the middle tier
canonical — a derivation obligation, not a claim. Negative result
recorded honestly; seed grade.

---

## DATED §29 RE-AUDIT ADJUDICATION LAYER 2026-11-22 (early hours): C-ZEROJUMP anticipated-as-operation (census stays a measurement credit); C-NONCANON a definitional note with a CLASSICAL explanation — the self-demotion confirmed; no FINDING

Full re-audit: audits/lambda102-h018-h020-novelty-reaudit/report.md
(λ102, worker) + orchestrator adjudication appended there (ACCEPT
in full; every decisive Kahlert–Chua locator spot-checked by the
orchestrator against the primary-text extraction — including the
deletion/coarsening keyword search, NEGATIVE). Verdicts binding
henceforth:

- **C-ZEROJUMP — ANTICIPATED as an operation from three
  independent directions:** [C-26] the convex coarsest complex
  (function-side exact-equality coarsening — the record's own
  registered neighbor); LEO (Serra–Kumar–Ramalingam 2020 —
  lossless removal of provably-null units, the same exactness
  tier, parameter-side); classical knot removal's zero-error
  special case with necessary-and-sufficient removability
  conditions (Lyche–Mørken 1987; Tiller 1992; Eck–Hadenfeld
  1995). The datum of record — the first-hand exact-rational
  verification (231/231 subsegments, 28/28 nets, the J1 byte-join
  and J2–J4 exact checks) — is a MEASUREMENT/VERIFICATION credit
  feeding H004's development, at seed grade, not mathematics.
- **C-NONCANON — NOVEL as a recorded negative but COROLLARY-GRADE;
  a definitional note, not a FINDING.** The Kahlert–Chua machinery
  (ERL M89/32) REPRODUCES the obstruction rather than resolving
  it: their machinery parametrizes the partial-extent kinks
  exactly (Lemma 4's per-boundary g-sums with the sector-switching
  jump decomposition); their Eq. (15) closed-path global
  continuity condition decides realizability of modified jump
  data, and the "delete one wall, freeze the rest" coarsening
  violates it on a closed path crossing the deleted wall once —
  the D-i phantom kink and the D-ii rank certificate are two
  faces of the same Eq.-(15) violation, derivable inside the
  classical formalism; their g-terms are interaction terms, so
  term deletion is a well-defined representation edit that is NOT
  a single-wall coarsening; and the successor M90/26 records the
  general modification-non-isolability ("a modification there
  cannot be isolated in general, but might require 'corrections'
  in other terms of the representation") — of which the D-i
  phantom kink is a function-side instance. But NO source in the
  line poses the coarsening question: the D-i/D-ii two-sided
  ill-posedness with the exact rank certificate and the
  quantified 9.4× spread is un-stated anywhere found. The spline
  line supplies the canonical fix: the classical
  best-approximation strategy (Lyche–Mørken 1987 knot removal
  within a certified tolerance) — the τ-filtration's classical
  HOME — confirms the obstruction is definitional (an artifact of
  the two REGISTERED naive definitions), not an impossibility of
  canonical coarsening as such.
- **Binding credit lines (§14/§17, wherever the zero-jump glue or
  the obstruction is mentioned):** Lyche–Mørken 1987 (knot
  removal within certified tolerance — the τ-filtration home and
  the zero-error special case); [C-26] convex coarsest complex;
  LEO 2001.00218/1905.11428; Kahlert–Chua ERL M89/32 (Eq. (15),
  Lemma 4) + M90/26 (modification non-isolability); Plate et al.
  2609.31380 (the lossy region-reduction contrast).
- **Forward obligation sharpened:** if the minimax affine
  coarsening (argmin_g sup_C |f−g|) is ever derived, it MUST be
  positioned as the classical best-approximation strategy
  (Lyche–Mørken 1987) specialized to the arrangement setting, with
  the refined-vertex exact computation as the only new mechanics.
  The self-demotion to the zero-jump stratum is CONFIRMED as the
  right call. No FINDING is registered from H020.

---

## DATED DISCHARGE LAYER (the minimax affine coarsening derivation obligation — DISCHARGED; per λ108, adjudicated 2026-11-21 afternoon): the certified middle tier is REAL, exact, and graded

The registered future derivation obligation ("if the minimax affine
coarsening is ever derived, it MUST be positioned as Lyche–Mørken
1987's best-approximation strategy specialized to the arrangement
setting, with the refined-vertex exact computation as the only new
mechanics") is DISCHARGED by λ108 (audits/
lambda108-minimax-coarsening/, adjudicated ACCEPT after first-hand
orchestrator re-verification: an independent hand re-derivation of
the witness solution and a full machine re-run, all bars PASS):

- **Well-posed where D-i/D-ii both failed:** on the partial-extent
  deletion cases (the frozen witness net 2 wall 4), the minimax
  affine coarsening f_τ(C) := argmin_{g ∈ Aff(C)} sup_C|f−g| EXISTS
  (Thm 1), reduces to a finite exact rational LP via the
  refined-vertex lemma (Lemma 2 — the sup is attained on V(C):
  cell vertices + deleted-wall crossings; the ONLY new mechanics),
  has a UNIQUE CANONICAL VALUE always (Thm 3), and a UNIQUE argmin
  on the witness and generically (three non-collinear extremal
  refined vertices; Thm 4(ii)); non-uniqueness is real exactly on
  the characterized collinear-extremal stratum (Aff(C) is not Haar
  in 2D; the constructed M7 instance exhibits the full argmin
  segment) — the value canonical, the argmin representative
  conventional ONLY on that stratum (the λ103 BAR-MIXED pattern).
- **The witness values (exact):** d_τ(C) = 6545/13092 ≈ 0.4999;
  argmin g*(x,y) = (385/2182)x − (55/18)y + 122705/13092;
  machine-certified dual weights (1, 0, 734/105, 17/5, 986/105) —
  the 986/105 spread ratio reappearing in the certificate; 1,675
  fresh points, two engines, 0 disagreements. The naive 9.4×
  spread [385/348, 187/18] is an ARTIFACT of the two registered
  naive definitions: the canonical coarsening beats the better
  naive endpoint by 1091/493 ≈ 2.213×.
- **The τ-curve (net 2, frozen census conventions):** a graded
  per-wall envelope (0,0) → (1/4, 3/28) → (11/6, 6545/13092) →
  (55/18, 55/72) → (11/4, 55/72); all six on-box walls are
  CK-const and partial-extent (consistent with part (c)); the
  off-box wall is free on the data box. The zero-jump stratum is
  the τ = 0 ENDPOINT of the same filtration by construction
  (14/14 subsegments verify the no-op glue at d = 0) — part (a)'s
  census (231/231) is thereby incorporated into the canonical
  step function rather than sitting beside it.
- **Positioning (binding, verified verbatim against λ102's
  VERIFIED-TEXT-RENDER):** Lyche–Mørken 1987's knot-removal
  best-approximation strategy, specialized to the arrangement
  setting; the classical zero-error removal tier (Tiller 1992,
  Eck–Hadenfeld 1995) is exactly our zero-jump stratum.

**Status consequence:** the C-NONCANON definitional note is
RESOLVED — the obstruction it recorded is an artifact of naive
freeze-others constructions, and the canonical coarsening exists
with the exact values above. H020's remaining registrable content
is unchanged (the zero-jump census credit + this discharged
canonical-filtration result). OPEN (flagged, not owed): the JOINT
multi-wall deletion levels — the whole-box minimax affine (~39
refined vertices; leaves the seconds-scale exact-enumeration
budget) — the natural next computation if the filtration is ever
pushed to the box scale.

**DATED DISCHARGE 2026-11-22 (λ237 / unit 253, adjudicated ACCEPT at
the machine record):** the flagged OPEN question is ANSWERED —
**CONFINED (B)**: on the frozen 28-net cohort at the 1/16 certified
gate, the joint ladder sheds a median 1/14 ≈ 7.1% of walls (range
0–1/2), only 2/28 nets reach 3-wall deletion, and 14/28 shed nothing
(all 14 lack free walls). The certified ε-tier is SINGLE-WALL-DEEP,
and joint multi-wall deletion is NOT max-additive (rand01 k=2: joint
19/10 vs max-single 121/828 — a 13× interaction blowup): box-scale
filtration does not unlock a cohort compression law at this gate.
Record: audits/lambda237-multwall-compression/ (prereg 3f85287;
executor+smoke 87f48d0; run 4e90aab; orchestrator adjudication in the
LEDGER + report, incl. one dated prose correction: 14/28 no-shed
nets, not 12). H020 is now fully discharged.
