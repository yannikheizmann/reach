# λ162 (unit 178) — C-5 BOX-LADDER lane (λ159 wave-10 register §C-5,
# adjudicated "FIRE (conservative #3)" at 0e83593; the queue advanced at
# the λ161 adjudication eb5f765: "C-5 BOX-LADDER fires next as
# λ162/178 (the free minutes slot; 2611.16003 genre note carried)" — the
# register's §C-5 section l.147–154 AND both adjudication layers read
# FIRST-HAND this lane, BEFORE any writing)

- **Status**: SKELETON — write-first, frozen and committed + PUSHED
  BEFORE any implementation or run (the λ79/λ90/λ134/λ149/λ154/λ160/λ161
  lesson). Results append below as dated layers. **ALL PROVISIONAL
  (§28 two-hands) until the orchestrator's first-hand adjudication.**
- **Fired**: 2026-11-22, by the orchestrator per the wave-10 register's
  adjudicated disposition (0e83593: C-5 FIRE conservative #3, queued
  behind C-2) + the λ161 adjudication's queue advance (eb5f765: "C-5
  BOX-LADDER fires next as λ162/178"). The NEXT FREE marker
  λ162/unit 178 (CRITIC-PROTOCOL l.6941–6943, the λ161 amendment 59a20ca's
  tail) is CONSUMED by this lane; this lane's close writes the ONE dated
  CRITIC-PROTOCOL amendment → **NEXT FREE: λ163 / unit 179**
  (unit = λ+16: 162+16=178 ✓, 163+16=179 ✓ — checked first-hand against
  the 59a20ca lineage this session; NO conflicting amendment exists —
  the ledger tail l.6933–6943 read in full this session; λ158/H024 is IN
  FLIGHT (skeleton 48ef5e8 + smoke 1ea0ee4 + its own modified report +
  its untracked results file on the wall at fire time) and does NOT
  touch the ledger — covered by λ159's amendment 15b9562; recorded,
  never touched).
- **Lane**: λ162 / unit 178. Minutes-scale compute lane, **≤ 5 CPU-min
  HARD ceiling**, nice 19, single core.
- **Coexisting lanes (not mine to touch)**: λ158 (H024 piece-glue, unit
  174, IN FLIGHT — `audits/lambda158-piece-glue/` incl. its modified
  `report.md` and its untracked `results-l158.json` are ITS OWN; never
  opened, staged, or depended on); exp-045 (H009) on the heavy slot —
  `experiments/exp-045-h009-skeleton-timing/` untouched; the untracked
  `verify-output.txt` at repo root NOT this lane's to stage; targeted
  `git add` only (never `git add -A`); on push rejection or
  `.git/index.lock`: wait + retry, never force.

---

## 0. BINDING GATES (declared before any work)

