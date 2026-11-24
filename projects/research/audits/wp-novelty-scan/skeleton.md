# WP-N NOVELTY SCAN — skeleton.md (PREREG; committed BEFORE searching)

Lane: audits/wp-novelty-scan/. Trigger: USER-DIRECTIVE-2026-11-22-
broad-pivot.md §2 (novelty scan per variant claim BEFORE the bake-off's
claims register; the field is hot: D2NWG, TiltDiff, RPG, SANE, NNiT,
Text2Weight). Standard: per-claim ≥3 nearest works with EXACT deltas +
verdict (UNCLAIMED / CLAIMED-BY source+delta), following the
pm2-exact-factorization-survey model. All searches claim-phrased, from
the CLAIM not the project. Verification level: websearch/webfetch
(abstracts + full-text excerpts where load-bearing); everything marked
per source. PROVISIONAL until the orchestrator adjudicates.

## The four scan claims, phrased as external questions

**SC-α (slot a): Certified function-level error evaluation.**
Does ANY published work that trains/evaluates weight-space
predictive or generative models (hypernetworks, weight VAEs/
diffusions, "neural network generators", model-editing-from-
generated-weights) score the generator by a CERTIFIED (provable,
interval/bound-based, not sampled) bound on the sup-error of the
INDUCED NETWORK FUNCTION over a box (‖f_θ − f_θ̂‖_∞ on an input
domain box), as opposed to weight-space MSE, downstream task
accuracy, or sampled empirical error? Sub-questions: (i) does
anyone in weight-space learning even REPORT function-level error
in any form (sampled included)? (ii) does anyone use certified
robustness-verification machinery (CROWN/interval/LiP etc.) as an
EVALUATION instrument for generated weights (vs its native use:
verifying a fixed net's safety)? (iii) vocabulary traps to
avoid: "certified" in quantization literature = weights on grid;
"functional" rate-distortion = task-accuracy RD, not sup-error on
a box.
Query plan: "certified error bound generated neural network
weights function space evaluation"; "hypernetwork output verified
error bound sup norm induced network"; "weight generation
evaluation function level not weight MSE"; "interval bound
generated weights verification evaluation"; named-neighbor sweep
(D2NWG, TiltDiff, RPG, SANE, NNiT, Text2Weight) — what error
metric does each actually report?

**SC-β (slot b): Predict + EXACT-residual decomposition.**
Does ANY published work decompose a trained network as
(prediction from a weight-space model) + (EXACTLY-CODED residual
integer/error term), such that predictor-output plus residual is
FUNCTION-IDENTICAL (or bit-identical in weight space) to the
original trained network BY CONSTRUCTION — i.e., lossless
predict+residual coding with the residual coded exactly, vs the
field's lossy prediction + accept-the-error paradigm? Distinguish
from: lossy weight prediction (accept task-accuracy drop);
post-training quantization w/ error feedback per weight (quantized
NN coding — is residual = difference to a PREDICTED value rather
than to a quantization grid anchor?); model deltas/patches (LoRA,
task vectors — deltas between models, not predict-then-exact-
residual of a single model); neural compression of weights
(arithmetic coding of quantized weights WITHOUT a semantic
predictor = the mandatory entropy-coding baseline). Sub-question:
lossless image coding has "predictive coding + residual" as
classics (CALIC, JPEG-LS, PNG) — anyone importing that to NN
weights with a LEARNED predictor AND claiming exactness?
Query plan: "lossless neural network weight compression learned
predictor residual exact"; "predict weights then code residual
error exactly neural network"; "lossless predictive coding neural
network weights"; "weight prediction residual coding exact
reconstruction"; "neural network weights lossless compression
learned model arithmetic coding residual".

**SC-γ (slot c): Gauge-fixed prediction.**
Does ANY published work canonicalize/gauge-fix trained weights
(permutation alignment, scaling normalization, or deeper
function-preserving transformations — the symmetries classified
by Phuong–Lampert ICLR 2020 for non-increasing widths; also
Git-Re-Basin/SAM/REPAIR-style permutation matching is the
nearest known genre) BEFORE fitting a weight predictor /
hypernetwork / weight-space generative model, and CLAIM improved
predictability (lower prediction error, better generation
fidelity) from the canonicalized coordinates? Distinguish from:
permutation alignment for FUSION/averaging (Git-Re-Basin —
alignment for model merging, not for weight PREDICTION);
symmetry-aware weight-space distance metrics; training-time
symmetry breaking (SSW etc.); the loss-landscape modularity
line. Key question: alignment → PREDICTION pipeline, with a
predictability claim, not a merging claim.
Query plan: "permutation symmetry canonicalization before weight
prediction hypernetwork"; "aligned weights easier to predict
neural network weight space generation"; "gauge fixing weight
space generative model symmetry"; "canonical coordinate system
neural network parameters prediction"; "Git Re-Basin predict
weights"; "weight matching improves hypernetwork training".

**SC-δ (theory priors): Description-length / manifold-coding laws.**
Is the theory thread's hoped-for statement already provable-and-
published: rate-distortion / universal-coding laws for data lying
on (or near) a d-dimensional manifold of ambient dimension D —
esp. any statement of the form "if the source lies within radius r
of a d-dim manifold (or d-dim family), then a PREDICTOR (predict
the manifold coordinate + code the residual) beats i.i.d.-
entropy coding by at least X bits", or code-length comparisons of
"fit a low-dim model + code residual" vs "code raw". Anchors to
check: (i) classical rate-distortion for smooth/manifold sources
(bottom-up universal coding; Kolmogorov diameter; Yang–Zhang–
Barron context-tree/quantization; Rey–Grikov?) — the exact
known statements and their form; (ii) the intrinsic-dimension
empirical NN line (Li et al. 2018 ICLR "measuring intrinsic
dimension"; intrinsic dimension of trained nets as d-anchors);
(iii) MDL/warning lines (Blier–Ollivier already cited in this
programme's exp-039 line; Zhang et al.); (iv) manifold-mixture
coding in the NN-compression literature; (v) any 2025–2026
theory paper on "when does prediction beat entropy coding" in a
weight-space or neural context.
Query plan: "rate distortion manifold source coding bound
dimension"; "universal coding smooth manifold lower bound
redundancy"; "coding low dimensional manifold ambient space bits
bound"; "intrinsic dimension neural network compression theory
bound"; "predict plus residual coding versus entropy coding
bound manifold"; "description length weights near manifold
coding theorem".

## Mandatory first-hand citations (checked before verdicts)

1. **arXiv:2611.07233** (Koike-Akino?, Nov 2026) — "Neural
   Compression over Equivalence Classes: Exact Gauges and
   Functional Rate-Distortion" — already the strongest neighbor
   from the P-M2 SC-B scan. MUST re-read with WP-N eyes: does it
   (a) certify function-level error bounds? (b) do predict+
   exact-residual? (c) gauge-fix before PREDICTION (vs before
   compression)? (d) prove any manifold/rate-distortion coding
   law? Fetch abstract + relevant sections.
2. **Phuong–Lampert ICLR 2020** — verify the exact claim scope
   (permutation+scaling = only exact reparameterizations for
   non-increasing widths) as the boundary statement for SC-γ.
3. **The named hot-field neighbors** — verify each EXISTS and what
   it ACTUALLY claims (error metric, losslessness, alignment):
   D2NWG, TiltDiff, RPG, SANE, NNiT, Text2Weight. Any of these
   could quietly occupy a slot (esp. RPG = "Riemannian?
   Residual? Permutation?" — must pin down).

## Verdict vocabulary

Per NOVELTY-SCAN-LOG: UNCLAIMED (no located work does it) /
CLAIMED-BY (source + exact delta of what it does and doesn't do) /
scoped variants of these. For SC-δ: split verdict — what is already
PROVED (with the exact statement form) vs what WP-T could still own.

## Deliverables & commits

1. skeleton.md (this file) — commit FIRST. [done on lane open]
2. survey.md — per-slot ≥3 nearest works, exact deltas, mandatory
   citations first-hand.
3. Scan lines appended to knowledge/frontiers/NOVELTY-SCAN-LOG.md
   (one line per slot, query → sources → verdict format).
4. report.md — per-slot verdicts + theory-thread proved-vs-ownable
   split + commit chain + honest status.
Commit after each milestone; no heavy compute (reading lane only).
