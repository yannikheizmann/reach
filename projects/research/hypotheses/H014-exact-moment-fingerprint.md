# H014 — Exact moment fingerprint: a net as a linear functional on polynomials

Status: **ANSWERED-AT-SCOPE (E branch)** — the exp-050 census landed
and was adjudicated (λ86 ACCEPT, D016, 2026-11-21); see the dated
results layer at the tail. Exploratory per GOAL.md §18 before the
census; the §29 scan is worker-grade — first-hand re-audit still
required before any FINDING-level claim (rules 15–17). PROMOTED at the orchestrator's wave-2 adversarial filter,
2026-11-21 (from creative worker wave 2, candidate W2-B;
audits/creative-wave2-2026-11-21.md — first-hand read; the §29 scan
below is worker-grade and PROVISIONAL — first-hand re-audit required
before any FINDING-level claim, rules 15–17).
Provenance: creative worker wave 2 (user-directive §28 quota).
Family: **information-theoretic / algebraic-invariant** (comparison
instrument) — explicitly NOT the H005/H007/H010 entropy-key line.

## Central insight

On the certified box B, a net f defines the exact rational moment
sequence M_f(α) = ∫_B x^α f(x) dx, computable in closed form per
cell (PWL × polynomial integration in Fractions). Polynomials are
dense and f is continuous ⇒ the full sequence determines f on B.
Any single moment inequality between two nets is a CELL-FREE
certificate of functional difference — identity checking without
arrangement extraction. At finite order: a canonical,
parameterization-free separating fingerprint.

## Measurable-benefit claim + scope

Interpretability/comparison only, at cohort scale, exact standard:
(i) a canonical identity/distinction instrument (one-sided filter at
any finite order); (ii) storage IF the minimal separating moment
vector costs fewer bytes than bytes_region/bytes_dag. **NO compute
leg (moments do not evaluate f) — stated up front** to avoid the
exp-024 error mode.

## Cheapest falsifiable probe (seconds-scale)

All 28 cohort nets, exact moments to bidegree M=8: (a) minimal M at
which all 276 pairs separate; (b) byte cost of the minimal
separating vector vs the frozen byte columns. Kill: separation
needs ≈ full parameter count, or bytes ≥ bytes_region → no
standalone value; survives only as a cheaper distinction filter
(which the filter should then reject as a representation).
Design question to REGISTER (minutes-scale, not now): layer-recursive
exact integration avoiding composite arrangement extraction.

## §29 scan (worker-grade, PROVISIONAL — re-audit before claims)

- Moment matching for training (Li & Malik ICML 2015; Salimans et
  al. 2406.04103) — approximate, loss-side; never an exact canonical
  encoding of a fixed function.
- Moment varieties of measures on polytopes (arXiv:1807.10258) —
  measures, not function-integral fingerprints.
- Moment ambiguity in robust optimization (arXiv:2609.31090) —
  decision-theoretic limits; no representation use.
- Classical anchors (must be stated as such): Hausdorff moment
  problem; path signatures (rough-path school) encode paths, not
  scalar fields.
Verdict: **scoped-novel at scan level** — the exact rational moment
encoding as a per-net canonical fingerprint with byte accounting is
unclaimed; the underlying mathematics is CLASSICAL.

## Not a rehash

H005 = source-coding lower bound; H007 = decoration gap on ensemble
keys; H010 = byte-model regression. None is the individual
function's moment sequence; orthogonal to key-entropy and byte
models. Not exact-family: no arrangement stored.

## Honesty line

Fastest falsification: moments are a weaker invariant than the
function at any finite order, so the probe IS the game — a large
minimal separating M plus bytes ≥ region kills the representation
leg. Secondary: the layer-recursive integration design collapses
to "you need the full arrangement anyway" (probe (3a) is immune).

