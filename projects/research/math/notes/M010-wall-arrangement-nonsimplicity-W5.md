# M010 — Wall-arrangement non-simplicity at W ≥ 5 (census architecture)

**Status: PROVEN** (first-hand against verbatim machinery semantics;
accepted as proven by the independent second hand λ80; no caveat).

**Adjudicated at the exp-038b landing, 2026-11-21.**

## Statement

In the census architecture ([2,2,2,1] two-hidden-layer ReLU network,
W1 = I, weights/biases rational, pairwise-distinct nonzero W2
entries), every wall line belongs to one of FOUR parallelism classes:
X (level-1 line L_0 and axisX walls: t0 = const), Y (L_1 and axisY
walls: t1 = const), D_0, D_1 (the two hidden units' diagonal walls).
Any wall set with W ≥ 5 therefore contains two walls of the same
class (pigeonhole) — a PARALLEL PAIR — so the arrangement is
non-simple. Equivalently: the census architecture realizes NO simple
arrangement type on ≥ 5 walls.

## Semantics

"Wall set" = the fired-line set of the composite's certified cell
structure, exactly as computed by the frozen machinery
(experiments/exp-018-exact-rep-efficiency/reps.py `build`, canonical
deduped lines), over nets on which `build` returns (see M011 for the
flagged machinery-assert stratum).

## Evidence

- Full proof + dated addendum (the 135-count verification and the
  W = 4 sharpness correction): audits/scratch-exp038-landing/
  ceb-nonsimplicity-THEOREM.md (retained as the working record).
- Census corroboration: 154/154 census walls fall in the four
  predicted classes (28 exp-037-certified nets + probe nets).
- Second hand: λ80 pass 1 (audits/scratch-exp038-landing/
  ceb-sharp-bound-VERIFICATION-lambda80.md) examined and accepted
  the W ≥ 5 pigeonhole as PROVEN; 234-net adversarial search found
  no violation.

## Sharpness note (dated correction)

W = 4 is realizable but ALWAYS non-simple (M011's W = 4 tree); the
true simplicity boundary of the architecture is W = 3. The original
"sharpness at W ≥ 5" phrasing in the scratch theorem file was
corrected by the dated addendum there.

**[DATED WORDING CLARIFICATION 2026-11-21 (λ81 observation 1,
non-blocking):** the status line's "no caveat" means no
mathematical caveat to the PROOF; the scope flags in Semantics
and the M011 quantifier (build-returns; the flagged
regime-B λ<0 gluing assert stratum) remain binding on every
reuse. Future statements of M010 carry the flags inline, not
bare citations (λ81 observation 2 applies to all dated records
from 2026-11-21 onward).]
