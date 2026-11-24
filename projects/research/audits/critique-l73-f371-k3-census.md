# UNIT 92 — λ73 second-hand audit: F-37.1 (exp-037, full-library K=3 spanning census)

Auditor: λ73 (independent second hand, GLM-5.3-long-context, compute-first).
Date: 2026-11-20. Repo: /Users/yannikheizmann/github/research.
Remit: knowledge/CRITIC-PROTOCOL.md UNIT 92 (lines 4195–4234). Binding
rules 1–8 read and followed (rule 7 in particular: no manufactured issues;
rule 2: FLAW only with runnable counterexample or precise proof).

All scratch code: `audits/scratch-l73/` (common73.py = independent
reimplementation of the frozen machinery — LCG net, net_eval, library
forms, dedup, K≤3 atom family, exact RREF, grid, cell machinery; smoke73,
item2_tests73, certcheck73). All arithmetic exact `Fraction`.

**Independence note.** The 28 certificates' raw weights λ and constraint
points are NOT stored in the repo (results-e037.json / run-output.txt /
continuation-e037.json record only counts). The prereg's adjudication
section promises "Verbatim record (weights, points)" — this was not
delivered (process deviation, see §1). Consequently "re-verify the stored
weights" could only be performed as *deterministic regeneration* + *direct
verification with independently written evaluators*. This is what was done,
and it is the stronger check anyway.

**Trajectory note (discovered, recorded).** A first fully-independent
replay using my own atom ordering reproduced INCONSISTENT verdicts but a
different ladder trajectory (rand02 iter-1: same rank 77, ladder fails 18
vs registered 24). Cause: RREF pins free variables to 0, so the particular
candidate depends on atom COLUMN ORDER; different order → different
candidate → different held-out failures. The atom SET (and hence the
theorem) is order-independent — set-equality against the frozen family was
verified by signature for every net (see §1). To also cross-check the
registered counts, the final replay adopts the frozen atom order for the
solve while all evaluation/verification arithmetic remains mine.

---

## (i) Restriction argument + re-verification of all 28 certificates

**Re-derivation (first principles).** Fix a net f and its deduped library
forms; let A = the K≤3 atom family (1, x₁, x₂, ± singles, ± pairs on
distinct lines, ± triples over all library forms). A certificate is a
finitely supported rational measure μ = Σᵢ λᵢ δ_{pᵢ} on sample points
pᵢ ∈ [−4,4]² with

  Σᵢ λᵢ a(pᵢ) = 0 for every atom a ∈ A,  and  Σᵢ λᵢ f(pᵢ) = 1.

Claim: f ∉ span(A) as functions on ANY domain D ⊇ {pᵢ}. Proof: if
f = Σ_k c_k a_k on D, then evaluating at the pᵢ and taking the μ-weighted
sum, 1 = Σᵢ λᵢ f(pᵢ) = Σ_k c_k Σᵢ λᵢ a_k(pᵢ) = 0 — contradiction. The
restriction direction is exactly what makes sampled non-membership
conclusive for global non-membership. ∎

Two premises must hold: (a) the atom evaluations a(pᵢ) and the f(pᵢ) fed
to the certificate are the TRUE values — i.e. net_eval computes the net
exactly, and the atom set is the registered family; (b) the certificate
weights satisfy the two identities. Both were verified independently:

- **(a) Machinery cross-checks** (certcheck73.setup_net, every net):
  LCG parameters re-derived from the spec match fc1.random_net bit-for-bit
  (b1, W2, b2, outw); my net_eval (hand-written forward pass, ReLU(z)=z if
  z>0 else 0) equals reps.net_eval on all 289 base-grid points per net
  (eval_diffs = 0 everywhere); my library/dedup produces the identical
  raw form list and deduped forms; the K≤3 atom SET equals the frozen
  build_atoms3 set (signature comparison, all kinds, all 28 nets); my
  atom evaluator reproduces the frozen atom_value3 on **every atom at
  every one of the 289 base points** (atomval_diffs = 0 everywhere;
  that is 289×1163 or 289×1565 exact comparisons per net).
- **(b) Certificate verification** (certcheck73.ladder_net / continuation):
  the registered ladder procedure (base 1/2 grid 289 pts; held-out
  ladders 1/4, 1/8, 1/16; first-failing-ladder points added; caps 24
  iterations / 3000 points) was replayed from scratch with my RREF; on
  INCONSISTENT, the dual system [Mᵀ; yᵀ]λ = [0;1] was solved with my RREF
  and the certificate verified by DIRECT evaluation with my evaluators:
  every atom annihilated (cert_bad_atoms = 0), Σλᵢf(pᵢ) = 1 exactly.

**Results table** (from certcheck-results.json; "reg" = registered
results-e037.json / continuation-e037.json):

