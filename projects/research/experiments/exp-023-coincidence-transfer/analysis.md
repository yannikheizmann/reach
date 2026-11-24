# exp-023 analysis — THE COINCIDENCE-LAW TRANSFER SAMPLE (COMPLETE)

Run history (all outputs preserved verbatim in `results/`):
- **run-1** (`exp023-run1.txt`, the v2 instrument): 108/128
  PASS, 20 FAIL — after full diagnosis, ALL TWENTY were
  instrument defects, ZERO prediction refutations (D1–D5 below).
- **run-2** (`exp023-run2.txt`): crashed at the P5x aliasing
  record — a v3 authoring slip (record() arity); every check
  executed up to the crash PASSED.
- **run-3** (`exp023-run3.txt`, the v3 instrument): **ALL PASS,
  122/122**, 62.5 s wall (pure-Python exact arithmetic, run under
  CPU contention with exp-024 run-2; bound was ≤ 10 CPU-min).
  Static count 122 pre-registered from the v3 code, 122 executed.

## Findings

**X-1 (the engine equivalence; E23-0).** The FRESH v_k engine —
direct affine arithmetic for the terminal forms + exact 2-D
vertex enumeration for the regions, with NO exp-015/exp-022 code
reuse for the classification logic — reproduces the frozen
machinery's fd sets, terminal merge partitions, and zero groups
at every point of the U4 8×8, U3 8×8, and U1 17×8 grids (264
nets). The dictionary's v_k reading of the machinery is
faithful. (v3 note: the machinery zero group is located by the
state_key format — verified by probe — not by p(0,0)-path
presence, which dies with the parent at the d1=±4 boundary rows.)

**X-2 (E23-P1 CONFIRMED).** The global wall ν₂=ν₁−1 is a
ZERO-MERGE: p11(1,1,1)'s terminal (ν₂−ν₁+1)x₂ ≡ 0 at the wall,
live and non-degenerate at both flanks, at all 6 generic points.
At negative ν₁ the permanent-merge twin p01(−,−) carries the
SAME form — ONE degenerating v_k with two path instances (F-4's
registered merge structure) — and NO distinct form degenerates:
not a switch ray. The 10-path zero group absorbs it.

**X-3 (E23-P2 CONFIRMED).** The dupe ν₂=ν₁ (in (+,+)) is the
TRUE SWITCH RAY: z₁ = z₂ at the wall (equal input forms); the
p(1,1) live set is exactly {(1,1,1),(0,0,1)} at the wall; both
flanks carry 3 paths with the slope-order flip (the live mixed
path (1,0,1) ↔ (0,1,1)); the mixed path's region collapses to
dim 1 AT the wall — the live-set 3→2 is machine-derivable from
the tie.

**X-4 (E23-P3 CONFIRMED).** The p01 wall ν₂=−1 (in (+,−)) is a
zero-merge with a single carrier, clean non-degenerate flanks,
no distinct degenerating form.

**X-5 (E23-P4 CONFIRMED).** Cone-gating explains the dupe's
inertness in (−,−): v₁ is sign-semidefinite on the live parent
(min 0, attained at the cone apex), the p(1,1) live set is the
singleton {(1,1,1)} on both flanks AND at the wall, and there
is no wall (the flank classes are equal). The fan clause
holds: the switch ray exists only within the cone where both
rows are live.

**X-6 (E23-P5 CONFIRMED).** The strength/corner walls are
feasibility flips, NOT ties: at δ₁=±4 the parent regions die
(dims1 flip 2↔None) with zero wall-time ties, at every ν in
NUS; the corner wall at δ₁=+6 (ν=3/2) is the (1,1)-bit-region
death (the (0,0,1) path dims 2→0→None) with no ties; the −6
shadowing class(−6)=class(−5) reproduces.

**X-7 (E23-P5x, the vertex-gate face — exploratory label,
soundness-checked).** The E24 vertex-feasibility gate REAPPEARS
FRESH: gate ON ⟺ the constrained box-extremum of the corner
form is attained at a box vertex inside the live parent ⟺ the
+c corner wall exists — at all 4 non-aliasing ν (−3/2, −5/4:
gate OFF, wall absent, the extremum at the cone apex (0,0);
3/2, 2: gate ON at (2,−2), wall present). At the aliasing ν
(|ν|≤1, c=4) the corner face is not separately testable on the
δ₁-line (the F-1 aliasing clause) — recorded, not checked.

