# Exp-016 analysis: the fourth ε₂-invisibility mechanism exists

Run: 2026-11-18. All six registered predictions PASS (README §9,
results/results.json). Machine time 0.10 s; 3,968 exact-rational stage
checks; cross-validated against exp-015 transports() verbatim.

## 1. The question and its answer

**Q-E2** (exp-015 erratum E-2, STATE finding 19): do output-dead
interior-cut rows — rows read with output weight 0 whose sign cuts
parent-region interiors with dimension-symmetric sides — constitute a
FOURTH ε₂-invisibility mechanism, beyond the census's three
(form-vanishing, duplicate, forced-sign)?

**Answer: YES.** D4's dead row (reading (1,−1), bias −3, under the
always-active u₁ = x₁+3) has form x₁ at parent (1,0) and x₁−x₂−1 at
(1,1): genuine interior cuts, dim-symmetric sides, non-vanishing, not
duplicate, not forced — and its t₁-flip ε₂ = (1,0) is certified at
BOTH levels with identity parent-maps. No bloom co-occurs anywhere:
the mechanism stands alone. This is the first *pure* instance in the
programme; every previous invisible-row instance worked through one
of the three census mechanisms.

**Answer: NO in the fully-cutting minimal class** ([2,2,2,1], W1 = I,
both u's cutting): Claim A (README §5, corrected by erratum E-3) —
at the all-inactive parent every row equals its bias c_j; if c_j ≠ 0
the row is forced and no parent can force the opposite sign (every
parent's closed region contains points where z_j = c_j — the corner
argument), so the flip is unmirrorable; if c_j = 0 the mixed-parent
profile is forced-with-segment (dim 1 vs 2 asymmetry) and the only
T2-competing parent-swap dies at T3 unless the output form is x₁↔x₂-
symmetric at mixed parents, impossible unless the live row reads
nothing. E-3 (self-caught same day by the B16 adversarial search,
630 exact candidates): the originally registered exemption list
("form-vanishing at every parent or duplicate") was incomplete —
the D1-PATTERN compound (bloom at some parents +
forced-with-segment at the others, T2-passage via the mixed-parent
swap, then T3-killed unless the terminal is constant) is a third
escape; but the PURE mechanism (a row that is a genuine interior
cutter at EVERY feasible parent with a T2-admissible flip) never
occurred: 615 no-flip, 15 hits all the D1-pattern compound, 0
pure. Status: **conjecture-grade** (hand argument + the 630-
candidate search; the airtight part is the corner argument; full
formal proof OPEN — logged as a mini-project). Consistency check:
all exp-015 census nets have b2 = 0, so the census universe could
not have contained a pure instance — explaining why the mechanism
surfaced only in erratum E-2's question, never in the data.

[2026-11-19 dated correction, erratum E-4: the escape
classification here ("15 hits all the D1-pattern compound" as the
ONLY non-census escape) is incomplete — a THIRD escape, the
ANTI-SIGNED STRICTLY-FORCED PAIR, exists in-class and transports
at both certificate levels with NON-CONSTANT f (machinery-verified,
29/29; see exp-016 README §5 for the full E-4 text and the
artifacts in audits/exp016-E4-antisigned-pair/). The pure-mechanism
impossibility and the corner argument stand.]

## 2. What the round-1 falsification taught

My original hand model for D1–D3 was wrong in a *systematic* way: I
kept active-branch row forms at parents where the row's inputs were
inactive — but a row reading inactive u's is the ZERO form there
(σ kills the inputs), including LIVE rows (D1's live row blooms at
(0,0); D2's too). At mixed parents both rows read only the ACTIVE u
and become forced-with-segment duplicates. The machinery caught every
error. These are exactly the phenomena Claim A's step 1–2 formalize:
the falsified model is a negative instance OF the impossibility
argument. D1/D1p/D2/D3 are kept as registered negative instances;
probe-output-run1.txt preserves the falsification record.

## 3. Certificate-structure findings (beyond Q-E2)

- **T3 is load-bearing (P6).** D1 vs D1p share ALL T1/T2 data
  (identical dims1, identical all-joint dim tables, identical FD
  sets) and differ only in terminal keys (bias-shifted functions
  f(D1) = max(x₁+1,0)+max(x₂+1,0) vs f(D1p) = max(x₁,0)+max(x₂,0)).
  D1×D1p = D1p×D1 = 0 with kills ONLY at T3 (exactly 2 T2-survivors
  per level, both terminal-killed). The dim-table level alone would
  merge D1 and D1p into one class; the certificate correctly
  separates them. First designed pair in the programme whose
  non-transport is purely terminal-keyed.
- **Terminal constancy unlocks parent-symmetry (D5).** D5's constant
  terminal (live row reads nothing, f ≡ 1) lets ALL FOUR of its
  T2-passing maps survive T3 — including the mixed-parent swap and
  the (1,1)-parent flip that D1's distinct terminals (x₁+1 vs x₂+1)
  reject. Degenerate (flagged), but it isolates a structural law:
  terminal keys are what pin parent orientation; when they carry no
  information, table symmetries pass through unchecked. This is the
  table-level dual of the exp-015 UC-merge finding (there: merging
  happened at table level with T3 intact; here: T2 symmetry passes
  only when T3 is trivial).
- **Kill attribution stratifies non-equivalence (P3).** Every
  non-transporting pair dies at an informative stage: T1 =
  activity-pattern mismatch (D4's two infeasible parents vs
  all-active nets: ALL 64 tuples die at T1); T2 = table mismatch
  (D5-pairs: ALL 64 die at T2; {D1,D1p}×D2: 16 vs 10 non-None
  slots); T3 = terminal mismatch (D1×D1p). SHAPE = width mismatch
  (D3-pairs, guard fires before enumeration). The certificate does
  not just say "not equivalent" — it says WHERE equivalence breaks.
- **Coset law holds for designed nets (P4).** Self ε₂-sets {00},
  {000}, {00,10}: all xor-subgroups, as in the census. The
  fourth-mechanism instances respect the same algebraic closure.
- **Function/structure decoupling both ways (P5).** f(D1) = f(D2) =
  f(D3) (exact grid) with three different block structures and equal
  counts; D1 vs D1p have identical structure-tables and different
  functions. Transport-certificate classes are neither coarser nor
  finer than function classes in general — they are simply different
  equivalence relations (as designed; the certificate tracks the
  sign-orientation data, not the function).

## 4. Honest scope

Six nets, one box ([−2,2]²), closed convention, exact rational
arithmetic, Prop 2′ literal certificate at full and fd levels.
Claim A (as corrected by E-3) is hand-verified on the cases that
occur in designed nets and census grids, and mechanically supported
by the 630-candidate adversarial search (0 pure instances; all
T2-passing flips are the census mechanisms' or the D1-pattern
compound), but not formally proved. D5 is degenerate (constant
output) and its verdicts are structural only. The census-consistency
argument (b2 = 0 ⟹ no census instances) explains the census's
silence, not the mechanism's rarity in general position — how common
always-active-input + row-bias configurations are in trained nets is
unknown (out of scope here; noted for the E-2 evaluation direction).

## 5. Programme position

- M005 §6.5 (ε-invisibility mechanisms): now FOUR mechanisms, the
  fourth realized (D4) and impossible in the fully-cutting minimal
  class (Claim A, conjecture-grade). The ε₂-coset law survives
  unchanged.
- E-2 direction (structure-vs-function, evaluation efficiency): D1×D1p
  gives the cleanest terminal-separation instance in the portfolio;
  D5's terminal-triviality is the first *positive* instance of
  symmetry-passthrough. Both feed the T-FP canonicity question (what
  terminal data is canonical).
- Next queued (unchanged from STATE): E3 probe (OQ4: exact
  tropical/max-affine sizes via exp-014 gluing machinery); then M004
  d>2 verification; architecture-wall inventory.
