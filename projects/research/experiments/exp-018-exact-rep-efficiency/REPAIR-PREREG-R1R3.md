# REPAIR-PREREG-R1R3 — preregistered repair of `reps.build` gluing adjacency + wall completeness (R1 + R3)

**Status**: FROZEN 2026-11-21 (orchestrator freeze act, this date; drafted by
λ93, design-only lane, same date). FREEZE REVIEW RECORD (orchestrator,
first-hand): all five §2.5 deviations VERIFIED — (1) the P2b identical-
closure claim confirmed from the machinery's own convention (inactive side
is CLOSED: `unit_cons_from_state` bit s=0 emits `w·x ≤ −bb`, so a zero
level-1 row imposes no constraint in either sign ⟹ parents differing only
in a zero-row bit have identical closures, dim 2 — λ92's `== 1` prefilter
would regress the 172 census P2b nets; `∈ {1,2}` is correct and
lossless); (2) storage-vs-key design verified necessary for byte-level
no-regression; (3) the (b2) delegation verified (identical closures ⟹
identical masked-form lists, the zero row contributes 0 either way);
(4) the geometric-invariant choice over the grid check verified
(resolution-blindness); (5) |D| ≥ 2 scoping verified semantically
identical given the kept fast path. Witness spot-checks reproduced
first-hand: n=968 — build OK with exactly 21 grid fails, witness
(3/2, −3/2) routed 2 vs true −1, stored func key present; n=113 —
null func row. The §3 equality lemma + corollary reviewed (refinement +
equal count ⇒ identical partition — sound). Battery-law compliance map
(§4.3) accepted. No changes made to the draft beyond this freeze layer.
The prereg was drafted by
λ93; the orchestrator freeze followed first-hand verification of
every cited witness and derivation against λ92's artifacts
(audits/scratch-l92/probe-l92-results.json) and the frozen machinery source.
**LAUNCH GATE (binding)**: the repair executor may not start until the
exp-039 integrity sweep (`audits/scratch-l92/integrity_sweep_exp039.py`,
QUEUED as the next heavy serial job after exp-042, one at a time, nice 19)
has LANDED and been orchestrator-verified per §28: the sweep's affected-net
(corrupt) list joins the battery as the no-regression reference set (§4.4)
and the red reference of the production-path tier (§4.3). Until then the
exp-039 `func_key` column stays PROVISIONAL at the coincidence strata
(exp-039 README dated layer, 2026-11-21).

**Lanes**: drafted by λ93 (DRAFTER, design-only — this document is the only
artifact this lane writes, plus its remit registration at the
CRITIC-PROTOCOL tail). Executor: a future repair lane named by the
orchestrator at freeze. Second hand + promotion: §6. λ92's R2 (interim
named-skip relabel) is SUPERSEDED by this repair (R1+R3 leave no skip
stratum; the named-exception mechanism is instead folded into R3's failure
semantics, §2.4).

**Source adjudication**: audits/lambda92-gluing-stratum-characterization.md
(STATE 2026-11-21 late, commit 5d5af51) §4.1 (R1/R3), converted here into
code-precise frozen repair semantics. Deviations from λ92 §4.1 are flagged
inline (§2.5) and summarized in §8.

**Machinery under repair** (read first-hand, frozen registered machinery):
`experiments/exp-018-exact-rep-efficiency/reps.py` — `build` l.145-277;
defective sites: l.185-188 (one-bit filter, branch (a)), l.198
(`_hamming1_pairs`, branch (b)), l.96-101 (`canonical_line`, sign but not
scale); pattern-table loop l.231-246 (first-hit `break` l.239-240); f_B
assert l.268-269. Read against
`experiments/exp-017-tropical-sizes-probe/tropics.py` — `glue_count`
l.141-165 (the registered gluing criterion, verbatim), `tropical_box`
l.170-256, `certified_box` l.277. Grid-check entry points:
`reps.grid_check` l.299-311, `reps.route_eval` l.280-292, `reps.net_eval`
l.295-296.

**Battery law**: the PRODUCTION-PATH BATTERY LAW (CRITIC-PROTOCOL dated
standing rule 2026-11-21, BINDING) applies in full: every battery case must
exercise production write/call paths END-TO-END — the FG-P1b census's own
func_key emission path (`reps.build(net)["region"]` →
`json.dumps(region, sort_keys=True, default=str)` → sha256;
`fg_p1b_struct_entropy.py` l.63-65 + l.92-94 verbatim) and the grid-check
entry points `reps.grid_check` / `reps.route_eval` / `reps.net_eval`.
Convention-only cases are VACUOUS and must be flagged by the second hand.

---

## 1. Scope + hazard

### 1.1 What is broken (three code sites, one root cause)

`reps.build` feeds its union-find only two restricted pair families while
the registered REGION semantics (reps.py's own docstring l.6-7: pieces =
"glued live cells by equal **f-term**") is implemented by `tropics.glue_count`
as an UNRESTRICTED pairwise test (`key(ca) == key(cb)` AND
`dim2d(ca+cb) ∈ {1,2}`, every unordered cell pair). The restrictions are
lossless only under an implicit simplicity assumption that the exp-039
census violates on coincidence strata:

1. **reps.py:185-188 (branch (a), one-bit filter)** — `if len(diff) != 1:
   continue`. Lossless ONLY IF every two distinct deduped masked forms of a
   parent have geometrically distinct zero lines. Violated by regime-B
   proportional-distinct classes (forms `z_1 = λ·z_0`, λ ≠ 1): the adjacent
   one-sided cells differ in ALL class bits yet share the common zero line.
   Equal side-terms → the pair is a legitimate glue tropics performs and
   reps never examines → **pieces overcount → the f_B assert fires** (the
   recorded skip face).
2. **reps.py:198 (branch (b), `_hamming1_pairs`)** — cross-parent pairs from
   hamming-1 parent states only. Lossless ONLY IF no two full-dim parents at
   hamming distance ≥ 2 share a dim-1 boundary. Violated by coincident
   level-1 rows (`u_k = κ·u_i` exactly, P2a; κ ∈ {±1, ±2, ±1/2} in this
   census) and, latently, by zero level-1 rows (P2b). Same skip face.
