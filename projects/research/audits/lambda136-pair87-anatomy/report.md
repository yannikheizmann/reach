# λ136 (unit 152) — PAIR-87: the anatomy of the sole informative unconnected pair + the U-family (unread-unit rewrites) — complete the frontier or reclassify the residue

**Fired**: 2026-11-21 (night), wave-7's third candidate, per the λ133 register
C-3 + the ORCHESTRATOR ADJUDICATION at the register's end (the adjudication's
corrections are BINDING). **Lane**: PAIR-87 probe under the §28 two-hands
regime — results PROVISIONAL until the orchestrator adjudicates with
first-hand re-verification.

**THE CORRECTED PAIR IDENTITY (binding, per the adjudication's CATCH):**
pair 87 = **frozen-sub net #223 (rep) vs frozen-sub net #1705 (vs)**,
certified **M 6 vs 9/2**. The λ133 register's original "#223 vs #1169,
M 6 vs 16/3" was PAIR 86's identity (both pairs share rep #223 — the
confusion's source; pair 86 is already connected via its λ123 off-box kill
and is a SCOPE-ARTIFACT under R+D+M). This probe pins #223 vs #1705 and
cross-checks BOTH parameter sets byte-exactly (F2 below) before any anatomy.

All arithmetic EXACT (`fractions.Fraction`); no floats in any verdict path.
Read-only on the repo EXCEPT this directory. Frozen artifacts read-only.
`probe_l92.py` and `l78-fg-p1-verify2.py` are NEVER imported (stateful
module-level execution); required functions are COPIED VERBATIM with dated
provenance from the λ128 lane's `maskline_census.py` (which itself carries
the λ109 `atlas_census.py` / λ117 / λ123 lineage) into this probe's own
`probe_pair87.py`. The λ128 lane's code is NEVER imported as a verification
engine. The shared λ78-lineage machinery module
(`experiments/exp-027-reduced-wall-dags/run_fd27.py`, providing `rp.forward`
= engine E2, `reps.build` = the region/fk machinery, `tropics.certified_box`
= the certified-M machinery) is loaded READ-ONLY via the importlib pattern
(`maskline_census.py` l.223–241, verbatim provenance) — it is not λ128 code
and not on the forbidden list; every DECISION it feeds is re-derived by this
probe's own copied machinery. The census records carry the params, so no
stream builder is needed; if any net must be reconstructed from the pinned
stream, the LCG generator is replicated INLINE (x ← (1664525x + 1013904223)
mod 2³², v() = (next % 5) − 2, seed 20261120, nets sequential 1-based, built
ONCE and indexed).

---

## 1. THE OBJECT (frozen)

A two-layer probe on the SOLE informative unconnected pair of the
constructive-completeness frontier (λ128 extended census: connected@2
**83/91**; residue **8/9** = {17, 20, 21, 32, 48, 63, 70, 87}; pair 87
**canon-unmeeting** — the λ128 record's tag: "masked, no live reader sees the
offending unit; moves admissible in principle; no verified meet within the
frozen bridge scope"; 13 D-family candidates admitted at tier 2 in the λ128
record — RECOUNTED from the frozen `results.json` pair-87 tiers by this
probe, never trusted as a figure). Pair 87's sides are f-equal on the
λ78 ground-truth box [−2,2]² (E3_equal true, 27 arrangement vertices, the
frozen record) with f NOT box-constant; the parameter sets differ
(fk_differs).

The two nets (raw serialized parameters, λ105 census records — to be
byte-matched in F2 before any use):

- rep = frozen-sub #223: W1=[[−2,−1],[2,0]], b1=[0,−2],
  W2=[[1,−1],[0,−2]], b2=[−1,−1], outw=[2,0]; certified M 6.
- vs = frozen-sub #1705: W1=[[−2,−1],[0,0]], b1=[1,2],
  W2=[[0,−1],[2,−1]], b2=[−1,−2], outw=[1,1]; certified M 9/2.

The nine differing raw entries (to be machine-confirmed in F2):
b1[0]; W1[1][0]; b1[1]; W2[0][0]; W2[1][0]; W2[1][1]; b2[1]; outw[0];
outw[1]. (W1[0], W1[1][1], W2[0][1], b2[0] are equal on both sides.)

## 2. THE MECHANISM + THE L1–L3 PROBE SPEC (frozen)

Net at [2,2,2,1]: parameters (W1, b1, W2, b2, outw), all Fractions;
σ(u) = max(0, u); h_k(x) = σ(W1[k]·x + b1[k]); g_j(x) =
σ(W2[j][0]h_0(x) + W2[j][1]h_1(x) + b2[j]); f(x) = outw[0]·g_0(x) +
outw[1]·g_1(x); output bias fixed 0. **outw-live reader** := outw[j] ≠ 0
(readers enter f by outw only; the per-reader SLOT contribution is
outw[j]·g_j — the invariant the decoupled families preserve per reader).

### L1 — THE ANATOMY (the frozen-parameter diff, every differing entry
classified by exact f-visibility)

