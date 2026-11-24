# NOTE-2 — The confirmatory K=3 census and the bimodal depth landscape

Consolidated mathematical note (self-contained; no project-internal machinery assumed).
Finding: **F-37.1**, promoted CANDIDATE → **CONFIRMED** at the λ73 adjudication
(UNIT 92, 2026-11-20). Strand: F-C, exact hinge-polynomial expansions.
Written 2026-11-22 from the frozen artifacts cited inline.

---

## 0. Abstract (plain language)

A ReLU network computes a folded planar surface: flat pieces whose creases are
straight lines. One could hope to rewrite such a function *exactly* as a short
sum of very simple blocks — products of one, two, or three "hinges" (ramped
kinks, max(0, ±ℓ(x))) placed along the network's own crease lines. This note
reports a complete census of that question on 30 small two-input networks:
**28 of the 30 cannot be so written, even allowing three-fold products**, and
each impossibility is certified by an independently checkable arithmetic
object (a "certificate": a signed weighting of sample points that kills every
candidate expression while summing to 1 on the true values). All 28
certificates were regenerated from scratch and re-verified by an independent
auditor with separately written code. The remaining 2 networks are the known
degenerate cases with two-term expressions. Consequence: network functions
here come in exactly two flavors — trivially simple (two-fold) or beyond
three-fold, nothing in between: the "bimodal depth landscape." We also record
an erratum honestly: a sign bug in one auxiliary checking routine contaminated
intermediate statistics and a claimed "no rational falsifier" phenomenon was
retracted as an artifact; no final verdict was affected.

## 1. What goal this serves

Interpretability and storage of *exact* representations, at **toy scale**
(knowledge/FRONTIERS.md, F-C section, lines 142–148: "INTERPRETABILITY/STORAGE
of the exact expansion … Scale: toy"). The object of interest is a compact,
canonical, additive hinge-polynomial normal form for a ReLU network's function.
This census is the negative half of that story: it maps *where such a form does
not exist*, with per-network proof. No claim is made about trained networks,
other architectures, or compute savings; the value is as a boundary datum for
the representation theory (which functions are compressible into this form) at
the scale of a 30-net pinned corpus.

## 2. Definitions from scratch

**The corpus.** 30 deterministic random rational networks ("rand01"–"rand30"),
architecture [2,2,2,1]: two inputs, two hidden layers of width 2, one output;
the first weight matrix is the identity; all parameters are rationals drawn
from a pinned linear-congruential stream (no randomness at run time)
(experiments/exp-028-hinge-expansions/run_fc1.py, `random_net`, lines 86 ff.).
Each net's forward function f is piecewise-affine on the box [−4,4]² ⊂ ℝ².

**Pattern-line library.** Every affine form (a₁x₁ + a₂x₂ + c, briefly "ℓ")
arising in the net's forward computation: layer-1 preactivations; layer-2 unit
preactivations with every subset of layer-1 units forced active; output-weighted
sums of full-active layer-2 preactivations (run_fc1.py, `library_forms`, lines
134 ff.). Duplicates and constants are dropped; each surviving form defines a
crease *line* {ℓ = 0}. Each net has 10–11 such lines (results-e037.json:
`"forms": 10` or `11` per net).

**Atoms; what "K" means.** For a sign s ∈ {±1} and library lines ℓ, write the
hinge (s·ℓ)₊ := max(0, s·ℓ(x)). The **atoms** are:
1 (constant), x₁, x₂; **singles** (s·ℓ)₊; **pairs** (s·ℓ)₊(s′·ℓ′)₊ on distinct
lines; **triples** (s·ℓ)₊(s′·ℓ′)₊(s″·ℓ″)₊ over all library lines, in all sign
variants (run_exp037.py, `build_atoms3`, lines 67–75). **K** = the number of
hinge factors in an atom. A "**K=3 library**" for a net is the full family of
atoms with at most 3 factors over *all* of that net's deduped library lines —
per the frozen pre-registration, "the net's deduped library forms (per net,
10–11 forms); full K≤2 library (singles + pairs, 4 sign variants, distinct
lines) PLUS all triple products over ALL library forms (C(n,3) × 8 sign
variants)" (knowledge/frontiers/FC/PREREGISTRATION-FC-P2.md, "Registered
procedure"). Size: 3 + 2n + 4·C(n,2) + 8·C(n,3) atoms = **1565** for n = 11
lines, **1163** for n = 10 (verified in audit §i, provenance note 2).

