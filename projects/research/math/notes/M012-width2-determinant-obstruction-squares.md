# M012 — The width-2 all-square determinant obstruction for ReLU squares

**Status: PROVEN** (three hands: the H013 repair lane's proof via
Lemma A; the orchestrator's hand re-derivation at the fold; λ84's
self-contained proof — itself independently hand-verified by the
orchestrator at adjudication. Machine-corroborated twice: the
repair lane's L4 battery (400 width-2 nets, 1807 validated far
slopes, 0 violations of det ∈ {0, Δ²}) and λ84's independent
battery (600 nets, 2516 validated far slopes incl. 173 singular-Δ
nets, 0 violations; the full 161-check battery re-run first-hand
at adjudication: 161/161 PASS). Adjudicated 2026-11-21 at the λ84
landing: audits/critique-l84-h013-lemma-f.md.)

## Statement

Let G be a width-2 ReLU net ℝ² → ℝ² all of whose weight matrices are
2×2 ("all-square layers"; rationals NOT required — the proof is
field-free), at ANY depth (the one-hidden-layer
G(x) = W₂relu(W₁x+b₁)+c is the depth-1 case; arbitrary W₁). Set
Δ := ∏ᵢ det(Wᵢ) over the layer matrices. Then EVERY piece slope J
of the self-composition G∘G satisfies

  **det J = Δ² · ε,  ε ∈ {0, 1}**  (a product of activity bits);

in particular det J ≥ 0. At Δ = 0 every piece slope of G∘G is
singular (the case split; the "det J > 0 iff both factors fully
active" reading holds only at Δ ≠ 0).

**Consequence (the obstruction):** any PWL F: ℝ² → ℝ² with ANY piece
slope of det < 0 is **not the square of any width-2 all-square-layer
ReLU net** — cone-crossing CANNOT evade this within the family.

## Proof (λ84's self-contained version, hand-verified)

On any region of constant inner activity pattern, G is affine; the
outer preactivation is then affine in x; on any region of constant
outer pattern — with the convention that an identically-zero
preactivation has relu ≡ 0, consistent with either bit — G∘G is
affine with slope (depth-1) W₂D₂W₁W₂D₁W₁, and
det = det W₂·det D₂·det W₁·det W₂·det D₁·det W₁ = Δ²·(d₁d'₁d₂d'₂)
∈ {0, Δ²} by determinant multiplicativity (valid for singular Wᵢ
verbatim). At depth L the same argument on constant (inner-pattern,
outer-pattern) regions gives slope A_out·A_in with A_out, A_in piece
slopes of G, each of determinant in {0, ∏ det Wᵢ} (the 0/1 activity
diagonals force ONE sign class) — det ∈ {0, (∏ det Wᵢ)²}. The
combined pattern arrangement is finite; every maximal affine piece
of G∘G meets a constant-pattern open region (the complement — the
preactivation zero curves — has empty interior); degenerate
constant-piece/all-dead regions are covered uniformly by the same
formula with pattern 0. ∎

The width-2 (square layers), NOT the depth, is what closes the
Cauchy–Binet loophole.

## Edge structure (proved / machine-evidenced)

- **Width ≥ 3 evaporates the obstruction** (Cauchy–Binet signed
  sums over unit pairs): an EXPLICIT width-3 witness exists with a
  G∘G far slope of det = −192 (pattern d₁ = (0,1,1), d₂ = (1,1,0);
  exact matrices in audits/scratch-h013-repair/; re-validated by
  λ84's independent census).
- **The naive unrestricted version is REFUTED** (Lemma D): G(x) =
  (x₁, |x₂|) is a width-4 one-hidden-layer idempotent (G∘G = G)
  whose far slope on x₂ < 0 is diag(1, −1), det = −1, a genuine
  cone-crossing — det < 0 obstructs NOTHING for unrestricted G.
- **Δ = 0:** the conclusion is substantive, not vacuous — squares of
  singular-Δ nets have ALL piece slopes singular — and the
  obstruction claim needs NO nonempty-fully-active hypothesis (that
  hypothesis is needed only when APPLYING the battery to a given
  net).

## Applications on record (cohort subsample rand02/11/25; the H013 design-repair)

- The H-object H = W₂relu(x+b₁)+b₂ (det W₂ = −29/9, −8/9, −37/18
  < 0 on the three nets; the all-active region is a translated open
  quadrant, always realized): H is not the square of any width-2
  all-square net — 3/3, UNCONDITIONAL.
- rand02, lift h = x₁ (realized negative-det far slope, det = −29/6
  exact): the lift is not such a square. Honest subsample tally:
  1 KILL / 8 inconclusive — and the 8 are correct at the PIECE
  level (positive det products or all-singular cell slopes).
- The Tier-1 kill criterion (S2, for the future battery): a
  negative-det piece slope exists ⟺ det(W₃)det(W₂) < 0 AND the
  fully-active region {u > 0 : W₂u + b₂ > 0} is nonempty — an
  exact piece-level decision (the far census is optional
  corroboration).

## Scope flags (carried into every reuse)

1. Width-2 ALL-SQUARE layers only; the depth is arbitrary (S1). No
   claim about width ≥ 3 (the explicit witness) or non-square
   architectures.
2. The obstruction is about SQUARES (G∘G). Iterative roots of other
   orders K ≥ 3 are NOT covered.
3. Field-free proof; the census family is ℚ but ℝ parameters stand.
4. The composition fact for GENERAL PWL G ("piece slopes of G∘G
   are products of two piece slopes of G") needs the closed-cell
   pattern treatment at the rank-1 image-along-wall stratum —
   recorded in the dated corrections layer of
   audits/scratch-h013-repair/H013-REPAIR-CASE-ANALYSIS.md (the
   orchestrator's meta-catch on λ84's repair text); the M012 proof
   above does not depend on it (the direct pattern argument).

## Novelty (§29 spot-check status)

Not independently re-scanned at promotion (an embryo-level support
lemma for H013, not a FINDING-level claim). If any future claim
layer elevates M012 to a FINDING, the ≥3-nearest-works re-audit is
REQUIRED first (the standing rule). Nearest known lines at draft
time: the functional-iterate/square-root literature for PWL maps is
thin; no prior obstruction of this form was encountered in the H013
scan (hypotheses/H013-iterative-root-factorization.md layers) —
recorded as an observation, not a novelty claim.

## Evidence pointers

- Second hand: audits/critique-l84-h013-lemma-f.md (+ its
  independent battery audits/scratch-l84/, re-run first-hand
  161/161).
- Repair lane: audits/scratch-h013-repair/ (case analysis with the
  dated corrections layer; h013_repair_checks.py / _log.txt /
  _output.json).
- Folded amendment + verification layers:
  hypotheses/H013-iterative-root-factorization.md.
- Adjudication: logs/decisions.md D015.
