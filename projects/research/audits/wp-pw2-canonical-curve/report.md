# WP-PW2 — canonicalize-BEFORE-slice (H036 P-W2, the lane's headline) — report

- Lane: `audits/wp-pw2-canonical-curve/`. PROVISIONAL §18/§28 until
  the orchestrator adjudicates below. Prereg: `skeleton.md` (commit
  be90063, frozen BEFORE the run, including the two draft-review
  corrections made at scratch, pre-registration: the SIDE-SYMMETRIC
  B-K1 accounting — the curve arms reconstruct the canonical shape
  and pay P7's side byte exactly like the canonical floor does —
  and the T0′ third declared tag swap rnd-a0-s0 → rnd-a1-s0, the
  drafted tag being certified-constant with no curve to check).
- Registered run: start `Sun Nov 22 19:27:23 CET 2026`, end
  `Sun Nov 22 19:28:07 CET 2026`, wall 44.1 s, ONE process, nice 19,
  python 3.12.0, numpy 2.5.5. **114 checks, 0 FAILS.** Raw:
  `results-pw2.json` (recomputed twice, byte-identical),
  `run-output-pw2.txt`.
- Substrates sha-pinned at load, READ-ONLY: pw1exec
  `878355d208103c24` (the P-W1 curve pipeline + WP-H machinery),
  p7exec `b24933cac0f8358d` (`canonicalize_A` only + `same_net`).

## Headline verdicts (frozen bars)

- **B-K1: ENTROPY-COUPLING-ONLY — 0/29 hits** (22 nonconstant
  trained + 7 nonconstant random; 14 trained + 2 random
  certified-constant nets excluded per the P7 precedent). No
  ADDR-CAN arm (canonical address order, any granularity, any
  family) beats both baselines under the side-symmetric accounting.
  Decomposed: the canonical curve arm NEVER beats even the raw
  canonical floor (0 strict wins, 3 ties, median **1.33× worse**)
  — on canonical nets the curve representation is byte-WORSE than
  plain entropy coding. **Canonicity is NOT a compression
  precondition for curves at toy scale; the P7 win is
  entropy-coupling (dead-unit removal), not curve-coupling.**
- **B-K2 (the addendum's question, measured directly): the apparent
  improvement is parameter DELETION, not gauge-induced
  compressibility.** Median addr_can/addr_orig = 0.667 overall —
  but on the 9 C7-only nets (no removals fired, identical param
  count) the ratio is **exactly 1.0 at the median** (spread
  0.88–1.11): reordering alone does not make the weight sequence
  more curve-compressible AT ALL. The 20 removal nets drive the
  0.596 median — canonicalization's byte effect on curves is
  wholly dead-unit deletion (fewer points to code). Survival
  readout: P-W1's B2 winners that are nonconstant (11/25; the
  other 14 are certified-constant — canonicalization deletes
  their entire substance) survive at **10/11** — the quantile
  gain survives canonicalization, charged with the side byte.
- **B-K3 (mechanism diagnostic): the free canonical (lex) order
  captures little of the quantile structure.** Median
  sort_can_noperm/addr_can = 0.9 (min 0.29) — the SORT still
  beats the lex order on the canonical nets, but the sorted order
  remains behind the unwaivable permutation wall (P-W1 B1). The
  lex sort's first-column monotonicity carries only a minor part
  of the value-sorted gain.

## Frozen predictions vs outcomes

- **P-A (sharpened null) — CONFIRMED, both clauses:** B-K1 fails
  on all 22 (indeed all 29); B-K2 ≈ 1 on C7-only nets (exactly
  1.0 at the median), the removal nets driven by multiplicity
  loss as predicted.
- **P-B (the surprise) — did not fire.** No net's canonical-order
  curve beats both floors.

## Controls (all green)

- **T0:** WP-H row zero byte-match on the 3 declared nets (err +
  ent_bytes at every b).
- **T0′:** P7 reproduction — canonical sizes + changed + floors on
  ALL 29 nonconstant nets, the full canonical curve byte-match on
  the 3 declared nonconstant nets (bump-a0-s1, bump-a1-s0,
  rnd-a1-s0), and the const classification on all 45 — all byte-
  match `results-wpp7.json`.
- **B4:** table ≡ row zero (3 original nets) and table-CAN ≡ the
  canonical curve's own symbol stream (3 canonical nets), exact
  multiset equality.
- **RED battery + perm hand-cases:** the imported P-W1 smoke
  (55 checks incl. the amendment-4 perm_bytes hand-cases) green ×2,
  determinism byte-identical; RED-permutation green.
- **Value-path guard:** inherited (floats only in cost-model reals
  + the declared rationalized T3 basis).

## Integrity note (nothing silent)

The scratch end-to-end (pre-registration, pre-commit) initially
showed an apparent B-K1 "hit" (bump-a0-s1: arm 2 vs c16 3) — an
UNFAIR comparison: the curve arm reconstructs the canonical shape
but the comparison had not charged it P7's side byte. Fixed at
draft review BEFORE the run (skeleton §3 + executor): under the
side-symmetric rule that net is a TIE with the canonical floor
(2+1 = 3 = c16), not a win, and the run confirms 0 hits. This is
the amendment-4 lesson (cost-model constants and accounting rules
are code) applied at the right time — pre-registration, not
post-hoc adjudication.

## Decisions changed (rule-21 audit)

1. **The lane's headline question is answered: NO** —
   canonicalizing the parameters does NOT make the weight sequence
   more curve-compressible (B-K2: 1.0 median on C7-only nets), and
   POST-HOC canonicalization is not a curve-compression
   precondition (B-K1: 0/29; the curve is a byte-LOSS on canonical
   nets, median 1.33×). The P7 byte win is entropy-coupling. The
   ILWP-scoped novelty perimeter point (v) — POST-HOC
   canonicalization as the predictability intervention — is
   measured DEAD at toy scale; the lane does not pursue it further.
2. **H036's boundary law closes at toy scale:** slice → order →
   fit g → restore fails against honest accounting on every axis
   measured — chosen orders (P-W1 B1: permutation wall), canonical
   free orders (P-W2 B-K1: lex order curve-neutral, curves lose to
   the canonical floor), granularity (M2: columns dead), and the
   only surviving structure (the sorted/quantile mechanism, B-K3 +
   survival 10/11) is provably locked behind the permutation wall.
3. **P-W3 remains the cheap formalization leg:** the gap datum is
   banked (P-W1 B3: greedy = exact optimum, closed-form on
   scalars); what remains is the formalized orderer definition +
   gap law, then the lane closes and the scale-up leg is queued on
   real-corpus availability.
