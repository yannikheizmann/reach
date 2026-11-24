# λ116 (unit 132) — BATCH §29 NOVELTY RE-AUDIT of the four landed wave-4 measurement claims (H022, H023, H026, H027)

**Fired**: 2026-11-21 (afternoon), per
`audits/lambda116-wave4-novelty-reaudit-PROMPT.md`. **Lane**: batch §29
novelty re-audit worker — the four LANDED wave-4 measurement claims,
each carrying a scan-grade novelty verdict with the §29 re-audit debt
explicitly owed in its record. Results PROVISIONAL (§28); the
orchestrator adjudicates.

**Constraints (declared, binding):** read-only on the repo EXCEPT this
directory. No heavy compute (reading + websearch + seconds-scale checks
only). `experiments/exp-042-h008-pocket-tilt` (in flight), the λ115
lane (`audits/lambda115-point-location-PROMPT.md` and any λ115
directory), and the λ117 lane
(`audits/lambda117-wall-repositioning-PROMPT.md` and any λ117
directory) are UNTOUCHABLE. No record, portfolio, or STATE edits (the
orchestrator writes record layers). Websearch results cited with URLs;
in-repo sources quote-checked at their locators; claim ATTRIBUTIONS
verified, not just numbers (the λ106 lesson).

**Discipline (the prompt's binding requirements):** ≥3 nearest works
engaged FIRST-HAND per claim BEFORE any verdict; scan-grade novelty
verdicts are never load-bearing; the different-terminology trap is the
known failure mode — it has now fired FOUR times (H018 δ-tubes → the
differential-verification subfield; H019's math core → Kahlert–Chua;
H020's coarsening → Lyche–Mørken; H021's witness class → BBM Example
11). The wave-4 claims live at measurement/census level where the
nearest literature may use entirely different framings: certified
quantization, saliency/pruning, region counting, representation size.
EXPECT the trap again.

---

## 0. Prompt anchor / garble check (λ100/λ101 lesson; performed BEFORE this skeleton)

Every name, path, and claim in the prompt was checked first-hand
against the repo before this skeleton was written:

- `audits/lambda110-importance-spectrum/report.md` — exists; read IN
  FULL this session. The zero-stratum equivalence (report §9.4
  BAR-ZERO, the λ110 adjudication items 5(a), and
  hypotheses/H022-…md l.35–40): the dᵢ = 0 stratum is 4/112, all four
  parameter-certified, zero function-side-only; LEO's certificate
  domain (Serra–Kumar–Ramalingam 2020) verified in both directions on
  the frozen cohort. ✓ matches the prompt.
- `hypotheses/H022-exact-unit-importance-spectrum.md` — exists (87
  lines, read in full); the §29 debt at l.65 ("§29 re-audit owed
  before any FINDING-level claim"). ✓
- `audits/lambda111-resolution-ladder/report.md` — exists; read IN
  FULL. BAR-HEADROOM fires: r(N) ≤ 64 on 44/45 frozen exp-024 nets
  (§8.2); the 2–6 bits/weight headroom statement (histogram 2:10 →
  64:7; median at the 5–6 bits/weight boundary); the closed-form
  r_cf ladder saturating (≥ 256 on 26/45, ∞ on 10/45 — the
  "closed-form constants conservative" datum, §8.4).
  `hypotheses/H023-certified-resolution-ladder.md` read in full; §29
  debt at l.50. ✓ matches the prompt.
- `audits/lambda114-stratum-atlas/report.md` — exists; read IN FULL.
  BAR-PREDICT fires: build-fails 31× concentrated (P2A 80/183 = 43.7%),
  census-incompletes 5.8×/5.2× (P2A/P2B), the flat-rich base-rate
  composition decomposition (0.4819 decomposes 0.832→structural
  zeros; λ105 enrichment largely composition).
  `hypotheses/H026-degeneracy-stratum-atlas.md` read in full; §29 debt
  at l.70. ✓ matches the prompt.
- `audits/lambda112-bytes-sc1-census/report.md` — exists; read IN
  FULL. The closing datum: bytes_SC1 85–180 (median 141) vs
  bytes_region 304–904 (median 656); per-net ratio 0.175–0.306, median
  0.211; SC1 < region 28/28; convention-stable under A-UNI16.
  `hypotheses/H027-bytes-sc1-census.md` read in full; §29 debt at
  l.56. ✓ matches the prompt ("SC1 ≈ 21% of region bytes, uniform
  28/28" quote-checks exactly against the record).
- The four-trap history quote-checked: λ113 report adjudication ("FOUR
  would-be FINDINGs … H018 δ-tubes → differential verification; H019
  → Kahlert–Chua; H020 → Lyche–Mørken; H021 → BBM Ex 11") ✓.
- The λ106 lesson locator ("verify the COHORT ATTRIBUTION / claim
  ATTRIBUTIONS, not just numbers") ✓ (λ113 §1 records it at
  audits/lambda106-adversarial-review-chain/report.md l.204).
- QEBVerif: named in the prompt as "threshold certificate, not
  minimal grid — verify the distinction holds" — this is a claim to
  VERIFY during the engagement (H023 plan, below), not a verified
  fact yet; recorded as an open engagement obligation.
- λ115/λ117 lanes: prompt files exist
  (`audits/lambda115-point-location-PROMPT.md`,
  `audits/lambda117-wall-repositioning-PROMPT.md`); no λ115/λ117 work
  directories were touched by this lane and none will be.
- Dating: env date 2026-11-21; the prompt is dated 2026-11-21
  afternoon — consistent. All layers below dated 2026-11-21.

No garbled names found. One precision note recorded: the prompt's
H022 phrase "the spectrum instrument itself (exact, data-free,
closed-form per net)" matches the λ110 record's "seconds per net,
exact, two-engine" instrument; "closed-form" is the lane's shorthand
for the exact refined-vertex sup computation (no sampling) — recorded,
not treated as a defect.

---

## 1. The four claims under audit (frozen statements, each verified against its record IN FULL)

### 1.1 H022 — the exact unit-deletion importance spectrum σ(N) and the zero-stratum equivalence

**The measurement-level claim under audit** (per
hypotheses/H022-…md + λ110 report §9.4 + the adjudication):

1. **The zero-stratum EQUIVALENCE:** LEO's exact-equality certificate
   domain is EXACTLY the dᵢ = 0 boundary of the exact unit-deletion
   importance spectrum σ(N) — proven BOTH directions on the frozen
   cohort (every dᵢ = 0 is parameter-certified; every
   parameter-certifiable dead unit gives dᵢ = 0; zero
   function-side-only zeros on the primary cohort).
2. **The spectrum instrument:** σ(N) := the exact per-unit deletion
   sup-distances dᵢ := sup_B |f − f₋ᵢ| (frozen LEO row+column
   deletion convention), computed EXACTLY (Fractions, refined-vertex
   reduction of the common refinement of the two arrangements — no
   sampling), data-free, seconds per net, two-engine verified.

**Nearest works (per the prompt):** LEO (Serra–Kumar–Ramalingam —
deletion/collapse certificates); the pruning-saliency literature
(Molchanov et al. and successors — statistical saliency vs exact
sup-distance); any exact-equality-deletion line.

### 1.2 H023 — the certified resolution ladder r(N)

**The measurement-level claim under audit** (per
hypotheses/H023-…md + λ111 report §8):

1. **The ladder:** r(N) := the minimal quantization grid 1/g (g ∈
   {2,…,256}) whose exact two-face certification (realized exact
   drift d*_g ≤ the closed-form δ_D-tube constant ∧ d*_g ≤ the frozen
   G-2 gate 1/16) still holds — a per-net storage invariant with a
   certificate (the exact-arithmetic answer to the PTQ bits
   question).
2. **The headroom measurement:** r(N) ≤ 64 on 44/45 frozen exp-024
   nets — the exact certification survives grids 2–6 bits/weight
   coarser than the 1/256 training convention (median at the 5–6
   bits/weight boundary).
3. **The conservative-constants datum:** the closed-form ladder r_cf
   saturates at training resolution (r_cf ≥ 256 on 26/45, ∞ on 10/45)
   where the realized-drift certification has bits of headroom —
   H018's closed-form constants are conservative on this cohort, not
   tight.

**Nearest works (per the prompt):** the PTQ literature (any
per-network certified bit-width result — integer-quantization
verification lines, "bit-width certification", quantized-network
verification like QEBVerif and successors — engage ≥ 2 first-hand);
QEBVerif specifically (threshold certificate, not minimal grid —
verify the distinction holds).

### 1.3 H026 — the degeneracy stratum atlas

**The measurement-level claim under audit** (per
hypotheses/H026-…md + λ114 report):

1. **The atlas:** the two-level poset of coincidence-profile types
   T(N) := (L1(N), states(N)) joined with exact-machinery failure
   censuses (the six machinery-safety classes M(N) × the λ105 census
   strata) at UNIVERSE scale (the frozen 10,000-net stream).
2. **The PREDICT result:** build-fails concentrate 31× in P2A (and
   GLUE, 28×; 140/140 flagged); census-incompleteness runs 5.8×/5.2×
   the universe rate on P2A/P2B (substantially a certification-depth
   effect); the flat-rich base rate 0.4819 DECOMPOSES by profile type
   (0.832 on fully-live generic/DUP types down to mechanistic
   structural zeros) — the λ105 2.07× cohort enrichment is largely a
   COMPOSITION effect.

**Nearest works (per the prompt):** the degenerate-structure /
loss-surface-degeneracy literature (does ANY source join
parameter-level coincidence profiles with exact-machinery failure
modes as a census?); the "neural network verification hardness" lines
(do any correlate input/parameter degeneracy with verifier failure?).

### 1.4 H027 — the bytes_SC1 census

**The measurement-level claim under audit** (per
hypotheses/H027-…md + λ112 report):

1. **The census:** the byte cost of a canonical global form (the
   SC1-normalized Kahlert–Chua global form, the λ103 convention,
   under the pinned FING encoding) vs a region table (the frozen
   exp-018 region-representation byte model) on a frozen NN cohort
   (the exp-038 28-net LCG cohort), with exact machinery, encoding
   sensitivity reported (A-UNI16 convention-stability).
2. **The closing datum:** the canonical form is UNIFORMLY leaner than
   the region representation — 28/28, per-net ratio 0.175–0.306,
   median 0.211 (SC1 ≈ 21% of region bytes), margin tracking
   complexity; convention-stable under A-UNI16.

**Nearest works (per the prompt):** Kahlert–Chua themselves; the
linear-region-counting literature's size discussions;
exact-representation compilation lines.

---

## 2. Engagement plans (≥3 nearest works FIRST-HAND per claim; the different-terminology trap expected at every step)

### 2.1 H022 plan

1. **LEO (Serra–Kumar–Ramalingam, arXiv:1905.11428 / 2001.00218)** —
   fetch the primary text first-hand THIS lane (the in-repo λ113/λ110
   engagements are context, not substitutes): does LEO anywhere STATE
   or prove the function-side equivalence (unit exactly-equal-deletable
   ⟺ deletion sup-distance 0)? Does LEO compute or rank ANY nonzero
   deletion importance exactly (the d > 0 spectrum)?
2. **Molchanov et al. 2017 (pruning saliency) + successors** — engage
   ≥2 of {Molchanov et al., LeCun OBD 1990, Hassibi–Stork OBS 1992,
   Lee et al. SNIP, Yu et al. "Combinatorial Brain Surgeon" ICML 2022}
   first-hand: does ANY compute an EXACT sup-distance of a unit
   deletion (data-free), or an exact-equality-deletion spectrum?
   CBS in particular (weights that cancel one another — the
   verification-based pruning line) is the nearest
   different-terminology candidate: does it measure per-deletion
   exact distances on a cohort, or decide equivalence of selected
   candidates only?
3. **The different-terminology sweep:** "exact pruning certificate",
   "lossless pruning", "dead unit identification", "differential
   verification of deletion pairs" (the λ102 line: ReluDiff etc.
   verify GIVEN pairs — re-check whether any constructs DELETION
   spectra), "sensitivity analysis exact sup". Question: does any
   source make the MEASUREMENT — a per-unit exact deletion
   sup-distance spectrum, data-free, exact arithmetic, on a defined
   cohort, with the zero stratum cross-checked against certificates?

### 2.2 H023 plan

1. **QEBVerif** — locate + fetch first-hand: verify the prompt's
   claimed distinction (threshold certificate, not minimal grid)
   at the primary source. What exactly is certified, for what
   quantization, at what granularity (per-net bit-width or a bound
   for a given quantization)?
2. **The quantized-network verification line — engage ≥2 first-hand:**
   candidates: verification of quantized/binarized networks
   (Narodytska et al. 2018 binarized; integer-arithmetic verification
   lines), certified bit-width results ("how many bits are needed"
   with a certificate), fixed-point/rounding-error analysis of NN
   implementations. Question: does ANY source define a per-net
   MINIMAL grid/bitr-width certified exactly (the ladder object
   r(N)), or a measured certified-headroom-below-training-resolution
   census?
3. **The PTQ literature** (Gholami et al. survey; GPTQ; the classical
   quantization-error-bound lines): confirm first-hand that the PTQ
   line's bits answers are approximate/empirical (accuracy-parity,
   not exact certification) — and check for any EXCEPTion (an
   exact-arithmetic PTQ-error bound with a per-net minimal grid).
4. **The different-terminology sweep:** "round-off error bound",
   "worst-case quantization error", "certified quantization",
   "bit-width certification", "fixed-point neural network error
   analysis" (including any classical 1990s finite-precision line).

### 2.3 H026 plan

1. **The degenerate-structure / loss-surface-degeneracy literature —
   engage ≥2 first-hand:** candidates: Petersen–Raslan–Schwetlick
   NeurIPS 2019 (parametrization degeneracy; in-repo [Pet-19]
   scan-grade), GLR-23 ICML 2023 (hidden symmetries; in-repo
   λ113-verified text — re-verify the H026-relevant points from the
   primary), the loss-landscape degeneracy lines (e.g., symmetries →
   mode connectivity). Question: does ANY source JOIN
   parameter-level coincidence profiles WITH exact-machinery failure
   modes as a CENSUS at family/universe scale?
2. **The verification-hardness lines — engage ≥2 first-hand:**
   candidates: empirical hardness of NN verification (what makes
   verification hard — input-region or architectural correlates),
   exact-region-enumeration degeneracy discussions (Masden 2025;
   the arXiv:2505.16716 counting-complexity survey; GL-22
   transversality — the "non-generic strata deferred" datum),
   degenerate-arrangement algorithm failure discussions (the
   counting/enumeration algorithms' degenerate-case treatment).
   Question: does ANY source CORRELATE degeneracy (parameter
   coincidence) with verifier/enumerator FAILURE rates as a measured
   census?
3. **The different-terminology sweep:** "symmetry causes verifier
   failure", "degenerate activation patterns enumeration cost",
   "non-generic arrangements algorithms", "singular hyperplane
   arrangements neural networks".

### 2.4 H027 plan

1. **Kahlert–Chua ERL M89/32** — the in-repo verified text (temp
   path recorded in λ113 §1; verified present there this programme);
   read the SIZE/complexity statements first-hand (their own
   representation-size comparisons, the canonical form's
   compactness claims, any byte/term-count accounting vs per-region
   forms). Question: does Kahlert–Chua (or the journal versions /
   the Tarela/complete-representation successors) MEASURE the byte
   cost of the global form vs a region/cell table on a defined
   cohort?
2. **The linear-region-counting / exact-enumeration literature's size
   discussions — engage ≥2 first-hand:** candidates: the exact
   enumeration line's storage/memory reporting (Drammis et al.
   arXiv:2403.00860; the parx library; Serra et al. 2018; the
   counting-complexity survey arXiv:2505.16716), SyReNN's
   representation-size treatment, OpenBox's LLC size claims.
   Question: does any compare representation SIZES (bytes/terms) of
   a GLOBAL canonical form vs a REGION TABLE on the same nets with
   exact arithmetic?
3. **Exact-representation compilation lines:** knowledge-compilation
   size theory (Darwiche–Marquis; ADD/AADD; Linear Decision
   Diagrams for PWL) as the nearest size-comparison precedent family.
   Question: does any carry out the census on NN cohorts?

---

## 3. PRE-REGISTERED BOTH-WAY BARS (FROZEN AT THIS COMMIT — declared before ANY engagement; both falsifiable; per claim)

The bars below are frozen verbatim from the task's discipline,
specialized to each claim's measurement-level claim (§1). They are
read EXACTLY as frozen, never re-worded. Scan-grade verdicts in the
records are not load-bearing; only first-hand engagement is.

### 3.1 H022 bars

- **BAR-NOVEL (H022):** no engaged source makes the measurement —
  i.e., no source computes a per-unit exact deletion sup-distance
  spectrum dᵢ = sup|f − f₋ᵢ| (exact arithmetic, data-free, on a
  defined cohort), and no source states/proves the zero-stratum
  equivalence (the dᵢ = 0 boundary of such a spectrum is exactly the
  exact-equality-deletion certificate domain, both directions) → the
  H022 measurement-level claim (zero-stratum equivalence + spectrum
  instrument + cohort census) survives its §29 gate (recorded; the
  claim becomes citable as FINDING-eligible per the scope rules).
- **BAR-ANTICIPATED (H022):** some engaged source makes the
  measurement (under any terminology — e.g., an exact per-unit
  deletion distance, a certified-deletion spectrum, a
  zero-importance ⟺ certificate equivalence) → record the locator
  verbatim; the H022 record repositions with credit.
- **BAR-PARTIAL (H022):** partial coverage (e.g., a source computes
  exact per-unit deletion distances without the equivalence; or
  states the zero ⟺ certificate direction only; or the differential-
  verification line bounds deletion pairs without a spectrum/census)
  → record exactly what is and is not covered; scope accordingly (the
  λ103/λ113 precedent).

### 3.2 H023 bars

- **BAR-NOVEL (H023):** no engaged source defines or measures a
  per-net minimal certified quantization grid (a ladder r(N): the
  coarsest grid whose exact certification still holds) or a
  certified-headroom-below-training-resolution census, under any
  terminology → the H023 measurement-level claim (r(N) + the 44/45
  headroom census + the conservative-constants datum) survives its
  §29 gate.
- **BAR-ANTICIPATED (H023):** some engaged source makes the
  measurement (a per-net certified minimal bit-width/grid, a
  certified PTQ-headroom census, or an exact-arithmetic
  quantization-error ladder) → record the locator verbatim; the H023
  record repositions with credit.
- **BAR-PARTIAL (H023):** partial coverage (e.g., a source certifies
  a quantization-error THRESHOLD for a GIVEN grid — the QEBVerif
  class — without minimality/laddering; or an empirical PTQ bit
  selection with exact verification of one point; or worst-case
  error bounds without the per-net realized-drift face) → record
  exactly what is and is not covered; scope accordingly.

### 3.3 H026 bars

- **BAR-NOVEL (H026):** no engaged source joins parameter-level
  coincidence profiles with exact-machinery failure modes as a
  census (at universe/family scale), and none correlates degeneracy
  with verifier/enumerator failure rates as a measured census → the
  H026 measurement-level claim (the atlas + the PREDICT result + the
  composition decomposition) survives its §29 gate.
- **BAR-ANTICIPATED (H026):** some engaged source makes the
  measurement (a coincidence/degeneracy-stratum × machinery-failure
  census, or a measured degeneracy→verifier-failure correlation)
  → record the locator verbatim; the H026 record repositions with
  credit.
- **BAR-PARTIAL (H026):** partial coverage (e.g., a source counts
  degenerate strata without machinery-failure columns; or discusses
  degeneracy as a verification obstacle without a measured census;
  or correlates OTHER structural properties with hardness) → record
  exactly what is and is not covered; scope accordingly.

### 3.4 H027 bars

- **BAR-NOVEL (H027):** no engaged source measures the byte/size
  cost of a canonical global PWL form vs a region table on a defined
  NN cohort (with exact machinery and encoding sensitivity) → the
  H027 measurement-level claim (the bytes_SC1 census, 28/28 uniform
  ratio, convention-stability) survives its §29 gate.
- **BAR-ANTICIPATED (H027):** some engaged source makes the
  measurement (a byte or term-count census global-form-vs-region-
  representation on the same nets) → record the locator verbatim;
  the H027 record repositions with credit.
- **BAR-PARTIAL (H027):** partial coverage (e.g., asymptotic
  size/complexity comparisons between PWL representation families
  without a cohort census; storage costs reported for region
  enumeration without a global-form comparison; size theory for
  Boolean compilation without NN instantiation) → record exactly
  what is and is not covered; scope accordingly.

---

## 4. VERDICTS (dated 2026-11-21, read against the frozen bars of §3 only)

**PROVISIONAL per §28 — the orchestrator adjudicates.** Every
verdict below rests on the FIRST-HAND engagements of this lane
(dated layers §4.1–§4.4; URLs recorded); scan-grade verdicts from
the records were used only to PICK candidates, never to carry a
verdict (the λ106 discipline: attributions verified at the primary
sources, not just numbers).

### 4.1 H022 — VERDICT: **BAR-NOVEL (H022) — the §29 gate is PASSED**

**First-hand engagements (2026-11-21):**

1. **LEO — Serra–Kumar–Ramalingam** (arXiv:2001.00218, full text,
   fetched this lane): certificates for exact-equality deletions
   (stability/merging/folding — deleting certified units preserves
   the function exactly). LEO computes NO nonzero deletion
   distances, NO per-unit sup-distance spectrum, and states NO
   both-directions equivalence between a dᵢ = 0 stratum and the
   certificate domain (the concept dᵢ does not exist in LEO).
2. **Kumar–Serra–Ramalingam, "Equivalent and Approximate
   Transformations"** (arXiv:1905.11428, full text, fetched this
   lane): "approximation" there means exact agreement OUTSIDE A
   TUBE (a per-pair radius), not a per-unit deletion sup-distance
   spectrum. The different-terminology candidate was checked
   first-hand and DID NOT FIRE.
