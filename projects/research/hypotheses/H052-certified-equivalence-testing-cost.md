# H052 — The certified cost of trusting a stored canonical form: equivalence testing in function-query budget (embryonic; scan verdict SCOPED-NOVEL)

**Status:** P1 REGISTERED (skeleton frozen 2026-11-23,
audits/h052-equivalence-testing-cost/skeleton.md — bars before
instrument; the embryonic record and scan stand as registered;
see the P1 registration section at the tail). Family: PROPERTY TESTING / sublinear
verification (TCS) — outside the exact-representation family
(§28 rule 14; the currency is verification cost, not a new
exact representation). Rule-16a scan LANDED 2026-11-23 (queries
phrased from the claim; abstracts verified first-hand):
verdict **SCOPED-NOVEL** — property testing of ReLU networks
was just INITIATED by Czumaj–Sohler (Dec 2025) in the
weight-oracle, known-target-function model; the
input-box-function-query, certified-equality-to-own-artifact
question is unoccupied. NOVELTY-SCAN-LOG entry booked
alongside this record.

## Plain-language question (§30 rule 22)

**"Every downstream use of the programme's canonical artifacts —
twin detection, bake-off scoring, canonical-form storage — pays
a verification bill: how many input-box query points does a
verifier need before it can CERTIFY that a stored canonical
form still equals its network (or refute it)? Is that cost
governed by the thinnest wall-relative cell (thin walls make
uniform grids expensive — hand-error class 8's germ), and can
an adaptive wall-aware scheme provably beat the grid, or is
certified verification inherently grid-scale?"** Goal property:
COMPUTE (the verification cost of the programme's own
artifacts; decides whether stored artifacts must carry
proof-carrying certificates — H044's Z3 route — or whether
spot-check testing suffices). Scale: toy (corpus + λ78
witness pairs; minutes-class exact computation).

## Prior work and the honest novelty position (scan
2026-11-23; abstracts verified first-hand)

1. **Czumaj–Sohler, "Property Testing of Computational
   Networks" (arXiv:2512.07577, Dec 2025; APPROX/RANDOM 2026 —
   LIPIcs vol 392).** Initiates property testing of weighted
   computational networks with oracle access to the WEIGHTS:
   accept if the net computes a certain KNOWN function
   (constant-0, OR, near-constant are the case study),
   reject if (ε,δ)-far; near-constant testable with
   size-independent queries; lower bounds in the
   distribution-free and vanilla models. DELTA: weight-oracle,
   testing against a known simple target. This record's
   question is the DUAL: input-box function queries, testing
   equivalence of a net to its OWN stored artifact — the
   artifact is not known to the verifier in advance and is
   itself PWL with the same wall structure.
2. **Blum–Luby–Rubinfeld / Blum–Kannan program checking and
   self-testing-correcting (linearity testing line).**
   Function-oracle checking of programs against their
   specification, with constant-query tests for linear
   functions. DELTA: classical algebraic properties; PWL
   f-equality with wall-geometry-dependent complexity is
   untested in this framework.
3. **Kolmogorov–Tikhomirov ε-entropy (the WP-T/H032 classical
   anchor).** Query lower bounds scale with covering numbers of
   the function class; PWL nets on a box have covering
   numbers governed by wall counts and separations. DELTA:
   class-level asymptotics; this record prices PER-INSTANCE
   certified costs on real corpus artifacts.