**[DATED SCAN AMENDMENT 2026-11-21 (wave-2 novelty re-auditor —
SCAN-AMEND, amendments folded; first-hand spot-check by the
orchestrator (Network Moments abstract fetched and read);
report audits/novelty-reaudit-wave2-2026-11-21.md):**
(1) Citation fix: "Li & Malik ICML 2015" → **Li, Swersky &
Zemel, Generative Moment Matching Networks (arXiv:1502.02761)**.
(2) ADDED NEAREST NEIGHBORS (missed by the worker scan):
- **Network Moments (Alfadly, Bibi, Botero, Al-Subaihi, Ghanem,
  arXiv:2006.11776)** — exact closed-form first/second moments
  of small PL nets. DELTA (verified first-hand from the
  abstract): their object is the OUTPUT distribution's moments
  under Gaussian INPUT NOISE (E[f(X)], Var[f(X)]) for attack
  construction — NOT the deterministic box-integral sequence
  ∫ x^α f dx as a canonical function fingerprint. The
  exact-moments-of-PL-nets GENRE is occupied; the
  fingerprint/representation use with byte accounting and the
  minimal-separating-order question remain the delta.
- arXiv:2601.22307 (the moment line's continuation) and
  arXiv:2602.00266 (exact ReLU-net identity characterization
  neighbor) — to be stood on at prereg time.
Any eventual prereg MUST scope the novelty to the canonical
fingerprint + separation/byte questions and cite the
output-moment line as occupied territory.]

**[DATED SMOKE NOTE 2026-11-21 (W2 probe-smoke worker — EXPLORATORY;
report audits/scratch-w2-smoke/):** bidegree-4 exact moments compute
cleanly (per-cell Green's-theorem integrals; area-identity
cross-check passes per net). On the 3-net subsample all three pairs
separate at the VERY FIRST moment (∫f), 15/15 moments differing —
but the hard registered questions (minimal separating order, byte
cost vs the frozen columns) need the full cohort. Byte observations
are box-dominated (certified boxes huge relative to kinks); the
prereg must pre-commit the normalization.]

**[DATED ERRATUM 2026-11-21 (caught by the H015 prereg-drafter lane,
D10): the pair count in this record's probe spec is 378 = 28·27/2,
NOT 276 (= C(24,2)). The error propagated into the exp-050 prereg's
prose (its §14 erratum layer) but NOT into execution: the census
scanned all 378 pairs via combinations (verified at landing:
378 rows, 28 nets covered). All registered outcomes are
unaffected — M* is a max over the correct pair set; b is per-net.]**

**[DATED RESULTS LAYER 2026-11-21 — exp-050 landed, λ86 ACCEPT
(D016): the E branch fired at the strongest reading of both legs.
The census (attempt 2 after the registered attempt-1 crash repair;
17.4 s; all §7 gates pass; 28/28 nets OK; 0 kink-escapes):

- **M\* = 0** — every one of the 378 pairs separates at the FIRST
  canonical moment α = (0,0), the plain integral ∫_B f; the
  W-fingerprint ALSO separates all pairs at order 0 (the registered
  W-coincidence caveat is moot on this cohort); S_f = [(0,0)] for
  every net (the single zeroth moment is each net's full
  distinguishing set). The hardest-pair structure is UNIFORM: no
  pair needs anything beyond order 0.
- **b = 28/28 = 1 ≥ 19/28** — every net's pinned FING encoding of
  the single-moment fingerprint beats bytes_region: bytes_mom_W
  25–33 vs bytes_region 304–904 (10.9×–36.2×; raw-B accounting
  also 28/28 per λ86's flip check).
- Per the frozen §5: **the representation leg is LIVE** (canonical
  identity instrument + storage candidate at cohort scope); the
  registered finding is the per-net storage table + the
  (trivial-uniform) hardest-pair structure.

Second hand (λ86, ACCEPT, 0 catches — verified first-hand by the
orchestrator at adjudication: its independent battery re-run clean,
0/45 B + W moment mismatches on a 6-net sample via a completely
different exact engine — triangle-fan + Beta integrals, no Green,
no Sutherland–Hodgman — covering exactly the higher orders the
M\*=0 outcome never exercised; deterministic replay byte-identical
modulo timing meta; red/green revert checks passed on the
attempt-1 repair; the 378-erratum verified; §10 items performed
with the greedy/order-determinism items honestly flagged trivial by
M\*=0; counterexample search empty).

Scope caveats (binding on any claim layer): ONE frozen 28-net
cohort — no extrapolation to other cohorts, architectures, or
distributions; byte quantities are pinned-convention (FING) —
the ratio is convention-dependent; the zeroth-moment separation is
a cohort fact, not a theorem; the record's §29 first-hand novelty
re-audit (≥3 nearest works) is STILL REQUIRED before any
FINDING-level claim. H014's own kill conditions did NOT fire.]**

**[DATED FINDING LAYER 2026-11-21 — the §29 first-hand novelty
re-audit DISCHARGED (λ89, audits/critique-l89-h014-novelty-reaudit.md;
adjudicated D021): a scoped FINDING-level claim is REGISTERED.**

**λ89's verdict: SCOPED-NOVEL at the scoped wording** — no examined
work anticipates or subsumes the candidate claim; every citation in
the record's scan re-verified first-hand (zero substantive slips;
one cosmetic title catch in the wave-2 audit file, erratum'd). The
orchestrator's first-hand spot-checks at adjudication: the
2406.04103 title confirmed by direct fetch; the most-nearly-
anticipating neighbor Zhang & Bölcskei (arXiv:2602.00266, "Complete
Identification of Deep ReLU Networks through Łukasiewicz Logic",
ETH Zürich, JMLR-submitted) confirmed to exist and to do exactly
what λ89 reports — a complete STRUCTURAL/canonical identification
(equality side) via MV-logic substitution graphs, which SHARPENS
this record's honest position: the structural equality occupant
subsumes equality determination canonically, leaving THIS
instrument's delta as the cheap ONE-SIDED inequality certificate
and the pinned-encoding storage comparison.

**The registered FINDING (λ89 Part 4(c) wording, binding):**
1. Classical-foundation attribution: full-moment-sequence
   determinacy is classical (Hausdorff moment problem /
   Weierstrass density); per-cell exact integration of
   PWL×monomial over polytopes is classical (signed
   decomposition / exact polytope integration); moment vectors as
   stored compact fingerprints of geometric objects are classical
   in pattern recognition (Hu; Taubin–Cooper).
2. Occupied-genre citations: exact closed-form moment computation
   for piecewise nets is occupied for OUTPUT moments under
   Gaussian input noise (Network Moments, arXiv:2006.11776; Kuang
   & Lin, arXiv:2601.22307), not function moments as
   fingerprints; complete canonical identity characterization of
   ReLU nets on a cube is occupied at the structural level
   (Zhang & Bölcskei, arXiv:2602.00266); the incumbent exact
   region representation is OpenBox-lineage (Chu et al., KDD
   2018); the empirical counterpart of cheap model distinction is
   sample-based functional hashing (UFH, arXiv:2302.05433) — none
   exact, none canonical, none moment-based.
3. Scope flags: ONE frozen 28-net [2,2,2,1] rational cohort — no
   extrapolation; the 11–36× ratio is pinned-convention (FING)
   and convention-dependent (raw-B accounting also 28/28 per
   λ86); zeroth-moment separation is a COHORT FACT, not a theorem
   (at any finite order the moment vector is strictly weaker than
   the function; the instrument is a one-sided filter whose
   completeness holds only in the infinite-sequence limit);
   canonicality is RELATIVE to the certified box; NO compute leg
   (moments do not evaluate f); the storage comparison is against
   the frozen region representation on this cohort only.
4. One-sentence form: "On the frozen 28-net [2,2,2,1] rational
   cohort, the single zeroth moment ∫_B f — an exact rational,
   computable per-cell by classical polytope integration —
   separates every one of the 378 net pairs, and its pinned
   encoding costs 10.9×–36.2× fewer bytes than the frozen exact
   region representation (28/28 nets); we claim novelty only for
   this scoped empirical fact together with the instrument
   concept (exact rational function moments as a canonical,
   cell-free, box-relative separating fingerprint for PWL nets,
   with the minimal-separating-order and fingerprint-byte
   questions), on classical foundations and beside occupied
   neighbors."

λ89 additionally flagged (incorporated above): the worker scan
under-cited the shape-moment-fingerprint genre ancestor
(Taubin–Cooper/Hu) and Zhang–Bölcskei — both now promoted to named
nearest neighbors in this layer. Status: the record's FINDING is
REGISTERED at this scoped wording; any broader claim needs a fresh
cohort and a fresh §29 pass.]**
