# M007 probe 48 — DESIGN DRAFT (the (λ47) unit — THE
# MULTI-PARAMETER ASSEMBLY: GAP B piece 1 — the projection
# lemma, the jet-cone lemma, and the per-direction firing
# census over two genuine 2-parameter d=3 specimens)

Unit (λ47), 2026-11-19. Standing context: addendum 37
((λ46): the wall-multiplicity/firing-depth law over the
μ ≤ 2 strata — the entry-tracking law with its DEPTH-1
scope, the tracking-tie DEFERRAL via the child box-drift,
the universal "every census family fires by depth 2");
addendum 29 (B) (the named-OPEN target, now CLOSED over the
strata); the (λ12b) d=2 assembly (~lines 3282–3340 of the
wall taxonomy — the template for the multi-row assembly);
the (λ14) general vertex-reduction queue (GAP B: "the
general vertex-reduction + the multi-parameter assembly");
probe 47 (the frozen MD registry tables and the walk
conventions).

## 0. The question and the answer

**QUESTION (GAP B, piece 1).** The (λ46) law is a census
over ONE-parameter families (a single t steering every
form). Real steerings are multi-parameter: θ ∈ R^m with
the forms affine in θ. Does the walk machinery — the root
s, the branch/child margins and dims, the firing depth —
survive the assembly to m ≥ 2, and how do the firing
criterion and the tracking ties organize over DIRECTIONS?

**ANSWER — THE PROJECTION LEMMA + THE JET-CONE LEMMA + THE
ASSEMBLED PER-DIRECTION CENSUS.** (P1) The walk of a
θ-affine family along a ray θ = s·d IS the 1-parameter
walk of the PROJECTED family F_d (forms affine in s) —
node-by-node, margin-by-margin, dim-by-dim; the θ₀
configuration type is direction-independent. So the
multi-parameter question reduces EXACTLY to the
1-parameter law PER DIRECTION — nothing new happens along
a ray; what is new is the ORGANIZATION of the rays. (P2)
That organization is CONE-STRUCTURED: the k-th order
s-jet of every restricted entry along d is a homogeneous
degree-k polynomial in d (covered slice-map types), so
"tracks to first order" is a hyperplane-complement
condition, the all-orders tie set is an algebraic cone,
and the REAL set (region nonempty) is a cone. (P3) The
assembled census over the covered strata: every REAL
direction fires by depth 2 (the (λ46) law applied
per-direction); the depth-1 firing set is cone-open
where nonempty; the tie cone carries the DEFERRAL; the
REAL cone can be a PROPER cone (MP2: a half-plane) — the
honest m ≥ 2 scope face: the (β) holds on a cone, not a
neighborhood. Machine corroboration: two genuine
2-parameter d=3 specimens — MP1 (the corner lift, μ = 2:
fires at depth 2 in EVERY direction, even the s-quiet
axes) and MP2 (the tied-pair split, μ = 1: depth-1 firing
off the tie hyperplane, the MD3 deferral ON it, verbatim
recovery of the frozen MD3 tables on the diagonal).

## 1. Lemma P1 (the projection / line-slice lemma)

**Setup.** A family F = (A_θ, B_θ, rows_θ, box) is
θ-AFFINE if every form's 4-tuple of coefficients is an
affine function of θ ∈ R^m, anchored at θ₀ = 0. For a
direction d ≠ 0 let F_d be the 1-parameter family whose
forms at parameter s are the forms of F at θ = s·d.

**P1.** For every s the θ₀-anchored walk objects of F at
s·d — the region, the root LP value, the pin equations,
the slice frames, the entry restricts, the margins, the
dims — are the corresponding objects of the θ₀-anchored
walk of F_d at s. F_d's forms are affine in s (each
co coefficient ⟨slope, d⟩). The configuration type at θ₀
is direction-independent.