1. **First-hand reads (DONE at skeleton time, in order, before this
   file was written)**: the λ159 register §C-5 in full (l.147–154) + the
   register's negative-results constraints (§3.2, incl. §3.2.4 λ156's
   reading ruling at l.59) + the disposition + scan-provenance notes;
   the 0e83593 adjudication layer in full (all six FIRE dispositions
   ruled, staggered; the §3.2.8 standing rule BINDING on fired lanes:
   documentary-read-grade premises re-pinned at L0); the λ161
   adjudication layer eb5f765 in full (the queue advance to this lane);
   the λ156 lane record in full (report + `l156_c4residue.py` IN FULL —
   the copy idiom, the 16-function verbatim battery, the geometry pass,
   the §2.1bis dated-repair precedent, the per-net pass; the L1
   `l156-l1-geometry.jsonl` + L2 `l156-l2-anatomy.json` schemas
   first-hand; the adjudication layer at the report tail — the READING
   RULING: λ149's interior-meeting cc(±2) semantics governs); the λ149
   lane record (report §3.2 notion-(ii) emission pins — the L4 boolean
   `flat_cells_box2 > 0` VERBATIM, `grad_exact`/`flat_cells`/
   `boundary_xs` VERBATIM, the box pins; the l1/l2/l3 schemas; the
   graded-verdict numbers) + the λ149 adjudication layer; the λ161 lane
   record (the immediate predecessor format: the skeleton + close
   pattern, the two pre-run battery repairs, the CHAIN_EXPECT lineage
   lesson); the λ160/λ161 ledger amendments (735127d, 59a20ca) + the
   ledger tail; the STATE.md tail (the wave-9/10 record incl. the
   λ161 adjudication); λ153's census-box/certified-box scope
   distinction (report §1.4 l.164–169: the census records' certified_M
   is context only; new columns are census-box-scoped); the λ105
   census record schema (`params`, `census.flats_func`, `census.walls`,
   `flat_rich`) + `l137-built-census.jsonl` schema (per-net `walls` key
   set), first-hand.
2. **The mandatory external reads (BEFORE any novelty-bearing prose,
   discharged this session)**:
   - **arXiv:2611.16003** (Nov 11 2026; Yarbrough, Wayment, Wang, Paré,
     Sundaram — "Fit-LRP: Fitting Linear Relaxations to Polytopes for
     Neural Network Verification over Non-Convex Regions") — the abs
     page read FIRST-HAND this session (the register's MANDATORY
     genre-note read for C-5, per l.152 + carried by 0e83593/eb5f765).
     Content staked first-hand: verifiers evaluate linear relaxations
     over axis-aligned bounding boxes; CPS verification domains are
     rarely boxes; Fit-LRP optimizes affine bounds exactly over
     non-convex domains (unions of polytopes) via small LPs, enhancing
     LiRPA/α,β-CROWN final steps (47× branching reduction on the
     hardest region). **Declared delta (the register's own, verified
     against the abstract first-hand)**: the shared vocabulary is
     "box" (axis-aligned boxes as verification domains and their
     relaxation looseness); the objects are DISJOINT — verification
     abstractions over general domains vs THIS lane's exact flat-region
     box-scale sensitivity census (an exact-Fraction measurement of
     how a registered closed-form boundary law behaves under inner-box
     scaling on a frozen 3,902-net cohort). No flat-region census, no
     box-ladder, no frozen cohort, no instrument equivalence appears.
     Trap risk LOW per the register — the boundary staked here
     first-hand at the head, as ordered.
   - **GLM arXiv:2204.06062** (Grigsby–Lindsey–Masden, v2 Apr 2024) —
     MANDATORY CREDIT (the abs page read FIRST-HAND this session):
     generalized PL Morse theory for ReLU network functions; the
     canonical polytopal complex K(F); local complexity arbitrarily
     high. The constant-cell/concurrence notion's analytic home; the
     λ152 C-6 rider carried VERBATIM: their prevalence statements are
     asymptotic/box-relative; this probe measures the box-sensitivity
     structure exactly on a frozen cohort. The concurrence terminology
     rule binds every restatement below ("concurrence" = λ105
     concurrence-point-flat richness, k ≥ 3 wall lines through one
     exact rational in-box point — never unqualified "flat").
   - **arXiv:2512.24339** (Gokavarapu, v2 Jan 2026 — "Proof-Carrying
     Verification for ReLU Networks via Rational Certificates") —
     carried genre neighbour, read first-hand via the export API this
     session: exact PWL semantics as unions of polyhedra indexed by
     activation patterns; a rational certificate calculus with an exact
     proof kernel over ℚ. Never a box-scale sensitivity anatomy; the
     pattern-indexed semantics is exactly the object whose ±2/±4
     window-dependence the ladder measures (its rational-kernel
     discipline parallels this programme's exact-Fraction rule).
   - **Hanin–Rolnick 2019** — the classical anchor; the id verified
     FIRST-HAND via the export API this session (1901.09021, "Complexity
     of Linear Regions in Deep Networks", ICML 2019, Hanin–Rolnick:
     region counts and boundary-distance scaling at initialization,
     generic-parameter theory) — the classical region-count
     scale-dependence credit, carried; never an exact box-scale
     anatomy on a frozen cohort.
3. **Own targeted scan (executed this session at the head, BEFORE this
   skeleton; honest provenance)**: websearch integration **DEAD**
   (0/3 probes, INCLUDING the trivial control probe — "arxiv ReLU
   neural network" returned nothing; weaker than λ161's LIVE 2/2,
   consistent with λ156's dead 0/4; recorded honestly). The arXiv
   export API over HTTPS complement (the websearch route fell back per
   the binding discipline): `all:"flat regions" AND all:"ReLU"` (0
   results); `all:"constant region" AND all:"piecewise linear"`
   (0 results); `all:"linear regions" AND all:"ReLU"`
   date-sorted descending (15 results read: the standing engaged set +
   count-level theory — KAN tight bounds 2611.07973, intrinsic
   information-theoretic region analysis 2610.36864, region-reduced
   optimization 2609.31380 [the programme-level watch already carried
   to λ158's line, NOT this lane's], 1D ReLU complexity 2512.08091,
   ternary lower bounds 2507.16079, SSL region tracking 2604.24393,
   Gaines–Bi 2606.07728 [C-2's mandatory read, engaged by λ161], and
   the fresh DL101 survey 2611.24980) — **NO fresh < 6-month adjacency
   for flat-region box-scale sensitivity / inner-box ladders / exact
   boundary-law universality censuses**. NO scan treated as
   exhaustive; every verdict scan-grade only, never load-bearing.
   **Scan verdict**: the register's SCOPED-NOVEL-at-measurement-level
   verdict carries (trap risk LOW — the object is the programme's own
   registered law; the external genres credited above).
4. **Compute policy**: minutes-scale only, nice 19, ≤ 5 CPU-min HARD
   ceiling; single core; no corpus rebuild, no new census — frozen
   joins + the verbatim machinery recomputes + this lane's ladder
   pass. Pilot-timed cost projection at L0 (first 200 nets); the
   declared fallback ONLY if the projection exceeds the ceiling:
   the stride-2 deterministic subsample (every 2nd net of the 3,902 =
   1,951 nets), reported as such in every table, never silent.
5. **Discipline (binding)**: exact `fractions.Fraction` in EVERY
   cell/criterion decision — patterns, box coordinates, interval
   endpoints, categories, squared distances, counts, class
   memberships, bar comparisons (F2: any float in a decision path =
   KILL; floats only in timing records and declared display
   descriptives). `probe_pair87.py` NEVER imported (standing rule; not
   needed here — no import path reaches it; asserted at run end);
   `l78-fg-p1-verify2.py` NEVER imported; `run_fc1.py` loaded via the
   sanctioned importlib idiom (`sys.dont_write_bytecode = True`;
   main-guard verified by λ105/λ115/λ135/λ149/λ154/λ156/λ161). Frozen
   lane machinery COPIED VERBATIM with dated provenance and
   byte-verified at pins time (ast source-segment comparison; a
   mismatch aborts — the λ149/λ154/λ156/λ161 battery precedent).
   Read-only EXCEPT `audits/lambda162-box-ladder/` (+ the STATE.md tail
   registration at close with own labels λ162/unit 178 + the ONE dated
   CRITIC-PROTOCOL amendment at close consuming λ162/unit 178 → NEXT
   FREE: λ163/unit 179). Results PROVISIONAL (§28); both-way bar
   reading; bar text VERBATIM, never shopped; graded middles reported
   as measured, never elevated.
6. **Cross-instrument contradiction with frozen records: STOP,
   record, report** (the λ138 F1 precedent). Byte-identity gate
   failure or substrate disagreement with its frozen source: STOP and
   report rather than patch. The B=2/B=4 reproduction gates are F1:
   a mismatch vs the frozen λ149/λ156 records is a KILL (substrate
   break), never patched around.

---

## 1. THE OBJECT (register §C-5 item 1, l.149, VERBATIM)

> 1. **The object.** λ156's closed form — conc ∧ ¬cc(±2) ⟺ every ±4
> flat cell avoids the open (−2,2)² box — held 64/64 at ONE box pair
> (inner ±2, outer ±4), with the edge-coincident-kink mechanism (46/48
> closure-touch nets) and the instrument check clean (0/489
> interior-meeting; control 10/10). λ149 measured C4 EXACT at ±4
> (conc ∧ ¬cc4 = 0, 3,902/3,902) — so the exception class VANISHES
> somewhere between the ±2 and ±4 rungs, and nothing is measured in
> between or below. **BOX-LADDER := the law's box-scale universality
> census at a declared inner-box ladder B ∈ {1, 3/2, 2, 3} (outer
> frozen ±4) over the 3,902-net concurrence population**: per rung —
> the cc(B) column recomputed (the λ149 cell machinery at the declared
> box), the exception class conc ∧ ¬cc(B), the λ156 geometry pass
> (every ±4 flat cell vs the open B-box, READING-A interior-meeting
> semantics), the generalized instrument check (the geometric route's
> census vs the cc(B) column), and the boundary-mechanism read (the
> edge-coincident share at each rung). Claims: INTERPRETABILITY/
> instrument — λ156's RECORDED→EXPLAINED upgrade generalizes to
> box-UNIVERSAL (the law holds at every rung) or a NEW scale-sensitivity
> datum registers (the law is box-pair-specific); the 16 strictly-away
> nets' status (outside the B=2 closure-touch majority) is co-reported
> per rung. SCOPE: the 3,902-net concurrence population; exact
> rationals; the criterion frozen BOTH WAYS per rung at L0 (the λ156
> §2.1bis discipline).

**The frozen-record context (pinned at L0 from the machine records,
the §3.2.8 standing rule)**: λ156's law (adjudicated f8ba668):
READING-A satisfied 64/64 = 100% at B=2 (≥ 61/64 line); the
instrument negative clean (0 of 489 flat slab-cells interior-meet the
open ±2 box; positive control 10/10); the closure reading mixed
16/64 = 25% (48 closure-touch, min-d² census 0×48 / ¼×4 / 1×11 /
5⁄4×1); the mechanism EDGE-COINCIDENT KINKS 46/48 closure-touch nets
(15 both); λ149: C4 3,838/3,902 = 1919/1951, the 64-net exception
list frozen in `l149-l3-table.json` (byte-identical to
`l149-l3-verify.json` targets); C4 EXACT at ±4: conc ∧ ¬cc4 = 0
(box4 table 100-cell = 0); cc(±2) 8,579/8,821; cc4 8,768/8,821.

**The strictly-16 list (pinned first-hand from
`l156-l2-anatomy.json` per_net_table, net_category ==
strictly-away)**: 525, 2350, 3400, 3473, 3532, 4167, 4418, 5747,
6238, 6446, 7792, 8446, 8547, 8958, 9473, 9875 (16 nets; asserted ==
the min_d² > 0 set at L0).

**The named twins (the mechanism's canonical witnesses, carried)**:
7164 / 9020.

---

## 2. THE FROZEN SPEC (register §C-5 items 3–5, VERBATIM)

### 2.0 The seed probe (register item 3, l.151, VERBATIM)

> 3. **Seed probe** (prereg spec; ≤ 5 CPU-min). L0 (seconds): the
> pins — the ladder frozen {1, 3/2, 2, 3}; the machinery's box
> parameterization verified at B=2 and B=4 against the frozen λ149/λ156
> records (byte-identity gates; F1); the criterion + instrument-check
> specs frozen BOTH WAYS per rung (the λ156 §2.1bis precedent: any
> degenerate reading repaired by a DATED pre-L1 amendment, never
> post-hoc). L1 (seconds–minutes): per rung — the cc(B) column over
> the 3,902; the exception class; the geometry pass; the instrument
> check. L2 (seconds): the law table + the mechanism read + the
> strictly-16 co-report. **Bars (frozen)**: **BAR-LADDER-LAW**: at
> EVERY rung, the exception class satisfies the criterion on ≥ 95% of
> its members AND the instrument check is clean (the geometric census
> matches the cc(B) column exactly) — λ156's law is BOX-UNIVERSAL on
> the declared ladder; the box-sensitivity note's explanation
> generalizes; the vanishing between B=2 and B=4 is measured as the
> class's monotone dissolution. **BAR-LADDER-BREAK**: some rung fails
> either leg (the closed form < 95%, or the equivalence breaks) — a
> NEW box-scale sensitivity datum registers; the law is box-pair-
> specific and the failure rung is named with its exact structure.
> Both registrable. Falsifiers: F1 the B=2/B=4 reproduction mismatch
> vs the frozen records (KILL — substrate break); F2 floats in any
> cell/criterion decision (KILL); F3 a rung added after L1
> (prohibited). **Cost ceiling: ≤ 5 CPU-min.**

### 2.1 THE CRITERION + INSTRUMENT-CHECK SPECS FROZEN BOTH WAYS PER
### RUNG, AT L0 (the λ156 §2.1bis discipline; F3's both-branches rule)

**The substrates (semantics VERBATIM from the frozen machinery)**:
the cc(B) column per net = the λ149 cell machinery at the declared
box — `flat_cells(f, inv, -B, B)` over the FULL normalized κ_v
candidate inventory (`origin_lines_gen` + `norm_line`, the λ134/λ137
route; ALL inventory lines enter the sign-pattern computation and the
`grad_exact` δ-bound — the λ94/λ138 sign-pattern dedup convention),
`f = reps.net_eval(universe_net(params_n), x)`; a net carries cc(B)
iff its flat-pattern count at the B box is ≥ 1. The census-box
convention governs (λ153 §1.4: the census records' `certified_M` is
context only — never a box here); the outer box is FROZEN at ±4
(`M_BOX = 4`, base_rate_census l.87); every rung box B is an exact
`Fraction` (1, 3/2, 2, 3) with 0 < B ≤ 4.

**The geometric route (the λ156 geometry pass, READING-A semantics)**:
per net, the ±4 flat slab-cells enumerated exactly (`geom_cells` over
the same inventory, the flat-pattern set from the ±4 machinery run);
per rung B, a cell **interior-meets the open B box** iff its open
region contains a point with |x| < B ∧ |y| < B (the exact
`cell_interior_witness(cell, box=B)` interval-arithmetic test — no
sampling).

**THE LAW'S CRITERION AT RUNG B (the closed form, READING-A — the
bar-carrying reading at EVERY rung per the §3.2.4 ruling)**: a net
**satisfies** iff NO ±4 flat slab-cell interior-meets the open
(−B, B)² box. **Failure branch (declared now, both ways)**: a member
of the exception class E(B) that fails (some ±4 flat cell
interior-meets the open B box) is simultaneously an instrument-check
MISMATCH at that rung (its cc(B) flag is false by E(B) membership
while the geometric census is true) — the failure is named per net
with its exact cell (slab, bounds, pattern, witness), counted in BOTH
legs, and NEVER repaired post-hoc; the divergence protocol (§2.3)
governs the response.

**THE EXCEPTION CLASS AT RUNG B**: E(B) := the 3,902-net concurrence
population's members with cc(B) false (conc ∧ ¬cc(B) — the λ149 C4
exception-class definition at the declared box). Monotonicity
declared at L0 from the avoidance semantics alone (no measurement):
B′ < B ⟹ E(B) ⊆ E(B′); hence E(3) ⊆ E(2) = the frozen 64 ⊆
E(3/2) ⊆ E(1), and E(4) = ∅ by the frozen λ149 datum (conc ∧ ¬cc4 =
0, re-pinned at L0). The ladder measures |E(B)| at every rung — the
class's monotone dissolution from the frozen 64 down to the frozen 0.

**THE GENERALIZED INSTRUMENT CHECK AT RUNG B (the second leg)**:
over ALL 3,902 concurrence nets, the geometric census flag
("some ±4 flat slab-cell interior-meets the open B box") must EQUAL
the machinery's cc(B) flag on EVERY net (both mismatch directions
counted separately: machinery-true/geometric-false and
machinery-false/geometric-true). Clean ⟺ 0 mismatches over 3,902
("matches the cc(B) column exactly").

**STRUCTURAL PRE-ANALYSIS (recorded at prereg; logic from the pinned
machinery alone, no measurement — the λ156 §2.1 T1/T2/C precedent,
generalized to any B with 0 < B ≤ 4)**:

- **(T1′) Pattern-determined gradient (box-free)**: f's affine form
  on an arrangement cell is fixed by the activation states, fixed by
  the sign vector w.r.t. the inventory — a function of the point, not
  the box. Hence the flat decision for a pattern is box-independent,
  and the λ94/λ138 pattern dedup is sound at every rung.
- **(T2′) Decomposition completeness at every B**: interior slab
  boundaries of `boundary_xs(walls, −B, B)` are exactly the in-box
  wall–wall intersection x's (box-independent: any intersection
  inside the B box is inside ±4) plus edge-crossing x's; within an
  open B-slab no wall crosses a horizontal box edge (else that x is a
  boundary) and no in-box wall–wall crossing occurs (else that x is a
  boundary), so the interior walls' y-ordering is fixed over the slab
  and every open subregion of the B box owns a B slab-cell whose
  sampled midpoint it contains. The B-cells are exactly the
  restrictions of the ±4 cells to the B box (same pattern, same
  affine form).
- **(C_B) The generalized criterion–flag identity**: a net's cc(B)
  column fires ⟺ some ±4 flat slab-cell interior-meets the open B
  box. (⟸: a meeting flat region owns a B-cell with the same flat
  pattern by T2′. ⟹: the B flat cell's midpoint lies strictly inside
  the open B box, inside a ±4 cell of the same flat pattern by T2′.)
  **This lane's per-rung instrument check is thereby an INDEPENDENT
  geometric census of the machinery's box-parameterized column; the
  only possible failure modes are (a) an instrument defect in the
  machinery's box parameterization at some rung (the
  BAR-LADDER-BREAK equivalence leg — the registrable scale-sensitivity
  datum) or (b) a defect in THIS lane's geometry (F1-class, killed by
  the audit + the B=2 control byte-comparison).** Recorded at L0 so
  the test's structure cannot be claimed post-hoc (F3).
- **(Openness corollary, box-free)**: the λ156 §2.1bis openness
  theorem (an open region meets the closed box ⟺ it meets the open
  box — the ball argument) holds at EVERY B. Consequences, declared
  NOW: (i) any "open cell vs closed B box" reading is PROVABLY
  DEGENERATE at every rung (≡ READING-A) — no reading of that shape
  will be entertained, and none is needed; (ii) the per-cell
  consistency assertion (no interior meeting at B ⟹ the
  `cell_boundary_contact` test at B MUST come back empty) runs on
  every non-meeting cell at every rung — a hit is an instrument bug
  in this lane's interval arithmetic (F1-class); (iii) the STRICT
  closed-box reading at rung B is the CLOSURE reading (the §2.1bis
  repaired reading, generalized): a net satisfies it iff every ±4
  flat cell's closure is disjoint from [−B, B]² ⟺ the net's flat-cell
  min exact squared closure-distance to the B box is > 0 — co-reported
  per rung with its own ≥ 95% line, NEVER bar-carrying (§3.2.4).

**Pre-committed bar arithmetic (frozen, per rung)**: LAW leg 1 fires
at rung B iff |{m ∈ E(B) : m satisfies READING-A(B)}| / |E(B)| ≥
95/100 (exact Fraction comparison; the integer line n_B := the least n
with n/|E(B)| ≥ 95/100 stated per rung). **The empty-class edge case
declared NOW**: if |E(B)| = 0 at any rung, leg 1 is VACUOUSLY
satisfied (recorded as vacuous-true with count 0/0), the dissolution
datum registers |E(B)| = 0, and leg 2 (the instrument check) STILL
runs in full over the 3,902. LAW leg 2 fires at rung B iff the
instrument check is clean (0 mismatches). BAR-LADDER-LAW fires iff
BOTH legs hold at EVERY rung of the frozen ladder {1, 3/2, 2, 3};
BAR-LADDER-BREAK fires iff SOME rung fails either leg — the failure
rung named with its exact structure (the failing leg, the failing
nets, the exact cells/witnesses). B=2 is the CONTROL RUNG: its
expected outcome is the frozen λ156 result (law 64/64, census clean)
— any B=2 divergence is an F1-class substrate break (KILL), not a
BREAK-bar datum.

**THE BOUNDARY-MECHANISM READ (frozen rule, operationalizing λ156's
adjudicated mechanism datum; validated at L0 against the frozen
record)**: a closure-touch member m ∈ E(B) (min closure-d² to the
closed B box == 0, no interior meeting) is **EDGE-COINCIDENT** iff
at least one of:
- **(KINK-ON-EDGE)** some ±4 flat slab-cell of m has a y-bound of
  kind `wall` with line (a, b, c), a == 0 (horizontal), b ≠ 0, and
  (−c/b) == ±B exactly — a horizontal kink line lying exactly on the
  box edge, bounding the flat cell;
- **(SLAB-ON-EDGE)** some ±4 flat slab-cell of m has a slab boundary
  xl == ±B or xr == ±B exactly.
"both" := both types occur. **L0 validation target (F1-class)**: the
rule applied at B=2 to my recomputed geometry of the 64 MUST
reproduce the frozen λ156 mechanism datum: edge-coincident on
46/48 closure-touch nets, 15 both. A divergence is a substrate
surprise → STOP, record, report (never patch the rule post-hoc).

**THE STRICTLY-16 CO-REPORT (frozen list, §1)**: per rung, each of
the 16 pinned B=2 strictly-away nets is co-reported with: E(B)
membership; its rung-B net category (interior-meeting /
closure-touch / strictly-away); its exact min d² to the closed B box;
its edge-coincident status at B. Descriptive only, never bar-carrying
(the register's named co-report; the twins 7164/9020 called out
alongside as the mechanism's canonical witnesses).

### 2.1ter DATED PREREGISTRATION AMENDMENT — THE MECHANISM RULE'S
### "BOUNDING THE FLAT CELL" PINNED TO THE CLOSURE-TOUCH CELL
### (recorded 2026-11-22, ~17:40 CET, BEFORE the L1 ladder pass ran on
### the class — the λ156 §2.1bis precedent class: a dated validity
### repair of an under-specified frozen rule, NOT a bar redraw)

**The discovery (pre-L1, at derisk-validation time — no ladder class
results exist yet, no probe has run on the population)**: the §2.1
mechanism rule as first frozen says "some ±4 flat slab-cell of m"
without pinning WHICH flat cell carries the coincidence. Tested
first-hand this session against the frozen λ156 geometry records
(`l156-l1-geometry.jsonl`, all 64 nets, every cell field), the
unpinned reading yields edge-coincident on **48/48** closure-touch
nets with **19 both** — it CONTRADICTS the frozen λ156 validation
target (46/48, 15 both; report §2.1's own L0 gate, the datum the
rule is declared to reproduce). The unpinned reading is therefore
provably NOT the reading λ156's adjudicated datum was taken under.

**The root cause**: λ156's own prose pins the carrier — "the flat
cells are the OUTSIDE band of a kink line that coincides with the
box edge" (l.706–708) — the coincidence lives on the cell whose
closure actually reaches the box, not on any flat cell of the net
that happens to carry a coincident bound line. The divergent nets
under the unpinned reading are named: 1066 and 9114 carry
slab-boundary coincidences ONLY on strictly-away (closure-d² > 0)
flat cells — their nearest flat structure touches nothing at x =
±2; the 4 extra "both" nets carry one of the two features only on
strictly-away cells.

**The resolution (recorded before L1)**: the KINK-ON-EDGE and
SLAB-ON-EDGE features must occur on a ±4 flat slab-cell of m that
is itself **CLOSURE-TOUCH at the rung box** (exact closure-d² == 0
to the closed B box, no interior meeting). The amended rule
reproduces the frozen datum EXACTLY when applied to the frozen
records: **46/48 union, 15 both** (verified first-hand this
session). A side-restriction variant was also tested and REJECTED:
requiring the kink to bound the closure-touch cell on the outside
side only yields 46/14 — it breaks the 15-both target; only the
closure-touch-cell restriction reproduces both frozen numbers.

**Why this is a validity repair, not bar-shopping**: the mechanism
read is DESCRIPTIVE at every rung (never bar-carrying — §1/§2.1);
the L0 validation target (46/48, 15 both) is UNTOUCHED and remains
the binding anchor; the amended rule is strictly HARDER to satisfy
than the unpinned one (a subset condition on the carrier cell), so
the repair can only shrink the measured edge-coincident shares,
never inflate them. F3 status: the ladder rungs {1, 3/2, 2, 3}, the
bars, the criterion, the instrument-check specs, the audit/control
sets, and the divergence protocol are all untouched; this amendment
exists only to make the §2.1 L0 mechanism validation decidable
against the frozen datum. Committed + pushed BEFORE the L1 run.

### 2.2 The audit + control sets (frozen)

- **The B=2 control byte-comparison (the F1 control, strongest
  form)**: my recomputed B=2 geometry over ALL 64 exception-class
  nets must be BYTE-IDENTICAL to the frozen
  `l156-l1-geometry.jsonl` on every geometric field — per cell:
  pattern, slab, ylo, yhi, mid, verts, category, meets_open, d2,
  witness; per net: net_category, min_d2, readingA_sat,
  readingB_sat, n_flat_slabcells, flat_patterns — plus the L2
  aggregates (net-category census 48/16; min-d² census 0×48, ¼×4,
  1×11, 5⁄4×1; instrument negative 0 interior-meeting cells over the
  class; closure-touch cell census 144). ANY divergence = F1 (KILL —
  substrate break).
- **The 10-net F1 audit subsample (the λ156 stride-7 set, frozen)**:
  85, 1618, 2821, 3656, 4342, 6238, 7792, 8547, 9114, 9895 — end-to-end:
  the four frozen l2 counts (cells_box2/4, flat_cells_box2/4) == my
  machinery recompute; the λ137 census wall-key join (my on-box
  inventory key set == the census `walls` keys); the geometric
  flat-pattern set == the machinery's; the Leg-A concurrence witness
  recompute (`flats_of` over the record's stored functional on-box
  wall lines) == the stored `flats_func` (the λ156 per-net-pass
  asserts, all four).
- **The positive control per rung (the λ155 control-both-ways
  precedent, generalized)**: the first 10 nets in sorted net-id order
  among the 3,902 with the recomputed cc(B) TRUE — my geometric route
  MUST find ≥ 1 interior-meeting flat cell on EVERY one (by C_B it
  must); < 10/10 = my instrument is broken (F1-class; investigate,
  kill — the negative side is only meaningful if the same instrument
  detects the positive side). The sets are deterministic functions of
  the recomputed columns; recorded per rung in the L0/L1 records.
- **The per-net machinery asserts over the full population (F1-class,
  in the L1 pass)**: per net — the λ137 wall-key join (0 mismatches
  tolerated); at the B=2/B=4 gate columns, the four frozen l2 counts
  == my recompute for every one of the 8,821 clean-denominator nets
  (the strongest form of the register's "byte-identity gates"; the
  frozen l2 file covers the full denominator).

### 2.3 The divergence protocol (frozen, pre-committed)

If ANY instrument-check mismatch appears at ANY rung: (1) name the
net + rung; (2) run the full F1 end-to-end cross-check on it
(machinery vs geometry vs the frozen columns at B=2/B=4); (3) if my
MACHINERY diverges from the frozen record at B=2 or B=4 → **F1 KILL**
(substrate break — STOP, report); (4) if my GEOMETRY diverges from my
machinery on the audit/control sets → **F1 KILL** (this lane's
instrument bug — STOP, report); (5) if both routes are
self-consistent and the mismatch survives at a NON-frozen rung
(B ∈ {1, 3/2, 3}) — the mismatch is REAL: it is the
BAR-LADDER-BREAK equivalence-leg datum, recorded per net with the
exact cell (slab, bounds, pattern, witness) and the failing leg, and
the lane proceeds to the L2 bar read (BREAK fires); never silent, and
NEVER a post-hoc reading repair (any degenerate-reading discovery
before L1 class results exist is a DATED pre-L1 amendment per the
§2.1bis precedent; after L1, nothing is amended — the measured table
stands).

---

## 3. L0 — THE PINS + BYTE-IDENTITY GATES (frozen; "seconds" grade)

1. **The verbatim battery (the λ156 16/16 idiom, extended)**: the 16
   λ149 cell-machinery copies (`state_masked_forms`, `f2s`,
   `canonical_line`, `clip_interval`, `seg_of_line`, `flats_of`,
   `universe_net`, `origin_lines` from base_rate_census.py;
   `boundary_xs`, `grad_exact`, `flat_cells` from l138_l2_strata.py;
   `_gcd3`, `norm_line`, `state_masked_forms_gen`, `origin_lines_gen`,
   `parse_params` from l137_sheaf.py) byte-verified THREE-WAY: my copy
   == the emission source == λ149's copy == λ156's copy (the chain
   closure λ156 established, extended one link). PLUS the λ156
   geometry-pass primitive copies (15 functions: `bound_y`,
   `bound_xset_below`, `bound_xset_above`, `isect`, `iv_nonempty`,
   `geom_cells`, `cell_interior_witness`, `cell_interior_meets`,
   `cell_boundary_contact`, `cell_entirely_inside`, `pt_seg_d2`,
   `seg_seg_d2`, `poly_box_d2`, `pt_box_d2`, `serialize_bound`)
   byte-verified against `l156_c4residue.py` (committed 4146ec2 — the
   register's frozen substrate). `classify_cell` is NOT copied: its
   `poly_box_d2(cell["verts"])` call binds the ±2 box edges through
   the module-level default (a latent box-threading gap at B ≠ 2);
   this lane's own `classify_cell_b(cell, B)` recomposes the SAME
   primitives with the rung box threaded explicitly (the one declared
   adaptation, dated here; the B=2 control byte-comparison of §2.2
   validates the recomposition against the frozen λ156 output). Any
   battery mismatch aborts (F0-class, the λ161 two-pre-run-repair
   precedent: repairs to COPIES/BATTERY only, dated, pre-L1, never to
   the frozen classes/spec).
2. **The ladder pin**: B ∈ {F(1), F(3/2), F(2), F(3)} frozen (F3: no
   rung added after L1); outer box F(4); the census-box convention
   declared (certified_M context-only).
3. **The population pins (the frozen concurrence population, three
   ways, the register's "reproduced three ways" made first-hand)**:
   (a) the l1-join `flat_rich` true count == 3,902; (b) the λ105
   census records' `flat_rich` true count over the clean denominator
   == 3,902 (same set); (c) the l3 marginal concurrence count ==
   3,902. The population list (sorted net ids) frozen in the L0
   record.
4. **The 64-list byte-identity gate (the λ156 gate, re-run)**: the
   l3-table C4 exceptions == the l3-verify targets (sorted, 64);
   every member flat_rich ∧ flat_cells_box2 == 0 ∧ flat_cells_box4 ≥
   1 in the frozen columns; the graded-verdict numbers pinned (1919/
   1951; |exceptions| 64; pairwise i∧¬ii 64; cc4 8,768; box4 100-cell
   == 0).
5. **The B=2/B=4 reproduction gates (F1)**: my machinery recompute
   over ALL 8,821 clean-denominator nets — the four columns
   (cells_box2, flat_cells_box2, cells_box4, flat_cells_box4) == the
   frozen `l149-l2-cells.jsonl` row on EVERY net (byte-identity);
   derived: my E(2) == the frozen 64 list (byte-identical); my E(4)
   == ∅ over the concurrence population (the conc⟹cc4 exactness
   re-pinned); cc(±2) marginal 8,579; cc4 marginal 8,768.
6. **The B=2 control byte-comparison (§2.2)**: my rung-B=2 geometry +
   mechanism rule over the 64 == the frozen λ156 records on every
   field (incl. the mechanism validation 46/48, 15 both); the strictly
   16 pinned (== the §1 list); the audit-10 asserts (§2.2).
7. **The strictly-16 + twins pins**: the §1 list asserted against the
   frozen anatomy record; 7164/9020 carried.
8. **The cost pilot**: the first 200 concurrence nets timed through
   the full per-net ladder pass; projection vs the ≤ 5 CPU-min
   ceiling; the declared stride-2 fallback fires ONLY on a
   projected overrun (recorded, never silent).

## 4. L1 — THE LADDER PASS (frozen; "seconds–minutes" grade)

Per net of the 3,902 (single pass, all rungs):

1. Params from the census record's own `params` field (strings
   coerced `F()` at load — the witness-#1 silent-float lesson);
   inventory per the verbatim route; **the λ137 wall-key join check**
   (byte-identical keys; mismatch = STOP).
2. The ±4 machinery run (`flat_cells` at ±4; flat-pattern set) +
   the geometric ±4 enumeration (`geom_cells`) — ONCE per net, the
   cell geometry STORED (slab, bounds, mid, vertices per cell).
3. Per rung B ∈ {1, 3/2, 2, 3}: the cc(B) column run
   (`flat_cells(f, inv, -B, B)`); the geometric census flag
   (`cell_interior_witness(cell, box=B)` per stored flat cell — the
   exact interior witness recorded on meeting cells); the
   openness-contrapositive assert on every non-meeting cell
   (`cell_boundary_contact` at B MUST be empty); the per-cell
   closure classification + exact min squared closure-distance
   (`poly_box_d2` with the B-box edges passed EXPLICITLY — the §3
   item 1 adaptation) on E(B) members; the edge-coincident rule
   (§2.1) on closure-touch members.
4. The exception class E(B) per rung; the law-leg-1 count; the
   instrument-check mismatch census (both directions, per net); the
   nested-monotonicity assert (E(3) ⊆ E(2) ⊆ E(3/2) ⊆ E(1)); the
   positive control (first 10 cc(B)-true nets) per rung.
5. Records: `l162-l1-pernet.jsonl` (per net: the four cc(B) flags,
   the four geometric flags, the four match bits, per-rung category
   for E(B) members) + `l162-l1-exception.jsonl` (per rung, per
   E(B) member: cells' rung categories, min d², witness, mechanism
   bits) — exact Fractions serialized as strings; floats NEVER in
   decision paths.

## 5. L2 — THE LAW TABLE + BAR READ (frozen; "seconds" grade)

1. **The law table** (one row per rung): |E(B)| (the dissolution
   datum); law-leg-1 count/fraction + the n_B integer line + the
   vacuous flag if empty; leg-2 instrument-check verdict (mismatch
   counts both directions + the named diverging nets if any); the
   closure co-report (closure-touch vs strictly-away among E(B) +
   its own ≥ 95% line); the edge-coincident share among closure-touch
   E(B) members (kink/slab/both); the strictly-16 statuses; the twins
   callout; the B=2 control row (expected == the frozen λ156 result).
2. **The bar read VERBATIM both ways, none silent** (§2.0):
   BAR-LADDER-LAW / BAR-LADDER-BREAK; graded middles (e.g. leg 1 in
   [90%, 95%) at some rung with leg 2 clean) reported as the measured
   table, never elevated; the monotone-dissolution statement (the
   |E(B)| profile vs the frozen endpoints 64 at B=2 and 0 at B=4).
3. **The falsifier status**: F1 (the gates + the audit + the control
   + the join asserts — any fire named with the diverging
   instrument); F2 (the exactness audit — a float scan of every
   decision path, asserted); F3 (the ladder frozen at the skeleton —
   no rung added after L1; any pre-L1 amendment dated per §2.3).
4. `results-l162.json` written ATOMICALLY (temp + rename).

## 6. EXACTNESS (F2, binding)

`fractions.Fraction` in EVERY decision path: patterns, box
coordinates, interval endpoints, positions, categories, squared
distances, class memberships, counts, bar comparisons, the ladder
rungs themselves (1, 3/2, 2, 3 as Fractions — never floats; the JSON
serialization uses exact strings). Floats appear ONLY in timing
records and declared display descriptives (percentages shown to the
reader). Any float in a decision path = KILL.

## 7. COST BUDGET (honest, pre-committed)

≤ 5 CPU-min HARD ceiling. Estimates at skeleton time from the frozen
measured precedents: λ149's own l2 run measured 0.0048–0.0059 s/net
for BOTH box columns (~2.5 ms per `flat_cells` run) — the B=2/B=4
gate over 8,821 nets ≈ 45–90 CPU-s; the ladder rungs {1, 3/2, 3} over
3,902 ≈ 30–60 CPU-s; the ±4 geometric enumeration ≈ 15–30 CPU-s; the
E(B) closure passes + the B=2 control ≈ 10–30 CPU-s; pins/batteries
≈ seconds. Projected TOTAL ≈ 2–3.5 CPU-min, under ceiling with
margin; the L0 pilot prices it exactly; the declared stride-2
fallback exists but is NOT expected to fire. Nice 19 throughout; the
CPU seconds measured (`time.process_time`) and reported.

## 8. NOVELTY / CREDITS (the register's mandatory riders, binding)

- **GLM — arXiv:2204.06062** (read first-hand §0.2): MANDATORY CREDIT
  — the analytic complexity theory of ReLU functions; the
  concurrence-point-flat notion's analytic home; the terminology rule
  binds every restatement. Declared delta (the λ152 rider VERBATIM):
  their prevalence statements are asymptotic/box-relative; this probe
  measures the box-sensitivity structure exactly on a frozen cohort.
- **arXiv:2512.24339** (read first-hand §0.2): the exact PWL
  region-semantics genre neighbour — pattern-indexed polyhedra with
  rational certificates; never a box-scale sensitivity anatomy; the
  pattern-indexed semantics is exactly the object whose window-
  dependence the ladder measures.
- **arXiv:2611.16003 (Fit-LRP)** (read first-hand §0.2 — the
  register's MANDATORY genre note for this lane): verification
  relaxations over NON-BOX polytopes; the shared vocabulary is
  "box", the objects disjoint — verification abstractions vs exact
  flat-region box-sensitivity; the boundary staked first-hand at the
  head, as the register ordered.
- **Hanin–Rolnick 2019** (id verified first-hand §0.2): the classical
  region-count scale-dependence credit — count-level,
  generic-parameter theory; never an exact box-scale census of a
  registered boundary law on a frozen cohort.
- **Own scan (§0.3, honest)**: websearch DEAD 0/3 this session; the
  arXiv export API over HTTPS live (3 targeted queries); NO fresh <
  6-month adjacency for flat-region box-scale sensitivity. Scan-grade
  verdict: the register's SCOPED-NOVEL at measurement level carries
  (trap risk LOW). NO scan treated as exhaustive.

## 9. MACHINERY PROVENANCE (declared before implementation)

COPIED VERBATIM with dated provenance into this lane's probe file
(never imported as engines): the 16 λ149 cell-machinery functions
(sources: base_rate_census.py, l138_l2_strata.py, l137_sheaf.py —
three-way chain closure per §3.1); the 15 λ156 geometry-pass
primitives (source: `l156_c4residue.py` at 4146ec2). `run_fc1.py`
loaded via the sanctioned importlib idiom (guarded,
`sys.dont_write_bytecode`). NOT COPIED: `classify_cell` (the §3.1
box-threading adaptation, this lane's own recomposition, validated
by the B=2 control byte-comparison); `load_targets` and λ156's
per-net anatomy assembler (this lane's own ladder assembler supersedes
them — new code, clearly separated). NEVER IMPORTED:
`probe_pair87.py`, `l78-fg-p1-verify2.py` (stateful module-level
execution; no import path reaches either — asserted at run end).
THIS LANE'S NEW CODE (clearly separated, documented as such): the
rung-parameterized classifier `classify_cell_b`; the per-rung
B-box vertex/edge constructors (`box_verts(B)`, `box_edges(B)` —
exact Fractions); the mechanism rule (§2.1); the ladder driver, the
law-table assembler, the atomic results writer. The flat DECISION is
always the machinery's; the geometric LOCATION is the λ156 pass's;
this lane's new surface is ONLY the rung loop + the mechanism rule +
the law table.

## 10. DEPENDENCY CHECK (register §C-5 item 5, l.153, VERBATIM)

> 5. **Dependency check.** Substrates frozen: the λ149 cell machinery
> (the λ156 16/16 battery's byte-identical copies), the λ156
> geometry pass (committed, 4146ec2), the census records + the
> frozen concurrence population (3,902 = the λ105/λ149/λ154
> marginal, reproduced three ways in the record), the λ105 witness
> columns. Queue screen, ONE-BY-ONE: λ156 is the PREDECESSOR whose
> law this extends along the SCALE axis — a new object in the
> λ149→λ156 predecessor-extension class (never a re-run: the B=2
> anatomy is the CONTROL rung, verified at L0); exp-047 (concurrence
> arity — different axis); exp-053 (canonicity — different object);
> exp-045 (in flight — untouched); exp-046/exp-048/exp-054/EXP-055/
> chirotope — different objects; H022/H023/H013/H025 — different
> objects; **λ158/H024 (in flight) — no overlap (query-side product
> frames vs a box-scale structure census)**.

First-hand confirmations this session: no `lambda162*`/`lambda163*`
directory or commit exists; λ158's files on the wall (modified
report + untracked results-l158.json) are its own, untouched;
exp-045's heavy slot untouched; the NEXT FREE marker is λ162/178
(ledger tail read in full; last amendment 59a20ca).

## 11. THE NEGATIVE BAR (register §3.2.4, binding on this lane)

**λ156's reading ruling**: READING-A interior-meeting semantics is
the bar-carrying reading at EVERY rung (box-prose carries λ149's
interior-meeting cc semantics — the criterion whose purpose is to
explain the ¬cc(B) flag must be read at the column's own detection
semantics); closure readings are honest stronger-form co-reports,
NEVER bar-carrying. Additionally binding: the register's §3.2.8
standing rule (every load-bearing premise number re-pinned at L0 —
done in §1/§3); the no-re-run rule (the B=2 anatomy is the CONTROL
rung, verified at L0 — this lane never re-reads a λ156 bar; the
ladder's new measurements are the {1, 3/2, 3} rows + the
dissolution profile + the full-population instrument checks).

## Dated log

- 2026-11-22 (~13:50 CET): lane fired. First-hand reads completed
  (§0.1: the register §C-5 + §3.2.4 + the scan-provenance notes; the
  0e83593 + eb5f765 adjudication layers; the λ156 lane record in full
  incl. its machinery + records + adjudication ruling; the λ149
  record + schemas; the λ161 predecessor format; the ledger tail +
  amendments; STATE.md; λ153's box-scope distinction). Mandatory
  external reads discharged BEFORE this skeleton (2611.16003 abs page
  first-hand with the delta staked; GLM 2204.06062 abs first-hand;
  2512.24339 via the export API; Hanin–Rolnick 1901.09021 id
  verified via the export API). Own scan honest (websearch DEAD 0/3
  incl. the control probe; arXiv API 3 queries, no fresh adjacency).
  THIS skeleton written and committed + PUSHED BEFORE any
  implementation or run. Bars frozen VERBATIM (§2.0); the criterion +
  instrument-check specs frozen BOTH WAYS per rung with the T1′/T2′/
  C_B structural pre-analysis and both failure branches (§2.1); the
  mechanism rule frozen + its L0 validation target (46/48, 15 both);
  the audit/control sets frozen (§2.2); the divergence protocol
  frozen (§2.3); the ladder frozen {1, 3/2, 2, 3} (F3); the strictly-16
  list pinned from the frozen anatomy record; the classified
  `classify_cell` box-threading adaptation declared (§3.1/§9); the
  declared stride-2 fallback (§0.4); F1/F2/F3 semantics frozen; the
  L0/L1/L2 specs frozen (§3–§5).
- 2026-11-22 (~17:40 CET): **§2.1ter DATED PRE-L1 AMENDMENT** (the
  mechanism rule's carrier cell pinned; the λ156 §2.1bis precedent
  class). Session CONTINUED (attempt 2; the attempt-1 session was
  silent at skeleton-only across λ163/λ164/λ165's landings). State
  re-verified first-hand: skeleton cf73a20 committed + pushed; NO
  probe file, no results, nothing uncommitted in this lane; λ163's
  covering amendment 108c434 consumed λ162/178 in-flight (recorded;
  NO ledger amendment owed at close — the tail will register it);
  NEXT FREE now λ165/181, consumed by λ165's close (not this lane's
  concern). Skeleton + λ156 machinery + all frozen schemas re-read
  first-hand this session; the frozen-record pins re-verified
  first-hand (l137 census 10,000 rows, 0 seg-None wall keys — the
  λ156 join idiom is safe population-wide; census flat_rich over
  the clean 8,821 == 3,902 == the l1-join set == the l3 marginal;
  the strictly-16/min-d²/net-category censuses from
  l156-l2-anatomy.json). The mechanism rule was derisk-validated
  against the frozen λ156 geometry records BEFORE any
  implementation: the unpinned reading (any flat cell) yields
  48/48 + 19 both and FAILS the frozen 46/48 + 15 both target; the
  closure-touch-carrier reading (§2.1ter) reproduces it EXACTLY
  (46/48, 15 both; the side-restriction variant 46/14 rejected).
  Amendment committed + pushed BEFORE the L1 run — F3 honored.
- 2026-11-22 (~18:10 CET): **THE REGISTERED RUN + DATED RESULTS
  LAYER — BAR-LADDER-LAW FIRES** (the full layer appended below the
  dated log; ALL PROVISIONAL §28, the orchestrator adjudicates
  first-hand). Three pre-registered-run code repairs to THIS LANE'S
  OWN audit/record code, all dated here, none touching the frozen
  classes/spec/bars/ladder (the λ161 two-pre-run-repair precedent
  class): (1) the pilot's ±4 cross-check compared the CELL count
  against the frozen FLAT-cell column — caught by the pilot itself
  on net 2 (17 vs 12), fixed to compare both columns; (2) the F2
  output scanner parsed the two .json records per-line — fixed to
  whole-file parse for .json; (3) the pilot's projected CPU numbers
  were floats inside l162-l0.json (timing-derived, run-varying —
  they would have broken the wrapper byte-compare) — moved to the
  declared timing-class file l162-timing.jsonl. The registered
  run's L1 data was produced END-TO-END by the final code (the
  `--all` pipeline re-ran L0+L1+L2 from scratch); the earlier
  partial runs never produced a measured law table (L2 first
  completed inside the registered run). Wrapper re-run
  deterministic.

---

## 12. THE REGISTERED RUN + DATED RESULTS LAYER (2026-11-22,
## ~18:10 CET) — BAR-LADDER-LAW FIRES: λ156's LAW IS BOX-UNIVERSAL
## ON THE DECLARED LADDER {1, 3/2, 2, 3} — the instrument check
## CLEAN at 15,608/15,608 net-rung comparisons; leg 1 = 100% at
## EVERY rung; the class's monotone dissolution measured
## 316 → 98 → 64 → 12 → 0. **ALL PROVISIONAL §28 — the orchestrator
## adjudicates first-hand.**

**The registered run** (nice 19, single core): `--all` = L0
(30.9 CPU-s) + L1 (45.2 CPU-s) + L2 (0.1 CPU-s) = **76.3 CPU-s ≈
1.3 CPU-min**, far under the ≤ 5 CPU-min HARD ceiling; the declared
stride-2 fallback did NOT fire (the L0 pilot over the first 200
nets: 2.37 CPU-s → L1 projection 46.3 CPU-s, total projection 77.2
CPU-s vs the 300 CPU-s ceiling). **The wrapper re-run protocol**
(snapshot → full re-run → byte-compare → restore): re-executed the
entire pipeline in 76.0 CPU-s; **all four decision-bearing outputs
BYTE-IDENTICAL** (l162-l0.json, l162-l1-pernet.jsonl,
l162-l1-exception.jsonl, results-l162.json; the declared
timing-class artifact l162-timing.jsonl excluded — it appends
per-run records; the four compared records are float-free and
run-invariant by construction). The probe is `__main__`-guarded
(verified in source by its own battery); `probe_pair87.py` /
`l78-fg-p1-verify2.py` never imported (asserted in source by the
same battery).

**The machinery + gates (L0, all clean, F1)**: the verbatim
battery **33 copies** — the 16 λ149 cell-machinery functions
FOUR-WAY (mine == emission source == λ149's copy == λ156's copy —
the chain closure extended one link), the 15 λ156 geometry
primitives two-way vs `l156_c4residue.py`, plus the 2 dated
extras (`_load`, `inventory_lines`) two-way; `classify_cell` NOT
copied (the §3.1 declared adaptation `classify_cell_b`, validated
by the control). The population pinned THREE WAYS (3,902). The
**B=2/B=4 reproduction gate over ALL 8,821 clean-denominator nets**:
my recompute of the four frozen columns byte-identical on every
net; cc(±2) marginal 8,579; cc4 marginal 8,768; my E(2) == the
frozen 64; E(4) == ∅. The **B=2 control byte-comparison** over all
64: my recomputed geometry BYTE-IDENTICAL to
`l156-l1-geometry.jsonl` on every geometric field (489 cells, 144
closure-touch, 0 interior-meeting; net-category census 48/16;
min-d² census 0×48, ¼×4, 1×11, 5⁄4×1); **the §2.1ter amended
mechanism rule reproduced the frozen datum EXACTLY on my own
recomputed geometry: 46/48 edge-coincident, 15 both** — the L0
validation target (the §2.1ter pre-L1 amendment thereby discharged).
Audit-10 end-to-end clean (all four λ156 per-net asserts); my B=2
positive-control set == λ156's frozen control10 [2, 3, 4, 6, 9, 11,
16, 18, 24, 26].

**THE LAW TABLE** (the exception class E(B) := conc ∧ ¬cc(B) over
the 3,902; leg 1 = READING-A satisfaction; leg 2 = the generalized
instrument check over ALL 3,902, both mismatch directions;
closure = the strict co-report, NEVER bar-carrying; mechanism =
the §2.1ter amended rule among closure-touch E(B) members):

| rung B | \|E(B)\| | leg 1 (≥ 95%) | leg 2 (instrument) | closure co-report (strictly-away) | mechanism (edge-coincident) |
|---|---|---|---|---|---|
| 1 | 316 | **316/316 = 100%** (n₁ = 301) | **CLEAN** (0/3,902 both directions) | 110/316 = 55/158 ≈ 34.8% | 177/206 (kink 89, slab 160, both 72) |
| 3/2 | 98 | **98/98 = 100%** (n = 94) | **CLEAN** | 68/98 = 34/49 ≈ 69.4% | 25/30 (kink 13, slab 18, both 6) |
| **2 (CONTROL)** | **64** | **64/64 = 100%** (n = 61) | **CLEAN** | 16/64 = 1/4 = 25% | **46/48 (kink 24, slab 37, both 15) == the frozen λ156 datum** |
| 3 | 12 | **12/12 = 100%** (n = 12) | **CLEAN** | 0/12 = 0% | 7/12 (kink 0, slab 7, both 0) |

The positive control 10/10 at EVERY rung (the first 10 cc(B)-true
nets in sorted id order; my geometric route found interior-meeting
flat cells on every one — the negative side is meaningful). The
nested monotonicity E(3) ⊆ E(2) ⊆ E(3/2) ⊆ E(1) asserted on the
measured columns (declared at L0 from the avoidance semantics).

**THE BAR READ (VERBATIM, both ways, none silent)**:

1. **BAR-LADDER-LAW: FIRES.** At EVERY rung of the declared ladder
   B ∈ {1, 3/2, 2, 3} (outer frozen ±4), the exception class
   conc ∧ ¬cc(B) satisfies the λ156 criterion on ≥ 95% of its
   members — in fact on **100% at every rung** — AND the instrument
   check is clean (the geometric census matches the cc(B) column
   exactly: **0 mismatches in both directions over all 3,902 nets
   at all four rungs = 15,608/15,608 net-rung comparisons**).
   λ156's law is **BOX-UNIVERSAL on the declared ladder**; the
   box-sensitivity note's explanation generalizes; the vanishing
   between B=2 and B=4 is measured as the class's **monotone
   dissolution: |E(1)| = 316 → |E(3/2)| = 98 → |E(2)| = 64 →
   |E(3)| = 12 → |E(4)| = 0** (the last the frozen λ149 datum
   conc ∧ ¬cc4 = 0, re-pinned at L0). The C_B structural identity
   (§2.1) is thereby not merely empirically clean but EXACT on the
   whole cohort at every rung: the machinery's box-parameterized
   column and the λ156 geometric route are one instrument at every
   scale measured.
2. **BAR-LADDER-BREAK: does NOT fire.** No rung fails either leg;
   no failing rung exists to name. No post-hoc reading repairs were
   made or needed (the ONE amendment, §2.1ter, was pre-L1).
3. **The graded middle, reported as measured, never elevated**: the
   CLOSURE reading (the §2.1bis strict form — every ±4 flat cell's
   closure disjoint from the closed B box) stays BELOW the 95% line
   at EVERY rung: 110/316 ≈ 34.8% at B=1, 68/98 ≈ 69.4% at B=3/2,
   16/64 = 25% at B=2 (the frozen λ156 closure datum), 0/12 at B=3.
   The exception class is boundary-CROWDED at every scale — the
   flat structures hug the box edges (closure-touch shares 206/316,
   30/98, 48/64, 12/12) rather than sitting far away, and the
   crowding is TOTAL at B=3 (all 12 remaining members closure-touch
   the ±3 box).

**The structural reads (descriptive, from the co-reports)**:

- **E(3) is EXACTLY 12 strictly-16 members** [525, 2350, 3400,
  3532, 4167, 4418, 6238, 6446, 8446, 8547, 8958, 9473]: the
  dissolution consumed ALL 48 B=2 closure-touch nets by B=3 (every
  one of them carries a flat cell strictly inside the open ±3 box)
  and left only the B=2 FARTHEST-OUT structures — the strictly-16
  are the ladder's survival core (all 16 remain in E at B=1 and
  B=3/2, still STRICTLY-AWAY at both — their flat cells avoid even
  the open ±1 box; 4 exit by B=3: 3473, 5747, 7792, 9875).
- **The twins 7164/9020 exit between 3/2 and 3**: strictly-away at
  B=1 (min d² = 1) and B=3/2 (1/4), closure-touch at B=2 (the
  frozen anatomy), then INTERIOR-MEETING at B=3 (their kink bands
  y ∈ (−4, −2) / (2, 4) over slabs (−3, 2) / (−3, 3) lie inside the
  open ±3 box) — the canonical witnesses of the dissolution's
  mechanism: the outside band of an edge-coincident kink is eaten
  by the growing box exactly when B crosses the kink's far side.
- **The mechanism's rung signature**: the kink-on-edge share
  VANISHES at B=3 (0 kink vs 7 slab among the 12): horizontal
  kinks lie exactly on y = ±2 in this corpus (small-rational
  structure), never on y = ±3, while slab boundaries at x = ±3 do
  occur; at B=2 the frozen mixed signature (24 kink / 37 slab /
  15 both) reproduces; at B=1 and B=3/2 the mixed signatures are
  89/160/72 and 13/18/6.

**The falsifier status**: **F1 CLEAN** (the 8,821 gate; the B=2
control byte-comparison; audit-10; the per-net λ137 wall-key joins;
the ±4 count cross-checks; positive controls 10/10 at every rung).
**F2 CLEAN** (the source ast scan: 0 float literals, 0 float()
calls, time.* confined to the declared `_cpu`/`_wall` helpers; the
output round-trip scan: 0 float values across all four
decision-bearing records; exact `Fraction` in every decision path —
patterns, boxes, intervals, categories, squared distances, class
memberships, bar comparisons, the rungs themselves). **F3 CLEAN**
(the ladder frozen {1, 3/2, 2, 3} at the skeleton; no rung added
after L1; the ONE amendment §2.1ter is dated pre-L1, commit
2bbdef6, pushed before the L1 run).

**The records** (all in this directory, committed with this layer):
`l162_boxladder.py` (the probe; generated from
`l162_template.py` by `gen_l162.py` — the 35 verbatim blocks
spliced programmatically from `l156_c4residue.py`, byte-identity at
write time, re-verified at run time by the battery);
`l162-l0.json` (the pins/gates/control record);
`l162-l1-pernet.jsonl` (3,902 rows: the four cc(B) flags, the four
geometric flags, the four match bits, per-rung categories for E(B)
members, the named co-report rows);
`l162-l1-exception.jsonl` (490 (net, rung) E(B) member rows: per-
cell rung categories, exact min d², witnesses, §2.1ter mechanism
bits); `results-l162.json` (the law table + bar read, written
ATOMICALLY); `l162-wrapper-rerun.json` (the protocol verdict);
`l162-timing.jsonl` (the declared timing-class artifact — including
the honestly-recorded pre-registered-run dev iterations).

**ALL PROVISIONAL §28 — the orchestrator adjudicates first-hand.**

---

## ORCHESTRATOR ADJUDICATION LAYER (2026-11-22, ~19:45 CET) — λ162
## ADJUDICATED ACCEPT: BAR-LADDER-LAW FIRES — leg 1 = 100% at
## EVERY rung; leg 2 CLEAN 15,608/15,608; λ156's law is
## BOX-UNIVERSAL on the declared ladder {1, 3/2, 2, 3}. WAVE-10
## IS COMPLETE: SIX CANDIDATES, SIX FIRES.

First-hand recompute by the orchestrator (every leg against the
raw and frozen records, never the lane's own verdicts):

1. **The exception classes verified from the raw records**:
   l162-l1-exception.jsonl carries EXACTLY 490 records =
   316 + 98 + 64 + 12 (the four rungs byte-counted); the
   nested monotonicity E(3) ⊆ E(2) ⊆ E(3/2) ⊆ E(1) recomputed
   TRUE from the member lists (not asserted — recomputed);
   E(4) = ∅ (the frozen λ156 datum).
2. **The reproduction gates verified**: E(2) == the frozen λ156
   64-net geometry set (set-equality against
   l156-l1-geometry.jsonl, recomputed); cc2 8,579 / cc4 8,768
   over the full 8,821 clean corpus (the frozen λ149/λ156
   marginals); the 3,902 concurrence population pinned three
   ways; audit-10 end-to-end 10/10; the B=2 control
   BYTE-IDENTICAL to the frozen λ156 record on every geometric
   field, with the min-d² census {0:48, 1/4:4, 1:11, 5/4:1} —
   the λ156 pinned census EXACT — and the amended mechanism
   rule reproducing 46/48 edge-coincident + 15 both.
3. **The law legs verified from the law table**: leg 1 —
   satisfies == |E(B)| at every rung (316/316, 98/98, 64/64,
   12/12; fraction exactly 1; vacuous false); leg 2 — 0
   mismatches BOTH directions at every rung (= 15,608/15,608
   net-rung comparisons: 3,902 × 4 ✓). **BAR-LADDER-LAW
   FIRES; BAR-LADDER-BREAK excluded.**
4. **The §2.1ter pre-L1 amendment RULED SOUND** (the λ156
   §2.1bis validity-repair class): the frozen skeleton's
   mechanism rule was unpinned on the carrier-cell reading;
   derisk-validation against the λ156 records BEFORE
   implementation showed the unpinned reading yields 48/48 +
   19 both — FAILING the frozen 46/48 + 15 both validation
   target — while the closure-touch-carrier reading reproduces
   it exactly; the dated amendment (2bbdef6) was committed
   BEFORE the L1 run (F3 honored); descriptive-only, never
   post-hoc, validated by the byte-identical B=2 control.
5. **The structural reads verified**: E(3) = exactly 12
   members, ALL ⊆ the strictly-16 (recomputed; the four
   min-d²=1/4 nets {3473, 5747, 7792, 9875} dissolved by B=3 —
   the strictly-16 co-report's id list matches); all 48 B=2
   closure-touch nets dissolved by B=3 ✓; the twins 7164/9020
   (int-typed) in E(1), E(3/2), E(2), out at E(3) — the exit
   is in (2, 3] (the close commit's "between 3/2 and 3" is the
   loose-but-true display; the per-rung record is
   authoritative); the kink-on-edge share vanishes at B=3
   (0 kink / 7 slab); the closure co-report strictly-away
   fractions 55/158, 34/49, 1/4, 0 — below 95% at EVERY rung
   (the graded middle honestly reported, never elevated).
6. **The wrapper re-run by the orchestrator**: DETERMINISTIC —
   all four decision-bearing outputs (l162-l0.json,
   l162-l1-exception.jsonl, l162-l1-pernet.jsonl,
   results-l162.json) sha256-IDENTICAL after a full --all
   re-run; the probe re-derives BAR-LADDER-LAW FIRES from
   scratch.
7. **Discipline**: registered run 76.3 CPU-s ≈ 1.3 CPU-min of
   the ≤ 5 ceiling; stride-2 fallback not fired (pilot
   projection 77.2 CPU-s < 300); F1/F2/F3 clean; the probe
   generated by programmatic verbatim-block splicing with the
   run-time battery re-verification (the four-way/two-way
   checks); forbidden imports asserted; three dev-iteration
   repairs recorded never-silently in the timing file.

**THE REGISTERED RESULT (candidate-grade, now adjudicated)**:
λ156's boundary law — the concurrence-without-cc exception
class is exactly the nets whose every ±4 flat cell avoids the
open (−B,B)² box — is BOX-UNIVERSAL on the declared ladder
B ∈ {1, 3/2, 2, 3} (outer frozen ±4): 100% at every rung, the
instrument exact at every scale, the class's monotone
dissolution measured 316 → 98 → 64 → 12 → 0 (E(4) = ∅, the
frozen λ156 datum), E(3) = the 12 strictly-16 survivors with
the four min-d²=1/4 nets dissolving at B=3, the twins exiting
in (2, 3]. The box-sensitivity note's explanation GENERALIZES:
the vanishing λ156 measured between B=2 and B=4 is the
monotone dissolution of a geometrically-defined class, not an
artifact of the B=2 pin.

**WAVE-10 DISPOSITION (final)**: SIX candidates, SIX fires —
C-1 the closed-form pair rule (λ160), C-2 the carried
containment (λ161), C-3 the grid-robustness (λ165), C-4 the
scale-continuation (λ166), C-5 the box-universality (λ162),
C-6 the assembly complexity floor (λ163) — plus the F-1
FINDING promotion (λ164) and its adversarial review
(PROMOTION-STANDS-AMENDED, λ167). The wave-11 register
(λ168) is in flight; its candidates queue on the freed
compute slots.
