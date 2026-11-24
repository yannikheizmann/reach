# exp-014 analysis — E2: exact structure sizes vs exponential maxima

Run: 2026-11-16, `run_exp014.py`, 14.4 s total (fiber 8.8 s, R7 2.8 s,
R1 2.7 s), CPU-only, exact `fractions.Fraction` arithmetic throughout.
Results: `results/results.json` (full random-cohort per-net records;
compact fiber records and class-decomposition summaries).

**Post-run audit correction (authoritative over draft wording below).**
`verify_exp014.py` and `results/audit.json` add seven analytically known
fixtures: zero-row double-covers, proportional nonconstant parent
boundaries, duplicated-reader cancellation, a genuine absolute-value
kink, a tent with DISCONNECTED equal-map regions, the fiber origin,
and net #48. All pass; a deliberately wrong tent count is rejected.
Regions mean connected open local-affinity components, NOT necessarily
convex regions. See M005 §7 for the graph criterion proof. The 25-point
fit below is only a finite check, not a global certificate: net #48
is globally constant because the second layer's first channel is
σ(2)=2 and the output selects ONLY that channel (checked directly).
The earlier boundary-function-row explanation was wrong: on an
inactive parent that row vanishes and its bit is free, not oppositely
forced. It does not establish a missing edge; repeated-form single-bit
adjacency and the zero-row overlap are valid failures of the drafts.
The amended registered checks passed; smoke-test failures and withdrawn
predictions are NOT erased by the phrase 'zero misses'. The discrete
cohorts are not HR-theorem samples. The structure-size probe is done;
the broader E2 point-location/evaluation-efficiency direction stays open.

## Outcome: ALL pre-registered predictions confirmed; ZERO misses

The third fully-clean pre-registration in a row (after exp-012/013),
with TWO honest pre-run errata recorded in the README before the
registered run (both found while implementing, one via the pre-run
smoke test on hand-verifiable specimens).

- **P-1 — the Law (proved in the README; mechanically verified):**
  `paths_s == cells_s · 2^{z_s}` held at **every one of 2814 parent
  instances** (fiber 1780, R7 528, R1 506). Zero violations.
- **P-2 — the arrangement bound (proved):** `cells_s ≤ 1 + k_lin +
  C(k_lin,2)` held everywhere; the bound is **tight**: cells = 7
  (k_lin = 3) observed at 2 R7 parents and 1 R1 parent. Max FD paths:
  14/32 in both random cohorts (43.75 % of the naive bound), 18/32 in
  the fiber (C_0).
- **P-3 — machinery validation + decoupling:** fiber
  **f_regions == 2 for 595/595** — the exact geometric-cell gluing is
  validated on every wall type (edge, corner, sign, bloom, origin,
  axis) by known-function nets. Decoupling: across those same 595
  nets, FD paths span **3–18** (a 6× spread) at constant
  f_regions == 2. Sandwich `f_regions ≤ total_cells ≤ paths` held for
  all 300 random nets.
- **P-4 — cohort contrast:** z > 0 parents: R7 23/528 (4.4 %) vs
  R1 117/506 (23.1 %) — the pre-registered direction confirmed
  (~5× rarer under near-generic entries). Mean FD paths: R1 7.15 >
  R7 6.47 — the *withdrawn* first-draft guess ("R7 ≥ R1") would have
  been a MISS; the honest pre-run withdrawal was correct (bloom
  inflation via 2^z pushes degenerate-prone cohorts up).
- **P-5 — sparsity:** mean paths/32: R7 20.2 %, R1 22.3 % (max
  43.75 %) — consistent with the pilot's 1.5–25 % observation at
  shallow scale. Naive vs FD paths: R7 7.00 vs 6.47 (mild), R1 10.3
  vs 7.15 (large junk fraction on the degenerate-prone grid) — the
  naive-junk theme reproduces at depth.
- **P-6 — HR scope:** unchanged (the README paragraph; no mechanical
  claim — see below).

## The two pre-run errata (recorded in the README before the run)

