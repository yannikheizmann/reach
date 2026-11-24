# H018 — The certified rational core: a float-trained net represented
## by its 1/256-grid core plus exact per-box transfer constants

Status: **SEEDED (registered)** — orchestrator ADJUDICATION 2026-11-21
late (creative wave 3, λ98, fired 2026-11-21 per GOAL.md §7/§28 rule
14; exploratory per GOAL.md §18 — not a research result; adjudicated:
PROMOTED from SEEDED-DRAFT after first-hand review — see the
adjudication layer in audits/lambda98-creative-wave3/report.md).
Family: **certified arithmetic /
hybrid exact-approximate representation** (outside the pure
exact-representation family; a conservative candidate — it extends the
frozen exp-024 rationalization convention and the just-derived H016B
transfer lemma).

## Central insight

The H016B transfer lemma (knowledge/frontiers/FH/
PREREGISTRATION-H016B-EXP054.md §2.3 l.162–200, derived with proof, and
independently verified at freeze review) converts exp-024's
rationalization convention from an internal bookkeeping trick into a
representation principle. Per weight, |rat(v) − v| ≤ 1/512 EXACTLY
(float64 values are exact dyadic rationals; rat is the nearest 1/256
multiple, ties up — census.py:219–239's registered rule), and per-layer
exact propagation gives closed-form exact-rational constants δ_X
(§2.3: corner sups A1/A2 + triangle propagation) with
‖f_rat − f_float‖∞,X ≤ δ_X over any rational box X. The constants are a
handful of corner evaluations — milliseconds, no search, no sampling.
Meanwhile the prereg's §2.5 (l.241–258) records that the exact float
net itself is REPRESENTABLE in principle (dyadic Fractions) but
infeasible as machinery substrate ("dyadic denominators at 2⁻⁵² scale
through the arrangement machinery" — unsized, avoided). So the pair
(core, δ) is the only object that is BOTH exact-arithmetic-processable
AND certified-close to the trained float function: a certified
ε-perturbation class as the representation.

## The proposed representation (the mathematical object)

For a float64-trained net N with sizes [2,h1,h2,1] (h ≤ 4):

R(N) := (sizes, rat-weights, the exact constants (ρ, A1, ε₂, A2, δ_W,
δ_D) of the §2.3 lemma over the working box W = [−4,4]² and data box
D = [−2,2]², the certified box M, the per-property transfer flags).

Derived semantics: (i) the certified tube f_float ∈ f_rat + [−δ_X,
δ_X]; (ii) the §2.4 conditional corollary as a stored flag — if f_rat
is certified separable then d_X(f_float) ≤ δ_X; if certified
non-separable with h_X := ‖H(f_rat)‖∞,X then d_X(f_float) ≥ h_X/4 −
2δ_X, meaningful iff h_X > 8δ_X; (iii) a certified-class key: nets
with equal (sizes, rat-weights) share a core; nets within 2δ of each
other are certified-equivalent within the stated constants.

## Mechanism (what structure is exploited, and what it buys)

- **Storage:** weights on the 1/256 grid (≈ 9–12 bits/weight at the
  cohort's weight ranges) + O(few) exact rationals of certificate. The
  honest comparator is the EXACT float object (52-bit-mantissa dyadic
  Fractions — effectively unstorable/unchewable), NOT float64 storage;
  the core wins because the exact alternative is infeasible, not
  because float64 is large. This must be stated in any prereg (the
  H014 FING-convention byte-accounting discipline applies).
- **Compute (exact machinery feasibility):** every exact downstream
  operation (walls, certificates, separability decisions, byte models)
  runs on small-denominator Fractions where the dyadic-exact net is
  machinery-infeasible — the §2.5 recorded observation, now load-
  bearing.
- **Interpretability (certified transfer):** every exact finding about
  the core carries a quantified, exact-constant statement about the
  trained float function, with a per-net honesty flag (meaningful vs
  vacuous). No smuggling: the §2.2 scope discipline (no float-trained
  claim beyond the corollary's constants) is inherited verbatim.

## Measurable-benefit claim + scope

Storage (vs the exact-dyadic alternative) + machinery feasibility +
certified property transfer, scoped to the frozen exp-024 45-net cohort
(architectures [2,2,3,1]/[2,3,2,1]/[2,4,2,1], rationalized per the
frozen tie rule, G-2 drift gate ≤ 1/16, attrition 0/45) and to any
net quantized by the same frozen rule. Exact Fractions throughout; no
re-quantization without a fresh scope statement (§20 discipline). NO
claim at trained scale beyond the corollary, and no inference-speed
claim (§27 binding amendment).

## Relevant prior work + suspected novelty (§29-style, scan-grade)

1. **Guaranteed Quantization Error Computation for NN Model
   Compression** (arXiv:2304.13812, 2023; websearch 2026-11-21):
   computes ρ = sup_U‖Φ−Φ_Q‖ over a compact input set by merging the
   two nets into a difference net and bounding its sup via search —
   the nearest external neighbor. Delta: H018's δ_X is a CLOSED-FORM
   exact rational per-net constant (no solver, no search), and the
   quantized object + certificate is proposed AS THE STORED
   REPRESENTATION feeding exact symbolic machinery and property
   transfer — not a one-off verification answer.
2. **Provable PTQ line** — GPFQ (arXiv:2201.11113) and the OPTQ/Qronos
   analysis (arXiv:2508.04853) (websearch 2026-11-21): non-asymptotic
   bounds, high-probability/2-norm, calibration-data-dependent,
   certifying quantization PROCEDURES. Delta: H018 is deterministic,
   distribution-free, box-uniform, and certifies a given frozen
   artifact to make it load-bearing; the layer-wise mean-square
   analysis line (arXiv:2610.16020) likewise stays statistical.
3. **Internal — the H016B transfer lemma + exp-024 convention**
   (PREREGISTRATION-H016B-EXP054.md §2.2–§2.5; census.py): the lemma is
   derived as a census rider for the trained differential. Delta: H018
   generalizes it to a representation family — byte accounting, the
   certified-class key, the feasibility argument for small-denominator
   machinery, and a per-net meaningfulness census as stored data.

Also recorded: zonotopic/abstract-interpretation quantization
verification (arXiv:2611.24648) — bounds errors of a given quantized
net, does not store it as a representation; internal [A-19]/[A-20]
(Reluplex/DeepPoly) certify properties of a fixed net, not
net-to-core distance. The ingredient mathematics (rounding bounds,
Lipschitz propagation) is classical forward-error analysis and must be
credited as such. Verdict: **scoped-novel at scan level** — the package
(closed-form exact constants + stored certified class + exact-machinery
gateway) is unclaimed; first-hand re-audit owed before any claim.

## Required assumptions

1. float64 weights are exact dyadic rationals (true by construction;
   census.py's net_from_float face) so f_float is an exact function.
2. The triangle-bound constants are computable exactly and are sound
   (proved in §2.3; the λ96 executor's hand-pair battery case matched
   δ_D = 269091/134217728 exactly — a standing machine corroboration).
3. The certificate may be VACUOUS for most nets (the prereg itself
   predicts the h > 8δ meaningfulness flag is "expected mostly
   vacuous"): the storage/feasibility legs must be argued without the
   transfer leg; the transfer leg is a per-net bonus, never a massaged
   one.
4. The 1/256 grid is frozen by cohort convention; a different grid is
   a different object (fresh prereg).

## Expected failure cases

- All transfer flags vacuous on the cohort (interpretability leg dies;
  record self-demotes to storage/feasibility — still a real but smaller
  claim).
- Key collisions: distinct float nets with equal (sizes, rat-weights)
  and indistinguishable certificates (dedup claim needs the
  final_mse/drift joins as collision guards).
- Byte accounting shows no honest advantage once certificate bytes and
  encoding overheads are counted (the C0 caveat from λ96's first-hand
  note — huge-M Fraction endpoints inflated bytes_sep — is the warning
  precedent).
- δ_X grows with box size and depth such that only the tiny data box
  ever carries a meaningful flag (scope shrinks to D).

## Cheapest falsifiable test (seconds–minutes; frozen artifacts only)

(a) Recompute δ_W, δ_D per net on the frozen cohort exactly (the
arithmetic face already exists in the λ96 executor; run it on a 3-net
slice + one hand-verified net). (b) The meaningfulness census: for the
8 known W=0 (trivially separable → d ≤ δ side) and the exp-049-style
non-separable witnesses (h side), tabulate the h vs 8δ flags exactly.
(c) Byte accounting per the H014 FING convention: bytes(rat core +
certificate) vs bytes(exact dyadic Fraction weights) vs float64
storage, per net. Kill condition visible in seconds: δ_D > 1 for a
majority of nets (constants exceed function scale even on the data box
— the transfer leg is dead on arrival and the record self-demotes at
seed).

## Support / weaken / refute

- Support: exact δ constants with at least a non-empty meaningful
  substratum (per-net live flags), plus the byte table showing the
  core beats the exact-dyadic alternative by a pinned factor.
- Weaken: all flags vacuous → storage/feasibility-only record (honest
  narrowing, no transfer claims).
- Refute: a δ violation (exact grid drift d* > δ_D — an arithmetic
  bug in the constants, assert-class), or byte accounting with no
  advantage over any honest comparator.

## Broader consequences if it succeeds

A general bridge from trained-float nets to exact representation
theory: any exact finding on a cheap certified core transfers with
quantified constants, and the "certified ε-class" equivalence notion
(nets within 2δ share one core up to certified equivalence) opens a
family of representations strictly between the exact family (functional
equality) and the approximate literature (no exact constants) — the
§28 rule 14 outside-the-family slot with a genuinely different
currency: certified exact error bounds.

## Not a rehash

Not H016B/exp-054 (that is one census using the lemma as a rider; H018
is the representation family itself — byte accounting, keys,
feasibility census are all new measurements); not H004 (no surrogate
fitting — the object is the frozen quantized core, not a fitted
model); not H002 (no probes, no interpolation); not H014/H015
(fingerprint/keys of exact objects, no certified error semantics); not
the PTQ verification literature (closed-form constants, stored
representation, exact downstream machinery).

---

## DATED RESULTS LAYER 2026-11-21 (night): seed battery (a)+(b)+(c) run first-hand — kill does NOT fire; the h-side meaningfulness is NOT yet certified; byte advantage real but THIN

Run: audits/scratch-h018-delta-census/h018_delta_census.py
(output: run-output.txt in the same dir; production path
through exp-024 census.py + exp-054 run_exp054.py; ~2 min).

**(a) ALL PASS.** δ_W/δ_D recomputed through the production entry
point (delta_box) on the 3-net slice (bump-a0-s0, pwl3-a0-s0,
fold-a0-s0), each byte-joined to the frozen run3 (final_mse) and
the stored battery-slice delta_W; the HAND-COMPUTED independent
literal arithmetic (interval-structured transcription of the
frozen §2.3 lemma, a different code path) matches the production
constants EXACTLY on bump-a0-s0; brute exact-grid corroboration
d* ≤ δ_D and d* ≤ 1/16 on every net touched.

**(b) The meaningfulness census (honest outcome).** The 8 W=0
trained nets (trivially separable): all 8 corroborated
(d* ≤ δ_D). The h side: pwl3-a0-s0's witness |H| = 22802741/35651584
≈ 0.64 does NOT clear 8δ_D ≈ 1.078 (nor 8δ_W ≈ 1.883) — the
witness is only a lower bound for h, so the flag is NOT CERTIFIED
EITHER WAY; the true h-vs-8δ flags need the hsup_D census =
exp-054's registered launch (queued behind the serial queue).
rnd-a0-s0: honestly VACUOUS on D (λ96-certified hsup_W = 0, the
D6 boundary case). **Net: NO trained net currently has a certified
MEANINGFUL h-flag** — the record's Support wanted a non-empty
meaningful substratum; the seed outcome leans toward the Weaken
clause (storage/feasibility-only) UNTIL the census runs.

**(c) KILL does not fire:** δ_D > 1 on only 6/36 nets (minority);
the δ_D spread is 0.036–8.23 (two orders of magnitude — a per-net
honesty flag is genuinely load-bearing). FING byte table
(pinned canonical strings, UTF-8): core beats dyadic-exact on
35/36 nets but THINLY (ratio 0.722–1.000, i.e. ≤ 1.38×; one
tie); the δ constants DOMINATE the core's bytes (78–87% — their
long p/q strings under the pinned form; convention-sensitive,
a dated note, not a claim); core LOSES to float64 as expected and
pre-stated (the honest comparator is the dyadic-exact object).

Seed grade. The registered Support/Weaken adjudication waits on
exp-054's census (the hsup_D flags). No FINDING-level claim made.

---

## DATED §29 RE-AUDIT ADJUDICATION LAYER 2026-11-22 (early hours): C-CORE semantics ANTICIPATED by the differential-verification subfield (the scan missed it); H018 repositioned to INFRASTRUCTURE grade — no FINDING

Full re-audit: audits/lambda102-h018-h020-novelty-reaudit/report.md
(λ102, worker) + orchestrator adjudication appended there (ACCEPT
in full; ReluDiff abstract re-verified first-hand by the
orchestrator). Verdicts binding on this record henceforth:

- **C-CORE — ANTICIPATED at the semantics level.** The
  certificate quantity — a certified per-box sup-distance between
  a float-trained net and its rounded/quantized twin — is the
  founding problem of the differential-verification subfield:
  ReluDiff (Paulsen–Wang–Wang, ICSE 2020, arXiv:2001.03662 —
  "differential verification of two closely related networks",
  running example = rounded weights on an input box; its affine
  transformer's two-term recursion IS the §2.3 propagation lemma
  in interval form); NeuroDiff (ASE 2020); DiffRNN (2020);
  Differential Zonotopes (Teuber et al. 2025, incl. the
  coNP-completeness scope for ε-equivalence); and the
  quantization-error-bound line: Cooke–Mo–Xiang 2023 (Definition 1
  IS the δ-tube semantics), QEBVerif (CAV 2023, DRA+MILP,
  verification-grade), Li–Drummond–Duncan 2021 (deterministic
  worst-case SDP bounds incl. fixed-point), Debbas–Goubault–Putot
  2026 (the live zonotopic frontier). **The record's prior-work
  section is corrected by this layer**: the "[A-19]/[A-20]
  certify properties of a fixed net" sentence is TRUE of
  Reluplex/ReluVal/DeepPoly but must NOT be read as leaving the
  net-to-net question open — an entire subfield answers it, and
  the scan missed it by terminology (searched
  "quantization"/"verification", not "differential/equivalence
  verification"). Cooke is re-positioned from "nearest external
  neighbor" to one member of that established line. The
  "deterministic, distribution-free, box-uniform" delta is
  accurate vs the PTQ line only — Li et al. and QEBVerif are
  also deterministic and box-uniform.
- **What survives (NOVEL-AS-COMBINATION, infrastructure):** (i)
  the closed-form EXACT RATIONAL constants (corner sups,
  milliseconds, no solver/interval/MILP/SDP), enabled by the
  exact dyadic rounding model |rat(v)−v| ≤ 1/512 — the semantics
  is anticipated, this mechanism is not; the §2.3 lemma itself is
  classical forward-error analysis and is credited as such; (ii)
  the stored-(core, δ) REPRESENTATION framing feeding exact
  downstream machinery (walls, byte models, certified-class keys)
  — no differential-verification work stores anything; searches
  found no "rational surrogate with certified error" work.
- **C-TRANSFER — ANTICIPATED (pattern) + internal corollary-grade
  constants.** Margin transfer under certified ε-closeness is the
  differential-verification line's standard consumption pattern;
  the d ≤ δ side is textbook; the h/4 − 2δ non-separability bound
  is an internal corollary-grade lemma (no external anticipator
  found, nothing more).
- **C-STORAGE — convention-grade dated note, unchanged.** No
  external exact-vs-float byte-cost anticipator found; the thin
  seed numbers (≤ 1.38×, δ-bytes 78–87% dominant) keep it a note.

**Repositioning adopted:** H018 := an INFRASTRUCTURE bridge at
seed grade — the exact-rational δ-constants that make the frozen
cohort's exact machinery load-bearing w.r.t. the trained float
twins (the exp-054 census rider), plus the (core, δ) storage
convention to be exercised, not claimed. If the exp-054 hsup_D
census ever certifies a MEANINGFUL h-flag on a trained net, the
registrable content is that MEASUREMENT (a first certified
meaningful transfer flag), positioned INSIDE the established
semantics. Binding credit lines (≥3 works + delta, §14/§17,
wherever the δ-tube or corollary is mentioned): ReluDiff 2020
(problem statement + running example; delta: closed-form exact
constants + stored representation); NeuroDiff and/or Differential
Zonotopes (consumption pattern + coNP-completeness scope);
QEBVerif (verification-grade; delta: exact closed form, no
solver); Cooke–Mo–Xiang (Definition-1 semantics); Li–Drummond–
Duncan (deterministic worst-case SDP); Debbas–Goubault–Putot
(live frontier); classical forward-error analysis for the lemma.
Required language: "certified per-box distance to the rounded
twin" always carries "an established verification quantity
(ReluDiff 2020–)"; the constants are claimed only as "the
closed-form exact-rational specialization on the 1/256-grid
dyadic rounding model". No FINDING is registered from H018.
