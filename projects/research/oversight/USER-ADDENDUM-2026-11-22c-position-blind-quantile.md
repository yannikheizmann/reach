# USER ADDENDUM-3 — the position-blind formulation: sorted-weights quantile compression (2026-11-22)

**From: the user, via critic channel. This is the purest instantiation
of the user's idea, and it SUPERSEDES the structural readings:
architecture position plays NO role. All weights are drawn out as a bag
of numbers; find a function g mapping cheaply-designed labels
(essentially: positions in the sorted order) to the values.**

## The formulation

1. Draw all weights of ONE net as a multiset of scalars (sliced
   variants optional — the pure scalar version first).
2. The near-free coordinate: sort. "Sort the values" costs ~nothing to
   transmit; the sequence s_1 <= ... <= s_N is then a function of its
   index by construction. (Data-dependent invented coordinates are the
   dead end already characterized: the assignment tax / the index
   absorbs the information.)
3. Store: a few-parameter quantile function Q (knot-splines on the
   CDF, Gaussian-mixture quantiles, etc.) + EXACT residuals
   e_i = s_i - Q(i/(N+1)), packed exactly (H031 machinery).
4. Acceptance standard, unchanged and airtight: total bits
   (Q + residuals + count) < bits (gap-entropy of the sorted
   sequence) — gap-coding is the near-optimal generic coder of a
   sorted bag of numbers, so this comparison is fair and decisive.
   Both sides encode the identical bag.

## Why this is promising (from the record, not hope)

The surviving "quantile signal" of the H036 experiments (25/45 nets;
10/11 under canonicalization) already shows the sorted distributions
carry modelable structure. The curve lane failed on ordering payload —
which this formulation eliminates by construction. Positive result at
toy scale = the programme's first storage-positive result; null =
the honest close of the position-blind scheme.

## Probe P-Q (prereg-ready, cheapest-first)

- Corpus: existing exp-024 trained nets (+ the small-integer families
  for exact arithmetic).
- Families: few-parameter splines on the CDF (k counts swept),
  mixture-of-Gaussians quantiles, step/constant-piece quantiles
  (sanity), plus the degenerate full-lookup control (g = table =
  no win by construction).
- Metric: total stored bits at zero error (exact packing), vs
  gap-entropy baseline of the same sorted multiset; report per-net
  win/loss and what predicts winners (heavy tails? mixture structure?
  dead-unit spikes?).
- §29 scan before promotion: distribution-fitting compression,
  quantile compression literature, histogram/ABAC-style coders, and
  the fact that generic coders (arithmetic coding w/ adaptive
  context) are strong — the win must beat them, not "some coder".
- Honesty rails: Decompressed sorted sequence must round-trip EXACTLY;
  Q's parameter costs counted at the same precision discipline as
  everything else; a null is the definitive close of the
  position-blind scheme.
