# exp-007 — The deep frontier: twin-at-depth, swallowed kinks, and a
# shallow cluster self-check

Status: **PRE-REGISTERED (2026-11-16), not yet run.** All predictions below
were hand-derived BEFORE any mechanical run. Exact rational arithmetic
throughout. Cost: seconds for Parts A/B (nets of ≤ 3 hidden units per
layer, ≤ 4×8 pattern combos each); Part D ≈ 3.3k tiny width-2 nets × 49
exact samples + within-cluster dense re-verification (minutes at most).

## Context

C1″-shallow is proved (M003 Thm 4.2: shallow QDADD = single-source star
onto FP; T-FP corollary). The open frontier is C1″-deep: do same-function
deep nets have isomorphic QDADDs (abstract level-graded graphs, terminal
values)? M003 conjectures it only UNDER kink-propagation-type conditions
(BBM P(c)-family; Grillo–Montúfar cancellation-free/LRA). This experiment
probes both directions of that conjecture:

- **Part A** tests the positive side: the N1 negation-complement
  transplanted to level 2 — if the correspondence closes level-by-level,
  the shallow lemmas really do extend (as sufficient conditions).
- **Part B** tests the negative side: a swallowed-kink family
  (M003 Remark 3.6's scenario, now sharpened). Hand analysis below
  predicts the UNRESTRICTED C1″-deep is FALSE: a same-function pair
  whose level-2 state counts differ (4 vs 2, all full-dim) because a
  cancellation-swallowed hyperplane exits the box. The conditional
  conjecture survives with a sharper condition.
- **Part D** is a scale self-check of the shallow theory (T-FP + the
  junk characterization L2) on a small exact grid of width-2 nets.

## Part A — deep twin (N1 at level 2)

N_A = [2,2,3,1]:
  L1: A₁ = [[1,0],[0,1]], b₁ = (0,0)  (passthrough: u = (x₁, x₂))
  L2: A₂ = [[1,1],[−1,0],[0,−1]], b₂ = (−2,−1,−1)  (the verified
      shallow-twin row structure, operating on σ₁ = (σ(x₁), σ(x₂)))
  out: W = (1,1,1), C = −6
N_A′ = same L1; A₂′ = [[−1,−1],[1,0],[0,1]], b₂′ = (2,1,1); W = (1,1,1),
C′ = −10  (N1-negation of ALL level-2 rows).

Hand derivation. v·A₂ = (1,1,1)·rows = (0,0); C′ = v·b₂ + C = −4 − 6 =
−10. Apply the N1 lemma to g(y) = v·σ(A₂y + b₂) + C as a function of
y ∈ R²: g′(y) = σ(−A₂y−b₂)·v + C′ = g(y) for ALL y ⟺ vA₂ = 0 ∧
C′ − vb₂ = C — both hold. Compose y = σ₁(x): f_{N_A′} = f_{N_A} on all
of R². Level-by-level diagram effects (hand-proved, layer-local):
- L1 states: identical (σ₁ untouched).
- L2 masked forms: m′ = −m componentwise (A₂′·diag(s₁)·A₁ = −A₂·diag(s₁)·A₁;
  bias −A₂·diag(s₁)·b₁ − b₂ = −(A₂·diag(s₁)·b₁ + b₂) — note b₁ = 0).
- Half-spaces: {g ≥ 0} ↦ {−g ≥ 0} = {g ≤ 0} — the bit-complement
  (σ₂, t) ↦ (−σ₂, 1−t) leaves the accumulated x-region LITERALLY
  IDENTICAL (constraint encoding: bit s=1 gives (−w, bb), bit s=0 gives
  (w, −bb); negating (w,bb) and flipping s gives the same constraint).
- Terminals: τ′(s₁, 1−t) = W·diag(t)·m + (C′ − v·m) where
  v·m = v·A₂·diag(s₁)·(A₁x+b₁) + v·b₂ = 0 + v·b₂ = −4 is CONSTANT
  (the x-dependence dies by v·A₂ = 0), so C′ − v·m = C: terminal maps
  EXACTLY EQUAL.

Predictions:
- **P-A1** f-equality: func_equal(N_A, N_A′, n=500) = True.
- **P-A2** level-1 state sets IDENTICAL (1 state each, same key).
- **P-A3** level-2 state sets correspond under σ₂ ↦ −σ₂: mapping N_A's
  level-2 state keys (negate masked matrix AND bias componentwise) gives
  exactly N_A′'s level-2 state set (same cardinality, bijection).
- **P-A4** level-2 joint sets correspond: {(negate(σ₂), 1−t)} maps
  N_A's feasible joints onto N_A′'s, bijectively (identical regions).
- **P-A5** terminal state sets EXACTLY EQUAL.
- **P-A6** full-dim filtering commutes with the correspondence (identical
  regions ⟹ identical dims): the QDADDs are isomorphic at every level.
  (Mechanically: per-(s₁,t) accumulated dim via box + L1 cons + L2 cons,
  exact; dims match under the map.)

Falsification: any P-A failure would mean the layer-local N1 argument
breaks at depth — a genuine new phenomenon (and a hole in the proof
above); investigate before any claim.

## Part B — swallowed kink: the unrestricted C1″-deep is (hand-)refuted

Family (all [2,2,3,1], differing only in the level-1 bias of unit 1):
  L1: A₁ = [[1,0],[0,1]], b₁ = (δ, 0)   → u₁ = x₁ + δ, u₂ = x₂
  L2: A₂ = [[1,−1],[1,−1],[0,1]], b₂ = (0,0,0)
       (m₁ = u₁ − u₂, m₂ = u₁ − u₂ — DUPLICATE rows; m₃ = u₂)
  out: W = (1,−1,1), C = 0
N_B (δ=0), N_B½ (δ=½), N_B₅ (δ=5).

Function (hand): f = σ(m₁) − σ(m₂) + σ(m₃) = 0 + σ(σ(x₂)) = σ(x₂) for
ALL THREE nets, GLOBALLY (σ(σ(t)) = σ(t)). The m₁/m₂ pair is an
output-cancelling duplicate: u₁'s kink is SWALLOWED (it propagates into
m₁, m₂'s hyperplanes {x₁+δ−x₂ = 0} but vanishes at the output) — M003
Remark 3.6's scenario, with A₂[:,1] ≠ 0 (so D1″ does NOT apply).

Level structure (hand, on B = [−2,2]²):
- u₁'s hyperplane: δ=0: {x₁=0}; δ=½: {x₁=−½} — both CROSS B (4 full-dim
  level-1 patterns); δ=5: {x₁=−5} MISSES B: u₁ = x₁+5 ∈ [3,7] on B —
  box-alive, bit s₁ FORCED to 1 (s₁=0 patterns B-empty).
