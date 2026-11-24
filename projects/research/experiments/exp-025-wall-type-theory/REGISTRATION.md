# exp-025 — FORMAL REGISTRATION (the wall-type theory unit)

Status: **REGISTERED 2026-11-19** (this file is the frozen
registration; dated layers/corrections only from here — never edit
in place). The unit's protocol position: probe (23/23, the T3
census) → the Step-3 verification probe (15/18, the ±3-mechanism
correction) → the Step-3b gated-transversality law corroboration
(8/8, run 2) → the Step-3c coincidence sub-census (15/15, run 2)
→ THIS REGISTRATION → the second hand AT BIRTH ((λ61), launched
on this file) → verdict records.

Scope binding: skeleton [2,2,3,1] at d = 2, box [−2,2]², exact
Fractions, the exp-015 machinery conventions (closed constraints;
the source-pinned transports/FD semantics); family T3 = level-1
r₁=(1,1) with bias δ₁, r₂=(2,−1) bias 0; reader (1,−ν),(1,−ν),
(0,1) biases 0; output (1,−1,1) bias 0. All claims below are
T3-scoped unless marked otherwise.

## R-1 (the unified wall law, T3) — MACHINE-VERIFIED at the
## registered 7-ν grid; HAND-DERIVED for all ν

WALLS(ν) = L1(ν) ∪ L2(ν), where:

- **L1 (level-1 form extremal loci over the arrangement faces,
  closed form {−4, −3, +3, +4}, exact for ALL ν by derivation):**
  the loci where an extremal value of u₁ over a FACE of the
  u₂-arrangement ∩ box crosses 0 (faces: box, each u₂-side, the
  u₂-line segment). Carries: the (1,1)-parent death (−4 = −max_box
  u₁), the (0,0)-death (+4), the (1,0)-death (−3 = −max of u₁
  over the u₂≤0 side, vertex (1,2)), the (0,1)-death (+3, vertex
  (−1,−2)), AND the boundary-segment deaths (the u₂-line-segment
  joints at ±3 — the COMPOUND events).
- **L2 (reader-form strict extremal crossings over LIVE parent
  regions):** the loci where a masked reader form's max or min
  over a live parent region's exact polygon crosses 0 STRICTLY
  (the t-pocket semantics: pocket 2-dim ⟺ max > 0 resp. min < 0).
  Closed-form visibility (hand-derived): the candidate
  −m₁(v) values are 6ν (vertex (2,−2)), −6ν ((−2,2)), 2ν−4
  ((2,2)), 4−2ν ((−2,−2)), −3/+3 ((1,2)/(−1,−2)); VISIBLE:
  +6ν iff ν > 0 and in scan range; −3/+3 at ν ≥ 1/2 (the
  pocket-birth component, coinciding with L1); ALL OTHERS
  SHADOWED: 2ν−4 by pocket persistence (the (1,2)-pocket keeps
  max m₁ > 0 across the crossing for ν < 1/2, and the (2,2)
  corner value 4−2ν+δ₁ is not extremal), 4−2ν and −6ν by the
  FORM-GATE (their vertices are never live-(1,1)-region vertices
  at the crossing: reader forms are PER-PARENT — only the
  (1,1)-parent reads the δ₁-sensitive form u₁−νu₂; the mixed
  parents read single u's whose zero sets are their own region
  boundaries (self-shadowed); the (0,0)-parent reads ≡ 0 (the
  c-bloom)).
- **The compound-event model (per-COMPONENT statement — the
  gated-transversality lemma is stated per component, not per
  wall):** at δ₁ = −3 the quadruple-line concurrence at (1,2)
  (box edge, u₂-line, u₁-line, m₁-line, every ν) carries up to
  THREE components: (i) the (1,0)-parent death [ν-independent],
  (ii) the (1,1)-region's t₃=0-segment death [ν-independent],
  (iii) the m₁ t₁=1-pocket BIRTH on the (1,1)-region [ν ≥ 1/2:
  below −3 the region loses the vertex (1,2) and for ν > 1/2 no
  vertex keeps max m₁ > 0]. Mirror at +3/(−1,−2) with the
  (0,1)-death and the (1,1)-region pocket analog. NO new type:
  all components are W1 (region-extremal degeneracies at the
  same geometric locus).
