# λ61 SECOND-HAND AUDIT REPORT — exp-025 REGISTRATION.md

Auditor: the second hand ((λ61)). Date: 2026-11-19. Repo read-only; all
work in l61/. Pre-registration: l61/PREREGISTRATION.md (written before
every machine run). Machinery imported VERBATIM via importlib
(exp-022 probe.py → struct_key, L, rp; exp-015 run_exp015.py →
structure(); exp-007/e2b construction read for the terminal semantics).
Exact Fractions throughout; no rounding anywhere.

VERDICT (item 5, up front): **REFUTED** — scoped to R-1's all-ν L2
visibility closed form ("VISIBLE: +6ν iff ν > 0 …; ALL OTHERS
SHADOWED: 2ν−4 …"), which is machine-refuted on the whole interval
0 < ν < 1/2. Everything else audited stands: R-1's L1 closed form is
confirmed, the frozen grid results (23/23, 15/18, 4/8, 8/8, 0/15,
15/15) all check against the artifacts, R-2's no-fifth-type census
verdict is unaffected (the newly found walls are W1-type and inside the
probe's candidate law), and R-3 is fully confirmed by the machinery's
own terminal data. A corrected law is supplied below (Correction 1).

--------------------------------------------------------------------------------

## ITEM 1 — INDEPENDENT HAND RE-DERIVATION OF R-1

### L1 = {−4, −3, +3, +4}: CONFIRMED, with the registered attributions

u₁ = x₁+x₂+δ₁ over the four faces of the u₂-arrangement ∩ box (u₂ = 2x₁−x₂):

| face | max u₁ | at | min u₁ | at | loci (−max, −min) |
|---|---|---|---|---|---|
| box | 4+δ₁ | (2,2) | −4+δ₁ | (−2,−2) | −4, +4 |
| u₂≥0 side {x₂ ≤ 2x₁} | 4+δ₁ | (2,2) | −3+δ₁ | (−1,−2) | −4, +3 |
| u₂≤0 side {x₂ ≥ 2x₁} | 3+δ₁ | (1,2) | −4+δ₁ | (−2,−2) | −3, +4 |
| u₂-line segment {x₂=2x₁, x₁∈[−1,1]} | 3+δ₁ | (1,2) | −3+δ₁ | (−1,−2) | −3, +3 |

Parent deaths: (1,1) at −4; (0,0) at +4; (1,0) at −3 (vertex (1,2));
(0,1) at +3 (vertex (−1,−2)); the u₂-line-segment deaths at ±3 are the
compound boundary events. AGREES with REGISTRATION.md R-1 verbatim.

### The five reader candidate values: CONFIRMED

m₁ = u₁−νu₂ = (1−2ν)x₁+(1+ν)x₂+δ₁ on the (1,1)-parent; −m₁ at the
fixed vertices: 6ν ((2,−2)); −6ν ((−2,2)); 2ν−4 ((2,2)); 4−2ν
((−2,−2)); −3 ((1,2)); +3 ((−1,−2)). AGREES with R-1's list.

### Form-gate: CONFIRMED

The machinery's own construction (exp-007 deep_path_data → e2b
transition) masks by the s-bits literally: z = W·(s⊙u). So reader
forms are PER-PARENT: only the (1,1)-parent reads m₁ (δ₁-sensitive);
the mixed parents read single u's / −νu₂ (zero sets = their own region
boundaries, self-shadowed); (0,0) reads ≡ 0 (the c-bloom). 4−2ν and
−6ν can never be live-(1,1)-region vertex crossings — both (−2,−2)
and (−2,2) have u₂ = −6 resp. −2 < 0, violating the region's u₂ ≥ 0.
AGREES with R-1.

### Pocket-birth threshold ν ≥ 1/2 at δ₁ = −3: CONFIRMED

For δ₁ ∈ (−4,−3) the (1,1)-region is the triangle {(2,2), u₁∩top,
u₁∩right}; (1,2) is NOT in it (u₁(1,2) = 3+δ₁ < 0). max m₁ there =
4−2ν+δ₁ (the moving-vertex values ν(2δ₁+6), −ν(6+δ₁) are < 0 for
ν > 0). At δ₁ = −3⁻ that max is 1−2ν: < 0 for ν > 1/2 (birth at −3),
= 0 at ν = 1/2, > 0 for ν < 1/2 (pocket persists across −3 via (2,2),
and the birth moves to 2ν−4 ∈ (−4,−3)). AGREES with R-1's component
(iii) threshold — but see the refutation below for what R-1 misses
on the same interval.

### MY DISAGREEMENT WITH R-1 (found in derivation, pre-registered,
### then machine-confirmed)

