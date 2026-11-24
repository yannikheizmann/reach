# PREREGISTRATION — FE-P1 "Terminal-sheaf census + perturbation locality
# on the [2,·,·,1] class"

Written: 2026-11-19 late cont. 7, BEFORE any FE-P1 run.  Executor:
first-hand (subagent path down, 9/9 documented deaths; probes may be
executed first-hand; two-hands at REGISTRATION remains binding).
Scout design: knowledge/frontiers/FE/scout-FE-report-2026-11-19.md §4
(quoted verbatim in §5 below).  This prereg is COMMITTED before the
run — a cryptographic pre-registration timestamp (improvement over
the exp-027/028 freeze-time-only pattern).  Any later change = dated
layer appended, frozen text intact.

## §0 Universe, provenance, assets

Universe (the scout's): the 408-member ν-family (exp-013
net_wnu(w,δ,ν), WS×DS×NUS) + the 6 designed nets D1, D1p, D2, D3,
D4, D5 (exp-016 NETS, definitions verbatim).  Exact Fractions; CPU
only; no randomness.  Read-only imports: exp-018 reps.py
(build/cells/terms/walls + registered cost models), exp-015
structure() (FD parents/joints/terms), exp-013 machinery, exp-016
NETS, exp-028 run_fc1.rref_solve (exact Gauss–Jordan RREF, leftmost
pivots — reuse law; frozen import).

## §1 The base complex (per net) — the FD-cell complex

2-cells: exp-018's live FD cells (each with parent s, joint combo
t, terminal term, constraint set cons) — read off reps.build
verbatim.  1-cells: the facets — for each 2-cell, each cons entry
whose boundary intersection has dim2d == 1 (machine-checked with the
frozen dim2d); shared facets between adjacent 2-cells IDENTIFIED by
exact rational geometry (same segment).  0-cells: cell corners —
pairwise intersections of facet constraint lines with dim2d == 0,
identified by exact coordinates.  Regularity: convex polytope cells
on the box (Hansen–Ghrist Def 1 regular cell complexes —
arangement/box cells qualify).  Signed incidence (pinned,
deterministic): each 1-cell (segment) directed from the
lexicographically smaller endpoint to the larger; [v:e] = −1 (tail),
+1 (head); each 2-cell carries the standard CCW plane orientation;
[e:c] = +1 if e's pinned direction agrees with c's CCW traversal,
−1 otherwise.  GATE G-FE-1: the incidence law
Σ_γ [σ:γ][γ:τ] = 0 (Hansen–Ghrist §2.2.2 condition 2) is
machine-checked for every cell pair of every member.

## §2 The sheaves (conventions pinned against the fetched source)

Source pinned: Hansen–Ghrist, "Toward a Spectral Theory of Cellular
Sheaves", arXiv:1808.01513v2, §2.2 (fetched live this session):
Def 4 (cellular sheaf: stalks + maps F_{σ⊴τ}: F(σ) → F(τ) for
σ ⊴ τ, σ a FACE of τ — covariant, face → coface); Def 5 (global
sections: x_τ = F_{σ⊴τ}x_σ); Def 6 (cellular cosheaf: maps
F(τ) → F(σ), coface → face); §2.2.1 (dual cosheaf via
Hom(·,𝕜)); §2.2.2 (cochain complex C^k = ⊕_{dim σ = k} F(σ);
coboundary (δ^k x)_τ = Σ_{dim σ = k} [σ:τ] F_{σ⊴τ}(x_σ);
H⁰ ≅ Γ; Theorem 3.1 (Hodge Laplacian kernel ≅ cohomology — not
needed, exact RREF instead)).

CONVENTION FORK (recorded honestly): the scout's words "terminal
sheaf ... restriction to a face" describe the FUNCTION-direction
object (function restriction goes coface → face), which is
Hansen–Ghrist Def 6 — a cellular COSHEAF — and whose
"sections" are NOT directly H–G H⁰.  The prereg therefore pins TWO
computable objects and reports both; the scout's predictions are
adjudicated against the PRIMARY object with the fork recorded:

- PRIMAL (function cosheaf) T_Θ: stalk at cell σ =
  V_σ := ℚ-span{ term_P |_σ : pieces P incident to σ }
  ⊆ (affine functions on σ) — REPRESENTED as ambient affine forms
  (3-dim coefficient vectors) modulo the vanishing ideal of σ
  (2-cell: full ℚ³; segment: ℚ³/⟨its line form⟩ ≅ 2-dim; vertex:
  ℚ³/⟨x−p₁, y−p₂⟩ ≅ 1-dim — exact quotient linear algebra).
  Face maps = function restriction.  For a 2-cell: the incident
  piece is unique, so V_c = span{term_c} (dim ≤ 1; 0 if the term
  vanishes).