3. **reps.py:96-101 (`canonical_line`)** — canonicalizes SIGN but not SCALE:
   proportional forms of one geometric line do not dedup as walls. Latent
   (λ92 §4.1 third defect, "no census witness needed"); becomes load-bearing
   the moment R1 fires class lines derived from proportional forms.

### 1.2 The silent face (A ≠ B) and what it costs

When the missed coincidence line is a GENUINE kink of f (side terms differ),
both machineries split — so the f_B assert does NOT fire — but the line never
enters the wall set. The dense pattern table partitions the box by wall
signs only; along any subsegment of the kink line not crossed by another
wall, the two sides share one pattern key and the table routes BOTH to the
first-hit piece's term — **wrong on one side** (λ92 §2.4). The build returns
"OK" with a functionally wrong REGION rep.

Cost, downstream (λ92 §4.2): exp-039's `func_key` = sha256 of exactly this
region JSON. On the silent stratum the key certifies NOTHING (the rep is
functionally wrong), and the canonicality direction also fails (coincidence
parameterizations split/misroute what clean parameterizations represent).
The 140 skips are the BENIGN self-protecting face; the silent face was
counted among the 9,860 "survivors" — an estimated 250-350 of them (sampled:
level-2 A≠B builders 3/10 misroute, P2a builders 6/6; P2b builders 6/6 clean,
derivation-backed hamming-1 rescue). Exact count: the frozen integrity sweep
(THE launch gate).

### 1.3 Witnesses (cited exactly from λ92; all re-verified first-hand from
`probe-l92-results.json` by the drafter)

- **M1** (W1 = ((1,0),(0,1)), b1 = (0,0), W2 rows (1,-1)/(1,1), b2 = (1,-1),
  outw = (1,-1)): `reps.build` raises exactly
  `AssertionError: f_B 7 != pieces 8`. Missed edge: the (0,1)-parent
  regime-B pair, forms (0,-1,1)/(0,1,-1), λ = −1, outw₀ = λ·outw₁, combos
  (0,1)/(1,0), class line x₂ = 1, terms equal (0,-1,1)-class-contribution.
- **M1b** (same net, outw = (1,1)): builds "fine" (W = 5, pieces 7 = f_B 7)
  but the kink line x₂ = 1 is GEOMETRICALLY ABSENT from the wall set
  (`class_line_in_walls: false`; walls are (0,1,0), (1,-1,1), (1,0,-1),
  (1,0,0), (1,1,-1) — none proportional to (0,1,-1)). f = |x₂−1| on the
  (0,1)-parent. `grid_check` on [−4,4] step 1/2 (289 points): **13 fails**;
  explicit probe (−2, 1/2): routed **−1/2**, true **1/2** — the table maps
  the x₂<1 side onto the x₂>1 piece's term. (The recorded "aligned twin
  builds fine" is true only in the sense that no assert fires.)
- **Census skip witnesses** (parameters pinned in §4.2; full tuples in
  `probe-l92-results.json` `phaseB.records`):
  - **n=113** (D1-λ<0, M1-type): W1 ((1,-1),(-1,-2)), b1 (1,-2),
    W2 ((1,0),(-1,2)), b2 (-2,2), outw (2,-2) → `f_B 5 != pieces 6`;
    parent (1,0), forms (1,-1,-1)/(-1,1,1), λ = −1,
    outw₀ = 2 = λ·outw₁, both terms (2,-2,-2), shared line x₁−x₂ = 1.
  - **n=2193** (D1-λ>0 — the face ABSENT from the M011 record):
    W1 ((-2,2),(2,2)), b1 (0,1), W2 ((2,-1),(1,-2)), b2 (-2,-1),
    outw (1,-2) → `f_B 3 != pieces 4`; parent (1,0), forms
    (-4,4,-2)/(-2,2,-1), λ = 1/2, outw₀ = 1 = −λ·outw₁; both sides term
    (0,0,0) — f ≡ 0 across the class line (one affine piece split in two).
  - **n=175** (D2a, κ=1): W1 rows IDENTICAL ((-1,-2) twice), b1 (2,2),
    W2 ((1,2),(1,1)), b2 (-2,-2), outw (-2,2) → `f_B 3 != pieces 4`;
    full-dim parents (0,0)/(1,1) (hamming 2) share the level-1 line
    −x₁−2x₂+2 = 0; an equal-term cross pair (terms (0,0,0) both sides)
    glues in tropics and is never examined by `_hamming1_pairs`.
- **Census misroute witnesses** (the silent face; builders):
  - **n=968** (level-2 A≠B W-face): 21 grid fails on its own certified box;
    witness (3/2, −3/2): routed **2**, true **−1**.
  - **n=5287** (P2a, κ=−1: W1 rows (-2,-2)/(2,2), b1 (-1,1), u₂ = −u₁
    exactly): builds with W = 0 walls at all; 120 grid fails; witness
    (−4, −4): routed **30**, true **0**.
- **The 140-skip decomposition** (λ92 §3.2, per-net purity 140/140, all 154
  missed edges explained, direction always pieces > f_B, excess histogram
  {1: 133, 2: 2, 3: 5} = 152 excess pieces): **51 nets / 65 edges D1-λ<0**
  (the recorded M011 face; λ ∈ {−1: 52, −1/2: 11, −2: 2} edges); **5 / 5
  D1-λ>0** (the predicted face; λ ∈ {1/2: 2, 2: 3}); **84 / 84 D2a
  level-1-coincident cross-parent** (the unrecorded MAJORITY; κ ∈
  {1: 24, −1: 32, 2: 10, −2: 6, 1/2: 8, −1/2: 4}).

### 1.4 Non-goals

- No change to `tropics.py` (the registered gluing semantics is CORRECT; the
  defect is that reps fails to implement it on coincidence strata).
- No change to the registered op/byte cost models (§5).
- No re-canonicalization of the region form (the func_key
  construction-dependence flagged by λ78's C2 is a separate registered
  question; this repair changes region content ONLY where the current
  content is functionally wrong or absent — §4.4 makes that a byte-level
  guarantee).
- No retro-edits of frozen artifacts (§7).

---

## 2. The exact repair semantics (R1 + R3, code-precise)