**Representation.** f is *representable at K* if f = c₀ + a·x + (linear
combination of atoms with ≤ K factors) **as functions on the whole box** —
i.e. f lies in the span of the atom family.

**Certificate.** A *finitely supported signed rational measure* μ = Σᵢ λᵢ δ_{pᵢ}
on sample points pᵢ ∈ [−4,4]² (λᵢ rational, finitely many nonzero) with

  Σᵢ λᵢ a(pᵢ) = 0 for **every** atom a, and Σᵢ λᵢ f(pᵢ) = 1.

Concrete tiny example of the coinage: atoms {1, x} on points {0, 1, 2}. The
weighting μ = δ₀ − 2δ₁ + δ₂ kills both atoms (1 − 2 + 1 = 0 and 0 − 2 + 2 = 0),
while for f(x) = x² it gives ∫f dμ = 0 − 2 + 4 = 2 ≠ 0; rescale by 1/2 and
∫f dμ = 1. Conclusion by the restriction argument below: x² is not any
combination c₀ + c₁x, on any domain containing {0,1,2}.

**The restriction argument (why a certificate is a theorem).** If f *were* in
the atom span on any domain D ⊇ {pᵢ}, say f = Σ_k c_k a_k on D, then
evaluating at the pᵢ and summing with the λᵢ weights gives
1 = Σᵢ λᵢ f(pᵢ) = Σ_k c_k Σᵢ λᵢ a_k(pᵢ) = 0 — a contradiction
(audits/critique-l73-f371-k3-census.md, §i, lines 38–50; PROVED, hand
re-derivation in the audit). So a certificate proves *global* non-membership
on any domain containing the sample points, not just non-membership on a grid.

**Direct-evaluation verification.** Recompute, in exact rational arithmetic and
with independently written evaluators, that Σᵢ λᵢ a(pᵢ) = 0 for every one of
the 1163/1565 atoms and that Σᵢ λᵢ f(pᵢ) = 1 exactly. No floating point, no
trust in the solver.

**Depth (landscape sense).** The *expansion depth* of a net = the minimal K at
which it is representable over its full library (if any). "Depth exactly 3"
= representable at K ≤ 3 but not at K ≤ 2. **Bimodal depth landscape** = the
observed two-cluster structure of the cohort: every net is either
K≤2-representable (the "degeneracy pocket": the 414 collapsed parameter-family
nets, 6 designed nets, and rand13/rand28) or already non-representable at
K ≤ 3 (the 28 certified nets) — no net sits in between.

**Stragglers.** rand01/04/25: the three nets whose K≤2 status exp-028 left
UNRESOLVED at its cap. A K≤3 certificate annihilates every K≤3 atom, hence in
particular every K≤2 atom (the K≤2 family is a subset), so it resolves their
K≤2 status *non-representable* as a corollary (audit §v, lines 344–372).

**Grid ladder (how certificates are found).** Start from the exact rational
(−4,4,1/2) grid (289 points); solve, in exact arithmetic, for a candidate
expansion consistent with f on the current point set; test the candidate on
four held-out grids of increasing density (1/4: 1089 pts, 1/8: 4225, 1/16:
16641); add the first failing points; repeat (caps: 24 iterations, 3000
points). If the system becomes inconsistent, extract the dual certificate
(PREREGISTRATION-FC-P2.md, "Registered procedure"). "LADDER-CLEAN" = a
candidate survives the densest held-out grid with zero failures — which is
*not* proof, since grids can pass false candidates (demonstrated twice in
this programme).