| net | verdict (replay) | pts | weights | bad atoms | bad K≤2 | ∫f dμ | match vs reg | eval/atom diffs |
|----|----|----|----|----|----|----|----|----|
| 02 | INCONSISTENT | 443 | 55 | 0 | 0 | 1 | ✓ (443/55) | 0 / 0 |
| 03 | INCONSISTENT | 440 | 84 | 0 | 0 | 1 | ✓ (440/84) | 0 / 0 |
| 05 | INCONSISTENT | 335 | 94 | 0 | 0 | 1 | ✓ (335/94) | 0 / 0 |
| 06 | INCONSISTENT | 427 | 86 | 0 | 0 | 1 | ✓ (427/86) | 0 / 0 |
| 15 | INCONSISTENT | 345 | 87 | 0 | 0 | 1 | ✓ (345/87) | 0 / 0 |
| 22 | INCONSISTENT | 390 | 85 | 0 | 0 | 1 | ✓ (390/85) | 0 / 0 |
| 23 | INCONSISTENT | 431 | 76 | 0 | 0 | 1 | ✓ (431/76) | 0 / 0 |
| 27 | INCONSISTENT | 388 | 57 | 0 | 0 | 1 | ✓ (388/57) | 0 / 0 |
| 30 | INCONSISTENT | 385 | 60 | 0 | 0 | 1 | ✓ (385/60) | 0 / 0 |
| 07 | INCONSISTENT | 399 | 100 | 0 | 0 | 1 | ✓ (399/100) | 0 / 0 |
| 08 | INCONSISTENT | 357 | 80 | 0 | 0 | 1 | ✓ (357/80) | 0 / 0 |
| 09 | INCONSISTENT | 355 | 47 | 0 | 0 | 1 | ✓ (355/47) | 0 / 0 |
| 10 | INCONSISTENT | 414 | 119 | 0 | 0 | 1 | ✓ (414/119) | 0 / 0 |
| 11 | INCONSISTENT | 374 | 103 | 0 | 0 | 1 | ✓ (374/103) | 0 / 0 |
| 12 | INCONSISTENT | 439 | 83 | 0 | 0 | 1 | ✓ (439/83) | 0 / 0 |
| 14 | INCONSISTENT | 316 | 99 | 0 | 0 | 1 | ✓ (316/99) | 0 / 0 |
| 16 | INCONSISTENT | 367 | 69 | 0 | 0 | 1 | ✓ (367/69) | 0 / 0 |
| 17 | INCONSISTENT | 318 | 48 | 0 | 0 | 1 | ✓ (318/48) | 0 / 0 |
| 18 | INCONSISTENT | 411 | 100 | 0 | 0 | 1 | ✓ (411/100) | 0 / 0 |
| 19 | INCONSISTENT | 289 | 48 | 0 | 0 | 1 | ✓ (289/48) | 0 / 0 |
| 20 | INCONSISTENT | 425 | 79 | 0 | 0 | 1 | ✓ (425/79) | 0 / 0 |
| 21 | INCONSISTENT | 342 | 84 | 0 | 0 | 1 | ✓ (342/84) | 0 / 0 |
| 24 | INCONSISTENT | 289 | 72 | 0 | 0 | 1 | ✓ (289/72) | 0 / 0 |
| 26 | INCONSISTENT | 364 | 53 | 0 | 0 | 1 | ✓ (364/53) | 0 / 0 |
| 29 | INCONSISTENT | 382 | 70 | 0 | 0 | 1 | ✓ (382/70) | 0 / 0 |
| 04 (secondary) | INCONSISTENT | 626 | 126 | 0 | 0 | 1 | ✓ (626/126) | 0 / 0 |
| 01 (continuation) | INCONSISTENT | 1004 | 137 | 0 | 0 | 1 | weights 137 vs reg 136 — adjudicated in the addendum | see addendum |
| 25 (continuation) | INCONSISTENT | 689 | 130 | 0 | 0 | 1 | pts 689 vs reg 690 — adjudicated in the addendum | see addendum |

(Complete per-net records incl. iters/ranks in
audits/scratch-l73/certcheck-results.json; logs in
certcheck-log.txt. The 26 ladder nets reproduce the registered
record exactly — same trajectories, same ranks, same certificate
weights. The two continuation replays are adjudicated below.)

**Provenance/process findings (not mathematical):**
1. The certificates' weights and points are not stored anywhere — only
   counts. The prereg promised a verbatim record. The theorems remain
   reproducible (this audit), but the record as delivered does not meet
   the registered adjudication requirement verbatim. → flagged in the
   verdict as a process deviation (QUESTION-level, not a mathematical
   flaw).
2. The atom counts check: n forms = 11 → 3 + 2·11 + 4·C(11,2) + 8·C(11,3)
   = 1565; n = 10 → 1163 — matches the registered atom counts, confirming
   the registered atom family is exactly the one audited.