3. **ReLU-Stability** (arXiv:2102.07804, primary abstract this
   lane): stable-neuron identification line — no spectrum, no
   deletion-distance instrument.
4. **Combinatorial Brain Surgeon** (arXiv:2203.04466, primary
   abstract this lane): OBS-style quadratic-model heuristic for
   cancelling weight groups — candidate selection, not exact
   per-deletion sup-distances on a cohort.
5. **Molchanov et al. 2017** (arXiv:1611.06440, primary abstract
   this lane): statistical saliency estimates — explicitly not
   exact sup-distances.
6. **Different-terminology sweep** (2026-11-21): "spectrum" in the
   pruning literature means WEIGHT-MATRIX spectra (e.g.
   arXiv:2307.08982 "Neural Network Pruning as Spectrum Preserving
   Process"; spectral-pruning lines) — a different object. The
   differential-verification line (ReluDiff/NeuroDiff class, the
   λ102 home) verifies GIVEN deletion pairs; no source constructs
   a deletion SPECTRUM. No source found computing exact per-unit
   deletion distances data-free with exact arithmetic.

**Adjudication against the frozen bars:** no engaged source
computes a per-unit exact deletion sup-distance spectrum
(exact arithmetic, data-free, on a defined cohort), and no source
states/proves the zero-stratum equivalence in both directions
→ **BAR-NOVEL (H022) fires; the measurement-level claim (the
zero-stratum equivalence + the spectrum instrument + the 4/112
cohort census) survives its §29 gate.**

**Residual partial coverage, recorded per BAR-PARTIAL (H022)'s
text:** LEO proves the certificate ⟹ exact-deletion direction in
its own terminology (the frozen BAR-PARTIAL example "states the
zero ⟺ certificate direction only"); KSR bounds agreement of given
deletion/collapse pairs outside a tube; the differential-
verification line bounds GIVEN pairs without a spectrum/census.
Covered: the certificate face of the zero stratum (one direction).
NOT covered: the exact nonzero spectrum, the dᵢ = 0 ⟹ certificate
direction, the both-directions JOIN, the zero
function-side-only-zeros datum, the cohort census. Scoping: any
FINDING-level statement credits LEO for the certificate face (the
H022 record already does) and carries the spectrum + join + census
as the new measurement.

### 4.2 H023 — VERDICT: **BAR-NOVEL (H023) — the §29 gate is PASSED**

**First-hand engagements (2026-11-21):**

1. **QEBVerif** (Zhang–Song–Sun, CAV 2023, arXiv:2212.02781, full
   text via saved fetch): Definition 3 takes the quantization AND
   the error bound ε as INPUTS and certifies a sound+complete
   THRESHOLD for that GIVEN grid; the minimal bit-width appears
   only as prospective motivation prose. **The prompt's claimed
   distinction is VERIFIED at the primary source** (the §0
   engagement obligation is discharged).
2. **Quadapter — "Certified Quantization Strategy Synthesis for
   Neural Networks"** (Zhang, Chen, Song, Sun, Dong, FM 2024,
   LNCS 14933 pp. 343–362, doi:10.1007/978-3-031-71162-6_18,
   open-access PDF, full text this lane — the strongest
   anticipation candidate found): "we identify the minimal
   bit-width for each layer" (contributions, p.345). Verified
   first-hand: the minimality is PER-LAYER and PROPERTY-RELATIVE
   (w.r.t. a robustness ball or backdoor property ⟨I,O⟩), and the
   certificate is an OVER-APPROXIMATE soundness check (DeepPoly
   reachable region ⊆ MILP under-approximated preimage; Algorithm
   1; Theorem 2) that returns UNKNOWN on failure — i.e., the found
   bit-widths are conservative upper bounds relative to one
   property, not an exact per-net grid ladder. Table 2 reports
   AVERAGE per-layer bit-widths over 250 property-tasks per net.
   No ladder over {2,…,256}, no realized-exact-drift constants, no
   cohort census, no training-resolution convention. The
   different-terminology candidate DID NOT FIRE.
3. **Giacobbe–Henzinger–Lechner, "How Many Bits Does it Take to
   Quantize Your Neural Network?"** (TACAS 2020, LNCS 12079
   pp. 79–97, open-access PDF, full text this lane — a title-level
   trap candidate): their bits answers are EMPIRICAL and
   property-relative (Table 4: 90% standard accuracy at 7 bits,
   comparable robust accuracy at 9 bits — ONE 890-neuron MNIST
   net); their method is a complete bit-precise SMT verification of
   a GIVEN quantization, not a minimal-grid synthesis; and their
   Sec. 3 non-monotonicity theorem (robustness is non-monotonic in
   the number of bits) actively cuts against any property-relative
   "minimal bits" ladder — a datum that SHARPENS the distinctness
   of r(N) as a storage invariant certified by realized drift.
   The trap DID NOT FIRE.