*Proof.* Each form's value at (x, s·d) is affine in s
with the stated slope, by θ-affinity. Every object in the
definition chain (region → root LP → pins → restrict →
margin LP / dim set) is a POINTWISE function of the
forms at the evaluation θ — no object depends on the
parameterization, only on the forms' values. Substituting
θ = s·d therefore reproduces F_d's chain verbatim, with
the anchor preserved (s = 0 ⟹ θ = 0 = θ₀). ∎

**Consequences.** (i) The multi-parameter firing census is
the union over rays of the projected 1-parameter
censuses — the (λ46) law applies PER DIRECTION. (ii) The
firing criterion is read on the PROJECTED grid (the ray
normalized), never on the m-D grid cells — see the
far-corner artifact (§5 note 1). (iii) The type at θ₀ is
one number per family, so the mechanism laws (which are
θ₀-local type statements) apply along every ray without
re-classification.

## 2. Lemma P2 (the jet-cone lemma) and Corollary P3

**P2 (covered types).** Over the (λ46) census strata the
pin systems are one-coordinate-per-σ, so the slice
anchors x₀(θ) have components of the t/(1−t) shape
(affine numerator over a 1−affine denominator). Then
every restricted entry value, along θ = s·d, is a
rational function of s whose k-th Taylor coefficient at 0
is a HOMOGENEOUS degree-k polynomial in d. Hence: (i) the
first-order tracking failure set is the complement of a
hyperplane {d : ⟨τ, d⟩ = 0}; (ii) the all-orders tie set
of an entry is an algebraic cone (for the covered types:
intersections of hyperplanes and coordinate-cone
conditions from the t_i² numerators); (iii) "tracks to
order k" is a cone condition, per k.

*Proof (sketch, machine-faced in §6).* Composing the
affine-in-θ numerators with the geometric series of the
(1 − s⟨c, d⟩)-type denominators: the degree-k Taylor part
of a product is a sum of (degree-j)·(degree-(k−j)) parts —
homogeneous of degree k in d by induction on k. The
t_i²-type numerators contribute pure coordinate cones
(d_i² — degree 2, first-order jet identically 0). ∎

