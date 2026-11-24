# exp-023 — The coincidence-law transfer sample (the min(v_k) reading of the wall inventory)

Status: **COMPLETE (run-3, ALL PASS 122/122) — 2026-11-19.**
The registration was FROZEN (v2, commit 7651d2e) after the
second-hand check of every §3 hand-derivation (the freeze note
below). The instrument (§4) was written to spec, executed as
run-1 (108/128 — all 20 FAILs instrument defects, diagnosed,
preserved), run-2 (an authoring crash, preserved), and run-3
(the v3 dated amendments; **ALL PASS 122/122**, results/
exp023-run3.txt). **THE TRANSFER IS CONFIRMED at the registered
loci**: E23-P1..P6 all CONFIRMED, completeness 50/50 (exactly
one dictionary type per wall), soundness 17/17 (the fresh v_k
engine PREDICTS every registered wall set exactly). See
analysis.md (X-1..X-10 + the honest records, incl. the U3
(1,0) negative — the global carrier dead at ν₁>0 at U3).

## §1 Motivation (the parked thread, renewed by evidence)

exp-022 (COMPLETE, F-1..F-7) established the wall inventory for
generic level-1 units at d=2 and left a candidate taxonomy of
wall types — **feasibility walls** (masked-form box-max/min = 0
at feasible masks), **live-set walls** (cone births/deaths at the
dupe), **terminal-coincidence walls** (algebraic loci) — with
three conjecture-grade targets, chiefly (ii): the coincidence-wall
law beyond the registered reader structure.

The M007 walk series (probes 26–50, the (λ44)–(λ49) chain) built,
independently, the machinery of **binding values**: the MP4 pass-1
tent law (feasible(v) ⟺ v ≤ v_k ∀k; ba_m = min(v_k) — the
general law, addendum 40) and the (λ48) **binding fan** (the
parameter space splits into cones, one binding row per cone; the
cones meet along SWITCH RAYS where the walls COINCIDE —
proportional rows; the registry's distinct 1-parameter families
reappear as distinguished rays of multi-parameter families).

**TRANSFER CANDIDATE (the STATE item, sampled + refined
2026-11-19):** exp-022's coincidence-wall law should be attackable
as "the equality locus v_k = v_j of the binding-value function" —
with the binding-census/switch-ray machinery as the mechanism
language. This exp is the bounded sample of that candidate against
exp-022's REGISTERED sweeps (no new sweeps; registered loci only).

## §2 The dictionary (walk machinery → exp-022 wall inventory)