4. **Aster — "Sound Mixed Fixed-Point Quantization of Neural
   Networks"** (Lohar, Jeangoudoux, Volkova, Darulova, ACM TECS
   22(5s):136 = EMSOFT 2023, open PDF at pure.mpg.de, full text +
   targeted greps this lane): MILP-based sound minimization of the
   number of bits subject to a USER-PROVIDED error bound ε (their
   benchmarks choose uniform ε ∈ {1e-3, 1e-5} across all nets);
   the constraints "soundly over-approximate the true roundoff
   errors" (their Theorem statement) — conservative, per-operation
   mixed precision, cost = bits/machine cycles, reference = the
   idealized real-valued implementation. No ladder object, no
   headroom census, no per-net realized-drift face. This is
   verbatim the frozen BAR-PARTIAL (H023) class "worst-case error
   bounds without the per-net realized-drift face".
5. **CEG4N** (Matos Jr., Bessa, Manino, Song, Cordeiro, NSV/FoMLAS
   2022, LNCS 13466 pp. 29–45; Springer landing page first-hand:
   abstract + appendices A.1–A.4; body paywalled): genetic-algorithm
   search over per-layer bit-width combinations (52 options/layer,
   App. A.4) with ESBMC equivalence verification of the C
   implementations (App. A.2–A.3; the verified property is
   output/Top-1 equivalence per Quadapter's independent related-work
   characterization). A feasible-STRATEGY search — no certified
   minimality, no ladder, no census.
