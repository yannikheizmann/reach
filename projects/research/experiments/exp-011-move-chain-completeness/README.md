# exp-011 — Move-chain extraction → box-completeness for shallow nets

Pre-registered 2026-11-16, BEFORE the run. Exact rational arithmetic
(Fractions), CPU-first. Closes the last open piece of M003 §5 open-2
(move-chain completeness) and upgrades M004 Corollaries 3–4 from
"canonicalize identically" to explicit move-list connectivity.

## 1. The question

M004 constructs, for every shallow net N, its canonical form C(N)
(the M004 Theorem 1 canonical PWL decomposition, realized as a net).
The construction is direct — it is NOT a priori a sequence of legal
moves. The open question (M003 §5 open-2, "the remaining question is
MOVE-CHAIN completeness — exhibiting explicit chains from nets to
their M004 canonical forms via sound moves (exp-011)"):

> Is there a finite list M of individually-sound moves such that any
> two shallow nets with f = f′ on B are connected by an M-chain?

This experiment answers YES constructively: a deterministic chain
EXTRACTOR that emits, for any net, the explicit move sequence to its
canonical (and minimized) form, with every intermediate state exactly
≡_B the original — plus the box-completeness theorem assembled from
the extractor's construction (general widths/dimension, with
mechanical verification at grid scale).

## 2. The move set M

Vertices: shallow nets N = (units, C), units = rows (a, β, w),
f = Σ wⱼσ(aⱼ·x + βⱼ) + C, ALL widths ≥ 0, on the box
B = [−2, 2]². Every move below is SOUND ON B (f|_B preserved); the
first five are recorded (global-sound where noted), the last two are
new box-relators proved here.

- **G1** (M002 §6): positive rescaling (u, w) ↦ (λu, w/λ), λ > 0,
  and row permutations. Sound on ℝ² (recorded, exp-003 24/24).
- **DUPE** (M003 3.1): rows i, j with identical forms: replace
  (wᵢ, wⱼ) by any (w′ᵢ, w′ⱼ) with w′ᵢ + w′ⱼ = wᵢ + wⱼ. Sound on ℝ²
  (σ(λg) = λσ(g); recorded, exp-004). Merge convention here:
  (wᵢ + wⱼ, 0).
- **KM** (M003 3.4): a zero-weight row (w = 0) may be deleted or its
  form freely changed. Sound on ℝ² (recorded). Subsumes D1′ 3.2
  (box-alive output-dead row freedom: same w = 0 condition).
- **CA** (M003 3.5): constant-form absorption. Sound on ℝ²
  (recorded). Subsumed by RAₖ below (zero-gradient special case);
  never emitted separately by the extractor.
- **D1** (box-dead deletion): a row with u < 0 on B (max_B u ≤ 0)
  contributes σ(u) = 0 on B and may be deleted; inverse = add a
  box-dead row. Sound on B (recorded; the inverse is sound on B).
- **RAₖ (affine-channel re-anchoring) — NEW.** Let S be the set of
  box-affine-live rows of N (each u ≥ 0 on B, so σ(u) = u there;
  includes constant forms), and let A = Σ_{j∈S} wⱼuⱼ be the
  channel's total on-B function (affine). RAₖ replaces S ∪ {C} by
  any S′ ∪ {C′} where every row of S′ is box-affine-live and
  Σ_{j∈S′} w′ⱼu′ⱼ ≡_B A + const (the constant absorbed by C′).
  *Proof of soundness.* Outside S ∪ {C} nothing changes. On B the
  total is Σ_{kinks} + A + C before and Σ_{kinks} + A′ + C′ after;
  A′ = A + const by hypothesis and C′ − C = −const. ∎ Note RAₖ
  cannot change the channel's gradient — it only re-realizes it.
  Realization convention here: the canonical carrier
  σ(g·x + 2‖g‖₁ + 1)·1 with C = c − (2‖g‖₁ + 1) when the channel
  total is g·x + c with g ≠ 0; the empty channel with C = c when
  g = 0. (Any affine total is realizable this way, so RAₖ is always
  applicable to any channel.)