## 3. The registered question and the evidence standard

The frozen pre-registration (knowledge/frontiers/FC/PREREGISTRATION-FC-P2.md,
registered 2026-11-20 before any run, commit 47be9aa) asks: do triple products
over the **full** library span the 25 nets already certified non-representable
at K ≤ 2 (primary), and what happens to the 3 stragglers (secondary)?
Predictions and adjudication gates were frozen in advance; the predicted
outcomes (all-primary INCONSISTENT, stragglers INCONSISTENT) are what occurred.

**Evidence standard — the certificate-regeneration protocol.** The 28
certificates' raw weights and points were *not* stored by the experiment (a
disclosed process deviation from the prereg's "verbatim record" promise; see
§7). The evidence standard is therefore: an independent auditor (λ73) rewrote
the machinery from scratch — LCG net generation, forward evaluation, library,
dedup, atom family, exact RREF, grid ladders — and *deterministically
regenerated* every certificate, then verified each by direct evaluation with
the independently written evaluators (audits/critique-l73-f371-k3-census.md,
"independence note", lines 14–32; scratch code in audits/scratch-l73/).
Machinery cross-checks per net: the auditor's net_eval and atom evaluators
agree with the frozen ones at all 289 base points × all atoms
(eval_diffs = 0, atomval_diffs = 0; i.e. 289×1163 or 289×1565 exact
comparisons per net), and the atom *set* matches the frozen family by
signature (audit §i(a), lines 57–66).

## 4. Results (with status labels)

**R1 (PROVED — restriction argument).** Any certificate μ (all atoms
annihilated, ∫f dμ = 1) implies f is not in the atom span on any domain
containing the sample points. Hand proof re-derived in the audit, §i; sound.

**R2 (MACHINE-VERIFIED-ON-CORPUS — the census).** All 28 census nets are
non-representable at K ≤ 3 over their full pattern-line libraries, each with
a directly-verified certificate:
- 25 primary nets: INCONSISTENT with verified certificates, 0 unresolved,
  0 certificate failures (experiments/exp-037-k3full-library-census/run-output.txt,
  final VERDICT line; results-e037.json). Certificates carry 47–119 nonzero
  rational weights over 289–443 constraint points; two nets refute on the
  base 289-point grid alone (rand19: 48 weights; rand24: 72).
- rand04 (secondary): INCONSISTENT at 626 points, certificate 126 weights
  (run-output.txt, SECONDARY rand04; results-e037.json).
- rand01, rand25 (secondary, continuation layer — see §7): INCONSISTENT with
  verified certificates — rand01 at 1004 points (136 registered weights),
  rand25 at 690 points (130 weights) (continuation-e037.json;
  continuation-output.txt; audit §iii).
- Independent audit: **all 28 certificates regenerated and verified** — 0 bad
  atoms, 0 bad K≤2 atoms, ∫f dμ = 1 for each; **26/26 ladder nets reproduce
  the registered record exactly** (same trajectories, ranks, points, weights);
  the two continuation replays differ only in witness-convention (137-vs-136
  weights for rand01; 689-vs-690 points for rand25 — both certificates valid
  members of the same separating-measure family; audit §A1, §A3).