Boxes (all four declared, reported per box): the ground box B₂ = [−2,2]²
(the pair's ground-truth equality box — where the λ128 record's masked tag
and its 13 tier-2 D-admissions live); B₄ = [−4,4]² (tier 4); the certified
boxes B_rep = [−6,6]² and B_vs = [−9/2,9/2]² (tier C per side, the λ109
pre-move-net convention).

**(a) Per-entry match-visibility (exact).** For side S ∈ {rep, vs} and each
differing entry e: the one-entry rewrite ρ_e (S's value → the other side's
value, all else fixed) is MATCH-F-VISIBLE on box B iff
f_{ρ_e(p_S)}|_B ≠ f_{p_S}|_B — decided EXACTLY at the in-box arrangement
vertices of kink_lines(p_S) ∪ kink_lines(ρ_e(p_S)) ∪ box edges (the λ78/E3
argument: the difference is affine per cell, so it vanishes on B iff it
vanishes at every in-box vertex), with an exact rational WITNESS vertex
recorded whenever the rewrite is visible, and two-engine confirmation
(E1 own-evaluator grids 17/33 + E2 machinery `rp.forward` + E3 exact)
whenever it is invisible — the λ117/λ123/λ128 chain-verification norms.
The unit-level granularity is added for the move families: the unit-1 group
(W1[1], b1[1]) — the D/U-move change set — classified as a group rewrite
under the same rule.

**(b) The U-family strong-mask criterion (exact; frozen here with its proof
obligation).** The U-family's mask definition (per the λ133 C-3 spec): unit U
is masked on B iff EVERY outw-live reader's g_j|_B is INDEPENDENT of U's
parameters (W1[i], b1[i]) on B. The λ128 record's "masked" tag is
Vis-based (current-state active-side visibility: Vis(j) = {x ∈ int(B) :
u_j > 0 ∧ z_i > 0} ≠ ∅, `vis_nonempty`) — a strictly weaker notion; the
anatomy decides the strong criterion and reports the comparison. The exact
strong criterion (to be proven in the results layer and machine-implemented —
the R-mask lemma): with c_j := W2[j][i] and R_j(x) :=
W2[j][1−i]·h_{1−i}(x) + b2[j] (the reader's residual, U-free):
g_j|_B is independent of (W1[i], b1[i]) ⟺ **c_j = 0 OR [c_j < 0 AND
R_j ≤ 0 on B]**. (Sketch: h_i = σ(z_i) ranges over all nonnegative hinges,
including the constant-T hinges (a,b) = (0,T), T > 0. If c_j > 0: two
large-T constants give g_j = c_jT + R_j ≠ c_jT′ + R_j pointwise — dependent.
If c_j < 0 and R_j ≤ 0 on B: every hinge gives u_j = c_j·h_i + R_j ≤ 0, so
g_j ≡ 0 — independent. If c_j < 0 and R_j(x₀) > 0 somewhere: σ(R_j(x₀)) > 0
while a large-T hinge gives g_j(x₀) = 0 — dependent. R_j ≤ 0 on B is
decided exactly at the vertices of {wall of unit 1−i} ∩ B (R_j is PL with
kinks only on that wall; its box max is attained at those vertices — the
`l2_vertex_set` machinery pattern).)
NO unit strongly masked on a side ⟹ NO U-move is trivially admissible
there and the U-MATCH of that unit is NOT f-preserving in general.

**(c) Recounts (from the frozen records, never trusted as prose figures):**
the 13 tier-2 D-admissions (results.json pair-87 tiers), the canon-unmeeting
premise (canon(rep,t) ≠ canon(vs,t) re-derived with the copied canon
machinery at t ∈ {C, 4, 2}), the residue context numbers (83/91, 8/9).

### L2 — THE U-FAMILY (conditional; runs ONLY if L1 finds the diff fully
f-invisible at a declared box)

If ALL differing entries are match-f-invisible on a declared box: apply the
U-MATCH (rewrite the masked unit(s) to the other side's corresponding
parameters exactly), verify f-preservation two-engine (E1 grid + E2
machinery + E3 arrangement-vertex standard) per step, then the canon meet
test at the declared tiers (Atlas-C/4/2). **L2 is skipped — and recorded as
skipped, never silently — if any differing entry is match-f-visible at every
declared box** (the U-MATCH's necessary first step does not exist).

### L3 — THE (D)-GAP RECLASSIFICATION (the cancellation certificate)

If SOME difference is f-visible: construct the cancellation certificate —
the exact cross-reader sum-cancellation structure, machine-verified:
per-reader (per-slot) deltas **Δ_j := outw_vs[j]·g_j^vs − outw_rep[j]·g_j^rep**
computed exactly (each Δ_j is affine per cell of the combined arrangement
kink_lines(rep) ∪ kink_lines(vs); decided at in-box vertices), with:

1. each Δ_j ≢ 0 on B₂ (non-vacuous: a cancellation of live deltas, not of
   zeros) — with exact witness vertices;
2. Δ_0 + Δ_1 = f_vs − f_rep ≡ 0 on B₂ (E3-exact, cross-checked against the
   frozen record's E3_equal/27-vertex ground truth);
3. the structural decomposition (globally-dead live readers on either side,
   which slot carries the f-content on each side) — exact;
4. the certificate's BOX SCOPE: the equality-box scan — f_rep = f_vs decided
   exactly on [−M,M]² for M ∈ {2, 3, 7/2, 4, 9/2, 6}, locating the exact
   boundary (both certified boxes vs the equality box — the pair's
   f-equality is box-relative; recorded as a first-hand datum).

The non-connection is then an ADMISSION-GAP artifact and pair 87 becomes
the (D)-gap's named informative witness (context: λ123's 265-counterexample
census; the λ128 stream's 24 outside-detector instances at n=247 — f-equal
with all live readers unabsorbable, f NOT box-constant — the cancellation
phenomenon is broader than the declared detectors).

## 3. THE THREE FROZEN BARS (pre-committed; read exactly as frozen)

- **BAR-87-U**: the diff is fully f-invisible AND the U-MATCH chain meets
  the other side's canon state at a declared tier (two-engine-verified,
  0 disagreements) — the informative frontier closes (83 → 84).