**Verdict (i):** VERIFIED — see the DATED ADDENDA (§A1) for the
completed table and the two continuation adjudications; all 28
certificates regenerated and independently verified (0 bad atoms,
0 bad K≤2 atoms, ∫f dμ = 1 each); the restriction argument is sound and
re-derived above. Process notes stand: (1) certificate weights/points
are not stored (prereg promised verbatim) — regenerated instead;
(2) the ladder trajectory is atom-order-dependent (theorem is not).

---

## (ii) Adversarial examination of the cell-wise coefficient method

The method (run_exp037.cellwise_verify): enumerate sign patterns σ of the
library lines; keep full-dim closed cells; on each cell every hinge has
fixed sign, so the candidate expansion restricts to an exact bivariate
polynomial (degree ≤ 3, 10 monomials); f is reconstructed as the affine
function through 3 non-collinear rational cell vertices (net_eval at the
vertices); coefficient equality per cell is the proof.

**Soundness re-derivation.**
1. *f is affine on each closed cell.* On the open cell all library forms
   are nonzero with fixed signs; in particular the L1 forms have fixed
   signs ⇒ the layer-1 active set S* is fixed; the layer-2 unit-j
   preactivation is then the L2:j:S* form (a library line) with fixed sign
   ⇒ h2 is affine on the open cell; f = outw·h2 is affine there; f is
   continuous ⇒ affine on the closed cell. (The L1 and all L2 subset-sum
   forms are in the library by construction — verified: my independent
   library_forms reproduces the frozen one for every net.)
2. *The atom restrictions are exact on the closed cell.* For a factor
   (s·ℓ)₊: if s·σ(ℓ) = −1 the factor is ≡ 0 on the cell; if +1 the factor
   equals s·ℓ pointwise on the closed cell (at boundary points s·ℓ = 0
   and (·)₊ = 0 there too). So `_restrict_atom` returning None (≡0) or
   the signed product is exactly right, INCLUDING vertices on kink lines.
3. *Coverage.* The closed full-dim cells cover the box: every point p
   (including points on lines and arrangement vertices) lies in the
   closure of a full-dim cell. Verified computationally (probes: random
   interior points, points ON library lines, arrangement vertices; 0
   uncovered in 1097 probes across nets 01/02/13/25). The full-dim test
   (3 non-collinear vertices / frozen dim2d==2) is exact for these
   bounded systems: a bounded polytope has 3 non-collinear vertices iff
   2-dimensional (no constraint is tight at all vertices of a full-dim
   polytope — convexity), and my cell count matches the frozen count
   (34 for rand01; 35 for rand13 and rand25).
4. *The 3-vertex affine reconstruction.* f affine on the closed cell ⇒
   any 3 non-collinear points of the cell determine it; vertices are
   rational; net_eval at them is exact. The chosen triple is
   non-collinear by construction.
5. *The coefficient comparison is complete.* A degree ≤ 3 polynomial
   equals an affine function on a 2-dim cell iff the 10 coefficients
   match (cells have nonempty interior); the code compares all 10
   (3 affine + all degree ≥ 2 required zero). Degree bookkeeping in
   `_restrict_atom` never truncates: triple products of affine forms have
   total degree exactly ≤ 3.

**Adversarial tests (item2_tests73.py):**
- *Sanity (true representation must PASS):* rand13's known-good K≤2
  expansion (from exp-028 results.json: −4/9·1 − 22/9·(x₂+5/6)₊ −
  2/3·(x₁+1)₊) embedded in the FULL K=3 atom list: my cell-wise check →
  **35 cells, 0 bad** (matches the executor's sanity claim), 0 fails on
  the full 1/16 grid, and 0 fails at 52 random rational points probed
  strictly INSIDE cells (beyond vertices — guards against a
  vertex-only coincidence).
- *The false-positive trap (witness sampling is NOT a verifier):*
  hand-built instance: box [0,4]², library lines x=0, y=0, f ≡ 0,
  candidate = (x)₊(y)₊ (a legal pair atom). The cell {x≥0,y≥0} restricts
  to xy — the coefficient check FAILS the cell (correct), while 5 of the
  9 natural witnesses (vertices (0,0),(4,0),(0,4), edge midpoints (0,2),
  (2,0)) MISS the difference. Concrete demonstration that
  grid/witness-point agreement cannot certify representability and that
  the coefficient comparison catches what they miss.
- *restrict_atom validated functionally:* in the continuation replay,
  for every processed cell the polynomial restriction was evaluated at
  every cell vertex and compared with DIRECT evaluation of the candidate
  (restrict_agree counters; see §iii table) — 0 disagreements.
- *False-negative hunt:* a false negative would require
  poly_of_expansion ≠ f's affine on a cell while the expansion truly
  equals f there — impossible given 1–5 above (both sides computed
  exactly); the rand13 sanity (true expansion → 0 bad cells) tests the
  implementation against exactly this. No false-negative mechanism found.
- *Vertices ON kink lines:* handled correctly by the closed-cell sign
  semantics (point 2); exercised both by rand13's sanity (cells with
  boundary vertices) and by the coverage probes at on-line points and
  arrangement vertices (0 uncovered).

