# WP-N working notes (scratch; findings go to survey.md)

## Mandatory citations — first-hand outcomes (2026-11-22)

- arXiv:2611.07233 (Koike-Akino, Nov 2026): read abstract + full HTML.
  - (a) Certified function error: NO. Audits are SAMPLED (strict tier =
    "sampled maximum absolute and relative output errors are both
    exactly zero"); functional RD uses calibration KL/activation
    distortion; Pinsker noted explicitly NOT implying rollout identity.
  - (b) Predict+exact-residual: NO. Gauge search + unchanged physical
    codec; no learned predictor, no residual term.
  - (c) Gauge-fixed prediction: NO. Gauges select a cheaper
    representative for the CODEC, never used to improve a weight
    predictor's fit.
  - (d) Coding laws: NO. Props 1–4 are orbit-safety/monotone-descent/
    finite-termination for their search — no manifold/rate-distortion
    coding theorem.
- Phuong–Lampert ICLR 2020: verified in the P-M2 SC-B lane
  (audits/pm2-exact-factorization-survey) at abstract+theorem level;
  spot-check pending here (scaling+permutation = only exact
  reparameterizations, non-increasing widths).

## Named neighbors — existence + actual claims (2026-11-22)

- D2NWG = Soro et al., arXiv:2402.18153 (ICLR 2025). Latent diffusion
  over generative hyper-representations; task metrics; transfer
  learning. No certified error / residual / gauge-fixing.
- TiltDiff = Chuang et al., ECCV 2026 poster 5942. Performance-TILTED
  latent diffusion (denoising loss weighted by validation accuracy);
  task metrics, robustness-to-masking, diversity. No certified error /
  residual / gauge-fixing.
- RPG = Wang et al. 2025, arXiv:2501.11587 "Recurrent Diffusion for
  Large-Scale Parameter Generation". Complete weights up to 197.8M via
  recurrent diffusion; task metrics.
- SANE = Schürholt et al. 2024, arXiv:2406.09997. Sequential
  autoencoder hyper-representations. IMPORTANT (via DeepWeightFlow
  related-work): SANE applies Git Re-Basin canonicalization as a
  pretraining step for hypernetwork training → SC-γ adjacent!
- NNiT = Kim et al., arXiv:2603.00180 (ICML 2026). Width-agnostic
  diffusion transformers over weight patches; claims GHN w/ CNN
  decoder "structurally aligns" the weight space (implicit alignment
  via architecture, NOT explicit gauge-fixing); permutation symmetries
  named as a complication; task metrics (>85% success on unseen
  topologies).
- Text2Weight/T2W = Tian et al., arXiv:2508.13633 "Bridging Natural
  Language and Neural Network Weight Spaces". Diffusion transformer
  generating task-specific weights conditioned on language; task
  metrics. (Abstract verified via search result; deep fetch pending.)

## SC-γ CRITICAL FINDING (2026-11-22)

DeepWeightFlow = Gupta et al., arXiv:2601.05052 (ICLR 2026), read
first-hand (full HTML): flow matching over trained-weight corpora with
Git Re-Basin (MLP/ResNet) and TransFusion (transformers) canonicalization
BEFORE training the generative model; explicit ablations (their Table 5):
canonicalization helps at LOW flow-model capacity, converges to parity at
high capacity; "canonicalization aids weight generation for very
high-dimensional weights but offers no additional benefit for weights of
modest dimension". Their own related work: canonicalization-as-pretraining
already in SANE; canonicalization "recently found application in weight
space learning" citing SANE/Wang 2024 (P-diff?)/Wang 2025 (RPG).
→ Slot (c) as "untried twist" is CONTRADICTED for permutation gauges +
generative weight models. Surviving deltas to scope: scaling/positivescale
gauges never canonicalized (perm-only in all located works); no
exact-residual pairing; no certified-error units; no theory of WHY
canonical coordinates help (their result is empirical + capacity-dependent).
Also: FLoWN (Saragih et al. 2025b) = permutation-EQUIVARIANT flow matching
(openreview) — the equivariant alternative to gauge-fixing, must cite.

## To do

- SC-α searches (certified function-level error evaluation).
- SC-β searches (lossless predict+residual weight coding).
- SC-δ searches (manifold rate-distortion / coding laws).
- Phuong–Lampert spot-check.
- Text2Weight abstract fetch.