R-1's stated shadowing of 2ν−4 — "the (1,2)-pocket keeps max m₁ > 0
across the crossing for ν < 1/2" — is geometrically impossible: at
the crossing δ₁ = 2ν−4 ∈ (−4,−3) (for ν < 1/2), the vertex (1,2) is
NOT in the (1,1)-region (u₁(1,2) = 3+δ₁ = 2ν−1 < 0). The persistence
argument is valid for ν > 1/2 (crossing > −3, (1,2) live, m₁(1,2) =
3+δ₁ > 2ν−1 > 0) — R-1's inequality is backwards, and on (0, 1/2) the
2ν−4 crossing is a VISIBLE strict max-crossing (pocket birth).

Mirror side: the min m₁ over the (1,1)-region for δ₁ ∈ (0,3) is
carried by the MOVING vertex u₁∩bottom = (2−δ₁,−2), where m₁ =
−ν(6−2δ₁) = 2ν(δ₁−3) < 0 for ν > 0. So the (2,−2) corner value
δ₁−6ν is NOT extremal there: **6ν is shadowed for 0 < ν < 1/2** (R-1
claims it visible for all ν > 0), and the true min-pocket death is at
δ₁ = +3 (coinciding with L1). For ν ≥ 1/2 the corner governs and the
death is at 6ν.

### The +3 mirror component (the remit's question): it exists for
### 0 < ν ≤ 1/2 ONLY — NOT for ν ≥ 1/2

The min-pocket death sits at max(3, 6ν): +3 for 0 < ν ≤ 1/2, 6ν for
ν ≥ 1/2. Hence the +3 compound event carries an L2 pocket component
precisely on (0, 1/2], and none of the grid ν > 1/2 do. The first
hand's own frozen run-2 already shows this (L2 at ν = 1 is {−3, 6};
at ν = 3/2 and 2 it is {−3} — no +3), contradicting R-1's
"−3/+3 at ν ≥ 1/2"; their own law code run at ν = 1/4 and 1/3 puts +3
in L2 (below). No set-level effect anywhere (+3 ∈ L1 always).

## ITEM 2 — MACHINE SPOT-CHECK AT OFF-GRID ν (the designated domain)

Pre-registered sets (PREREGISTRATION.md): R-1-literal vs MINE. Scan:
δ₁ ∈ [−6,7], grid step 1/4, bisection depth 20, struct_key walls,
machinery VERBATIM. Transcript: l61/scan-output.txt (script
l61/scan.py). Results:

| ν | R-1-literal predicted | MINE predicted | MEASURED | verdict |
|---|---|---|---|---|
| −1/4 | {−4,−3,3,4} | same | {−4,−3,3,4} | both OK |
| 1/4 | {−4,−3,3,4, 3/2} | {−4,−3,3,4, −7/2} | **{−4, −7/2, −3, 3, 4}** | **MINE; R-1 REFUTED** |
| 1/3 | {−4,−3,3,4, 2} | {−4,−3,3,4, −10/3} | **{−4, −10/3, −3, 3, 4}** | **MINE; R-1 REFUTED** |
| 3/4 | {−4,−3,3,4, 9/2} | same | {−4,−3,3,4, 9/2} | both OK |
| 5/4 | {−4,−3,3,4} | same | {−4,−3,3,4} | both OK |
| 5/2 | {−4,−3,3,4} | same | {−4,−3,3,4} | both OK |
| −5/2 | {−4,−3,3,4} | same | {−4,−3,3,4} | both OK |

Exact refutation quotes (ν = 1/4):
- Wall at −7/2 = 2ν−4: paired brackets
  (−14680065/4194304, −7/2) and (−7/2, −14680063/4194304) — the
  on-wall paired-event signature; on-wall key checks: k(−7/2−1/100) ≠
  k(−7/2) and k(−7/2) ≠ k(−7/2+1/100), both True.
- NO wall at 3/2 = 6ν: k(3/2−1/100) == k(3/2) == k(3/2+1/100), and no
  bracket anywhere near 3/2. R-1 predicts a wall exactly there.
At ν = 1/3 the same double failure: single bracket pinching exactly
−10/3 = 2ν−4 (dedup hit Fraction(−10, 3)), no wall at 2 = 6ν.

Mechanism (l61/mechanism-output.txt): at ν = 1/4, δ₁ = −7/2 the key
change is precisely the (1,1)-parent's t₁=1-pocket birth — p11 paths:
below: {(0,0,1): 2} only; at: (0,1,1),(1,0,1),(1,1,1) enter at dim 0;
above: dims 1, 1, 2 with ((1,1),(1,1,1)) becoming FD (FD count 10 → 11).
Witness: m₁(2,2) = δ₁+4−2ν = −1/100, 0, +1/100 across the locus — a
strict region-vertex extremal crossing, W1 type, at the registered
fixed vertex (2,2) — inside the probe's candidate law candidates(ν)
(2ν−4 ∈ candidates), so no fifth type is involved (R-2 unaffected).