- DUAL SHEAF (PRIMARY cohomology object) S_Θ := T_Θ^∨:
  S_Θ(σ) = Hom(V_σ, ℚ) with maps
  S_{σ⊴τ} = (r_{τ→σ})* : precomposition with restriction —
  an H–G Def 4 cellular SHEAF.  Cohomology by the cited §2.2.2
  recipe verbatim: C^k = ⊕_{dim σ = k} S_Θ(σ),
  (δ^k x)_τ = Σ_{dim σ = k} [σ:τ] S_{σ⊴τ}(x_σ), exact RREF
  ranks (imported rref_solve): dim H⁰ = rank-nullity on δ⁰;
  dim H¹ = dim ker δ¹ − rank δ⁰; dim H² = dim C² − rank δ¹.
- CONTROLS: T_Aff/S_Aff with V_σ = ALL affine functions on σ for
  every cell; and Γ(T_Θ), Γ(T_Aff) — the GLUING SPACES (scout's
  "H⁰" in the classical function-sheaf reading), computed DIRECTLY
  as the matching space: {(v_c) ∈ ⊕_{2-cells} V_c :
  v_c|_f = v_c'|_f for every interior face f shared by 2-cells
  c, c'} (boundary faces impose nothing; vertex-only contacts are
  covered by face chains).  Also Γ per-wall-stratum is NOT
  computed in this probe (the base is the input-space complex; the
  scout's "wall strata" enter via WHICH members sit on
  parameter-space walls — see §4).

## §3 Census computables (per member)

1. #2-cells, #1-cells, #0-cells (the complex size; scout: ≲ 10s).
2. dim V_σ for every cell (stalk dimension census).
3. dim Γ(T_Θ), dim Γ(T_Aff) (direct matching spaces).
4. dim H^k(X; S_Θ) and dim H^k(X; S_Aff), k = 0, 1, 2 (cited
   recipe).
5. Hand-pinned calibrations (§5c) must hold where pinned.

## §4 Perturbation half (scout (c), pinned operationalization)