6. **Huang et al., δ-equivalence of NN quantization** (SAIV 2024,
   abstract): verify-a-GIVEN-pair class.
7. **PTQ line confirmation** (plan item 3): GPTQ (arXiv:2210.17323,
   abstract): 3–4 bits/weight with "negligible accuracy
   degradation" — empirical accuracy-parity; Gholami et al. survey
   (arXiv:2103.13630, abstract): quantization "to minimize the
   number of bits required and also maximize accuracy" — the
   accuracy-parity framing; Zhang–Zhou–Saab GPFQ (arXiv:2201.11113,
   abstract): provable DISTRIBUTIONAL relative-square-error bounds
   decaying in over-parametrization + ImageNet accuracy — no exact
   per-net minimal grid. Classical finite-precision line (per the
   stochastic-rounding survey line; Höhfeld–Fahlman 1992
   probabilistic rounding): statistical error analysis, not
   certified minimal grids. NO EXCEPTION found: no PTQ-line source
   produces an exact-arithmetic per-net minimal certified grid.

**Adjudication against the frozen bars:** no engaged source defines
or measures a per-net minimal certified quantization grid (a
ladder r(N): the coarsest grid whose EXACT two-face certification
holds) or a certified-headroom-below-training-resolution census,
under any terminology → **BAR-NOVEL (H023) fires; the
measurement-level claim (r(N) + the 44/45 headroom census + the
conservative-constants datum) survives its §29 gate.**

