# PREREGISTRATION-CANDIDATE-CANON-EVAL — the SC1 flat-expansion as an exact EVALUATION representation (the compute side of the canonical form)

**Status: NOT-YET-FIRED DRAFT (λ125 creative lane, 2026-11-21 late
night). PROVISIONAL (§28). No H-number / λ-number assigned — the
orchestrator adjudicates promotion. Nothing in this file is a
FINDING or a claim of novelty at FINDING level; the novelty section
is SCAN-GRADE ONLY.** Lane report:
audits/lambda125-creative-candidates/report.md §C-1.

## 1. The object (precise definition + scope)

For an exact rational net N with certified box and canonical wall
arrangement, the **SC1 evaluation representation** is the evaluation
map of the frozen SC1 global form (the H019 box-scoped Kahlert–Chua
expansion under the λ103 SC1 convention — canonical at k=3 flats,
declared star convention at any k≥4 flat):

  f(x) = α₀ + α₁x₁ + α₂x₂ + Σᵢ hᵢ·|lᵢ(x)| + Σ_F β_F·φ_F(x),

with all coefficients exact Fractions (as frozen per-net in
audits/lambda112-bytes-sc1-census/results-l112.json, field `coeffs`).
The measured per-net invariants:

- **ops_SC1(N)**: exact-op count of one query under the FROZEN
  λ115 convention (rational mul+add+cmp; dual independent counters;
  build/solve never amortized into the per-query figure);
- **supp(N)** := #{i : hᵢ ≠ 0} + #flats (the coefficient SUPPORT —
  measured nonzero already in the frozen data, e.g. rand02 has 7
  walls, 5 nonzero hinges, 3 flats);
- the **crossover law**: the candidate's theory model
  ops_SC1 ≈ 5·supp + O(#flats) vs ops_D = 7w+10 (λ115, measured
  24/31/38/45 at w=2/3/4/5) — the form wins compute exactly where
  the wall support is small relative to the unit count.

**What it claims to improve:** query cost (a second exact compute
representation beside the S-structure, winning on different —
dead-heavy/coarse — strata) while keeping H027's storage win
(bytes_SC1 ≈ 21% of bytes_region, 28/28): potentially the
programme's first representation winning BOTH storage and compute
on the same nets (GOAL §6 trade-off set made concrete at tiny
scale). **NO trained-scale inference claim (§27); exact op counts
only, never wall-clock; 2D only.**

**Scope:** primary = the frozen exp-038 28-net LCG cohort (SC1
forms frozen in λ112; op comparators frozen in λ115); trained leg =
the frozen exp-024 45-net cohort (36 trained + 9 random; wall data
frozen; SC1 forms built by this probe under the declared
conventions). Boxes and conventions verbatim from λ112/λ115.

## 2. Mechanism intuition (grounded in frozen data — no hand-waving)

- λ112 (adjudicated λ112/ACCEPT): the SC1 form exists on 28/28 LCG
  nets, bytes_SC1 85–180 (median 141) vs bytes_region 304–904
  (median 656), per-net ratio 0.175–0.306, convention-stable — and
  the full coefficient vectors are frozen, INCLUDING measured zero
  hinge coefficients (rand02: hinges (−3/4, −1/8, 0, 0, −11/24,
  −3/4, −3/4)) — the support is strictly smaller than the wall
  count on real nets.
- λ115 (adjudicated λ115/ACCEPT, λ120 BAR-PARTIAL): the forward
  pass pays for ALL units: D = 7w+10 exactly (24.0 uniformly on the
  w=2 primaries); the compiled S-structure wins at 15.12 ops via
  point location. A direct-form evaluation is a THIRD regime: cost
  proportional to live walls + flats, not units and not cells.
- H022 (adjudicated λ110/λ116): the dᵢ = 0 deletion stratum is
  exactly the never-active-on-box boundary (LEO equivalence, both
  directions); the exp-024 trained-cohort zero stratum is 30/63 —
  **dead-heavy trained nets are a measured, certified stratum**. On
  those nets the form's support shrinks while D = 7w+10 does not:
  the crossover prediction is concrete and falsifiable.

## 3. The seed probe (CPU-minutes; both-way bars frozen)

**L1 (seconds, pure frozen substrate):** implement the λ115 op
convention as a counting evaluator over the frozen λ112 `coeffs`
for the 28 LCG nets. Counting table (frozen; dual counters must
agree exactly): hinge line value lᵢ(x) = a·x₁ + b·x₂ + c → 2 mul +
2 add; |·| → 1 cmp; term hᵢ·|lᵢ| → 1 mul + 1 add; affine part →
2 mul + 2 add; per flat: φ_F = max(0, ±lᵢ, ±lⱼ) reusing computed
line values → 2 cmp; β_F·φ_F + acc → 1 mul + 1 add. Zero
coefficients are SKIPPED (the support is the point).

**Integrity (kill-bar G1):** SC1-eval values must equal the
machinery forward pass exactly on the frozen λ115 query sets (or,
if query points are not reconstructible, on a declared fresh exact
grid + the λ112 verification points) — ANY mismatch kills the
probe (the representation would be invalid, not merely slow).