All arithmetic is exact `Fraction`s, as the machinery already uses. The
repair touches ONLY `reps.py`, as one dated layer (§7).

### 2.1 R1, branch (a) — same-parent adjacency, exhaustive but prefiltered

Per full-dim parent `s` (those passing the existing `dim2d(cons1) == 2`
gate), over its deduped distinct masked forms
`per_parent[s]["distinct"]` (the `distinct_live_forms` list):

**Proportionality classes.** For forms `z_d = (r_d, bb_d)` with
`r_d != (0,0)`: `z_d` and `z_e` are in the same class iff there is a
rational μ ≠ 0 with `(r_e, bb_e) = μ·(r_d, bb_d)`. Exact test
(`Fractions`, deterministic): if `r_d[0] != 0`, μ = `r_e[0]/r_d[0]` and the
class test is `r_e[1] == μ·r_d[1] and bb_e == μ·bb_d`; else (`r_d[1] != 0`
since zero forms are excluded at dedup) μ = `r_e[1]/r_d[1]` and the test is
`r_e[0] == 0 and bb_e == μ·bb_d`. Constant nonzero forms
(`r == (0,0), bb != 0`) form no class and are irrelevant to adjacency: their
wrong-sign side is infeasible, so no two coexisting cells of the parent ever
differ in such a bit (λ92 §2.2). Classes are computed per parent over the
distinct list (tiny; pairwise exact tests suffice).

**Kept verbatim: the one-bit fast path** (l.181-195 unchanged in behavior):
every cell pair of the parent whose combo difference is exactly one bit `d`,
same `dim2d(ca+cb) ∈ {1,2}` test; equal term → `uf.union`; different term →
`walls.add(canonical_line(r_d, bb_d))` — the CURRENT sign-only tuple, no
geometric dedup check (this preserves today's behavior and byte output on
every net bit-for-bit; see §2.3).

**Added: the class rule.** For each class `C` with `|C| ≥ 2`, for each
unordered cell pair of the parent with difference set
`D = {d : combo_a[d] != combo_b[d]}` satisfying `|D| ≥ 2 and D ⊆ C`:
same `dim2d(ca["cons"] + cb["cons"]) ∈ {1,2}` test; equal term →
`uf.union` (the glued face — closes the 140-skip stratum); different term →
wall insertion of the class's common line (the W-stratum face — fires the
missing kink), per the canonicalization rules in §2.3, with representative
`d₀ = min(C)` (pinned for determinism).

(`|D| = 1` pairs are the fast path's job — keeping them out of the class
rule is semantically identical to λ92's "nonempty subset" (the two families
together cover exactly the nonempty subsets) and avoids double work; the
union/wall operations are idempotent either way.)

**Losslessness (why nothing else is needed — λ92 §2.2, restated):**
same-parent dim-2 cell overlap is impossible (distinct sign patterns of one
parent's forms have disjoint interiors); same-parent dim-1 contact with
`|D| ≥ 2` requires ALL differing forms to share their zero line, i.e.
`D` inside one proportionality class (necessarily `|C| ≥ 2`); `D` spanning
two classes meets, if at all, in the intersection of two distinct zero
lines — dimension ≤ 0 — and fails tropics' OWN dim test, so tropics has no
edge there either; `|D| = 1` is the fast path. Hence branch (a) now
examines EVERY same-parent pair that can pass the registered criterion.

### 2.2 R1, branch (b) — cross-parent adjacency

**Replace `_hamming1_pairs(states)`** (l.197-208) with a prefiltered
all-state-pairs enumeration. Precompute per full-dim parent state `s`:
`pcons[s] = e2b.unit_cons_from_state(sigma1, s) + big` (parent closure ON the
certified box — note `pcons` already contains the box constraints; ≤ 4
states in the registered universe, ≤ 6 unordered pairs). A state pair
`(sa, sb)` qualifies iff

```
dim2d(pcons[sa] + pcons[sb]) ∈ {1, 2}          # DEVIATION from λ92's "== 1" — see §2.5
```

- **(b1) `== 1` — the parents' closures share a dim-1 boundary** (this
  family contains every hamming-1 pair whose unit line actually meets the
  box, the P2a hamming-2 coincident pairs, and mixed zero-row/genuine
  hamming-2 pairs). For every cell pair across the two parents: same
  `dim2d(ca+cb) ∈ {1,2}` test; equal term → `uf.union`; different term →
  wall insertion of the shared boundary line (§2.3).
- **(b2) `== 2` — the parents' closures overlap in dim 2**, which happens
  iff ALL differing level-1 bits are zero rows (`W1[i] == (0,0)` and
  `b1[i] == 0`; the zero row's half-plane constraint is the whole plane in
  either sign, and any genuine differing bit would force the intersection
  into `{u_i = 0}`, dim ≤ 1). Identical-closure parents have IDENTICAL
  masked-form lists (a zero row contributes 0 to the masking in either
  sign), hence identical combo geometry per parent. For every cell pair
  across the two parents with `dim2d(ca+cb) == 2`: equal term → `uf.union`
  (proven always: a dim-2 overlap of two cells forces the same open region
  and f is single-valued, so the terms are equal — in fact for identical
  closures the same-combo cells are geometrically identical regions with
  literally identical terms). Different term at dim 2 is mathematically
  impossible and raises the defensive exception of §2.4. Dim-1
  different-term contacts in this family are NOT walled here (there is no
  shared level-1 line to extract); they are DELEGATED to branch (a), which
  provably fires the identical wall from the same-parent twin pair
  `(s, c)`/`(s, c′)` — same geometry, since the form lists coincide
  (§2.5 dev. 3).

**Wall-line extraction for (b1)** (exact, well-defined): let
`I = {i : sa[i] != sb[i]}`; drop zero rows from `I` to get `I′`. For a
`(b1)` pair `I′` is nonempty (an all-zero-row difference is a `(b2)` pair)
and ALL triples `(W1[i][0], W1[i][1], b1[i])`, i ∈ `I′`, are
proportional-with-matching-bias — forced by `dim2d == 1`: the closure
intersection lies in `{u_i = 0 : i ∈ I′}`, which contains a segment only if
those zero lines coincide (distinct non-parallel lines intersect in a point;
parallel-distinct-bias lines are disjoint, giving dim `None`). Extraction:
- If `|I′| = 1` (includes every genuine hamming-1 pair): the wall is
  `canonical_line(W1[i][0], W1[i][1], b1[i])` — EXACTLY today's `uline`
  (l.200), byte-identical wall tuples on all currently-correct nets.
