# P-N3 — rank-r rational factors + sparse exact residual: can the
# per-net scheme beat the entropy floor with low-rank structure?
# PREREGISTRATION (write-first, frozen BEFORE any run)

Probe lane for `hypotheses/H037-pernet-joint-optimization.md`
(USER ADDENDUM-2 binding; the third rung — P-N1 LANDED K-N1, P-N2 in
flight). All results PROVISIONAL (§18/§28) until adjudicated.
**Both-way bars frozen below; either direction is a clean finding.**

**Plain-language question (rule 22):** can a single trained net's
weight matrices be stored as exact rational low-rank factors plus a
sparse exact correction in fewer bits than the entropy floor at the
matched exact boundary? **Goal property: STORAGE. Scale: the frozen
exp-024 trained cohort (36 nets; bars on the 22 certified-
nonconstant fight set, the 14 const nets = degenerate context).**

## 1. BINDING imports (never re-derived)

1. `audits/wp-harness-protocol/executor.py` machinery + row zero
   (`ent_bytes_b8`, exact b=8, err = 0 on all 36;
   `bytes_star_1_16`) — via the P-N1 executor (sha-pinned
   `bc3a5d6ff927f5db`), the lane's substrate of record.
2. `results-wpp7.json` const_tags (14; P-CONST trained-only).
3. Prior art (scan of 2026-11-22, logged in
   knowledge/frontiers/NOVELTY-SCAN-LOG.md): Yu CVPR 2017 GreBdec,
   CALDERA NeurIPS 2024, SLTrain NeurIPS 2024, HASSLE-free COLT
   2025 — the family is classical+owned; the deltas: exact rationals
   per-net, byte-exact reconstruction, certified boundary
   instrument, entropy-floor baseline, exact MDL accounting.

## 2. The scheme's floor (frozen)

Per net, per weight matrix W (b=8 lattice, exact Fractions):

- **Structure:** W = A·B + S where B = r basis ROWS chosen from
  W's rows (lattice values), A = per-row exact rational coordinates,
  S = the sparse exact residual (lattice values). Biases are never
  factorized (transmitted raw, 8 bits/value — the lane convention).
- **Declared candidate family (exactness over freedom):** the basis
  must be actual rows of W (C(n_r, r) subsets, enumerated); each
  non-basis row's coordinates are DETERMINED by interpolation on a
  chosen set of r pivot COLUMNS (C(n_c, r) choices, enumerated):
  a_i solves a_i·B = w_i on the pivot columns exactly; s_i =
  w_i − a_i·B (exact; sparse iff the row is pivot-determined).
  Basis rows themselves carry a_i = unit coordinates, s_i = 0.
  **All of (r, basis subset, pivot set) enumerated exactly; r swept
  0..min(n_r, n_c)** (r = 0: the pure-sparse/raw case — in the
  sweep; r = span-rank: S = 0 possible). The candidate family is
  DECLARED — richer bases (non-row, optimized A) are out of scope
  and a K verdict is reported with this scope declared (the P-N2
  candidate-template precedent).