| walk machinery (M007 §6) | exp-022 object |
|---|---|
| the rows R_k | the FD TERMINAL forms (per live parent: e.g. p11(1,1,1)'s (ν₂−ν₁+1)x₂; p01's (ν₂+1)x₂, (1−ν₁)x₂, (ν₂−ν₁+1)x₂) |
| binding value v_k | the terminal form's affine class on the live parent region (coefficients + region — the "value structure" whose equality is the coincidence) |
| feasibility wall (region birth/death: s = 0) | the strength/corner walls: masked-form box-max/min = 0 at a FEASIBLE mask (F-1; incl. the E24 vertex-feasibility gate) |
| vacuous row / zero-form (the row drops; both branches light) | the zero-form blooms (νᵢ = 0; the zero-terminal group) |
| switch ray (v_k = v_j tie; proportional rows) | the terminal-coincidence walls (F-5: ν₂=ν₁ dupe; terminal MERGES into the zero group) |
| dead row (parent-mask dead) | parent-dead shadowing (the −6 corner invisible at ν=3/2) |
| cone-bound live-set change | live-set walls (p11's 3→2 at the dupe) |

Key distinction the dictionary forces: a terminal-coincidence
wall is EITHER (a) a **v_k = v_j tie** of two live terminals
(the forms become proportional/equal — the true switch ray), OR
(b) a **v_k = 0 zero-merge** (a live terminal degenerates to the
zero form and joins the zero group — the vacuous-row analog), OR
(c) a **live-set birth/death** (a row enters/leaves the live
cone). The three walk mechanisms, read at exp-022's loci.

## §3 Pre-registered predictions (falsifiable; each with its falsifier)

Registered ground truth (exp-022 F-5, machine-verified): U4 walls
at δ₁=0 in the (ν₁,ν₂) plane = blooms νᵢ=0; **ν₂=ν₁−1 globally**;
dupe ν₂=ν₁ in (+,+); ν₂=−1 in (+,−); sweep ν₁=1 → {−1,0,1};
sweep ν₁=−1 → {−2,0}. U3: dupe-line {0}; ν₁+ν₂=1 line {0,1,2}.

- **E23-P1 (the global wall is a zero-merge, not a tie).** The
  global wall ν₂=ν₁−1 is the locus where p11(1,1,1)'s terminal
  form (ν₂−ν₁+1)x₂ ≡ 0 — a v_k = 0 zero-merge into the 10-path
  zero group. FALSIFIER: at ν₂=ν₁−1+ε the terminal is live
  non-degenerate on both sides with a live tie partner (then it
  would be a switch ray instead — the classification would be
  wrong).
- **E23-P2 (the dupe wall is the true switch ray).** The dupe
  wall ν₂=ν₁ (in (+,+)) is a genuine v_k = v_j tie: z₁ ∥ z₂
  become EQUAL forms (proportional-row coincidence — MP3's
  2t₁=3t₂ class), with the live-set 3→2 + the terminal merge both
  machine-derivable from the tie. FALSIFIER: at ν₂=ν₁ the forms
  are NOT equal (or the merge is not derivable from the equality).
- **E23-P3 (the p01 wall is a zero-merge).** ν₂=−1 in (+,−): the
  p01 terminal (ν₂+1)x₂ ≡ 0 — zero-merge. FALSIFIER: as P1.
- **E23-P4 (cone-gating explains inertness).** The dupe wall is
  INERT in (−,−) because the tying rows are not both LIVE there
  (the (+,+) cone carries the tie; (−,−) does not) — the fan
  clause: switch rays exist only within the cone where both rows
  are live. FALSIFIER: both rows live in (−,−) at the dupe with
  no wall (the fan clause fails to predict inertness).
- **E23-P5 (feasibility walls are NOT ties).** The strength/corner
  walls (U1/U5) are region birth/death events (s = 0 crossings),
  NOT v_k = v_j loci: at δ₁=±4 no pair of live terminal forms
  ties; the class change is a feasibility flip. The E24
  vertex-feasibility gate (the corner wall only for ν>1) should
  reappear as a VERTEX-tie gate: the corner wall exists exactly
  where the constrained box-extremum of the corner form is
  attained at a VERTEX of the live parent region. EXPLORATORY
  FACE (not a hard prediction): the gate is the parameter-plane
  analog of MP4's on-grid/off-grid tent distinction.
- **E23-P6 (the spike structure = the ray picture).** Every
  terminal-coincidence wall is an ON-WALL SPIKE
  (class(w−ε)=class(w+ε)≠class(w), the E24 methodological note)
  because the tie locus is measure-zero and the FLANKING cones
  share the structural key — the walk's ray picture
  (lower-dimensional switch rays inside cone-open firing sets).
  FALSIFIER: any registered coincidence wall whose flanks differ
  (then the spike lesson is not the ray mechanism).

**Completeness + soundness (the transfer verdict):**
- COMPLETENESS: every registered wall on the registered lines
  classifies into exactly one of {(a) tie, (b) zero-merge, (c)
  live-set, (d) feasibility, (e) bloom} under the dictionary.
- SOUNDNESS: every dictionary-predicted locus ON the registered
  lines appears in the registered inventory (no ghost loci).

## §4 Bounded protocol + instrument

- Registered loci only: U4's F-5 walls + the two sweeps; U3's
  dupe-line + off-diagonal; U1's strength/corner at ν ∈ NUS; U5's
  ν-lines; U2's t=1/2. NO new sweeps.
- Instrument: exact Fractions; the terminal-form v_k computed by
  direct affine arithmetic on the live parent regions (box ∩
  quadrant cones — 2-D, vertex-enumerable exactly); the
  classification per §3; the spike check by the E24 bracket
  method at ε = 1/2²⁰.
- The exp-022 frozen machinery imported READ-ONLY for the
  registered class keys (the ground truth); the v_k engine FRESH
  (no exp-015/exp-022 code reuse for the classification logic).
- Cost bound: ≤ 10 CPU-minutes, all exact, no randomness. FAILs
  preserved verbatim.

## §5 Honest status

**COMPLETE — run-3 ALL PASS 122/122 (2026-11-19).** Expected
outcome (i) realized: the transfer CONFIRMED at the registered
loci — the coincidence-wall conjecture (ii) has the mechanism
language (tie / zero-merge / live-set + feasibility / bloom)
and the equality-locus program is machine-validated as the
attack route. No classification collision occurred at any
generic wall point; the registered intersections behaved as
line-crossings (the U4 (1,0) bloom×global double; the U4 (0,−1)
one-form/three-carrier double; the U3 (1,0) NEGATIVE — the
global carrier dead at ν₁>0 at U3, an honest finding with a
future-sweep consequence). This sample does NOT claim the
box-max wall theorem (i) or finiteness (iii); it sampled the
transfer candidate (ii) only. Full record: analysis.md.

---

**[FREEZE NOTE — v2, 2026-11-19 (the second-hand check, DONE
this day).]** Every §3/§2 citation and hand-derivation was
checked against the REGISTERED exp-022 records
(analysis.md, F-1..F-7 + the E24 dated correction), item by
item, BEFORE this freeze:

- E23-P1 ✓: F-5 verbatim — "the always-live p11(1,1,1)
  terminal (ν₂−ν₁+1)x₂ ≡ 0 merges into the zero group" at
  ν₂=ν₁−1; the cross-parent permanent merge p01(−,−) ≡
  p11(1,1,1) (F-4) explains the always-live reading — the form
  is the (−,−)-quadrant terminal of BOTH parents.
- E23-P2 ✓: F-4's live-set law at p(1,1) — both>0 → 3 paths by
  slope order; dupe → {(1,1,1),(0,0,1)} (the live-set 3→2);
  F-7 — "the designed families' dupe-kill is the equality case
  of the proportional law" (z₁ ∥ z₂, equality at ν₁=ν₂).
- E23-P3 ✓: F-3 — "the endpoint 2 is the p01≡0 coincidence
  (ν₂=−1 in (+,−))"; F-4 — p(0,1)'s (+,−)-quadrant terminal is
  (ν₂+1)x₂, which vanishes exactly at ν₂=−1.
- E23-P4 ✓: F-4 — p(1,1) live set in (−,−) is {(1,1,1)} only
  (no z₁/z₂ pair exists to tie; the (+,+) cone carries the
  tie). The inertness reading is the registered structure.
- E23-P5 ✓: F-1 (strength walls δ₁=±4 at every ν; the corner
  wall δ₁=±2(|1−ν|+|1+ν|)) + the E24 dated correction ("the
  corner wall at +2(|1−ν|+|1+ν|) exists only for ν>1 … a
  VERTEX-FEASIBILITY gate within the live parent").
- E23-P6 ✓: E24 note (i) verbatim — the coincidence walls are
  isolated on-wall SPIKES (class(w−ε)=class(w+ε)≠class(w)).
- Registered ground truth ✓: U4 sweeps (F-5: ν₁=1 → {−1,0,1};
  ν₁=−1 → {−2,0}); U3 (F-3: dupe-line {0}; ν₁+ν₂=1 → {0,1,2});
  U2 (F-2: the single t=1/2 wall); the p01 terminal forms in
  §2's dictionary ✓ (F-4's quadrant list); the zero-terminal
  group (10 paths) ✓.

No discrepancy found; no §3 text altered. The predictions
E23-P1..P6 + the completeness/soundness clauses are FROZEN as
pre-registrations. Next: the instrument per §4 (fresh v_k
engine; exp-022 machinery imported READ-ONLY for the class
keys), static count pre-registered from the written code, then
the bounded run-1.]

