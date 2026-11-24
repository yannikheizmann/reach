# WP-P7 — canonical-form lane (creativity slot): report

Status: **PROVISIONAL** (§18/§28 of the protocol) until the
orchestrator adjudicates. All bars honest two-way; all certified
errors exact (integer/Fraction value paths; RED-float armed).

Scope (frozen skeleton f26511e + dated pre-run correction 07e60ce):
byte-canonical forms beyond permutation on the frozen exp-024 census
corpus (36 trained + 9 random controls), box B = [-2,2]^2, budgets
b = 0..10, gates eps <= 1/16 (bar) and 1/256 (context), floors =
empirical-entropy bytes (WP-H accounting, side byte charged when the
canonical parameter object differs from W).

Commit chain: eb56a2a (liveness) -> f26511e (skeleton frozen) ->
07e60ce (dated pre-run correction: C8 factor is c = D/g,
primitive-integer normalization; the "1/g" wording was a
transposition slip, intent governs) -> 5a2c644 (executor; smoke
battery caught 3 hand-expectation bugs pre-run) -> this commit
(registered run + results + report).

## Headline

**Structural canonicalization (arm A: box-dead removals) is the only
byte-winning rule family on this corpus — B-WIN REGISTERS at exactly
the threshold (11/22 nets >= 25% under row zero, 17/22 win outright),
B-ENT REGISTERS (median b=8 entropy ratio 0.674) — while scaling
(arm B) and the M004 shallow-key re-encoding (arm S) are exact but
byte-DEAD at these budgets, and half the nonconstant corpus (11/22)
is beyond the M004 shallow key entirely.**

## Controls (all green; 2529 checks, 0 fails)

- **T0 row-zero**: recomputed curves bitwise-equal frozen
  results-wph.json on all 45 nets x 11 budgets (bytes, ent-bytes,
  exact err strings) + per-net b8/bytes* aggregates.
- **Loader P1-P4**: corpus rebuild reproduces exp-024 run3 keys,
  sizes, drift (<= 1/16), final MSE.
- **B-EXACT**: eps_cert(W, C_A(W)) = 0 on 45/45, with a per-step
  certificate for every fired rule (each removal/merge/rescale
  certified against the pre-step state).
- **P-can-S**: all 16 keyed compiles certified eps = 0.
- **E0'**: all 22 nonconstant trained nets are lattice-only under arm
  A (removals + permutation only; C5/C6 never fired) and identity-
  quantized at b in {8,9,10}.
- **P5, P6 machinery equality** (original + canonical forms, incl.
  degenerate [2,0,0,1] constant check), **B-CONST**: the 14
  certified-constant tags equal WP-P1's frozen list.
- **RED controls**: naive +/- flip rejected (eps = 2 exactly, at
  x1 = +-2); RED-key force-compile of the beyond-witness rejected
  (eps != 0); RED-float raised; RED-overlay/RED-instrument/RED-float
  from the copied WP-H battery all fire.
- **Determinism**: battery x2 and production x2 byte-identical.
- **Venn vs census (run3)**: every canonical box-dead removal is
  grid-dead in the frozen census (clean subset; the converse fails as
  expected — grid-dead is weaker than box-dead, and C1 folds
  constant nets without per-unit removals).

## Bars (frozen, two-way)

| bar | prediction | result | verdict |
|-----|------------|--------|---------|
| B-WIN | >= 11/22 land >= 25% under row zero at eps <= 1/16 | win 17, >=25%: **11/22**, eq 0, worse 5, infeas 0 | **REGISTERS** (exactly at threshold) |
| B-ENT | median arm-A b=8 ent-bits ratio <= 0.85 | **0.674** | **REGISTERS** |
| B-CONST | C1 set = WP-P1's 14 const tags | 14/14 equal | passes |
| B-S | keyed/beyond census on trained | keyed 25 (14 trivial + 11 compiled), **beyond 11**, cap 0 | half the nonconstant corpus is beyond the shallow key |
| B-PM | +/- pair census predicted 0 | **0** pairs | honest null |
| B-RND | context only | 2 random const; 5 compiled; C3 fired 3x; armS beat armA once (rnd-a1-s2, 7 -> 6 bytes) | context |

## Per-net (22 nonconstant trained; rz = row zero, c = best canonical
floor incl. side byte; W = win, L = worse)