**R3 (MACHINE-VERIFIED-ON-CORPUS — the stragglers and census closure).**
The exp-028 K≤2 census closes: 30 nets = 2 representable (rand13, rand28) +
25 previously certified + 3 UNRESOLVED; the three stragglers now carry
verified K≤3 certificates, which annihilate their K≤2 atom subsets
(structurally true — the K≤2 family is a subset — *and* checked per
certificate: cert_bad_k2 = 0 × 28), so all three resolve NON-REPRESENTABLE.
Closure: **28/30 non-representable + 2/30 representable = 30**
(audit §v and §A1; cross-record: exp-028's 30-net random cohort).

**R4 (MACHINE-VERIFIED-ON-CORPUS, correctly scoped — bimodality).**
No cohort net has expansion depth exactly 3: the 28 certified nets are
non-representable at K ≤ 3, and rand13/28 are representable at K ≤ 2 (hence
at K ≤ 3, the span only growing). The classical max-side "arity n+1" analogy
(see §6) fails on the additive side at every grade tested (K = 2, 3-wall,
3-full) — a hedged commentary sentence, correctly scoped in all three sources
(audit §vi: VERIFIED; README "Scope honesty"). Pedantic precision, recorded
in the audit: for the certified nets "K > 3" strictly means "not ≤ 3" —
whether *any* finite K suffices within this atom family is open.

**R5 (CONJECTURED / OPEN).** K ≥ 4 spanning is open; the "DM dual-pair
crossing-point" atom forms (a different, non-included vocabulary related to
degenerate line intersections) are open (T-28.6(b)); the FC-P3
obstruction-geometry diagnosis suggests the failure at higher K may be
structural (audit §vi, lines 396–404). No claim is made beyond the registered
atom family, the [2,2,2,1] architecture, the 30-net LCG cohort, and the box
[−4,4]².

**R6 (RETRACTED — see §7, the erratum).** The originally-claimed
"no-rational-falsifier" phenomenon (13 instances per the README summary, 26
per its own transcript) does not exist as recorded: all 26 instances are
artifacts of the E-037-e sign bug. Zero genuine instances exist on the
audited candidates (audit §A4).

## 5. Worked examples

**Positive decomposition (rand13 — representable, for contrast).** rand13 has
parameters b₁ = (1, 5/6), W₂ = [[−7/6, −4/3], [1/2, 11/6]], b₂ = (−5/3, 1/3),
outw = (1/6, −4/3) (experiments/exp-028-hinge-expansions/results.json, rand13
entry). Its exact expansion (same file, `"expansion"` field) is

  f(x) = −4/9 · 1  −  22/9 · (x₂ + 5/6)₊  −  2/3 · (x₁ + 1)₊ ,

a sum of one constant and two positive singles (the two library lines
x₂ + 5/6 = 0 and x₁ + 1 = 0). Verification, with this expansion embedded in
the *full* K=3 atom family of rand13's library: the cell-wise coefficient
check gives **35 cells, 0 bad** (the audit reproduced the executor's sanity
PASS exactly; audit §ii, lines 180–189 — and this PASS is provably untouched
by the sign bug, since the expansion's support has only s = +1 factors, on
which the buggy code restricts correctly; audit §A2, "rand13 sanity PASS"),
0 failures on the entire 1/16 grid (16,641 points), and 0 failures at 52
random rational points probed strictly *inside* cells. rand13 is one of the
two representable nets and is excluded from the census for that reason.

