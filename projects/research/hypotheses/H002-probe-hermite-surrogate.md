# H002 — Probe-Hermite surrogate: sampled (point, value, gradient) memory with local first-order correction

Status: **embryonic** (exploratory per GOAL.md §18 — not a research result).
Provenance: **user-originated idea** (2026-11-19, stated from the "bumpy
output plane" mental image); literature positioning and formalization below
by the research agent's summarizer, prior-art anchors verified only at
abstract level (websearch 2026-11-19) — anchor-verify before relying on
any claim here (GOAL.md §9/§25).

## Central insight

A ReLU net f is piecewise-affine; a sufficiently dense cloud of probes
(xᵢ, yᵢ = f(xᵢ), gᵢ = ∇f(xᵢ)) defines a Hermite-type scattered interpolant
ŷ(x) = local blend of {yᵢ + gᵢ·(x − xᵢ)}. In the exact refinement limit
(probes dense enough to locate every functional wall), this interpolant
**converges to the exact region structure (REGION, exp-018/M006)**: walls +
side-table + one affine map per region. The hypothesis is therefore not a
rival representation but a *sampling-based, approximate, incrementally
refinable* relaxation of REGION — with two potentially load-bearing
differences:

1. **Runtime-adaptive**: probes can be added online, biased toward the
   query distribution actually observed (distribution-aware; REGION is
   distribution-free and one-shot).
2. **Graceful degradation**: any probe budget yields *some* approximation;
   no wall-extraction pass is required. Storage-per-probe is ~2(d+1)
   numbers vs the model's parameter count.

## The claim family (each needs its own status)

- **P1 (limit identity).** As probe density → wall-resolving, the
  Hermite interpolant converges to REGION restricted to the sampled box.
  *Expected support: constructively true for PWL f on a compact box*
  (affine on each region ⇒ first-order correction is exact inside a
  region). Cheapest test: exact-arithmetic toy (2D, one wall): probe
  cloud + local linear reconstruction, measure where correction fails —
  prediction: fails exactly at wall-straddling (probe, query) pairs.
- **P2 (dimension barrier).** With n probes uniformly drawn in d dims,
  error decays ≈ n^(−1/d) (curse of dimensionality; scattered-data
  approximation theory + Friedman 1988's sparsity argument). Consequence:
  break-even storage vs. the model parameters happens only at low
  *effective* dimension. Cheapest test: literature-first (do not run);
  then a 1–4-d synthetic curve of error vs n for a fixed toy net.
- **P3 (wall-straddle failure mode).** The first-order correction is
  wrong by the wall jump whenever query and reference probe lie in
  different regions; the failure is invisible to distance-based
  confidence (two nearby points across a wall look identical locally).
  This is the *same* obstruction REGION's walls exist to solve.
  Cheapest test: adversarial probe placement across one known wall.
- **P4 (adaptive niche).** If probe placement is driven by the observed
  query distribution (not uniform), storage can beat P2's uniform bound
  on low-intrinsic-dimension data (on-manifold queries). This is the only
  variant that is not plainly prior art. Cheapest test: compare uniform
  vs query-distribution-adaptive probe budgets on a synthetic
  low-intrinsic-dim dataset (e.g., data on a 2-d manifold in 10-d).

## Prior art (anchors to verify firsthand before any novelty claim)

- Hermite/Taylor scattered interpolation: Wang, Q. et al. (MIT, 2010),
  "A high order multivariate approximation scheme for scattered data
  sets" — each data point carries a Taylor series; the local-blend
  machinery is the scheme. **This is the closest known formulation.**
- LUT-NN (arXiv:2302.03213, 2023): trained-network inference replaced by
  nearest-centroid matching + table lookup + correction — the systems
  engineering version. Also learnable LUT quantization (CVPR 2022),
  weightless/lookup-table NNs.
- Classical lines: Shepard inverse-distance weighting; local linear
  regression / LOESS; RBF networks; Gaussian-process regression with
  linear trend; kriging surrogates in optimization.
- Barrier literature: Friedman (SLAC-PUB-4676, 1988) — sampling sparsity
  limits piecewise-polynomial fitting in high d; standard
  curse-of-dimensionality rates for local approximation.

**Novelty assessment as stated: none** — the idea is prior art in both
mathematics and systems. The only candidate for a genuinely open question
is P4 (query-distribution-adaptive probe placement as a *compressed
inference* mechanism, with storage accounting done honestly), and even
that borders active-learning / adaptive-surrogate work.

## Expected failure cases

- P2 at realistic d (≥ 50): hopeless probe counts; do not run.
- Wall-straddle jumps (P3) dominate error at any budget that doesn't
  already resolve walls — at which point the method is re-deriving REGION
  the expensive way.
- Storage accounting trap: probes must store (x, y, g) ≈ 2d+1 numbers;
  nearest-neighbor search structure itself is uncounted overhead
  (GOAL.md §6: do not hide costs outside the reported computation).
- ReLU gradients are exact per-region — free but piecewise; averaging
  gradients across regions produces a *wrong* blended slope (same P3
  mechanism one level up).

## Relation to the active programme

- **E2/REGION (exp-018/021, M006)**: H002's exact limit = REGION; the
  interesting framing is REGION as the *minimal* point of the probe-
  accuracy/storage trade-off curve. M006's #walls lower bound therefore
  also lower-bounds H002's probe count needed for exactness — a transfer
  in the other direction (walls ⇒ probes), worth one paragraph if REGION
  theory gets written up.
- **H001/DADD**: no direct interaction; the fingerprint/terminal story
  concerns exact structure, H002 is approximate by construction.
- **Scale thread (parked trained-net probe)**: H002 is *itself* a cheap
  scale-adjacent experiment — probes are how one would interact with a
  realistic net without extracting its walls. If the scale probe runs
  first, a P4 test on a real trained net is nearly free afterwards.

## Success / refutation criteria (GOAL.md §6/§10 style)

- Support for P4: a regime (stated input dimension, intrinsic dimension,
  probe budget in bytes) where adaptive probes beat (a) uniform probes
  and (b) the stored model, at matched error tolerance, measured on
  held-out queries with the search-structure cost included.
- Refutation of the niche: no such regime at any tested budget up to a
  stated ceiling — record and park.
- Either outcome is a legitimate portfolio result (GOAL.md §13); P1–P3
  are expected to confirm and mainly serve to *position* REGION, not to
  found a new branch.

## DATED UPDATE 2026-11-20: anchors VERIFIED first-hand; the P4
## verdict: PARK (negative result confirmed; surviving content
## absorbed into H003-P3)

Anchors upgraded from abstract-level to first-hand (webfetch/search):

- **Wang–Moin–Iaccarino** (J. Comput. Phys. 229(1), 2010, "A high
  order multivariate approximation scheme for scattered data sets") —
  existence, authorship, venue, and PDF access verified (MIT
  hosting); confirmed as the closest formulation of the local
  Taylor-carrying scattered-data scheme.
- **LUT-NN** (arXiv:2302.03213, MobiCom 2023) — abstract verified
  first-hand: "the first system to empower inference by table
  lookup", with differentiable centroid learning; the systems
  engineering version of H002 exists and is published at top-systems
  venue with exactly H002's (input → nearest centroid → table +
  correction) structure.
- **P4 collision check** (search, first-hand): query-distribution-
  driven sample/probe placement is the established active-learning /
  optimal-experimental-design program (Cohn 1993, neural-network
  exploration via OED, through the 2024 active-learning-surrogate
  reviews and RBF active learning). H002-P4's variant — adapting
  placement to compress a KNOWN net rather than to learn an unknown
  function — is content-addressed caching/memoization in systems
  terms, likewise established.

**P4 verdict: PARK — the record's "novelty assessment: none" is
CONFIRMED after first-hand verification.** Two grounds, either
sufficient: (a) the collision above; (b) the mechanism — P4 inherits
P3's wall-straddle failure at every budget that does not resolve
walls (the record's own expected-failure line), and once walls ARE
resolved, H003-P3's skeleton-first pipeline (extract the skeleton
cheaply — no curse — then read per-cell affine maps locally)
delivers the same object with exactness guarantees where H002-P4
could only deliver a heuristic. P4's surviving content is ABSORBED
into H003-P3's sharpening.

H002's programme value (real, recorded): (i) P3's failure mode IS
the wall obstruction that motivates the skeleton-first design — a
negative result that fed a live probe (H003/FG-P2's prereg cites the
interpolation curse it avoids); (ii) the walls⇒probes transfer note
(M006's #walls lower bound lower-bounds the probe count needed for
exactness) remains available as a one-paragraph bridge if ever
needed. Status: embryonic → **PARKED (negative result; findings
preserved; revival requires a genuinely new angle, e.g., a certified
query-distribution-conditioned bound nobody in the active-learning
literature states).**
