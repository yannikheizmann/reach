# λ92 — M011 regime-B λ<0 GLUING-STRATUM characterization (FINAL)

**Lane**: λ92 (M011, regime-B λ<0 gluing-stratum characterization)
**Status**: FINAL (2026-11-21). Derivation + full 140-skip instrumentation
+ W-stratum scan complete; zero compute in flight at close.
**Scope**: characterize why `assert tb["f_B"] == len(comps)` (reps.py:268-269)
raises on ~140/10,000 FG-P1b census nets; adjudicate build-defect vs
genuine representation boundary. NO edits to reps.py / tropics.py / frozen
artifacts (characterization lane; output feeds a future preregistered repair).

## Verdict table

| Question | Verdict | Evidence |
|---|---|---|
| STRATUM-DEFECT vs GENUINE-DIVERGENCE vs MIXED | **STRATUM-DEFECT (build bug)** — with a scope ESCALATION: the same defect has a silent face the assert cannot see (§3.4) | Subgraph lemma (§2.1) + 140/140 probe: every missed edge is a legitimately-adjacent equal-term pair that tropics glues and reps never examines; the merged piece is fully expressible (probe: equal terms on both sides of all 154 missed edges) |
| Divergence direction | **Always pieces > f_B** (never pieces < f_B) | Subgraph lemma (reps' examined pairs ⊆ tropics' pairs ⇒ components refine); probe: direction observed = {pieces > f_B} on all 140 skips; excess 1 (×133 nets), 2 (×2), 3 (×5), total 152 |
| Is the region rep genuinely coarser (two f_B-distinct pieces merged)? | **No — the opposite**: the rep is over-SPLIT (two f_B-IDENTICAL, equal-term pieces kept apart). Nothing is merged away; no expressivity boundary exists at this scope | §2.3: term-equality condition means f is one affine function across the coincident line; probe: all missed-edge pairs carry identical terms; e.g. n=113 both sides (2,−2,−2) |
| Is the assert legitimate? | **Yes** — it compares reps.build against the registered gluing semantics (reps.py's own docstring: "glued live cells by equal f-term"), which tropics implements and reps fails to implement on coincidence strata | §1.1, §2.5; 140/140 instrumentation agrees with the machinery's own assert messages |
| Exact assert-hold condition | No same-parent proportional-distinct form class with equal weighted side-terms whose common line cuts 2-dim in-box region on both sides (D1), AND no two full-dim parents at hamming ≥2 sharing a level-1 boundary line with an equal-term cross pair (D2) | §2.2–2.3 (derived), §3.2 (probe-confirmed stratum census) |
| Mechanism composition of the 140 | **D1 λ<0 (recorded face): 51 nets / 65 edges; D1 λ>0 (predicted face, absent from the M011 record): 5 nets / 5 edges; D2 level-1-coincident cross-parent (absent from the M011 record): 84 nets / 84 edges**; per-net purity 140/140 (no mixed-cause skip) | §3.2; JSON `phaseB` |
| λ80/M011 recorded mechanism attribution | Stratum ID correct for the D1-λ<0 face ("at least" hedge was warranted); **direction parenthetical and branch citation are wrong**: reps does NOT glue the pair (reps.py:205–206 is the cross-parent branch, never reached for these same-parent pairs); tropics glues it. Non-examination sites: reps.py:185–188 (D1) and reps.py:197–198 (D2) | §2.1, §3.1/§3.2; M1 reproduces `f_B 7 != pieces 8` exactly |
| Silent sibling stratum (missing walls) | **REAL and confirmed**: regime-B/level-1-coincident kinks never fire walls; affected nets BUILD with functionally wrong reps. M1b (recorded "builds fine") misroutes 13/289 grid points; census builders sampled: 3/10 (level-2 A≠B) and 6/6 (P2a) misroute; P2b safe (6/6 clean, derivation-backed hamming-1 rescue) | §2.4, §3.3–3.4 |
| Repair | R1 (exhaustive-but-prefiltered adjacency, scale-invariant wall canonicalization) makes pieces = f_B unconditional and fires the missing walls; R2 interim named-skip relabel; R3 wall-completeness/routing invariant (catches what the f_B assert cannot) | §4.1 |

## 1. Machinery reading

### 1.1 The two gluing computations (the invariant's two sides)

**tropics.py `f_B`** (`tropical_box`, l.250 → `glue_count`, l.141–165):
vertex set = ALL live cells `(s, c)` over all full-dim parents on the certified
big box (`gl["L"]`, built by `subset_cells(forms, live, wF, cons1)`, l.211–244);
edge criterion, VERBATIM: `key(ca) == key(cb)` (equal f-term) AND
`dim2d(consA + consB) ∈ {1, 2}` (the closed cells share a dim-1 boundary
segment or a dim-2 overlap). **Unrestricted pairwise enumeration**: every
unordered pair of live cells is tested.

**reps.py `pieces`** (`build`, l.173–220): the SAME cell list, same box
(`certified_box` → `tropical_box(net, big)` cross-call), same `subset_cells`
construction, same `wF`/`live` — but the union-find is fed ONLY two restricted
pair families:

- (a) **same-parent pairs whose combos differ in EXACTLY ONE bit**
  (l.185–188: `diff = [...]; if len(diff) != 1: continue`), then the same
  `dim2d(ca+cb) ∈ {1,2}` filter (l.190); equal term → union, else wall =
  the differing form's line (l.194–195);
- (b) **cross-parent pairs from HAMMING-1 parent states only**
  (l.198: `_hamming1_pairs(states)`), all cell pairs across them with the same
  dim filter (l.204); equal term → union, else wall = the level-1 unit's line
  `uline` (l.200, 208).

Conventions verified from source: `e2b.unit_cons_from_state` (exp-002b
l.115–124) — bit 1 ⟺ form ≥ 0 (row active); `e4.dim2d` (exp-004 l.36–63) —
exact dimension of {a·x ≤ b} (None = empty). `reps.build`'s own docstring
(l.6–7) registers the REGION piece semantics as pieces = "glued live cells by
equal **f-term**" — no bit-distance restriction. `tropics.glue_count`'s
docstring says the same criterion is "exp-014's gluing criterion, verbatim".

### 1.2 Where λ enters (regime A/B), per the M011 record

M011 (math/notes/M011-sharp-bound-W3.md, "Key machinery facts" + scope flag 2;
proof-draft §8 caveat 6): per parent, two live rows' masked forms can be

- **regime A** — equal exact forms `(r, bb)`: `subset_cells` dedups them to
  ONE combo bit; the coincident line fires as a wall iff the class
  outw-sum ≠ 0;
- **regime B** — proportional-DISTINCT forms, ratio **λ ≠ 1**
  (`z_1 = λ·z_0`, distinct exact tuples → TWO combo bits, one geometric zero
  line). Recorded: at λ = −1 with `outw_0 = λ·outw_1` the two cells across
  the common line have EQUAL f-terms; exhibit M1 raises
  `f_B 7 != pieces 8`; the aligned twin M1b (`outw = (1,1)`) "builds fine"
  (W=5). Machine exhibit forms at the (0,1)-parent: `(0,−1,1)/(0,1,−1)`.

### 1.3 The recorded characterization and its tension

λ80's bonus characterization (proof-draft l.392–397): "at λ < 0 the two
regime-B cells are the two sides of the common line with EQUAL weighted terms
exactly when outw_0 = λ·outw_1 …, so **reps.build GLUES them (reps.py:205–206)
while the machinery's own cell count does not**". Two problems, both checked
below: (i) reps.py:205–206 is the CROSS-parent hamming-1 branch (b); the
regime-B pair is a SAME-parent pair and can never be glued there; (ii) the
recorded numbers (f_B 7, pieces 8) show **f_B < pieces**, i.e. TROPICS glues
more, not reps. The subgraph lemma (§2.1) makes (ii) a theorem.

## 2. Paper derivation

### 2.1 SUBGRAPH LEMMA (direction of the divergence, unconditional)

Claim. On any net, `pieces ≥ f_B` — reps' union graph is a subgraph of
tropics' — so the assert can only fail as **pieces > f_B**.

Proof. Both computations use the identical vertex set (same parents, same
`subset_cells` calls, same box; verified call-by-call). Every pair reps unions
satisfies tropics' criterion verbatim: branch (a) unions equal-term pairs
with `dim2d ∈ {1,2}` — tropics tests exactly this criterion on every pair;
branch (b) likewise. Union-find components of a subgraph refine those of the
supergraph. ∎

### 2.2 GEOMETRIC CLASSIFICATION of pairs tropics examines and reps doesn't

The only examined-pair asymmetries are the pairs reps never looks at:

**(P1) same-parent, ≥2-bit-differing combos.** The closed cells of combos
A, B intersect in {form_d = 0 : d ∈ D} where D = differing bits, plus the
common other-bit/parent/box constraints.

- dim-2 overlap is impossible: an open set satisfying both sign patterns
  would force form_d ≡ 0 on an open set for every d ∈ D (affine ⇒ zero form
  ⇒ excluded at dedup; a *constant nonzero* form's wrong-sign side is
  infeasible, so it never appears in two coexisting cells).
- dim-1 contact requires the zero sets of all d ∈ D to share a LINE, i.e.
  **all differing forms are pairwise proportional** (same geometric zero
  line; exact tuples distinct ⇒ a regime-B class; λ = any scaling ratio
  ≠ 1; λ = 1 would be regime A = deduped, impossible for differing bits).
- Conversely, within one proportionality class the two one-sided cells
  differ in ALL class bits and share the common line — contact is real.

**(P2) cross-parent, HAMMING-2 states.** The parent intersection lies in
{u_i = 0} ∩ {u_k = 0}. Generically a point (dim 0 ⇒ tropics also skips). It is
a LINE (dim-1 contact possible) exactly when the two level-1 rows' zero lines
coincide:

- **(P2a)** rows proportional with matching bias: u_k = κ·u_i exactly
  (κ ≠ 0; includes κ = 1 identical rows). Then only two parents are
  full-dim and they form a hamming-2 pair whose closures share {u_i = 0}.
- **(P2b)** a level-1 row ≡ 0 (W1[i] = (0,0) ∧ b1[i] = 0): the bit imposes
  no constraint, so e.g. parents (0,0) and (1,1) coincide in the OTHER unit's
  half-plane pair and share {u_k = 0}.

So the assert fails exactly on nets where a P1/P2 pair with EQUAL f-terms
exists (and is not transitively merged). All sources are "coincidence"
degeneracies: proportional-distinct forms (level 2) or coincident level-1
lines.

### 2.3 The λ-condition (when a P1 pair has equal f-terms)

One parent, one proportionality class {z_0, z_1 = λ·z_0} (λ ≠ 0, 1; scale
z_0 = u), live rows a=0, b=1 with out-weights w_0, w_1. Feasible open sides:
bit_j = [z_j > 0]. The f-terms on the two sides (other bits equal — the
adjacent pair):

- **λ < 0** (sides (1,0) resp. (0,1)): T⁺ = w_0·u; T⁻ = w_1·λ·u.
  T⁺ = T⁻ ⟺ **w_0 = λ·w_1** (M011's recorded condition ✓).
- **λ > 0** (sides (1,1) resp. (0,0)): T⁺ = (w_0 + λ·w_1)·u; T⁻ = 0.
  T⁺ = T⁻ ⟺ **w_0 = −λ·w_1** — a PREDICTED sibling sub-stratum absent from
  the M011 record (requires opposite-sign outw).

Unified: writing the class as z_d = c_d·u (c_0 = 1, c_1 = λ), equal terms ⟺
**Σ_{c_d>0} w_d·c_d = Σ_{c_d<0} w_d·c_d** — i.e. the class contribution
g(u) = Σ_d w_d·σ(c_d·u) is AFFINE in u. In that case f itself is a single
affine function across the common line (e.g. λ = −1, w_0 = −w_1:
w_0(σ(u) − σ(−u)) = w_0·u): the common line is a NON-kink of f, the two cells
are genuinely ONE linearity region, and **f_B (glued) is the correct piece
count; reps overcounts**. For λ = −1 the condition reduces to w_0 = −w_1, so
M1's outw (1,−1) sits in the stratum. `w_0 = λ·w_1` at λ < 0 and
`w_0 = −λ·w_1` at λ > 0 are the two faces of the same equality.

### 2.4 The sibling W-stratum (missing walls — PREDICTED, probe §3)

Regime-B classes with Σ_{c_d>0} w_d c_d ≠ Σ_{c_d<0} w_d c_d (e.g. **M1b**:
outw (1,1), λ = −1 ⇒ f = |x₂−1| on the (0,1)-parent) produce a GENUINE kink
of f on the common line. reps' branch (a) never examines the 2-bit pair, so
the line **never fires as a wall** (this is M011's "regime B never fires" —
recorded as a wall-set fact, but it is a ROUTING hazard): the pattern table
partitions the box by wall signs only; along any subsegment of the common
line not crossed by another wall (finitely many crossing points ⇒ one always
exists when the line cuts a 2-dim in-box region on both sides), the two sides
share one pattern key and the table routes BOTH to the first-hit piece's term
— **wrong on one side**. The f_B assert does NOT fire here (both machineries
split different-term cells), so such nets BUILD "fine" with a functionally
wrong REGION rep. The same applies at level 1 for (P2a/P2b) nets when terms
differ across the coincident level-1 line AND no hamming-1 pair fires it
((P2b) nets are rescued: their line fires via the surviving hamming-1 pairs;
(P2a) nets have NO full-dim hamming-1 pair at all — the level-1 line can
only fire there via a coincident masked form with b2[j] = 0).

### 2.5 Adjudication (pre-probe, from the derivation alone)

- The 140-skip stratum is a **STRATUM-DEFECT (build bug)**: reps' restricted
  adjacency enumeration implements the registered semantics ("glued live
  cells by equal f-term") only under an implicit SIMPLICITY ASSUMPTION —
  no two distinct deduped masked forms share a zero line, and no two
  full-dim parents at hamming distance ≥ 2 share a boundary line. Regime-B
  coincidences and level-1 degeneracies violate it; the legitimately adjacent
  equal-term pairs are never examined; pieces overcount.
- It is NOT a representation-theoretic boundary: the REGION form LOSES
  NOTHING on the skip stratum — both split pieces carry the SAME term and
  need no wall; the merged piece is perfectly expressible (tropics' f_B
  computes it). No information about f is merged away; the build merely fails
  to merge.
- The assert is therefore a LEGITIMATE invariant (it compares the build
  against the machinery's own registered gluing semantics) and it is doing
  its job: it caught the adjacency defect. But it is INCOMPLETE as a
  regression net: the W-stratum (§2.4) builds silently with missing walls.

**Precise assert-hold condition (as-is machinery):** pieces = f_B on every net
where (i) no full-dim parent contains a proportional-distinct class
{z_d = c_d·u} with Σ_{c_d>0} w_d c_d = Σ_{c_d<0} w_d c_d whose common line
cuts 2-dim in-box region on both sides, and (ii) no two full-dim parents at
hamming distance 2 share a level-1 boundary line (equivalently: level-1 rows
pairwise non-proportional-with-matching-bias and nonzero). Sufficient simple
condition: every two distinct deduped masked forms have geometrically
distinct zero lines AND the level-1 line arrangement is simple (distinct
nonzero non-proportional rows) — then every dim-1/2 contact is a one-bit or
hamming-1 pair, reps' enumeration is exhaustive, and pieces = f_B follows
from the subgraph lemma plus exhaustiveness.

## 3. Probe instances

Probe: `audits/scratch-l92/probe_l92.py` → `probe-l92-output.txt`,
`probe-l92-results.json`, follow-up `probe-l92-followup.txt`.
CPU policy honored: launched only after a `ps` audit (1 concurrent
minutes-scale job, exp-042), single `nice -n 19` process, ~15 s.
All numbers below re-verified first-hand from the JSON (independent
re-read, not copied from the log).

### 3.1 Stream fidelity and instrumentation fidelity

- **LCG reproduction**: seed 20261120, `x ← (1664525·x + 1013904223) mod 2³²`,
  values `F(next(g) % 5 − 2)`, draw order W1(4), b1(2), W2(4), b2(2),
  outw(2) — **10,000/10,000 par_keys byte-match** the frozen
  `keys-fg-p1b.json`. The 140 stored skip indices (`func == null`)
  were used directly (no blind scan needed).
- **Instrumentation fidelity**: my replicated union-finds reproduce the
  machinery's own assert numbers `(f_B, pieces)` on **140/140** skips.
- **Exhibits**: M1 (W2 rows (1,−1)/(1,1), b1 = 0, b2 = (1,−1),
  outw = (1,−1)) reproduces the recorded raise **exactly**:
  `AssertionError: f_B 7 != pieces 8`.

### 3.2 The 140 skips: mechanism decomposition (all 154 missed edges explained, 0 anomalies)

Every skip net's divergence = tropics-glued-but-reps-split component
merges; direction pieces > f_B on **140/140** (excess histogram
{1: 133, 2: 2, 3: 5}, total excess 152 pieces over 154 missed edges).
Per-net mechanism purity: 140/140 skips have exactly ONE mechanism class:

| mechanism | nets | missed edges | the condition that fired |
|---|---|---|---|
| **D1-λ<0** (same-parent regime-B, recorded M011 face) | 51 | 65 | outw₀ = λ·outw₁ (λ ∈ {−1: 52, −1/2: 11, −2: 2} edges) |
| **D1-λ>0** (same-parent regime-B, predicted face, NOT in the M011 record) | 5 | 5 | outw₀ = −λ·outw₁ (λ ∈ {1/2: 2, 2: 3} edges) |
| **D2a** (cross-parent hamming-2, level-1 coincident rows, NOT in the M011 record) | 84 | 84 | u₂ = κ·u₁ exactly: κ ∈ {1: 24, −1: 32, 2: 10, −2: 6, 1/2: 8, −1/2: 4} edges |
| D3 / P2b / other | 0 | 0 | (P2b zero-row configs exist in the census — 172 nets — but produce no skip; §3.4) |

Witnesses (full parameter tuples + per-edge dumps in the JSON,
`phaseB.records`):

- **n=113 (D1-λ<0, M1-type)**: W1 ((1,−1),(−1,−2)), b1 (1,−2),
  W2 ((1,0),(−1,2)), b2 (−2,2), outw (2,−2). Parent (1,0): forms
  (1,−1,−1)/(−1,1,1) — λ = −1, outw₀ = 2 = (−1)·(−2) = λ·outw₁ ✓.
  The two one-sided cells (combos (0,1)/(1,0), differing in BOTH bits)
  share the line x₁−x₂ = 1 with IDENTICAL terms (2,−2,−2);
  `f_B 5 != pieces 6`.
- **n=2193 (D1-λ>0)**: W2 ((2,−1),(1,−2)), b2 (−2,−1), outw (1,−2).
  Parent (1,0): forms (−4,4,−2)/(−2,2,−1) — λ = 1/2,
  outw₀ = 1 = −(1/2)·(−2) = −λ·outw₁ ✓. Sides (0,0)/(1,1), both
  terms (0,0,0): f ≡ 0 across the class line — one affine piece split
  in two; `f_B 3 != pieces 4`. This is the λ>0 face the M011 record
  does not name.
- **n=175 (D2a, κ=1)**: W1 rows IDENTICAL ((−1,−2) twice), b1 (2,2)
  — u₁ = u₂ exactly. Full-dim parents (0,0)/(1,1) (hamming 2) share
  the level-1 line (−x₁−2x₂+2 = 0); an equal-term cross pair
  (terms (0,0,0) both sides) glues in tropics, is never examined by
  reps' `_hamming1_pairs`; `f_B 3 != pieces 4`.

### 3.3 Exhibits M1 / M1b — the two faces of one defect

- **M1** raises `f_B 7 != pieces 8` ✓ (recorded). The missed edge: the
  (0,1)-parent regime-B pair, λ = −1, outw₀ = λ·outw₁ — the A = B
  (term-equal) face: **skip**.
- **M1b** (outw = (1,1)): builds OK (W=5, pieces 7 = f_B 7 — assert
  passes, as recorded) BUT is the **A ≠ B face: silent misroute**.
  f = |x₂−1| on the (0,1)-parent; the kink line x₂ = 1 is
  **geometrically absent from the wall set** (`class_line_in_walls:
  False`); grid_check: **13/289 failures**; explicit probe point
  (−2, ½): routed **−1/2**, true **1/2** — the pattern table maps the
  x₂<1 side onto the x₂>1 piece's term (x₂−1). The recorded
  "aligned twin M1b builds fine" is true only in the sense that no
  assert fires; the built REGION rep is functionally WRONG.

### 3.4 The silent W-stratum among the 9,860 census "survivors"

Parameter-level scan of all 10,000 nets (cheap detectors; authoritative
classification only for the 140 skips — builders were tested by
build + exact 17×17 rational grid):

- Level-2 regime-B class candidates: **828 nets** (1,005 class
  candidates total; faces: λ<0 A≠B 561, λ<0 A==B 160, λ>0 A≠B 254,
  λ>0 A==B 30). **A==B face**: 161 nets, of which 56 skip (the rest
  build correctly — transitive merges or no in-box two-sided segment).
  **A≠B face (missing-wall hazard)**: 683 nets, 4 of which skip via a
  co-present D1-λ>0/D2a cause → **679 builders at risk**.
- Level-1 coincidence configs: **375 nets** (P2a 203, P2b 172).
- Grid-probe results on builders: **W-face (level-2 A≠B): 3/10
  misroute** (n=968: 21 fails, e.g. (3/2,−3/2) routed 2 vs true −1;
  n=3906: 34; n=7843: 30; other 7 clean — plausibly no in-box
  two-sided segment or a coincident rescue wall). **P2a builders:
  6/6 misroute** (n=17: 14, n=1966: 8, n=3786: 15, n=5287: **120**,
  n=6334: 8, n=8590: 34 — e.g. n=5287 at (−4,−4): routed 30, true 0).
  **P2b builders: 6/6 clean** (0 grid fails) — matching the §2.4
  derivation: the zero row's bit imposes no constraint, so the other
  unit's line still fires via surviving hamming-1 pairs (rescued).
- **Downstream integrity flag (estimate, for the repair lane)**: at
  the sampled rates, roughly **250–350 of the 9,860 survivors**
  (~2.5–3.5%; P2a builders alone ≈118 at a 6/6 sampled rate) carry
  functionally WRONG region JSONs, i.e. exp-039 `func_key` does not
  certify certified-box function equality there, and the canonicality
  direction also fails (coincidence parameterizations split/misroute
  what clean parameterizations represent). The 140 skips are the
  benign, self-protecting face; the silent face was counted as
  "survivors". A full build+grid census of the 9,860 (≈50 min,
  minutes-scale) is left to the future repair lane under the CPU
  policy. The [D] P2a `build=OK` + `grid_fails 8–120` results are
  exactly the §2.4 prediction (missing level-1 walls in hamming-2-only
  parent configurations) — no separate anomaly.

## 4. Adjudication & repair proposal

### 4.1 Repair proposal (concrete; for a future preregistered repair lane — NOT applied here)

**R1 — build repair with exact semantics.** Make reps.build's edge
enumeration equal tropics' registered criterion, keeping cost on the
generic stratum via the §2.2 lemma as a provably lossless pre-filter:

1. *Same-parent (branch (a))*: per parent, group the distinct masked
   forms by geometric zero line (proportionality classes; r ≠ 0).
   Keep the one-bit fast path; ADD: for each class with ≥ 2 members,
   examine pairs whose combo difference is a nonempty subset of that
   class, with the same `dim2d ∈ {1,2}` test; equal term → union;
   different term → wall = the class's common line, canonicalized
   **scale-invariantly** (normalize (a₁,a₂,c) so the first nonzero of
   (a₁,a₂) is +1 — required so coincident walls dedup across
   proportional forms). By the lemma this enumeration is exhaustive:
   no other same-parent pair can dim-1/2-touch.
2. *Cross-parent (branch (b))*: replace `_hamming1_pairs` with all
   state pairs whose parent closures share a dim-1 boundary —
   precompute with `dim2d(parent_cons_a + parent_cons_b + box) == 1`
   (≤ 6 state pairs; hamming-1 pairs always qualify, preserving the
   current fast path); the wall line = the shared boundary line
   (hamming-1: unit i's line, exactly the current `uline`; P2a: the
   coincident level-1 line; P2b: the surviving unit's line).

   With R1 the subgraph lemma becomes an equality lemma (same vertex
   set, same criterion on both sides ⇒ identical components), so the
   assert holds **unconditionally in this architecture**, and the
   W-stratum walls fire (closing the silent-misroute hole).

**R2 — interim mitigation, NOT a semantic repair.** If the build fix
must be deferred: catch the divergence and re-raise a NAMED skip class
(e.g. `RegimeBDivergence(f_B, pieces, offending_pairs)`) so downstream
censuses record an explicit stratum instead of a bare `AssertionError`.
Do NOT relax the assert to an inequality: pieces ≥ f_B is already
unconditional (subgraph lemma) and would catch nothing; the equality
IS the registered semantics and is achievable by R1.

**R3 — the missing invariant (the W-stratum is invisible to the f_B
assert).** Add a wall-completeness / routing-exactness check to
build: every dim-1-contact cell pair with DIFFERENT terms must have
its shared line (geometrically) in the wall set — equivalently, verify
the pattern table by an exact routing check (registered-resolution
rational grid, or the stronger invariant: no pattern region overlaps
two pieces with different terms in dim 2). This is what actually
catches missing walls (§2.4) — a distinct failure mode that today
builds silently and corrupts downstream region-JSON artifacts.

### 4.2 Downstream consequence flags (for the repair lane / exp-039 interpretation)

- exp-039's `func_key` = sha256 of the region JSON built by
  `reps.build`. On W-stratum builders the JSON is (per §2.4,
  probe-quantified in §3) a functionally WRONG rep: the `func_key`
  column does not certify certified-box equality there, and the
  canonicality direction (box-equal nets ⇒ equal keys) also fails on
  the coincidence strata (one parameterization splits/misroutes what
  another represents cleanly). The 140 skip nets are the BENIGN face
  (they self-protect by raising); the builders with missing walls are
  the silent face.
- M011's wall-set scope flags remain accurate but should be extended:
  "regime B never fires" is not only a machinery-specificity caveat,
  it is a ROUTING correctness hole at A ≠ B (M1b is the recorded
  witness — recorded as "builds fine", per §3 actually misrouting).

### 4.3 Verdict

**(a) The assert is a legitimate invariant violated by a build bug.**

The invariant `f_B == pieces` is the registered REGION semantics
(reps.py's own docstring: pieces = "glued live cells by equal
f-term"); tropics' `glue_count` implements it; the equality is
achievable on EVERY net (R1). The 140-skip stratum is exactly the set
of census nets where reps.build's adjacency enumeration fails to
implement it. The precise code-level conditions that are wrong:

- **reps.py:187** (`if len(diff) != 1: continue`, branch (a)):
  lossless ONLY IF every two distinct deduped masked forms of a parent
  have geometrically distinct zero lines. Violated by regime-B
  (proportional-distinct) classes — the adjacent pair differs in ALL
  class bits (2 for n2 = 2) yet shares the common line. Fires as a
  skip iff the side-terms are equal (λ<0: outw₀ = λ·outw₁;
  λ>0: outw₀ = −λ·outw₁); fires as a SILENT MISROUTE iff they differ
  (the class line kinks f but never enters the wall set).
- **reps.py:198** (`_hamming1_pairs`, branch (b)): lossless ONLY IF no
  two full-dim parents at hamming distance ≥ 2 share a dim-1 boundary.
  Violated by coincident level-1 lines (u_k = κ·u_i exactly, κ ∈
  {±1, ±2, ±1/2} in this census — 84 of the 140 skips) and by
  identically-zero level-1 rows (P2b: benign for walls via the
  hamming-1 rescue, but a latent D3 glue miss). Same skip-vs-misroute
  split by side-term equality.
- Latent third defect (no census witness needed): wall
  canonicalization `canonical_line` (reps.py:96–101) flips sign but
  not SCALE — proportional forms of one geometric line would not
  dedup as walls; R1's scale-invariant normalization is required.

**Not a genuine representation boundary.** The task's alternative (b)
— "the region form cannot distinguish two f_B-distinct pieces" — is
refuted in both directions: the observed divergence is pieces > f_B
(over-split, never over-glued), and the split pieces carry IDENTICAL
terms with NO wall between them (the merged piece is exactly
expressible; nothing is lost by gluing). The region representation's
expressivity is NOT bounded on this stratum; only the build's
adjacency heuristics are.

**Corrections to the record** (for the repair lane to carry into
M011's scope flags / the proof-draft caveat 6):

1. The stratum is STRICTLY LARGER than "regime-B λ<0 axis pairs with
   outw_0 = λ·outw_1": + the λ>0 face (outw₀ = −λ·outw₁; 5 census
   skips; zero-terms degeneration), + the level-1 coincident D2a face
   (84 census skips — the MAJORITY of the stratum; W1 is random in the
   exp-039 census, so "W1 = I" intuition from the M011 probes
   undercounts). The "(at least)" hedge in the record was correct.
2. λ80's mechanism parenthetical is backwards: reps does NOT glue the
   regime-B pair (reps.py:205–206 is the cross-parent branch, never
   reached for these same-parent pairs); TROPICS glues it and reps
   never examines it. The numbers (f_B 7 != pieces 8) already said
   so; the instrumentation confirms on all 154 missed edges.
3. "M1b builds fine" must not be read as "M1b is fine": M1b builds a
   functionally WRONG rep (13/289 grid failures; kink line x₂ = 1
   missing from walls). "Regime B never fires" is a routing-correctness
   hole at A ≠ B, not merely a wall-set-terminology caveat.

**Preregistered-repair recommendation.** R1 + R3 (§4.1) as one repair
lane with red/green batteries: M1 (must build with pieces = f_B = 7),
M1b (must build with x₂ = 1 in walls and
0 grid failures), n=113/175/2193 (must build, pieces == f_B),
n=968/5287 (must build, 0 grid failures), plus the production-path
battery law (the census's own write path) and a no-regression check
that all 9,860 clean survivors' region JSONs are byte-unchanged under
R1 except on coincidence-stratum nets. Post-repair, the exp-039
func_key column needs recomputation on the affected stratum, and the
M011 wall-set quantifier ("over nets where reps.build returns") can be
dropped in favor of the repaired unconditional return.

## Scratch

- `audits/scratch-l92/probe_l92.py` — the probe (Phases A–D; imports
  the frozen machinery read-only).
- `audits/scratch-l92/probe-l92-output.txt` — full probe log.
- `audits/scratch-l92/probe-l92-results.json` — machine results:
  per-skip-net records (exact parameter tuples, f_B, pieces, every
  missed edge with parent/combo/term/λ/κ classification), M1/M1b
  exhibits, the 10,000-net stratum scan, grid probes.
- `audits/scratch-l92/probe-l92-followup.txt` — P2b builder grid
  probes (6/6 clean) + per-skip-net mechanism cross-tab.