- **BAR-87-DGAP**: the diff contains f-visible canceling structure with a
  machine-verified cancellation certificate — pair 87 reclassified as the
  (D)-gap's informative witness (residue: 7 constancy + 1 admission-gap;
  the normal-form theorem candidate gains its named boundary case).
- **BAR-87-OPAQUE**: neither — a genuine third structure (the anatomy must
  then name the exact residual obstruction type; reported, never
  bar-shopped).

**NO SILENT THIRD OUTCOME is permitted: the probe is decisive either way.**

## 4. FALSIFIERS (frozen)

- **F1**: any U-MATCH step failing f-preservation after L1 declared it
  invisible (the visibility machinery is WRONG — KILL).
- **F2**: the frozen-params cross-check failing (substrate break, run
  killed): BOTH parameter sets byte-matched against the λ105 census records
  (`census-records.jsonl`, net ids 223 and 1705: params + par_key + the
  census block's certified_M) AND against the λ128 `results.json` pair-87
  record (M_rep/M_vs; fk_rep/fk_vs via the region machinery; the pair
  record's E3_equal ground truth re-verified with this probe's own engines)
  — any mismatch kills the run BEFORE any anatomy.
- **F3**: E1/E2 disagreement (abort).

## 5. COST (frozen)

≤ 5 CPU-min, all frozen data + seconds-scale exact analysis; minutes-scale
only, nice 19; this lane and λ94 (exp-042 second hand, in flight elsewhere)
are the two minutes-scale lanes under the CPU cap; the exp-039 sweep re-run
is HEAVY SERIAL and is not touched (coexistence within policy).

## 6. NEAREST-WORKS CREDITS (carried from the λ133 pre-scan; BINDING in any
novelty-bearing prose; trap risk LOW — no fresh-adjacent-work read gate for
this candidate)

- **Phuong et al., ICLR 2020** (functional vs parametric equivalence):
  permutation+scaling the only families for non-increasing widths — the
  atlas's families go beyond at [2,2,2,1] where that width condition fails,
  which is exactly why the atlas is nontrivial; the U-family extends the
  boundary.
- **Grigsby–Hanin–Rolnick 2023** (hidden symmetries; parameter-space
  quotient structure): the symmetry-group viewpoint; no constructive move
  inventories, no canon-meet censuses.
- **arXiv:2611.07233** (within-orbit representative selection — engaged
  first-hand by λ125's δ-facts layer): pair 87's question is constructive
  CONNECTIVITY, a different object.
- The measurement is the novelty carrier (census-level scoped-novel; no
  external novelty claim needed or made).

## 7. DISCIPLINE (binding)

Exact Fractions everywhere; read-only EXCEPT `audits/lambda136-pair87-anatomy/`
(created here); targeted git add only (never `git add -A`); commit
incrementally (prefix "λ136 pair87:"), push every commit (rejected push ⟹
fetch, re-verify, push again). End with the concise results layer + the bars
read exactly as frozen + the honest verdict. Exit ONLY after committing the
final report; if budget runs out, commit the partial state honestly with a
"PARTIAL" marker — never exit silently.

---

## 8. STATUS: PENDING — the skeleton is committed BEFORE any substantive
work (write-first mandate); the results layer will be appended as dated
layers, the frozen sections above untouched.

---

## 9. RESULTS LAYER — 2026-11-21 (night): the anatomy is COMPLETE and
DECISIVE — **BAR-87-DGAP FIRES** (the machine-verified cancellation
certificate); BAR-87-U does NOT fire (the diff is NOT fully f-invisible and
NO unit is strongly masked on either side); NO silent third outcome. The
frozen sections above are untouched (§8's PENDING marker is discharged by
this layer, dated).

Probe: `probe_pair87.py` (this directory; machinery copied verbatim with
provenance per §1 discipline; `run_fd27.py` loaded read-only for engine E2 /
fk / certified_M only — never a decision-maker). Record:
`results-l136.json`. Runtime 1.5 s (≪ 5 CPU-min cap; nice 19). All
decisions exact (Fractions); the two falsifier-relevant engines agreed
everywhere (0 E1/E2 disagreements — F3 clean).

### 9.1 F2 (substrate cross-check): PASSED, zero mismatches

- **Inline LCG replication = census records, byte-exact**, both nets (seed
  20261120, nets sequential, built once: positions 223 and 1705 byte-equal
  to `census-records.jsonl` params — the stream replication mandated in
  §1).
- **par_key recomputed = census par_key**, both nets.
- **λ128 results.json pair-87 record**: rep/vs = frozen-sub 223/1705 ✓
  (the binding corrected identity); **M_rep = 6, M_vs = 9/2** — equal to the
  census records' `certified_M` AND to this probe's own re-derivation
  (`tropics.certified_box`); **fk_rep/fk_vs region hashes reproduced
  exactly** (`reps.build` → region → sha); E3_equal true with **21
  arrangement vertices reproduced** by this probe's own engines (E1 grids
  17/33 + E2 machinery grid + E3 exact: 0/0/0 mismatches); f_box_constant
  false reproduced; fk_differs reproduced; build_ok (true,true);
  route_check_fails (0,0) read from the record.