| net | rz16 | c16 | cls | rz256 | c256 | armA b8/rz | fired (C-rules) | armS |
|-----|------|-----|-----|-------|------|-----------|------------------|-----|
| bump-a0-s1 | 7 | **3** | W | 7 | 3 | 0.175 | C2,C3 | comp K=2 |
| pwl3-a2-s0 | 11 | **4** | W | 11 | 4 | 0.275 | C2,C3 | comp K=2 |
| pwl3-a0-s2 | 7 | 4 | W | 7 | 4 | 0.428 | C3 | comp K=3 |
| xor4-a0-s0 | 6 | 4 | W | 7 | 4 | 0.428 | C3 | beyond |
| xor4-a0-s2 | 6 | 4 | W | 7 | 4 | 0.428 | C3 | beyond |
| xor4-a1-s2 | 7 | 4 | W | 8 | 4 | 0.389 | C2,C3 | comp K=2 |
| fold-a0-s0 | 7 | 4 | W | 7 | 4 | 0.428 | C3 | comp K=2 |
| fold-a0-s2 | 7 | 4 | W | 7 | 4 | 0.428 | C3 | comp K=3 |
| xor4-a2-s1 | 10 | 6 | W | 11 | 6 | 0.476 | C2,C3 | comp K=3 |
| fold-a2-s2 | 10 | **6** | W | 10 | 6 | 0.462 | C2,C3 | beyond |
| fold-a0-s1 | 7 | 6 | W | 7 | 6 | 0.675 | C3 | beyond |
| fold-a1-s0 | 8 | 6 | W | 8 | 6 | 0.673 | C3 | comp K=1 |
| pwl3-a0-s0 | 7 | 6 | W | 7 | 6 | 0.687 | C3 | beyond |
| pwl3-a0-s1 | 7 | 6 | W | 7 | 6 | 0.687 | C3 | beyond |
| xor4-a0-s1 | 7 | 6 | W | 7 | 6 | 0.687 | C3 | beyond |
| pwl3-a2-s2 | 10 | 8 | W | 10 | 8 | 0.692 | C3 | comp K=5 |
| fold-a2-s0 | 10 | 8 | W | 11 | 9 | 0.699 | C3 | comp K=6 |
| bump-a1-s0 | 7 | 8 | L | 8 | 9 | 1.000 | (C7 only) | beyond |
| bump-a1-s1 | 7 | 8 | L | 8 | 9 | 1.000 | (C7 only) | beyond |
| bump-a2-s1 | 11 | 12 | L | 11 | 12 | 1.000 | (C7 only) | beyond |
| fold-a1-s2 | 7 | 8 | L | 7 | 8 | 1.000 | (C7 only) | comp K=6 |
| xor4-a1-s0 | 8 | 9 | L | 8 | 9 | 1.000 | (C7 only) | beyond |

Constant nets (14, excluded from bars): canonical form [2,0,0,1],
floor = 1 byte (0-byte entropy degeneracy, see below) vs row zero
5-10 bytes.

## Mechanisms and surprises (nothing silent)

1. **Dead-unit removal is the whole byte win.** Every win is arm A
   (C2/C3/C4); C5 and C6 never fired on trained nets; the census Venn
   confirms the removals are exactly the box-dead subset of the
   run3 grid-dead units. Largest: bump-a0-s1 7 -> 3 bytes (57%).
2. **The 5 "worse" nets are the honest C7 null.** Nothing fired but
   permutation: bytes are identical (ratio 1.000, verified in the
   battery) but the canonical parameter object differs, so the frozen
   side-byte rule charges +1. Registered as predicted: C7 is an
   invariance control, not a win rule.
3. **Arm B (C8 primitive-integer scaling) fires universally (29/45)
   but is byte-infeasible at eps <= 1/16 on 28/29.** Mechanism: rows
   normalize to small integers but columns inherit denominators up to
   2^16, so at b <= 10 the rescaled net is not quantization-stable.
   The Phuong-Lampert-style rescale is function-preserving (certified)
   yet anti-competitive under empirical-entropy accounting. Honest
   both-way null with a mechanism.
4. **Arm S (M004 shallow key) is exact but byte-dead on trained
   nets.** 11/22 compile with eps = 0, but the embed concentrates
   scale: kink lines have large integer coefficients (sigma(t)
   ranges to +-100s) against jump coefficients J ~ 2^-16, so J's
   quantization error at b <= 10 is amplified past 1/256 (worst
   ~0.34 at b=0..10 for bump-a0-s1). Byte-infeasible at the gates on
   every trained compile; one random control (rnd-a1-s2) did win
   (7 -> 6). The depth-2 re-encoding trades symbol count for symbol
   magnitude — priced honestly by the accounting.
5. **11/22 nonconstant nets are beyond the shallow key** (segment-
   varying jumps: the trained creases bend), i.e. the M004 key scope
   fails on half the corpus even before pricing. The beyond witness
   HC-S2 and its RED-key control behaved exactly as declared.
6. **Battery-internal correction, pre-registered-run:** the first
   frozen hand-expectation for HC-S2's line (2,-1,0) was [-1, 0] — a
   sign slip in MY hand derivation (delta-g computed g- - g+ instead
   of g+ - g-; the E-M004-1 erratum class). The code's convention
   matches M004's jump formula; corrected to [0, +1] before any run,
   documented in the executor next to the check. Two further battery
   expectations (HC-C8 pass-through scaling, RED-float dead-unit
   construction) were also fixed pre-run; the registered run's
   expectations were all satisfied on the first production pass.
7. **0-byte degeneracy flagged:** the canonical constant net
   [2,0,0,1] has a single parameter; empirical entropy prices the
   stream at 0 bits -> 0 bytes + 1 side byte = 1 byte floor. This is
   the declared degeneracy of entropy accounting on tiny streams, not
   a free win — constant nets are excluded from the frozen bars, and
   the floor is reported with this flag.
8. **No removal ever "woke" a quantized gate into a win**: the
   certified error of the canonical candidate at each b is measured
   directly against W; the 5 permutation-only nets show +0/-1
   exactly as the side rule predicts.

## Cost

One process, `nice -n 19`; wall 17.6 s total (smoke battery x2 +
production x2 incl. corpus retrain), far under the 10-CPU-min budget.
Heavy slot untouched.

## Honest status

All results PROVISIONAL until adjudicated. The threshold-exact B-WIN
(11/22) is the fragile headline: one net either way flips the bar.
The robust findings: box-dead removal compresses the entropy floor
reproducibly (median 0.674), scaling and shallow re-encoding are
certifiably exact but byte-infeasible at these budgets, and the
shallow key covers only half the nonconstant corpus.