- **Prices (exact, generous-to-the-scheme, consistent with P-N2):**
  - basis rows: raw 8 bits/value (the imported raw convention);
  - coordinates: empirical surprisal under the net's global multiset
    of coordinate values (exact reduced rationals as symbols; the
    product form; the distribution's own description NOT charged —
    the standing declared caveat: if this floor loses, the scheme
    loses a fortiori);
  - residual support: per nonzero, position surprisal (empirical
    over the net's support positions) + value surprisal (empirical
    over the net's residual values); per row the support SIZE,
    surprisal-priced over the row-size multiset;
  - choice bits: per matrix, ⌈log₂(min(n_r,n_c)+1)⌉ (the r) +
    ⌈log₂ C(n_r, r)⌉ + ⌈log₂ C(n_c, r)⌉ — charged exactly, never
    free; header 8 bits per net.
- **L = ceil(L_bits / 8)**; the floor = min over the enumeration.
- **Baselines:** `ent_bytes_b8` (primary, matched exact boundary);
  contexts: raw b=8 bytes, `bytes_star_1_16`.

## 3. Bars (frozen)

- **W-N3 fires iff the floor L < ent_bytes_b8 on ≥ 8 of the 22**
  fight nets.
- **K-N3 fires iff the floor L ≥ ent_bytes_b8 on ≥ 15 of the 22.**
- Between: MIXED. A K here does NOT close the lane (P-N4 remains);
  a null across ALL FOUR probes = the addendum's honest close of the
  per-net scheme. Degenerate attribution: r = 0 floors (pure sparse)
  and S = 0 floors (pure rank) counted, split-reported.

## 4. Controls (all must fire; silence = FAIL)

- **P-RECON:** per net, A·B + S rebuilds every weight matrix
  byte-equal (exact Fractions; the exactness certificate).
- **P-B8EXACT / P-RAWCONV / P-CONST / P-DET:** as P-N1/P-N2
  (imported conventions re-verified first-hand).
- **RED-sparse:** a corrupted residual value must break P-RECON.
- **RED-float:** any float on the value path raises.
- **P-RANK:** the exact rational rank of each test matrix is
  verified by first-hand elimination (the r sweep never exceeds it
  with S = 0 reachable).

## 5. Smoke battery (hand pins, frozen)

- **HC-N3-A (exact rank-1):** W = [[1,2,3],[2,4,6]]: r=1, basis
  {row 1}, row 2 span-coordinates (2), S = 0: L pinned by hand
  under the frozen pricing; also the r=0 and r=2 costs, the
  minimum asserted by hand.
- **HC-N3-B (pivot-determined row):** W = [[1,2],[2,4],[3,7]]:
  row 2 = 2·row 1 (span); row 3 pivot col 1 → a = (3), s = (0,1):
  hand-pinned L for r=1 vs the r=2 basis-enumeration cost; the
  winner asserted by hand.
- **HC-N3-C (choice-cost pin):** the r/basis/pivot choice bits
  computed by hand on HC-N3-B's optimum.
- REDs + P-RANK on both hand cases.

## 6. Cost

Tiny enumerations at toy sizes (r ≤ 3; C(3,2)-class subsets):
seconds per net; minutes-class total; coexists with the heavy slot
per policy (fires AFTER P-N2 lands, per the addendum's probe order).

## 7. Output

`results-pn3.json` + `report.md`; combined wc -l ≤ 150 verified
before commit.

## Dated amendment 2026-11-22 (PRE-RUN — the registered run has
## not fired; critic-delivery adoption; bars unchanged): the
## order-invariant PCA certificate IS this lane's bound

The ingested formulation doc (research_two/…§5; proof re-derived
first-hand + machine-pinned this window) proves: for ANY degree-p
predictor fit through flattened slices at ANY indices
(consecutive, sparse, or real) and ANY ordering, the squared
error is ≥ Σ_{j>p} σ_j(X_c)² — the PCA residual of the centered
slice matrix; row order leaves the singular values invariant.
The linear row-span form (this lane's language): any rank-r
reconstruction's residual mass ≥ Σ_{j>r} σ_j(W)² (Eckart–Young;
machine pin: the SVD truncation achieves it exactly). TWO
CONSEQUENCES recorded pre-run: (1) the exact sparse residual this
lane prices carries at least that tail mass — the certificate is
the structural explanation for the scratch observation that the
optimizer mostly picks r = 0 (the PCA tail at small r exceeds
what the basis bits buy on these tensors); (2) SCREENING: any
future slicing search (H038) computes the certificate per
candidate slicing in one SVD and rules it out before any
ordering/fitting work. Caveat adopted with it: the bound rules
OUT, never IN — it can be zero while polynomial/index
constraints block an exact fit (the doc's collinear example,
machine-pinned).