- The ν = 0 scan line sits ON the W2 bloom locus (m₁|_{s₁=0} ≡ 0)
  — the reader-sign bloom, type W2, unchanged by the tilt.

Evidence: exp025_step3b.py run 2 — **8/8** (law WALLS == the
frozen census sets at ν ∈ {−3/2,−1,0,1/2,1,3/2,2}); run 1 (4/8,
the bisection-limit artifact) + all census artifacts preserved
verbatim. The all-ν claims beyond the grid are HAND-DERIVED +
GRID-CORROBORATED (marked as such; the general-ν machine
exhaustion is the second hand's designated spot-check domain).

## R-2 (the type-completeness census verdict — conjecture (iii),
## third family instance)

For T3 the wall TYPES are exactly **{W1, W2, W3, W4}** — the
sought FIFTH type was NOT found by any of the three instruments:
(i) the (δ₁,ν) census (23/23: every measured wall inside the
candidate law; the per-ν measured sets exactly {−4,−3,+3,+4}
with +6 added at ν=1 only); (ii) the law-equality probe (8/8);
(iii) the (ν₁,ν₂)-plane sub-census (15/15). W4 produced NO wall
on the (δ₁,ν) lines (the falsifier the Step-3b probe was built
to seek); W3 (live-set) appears in the plane census (the dupe
wall); W2 at the blooms; W1 everywhere. The taxonomy survives
the third family WITH NEW INSTANCE GEOMETRY (the tilt-split
parent-death walls at ±3 — a new W1 vertex family, the
u₂-line/box-edge vertices; the ν-dependent pocket-birth
component).

Instance-locus finiteness per family: WALLS(ν) is a finite set
per ν (the closed forms above); the type list is the finiteness
claim (per the scoping note §5: no claim that the union over all
families is finite).

## R-3 (the coincidence law under tilt — F-5's generalization)

The exp-022 F-5 coincidence-wall law is TILT-INVARIANT: on the
registered (ν₁,ν₂) sweep lines at interior δ₁=0 (reader rows
(1,−ν₁),(1,−ν₂),(0,1)), the walls are EXACTLY at the loci
  (a) blooms νᵢ = 0 (W2);
  (b) ν₂ = ν₁−1 GLOBALLY (the always-live p11(1,1,1) terminal
      (ν₂−ν₁+1)u₂ ≡ 0 merging into the zero group — the joint is
      always-FD: the (u₂=0, u₁>0) boundary wedge survives any
      finite slope);
  (c) the dupe ν₂ = ν₁ ONLY in (+,+) (live-set 3→2 by slope
      order + the terminal merge; INERT in (−,−));
  (d) ν₂ = −1 ONLY in (+,−) (the p01 terminal (ν₂+1)u₂ ≡ 0); the
      mirror ν₁ = 1 is SHADOWED (its (−,+)-quadrant joint dies
      exactly there) — confirmed absent.
Derivation: every terminal is a u-space multiple with
tilt-independent ν-coefficients (p11(1,1,1) (ν₂−ν₁+1)u₂;
p11(0,1,1) −u₁+(ν₂+1)u₂; p11(1,0,1) u₁+(1−ν₁)u₂; p11(0,0,1) u₂;
p01 per quadrant); the tilt only reshapes region feasibility,
which at interior δ₁=0 does not clip any joint. Evidence:
exp025_step3c.py run 2 — **15/15** (8 ν₂-sweeps + 7 ν₁-sweeps,
exact set equality at every line; run 1's 0/15 = the on-wall
paired-event instrument misread, preserved verbatim).

## Evidence inventory (all frozen, in this directory)

- probe.py + probe-output.txt — the pre-registered T3 census,
  23/23 (2026-11-19).
- README.md — the pre-registrations + dated addenda (the Step-3
  mechanism correction; the Step-3b law; the Step-3c
  coincidence results), each written BEFORE its run.
- exp025_step3.py + exp025_step3-output.txt — the Step-3
  verification probe (15/18, H4/H5 honest fails → the compound
  discovery).
- exp025_step3b.py + run1/run2 outputs — the law corroboration
  (run 1: 4/8 honest artifact; run 2: 8/8).
- exp025_step3c.py + run1/run2 outputs — the coincidence
  sub-census (run 1: 0/15 instrument misread; run 2: 15/15).
- Design doc: math/notes/M005-remark3-wall-theory-scoping.md (§1
  the conjectures; §2 the proof skeleton — Step 1's sign-locus
  decomposition is now CORROBORATED in the T3 instance by the
  L1∪L2 law; the skeleton's full proof remains the queued formal
  target).

## What this registration does NOT claim

No d ≥ 3 claim (the natural follow-up census). No
general-architecture type-completeness theorem (conjecture-grade;
three families positive). The all-ν L2-visibility claims are
hand-derived (grid-corroborated at 7 ν). The FD-merge mechanism
(scoping risk (a)) is corroborated (R-3) but not proved in
general.

## The second-hand remit ((λ61), at birth)

1. Re-derive the closed forms of R-1 by hand (L1's four faces;
   the five candidate values; the three shadowing/gate reasons;
   the pocket-birth threshold ν ≥ 1/2).
2. Machine spot-check R-1 at ν values OUTSIDE the first hand's
   grid (e.g. ν ∈ {±1/4, ±3/4, ±5/4, ±5/2} — own scratch, exact
   arithmetic, pre-registered expected sets from R-1 BEFORE the
   run; registered census artifacts read-only).
3. Audit R-3's terminal formulas against the recorded outputs
   (per-bit masking: on the tᵢ=0 side the row contributes ZERO).
4. Seek claim-text defects vs the frozen outputs (counts,
   attributions, the per-component compound model).
5. Verdict: ACCEPT / ACCEPT-WITH-CORRECTIONS / REFUTED, with the
   report file-dumped to the opencode temp dir + a ≤15-line
   reply (the recovery playbook).

---

## ERRATUM E-R1 — DATED 2026-11-19 (post-registration correction layer;
the frozen text above is NEVER edited — this layer supersedes it where
they conflict). The (λ61) second-hand audit + first-hand re-verification.