- If `|I′| ≥ 2` (P2a-type coincidence): representative `i₀ = min(I′)`,
  wall candidate `canonical_line(W1[i₀][0], W1[i₀][1], b1[i₀])`, inserted
  under the geometric-dedup rule of §2.3.
A defensive named exception (`WallExtractionError`) fires if the
proportionality check on `I′` fails (mathematically impossible; guards
implementation drift). The degenerate `(0,0,0)` tuple can never be
extracted (genuine rows have `W1[i] != (0,0)`), closing the theoretical
garbage-wall hazard of the current zero-row `uline` path.

**Losslessness:** for any cross-parent cell pair,
`ca ∩ cb ⊆ closure(sa) ∩ closure(sb) ∩ box`, so if the parent-level
intersection has dim ≤ 0 the cell pair cannot pass the `∈ {1,2}` test —
tropics has no edge there either; the qualifying parent-level dims are
exactly `{1, 2}`; within them EVERY cell pair gets tropics' criterion
verbatim. Together with §2.1 this makes the enumeration exhaustive — no
over-gluing (the tested criterion IS tropics'), no under-gluing (every
possible edge is reached).

### 2.3 Wall canonicalization (scale-invariant, exactly specified)

**The normalization (λ92 §4.1, made exact).** For a line triple
`(a, b, c)` with `(a, b) != (0, 0)`:

```
line_norm(a, b, c):  g = a if a != 0 else b      # the first nonzero of (a, b)
                     return (a/g, b/g, c/g)       # exact Fractions
```

`line_norm` maps every positive rescaling μ·(a,b,c) to the SAME triple
(quotients cancel μ), so it is a well-defined function on GEOMETRIC lines;
it is TOTAL on the wall set because every wall line has a nonzero normal:
one-bit fast-path walls come from deduped forms with `r != (0,0)`
(constant-nonzero forms never fire — no two coexisting cells differ in such
a bit); class-rule walls have `r != (0,0)` by class definition; `(b1)`
walls come from genuine level-1 rows with `W1[i] != (0,0)`; `(b2)` walls do
not exist. The normalized leading coefficient (first nonzero of `(a, b)`)
is exactly `+1`.

**Storage vs. key (the design that makes no-regression satisfiable).**
- The STORED wall tuples in `region["walls"]` KEEP the current
  `canonical_line` (sign-only, l.96-101) convention of the inserting
  source: the one-bit fast path and the `|I′| = 1` `(b1)` sub-family
  insert EXACTLY the tuples today's code inserts (no geometric check —
  duplicates that today's build already produces stay produced; §2.5
  dev. 2).
- NEW-source insertions (the class rule; the `|I′| ≥ 2` `(b1)`
  sub-family) insert iff NO existing wall `w` satisfies
  `line_norm(w) == line_norm(candidate)` — coincident walls dedup across
  proportional forms, λ92's stated requirement — and the inserted tuple is
  `canonical_line` of the pinned representative (§2.1/§2.2).
- `line_norm` is additionally the pinned comparison key for every
  battery/audit statement of the form "line L is/is not in the wall set"
  (e.g. M1b's x₂ = 1 as `(0,1,-1)`).

**Why not rescale stored tuples:** the ensemble's walls include ulines from
W1 rows like (2,1) and form lines with leading coefficient ±2; globally
rescaling every wall to `line_norm` would byte-change the region JSONs of
hundreds of nets that are currently CORRECT, making the §4.4
no-regression guarantee unsatisfiable. The dedup purpose is fully served
by the key. The pre-existing same-line-different-scale duplicates INSIDE
the old sources (the latent sign-not-scale defect) are deliberately left
in place: removing them would also violate byte-identity; they are
correctness-neutral (sign-canonical proportional walls have μ > 0, hence
identical pattern bits at every point) and cost-only. Recorded as an
accepted residual (§7).

### 2.4 R3 — the routing-exactness invariant (the choice: the
no-pattern-region-overlaps-two-terms invariant)

**Chosen:** the STRONGER geometric invariant, NOT the resolution-bounded
rational-grid routing check. λ92 §4.1 offered both; this prereg picks ONE.

**Specification.** In `build`'s pattern-table loop (l.231-246), replace the
first-hit-`break` semantics: for each pattern index `pi` (constraints
`cons_pi`), collect EVERY cell `c` with
`dim2d(c["cons"] + cons_pi) == 2` and the TERM of its piece
(`comp_id[comp_of[c["idx"]]]`'s term). Then:

- If the collected terms contain MORE THAN ONE distinct term → RAISE
  `WallCompletenessError` (a NAMED module-level exception class in
  reps.py, `class WallCompletenessError(AssertionError)` — subclassing
  AssertionError so existing census `except Exception` handlers record it
  as an explicit named skip stratum, mirroring λ92's R2 intent at zero
  cost). The payload is machine-readable: the pattern bits, `W`, the
  conflicting terms with their piece ids, and witness cells
  (parent state, combo, cons). NEVER silent, NEVER a fallback to
  first-hit.
- Else the table assignment is unchanged: `table[key] = ` the FIRST
  hitting cell's piece (today's convention, byte-identical on
  currently-correct nets — the current l.243-244 assert is DEAD CODE: the
  `break` at l.239-240 means a second hit can never be seen; the repaired
  loop is the first version of this check that can actually fire).

**Grid resolution — specified for the BATTERY, not for build:** the
battery's grid checks (and the sweep's S3) use the net's OWN certified box
`tropics.certified_box(net)` → `[−M, M]²` with FIXED rational step `1/2`,
exact `Fraction` arithmetic — the frozen sweep convention, so battery and
sweep cross-validate. This grid is a battery WITNESS, not the build
invariant.

