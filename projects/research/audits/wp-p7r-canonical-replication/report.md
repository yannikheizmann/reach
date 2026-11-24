# WP-P7-R — canonical-form REPLICATION lane: report

Status: **PROVISIONAL** (§18/§28 of the protocol) until the
orchestrator adjudicates. All bars honest two-way; all certified
errors exact (integer/Fraction value paths; RED-float armed).

Scope (frozen skeleton 3714049 + executor eab4c75, both pushed
BEFORE the run): the P7 arm-A canonical form re-run on a FRESH
confirmation corpus — 36 same-recipe trained nets, train seeds
2000 + 100·ti + 10·ai + si (disjoint from the original 1000-block);
recipe verbatim from the imported census.py; instrument imported
from the frozen WP-H executor, arm A from the frozen P7 executor;
the ORIGINAL corpus's row zero never recomputed. Commit chain:
3714049 (skeleton) -> eab4c75 (executor) -> 5935e5b (run) -> trims.

## Headline (both directions, equal prominence)

**The canonical-form win REPLICATES on fresh trained nets — but only
its existence, not its threshold-exact magnitude.** The primary bar
R-WIN REGISTERS (strict wins 15/21 ≥ T = ⌈11·21/22⌉ = 11, AND median
b=8 entropy ratio 0.687 < 1): arm A still beats the entropy row zero
outright on a majority of fresh nonconstant nets and still shrinks
the entropy floor by ~31% (original: 0.674). The secondary bar
R-WIN-25 (the original B-WIN structure, proportionally rescaled)
DOES NOT REGISTER: only **5/21** fresh nets land ≥25% under row zero
vs **11/22** in the original fight set (T = 11). **The
threshold-exact ≥25% registration was specific to the original
22-net set** — fresh wins are dominated by 1-byte savings off ~7-byte
floors, and the deep-removal class (≥3 bytes saved) is rarer
(5 fresh vs 11 original).

## Controls (all green; 1348 checks, 0 fails)

- **Imported batteries** (WP-H smoke + full frozen P7 battery, each
  ×2 byte-identical): HC1/2/3/4, RED-overlay/instrument/float,
  machinery equality; HC-C1/C2a/b/c/C3a/b/C4/C5/C6, HC-C7
  byte-neutrality, RED-wrong (± flip, ε = 2), arm-B/S hand cases.
- **INSTR-SRC:** bytecode + filtered-consts identity of all 7
  instrument functions across the two executors; **INSTR-X**
  behavioral identity on HC + 4 declared fresh nets.
- **P-REPRO (recipe fidelity):** original-seed corpus reproduced —
  the imported frozen P1–P4 suite passed bitwise (36 trained + 9
  random vs frozen run3). The imported recipe IS the original.
- **Fresh corpus:** 36/36 survivors (attrition 0); P5 0/36; E0
  row-zero identity b ∈ {8,9,10} 36/36; B-EXACT ε(W, C_A(W)) = 0 on
  36/36 with a per-step certificate per fired rule; E0′ lattice-only
  identity; P6/P6c machinery equality on 4 declared fresh nets
  (original + canonical forms); P8 grid domination clean on
  xor4-a2-s0-r.
- **Determinism:** battery ×2 and production ×2 byte-identical;
  writer asserts passed; seed-block + tag disjointness asserted.

## Bars (frozen, two-way)

| bar | prediction | result | verdict |
|-----|------------|--------|---------|
| R-WIN (primary) | strict wins ≥ ⌈n′/2⌉ AND median < 1 | win **15/21** vs T=11, eq 1, worse 5, infeas 0; median **0.687** | **REPLICATES (REGISTERS)** |
| R-WIN-25 (secondary) | ≥25% count ≥ ⌈n′/2⌉ AND median ≤ 0.85 | ge25 **5/21** vs T=11 (median clause passes at 0.687) | **DOES NOT REGISTER** |
| context: 1/256 gate | — | wins 12, eq 1, worse 8 (c256 vs rz256) | no bar |
| context: constancy | near original 14/36 | **15/36** fresh C1-constant | stable rate, churning membership |
| context: ± pairs | 0 | **0** | honest null again |

## Per-net (21 fresh nonconstant; rz = fresh row zero, c = arm-A
floor incl. side byte; * = ≥25% win)