Corroboration by the FIRST HAND'S OWN instrument: the Step-3b law
functions (exp025_step3b.py, copied VERBATIM with provenance, run at
off-grid ν; l61/mechanism-output.txt) yield:
  L2(1/4) = {−7/2, 3};  L2(1/3) = {−10/3, 3};  L2(3/4) = {−3, 9/2};
  L2(1/2) = {−3, 3} (matches frozen run 2);  L2(5/4) = {−3}.
i.e. the first hand's own corroborated law, evaluated off its ν-grid,
AGREES with my corrected law and CONTRADICTS the registration's
visibility text (their law finds −7/2 and not 3/2 at ν = 1/4).

## ITEM 3 — R-3 TERMINAL AUDIT: ALL FORMULAS CONFIRMED

The machinery's term (levels[1].trans = state_key of the composed
output sigma) is the x-space affine form Σ_{i: tᵢ=1} outᵢ·zᵢ(s); the
per-bit masking (tᵢ=0 ⇒ the row contributes ZERO) is literal in
e2b.transition. Audit at δ₁=0, reader (1,−ν₁),(1,−ν₂),(0,1), out
(1,−1,1) — samples (1,−1/2), (−1/2,1/2), (−3/2,−1/2), (3/2,1/2),
(1/2,1/2); transcript l61/terms_audit-output.txt (script
l61/terms_audit.py). EVERY joint MATCHED:
- p11(1,1,1) = (ν₂−ν₁+1)u₂ ✓ (e.g. at (1,−1/2): x-form (−1, 1/2) = (1/2)·(2,−1) ✓)
- p11(0,1,1) = −u₁+(ν₂+1)u₂ ✓ (at (1,−1/2): (0,−3/2) ✓)
- p11(1,0,1) = u₁+(1−ν₁)u₂ ✓ (at (−1/2,1/2): (4,−1/2) ✓)
- p11(0,0,1) = u₂ ✓ (2,−1) ✓
- p01 sign-forced single joint per (ν₁,ν₂) quadrant with terminal
  (+,−) → (0,1,1) = (ν₂+1)u₂ ✓ (at (1,−1/2): (1,−1/2) ✓); (−,+) →
  (1,0,1) = (1−ν₁)u₂ ✓; (−,−) → (1,1,1) = (ν₂−ν₁+1)u₂ ✓; (+,+) →
  (0,0,1) = u₂ ✓.
- p10 (z₁=z₂=u₁, z₃≡0): (1,1,0),(1,1,1) with terminal ≡ 0 ✓; p00:
  8 joints, terminal ≡ 0 ✓ (the bloom).
Law witnesses: at (3/2,1/2) (on ν₂=ν₁−1) the always-FD p11(1,1,1)
terminal is the ZERO form and merges into the zero-terminal group with
p00/p10 ✓ (law (b) mechanism, W4); at the dupe (1/2,1/2) the p11 live
set is 2 = {(1,1,1),(0,0,1)} with equal terminals u₂ ✓ (law (c):
live-set 3→2 + terminal merge — 3 p11 FD joints at (3/2,1/2) vs 2 at
the dupe, exactly as claimed); p11(1,1,1) FD at every sample including
(−,−) ✓ (the always-live claim). The shadowed mirror ν₁=1 is
consistent: the p11(1,0,1) terminal retains its u₁ coefficient ±1
(concretely (4,−1/2) at (−1/2,1/2)), never identically zero ✓, and the
frozen run-2 sweeps at ν₂ ∈ {3/2, 2} show no ν₁=1 locus ✓.
R-3 ACCEPTED in full.

## ITEM 4 — CLAIM-TEXT AUDIT vs THE FROZEN OUTPUTS

Verified exact (no defect): probe 23/23 (14 P-T3-1 + 7 P-T3-3 + P-T3-2
+ P-T3-3 OVERALL = 23 ✓, and the measured sets {−4,−3,3,4} at every
grid ν with +6 only at ν=1 ✓); step-3 15/18 ✓ (H1–H3 pass ×3 ν, H4/H5
fail ×3); step-3b run 1: 4/8 ✓ (the −3+2⁻²⁶ bisection artifact, honest)
and run 2: 8/8 ✓; step-3c run 1: 0/15 ✓ with every "unmatched" bracket
hugging a pre-registered locus ✓ (the paired-event misread
characterization is accurate) and run 2: 15/15 ✓ with per-locus counts
2 = paired interior, 1 = grid endpoint (ν₁=2, ν₂=1, ν₂=2 sweeps) ✓;
"8 ν₂-sweeps + 7 ν₁-sweeps" ✓; the README's step-3c predicted sets ==
the script's expected literals ✓; the quadruple-line concurrence at
(1,2) at δ₁=−3 (box edge, u₂-line, u₁-line, m₁-line, every ν) ✓; the
t₃=0-segment death at −3 ✓ (my mechanism dump: no t₃=0 p11 paths below
−3).