FAMILY: perturb b1[0] = δ by ε.  ε chosen below the exact distance
to the REGISTERED wall set in the δ-direction at fixed (w, ν):
PRIMARY: extract the δ-walls from exp-013's frozen class map /
exp-022 wall data (read from the frozen files at implementation
time — NOT from memory); ε := (1/2)·(exact minimum |δ − δ_wall|
over δ-reachable registered walls), a rational certificate
(distance, ε) recorded per member.  FALLBACK (only if the frozen
files do not expose the wall equations in extractable form):
ε := 1/12 pinned for all members, and the classification below is
the certificate (machine-verified invariance instead of a
wall-distance bound; recorded).  CROSSING variant: for members with
a registered δ-wall at distance d > 0, also run ε_cross := 2·d
(must cross exactly that wall; machine-verify the class change and
that it is the ONLY change).  Per perturbed net, count:
(i) FD cells with changed joint-dim/parent tables (exp-015
structure + reps.build walls/table/keys — exact comparison);
(ii) terminal forms whose exact VALUES changed (zero-tolerance
comparison — the arithmetically-downstream set);
(iii) incremental vs full rebuild ops under exp-018's registered
§2 cost model: incremental = (#changed forms) × per-form
registered evaluation cost; full = (#all live forms) × per-form
cost; also the dim2d-call accounting as in exp-018 §2.4.
SIX: no frozen wall data exists in their raw-weight space; pinned
ε = ±1/12 on b1[0] with the machine-verified-invariance
classification only (design difference recorded; no distance
certificates claimed).
INVARIANCE CLASSIFICATION (the ground truth either way): a
perturbation is OFF-WALL iff (i) = ∅ (zero combinatorial changes);
if a certified ε nevertheless produces (i) ≠ ∅, that is a
RECORDED FINDING (walls finer than the registered set).

## §5 Predictions (scout §4 verbatim + operationalization pins)

(a) Scout design quote (frozen): "For the 408-member ν-family +
6 designed nets (exp-015/016 universe, d=2, exact Fractions):
(a) define the terminal sheaf T_Θ on the FD-cell complex (stalk at
FD cell c = the vector space spanned by the output terms of all
pieces incident to c, with the FD-terminal masked-form data of
exp-015 as generators; restriction to a face = the
masking/sign projection the machinery already evaluates; an 'Aff
sheaf' control with all-affine stalks runs in parallel); (b)
compute dim H⁰ and dim H¹ by exact cellular cochain linear
algebra; (c) perturb one weight w by ε with ε below the exact
distance to the wall set, and separately ε crossing exactly one
wall; count (i) FD cells with changed joint-dim/parent tables,
(ii) terminal forms requiring recomputation, (iii) exact op
counts for incremental rebuild vs full rebuild, under exp-018's
registered cost model."

(b) P-FE-1 (cohomology; scout verbatim): "H⁰ = 1 + (#dupe/inactive
pieces) per member, machine-checkable against exp-015's dupe
censuses; H¹ = 0 for all interior (non-wall) members; H¹ ≠ 0
occurs ONLY on wall strata, and if at all, on members exhibiting
the anti-signed escape species.  FALSIFIER of the whole
interpretability layer: H¹ ≡ 0 everywhere including wall members ⇒
cohomology is vacuous in this class (register the softness
theorem, close direction (b) at this scope)."
OPERATIONALIZATION (pinned): "H⁰" = dim Γ(T_Θ) (the gluing space
— the classical function-sheaf section object; reported for T and
Aff controls).  "H¹" = dim H¹(X; S_Θ) (the only convention-
unambiguous, fully-cited cohomology in the frozen sources; the
scout did not fix a convention — fork recorded).  "Wall members" =
family members ON registered parameter-space walls (ν = 0
reader-sign wall; δ = 2ν + 2|w| tilted corner wall; any further
walls the frozen exp-013/022 tables register) + exp-016's
anti-signed species carriers among the six (S5 member identified
in exp-016; species list S1–S5).
HAND-PINNED CALIBRATIONS (derived this session, before any run):
Γ(T_Θ) ⊇ ℚ·f for EVERY net (λ·f's per-piece term is λ·term_P — a
section for every λ), so dim Γ ≥ 1 universally, with equality iff
no independent gluings exist.  Family: f = σ(x₂); the x₂>0 cells
all share the term x₂ (stalk span{x₂}), the x₂<0 cells have stalk
{0} (forced zero), the wall faces impose x₂|_{x₂=0} = 0 = 0 for
every λ ⇒ dim Γ = 1 exactly.  D1-class f = (u₁)₊+(u₂)₊: the
shared-face matching forces the P10/P01/P11 scalars equal
(λ(x₁+1) vs λ(x₁+x₂+2) agree on the shared face x₂ = −1 iff the
scalars are equal; likewise x₁ = −1) while the zero piece's stalk
is {0} ⇒ dim Γ = 1 (the multiples of f).  Same for D1p/D4/D5.
The law "1 + #dupe/inactive pieces" thus PREDICTS 414 × 1
(piece-level dupes absent in this universe) — the machine
adjudicates.  H¹ hand-calibration: NOT performed — no directional
pin beyond the scout's; the census is the measurement.

(c) P-FE-2 (locality; scout verbatim): "off-wall one-weight
perturbation changes ZERO combinatorial entries (joint-dim
tables, parent regions, struct_key) and only the
arithmetically-downstream terminal forms; incremental rebuild ops
< full rebuild ops by a measurable factor per member;
wall-crossing changes confined to cells adjacent to the moved
hyperplane's old AND new positions.  FALSIFIER: any off-wall
combinatorial change anywhere refutes locality (and would
contradict the standing struct_key stability law — high prior
confidence)."

(d) Pre-committed kill criteria (scout §6 verbatim): "P1(a) yields
H¹ ≡ 0 with no correlation to the species census AND H⁰ carries
nothing beyond exp-014's piece-gluing counts; P1(c) yields no
measurable incremental advantage over naive rebuild.  Then F-E
closes as 'formalized F-A data, no new content', with the honest
note that the categorical language added proof machinery but no
new theorems or cheaper compute."  Either closure is a
registerable result.

## §6 Gates

- G-FE-1: incidence law Σ_γ [σ:γ][γ:τ] = 0 machine-checked on
  every member (fails ⇒ halt, fix the orientation pinning).
- G-FE-2: reps.build/structure counts match exp-018/exp-015 frozen
  tables for all 414 (pieces, walls, table sizes, FD keys).
- G-FE-3: calibrations of §5b hold (Γ(T_Θ) = 1 hand-pin; any
  deviation = recorded finding, adjudicated, never silently
  patched).
- G-FE-4: transcripts verbatim (run output, per-member records
  JSON, perturbation records); freeze as
  experiments/exp-029-terminal-sheaf-census/; commit + push.

## §7 Honest scope notes

- The dual-sheaf H¹ is computed to make "H¹" rigorous under a
  pinned citation; the scout's intended obstruction theory for
  the ε-transport census (Prop 2′ / five species) may live in a
  DIFFERENT sheaf (the perturbed-mask sheaf of F-A) — this probe
  measures the INPUT-SPACE terminal sheaf only; the transport
  connection is recorded as follow-up, not claimed.
- The grid-verification trap (exp-028 F-28.5) does not arise here:
  all objects are exact algebraic (no grid sampling anywhere).
- All findings CANDIDATE pending the second hand (λ-unit;
  blocked-ON-ENVIRONMENT queue λ62..λ65).
