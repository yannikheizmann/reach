# H006 — Jump-sheaf storage: PWL functions as (arrangement, wall-jump
# sheaf, anchor) — the H¹=0 softness made constructive and measured

Status: **embryonic** (exploratory per GOAL.md §18 — not a research
result). Provenance: research-agent-originated 2026-11-20 (§28 rule 14
creativity quota; generated in parallel with the serial compute queue
per the user's directive this turn). Prior-art anchors below are
UNVERIFIED until development (GOAL.md §9/§25) — verify before relying
on any novelty claim here.

## Central insight

The exp-029 census found the softness result: H¹(X; S_Θ) = 0 — wall
data glues with NO cohomological obstruction. The constructive content
of H¹ = 0 is a REPRESENTATION nobody in this programme has measured:
f is determined by (i) the functional wall arrangement ℒ, (ii) the
JUMP SHEAF: on each wall subsegment (between corner points), the
gradient jump across the wall — affine along the segment by the
H003-P1 rank-one lemma (jump ∥ wall normal; scalar affine along the
line), 2 numbers per subsegment — and (iii) ONE anchor cell's affine
term (3 numbers). Reconstruct f(x): locate x's cell, walk from the
anchor, accumulate jumps at wall crossings (path-independent BECAUSE
the cocycle is exact — that is H¹ = 0). Same O(W) query cost as the
wall-DAG; the STORAGE question is whether 2·(nonzero-jump segments)
beats 3·(pieces) + routing.

**First-hand preconditions (2026-11-20, machinery read-only, 15.4 s;
28-net cohort):** 154 walls, 190 pieces, 502 subsegments (slivers
< 1/64 skipped in this estimate — the exact pass must include them),
**272 nonzero-jump subsegments (54% — the sparsity reservoir is real:
46% of subsegments are locally-dead)**; jump-affinity along segments
3-point-checked on all sampled nonzero segments: **0 violations**.
Naive byte compare on the cohort: jump tables ≈ 2·272 = 544 numbers
vs piece tables 3·190 = 570 (+ routing). VERDICT ON THE COHORT:
comparable, within ~5%. The claim is therefore NOT a small-w win; it
is the ASYMPTOTIC and SPARSITY structure question, plus the routing
freedom (path reconstruction vs the REGION 2^W table).

## The claim family (each needs its own status)

- **P1 (jump-sheaf completeness + canonicity).** (ℒ, jump sheaf,
  anchor) ⟺ f, exactly and canonically (all three components are
  function-determined). *Expected support: elementary* — discrete
  Poincaré/gluing; the machinery can verify completeness by exact
  reconstruction equality on witness grids. Cheapest test: build the
  sheaf from reps.build per-cell terms on the 28-net cohort +
  the 419 census, reconstruct, compare against net_eval exactly.
- **P2 (storage law).** bytes_jump = 16·(3W + 2·NZ + 3) vs the
  registered models bytes_REGION (incl. 2^W) and bytes_DAG. Measure
  the crossover structure on: cohort, 419 census, the E-FD-027-d 10k
  ensemble, and exp-024's TRAINED nets (W up to 17 — the regime where
  pieces can far exceed walls). Falsifier firing = success either way:
  a clean byte LAW (where jump-sheaf wins/loses as a function of
  (W, P, NZ)) is the finding; a constant-factor loss everywhere
  closes the idea honestly.
- **P3 (degenerate-subsegment compression — the degeneracy pocket
  again).** 46% of cohort subsegments are locally-dead (zero jump).
  Sharper: MERGE consecutive subsegments whose jump formulas agree
  (jump-invisible corners) — the true sheaf is a partially-constant
  object; its support is an invariant of the degeneracy strata
  (F-C's folded classification predicts WHERE the support thins).
  Cheapest test: count merges + support size on the existing
  universes; correlate with the three named strata.
- **P4 (query-cost honesty, GOAL §6).** Path reconstruction needs a
  routing structure; the wall-DAG's internal nodes ARE it (shared
  cost, not free); OR naive per-query walk from the anchor is O(W)
  with W exact wall tests. State both; do not hide the DAG bytes
  inside the jump claim.

## Prior art (anchors to verify firsthand before any novelty claim)