**(λ61) VERDICT: REFUTED (scoped to R-1's all-ν L2-visibility text) —
CONFIRMED FIRST-HAND and ACCEPTED.** The out-of-grid ν spot-check remit
did exactly its job: R-1's "closed form for all ν" was hand-derived with
a case analysis that only exercised ν ≥ 1/2 on the 2ν−4 branch (every
grid ν except 1/2, where the locus coincides −3) — the interval
0 < ν < 1/2 was never probed by the first hand. On that interval the
registered visibility text is wrong in BOTH directions:

1. **2ν−4 is a REAL WALL on 0 < ν < 1/2** (R-1 claimed it shadowed).
   Machine-evidenced at ν = 1/4 (wall at −7/2), ν = 1/3 (−10/3),
   ν = 1/5 (−18/5) — second-hand brackets + first-hand point checks
   (key changes at ±1/100) + first-hand fine re-scan (bracket pinching
   −18/5 exactly). Mechanism machine-confirmed first-hand: the
   (1,1)-parent t-pocket BIRTH — p11 paths (0,1,1),(1,0,1),(1,1,1)
   enter at dim 0 at the locus and rise to dims 1,1,2 above;
   ((1,1),(1,1,1)) enters FD (count 10 → 11); m₁(2,2) = δ₁+4−2ν
   crosses 0 STRICTLY at the fixed vertex (2,2) — W1 type, inside
   candidates(ν), so R-2 is UNAFFECTED. R-1's persistence reason is
   geometrically impossible there: at the crossing δ₁ = 2ν−4 ∈ (−4,−3),
   the vertex (1,2) is NOT in the (1,1)-region (u₁(1,2) = 2ν−1 < 0).
   The persistence argument is valid for ν > 1/2 — the registered
   inequality is BACKWARDS.
2. **6ν is NOT a wall on 0 < ν < 1/2** (R-1 claimed it visible for all
   ν > 0). Machine-evidenced absent at ν = 1/4 (no wall at 3/2; keys
   constant) and ν = 1/3 (no wall at 2). Mechanism: for δ₁ < 3 the min
   m₁ over the live (1,1)-region is carried by the MOVING vertex
   u₁∩bottom = (2−δ₁,−2) with m₁ = 2ν(δ₁−3) < 0, which keeps the min
   negative across the corner's crossing for ν < 1/2. Correct
   visibility: 6ν is a wall iff ν ≥ 1/2 and in scan range.
3. **The +3 mirror pocket component exists on 0 < ν ≤ 1/2 ONLY** (R-1
   put it at ν ≥ 1/2). The min-pocket death sits at max(3, 6ν): +3 for
   ν ≤ 1/2 (the moving-vertex crossing coinciding with L1), 6ν for
   ν ≥ 1/2. Set-level unaffected everywhere (+3 ∈ L1). The first hand's
   own frozen run-2 L2 sets already showed this (L2(1) = {−3, 6};
   L2(3/2) = L2(2) = {−3}).

**THE CORRECTED ALL-ν LAW (supersedes R-1's visibility text):**

  WALLS(ν) = L1 ∪ {min(−3, 2ν−4) : ν > 0} ∪ {max(3, 6ν) : ν > 0}

(scan-range restricted; L2 = ∅ for ν ≤ 0 — for ν < 0 the pocket is born
open at the (1,1)-region birth and no min crossing exists; 4−2ν and −6ν
never visible — form-gate). Components ride L1 at the coincidence
thresholds: the birth at −3 for ν ≥ 1/2, the death at +3 for ν ≤ 1/2.
First-hand machine-verified at ν ∈ {1/4, 1/3, 1/5, 7/12, 1/2, 2/3, 7/2,
−1/5} (lambda61-verify.py: set-level bracket scans 8/8 + discriminating
point checks + the mechanism dump; the ν=1/5 step-1/2 bracket-scan miss
is an instrument artifact — the on-wall key at −4 is a third key class,
collapsing the (−4,−3.5) segment's bisection onto −4; step-1/4 re-scan
pinches −18/5 exactly) — and consistent with all frozen grid data and
the second hand's 7 off-grid points.

**A second-hand text defect, caught at first hand and recorded:**
λ61's report line 228 states the corrected first term as
{max(−3, 2ν−4)} — contradicting its own measurements (it misses the
−7/2 wall at ν = 1/4) and its own visibility clauses; the fresh
first-hand discriminator ν = 2/3 machine-confirms NO wall at
max(−3,−8/3) = −8/3 (V-PT-2/3@−8/3: keys constant). The term is MIN,
as stated above. (The protocol working as designed both ways.)

**What STANDS unchanged:** L1's closed form {−4,−3,+3,+4} (re-derived
independently by both hands); every frozen grid verdict (23/23, 15/18,
4/8, 8/8, 0/15, 15/15 — all reproduce); R-2's no-fifth-type census
verdict (the new walls are W1-type region-extremal degeneracies inside
candidates(ν); the T3 instance-locus statement is read as GRID-SCOPED);
R-3 in full (terminal formulas machine-confirmed against the
machinery's own term data).

**Process lesson (added to the recurring hand-error patterns):** a
candidate law hand-derived on a GRID must have every continuous
parameter interval between, and beyond, grid points explicitly probed
before any all-parameter claim — a one-sided case analysis on a coarse
grid is exactly how an all-ν claim fails on (0, 1/2). SEVENTH-class
entry: interval-blind case analyses.

Artifacts (all frozen copies): experiments/exp-025-wall-type-theory/
lambda61/ — the second-hand report + PREREGISTRATION + scan/mechanism/
terms_audit scripts and outputs; the first-hand lambda61-verify.py +
outputs (the full 16-check transcript, the ν=1/5 fine re-scan, the
on-wall-key artifact diagnostic). CRITIC unit 83 CLOSED on this
adjudication. (λ61) = the 33rd λ-unit landed.