**Negative certificate (rand02 — the census's own content).** rand02 has 11
library lines → 1565 atoms. The registered ladder trajectory
(run-output.txt, PRIMARY rand02, lines 3–8): base 289-point grid consistent
(rank 77) → add 24 failing 1/4-grid points → consistent at 313 pts (rank 97)
→ add 103 → consistent at 416 pts (rank 100) → add 27 → **INCONSISTENT at 443
points (rank 103)**. The dual system [Mᵀ; yᵀ]λ = [0; 1] over those 443
points yields a certificate μ with **55 nonzero rational weights**:
Σᵢ λᵢ a(pᵢ) = 0 for all 1565/1565 atoms, Σᵢ λᵢ f(pᵢ) = 1, checked by direct
evaluation in exact arithmetic (102.1 s). By the restriction argument (R1),
rand02 admits no full-library K ≤ 3 expansion on [−4,4]² or on any domain
containing those 443 points — a standalone theorem. The λ73 replay regenerated
this certificate from scratch: same 4-iteration trajectory, same ranks, same
55 weights, 0 bad atoms, additionally 0 bad K≤2 atoms, and its independent
net/atom evaluators agreed with the frozen machinery at all 289×1565
base-point×atom comparisons (audit §i results table, row "02"; §A1).

## 6. Nearest prior work (from the project's own records; exact deltas)

1. **Kahlert–Chua, "The complete canonical piecewise-linear representation I.
   The geometry of the domain space" (ERL M90/26, 1990)** — the key
   prior-namesake for this line. Recorded in knowledge/FRONTIERS.md (F-C
   section, DATED 2026-11-20 H006 anchor-read pointer, lines ~329–347): read
   first-hand in full via the H006 prior-art check; their Eq. 1 (the
   Chua–Kang form) is a *single-ridge additive sum* valid exactly when the
   function satisfies the "consistent variation property" (constant gradient
   jump along each whole boundary), with a boundary theory for the
   degenerate-intersection cases (rank criterion on boundary normals,
   parameter-set minimality); full quotes preserved in
   hypotheses/H006-jump-sheaf-storage.md. **Exact delta:** Kahlert–Chua
   characterize *which* PWL functions admit the canonical additive
   ridge-sum and classify degenerate boundary configurations; they give no
   per-instance non-membership proof, no net-cohort census, and no finite
   certificate method. This programme identifies the K≤2 "degeneracy pocket"
   with the Kahlert–Chua consistent-variation class (knowledge/FRONTIERS.md,
   F-H section, "Kahlert–Chua consistent-variation class = F-C's pocket"),
   and then *measures the boundary of that class on ReLU nets*: 28/30 cohort
   nets provably fall outside it, and outside its grade-3 extension, by
   directly-verified dual certificates — a per-net, machine-verified
   boundary-of-representability result with no counterpart in the 1990 work.
   Their degenerate-intersection successors (Julián et al., TCSI 2003,
   doi:10.1109/tcsi.2003.808904, cited-not-read in the same pointer)
   correspond to the DM dual-pair crossing-point forms that remain OPEN here
   (T-28.6(b)).
2. **Koutschan et al. 2023 [C-12] (small-arity PWL; resolving Wang–Sun 2005)
   — the "arity n+1" the bimodal claim contrasts with.** Recorded in
   knowledge/sources.md, Front C line 272, and knowledge/map.md §3: on the
   **max/min side**, a basis of (n+1)-fold maxima is necessary and sufficient
   for CPWL functions, with depth/width refinements (He et al. 2018; Chen et
   al. NeurIPS 2022; Rueß et al. 2026). **Exact delta:** that sufficiency is
   for *lattice (max/min) compositions*; this census concerns *additive
   hinge-product* atoms over a per-net library, and shows the analogous
   small-arity sufficiency FAILS there at every grade tested (K = 2, 3-wall,
   3-full) on this cohort — the precise content of the "the classical max-side
   'arity n+1' analogy fails on the additive side" sentence (README
   consequence 1; audit §vi).
3. **Zhang–Naitzat–Lim, ICML 2018 [C-01] (tropical equivalence).** Recorded
   in knowledge/map.md §3: ReLU nets ≡ tropical rational maps, constructive,
   with monomial-complexity blow-up multiplicative in depth. **Exact delta:**
   the tropical form always exists (a closed form via multiplicative monomial
   structure); this census asks a strictly different, additive question —
   whether f lies in the span of ≤3-fold hinge products over its own crease
   lines — and proves by certificate that generically (28/30) it does not.
   Existence-of-some-representation is not in tension with these negatives;
   smallness and additivity are.
4. **Kang–Chua 1977 (UC Berkeley ERL-m-77-51) [C-28].** Recorded in
   knowledge/sources.md line 274: the global canonical PL expression with
   per-hyperplane jump coefficients h_i (the classical jump formalism).
   **Exact delta:** theirs is a global representation with jump data indexed
   by hyperplanes; it does not delimit a graded additive hinge-product
   vocabulary, and its "spanning" is unconditional; the census's atoms are
   graded (K) and per-net-library-scoped, with non-spanning proved by finite
   dual measures.