- Level-2 states (masked (A₂·diag(s₁)·A₁, A₂·diag(s₁)·b₁ + b₂)):
  N_B and N_B½: 4 states (one per s₁; rows depend on diag(s₁), biases on
  b₁ — all 4 keys distinct in both nets, bijecting by s₁);
  N_B₅: 2 states (s₁ ∈ {(1,0),(1,1)}).
- All level-2 states are full-dim-reachable (each s₁-region is full-dim
  where feasible — the s₁-joint's accumulated region is the level-1
  pattern region).
- Terminals: on full-dim paths t₁ = t₂ (duplicate masked forms: mixed
  bits degenerate — the {m-form = 0} hyperplane), so the terminal is
  t₃·(m₃-form) + 0 ∈ {0, x₂}; T-FP: f = σ(x₂) on B has pieces {x₂, 0}.

**The refutation:** N_B vs N_B₅ are the same function (globally!) with
QDADD level-2 state counts 4 vs 2 — both all-full-dim. The abstract
level-graded graphs are NOT isomorphic. Same function does NOT imply
QDADD correspondence at depth: **unconditional C1″-deep is FALSE.**
**The control:** N_B vs N_B½ (hyperplane moved but STILL INSIDE B):
4 ↔ 4, keys biject (s₁ ↦ s₁; same rows; biases (0,0,0) vs
(½,½,0)/(0,0,0)), full-dim joint structure corresponds, terminals
equal — correspondence HOLDS. The failure is exactly the
feasibility-REGIME change (hyperplane exiting the box), not the kink
move itself.