- **OR (orientation re-normalization) — NEW.** One crossing row
  (u, w); flip the form: (u, w) ↦ (−u, w), and simultaneously
  re-realize the channel with total increased by exactly w·u
  (via RAₖ-style replacement; always realizable, see above).
  *Proof of soundness.* σ(u) = σ(−u) + u pointwise on ℝ, so
  wσ(u) = wσ(−u) + wu as functions on B; the channel's prescribed
  increase w·u is affine and restored exactly. ∎ The inverse flip
  is again an OR (compensation −w·u).

Subsumption remarks: N1′ (M003 2.3) = flip each row of S by OR and
re-realize; applicable exactly when Σ_{i∈S} wᵢuᵢ is constant, which
the channel absorbs into C — so N1′ ⊆ OR ∘ RAₖ on B. CA = RAₖ with
zero channel gradient. D1′ = KM. The emitted alphabet is therefore
expected to be {G1-rescale, PERM, DUPE, KM, D1, RAₖ, OR}.

**M is a move graph on nets of ALL widths** (D1, KM, RAₖ change row
count; OR may introduce/delete the carrier row). This is a different
graph from M003 Theorem 4.3's (fixed width 3, globally-sound moves),
and the two results do not conflict: the E-pair is rigid THERE and
connected HERE (see P-C).

## 3. The chain construction (extractor algorithm)

Input: net N (any width). Output: explicit moves + intermediate
states, ending at C(N) (canonical mode) or M(N) (minimized mode).
Track the channel total (g, c) — the on-B function of the
box-affine-live rows plus C.

- Phase 0 — KM: delete zero-weight rows.
- Phase 2 — D1: delete box-dead rows (u < 0 on B).
- Phase 3 — RAₖ-initial: the box-affine-live rows + C realize
  (g₀, c₀) = (Σ wⱼaⱼ, Σ wⱼβⱼ + C); re-realize canonically (carrier
  or empty). Skip if already the canonical realization (no-op).
- Phase 4 — G1-rescale: each crossing row (u, w) with primitive
  u = λt: rescale to (sign(λ)·t, w|λ|). Skip when |λ| = 1 (no-op).
- Phase 5 — DUPE: merge rows with identical (a, β): weights
  (wᵢ + wⱼ, 0); KM the zero rows.
- Phase 6 — OR: flip every remaining −t-oriented row (form −t
  under Phase 4 normalization) to +t, each with channel compensation
  += w·(−t) = −wt and immediate canonical re-realization.
- Phase 7 — DUPE again (flipped rows may collide with existing +t
  rows of the same hyperplane); KM zero rows (this deletes cancelled
  hyperplane groups, whose remainders are already in the channel).
- Phase 8 — PERM: sort rows to the canonical order (sort key
  (a-tuple, β, w), matching exp-010).
- Minimized extension (mode 2): from the canonical endpoint, apply OR
  to the deterministic flip set S of exp-010's minimized_form (the
  first subset in (size, lex) order with Σ_{i∈S} Jᵢaᵢ = −g; derived
  by diffing the two forms, cross-checked against the cover
  condition), then PERM to the minimized order.

The final channel total is provably the M004 residual (g, c): the
only gradient/constant transfers are the OR compensations, which
are exactly the λ < 0 affine remainders −Jⱼtⱼ of the M004 jump
formula (and, in mode 2, their undoing Σ_S Jᵢtᵢ). The endpoint
therefore equals exp-010's canonical_form/minimized_form BIT-EXACT
— this equivalence is exactly what P-B/P-B′ tests.

## 4. Pre-registered predictions

- **S-0 (sanity)**: the chain-repr reimplementation of net_key
  (chain_key on (units, C)) equals exp-010's net_key on all 3280
  grid nets. Required 100% before anything else is read.