- F2 mismatches: **∅**. The anatomy proceeded on the certified substrate.

### 9.2 The recounts (never trusted as prose figures)

- **The "13 D-family candidates admitted at tier 2" figure: CONFIRMED
  first-hand** — pair-87 `tiers.2.d_bridge`: 129 candidates / 33 admitted
  moves / **13 D-admitted** / 20 R-admitted / 96 D-rejected, caps not hit;
  at tiers C and 4: **0** D-admitted (65 candidates each). Pair-87
  `tiers.2.m_bridge`: 202 candidates / 200 admission checks (**capped**),
  56 admitted / 20 M-admitted / 66 M-dead. (The orchestrator's minor note
  is discharged.)
- Residue context reproduced from the λ128 summary: R+D+M
  **connected@2 = 83/91**, UNCONNECTED@C = 8, m_residue =
  {17, 20, 21, 32, 48, 63, 70, **87**} — pair 87 the sole informative
  remainder.
- **Canon re-derived with this probe's own copied canon machinery**:
  canon(rep,t) ≠ canon(vs,t) at ALL three declared tiers (matches the
  record's canon_equal false/false/false); the canon-2 L1 row3s match the
  record's active_rows exactly (rep: [(−1,−1/2,0), (1,0,−1)]; vs:
  [(−1,−1/2,1/2), (0,0,1)]).
- Auxiliary: the λ128 record's first tier-2 admitted D-KILL candidate
  (D(unit 1 → (0,1), b′=−3) on rep) re-verified f-preserving at B₂ with
  this probe's own two engines (0/0/0 + E3) — the λ128 admission
  semantics reproduce first-hand.

### 9.3 L1(a) — the per-entry anatomy (the frozen-parameter diff)

Nine differing raw entries (machine-confirmed): b1[0] (0 vs 1), W1[1][0]
(2 vs 0), b1[1] (−2 vs 2), W2[0][0] (1 vs 0), W2[1][0] (0 vs 2), W2[1][1]
(−2 vs −1), b2[1] (−1 vs −2), outw[0] (2 vs 1), outw[1] (0 vs 1).
Classified by exact match-visibility (§2.L1(a)) at B₂ = [−2,2]²:

| entry (rep → vs) | B₂ | witness (f_before → f_after) | B₄ | B_rep=[−6,6]² |
|---|---|---|---|---|
| **UNIT1-GROUP** ((2,0),−2 → (0,0),2) | **VISIBLE** | (−2,1): 4 → 0 | VISIBLE | VISIBLE |
| b1[0] | **VISIBLE** | (1/2,−2): 0 → 2 | VISIBLE | VISIBLE |
| b1[1] | **VISIBLE** | (−1/4,−2): 3 → 0 | VISIBLE | VISIBLE |
| W2[0][0] | **VISIBLE** | (−2,−2): 10 → 0 | VISIBLE | VISIBLE |
| outw[0] | **VISIBLE** | (−2,−2): 10 → 5 | VISIBLE | VISIBLE |
| W1[1][0] | invisible | (two-engine 0/0/0+E3) | VISIBLE | VISIBLE |
| W2[1][0], W2[1][1], b2[1], outw[1] | invisible | (two-engine each) | invisible | invisible |

Every invisible classification is two-engine-confirmed (E1 grids 17+33, E2
machinery, E3 exact — 0 mismatches, 0 engine disagreements, E3 equal at
all four boxes); every visible classification carries an exact rational
witness vertex. The vs→rep direction: all nine entries + the group are
VISIBLE at B₂ **except outw[0]** (vs's reader 0 is outw-live but globally
dead — §9.5). Full per-box tables in `results-l136.json`.