**Why the geometric invariant over the grid check (justification):**
1. **Exactness/soundness.** A fixed-step grid is resolution-bounded: it can
   pass while a misroute region thinner than the step exists — the
   recorded off-grid-spike lesson (exp-022/E24 finding, protocol-dated
   2026-11-18: coincidence walls are isolated on-wall SPIKES;
   consecutive-sample harnesses are blind off-grid). The geometric
   invariant has no resolution parameter: it fires on ANY dim-2 pattern
   region that overlaps two different-term pieces.
2. **Cost.** A per-net grid routing check inside `build` would re-pay the
   sweep's S3-class cost (~30-50 min per 10,000-net census, comparable to
   the whole FG-P1b census run) on EVERY future census. The invariant
   reuses the already-built cells and the already-iterated pattern loop
   (it deletes a `break`): at most `2^W × n_cells` `dim2d` calls, no
   `net_eval` — seconds-scale.
3. **Locality.** The invariant lives at the exact locus of the §2.4
   misroute mechanism (the pattern table), and it is EXACTLY the negation
   of that mechanism: a missing wall ⇔ some in-box subsegment of the kink
   line is not crossed by another wall ⇔ (finitely many crossing points
   cannot cover a segment) the two one-sided cells share one pattern key
   with different terms ⇔ the invariant fires. Conversely, if the
   invariant holds, routing is exact on the whole certified box: cells
   tile the box in dim 2 (every open in-box subset meets some cell's
   interior — parents tile the box, combo lines do not cover open sets),
   so every in-box dim-2 pattern region hits ≥ 1 piece; all hitting
   pieces share one term T; f is continuous (ReLU net) and affine with
   term T on each hitting cell's part, so f ≡ T on the region and the
   table's assignment is correct there. (Out-of-box pattern regions may be
   unassigned — outside the registered domain; `route_eval` returns None
   there today and that is unchanged.)

The f_B assert (l.268-269) and the per-piece term assert (l.219) stay,
unchanged: after R1 the first becomes a tautological cross-check of two
implementations of ONE registered semantics (§3), and the second guards
union consistency.

### 2.5 Deviations from λ92 §4.1 (flagged; all forced by first-hand
derivation — summary repeated in §8)

1. **Branch (b) prefilter is `∈ {1, 2}`, not `== 1`.** λ92's parenthetical
   "hamming-1 pairs always qualify" is FALSE for zero-row (P2b) hamming-1
   pairs: a zero level-1 row imposes no constraint, so the two parents'
   closures are IDENTICAL and `dim2d(pcons_a + pcons_b) == 2`, not 1. A
   `== 1`-only prefilter would silently DROP exactly the pairs that
   currently perform the dim-2 equal-term gluing on the 172 census P2b
   nets (they qualify today via hamming-1), REGRESSING nets the current
   machinery handles correctly into `pieces > f_B` skips — and it would
   break the §3 equality lemma, since identical-closure dim-2 equal-term
   contacts are genuine tropics edges that must be examined. The
   exhaustive lossless prefilter is exactly `∈ {1, 2}` (dim ≤ 0 parent
   intersections cannot yield cell-level dim-1/2 contact).
