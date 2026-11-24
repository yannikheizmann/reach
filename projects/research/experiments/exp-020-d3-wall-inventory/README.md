# exp-020 — The systematic d = 3 wall inventory (M005 §7.5: do NEW
# strength walls appear for d>2/n>2 at the size layer?)

Status: **FROZEN REGISTRATION (2026-11-18).** Hand-derived and
self-reviewed BEFORE any mechanical exp-020 run; the two
pre-freeze corrections found during self-review are logged in §0.
Everything mechanical below is PREDICTED, not observed. The
probe (probe_smoke.py) runs next against frozen expected
tables; its FAILs are preserved; the registered run happens
only after the probe.

## 0. Conventions and correction log

- Machinery: `d3mach.py` (exp-019, audit-closed) for all d=3
  readouts; the FROZEN exp-017 `tropics.py` for all d=2 reference
  and addendum computations (read-only, byte-unmodified). Net
  constructor: `rp.Net` (pilot-001). Exact Fractions, no
  randomness, CPU (Apple M1). No floats in any check.
- Per-parent d=3 tuple: (cells_P, cells_Q, cells_live, regions_f,
  z_all) — paths_s deliberately omitted (the deep QDADD machinery
  is not ported at d=3; registered as such in exp-019). The d=2
  registered per-tuple (cells_P, cells_Q, cells_live, regions_f,
  paths_s, z_all) compares field-wise as [0,1,2,3,5] ↔
  [0,1,2,3,4].
- Glued: (P_B, Q_B, ref_B, f_B) on B = [−2,2]³ (d=3) /
  [−2,2]² (d=2). Global: (P_R³, Q_R³, ref_R³, f_R³) on the
  certified box, exp-017 semantics (certified-box glued counts;
  box-vs-global gluing caveat disclosed there and inherited here).
