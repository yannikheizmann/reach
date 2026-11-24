# CE-A follow-up design — pocket-proximity axis (preregistration-grade draft)
**Filed 2026-11-21 (orchestrator first-hand; design only, NO measurement
run — the prediction direction is pinned BEFORE any data is touched, per
the preregistration discipline. Completes the design gate listed in
cea-probe-bitlength-2026-11-21.md; PROVISIONAL embryo material — formal
H01x promotion still requires first-hand §29 spot-checks + landing
sequencing.)**

## The prediction, pinned before measurement

Monotone-interpolation lower bounds (the Pudlák / Filmus–Hrubeš–Lauria
machinery CE-A steals) get their hardness from NEAR-BOUNDARY disjointness
pairs: the two classes almost touch, so any monotone separator must work
hardest exactly there (the clique-vs-coloring pattern). Translation to
our setting:

**PREDICTION (directional, falsifiable): non-representable instances
CLOSEST to the degeneracy pocket carry the HEAVIEST dual certificates
(larger support, larger total bit-length), with the pocket itself
certificate-free (representable ⟹ no refutation exists — already a
banked fact). I.e., certificate weight/bit-profile ANTI-correlates with
pocket distance: as min-stratum residual → 0 (approaching the pocket
from outside), certificate complexity grows.**

**FALSIFIER (fires = success): (a) no correlation between certificate
complexity and pocket proximity at N = 16, or (b) the sign is REVERSED
(certificates SHRINK toward the pocket — refuting the interpolation
reading), or (c) any apparent correlation is fully explained by trivial
size covariates (walls/atoms — partial correlation controlling for
n_atoms must retain the effect; collinearity caveat from the exp-038
analyses applies here too).**

## Proximity measure (parameter-side proxy, cheap and exact)

For each non-collapsed census net (the 16 with banked K≤2 duals), compute
a normalized residual to each NAMED pocket stratum (the λ76-B-adjudicated
classification, FRONTIERS.md F-D demotion record):

- **S3 {outw·b2 = 0}**: r₃ = |outw·b2| / (‖outw‖₁ · ‖b2‖₁) ∈ [0,1] —
  normalized perpendicularity gap of the output weights to the second
  bias vector.
- **S2 {w1prop duplicate-inner-row}**: r₂ = min_{i≠j} ‖ŵᵢ − ŵⱼ‖₂ over
  unit-normalized first-hidden-layer rows — distance to proportional
  (duplicate-generating) rows.
- **S1 {zero-parameter walls}**: r₁ = distance to possessing a
  zero-parameter wall — EXACT normalization deferred to implementation
  (read the stratum definition from the exp-028 classification records;
  do not guess; marked TBD-impl).

Proximity ρ(net) = min(r₁, r₂, r₃). All quantities exact-rational;
seconds-scale for the 16 nets (deterministic regeneration via
fc1.random_net).

## Test protocol (seconds-scale, once measured)

1. Regenerate the 16 nets (deterministic seeds), compute ρ per net.
2. Pair with the BANKED certificate profile (support, median bits,
   total bits — already measured, cea-probe-bitlength-2026-11-21.md;
   NO re-derivation of duals needed).
3. Compute Pearson and Spearman correlations of (support, total_bits)
   vs ρ; then the partial correlation of total_bits vs ρ controlling
   for n_atoms.
4. Report all three falsifier clauses with exact numbers.

## Honest notes

- Parameter-side proximity is a PROXY for functional distance to the
  pocket (the true object); if S1–S3 do not exhaust the pocket's
  boundary structure, ρ measures distance to the KNOWN strata only —
  stated scope, not hidden.
- N = 16 is small; the test is a falsifier hunt, not a power study —
  clause (a) firing at this N is weak evidence of absence, clause (b)
  firing is STRONG evidence against the interpolation reading.
- This design intentionally precedes the measurement; running it is a
  post-landing-window item unless a grind window offers itself (the
  seconds-scale budget qualifies as sanctioned light work).

---

## DATED OUTCOME 2026-11-21 (orchestrator first-hand; the preregistered
test was RUN within the same grind window, seconds-scale, 16 nets,
deterministic regeneration; prediction direction pinned above BEFORE
measurement; raw numbers reproducible from the script inline in the
session log):

**FALSIFIER FIRES ON THE DIRECTIONAL CLAUSE.**

- r(ρ, support) = +0.222; r(ρ, med_bits) = +0.248;
  r(ρ, total_bits) = **+0.263** — the point estimate is WEAKLY
  POSITIVE, i.e. certificates are (if anything) LIGHTER near the
  named strata, the OPPOSITE of the monotone-near-boundary
  prediction.
- Partial correlation controlling for n_atoms: pr(ρ, total_bits) =
  +0.265 (ρ ⟂ n_atoms, r = +0.014; n_atoms itself only r = +0.191
  with total_bits in this cohort) — clause (c) does not rescue the
  prediction; the effect is not hiding behind size covariates.
- At N = 16 none of these are significant either way (clause (a)
  weak-evidence reading also applies), but the DIRECTIONAL
  prediction failed its directional test: no support for
  "hardest at the boundary".

**PROXY-VALIDITY DISCOVERY (load-bearing):** rand07 has r₁ = 0 — a
genuine zero parameter, sitting EXACTLY ON the S1 stratum (ρ = 0) —
yet it is NON-representable with a mid-weight certificate
(37/1029 bits). The three piece-sharing strata (the λ76-B
classification) are mechanisms of maximal-piece-SHARING in the
collapsed universe, NOT coordinates of the K≤2-representability
pocket: on-stratum ⇏ representable. The proximity measure ρ is
looser than the design's stated scope already allowed for, and the
pocket-collapse interpolation prediction is UNTESTABLE by this
proxy in its strong form.

**Consequence for CE-A's promotion case:** the "predictive theory
hook" (pocket-boundary certificate collapse — the content that made
CE-A the worker's highest-content steal) is NOT SUPPORTED at the
only cheap scale available, and the proxy needed to test it better
does not exist yet. What survives: (1) the uniformity-clause result
(bit-complexity measurably non-flat, cea-probe-bitlength file);
(2) descriptive certificate-complexity accounting. What weakens
materially: the interpolation-driven directional content. CE-A
downgrades from "highest-content steal" to "descriptive
measurement candidate with a weakened theory hook" pending either
a real pocket-distance measure or new theory. The adversarial
dead-end already flagged (LP duality trivializes size at fixed
dictionary) now carries more weight.

Per §28 discipline: a falsifier firing on a cheap probe is a
SUCCESS — the prediction died before any infrastructure was built.
Recorded with the same prominence as the supporting datum.