2. **Scale-invariant normalization is the dedup/comparison KEY, not the
   stored tuple format.** λ92's "canonicalized scale-invariantly" is
   implemented as `line_norm` (§2.3) used for geometric dedup of NEW wall
   insertions and all line-membership comparisons, while stored tuples
   keep the sign-only convention of the first-inserting source. Rescaling
   stored tuples would byte-change currently-correct nets (walls with
   leading coefficient ±2 are common in the ensemble) and make the §4.4
   no-regression guarantee unsatisfiable. The stated purpose ("coincident
   walls dedup across proportional forms") is fully served by the key.
3. **(b2)-family walls are delegated, not extracted.** λ92's "wall line =
   the shared boundary line" is well-defined only for the dim-1 family;
   the dim-2 identical-closure family has NO shared level-1 line (all
   differing bits are zero rows). Specified as unions-only, with the
   different-term dim-1 case delegated to branch (a) — which provably
   fires the identical wall, because identical-closure parents have
   identical masked-form lists, so the same-parent twin cell pair has the
   same contact and is examined by §2.1.
4. **R3: the geometric invariant, not the grid check** (justification in
   §2.4; the grid convention — own certified box, step 1/2 — is pinned
   for the battery and the sweep, not for build).
5. **Class rule scoped to `|D| ≥ 2`** (λ92: "nonempty subset"); semantically
   identical given the kept fast path (the union of the families is
   λ92's family); avoids double examination.

---

## 3. The equality lemma R1 buys

**Lemma (pieces = f_B, unconditional).** After R1, for EVERY net of the
registered universe, `reps.build`'s union graph and `tropics.glue_count`'s
gluing graph have the same vertex set and the same edge set; hence they
have identical connected components, and
`region["pieces"] == tropical_box(net, big)["f_B"]` UNCONDITIONALLY. The
assert at l.268-269 becomes a tautological cross-check of two
implementations of one registered semantics (its value: it still cross-
validates the two CODE PATHS against drift).

**Proof sketch (from λ92's subgraph lemma + exhaustiveness by the §2.2
geometric classification):**

1. **Same vertex set** (λ92 §1.1, verified call-by-call): both computations
   use the identical live-cell list — same parents (same
   `dim2d(cons1) == 2` gate), same `subset_cells(forms, live, wF, cons1)`
   calls, same certified box (`certified_box` → `tropical_box(net, big)`
   cross-call inside build).
2. **Same edge criterion**: unordered cell pairs with
   `term(ca) == term(cb)` and `dim2d(ca+cb) ∈ {1, 2}` —
   `glue_count` l.158-161 verbatim.
3. **Exhaustiveness of the repaired enumeration** (the §2.2
   classification; full case analysis in §2.1-§2.2): every same-parent
   pair that can pass the criterion is examined by the fast path or the
   class rule (dim-2 same-parent overlaps impossible; ≥2-bit dim-1 contact
   forces one proportionality class; class-spanning differences force
   dim ≤ 0); every cross-parent pair that can pass is inside a `(b1)` or
   `(b2)` family (cell intersections are contained in parent-closure
   intersections; dim ≤ 0 parent intersections yield nothing; `∈ {1,2}`
   is exactly the lossless prefilter), and within a family every cell
   pair is tested with the criterion verbatim.
4. **No over-gluing**: the repaired branches apply exactly tropics'
   criterion to the pairs they enumerate — no new criterion, no relaxed
   test.
5. Identical vertex sets + identical edge sets ⇒ identical union-find
   components. Together with the subgraph lemma (λ92 §2.1: current
   pieces ≥ f_B always, i.e. current components REPAIR to the tropics
   components and never merge past them), the repaired component
   partition equals the tropics component partition on every net. ∎

**Corollary (no-regression, component side).** On every net where the
current build already returns (pieces == f_B), the repaired build returns
the SAME component partition: a subgraph with the same vertex set and the
same component COUNT has the same components (refinement + equal count ⇒
identical partition). So R1 introduces no new unions and no new walls on
currently-correct nets (a new-source wall would imply a missing wall ⇒ a
misroute ⇒ the net was not correct; §4.4 turns this into the byte-level
guarantee).

**What the lemma does NOT buy (why R3 is in the same lane):** pieces =
f_B is wall-blind. On the A ≠ B stratum the current build ALREADY has
pieces == f_B (both machineries split) — the defect there is the missing
WALL, invisible to the f_B assert. R1 fires those walls (class rule +
(b1)); R3 is the invariant that would catch any residual or regressed
wall incompleteness. R1 without R3 would leave the silent face protected
only by batteries; R3 without R1 would fire on every D1-net (walls still
missing). They land as one lane.

---

## 4. The battery (BINDING; PRODUCTION-PATH BATTERY LAW)

**Harness.** The repair executor authors
`experiments/exp-018-exact-rep-efficiency/battery_r1r3.py` implementing
EXACTLY the table below (the design lane writes no experiment code); any
implementation divergence from a pinned expectation is a battery defect.
Run per case as `python3 experiments/exp-018-exact-rep-efficiency/
battery_r1r3.py <case>`, cohort cases as `<case> --cohort`; each case
prints `CASE <id>: RED-CONFIRMED <detail>` against the pre-repair
machinery and `CASE <id>: GREEN <detail>` after the dated layer lands,
exiting nonzero on any deviation from the pinned detail. **Red run** =
against the frozen pre-repair `reps.py` (the repair commit's parent —
the machinery of record); **green run** = after the layer lands.

**Production-path construction rule (every census-witness case).** Census
nets are NOT hand-copied: the harness replays the frozen LCG stream
(seed 20261120; `x ← (1664525·x + 1013904223) mod 2³²`; draw order
W1(4), b1(2), W2(4), b2(2), outw(2); values `F(next(g) % 5 − 2)`) to
index n, cross-checks the census's OWN `par_key` emission
(`sha([[str]]-canonicalized parameters)`, fg_p1b l.63-65 verbatim)
against the stored `keys-fg-p1b.json` row (abort on mismatch — the
drafter re-verified all pinned par_keys below this way), then calls
`reps.build` through the census's own path (`reps.build(net)["region"]`
→ `json.dumps(region, sort_keys=True, default=str)` → sha256, fg_p1b
l.92-94 verbatim) and checks routing through the registered entry points
`reps.grid_check` / `reps.route_eval` / `reps.net_eval`. Hand exhibits
(M1/M1b) are pinned tuples (below) — the M011 machine exhibits.

### 4.1 RED list (current machinery; exact expected failures)

| id | case (net) | pinned construction | expected RED output |
|---|---|---|---|
| R-M1 | M1 | W1 ((1,0),(0,1)), b1 (0,0), W2 ((1,-1),(1,1)), b2 (1,-1), outw (1,-1) | `build` raises `AssertionError: f_B 7 != pieces 8` |
| R-M1b | M1b | same, outw (1,1) | `build` OK, W=5, pieces 7 == f_B 7; line_norm key `(0,1,-1)` (x₂=1) NOT in walls; `grid_check(-4, 4, 1/2)` → exactly **13**/289 fails; `route_eval((-2, 1/2))` = **−1/2** ≠ `net_eval` = **1/2**; control `route_eval((-2, 3/2))` = 1/2 = true (already correct) |
| R-n113 | census net 113 | LCG replay; par_key `4799637e56ee279aaad7afb985d45aac0a9515e9b481b1512a9580ea29063254` | raises `AssertionError: f_B 5 != pieces 6` (D1-λ<0: parent (1,0), forms (1,-1,-1)/(-1,1,1), λ=−1, equal terms (2,-2,-2), line x₁−x₂=1) |
| R-n175 | census net 175 | par_key `2c4e859d6ef68b88030e6973831377d11a80fa0849758de2880ba82ed924dbcb` | raises `AssertionError: f_B 3 != pieces 4` (D2a κ=1: W1 rows identical (−1,−2), b1 (2,2); full-dim parents (0,0)/(1,1); equal-term cross pair, terms (0,0,0), shared line −x₁−2x₂+2=0) |
| R-n2193 | census net 2193 | par_key `0cb0cd5f77a6577249098a5ecee83edc278aa2dd23d44a2d1897e17974e66b0e` | raises `AssertionError: f_B 3 != pieces 4` (D1-λ>0 face: parent (1,0), forms (−4,4,−2)/(−2,2,−1), λ=1/2, outw₀=−λ·outw₁, both terms (0,0,0)) |
| R-n968 | census net 968 | par_key `0d4aeedc92225dd7c31be95b66bdfb6cd29ce0043bf59cc3a62869281223c219`; stored func `560f1b67f916…` | `build` OK (silent face); grid on OWN certified box, step 1/2 → exactly **21** fails; witness `(3/2, −3/2)`: routed **2**, true **−1** |
| R-n5287 | census net 5287 | par_key `e9ed1d78ce352de118716aeb3f1ba7bc7d887453e71feb239acaeccebf4d23cf`; stored func `ac8ea7d4a20b…` | `build` OK with **W = 0** walls; grid fails exactly **120**; witness `(−4, −4)`: routed **30**, true **0** (P2a κ=−1: W1 rows (−2,−2)/(2,2), b1 (−1,1)) |
| R-PROD | the production path, cohort tier | the integrity sweep itself (gated) | the sweep's S1/S2 ARE this case's red reference: LCG replay + `reps.build` + `sha(region)` over all 10,000 nets reproduces the stored **140 null-func rows** EXACTLY (skip set byte-equal to `{r["n"] : r["func"] is None}` in keys-fg-p1b.json — pinned count 140; first entries 113, 114, 175, 180, 285, 416, 565, 618, …) and the emitted func keys byte-match the stored `func` column on all 9,860 survivors (determinism fidelity). Post-sweep, the battery verifies against `integrity-sweep-results.json` instead of re-paying the pass |

### 4.2 GREEN list (repaired machinery; exact expected passes)

| id | case | expected GREEN output |
|---|---|---|
| G-M1 | M1 | `build` OK; pieces == f_B == **7** (the regime-B pair merged; excess gone); grid_check(−4,4,1/2) → **0** fails; production emission `sha(region)` computes (a real func_key; the census row was null) |
| G-M1b | M1b | `build` OK; pieces 7 == f_B 7; wall set CONTAINS the line_norm key `(0,1,-1)` (x₂=1 — the W-stratum wall now fires via the class rule); grid → **0**/289 fails; `route_eval((-2, 1/2))` = **1/2** = `net_eval`; control `(−2, 3/2)` still 1/2 |
| G-n113 | census net 113 | `build` OK; pieces == f_B == **5**; grid on own certified box step 1/2 → 0 fails; non-null func key emitted |
| G-n175 | census net 175 | `build` OK; pieces == f_B == **3** (the D2a cross pair glued via (b1)); 0 grid fails |
| G-n2193 | census net 2193 | `build` OK; pieces == f_B == **3**; 0 grid fails |
| G-n968 | census net 968 | `build` OK; **0** grid fails (was 21); the previously missing class line now in walls (line_norm key check); emitted func key != stored `560f1b67f916…` |
| G-n5287 | census net 5287 | `build` OK; **0** grid fails (was 120); W ≥ 1 with the coincident level-1 line present (line_norm key `(2,2,1)`-class — the u₀ line); emitted func key != stored `ac8ea7d4a20b…` |
| G-140 | all 140 stored skip nets (cohort; the sweep-pinned null-func list) | EVERY one builds OK with pieces == f_B and **0** grid fails on its own certified box step 1/2; non-null func keys emitted (the "140 skips now BUILD" clause) |
| G-CORRUPT | the sweep's corrupt list (cohort; THE gated affected set) | EVERY corrupt-list net rebuilds: pieces == f_B; **0** grid fails; emitted func key DIFFERS from the stored (non-null) key — the fix is visible in the production emission on EXACTLY the affected set |
| G-NOREG | the sweep's clean list (cohort; see 4.4) | every clean-list net's emitted func key BYTE-MATCHES its stored key; **0** mismatches expected |

### 4.3 Production-path tier (battery law compliance map)

- Seconds-scale cases (R-M1 … R-n5287 / G-M1 … G-n5287) each exercise the
  census's own emission (`build(net)["region"]` → sha) AND the
  registered grid/routing entry points — end-to-end, not
  convention-only.
- Cohort tier: the RED side of the production path is the integrity sweep
  itself (S1 stream byte-match + S2 skip cross-check = R-PROD); the GREEN
  side is G-140 + G-CORRUPT + G-NOREG, run as ONE post-repair rebuild
  pass (§5). The second hand must verify (revert-and-check red/green)
  that the battery would go red if the production call site regressed —
  e.g. a battery that re-serialized the region with a different
  `json.dumps` convention than fg_p1b l.64 would be VACUOUS.

### 4.4 NO-REGRESSION (byte-level, the sweep-gated core)

**Reference set**: the clean cohort = the 9,860 survivors minus the
sweep's corrupt list (`n_clean = 10000 − 140 − n_corrupt`, per
`integrity-sweep-results.json`). **Method**: the byte comparison IS the
production emission — for every clean-list net, the post-repair
`sha(region)` (fg_p1b l.63-65 + l.92-94 verbatim) must equal the stored
`func` key in keys-fg-p1b.json, which is itself the byte-identical
pre-repair emission (the sweep's S1 `func_match` validates the stored
column as the reference). sha256 equality of the canonical serialization
digest is the byte-comparison (collision-negligible; any flagged mismatch
is re-adjudicated on the raw `json.dumps` serialization for certainty).
**Expected**: 0 mismatches. **Why expected**: §3's corollary — no new
unions, no new walls on currently-correct nets (pieces, terms, walls,
table, piece_patterns, ops, bytes all derived from unchanged inputs).
**Pre-registered adjudication rule for any mismatch (never a silent
pass)**: the battery HALTS; the mismatched net must exhibit a NEW-SOURCE
wall or union, i.e. a misroute region THINNER than the sweep's step-1/2
grid (grid-resolution blindness — the §2.4 justification made concrete);
this is proven or refuted by exact `Fraction` point probes straddling the
new wall; if proven, the net moves clean → corrupt by a dated correction
to the sweep's interpretation (the repair is right, the grid was blind);
if refuted, the repair has a defect and the lane halts under erratum
discipline.

