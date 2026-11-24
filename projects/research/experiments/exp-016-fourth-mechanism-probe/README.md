# Exp-016: the FOURTH-INVISIBILITY-MECHANISM PROBE (designed nets)

Frozen pre-registration (round 2). Run only after the round-2 smoke
probe below has been executed and its output recorded in §7.

## 0. Correction log (honesty record)

- **Round 1 (preserved: probe-output-run1.txt):** the original hand
  model for D1–D3 was FALSIFIED by the smoke probe before any
  registered run. Three error classes, all mine, all illuminating:
  (i) at the all-inactive parent (0,0) EVERY both-u-reader row is the
  zero form (σ(u)=0 kills both inputs) — including the LIVE rows; the
  original model wrongly kept active-branch forms there;
  (ii) at mixed parents (one u active) every row reads only the active
  u: rows become DUPLICATES with forced-with-segment profiles (dim-1
  zero set = parent boundary), not the cuts the original model
  predicted;
  (iii) dropped constants (e.g. D3 row 2 is 2x₁−x₂+1, not 2x₁−x₂;
  at the (1,1)-corner z₂ = 0, so both closed sides contain it).
  Consequence: the t₁-flip in D1/D1′ DIES at the mixed parents
  ([[1,2],[1,1]] is t₁-asymmetric), and D1–D3 do NOT instantiate the
  target mechanism. The machinery was right every time.
- **Redesign:** the corrected analysis yields (a) a hand argument that
  the pure mechanism is IMPOSSIBLE in the fully-cutting minimal class
  (§5), (b) a redesigned pure instance D4 (always-active input unit +
  row bias), (c) a compound instance D5 (cut+bloom+forced-mirror with
  terminal-invariant constant output). The round-1 tables are replaced
  by machinery-verified ones (§4); round-1 nets are KEPT as negative
  instances.

## 1. Motivation and question

Exp-015's erratum E-2 repaired the F₀ definition (Thm ε-B) to
*dim-symmetric ∧ terminal-invariant* and left the QUESTION (STATE.md
finding 19):

> **Q-E2.** Do *output-dead interior-cut rows* — rows read with
> output weight 0 whose sign genuinely cuts parent-region interiors
> with dimension-symmetric sides — constitute a FOURTH ε₂-invisibility
> mechanism, distinct from the census's three (form-vanishing rows,
> duplicate rows, forced-sign rows)?

The census universe (b₂ ≡ 0 throughout) plausibly could not contain
one (see §5). This experiment answers Q-E2 with designed nets.

## 2. Machinery (reused verbatim)

`structure()` and `transports(A, B, level)` imported UNMODIFIED from
exp-015 (loads exp-007's deep_path_data; box B = [−2,2]²; closed
convention: t_j = 1 side {z_j ≥ 0}, t_j = 0 side {z_j ≤ 0}; zero
form ⟹ both sides = full parent: the bloom; absent (infeasible)
slots are missing keys = None). Levels: FULL (T1 all-s dims, T2
all-joint table incl. None, T3 FD terminal keys); FD (T1 FD-parent
image equality, T2 FD-joint image-set equality, T3 unchanged).
Terminal keys are canonical affine-form keys ((coeffs), (bias,)) of
the output along FD paths.

## 3. The designed nets (all [2,2,n2,1], W1 = I, exact Fractions)

| net | b1 | level-2 rows (reading, bias) | outw | n2 | role |
|-----|----|------------------------------|------|----|------|
| D1  | (1,1)  | (1,−1):0, (1,1):0 | (0,1) | 2 | round-1 candidate → negative instance |
| D1′ | (0,0)  | (1,−1):0, (1,1):0 | (0,1) | 2 | bias-shifted variant → negative instance |
| D2  | (1,1)  | (1,−1):2, (1,1):0 | (0,1) | 2 | forced-sign control → negative instance |
| D3  | (1,1)  | (1,−1):0, (2,−1):0, (1,1):0 | (0,0,1) | 3 | multi-cutter control → negative instance |
| D4  | (3,1)  | (1,−1):−3, (1,1):0 | (0,1) | 2 | **pure Q-E2 instance** (u₁ always active) |
| D5  | (1,1)  | (1,−1):0, (0,0):1 | (0,1) | 2 | compound instance (constant output) |

D4's u₁ = x₁+3 ∈ [1,5] is ALWAYS ACTIVE on B (parents (0,·)
infeasible; dims1 = {(1,1):2, (1,0):2}); its dead row (1,−1) with
bias −3 has form x₁ at (1,0) (cuts at x₁ = 0) and x₁−x₂−1 at (1,1)
(cuts through the interior): genuine interior cuts with dim-symmetric
sides at BOTH feasible parents, non-vanishing, not duplicate, not
forced. D5's live row reads nothing (z₂ ≡ 1), making every FD
terminal the constant-1 key, which lets the T3 level accept the
parent-swap that D1's distinct terminals (x₁+1 vs x₂+1) reject.

Function facts (hand-proved; sampled in the probe): f(D1) = f(D2) =
f(D3) = max(x₁+1,0)+max(x₂+1,0); f(D1′) = max(x₁,0)+max(x₂,0);
f(D4) = (x₁+3)+max(x₂+1,0); f(D5) ≡ 1 (constant — degenerate, flagged:
D5 probes structure only).

## 4. Registered structures (round 2)

Block notation: table of path dims over t, rows = row-1 bit t₁,
cols = row-2 bit t₂ (D3: entries (t₁,t₂,t₃)). "bloom" = zero form on
the parent; "cut" = both sign sides 2-dimensional; "forced±" = one
side the full parent (or touching set), other side a boundary set
(point dim 0 / segment dim 1 / ∅ = None).

### D1 (machinery-verified)
| s | z₁ | z₂ | block |
|---|----|----|-------|
| (0,0) | ≡ 0 bloom | ≡ 0 bloom | [[2,2],[2,2]] |
| (1,1) | x₁−x₂ cut | x₁+x₂+2 forced+ (t₂=0 = corner pt) | [[0,2],[0,2]] |
| (1,0) | x₁+1 forced+ (seg) | x₁+1 forced+ (seg) | [[1,1],[1,2]] |
| (0,1) | −x₂−1 forced− (seg) | x₂+1 forced+ (seg) | [[1,2],[1,1]] |

FD (8) = (0,0)×4t ∪ {((1,1),(0,1)), ((1,1),(1,1)), ((1,0),(1,1)),
((0,1),(0,1))}. Terms: (0,0): zero-key ×4; (1,1): (1,1;2); (1,0):
(1,0;1); (0,1): (0,1;1). Non-None slots 16. dims1 ≡ 2.