**Residual partial coverage, recorded per BAR-PARTIAL (H023)'s
text:** (i) the QEBVerif/Huang threshold-for-a-GIVEN-grid class
(frozen example 1 — verified first-hand); (ii) Giacobbe et al.'s
empirical bits answers with exact verification of given points +
the non-monotonicity datum, and CEG4N's GA bit-search with
equivalence verification of points (frozen example 2 class);
(iii) Aster's sound min-bits for a user-given ε (frozen example
3); (iv) Quadapter's per-layer, property-relative,
abstract-interpretation-sound bit minimization (the synthesis
class). NOT covered by any of them: exact (non-conservative)
certification, a per-net ladder over a fixed grid set,
whole-domain realized drift against frozen closed-form constants,
and a cohort headroom census below a training-resolution
convention. Scoping: FINDING-level statements position r(N)
against the verified-quantization line (QEBVerif and successors)
and the sound-precision-synthesis line (Aster, Quadapter, CEG4N),
with the three distinguishing faces stated explicitly.

### 4.3 H026 — VERDICT: **BAR-NOVEL (H026) — the §29 gate is PASSED**

**First-hand engagements (2026-11-21):**

1. **GLR-23 — "Hidden Symmetries of ReLU Networks"** (Grigsby,
   Lindsey, Rolnick, ICML 2023, PMLR v202, full PDF fetched this
   lane): proves existence of hidden-symmetry-free parameter
   settings for wide-enough architectures (Theorem 4.1), four
   mechanisms for hidden symmetries (incl. Proposition 5.1: image
   of the domain contained in a positive-codimension subspace ⟹
   next-layer ambiguity), and EMPIRICALLY estimates the functional
   dimension / probability of no hidden symmetries at
   initialization across architectures (probability of no hidden
   symmetries → 0 with depth; → 1 with width+input dimension).
   This is a degeneracy census WITHOUT machinery-failure columns —
   the frozen BAR-PARTIAL (H026) example-1 class verbatim. Their
   §2, read first-hand, also covers the loss-landscape/
   mode-connectivity degeneracy lines (Kuditipudi; Brea;
   Entezari/Ainsworth: permutation symmetries → loss-landscape
   connectivity) — no machinery failure anywhere.