- Wall (working definition, size layer): a parameter locus where
  the full d=3 tropical signature (per-parent tuples + glued +
  global) changes. Classification by mechanism: READER-SIGN
  (a level-2 row's masked form loses a coordinate), COMPOSITION
  (affine-form coincidences merge pieces), LEVEL-1 EDGE (parent
  feasibility change), BOUNDARY-VISIBILITY (a kink plane's
  2-sidedness in a parent changes with box geometry), or NEW
  (none of these).
- Census classes (d=2, exp-013 class map) are carried per net;
  at d=3 there is no census layer, so census-visibility is only
  testable through the Part A embedding (where the d=2 census is
  known) — registered as an honest scope limit.
- Correction log (append-only; nothing is silently fixed):
  - **E-020-pre-1 (2026-11-18, pre-freeze):** the hand M formula
    was first drafted over the KINK-plane set only
    (M = 2 + |δ/w| + max(|δ/w|, |δ/ν|)). Auditing
    `collect_planes3` against the frozen d=2 `certified_box`
    showed BOTH also collect P/Q MONOMIAL-DIFFERENCE planes
    (u+(1−ν)T, u−(1+ν)T), whose intercepts |δ/(1−ν)|,
    |δ/(1+ν)| dominate at e.g. ν = 3/2 (witness: (1,3,3/2):
    kink-only formula gives 8, registered value is 11).
    Corrected formula (all Parts):
    **M = 2 + |δ/w| + max(|δ/w|, |δ/ν|, |δ/(1−ν)|, |δ/(1+ν)|)**
    (zero denominators skipped; the u-family planes are
    u, u−νT, u+(1−ν)T, u−(1+ν)T, all passing through the
    pencil point P\* = (−δ/w, 0, 0) ⟹ M0 = |δ/w| exactly:
    independent triples meet at P\*, and every pairwise line
    contains P\* so its foot has ‖·‖_∞ ≤ |δ/w|). The corrected
    formula was verified against ALL 408 registered exp-017 M
    values (pre-run calibration against committed artifacts,
    408/408 exact) BEFORE this freeze.
  - **E-020-pre-2 (2026-11-18, pre-freeze):** the P-B5 stratum
    list first enumerated grid points on the wall LINE
    δ = 4ν+2|w|; the bite-domain analysis shows the wall only
    splits tuples for δ > 2|w| ∧ ν > 0 (the external-corner
    regime) — the line's other grid coincidences (internal,
    level-1-edge, silent-side) are no-ops by the regime
    criteria. Corrected stratum list in §3.3.
  - **E-020-1 (2026-11-18, probe-caught, post-freeze):** the
    §4.2/§4.2b external-regime glued tables omitted the 0-term
    Q-piece carried by every T-cell (on a T-cell b₁ = b₂ = 0,
    so the Q-term σ(z₂) = 0 contributes a 0-form piece): the
    correct law is external Q_B = 4 + [any T-cell present]
    (the 4 being the three u−νT-forms plus the (1,0,0) u-form).
    Corrected rows: W4 → (2,5,5,4), W5 → (7,5,7,4),
    S1 → (5,5,5,4), S2 → (2,5,5,4), S3 → (5,5,5,4); W6
    (stratum: no T-cells) was already correct at Q_B = 4, which
    CONFIRMS the mechanism. P_B, ref_B, f_B, all per-parent
    tuples, all M values and all global tuples were correct as
    frozen. The 0-piece jump coincides with the already-
    registered corner walls (T-cells appear exactly on crossing
    them) — no new wall position.
  - **E-020-2 (2026-11-18, probe-caught, post-freeze):** the
    probe's Part C f-spot table listed f(−1,1,1) = 1; f =
    relu(relu(x₂)+relu(x₃)) is x₁-INDEPENDENT, so the correct
    value is 2. A probe-table slip only — the README §4.1 closed
    form was always correct and the full-grid forward checks
    passed on all tested nets.
  - **E-020-3 (2026-11-18, pre-run, post-freeze):** while
    implementing the run's locus machinery, the §4.3 inventory
    statement's bite-domains were sharpened (the wall SET is
    unchanged; E-020-pre-2's bite-domain discipline extended to
    the remaining walls): (a) the composition wall ν=1 bites
    only where the (1,·,·) parents exist (δ > −2|w|): in the
    silent/edge− regime the ν=1 row equals its neighbors (Part C
    (4,1,4,4) on both sides — the same holds in the registered
    d=2 CIII rows, so this is consistent with, not new against,
    the d=2 refinement); (b) the level-1 edge δ=+2|w| bites from
    the LEFT in every ν-row (the parent set halves 8→4) and
    from the RIGHT only for ν ∈ (0, ν_s(δ)] — e.g. (1,2,0) ≡
    (1,3,0) in BOTH the registered d=2 rows and the Part C map;
    δ=−2|w| bites only from the LEFT (the silent side beyond is
    uniform). The registered P-A5/P-B4/P-C2 checks are therefore
    formalized as MEASURABILITY: the signature is constant
    within each analytic key class — (census class, ν-piece) for
    Parts A/B, (regime, ν-flags) for Part C — and every actual
    change-pair crosses a key boundary; between-key signature
    coincidences (e.g. edge ≡ just-external at ν > ν_s) are
    allowed and reported as data.
  - **E-020-4 (2026-11-18, pre-run, post-freeze):** operationalizing
    the E-020-3 bite-domain claims as run adjacency checks exposed a
    transposed direction word in E-020-3(b): at δ = −2|w| the
    silent side (δ < −2|w|, the LEFT in δ) is uniform — the
    left-neighbor pair ((1,−3,ν),(1,−2,ν)) is same-signature in
    every ν-row (Part C: both neg-regime; d=2 registered: CIII*
    both) — and the bite is visible only on the RIGHT-neighbor
    pair ((1,−2,ν),(1,−3/2,ν)) (the internal side; parents 8→4).
    Corrected wording: "δ=−2|w| bites only from the RIGHT (the
    silent side beyond is uniform)". E-020-3's parenthetical was
    always correct; no predicted VALUE changes — only the direction
    word. The run's bite-domain checks implement the corrected
    direction.
  - **E-020-5 (2026-11-18, post-run, audit-caught — D20 record-
    discipline audit):** two prose slips in analysis.md, both
    caught by the critic's independent recount of the committed
    machine data; NO predicted value, check, verdict, or machine
    datum (results.json by_type / tally / costs) is affected.
    (a) §3 by-type bullets: "ν=0 reader-sign: 30 (pure) + 5 (with
    corner walls)" → the machine by_type gives 4 (ν=0+double: 1;
    ν=0+double+single: 3), and "corner-wall-double δ=4ν+2|w|:
    1 (pure) + 7 (combined)" → 8. The one pure corner-wall-double
    change-pair (3,1/2)→(4,1/2) at ν=1/2 (crosses only δ=4ν+2|w|=4;
    the single wall δ=2ν+2|w|=3 is crossed by the (2,1/2)→(3,1/2)
    pair) was misbooked into the ν=0 bullet in the analysis prose.
    Totals unaffected: 91 pairs, 107 flag-memberships (34+34+17+9+13).
    (b) §8: "157.1 s (A+B) + 85.3 s (C) = 260.6 s" — the parts sum
    to 242.4 s; 260.6 s is the total WALL time including the
    prediction-check phase outside the two sweeps. Corrected
    wording in analysis.md; original text quoted here verbatim.

## 1. The three parts (all hand-designed BEFORE any run)