### D1′ (machinery-verified)
Identical dims tables to D1 (blocks, FD set, dims1 all equal).
Terms differ ONLY in bias: (1,1;0), (1,0;0), (0,1;0); (0,0):
zero-key ×4. ⟹ D1 and D1′ agree on ALL T1/T2 data and differ only
at T3 (see P6).

### D2 (machinery-verified)
| s | z₁ | z₂ | block |
|---|----|----|-------|
| (0,0) | ≡ 2 forced+ (None) | ≡ 0 bloom | [[None,None],[2,2]] |
| (1,1) | x₁−x₂+2 cut | x₁+x₂+2 forced+ (pt) | [[None,2],[0,2]] |
| (1,0) | x₁+x₂+4 forced+ (None) | x₁+1 forced+ (seg) | [[None,None],[1,2]] |
| (0,1) | 1−x₂ cut | x₂+1 forced+ (seg) | [[None,2],[1,2]] |

FD (7) = {((0,0),(1,0)), ((0,0),(1,1))} ∪ {((1,1),(0,1)),
((1,1),(1,1))} ∪ {((1,0),(1,1))} ∪ {((0,1),(0,1)), ((0,1),(1,1))}.
Terms: (0,0): zero-key ×2 (live row blooms at (0,0)); (1,1): (1,1;2);
(1,0): (1,0;1); (0,1): (0,1;1). Non-None 10.

### D3 (machinery-verified), n2 = 3
| s | z₁ | z₂ | z₃ | block (t₁,t₂,t₃) |
|---|----|----|----|------|
| (0,0) | ≡ 0 | ≡ 0 | ≡ 0 | all 8 slots = 2 (triple bloom) |
| (1,1) | x₁−x₂ cut | 2x₁−x₂+1 cut | x₁+x₂+2 forced+ | (·,·,1): 2,2,0,2; (·,·,0): 0,0,0,0 |
| (1,0) | x₁+1 f+ (seg) | 2x₁+2 f+ (seg) | x₁+1 f+ (seg) | seven 1's, (1,1,1) = 2 |
| (0,1) | −x₂−1 f− (seg) | −x₂−1 f− (seg) | x₂+1 f+ (seg) | (0,0,1) = 2, rest 1 |

