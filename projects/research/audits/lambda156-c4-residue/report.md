# λ156 (unit 172) — C-6 C4-RESIDUE: the 64-net exception anatomy — the geometry of λ149's load-bearing cell (the ±2/±4 asymmetry mechanism + the verdict-protecting instrument check)

- **Status: SKELETON — write-first, frozen and committed BEFORE any
  implementation or run (the λ79/λ90/λ134/λ135/λ136 lesson). Results
  append below as dated layers. PROVISIONAL (§28 two-hands regime)
  until the orchestrator's first-hand adjudication.**
- **Fired**: 2026-11-22, by the orchestrator per the wave-9 register's
  adjudicated disposition "C-6 C4-RESIDUE: FIRE STAGGERED" (register
  adjudication layer, the λ152 report l.224–238) + the orchestrator's
  ~06:30 window ("λ156/unit 172 = C-6 C4-RESIDUE and λ157/unit 173 =
  C-4 DERIVE-SKIP — BOTH FIRED this window; λ156 writes the covering
  amendment at close → NEXT FREE λ158/unit 174; λ157 does not touch
  the ledger"). Lane: λ156 / unit 172, minutes-scale compute lane,
  nice 19, **≤ 5 CPU-min hard ceiling**.
- **Spec basis (binding, read FIRST-HAND in full before anything
  else)**: `audits/lambda152-creative-candidates/report.md` §C-6
  (l.144–152 — the frozen object, mechanism, seed probe, bars,
  falsifiers, dependency check); the register's orchestrator
  adjudication layer (l.183–255); the λ154/λ155 adjudication
  precedents for the two-hands standard (λ154: a640c1a, report tail
  l.744–860 — orchestrator independent recompute from frozen sources,
  bars read VERBATIM, display-delta tolerance; λ155: adjudication
  PENDING at fire time — its lane-close chain ec2aa93 → 9acd204 →
  472aeca → 78dbb04 → 341bcfe → f98e3b5 is the close-pattern model).
- **Coexisting lanes (not mine to touch)**: λ157 (C-4 DERIVE-SKIP) IN
  FLIGHT on `audits/lambda157-derive-skip/` — its files, its STATE
  tail, and the CRITIC-PROTOCOL ledger untouched until my own
  close-time amendment (my amendment covers BOTH consumptions);
  exp-045 (H009) RUNNING on the heavy slot (PID 55101, ~115 CPU-min at
  fire time) — `experiments/exp-045-h009-skeleton-timing/` untouched;
  the untracked verify-output.txt at repo root is NOT mine to commit.
  Targeted `git add` only (never `git add -A`).

---

## 0. BINDING GATES (declared before any work)

1. **First-hand reads (DONE at skeleton time, before this file was
   written)**: the register §C-6 (l.144–152) in full; the register's
   orchestrator adjudication layer (l.183–255) in full; the λ149 lane
   record in full (`report.md` + `l149_tri_notion.py` + the substrate
   JSONs' schemas + the λ149 adjudication layer at its report tail
   l.1030–1097); the λ105 census emission code
   (`base_rate_census.py` `flats_of`/`origin_lines` l.258–282/l.336–351)
   + `census-records.jsonl` schema first-hand (`flats_func` xy/k/walls
   fields, `flat_rich`, per-wall `line`/`on_box`/`functional`);
   `l138_l2_strata.py` `flat_cells`/`grad_exact`/`boundary_xs`
   (l.67–143); `l137_sheaf.py` `norm_line`/`origin_lines_gen`/
   `state_masked_forms_gen`/`_gcd3`/`parse_params` + the λ137 census
   `walls` key schema; the λ154 adjudication layer (a640c1a) for the
   two-hands standard; the λ155 close chain (f98e3b5 ledger amendment
   + 447fe8d stale-marker convention + f49fce2 item-5 ruling read at
   the CRITIC-PROTOCOL tail l.6736–6879); STATE.md tail convention.
   **The mandatory external reads (BEFORE any novelty-bearing prose,
   discharged this session)**: arXiv:2204.06062 (GLM — abstract read
   first-hand this session, v2 Apr 2024); arXiv:2512.24339 (abstract
   read first-hand, v2 Jan 2026); Hanin–Rolnick 2019 credited by name
   with the arXiv id verified first-hand via the export API this
   session (1901.09021, "Complexity of Linear Regions in Deep
   Networks" — noting for the record: the wave-8/9 registers' C-4
   prose pairing "Serra–Tjandraatmadja–Ramalingam (arXiv:1711.02114;
   1810.03370)" carries 1810.03370 = Serra–Ramalingam "Empirical
   Bounds on Linear Regions", NOT Hanin–Rolnick; no consequence for
   this lane, recorded as a cross-reference note only). **Own
   targeted scan, honest record**: websearch integration DEAD this
   session (0/4 probes, incl. trivial controls — weaker than
   λ154's 2/4 and λ155's 3/3 flaky-but-live, consistent with λ152's
   dead pass); the arXiv export API live over HTTPS (the plain-HTTP
   endpoint returns empty bodies — recorded), 8 targeted queries run
   (recency-sorted "linear regions"+ReLU; "constant regions"+ReLU;
   "flat regions"+PWL; "activation regions"+box+exact; "input
   box"+PWL+verification; "constant region"+ReLU; "linear
   region"+saturation; "region enumeration"+bounded+ReLU) — **no
   fresh < 6-month adjacency found for flat-region box-sensitivity
   anatomy**; NO scan treated as exhaustive (the register's caveat is
   binding).
2. **Compute policy**: minutes-scale only, nice 19, ≤ 5 CPU-min hard
   ceiling; ps-audit at run start (exp-045 heavy + λ157 minutes lane
   in flight — coexistence within policy, never touched).
3. **Discipline (binding)**: exact `fractions.Fraction` in EVERY
   geometric decision, distance, category, count, and bar comparison
   (F2: any float in a decision path = KILL; floats only in timing
   records and declared display descriptives, never decision paths).
   NEVER import `probe_l92.py` or `l78-fg-p1-verify2.py` (stateful
   module-level execution); `run_fc1.py` loaded via the sanctioned
   importlib idiom (main-guard verified by λ105/λ115/λ135/λ149;
   `sys.dont_write_bytecode = True`). Frozen lane machinery is COPIED
   VERBATIM with dated provenance and byte-verified at pins time
   (ast source-segment comparison; a mismatch aborts — the λ149
   battery precedent). Read-only EXCEPT
   `audits/lambda156-c4-residue/` (+ the STATE.md tail registration
   at close + the dated CRITIC-PROTOCOL amendment at close, covering
   BOTH in-flight consumptions λ156/unit 172 + λ157/unit 173 → NEXT
   FREE: λ158 / unit 174). Results PROVISIONAL (§28) until the
   orchestrator's first-hand adjudication; both-way bar reading; bar
   text VERBATIM, never shopped; the erratum branch (if it fires) is
   REPORTED TO THE ORCHESTRATOR, never self-applied to λ149's frozen
   record.
4. **Cross-instrument contradiction with frozen records: STOP,
   record, report** (the λ138 F1 precedent). Byte-identity gate
   failure or substrate disagreement with its frozen source: STOP and
   report rather than patch.

---

## 1. The object (register §C-6 item 1, l.146, VERBATIM)

> 1. **The object.** **The anatomy of the conc ∧ ¬cc(±2) exception
> class** — the 64-net cell that carries λ149's graded verdict (it is
> simultaneously the SUBSTANTIVE-INCOMPARABLE breaker at 0.73% < 1%
> and the C4 near-miss residue at 98.36% < 99%). Per net: locate
> EVERY constant cell at the ±4 box (exact, by the λ149 cell
> machinery), locate the net's concurrence-flat structure (the λ105
> frozen witnesses), and measure the GEOMETRY — each ±4 flat cell's
> position relative to the ±2 box (entirely outside / crossing the
> boundary / entirely inside) and the concurrence points' box
> coordinates. Deliverables: the anatomy table; the declared
> closed-form boundary criterion tested (the pre-registered
> hypothesis: the exception class = nets whose every ±4 flat cell
> avoids [−2,2]² — a pure box-scale artifact); the
> instrument-hardening check (no 64-net has a flat cell INSIDE ±2
> that the cc(±2) column missed — the negative that protects the
> verdict's own load-bearing cell). Claims: INTERPRETABILITY/instrument
> — the C4 near-miss gains its geometric mechanism or the graded
> verdict gains an erratum trigger; λ149's recorded-but-unexplained
> datum ("all 64 exceptions are ±2-box phenomena") is made precise.
> SCOPE: the frozen 64-net list (l149-l3-table.json, byte-identity
> gate); the λ149 cell machinery semantics VERBATIM; exact Fractions.

**The graded-verdict context (frozen numbers, pinned at L0 from
`l149-l3-table.json` + its adjudication layer)**: C4
(concurrence ⟹ constant-cell) = 3,838/3,902 = **1919/1951 ≈ 98.36%**
with the **64-net exception list** frozen in the file's
`containments.C4.exceptions`; the pairwise cell i∧¬ii = 64/8,821 ≈
**0.73%** < 1% (the SUBSTANTIVE-INCOMPARABLE breaker); at the ±4 box
C4 holds EXACTLY (conc ∧ ¬cc4 = 0, 3,902/3,902; cc4 8,768/8,821 ≈
99.40%); the named stratum-gap nets 7164 and 9020 ("flat cells only
at ±4", both structural-in-pocket wall-side) sit among the 64; the
third gap net 8602 is concurrence-free (the 000 cell — NOT in scope).

---

## 2. THE FROZEN BARS + FALSIFIERS (transcribed VERBATIM from the
## register l.148 — quote, never paraphrase; self-catch #12)

> 3. **Seed probe** (prereg spec; ≤ 5 CPU-min). L0 (seconds): the
> 64-net list pinned (byte-identity vs l149-l3-table.json); the
> criterion frozen BOTH WAYS before any run (the >2-distance form AND
> its failure branch). L1 (seconds–minutes): the cell-location pass —
> per net, the exact vertices/geometry of every ±4 flat cell vs the
> ±2 box; the concurrence-point coordinates; a 10-net audit subsample
> cross-checked against the λ149 cell machinery end-to-end (F1). L2
> (seconds): the anatomy table + the criterion test + the descriptive
> band co-report (the 64's n_functional band positions — are they the
> high-nf bands where concurrence lives?). **Bars (frozen)**:
> **BAR-BOUNDARY-LAW**: ≥ 95% of the 64 satisfy the declared criterion
> (every ±4 flat cell avoids [−2,2]²) — the exception class is a
> MEASURED box-scale artifact with a closed form; the C4 near-miss
> gains its geometric mechanism; the λ149 box-sensitivity note
> upgrades from "recorded" to "explained". **BAR-BOUNDARY-FAIL**: the
> criterion fails — EITHER some 64-net has a ±4 flat cell intersecting
> [−2,2]² (→ the cc(±2) column is defective on the graded verdict's
> own load-bearing cell: an instrument ERRATUM owed to λ149, the most
> consequential branch; the diverging net(s) named with exact cells)
> OR the class is geometrically mixed (no closed form — the honest
> descriptive branch, reported as the measured anatomy). All
> registrable. Falsifiers: F1 cell-location disagreement vs the λ149
> machinery on the audit subsample (KILL); F2 floats (KILL); F3 the
> criterion re-drawn after seeing L1 (prohibited — frozen at L0, both
> branches). **Cost ceiling: ≤ 5 CPU-min.**

### 2.1 THE CRITERION FROZEN BOTH WAYS AT L0 (F3's discipline —
### both readings + both failure branches declared BEFORE any run;
### the λ149 §2.1 pre-commitment precedent)

**The ±4 flat cells (the λ149 cell machinery semantics, VERBATIM)**:
the vertical-slab cells of the ±4-box decomposition over the FULL
normalized κ_v candidate inventory (`origin_lines_gen` + `norm_line`,
the λ134/λ137 route; ALL inventory lines enter the sign-pattern
computation and the `grad_exact` δ-bound — the λ94/λ138 sign-pattern
dedup convention), a cell FLAT iff its pattern's exact gradient by
`grad_exact` is (0,0). The cell as a GEOMETRIC object (this lane's
addition, exact): the open slab-region
(x_i, x_{i+1}) × (ylo(x), yhi(x)) where the y-bounds are the two
consecutive bound-lines (wall graphs or box edges) at the slab's
midpoint — a convex open trapezoid with rational vertices; a flat
PATTERN's region is the union of its flat slab-cells.

**STRUCTURAL PRE-ANALYSIS (recorded at prereg; logic from the pinned
machinery alone, no measurement)**:

- (T1) *Pattern-determined gradient*: f's affine form on an
  arrangement cell is fixed by the activation states, which are
  fixed by the sign vector w.r.t. the inventory (the L1 unit walls
  fix the L1 state; within any component avoiding the unit walls,
  reader j's switching boundary is exactly the mask line of the
  matching state, an inventory line; a full-dim component avoids all
  inventory lines, so both signs are constant on it). Hence the
  gradient is a function of the SIGN VECTOR alone — box-independent
  — and the λ94/λ138 sign-pattern dedup is sound.
- (T2) *Enumeration completeness*: within an open slab of the
  vertical-slab decomposition (slab boundaries include wall–wall
  intersections and wall–edge crossings), no two bound-lines cross
  and no bound-line exits via the horizontal box edges, so every open
  subregion of the box owns a slab-cell whose sampled midpoint it
  contains. Hence ANY open region meeting the interior of a box is
  realized by that box's decomposition, with its true pattern.
- (C) *Corollary (the criterion–flag identity)*: a flat pattern's
  region meets the OPEN box (−2,2)² **iff** the ±2 decomposition
  counts it (`flat_cells_box2 ≥ 1`). Therefore, under consistent
  machinery, "every ±4 flat cell avoids the open ±2 box" ⟺ the
  recorded ¬cc(±2) flag. **This lane's criterion test is thereby an
  INDEPENDENT GEOMETRIC NEGATIVE whose only possible failure modes
  are (a) an instrument defect in the cc(±2) column on exactly the
  graded verdict's load-bearing cell (the register's ERRATUM branch —
  the most consequential outcome) or (b) a defect in THIS lane's
  geometry (F1-class, killed by the audit).** This is precisely why
  the register scopes the probe "the only candidate that can catch an
  instrument defect in a registered verdict's load-bearing cell"
  (§C-6 item 5). Recorded at L0 so the test's structure cannot be
  claimed post-hoc (F3).

**THE TWO READINGS (both frozen; both computed; both reported)**:

- **READING-A (the OPEN box (−2,2)²; PRIMARY — the bar reading, and
  the reading under which the register's ERRATUM consequence is
  valid)**: a net **satisfies** iff NO ±4 flat cell (open slab-region)
  contains any point with |x| < 2 AND |y| < 2. Rationale (logic from
  the register's own text, recorded before any run): the failure
  branch says a failing cell makes "the cc(±2) column … defective" —
  a flat cell that meets ONLY the ±2 boundary has no interior inside
  the box and the cc(±2) column is RIGHT to exclude it (by T2, only
  open-box-meeting patterns are countable); a reading that
  criminalized boundary contact would defect an innocent column and
  make the ERRATUM branch incoherent. Failure of READING-A on any of
  the 64 = the **ERRATUM sub-branch** (the diverging net(s) named with
  exact cells — vertices, bounds, pattern; reported to the
  orchestrator; NEVER self-applied to λ149's frozen record).
- **READING-B (the CLOSED box [−2,2]²; strict boundary reading —
  co-reported, descriptive)**: a net **satisfies** iff no ±4 flat
  cell's open region contains any point with |x| ≤ 2 AND |y| ≤ 2
  (boundary-contact fails this reading). Co-reported as the
  boundary-contact anatomy. The register's "geometrically mixed"
  sub-branch is pre-committed HERE: it is reported (as the honest
  descriptive branch, never self-elevated to a bar verdict) iff
  READING-A holds on all 64 (no erratum) but **< 95% of the 64
  satisfy READING-B** (i.e. ≥ 4 nets carry boundary-contact flat
  cells) — the class is then boundary-mixed at the descriptive layer
  and the measured anatomy is the deliverable; the orchestrator
  adjudicates whether "avoids [−2,2]²" should carry the closed-box
  reading for the bar (in which case BAR-BOUNDARY-LAW would fail on
  the same measured numbers — both readings are delivered, nothing
  is shopped).

**Pre-committed bar arithmetic**: 95% of 64 = 60.8 ⟹ BAR-BOUNDARY-LAW
fires iff **≥ 61/64** satisfy READING-A. The bar read uses
READING-A (headline pre-assigned, rationale above); READING-B is
co-reported both ways with its own ≥ 61/64 line computed and stated.

**Pre-committed divergence protocol (if READING-A ever fails on a
net)**: (1) immediately add the diverging net to the audit set;
(2) run the full F1 end-to-end cross-check on it (my verbatim
machinery copy vs the frozen counts vs my geometry route); (3) if my
cell-location machinery DISAGREES with the λ149 machinery → F1 KILL
(report, stop); (4) if both machineries AGREE the cell is there and
inside, the frozen cc(±2) flag is defective → the ERRATUM branch:
record, STOP the criterion read at that point, report to the
orchestrator (never self-apply).

### 2.1bis DATED PREREGISTRATION AMENDMENT (recorded 2026-11-22,
### BEFORE the L1 criterion test ran on the class — the F3 discipline
### honored; validity-repair in the λ154 d971912 / b318d97 precedent
### class, NOT a bar redraw)

The skeleton's READING-B as first frozen ("no ±4 flat cell's open
region contains any point with |x| ≤ 2 AND |y| ≤ 2") is **PROVABLY
DEGENERATE**: a slab-cell region R is open in ℝ², and for an open
set, meeting the CLOSED box implies meeting the OPEN box (any point
p ∈ R ∩ [−2,2]² carries a ball B(p, ε) ⊆ R, and B(p, ε) ∩ (−2,2)² ≠ ∅
at every boundary/corner case) — so the open-region closed-box
reading is EQUIVALENT to READING-A, not a distinct reading at all.
Caught at audit time (the audit + control passes precede the class
criterion test; the first audit nets showed closure-distance-0 cells
whose open regions provably avoid the closed box — the case the
first frozen READING-B could not distinguish). **Resolution
(recorded before L1):**

- READING-B is repaired to the **CLOSURE reading (R3)**: a net
  satisfies READING-B iff every ±4 flat cell's CLOSURE is disjoint
  from [−2,2]² — equivalently the exact min squared closure-distance
  of the net's flat cells to the box is > 0. This is the only
  non-degenerate strict closed-box reading, and it is the reading
  under which the register's "geometrically mixed" sub-branch is
  decidable: **the mixed sub-branch is reported (the honest
  descriptive branch, never self-elevated) iff READING-A holds on
  all 64 (no erratum) but < 95% (i.e. ≤ 60/64) satisfy READING-B**
  — the flat cells then crowd the boundary at zero closure distance
  on a class-wide minority-or-more of nets, and the measured anatomy
  (the distance distribution) is the deliverable.
- The bar-carrying reading is UNTOUCHED: BAR-BOUNDARY-LAW is read on
  READING-A exactly as first frozen (the erratum-coherent open-box
  reading; ≥ 61/64). The repair can only make the co-reported strict
  reading HARDER to satisfy (closure contact now fails it) — never
  easier — so it cannot be read as bar-shopping toward LAW.
- The degenerate open-contact test is RETAINED IN CODE as a per-cell
  consistency assertion of the openness theorem (open-contact must
  equal interior-meeting on every cell; a disagreement is an
  instrument bug in this lane's interval arithmetic — F1-class).
- The "entirely outside" category of the register's three splits,
  measured, into **closure-touch** (open region avoids the box; the
  cell's closure reaches the closed box: d² = 0 — e.g. a kink line
  lying on a box edge bounds the flat cell from outside) and
  **strictly-away** (d² > 0). Both are still "avoids [−2,2]²" under
  READING-A; the split is descriptive anatomy.

### 2.2 The audit + control sets (frozen)

- **The 10-net F1 audit subsample (declared, deterministic)**: the
  sorted 64-net list, positions 1, 8, 15, 22, 29, 36, 43, 50, 57, 64
  (stride 7 — spread, deterministic, exactly 10). End-to-end
  cross-check vs the λ149 machinery: my verbatim-copy `flat_cells`
  counts must equal the frozen `l149-l2-cells.jsonl` per-net counts
  (cells_box2, flat_cells_box2, cells_box4, flat_cells_box4) EXACTLY;
  my inventory on-box key set must equal the λ137 census wall keys
  (the λ149 §4.1 join check); my geometric route's flat-pattern SET
  must equal my machinery copy's flat-pattern set (same sorted wall
  ordering); my geometry's READING-A verdict must be consistent with
  the frozen flags (per C). ANY disagreement = F1 (KILL).
- **The positive control (the negative's other hand — the λ155
  control-both-ways precedent)**: the first 10 nets in net-id order
  among the frozen conc ∧ cc(±2) population (flat_rich = true ∧
  flat_cells_box2 > 0 in the l1×l2 join) — my geometric route MUST
  find ≥ 1 interior-meeting flat cell on EVERY one (by C it must);
  < 10/10 = my instrument is broken (F1-class; investigate, kill —
  the negative is only meaningful if the same instrument detects the
  positive side).

---

## 3. L0 — THE PINS + BYTE-IDENTITY GATE (frozen; "seconds" grade)

1. **The 64-net byte-identity gate (the frozen list)**: extract
   `containments.C4.exceptions` from `l149-l3-table.json` verbatim
   (the machine record the λ149 adjudication certified
   byte-identical); assert: (a) length 64; (b) every member is in the
   clean denominator (l149-l1-join.jsonl); (c) every member carries
   `flat_rich = true` in the FROZEN λ105 census record (the notion-(i)
   column — the orchestrator's own adjudication check,
   re-verified); (d) every member carries `flat_cells_box2 = 0` ∧
   `flat_cells_box4 ≥ 1` in `l149-l2-cells.jsonl` (the exception-class
   flags); (e) the array equals `l149-l3-verify.json`'s `targets`
   array EXACTLY (the two frozen records agree on the class); (f) the
   graded-verdict numbers pinned from the same file (C4 fraction
   1919/1951, |exceptions| 64, pairwise i∧¬ii = 64, cc4 8,768).
   ANY failure = substrate surprise: STOP, record, report (never
   patch).
2. **The machinery pins (verbatim copies, byte-verified)**: copied
   VERBATIM from the emission sources (the λ149 chain, re-verified
   first-hand): `f2s`, `canonical_line`, `clip_interval`,
   `seg_of_line`, `state_masked_forms`, `flats_of`, `origin_lines`,
   `universe_net`, the `_load`/fc1→reps loader idiom
   (base_rate_census.py); `boundary_xs`, `grad_exact`, `flat_cells`
   (l138_l2_strata.py); `_gcd3`, `norm_line`, `state_masked_forms_gen`,
   `origin_lines_gen`, `parse_params` (l137_sheaf.py). The battery
   asserts every copy TEXT-IDENTICAL to its emission source (ast
   source-segment comparison) AND asserts λ149's own copies are
   text-identical to the same sources (the "the l149 lane is
   byte-identical" firing-prompt claim verified first-hand, closing
   the provenance chain). A mismatch aborts (F0-class).
3. **Substrate facts (re-asserted)**: clean denominator 8,821; Σ
   n_functional 23,180; concurrence marginal 3,902 (the frozen
   0.44235); cc(±2) 8,579; cc4 8,768 — every number from the frozen
   sources, cross-checked against the l3 table's marginals.

## 4. L1 — THE GEOMETRY PASS (frozen; "seconds–minutes" grade)

Per net of the 64 (and per control/audit net):

1. Params from the census record's own `params` field (strings
   coerced `F(...)` at load — the witness-#1 silent-float lesson);
   inventory per the verbatim route; **join check**: my on-box key set
   == λ137's census wall keys (byte-identical keys; mismatch = STOP).
2. `f = reps.net_eval(universe_net(params_n), x)`; re-run the verbatim
   `flat_cells` at ±2 and ±4 over the FULL inventory; assert the four
   counts equal the frozen `l149-l2-cells.jsonl` row (ALL 64 nets —
   the frozen counts must reproduce; mismatch = substrate surprise).
3. **The geometric cell enumeration (this lane's own code, exact,
   mirroring the verbatim decomposition loop-for-loop)**: slab
   boundaries by `boundary_xs(walls, −4, 4)`; per slab, the y-bounds
   at the slab midpoint with their BOUNDING LINES recorded (wall
   graph or box edge); per consecutive bound-pair the open
   slab-region with midpoint, pattern (identical bit convention),
   and closure-trapezoid vertices (x_i, x_{i+1} rational; bound
   graphs evaluated at both — vertices inside the closed ±4 box by
   construction).
4. **Position vs the ±2 box, per flat slab-cell (all exact Fractions;
   interval arithmetic over the linear bounds — no sampling)**:
   - **INTERIOR-MEETING** (the READING-A failure witness): the set
     S = {x ∈ (x_i, x_{i+1}) ∩ (−2,2) : ylo(x) < 2 ∧ yhi(x) > −2}
     is an open interval (each condition linear/constant in x);
     interior-meeting ⟺ S ≠ ∅ (left < right after exact endpoint
     arithmetic). (Per T2 this is the only form of "intersecting
     [−2,2]²" that could indict the cc(±2) column.)
   - **BOUNDARY-CONTACT** (given no interior-meeting; the READING-B
     failure witness): the union of four exact edge tests — x = ±2 ∈
     (x_i, x_{i+1}) with (ylo(±2), yhi(±2)) ∩ [−2,2] ≠ ∅; y = ±2
     with the exact x-interval {x ∈ (x_i, x_{i+1}) ∩ [−2,2] :
     ylo(x) < ±2 < yhi(x)} nonempty. Corner points are covered by
     the edge tests.
   - **CATEGORIES (the register's three)**: ENTIRELY INSIDE (⊆
     open box; impossible without interior-meeting — reports as
     interior-meeting), CROSSING (meets the open box and extends
     beyond the closed box = interior-meeting), ENTIRELY OUTSIDE
     (no interior-meeting; split by READING-B into CONTACT-ONLY vs
     STRICTLY-AWAY). Reported per cell AND per pattern-region AND
     per net (the net's category = its worst cell).
   - **EXACT DISTANCE² (descriptive)**: 0 if interior-meeting or
     contact; else the exact min squared distance between the
     cell's closure trapezoid and [−2,2]², by complete enumeration of
     (trapezoid edge/vertex) × (box edge/vertex) exact
     segment-segment squared distances (the closest pair of disjoint
     compact convex planar sets is realized on a mutually
     perpendicular face pair; vertex/edge enumeration with
     perpendicular feet covers every such pair — completeness
     recorded at prereg). Per-net and per-pattern minima recorded.
5. **Concurrence witnesses (the λ105 frozen records)**: per net, the
   stored `flats_func` (xy, k) is THE witness set; recompute via my
   verbatim `flats_of` over the record's stored functional on-box
   wall lines and assert the (xy, k) sets EQUAL (the λ149 Leg A
   route, per net). Record each point's coordinates and position:
   strictly inside the open ±2 box / on the ±2 boundary / outside
   (with exact distance² to the box for outside points — the same
   exact machinery).
6. **Band co-report data**: n_functional (census) per net from the
   l1 join; λ149's declared bands 0 / 1–2 / 3–4 / ≥5.

## 5. L2 — THE ANATOMY TABLE + CRITERION TEST + BAR READ (frozen;
## "seconds" grade)

1. **The anatomy table** (per net, all 64): n_functional + band;
   frozen flat_cells_box4; my flat-pattern count + flat slab-cell
   count; per-net category (entirely outside / crossing / entirely
   inside; contact split); exact per-net min distance² to the closed
   box; READING-A sat; READING-B sat; concurrence points (count,
   coordinates, k's, in/on/outside ±2 counts); the named-net priors
   7164/9020 called out in prose.
2. **The criterion test**: READING-A satisfaction count (target ≥
   61/64 for LAW); READING-B satisfaction count (co-reported with its
   own ≥ 61/64 line); the instrument-hardening negative stated as
   the measured count of interior-meeting flat cells over the class
   (expected 0 — the statement that protects the graded verdict's
   own load-bearing cell); the positive control 10/10 recorded.
3. **The band co-report** (descriptive): the 64's band positions vs
   the λ149 concurrence band rates (0% / 0% / 81.2% / 99.3%) — are
   the exceptions the high-nf nets (where concurrence lives), and is
   the ¬cc residue band-differentiated?
4. **The bar read VERBATIM both ways** (per §2.1's pre-commitments;
   headline = READING-A; never shopped): BAR-BOUNDARY-LAW /
   BAR-BOUNDARY-FAIL (erratum sub-branch / geometrically-mixed
   sub-branch per the pre-committed READING-B mapping); graded
   middles reported as measured, never elevated.

## 6. EXACTNESS (F2, binding)

`fractions.Fraction` in EVERY decision path: patterns, categories,
interval arithmetic, distances (squared — the distance itself may be
irrational; the SQUARED distance is always a rational and is the
recorded exact object, compared exactly), coordinates, counts, band
keys, bar comparisons. Floats appear ONLY in: timing records; declared
display descriptives (percentages shown to the reader). Any float in
a decision path = KILL.

## 7. COST BUDGET (honest, pre-committed)

≤ 5 CPU-min hard ceiling (the register). Estimates at skeleton time:
64 nets × (inventory + join + two `flat_cells` runs + geometric
enumeration + concurrence recompute) ≈ 64 × ~20 ms ≈ ~1.5 s; the
10-net audit + 10-net control + pins batteries add seconds. Projected
TOTAL well under 1 CPU-min. Nice 19 throughout.

## 8. NOVELTY / CREDITS (the register's mandatory riders, binding)

- **GLM — arXiv:2204.06062 (Grigsby–Lindsey–Masden, v2 Apr 2024;
  abstract read FIRST-HAND this session)** — MANDATORY CREDIT: the
  analytic complexity theory of ReLU network functions (generalized
  PL Morse theory; canonical polytopal complex K(F); local
  complexity arbitrarily high) — the concurrence-point-flat
  notion's analytic home (the λ105/H019 binding terminology rule:
  every restatement names its notion — "concurrence-point-flat",
  never unqualified "flat"). **Declared delta**: their complexity
  measures are defined on the canonical complex / bounded domains
  with asymptotic and box-relative prevalence statements; this probe
  measures the box-sensitivity structure of one registered exception
  class EXACTLY (exact Fractions, exact geometry, a frozen 64-net
  cohort, closed-form criterion both ways) — an exact-anatomy
  measurement, never an asymptotic theory.
- **arXiv:2512.24339 (Gokavarapu, v2 Jan 2026; abstract read
  FIRST-HAND this session)** — the exact PWL semantics genre
  neighbour: PWL networks as unions of polyhedra indexed by
  activation patterns, rational certificate calculus, exact rational
  proof kernel (soundness/completeness for linear entailment) —
  safety-claim verification. **Declared delta**: exact
  region-detection with rational certificates, never a box-scale
  sensitivity anatomy of flat structure on a frozen cohort; the
  pattern-indexed semantics is exactly the object whose ±2/±4
  window-dependence this probe measures (and its
  rational-arithmetic kernel discipline parallels this programme's
  exact-Fraction rule).
- **Hanin–Rolnick 2019 ("Complexity of Linear Regions in Deep
  Networks", arXiv:1901.09021; id verified first-hand via the export
  API this session)** — the classical region-count scale-dependence
  credit, carried: linear-region counts depend on architectural
  scale parameters under generic-parameter assumptions,
  count-level statements; this probe's object is the measured
  geometry of flat regions of a fixed cohort under a BOX-scale
  change at exact arithmetic.
- **Own scan (recorded honestly, §0.1)**: websearch DEAD 0/4 this
  session; arXiv export API (HTTPS) live, 8 targeted queries, no
  fresh < 6-month adjacency for flat-region box-sensitivity
  anatomy. Scan-grade verdict: the register's SCOPED-NOVEL at
  measurement level carries (the exception-class anatomy on the
  programme's own registered cell); trap risk LOW (the object is the
  programme's own registered cell; the external genres credited
  above). NO scan treated as exhaustive.

## 9. MACHINERY PROVENANCE (declared before implementation)

COPIED VERBATIM with dated provenance into this lane's probe file
(never imported as engines): from `base_rate_census.py`: `f2s`,
`canonical_line`, `clip_interval`, `seg_of_line`,
`state_masked_forms`, `flats_of`, `origin_lines`, `universe_net`,
the `_load` loader idiom; from `l138_l2_strata.py`: `boundary_xs`,
`grad_exact`, `flat_cells`; from `l137_sheaf.py`: `_gcd3`,
`norm_line`, `state_masked_forms_gen`, `origin_lines_gen`,
`parse_params`. All 15 copies byte-verified against their emission
sources AND against λ149's own copies (chain closure) at pins time.
`run_fc1.py` loaded via the sanctioned importlib idiom (guarded).
NOT COPIED (not in this lane's scope): `net_stratum`, `fired_mus`,
`wall_class` (notion (iii)'s wall side — the pocket notion is not in
scope here; the 64's strata enter only as frozen L1-join columns).
NEVER imported: `probe_l92.py`, `l78-fg-p1-verify2.py`. This lane's
NEW code (clearly separated, documented as this lane's own): the
geometric slab-cell enumerator with explicit bound-line tracking, the
exact interval-arithmetic position tests, the exact
segment-segment/point-box distance machinery, the anatomy assembler.
`sys.dont_write_bytecode` set before any importlib load.

## Dated log

- 2026-11-22: lane fired. First-hand reads completed (§0.1: the
  register §C-6 + adjudication layer; the λ149 lane record in full +
  its adjudication; the λ105/λ138/λ137 emission code; the λ154
  two-hands precedent; the λ155 close chain; the ledger tail + the
  447fe8d/f49fce2 conventions; GLM 2204.06062 + 2512.24339 abstracts
  first-hand; own scan with the honest dead-websearch record). THIS
  skeleton written and committed BEFORE any implementation or run.
  Bars frozen VERBATIM (§2); the criterion frozen BOTH WAYS with the
  T1/T2/C structural pre-analysis and both failure branches (§2.1);
  audit + control sets frozen (§2.2); the divergence protocol frozen;
  F1/F2/F3 semantics frozen; pins/geometry/L2 specs frozen (§3–§5).

---

## DATED LAYER 2026-11-22 — L1+L2: THE MEASUREMENT — BAR-BOUNDARY-LAW
## FIRES ON THE BAR READING (64/64, the instrument negative CLEAN);
## the closure reading is BOUNDARY-MIXED (16/64) and the
## geometrically-mixed sub-branch REPORTS per the §2.1bis
## pre-commitment (the honest descriptive branch)
(`--audit` → `--l1` → `--l2`; `l156-l1-geometry.jsonl` +
`l156-l2-anatomy.json` + `l156-audit*.json*` + `l156-control.jsonl`;
total ~1.4 CPU-s wall of the ≤ 5 CPU-min ceiling, nice 19; F2 never
approached)

### 1. THE THREE-WAY BAR READ (bars VERBATIM from §2; both ways, none
### silent)

- **BAR-BOUNDARY-LAW: FIRES** — on the frozen bar reading (READING-A,
  the open box): **64/64 = 100% of the exception class have every ±4
  flat cell avoiding the open box (−2,2)²** (≥ 61/64 = the pinned
  ≥ 95% line, exceeded with nothing left to hand-verify). The
  exception class is a **MEASURED box-scale artifact with a closed
  form**: conc ∧ ¬cc(±2) ⟺ every flat cell of the net avoids the open
  ±2 box — the C4 near-miss (98.36% < 99%) gains its geometric
  mechanism, and λ149's box-sensitivity note ("all 64 exceptions are
  ±2-box phenomena", recorded, unexplained) upgrades from RECORDED to
  EXPLAINED, in the sharpened form below.
- **BAR-BOUNDARY-FAIL does NOT fire on the ERRATUM sub-branch** — the
  instrument-hardening negative is **CLEAN**: **0 of the 489 flat
  slab-cells over the 64 nets interior-meet the open ±2 box**, with
  the positive control 10/10 (the same geometric route finds
  interior-meeting flat cells with exact rational witnesses on every
  one of the first 10 conc ∧ cc(±2) nets) — the cc(±2) column is NOT
  defective on the graded verdict's own load-bearing cell; NO erratum
  is owed to λ149; the graded third branch of the λ149 adjudication
  (019b82e) is protected by measurement, both hands.
- **BAR-BOUNDARY-FAIL, the "geometrically mixed" sub-branch: REPORTS**
  (per the §2.1bis pre-commitment, the honest descriptive branch,
  never self-elevated to a bar verdict): the strict CLOSURE reading
  (every flat cell's closure disjoint from [−2,2]²) is satisfied by
  only **16/64 = 25% < 95%** — the class is boundary-mixed at the
  closure level: 48/64 nets carry flat cells whose closures touch the
  closed box at distance 0, 16/64 sit at positive distance. The
  orchestrator adjudicates whether the register's "avoids [−2,2]²"
  should carry the closure reading for the bar (both readings are
  measured and delivered; nothing shopped; the reading rationale is
  frozen at §2.1/§2.1bis).

### 2. THE INSTRUMENT-HARDENING NEGATIVE (the probe's protective core)

Every per-net pass re-asserted, end-to-end: the frozen
`l149-l2-cells.jsonl` counts reproduce EXACTLY (cells_box2/4,
flat_cells_box2/4 — the ±2 pass re-runs at 0 flat patterns on all
64); my geometric flat-pattern sets equal the verbatim machinery's
(0 disagreements); the λ137 inventory key join holds per net
(0 failures); the frozen λ105 concurrence witnesses reproduce from
the stored wall lines (64/64). The 10-net stride-7 audit subsample
(85, 1618, 2821, 3656, 4342, 6238, 7792, 8547, 9114, 9895) was
cross-checked identically BEFORE the class pass. The openness-theorem
contrapositive assertion ran on every non-meeting cell (0
violations). **The negative that protects the verdict's own
load-bearing cell holds on every hand this lane has.**

### 3. THE ANATOMY (the deliverable table; all distances exact
### squared distances)

| net | nf | band | cc4 | flat cells (±4) | net category | min d² to [−2,2]² | conc pts (in/on/out) |
|---|---|---|---|---|---|---|---|
| 85 | 3 | 3-4 | 9 | 17 | closure-touch | 0 | 0/1/0 |
| 225 | 8 | 5+ | 1 | 3 | closure-touch | 0 | 2/2/0 |
| 493 | 5 | 5+ | 4 | 9 | closure-touch | 0 | 0/2/0 |
| 525 | 5 | 5+ | 3 | 7 | strictly-away | 1 | 1/1/0 |
| 1066 | 5 | 5+ | 1 | 7 | closure-touch | 0 | 2/0/0 |
| 1370 | 5 | 5+ | 1 | 3 | closure-touch | 0 | 0/2/0 |
| 1613 | 4 | 3-4 | 11 | 19 | closure-touch | 0 | 1/0/0 |
| 1618 | 4 | 3-4 | 3 | 13 | closure-touch | 0 | 1/0/0 |
| 1761 | 4 | 3-4 | 3 | 12 | closure-touch | 0 | 0/1/0 |
| 1805 | 5 | 5+ | 1 | 4 | closure-touch | 0 | 1/0/1 |
| 2082 | 3 | 3-4 | 6 | 16 | closure-touch | 0 | 0/0/1 |
| 2191 | 4 | 3-4 | 6 | 9 | closure-touch | 0 | 0/1/0 |
| 2350 | 3 | 3-4 | 2 | 5 | strictly-away | 5/4 | 0/0/1 |
| 2680 | 5 | 5+ | 2 | 2 | closure-touch | 0 | 1/1/0 |
| 2821 | 3 | 3-4 | 6 | 6 | closure-touch | 0 | 0/1/0 |
| 2825 | 4 | 3-4 | 10 | 14 | closure-touch | 0 | 0/1/0 |
| 3400 | 4 | 3-4 | 1 | 3 | strictly-away | 1 | 0/0/1 |
| 3473 | 5 | 5+ | 2 | 2 | strictly-away | 1/4 | 0/1/0 |
| 3532 | 4 | 3-4 | 1 | 1 | strictly-away | 1 | 0/1/0 |
| 3612 | 3 | 3-4 | 3 | 4 | closure-touch | 0 | 0/0/1 |
| 3645 | 4 | 3-4 | 2 | 5 | closure-touch | 0 | 0/0/1 |
| 3656 | 4 | 3-4 | 4 | 10 | closure-touch | 0 | 0/1/0 |
| 3745 | 4 | 3-4 | 3 | 3 | closure-touch | 0 | 0/1/0 |
| 3796 | 5 | 5+ | 1 | 1 | closure-touch | 0 | 1/1/0 |
| 3972 | 8 | 5+ | 1 | 11 | closure-touch | 0 | 2/2/0 |
| 4067 | 6 | 5+ | 7 | 17 | closure-touch | 0 | 1/1/0 |
| 4136 | 7 | 5+ | 1 | 2 | closure-touch | 0 | 2/1/0 |
| 4167 | 4 | 3-4 | 2 | 3 | strictly-away | 1 | 0/0/1 |
| 4342 | 4 | 3-4 | 2 | 3 | closure-touch | 0 | 1/0/0 |
| 4418 | 6 | 5+ | 1 | 1 | strictly-away | 1 | 2/0/0 |
| 4483 | 3 | 3-4 | 2 | 2 | closure-touch | 0 | 0/1/0 |
| 5002 | 5 | 5+ | 1 | 2 | closure-touch | 0 | 1/1/0 |
| 5009 | 4 | 3-4 | 3 | 3 | closure-touch | 0 | 0/1/0 |
| 5747 | 3 | 3-4 | 2 | 3 | strictly-away | 1/4 | 0/0/1 |
| 6068 | 4 | 3-4 | 9 | 28 | closure-touch | 0 | 0/1/0 |
| 6238 | 4 | 3-4 | 1 | 1 | strictly-away | 1 | 1/0/0 |
| 6446 | 4 | 3-4 | 3 | 4 | strictly-away | 1 | 1/0/0 |
| 6603 | 4 | 3-4 | 3 | 3 | closure-touch | 0 | 0/1/0 |
| 6749 | 5 | 5+ | 3 | 7 | closure-touch | 0 | 2/0/0 |
| 6995 | 5 | 5+ | 5 | 15 | closure-touch | 0 | 0/2/0 |
| 7079 | 7 | 5+ | 8 | 17 | closure-touch | 0 | 1/2/0 |
| 7164 | 4 | 3-4 | 4 | 6 | closure-touch | 0 | 0/0/1 |
| 7792 | 6 | 5+ | 2 | 6 | strictly-away | 1/4 | 0/1/1 |
| 7825 | 5 | 5+ | 8 | 12 | closure-touch | 0 | 1/1/0 |
| 8097 | 4 | 3-4 | 5 | 10 | closure-touch | 0 | 0/0/1 |
| 8203 | 4 | 3-4 | 8 | 11 | closure-touch | 0 | 0/1/0 |
| 8351 | 7 | 5+ | 3 | 16 | closure-touch | 0 | 2/1/0 |
| 8431 | 6 | 5+ | 6 | 20 | closure-touch | 0 | 0/1/1 |
| 8446 | 5 | 5+ | 1 | 1 | strictly-away | 1 | 1/1/0 |
| 8547 | 7 | 5+ | 4 | 6 | strictly-away | 1 | 0/1/2 |
| 8556 | 8 | 5+ | 1 | 4 | closure-touch | 0 | 3/2/0 |
| 8685 | 5 | 5+ | 5 | 18 | closure-touch | 0 | 1/0/0 |
| 8859 | 4 | 3-4 | 1 | 3 | closure-touch | 0 | 1/0/0 |
| 8948 | 4 | 3-4 | 4 | 7 | closure-touch | 0 | 0/1/0 |
| 8958 | 4 | 3-4 | 1 | 1 | strictly-away | 1 | 0/1/0 |
| 9020 | 3 | 3-4 | 4 | 5 | closure-touch | 0 | 0/0/1 |
| 9114 | 4 | 3-4 | 2 | 3 | closure-touch | 0 | 1/0/0 |
| 9183 | 5 | 5+ | 4 | 9 | closure-touch | 0 | 1/1/0 |
| 9379 | 7 | 5+ | 2 | 11 | closure-touch | 0 | 0/2/1 |
| 9473 | 4 | 3-4 | 1 | 1 | strictly-away | 1 | 0/1/0 |
| 9564 | 4 | 3-4 | 2 | 4 | closure-touch | 0 | 0/0/1 |
| 9840 | 5 | 5+ | 1 | 4 | closure-touch | 0 | 1/0/1 |
| 9875 | 4 | 3-4 | 3 | 6 | strictly-away | 1/4 | 0/1/0 |
| 9895 | 4 | 3-4 | 12 | 28 | closure-touch | 0 | 1/0/0 |

**Class-level anatomy** (the λ149 datum made precise):

- **The flat structure is confined to the boundary's immediate
  exterior**: every one of the 64 has its nearest flat cell within
  squared distance **5/4** of the closed box (distance √5/2 ≈ 1.118);
  net-level min d² census: **0 on 48 nets (75%), 1/4 on 4, 1 on 11,
  5/4 on 1**. Individual cells reach farther (max cell d² = 37/8 —
  corner-resident flat cells), but every net's flat structure touches
  or grazes the ±2 window's exterior.
- **The boundary-touching mechanism is EDGE-COINCIDENT KINKS**:
  46/48 closure-touch nets have a flat cell bounded by a horizontal
  kink line lying EXACTLY on y = ±2, or a flat-cell slab boundary
  exactly at x = ±2 (15 have both). The flat cells are the OUTSIDE
  band of a kink line that coincides with the box edge — the ±2 box
  cuts exactly along a kink, and the constant region lives on the far
  side of it.
- **The named nets are the mechanism's twin witnesses**: 7164 — the
  flat pattern-0 band y ∈ (−4, −2) spanning the slab (−3, 2), i.e.
  the whole strip immediately below the edge y = −2, with the
  concurrence point (3, −2) ON the edge line's extension; 9020 — the
  mirror image, flat pattern-7 band y ∈ (2, 4) over (−3, 3), the
  concurrence point (−3, 2) ON the line y = 2. The register's
  "suggest the boundary-distance law" prior is confirmed in the
  strongest measured form: distance ZERO, on the boundary itself.
- **The concurrence points straddle the boundary**: 102 frozen
  witnesses over the 64 nets — **37 strictly inside the open ±2 box,
  47 ON the ±2 boundary (19 on the y-edges, 17 on the x-edges, 11
  exactly at the box CORNERS), 18 outside** (max outside d² = 4).
  28 nets carry concurrence points strictly INSIDE the box while
  their flat cells stay outside — the two notions decouple
  geometrically exactly as the C4 near-miss (not definitional)
  containment requires.
- **Band co-report (§5.3, descriptive)**: the 64 live only in the
  high-nf bands where concurrence lives — 36 in band 3–4, 28 in band
  5+, none in 0 / 1–2 (λ149's band rates: concurrence 0% / 0% / 81.2%
  / 99.3%). Within the concurrence population the exception rate is
  flat across the two populated bands (36/2,112 ≈ 1.71% vs 28/1,790 ≈
  1.56%) — the residue is not band-differentiated: it is a GEOMETRY
  effect (where the flat cells sit), not a wall-count effect.

### 4. Falsifier status

- **F1 (cell-location disagreement vs the λ149 machinery): NO FIRE**
  — audit 10/10, class 64/64, every count, pattern set, key join, and
  witness reproduces; the geometric route's flat-pattern sets equal
  the machinery's on all 74 nets processed (64 + 10 control).
- **F2 (floats): NO FIRE** — exact Fractions in every decision path
  (patterns, interval endpoints, squared distances, categories,
  counts, bar comparisons); floats only in timing records and display
  percentages.
- **F3 (criterion re-drawn after L1): CLEAN** — the criterion was
  frozen both ways at the skeleton (041448d) BEFORE any run; the one
  amendment (§2.1bis) is a dated validity repair of a provably
  degenerate reading, recorded BEFORE the class criterion test ran
  (83ce6fb), making the strict reading harder, never easier; the
  bar-carrying reading was never touched.

### 5. Machine record

`l156-l2-anatomy.json` carries the criterion test (both readings,
exact fractions `1` and `1/4`), the instrument-hardening counts, the
category/band/concurrence censuses, the named-net callouts, and the
per-net table; `l156-l1-geometry.jsonl` carries every flat cell
(slab, bounds, vertices, category, exact d², witness), every
concurrence point, and the frozen-count asserts per net.

**Lane state: L0/L1/L2 COMPLETE — LANE CLOSED (dated close layer,
2026-11-22, ~07:20 CET). ALL PROVISIONAL (§28) pending the
orchestrator's first-hand adjudication. Discharged at this close:
the STATE.md lane-close tail registration (own labels λ156/unit
172) + the dated CRITIC-PROTOCOL ledger amendment covering BOTH
in-flight consumptions (λ156/unit 172 + λ157/unit 173 → NEXT FREE:
λ158 / unit 174; λ157 in flight with only its skeleton e5a264b on
the wall at this close, no λ157 amendment exists — checked
first-hand, no conflict). Items carried to the orchestrator for
adjudication: (a) the §2.1bis reading question (whether the
register's "avoids [−2,2]²" should carry the closure reading);
(b) the clean instrument negative — no erratum owed to λ149's
graded verdict (019b82e), a PROTECTIVE outcome; (c) the
cross-reference note on the C-4 register prose's Hanin–Rolnick
pairing (1810.03370 is Serra–Ramalingam; the correct id is
1901.09021).**

---

## ORCHESTRATOR DATED ADJUDICATION LAYER (2026-11-22, ~08:05 CET) —
## λ156 (unit 172, C-6 C4-RESIDUE) ADJUDICATED ACCEPT;
## BAR-BOUNDARY-LAW FIRES (READING-A, 64/64); the instrument negative
## CLEAN — λ149's graded verdict PROTECTED; §28 PROVISIONAL lifted

**VERDICT: ADJUDICATED ACCEPT.** The orchestrator re-verified the
record on independent routes: (1) every aggregate recomputed
exactly from the 64-row per-net table — the net-level min-d²
census (0 on 48, ¼ on 4, 1 on 11, 5/4 on 1 = 64); READING-A
satisfied 64/64; the closure reading 16/64, consistent with
`net_category == strictly-away` on 64/64 and with min-d² > 0 on
exactly 16; the 489-cell inventory (144 closure-touch + 345
strictly-away); the concurrence census 37 inside / 47 on-boundary /
18 outside; (2) **the orchestrator's own geometry spot-check,
machinery-resolution, on the named twins and one strictly-away
net**: net 7164 — 0 flat cells strictly inside the open box, 5
flat cells abutting the box edges, an edge-coincident wall line
EXACTLY y = −2; net 9020 — the mirror (0 inside, 4 abutting, the
edge line exactly y = 2); net 525 (strictly-away) — 0 inside, 0
abutting, no edge-coincident line, min-d² = 1. **The instrument
negative and the edge-coincident-kink mechanism are confirmed
first-hand.** (Honest adjudicator note: the orchestrator's first
closure-read computed 0/64 — its own field-name bug, caught and
corrected within the same session; the lane's 16/64 is right.)

**THE BAR READ:**

1. **BAR-BOUNDARY-LAW: FIRES — 64/64 = 100%** on the frozen
   READING-A (open box (−2,2)²), against the ≥ 61/64 threshold.
   The exception class's mechanism is now MEASURED and NAMED:
   every net's flat cells avoid the open ±2 box; the structure is
   boundary-HUGGING (min-d² = 0 on 48; the closure-touch nets'
   mechanism is EDGE-COINCIDENT KINKS — 46/48 with a kink line or
   slab boundary exactly on the box edge; the twins 7164/9020 the
   canonical witnesses). λ149's box-sensitivity note upgrades
   from recorded to EXPLAINED, in the precise form
   boundary-contact-without-interior-penetration.
2. **The instrument-hardening negative is CLEAN — NO ERRATUM OWED
   TO λ149**: 0 of 489 flat slab-cells interior-meet the open box
   (orchestrator-confirmed on the spot-checked nets); the positive
   control (10/10 exact witnesses) proves the negative
   non-vacuous. λ149's graded verdict (019b82e) is PROTECTED, not
   contradicted — the register's erratum branch does not fire.
3. **The closure reading (READING-B as repaired): geometrically
   mixed, 16/64 = 25%** — reported as measured, never elevated
   (the lane did not self-elevate; correct per the pre-assigned
   headline).

**THE §2.1bis AMENDMENT ADJUDICATED CLEAN.** The degeneracy proof
verified sound (an open region meeting the closed box meets the
open box, by openness — every ball around a boundary point spills
into the interior — so the as-written READING-B ≡ READING-A); the
repair (the closure reading) is strictly HARDER, never easier; the
bar-carrying READING-A untouched; the amendment committed BEFORE
L1 ran (83ce6fb). F3 discipline held.

**THE READING QUESTION RULED (the lane's carried question).** The
register's "avoids [−2,2]²" carries the reading CONSISTENT WITH
λ149's own cc(±2) detection semantics — which this probe's
instrument check itself just verified: the 48 closure-touch nets
carry cc(±2) = 0 in λ149's frozen column, so λ149's machinery
counts only interior-meeting cells, and the criterion whose
purpose is to explain the ¬cc(±2) flag must be read at that same
semantics. READING-A is therefore the criterion of record and the
bar fires on it. The register's bracket notation was AMBIGUOUS
PROSE — the mildest entry in the wave-9 prose-hygiene pattern
(ambiguous notation, not a false premise) — clarified by the
correction layer this same adjudication. The closure reading
stands as the honest stronger-form co-report: the class is
boundary-hugging, NOT boundary-far — and that distinction IS the
mechanism datum.

**Falsifiers/gates verified:** F1 no-fire (the 10/10 stride-7
audit; the orchestrator's independent geometry route now a third
hand); F2 clean (Fractions throughout — the orchestrator's
recompute read them as exact Fractions); F3 held (criterion frozen
both ways at the skeleton; the one amendment a dated strict-only
validity repair, pre-L1); the 64-list byte-identity and the 16/16
machinery-copy battery taken from the L0 record. Cost ~1.4 CPU-s
of the ≤ 5 CPU-min ceiling; the covering ledger amendment
verified (λ156/unit 172 + λ157/unit 173 consumed; NEXT FREE
λ158/unit 174).

**Claim grade (§29):** a measured instrument/interpretability
datum — the C4 near-miss residue's geometric mechanism, at
candidate grade, protecting a registered verdict. GLM 2204.06062
mandatory credit + 2512.24339 + Hanin–Rolnick verified first-hand
by the lane (1901.09021 id confirmed); the lane's own scan honest
(websearch dead 0/4 that session; arXiv API 8 queries).

ALL PROVISIONAL markers on this lane's record are lifted by this
adjudication. λ156 CLOSED.