2. **GL-22 — "On Transversality of Bent Hyperplane Arrangements and
   the Topological Expressiveness of ReLU Neural Networks"**
   (Grigsby & Lindsey 2022, par.nsf.gov/servlets/purl/10335481,
   full PDF this lane): defines generic/transversal networks and
   proves "Almost all ReLU neural networks are generic and
   transversal" (Theorem 3) — full-measure genericity. The
   NONGENERIC strata are EXCLUDED by assumption, never censused,
   never joined to any machinery's failure modes. (The λ114
   "non-generic strata deferred" datum is confirmed first-hand.)
3. **Masden 2025 — "Algorithmic Determination of the Combinatorial
   Structure of the Linear Regions of ReLU Neural Networks"**
   (SIAM 2025 / arXiv:2207.07696, full PDF this lane): numerically
   stable sign-sequence algorithm for the canonical polyhedral
   complex (polynomial in intermediate neurons, exponential in
   input dimension); empirics on low-input-dim nets at
   initialization (decision-boundary topology vs width/depth).
   Degeneracy appears only as sign-boundary cases inside the
   algorithm design; no degeneracy-strata census, no machinery-
   failure columns.
4. **König et al. — "Critically Assessing the State of the Art in
   Neural Network Verification"** (JMLR 25 (2024), full PDF this
   lane): large empirical census of VERIFIER PERFORMANCE across
   VNN-COMP benchmarks — categorization of benchmarks by verifier
   compatibilities, complementarity of verifier strengths,
   difficulty/diversity methodology for benchmark SETS. The
   correlates are architecture/nonlinearity/property/dataset
   classes — NO parameter-coincidence or degeneracy columns: the
   frozen BAR-PARTIAL (H026) example "correlates OTHER structural
   properties with hardness" verbatim. No degeneracy→failure
   census.
5. **Stargalla–Hertrich–Reichman — "The Computational Complexity of
   Counting Linear Regions in ReLU Neural Networks"**
   (arXiv:2505.16716, NeurIPS 2025 conference + v4, HTML
   first-hand this lane): six non-equivalent definitions of linear
   regions; #P-hardness of exact counting already at one hidden
   layer (Theorem 4.2); NP-hardness and strong hardness-of-
   approximation at depth ≥ 2 (Sec. 5); PSPACE algorithms
   (Sec. 6). Degeneracy is handled as DEFINITIONAL subtlety
   (low-dimensional slices — the Zanotti examples; coincident-
   hyperplane cancellation checks inside the Theorem 4.1 proof) —
   complexity theory, not a measured census, no failure columns.
6. **Berner–Elbrächter–Grohs — "How degenerate is the
   parametrization of neural networks with the ReLU activation
   function?"** (NeurIPS 2019, arXiv:1905.09803, primary abstract
   this lane): parametrization degeneracy via inverse stability of
   the realization map — pathologies preventing inverse stability;
   a restricted parametrization space restoring it for SHALLOW
   nets; optimization consequences. Training-theoretic; no census,
   no machinery at all.
   **ATTRIBUTION CATCH (the λ106 lesson firing):** the in-repo
   scan entry `knowledge/sources.md` l.278 labels this paper
   "[Pet-19] Petersen, Raslan & Schwetlick" — the authors at the
   primary source are **Julius Berner, Dennis Elbrächter, Philipp
   Grohs** (verified first-hand at arXiv:1905.09803).
   Petersen–Raslan–(Voigtlaender)'s actual line is the topological
   properties of the function set (arXiv:1806.08459). Recorded for
   the orchestrator; `knowledge/sources.md` is outside this lane's
   write scope (read-only), so no correction was made there.

**Adjudication against the frozen bars:** no engaged source joins
parameter-level coincidence profiles with exact-machinery failure
modes as a census (at universe/family scale), and none correlates
degeneracy with verifier/enumerator failure rates as a measured
census → **BAR-NOVEL (H026) fires; the measurement-level claim
(the two-level atlas + the 31×/GLUE-28×/140-140 PREDICT result +
the 5.8×/5.2× census-incomplete rates + the 0.4819 composition
decomposition on the 10,000-net stream) survives its §29 gate.**

**Residual partial coverage, recorded per BAR-PARTIAL (H026)'s
text:** GLR-23 counts/estimates degeneracy strata (hidden-symmetry
probability, functional dimension) WITHOUT machinery-failure
columns (frozen example 1); König et al. correlate verifier
performance with OTHER structural properties (frozen example 3);
GL-22 and the counting survey treat degeneracy by exclusion and
definitional subtlety without a measured census (frozen example
2); Berner–Elbrächter–Grohs analyze parametrization degeneracy
with no machinery. NOT covered anywhere: the JOIN (coincidence-
profile type T(N) × machinery-safety class M(N) / λ105 census
stratum, at universe scale), the build-fail concentration, the
census-incompleteness multipliers, and the composition
decomposition. Scoping: FINDING-level statements credit GLR-23
and GL-22 for the degeneracy/genericity taxonomy (the P2A/P2B/DUP
profile types live in their world) and König et al. for the
verifier-performance census methodology, and carry the JOIN as
the new measurement.

### 4.4 H027 — VERDICT: **BAR-NOVEL (H027) — the §29 gate is PASSED**

**First-hand engagements (2026-11-21):**

1. **Kahlert–Chua ERL M89/32** (the in-repo verified text at the
   λ113 §1 temp path; size statements read first-hand this lane):
   l.84–104 — the canonical representation "gains an extra
   advantage compared to a conventional PWL description … These
   superior properties emerge primarily from the compact form …
   a canonical representation may be interpreted as the minimal
   formulation which makes full use of the 'parametric degrees of
   freedom', i.e., no more parameters than necessary appear … the
   relatively small number of terms involved are … highly
   desirable for a computer"; the contrast object is NAMED at
   l.281–282: the "conventional representation, where for every
   single region the function is given separately, e.g., as a
   table of matrices"; l.284–288: "the complete canonical
   representation contains the minimal number of parameters. All
   redundancy resulting from the continuity … is already absorbed
   in the functional form." Verified: these are THEORETICAL
   parametric-minimality CLAIMS plus the named region-table
   contrast — NO byte measurement, no cohort, no encoding
   sensitivity anywhere in the paper.
2. **Drammis et al.** (arXiv:2403.00860, full PDF this lane):
   parallel exact cell enumeration (>100M cells on EMNIST-scale
   nets); "output size" = the number of enumerated cells (its
   linear relationship with runtime is what is studied); no
   representation byte comparison of any kind.