- **Part A — the embedded ν-family, complete sweep.** All 408
  registered grid nets N(w,δ;ν) = [2,2,3,1] (exp-013 §grid: w ∈
  {1,−1,2} × δ ∈ {−7,−5,−4,−3,−2,−3/2,−1,−1/2,0,1/2,1,3/2,2,3,4,
  5,7} × ν ∈ {−2,−1,−1/2,0,1/2,1,3/2,2}), each embedded at d=3 by
  the zero third column of W1 (exp-019's construction, validated
  on six representatives). Expected values: the REGISTERED
  exp-017 artifacts (per-parent tuples, glued, M, P_R²) plus a
  fresh frozen-tropics addendum for the unregistered global
  fields (Q_R², ref_R², f_R²). This closes the six-representative
  gap to the full census universe and answers: does the embedded
  wall inventory equal the d=2 inventory (exactly the two strength
  walls ν=0 and ν=1, plus the census walls |δ| = 2|w| and
  δ = 2ν+2|w|)?
- **Part B — the tilted-3D family N₃(w,δ;ν) = [3,2,3,1].** Same
  rows as N but u₂ = x₂ + x₃ (genuinely 3D level-1 input; the
  dupe cancellation survives: f ≡ σ(x₂+x₃) for ALL parameters).
  The masked-form plane normals all lie in span{(w,0,0),(0,1,1)}:
  the arrangement is a PRISM along (0,1,−1), and the shadow
  reduction (§3.1) predicts d3mach readouts == frozen-tropics
  readouts of N(w,δ;ν) on the STRETCHED box [−2,2] × [−4,4]
  (the cube's (x₁,t)-shadow, t = x₂+x₃). The class map is
  therefore the d=2 map with the corner wall MOVED to
  δ = 4ν + 2|w| (the t-extent doubles); the two strength walls
  are predicted UNMOVED. Same 408-point grid.
- **Part C — the non-prism family N₃ᶜ(w,δ;ν) = [3,3,3,1] (n1=3:
  the "n>2" of M005 Remark 3).** u₁ = w·x₁+δ, u₂ = x₂, u₃ = x₃;
  z₁ = h₁ − ν(h₂+h₃), z₂ = z₁ (dupe), z₃ = h₂+h₃; out (1,−1,1).
  f ≡ σ(z₃) = relu(relu(x₂)+relu(x₃)) for ALL parameters. The
  masked-form normals span R³ (non-prism, genuinely 3D cells).
  8 parents; per §4 the wall inventory is predicted to contain
  BOTH corner walls δ = 2ν+2|w| (single-coordinate parents) and
  δ = 4ν+2|w| (double-coordinate parents) — a two-level
  boundary-visibility structure that does not exist at d=2 —
  plus the two strength walls UNMOVED. Grid: w = 1 × the same
  17 δ × 8 ν = 136 nets (the witnesses and stratum rows of §4.2
  are grid points). The w ↦ −w mirror is NOT a prediction but a
  cube-symmetry conjugacy: φ(x₁,x₂,x₃) = (−x₁,x₂,x₃) satisfies
  N₃ᶜ(−w,δ,ν)∘φ = N₃ᶜ(w,δ,ν) exactly and preserves the cube,
  parents, and forms, so w = −1 readouts are identical by
  theorem — no separate sweep needed.

## 2. Part A — predictions

- **P-A1 (per-parent consistency):** for every one of the 408
  embedded nets and every full-dim parent s: the d3mach per-tuple
  equals the registered d=2 per-tuple (fields [0,1,2,3,5] of the
  d=2 six-tuple == [0,1,2,3,4] of the d=3 five-tuple). Expected
  source: exp-017 results.json `per` (committed artifact).
- **P-A2 (glued + M):** glued (P_B,Q_B,ref_B,f_B) == registered
  glob[0:4]; certified M == registered M. 408/408.
- **P-A3 (global P):** P_R³ == registered P_R² (glob[5] for the
  408 grid nets). 408/408.
- **P-A4 (global full tuple == fresh frozen addendum):** for all
  408 nets, (Q_R³, ref_R³, f_R³) == a PRE-RUN addendum computed
  with the frozen exp-017 tropics.py certified-box machinery
  (disclosed as frozen-machinery mechanical values, exactly the
  exp-019 §3 precedent; the independent hand content for Part A
  is the exp-013/017 registered class map they must match per
  class).
- **P-A5 (wall inventory, embedded):** the signature-change locus
  over the grid, grouped by the carried census class, is exactly
  the d=2 refinement: splits only at ν=0 (reader-sign, Q_B 1↔2
  within C_IIb-type strata per the exp-017 §7.5 refinement) and
  ν=1 (composition, P_B and P_R³ drops), with class-boundary
  changes at |δ|=2|w| and δ=2ν+2|w| only. NO NEW walls in the
  embedded family.

## 3. Part B — the shadow reduction and predictions

### 3.1 The shadow-reduction lemma (hand-derived)

Let t = x₂+x₃, π(x₁,x₂,x₃) = (x₁,t). For the N₃ family:

(a) **Forms factor through π:** every masked form (m₁, m₃) at
every parent depends on (x₁,x₂,x₃) only via (x₁,t) (m₁ = u-mask
− ν·s₂-mask·t, m₃ = s₂-mask·t; direct from the frozen masking
convention).

(b) **Parent shadows:** the parent {s-masks of (u₁,u₂)} ∩
[−2,2]³ has π-shadow = {same s-constraints on (x₁,t)} ∩
([−2,2] × [−4,4]) EXACTLY: the cube's shadow is the rectangle
(x₁ ∈ [−2,2], t ∈ [−4,4]) and every (x₁,t) in the shadow has a
nonempty fiber {x₂+x₃ = t, both ∈ [−2,2]}.

(c) **Cells correspond:** a sign-combo region of the distinct
forms within the parent is π⁻¹(its shadow region) ∩ parent; it
is full-dim in R³ iff its shadow region is full-dim in R²
(interior points of a full-dim shadow region have fibers of
positive length; conversely a full-dim 3D region projects to a
full-dim 2D region). CAVEAT (registered): the fiber degenerates
to a point at the shadow boundary lines t = ±4; any cell whose
shadow-touch at t = 4 is the ONLY adjacency between two shadow
cells would glue at d=2 but not at d=3 (or vice versa). The
408-grid contains no such instance BY THE CLASS MAP (the m₁
kink's shadow-interaction at t = 4 occurs only on the moved
corner wall, where the probe adjudicates); if the probe finds
one, it is preserved as a FAIL and diagnosed.

(d) **Gluing corresponds:** two same-key cells share a dim-2
face at d=3 iff their shadows share a dim-1 face at d=2 (the
shared face = π⁻¹(shared shadow face); dim = shadow-dim + 1),
modulo the t = ±4 tip caveat of (c).

**Consequence:** every N₃ readout (per-parent tuple, glued
(P_B,Q_B,ref_B,f_B), f_B) == the frozen-tropics readout of
N(w,δ;ν) on the stretched box [−2,2]×[−4,4]. This is BOTH a
prediction (two codebases, two dimensions) and the Part B
expected-value source (frozen-machinery addendum, exp-019 §3
precedent).

### 3.2 The stretched class map (hand-derived from exp-013/017)

Re-deriving the exp-013 masked-form vertex criteria with the
stretched parent boxes: the (0,0), (1,0), (0,1)-parent criteria
are box-independent (their m-forms are parent-coordinate-locked;
mechanism identical to exp-013 §hand-derivation). ONLY the
(1,1)-parent is box-sensitive: m₁ = u₁-mask − ν·t with u₁-mask
∈ [u_min, u_max], t ∈ [0,4] on the parent:

- internal (|δ| < 2|w|): u_min = 0 (the u-plane is the parent
  face): min m₁ = −4ν < 0 ⟺ ν > 0; max > 0 always. Criteria
  IDENTICAL to d=2.
- external (δ > 2|w|): the u-constraint is slack on the box:
  u_min = δ − 2|w| > 0: min m₁ = (δ−2|w|) − 4ν < 0 ⟺
  ν > (δ−2|w|)/4: **the corner wall MOVES from δ = 2ν+2|w| to
  δ = 4ν+2|w|.** (Mechanism: the cube's t-extent [−4,4] is
  double the d=2 x₂-extent [−2,2].)
- the silent side (δ < −2|w|) carries NO corner wall at either
  box: its only full-dim parents are (0,·), whose masked forms
  are sign-locked (m₁ = −νt) or zero — no box-geometry
  sensitivity (same as d=2's CIII rows).

So the stretched class map = the exp-013 map with the CIIa/CIIb
boundary at ν = (δ−2|w|)/4, and the exp-017 §4.1/§4.2 per-class
tropical tables carry over verbatim with the C_IIa/C_IIb rows
re-split by the moved boundary. The two strength walls are
UNMOVED: ν=0 (reader-sign: m₁'s t-term vanishes; the (0,1)-bloom)
and ν=1 (composition: P's sum-form u₁+(1−ν)t hits the u-form;
the cross-parent merge with the (1,0)-parent's u-piece — the
form-identity argument is box-independent).

### 3.3 Predictions

- **P-B1 (shadow reduction):** for all 408 nets,
  d3mach(N₃(w,δ;ν)) per-parent tuple + glued == frozen-tropics
  N(w,δ;ν) on [−2,2]×[−4,4] (addendum), modulo the registered
  t-tip caveat (c).
- **P-B2 (M equality):** certified_box3(N₃) == certified_box
  (N) at d=2: **M = 2 + |δ/w| + max(|δ/w|, |δ/ν|, |δ/(1−ν)|,
  |δ/(1+ν)|)** (zero denominators skipped — the corrected
  E-020-pre-1 formula). Proof sketch: the FULL collected plane
  set (level-1 + live masked kinks + P/Q monomial differences)
  is the pencil {u, t, u−νt, u+(1−ν)t, u−(1+ν)t, (1−ν)t} —
  every plane contains the line L = {x₁ = −δ/w, t = 0}
  (normals all in span{(w,0,0),(0,1,1)}) ⟹ all triples singular
  (rank ≤ 2), every pairwise line is L itself or a
  P\*-containing line (foot ‖·‖_∞ ≤ |δ/w|): M0 = |δ/w|, and M2
  is the max intercept over the u-family. The d=2 certified box
  computes the same pencil in (x₁, x₂)-coordinates: identical
  M. The formula is verified 408/408 against the registered
  exp-017 M values (E-020-pre-1 calibration).
- **P-B3 (global layer == d=2 global):** (P_R³, Q_R³, ref_R³,
  f_R³) == the d=2 certified-box values (registered P_R²; fresh
  addendum for the rest): the four global piece-forms
  0, u₁, t, u₁+(1−ν)t are realized on ANY certified box, and the
  ν=1 merge is form-identity-driven. 408/408.
- **P-B4 (wall inventory, tilted):** the observed signature-change
  locus == {ν=0, ν=1, |δ| = 2|w|, δ = 4ν+2|w|} — the two strength
  walls UNMOVED, the corner wall MOVED (a boundary-visibility
  mechanism, box-geometry-driven, NOT a new strength wall).
- **P-B5 (stratum rows):** the moved corner wall bites only for
  δ > 2|w| ∧ ν > 0 (E-020-pre-2); the ONLY grid points on the
  biting segment are **(1, 4, 1/2) and (−1, 4, 1/2)** (w=±1:
  δ = 4ν+2; w=2 would need δ = 6 or 8, off-grid). Hand-predicted
  stratum tuple: at (1,4,1/2) the (1,1)-parent's (0,1)-cell is
  {m₁ ≤ 0} ∩ parent = the single point (−2, 2, 2) (u = 2 ∧
  t = 4 forces x₂ = x₃ = 2, x₁ = −2): NOT full-dim ⟹ cells
  stay at the below-wall value (the C_IIb'-side tuple), exactly
  the d=2 stratum mechanism (exp-017 P-A discipline). All other
  grid coincidences with the wall LINE (internal / |δ| = 2|w| /
  silent-side points like (1,−2,−1), (2,0,−1), (2,−4,−2)) are
  no-ops by the regime criteria — predicted to follow their
  surrounding class without change. The probe adjudicates
  (1,4,1/2) and (−1,4,1/2) BEFORE the run.

## 4. Part C — the non-prism family N₃ᶜ (hand-derived; the
## derivations below were done BEFORE any mechanical run)

### 4.1 Structure facts (frozen conventions)

- Parents (s₁,s₂,s₃) ∈ {0,1}³ over the cube; presence: (1,·,·)
  full-dim ⟺ δ > −2|w| (w>0); (0,·,·) ⟺ δ < 2|w|; at δ = ±2|w|
  the plane-side parents degenerate (excluded; stratum rows keep
  interior values, exp-017 discipline).
- Masked forms: m₁ = [s₁](w x₁+δ) − ν·T, m₂ = m₁, m₃ = T, with
  T = [s₂]x₂+[s₃]x₃ ∈ {0, x₂, x₃, x₂+x₃} by (s₂,s₃) (ZERO form
  at (·,0,0): z₃ ≡ 0 there). Zero-forms: at (·,0,0): m₃ (z_all
  +1); at (0,·,·) with ν=0: m₁ ≡ 0 (z_all +2, the reader-sign
  bloom analog); at (0,0,0): all three (z_all = 3).
- m₃-side: the T ≤ 0 side within a parent with T-form ≠ 0 is
  {x₂ = x₃ = 0}-type (never full-dim) ⟹ b₃ = 1 forced on every
  full-dim cell; f-term = (b₁−b₂)m₁ + b₃T = T (the dupe out-
  weights +1/−1 cancel in f) ⟹ **regions_f = 1 per parent,
  always**; f-pieces: x₂, x₃, x₂+x₃, 0 → **f_B = f_R³ = 4,
  always** (f = relu(relu(x₂)+relu(x₃)) has exactly 4 natural
  pieces at d=3, vs 2 at d=2).
- m₁-side criteria (the only cell-count driver): min m₁ =
  u_min − ν·T_max, max m₁ = u_max > 0 always (u_min = 0 when the
  u-constraint binds the parent; u_min = δ−2|w| when slack,
  i.e. external): per parent (1,s₂,s₃):
  cells = 1 + [min m₁ < 0] with T_max = 4 (parent (·,1,1)) or
  2 (single-coordinate parents) or the (1,0,0)-parent forced to
  1 (m₁ = u ≥ 0 on it); parents (0,·,·): forced to 1 (m₁ = −νT
  is sign-locked). Hence the cell map:
  - internal: c(1,1,1) = 1+[ν>0]; c(1,1,0) = c(1,0,1) = 1+[ν>0];
  - external δ>2|w|: c(1,1,1) = 1+[ν>(δ−2|w|)/4];
    c(1,1,0) = c(1,0,1) = 1+[ν>(δ−2|w|)/2];
  - (0,·,·) and (1,0,0) and (0,0,0): 1 always.
  **THE TWO-LEVEL CORNER STRUCTURE**: the single-coordinate
  parents carry the wall δ = 2ν+2|w|, the double-coordinate
  parents the moved wall δ = 4ν+2|w| — an intermediate regime
  (δ−2|w|)/4 < ν ≤ (δ−2|w|)/2 exists only at d=3, n1=3.
- **Composition wall (ν=1)**: the (1,s₂,s₃) sum-cell P-forms
  u+(1−ν)T hit the u-form, which is also the (1,0,0)-parent's
  P-form; the fan glues across the four (1,·,·) parents via the
  shared faces {x₂=0}/{x₃=0} (dim 2): THREE simultaneous merges
  (one per T-type) — the d=2 mechanism lifted with a LARGER drop:
  internal P_B: 8 (ν≠1) → 5 (ν=1).
- **Reader-sign wall (ν=0)**: m₁ loses its T-part; at (0,·,·)
  m₁ ≡ 0 (bloom); the (1,·,·) Q-terms all become the u-form and
  glue into one fan: internal Q_B: 5 (ν>0) / 8 (ν<0) → 2 (ν=0).
  (At ν<0 the (0,·,·) Q-terms are (1−ν)T-forms ≠ T-forms: no
  cross-parent glue: Q_B = 8.)
- **M formula (E-020-pre-1 corrected):** the FULL collected
  plane set is the kink set {u = 0, x₂ = 0, x₃ = 0, x₂+x₃ = 0,
  u−νx₂ = 0, u−νx₃ = 0, u−ν(x₂+x₃) = 0} PLUS the
  monomial-difference planes {u+(1−ν)T = 0, u−(1+ν)T = 0, (1−ν)T
  = 0} (T ∈ {x₂, x₃, x₂+x₃}). EVERY plane contains
  P\* = (−δ/w, 0, 0) (u-family: u = aT at u = 0, T = 0; T-planes:
  trivially): independent triples meet exactly at P\*, pairwise
  lines contain P\* (feet ‖·‖_∞ ≤ |δ/w|; the non-axis feet like
  (−δw/(w²+ν²), δν/(w²+ν²), 0) satisfy the AM-GM-type bound
  |δν|/(w²+ν²) ≤ |δ/w|). Hence M0 = |δ/w| exactly and
  **M = 2 + |δ/w| + max(|δ/w|, |δ/ν|, |δ/(1−ν)|, |δ/(1+ν)|)**
  (zero denominators skipped) — the SAME formula as Part B
  (prism and non-prism certificates coincide for these
  families: the pencil point does all the work).
- **Global layer**: on the certified box every parent's u-floor
  is 0 (no slack regimes): the cell criteria reduce to the
  internal ones for ALL δ ⟹ the global layer sees ONLY ν=0 and
  ν=1 (the corner walls are B-layer phenomena, exactly as at
  d=2): P_R³ = 8 (ν≠1; the ν=0 count is also 8 — same count,
  different forms) / 5 (ν=1); Q_R³ = 5 (ν>0) / 8 (ν<0) /
  2 (ν=0); ref_R³ = 8 ALWAYS (all 8 (P-form, Q-form) pair-keys
  realized: at ν=1 the merged sum-pairs stay distinct through
  their Q-parts, exactly as ref_B); f_R³ = 4.

### 4.2 Witness tuples (w = 1; per-parent rows only for
### nontrivial parents; format (cells_P, cells_Q, cells_live,
### regions_f, z_all))

- **W1 (1, 1, 2)** — internal, ν>0. Parents: all 8:
  (1,1,1),(1,1,0),(1,0,1): (2,2,2,1,0); (1,0,0): (1,1,1,1,1);
  (0,1,1),(0,1,0),(0,0,1): (1,1,1,1,0); (0,0,0): (1,1,1,1,3).
  Glued: (P_B,Q_B,ref_B,f_B) = (8, 5, 8, 4). M = 4.
  Global: (P_R³,Q_R³,ref_R³,f_R³) = (8, 5, 8, 4).
- **W2 (1, 1, 1)** — internal, ν=1 (composition wall). Per-parent
  identical to W1. Glued: (5, 5, 8, 4) — P_B drops 8→5 (three
  merges; ref_B unchanged: the sum-cells' Q-parts stay distinct).
  M = 4. Global: (5, 5, 8, 4).
- **W3 (1, 1, 0)** — internal, ν=0 (reader-sign wall).
  (1,1,1),(1,1,0),(1,0,1): (1,1,1,1,0); (1,0,0): (1,1,1,1,1);
  (0,1,1),(0,1,0),(0,0,1): (1,1,1,1,2); (0,0,0): (1,1,1,1,3).
  Glued: (8, 2, 8, 4). M = 4. Global: (8, 2, 8, 4).
- **W4 (1, 5, 1)** — external, the intermediate regime
  ((δ−2)/4 = 3/4 < ν = 1 < (δ−2)/2 = 3/2): only (1,·,·) parents:
  (1,1,1): (2,2,2,1,0); (1,1,0),(1,0,1): (1,1,1,1,0);
  (1,0,0): (1,1,1,1,1). Glued: P_B = 2 (u-fan merged at ν=1, plus
  x₂+x₃), Q_B = 5 (E-020-1: the (1,1,1) T-cell's 0-term), ref_B = 5,
  f_B = 4. M = 12.
  Global: (5, 5, 8, 4) (all parents restored on the big box).
- **W5 (1, 5, 2)** — external, above both corner walls:
  (1,1,1): (2,2,2,1,0); (1,1,0),(1,0,1): (2,2,2,1,0);
  (1,0,0): (1,1,1,1,1). Glued: (7, 5, 7, 4) (E-020-1). M = 12.
  Global: (8, 5, 8, 4).
- **W6 (1, 4, 1/2)** — ON the moved corner wall δ = 4ν+2|w|
  (stratum): the (1,1,1) m₁-kink touches the parent ONLY at the
  cube corner (−2, 2, 2): its (0,1)-cell is a point, NOT
  full-dim: (1,1,1): (1,1,1,1,0) (stratum value, interior value
  would be 2); (1,1,0),(1,0,1): (1,1,1,1,0) (below their wall);
  (1,0,0): (1,1,1,1,1). Glued: P_B = 4 (u + 3 sum-forms; all
  T-cells absent), Q_B = 4, ref_B = 4, f_B = 4. M = 14.
  Global: (8, 5, 8, 4).

### 4.2b Part C stratum rows (remaining ON-wall grid points)

The single-coordinate corner wall δ = 2ν+2|w| bites for
δ > 2|w| ∧ ν > 0; the grid points on that segment are
(1, 3, 1/2), (1, 4, 1), (1, 5, 3/2). At each, the
(1,1,0)/(1,0,1) (0,1)-cells degenerate to the SEGMENT
{(−2, 2, x₃): x₃ ≤ 0} (u = δ−2|w| = ν·2 forces x₁ = −2, x₂ = 2;
x₃ free) — 1-dimensional, NOT full-dim: cells stay at the
below-wall value. Predicted tuples (per-parent as §4.2 format):
- **(1, 3, 1/2)**: (1,1,1): (2,2,2,1,0) [1/2 > (δ−2)/4 = 1/4:
  above the double wall]; (1,1,0),(1,0,1): (1,1,1,1,0)
  [stratum]; (1,0,0): (1,1,1,1,1). Glued: (P_B,Q_B,ref_B,f_B) =
  (5, 5, 5, 4) (E-020-1). M = 2+3+max(3, 6, 6, 2) = 11.
  Global: (8, 5, 8, 4).
- **(1, 4, 1)**: (1,1,1): (2,2,2,1,0) [1 > 1/2]; stratum pair
  (1,1,1,1,0); (1,0,0): (1,1,1,1,1). Glued: ν=1 merges the three
  sum-forms into the u-fan: P_B = 2 (u + x₂+x₃), Q_B = 5
  (E-020-1), ref_B = 5, f_B = 4. M = 2+4+max(4, 4, —, 2) = 10.
  Global: (5, 5, 8, 4).
- **(1, 5, 3/2)**: (1,1,1): (2,2,2,1,0) [3/2 > 3/4]; stratum
  pair (1,1,1,1,0); (1,0,0): (1,1,1,1,1). Glued: (5, 5, 5, 4)
  (E-020-1). M = 2+5+max(5, 10/3, 10, 2) = 17. Global: (8, 5, 8, 4).
The double-coordinate wall's only grid point is W6. All other
grid coincidences with either wall LINE (internal, |δ| = 2|w|,
silent-side) are no-ops by the regime criteria (E-020-pre-2
discipline).

### 4.3 Predicted wall inventory (Part C, the deliverable)

By the §4.1 criteria the signature-change locus over the
(w=1, δ, ν) grid is exactly:
{ν = 0 (reader-sign), ν = 1 (composition), δ = ±2|w| (level-1
edge), δ = 2ν+2|w| (single-coordinate corner wall), δ = 4ν+2|w|
(double-coordinate corner wall)} — both corner walls biting only
on the segment δ > 2|w| ∧ ν > 0 (E-020-pre-2), where their
DIFFERENT positions create the genuinely-3D intermediate regime
(δ−2|w|)/4 < ν ≤ (δ−2|w|)/2. Both strength walls are the KNOWN
mechanisms (unmoved positions, ν-parameter values); the corner
walls are boundary-visibility class (box-geometry, NOT
census-visible candidates at d=2 either); **NO NEW strength-wall
type is predicted in this family** — the honest negative result
this experiment is designed to test.

**E-020-3 annotation (2026-11-18, pre-run, post-freeze; see §0):**
bite-domains refined, wall SET unchanged: (a) the composition wall
ν=1 bites only where (1,·,·) parents exist (δ > −2|w|) — silent/
edge− rows equal their neighbors on both sides, as in the
registered d=2 CIII rows; (b) the level-1 edge δ=+2|w| bites from
the LEFT in every ν-row (parents 8→4) and from the RIGHT only for
ν ∈ (0, ν_s(δ)] ((1,2,0) ≡ (1,3,0) in both the registered d=2
rows and the Part C map); δ=−2|w| bites only from the RIGHT
(E-020-4: the E-020-3 direction word was transposed; the silent
side δ < −2|w| is uniform).
P-A5/P-B4/P-C2 are accordingly formalized as MEASURABILITY: the
signature is constant within each analytic key class — (census
class, ν-piece) for Parts A/B, (regime, ν-flags) for Part C — and
every actual change-pair crosses a key boundary; between-key
coincidences (e.g. edge ≡ just-external at ν > ν_s) are allowed
and reported as data.

## 5. Predictions (numbered, falsifiable; the probe adjudicates
## strata and witnesses BEFORE the run)

- **P-A1..P-A5** as §2. Plus: **P-A0 (M equality, embedded):**
  M(d3) == M(d2) == the E-020-pre-1 corrected formula
  **2 + |δ/w| + max(|δ/w|, |δ/ν|, |δ/(1−ν)|, |δ/(1+ν)|)**
  (hand derivation; the formula itself already verified
  408/408 against the registered exp-017 M values pre-freeze;
  the PREDICTION is that the d=3 embedded machinery reproduces
  the same M per net — all vertical planes, line-feet = the
  2D pencil points with x₃ = 0, all triples singular).
- **P-B1 (shadow reduction)** §3.3; **P-B2 (M equality)**;
  **P-B3 (global == d=2 global)**; **P-B4 (wall inventory ==
  {ν=0, ν=1, |δ|=2|w|, δ=4ν+2|w|})**; **P-B5 (stratum rows)**.
- **P-C1 (witnesses):** the six §4.2 witness tuples EXACTLY
  (per-parent, glued, M, global).
- **P-C2 (wall inventory):** the observed Part C signature-change
  locus == §4.3's set, over the 136-point grid.
- **P-C3 (structural facts):** regions_f = 1, f_B = f_R³ = 4 and
  ref_R³ = 8 on ALL 136 nets; z_all ∈ {0,1,2,3} per the §4.1
  accounting; M == the §4.1 formula on all 136.
- **P-C4 (ν=0/ν=1 mechanisms):** Q_B(ν=0) == 2 and P_B(ν=1)
  drops by exactly 3 from its ν≠1 value, on every internal grid
  net (the mechanism predictions, not just the locus).

## 6. Costs and scope (to be finalized with probe measurements)

- Probe measures: per-net d3mach readouts cost at the worst-case
  parameters (δ=7, ν=±1/2: M = 23) for all three parts, BEFORE
  the run is registered; addendum cost (408 frozen-tropics
  certified-global passes + 408 stretched passes).
- Honest scope: universe-limited (three designed families); a
  NO-NEW-STRENGTH-WALL finding is a negative result about THESE
  families, not a theorem; the census-visibility refinement is
  only testable in Part A; P_R semantics inherited (certified-box
  glued counts); Part C has no independent second machinery —
  its anchors are the hand-derived witnesses + the mechanism
  predictions P-C3/P-C4, and the sweep's locus comparison P-C2.
- Artifacts: compact per-net rows (no member lists); expected
  JSON ≈ 100–200 KB per part.

## FROZEN: YES (2026-11-18). Registration complete and
## self-reviewed: §0 conventions + E-020-pre-1/pre-2; §1 parts and
## grids; §2 P-A0..P-A5; §3 shadow-reduction lemma + stretched
## class map + P-B1..P-B5; §4 N₃ᶜ structure facts, witnesses
## W1–W6, stratum rows, P-C1..P-C4, wall inventory; §6 costs and
## honest scope. NOTHING HAS RUN. Any post-freeze correction is
## logged in §0 as E-020-N and never silently applied.