**P3 (the assembled census, covered strata).** For a
θ-affine m-parameter family at a covered (β) type:
every REAL direction fires by depth 2 (P1 + the (λ46)
universal); the depth-1 firing set = {d in the REAL cone
: some relint-tight entry's first-order jet ≠ 0} —
cone-open where nonempty; the tie cone carries the
deferral (the child box-drift fires off the drift-kernel,
which is generically trivial at m ≥ 2); the REAL set
itself is a cone (region nonemptiness is a θ-affine
condition system). A CENSUS assembly over the stated
strata — the same honest scope as (λ46), now per-ray.

## 3. Specimen MP1 — the corner lift (μ = 2)

A_θ = (1−t₁)x₃ − t₁, B_θ = (1−t₂)x₁ − t₂; sa = sb = −1
(σA = −(1−t₁)x₃ + t₁, σB = −(1−t₂)x₁ + t₂); rows R_A:
x₃ − t₁ ≥ 0, R_B: x₁ − t₂ ≥ 0; box [−2,2]³; θ₀ = (0,0).
The d=3 lift of probe 15's Z″: at θ₀ each σ's zero plane
is carried by its own opposing tight row — the DOUBLE
TIED-OPPOSED SANDWICH, Z₀ = the x₂-edge (dim 1), μ = 2.

**Root.** σA is decreasing in x₃ and R_A forces x₃ ≥ t₁,
so σA ≤ σA|_{x₃=t₁} = t₁²; likewise σB ≤ t₂²; the corner
(t₂, ·, t₁) is feasible, so **s = min(t₁², t₂²)** —
positive iff BOTH parameters move; ≡ 0 on each axis (the
S-QUIET LINES; second-order departure in general). Film:
x₃ ∈ [t₁, t₁/(1−t₁)], x₁ ∈ [t₂, t₂/(1−t₂)], x₂ free
(each interval degenerates exactly at its t_i = 0) —
root dim 3 / 2 / 1 (both / exactly one / neither
nonzero).

**Branch_A** (pin σA: x₃ = t₁/(1−t₁); x₀ = (0,0,t₁/(1−t₁)),
Z = (e₁,e₂)). Entries: σB, R_A (const t₁²/(1−t₁),
vacuous iff t₁ = 0), R_B, box. The σB∧R_B balance at
w₁* = 2t₂/(2−t₂) (in box on the grid), value t₂²/(2−t₂)
— the D15 branch computation, now in the t₂ coordinate.
Box caps never bind (values ≤ 1/2 < all slacks ≥ 1). **ba_m
= t₂²/(2−t₂) on the open t₁-axis; min(t₁²/(1−t₁),
t₂²/(2−t₂)) otherwise** (0 at θ₀). ba_d = 2 iff t₂ ≠ 0
(the slice width x₁ ∈ [t₂, t₂/(1−t₂)] is two-sided iff
t₂ ≠ 0), else 1.

**Branch_B** symmetric (1 ↔ 2): **bb_m = t₁²/(2−t₁) on
the open t₂-axis; min(t₂²/(1−t₂), t₁²/(2−t₁))
otherwise**; bb_d = 2 iff t₁ ≠ 0.

**Child** (pins both: x₁ = t₂/(1−t₂), x₃ = t₁/(1−t₁);
Z = (e₂,)). Entries: R_A-const t₁²/(1−t₁) (vacuous iff
t₁ = 0), R_B-const t₂²/(1−t₂) (vacuous iff t₂ = 0), box
(the x₂-tent 2; the pinned-coordinate slacks ≥ 1). **At
θ₀ BOTH row caps are vacuous: m(θ₀) = 2 — the DOUBLE
VACUITY. Off θ₀: ch_m = min of the kept caps (each ≤ 1/2
< 1 ≤ every box slack), so ch_m < 2 whenever ANY
parameter moves.** ch_d = 1 always.

**Census (P3 at μ = 2).** Both branches are silent in
every direction (ba_m, bb_m ≥ 0 = m(θ₀) always, equality
on the axes — no drop). The child FIRES at depth 2 in
EVERY direction d ≠ 0 — including the s-quiet axes, where
the root does not depart to any order but the child's
row caps track at SECOND order only (the t_i²/(1−t_i)
jets: first-order jet ≡ 0, second-order jet d_i² — P2's
pure coordinate-cone face). MP1 behaves per-direction
exactly as the frozen μ = 2 pair: earliest firing depth
= μ = 2. The all-orders tie of the ROOT (an axis) does
NOT make the walk silent — the (λ46) deferral moral,
multi-parameter.

## 4. Specimen MP2 — the tied-pair split (μ = 1)

A_θ = (1−t₁)x₃ − t₁, B_θ = x₁ − t₂ (so σB = −x₁ + t₂ ≡
R₂ as forms — the coincident pair); sa = sb = −1; rows
R₁: x₁ − t₁ ≥ 0, R₂: −x₁ + t₂ ≥ 0; box [−2,2]³; θ₀ =
(0,0). This is MD3 RE-PARAMETERIZED: MD3's single t moved
B's const and both row consts TOGETHER; MP2 splits that
motion into t₁ (R₁'s const, A's slope) and t₂ (B's and
R₂'s consts). At θ₀: the tied pair ±x₁ on the carrier
plane x₁ = 0 (which carries σB, R₁, R₂ — one distinct
tight plane, μ = 1, the MD3 type; σA's plane x₃ = 0
touches only the boundary) — Z₀ 2-dimensional, dim Z₀ =
2.

**Root.** Region = {t₁ ≤ x₁ ≤ t₂} ∩ box (σB ≥ 0
duplicates R₂). σB is maximized at x₁ = t₁ (value t₂ − t₁
≤ 1 on the grid), σA at x₃ = −2 (value 2 − t₁ ≥ 3/2),
both attained together: **s = t₂ − t₁ for t₁ ≤ t₂ — a
FIRST-ORDER departure; None for t₁ > t₂ (the region is
EMPTY: the crossed cone).** Film: x₁ ∈ [t₁, t₂], x₃ ∈
[−2, t₁/(1−t₁)], x₂ free — root dim 3 (t₁ < t₂) / 2
(t₁ = t₂, incl. θ₀) / None (crossed). **The REAL set is
the closed half-cone {t₂ ≥ t₁}** — the honest scope face:
at m = 2 the (β) holds on a CONE, not a neighborhood.

**Branch_A** (pin σA: x₃ = t₁/(1−t₁); x₀ = (0,0,t₁/(1−t₁)),
Z = (e₁,e₂)). Entries: σB, R₁ (grad +1, const −t₁), R₂
(≡ σB — duplicate, harmless), box; the x₃-slacks ≥ 1 and
x₀'s x₃ = t₁/(1−t₁) ∈ [−1/3, 1] ⊂ box, so the domain is
nonempty EVERYWHERE (even crossed). The σB∧R₁ balance at
w₁* = (t₁+t₂)/2 ∈ [−1/2, 1/2], value **ba_m = (t₂−t₁)/2
EVERYWHERE** — defined and negative on the crossed cone
(the None-MARGIN vs None-DIM disambiguation, the frozen
MD4-down precedent: the dims see region emptiness, the
margins stay defined where the slice∩box domain is
nonempty). ba_d = 2 (t₁ < t₂) / 1 (t₁ = t₂) / None.

**Branch_B** (pin σB: x₁ = t₂; x₀ = (t₂,0,0), Z =
(e₂,e₃)). Entries: σA, R₁ (const t₂ − t₁, vacuous iff
t₁ = t₂), R₂ (const 0 — vacuous ALWAYS), box. The
σA∧box-floor balance: −(1−t₁)x₃ + t₁ = x₃ + 2 ⟹ x₃* =
−1 ALWAYS, value σA(−1) = (1−t₁) + t₁ = **1** = the
floor slack at x₃ = −1 — the crossing lands EXACTLY at
value 1, t-INDEPENDENT. So the σA-tent is capped at 1:
**bb_m = min(1, t₂ − t₁) off-diagonal; ≡ 1 on the
diagonal (the MD3 bb_m ≡ 1 recovery).** bb_d = 2 for
t₁ ≤ t₂ (σA ≥ 0 is a two-sided-free x₃ interval ∧ x₂
free; R₁ auto iff t₂ ≥ t₁), None crossed.

**Child** (pins both: x₁ = t₂, x₃ = t₁/(1−t₁); Z =
(e₂,)). Entries: R₁-const t₂ − t₁ (vacuous iff t₁ = t₂),
R₂ vacuous always, box (the x₂-tent 2; x₁-slacks ≥ 1;
x₃-slacks 2 − t₁/(1−t₁) ≥ 1 and 2 + t₁/(1−t₁) ≥ 5/3).
m(θ₀) = 2 (the pure box tent). **The drift law: ch_m =
min(t₂ − t₁, t₂ + 2, 2 − t₂, t₁/(1−t₁) + 2,
2 − t₁/(1−t₁), 2) with the R₁ term dropped at t₁ = t₂ —
on the diagonal this IS the frozen MD3 child drift law
min(t+2, 2−t, t/(1−t)+2, 2−t/(1−t), 2) VERBATIM.**
Off-diagonal on the grid the R₁ cap t₂ − t₁ ≤ 1 wins
(weakly at the far corner (−1/2, 1/2), where it equals
the σA-tent cap 1 — the amplitude artifact, §5 note 1):
ch_m = t₂ − t₁ (negative on the crossed cone, defined).
ch_d = 1 / None.

**The tie subspace.** R₁'s restricted const on the
child and bB slices is t₂ − t₁ — LINEAR in θ (P2 (i)):
along θ = s·d it is s(d₂ − d₁), so the all-orders tie
holds exactly on **{d : d₁ = d₂} — the TIE DIAGONAL**,
and along it the projected family is **MD3 VERBATIM**
(every form at (s, s) equals MD3's form at t = s). The
frozen TABS["MD3"] recovery is the machine anchor (§7).

**Census (P3 at μ = 1).** On the widened cone (t₂ > t₁;
rays with d₂ > d₁): branch_B FIRES at depth 1 — the
first-order R₁ cap s(d₂ − d₁) drops below the
t-independent σA-tent cap 1 — the entry-tracking law's
depth-1 face, now a HYPERPLANE-COMPLEMENT condition in
d. On the tie diagonal: branches constant (ba_m ≡ 0,
bb_m ≡ 1), the child drift-fires at depth 2 — the (λ46)
DEFERRAL verbatim. The crossed cone is not REAL. So
MP2's census: depth-1 firing off the tie hyperplane
(toward the widened side), the deferral on it, nothing
on the crossed side — the (λ46) law applied
PER-DIRECTION, organized by P2's cones.

## 5. Honest scope

1. **The per-direction criterion (dated convention
   note, the (λ29) precedent).** The firing criterion is
   evaluated on the PROJECTED 1-parameter walk along the
   ray (P1), with the ray normalized (e.g. d₂ − d₁ = 1
   for MP2's widened rays), NOT on the m-D grid cells.
   The 2D grid cell (t₁,t₂) = (−1/2, 1/2) is the
   artifact witness: there t₂ − t₁ = 1 EQUALS the bb
   σA-tent cap, so the cell shows no strict drop, while
   every ray through the widened cone fires strictly at
   small amplitude. The (λ46) grid criterion and the
   per-ray criterion coincide when the grid is inside
   the ray-amplitude window where the first-order cap
   dominates; the per-ray reading is the honest one.
2. **P1 is fully general** (any m, any θ-affine family,
   any direction). **P2's homogeneity is proved for the
   covered slice-map types** (the (λ46) census strata:
   one-coordinate-per-σ pin systems → t/(1−t)-shape
   anchors). The general-determinant case is
   scope-by-extension, not proved here.
3. **Corroboration is at m = 2, d = 3, two specimens**
   (plus the frozen d=2 assembly (λ12b) and the six
   1-parameter walks). The m ≥ 3 claim travels by P1
   (line-slice), not by new machine work.
4. **The projected family along a generic ray is NOT
   registry-verbatim** (its slopes/rows differ from
   MD1–MD6). The per-direction application uses the
   MECHANISM laws (entry-tracking, drift) — θ₀-local type
   statements, legitimate by P1's direction-independence
   of the type — plus machine corroboration at sample
   rays; the tie-diagonal ray IS registry-verbatim (MD3)
   and is checked against the frozen record.
5. **MP3 queued (piece 2)** — the MD2-type directional
   binding-switch (rows (x₁ − t₁, 2x₁ − 3t₂); the switch
   direction d₁ = 2d₂): the census stratum where the
   BINDING ROW changes with direction. Not in this
   unit's claims.
6. **The REAL cone face**: at m ≥ 2 the (β) REALness is
   a cone condition (MP2: the half-plane {t₂ ≥ t₁}); a
   "neighborhood" statement would be false. Recorded as
   the honest-scope face of the assembly.

## 6. The passes log

- **Pass 1 (2026-11-19, in-window, twice-derived):** the
  closed forms of §3–§4 derived in-head and re-verified
  in a second in-window pass (the bb box-floor
  coincidence x₃* = −1 value 1 t-independent; the
  crossed-cone negative tents; the film/dim
  computations; the diagonal == MD3 check form-by-form).
- **Pass 2 (2026-11-19, the assist, 631/631 ALL PASS):**
  an INDEPENDENT exact-arithmetic engine — own LP (vertex
  enumeration over the padded constraint sets), own dim
  (vertices + implicit-equality rank), own
  restrict/vacuity — NO probe-8 machinery. Checks: the
  550 table faces (2 families × 25 cells × 11), the 50
  diagonal-recovery faces (the frozen MD3 canon + 10
  engine-on-diagonal faces), the MP1/MP2 census
  composites, the widened/crossed ray faces (REAL-side
  firing strict; opposite side None), the P2 jet faces
  (R₁-const linearity s(d₂−d₁); the MP1 second-order
  numerator s²d₁², no first-order term). ONE prediction-
  transcription discrepancy found and fixed BEFORE any
  registered run: the crossed-cone MARGINS (the
  prediction table said None; the engine correctly
  returned DEFINED NEGATIVE values — the None-dim vs
  None-margin disambiguation; the engine was right, the
  prediction corrected). No engine-side bugs.
- **Pass 3 (the launch):** recorded below after the fact
  (silent-failure discipline: no retry; the assist is
  the standing second hand).

## 7. The registration plan and the static count

Probe 48 = `math/m007_sidefree_probe48.py`, on the
probe-47 pattern: `_load` of probe 8 (the frozen engine:
lp_max, frame_ok, dim_of, node_margin_box, restrict,
BOX3) and `_load` of probe 47 (the frozen TABS["MD3"],
read at RUNTIME for the recovery — no transcription);
the 2-parameter FAM registry (A0,A1,A2 / B0,B1,B2 /
rows (r0 4-tuple, r1, r2 const-shifts)); forms(fam,
t1, t2); frames(fam, node, t1, t2) as in §3–§4; the
PRE-REGISTERED literal tables TABS48 (2 families × 8
faces × 25 cells, mechanically transcribed from §3–§4
and frozen at registration). Parts:
- **P48-0:** s(0,0) == 0 for MP1, MP2 — 2 checks.
- **P48-A:** the tables, 11 faces per cell (root_s,
  root_d, 3 nodes × (frame, dim, margin)) × 25 cells ×
  2 families — 550 checks.
- **P48-B:** the census/ray/jet composites (the §6
  assist faces): MP1 5 (child-fires-everywhere; ba
  silent; bb silent; s>0 iff both move; s≡0 on the
  axes); MP2 15 (REAL cone; tie-diagonal branches;
  child drift on the diagonal; 5 widened-ray firings
  (normalized d₂ − d₁ = 1, REAL side); the 5 opposite
  sides None; 2 crossed rays); the jets 11 (R₁-const
  linearity 3 rays × 2 amplitudes; the tie-ray ba ≡ 0;
  the MP1 second-order numerators 2 rays × 2
  amplitudes) — 31 checks.
- **P48-C:** the diagonal recovery — the ENGINE's MP2
  values at (t,t) vs the frozen P47.TABS["MD3"], 8
  faces × 5 t — 40 checks.
- **COUNT CONTRACT: 623**, recounted from the written
  code before the run; the failure-preservation rule
  applies (-runN-CRASH/-FAILED, dated (p48-k) notes).

## 8. Post-run note

**2026-11-19 (p48-1).** Launch #20 (the third hand):
SILENT DEATH — no text response; no retry per the
one-per-chunk discipline; the assist (631/631) the
standing second hand. Registered probe 48 at b0426ee
(the literal tables = this draft's §3–§4 canon,
mechanically transcribed; the frozen probe-47 MD3 TABS
read at runtime). RUN-1: **623/623 ALL PASS** (count
contract 623 == 623 held — the static audit
2 + 550 + 31 + 40 matched; 2.80 s; exit 0; the
predictions UNCORRECTED; no crash/FAILED
files to preserve). The pre-run assist discrepancy
(the crossed-cone margins: the prediction table None vs
the engine's defined-negative values — §4's
disambiguation; the engine right) was fixed BEFORE
this draft was committed; no post-run corrections
needed. The far-corner artifact cell ((−1/2, 1/2):
bb_m = 1 = m(θ₀)) is machine-displayed in the frozen
output exactly as §5 note 1 stated — the per-ray
criterion is the registered reading, and the ray faces
confirm it (5 widened rays strict on the REAL side; 5
opposite sides None; 2 crossed rays None).
