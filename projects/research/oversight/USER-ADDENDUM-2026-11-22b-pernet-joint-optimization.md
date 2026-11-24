# USER ADDENDUM-2 — per-net joint (g, structure) optimization: exact refinement (2026-11-22)

**From: the user, via critic channel. Supersedes the cross-net reading.
This is a DIFFERENT instantiation from the P-W curve lane and from the
F-J amortized-predictor lanes: a SINGLE-NET optimization. The three are
mutually independent tests — do not merge their results.**

## The user's scheme, precisely

Given ONE trained network: solve an optimization problem that jointly
finds (1) a function g and (2) the way the network's matrices/slices are
presented to g, such that evaluating g (at architecture-known
addresses, no transmitted ordering) recovers every weight slice —
exactly, or with small exact-residual, at lower total bits than
entropy-coding the raw tensor. g need not generalize across nets; its
full description cost sits on this one net ("one-time optimization
overhead"). Storage claim: model = g + per-slice labels + exact
residuals < raw tensor, at certified function-level error boundary.

## Why the mathematical structure differs from the refuted variants

- **No ordering/permutation carries information**: slice addresses are
  architecture constants, known for free. The P-W1 permutation-
  transmission wall cannot arise. (The P-W1 kill does NOT speak to
  this lane.)
- **No amortization illusion**: g's cost is fully paid by this net —
  the win must come from REAL internal redundancy of the trained
  tensor, not from encoding cleverness. The honest frame is
  single-object MDL: minimize L = bits(g) + bits(labels) + bits(
  residuals) at the certified-error boundary, vs a strong entropy
  coder on the raw tensor as baseline row zero.

## Prereg-ready probes (cheapest first, reuse existing machinery)

- **P-N1 (exact motif census).** Byte-identical duplicate
  rows/columns/blocks ACROSS the whole net (not just within a layer —
  the dupe/dead machinery so far ran per-level): census of exact
  repeats, motif extraction, L = motifs + addresses(free) + 0
  residual. Baseline: entropy floor of the tensor. Expected small
  payoff (dupes known to exist, mostly degenerate) — but it is the
  exact-form floor of the scheme and its machinery already exists.
- **P-N2 (near-duplicate clusters).** Motifs with small EXACT deltas
  (packed via P-M1/H031): cluster slices under an exact similarity
  metric, store cluster templates + exact per-instance corrections.
  The question this answers: is there cross-layer near-repetition in
  trained nets that survives exact accounting?
- **P-N3 (low-rank + sparse, certified).** Per net: approximate each
  matrix by rank-r rational factors + sparse exact residual; r swept;
  acceptance = certified function-level error boundary (the
  programme's own instrument) vs total bits. Nearest prior art to
  scope: robust-PCA/compressed-sensing style decompositions, Deep
  Compression weight clustering (per-net codebook + index list — the
  closest published relative; the delta here is synthetic/executable
  g, exact residuals, certified function error).
- **P-N4 (learned single-net compressor, control lane).** Tiny g
  trained on this net alone (e.g., a small autoencoder over its
  weights), g's parameters counted in L. Expected to fail at toy
  scale (overfit ≈ no gain) — include as the honest control that
  separates "structure exists" from "g can be found cheaply."

## Honesty rails

- Positive trade = L < entropy floor at matched certified error, on
  the given net. A null across P-N1..N4 is a real finding (single-net
  weights are entropy-compressible but not structurally
  self-compressible beyond dead/duplicate degeneracies) and closes
  the user's per-net scheme honestly.
- §29 novelty scan before promotion (Deep Compression, product
  quantization, weight clustering literature, O'Rourke?; plus the
  mechanistic-interpretability motif literature — shared circuit
  motifs across layers are documented phenomena).
- Machine stewardship: exact arithmetic, toy corpus first, scaling
  curve iff sign of life.