**Verdict (ii):** VERIFIED at the mathematical level (method sound and
complete; sanity reproduced; false-positive resistance demonstrated) —
**BUT SUPERSEDED**: after the replay completed, my restrict-vs-direct
vertex validation exposed a SIGN BUG in the implemented polynomial
restriction (frozen run_exp037._restrict_atom, and my faithful first
transcription). Final ruling: **FLAW (implementation)** — see DATED
ADDENDA §A2. The method as mathematics stands; the exp-037
implementation of it does not. No registered FINAL verdict is affected
(addendum §A5 traces this in full).

---

## (iii) The dated continuation-layer repair

**The facts.** The registered protocol (PREREGISTRATION-FC-P2.md):
LADDER-CLEAN → cell-wise; **FAIL → continue the ladder**; cap → UNRESOLVED.
The registered executor (run_exp037.py) omitted the continuation on
cell-wise failure — rand01/25 stopped at LADDER-CLEAN with 17/27 bad
cells. The deviation was disclosed at adjudication (README, dated) and
repaired in continuation_exp037.py.

**Is the repair protocol-faithful?** The repair continues the ladder
with falsifiers generated by the cell-wise analysis (bad-cell vertex
midpoints/centroids — rational, in the closed cell) instead of finer
grid points. Three observations:
1. Every added point is verified BY DIRECT EVALUATION to be a genuine
   disagreement point (expand ≠ net_eval) before it is added — so the
   growing constraint set only ever accumulates true violations. This
   is stronger, not weaker, than grid-ladder continuation (the
   registered record itself proves grids can pass false candidates:
   the 1/16 grid passed both).
2. The certificates produced on such sets are self-verifying theorems
   (§i): ANY point set works; the certificate's meaning does not depend
   on how the points were found.
3. The letter-level deviation (cell-witness falsifiers instead of grid
   falsifiers as the "ladder") is disclosed verbatim in the README, and
   it could only have mattered if it had produced a rescue
   (REPRESENTABLE outcome) — it did not: both nets resolved INCONSISTENT
   with verified certificates, strengthening the primary direction.

**Caps:** 24 continuations / 3000 points respected (rand01 resolved at
cont 12/1004 pts; rand25 at cont 9/690 pts — under both caps). One
documentation nit: continuation_exp037's docstring says the constraint
set is "seeded with the registered run's final 967/586+ pts", but the
code replays from the base 289-point grid; the replay reproduces the
registered trajectory deterministically (967/653 pts reached en route),
so this is a stale docstring, not a behavioral deviation.

**Independent replay** (certcheck73.continuation, my machinery):

| net | replay verdict | pts | cert weights | all atoms | ∫f dμ | registered |
|----|----|----|----|----|----|----|
| rand01 | INCONSISTENT (cont 12, rank 145) | 1004 | **137** | annihilated (0/1163 bad) | 1 | INCONSISTENT, 1004 pts, 136 w |
| rand25 | INCONSISTENT (cont 9, rank 143) | 689 | 130 | annihilated (0/1565 bad) | 1 | INCONSISTENT, 690 pts, 130 w |

Ladder trajectories identical through the grid-clean iterate
(rand01: 289→313→322→357→421→453→488→778→823→849→967, 0 fails at
1/16; rand25: 289→302→335→397→586→653, 0 fails at 1/16); the 1-point /
1-weight divergences are adjudicated in the DATED ADDENDA (§A3):
structural witness-convention variation, same conclusion. The
137-weight certificate is verified (∫f dμ = 1, every atom
annihilated) — a valid theorem.

**Verdict (iii):** VERIFIED (see addendum §A3 for the final ruling)
— both nets resolved INCONSISTENT with directly-verified certificates;
no rescue; caps respected; the repair is protocol-faithful in
substance; the intermediate cell-wise records are contaminated by the
sign bug (addendum §A2) but no final verdict depends on them.

---

## (iv) The no-rational-falsifier phenomenon