## §6 Addendum — E23-A1: the U3 global half-line probe (registered 2026-11-19, post-v3)

Motivation (the addendum-41 honest consequence): at U3 the
global-wall carrier is the p(0,1) (−,−)-terminal path
(0,1),(1,1,1) ALONE (p11 dead at d1 = −3), and its t₁ bit is
sign-forced by ν₁ — the carrier is live only for ν₁ < 0. The
global line ν₂ = ν₁−1 at U3 was NEVER swept by exp-022 (its
registered U3 lines are the dupe-line and ν₁+ν₂=1), so the
half-line behavior is a NEW testable consequence of the
confirmed transfer, not a re-check.

- **E23-A1 (the half-line law).** At U3 (net_nodupe(ν₁, ν₂, −3)),
  for ν₁ ∈ {−3/2, −1, −1/2, 1/2, 3/2, 2}: (a) MACHINERY face:
  the line point (ν₁, ν₁−1) is an ON-WALL SPIKE (struct_key(w)
  ≠ struct_key(w±ε), flanks equal) ⟺ ν₁ < 0; (b) FRESH face:
  the carrier (0,1),(1,1,1) is FD at all three points with
  terminal ≡ 0 at w, nonzero at both flanks, AND every
  zero-merging carrier at w shares the carrier's flank form
  (no distinct-form event) ⟺ ν₁ < 0. At ν₁ = 1 the line point
  IS the registered bloom intersection (1,0) — RECORDED, not
  re-checked. **12 checks + 1 record.**
- **FALSIFIER:** any ν₁ > 0 point with a key change at/across
  the line; any ν₁ < 0 point without the spike; or any
  degenerating form at a firing point distinct from the
  carrier's (then the gating story is wrong and the U3 global
  line needs a different mechanism).
- **Honest note (pre-freeze diagnostics):** read-only diagnostic
  probes on 2026-11-19 (the carrier census + the three-point key
  test at the six points + the ν₁ = 1 bloom presence) behaved
  exactly as the mechanism predicts, BEFORE this freeze; the
  registration freezes the checks for the record run.

**RUN (2026-11-19, `results/e23a1-run1.txt`): 12/12 PASS first try
+ the (1,0) record — E23-A1 CONFIRMED.** The pre-freeze diagnostics
disclosed above behaved identically in the registered run.