[(1,1)-block entries in (t₁,t₂,t₃) order: (0,0,1)=2, (0,1,1)=2,
(1,0,1)=0, (1,1,1)=2, and all four t₃=0 slots = 0 (the corner lies on
all three rows' closed sides there).]
FD (13) = (0,0)×8t ∪ {((1,1),(0,0,1)), ((1,1),(0,1,1)),
((1,1),(1,1,1))} ∪ {((1,0),(1,1,1))} ∪ {((0,1),(0,0,1))}.
Terms: (0,0): zero-key ×8; (1,1): (1,1;2) ×3; (1,0): (1,0;1);
(0,1): (0,1;1). Non-None 30. dims1 ≡ 2.

### D4 (hand-derived; probe-verified round 2)
u₁ = x₁+3 always active; u₂ = x₂+1 cutting. Feasible parents:
(1,1) = {x₂ ≥ −1}∩B, (1,0) = {x₂ ≤ −1}∩B; (0,·): infeasible
(dims1 = None).
| s | z₁ (dead) | z₂ (live) | block |
|---|----|----|-------|
| (1,1) | x₁−x₂−1 cut | x₁+x₂+4 ≥ 2 forced+ (None) | [[None,2],[None,2]] |
| (1,0) | x₁ cut (at x₁=0) | x₁+3 ≥ 1 forced+ (None) | [[None,2],[None,2]] |

FD (4) = {(1,0),(1,1)} × {(0,1),(1,1)}. Terms: (1,0): (1,0;3);
(1,1): (1,1;4). Non-None 4. NO bloom, NO forced-segment, NO
duplicate: the dead row is a genuine interior cutter at both
feasible parents — the pure Q-E2 instance.

### D5 (hand-derived; probe-verified round 2)
| s | z₁ (dead) | z₂ (live) | block |
|---|----|----|-------|
| (0,0) | ≡ 0 bloom | ≡ 1 forced+ | [[None,2],[None,2]] |
| (1,1) | x₁−x₂ cut | ≡ 1 forced+ | [[None,2],[None,2]] |
| (1,0) | x₁+1 forced+ (seg) | ≡ 1 forced+ | [[None,1],[None,2]] |
| (0,1) | −x₂−1 forced− (seg) | ≡ 1 forced+ | [[None,2],[None,1]] |

FD (6) = (0,0)×{(0,1),(1,1)} ∪ (1,1)×{(0,1),(1,1)} ∪
{((1,0),(1,1)), ((0,1),(0,1))}. Terms: ALL FD paths the constant-1
key. Non-None 8. dims1 ≡ 2. f ≡ 1 constant (degenerate, flagged).

## 5. The impossibility hand-argument (conjecture grade, registered)

**Claim A (corrected in place 2026-11-18 — erratum E-3 below).** In
the [2,2,2,1] class with W1 = I, both u's cutting the box
(dims1 ≡ 2), no ε₂ t_j-flip is T2-admissible for a row that is a
genuine interior cut at EVERY feasible parent — i.e. the PURE
fourth mechanism cannot occur. T2-admissible flips occur in
exactly these non-pure patterns: (a) form-vanishing-everywhere
rows (unread junk) and duplicate groups — the census mechanisms;
(b) the D1-PATTERN compound: the flipped row is form-vanishing at
SOME parents and forced-with-segment at the others, and the
T2-passage runs through the mixed-parent swap (π₁ = swap) — which
ALWAYS dies at T3 unless the FD terminal is constant (the D5
escape, needing a reading-free live row). Hand proof sketch:
1. At parent (0,0) every row equals its bias: z_j ≡ c_j. If c_j ≠ 0
   the row is FORCED there; moreover every parent's closed region
   contains points where z_j = c_j (at (1,·): the boundary u₁ = 0;
   at (1,1): the corner), so no parent forces the opposite sign ⟹
   the (0,0)-asymmetry cannot be mirrored under ANY parent map ⟹
   flip dead.
2. If c_j = 0: at (1,0) (resp. (0,1)) the row reads only the active
   u: z_j = a(x₁+β) with zero set ON the parent boundary: sides have
   dims 1 vs 2 (forced-with-segment). The mirror pairing
   (1,0)↔(0,1) (parent swap) passes T2 (verified: D1), but T3 then
   requires the OUTPUT form to be invariant under x₁↔x₂ at mixed
   parents: the live row's forms a(x₁+β)+c₂ vs b(x₂+β)+c₂ are equal
   as ambient forms only if a = b = 0 (live row reads nothing).
3. Hence in this class a flip requires form-vanishing (row ≡ 0 on
   each parent), duplicates — the census mechanisms — the
   D1-pattern compound of step 2 (T2-passing via the parent swap,
   then T3-killed unless the terminal is constant), or the D5
   escape (constant terminal, reading-free live row).
D1–D3 are the machinery-illustrated negative instances; the
census (b₂ ≡ 0, row forms strictly forced on always-active parents)
never crossed into the mechanism either. **Full formal proof: OPEN**
(mini-project; the corner argument in step 1 is airtight, steps 2–3
cover the cases that occurred in designed nets and in the E-3
search below).

**Erratum E-3 (self-caught 2026-11-18, same day, by the B16
adversarial search — audits/scratch-critic/exp016-B16-main.{py,md}).**
The originally registered headline ("no ε₂ t_j-flip is
T2-admissible unless row j is form-vanishing at every parent or
part of a duplicate/dominated group") is FALSE as written: the
D1-pattern — row blooming at (0,0), forced-with-segment at the
mixed parents, cutting at (1,1) — admits the T2-passing flip
((0,0),(1,0),π₁=swap,π₂=id) (machinery-verified: stage T3; NOT in
transports()), and its rows are exempt under NEITHER registered
clause. That passage is exactly what step 2 verifies — the
headline and the sketch contradicted each other; the mechanical
search caught it. Search evidence (630 unique designed candidates,
classes C1–C5, all in-class, exact arithmetic): 615 with NO
T1+T2-passing ε₂ ≠ 0; 15 hits — ALL the same D1-pattern compound
(the flipped rows bloom at (0,0) and are forced-with-segment at
mixed parents: NOT interior cutters there); 0 pure instances. The
corrected claim (pure mechanism impossible; escapes = census
mechanisms + D1-pattern compound + terminal-constant) is SUPPORTED
by the search. The registered run's P1–P6 verdicts are unaffected
(the D1 flip's T2-passage/T3-kill is P6's own content).

**Erratum E-4 (self-caught 2026-11-19, during the Claim-A
formal-proof portfolio sample; machinery-verified BEFORE this
record — 29/29 round-2 spot-checks, round 1 preserved at 17/24 with
three honest smoke catches; PROVISIONAL pending the (λ58) second
hand, in flight at recording time).** The E-3-corrected escape
CLASSIFICATION is INCOMPLETE — a third T2 escape exists in the
fully-cutting minimal class, and it reaches transport level
GENERALLY, with NON-CONSTANT f. Designed instance (in-class:
[2,2,2,1], W1 = I, b1 = (1,1) both cutting, box [−2,2]²):
"Variant A": rows z₁ = (1/5)σ(u₁) + (1/5)σ(u₂) + 1,
z₂ = (1/10)σ(u₁) + (1/10)σ(u₂) − 1, outw (1, 0). Both rows are
STRICTLY one-signed on every CLOSED parent region (row 1 forced+,
row 2 forced−, no touching). Corner argument ⟹ a strictly-forced
row's sign = sign(c_j) at EVERY parent, so the single-dim-2-slot
pattern t₀ = (1,0) is parent-independent: every parent block = the
single FD slot (s,(1,0)), all other slots infeasible — a
parent-independent table. The self-pair then admits
(ε₁=(0,0), ε₂=(1,1), π₁=id, π₂=swap) at BOTH certificate levels
(T2: the bit-map τ(t) = (1−t₂,1−t₁) fixes t₀ on the constant
table; T3: trivial for σ = id — the FD terminal set is the single
τ-fixed pattern). Machinery verdict (structure()/transports()
verbatim, exact Fractions): Variant A transports, full AND fd =
{identity; ((0,0),(1,1),id,swap)}, with f = (1/5)σ(u₁) +
(1/5)σ(u₂) + 1 NON-CONSTANT; "Variant B" (row 1 reading only u₂:
z₁ = (1/5)σ(u₂) + 1): 4 transports, adding the ε₁-flip
((1,0),(0,0),id,id) and the combined ((1,0),(1,1),id,swap).
Per the B16 search's own REFUTATION criterion (T1+T2-passing ε₂≠0
with ALL flipped rows non-exempt): REFUTES — the flipped rows are
neither form-vanishing (c_j ≠ 0) nor duplicates (weight vectors
(1/5,1/5;1) vs (1/10,1/10;−1) not proportional; B16's own
functions, verbatim). The same-sign control (c₂ = +1) gives ZERO
ε₂≠0 hits — the escape is exactly the anti-signed configuration.
Artifacts: audits/exp016-E4-antisigned-pair/ (round-1 17/24 with
the three smoke catches recorded; round-2 29/29 ALL PASS, incl.
the D1/D4 calibrations reproducing the registered run).

So the classification needs a THIRD escape: **the anti-signed
strictly-forced pair** — both rows strictly forced at every parent
with c₁c₂ < 0; then ε₂ = t₀ ⊕ swap(t₀) = (1,1) with π₂ = swap is
always T1+T2-admissible (8 tuples, one per (ε₁,π₁) — the parent
map is free on the parent-independent table), and T3 passes
whenever the FD terminal forms are (σ,τ)-invariant — automatically
for σ = id — so this escape TRANSPORTS generically with
non-constant f. This falsifies (i) the parenthetical "Thm ε-B's
mechanism list for non-constant terminals remains complete there"
and (ii) "reaches transport level only through terminal-constancy"
as a universal statement about non-census escapes. Why the 630-
candidate search missed it: strictly-forced-everywhere needs
|w|·(parent span) < |c| for BOTH rows; the C1–C5 grids pair
anti-signed rows only with large weights (their non-proportional
anti-signed pairings all cut at (1,1)) — the small-weight regime
was never entered. Thm ε-B itself is UNTOUCHED (the coset law
holds with F₀ trivial: the flip is a genuine coset witness
ε₂* = (1,1), not an inert flip). The PURE-mechanism impossibility
STANDS (trivial at (0,0): every row's masked form there is the
constant c_j — forced or blooming, never an interior cut; the
present rows are forced, not cutters). REFRAMED formal target: the
COMPLETED escape classification (bloom / duplicate / D1-pattern
compound / anti-signed forced pair / …) — the block-algebra
framework (single-slot parent-independent tables + the corner
argument's sign-inheritance) is the proof skeleton; queued as the
Claim-A formal unit.

**Claim B (realization).** With a parent-uniform input unit (always
active) and a row bias pulling the zero set into the parent
interior, the mechanism is realized: D4's dead row cuts both feasible
parents' interiors with dim-symmetric sides and its t₁-flip is
certified at both levels. So Q-E2's answer is YES in general, NO for
the fully-cutting minimal class (Claim A, corrected: the PURE
mechanism never occurs there; the compound pattern occurs and dies
at T3 unless the terminal is constant).

**Erratum E-5 (2026-11-19): the (λ58) second-hand adjudication of
E-4 — ACCEPTED; the B16 search evidence is INVALID AS RECORDED (its
own t12 argument-order bug); two corrections to E-4's supporting
text.** The (λ58) second hand independently reproduced E-4 end-to-end
(exact match: Variant A 2 transports, Variant B 4, the single-slot
tables, the strict-forcing margins, non-constant f on 1089 grid
points), confirmed the exemption audit and the corner argument on
12+12 random instances, extended the counter-search (a SIMPLER
integer witness exists: b1=(0,0), rows z₁ = σ(u₁) − 3,
z₂ = σ(u₂) + 3, outw=(0,1): full=fd=4 transports including the
flip, f ∈ [3,5] non-constant; the escape also occurs with BOTH rows
live, outw=(1,1); strictness is load-bearing — a touching pair only
partially escapes at the FD level), and confirmed in-class scope.
Adjudication scorecard on E-4's five sub-claims: (a) exemption audit
CONFIRMED; (b) escape-list incompleteness ACCEPTED (the escape is a
T2-and-T3 escape with non-constant terminal, outside all three
listed categories; the compound-scoped "only through
terminal-constancy" sentence is not literally refuted — the refuted
items are the escape-list completeness and the Thm-ε-B-completeness
gloss); (c) the causal claim "why the 630-search missed it"
REFUTED IN ITS CAUSAL FORM — the grid DID contain the regime
(reached via small parent spans at b1=(−3/2, 1/2), where u₁'s active
side is only [0, 1/2] wide, not via small weights); 24 anti-signed
refutation tuples (8 tuples × 3 outw) sat INSIDE the original
630-candidate grid, misclassified as no-flip; (d) pure-mechanism
impossibility CONFIRMED; (e) corner-argument CONFIRMED. Every
second-hand catch was re-verified by the first hand before
acceptance.

**The B16 bug (second-hand discovery, first-hand re-verified).** The
frozen search script audits/scratch-critic/exp016-B16-main.py defines
`t12(A, B, e1, p1, e2, p2)` (line 60) but CALLS `t12(st, st, e1, e2,
p1, p2)` (line 226) — ε₂ and π₁ transposed in every call. Every
ε₂=(1,1) tuple (the anti-signed signature) was therefore never
evaluated; the bug is invisible on the 15 frozen D1 hits (there
ε₂ = π₁ = (1,0) numerically). A verbatim copy reproduces the frozen
output byte-for-byte (the record faithfully preserved a buggy run).
The corrected re-run: **568** no-flip / **68** exempt-flips (C3/C4
anti-parallel duplicates — legitimate census escapes the bug also
missed) / **47** refutations = 15 D1-pattern (unchanged) + 24
anti-signed + 8 C1-compound-variant. Artifacts:
audits/scratch-critic/exp016-B16-corrected/ (ERRATUM.md, corrected
script, corrected output). Consequences: the E-3 layer's
search-evidence numbers ("615 no-flip", "15 hits ALL D1-pattern",
"SUPPORTED by the search") are artifacts of the bug and are
superseded; the E-4 passage's "Why the 630-candidate search missed
it" paragraph above is superseded by the corrected causal story (the
bug, not grid coverage — though its numeric observation that the
small-weights region itself is ungridded remains correct). The
registered P1–P6 prediction-check run used a different,
transports()-verbatim, cross-validated script and is UNAFFECTED.

**One further text correction (second-hand catch, verified).** The
phrase "the census universe (b₂ ≡ 0 throughout)" (§1, and echoed in
the E-3 passage of §5) is factually wrong: exp-015's micro cohort
includes ID and IL with b₂ = (5, 0). Immaterial to every conclusion
drawn from it (no census net can host c₁c₂ < 0: ID/IL have c₂ = 0;
all GRID/AXIS nets have b₂ = 0), but the sentence stands corrected
here.

**Status after E-5.** Finding 107 (E-4): PROVISIONAL → **AUDITED,
ACCEPTED** with the two corrections above. The adjudicated escape
list for the fully-cutting minimal class (T2 level): census
mechanisms (form-vanishing rows, duplicate groups) + the D1-pattern
compound + the anti-signed strictly-forced pair (transporting
generically with non-constant terminals) — completeness of this
list remains CONJECTURE-GRADE and is the queued Claim-A formal
unit's target.

**Erratum E-6 (2026-11-19): the (λ59) second-hand adjudication of
CC-X (finding 108) — ACCEPTED; the anti-signed escape is a FAMILY
of (at least) THREE species; the first hand's genus-menu
mixed-block dichotomy is REFUTED and corrected.** The (λ59) second
hand (session interrupted twice by transport timeouts; recovered
via a file-dump short-reply continuation — full report quoted in
the worklog §10) hand-reproduced X1–X6 exactly (machine-verified
first-hand the same window), passed the exemption audit (both rows
non-fv, non-duplicate, forced_everywhere=False), verified Lemma E's
corner identities, and adjudicated X7 ACCEPT at hand grade. Two
required corrections, both first-hand-verified and applied: (i)
finding 108's non-duplicate text — λ=−1 fits NO w component (w₂ =
−swap(w₁), c₂ = −c₁; the verdict rests on the three inconsistent
ratios −2/3, −3/2, −1); (ii) the genus menu's "mixed blocks
POINT-valued or DIAGONAL-valued" must not be certified. The
second hand's ONE OPEN RISK — "configuration T" (far-edge-touching
mixed blocks, τ-conjugate under p1=swap) — was then RESOLVED AS
REAL by first-hand machine probes (claimA_configT.py /
claimA_configT2.py, pre-registered): **the third species S3, the
FAR-EDGE-TOUCHER** — b1=(1,1), rows ((1/3,1/6);−1), ((−1/6,−1/3);+1)
(the second hand's own parameterization; both rows forced-with-
segment at opposite mixed parents, anti-signed, non-exempt per
B16's own functions): exactly one ε₂≠0 T1+T2 hit at both levels,
((0,0),(1,1),swap,swap); transports ONLY at terminal-constancy
(outw=(0,0); plus the output-dead outw=(1,0) for the corner
variant) — f NON-constant at every live outw; same-sign control
ZERO hits. **Status after E-6:** finding 108 (CC-X, the
cross-cutter): PROVISIONAL → **SECOND-HAND-ACCEPTED** (corrections
applied; the design-draft worklog math/notes/M005-claimA-v3-
worklog.md §7 carries the corrected text). Finding 109 (S3, the
far-edge-toucher): **PROVISIONAL, pending the (λ60) second hand.**
The adjudicated T2-level escape list is EXTENDED: census mechanisms
+ D1-pattern compound + the anti-signed GENUS with species
{S1 strictly-forced pair (E-4; transports generically, non-constant
terminal), S2 cross-cutter (CC-X; T2-only), S3 far-edge-toucher
(T; T2-only)} — family sharpening (conjecture-grade): within the
anti-signed genus ONLY S1 transports with non-constant terminal;
S2/S3 reach transport level only through terminal-constancy. The
transport-level clause recorded in E-5 STANDS. Completeness
remains CONJECTURE-GRADE — the formal unit's target, now with
three pinned species and the corrected menu (point / diagonal
(wedge-killed) / far-edge-touching pair).

**Erratum E-7 (2026-11-19): the (λ60) second-hand adjudication of
finding 109 (S3) — ACCEPT-WITH-CORRECTIONS; the E-6 family-
sharpening conjecture REFUTED; the FOURTH species S4 discovered by
the second hand and first-hand-verified (finding 110).** The (λ60)
second hand (full report: the window's lambda60-report.md, scratch
l60/ with PREREGISTRATION.md written before any run) independently
reproduced claims (a)–(h) exactly at the full level, PROVED the
corner lemma (a (1,0)-far-edge-touching row's (1,1)-masked form
vanishes at the R₁₁ corner (2,−β₂); mirror (−β₁,2) — an algebraic
identity under the pinned masked-form semantics, machine-corro-
borated 100 seeded + 4 exact), ran a pre-registered seeded
counter-search (seed 20261119, N=300: 121 S1, 5 T3-killed
asymmetric cross-cutters, 0 random S3/S4; targeted families F2b =
a third independent S3 instance; wedge/duplicate kills as
predicted), and audited the E-6 claim text. First-hand re-
verification (lambda60-verify.py, this window, pre-registered
literals from the report): **45/45 PASS** — every load-bearing
catch reproduces (fd-counts, the σ=id fd transport with exact grid
statistics 73 distinct/max 3/2, the S4 instance end-to-end with 49
distinct/max 2, the corner lemma 8 rows + 40 seeded 0 violations).
Required corrections (all first-hand-verified, applied to the
worklog):

- **Correction (i) (fd-level counts):** "exactly one ε₂≠0 T1+T2
  hit at both levels" is TRUE at the full level and in the
  both-levels-intersection sense, FALSE as a per-level count:
  the fd level admits 2 (T-CROSS) resp. 8 (T-CORNER, parent map
  free) ε₂≠0 hits — both instances have parent-degenerate /
  parent-independent FD tables. Verified: T-CROSS fd hits =
  {σ=id, σ=swap} both with (ε₂,π₂)=((1,1),swap); T-CORNER = the
  8 parent-free set.
- **Correction (ii) (the σ=id fd transport):** T-CORNER
  transports a DIFFERENT ε₂≠0 tuple, ((0,0),(1,1),id,swap), at
  the fd level at the LIVE outw=(0,1),(1,1) with f NON-CONSTANT
  (max 3/2) — already visible in the first hand's own configT2
  output (|fd|=2) but unrecorded because the first hand's check
  only tested the σ=swap tuple. "Transports ONLY at
  terminal-constancy" is TRUE for the σ=swap flip, FALSE as a
  statement about all ε₂≠0 tuples at the fd level for the corner
  variant. T-CROSS is clean at live outw.
- **E-6 family-sharpening conjecture REFUTED** (conjecture-grade,
  so a refutation to register, not an erratum): "within the
  anti-signed genus ONLY S1 transports with non-constant
  terminal" is FALSE in two independent ways — (1) the new S4
  species (below) at BOTH levels; (2) the corner S3 variant
  itself at fd level (correction ii).
- **FINDING 110 (S4, the SAME-PARENT DOUBLE-TOUCHER) — REGISTERED
  (second-hand-discovered, first-hand-verified the same window).**
  b1=(1,1), rows ((1/3,−1/6);−1), ((−1/3,1/3);+1) (canonical
  instance S4a; second independent instance F1e rows
  ((1/2,−1/3);−3/2), ((−1/2,2/3);3/2); the second hand verified
  five). Both rows far-edge-touch at the SAME mixed parent (1,0)
  and (by the corner lemma) both (1,1)-zero lines corner-touch
  R₁₁ at the SAME corner (2,−1): blocks B₀₀={(0,1):2};
  B₁₀={(0,1):2,(0,0):1,(1,1):1,(1,0):1}; B₀₁={(0,1):2};
  B₁₁={(0,1):2,(0,0):0,(1,1):0,(1,0):0} — B₁₁ τ-invariant under
  swap∘(1,1). Exactly ONE ε₂≠0 FULL-level T1+T2 hit:
  **((0,0),(1,1),id,swap) — σ = id, NOT pure swap** (the
  recurring τ-trap inverted: the mixed blocks are point-vs-4-slot
  asymmetric, so σ=id). Non-exempt (not fv, ratios (−1,−2,−1)
  inconsistent, not strict-forced — the touches kill strictness).
  The flip TRANSPORTS at BOTH levels at ALL FOUR outw; f
  NON-CONSTANT at live outw=(0,1),(1,1) (max 2); f ≡ 0 at
  (0,0),(1,0) (output-dead flag applied per the scope check).
  F1e transports at both levels at all four outw too.
- **Standing kills verified + extended:** the wedge kill (two
  transversal (1,1)-lines through a shared boundary point force a
  same-sign wedge slot — machine: the (1,1) slot collapses to
  dim 0); its CORNER extension: same-corner touches ⟹ B₁₁
  τ-invariant (the S4 escape), different-corner touches ⟹ slot
  (1,0) absent (T-CORNER). The one-cut/one-forced kill is valid
  ONLY under the genus-pinned τ = swap∘(1,1) (the edge supports
  {(1,0),(1,1)} and {(0,0),(0,1)} ARE invariant under the
  translation bit-maps; the kill needs the anti-signed
  B₀₀-point pinning of τ) — stated with the premise from now on.
  Coincident (1,1)-lines: any λ<0 gives proportional rows =
  duplicates (not just λ=−1).

**Status after E-7:** finding 109 (S3): **SECOND-HAND-ACCEPTED
(corrections i, ii applied)**. Finding 110 (S4): **REGISTERED,
first-hand-verified at birth** (the two-hands requirement met:
second-hand discovery + first-hand verification). The adjudicated
anti-signed genus now has FOUR species: {S1 strictly-forced pair
(transports generically, non-constant terminal), S2 cross-cutter
(T2-only), S3 far-edge-toucher (T2-only at full level; fd-level
σ-variants for the corner shape), S4 same-parent double-toucher
(transports at both levels, non-constant terminal)}. The corrected
mixed-block menu: point / diagonal (wedge-killed) / far-edge-
touching pair / same-parent same-corner double-toucher. The
transport-with-non-constant-terminal property is NO LONGER S1-
exclusive — the design-draft's Lemma-D-style claims must be
re-derived against the four-species list. Completeness remains
CONJECTURE-GRADE — the formal unit's target.

## 6. Registered predictions (falsifiable)

Universe: 6 nets, ALL 36 ordered pairs × both levels, full
(ε₁,ε₂,π₁,π₂) enumeration.

- **P1 self-counts (full, fd):** D1 (1,1); D1′ (1,1); D2 (1,1); D3
  (1,1); D4 (2,2); D5 (4,4). Admissible sets (predicted exactly):
  D1/D1′/D2: {(00,id,00,id)}; D3: {(00,id,000,id)}; D4:
  {(00,id,00,id), (00,id,(1,0),id)}; D5: {(00,id,00,id),
  (00,swap,(1,0),id), ((1,1),id,(1,0),id), ((1,1),swap,00,id)}.
- **P2 Q-E2 verdict:** D4 certifies the fourth mechanism purely
  (interior cuts at both parents, no bloom/forced/duplicate
  compensation, identity parent map suffices) ⟹ **YES, the
  mechanism exists**; D1–D3 confirm the necessity controls and
  Claim A; D5 exhibits the constant-terminal compound escape.
- **P3 crosses & kill attribution:** the 10 D3-involving pairs are
  SHAPE (n2 = 3 ≠ 2, guard: no enumeration). The 8 D4-pairs with
  {D1,D1′,D2,D5} die at **T1** (dims1 multiset {2,2,None,None} vs
  all-2) at both levels, for every (ε,π). The 6 D5-pairs with
  {D1,D1′,D2} die at **T2** (non-None totals 8 vs 16/16/10). The 4
  pairs {D1,D1′}×{D2} die at **T2** (16 vs 10). The 2 pairs
  D1×D1′, D1′×D1: T2-passing maps EXIST (identical dims tables) but
  EVERY one dies at **T3** (terminal bias (1,0;1) vs (1,0;0) etc.) —
  0 transports, kill stage T3.
- **P4 coset law:** every self ε₂-set is an ⊕-subgroup: D1–D3 {00}
  (D3 {000}), D4/D5 {00,10}.
- **P5 decoupling:** f(D1) = f(D2) = f(D3) with three different
  block structures and the same trivial transport count; D1 vs D1′:
  IDENTICAL T1/T2 data, different functions AND different terminals
  ⟹ structure is not a function invariant and the T3 level is not
  reducible to the dim-table level.
- **P6 T3 load-bearing:** D1×D1′ = D1′×D1 = 0 with kills ONLY at T3
  (the first designed pair in the programme whose non-transport is
  purely terminal-keyed).

## 7. Smoke probe (round 2; output recorded below)

`probe_smoke.py` checks: (a) all six registered block tables vs
machinery (every parent, every t-slot); (b) the six FD sets; (c)
term-key relations (within-parent uniformity, across-parent
distinctness, D4's two keys, D5's constant key); (d) row-form
attributions (bloom / cut / forced± / forced−-segment) by exact
rational sampling of strict parent interiors + boundary witnesses;
(e) function claims (f(D1)=f(D2)=f(D3), f(D1′) shifted, f(D4),
f(D5) ≡ 1); (f) dims1 patterns (all-2 for D1–D3, D5; two-None for
D4).

Round 1 output: probe-output-run1.txt (FALSIFIED the round-1 model —
preserved per negative-result discipline).

Round 2 output (probe-output.txt; verbatim except Fraction reprs
rendered as plain integers on the five corner-witness lines):

```
=== exp-016 smoke probe (round 2) ===
[D1] dims1 == 2 everywhere: PASS
[D1p] dims1 == 2 everywhere: PASS
[D2] dims1 == 2 everywhere: PASS
[D3] dims1 == 2 everywhere: PASS
[D4] dims1 == {feasible(1,.)=2, (0,.)=None}: PASS
[D5] dims1 == 2 everywhere: PASS
[D1] block tables: PASS (16 slots)
[D1p] block tables: PASS (16 slots)
[D2] block tables: PASS (16 slots)
[D3] block tables: PASS (32 slots)
[D4] block tables: PASS (16 slots)
[D5] block tables: PASS (16 slots)
[D1] FD set: PASS (|mach|=8, |hand|=8)
[D1p] FD set: PASS (|mach|=8, |hand|=8)
[D2] FD set: PASS (|mach|=7, |hand|=7)
[D3] FD set: PASS (|mach|=13, |hand|=13)
[D4] FD set: PASS (|mach|=4, |hand|=4)
[D5] FD set: PASS (|mach|=6, |hand|=6)
[D1] terms: within-parent uniform PASS, distinct keys 4/4 PASS
[D1p] terms: within-parent uniform PASS, distinct keys 4/4 PASS
[D2] terms: within-parent uniform PASS, distinct keys 4/4 PASS
[D3] terms: within-parent uniform PASS, distinct keys 4/4 PASS
[D4] terms: within-parent uniform PASS, distinct keys 2/2 PASS
[D5] terms: within-parent uniform PASS, distinct keys 1/1 PASS
[D1] row-form attributions: PASS (8 claims)
[D1p] row-form attributions: PASS (8 claims)
[D2] row-form attributions: PASS (8 claims)
[D3] row-form attributions: PASS (12 claims)
[D4] row-form attributions: PASS (4 claims)
[D5] row-form attributions: PASS (8 claims)
[D1] corner witness row 1 at (-1, -1) (z=0): PASS
[D1p] corner witness row 1 at (0, 0) (z=0): PASS
[D2] corner witness row 1 at (-1, -1) (z=0): PASS
[D3] corner witness row 2 at (-1, -1) (z=0): PASS
[D5] corner witness row 0 at (-1, -1) (z=0): PASS
[D1] (1,1) corner-slot witness: PASS (strict-inside hits=0, corner weak-feasible=True)
[D1] function claim: PASS (289 points)
[D2] function claim: PASS (289 points)
[D3] function claim: PASS (289 points)
[D1p] function claim: PASS (289 points)
[D4] function claim: PASS (289 points)
[D5] function claim: PASS (289 points)
=== VERDICT: ALL_PASS ===
```

## 8. Run protocol and cost

`run_exp016.py` (registered): builds the 6 nets, imports structure()
and transports() VERBATIM from exp-015, enumerates all 36 ordered
pairs × {full, fd} × all (ε₁,ε₂,π₁,π₂), records per-pair admissible
tuples, self ε₂-sets, coset closure, per-(ε,π) kill attribution
(local re-implementation of T1→T2→T3 in transports() order; PASS-set
must equal transports() output exactly — cross-validated), and the
P1–P6 verdicts, to results/results.json.

Cost: 36 pairs × 2 levels × ≤ 384 sign-permutations: trivial CPU
(< 5 s). Exact Fractions; no randomness; CPU-only.

## 9. Results (run executed 2026-11-18; run-output.txt — 25 of 32
## lines verbatim below; the six self-transport detail lines and the
## cost line are elided and restated in this section's prose)

Adjudication-code corrections (post-run, honest log): two bugs in the
PREDICTION-CHECK code (not in the census, tables, or registered
predictions) were fixed after the first execution: (i) kill_stage
returned the first stage at which no tuple dies (off-by-one stage;
e.g. "T2" for pairs killed at T1) instead of the deepest stage any
tuple reaches; (ii) the P2 negative-net flip check compared D3's
3-bit eps2 against a 2-bit zero. The census itself (transports()
verbatim + stage mirror) was unchanged and cross-validated PASS
throughout; all six count matrices were identical across all three
executions. The P2 parent-map conjunct also misread t[1] (eps2) for
t[0] (eps1); fixed. Registered predictions P1-P6 unchanged.

Verdicts (results/results.json):

- **P1 PASS** — self counts (full, fd): D1 (1,1), D1p (1,1), D2
  (1,1), D3 (1,1), D4 (2,2), D5 (4,4); all admissible sets EXACTLY as
  registered (D4: identity + pure t1-flip; D5: identity, mixed-swap
  flip, (1,1)-parent flip, (1,1)-swap — the fourth tuple was found by
  final hand enumeration pre-run and confirmed).
- **P2 PASS** — the D4 flip ((0,0),(1,0),id,id) is certified at BOTH
  levels with identity parent-maps only; D1/D1p/D2/D3 have eps2 = 0
  only. **Q-E2: YES** — output-dead interior-cut rows are a genuine
  FOURTH eps2-invisibility mechanism, realized purely by D4.
- **P3 PASS** — kill attribution exactly as registered: 10 SHAPE
  (D3-pairs), 8 T1-kills (D4-pairs: all 64 sign tuples die at T1),
  10 T2-kills (D5-pairs 6: all die at T2; {D1,D1p}xD2 4), 2 T3-kills
  (D1x D1p both directions: exactly 2 T2-survivors per level, both
  dying at T3).
- **P4 PASS** — self eps2-sets {00}/{000}/{00,10}: all xor-subgroups.
- **P5 PASS** — f(D1)=f(D2)=f(D3) exact-grid-verified (289 points);
  D1 vs D1p: identical dims1 and identical all-joint dim tables,
  different FD terms (and different functions).
- **P6 PASS** — D1 x D1p is killed ONLY at T3 (T1: 0, T2-kills 62,
  T3-kills 2, pass 0): the terminal level is load-bearing.
- **Cross-validation PASS** — stage-mirror PASS-sets equal
  transports() outputs on all 26 shape-compatible pairs x 2 levels
  (3,968 stage checks). Cost: 0.10 s CPU, exact Fractions.

Stage histograms of note (full level, 64 tuples for n2 = 2, 384 for
D3): D1 self {T2: 62, T3: 1, pass: 1}; D2 self {T2: 63, pass: 1};
D3 self {T2: 382, T3: 1, pass: 1}; D4 self {T2: 62, pass: 2}; D5
self {T2: 60, pass: 4} — every number matching the hand enumeration.
D1 self's single T3-killer is (00,swap,(10),id) (mixed-parent swap +
t1-flip, killed by (1,0;1) != (0,1;1)); D3 self's is
(00,swap,(1,1,0),swap12) (killed by x2+1 != x1+1); D5's four
T2-survivors ALL pass T3 (constant terminal).