4. **In-repo:** the certified-box instrument (WP-H
   conventions: exact rationals, overlay-vertex evaluation);
   H048's measured information currencies (1/μ, ⌈log₂ #cells⌉);
   H044 (the proof-carrying alternative: Z3 UNSAT certificates
   — the comparator this record's verdict decides against);
   hand-error class 8 (grid verification is
   refinement-unreliable on thin cells — the empirical germ of
   the thin-wall lower-bound intuition); H043's 91 certified
   f-equal λ78 pairs (the positive-control set).

**The unclaimed delta:** per-instance CERTIFIED
equivalence-testing cost between two exact representations of
the same function class (dense net vs. stored canonical
artifact), measured in input-box queries with exact rational
evaluation, with the wall geometry (thin-wall separations) as
the candidate explanatory variable on the uniform arm, and a
wall-aware adaptive scheme as the challenger. The crisp
candidate law: uniform-grid certified verification costs
Θ((1/μ)²) in the box (μ = the thinnest wall-relative margin,
H048's currency), while an adaptive bisection scheme achieves
O(#walls · log(1/ε)) — both measurable exactly at toy scale.

## Decision relevance (§30 rule 21) and falsifiers

The outcome changes the artifact-design decision: if certified
testing is grid-scale on thin-wall classes and adaptive schemes
provably win, stored canonical forms ship with a cheap
wall-aware test protocol; if the grid is unbeatable on the
adversarial class, canonical-form storage REQUIRES the
proof-carrying certificate (H044's route) and spot-checking is
recorded as unsound practice. Falsifier (kills the thin-wall
law): a corpus net family where certified grid cost is
independent of μ. Falsifier (kills the adaptive hypothesis): a
construction where uniform beats the wall-aware scheme at
matched budgets. Kill/park: if toy-scale query counts show no
law (indistinguishable from noise), park with the null, corpus
preserved.

**No instrument exists at this commit; fires only through a
full preregistration (bars before instrument, smoke before the
registered fire; minutes-class CPU, fires behind the heavy
queue).**

## P1 registration (2026-11-23; skeleton frozen at
audits/h052-equivalence-testing-cost/skeleton.md, bars frozen
pre-instrument)

The preregistration landed with no executor in existence; the
instrument + smoke fire behind the heavy queue (H035/P-S40 in
flight). The hand-verification pass that preceded the freeze
caught three first-draft design defects (skeleton §0, dated,
never silent — the preregistration discipline working):
(1) a naive term mutation is DISCONTINUOUS, so L_C = ∞ and no
Lipschitz certificate can ever fire for it — restructured as
the TERM-SWAP class measuring the refute-fast / certify-never
asymmetry; (2) no continuous deviation is wall-free in the
(walls + terms) format (an affine deviation cannot vanish on a
whole polygon boundary), so every continuous thin lie is
necessarily wall-hinted — the drafted hint-free thin class
does not exist; (3) L_C is GLOBAL, so one thin steep lie
prices the CERTIFICATION OF THE ENTIRE BOX — the gradient-
forced law is global, and this is now the probe's headline
candidate law (the record's Θ((1/μ)²) thin-wall intuition
realized in exact certificate form: a bump of height δ, width
w forces L_C ≈ L + 2δ/w, so uniform REQUIRED-k grows like
2δ/(εw) even for the HONEST-adjacent rows far from the lie).

Frozen design in brief (skeleton §2–§8 is governing): arms U
(uniform Lipschitz-certified grid, exact certificate
m + (L_N+L_C)h/2 ≤ ε, closed-form REQUIRED-k, budget 10⁵ /
300 s per run) vs A1 (worst-first adaptive, no hints) vs A2
(wall-hinted — hints only RANK, the bound alone certifies);
classes HONEST (9) / TERM-SWAP (3, L_C = ∞) / BUMP (8,
w ∈ {1/2, 1/16, 1/256, 1/4096} × 2 wall geometries) / OFFSET
(4, gradient-neutral wall displacement); ε ladder {1, 1/4,
1/16, 1/256}; six legs incl. the known-bad-certificate
self-test (a L_N-only path must be FLAGGED — hand-error class
8's germ made structural) and the no-TERM-SWAP-ACCEPT battery
clause; bars W-H52 (table + BOTH laws: the honest-class
classical grid law hand-pinned, and the global gradient-forced
law with A2's log-class refutation envelope) / K-H52 (adaptive
fails ⇒ spot-checking unsound ⇒ H044's proof-carrying
certificate is the only cheap trust path) / X-H52 (any leg
failure, any wrong-verdict ACCEPT, any float, any silent trim).