**Hand construction (before looking at the run's instances).** Take a
triangular arrangement cell with rational vertices (0,0), (4,0), (0,4)
(box edges + one library line x+y=4). Its natural witness set (3
vertices + 3 edge midpoints + centroid) is 7 points:
(0,0), (4,0), (0,4), (2,0), (0,2), (2,2), (4/3, 4/3). Exact linear
algebra over the 10 monomials of degree ≤ 3: the evaluation matrix has
rank 7, so the space of cubics vanishing on ALL 7 witnesses has
dimension 3. Three explicit nonzero members (output):

  g₁ = 4y − 3y² + y³/2 − 2xy + xy²
  g₂ = 4y − 3y² + y³/2 − 2xy + x²y
  g₃ = −8y + 6y² − y³ + 8x − 6x² + x³

each verified to vanish on all 7 witnesses while being nonzero
polynomials. So a genuine nonzero degree-3 difference polynomial CAN
vanish on the complete natural witness set of a cell: the phenomenon is
EXPECTED mathematics (a witness set of size ≤ 10 can never certify
vanishing of a cubic — 10 monomial coefficients), not a witness-set
computation bug. Triangular cells are common (rand01's cell histogram:
14 of 34 cells are triangles), so 7-point witness sets abound.

**Run instances.** My continuation replay captured every no-falsifier
bad cell with its witness set and difference polynomial g (nonzero,
degree ≤ 3); each captured instance is re-verified: g ≠ 0 and
g(w) = 0 for every recorded witness. Sizes and counts:

| source | rand01 no-fals cells | rand25 no-fals cells | total |
|----|----|----|----|
| README (F-37.1 consequence 3) | 5 | 8 | 13 |
| verbatim continuation-output.txt NOTE lines | 5 | 21 | 26 |
| my replay (same restriction semantics) | 5 | 21 | 26 |

**Count discrepancy found (factual, minor):** the verbatim
continuation-output.txt contains **26** "no rational falsifier" NOTE
lines — 5 for rand01, **21 for rand25** — while the README records
"8 no-falsifier cells" for rand25 (hence 13 total, the number repeated
in the UNIT 92 remit). The transcript contradicts the README: 5 + 21 =
26, not 13. The README UNDERSTATES the phenomenon (conservative
direction; no theorem is affected), but the recorded count is wrong
against the executor's own verbatim output.

**SUPERSEDED by the DATED ADDENDA (§A2/§A4):** after the replay
completed, my restrict-vs-direct vertex validation exposed a sign bug
in the per-cell polynomial restriction (frozen run_exp037 and my
first transcription alike). Under the CORRECTED restriction the
phenomenon DISAPPEARS ENTIRELY: every one of the 26 instances flips to
a clean cell (rand01: 5/5; rand25: 21/21), the true bad-cell counts
are 12 and 6, and **zero genuine no-falsifier cells exist**. The
recorded g polynomials are artifacts (they demonstrably do not equal
expand − f: they fail to vanish at witnesses where expand == f by
construction). The hand construction above remains valid as a
possibility-in-principle only.

**Verdict (iv):** FLAW (as recorded) — superseding ruling in addendum
§A4: all 26 recorded instances are artifacts of the restriction sign
bug; the witness-set computation itself is correct; no genuine
instance exists on the audited candidates; the phenomenon remains a
hand-verified mathematical possibility in general.

---

## (v) The straggler-resolution implication (subset claim, census closure)

**Subset claim.** The K≤2 atom family used in exp-028's unresolved
adjudication (e028c_classify.py line 90: `atoms =
fc1.build_atoms(forms_all)`, the FULL-library K≤2 family) is exactly the
K≤2 part of exp-037's atom family: run_exp037.build_atoms3 forms
`fc1.build_atoms(forms_all) + triples`, over the same
`dedup_forms(library_forms(net))` (verified identical per net, §i). So
span(K≤2) ⊆ span(K≤3), and a K≤3 certificate (which annihilates ALL
K≤3 atoms and has ∫f dμ = 1) certifies f ∉ span(K≤2) a fortiori — and
a fortiori f ∉ span of any pruned sub-family.

**Computational confirmation.** Every one of my regenerated certificates
was additionally checked for annihilation restricted to the K≤2 atoms:
cert_bad_k2 = 0 for all 28 (see §i table) — the certificates directly
annihilate the K≤2 subsets, not just the full families.

**Census closure.** exp-028 §2: randoms 30 = 2 representable (rand13,
rand28) + 25 certified non-representable + 3 UNRESOLVED (rand01/04/25).
The three stragglers now carry verified K≤3 certificates
(rand01: 136 weights; rand04: 126; rand25: 130 — all reproduced in §i),
which by the subset argument resolve their K≤2 statuses
non-representable. Closure: 28/30 non-representable + 2/30
representable = 30. Arithmetic and logic check out.

**Verdict (v):** VERIFIED — the subset claim is structurally true and was
additionally confirmed by direct K≤2-restricted annihilation in all 28
regenerated certificates; the exp-028 census closes at 28/30 exactly as
claimed.

---

## (vi) The bimodal depth-landscape claim — scoping

The claim: no cohort net has expansion depth exactly 3; the landscape is
bimodal (K≤2-representable degeneracy pocket vs K>3), and the classical
max-side "arity n+1" analogy fails on the additive side at every grade
tested (K=2, 3-wall, 3-full).

- Precision: "depth exactly 3" = representable at K≤3 but not at K≤2.
  The certificates refute representability at K≤3 for the 28 nets;
  rand13/28 are representable at K≤2 (hence at K≤3 — the span only
  grows). So within THIS atom family no net has depth exactly 3. The
  claim is exactly what the theorems give — no overreach.
- Scoping in the sources is honest and consistent (README "Scope
  honesty"; prereg "Registered predictions"; STATE.md line ~59): the
  claim covers additive hinge-product atoms over the pattern-line
  library, K ≤ 3, [2,2,2,1], the 30-net LCG cohort, box [−4,4]²;
  K ≥ 4 and the DM dual-pair crossing-point forms (T-28.6(b)) are
  explicitly OPEN; other architectures and trained nets are NOT claimed.
  The "arity n+1 analogy fails" sentence is scoped by "at every grade
  tested so far" — commentary, correctly hedged.
- One pedantic note (QUESTION-level, no action needed): for the 28
  certified nets, "K>3" should strictly read "not ≤ 3" — the existence
  of ANY finite-depth representation within this atom family at K ≥ 4
  is open (and the FC-P3 obstruction-geometry diagnosis suggests it may
  fail for structural reasons). The README's "K>3 (the 28 certified
  nets)" elides this; the bimodality claim itself ("either ≤2 or >3")
  is unaffected because "depth > 3" is exactly "not representable at
  K ≤ 3" when depth is defined as the minimal representable grade —
  and if no such grade exists the net still is not depth-3.

**Verdict (vi):** VERIFIED — the claim is correctly scoped to the
registered atom family and cohort; K≥4/DM-forms openness is recorded in
all three sources; one pedantic wording note recorded above.

---

## Summary of verdicts

Authoritative verdicts are in the DATED ADDENDA (final table, §A6).
Frozen-layer summary at body-write time, superseded where noted:

- (i) certificates + restriction argument: VERIFIED (addendum §A1)
- (ii) cell-wise coefficient method: **FLAW (implementation sign bug)**;
  method-as-mathematics sound (addendum §A2)
- (iii) continuation repair: VERIFIED as to outcome; intermediate
  cell-wise records contaminated (addenda §A2/§A3)
- (iv) no-rational-falsifier phenomenon: **FLAW as recorded** — all 26
  instances are sign-bug artifacts; 0 genuine instances; possibility
  in principle stands by hand construction (addendum §A4)
- (v) subset claim + census closure 28/30: VERIFIED
- (vi) bimodal depth-landscape scoping: VERIFIED

---

# DATED ADDENDA — 2026-11-20, epoch 2 (post-replay; authoritative)

The body above is the frozen layer, written while the replay was
running and before its validation counters were interpreted. The
addenda below are the final adjudication. Provenance: the original
replay was killed by a server restart at 15:40:05 CET mid-rand04
after 25 nets (partial state preserved as
certcheck-results-partial-before-restart-20261120T1608.json, 25/25
match=True); the restart-recovery driver resume_certcheck73.py
completed the remainder with main()'s logic verbatim. A main-agent ps
audit renice'd my reanalysis process (PID 5234) to 19 per the §28
serial-queue amendment — sanctioned concurrent light work, nothing
killed. All addendum arithmetic is exact Fractions.

## A1. Item (i) — final table and continuation adjudications

The §i results table above is complete: **26/26 ladder nets reproduce
the registered record EXACTLY** (same trajectories, ranks, constraint
points, certificate weights — e.g. rand02: 4 iterations, rank 103 at
443 pts, 55 weights; rand09: 47 weights at 355 pts; rand19: base-grid
refutation, 289 pts, 48 weights). Every certificate passes my
independent direct verification: all 1163/1565 atoms annihilated, ∫f
dμ = 1 exactly, and additionally **all K≤2 atoms annihilated**
(cert_bad_k2 = 0 × 28) — which is the item-(v) subset confirmation.
Per-net machinery cross-checks: eval_diffs = 0 and atomval_diffs = 0
(my net_eval and atom evaluator agree with the frozen ones at all 289
base points × all atoms, per net).

**Straggler closure:** rand04 INCONSISTENT @ 626 pts, 126 weights —
exactly registered. rand01 and rand25 continuation certificates:
see §A3. All three stragglers therefore carry verified K≤3
certificates annihilating their K≤2 subsets → their exp-028 UNRESOLVED
K≤2 statuses resolve NON-REPRESENTABLE; exp-028 closes at 28/30.

## A2. The restriction sign bug (item (ii) final ruling: FLAW, implementation)

**The bug.** In run_exp037.py `_restrict_atom` (lines 120–133), the
per-cell polynomial restriction multiplies by the **unsigned** form:
for each factor (frm, s) it uses the polynomial (a1, a2, c) of `frm`
— but the atom factor is (s·ℓ)₊, and on a cell where s·σ = +1 the
restriction is **s·ℓ**, not ℓ. Every factor with s = −1 on a σ = −1
line is restricted with the wrong sign. My first transcription
(common73.restrict_atom) inherited the bug faithfully — and the
restrict-vs-direct vertex validation I built into the replay caught
it: rand01 cont-11: 105/126 vertex agreements; rand25 cont-6: 55/130.

**Runnable counterexample** (rand25, cell σ =
(1,−1,1,1,1,−1,1,1,−1,1,−1), vertex p = (1/2, −4)):
atom S:−1:(y+7/6): direct value (s·ℓ)₊ = 17/6; restriction-evaluated
value −17/6. **92 of the atoms disagree at this single vertex.** The
corrected restriction (factor s·ℓ) restores 100% agreement — enforced
by assertion over every vertex of every cell in the corrected run
(corrected_cellwise73.py, no assertion fired).

**What is NOT affected (ruled explicitly):**
- **All 28 registered FINAL verdicts.** No net's final verdict ever
  depended on the cell-wise layer: 25 primaries + rand04 went
  INCONSISTENT in the pure direct-evaluation ladder; rand01/25's
  INCONSISTENT verdicts rest on directly-verified certificates
  (dual measures over constraint sets built ONLY from directly-verified
  disagreement points — ladder fails and cell-witness points that were
  re-checked by direct evaluation before being added). The cell-wise
  layer in exp-037 only ever generated falsifiers and labels; it never
  produced a REPRESENTABLE verdict.
- **The grid-clean / LADDER-CLEAN labels** (rand01 cont-11, rand25
  cont-6; registered results-e037.json): these are DIRECT-evaluation
  facts (0 failures on the full 1/16 grid, expand vs net_eval), not
  computed with the restriction. Correction note for the record (per
  honesty): the *cell-wise classifications attached to those labels* —
  "17/27 bad cells", the 5+21 no-falsifier notes, the recorded g
  polynomials — ARE contaminated and are corrected in §A4. The labels
  themselves stand.
- **The rand13 sanity PASS** (35 cells, 0 bad): rand13's expansion
  support is affine + two POSITIVE singles; for s = +1 factors the
  buggy code restricts correctly (s·σ=+1 → ℓ ✓; s·σ=−1 → None ✓), so
  the bug cannot fire on this support. The PASS is valid. (Verified:
  my replay's cellwise over rand13's true expansion: 35 cells, 0 bad.)
- **E-028-d's representability proofs** (408 family + 6 six +
  rand13/28): e028d_cellwise.py uses a structurally different
  mechanism — DIRECT evaluation g(p) == net_eval(p) at 3 rational
  non-collinear witnesses per closed cell, with an asserted support
  precondition (singles/affine only, wall-matched). No polynomial
  restriction exists in that file; the sign bug cannot occur there.