```
=== exp-016 registered run ===
cross-validation transports vs stage mirror: PASS
--- full-level transport counts ---
        D1      D1p     D2      D3      D4      D5
D1      1       0       0       0       0       0
D1p     0       1       0       0       0       0
D2      0       0       1       0       0       0
D3      0       0       0       1       0       0
D4      0       0       0       0       2       0
D5      0       0       0       0       0       4
--- fd-level transport counts ---
        D1      D1p     D2      D3      D4      D5
D1      1       0       0       0       0       0
D1p     0       1       0       0       0       0
D2      0       0       1       0       0       0
D3      0       0       0       1       0       0
D4      0       0       0       0       2       0
D5      0       0       0       0       0       4
P1 self sets exact:      True
P2 mechanism verdict:    True (D4 flip=True)
P3 kill attribution:     True
P4 coset law:            True
P5 decoupling:           True
P6 T3 load-bearing:      True
=== VERDICT: ALL_PREDICTIONS_PASS ===
```

Honest scope: this answers Q-E2 for the designed universe (six nets,
one box, closed convention, Prop 2' literal certificate at both
levels). The impossibility claim (Claim A, fully-cutting minimal
class) remains CONJECTURE-GRADE (hand argument; D1-D3 + census as
negative instances); the full formal proof is OPEN.