- **Chua–Kang canonical PWL representations** (and the
  Tarela–Villa/Martínez "nested/canonical" PWL literature — the
  exp-027 scout already located this school as "algebraic canonical
  PWL forms"): λ-breakpoint representations store Jacobian
  differences at breakpoints — JUMP-SHEAF IN SPIRIT. The claimed
  difference: arrangement-geometric (line arrangement + segment-local
  affine jump data + byte accounting) vs algebraic (λ-parameter
  global formulas). **This anchor decides H006's novelty; verify
  first.**
- **Breiman hinging hyperplanes** (1993): f as combinations of hinge
  pairs — basis-function storage, not jump-across-arrangement storage.
- **Delta/difference encoding** (general): storing changes rather
  than values — the systems-level prior art; H006's specific object
  is the exact-rational wall-segment sheaf with completeness proof.
- INTERNAL (the exact counterparty): exp-029 (H¹=0 — the gluing
  softness that makes reconstruction well-defined); exp-018's
  REGION byte model; exp-026/027's DAG byte law (the incumbent to
  beat); H003-P1's rank-one lemma (jump ∥ normal — the per-segment
  parametrization).

## Expected failure cases

- Small-w universes: comparable constants (ALREADY measured — see
  preconditions; no win to claim there).
- Subsegment count S ~ Θ(W²) at general position — the sheaf's worst
  case matches pieces Θ(W²); the win can only come from NZ ≪ S
  (sparsity) or from routing (2^W avoidance), never from S alone.
- The trained nets' bent boundaries: [·,·,·,1] walls are straight
  lines; DEEPER architectures have bent per-neuron boundaries — the
  machinery's line walls may not cover d≥3/bent cases; scope the
  claim to what the machinery registers.
- Reconstruction cost per query may exceed the DAG's leaf read;
  honest query-cost column required.

## Success / refutation criteria

- Support: P1 verified exactly (reconstruction equality); P2 produces
  the measured byte law with crossover statement; P3's support-size
  finding ties compression to the degeneracy strata.
- Refutation of the niche: constant-factor loss on every universe
  incl. trained nets (then the honest one-paragraph negative: H¹=0 is
  soft but not cheap) — record and park.
- Either outcome feeds F-C quantitatively (P3) and the storage
  theory (P2).

## Relation to the active programme

- Interchangeability IN from exp-029 (softness), H003-P1 (rank-one
  lemma), F-C (degeneracy strata predict sparsity).
- §27 awareness: this is an exact-representation-family idea; as an
  EMBRYO it does not count against the window's incumbent-extension
  cap, but PROMOTION to a registered probe must wait for the next
  window's cap budget (and the serial queue).
- Sibling: H007 (decoration gap) measures the information-theoretic
  ceiling of this idea — if walls carry almost all of H(func), the
  jump-sheaf is the right compression shape.

---

## DATED UPDATE 2026-11-20 (later same day): anchor partially verified;
parametrization corrected (piecewise-constant); small-w verdict FLIPS
to a measured win; runs census

### Anchor verification (first-hand, partial; provenance precise)

- The Chua–Kang canonical PWL form verified first-hand via the
  open-access review full text (Jimenez-Fernandez et al.,
  SpringerPlus 5:1612, 2016): Theorem 1 (1-D): y(x) = a + bx +
  Σ_{i≤σ} c_i |x − β_i| with c_i = (J^(i+1) − J^(i))/2 — the
  school's parametrization IS Jacobian-jump storage (trivially in
  1-D). School line confirmed: Chua–Kang 1977; Kang–Chua 1978;
  Chua–Deng 1988; Kahlert–Chua "generalized canonical" IEEE TCS
  37(3) 1990 + "complete" Parts I/II (ERL M89/32, M90/26); Kevenaar
  et al. 1994; Leenaerts–Van-Bokhoven 1998; Julian et al. 1999;
  Li et al. 2001.
- Consistent-variation property: direct quote from Kahlert–Chua ERL
  M89/32 as rendered by the search engine from the primary PDF (full
  PDF UNREAD — webfetch cannot fetch PDFs; provenance flagged):
  "...a constant jump in the Jacobian throughout the whole boundary,
  yielding the consistent variation property. At a first glance,
  such a property seems to be a rather severe..." — the canonical
  class requires a CONSTANT gradient jump along the whole boundary
  hyperplane.