Defects found (all in R-1's L2-visibility text):
1. "VISIBLE: +6ν iff ν > 0 and in scan range" — FALSE on 0 < ν < 1/2
   (no wall at 3/2 at ν=1/4; no wall at 2 at ν=1/3; keys constant
   across both). Correct: iff ν ≥ 1/2 and in scan range.
2. "ALL OTHERS SHADOWED: 2ν−4 by pocket persistence (the (1,2)-pocket
   keeps max m₁ > 0 across the crossing for ν < 1/2, and the (2,2)
   corner value 4−2ν+δ₁ is not extremal)" — FALSE on 0 < ν < 1/2: the
   wall EXISTS at 2ν−4 (−7/2 at ν=1/4; −10/3 at ν=1/3), the (1,2)
   vertex is not in the region at the crossing (u₁(1,2) = 2ν−1 < 0),
   and the (2,2) corner value IS the extremum (the max) there. The
   persistence reason is valid for ν > 1/2 — the inequality is
   backwards in the text.
3. "−3/+3 at ν ≥ 1/2 (the pocket-birth component, coinciding with
   L1)" — the +3 half is FALSE (own frozen run-2: L2(1) = {−3,6},
   L2(3/2) = L2(2) = {−3}); the +3 pocket component exists on
   0 < ν ≤ 1/2 (own law code at ν ∈ {1/4,1/3}: +3 ∈ L2). Set-level
   unaffected (+3 ∈ L1).
4. The compound-event mirror sentence "Mirror at +3/(−1,−2) with the
   (0,1)-death and the (1,1)-region pocket analog" — the pocket analog
   does not exist for ν ≥ 1/2 (it exists for 0 < ν ≤ 1/2). Attribution
   defect; no set effect.

## ITEM 5 — VERDICT AND CORRECTIONS

**VERDICT: REFUTED** (for the registration as a whole), scoped
precisely: R-1's registered closed-form wall law is false as stated on
the entire interval 0 < ν < 1/2 — it both MISSES a real wall (at
δ₁ = 2ν−4, machine-evidenced at ν = 1/4 and ν = 1/3) and ASSERTS a
phantom wall (at δ₁ = 6ν, machine-evidenced absent at both). Since R-1
is the registration's headline claim, explicitly extended "for all ν"
by hand-derivation, a false wall SET is a substantive refutation, not a
text defect. Everything else survives: L1 (confirmed by derivation and
machine), all frozen grid verdicts (counts and sets all reproduce),
R-2 (the new walls are W1-type region-extremal degeneracies inside the
probe's candidate law — the no-fifth-type census verdict stands, and
the third family's instance-locus statement must be read as
grid-scoped), R-3 (fully machine-confirmed).

**Correction 1 (the corrected law, supplying what R-1 should say):**
  WALLS(ν) = L1 ∪ {max(−3, 2ν−4) : ν > 0} ∪ {max(3, 6ν) : ν > 0}
with L2 components visible as separate walls only when they fall
outside L1 and inside the scan range: 2ν−4 visible iff 0 < ν < 1/2
(−3 ≤ ν-gated birth at −3 otherwise); 6ν visible iff ν > 1/2 and in
range; the +3 min-pocket component rides L1 for 0 < ν ≤ 1/2 and is
absent for ν > 1/2; L2 = ∅ for ν ≤ 0; 4−2ν, −6ν never visible
(form-gate). Machine-checked at ν ∈ {−1/4, 1/4, 1/3, 3/4, 5/4, 5/2,
−5/2} and consistent with all frozen grid data.

**Corrections 2–4** = the claim-text defects 1–3 above (the +3
attribution, the backwards persistence inequality, the 6ν visibility
condition).

## ARTIFACTS (all in l61/)

- PREREGISTRATION.md — written before every run (both prediction
  columns, the decision rule, the +3-mirror conclusion).
- scan.py + scan-output.txt — the off-grid census scan (verbatim
  machinery + verbatim exp-022 instrument helpers).
- mechanism.py + mechanism-output.txt — the −7/2 mechanism dump and
  the first hand's own Step-3b law run at off-grid ν (verbatim copy,
  provenance noted).
- terms_audit.py + terms_audit-output.txt — the R-3 terminal audit.
- This report: /private/var/folders/r4/s2bx_vy15gn3q577fk3d6pjc0000gn/T/opencode/lambda61-report.md

Honest-process notes: no prediction of mine failed; the two columns
disagreed exactly where the machine adjudicated (ν ∈ {1/4, 1/3}). The
repo was not modified; no state-changing git commands were run.