[2026-11-19 dated correction, erratum E-4: the escape-classification
part of this scope statement is now FALSIFIED-AND-REFRAMED — see the
E-4 passage in §5 above; the pure-mechanism impossibility and the
P1–P6 verdicts stand; the formal proof target is now the COMPLETED
escape classification.]


**Erratum E-8 (2026-11-19, late — DISCOVERY LAYER; PROVISIONAL
pending the (λ62) second hand AT BIRTH, in flight): the FIFTH
anti-signed species S5 (the CONJUGATE-CUTTER) — the §6-menu branch
"CROSSING OUTSIDE ⟹ 3-point mixed missing slot" is REAL, and the
one-cut/one-forced mixed-block kill binds ONLY under σ = id.**
First-hand pre-registered machine probe (claimA_X3P.py +
claimA_X3P-output.txt, frozen here; 20/20 PASS incl. the CC-X
calibration): instance X3P b1=(1,1), rows ((0, 2/3); −3/2),
((−1, 1); +1) — row 1 strictly cuts (0,1) and is forced at (1,0);
row 2 strictly cuts (1,0) and is forced at (0,1) (ONE-CUT-
ONE-FORCED mixed blocks, τ-conjugate under σ = PURE parent swap);
both rows strictly cut R₁₁ with DISJOINT caps (chords (−1,5/4)–
(2,5/4) and (0,−1)–(2,1); boundary endpoints NON-interleaved ⟹ no
crossing inside R₁₁) ⟹ B₁₁ = {(0,1):2,(0,0):2,(1,1):2} — 3-point
2-set MISSING THE MIXED SLOT (1,0), τ-invariant under
swap∘(1,1). Machine: dims1 ≡ 2; EXACTLY ONE ε₂≠0 T1+T2 hit at
BOTH certificate levels — ((0,0),(1,1),swap,swap) (σ = pure
swap, NOT id); NON-EXEMPT per B16's own functions (not
form-vanishing, not duplicate, not strict-forced) ⟹ the T2-level
escape list is incomplete WITHOUT S5 — the same grade of miss as
S2/S3/S4. Transports: the flip reaches transport ONLY at
terminal-constancy (outw=(0,0), f ≡ 0; the registered
fd-hit-count trick confirms the fd-level hit set); at EVERY live
outw it dies at T3 (identity only, both levels) — the S2/S3-σ=
swap transport class. Controls: the SAME-SIGN variant (c₂ = −1)
ZERO ε₂≠0 hits (B₀₀ point at (0,0): §5 forces ε₂ = 0); the
NESTED-CAPS variant (row 2 ((−1/2,−1/2);+1); cap₁ ⊂ cap₂; B₁₁
3-point missing ANTI-DIAGONAL (1,1)) ZERO hits — the §6 "missing
slot anti-diagonal ⟹ dead" branch machine-confirmed. Honest
first-hand defect (caught pre-launch, recorded): the probe
docstring's row-1-at-(1,0) narrative ("values −3/2, −13/6")
wrongly includes the INACTIVE coordinate's term — at a mixed
parent only the s_k = 1 coordinate contributes (the §1
convention); the correct statement is m₁|₍₁,₀₎ ≡ −3/2 constant
forced. Verdict and all machine tables unaffected (20/20). The
(λ62) remit: independent instance, the kill re-derivations, the
T3 mechanism, AND the open "both rows cutting both mixed parents"
risk (the configuration-T pattern: the next unexamined
mixed-block configuration under σ = swap). The anti-signed genus
menu is now (PROVISIONAL): point / diagonal (wedge-killed) /
far-edge-touching / same-parent double-toucher / CROSS-CONJUGATE
ONE-CUT-ONE-FORCED + B₁₁ ∈ {point, all-4, corner-dim-0-diagonal,
3-point-mixed-missing}.