Predictions:
- **P-B1** all three nets: f = σ(x₂) (pairwise func_equal n=500; also
  equal to the 1-unit reference net σ(x₂)).
- **P-B2** level-1 feasible patterns: N_B: 4, N_B½: 4, N_B₅: 2.
- **P-B3** level-2 state counts: 4, 4, 2 (all full-dim-reachable).
- **P-B4** N_B vs N_B½: level-2 keys biject under s₁ ↦ s₁ (same rows;
  bias comparison as derived); joint structure corresponds; QDADDs
  isomorphic; N_B vs N_B₅: NOT isomorphic (headline).
- **P-B5** terminal sets of all three: EXACTLY EQUAL, {0-map, x₂-map}
  (= FP(σ(x₂)); T-FP survives the refutation — terminals stay
  canonical precisely where intermediates fail).

Falsification: if P-B4's control fails, the failure mechanism is not
regime-change — re-derive; if P-B5 fails, T-FP itself is in trouble.

Consequence (to be recorded in M003 §4 on confirmation): C1″-deep must
be stated with a REGIME-PRESERVATION / kink-visibility condition; the
BBM P(c)/GM cancellation-free conditions are NECESSARY, not merely
sufficient-looking. The deep QDADD is a canonical representation of the
PARAMETERIZATION'S COMPUTATION (move-class-canonical, Thm 4.1), not of
the function; function-canonicity at depth lives at the terminal level
(T-FP) plus conditionally at intermediate levels.

## Part D — shallow cluster self-check (T-FP + L2 at scale)

Grid: width-2 shallow nets, forms g = a·x + b with
a ∈ {(±1,0),(0,±1),(±1,±1)} (8 directions), b ∈ {−3,−1,0,1,3}
(±3 = hyperplane outside B: box-dead/box-alive regimes included);
ordered or equal form pairs, weights (v₁,v₂) ∈ {−1,1}². Total ≈ 3.3k
nets. Signature: exact f-values on 49 rational sample points
(x = −2 + 4k/7); bucket; within-bucket pairs re-verified by dense exact
sampling (n=300, different seed). For every VERIFIED same-function-on-B
pair: fingerprints (must be equal), naive terminal sets, degenerate-only
classification of any differences.

Predictions:
- **P-D1** every verified pair has EQUAL fingerprints (T-FP machinery
  self-check at scale; a single violation is a major finding).
- **P-D2** all naive terminal-set differences are degenerate-only
  (full-dim states coincide) — the L2 lesson at scale.
- **P-D3** soundness-bound instances are present and detected:
  FP-equal pairs with DIFFERENT functions (|x₁| vs −|x₁|-type) appear
  across different clusters — report their count (FP equality is not
  function equality).
- **P-D4** box-regime pairs cluster as expected (e.g., a box-dead-kink
  net clusters with the net whose kink-form is replaced by any other
  box-dead form — the D1 freedom).

Falsification: P-D1 violation ⟹ T-FP or the machinery is broken (major);
P-D2 violation ⟹ the junk characterization has a full-dim
counterexample (major); P-D4 failure ⟹ the D1 freedom is misstated.

## Cost accounting

Parts A/B: ≤ 32 accumulated-region dim computations per net (exact),
500-sample equalities — seconds. Part D: ~3.3k nets × 49 samples +
re-verification + fingerprint computation per net (2² patterns each) —
single-digit minutes pure Python on the M1. No artifacts beyond a JSON
results file (disk headroom respected).