1. The draft gluing construction (raw FD-path vertices, same-t
   cross-parent matching) had two concrete holes: **boundary-function
   rows** (bit forced to s_j on one side, 1−s_j on the other — no
   common t; fires on every fiber net's row 3) and **repeated masked
   forms** (the two full-dim sides realized only by (1,1)/(0,0)
   combos; single-bit flips produce only the infeasible kink line).
   Superseded by the geometric-cell criterion.
2. The first geometric-cell implementation glued only dim-1 shared
   pieces and skipped parents ≥ 2 bits apart. The pre-run smoke test
   caught C_0 returning f_regions = 4: at constant level-1 rows
   (u_j ≡ 0) the two patterns **double-cover the same region**, so
   coinciding equal-map cells intersect in dim 2. Fix: glue on equal
   maps AND dim ∈ {1, 2} (dim-2 same-map overlap ⟺ double-cover;
   equal affine maps on an open set are forced by f's
   single-valuedness), no skip. After the fix: 595/595.

## New mechanical facts

1. **The Law is a theorem, now verified at scale** (README proof;
   parent-local and architecture-general: rows of one nonzero form
   with differing bits fall into {m = 0}, codimension ≥ 1; zero-form
   rows contribute free bits, 2^z of them, all with the same terminal
   map). The QDADD size at a parent factors EXACTLY as
   (geometric complexity) × (degenerate multiplicity).
2. **Class-uniform (cells, z) decompositions** (exploratory,
   mechanical): for all 9 fiber classes the per-parent (cells, z,
   paths) grading is class-uniform — e.g. CI is always
   (0,0): 1 cell, z 3, 8 paths; (0,1): 1,0,1; (1,0): 1,1,2; (1,1):
   2,0,2 — and CIo/CIIIo show the bloom exactly as exp-013's BLOOM4
   ((0,1): z 2 → 4 paths). The class determines not just the path
   grading (exp-012/013) but its cells/z factorization — within
   these families. CIIIp shares CIII's counts but not its index
   content (which t-combos) — counts alone do not determine the
   index-wise class, consistent with the signed-matching gap.
3. **Random-scale decoupling** (exploratory, exact): at fixed
   f_regions the path counts spread widely — R7 f_regions == 2:
   paths 2..5; f_regions == 4: paths 4..11; R1 f_regions == 1:
   paths 2..10. The starkest case (R1 net #48), independently
   verified: **f ≡ 2 on the whole box** (exact affine fit, 0/25
   violations; naive terminal count 1) while the QDADD carries
   **10 FD paths** (and 16 naive paths). Function-level counting is
   blind to computation even at the extremes — a constant function
   with a 10-path computation; the 10 decomposes as 4+4 (the two
   s₁ = 0 parents: rows 2,3 masked to zero, z = 2 blooms) + 1+1 (the
   s₁ = 1 parents: boundary-function rows ±2·u₁ collapse against the
   parent's own halfspace).
4. **f_regions for random nets** (first exact function-level region
   counts at depth in the programme): R7 spans 1–12, R1 spans 1–11;
   R1 has 17 nets with f_regions == 1 (affine/constant f on B) —
   degenerate functions are a large fraction of the small-grid
   cohort.

## Honest scope

- Single architecture [2,2,3,1], d = 2, B = [−2,2]²; 895 nets.
- The exponential regime of the maxima literature is untestable at
  this scale (32-path naive bound). No asymptotic claim is made.
- vs Hanin–Rolnick (S-07): their Thm 5 bounds AVERAGE region density
  under continuous biases; we compute EXACT per-net counts and find
  (i) a sharp factorization law, (ii) exact local constancy with
  algebraic walls (M005 Thm 1/1′ — an angle their average-case
  framework does not address), (iii) a function/computation
  decoupling their region-counting cannot see (regions of f vs paths
  of the representation). Orthogonal refinements; no tension claimed
  or tested.
- The gluing machinery (exact f_regions at depth) is validated on
  595 known-function nets spanning every wall type plus the net-48
  independent affine-fit check; it is the depth-analogue of M004's
  cell machinery and is reusable for any [2, n, m, 1] specimen.

## Cost accounting

14.4 s CPU-only, exact rationals; no sampling anywhere (the net-48
affine-fit check is an independent exact verification, not part of
the registered predictions).