## Dated layer 2026-11-20 (E-016-audit): SECOND-HAND λ62 ACCEPTED —
## finding 111 REGISTERED; one additional narrative defect recorded;
## the open both-cutting risk RESOLVED REAL (witness T6)

The second hand (λ62, session ses_e07d99e49ffeJdFcSl9xPbpsCl —
recovered after a silent first-turn death via session continuation;
report audits/critique-l62-finding111.md; scratch
audits/scratch-l62/ with an INDEPENDENT machinery re-derived from
the written conventions, exact vertex enumeration, cross-validated
against the repo machinery on 10 instances): 5/6 VERIFIED + 1
PARTIAL. The main agent RE-RAN the auditor's l62_main.py first-hand
(39/39 PASS) and confirmed the frozen probe re-run is
BYTE-IDENTICAL to claimA_X3P-output.txt.

1. **Finding 111 (S5 the CONJUGATE-CUTTER) REGISTERED**: the
   auditor's OWN instance (b1=(1,1/2), rows (0,1;−2), (−1,2;+1))
   reproduces the full X3P profile independently; the kill
   re-derivations all check (47 non-flip ε₂≠0 tuples killed by
   exactly the four lemmas: 36 count-kills incl. D2 point-valued,
   5 τ-pin, 6 σ=id; the same-sign control dies at diagonal slots);
   the T3 mechanism at live outw verified; the recorded docstring
   defect (masked form constant −3/2; −13/6 the UNMASKED value)
   confirmed precisely.
