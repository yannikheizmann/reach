# H005 — The storage floor of exact representations: arrangement-type entropy vs parameter entropy

Status: **embryonic** (exploratory per GOAL.md §18 — not a research result).
Provenance: **user-intervention-originated** (2026-11-20, §28 creativity
quota, "C" directive); family = information theory / real algebraic
geometry counting (Warren/Montúfar-style) + source coding. Prior-art
anchors UNVERIFIED until development (GOAL.md §9/§25).

## Central insight

exp-024's H-B falsification showed the REGION representation loses the
storage comparison at trained scale. But that is ONE coder's measurement.
The deeper question: is the loss INCIDENTAL (REGION is a wasteful coder)
or FUNDAMENTAL (no exact representation of the function can be much
smaller than the parameters)? The parameter→function map factors through
the realized arrangement: nets computing the same function have the same
arrangement. So an exact canonical representation's per-net storage is
bounded below by the entropy of the FUNCTION class it must distinguish —
a Shannon average-case floor, independent of the coder.

Measure the headroom: H(type) — the entropy of the realized
arrangement-type distribution over a parameter ensemble — versus
H(params) — the entropy of the parameter distribution that generates it.
If H(type) ≪ H(params), the canonical-function programme has quantified
headroom: a function-side representation can in principle be smaller than
the parameters by the gap. If H(type) ≈ H(params), the storage leg closes
for the ENTIRE exact-representation family at once — a theorem-strength
honest negative, much stronger than exp-024's point measurement.

The trade-off currency is BITS OF HEADROOM, not exactness: this record
quantifies whether ANY exact representation (F-A walls, F-C expansions,
F-D diagrams, F-E sheaf data, H001 DADDs) can win storage in principle.

## The claim family (each needs its own status)

- **P1 (floor lemma, elementary).** Fix a finite ensemble of nets
  (parameter quanta + arrangement type keys). Any exactly-correct
  representation that distinguishes all ensemble functions from each
  other needs ≥ H(function) bits on average (source coding). Since
  distinct arrangement types ⇒ distinct functions on the box, the floor
  is ≥ H(type | parameter-quantum) — the conditional type entropy, which
  removes the artificial distinction of same-function parameter
  duplicates. *Expected support: Shannon, immediate once stated
  carefully* (the care: which equivalence classes count as "the same").
- **P2 (headroom measurement, nearly free).** Over the deterministic
  10,000-net small-integer ensemble (already built for E-FD-027-d) and
  the exp-028 cohort universe, compute the type-key distribution and its
  entropy vs the parameter entropy. The type_key hash machinery exists
  (error-ledger class 10: fresh-net type_key with fb._dp_cache.clear()).
  Cheapest test: one pass over the ensemble recording type keys +
  parameter tuples; entropy accounting; report the ratio
  H(type)/H(params) with the quanta stated honestly.
- **P3 (Warren-side upper bound, to position not to prove).** For a
  fixed architecture, #distinct realized arrangement types ≤ #sign
  patterns of the induced affine forms (Warren 1968 / Montúfar et al
  linear-region counting) — the ALGEBRAIC side. Compare the measured
  H(type) against the Warren ceiling: a large gap means the realized
  ensemble concentrates on few types (headroom is real); near the
  ceiling means the parameter→type map is nearly surjective (no
  headroom). Anchor-verify the exact statement before use.
- **P4 (scope honesty, binding).** Entropy measured on SMALL-INTEGER /
  rational ensembles is a lower-bound instrument, not a trained-net
  claim; trained-scale parameters are floats whose quanta are a
  modeling choice. State every claim cohort-scoped.

## Expected failure cases

- The ensemble's type keys may collide by construction (the LCG
  nonzero rule excludes strata — the E-FD-027-c lesson): use the
  small-integer ensemble WITH zeros (20261120 seed) as the primary and
  record the exclusion effects.
- H(type)/H(params) ≈ 1 at small depth/width — the interesting regime
  needs depth ≥ 2 and several hidden units; the [2,2,2,1] cohort may be
  too small to show headroom (a negative at toy scale is NOT the
  theorem's negative — scope it).
- The floor lemma's equivalence-class choice (function vs type vs
  parameter quantum) is where sloppy accounting would hide — the
  record must fix the classes BEFORE measuring (prereg discipline).

## Success / refutation criteria

- Support: a measured headroom ratio with the quanta stated, the
  conditional floor lemma written and checked, and the Warren-side
  positioning anchor-verified.
- Refutation of the headroom claim: ratio ≈ 1 across ensembles at
  feasible scale — recorded as a scoped negative (the storage leg's
  honest obituary for the exact family at toy scale), feeding §27's
  boundary-theory framing.
- Either outcome is a legitimate portfolio result (GOAL §13).

## Relation to the active programme

- Directly quantifies whether the §27 re-scope (canonicity, not
  efficiency) was forced or chosen: if headroom is real, canonicity
  representations have a storage story after all (as a SECONDARY
  currency); if not, the re-scope was necessary.
- P2 is nearly free (the ensemble exists); it can run the same day it
  is preregistered.

## Prior-art update (2026-11-20, websearch-verified at abstract level)

- **Linear-region counting literature** (Serra et al 2018 bounds;
  Montúfar et al; and the hardness results: counting linear regions
  for one-hidden-layer ReLU nets is #P-hard/#P-complete — OpenReview
  NQ8YNyX2uy + arXiv:2505.16716) — P3's Warren-side ceiling is
  standard, and exact counting is hard; H005's P2 avoids this by
  measuring EMPIRICAL type entropy on a fixed deterministic ensemble
  (sampling a known distribution, not counting the universe).
- **ε-entropy / description-length frames for function classes**
  (Polyanskiy–Wu Thm 27.14 as cited in arXiv:2610.22693: log N(ε,
  class) as "how much information to represent the class at accuracy
  ε"; operator-learning information-theoretic bounds, arXiv:2406.18794)
  — the bits-required-for-representation frame is established;
  H005's niche is the DECISION INSTRUMENT: the measured type-vs-
  parameter entropy ratio on a concrete ensemble adjudicating
  whether exact canonical representations have storage headroom at
  all (a question the asymptotic theory does not answer per-net).

---

## DATED STATUS LAYER 2026-11-20 (FG-P1 executed — the P2 headroom
## question ANSWERED, negative, at the preregistered scope; body above
## preserved verbatim)

FG-P1 (exp-039, prereg de80737 frozen before the run) measured on the
frozen E-FD-027-d ensemble: H(func)/H(par) = **0.8677** (bars: ≥0.5 =
REFUTED) — at most a ~13.2% saving is in principle available to ANY
function-side exact representation on this ensemble (the floor lemma,
PROVEN, recorded with the results). P-C confirmed (top function
15.2%). P-B untested — the preregistered fb type machinery does not
apply to [2,2,2,1] (diagnosed); the type-ordering question transfers
to the FG-P1b option (exp-022 struct_key, own prereg required).

**H005's status after FG-P1: the STORAGE-HEADROOM leg carries a
scoped obituary at [2,2,2,1] small-integer scale (PROVISIONAL pending
a second hand); the TYPE-ORDERING question (P-B) remains OPEN via
FG-P1b. H005 does not advance to a registration path on the storage
leg; it is not fully dead — the ordering leg survives. The F-G
frontier's path-to-goal weight now rests on H003/H004.**