**L2 (minutes):** build SC1 forms for the exp-024 45-net frozen
cohort (λ112 build machinery + λ103 conventions verbatim; declared
star convention at k≥4 flats; solve failures recorded honestly,
never massaged) and op-count them under the same table.

**Bars (frozen BEFORE any run):**
- **BAR-PRIM-LOSE**: ops_SC1 > ops_D on ≥ 20/28 LCG nets — the
  op-model prediction (median supp ≈ 5.5 live terms vs w = 2);
  firing REGISTERS the crossover's location on the primary side.
- **BAR-PRIM-UPSET**: ops_SC1 < ops_D on ≥ 8/28 LCG nets — refutes
  the op model on its own predicted-lose cohort (a datum either
  way; never re-scoped post hoc).
- **BAR-DEADWIN**: ops_SC1 < ops_D on ≥ 12/36 trained exp-024 nets
  (the dead-heavy mechanism fires at trained tiny scale).
- **BAR-DEADLOSE**: ops_SC1 ≥ ops_D on ≥ 30/36 trained nets (the
  compute leg closes honestly negative: the canonical form is
  storage-only at this scale; the crossover datum is the
  deliverable).
- Intermediate outcomes are the registered third branch (report
  the measured crossover supp\*(w), no bar-shopping).

**Falsifiers (named):** F1 — an SC1 solve failure on a trained net
under the declared conventions (scope shrinks to solvable nets,
reported); F2 — dual-counter disagreement (abort, no verdict);
F3 — any SC1-eval ≠ forward pass (KILL the candidate, not the run).

**Cost (honest):** L1 seconds; L2 ≤ ~15 CPU-minutes (the 28-net
λ112 census took 19 s; 45 trained nets are bigger); integrity grids
seconds. **Total ≤ ~20 CPU-minutes, nice 19.**

## 4. Novelty pre-scan (SCAN-GRADE ONLY — PROVISIONAL; first-hand §29 gate owed before any FINDING-level claim)

Queries (2026-11-21 late night): "canonical piecewise linear
representation evaluation computational cost versus forward pass
neural network"; "Kahlert Chua canonical piecewise-linear
representation number of operations evaluation". Nearest 3 works:

1. **"A comparison of piecewise-linear model descriptions" (IEEE
   Trans. CAS, 1992)** — classifies PWL models into EXPLICIT
   (output "obtained at once by substituting the input", Chua1/
   Chua2 included) vs implicit (algorithm required). Qualitative
   only: no op counts, no cohort, no crossover datum, no NN
   instance. THE different-terminology hazard for this candidate:
   the explicit-vs-implicit gloss could hide a quantitative
   treatment in the classical circuits literature — the first-hand
   gate must sweep it.
2. **Kahlert–Chua (UCB/ERL M89/32 + M90/26, 1989/90)** and the
   canonical-PWL line (Chua–Kang 1977; Chua–Deng 1988; the 2014
   Tokyo Tech properties study — Remark 2.8 notes max-min
   evaluation is "exceedingly easy" vs LP region lookup) — the
   form and the qualitative evaluation remark are theirs; the
   programme's own first-hand greps (λ119, λ120) found ZERO
   measurement language. Delta: the exact-op census vs the ReLU
   forward pass on NN cohorts + the strata-predicted crossover.
3. **Tøndel–Johansen–Bemporad 2003 + the explicit-MPC line
   (λ120's mandatory-credit anchor) and lmKAN (2509.07103)** —
   PWL evaluation-cost engineering, but from compiled PARTITIONS/
   lookup tables, not a canonical global algebraic form of a net,
   and never against the forward pass on NN cohorts.

**Verdict (scan-grade): SCOPED-NOVEL at measurement level.** Trap
risk MEDIUM. Per §29 rules 15–17, this verdict is never
load-bearing; a first-hand, claim-phrased re-audit (including the
classical circuits literature on "explicit model evaluation cost")
is a mandatory gate before any FINDING-level claim.

## 5. Dependency check (machinery + queue screen)

- Frozen substrates: λ112 SC1 coefficients + serializer
  conventions; λ115 op-accounting convention + frozen S/D/L
  comparators + queries; exp-024 frozen census wall data; H022
  dead-unit strata; λ103 SC1/star conventions.
- New computation needed: the SC1 build for the exp-024 cohort (the
  λ112 machinery on frozen inputs — no new pinned stream, no
  stateful builders re-called; SINGLE-CALL rule respected).
- Queue screen (STATE frozen tail + registered follow-ons): nothing
  queued or registered measures form-evaluation op counts — H024's
  registered piece-level variant is a point-location STRUCTURE;
  exp-054 (H016B) is δ-tube certificates; exp-042's landing changes
  no substrate of this probe. NOT λ123-adjacent.
- Untouchables honored: no exp-042, no λ123, no adjudicated audit
  directory writes; frozen artifacts read-only.
