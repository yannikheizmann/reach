# Critique — M006 (query-hyperplane complexity; OQ6 theorem)

Audit target: math/notes/M006-query-hyperplane-complexity.md
(Theorem 1 — the #walls lower bound; Prop 2a/2b — leaf lower
bounds; §1 model; §2 definitions; §6 scope).

Date: 2026-11-18 (same day as the note). Mechanism: chunked critic
per CRITIC-PROTOCOL (whole-task launches deprecated).

## Chunk E22a — §1 model + §3 Theorem 1/Lemma (LANDED)

Independent referee, fresh context, first-principles re-derivation.
Report: audits/scratch-critic/e22a_report.md.

**VERDICT: 3/3 VERIFIED, 0 FLAW, 0 QUESTION.**
- Item A (§1(a) leaf-constancy induction incl. DAGs; §1(d) ReLU-net
  masked-form refinement): VERIFIED. Notable independent
  observations: cells are exactly sign-regions ∩ int(B) (so the
  closed walk induction needs only per-node sign constancy);
  including ALL masks in Q(N) is exactly what closes the layer
  induction.
- Item B (Lemma, points (i)–(iv)): VERIFIED. The referee's own
  re-derivations of: pieces finite + disjoint (from maximality);
  p ∈ ∂ of BOTH pieces via disjointness; the subtract-the-closed-
  set iteration for the finite Baire step (no completeness needed);
  aff(S) = H forcing hyperplane identity; the d=1 chain. Also noted
  continuity of f is not needed in step (i) (refinement + piece
  structure suffice).
- Item C (counting + tie/scaling remarks): VERIFIED — the
  witness map is injective; canonicalization cannot merge
  distinct witnesses.
- Three precision nits (explicitly "fillable, not errors"):
  1. piece-disjointness used implicitly;
  2. the Lemma presupposes p ∈ int(B) (provable; the referee
     supplies a separating-query argument, the note §8(ii) a
     facet-hyperplane argument — both valid);
  3. "nonzero" → "nonconstant" in the d=1 remark.

Main-agent first-hand verification of the nits: done — each was
re-derived independently before acceptance (disjointness via the
agree-on-open-set + connected-union merge; the ∂B-impossibility via
the facet hyperplane leaving room for at most one adjacent piece;
the constant-query inertness). All three folded into M006 §8(i)–
(iii) with in-body pointers.

## Chunk E22b — §2 definitions + §4 Props 2a/2b (DIED 4/4)

Four launches (E22b ×2, E22b1, E22b1-retry) all completed
silently with no report file and no reply — consistent with the
documented envelope flakiness (~half die; today worse). Per the
exp-015/016 precedent, the adversarial re-derivation of the
E22b scope executed MAIN-AGENT-SIDE, and an independent
verification chunk is scheduled at the next audit window.

Main-agent-side adversarial re-derivation (verified item by
item; findings folded into M006 §8(iv)–(v)):
- §2 definitions: well-defined; pieces finite, open, pairwise
  disjoint; wall faces lie in {t₊−t⁻=0}; W well-defined.
- Equal-term shared-(d−1)-face impossibility: VERIFIED after
  closing a genuine gap in the first attempt — a cell vertex CAN
  touch rel-int(F) (transversal hyperplane crossing), so "f = t on
  a neighborhood of every rel-int(F) point" is false at such
  points; the correct route picks q ∈ rel-int(F) OFF the finitely
  many other arrangement hyperplanes, where exactly two cells meet
  locally and every (d−1)-contact cell's term agrees with t on a
  (d−1)-open piece, hence globally, forcing a merge that
  contradicts maximality. Recorded as §8(v) — the wall
  definition's different-terms clause is automatic.
- Prop 2a: VERIFIED with a precision fix — the sample point must
  be chosen OFF all query hyperplanes (possible: pieces are
  d-dimensional), where it lies in the leaf region's interior;
  then g_L ≡ t_i follows on a nonempty open set. Folded into §4
  and §8(iv).
- Prop 2b: VERIFIED with the int(R) refinement — run the merging
  argument on int(R) ∩ int(B) (open convex), so the union
  A ∪ (int(R)∩int(B)) ∪ B is open connected single-affine,
  contradicting piece distinctness. Adversarial cases closed:
  vertex-touching same-term pieces (the convex interior supplies
  the connection); non-convex PIECES (never used by any proof);
  boundary-only leaf contact (irrelevant via the off-hyperplane
  sample points); non-open leaf regions (handled via int(R)).
- §4 Corollary: follows from Theorem 1 + Prop 2b + the
  stated-not-proved wall-refines-f fact (honest as written).
- §6 scope: verified by direct reading — Theorem 1 and Props
  2a/2b never use the upper bound; no ops/bytes claims made;
  model limits accurately stated.

## Outcome

**0 outstanding FLAW.** Theorem 1 and Prop 2a/2b stand, with
audit-driven precision notes §8(i)–(v) added (all
precision-only; no claim, statement, or conclusion changed).
Later same day: §9 added (Theorem 2 — the sufficiency/fan-walk;
the straddle correction to the §4 corollary's leaf sentence).
The §9 theorem was then audited by chunk **E23a**
(audits/scratch-critic/e23a_s1_report.md): independent
re-derivation of Lemma S1 (all three steps), Theorem 2's use of
S1/S2, the well-formedness of the min, and the four adversarial
constructions — **VERIFIED, 0 FLAW**, four wording-level notes
folded into §9.3. Machine-checked example
max(0,x₂,x₃) (math/m006_straddle_check.py/.txt): ALL PASS
(identity 264/264; 3 pieces; W=3; 6 patterns; 4-leaf exact tree).
Remaining independent-coverage gaps (next audit window):
(a) E22b §2/§4 retry; (b) §9.2's no-3-leaf-tree argument
(machine-verified numbers; the 3-leaf-impossibility hand
argument is main-agent-side).
Report: audits/critique-m006.md (this file), chunk reports under
audits/scratch-critic/ (e22a_report.md, e23a_s1_report.md).