- Kahlert–Chua Part I abstract (two independent renderings,
  consistent): "Continuous piecewise-linear functions from R^n to
  R^m are analyzed in terms of the dimensions of their domain space
  and of degenerate kth-order intersections of region boundaries." —
  the school DOES treat the corner geometry; its STORAGE SHAPE for
  general PWL is the single remaining decisive anchor (below).

### Elementary derivation (mine; no source needed)

In f = b + Bx + Σ_j c_j |α_jᵀx − β_j| each term contributes a
CONSTANT gradient jump along its hyperplane, and nonsmoothness is
supported exactly on the term hyperplanes. Hence f is
CK-representable ⟺ EVERY functional wall carries one constant
gradient jump along its entire on-box segment. Consistent variation
is therefore exactly measurable with our machinery.

### Census (exact, 15.9 s + 15.7 s, 28-net cohort)

- 142 classifiable walls: **12 CK-type (8.5%) vs 130 sheaf-type
  (91.5%)**; every one of the 28 nets has ≥3 sheaf walls ⟹ ZERO
  cohort nets are Chua–Kang-representable. The cohort sits OUTSIDE
  the canonical class by a wide margin.
- Structural correction to this record's parametrization claim: the
  gradient jump is not merely affine along subsegments — it is
  PIECEWISE-CONSTANT along each wall (forced: both adjacent cells
  have constant gradients on a fixed pattern pair), changing only
  at corners. With jump ∥ normal (H003-P1 lemma, verified
  separately in the FG-P2 preconditions), the sheaf needs **1
  rational scalar per nonzero subsegment**, not 2.
- Runs census (merge consecutive equal constants across
  jump-invisible corners): 272 nonzero subsegs → **169 nonzero
  runs**; 103 corner transitions are jump-invisible — a new
  degeneracy-adjacent statistic. Wall/subseg counts differ slightly
  across the three passes (154/142/146 walls; 502/506 subsegs) due
  to sliver/box-skip conventions — the promotion probe must fix ONE
  convention and include all subsegments.

### Byte verdict correction (supersedes the "comparable" clause above)

Jump-side data: 169 run scalars (+1–2 small ints extent per run) vs
piece tables 3×190 = 570 numbers (+ the 2^W routing table). With the
3W wall-line data shared by both models: sheaf ≈ 610–780 numbers vs
REGION ≈ 1008 + 2^W. **The small-w "comparable" verdict is CORRECTED
to a measured ~2–3.4× jump-side win at cohort scale**, plus routing
avoidance. The asymptotic question (trained nets, W≤17) stands.

### Positioning (F-C convergence)

CK-class = single-ridge-representable = F-C's degeneracy pocket (the
Klusowski–Barron single-ridge dictionary question already cleared in
H004); consistent variation = the codim-1 stratum conditions F-C
named. The jump-sheaf is the exact canonical representation for the
OUT-OF-pocket majority — the same boundary F-C drew, now with the
Chua–Kang school named on the pocket side, and the census quantifies
how far out this universe sits (91.5% of walls sheaf-type).

### Remaining decisive anchor (promotion-time debt)

Kahlert–Chua Parts I/II (PDFs, unread): does the "complete"
representation already store general PWL as arrangement +
per-boundary-segment data (⟹ H006 novelty shrinks to byte accounting
+ canonicity + sparsity law on this universe), or does it require
finer subdivision/per-region storage (⟹ H006's object stands)? Read
before any promotion prereg.

---

## DATED VERDICT 2026-11-20 (same day, third update): decisive anchor
RESOLVED first-hand — the core object is KNOWN (Kahlert–Chua 1990);
H006-the-novel-representation is DEAD; measurement residue survives

Kahlert–Chua Part I (ERL M90/26, 3 April 1990) downloaded, full text
extracted (pdftotext), and read first-hand this session. Verbatim
passages (extracted text retained at session temp for verification;
OCR layer clean):

1. **The core object is theirs.** "the exact behavior inside one
   arbitrary region and the jumps in the Jacobian (which, moreover,
   must have a special form, see below) along the region boundaries
   yield a sufficient description. ... The configuration of
   boundaries can thus be seen as the skeleton for a class of
   functions, where the geometry gives all the structural information
   while the concrete behavior is determined by the values of the
   parameters." — this IS (anchor cell + wall-jump data +
   arrangement skeleton).
