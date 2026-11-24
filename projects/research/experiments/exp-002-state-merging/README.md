# Exp-002: Carried-state merging counts (H001 predictions PR1/PR3)

Date: 2026-11-16 · Status: in run · Exact arithmetic (Fraction), pure Python.

## Question
On the pilot-001 toy nets (2 hidden layers, d=2, random + one degenerate
hand-built net), how much does merging identical *carried states*
(H001 definitions) compress the exact representation, relative to feasible
pattern counts? Pre-registered predictions in
`hypotheses/H001-delta-affine-state-diagrams.md`:

- **PR1 (random nets):** little merging — S_2 close to F_1 (feasible layer-1
  prefixes), S_3 close to F_2.
- **PR3 (validation):** the full-pattern feasible count F_2 from the state
  recursion must match pilot-001's brute enumeration (same code path for
  feasibility; this run cross-checks end-to-end reproducibility).

## Metrics
- F_1 = #feasible layer-1 prefixes (partial pattern regions meeting the box).
- S_2 = #distinct carried states (M_2, v_2) = distinct masked-form tuples of
  layer-2 units over feasible prefixes (dedup by exact rational equality).
- F_2, S_3 = analogous counts for full patterns / output affine maps.
- Merge ratios S_2/F_1 and S_3/F_2 (1.0 = no compression from merging).

## Method notes
- Prefix feasibility uses only the prefix's own units' constraints (masked
  forms of layer-1 units do not depend on later layers) — this is H001 P1
  in action; any violation would show up as F_2 mismatch vs pilot-001.
- Saturation effects are expected to force some state collapse (units that
  are always-on/off within the box make some prefixes infeasible and can make
  distinct prefixes induce equal states).

## Limitations
- Random nets only (trained nets = exp-002b, next); 2 hidden layers; d=2.
- S counts states, not node counts of the full DADD (per-state chain costs
  are structural, see H001 "Size").