2. **The open BOTH-CUTTING (configuration-T) risk is REAL —
   witness T6** (auditor-constructed: b1=(1,1), rows (2,1;−2),
   (−1,−2;+2)): both rows cut both mixed parents, B₁₁ = all-4
   (interior chord crossing), non-exempt, the same single ε₂≠0 hit
   ((0,0),(1,1),swap,swap) at both levels — a T2-level escape
   OUTSIDE the E-8 provisional menu; its exact T3-nullspace is
   {0}, so it transports only at terminal-constancy: NO new
   transport species. Recorded as finding 111's addendum (the
   "sixth-species candidate" of the remit: the escape class
   exists at the T2 level; the transport taxonomy is unchanged).
3. **One additional narrative defect (immaterial, recorded)**: the
   docstring P6 "e.g." equation −v₂x₁ = v₁((2/3)x₂−5/6) is NOT an
   actual T3 constraint of the flip (the image of the joint
   ((1,0),(0,1)) is ((0,1),(0,1)); the quoted RHS would need the
   ABSENT joint ((0,1),(1,0))). The REAL pair constraint
   0 = v₁((2/3)x₂−5/6) + v₂(−x₁+x₂+1) holds; the conclusion v = 0
   is unaffected. The frozen claimA_X3P.py docstring stays frozen
   (verbatim record); this layer is the correction of record.