2. **Per-subsection jumps, dyad form.** Their jump data is indexed
   by a multi-index "specifying the boundary and the section on this
   boundary" — per SUBSEGMENT — and every jump is a DYAD
   ΔJ = c·aᵀ (their Eq. 6a) with a normal to the section: the same
   rank-one/∥-normal structure as H003-P1's lemma.
3. **Consistency conditions.** (I) "Along any closed path inside an
   S^k the jumps Δ^(k+1)J in the Jacobian have to sum up to zero" —
   the cocycle exactness (exp-029's H¹=0 is the d=2 instance);
   (II) the dyad form.
4. **Their boundary theory.** "With three boundaries meeting in one
   point in R², the a-vectors and with them the jumps in the
   Jacobian become linearly dependent. This causes the breakdown of
   the consistent variation property, making the intersection
   degenerate of order two." — degeneracy in their theory is
   exactly the corner structure where the classical form (their
   Eq. 1 = Chua–Kang) breaks and the complete form (Eq. 2) is
   needed. They also state the parameter-minimality frame:
   canonical forms "contain the exact number of parametric degrees
   of freedom, which is always (much) smaller than the number of
   entries in the Jacobians of a conventional representation."

**VERDICT (per GOAL.md §9/§27 honesty):** H006's central-insight
NOVELTY claim is REFUTED at the object level — the jump-sheaf is a
d=2 re-derivation/specialization of Kahlert–Chua's complete
canonical PWL representation (Part I: geometry, ERL M90/26, read
first-hand; Part II: "The functional form", IEEE TCS 1990, cited
within, not separately read). H006 is NOT a candidate novel
representation for the goal. Earlier today's updates stand as
MEASUREMENTS (census + runs + byte compare) of a now-known
representation, not as novelty evidence. What survives, honest and
reduced:

- **(a) NN-universe measurements** (absent from Kahlert–Chua): the
  census (91.5% sheaf-type walls; zero cohort nets in the classical
  class; 169 nonzero runs; 103 jump-invisible corners) and any byte
  laws vs our registered storage models remain unclaimed territory —
  but as measurements of a KNOWN representation. Park-or-promote:
  only via the §27 cap, only if a measurement claim (sparsity law
  tied to F-C strata) becomes load-bearing for an active strand.
- **(b) The F-C connection (genuinely valuable):** Kahlert–Chua's
  degenerate-boundary-configuration theory is a 1990 namesake of
  F-C's boundary theory of when exact simple representations exist;
  their "consistent variation" is the classical-form sufficient
  condition; their rank criterion for degeneracy must be checked
  against F-C's three codim-1 strata at next F-C work. Dated pointer
  recorded on F-C in FRONTIERS.
- **(c) H007 unaffected** (different object: entropy decomposition);
  its design must NOT lean on H006's storage thesis — the
  arrangement-dominance question stands on its own.

STATUS: **PARKED (novelty-refuted at object level; measurements and
F-C connection preserved).**

---

## DATED ADDENDUM 2026-11-20 (evening): ERL M89/32 read first-hand —
the predecessor report; Def. 8's degeneracy number recorded; the
school line is now covered 1989→1990, with Julián 2003 to verify

ERL M89/32 (Kahlert–Chua 1989, the tech-report predecessor of the
M90/26 paper that decided this record's novelty verdict) read
FIRST-HAND via curl+pdftotext (Berkeley tech-report archive).
Verified: the 1989 report ALREADY contains the degeneracy
extension — Def. 8 (degeneracy δ_j of a direct intersection =
#boundaries containing it − 2), the non-density of the
non-degenerate representation, and the per-node g-contribution
machinery. So the published M90/26 and the 1989 report are the same
line, and this record's verdict is unchanged and now
double-anchored. The per-node g-extension does NOT revive the
representation question (same school, same object class, refined
for degenerate intersections — which our census instruments handle
as ordinary subsegment corners). Residual school coverage owed:
the Julián et al. TCSI-2003 pair (Part I doi:10.1109/
tcsi.2003.808904; Part II "minimal degenerate intersections") —
TO-VERIFY at F-C development; abstract-level confirmed to exist.