### 4.5 Scope note

R3's own red/green is implicit in every grid case (the invariant fires
exactly where grids fail), plus one dedicated check: the executor
verifies that on M1b-class inputs the repaired pattern loop can see a
second hit at all (the dead l.243-244 assert is now live) — implemented
as: with the repaired build, M1b builds green; with R1's class rule
temporarily reverted but R3 kept (a battery-only patch, never committed),
M1b must raise `WallCompletenessError` — the invariant catching a missing
wall INDEPENDENT of R1. (This revert case is run by the second hand as
its battery-law red/green.)

---

## 5. Cost accounting

- **Witness battery (§4.1/§4.2 cases + G-140)**: seconds-scale per case
  (exact-Fraction build + ≤ (4M+1)²-point grids, M the net's certified
  box); G-140 is ~1.4% of the sweep's per-net work — minutes at most.
  No queue slot needed; still run single-process, nice 19, per the
  standing courtesy.
- **Cohort green tier (G-140 + G-CORRUPT + G-NOREG)**: ONE full rebuild
  pass of the clean cohort + corrupt list + the 140 (build + emission +
  step-1/2 grid on the corrupt list and the 140) — the same class as the
  sweep, **~30-50 min heavy serial**, QUEUED per the CPU policy (one
  heavy job at a time, nice 19, ps-audited before launch — after the
  sweep, never concurrent with it). The RED cohort tier costs nothing
  new: it IS the sweep (already queued).