**The decisive L1 facts:** (i) the diff is NOT fully f-invisible at ANY
declared box; (ii) the U-MATCH target itself — rewriting the λ128 record's
"masked" unit 1 (rep) to the vs side's ((0,0),2) — is **f-VISIBLE at B₂**
(witness (−2,1): f 4 → 0): the U-family's canonical meet-move does not
exist for pair 87; (iii) the rep side's f-invisible block (W2[1][0],
W2[1][1], b2[1], outw[1]) is exactly the λ109 non-live-reader freedom
stratum (A11/A8/A9 semantics: reader 1 has outw[1] = 0 — never a U-family
datum), and W1[1][0]'s invisibility is a per-entry accident of the group
(the group as a whole is visible).

### 9.4 L1(b) — the U-family strong-mask criterion: NO unit is masked (the
record's tag corrected, exactly)

**The R-mask lemma (proved; machine-implemented; the skeleton's §2.L1(b)
proof obligation discharged).** For unit i, outw-live reader j, box
B = [−Mt,Mt]², write c_j := W2[j][i] and R_j(x) := W2[j][1−i]·σ(z_{1−i}(x))
+ b2[j], so g_j = σ(c_j·σ(z_i) + R_j). Then **g_j|_B is independent of
(W1[i], b1[i]) ⟺ [c_j = 0] ∨ [c_j < 0 ∧ R_j ≤ 0 on B]**.
*Proof.* (⇐) c_j = 0: g_j = σ(R_j), no z_i dependence. c_j < 0 ∧ R_j ≤ 0 on
B: σ(z_i) ≥ 0 for every parameter choice, so u_j = c_jσ(z_i) + R_j ≤ 0 on
B, so g_j ≡ 0 on B — constant, hence independent. (⇒) If c_j > 0: take the
constant hinges (W1[i], b1[i]) = ((0,0), T), T ∈ ℚ, T > 0: σ(z_i) ≡ T; for
T, T′ > −min_B R_j / c_j (R_j is continuous on the compact box) both
u_j = c_jT + R_j and u_j = c_jT′ + R_j are positive on B, so g_j^T =
c_jT + R_j ≠ c_jT′ + R_j pointwise — two rewrites disagree, dependent. If
c_j < 0 and R_j(x₀) > 0 somewhere on B: σ(R_j(x₀)) = R_j(x₀) > 0, while
the constant hinge with T > R_j(x₀)/(−c_j) gives u_j(x₀) = c_jT + R_j(x₀)
< 0, so g_j^T(x₀) = 0 ≠ R_j(x₀) — dependent. ∎ R_j ≤ 0 on B is decided
exactly at the vertices of {z_{1−i} = 0} ∩ B (R_j is PL with kinks only on
that wall; its box max is attained there — the `l2_vertex_set` machinery
pattern; for a (0,0) other row R_j is constant). Self-tests: c_j = 0 →
independent ✓; c_j > 0 → dependent ✓.

**Findings at B₂ (all four (side, unit) pairs, all declared boxes):**

- rep unit 1 (the record's "masked" offending unit, row3 (1,0,−1) at
  canon-2): reader 0 (outw 2, the sole live reader) has c_0 = W2[0][1] =
  −1 < 0 with **R_0 = h_0 − 1, box max 5 > 0** at (−2,−2) →
  **reader-DEPENDENT: NOT strongly masked**. The λ128 record's tag is
  **reproduced first-hand in its own semantics** (Vis(0) = ∅ and
  KVis_old(0) = ∅ at B₂ — `vis_nonempty`/the KVis wall-segment test,
  verbatim machinery) — but the U-family's criterion (g_j independence)
  is strictly stronger and FAILS. The record's "moves admissible in
  principle" is thereby CORRECTED: only those rewrites whose (a′, b′) keep
  h_1 = 0 on the reader-live region (the 13 admitted candidates) are
  f-preserving at B₂; the U-MATCH target ((0,0),2) is not among them
  (§9.3(ii)).
- rep unit 0: c_0 = 1 > 0 → always reader-dependent (and Vis(0) ≠ ∅ — the
  direction-bearing unit 0 is the visible one).
- vs unit 1: reader 1 (the content carrier) has c_1 = −1 < 0 with
  R_1 = 2h_0 − 2, box max 12 > 0 → dependent; (vs reader 0 IS independent
  of unit 1 — c_0 = W2[0][1] = −1 < 0 with R_0 = W2[0][0]·h_0 + b2[0] =
  −1 ≤ 0 on B₂, the lemma's second branch — but reader 0 is globally
  dead, §9.5, so this buys nothing).
- vs unit 0: reader 1 has c_1 = 2 > 0 → dependent.
- **No strongly-masked unit exists on EITHER side at ANY declared box**
  (strong_masked = false for all 16 (side, box, unit) records) — the
  U-family's premise (an active-but-unread unit) does not hold for pair 87.
  This is the anatomy's first-class correction: the λ128 residue taxonomy's
  "MASKED" label is Vis-semantics (current-state active-side invisibility),
  not rewrite-invisibility.

### 9.5 L3 — the cancellation certificate (machine-verified at the ground
box B₂)

