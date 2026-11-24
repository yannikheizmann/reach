# exp-011 analysis — 2026-11-16

Run: `python3 run_exp011.py`, 5.9 s wall (M1, CPU-only), exact
Fraction arithmetic, **zero sampling anywhere** (every check is an
exact key comparison or bit-exact tuple equality). Full JSON:
`results/results.json`.

## Outcome vs pre-registration

| Prediction | Outcome |
|---|---|
| S-0 key mirror (chain_key == net_key) | **3280/3280** — pass |
| P-A per-step soundness (all states, both modes) | **0 failures** (every emitted move's before/after keys exactly equal; ~7k states canonical + ~8k minimized) |
| P-B canonical endpoints bit-exact | **3280/3280** — pass |
| P-B′ minimized endpoints bit-exact | **3280/3280** — pass |
| P-C hand chains (11 instances, both modes) | **all match**, incl. the two pre-run-corrected chains (θ₂ order; flip_absorb minimized length) |
| P-D census | **D1 656 ✓, RAₖ 328 ✓, DUPE 192 ✓, G1 0 ✓; OR 2560→2528 MISS; KM 64→288 MISS** (diagnosed below) |
| P-D max chain length ≤ 7 | **max = 4** ✓ (dist {0:372, 1:865, 2:1264, 3:715, 4:64}) |
| P-E certificates | **2076 pairs across 95 multi-member classes replayed end-to-end, 0 failures**; all other pairs certified by assembly of individually P-A/P-B-verified chains |
| E-pair composite | **9 moves**, θ₁→θ₂, all states ≡_B, endpoint bit-exact θ₂ |
| P-F cost | 5.9 s total; per-net extraction O(W log W) + O(W) exact arithmetic per move |

## The two census misses (honest record; prediction errors, not code errors)

Both misses are errors in MY pre-registered combinatorial
bookkeeping, diagnosed exactly and reconciled to the last net:

1. **OR: predicted 2560, actual 2528 = 16 × 158.** The i=j
   opposite-sign pairs of a −t-crossing form (2 of 4 sign choices,
   32 nets) have their two identical rows merged by Phase 5's DUPE
   to weight ZERO and both rows KM-deleted BEFORE Phase 6 — there
   is no row left to flip. This is correct extractor behavior (the
   hyperplane group has J(H) = 0: a cancelled kink contributes no
   σ(t) term; its would-be affine remainder is also absent because
   BOTH rows vanish — wσ(u) + (−w)σ(u) = 0 identically). My count
   assumed the flip always happens. Corrected formula: per
   −t-crossing form, 39 i<j partner pairs × 4 sign choices + the
   i=j pair in its 2 same-sign choices = 158 flips; 16 × 158 =
   2528. ✓ reconciled.
2. **KM: predicted 64, actual 288 = 192 + 96.** Two bookkeeping
   errors of mine: (a) EVERY DUPE merge zeroes the second row, so
   every merge emits one KM (I had counted only zero-sum merges);
   (b) zero-sum merges zero BOTH rows (two KMs). Corrected count:
   i=j crossing pairs (128 nets): 64 same-sign × 1 KM + 64
   opposite-sign × 2 KMs = 192; antipodal pairs (64 nets): 32
   same-sign × 1 + 32 opposite-sign × 2 = 96; total 288. ✓
   reconciled.

**Independent consistency check** (found during diagnosis): the
zero-function class of exp-010 (112 nets) decomposes exactly as
64 (i=j opposite-sign crossing cancellations) + 40 (both rows
box-dead) + 8 (both-affine opposite-sign cancellations) = 112. ✓

The extractor itself is vindicated independently of the census: P-A
(soundness of every step) and P-B/P-B′ (bit-exact endpoints against
exp-010's independent construction) pass 3280/3280 in both modes.

## What is now established

1. **The chain extractor works**: every net in scope reaches its
   M004 canonical form (and minimized form) through an explicit
   sequence of individually-sound moves, with exact per-step
   verification. Chains are short (mean 1.77 moves, max 4 on the
   grid; θ₁/θ₂: 4 and 5).
2. **Box-completeness (shallow) — the M003 §5 open-2 closure.**
   The move set
   M = {G1 (rescale+perm), DUPE, KM±, D1±, RAₖ, OR}
   (CA, N1′, D1′ all subsumed: CA = zero-gradient RAₖ; N1′ =
   multi-OR with constant compensation; D1′ = KM) is COMPLETE for
   ≡_B on shallow nets: any two nets equal on B are connected by a
   finite M-chain. Proof (general, all widths, d-generic):
   canonicalize both (the extractor's construction; each phase a
   sound move by the lemmas; endpoint = the M004 canonical form by
   M004 Thm 1) and reverse the second chain (each move invertible
   as an M-move). Mechanical verification: 3280/3280 chains to
   canonical, 3280/3280 to minimized, 2076 same-key pairs replayed
   as concatenated chains with 0 failures. The earlier list
   {G1, DUPE, KM, CA, N1′, D1, D1′} is NOT complete — the x₁-witness
   pair needs OR, and external re-anchoring needs RAₖ; both are
   now identified and proved.
3. **The exp-006 rigidity pair is constructively connected.**
   θ₁ = σ(x₁)−σ(−x₁)+σ(x₂) and θ₂ = σ(−x₂)+σ(x₁+x₂)−σ(−x₁−x₂)
   are connected by an explicit 9-move box-chain (4 + reversed 5),
   every intermediate state ≡_B, endpoint parameter-bit-exact θ₂.
   M003 Theorem 4.3 (fixed-width-3, globally-sound moves: rigid)
   and this result (all-widths, box-sound moves: connected) are
   both true — rigidity was a property of the restricted move
   graph, exactly as M004 Corollary 3 anticipated. The chains pass
   through width 4 (the affine carrier) — outside the slice where
   the rigidity theorem lives.
4. **E4 accounting.** Chain extraction costs O(W log W) exact
   arithmetic + O(W) per move (5.9 s for 3280 nets × 2 modes,
   including all verification and 2076 composite replays). The
   chains double as certificates: a same-function claim between
   two nets is checkable by replaying stored moves with exact key
   comparisons — no sampling, no signatures, no collisions.

## Scope and honesty

- OR and RAₖ are box-only (they change the global function off B).
  The theorem is about ≡_B-classes, which is the question M003 §5
  open-2 asked. Ramakrishnan's global classification is untouched.
- Mechanical coverage: the 3280-net Part D grid (width 2) + hand
  instances (width ≤ 3, incl. a non-primitive-λ G1 case and a
  constant-form RAₖ case). The construction and lemmas are
  width- and d-generic; the run verifies the implementation.
- The census misses above are recorded as pre-registration errors
  (the third such honest miss in the programme: exp-009's naive
  jump-size miss, exp-010's minimality lemma refutation, now
  exp-011's census bookkeeping). The corrected counts reconcile
  exactly with the run.