5. **The exact-region-enumeration/counting line [A-26] (Serra et al. ICML
   2018; Piwek et al. ICML 2023; Drammis et al. arXiv:2403.00860; the parx
   library, PyPI 2026-09) and OpenBox (Chu et al., KDD 2018) [S-10].**
   Recorded in knowledge/sources.md line 270 (added by the F-37.1 novelty
   scan) and the FRONTIERS.md F-C NOVELTY-AUDITED note. **Exact delta:** the
   published line enumerates activation-pattern cells in floating point with
   no merging, canonicity, or box certification; F-37.1's scientific content
   (K≤3 spanning/non-spanning certificates) was judged untouched by the scan,
   with the library-level novelty scoped to the function-side canonical
   census (equal-affine-law merging, certified box, exact rational arithmetic,
   byte-identity/function-identity invariance — none claimed by any published
   tool).

## 7. Honest scope, limitations, and the E-037-e erratum

**Scope of the confirmed claim.** Additive hinge-product atoms over the net's
own pattern-line library, K ≤ 3, architecture [2,2,2,1], the 30-net pinned-LCG
cohort, box [−4,4]² (README "Scope honesty"; prereg). **Open:** K ≥ 4
spanning (and whether any finite K suffices in this family); the DM
dual-pair crossing-point forms (T-28.6(b)); other architectures; trained
nets. Coverage is exactly 28 of the 30 nets certified (the other two are
representable — that is a complete 30/30 classification at these grades, with
28/30 of it negative).

**Process deviations, disclosed and adjudicated (no escalation).**
1. The certificates' weights/points were never stored, despite the prereg's
   "verbatim record" promise; the record stores only counts. Reproducibility
   was instead established by deterministic regeneration + independent
   verification (audit independence note; §A5).
2. The ladder *trajectory* (which candidate is found) depends on atom column
   order; the atom *set* — hence the theorem — does not (audit trajectory
   note; set-equality verified by signature for every net).
3. The registered executor omitted the prereg's continue-on-cell-wise-failure
   step for rand01/25; the omission was disclosed and repaired in
   `continuation_exp037.py`, every added constraint point being a
   *directly-verified* disagreement, and both nets resolved INCONSISTENT
   (no rescue; caps respected: cont 12/1004 pts and cont 9/690 pts). Stale
   docstring noted (audit §iii).

**Erratum E-037-e (the `_restrict_atom` sign bug) — honest record.** The
exp-037 cell-wise coefficient checker restricted each hinge factor to the
*unsigned* form ℓ instead of the signed factor s·ℓ
(experiments/exp-037-k3full-library-census/run_exp037.py, `_restrict_atom`,
lines 120–133), so every factor with s = −1 on a cell got the wrong polynomial
sign. Runnable counterexample (audit §A2): rand25 cell
σ = (1,−1,1,1,1,−1,1,1,−1,1,−1), vertex p = (1/2, −4); the atom S:−1:(y+7/6)
has direct value 17/6 but restriction-evaluated value −17/6; **92 of the
atoms disagree at this single vertex.** The auditor's own first transcription
inherited the bug; a restrict-vs-direct vertex validation built into the
replay caught it, and the corrected code (with a per-vertex assertion over
every cell) restores 100% agreement.