- **P-A (per-step soundness)**: for every emitted move, the state
  before and after have EQUAL keys (exact key comparison, no
  sampling). Expected 100% over all grid nets (both modes) + all
  hand instances. A failure is either an implementation bug or a
  refutation of a soundness lemma as applied — each would be
  diagnosed and recorded honestly.
- **P-B (endpoint exactness, canonical mode)**: every chain ends
  BIT-EXACTLY at exp-010's canonical_form(net_key(net)): 3280/3280
  + hand instances. This is the theory-critical check: the channel
  bookkeeping (exact OR compensations) must equal the 3-point
  residual fit of exp-010. Any mismatch = the remainder accounting
  is wrong somewhere = potential theory error, not a typo.
- **P-B′ (endpoint exactness, minimized mode)**: extended chains end
  bit-exactly at minimized_form(net_key(net)): 3280/3280.
- **P-C (pre-registered hand chains, derived above the run)**:
  - θ₁ = σ(x₁) − σ(−x₁) + σ(x₂): chain **[OR, DUPE, KM, KM]** (4
    moves) → {σ(x₂)·1, σ(x₁+3)·1}, C = −3.
  - θ₂ = σ(−x₂) + σ(x₁+x₂) − σ(−x₁−x₂): chain **[OR, OR, DUPE,
    KM, KM]** (5 moves; the extractor flips −t rows in row order:
    flip the −x₂ row first with channel += −x₂, carrier σ(−x₂+3),
    C = −3; then flip the −(x₁+x₂) row with channel += x₁+x₂,
    carrier re-anchored to σ(x₁+3), C = −3; merge the two
    x₁+x₂ rows, both zeroed) → same endpoint as θ₁. [Pre-run
    correction 2026-11-16: the original derivation listed the
    flips in the opposite order, [OR, DUPE, KM, KM, OR]; both are
    valid sound chains with the same 5 moves and endpoint — the
    registered prediction is the EXTRACTOR's deterministic row
    order.]
  - Composite θ₁→θ₂ = chain(θ₁) + reversed chain(θ₂) = **9 moves**,
    all states ≡_B, endpoint bit-exact θ₂. THE constructive
    box-resolution of the exp-006/M003-Thm-4.3 rigidity pair: rigid
    in the fixed-width-3 global move graph, connected in 9
    width-varying box-sound moves.
  - x1_inbox = σ(x₁) − σ(−x₁): **[OR, DUPE, KM, KM]** → {σ(x₁+3)},
    C = −3. x1_left = σ(x₁+3) − 3: **[]** (already canonical).
    x1_right = −σ(3−x₁) + 3: **[RAₖ]** → {σ(x₁+3)}, C = −3.
  - two_kink = σ(x₁)+σ(x₂): **[PERM]**. zero_dead
    = σ(x₁−3)+σ(−x₂−3): **[D1, D1]** → (∅, 0).
  - scaled_pair = σ(2x₁) − σ(−2x₁): **[G1, G1, OR, DUPE, KM, KM]**
    (rescale both to primitive ±x₁ with weights ±2) → {σ(2x₁+5)},
    C = −5. Exercises G1-rescale (grid forms never do).
  - constant_unit = 3σ(5) + 7: **[RAₖ]** → (∅, 22).
  - kink_plus_antiparallel_affine = σ(x₁) + σ(−x₁+3): canonical
    **[PERM]**; minimized **[PERM, OR]** → {σ(−x₁)}, C = 3.
  - flip_absorb = σ(x₁) + σ(−x₂): canonical **[OR, PERM]**;
    minimized **[OR, PERM, OR]** → {σ(−x₂), σ(x₁)}, C = 0
    (returns to the original net's unit set; after the extension
    flip deletes the carrier the remaining rows are already in the
    minimized sort order — no trailing PERM). [Pre-run correction
    2026-11-16: originally registered as [OR, PERM, OR, PERM];
    walking the deterministic conventions showed the final state is
    already sorted.]
