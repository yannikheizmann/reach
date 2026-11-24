# M007 probe 50 — DESIGN DRAFT (the (λ49) unit — THE
# MULTI-ROW ≥ 3 / MIXED-SLOPE FAN: MP4 the three-row
# specimen, the general tent law, and the (λ48) refinement)

## 0. The question and the answer

The (λ48) queue item: the multi-row stratum BEYOND MP3's two
rows — three rows with MIXED t₂-slopes (R₃'s wall moves
OPPOSITE to R₂'s), THREE switch rays through θ₀ (a genuine
fan: two proportional switches and ONE identical-rows
degeneration, the type NEW vs MP3).

THE ANSWER — (a) the SINGLE-FORM root law:
s = t₁ − (1−t₁)·max(t₁, 3t₂/2, −2t₂), the per-cone forms
R₁: t₁², R₂: t₁−3t₂/2+3t₁t₂/2, R₃: t₁+2t₂−2t₁t₂, all ties
consistent through the single form (the region {x₁ ≥ w} is
never empty on the grid: w ≤ 1 < 2). (b) THE GENERAL TENT
LAW: ba_m = min(v₁, v₂, v₃), the σB∧R_k crossing values,
PROVED by LP feasibility — feasible(v) ⟺ ∀k:
wall_k + v/c_k ≤ (t₁−v)/(1−t₁) ⟺ v ≤ v_k (c₁ = c₃ = 1,
c₂ = 2) — the min-form is the TRUE general law; the (λ48)
cone-conditional forms are its ON-GRID specialization.
(c) NO far-amplitude artifact: bb_m < 1 at ALL 24 off-θ₀
cells (the r₃ cap kills MP3's (0,−1/2) artifact). (d) The
bb_m == ch_m machine-composite face at all 24. (e) The
HALF-diagonal MD2 anchor.

## 1. The specimen and the θ₀ configuration

MP4: A = (1−t₁)x₃ − t₁, B = (1−t₁)x₁ − t₁ (sa = sb = −1 —
the MD1/MD2/MP3 stratum σ structure); THREE rows:
  R₁: x₁ − t₁ ≥ 0   (wall t₁;    coeff c₁ = 1)
  R₂: 2x₁ − 3t₂ ≥ 0 (wall 3t₂/2; coeff c₂ = 2)
  R₃: x₁ + 2t₂ ≥ 0  (wall −2t₂;  coeff c₃ = 1; MIXED
                     SLOPE — the t₂-opposite wall)
Box [−2,2]³; θ₀ = (0,0) (the three rows all x₁ ≥ 0 — the
θ₀ type = MP3's plus a harmless duplicate); grid TS×TS,
TS = (−1/2,−1/4,0,1/4,1/2); hi := t₁/(1−t₁).

THREE switch rays, all through θ₀ (the fan):
  t₁ = 3t₂/2 : R₂ = 2·R₁ (proportional — MP3's switch)
  t₁ = −2t₂  : R₁ = R₃ (IDENTICAL rows — the duplicate
               degeneration type, NEW vs MP3)
  t₂ = 0     : R₂ = 2·R₃ (proportional, the t₂ = 0 ray)

## 2. The closed forms (pass-1 canon; assist-verified 437/437)

**Root.** s = t₁ − (1−t₁)·w, w = max(w₁,w₂,w₃) with walls
(t₁, 3t₂/2, −2t₂). Film census: 18 empty, 7 nonempty; empty
⟺ w > hi ⟺ s < 0. root_d: None×18; 2 at (0,0) and
(1/2,−1/2) (the degenerate w = hi cells); 3 at (1/4,0),
(1/2,−1/4), (1/2,0), (1/2,1/4), (1/2,1/2).

**Binding census (25).** R₁ pure 3: (1/4,0), (1/2,0),
(1/2,1/4). R₂ pure 9: t₂ = 1/4 × t₁ ∈ {−1/2,−1/4,0,1/4}
(4) PLUS t₂ = 1/2 × ALL five t₁ (5, INCL. (1/2,1/2):
3t₂/2 = 3/4 > 1/2). R₃ pure 9: t₂ = −1/2 × all five t₁
(5, incl. (1/2,−1/2): w = 1, R₃ pure, NOT a tie) PLUS
t₂ = −1/4 × t₁ ∈ {−1/2,−1/4,0,1/4} (4). R₂~R₃ ties (t₂ = 0,
t₁ < 0): (−1/2,0), (−1/4,0). R₁ = R₃ identical-rows tie:
(1/2,−1/4). Three-way: (0,0). NO R₁~R₂ tie cell on the grid.
3+9+9+2+1+1 = 25.

**The tent law (THE general law).** ba_m = min(v₁,v₂,v₃):
v₁ = t₁²/(2−t₁), v₂ = (2t₁−3t₂+3t₁t₂)/(3−t₁),
v₃ = (t₁+2t₂−2t₁t₂)/(2−t₁). Proof: on the bA slice (x₃ =
hi pinned; x₂ free) the entries are σB (decreasing in x₁),
the three rows (increasing, coeff c_k), and the box slacks
(≥ 1 on the grid, never binding); a value v is achievable
iff ∃x₁: σB ≥ v ∧ R_k ≥ v ∀k ∧ box — i.e. iff
max_k(w_k + v/c_k) ≤ (t₁−v)/(1−t₁) ⟺ v ≤ v_k ∀k. ∎

Per-cell ba_m (5×5, t₁-major):
  t₁=−1/2: −4/5, −1/2, −2/7, −17/28, −13/14
  t₁=−1/4: −2/3, −7/18, −2/13, −23/52, −19/26
  t₁=0:    −1/2, −1/4, 0, −1/4, −1/2
  t₁=1/4:  −2/7, −1/14, 1/28, −1/44, −5/22
  t₁=1/2:  0, 1/6, 1/6, 1/6, 1/10
ba_d: None×18; 1 at (0,0), (1/2,−1/2); 2 at the other 5.

**The (λ48) refinement (dated, this draft).** The (λ48)
cone2 form ba_m = v₂ holds on-grid; OFF-GRID the
steep-row undercut exists: at (t₁,t₂) = (2/5, 17/60) the
cell is cone2-REGION (w = 17/40 > 2/5, region-binding row
2) but the tent-min is v₁ = 1/10 < v₂ = 29/260 — the min-law
is the general law, and the ON-GRID wall agreement
(tent-min attained ON the region-binding wall, checked at
all 25 cells) is GRID-ONLY.

**bb/ch.** bb_m = min(1, kept-min(r₁,r₂,r₃)) with
r₁ = t₁²/(1−t₁) (vacuous iff t₁ = 0), r₂ = 2hi−3t₂,
r₃ = hi+2t₂; the box-floor entry caps σA at the
t-INDEPENDENT crossing (x₃* = −1, value 1).
[Dated precision note 2026-11-19, pre-registration — flagged
independently by BOTH the main agent's hand re-derivation and
the genuine second hand: the earlier parenthetical "r₂ = r₃ = 0
only at θ₀" is JOINT-only. Precisely: r₂ = 0 on the grid only
at θ₀; r₃ = 0 at θ₀ AND at (1/2,−1/2) — the degenerate w = hi
cell, where R₃'s wall (−2t₂ = 1) coincides with hi = the σA
plane, so R₃'s slice restriction is the constant 0 and is
VACUOUS-DROPPED (bb_m there = 1/2 via r₁, NOT 0). The
registered tables were correct throughout; the per-t
value-based vacuity rule handles both cells.]
bb_m < 1 at ALL 24 off-θ₀ cells — NO far-amplitude artifact
(the r₃ cap kills MP3's (0,−1/2) artifact: there
bb_m = min(1, 3/2, −1) = −1). bb_d: None×18; 2 at the 7.
ch_m = 2 at θ₀; else kept-min(r's) (the box consts
2−hi ≥ 1, hi+2 ≥ 5/3, x₂-caps 2 all exceed the kept-min);
ch_d: None×18; 1 at the 7. bb_m == ch_m at ALL 24 off-θ₀
cells — a machine-composite face (they differ only at θ₀:
1 vs 2).

## 3. The recovery anchor (the HONEST HALF-anchor)

The POSITIVE diagonal (t,t) = MD2 VERBATIM for
t ∈ {0, 1/4, 1/2} (TS positions 2,3,4; TABS["MD2"] read at
RUNTIME from the frozen probe-47 record — no transcription):
R₃ never binds for t > 0 — its wall −2t is the smallest;
r₃ = hi+2t > kept-min; and v₃ > min(v₁,v₂):
v₃ − v₂ = t(5t−11)(t−1)/(positive) > 0 for t ∈ (0,1). The
t < 0 diagonal is NOT MD2 (R₃ binds: s = 3t−2t² < 0, e.g.
−2 at t = −1/2 vs MD2's 1/4) — the anchor is the
half-diagonal, honestly.

## 4. The census and the honest scope

**Jets.** s-jet = min(0, d₁−3d₂/2, d₁+2d₂); bb-cap jet =
min(0, 2d₁−3d₂, 2d₁+2d₂). Quiet cone {d₁ ≥ max(3d₂/2, −d₂)}:
d₁ ≠ 0 fires second-order via r₁ (bb_m = t₁²/(1−t₁)-form);
d₁ = 0 inside quiet forces d₂ = 0 ⟹ EVERY nonzero direction
fires depth-1 via bB. Sample rays: cone1 (1,0), (2,1); cone2
(0,1), (1,2); cone3 (0,−1), (−1,−1); the switches (3,2)
(the R₂=2R₁ ray: {1,2} tie for s > 0, s = t₁²), (2,−1) (the
R₁=R₃ ray: {1,3} tie, s = t₁² = the R₃ form), (−2,1) (the
same line's other side: cone2, dying first-order). ch
corroborates depth-2 everywhere (ch_m < 2 off-θ₀), never
earliest.

**Conventions.** The (λ44) frozen conventions verbatim: rows
are entries-only caps NEVER domain (the box is domain AND
entries); per-t VALUE-BASED vacuity (grad 0 ∧ const 0 →
dropped); dims None when the σ-pinned set is empty while
margins stay defined-negative when slice∩box is nonempty.

**Scope.** On-grid only for the wall agreement; the min-law
is the general law; no claim beyond the stratum (the
MD1/MD2 σ-structure) and the box/grid; the off-grid remark
is part of the registered record (refining (λ48)).

## 5. The passes log

- Pass 1 (twice-hand, 2026-11-19): the scratch canon. Two
  slips caught in-pass: the R₂-pure count (8 → 9, the
  (1/2,1/2) cell) and the R₃-pure count (10 → 9, a
  miscount); the (1/2,1/4) v₂ phantom sign error fixed
  (1/4, not −1/20). The full 25-cell ba_m table re-verified
  by hand against min(v₁,v₂,v₃) row by row before any run.
- Pass 2 (the p50 assist, 2026-11-19): the INDEPENDENT
  engine (own epigraph LP, own dim, own restrict/vacuity —
  no probe-8 machinery) — 437/437 ALL PASS (run-2). Run-1
  had 40 failures: ALL from the assist's OWN A2 bug (the
  half-diagonal indexed MD2 by the loop counter instead of
  TS.index(t) — positions 2,3,4); the other 389 checks
  passed run-1 already. Honestly logged; the bug fixed and
  re-run clean.
- Pass 3 (the GENUINE second hand, 2026-11-19):
  ses_e0d3c2579ffe…, GLM-5.3#low compute-first, landed first
  try — verdict VERIFIED: its own exact engine (vertex-
  enumeration epigraph LPs, per-constraint-LP implicit-
  equality dims, value-based vacuity) confirms ALL SIX tasks
  with zero mismatches — the full 8×25 walk table, the tent
  law + wall agreement + the off-grid undercut, the bb/ch
  composites, the binding census, the half-diagonal MD2
  recovery + the honest negative claim, and the jets/quiet
  cone. ONE remark (recorded above as the dated precision
  note): r₃ is vacuous at (1/2,−1/2) in addition to the θ₀
  vacuities — the per-t rule handles it correctly.

## 6. The registration plan and the static count

The probe-50 engine: the frozen probe-49 pattern extended to
THREE rows (the FAM registry rows list of (r0, r1, r2)
const-shift triples: (1,0,0,−t₁), (2,0,0,−3t₂), (1,0,0,+2t₂);
forms/frames/None paths verbatim; TABS50 = the §2 canon
tables, FROZEN at this draft's commit; TABS["MD2"] loaded at
RUNTIME from probe-47 for the §3 anchor). Checks (the
count recomputed from the written code BEFORE the run — the
static audit): P50-A the walk table 25×8 = 200 + frames 75;
P50-B the MD2 half-diagonal 48; P50-C the law faces (the
single-form s law, the binding census, the per-cone forms,
the tent law, the wall agreement, the bb/ch composites, the
no-artifact face, the dims, the empty/defined disambiguation)
≈ 22; P50-E the ray faces ≈ 36; P50-F the off-grid undercut
3. The genuine second hand: ONE GLM-5.3#low compute-first
launch (self-contained prompt: the geometric framework, the
MP4 definition, the §2 closed forms as the claims, the
frozen probe-47 MD2 reference; recovery continuation on
death). Then REGISTRATION (the probe committed; predictions
frozen), the run (output preserved verbatim; any FAIL →
diagnose → dated (p50-k) note → re-run), and the records:
M007 addendum 40 (anchored after addendum 39's (G) queue
end), STATE finding 99, CRITIC unit 53, the cycles (λ49)
bracket, this draft's post-run note.

## 7. Post-run note

Run-1 (2026-11-19, registered probe at
3839933): 373/373 ALL PASS, count contract 373 held,
3.90 s; output preserved verbatim at
math/m007_sidefree_probe50-output.txt. No FAIL, no
re-run needed. The genuine second hand
(ses_e0d3c2579ffe…) had landed VERIFIED before the
registration; the unit closed same day. Records:
M007 addendum 40; STATE finding 99; CRITIC unit
53; the cycles bracket.
