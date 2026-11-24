# Open Questions

- OQ1 (representation): Is there prior work on decision-diagram
  representations of a *fixed trained ReLU network* with node merging over
  activation tests and edge-local affine updates (delta-affine)? Nearest
  neighbors: EVBDD/AADD (linear edge weights), MIP encodings, tree-extraction
  papers. → Front A.
- OQ2 (structure): On *trained* (not random) small nets, how close do
  realized activation-pattern counts come to the theoretical max 2^m? Is
  there exploitable sharing (repeated subpatterns, always-on/off units)?
  → pilot-001 + lit A (saturation literature).
- OQ3 (compute): For small input dimension d, can arrangement point-location
  structures give exact evaluation asymptotically faster than the dense
  forward pass, and does the constant factor win at toy scale? → E2.
- OQ4 (math): What are exact tropical-polynomial sizes for small trained
  nets, and does tropical factorization compress them? → ANSWERED at
  family scale (exp-017): the sizes are the frozen tables (408 grid +
  six, box AND certified-global), the factorization is trivial only
  (pruned Newton polygons are points/segments everywhere), and the
  size layer refines the reader-sign census at exactly two strength
  walls (reader-sign ν=0; composition-cancellation ν=1) — see M005
  §7.5. General d>2/n>2 sizes and wall inventory remain open.
  UPDATE (2026-11-19, M007): the WALL INVENTORY half is now a
  THEOREM at d=2 — walls of the structural class lie in the
  explicit four-type locus Λ = zero forms ∪ squeezing proportional
  pairs ∪ concurrent triples (box lines included) ∪ terminal
  equalities; finitely many wall types per architecture; M005
  Remark 3's finiteness question CLOSED at d=2 (Prop 0 +
  Theorem 1 + Corollary 2 in math/notes/M007-wall-taxonomy.md).
  Remaining open: the d>2 wall law (proof architecture recorded,
  M007 §9) and the necessity/"where live" formalization
  (machine-witnessed, M007 §6).
- OQ5 (canonicalization): Which parameterizations of the same ReLU function
  exist (rescaling/permutation/duplication), and is there a practical exact
  canonical form? → E4, Fronts A/C.
- OQ6 (impossibility): What is provably the worst-case size of ANY exact
  representation of a ReLU net as a decision structure over halfspace tests
  (vs. as the original network)? Known lower bounds for OBDDs on explicit
  functions suggest exponential gaps exist. → Front D.
  RESOLVED FOR THE FIXED MODEL (M006, 2026-11-18 —
  math/notes/M006-query-hyperplane-complexity.md): the model OQ6 said
  must be fixed first is now fixed (sign-pattern structures: finite
  structures whose output is affine per realized pattern of affine
  sign tests — covering adaptive trees/DAGs, oblivious routing
  (REGION), cell tables (CELLS), and ReLU nets themselves via their
  masked-form hyperplanes). THEOREM 1 (PROVED, elementary): every
  wall hyperplane of f is the hyperplane of some query, so
  #distinct query hyperplanes ≥ #walls for ANY structure in the
  model — adaptive line reuse cannot beat the wall count; exp-018's
  conjecture-grade F-5 note is now a theorem. Prop 2a/2b (PROVED):
  #leaves ≥ #distinct terms (all structures) and ≥ #pieces
  (convex-leaf structures) — so REGION, which attains W and
  #pieces exactly, is simultaneously hyperplane- and leaf-optimal
  in the model. Corroboration: 3,808/3,808 exact checks on the
  952-net exp-021 universe (math/m006_corroboration.py/.txt).
  STILL OPEN: (i) worst-case SIZE asymptotics for net families
  (the original OQ6 phrasing — per-function anchor now available);
  (ii) ~~the F-5/F-5′ sufficiency argument as a full general
  proof~~ — CLOSED same day by M006 §9 Theorem 2 (the fan-walk):
  the wall set provably refines every continuous PWAff f, so
  W = min #query hyperplanes is unconditional on both sides and
  REGION's routing is exact for every such f; (iii) any
  non-affine query class that could beat W (delimiting the
  model); (iv) NEW: adaptive leaf complexity — the minimal
  adaptive tree leaf count can lie strictly between #pieces and
  the oblivious pattern count (machine-checked:
  max(0,x₂,x₃) has 3 pieces, 6 oblivious patterns, provably
  minimal adaptive tree 4 leaves).
- OQ7 (workflow): Can the harness web tools + background subagents sustain
  ~2 weeks of literature+experiment cycles? (Observed so far: webfetch OK,
  background shells OK; subagent reliability untested until fronts return.)
