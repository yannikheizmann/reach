# WP-N NOVELTY SCAN — report.md (PROVISIONAL until orchestrator adjudicates)

Lane: audits/wp-novelty-scan/. Trigger: USER-DIRECTIVE-2026-11-22-
broad-pivot.md §2 — verify the three claimed-UNCLAIMED slots BEFORE
the bake-off's claims register, plus the theory thread's priors.
Inputs: skeleton.md (prereg, 8f8eabb, committed BEFORE any searching),
survey.md (98b5a57), NOTES.md (c2fe520). Scan lines appended to
knowledge/frontiers/NOVELTY-SCAN-LOG.md (36f4266). Verification level
per source marked in survey.md ([F]/[S]/[V]); mandatory citations read
first-hand.

## Per-slot verdicts

**Slot (a) — Certified function-level error evaluation: UNCLAIMED.**
No located work scores weight-space predictive/generative models by a
certified sup-error of the induced network function on a box. The
nearest neighbor, Koike-Akino arXiv:2611.07233 (Nov 2026, read
first-hand), audits weight-modification results in function terms —
but every audit is SAMPLED (strict tier = zero sampled max-abs/rel
output error; calibration KL/activation distortion; explicit "no
universal claim for unseen sequences"). The certified-bound machinery
for weight→output error exists (QEBVerif 2023: certified quantization
error bounds for fixed nets) but has never been pointed at generators.
NWC (arXiv:2510.11234) confirms the field's currency is
accuracy-compression and acknowledges in print "the mismatch between
reconstruction losses and downstream performance" — the gap the WP
instrument fills is named, unfilled. The bake-off's error-standard
axis can claim slot (a) with 2611.07233, QEBVerif, and NWC as the
mandatory ≥3 nearest works.

**Slot (b) — Predict + EXACT-residual decomposition: UNCLAIMED as a
package; the bare pattern is classical elsewhere.** The
lossy-base + exactly-coded-residual = lossless mechanism is
classical in images (Mentzer et al. CVPR 2020: "no matter how bad RC
is … we can always do lossless compression") and generic floats
(fpzip 2006), and lossless weight codecs exist (ZipNN, ECF8,
z4ai/ZipLLM bit-exact cross-checkpoint deltas) — but none inserts a
LEARNED SEMANTIC weight predictor with an exactly-coded residual for
NN weights, claims function-identity by construction, or compares
against the per-layer entropy-coding baseline. All six named
generators (D2NWG, TiltDiff, RPG, SANE, NNiT, Text2Weight — each
verified to exist, each's actual claims pinned) are lossy with
task-metric acceptance; learned weight compression (NWC, residual
VQ-VAE) is lossy. Any WP registration must cite Mentzer 2020 +
fpzip (pattern not novel) and phrase the delta as the weight-space
instantiation + function-identity + entropy-baseline composition.

**Slot (c) — Gauge-fixed prediction: CLAIMED-BY (SANE 2024;
DeepWeightFlow ICLR 2026) for the permutation-gauge core. The
directive's "untried twist" phrasing is CONTRADICTED for permutation
alignment.** DeepWeightFlow (arXiv:2601.05052, read first-hand in
full) applies Git Re-Basin and TransFusion canonicalization BEFORE
training flow-matching weight generators, with ablations (their
Table 5) and the explicit claim that canonicalization "aids the
generation of very high-dimensional weights but offers no additional
benefit for weights of modest dimension"; SANE's own text (PDF
excerpt) claims Git-Re-Basin alignment "simplifies the learning task
and contributes to improved generalization". Canonicalization before
weight-model fitting is established, published practice. The SCOPED
REMAINDER any WP claim must retitle to: (i) the SCALING generator of
the Phuong–Lampert group is canonicalized by no one (all located
alignments are permutation-only); (ii) deeper function-preserving
gauges (the programme's exact-PWL canonical forms; 2611.07233's
low-rank/SwiGLU gauges, there used for compression, never prediction)
are untried as predictability gauges; (iii) no predictability
measurement in certified/byte units, no exact-residual pairing;
(iv) no theory of canonical-coordinate predictability — and
DeepWeightFlow's capacity-dependence result is the honest negative
any such theory must engage. FLoWN (permutation-equivariant flow
matching) is the third strategy in the field's own taxonomy and a
mandatory neighbor.

**Theory thread (SC-δ) — SPLIT verdict: geometric core classical and
the manifold-RD genre hot; the exactness composition ownable.**
ALREADY PROVED: Kolmogorov–Tikhomirov ε-entropy (d-dim covering
numbers ~ (1/ε)^d) — the bare "manifold support ⇒ d-scaled code
length" statement is classical; the genre is ACTIVE (arXiv:2610.39024,
Oct 2026: generative rate-distortion-perception on Riemannian
manifolds, intrinsic-dimension + curvature roles, exact
characterization on homogeneous manifolds); Ryabko's
Hausdorff-dimension source coding (predictability/compressibility of
structured zero-measure sets); Barron/Rissanen (d/2)log n universal
coding. What WP-T could still OWN: a coding theorem whose objects are
gauge-quotiented trained-weight corpora, with a learned predictor +
EXACT integer residual coder, compared against the per-layer
entropy-coding baseline in bytes, coupled to certified function-level
error. That COMPOSITION is unclaimed; each ingredient is classical or
occupied. WP-T must import the geometry as a cited assumption and lead
with the exactness + quotient + baseline + certified-units package —
a headline "beats entropy coding by ≥ X bits" theorem whose novelty
rests on the manifold premise alone would be derivative.

## Mandatory-citation outcomes

1. **arXiv:2611.07233 (Koike-Akino)** — exists, read in full. Verdict
   per slot: (a) sampled function audits only, no certification; (b)
   no predictor, no residual; (c) gauges for codec selection, never
   for prediction; (d) no coding theorem (search-descent propositions
   only). MANDATORY citation for all four WP slots.
2. **Phuong–Lampert ICLR 2020** — verified: permutation + positive
   scaling are the only function-preserving weight transformations
   (non-increasing widths). Boundary statement for slot (c): the
   scaling generator is provably available and provably unused by the
   canonicalization literature.
3. **Named neighbors** — all six verified to exist with claims pinned
   first-hand or via primary-source excerpts (details in survey.md):
   D2NWG (2402.18153, ICLR 2025), TiltDiff (ECCV 2026), RPG
   (2501.11587), SANE (2406.09997), NNiT (2603.00180, ICML 2026),
   Text2Weight/T2W (2508.13633, ACM MM 2025). All lossy,
   task-metric-evaluated; none does (a) or (b); SANE + DeepWeightFlow
   do permutation-canonicalization (c).

## Vocabulary traps recorded for the claims register

"exact quantization" = on-grid weights, not function preservation;
"functional rate-distortion" (2611.07233) = calibration KL/activation
audits, not certified box sup-error; "certified" in hypernetwork
robust-training = input-perturbation robustness, not generation
fidelity; "alignment/canonicalization" in weight-space learning =
permutation alignment only; "residual" in compression literature =
lossy VQ stages, not exact residual coding.

## Commit chain (this lane)

1. 94b094d — liveness note (FIRST ACTION, before any reading).
2. 8f8eabb — skeleton.md (prereg: four claims as questions + query
   plans, committed BEFORE searching).
3. c2fe520 — NOTES.md (mandatory-citation outcomes + SC-γ critical
   finding, committed mid-scan).
4. 98b5a57 — survey.md (per-slot nearest works + exact deltas).
5. 36f4266 — four scan lines appended to
   knowledge/frontiers/NOVELTY-SCAN-LOG.md.

## Honest status

COMPLETE at lane level; PROVISIONAL until the orchestrator
first-hand-adjudicates (per lane protocol). No blockers; no heavy
compute run (reading/search lane only; one process). Not touched:
research-lean, other lanes' directories. Caveats the adjudicator
should weigh: (i) RPG's and TiltDiff's claims were verified at
abstract/primary-excerpt level [S], not full-text (their evaluation
is task-metric in every located excerpt; a full-text pass could
double-check they report no function-level error, but six queries
across the genre make surprise unlikely); (ii) Leconte et al. 2024's
residual VQ-VAE is characterized via NWC's first-hand-read citation of
it [V-chain], not fetched directly; (iii) the SC-δ classical anchors
(Kolmogorov–Tikhomirov, Ryabko, Barron/Rissanen) are standard
literature pinned via search + the Cover survey, not full-text
re-reads — WP-T must do that before stating any theorem. Lane
recommendation: slots (a) and (b) may enter the bake-off claims
register as scoped-UNCLAIMED with the mandatory citations attached;
slot (c) must be RETITLED to the scoped remainder (scaling/deeper
gauges + certified units + theory) before any novelty claim; the
theory thread should be scoped to the exactness composition.