**X-8 (E23-P6 CONFIRMED).** All 11 terminal-coincidence walls
are ON-WALL SPIKES: class(w−ε)=class(w+ε)≠class(w) at ε=1/2²⁰
(the 6 generic global points, the 4 p01 points, the U3 p01
point) — the tie locus is measure-zero; the flanking cones share
the structural key. The dupe is a THROUGH wall (its flanking
classes differ by the slope-order switch — P2's mechanism,
outside P6's registered terminal-coincidence scope; recorded).

**X-9 (completeness CONFIRMED).** All 50 generic registered
wall points classify into EXACTLY ONE dictionary type:
zero-merge (U4 global line, p01 line, U3 off-diagonal pos 2),
tie (the dupe ray), bloom (the νᵢ=0 lines incl. U3's dupe-line
{0} and off-diagonal pos {0,1}, U5's ν-lines), feasibility (the
U1 strength walls, the corner, U2's t=1/2 via the box-max
equation 1−2t=0). No collisions, no unclassified walls, no
residual live-set events.

**X-10 (soundness CONFIRMED — THE TRANSFER VERDICT).** The
fresh v_k engine PREDICTS the registered wall inventory exactly:
measured == predicted == registered on all 17 lines — U4 sweeps
ν₁=1 → {−1,0,1} and ν₁=−1 → {−2,0} (the dupe correctly gated
out in (−,−)); U3 dupe-line {0}, off-diagonal {0,1,2}; U1
δ₁-lines {−4,+4} (+{+6} at ν=3/2) at every ν in NUS; U5
ν-lines {0}; U2 rotation {1/2}. Zero unmatched brackets, zero
missing predictions. **The equality-locus program (wall
positions as form-degeneracy equations) is machine-validated as
an attack route for the coincidence-wall conjecture.**

## Honest records

- The intersection doubles (the frozen collision clause): U4
  (1,0) = bloom × global-double → types {bloom, zero-merge}; U4
  (0,−1) = the p01 line × the global line crossing → ONE
  degenerating form ((ν₂+1)x₂ = (ν₂−ν₁+1)x₂ at ν₁=0) carried by
  THREE paths; U4 (0,0) = the bloom-line crossing (single-type
  per transversal direction).
- **The U3 (1,0) NEGATIVE (a genuine finding):** the global
  wall's carrier is DEAD at U3 when ν₁>0 — p11 is dead (d1=−3)
  and the p(0,1) (−,−)-terminal path requires the t₁ bit, which
  is sign-forced (t₁=[ν₁<0]=0 at ν₁=1). The off-diagonal wall at
  pos 1 is the bloom alone. Consequence (untested, honest
  note): the global line ν₂=ν₁−1 at U3 should fire only on the
  ν₁<0 half — a future sweep target, NOT registered here.

## Instrument-defect notes (v3 amendments; runs 1–2 preserved)

- D1: the tie test must exclude zero-form common values at the
  wall (those are the zero-merge event itself). 
- D2: P1/P3's no-tie face must not count the permanent-merge
  twin (same form at ALL parameters — no switch) as a tie
  partner; the face is now "one degenerating form, however many
  path instances".
- D3: the machinery zero group is located by the state_key
  format, not p(0,0)-path presence (dead at the d1=±4 rows).
- D4: P5x at |ν|≤1 aliases the strength wall (c=4) — not
  separately testable; recorded.
- D5: P6 covers terminal-coincidence walls only; the dupe
  (E23-P2's switch ray) is a through-wall by design; recorded.

## What is proved vs conjectured

- Machine-verified at the registered loci (exact Fractions,
  ε=1/2²⁰ brackets, bisection depth 20): X-1..X-10 as stated.
- NOT claimed here: the box-max wall theorem (conjecture (i)),
  wall-type finiteness (conjecture (iii)), or the transfer
  beyond the registered loci (generic nets off the registered
  lines, d≥3, deeper architectures). The sample validates the
  transfer candidate (ii) only.
- Standing theory consequence: the M007 coincidence-wall
  conjecture (ii) now has machine-validated mechanism language
  (tie / zero-merge / live-set + feasibility / bloom) and a
  validated attack route (the equality-locus program). Wiring
  this into the M007 addendum series is a queued theory item.

**X-11 (E23-A1 CONFIRMED — the U3 global half-line law; registered
post-v3, README §6).** The addendum-41 consequence tested: at U3 the
global line ν₂=ν₁−1 fires ONLY on the ν₁<0 half — as the ZERO-MERGE
ON-WALL SPIKE of the single carrier (0,1),(1,1,1) (p11 dead at
d1=−3; the t₁ bit sign-forced by ν₁) — and is SILENT on the ν₁>0
half (no spike, no carrier; the (1,0) point is the registered bloom
intersection, outside the half-line law). Run `results/e23a1-run1.txt`:
**12/12 PASS first try** (machinery + fresh faces at 6 points + the
record). The carrier-death gating mechanism is now machine-verified
end-to-end: the same line that fires at every U4 point fires at U3
exactly where its carrier lives — a second independent confirmation
of the transfer dictionary (the wall follows the form, not the line).