3. **OpenBox** (Chu et al., KDD 2018, author PDF, §4 first-hand
   this lane): a PLNN has k_N potential configurations and "the
   number of local linear classifiers in M is much less than k_N"
   (§4, l.340–346 of the extracted text); Algorithm 1 computes the
   ACTIVE LLC subset over the training instances in time
   O(|D_train|·d); empirical LLC counts per model (their Table 3).
   LLC counting + on-demand enumeration — no byte census, no
   global-form comparison.
4. **SyReNN** (Sotoudeh–Thakur, arXiv:1908.06223, full PDF this
   lane): the symbolic representation is the restriction f↾X
   decomposed into finitely many polytope/affine-map pieces over a
   restriction domain of interest; applications to verification,
   patching, interpretation. Representation SIZE appears as
   piece/segment counts; no size comparison against a global
   canonical form.
5. **Darwiche–Marquis, "A Knowledge Compilation Map"** (JAIR
   17:229–264 (2002), full PDF via reasoning.cs.ucla.edu this
   lane): the succinctness theory — Definition 3.1 ("at least as
   succinct" = polynomial-size compilability) and the cross-
   ranking (Proposition 3.1): asymptotic representation-size
   theory among Boolean compilation languages. NO NN
   instantiation, no cohort byte census.
6. **RRS 2019** (Robinson–Rasheed–San, arXiv:1910.03879): engaged
   via the in-repo orchestrator's 2026-11-21 first-hand
   adjudication (`knowledge/sources.md` l.279 — per-region naive
   full H-representation + full affine matrix per region, no
   storage quantification); consistent with this lane's verdict;
   not re-fetched (context engagement, not load-bearing here).
7. **Successor-school sweep** (2026-11-21): the Kahlert–Chua
   successor / MIP-formulation lines (e.g., Keha–Farias, "Models
   for representing piecewise linear cost functions") compare MIP
   FORMULATION sizes (binaries/constraints), not representation
   byte costs on NN cohorts. No byte-cost census found.

**Adjudication against the frozen bars:** no engaged source
measures the byte/size cost of a canonical global PWL form vs a
region table on a defined NN cohort (with exact machinery and
encoding sensitivity) → **BAR-NOVEL (H027) fires; the
measurement-level claim (the bytes_SC1 census, 28/28 uniform
ratio, median 0.211, A-UNI16 convention-stability) survives its
§29 gate.**

**Residual partial coverage, recorded per BAR-PARTIAL (H027)'s
text:** Kahlert–Chua's parametric-minimality CLAIMS against the
NAMED region-table contrast, without measuring (frozen example 1
— theoretical/asymptotic size claims without a cohort census);
Drammis/OpenBox/SyReNN report region/cell/segment counts and
enumeration costs without a global-form comparison (frozen
example 2); Darwiche–Marquis give succinctness theory for Boolean
compilation without NN instantiation (frozen example 3); RRS
2019's per-region store is the byte-expensive form without
quantification. NOT covered anywhere: a pinned-encoding byte
census of global-form vs region-table on the SAME nets, exact
arithmetic, per-net ratios, convention-stability. Scoping:
FINDING-level statements cite Kahlert–Chua's "minimal number of
parameters" (l.284–288) as the theoretical PREDICTION that the λ112
census turns into a measured, encoding-pinned byte-level fact —
and note that parametric minimality does not by itself imply byte
dominance under a pinned encoding, which is exactly what the
census adds — and credit the compilation-map succinctness
tradition as the size-comparison precedent family.

### 4.5 Cross-claim summary (dated 2026-11-21)

- **The different-terminology trap did NOT fire on any of the four
  claims this lane.** It was checked at every nearest candidate:
  KSR's "approximation" (tube-agreement, not a spectrum);
  Giacobbe et al.'s title question (empirical robustness
  thresholds, not a grid ladder); Quadapter's "minimal bit-width
  for each layer" (property-relative, over-approximate, per-layer
  — does not reach r(N)); Aster's "minimize the number of bits"
  (user-given ε, sound over-approximation); pruning "spectrum"
  (weight-matrix spectra); compilation "succinctness" (asymptotic
  Boolean theory); Kahlert–Chua's "minimal number of parameters"
  (claimed, never measured). The four historical firings (λ113)
  were mechanism-level anticipations; the wave-4 claims are
  measurement/census-level, and no engaged source anticipates any
  of the four MEASUREMENTS.
- **Closest calls recorded for the orchestrator (none of them
  anticipated; all adjudicated above):** Quadapter (FM 2024),
  Aster (EMSOFT/TECS 2023), Giacobbe et al. (TACAS 2020) for
  H023; Kahlert–Chua l.284–288 for H027; GLR-23's
  functional-dimension empirics for H026; LEO's certificate face
  for H022.
- **Attribution catch:** `knowledge/sources.md` l.278 mislabels
  arXiv:1905.09803 as "[Pet-19] Petersen, Raslan & Schwetlick";
  the authors are Berner–Elbrächter–Grohs (verified at the
  primary source). Recorded for the orchestrator; no edit made
  (read-only outside this directory).
- **QEBVerif distinction (the §0 open obligation): VERIFIED** —
  threshold certificate for a given grid; minimal bit-width only
  in motivation prose (§4.2 item 1).

## 5. Compliance declaration

Read-only on the repo except this directory (verified: no other file
touched before this commit; the only reads outside this directory
were the task prompt, GOAL.md, the claim records, the prior audit
reports, knowledge/sources.md, and the λ113 temp-path texts — all
read-only). No heavy compute (websearch/webfetch/curl+pdftotext
only; seconds-scale). exp-042, λ115, λ117 untouchable and
untouched. probe_l92.py never imported. No record, portfolio, or
STATE edits by this lane (the sources.md attribution catch is
RECORDED here for the orchestrator, not edited there).

## Dated log

- 2026-11-21 (afternoon): task prompt + GOAL.md (§29 mandate) read;
  all four claim records + all four audit reports read IN FULL;
  prompt anchors quote-checked (§0). Skeleton + per-claim
  pre-registered both-way bars written and committed (WRITE-FIRST
  MANDATE honored: no literature engagement preceded this commit).
  VERDICTS: PENDING ×4.