**Structure (exact, machine-certified).** Both sides carry an outw-LIVE
but GLOBALLY DEAD reader: rep reader 1 (W2[1] = (0,−2), b2[1] = −1 ⟹
u_1 ≤ −1 < 0 everywhere) and vs reader 0 (W2[0] = (0,−1), b2[0] = −1 ⟹
u_0 ≤ −1 < 0 everywhere). The f-content therefore sits in **complementary
slots**: f_rep = 2·g_0^rep (slot 0), f_vs = 1·g_1^vs (slot 1).

**The per-slot deltas (each affine per cell of the combined arrangement;
decided at the 21 in-box arrangement vertices of kink_lines(rep) ∪
kink_lines(vs)):**

- Δ_0 := outw_vs[0]·g_0^vs − outw_rep[0]·g_0^rep = **−2·g_0^rep ≢ 0 on B₂**
  (witness (−2,−2): Δ_0 = −10; non-constant since f is not box-constant);
- Δ_1 := outw_vs[1]·g_1^vs − outw_rep[1]·g_1^rep = **g_1^vs ≢ 0 on B₂**
  (witness (−2,−2): Δ_1 = +10);
- **Δ_0 + Δ_1 ≡ 0 on B₂** — EXACT, all 21 vertices (and independently =
  the pair's E3 f-equality, re-verified two-engine).

This is the exact **cross-reader sum-cancellation**: the two sides' slot
contributions are non-zero, non-constant, and pointwise equal-and-opposite
on the box (2·g_0^rep = g_1^vs there) — the f-compatibility between the
sides exists ONLY in the sum, never per slot. Per-reader (decoupled)
admission criteria — the D/R/M families' per-live-reader g_j equality with
outw frozen — cannot even express this transfer; the pair's non-connection
within the λ128 frozen bridge scope at the declared tier 2 (129 D-bridge
candidates, 33 admitted, no meet; 202 M-bridge candidates, capped at 200
admission checks, 56 admitted, no meet) is an **ADMISSION-GAP artifact**:
the same phenomenon as λ123's 265 (D)-counterexamples and the λ128
stream's 24 outside-detector instances at n=247 (f-equal, all live readers
unabsorbable, f NOT box-constant) — here at census level, at the frontier,
with pair 87 its NAMED informative witness.

**The equality-box datum (first-hand, sharpens the residue record).** The
pair is f-equal exactly on [−M,M]² for **M ≤ 3** (machine: equal at M = 2
and M = 3; NOT equal at M = 13/4, 7/2, 4, 9/2, 6; analytic: the divergence
region {x > 1, y < −2x−1} meets the box iff M > 3 — open, monotone in M).
**Both certified boxes (6, 9/2) and tier 4 EXCEED the equality box**: at
tiers C and 4 the two sides are not f-pairs at all, so NO f-preserving
chain of ANY length could ever meet there — the non-connections at those
tiers are structural, not admission gaps. The (D)-gap reading therefore
lives at tier 2 (and boxes ≤ 3), precisely where the λ78 ground truth and
the λ128 masked tag live.

### 9.6 THE FROZEN BARS, READ EXACTLY AS FROZEN

- **BAR-87-U: DOES NOT FIRE.** Its precondition "the diff is fully
  f-invisible" FAILS at every declared box (§9.3: five f-visible rep-side
  entries + the f-visible UNIT1-GROUP rewrite at B₂; at the certified boxes
  even W1[1][0] turns visible), and the U-family's premise fails outright
  (§9.4: no strongly-masked unit on either side). The informative frontier
  does NOT close 83 → 84 via the U-family; L2 was SKIPPED and recorded as
  skipped (never silent). F1 is VACUOUS — no U-MATCH step was applied
  after an invisibility declaration (the L1 classification declared the
  unit-1 group VISIBLE before any L2 step could exist).
- **BAR-87-DGAP: FIRES.** The diff contains f-visible canceling structure
  with a machine-verified cancellation certificate (§9.5): per-reader slot
  deltas computed exactly, each non-zero (non-constant) on the box,
  summing to zero exactly at all 21 arrangement vertices; the structure
  named (complementary globally-dead live slots; content in slot 0 on rep,
  slot 1 on vs; equality box exactly [−3,3]²). **Pair 87 is RECLASSIFIED as
  the (D)-gap's named informative witness.** The residue reads: **7
  constancy (17, 20, 21, 32, 48, 63, 70) + 1 admission-gap (87)** — the
  normal-form theorem candidate gains its named boundary case.
- **BAR-87-OPAQUE: does NOT apply.** The certificate verifies — the visible
  difference IS canceling; the pair's box-relative f-equality
  (M* = 3 < min(6, 9/2)) is recorded as a first-hand datum INSIDE the DGAP
  reading (it upgrades the tier-C/tier-4 non-connections from
  admission-gap-unknown to structurally necessary), not as a third
  obstruction type.
- **NO SILENT THIRD OUTCOME: the probe is decisive** — BAR-87-DGAP.

### 9.7 The honest verdict + scope notes (never bar-shopped)