**What IS contaminated:** the exp-037 cell-wise layer's intermediate
records — bad-cell counts, no-falsifier instances, g polynomials —
and every derived prose claim (F-37.1 consequence 3's "13 bad-cell
instances … nonzero polynomial differences vanishing on witnesses",
and the continuation README lines citing 17/35 and 27/35 bad cells).

## A3. rand01 137-vs-136 (and rand25 689-vs-690): STRUCTURAL

Both replays use identical ladder semantics and the frozen atom
order, so trajectories match through grid-clean (967/653 pts, 0 grid
fails). The divergence enters only at the falsifier extraction:
continuation_exp037.cellwise_falsifiers builds witness centroids and
midpoints from the RAW vertex list, which contains **duplicates at
triple points** (27/34 full-dim cells in rand01, 29/35 in rand25 have
duplicate raw vertex entries — the FC-P3 concurrency shows up here);
my cell_vertices dedups. Hence their centroid is duplicate-weighted
(e.g. cell with raw vertices ×{(−11/6,1/6),(−11/6,1/3)×6…}: raw-list
centroid x = −3/8 vs deduped 13/12) and their midpoint list carries
duplicate-midpoint variants. Result: slightly different falsifier
sets (rand25: 16 mine vs 17 theirs at cont 6; rand01: same count 37,
different set), hence different final constraint sets (689 vs 690
pts; both 1004 at rand01 but different points), hence different —
both valid — dual certificates: rand01 137 vs 136 weights, rand25 130
= 130 (coincidence of count). **Ruling: structural independent-
certificate variation (same conclusion, different witness), not an
anomaly; no escalation.** Both certificates verified: every atom
annihilated, ∫f dμ = 1. Note this also means the registered
136-weight certificate and my 137-weight one are two members of the
same separating-measure family — the non-membership theorem is
over-determined.

