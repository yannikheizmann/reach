# USER ADDENDUM — the weight-curve scheme, exact instantiation required (2026-11-23)

**From: the user, via critic channel. Binding complement to the F-J
breadth order (USER-DIRECTIVE-2026-11-22-broad-pivot.md): among all
instantiations of the weight-prediction pivot, this EXACT scheme must
be researched as its own preregistered instantiation — not absorbed
into a generic "g(layer-index)" family.**

## The user's precise scheme (do not dilute it)

1. **Slice**: break every weight matrix into rows / columns / n×m
   sub-blocks (so every piece has a common shape and becomes a point
   in a shared space; e.g., all columns of all layers of one net).
2. **Order**: formulate a mathematically explicit, SOLVABLE problem
   that orders the slices so the resulting sequence is easiest to
   approximate. Include the nearest-neighbor (greedy path) approach
   as the baseline orderer, plus at least one optimization formulation
   with an optimality account (e.g., shortest-Hamiltonian-path /
   Travelling-salesperson flavor on a defined slice-distance, with
   the gap between greedy and optimized measured — small gap = the
   greedy order is provably near-optimal for these objects; large gap
   = the ordering is doing real work).
3. **Approximate**: fit an explicit function g(index) → slice through
   the ordered sequence (families from simple to rich: polynomials in
   the index, splines with few knots, tiny MLPs); store g + the index
   per matrix (and per slice).
4. **Restore**: evaluate g at the stored indices (+ exact residual
   coding via the P-M1/H031 packing where exactness is claimed).
5. **Acceptance standard**: certified function-level error on the
   certified box vs parameter budget, ALWAYS against the per-slice
   entropy-coding baseline (the positive-trade question is exactly
   beating it).

## Two preregistered probes (cheapest-first, on the exp-024 trained corpus)

- **P-W1 (the scheme as stated, approximate core).** For each trained
  net: slice → order (greedy NN baseline + one optimized orderer) →
  fit g per family → certified error vs budget curve. Report the
  bimodality question: do SOME trained nets admit cheap curves while
  others do not, and can the cheap ones be predicted from cheap
  features?
- **P-W2 (gauge-fix before curve-fitting).** Align each layer's
  channels by the programme's own correspondence machinery (his
  canonicity/gauge results) BEFORE slicing+ordering; re-run P-W1.
  The headline question, stated plainly: **does canonicalizing the
  parameters make the weight sequence more curve-compressible?** If
  yes, this is the first recorded instance of canonicity working as a
  *compression precondition* — the shallow-canonical-form theory
  feeding learned compression.
- **P-W3 (the ordering subproblem, formalized).** State the orderer
  as a defined combinatorial problem (objective: total path length
  under the chosen slice metric / smoothness proxy of the resulting
  sequence), prove or measure the greedy-vs-optimized gap on the
  corpus, and record whether ordering effort ever pays for itself in
  final bytes. This answers the user's "solvable problem to order
  them" precisely, including the case where the honest answer is
  "greedy suffices."

## Honesty rails

- The exact version of the scheme is expected to be measure-zero
  (same dimension-counting wall as P-M2) — the acceptance standard is
  approximate-with-certified-error, or approximate + exact residual.
- Weight-space smoothness across DEPTH is the known weak point;
  gauge-fixing (P-W2) is the designed counter, and its success or
  failure is a result either way.
- The stored-index lookup table is the degenerate worst case (g =
  table): the baseline row that everything must beat.
- Nearest prior work to scope in the §29 scan before promoting:
  Neural ODEs / ALBERT tying (weights as function of depth),
  RPG chunk+layer-index tokenization, SANE/TiltDiff latents,
  LayerMerge depth compression. The unclaimed slot: the synthesis
  (slice-order-fit + exact residual + certified error + the
  orderer-problem itself).
