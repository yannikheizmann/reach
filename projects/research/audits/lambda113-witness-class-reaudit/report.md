# λ113 (unit 129) — §29 NOVELTY RE-AUDIT of the H021 witness class: on-box wall-repositioning with kink cancellation

**Fired**: 2026-11-21 (afternoon), per
`audits/lambda113-witness-class-reaudit-PROMPT.md`. **Lane**: §29
novelty re-audit worker (the H021 lead finding's §29 gate BEFORE any
FINDING-level claim). Results PROVISIONAL (§28); the orchestrator
adjudicates.

Read-only on the repo EXCEPT this directory. No heavy compute
(reading + websearch + seconds-scale checks only).
`experiments/exp-042-h008-pocket-tilt` (in flight) and the λ114 lane
are UNTOUCHABLE. Bars frozen at the skeleton commit (below), read
exactly as frozen, never re-worded.

---

## 1. Prompt anchor / garble check (the λ100/λ101 lesson)

Every name, path, and claim in the prompt was checked against the
repo first-hand (this session, BEFORE this skeleton was written):

- `audits/lambda109-gauge-orbit-atlas/report.md` — exists; §[4]
  (l.563–595) and the ORCHESTRATOR ADJUDICATION (l.661–748) read IN
  FULL. The witness-class numbers (14 pairs / 9 strict; pair 74 =
  frozen #380 vs #532; active rows {(0,1,0), (1,−2,−1)} vs
  {(0,1,1)}; both = max(0,2y) globally) match the prompt verbatim.
- `hypotheses/H021-gauge-orbit-atlas.md` — exists; read in full
  (86 lines); the "missing move family" phrasing (l.32–43) and the
  §29 obligation (l.84–86) match the prompt.
- GLR-23 in-repo engagement — exists, multiple first-hand anchors:
  `knowledge/sources.md` l.278 ([GLR-23] Grigsby, Lindsey & Rolnick,
  "Hidden Symmetries of ReLU Networks", ICML 2023,
  proceedings.mlr.press/v202/grigsby23a); first-hand engagement
  records in `audits/lambda100-h029-novelty-reaudit/report.md`
  (l.443), `audits/lambda101-h017-novelty-reaudit/`,
  `audits/lambda104-kappa-third-gauge/report.md` (the mechanism-(iv)
  anchor, l.77, l.145), `hypotheses/H017-…md` l.335–401.
- LEO / Serra–Kumar–Ramalingam — in-repo engaged: arXiv:1905.11428 /
  2001.00218 verified records in
  `audits/lambda102-h018-h020-novelty-reaudit/report.md` (V1,
  l.522–524), `audits/lambda110-importance-spectrum/report.md`
  (l.243–244, l.389), `hypotheses/H022-…md`, and the
  `knowledge/litnotes/IDENTIFIABILITY-001-relu-parameterizations.md`
  litnote (1905.11428 fetched full text in-repo).
- Kahlert–Chua ERL M89/32 — the in-repo verified text EXISTS at
  `/private/var/folders/r4/s2bx_vy15gn3q577fk3d6pjc0000gn/T/opencode/ERL-89-32.txt`
  (46,404 bytes, verified present this session) + the λ100 re-audit
  engagement.
- The λ106 lesson locator verified:
  `audits/lambda106-adversarial-review-chain/report.md` l.204 —
  "verify the COHORT ATTRIBUTION, not just the numbers" (the
  binding discipline for every quote-check below: verify claim
  ATTRIBUTIONS, not just numbers).
- The λ102 lesson (the different-terminology trap home — the
  differential-verification subfield) and the λ103 BAR-MIXED
  precedent (partial-coverage scoping) verified to exist in
  `audits/lambda102-h018-h020-novelty-reaudit/` and
  `audits/lambda103-h019-l3-canonical-generator/`.
- Dating: env date 2026-11-21; the prompt is dated 2026-11-21
  afternoon — consistent. All layers below dated 2026-11-21.

No garbled names found.

## 2. The claim under audit (frozen statement; sources read in full first)

From λ109 report §[4] + the ACCEPT adjudication +
hypotheses/H021-gauge-orbit-atlas.md:

**The witness class:** 14 pairs of [2,2,2,1] rational nets (9 in the
strict fk-differs cohort) are globally or on-box f-EQUAL while having
DIFFERENT multisets of box-active L1 row shapes — e.g. pair 74
(frozen #380 vs #532): both compute max(0, 2y) globally, active rows
{(0,1,0), (1,−2,−1)} vs {(0,1,1)}. No declared atlas move (classical
gauges A1–A4; λ104 M1–M4; the A11/A12 irrelevance kills; the
box-scoped B1/B2) connects them. **The missing move family is ON-BOX
WALL-REPOSITIONING WITH KINK CANCELLATION** — repositioning a
box-crossing kink wall (e.g. the row (0,1,1) → (0,1,0)) with a
compensating downstream edit (the bias compensation through b2) so
the function is preserved. The certified non-membership is
unconditional at tiers 4/2 under the declared atlas.

**The novelty question:** is this move family (a) genuinely uncovered
by the engaged literature (a NEW mechanism extending the known
catalogues), or (b) anticipated somewhere — under whatever
terminology — by the known f-preserving-edit / parameter-symmetry
catalogues?

## 3. The engagement plan (≥3 nearest works, first-hand; all claims quote-checked at their locators; ATTRIBUTIONS verified, not just numbers — the λ106 lesson)

1. **GLR-23** (the in-repo engaged source — the gauge classification
   λ104/λ109 already extend). Locate the in-repo verified engagement
   (λ100/λ101/λ104 + sources.md); re-verify its mechanism list
   first-hand (fetch the paper): does ANY of its mechanisms
   reposition a box-crossing wall (not proportional rows, not
   pattern-coincidence, not dead/irrelevant units)?
2. **LEO — Serra–Kumar–Ramalingam 2020** (arXiv:1905.11428 /
   2001.00218, in-repo engaged). Engage their parameter-space
   symmetry treatment first-hand (fetch if needed): do they cover
   wall-repositioning-with-compensation as an f-preserving edit?
3. **The weight-space symmetry literature:** Brea et al. 2019
   ("Weight-space symmetry and the expressive power of neural
   networks"); Kunin et al. ("Neural network symmetries and
   deformation"); Poskin et al. / "constrained symmetries" if
   reachable. Engage ≥2 first-hand: do their symmetry groups contain
   any wall-repositioning element (beyond permutation/rescale)?
4. **The differential-verification subfield** (λ102's
   terminology-trap home): ReluDiff/NeuroDiff/DiffRNN/
   Differential Zonotopes — check whether any defines/certifies
   parameter EDITS that reposition kink walls (not just verify given
   pairs).
5. **Kahlert–Chua ERL M89/32** (the in-repo verified text at the
   temp path above; else the λ100 re-audit): does the
   canonical-representation theory treat non-gauge f-equality of
   distinct wall arrangements (the Eq.-(15) obstruction is a NO-GO
   for naive edits — but does it exhibit compensating repositioning
   moves)?
6. **Scan (websearch allowed and expected):** the exact-equality /
   function-equivalence NN literature; the ReLU-network
   identifiability / inverse-problems line ("Inverse Problems for
   ReLU networks"; loss-surface symmetries) — does any
   identifiability result CONSTRUCT f-preserving moves on wall
   arrangements, or only count/classify them generically?

## 4. PRE-REGISTERED BOTH-WAY BARS (FROZEN AT THIS COMMIT — declared before ANY engagement; copied verbatim from the prompt; both falsifiable)

- **BAR-NOVEL:** no engaged source exhibits or constructs
  box-scoped wall-repositioning with kink cancellation as an
  f-preserving parameter move on piecewise-linear nets → the
  witness class stands as a novel mechanism (recorded as
  H021-level, measurement+construction novelty, with the re-audit
  as its §29 gate passed).
- **BAR-ANTICIPATED:** some engaged source exhibits the family
  (under any terminology) → record the locator verbatim, and H021
  repositions (the witness class becomes a re-derivation with
  credit; the census machinery and the 14 witnesses remain our
  data).
- **BAR-PARTIAL:** partial coverage (e.g., the identifiability
  literature proves existence without constructing box-scoped
  moves; or LEO's constraints analysis implies the family without
  admitting it) → record exactly what is and is not covered; the
  claim is scoped accordingly (the λ103 BAR-MIXED precedent).

## 5. VERDICT: **PENDING** (to be read against the frozen bars after the engagement; no result is assumed)

**PROVISIONAL per §28 — the orchestrator adjudicates.**

Status: SKELETON PHASE — bars frozen at this commit; the first-hand
engagement follows; the verdict lands as a dated layer.

---

## DATED LAYER 2026-11-21 — THE FIRST-HAND ENGAGEMENT + VERDICT

### [E0] The witness move, pinned exactly (first-hand, seconds-scale
### exact arithmetic; read-only on frozen artifacts)

Pair 74's parameters rebuilt exactly from the pinned LCG stream
(seed 20261120, `net_n` re-seeded per call — the λ109
statefulness rule respected; the λ109 `atlas_census.py` stream
functions used read-only):

- **net380 (rep):** W1 rows (1,−2), (0,1); b1 = (−1, 0); W2 rows
  (0,2), (−2,−2); b2 = (0, −2); outw = (1, 0).
- **net532 (vs):** W1 rows (1,0), (0,1); b1 = (−2, 1); W2 rows
  (0,2), (−1,1); b2 = (−2, 2); outw = (1, 0).

Structure verified by hand: in both nets only L2 unit 0 is
f-live (outw = (1,0); unit 1 is A11-f-irrelevant). net380:
h₂ = σ(y) [wall y=0], g₀ = max(0, 2h₂+0) ⇒ f = max(0,2y)
globally. net532: h₂ = σ(y+1) [wall y=−1], g₀ =
max(0, 2h₂−2) ⇒ f = max(0,2y) globally (the y=−1 kink of h₂
lands where 2h₂−2 < 0 — g₀ is flat 0 across it: an INVISIBLE
pre-boundary of the composed function). The connecting move is
the coordinated edit **(0,1,1)→(0,1,0) [L1 wall y=−1 → y=0]
together with b2[0]: −2 → 0**; verified: NEITHER single edit
preserves f (row move alone gives max(0,2y−2) on y≥1; bias
move alone gives max(0,2y+2) on y≥−1), and the full family
{(0,1,β), b2[0]=−2β : β ≥ 0} computes max(0,2y) globally for
every member — a continuous, one-sided (half-line) 1-parameter
family of distinct parameterizations. THIS is the object every
source below was tested against.

### [E1] GLR-23 — Grigsby–Lindsey–Rolnick, "Hidden Symmetries of
### ReLU Networks" (ICML 2023, PMLR 202:11734–11760)

[VERIFIED-TEXT] The PMLR PDF fetched this session + pdftotext
(1,759 lines — byte-consistent with the λ101 in-repo engagement
record); §5 mechanisms read at their locators (text l.435–536):

- **(i) stably unactivated neuron** (l.451–457): perturbations
  of a neuron whose positive half-space stably misses the
  earlier-layer image. Dead-type; NOT the family (the witness
  walls are box-crossing/active).
- **(ii) never-co-active pair in consecutive layers** (l.481–
  487, from Rolnick–Kording 2020): the connecting WEIGHT is
  free. Not a wall repositioning (and already in the λ109
  inventory as A11/A12-type irrelevance).
- **(iii) perturbations expressed only on inactivated portions**
  (Figure 4 caption, l.504–512: "perturbing parameters that are
  only expressed in the part of the orange surface below the
  blue plane does not change the output of the neuron"). This
  is the NEAREST GLR-23 mechanism — but it is ONE-SIDED: an
  earlier-parameter perturbation absorbed by a later unit's
  existing inactive region. Verified against pair 74: the row
  perturbation (0,1,1)→(0,1,0) with b2 FIXED changes h₂ on all
  of y ≥ −1, which includes h₂ ≥ 1 (ABOVE the L2 unit's plane
  2h₂−2 = 0, i.e. y ≥ 0) — the perturbation is NOT confined to
  the inactive portion; f changes (max(0,2y−2) ≠ max(0,2y)).
  The witness move is NOT an instance of mechanism (iii). (The
  H021/λ109 gloss "their mechanisms need proportional or
  pattern-coincidence structure" is imprecise for (iii) — it
  needs neither — recorded per the λ106 attribution lesson; the
  substantive point stands: (iii) does not cover the coordinated
  family.)
- **(iv) hyperplane rotation under positive-codimension image**
  (Prop. 5.1, l.459–492; Figure 5): a 1-parameter family of
  hyperplanes obtained by ROTATING H around H ∩ A when
  Im(k) ∩ {η≥0} ⊆ A (codim ≥ 1). Already materialized as λ104
  M4/A7 (needs positive proportionality); does not apply to
  pair 74 (the layer-1 image is 2-dimensional; no codim-1
  containment).
- Their own scope (l.440–441): "**We give a partial list
  below.**" (and l.664–666: "a partial list of geometric
  mechanisms that give rise to positive-dimensional spaces of
  hidden symmetries") — GLR-23 explicitly do NOT claim their
  list is exhaustive, so "extends the GLR-23 mechanism list" was
  a defensible framing — but the §29 question is whether the
  family exists ANYWHERE, and GLR-23 is answered: no.

**Verdict vs the family: NOT COVERED by GLR-23.**

### [E2] BBM — Bona-Pellissier–Bachoc–Malgouyres, "Parameter
### identifiability of a deep feedforward ReLU neural network"
### (arXiv:2112.12982v2; Mach Learn 112:4431–4493, 2023)

[VERIFIED-TEXT] Full HTML fetched this session; §4.3.2 Examples
10–12 read at their locators (text l.925–1079). **This is the
decisive source.**

- **Example 11** (l.956–1055): architecture with two hidden
  layers, one neuron per layer (n₃=n₂=n₁=n₀=1); the
  parameterizations (M,𝐛_a), a > 0, defined by
  **M²=1, b²_a = a; M¹=1, b¹_a = −1−a; M⁰=1, b⁰_a = 0**;
  verified two-case derivation (their Eq. (12)): for every
  a > 0, **f_{M,b_a}(x) = σ(x−1) on ALL of ℝ**, yet
  (M,𝐛_a) ≁ (M,𝐛_a′) for a ≠ a′. Their gloss (l.1055): "The
  lack of identifiability comes here from the fact that **we do
  not 'observe' the non differentiability induced by the first
  hidden neuron**".
- **Structure check against the witness family:** within the
  family, the first hidden wall (x=−a) SLIDES with a while the
  downstream bias b¹ = −1−a COMPENSATES (neither edit alone
  preserves f — same two-case verification as pair 74); the
  wall's kink is invisible in f; the family is one-sided
  (a > 0), continuous, and globally f-preserving. This is the
  SAME MECHANISM as the pair-74 move: L1-row/wall repositioning
  with compensating downstream bias, kink cancelled in the
  composition (their L2-row coefficient is M¹=1 where ours is
  2, and their composed kink carries a −1 offset — inessential
  scalings/offsets; the compensation form b_downstream =
  −w·β + const matches ours, b2 = −2β).
- **Condition P.c** (their Definition 5, per the in-repo
  IDENTIFIABILITY-001 litnote §2.3, [FETCHED] there; the
  examples' P.c violations verified here first-hand): "on every
  admissible polyhedron D of g_k, if neuron i's boundary meets
  D ∩ Ω_k then the i-th column of V^k(D) ≠ 0" — i.e. **the kink
  is propagated to the output, not killed downstream**. The
  witness-class territory is precisely the complement of P.c —
  the identifiability literature has already carved out this
  exact phenomenon as the canonical identifiability failure
  mode and CONSTRUCTED an explicit instance of the move family
  (Example 11) to prove the condition necessary.
- **Example 10** (l.925–952): the 1→1→1 family σ(x+a)−a all
  equal x on Ω=[1,∞) but distinct on ℝ — the domain-restriction
  coarsening datum (walls OUTSIDE the domain free) = our
  already-declared B1/B2 box-inactive family, NOT the
  crossing-wall family.
- **Example 12** (l.1062+): a hyperplane swallowed by the next
  layer's fold set (P.d violation) — adjacent but distinct.

**Verdict vs the family: THE MECHANISM IS EXHIBITED — Example
11 is a width-1-chain instance of wall-repositioning-with-
downstream-bias-compensation (globally f-preserving).**

### [E3] LEO — Serra–Kumar–Ramalingam (arXiv:2001.00218,
### CPAIOR 2020; arXiv:1905.11428, ICML 2019)

[VERIFIED-ABSTRACT 2001.00218 fetched this session;
VERIFIED-TEXT 1905.11428 PDF fetched + read this session.]
- 2001.00218 abstract, verbatim load-bearing: LEO "removes
  units and layers of a neural network while not changing the
  output" via "MILP to identify Rectified Linear Units (ReLUs)
  with linear behavior over the input domain". Deletion-type
  edits only.
- 1905.11428: Definition 1 (Equivalence, global) and
  **Definition 2 (Local Equivalence: f₁=f₂ on a sub-domain
  D)** — they DO define domain-scoped equivalence (relevant
  scoping precedent); their edits = safe removal of
  always-active/always-inactive ReLUs, layer collapse, and the
  deep→shallow constructive rebuild from feasible activation
  patterns (Theorems 2–3) — a function-side reconstruction, not
  a wall-repositioning edit family. The "constraints" analysis
  (§B, l.948–1014) is the MILP stability encoding
  (Eqs. (8)–(17)), not a symmetry-group analysis.
- **Prompt-phrasing note (recorded, not load-bearing):** the
  prompt's "their paper treats parameter-space symmetries …
  (the deletion/collapse certificates + the constraints
  analysis)" is accurate as a description of their treatment,
  but their "symmetries" = equivalence definitions + positive
  scaling invariance + stable-unit certificates; nothing beyond.

**Verdict vs the family: NOT COVERED.**

### [E4] Kahlert–Chua, "The Complete Canonical Piecewise-Linear
### Representation" (ERL M89/32, 23 March 1989)

[VERIFIED-TEXT] The in-repo verified text
(…/T/opencode/ERL-89-32.txt, 46,404 bytes, confirmed present)
read IN FULL this session (1,639 lines):
- **Eq. (15)** (l.437–453): the closed-path Jacobian condition
  J_T(1) = J_T(0) — "a global continuity condition" that any
  valid wall arrangement must satisfy: the NO-GO for naive
  single-wall edits (a lone repositioned wall would break the
  jump-sum), exactly as the prompt states.
- **The kink-cancellation language is theirs** (l.290–299): the
  changes in the Jacobian at a boundary "can either be
  **cancelled or enhanced** by the effects of another
  boundary"; their nested-absolute-value g-functions (§3–4,
  Eqs. (20)–(25)) construct exactly the switching-jump terms
  that make a boundary invisible on a portion.
- **"Invisible" pre-boundaries** (l.205–214 + Def. 6,
  l.539–561): "it is an easy task for our generalized
  representation to make the function's behavior the same along
  both sides of a part of a 'boundary', thereby rendering it
  'invisible'" — the function-side anticipation of the
  invisible-wall structure every witness exhibits.
- **But:** the theory is function-side canonical representation
  (absolute-value forms), not parameter-space moves on layered
  nets; they exhibit NO compensating repositioning move between
  parameter settings (the representation ABSORBS the
  degeneracy; Eq. (15) is the obstruction). Consistent with the
  λ101 C-RESCUE adjudication ("the mechanism is ANTICIPATED as
  geometry") for the different rescue claim.

**Verdict vs the family: function-side geometry ANTICIPATED;
the parameter-move family NOT exhibited.**

### [E5] The weight-space symmetry literature

- **Brea–Şimşek–Illing–Gerstner 2019** (arXiv:1907.02911)
  [VERIFIED-ABSTRACT, author's page + Semantic Scholar]: the
  symmetry treatment is PERMUTATION (permutation saddles;
  equal-loss valleys through points where "input and output
  weight vectors of two neurons in the same hidden layer k
  collide and interchange"). **No wall-repositioning
  element.**
- **Kunin et al.** (Neural Mechanics, arXiv:2012.04728, ICLR
  2021; the Noether line arXiv:2105.02716) [located; the
  continuous-symmetry framework]: continuous symmetries =
  rescaling (homogeneous activations), batchnorm-type; gauge
  lines. No wall repositioning.
- **Zhao–Ganev–Walters–Yu–Dehmamy** ("Symmetries, Flat Minima,
  and the Conserved Quantities of Gradient Flow",
  arXiv:2210.17216) [VERIFIED-TEXT, full HTML fetched; §4 read
  at locator]: their "novel class of nonlinear, data-dependent
  symmetries" is derived from activation EQUIVARIANCES — for
  ReLU "g must be in the positive scaling group" (l.636) — and
  the nonlinear action is explicitly NOT exactly
  function-preserving (l.713: "the transformed feedforward
  function **will differ** from the original one in a
  controlled way"). **Not an f-preserving wall-repositioning
  move.**
- **Poskin et al. / "constrained symmetries":** not found under
  that name (websearch 2026-11-21) — recorded honestly; the
  nearest 2026 adjacents found (Terin 2602.14729 scale-redundancy
  gauge fixing; Theiss et al. 2609.39078 parameter-symmetry
  representational geometry) are permutation/scaling-gauge
  works. [SCAN-GRADE, not load-bearing.]

**Verdict vs the family (≥2 engaged first-hand): NOT COVERED.**

### [E6] The differential-verification subfield (λ102's
### terminology-trap home)

- **ReluDiff** (Paulsen–Wang–Wang, ICSE 2020, arXiv:2001.03662)
  [VERIFIED first-hand: ICSE/ACM page + arXiv abstract this
  session; the λ102 lane additionally fetched the full HTML
  in-repo]: "differential verification of two closely related
  networks" — forward interval analysis + backward refinement
  to bound the output difference of a GIVEN pair (compressed vs
  original). **It verifies given pairs; it does not define or
  certify parameter edits that reposition kink walls.**
- **NeuroDiff** (arXiv:2009.09943) [VERIFIED-ABSTRACT in-repo,
  λ102]: same family — fine-grained symbolic approximation for
  differential verification of given pairs. DiffRNN /
  Differential Zonotopes: same verify-given-pairs class
  [family-level verdict; λ102's in-repo engagement]. No source
  in this subfield constructs wall-repositioning edits.
- The trap check (λ102's lesson): the different-terminology
  risk here was that "differential verification" might hide an
  edit-construction literature — it does not; the subfield is
  pair-verification.

**Verdict vs the family: NOT COVERED.**

### [E7] The identifiability / inverse-problems line (the prompt's
### named nearby family — the question answered)

The in-repo first-hand litnote
(knowledge/litnotes/IDENTIFIABILITY-001-relu-parameterizations.md,
sources fetched 2026-11-16) + this session's first-hand
spot-verifications:
- **The prompt's question:** "does any identifiability result
  CONSTRUCT the f-preserving moves on wall arrangements, or
  only count/classify them generically?" **Answer: BBM
  Example 11 CONSTRUCTS one explicit such family** (E2 above)
  — as an identifiability counterexample, not as a catalogue
  move. The rest of the line constructs the COMPLEMENT (rigid
  parameters): Phuong–Lampert [ABS, OpenReview abstract
  verified this session: for non-increasing widths "permutation
  and scaling are in fact the only function-preserving weight
  transformations" — for their constructed rigid nets];
  Rolnick–Kording 2020 [ABS, PMLR page verified this session:
  reconstruction "up to isomorphism" under transversality];
  Grillo–Montúfar 2605.03601 [§5.2 Prop. 5.2 read first-hand
  this session: their minimal-but-non-identifiable open set is
  built from a two-neuron **always-active linear block** — an
  affine-freedom mechanism, NOT wall repositioning];
  Gegenfurtner–Grillo–Montúfar 2605.18319 [abstract first-hand:
  complete GENERIC fibers for three-layer BOTTLENECK
  architectures; the non-generic case is where the witnesses
  live].
- **The coincident-wall cancellation line is a DIFFERENT
  mechanism:** Petzka–Trimmel–Sminchisescu NLDL 2020
  [VERIFIED-TEXT via the septentrio PDF render this session: 2-layer
  complete characterization — beyond π and ρ_λ only degenerate
  additions via the linear flip ψ_J⁻ using (x)₊ = x + (−x)₊;
  their deep-net new transformations are always-active
  linear-regime symmetries]; Ramakrishnan 2604.14037
  [FETCHED in-repo: shallow complete classification; the
  σ(x)−σ(−x)=x anti-aligned mechanism = COINCIDENT walls
  cancelling, not repositioning — the λ104 κ<0
  no-compensation finding]. Neither is the repositioning
  family.
- **Scan-grade adjacents** [not load-bearing]: Yu–Serra–
  Ramalingam–Zhe "The Combinatorial Brain Surgeon: Pruning
  weights that cancel one another" (ICML 2022) — cancelling-
  weight PRUNING (removal edits), not wall repositioning.

### [E8] The different-terminology map (λ102's lesson, recorded)

The witness-class mechanism appears in the literature under:
"kink not propagated to the output / killed downstream" and
"we do not 'observe' the non differentiability induced by the
first hidden neuron" (BBM P.c + Example 11); "perturbations
expressed only on inactivated portions" / "region collapse…
erasing the parameters that built them" (GLR-23 mech (iii) and
the in-repo litnote's gloss of it); "invisible" boundaries /
Jacobian jumps "cancelled or enhanced by the effects of
another boundary" (Kahlert–Chua ERL M89/32; Güzelis–Goknar
terminating boundaries per λ101); "whether deeper layers hide
or preserve geometric structure from preceding layers"
(Gegenfurtner et al. 2605.18319). NONE of these loci, however,
states the family as an f-preserving parameter move with
admission conditions, and none treats the box-scoped/tiered
setting — the deltas below.

### [V] VERDICT, read against the FROZEN bars (no re-wording)

- **BAR-NOVEL does NOT fire.** An engaged source exhibits the
  family: BBM Example 11 (arXiv:2112.12982v2, §4.3.2, Example
  11, Eq. (12)) constructs a continuous, one-sided,
  globally-f-preserving 1-parameter family in which an
  upstream kink wall is repositioned with a compensating
  downstream bias and the moved kink is cancelled in the
  composition. A globally-f-preserving family is
  f-preserving on every box, so the "box-scoped" qualifier does
  not save the bar. The pair-74 move is the same mechanism in
  [2,2,2,1] (verified structurally, [E0] vs [E2]: identical
  coordinated-(row/wall-bias, downstream-bias) form, identical
  one-sidedness, identical invisibility).
- **BAR-ANTICIPATED FIRES.** Locator recorded verbatim:
  **Bona-Pellissier, Bachoc, Malgouyres, "Parameter
  identifiability of a deep feedforward ReLU neural network",
  arXiv:2112.12982v2, §4.3.2, Example 11 (Eqs. (11)–(12) at
  text l.956–1055; the P.c-necessity gloss at l.1055)**;
  journal version: Machine Learning 112:4431–4493 (2023),
  doi:10.1007/s10994-023-06355-4. Per the frozen bar's own
  consequence clause: **H021 repositions — the witness class
  becomes a re-derivation with credit; the census machinery
  and the 14 witnesses remain our data.**
- **BAR-PARTIAL's condition also holds in the residual sense**
  — the coverage is exactly partial on the constructive axis,
  and per the λ103 BAR-MIXED precedent the scoping is recorded
  precisely. What is and is not covered:

  **COVERED by the engaged literature (anticipation):** (1) the
  mechanism's existence as an explicit parameter family (BBM
  Ex 11); (2) the function-side geometry of invisible walls and
  Jacobian-jump cancellation (Kahlert–Chua, full text; the λ101
  C-RESCUE precedent); (3) the identifiability-side carving of
  the phenomenon (BBM conditions P.b/P.c — kink visible on the
  domain / propagated vs killed downstream); (4) the one-sided
  absorption variant (GLR-23 mech (iii)); (5) the
  coincident-wall cancellation variant (Petzka ψ_J⁻ /
  Ramakrishnan σ(x)−σ(−x)=x); (6) domain-scoped equivalence as
  a concept (KSR Def 2; BBM Ex 10 for outside-domain walls).

  **NOT COVERED (remains ours, with credit to BBM/Kahlert–Chua
  as the mechanism's prior expositors):** (1) the family stated
  as an f-preserving parameter MOVE with exact admission
  conditions — no source derives when a wall repositioning +
  downstream compensation preserves f (BBM exhibit one family
  instance as a counterexample; nobody states the general
  conditions); (2) the box-scoped-only variant (f preserved on
  a box, different off-box, with CROSSING walls) — no engaged
  source exhibits it (BBM's family is global; BBM Ex 10's
  walls lie outside the domain); (3) the [2,2,2,1]
  instantiation with the A11/A12 f-irrelevance interleaving
  and the certified-atlas context; (4) the census: 14
  certified witness pairs with different box-active wall
  multisets, certified non-membership under a declared
  inventory (unconditional at tiers 4/2), chain-verified by
  multiple exact engines; (5) the atlas/func_key separation
  datum; (6) the constructive program (derive the exact
  f-preserving conditions, admit the move, re-run the census —
  H021 follow-on option 1) — genuinely open in the literature.

- **Headline scoping for the orchestrator:** the λ109/H021 lead
  finding's novelty claim must be RETITLED, per GOAL §29 rule 15
  (scope shrinkage retitles, never deletes): from "a certified
  NEW f-preserving move class / a NEW mechanism extending the
  known catalogues" to **"the first CONSTRUCTIVE, COMPUTABLE
  atlas treatment of the wall-repositioning-with-kink-
  cancellation family (exact admission conditions, box tiers,
  certified census on 14 [2,2,2,1] witnesses) — a mechanism
  first exhibited as a width-1 identifiability counterexample
  by Bona-Pellissier–Bachoc–Malgouyres (2112.12982 §4.3.2 Ex
  11) and whose function-side geometry is classical
  (Kahlert–Chua 1989)."** The different-terminology trap fired
  exactly as λ102 warned: the family lives in the
  identifiability literature under "P.c violation / kink not
  propagated", not in the gauge catalogues the claim scanned.

**VERDICT: BAR-ANTICIPATED (mechanism-level, locator: BBM
arXiv:2112.12982v2 §4.3.2 Example 11), with the constructive
scoping recorded per BAR-PARTIAL's text (the atlas-move
formulation, box-scoped-only variants, admission conditions,
and the certified 14-witness census remain ours). PROVISIONAL
per §28 — the orchestrator adjudicates; the H021 record is NOT
edited by this lane.**

### [F] Honest FAIL/nuance records (never silenced)

1. **The nearest-work miss being corrected:** the λ109 report
   and H021 scoped their novelty scan to the gauge/symmetry
   catalogues (classical gauges, λ104 M1–M4, GLR-23) and stated
   the missing family as new beyond them; the §29 first-hand
   engagement of the identifiability line (the prompt's own
   named nearby family) found the mechanism already constructed
   by BBM Example 11. This is precisely the failure mode the
   §29 mandate exists to catch.
2. **Attribution checks (λ106 lesson), all passed at
   locators:** GLR-23's four mechanisms verified from the
   PMLR primary (not from the λ101 summary, which matched);
   BBM Example 11's architecture, parameters, derivation, and
   gloss verified from the arXiv HTML primary (the in-repo
   litnote's "chain 1→1→1→1 … f = σ(x−1) independent of a"
   attribution confirmed, with the refinement that the
   architecture has TWO hidden layers of width 1, K=3);
   Grillo–Montúfar §5's mechanism verified from the primary
   (always-active linear block, not wall moves); Petzka's
   deep-net transformations verified from the primary
   (always-active linear regime, not wall moves). One
   attribution IMPRECISION found in OUR records (recorded, not
   load-bearing): the H021/λ109 gloss that GLR-23's mechanisms
   "need proportional or pattern-coincidence structure"
   under-describes mechanism (iii) (which needs an
   inactivated image portion, neither proportionality nor
   pattern coincidence).
3. **Prompt-garble check:** no garbled names found. One
   phrasing note: the prompt's description of LEO's
   "parameter-symmetry treatment … the constraints analysis"
   maps to KSR's MILP stability-constraint encoding +
   equivalence definitions, not to a symmetry-group analysis
   beyond scaling/permutation (recorded at [E3]).
4. **Tooling failures this session (all resolved):** one
   garbled parameter print (net_to_params misread; fixed by
   printing net.layers directly); one 404 on a guessed
   Petzka PDF URL (resolved via the septentrio download link);
   "Poskin et al." not found under that name (recorded at
   [E5]).
5. **No heavy compute:** all checks were reads, fetches, and
   seconds-scale exact-arithmetic verifications on the frozen
   stream (read-only; `net_n` re-seeds per call, the λ109
   single-call rule respected; `probe_l92.py` /
   `l78-fg-p1-verify2.py` never imported). exp-042 and the
   λ114 lane untouched.

### Locator list (for the adjudicator)

- **The anticipation (BAR-ANTICIPATED locator):** Bona-Pellissier,
  Bachoc, Malgouyres, arXiv:2112.12982v2, §4.3.2 **Example 11**
  (parameters at l.958–974; Eq. (12) at l.987–1001; two-case
  derivation l.1003–1052; the "do not 'observe' the non
  differentiability" gloss at l.1055); journal: Machine Learning
  112:4431–4493 (2023), doi:10.1007/s10994-023-06355-4.
  https://arxiv.org/abs/2112.12982
- Function-side geometry: Kahlert–Chua, UCB/ERL M89/32 (1989),
  in-repo verified text l.290–299 ("cancelled or enhanced"),
  l.437–453 (Eq. (15)), l.539–561 + l.205–214 (invisible
  pre-boundaries).
- GLR-23: proceedings.mlr.press/v202/grigsby23a (PDF fetched;
  mechanisms at text l.451–536; "partial list" at l.440–441,
  l.664–666).
- LEO/KSR: arxiv.org/abs/2001.00218 (abstract);
  arxiv.org/abs/1905.11428 (full text; Defs 1–2 at l.53–60;
  Theorem 2 at l.287, l.542).
- Weight-space symmetry: arxiv.org/abs/1907.02911 (Brea et al.,
  abstract); arxiv.org/abs/2012.04728 (Kunin et al.);
  arxiv.org/abs/2210.17216 (Zhao et al., §4: "the transformed
  feedforward function will differ from the original one in a
  controlled way").
- Differential verification: arxiv.org/abs/2001.03662 (ReluDiff,
  ICSE '20; abstract + ACM page); NeuroDiff 2009.09943
  (in-repo λ102 verified-abstract).
- Identifiability line: Phuong–Lampert (OpenReview Bylx-TNKvH,
  abstract); Rolnick–Kording (PMLR v119, abstract); Ramakrishnan
  arXiv:2604.14037 (in-repo [FETCHED]); Grillo–Montúfar
  arXiv:2605.03601 §5 (fetched this session, Prop 5.2);
  Gegenfurtner et al. arXiv:2605.18319 (abstract); Petzka et
  al. NLDL 2020 doi:10.7557/18.5150 (PDF render fetched this
  session).
- In-repo: knowledge/litnotes/IDENTIFIABILITY-001-…md (the
  first-hand identifiability record); audits/lambda101 (the
  GLR-23 engagement + C-RESCUE precedent);
  audits/lambda109-gauge-orbit-atlas/ (the claim under audit,
  §[4] + adjudication); hypotheses/H021-gauge-orbit-atlas.md.

---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (afternoon): ACCEPT — BAR-ANTICIPATED confirmed; the H021 witness-class claim is repositioned with credit; the §29 gate holds (fourth catch of the programme)

First-hand re-verification performed before acceptance:

1. **The anticipation locator verified VERBATIM at the primary
   source (orchestrator's own fetch of arXiv:2112.12982v2's HTML
   full text):** §4.3.2, Example 11 constructs, for every a > 0,
   the parameterization M² = 1, b²_a = a; M¹ = 1, b¹_a = −1−a;
   M⁰ = 1, b⁰_a = 0 and proves Eq. (12): f_{M,b_a}(x) = σ(x−1)
   for ALL x — the upstream kink wall (at x = −a) SLIDES with a
   while the downstream bias (−1−a) COMPENSATES, the function
   globally preserved. Their own gloss (verified verbatim at the
   source): "The lack of identifiability comes here from the
   fact that we do not 'observe' the non differentiability
   induced by the first hidden neuron, because V²(D)=0 for D
   containing 0." — the kink is CANCELED downstream. This IS the
   pair-74 mechanism in width-1; the worker's family mapping
   (pair 74 ↔ {(0,1,β), b2 = −2β, β ≥ 0} in [2,2,2,1], every
   member computing max(0,2y)) is verified by the orchestrator's
   own earlier hand analysis of pair 74 (the b2-compensation
   2·β − 2β structure is the same mechanism).
2. **BAR-NOVEL therefore fails** (a globally f-preserving
   family is f-preserving on every box); the constructive
   scoping recorded per BAR-PARTIAL's text is correct: what
   remains ours is the ATLAS treatment — the family as a
   computable move with exact admission conditions, the
   box-scoped-only variants, the [2,2,2,1] interleaving with
   the A11/A12 irrelevance moves, the certified 14-witness
   census with unconditional non-membership at tiers 4/2 under
   the declared atlas, and the atlas/func_key separation datum.
3. **The engagement list verified as first-hand and adequate**
   (GLR-23's mechanisms (i)–(iv) at the PMLR locators — verified
   NOT to cover the coordinated move, their list explicitly
   "partial"; LEO's deletion/collapse edits + local equivalence;
   Kahlert–Chua's invisible pre-boundaries = the function-side
   geometry; Brea = permutation only; Zhao's nonlinear action
   explicitly not exactly f-preserving; ReluDiff = pair
   verification only; the identifiability line engaged across
   six works). The different-terminology trap fired exactly as
   λ102 warned: the family lives in the identifiability
   literature as a "P.c violation / kink not propagated"
   counterexample, not in the gauge catalogues the original
   claim scanned.
4. **The recommended retitle is adopted** (binding for the H021
   record): *"first constructive, computable atlas treatment of
   the wall-repositioning-with-kink-cancellation family — a
   mechanism first exhibited as a width-1 identifiability
   counterexample (BBM Ex 11) with classical function-side
   geometry (Kahlert–Chua 1989)."*

**VERDICT: ACCEPT. The §29 gate has now caught FOUR would-be
FINDINGs (H018 δ-tubes → the differential-verification subfield;
H019's math core → Kahlert–Chua; H020's coarsening →
Lyche–Mørken; H021's witness class → BBM Ex 11). The honest
novelty carriers of the wave-4 slate are, again, at the
measurement/census/computable-atlas level — and the re-audit
itself is the fourth demonstration that scan-grade novelty
verdicts are never load-bearing. The H021 record carries the
dated repositioning layer.**