## A4. The no-rational-falsifier phenomenon: FLAW as recorded (item (iv) final ruling)

Corrected reanalysis (corrected_cellwise73.py, 892 s, restriction
fixed and validated by per-vertex assertion against direct
evaluation):

| candidate | cells | bad (buggy) | bad (correct) | flipped-to-clean | falsifiers | no-fals cells (correct) |
|----|----|----|----|----|----|----|
| rand01 cont-11 @967 | 34 | 17 | **12** | 5 | 37 | **0** |
| rand25 cont-6 @653 | 35 | 27 | **6** | 21 | 16 | **0** |

The flipped-to-clean counts are **exactly** the recorded no-falsifier
instances (5 and 21): every "no-rational-falsifier cell" in the
registered record is a cell that the sign bug spuriously called bad
and that is in fact **clean** (candidate = f on the whole closed
cell). Consistency check: buggy-bad = true-bad + no-fals flips
(17 = 12 + 5; 27 = 6 + 21). The recorded g polynomials are artifacts:
they demonstrably do NOT equal expand − f (they fail to vanish at
witnesses where expand == f holds by construction — verification
output in the session transcript). **Zero genuine no-falsifier cells
exist on either candidate.** The F-37.1 consequence-3 claim ("even
falsifier hunting can miss", with 13/26 recorded instances) is
**false as recorded**. What survives: (a) the hand construction in
the frozen body — a nonzero cubic CAN vanish on a 7-point triangular
witness set (kernel dim 3), so the phenomenon is a possibility in
principle that future witness-based verifiers must respect; (b) the
grid-trap claim in its direct-evaluation form (the 1/16 grid passed
candidates that were provably false — 12/6 genuinely bad cells with
37/16 genuine rational falsifiers, and finally the certificates).

## A5. F-37.1 adjudication (per UNIT 92 remit, CRITIC-PROTOCOL.md lines 4195–4234)

**Core finding: CONFIRMED.** T-28.6(a) is answered negative at the
registered scope: all 28 census nets are machine-certified
non-representable over their full pattern-line libraries at K ≤ 3.
Every certificate was regenerated from scratch and verified by
independent direct evaluation (all atoms annihilated, ∫f dμ = 1,
exact Fractions); 26/26 ladder reproductions match the registered
record exactly; the two continuation certificates differ only in
witness choice (§A3). The restriction argument (sampled
non-membership ⇒ global non-membership over any domain containing the
samples) is re-derived and sound. The straggler closure (K≤3
certificates annihilate K≤2 subsets — structurally true AND verified
per-certificate) and the census closure at 28/30 are confirmed. The
bimodal depth-landscape claim is correctly scoped (K≥4 and the DM
dual-pair forms open).

**Contaminated and to be corrected (does not touch the theorem):**
F-37.1 consequence 3 (the F-37.2 deepening): the "no rational
falsifier" instances (13 per README — itself miscounted against its
own transcript's 26) are sign-bug artifacts; true bad-cell counts
are 12/6 with 0 no-falsifier cells; the README's continuation summary
lines (17/27 bad cells; 5/8 no-falsifier cells) need correction to
12/27→12/6, 5/0→5/0 genuine. The methodology law "the coefficient
comparison is the only complete verifier" remains true as mathematics
— the registered exp-037 implementation of it was buggy; E-028-d's
direct-evaluation cell-wise variant is the sound implementation on
record, and is what the continuation's falsifier extraction
effectively used.

**Process deviations noted (no escalation):** (1) certificate
weights/points were never stored despite the prereg's "verbatim
record" promise — regenerated deterministically instead (this audit
demonstrates reproducibility); (2) continuation_exp037's docstring
claims seeding from the registered final points, but the code replays
from the base grid (stale docstring; the replay reproduces the
registered trajectory); (3) the README's rand25 no-falsifier count
(8) contradicts its own transcript (21).

