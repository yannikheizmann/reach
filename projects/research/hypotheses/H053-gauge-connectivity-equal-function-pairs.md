# H053 — Gauge-connectivity of certified equal-function pairs: does the exact gauge group explain functional equality? (embryonic; scan verdict SCOPED-NOVEL)

**Status:** EMBRYONIC (registered 2026-11-23; §28-C generation
batch, record 2 of 3). Family: LOSS-LANDSCAPE GEOMETRY /
parameter-space symmetry — outside the exact-representation
family (§28 rule 14; the currency is optimization geometry,
not a new exact representation). Rule-16a scan LANDED
2026-11-23 (queries phrased from the claim, INCLUDING the
standing weight-space/INR query family per the critic order;
abstracts verified first-hand): verdict **SCOPED-NOVEL** — the
mode-connectivity literature owns permutation-gauge alignment
and the symmetry-group↔minima-topology framework, but
exact-rational, FUNCTION-level (not loss-level) connectivity
of certified equal-function pairs — with the machinery's
non-permutation gauges as the decomposition hypothesis — is
unoccupied, and P-G43's 91 λ78 f-equal pairs (proven NOT in
the standard gauge) are a ready-made adversarial test set.
NOVELTY-SCAN-LOG entry booked alongside this record.

## Plain-language question (§30 rule 22)

**"Two networks with completely different parameters that
provably compute the same function: can we walk from one to
the other through parameter space WITHOUT ever changing the
computed function — and does the walk decompose into the
machinery's known exact gauge moves (dead-path removal,
±-pair annihilation, positive rescaling)? Or do some
equal-function pairs require genuinely new deformations the
gauge taxonomy does not contain?"** Goal property:
INTERPRETABILITY (whether the canonical form is the complete
invariant of equal-function geometry — canonicalization
grounded in the mode-connectivity story) + cross-pollination
(the exact-toy case for the beyond-permutation-symmetry
debate). Scale: toy (the 91 certified λ78 f-equal pairs +
corpus; path arithmetic exact-rational).

## Prior work and the honest novelty position (scan
2026-11-23; abstracts verified first-hand)

1. **Entezari et al. 2021 + Ainsworth et al. 2022 (Git
   Re-Basin).** Permutation alignment makes independently
   trained nets linearly mode-connected — the permutation
   gauge story at loss level. DELTA: permutation gauges only;
   loss-level (sampled) claims; no function-level exact
   certificates.
2. **Zhao et al., "Understanding Mode Connectivity via
   Parameter Space Symmetry" (ICML 2025, PMLR v267;
   arXiv:2505.23681).** Links the topology of parameter-space
   symmetry groups to the topology of minima. DELTA:
   framework-level; no certified f-equal instances, no exact
   gauges, no exact-rational path constructions.
3. **Lubana et al., "Mechanistic Mode Connectivity" (ICML
   2023).** Asserts symmetries BEYOND permutations are
   "unlikely to play a critical role" in connectivity
   analysis — the DIRECT tension this record tests: the
   machinery's non-permutation gauges are exact
   function-preserving deformations, and H043 proved the λ78
   f-equal pairs are NOT reachable by the standard
   permutation-like gauge — so the corpus isolates precisely
   the beyond-permutation question.
4. **Kuditipudi et al. 2019 (dropout-stable zero-loss
   piecewise-linear paths).** Existence of non-linear
   zero-LOSS paths under dropout/noise stability. DELTA:
   probabilistic sufficient conditions on the PATH; not exact
   functional equality along the path, not a gauge
   decomposition.
5. **In-repo:** P-G43 (the 91 pairs, NOT-in-gauge certified —
   the corpus); F-A's gauge taxonomy (dead-path, ±-pair,
   scaling, always-on); the Lean NOTE-3 wall law (the
   certified connectedness machinery in parameter space —
   K is constant on connected components of Θ∖Λ, the exact
   tool a path certificate needs); P-V41 (in flight/queued —
   trajectory viscosity; OVERLAP NOTE: this record fires only
   AFTER P-V41 lands, keeping per-frontier lines clean).

**The unclaimed delta:** FUNCTION-level exact connectivity:
for certified f-equal pairs, is the zero-FUNCTIONAL-CHANGE path
set nonempty (path existence), and does it decompose into the
machinery's gauge moves (decomposition)? Either answer is a
law: (a) YES ⇒ equal-function toy geometry is
gauge-explained — the canonical form is the complete quotient
invariant, and canonicalization acquires an optimization-
geometry meaning (the exact-toy support for the
symmetry-explains-connectivity program, beyond permutations);
(b) NO ⇒ gauge-inequivalent equal-function pairs EXIST — a
new exact symmetry class for the gauge taxonomy and a live
falsifier for quotient-corpus premises (the mother
formulation's gauge-quotiented premise).

## Decision relevance (§30 rule 21) and falsifiers

The outcome changes the gauge-taxonomy decision (does F-A's
gauge list need extension?) and the canonicalization claim's
positioning (complete invariant or not). Falsifier (kills the
decomposition hypothesis): a certified f-equal pair whose
connecting path provably exists (continuity + f-constancy
certified on a fine exact grid) but intersects no gauge orbit
sequence at measurable resolution. Kill/park: if exact path
certification is infeasible at toy budgets (undecidable at our
arithmetic), park with the feasibility boundary recorded —
still a usable datum (the certification cost of connectivity
itself).

**No instrument exists at this commit; fires only through a
full preregistration (bars before instrument; gated behind
P-V41's landing per the overlap note; fires behind the heavy
queue).**