*What is contaminated (audit §A2/§A4):* only the cell-wise **intermediate**
records — the bad-cell counts (registered 17/34 and 27/35; true counts
**12 and 6**), all 26 recorded "no-rational-falsifier" instances (each flips
to a clean cell under the corrected restriction: exactly 5 and 21; consistency
check 17 = 12 + 5, 27 = 6 + 21), the recorded difference polynomials g
(demonstrably not equal to candidate − f), and the derived prose claims
(F-37.1 consequence 3, the F-37.2 deepening; the README's "8 no-falsifier
cells" for rand25, which its own transcript records as 21). The
NO-RATIONAL-FALSIFIER phenomenon is **retracted as recorded**: zero genuine
instances exist on the audited candidates. What survives from it: the
possibility in principle (a nonzero degree-≤3 polynomial can vanish on a
7-point triangular witness set — kernel dimension 3, hand-verified; audit
§iv), a caution for any future witness-based verifier.

*What is NOT affected (ruled explicitly, audit §A2/A5):* all 28 registered
FINAL verdicts — 25 primaries + rand04 went INCONSISTENT in the pure
direct-evaluation ladder, and rand01/25's verdicts rest on
directly-verified certificates over constraint sets built only from
directly-verified disagreement points; the cell-wise layer never produced a
REPRESENTABLE verdict. The grid-clean/LADDER-CLEAN labels are direct-evaluation
facts. The rand13 sanity PASS is valid (its support has only s = +1 factors,
so the bug cannot fire on it). E-028-d's representability proofs use a
structurally different mechanism (direct evaluation at three witnesses per
cell, no polynomial restriction) and are unaffected. The erratum is filed with
this non-impact trace in knowledge/CRITIC-PROTOCOL.md (~line 4599) and the
README carries a dated correction layer.

**Honest scale.** Two-dimensional inputs, width 2, 30 pinned nets, exact
rational arithmetic, single-CPU runtimes of 3970 s (registered run) + ~1400 s
(continuation) + probe chain (README "Cost"). Nothing here lifts to trained
or high-dimensional networks without new work; the bimodality is a property
of this atom family on this cohort.

## 8. Artifact appendix

- audits/critique-l73-f371-k3-census.md — the λ73 (UNIT 92) adjudication
  record; the authoritative summary. §i certificates; §ii cell-wise method;
  §iii continuation repair; §iv the retracted phenomenon; §v subset claim +
  census closure; §vi bimodality scoping; DATED ADDENDA §A1–A6 (final
  verdicts; the E-037-e sign-bug ruling with counterexample; the 137-vs-136
  structural adjudication; the corrected cell-wise counts 12/6).
- audits/scratch-l73/ — the auditor's independent reimplementation
  (common73.py, smoke73, item2_tests73, certcheck73) and results
  (certcheck-results.json, certcheck-log.txt, corrected-cellwise73.py).
- experiments/exp-037-k3full-library-census/ — README.md (frozen registered
  verdict + dated correction layer); run_exp037.py (executor;
  `_restrict_atom` lines 120–133 = the E-037-e bug); run-output.txt (verbatim
  ladder transcripts, per-net certificates); results-e037.json (per-net
  counts: forms, atoms, points, weights, verification flags);
  continuation_exp037.py; continuation-output.txt; continuation-e037.json
  (rand01/25 records).
- knowledge/frontiers/FC/PREREGISTRATION-FC-P2.md — the frozen
  pre-registration (question, procedure, predictions, gates, scope).
- knowledge/FRONTIERS.md — the F-C section (strand context and the F-37.1
  promotion record with the binding corrections); the H006 Kahlert–Chua
  anchor-read pointer; the F-C NOVELTY-AUDITED note.
- knowledge/map.md (§3) and knowledge/sources.md ([C-12], [C-28], [A-26],
  [S-10]) — prior-work anchors. hypotheses/H006-jump-sheaf-storage.md — the
  first-hand Kahlert–Chua read.
- knowledge/CRITIC-PROTOCOL.md — UNIT 92 remit (lines 4195–4234) and the
  dated adjudication entry (~line 4599, E-037-e filed with non-impact trace).
- Related corpus: experiments/exp-028-hinge-expansions/ (the K≤2 predecessor
  census; rand13's expansion and the 414-family pocket records),
  experiments/exp-037-k3full-library-census/continuation-e037.json (straggler
  records).