- **P-D (census, canonical mode, grid)**: sharp counts derived from
  the form-pair structure of the Part D grid (820 form-pairs × 4
  sign choices = 3280 nets):
  - D1 = **656** (616 nets contain ≥1 dead row — the 4 axis-β=−3
    forms; 576 single-dead nets emit 1, 40 double-dead emit 2).
  - OR = **2560** (16 crossing forms are −t-oriented under
    primitive_t — axis (−1,0),(0,−1) at β ∈ {−1,0,1} and diagonals
    (−1,−1),(−1,1) at all β — one flip per net containing the form:
    39 i<j pairs + 1 i=j pair per form, × 4 sign choices).
    [Pre-run correction 2026-11-16: first registered as 2624 by
    counting both rows of i=j pairs; but Phase 5 merges identical
    rows BEFORE Phase 6, so an i=j −t pair emits ONE flip, not
    two: 16 × 40 × 4 = 2560.]
  - DUPE = **192** (128 crossing i=j pairs + 64 antipodal
    same-hyperplane i<j pairs: {(d,β), (−d,−β)} both crossing).
  - KM = **64** (post-DUPE zero rows: the 32 antipodal pairs with
    opposite signs v₁+v₂ = 0, two rows zeroed each).
  - RAₖ = **328** (616 nets have ≥1 axis-β=3 affine row; 288 are
    already canonically realized — exactly one affine row equal to
    the carrier with the right C — and skip; 288 weight-(−1) + 40
    double-affine nets emit).
  - G1-rescale = **0**, CA = **0** (grid forms are primitive with
    |λ| = 1; constant forms absent; subsumed).
  - PERM: reported, not sharply predicted.
  - Max canonical chain length ≤ **7**; minimized extensions add
    |S| OR-moves + ≤ 1 PERM.
- **P-E (box-completeness certificate)**: for every grid class
  (key-equality class) with ≥ 2 members, and one sampled pair per
  class up to exp-010's caps, the concatenated chain
  chain(a) + reversed chain(b) is assembled and its stepwise
  soundness is certified (each component step already P-A-verified;
  the assembly's endpoints are parameter-bit-exact a and b).
  Report: classes covered, pairs certified. Showcase: the 9-move
  θ₁→θ₂ composite with full state replay.
- **P-F (cost)**: wall-clock of the full run; per-net extraction is
  O(W log W) (sorting) + O(W) exact arithmetic per move; the total
  chain data stored for hand instances + samples, summary stats for
  the grid.

**Theorem (box-completeness, shallow; to be recorded in M004 on
confirmation).** Any two shallow nets N, N′ with f_N = f_N′ on B are
connected by a finite M-chain. *Proof.* The extractor (Phases 0–8)
constructs, for every shallow net, an explicit M-chain to its M004
canonical form C(N); each step is sound on B by the lemmas above.
By M004 Theorem 1, f_N = f_N′ on B ⟺ KEY(N) = KEY(N′) ⟺ C(N) =
C(N′). Every M-move is invertible as an M-move (G1, DUPE, KM, CA
globally; D1⁻¹ = dead-row addition, RAₖ⁻¹ = RAₖ, OR⁻¹ = OR on B).
So N → C(N) = C(N′) → N′. ∎ Scope: box equality (not global);
all widths; d-generic construction, d = 2 mechanically.

**Refutation conditions**: any P-A step failure (a move as
implemented is not sound); any P-B/P-B′ endpoint mismatch (the
remainder accounting diverges from the residual fit); any P-C chain
mismatch (a hand derivation wrong — recorded as erratum, as in
exp-010's minimality lemma).

**Honest scope notes**: OR and RAₖ are box-only (they change the
global function off B; the carrier is box-live by construction).
The global classification (Ramakrishnan's theorem, M003) is
untouched — box-completeness is strictly about ≡_B-classes, which
is what M003 §5 open-2 asks. The mechanical run covers the 3280-net
Part D grid (width 2) + hand instances (width ≤ 3 incl. a
non-primitive-λ case); the construction itself is width- and
dimension-generic, and the theorem is proved generally in the
notes; the run verifies the implementation.