## A6. Final verdict table (authoritative)

| remit item | final verdict | one-line basis |
|----|----|----|
| (i) restriction argument + 28 certificates | **VERIFIED** | all 28 regenerated + independently verified (0 bad atoms, ∫f=1); 26/26 exact count matches; §A3 adjudicates the two continuations |
| (ii) cell-wise coefficient method | **FLAW (implementation)** | sign bug in _restrict_atom (runnable counterexample: 92 atoms disagree at one vertex); method-as-mathematics sound; no final verdict affected; rand13 sanity + E-028-d unaffected (§A2) |
| (iii) continuation-layer repair | **VERIFIED (outcome) / PARTIAL (intermediates)** | rand01/25 resolved INCONSISTENT via directly-verified certificates — no rescue, protocol-faithful in substance, caps respected; intermediate cell-wise records contaminated (§A2/§A4); 137-vs-136 structural (§A3) |
| (iv) no-rational-falsifier phenomenon | **FLAW (as recorded)** | all 26 recorded instances are sign-bug artifacts (flip-to-clean = 5/21 exactly); 0 genuine instances; hand construction keeps it a live possibility in principle |
| (v) subset claim + census closure | **VERIFIED** | K≤2 ⊂ K≤3 structurally; cert_bad_k2 = 0 × 28; 28/30 closure arithmetically and logically correct |
| (vi) bimodal depth-landscape scoping | **VERIFIED** | claim = exactly what the theorems give; K≥4/DM openness recorded in all three sources |

**Bottom line for the main agent:** promote F-37.1's core theorem
(T-28.6(a) negative, 28/28 certified, stragglers resolved, census
28/30, bimodal landscape) — it is independently verified. File a
correction for F-37.1 consequence 3 / the F-37.2 deepening: delete or
re-derive the no-rational-falsifier instances (sign-bug artifacts),
correct the bad-cell counts (12 and 6), fix the README's rand25
no-falsifier count (21, not 8), and record the _restrict_atom sign
bug (E-037-e) with its non-impact trace.