1. **The measurement (census-level scoped-novel; the novelty carrier — no
   external novelty claim needed or made; nearest works credited per §6:
   Phuong et al. ICLR 2020 for the functional-vs-parametric boundary the
   U-family extends; Grigsby–Hanin–Rolnick 2023 for the symmetry-group
   viewpoint without constructive move inventories; arXiv:2611.07233 for
   the within-orbit representative-selection object distinct from
   constructive connectivity):** pair 87's sole-informative-remainder
   status is RESOLVED BY RECLASSIFICATION. The two-layer question "what
   reaches a unit no live reader sees?" has the exact answer: **nothing
   needs to reach it — but no unit of pair 87 is unread in the U-family's
   sense in the first place** (the λ128 record's Vis-based "masked" tag is
   current-state active-side invisibility, strictly weaker; the R-mask
   lemma decides the strong criterion and it fails on both sides). The
   pair's obstruction is not unreadness at all: it is the (D)-gap —
   complementary-slot cancellation that decoupled admission cannot cross.
2. **What this probe does NOT claim:** it does not extend the frozen
   bridge scope (λ128's caps stand: at tier 2 the M-bridge hit its 200
   admission-check cap over 202 candidates). Whether some UNcapped decoupled
   chain could realize the slot transfer at tier 2 remains beyond BOTH the
   λ128 frozen scope and this probe's frozen bars — recorded as the honest
   open edge of the reclassification, not silenced. What IS decided: at
   tiers 4/C no chain can exist (f-equality itself fails beyond M = 3),
   and at tier 2 the non-connection within the frozen scope is certified
   as the (D)-gap's structure.
3. **The λ128 residue record is thereby sharpened, not contradicted:**
   every λ128 verdict reproduces first-hand (the masked tag in its own
   Vis semantics, the 13 D-admissions incl. one re-verified two-engine,
   canon-unmeeting at all tiers, the residue itself); the reclassification
   layer adds the per-entry anatomy, the R-mask correction, the
   certificate, and the equality-box datum on top.
4. Falsifier status: **F1 vacuous** (no U-MATCH step taken); **F2 clean**
   (zero mismatches); **F3 clean** (0 E1/E2 disagreements everywhere).
   Cost: 1.5 s wall, seconds-scale — far inside the ≤ 5 CPU-min budget,
   nice 19, coexisting with the in-flight lanes within policy (the
   exp-039 sweep untouched).

**The wave-7 register's C-3 negative-results bar is cleared:** λ128's
BAR-RESIDUE-3 left "87 canon-unmeeting (masked)" standing; this probe
resolves the residue one way — the reclassification — so the open question
cannot stand. The informative frontier now reads: 83 connected@2 + 7
constancy-stratum degenerates (never witnesses) + **1 admission-gap witness
(pair 87, named, machine-certified)** — the constructive-completeness
program's residue is now entirely structural-named, with the (D)-gap's
first frontier-level witness in hand.

---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (late night): ACCEPT — every load-bearing claim re-verified first-hand from the census records' frozen params (the substrate anchor); the equality-box datum CONFIRMED against the analytic divergence region — with the orchestrator's own probe lesson recorded; BAR-87-DGAP STANDS: pair 87 is the (D)-gap's named informative witness and the frontier's informative question CLOSES

The first-hand battery (the orchestrator's own exact computations;
the pair's params anchored directly on the λ105 census records —
net 223 / net 1705 — byte-identical substrate):