- **Repaired `build` cost delta per net**: ≤ 6 additional `dim2d` calls
  (the state-pair prefilter), a per-parent exact proportionality pass
  over the (tiny) distinct-form lists (rational arithmetic, no dim2d),
  extra cell-pair tests only on coincidence-stratum nets, and the
  pattern loop losing its early `break` (≤ 2^W × n_cells dim2d calls,
  the loop's existing complexity class). `adj_checks` / `dim2d_calls`
  diagnostics change but are NOT part of the region JSON — func_keys are
  unaffected on clean nets. The registered exp-018 efficiency tables are
  frozen measurements of the OLD machinery and are NOT retro-edited;
  post-repair cost re-measurement is a separate dated question, out of
  this repair's scope.

---

## 6. Second hand + adjudication

- **Second hand (per §28, one unit per call, small-prompt rule, file-path
  citations)**: the repair executor's landing (the dated code layer + all
  battery outputs + the cohort pass artifacts) gets an INDEPENDENT
  second hand. Remit: (i) re-derive the §3 equality lemma and the §2
  losslessness arguments from first principles; (ii) re-run the §4
  witness battery; (iii) verify the battery covers production paths
  (revert-and-check red/green incl. §4.5's R1-reverted WallCompletenessError
  case — a battery that stays green when the production call site
  regresses is VACUOUS); (iv) adversarially search for counterexamples
  (a net where repaired pieces ≠ f_B; a repaired build with a wall still
  missing — R3 must fire; a byte change on a clean-list net without the
  §4.4 sliver adjudication).
- **Promotion**: only on orchestrator FIRST-HAND re-verification
  (subagent findings are not evidence until verified): the orchestrator
  re-runs representative cases, re-checks the byte-comparison artifacts,
  and audits the code diff line-by-line against THIS prereg before the
  layer is registered as the new machinery.
- **D018 a-fortiori note**: the exp-039 README's expectation that the
  FG-P1 obituary STANDS a-fortiori updates ONLY from (i) the sweep's
  landing (the exact corrupt count, replacing the 250-350 estimate) and
  (ii) the post-repair recomputation of the affected set's func keys
  (this lane's G-CORRUPT/G-140 emissions). No intermediate hand-editing.
- **Record corrections carried by this lane's landing** (λ92 §4.3, into
  M011's scope flags / proof-draft caveat 6, as DATED annotations, no
  retro-edits): (1) the stratum is strictly larger than
  "regime-B λ<0 with outw₀ = λ·outw₁" (+λ>0 face, +D2a majority);
  (2) the λ80 mechanism parenthetical is backwards (tropics glues, reps
  never examines); (3) "M1b builds fine" must be read as "M1b builds a
  functionally wrong rep". M011's "over nets where reps.build returns"
  quantifier drops in favor of the repaired unconditional return.

---

## 7. Dated-layer discipline

- `reps.py` is FROZEN REGISTERED MACHINERY (exp-018 §2; the machinery of
  record for every registered run, including the exp-039 census). The
  repair does NOT retro-edit history: the pre-repair file is preserved
  verbatim in the git record (the repair commit's parent), and every
  artifact produced by the old machinery (exp-039 keys/results, exp-018
  tables) stands as-is, with its integrity interpretation pinned by the
  sweep's and this repair's dated layers.
- The repair lands as ONE DATED LAYER: (i) a dated header block at the
  top of reps.py (date; this prereg's path; the one-line semantics
  change — "adjacency enumeration now equals tropics' registered
  criterion (§2), walls scale-invariantly deduped at insertion, routing
  exactness invariant added"; the §2.5 deviation notes; pointers to the
  battery outputs and the landing audit); (ii) the code changes inline
  below the header — no parallel copy of the machinery; the old
  behavior (including `_hamming1_pairs`, removed) remains retrievable
  from the git record. From the landing commit on, the REPAIRED build is
  the registered machinery (pieces = f_B unconditional; walls complete
  by construction and checked by R3); preregs written before the
  landing that cite the old behavior get dated annotations, not edits.
- **Accepted residuals, recorded in the dated layer**: (a) pre-existing
  same-line-different-scale wall TUPLES within the old sources
  (the sign-not-scale latent defect, §2.3) — deliberately left in place
  (deduping them would violate the byte-identity guarantee;
  correctness-neutral, cost-only); (b) the region form's
  construction-dependence (func_key non-canonicity, λ78 C2) — untouched,
  a separate registered question; (c) `adj_checks`/`dim2d_calls`
  diagnostics shift (cost accounting, §5).

---

## 8. Drafter's deviation summary (λ92 §4.1 → this prereg)

1. Branch (b) prefilter `∈ {1, 2}` instead of `== 1` — λ92's
   "hamming-1 pairs always qualify" is false for zero-row (P2b)
   hamming-1 pairs (identical closures → dim 2); a `== 1` filter would
   regress the 172 census P2b nets and break the equality lemma.
2. Scale-invariant normalization implemented as the dedup/comparison KEY
   (`line_norm`), while stored wall tuples keep the current sign-only
   convention — rescaling stored tuples would byte-change currently
   correct nets and make no-regression unsatisfiable; λ92's stated
   purpose (coincident walls dedup across proportional forms) is fully
   served by the key.
3. The (b2) identical-closure family: unions only; its different-term
   dim-1 contacts are delegated to branch (a) (which provably fires the
   identical wall via the same-parent twin pair) — λ92's "wall line =
   the shared boundary line" is undefined there (no shared level-1
   line).
4. R3 = the no-pattern-region-overlaps-two-terms invariant (exact,
   resolution-free, cheap, local to the defect's locus), NOT the
   fixed-step rational-grid routing check (resolution-bounded — the
   recorded off-grid-spike lesson; ~2× census cost if embedded in
   build). The grid convention (own certified box, step 1/2) is pinned
   for the battery + sweep only.
5. Class rule scoped to `|D| ≥ 2` (semantically identical given the kept
   one-bit fast path; avoids double examination).