| net | rz16 | c16 | cls | rz256 | c256 | b8 ratio | fired |
|-----|------|-----|-----|-------|------|----------|-------|
| xor4-a0-s2-r | 7 | **3** | W* | 7 | 3 | 0.168 | C2,C3 |
| xor4-a1-s0-r | 7 | **4** | W* | 8 | 4 | 0.389 | C2,C3 |
| pwl3-a0-s0-r | 7 | **5** | W* | 7 | 6 | 0.687 | C3 |
| pwl3-a1-s0-r | 8 | **6** | W* | 8 | 6 | 0.673 | C2 |
| xor4-a1-s1-r | 8 | **6** | W* | 8 | 6 | 0.673 | C3 |
| bump-a0-s0-r | 6 | 5 | W | 7 | 6 | 0.687 | C3 |
| bump-a0-s2-r | 7 | 6 | W | 7 | 6 | 0.687 | C3 |
| bump-a1-s2-r | 7 | 6 | W | 7 | 6 | 0.673 | C3 |
| fold-a0-s2-r | 7 | 6 | W | 7 | 6 | 0.687 | C3 |
| fold-a1-s0-r | 7 | 6 | W | 8 | 6 | 0.625 | C2 |
| xor4-a0-s0-r | 7 | 6 | W | 7 | 6 | 0.687 | C3 |
| xor4-a1-s2-r | 7 | 6 | W | 8 | 6 | 0.673 | C3 |
| bump-a2-s0-r | 10 | 8 | W | 11 | 9 | 0.699 | C3 |
| fold-a2-s1-r | 10 | 8 | W | 11 | 9 | 0.699 | C3 |
| xor4-a2-s1-r | 10 | 9 | W | 11 | 9 | 0.699 | C3 |
| pwl3-a2-s1-r | 5 | 5 | eq | 11 | 9 | 0.699 | C3 |
| bump-a1-s0-r | 7 | 8 | L | 8 | 9 | 1.000 | C7 only |
| fold-a0-s0-r | 7 | 8 | L | 7 | 8 | 1.000 | C7 only |
| pwl3-a2-s2-r | 10 | 11 | L | 11 | 12 | 1.000 | C7 only |
| xor4-a0-s1-r | 7 | 8 | L | 7 | 8 | 1.000 | C7 only |
| xor4-a2-s0-r | 10 | 11 | L | 10 | 11 | 1.000 | C7 only |

Constant nets (15, excluded from bars): canonical [2,0,0,1], floor
1 byte (0-byte entropy degeneracy, flagged) vs row zero 5–10 bytes.

## Original vs fresh, side by side (the replication readout)

| quantity | original (22 nonconst) | fresh (21 nonconst) |
|----------|------------------------|---------------------|
| strict wins | 17/22 (77%) | **15/21 (71%)** |
| ≥25% wins | 11/22 (50%, exactly T) | **5/21 (24%)** |
| eq / worse | 0 / 5 | 1 / 5 |
| median b8 ratio | 0.674 | **0.687** |
| C3 fired | 17/22 | 14/21 |
| C2 fired | 5/22 | 4/21 |
| C5/C6 fired | 0 | 0 |
| C7-only nets (+1B null) | 5/22 | 5/21 |
| constant class | 14/36 | 15/36 |

## Mechanisms and surprises (nothing silent)

1. **The removal mechanism replicates almost exactly.** Box-dead
   removals (C3 dominant, C2 secondary, C5/C6 never) fire on 16/21
   fresh nonconstant nets vs 17/22 original; all per-step
   certificates certify ε = 0; the entropy shrink (0.687 vs 0.674)
   and the C7-only +1-byte null class (5 vs 5) reproduce.
2. **What does NOT replicate is the win MAGNITUDE.** The original
   had 11 nets at ≥25% (8 deep: 3–4 bytes off 7–11-byte floors);
   fresh has only 5 (2 exactly at the 25% boundary: pwl3-a1-s0-r,
   xor4-a1-s1-r, both 4c = 3rz); most fresh wins are single-byte
   (7→6, 10→8/9). The threshold-exact 11/22 is honestly re-scoped:
   a property of that corpus's larger-removal tail, not a rate.
3. **Constant-class rate stable, membership churns.** 15/36 vs
   14/36, but only 5 tags are const in BOTH corpora (bump-a2-s2,
   fold-a1-s1, pwl3-a1-s1, pwl3-a1-s2, xor4-a2-s2): constancy is
   seed-sensitive per net, task propensities shift (fold 2→5,
   xor4 3→1); the C1 certificate is per-net exact.
4. **One fresh eq case (pwl3-a2-s1-r):** entropy shrank (0.699) but
   the row-zero floor was already 5 bytes; canonical ent floor 4 +
   1 side byte ties it. **No battery-internal corrections were
   needed** — the imported batteries and controls ran clean on the
   first pass; no expectation was edited after any fresh result.

## Cost

One process, `nice -n 19`; wall 24.2 s total (batteries ×2 +
production ×2 incl. 2×36 fresh trainings + P-REPRO rebuild), far
under the 10-CPU-min budget. Heavy slot (census PID 55101)
untouched.

## Honest status

All results PROVISIONAL until adjudicated. The fragile headline of
the original lane — the threshold-exact 11/22 at ≥25% — is NOT
confirmed on fresh nets (5/21) and should be quoted as
corpus-specific. The robust, now-replicated findings: box-dead
removal beats the entropy row zero outright on a large majority of
trained nonconstant toy nets (15/21 fresh, 17/22 original) and
shrinks the entropy floor reproducibly (median ~0.67–0.69); the
C7 side byte prices the permutation null honestly. Whether the
orchestrator reads this as REPLICATION (primary bar) or PARTIAL
(secondary bar) is an adjudication call; both bars' numbers are
above, unsoftened.
