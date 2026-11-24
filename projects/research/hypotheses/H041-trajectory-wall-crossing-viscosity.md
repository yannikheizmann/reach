# H041 — Trajectory wall-crossing density as a training-shaped compute statistic ("computational viscosity") (embryonic; scan-cleared, sign-reframed)

**Status:** EMBRYONIC (registered 2026-11-23; rule-16 scan LANDED —
verdict SCOPED-NOVEL with an ADVERSARIAL WARNING that reframed
the question, below). Family: COMPUTATIONAL GEOMETRY /
dynamics — outside the exact-representation family (the §28
rule 14 mandate; F-G).

## Plain-language question (§30 rule 22)

**"When a network's input moves along a path, how many of its
internal walls does it cross per unit distance — and does
training change that number (up or down)? If crossing walls is
what evaluation must pay, the answer is a compute-relevant
geometric property of the trained network."** Goal property:
COMPUTE (the O(walls-crossed) incremental evaluation model) +
INTERPRETABILITY (a training-shaped geometric statistic).
Scale: toy probe (frozen families + exp-024 cohort), real-net
leg the aspiration.

## Central insight and the honest reframe

The amortized-evaluation mechanism: for a stream of correlated
inputs, walk the arrangement from the previous input's region —
incremental cost O(walls crossed), instead of a full forward
pass. The wall-crossing density along input trajectories is
therefore the cost constant of that model — call it
**computational viscosity**. The probe measures its SIGN and
MAGNITUDE, trained vs random-parameter nets of the same
architecture, exactly, along declared trajectory families.

**REFRAME FROM THE SCAN (binding): the original guess ("trained
⇒ lower viscosity") must be treated as LIKELY FALSIFIED in at
least some regimes** — Gamba et al. report trained nets have
HIGHER region density along data-anchored paths (the opposite
sign), and Cohan et al. report density INCREASING along
trajectories through training. The probe is a
sign-DETECTION measurement at our exact toy scale, never a
direction-seeking confirmation; either sign is a result (higher
trained viscosity = the walking model's cost constant is
training-worsened — a boundary datum for the compute claim).

## Prior work and the exact novelty gap (scan, first-hand 2026-11-23)

1. **Cohan, Kim, Rolnick, van de Panne, arXiv:2210.13611
   (NeurIPS 2022)** — EXACT counting of region transitions and
   normalized density (walls per neuron per unit displacement)
   along RL policy trajectories through training. DELTA: our
   exact statistic, but RL-only, never framed as inference
   compute cost, no trained-vs-random same-architecture
   baseline.
2. **Sotoudeh & Thakur, EXACTLINE, arXiv:1908.06214 (NeurIPS
   2019)** — exact line partitioning + density of linear
   partitions; adversarially-trained nets have up to 5× fewer
   partitions along segments. DELTA: the density statistic +
   training dependence along segments, but as an
   expressivity/adversarial tool — no streaming amortization
   mechanism, no random-parameter baseline.
3. **Gamba et al., arXiv:2202.11749** — exact region density
   along data-anchored closed paths, trained vs init; density
   HIGHER for trained nets near data. DELTA: our comparison but
   opposite-sign finding = the direct adversarial neighbor; we
   measure at exact toy scale with random-parameter
   (not init) controls and tie density to the walking cost
   model.
4. **Joyce & Verschelde, arXiv:2509.15441 (CASC 2025) +
   Neural Caching (IoTW 2025)** — caching each region's affine
   map; the previous region is checked first for consecutive
   inputs. DELTA: anticipates the amortization MECHANISM as
   memoization, but no O(walls-crossed) incremental bound, no
   density statistic, no trained-vs-random question.
5. **Hanin & Rolnick, arXiv:1901.09021 (ICLR 2019)** —
   random-parameter theory: expected regions along any curve ∝
   #neurons × length. DELTA: our random-net baseline theory,
   framed as expressivity — no amortization claim, no
   trajectory-family × training matrix.

**Verdict: SCOPED-NOVEL** — both halves exist in print; the
residue is their synthesis: the explicit O(walls-crossed)
incremental cost model + the head-to-head trained-vs-random
viscosity comparison. Thin residue: the probe earns its place
as a compute-relevant boundary datum, not a strand-bearer,
unless the toy-scale sign measurement lands on a sharp
training-shaped law (e.g. a bimodal split like the depth
landscape's).

## Cheapest informative test (probe design)

On the exp-024 trained cohort + frozen families vs
random-parameter controls (same architectures), exactly
(ℚ): for declared trajectory families (random-walk steps;
line segments between random box points; segments between
cohort "data" points), count walls crossed per unit
displacement. Output: the viscosity matrix
{trained, random} × {trajectory family} with signs and
magnitudes. Minutes-class.

## Support / weaken / refute

Support = a clean, replicable sign/magnitude difference tied
to training (either direction, honestly reported against the
Gamba/Cohan priors). Weaken = toy-scale noise swamping the
difference (then the probe parks at toy scale; the real-net
leg is corpus-gated). Refute the COST MODEL (independent of
the sign): if walking never beats the forward pass even on
 maximally-correlated streams at toy scale, the O(walls-crossed)
model's constant factors are wrong — a boundary-law datum of
the same kind as exp-024's.

## Broader consequences

If a training-shaped viscosity law exists, it links training
dynamics to exact compute structure (the H008 programme's
compute-side sibling) and prices the walking-evaluation
representation. Either way the measurement feeds the
compute-axis boundary theory: WHEN is exact region-local
evaluation cheaper than the matmul — the same
when-is-exactness-cheap question F-A already owns, now on the
query-stream axis.