- 2026-11-21 (afternoon, engagement phase): H022 first-hand
  engagements completed (LEO full; KSR full; ReLU-Stability, CBS,
  Molchanov primaries; pruning-"spectrum" sweep — no trap fired).
  H023: QEBVerif full text (distinction VERIFIED); Quadapter
  FM 2024 full open-access PDF (per-layer/property-relative/
  over-approximate — no r(N)); Giacobbe–Henzinger–Lechner TACAS
  2020 full PDF (empirical bits + non-monotonicity); Aster
  EMSOFT/TECS 2023 full PDF (sound min-bits for user-given ε);
  CEG4N landing-page abstract+appendices; Huang δ-equivalence,
  GPTQ, Gholami survey, GPFQ abstracts (PTQ line: accuracy-parity,
  no exception). H026: GLR-23 + GL-22 + König JMLR 24 full PDFs;
  Masden 2025 full PDF; counting survey 2505.16716 HTML first-hand;
  Berner–Elbrächter–Grohs primary (ATTRIBUTION CATCH: in-repo
  [Pet-19] label misattributes their paper). H027: Kahlert–Chua
  size statements first-hand at the λ113 temp text (l.84–104,
  l.281–288); Drammis 2403.00860, OpenBox KDD 2018, SyReNN
  1908.06223 full PDFs; Darwiche–Marquis JAIR 2002 full PDF;
  RRS 2019 via the in-repo orchestrator adjudication;
  successor/MIP-formulation sweep. VERDICTS written (§4):
  BAR-NOVEL ×4, each with the residual partial-coverage inventory
  recorded and scoped per the frozen BAR-PARTIAL text. The
  different-terminology trap did not fire on any claim. All
  results PROVISIONAL (§28); the orchestrator adjudicates.

---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (afternoon): ACCEPT — all four BAR-NOVEL verdicts stand; the §29 gates are PASSED for H022/H023/H026/H027; the attribution catch confirmed and corrected

First-hand re-verification performed before acceptance:

1. **The sources.md attribution catch verified at the primary
   source:** arXiv:1905.09803 ("How degenerate is the
   parametrization of neural networks with the ReLU activation
   function?", NeurIPS 2019) — the authors are Berner, Elbrächter
   & Grohs, NOT Petersen–Raslan–Schwetlick as sources.md l.278
   records. Dated correction appended to sources.md (the
   entry's description is accurate; only the authors were
   wrong; no downstream claim is affected — checked).
2. **The H027 near-miss verified at the in-repo primary text:**
   the Kahlert–Chua ERL M89/32 extraction carries the quoted
   locators verbatim (l.282 "given separately, e.g., as a table
   of matrices."; l.286 "tains the minimal number of
   parameters." = "contains the minimal number of parameters") —
   the CLAIM-vs-MEASURE distinction holds: Kahlert–Chua claim
   global-form minimality and NAME the region-table contrast
   but never MEASURE byte costs on a cohort with a declared
   encoding. H027's census is the measurement.
3. **The H023 closest near-miss (Quadapter, FM 2024) verified
   at the primary source (the orchestrator's own fetch of the
   OA full text):** Quadapter's "minimal bit-width for each
   layer" is PROPERTY-RELATIVE — it preserves a declared
   robustness/backdoor property ⟨I, O⟩ by keeping the shifted
   quantized reachable region within an UNDER-APPROXIMATE
   preimage (DeepPoly-adapted abstract domain + MILP
   under-approximation; unknown on failure) — NOT a per-net
   exact certification of realized sup-distance against a
   closed-form δ-tube, and NOT a minimal-grid ladder. The
   distinction the lane drew is exactly right. The QEBVerif
   distinction (ε and grid are INPUTS, Def. 3) is corroborated
   by the same fetch.
4. **The H022 residual verified on first principles + the
   programme's own prior engagement:** LEO's exact-equality
   certificate is a SUFFICIENT condition for f-preservation
   (the certificate ⟹ dᵢ = 0 direction, in LEO's own
   terminology); the BOTH-DIRECTIONS equivalence (every exact
   dᵢ = 0 is parameter-certifiable) and the d > 0 spectrum are
   ours. KSR's "approximation" = tube-agreement — the trap was
   checked and correctly did not fire.
5. **The H026 residual is consistent with the programme's prior
   first-hand engagements** (GLR-23's degeneracy counts carry
   no machinery-failure columns; GL-22 excludes the non-generic
   strata by definition; the König et al. hardness line
   correlates with other structural properties).

**Adjudicated results — the four §29 gates PASS:**

- **H022 (the importance spectrum + the zero-stratum
  equivalence): §29 PASSED — the measurement claims are citable
  at FINDING-eligible scope** (cohort-scoped, both-directions
  exact). The residual one-direction LEO fact is credited
  wherever the equivalence is stated.
- **H023 (the certified resolution ladder): §29 PASSED** — the
  per-net minimal certified quantization grid and the
  certified-headroom-below-training-resolution census are
  unclaimed by the engaged literature (threshold-for-given-grid;
  bits-with-point-verification; sound-min-bits-for-given-ε;
  property-relative per-layer synthesis — all distinct objects,
  each now credited as the nearest work in the H023 record).
- **H026 (the degeneracy stratum atlas): §29 PASSED** — no
  engaged source joins parameter-level coincidence profiles
  with exact-machinery failure modes as a census.
- **H027 (the bytes_SC1 census): §29 PASSED** — no engaged
  source MEASURES representation byte costs on a defined NN
  cohort with exact machinery and encoding sensitivity;
  Kahlert–Chua's minimality CLAIMS are credited as the
  theoretical backdrop.

**VERDICT: ACCEPT. The wave-4 measurement claims now carry
PASSED §29 gates (dated layers on the four records follow) —
the honest novelty carriers of the programme are hereby
strengthened from scan-grade to re-audited. The
different-terminology trap was checked at every nearest
candidate and did not fire on any of the four — the first
§29 batch with a clean sweep, consistent with the
measurement-level novelty pattern the programme has
established across both waves.**

---

## DATED RIDER (per the λ122 adversarial review, adjudicated 2026-11-21 night): two restatements of the λ105 enrichment phrasing above predate the composition correction

The two passages above that restate H026's claim ("λ105
enrichment largely composition", l.60–61; "the λ105 2.07× cohort
enrichment is largely a COMPOSITION effect", l.163–164) were
written from the then-current H026 record, BEFORE the
orchestrator's critic pass (1c5892e) established the corrected
reading. **Superseded reading (see the dated riders on the H026
record, the H019 record, and the λ114 report):** the per-type
decomposition is real, but the matched-stratum cohort contrast
is ROBUST at 1.98×/1.70× — the discriminative leg survives the
composition adjustment nearly intact. No claim in THIS report
gates on the enrichment phrasing (the §29 verdicts concern
census novelty, which is unaffected); this rider closes the
propagation gap the λ118 review first named.