1. **The equality box, CONFIRMED — exactly [−3,3]²**: equality on
   [−3,3]² at step 1/8 (0/2401 mismatches) ✓; at the sliver point
   (17/16, −16/5) — inside the M = 13/4 box and inside the
   analytic divergence region {x > 1, y < −2x−1} —
   **f_rep = 0 ≠ 3/20 = f_vs: the "NOT equal at 13/4" claim is
   TRUE and the region's iff-M > 3 box-contact analysis is
   correct** ✓. THE ORCHESTRATOR'S OWN PROBE LESSON (recorded):
   its first-pass instruments — corner probes and a 1/4 grid —
   BOTH missed the divergence sliver (corners equal out to ±6;
   the grid's first mismatch at max-coord 15/4): box-equality
   claims must be probed against the analytic divergence region,
   never by corners or fixed grids alone. The lane's
   region-aware probe is the right instrument and was right.
2. **The cancellation witness verified**: f_rep(−2,−2) = f_vs(−2,−2)
   = 10 with the slot decomposition Δ₀ = −2·g₀^rep(−2,−2) = −10,
   Δ₁ = g₁^vs(−2,−2) = +10, Δ₀ + Δ₁ = 0 ✓ — the f-content sits in
   complementary reader slots exactly as certified.
3. **The U-MATCH visibility witness verified exactly**: rep's
   unit 1 rewritten to ((0,0), 2): f(−2,1) = 4 → 0 ✓ — the
   "masked" unit's rewrite is f-VISIBLE and the U-family's
   strong premise genuinely fails on this pair.
4. **The structural conclusion verified**: the divergence region
   meets [−M,M]² iff M > 3; the certified boxes (6, 9/2) and tier
   4 (±4) all exceed the equality box → **no f-preserving chain
   on those scopes can ever meet: the tier-C/4 non-connections
   are STRUCTURAL** ✓; the (D)-gap reading lives at tier 2 (the
   declared ±2 scope), where the λ128 record's 129/33
   candidates/admitted moves (recounted ✓ against the frozen
   record) found no meet — the decoupled per-reader admission
   criteria cannot express the slot-transfer cancellation.
5. **The "13" tier-2 D-KILL breakdown**: 129/33 verified; the 13
   itself not re-derived by the orchestrator from the visible
   record fields (the levels block sums differently) —
   NOT load-bearing for the verdict (which rests on items 1–4).

**Registrable outputs**: (i) **BAR-87-DGAP FIRES — pair 87 is
the (D)-gap's NAMED informative witness**: the sole informative
unconnected pair's non-connection (at the declared tier-2 scope)
is an ADMISSION-GAP artifact with a machine-verified cancellation
certificate — the same phenomenon as λ123's 265 (D)-counterexamples
and the λ128 stream's 24 outside-detector instances, now named at
the census frontier; (ii) the constructive-completeness residue
reads its FINAL form: **83 connected@2 + 7 constancy degenerates
+ 1 named admission-gap witness (87)** — every informative pair
accounted for; (iii) the equality-box datum (exactly [−3,3]²; the
pair is only ±3-equal, so the tier-4/C scopes are structurally
inapplicable) — registered on H021; (iv) the probe-methodology
lesson (region-aware probing for box-equality).

λ136 is COMPLETE. The lane's discipline is exemplary: the
corrected identity pins honored throughout, the 13-D-KILL figure
recounted rather than trusted, L2 skipped-and-recorded when its
premise failed, the honest three-bar structure with no silent
outcome.

---

## ORCHESTRATOR DATED INCIDENT LAYER (2026-11-22, ~09:55 CET) — the
## import-truncation landmine; worktree record RESTORED byte-exact;
## the standing-check protocol CORRECTED (orchestrator self-catch)

**THE INCIDENT.** During the ~09:40 orchestrator audit window, the
standing λ136 byte-identity check imported `probe_pair87.py` **bare**
(no caller-side wrapper). `git status` immediately after showed
`results-l136.json` MODIFIED — a `git diff` proved the worktree copy
had been TRUNCATED to the F2-stage partial record (meta + F2 content
only; 1,911 of 1,969 lines gone — exactly the `RES` state at the F2
checkpoint). The file was restored immediately via
`git checkout -- audits/lambda136-pair87-anatomy/results-l136.json`
and verified after restoration: valid JSON, all nine top-level keys
(F2, L1, L1b, L2, L3, aux_DKILL_recheck, canon, meta, recounts,
rmask_lemma_selftests), 1,988 lines, worktree byte-identical to the
committed record (9900e11's file, blob 3d68474). **No committed
record was ever lost; the adjudicated λ136 record is intact.**

**THE MECHANISM (first-hand, read from the probe source this date).**
`probe_pair87.py` has NO import guard. Its module top-level runs the
full pre-F2 pipeline and the F2 substrate cross-check, and `dump()`
(l.58–62) writes `RES` to `results-l136.json` ATOMICALLY at the F2
checkpoint. On a bare `import probe_pair87` the module therefore
REWRITES the adjudicated results file with the partial F2-stage
record before returning (execution then stops — the L1–L3 stages do
not run at import time). Every bare import of this probe truncates
the worktree copy of the machine record. The git record is the only
authoritative restore point.

**THE CONVENTION, NOW BINDING IN WRITING (the dated amendment's
caller-side protocol, violated by the orchestrator's own check —
orchestrator self-catch, recorded):** the amendment made the probe
importable ONLY under a caller-side wrapper: (1) verify the probe's
sha256 pin at load; (2) SNAPSHOT `results-l136.json` before the
import; (3) RESTORE it immediately after. The ~09:40 standing check
skipped all three (bare import from the lane directory). The
protocol is hereby corrected as a STANDING RULE: **no import of
`probe_pair87.py` — by any lane or by the orchestrator — may occur
without the wrapper; the standing λ136 check itself must perform
pin-verify → snapshot → import → restore → byte-compare, and must
report the wrapper's five steps in its output.** The probe file is
NOT modified (it is a sha-pinned frozen adjudicated instrument;
modifying it would break every recorded pin).

**WARNING TO IN-FLIGHT/QUEUED LANES (λ157 carries this dependency
per the wave-9 register §C-4 item 5):** any lane that has imported
`probe_pair87.py` bare must (a) restore `results-l136.json` from git
if its worktree copy is truncated, (b) record the import and the
restoration in its report, and (c) use the wrapper for any further
import. The truncation window observed at ~09:50 CET this date may
have originated from the orchestrator's own bare import (the F2
dump fires on every import); attribution to any other importer is
not claimed and not needed — the defect is the probe's import-time
side effect, the violation was the bare import, and the cure is the
wrapper.
