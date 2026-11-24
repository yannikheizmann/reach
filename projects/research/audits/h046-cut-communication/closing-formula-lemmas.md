# The closing-formula lemmas (H046-P7's proof obligations, written out)

Formal write-up of the three machine-corroborated proof
obligations named in the H046-P7 adjudication (record §"Scope
honesty"): the in-image lift lemma, the chord-growth lemma,
and the aliveness-below-race inequality — plus the soundness
theorem for B\*_net and the honest sharpness side-condition
surfaced by the first writing pass
(scratch-sigma0-side-contacts.py, this directory). Companion
artifacts: h046p7_probe.py (the formula + 14/14 two-sided
razors), h046p7-results.json, the P6 dissection
(h046p6_adjudicate.py). Status: the LEMMAS below are proved
elementarily; SHARPNESS of B\*_net (the "pocketed at
floor(B\*)" razor half) is machine-verified on the corpus, not
proved in general — the one potential sharpness gap is stated
as SIDE-CONDITION S at the end.

Written 2026-11-23. Everything at toy scale, 2-input exact-
Fraction nets, the P1 enumerator's conventions.

## 0. Setup and conventions

A k₁ = 2 net with layer-1 rows (Au, Bu), (Av, Bv), biases Cu,
Cv, **det := Au·Bv − Bu·Av ≠ 0** (non-parallel walls; the
parallel case is §6). Write the layer-1 pre-activation map

  T : (x, y) ↦ (u, v) = (Au·x + Bu·y + Cu, Av·x + Bv·y + Cv),

an invertible affine map (det ≠ 0), with inverse z_of. The
box at scale B is the open square int([-B, B]²); the P1
enumerator realizes cells as closed polygons, and the profile
machinery counts two same-class cells as ONE component only
when they share a boundary piece of POSITIVE LENGTH (point
contacts do not connect — machine convention, confirmed by
the σ⁰-void construction, which is pocketed with its two
cells touching only at the corner).

The four layer-1 chambers of the box are Q11 = {u>0, v>0},
Q10 = {u>0, v≤0}, Q01 = {u≤0, v>0}, Q00 = {u≤0, v≤0} pieces.
A **fingerprint class** σ ∈ {0,1}^{k2} (layer-2 sign pattern,
layer-1 wildcarded) has at most four per-chamber cells:

- **D(σ)** = box ∩ {u>0, v>0} ∩ {sign(pre_j) = σ_j ∀j}, where
  pre_j(u, v) = W2[j][0]·u + W2[j][1]·v + b2[j] (both layer-1
  units pass through on Q11);
- **V(σ)** = box ∩ {v≤0, u ≥ 0} ∩ {u ∈ I_σ}, where I_σ is
  the u-interval {u ≥ 0 : sign(W2[j][0]·u + b2[j]) = σ_j ∀j}
  (unit 2 clamped; unit 1 passes iff u > 0; for u ≤ 0 the
  pattern is forced to σ⁰, see C00);
- **H(σ)** = box ∩ {u≤0, v ≥ 0} ∩ {v ∈ J_σ}, J_σ the
  analogous v-interval;
- **C00(σ)** = box ∩ {u≤0, v≤0}, nonempty as a class-σ cell
  exactly when σ = σ⁰ := (sign(b2[j]))_j (on Q00 both units
  are clamped, so every layer-2 pre-form is the constant b2[j];
  σ⁰_j = 1 iff b2[j] > 0 — the corpus's no-zero-bias property
  (biases ±k/64, k ≥ 1) makes σ⁰ unambiguous).

I_σ and J_σ are intervals by construction: each condition
sign(a·u + b) = s is a half-line in u, and the probe's
side_interval intersects them with [0, ∞) — so I_σ, J_σ ⊆
[0, ∞) always, and the class's strip cells never extend
across u = 0 (resp. v = 0) into the clamped quadrant, where
the pattern is forced to σ⁰. Note lo(I_σ) = 0 is common: it
holds for σ = σ⁰ whenever every j with b2[j] < 0 has
W2[j][0] < 0 (continuity at u = 0⁺ then keeps the weak signs);
the scratch diagnostic found lo(I_σ⁰) = 0 on **14/14** corpus
survivors.

Each class region is CL(σ) = union of its alive cells; the
class **pockets** at scale B iff CL(σ) ∩ box is disconnected
into ≥ 2 positive-area cells with no positive-length contact.

## 1. Lemma A (the contact inventory — the in-image lift,
## corrected)

**(i) Convexity.** Every per-chamber cell is convex: its
image under T is an intersection of open/closed halfplanes in
(u, v) (D: u>0, v>0, and the sign conditions on the affine
pre_j; V: v≤0, u ∈ I_σ, u ≥ 0; H symmetric; C00: u≤0, v≤0),
hence convex in the image plane, and T⁻¹ of a convex set is
convex. Consequently each single cell is connected, and a
class with ≤ 1 alive cell never pockets.

**(ii) The lift identity.** On the wall {v = 0} the Q11-side
forms degenerate to the strip forms:
pre_j(u, 0) = W2[j][0]·u + b2[j] — exactly the form defining
I_σ. Hence

  closure(D(σ)) ∩ {v = 0} ∩ box = preimage of
    {v = 0, u ∈ closure(I_σ) ∩ [0, ∞)} ∩ box,

and likewise on {u = 0} with J_σ for H. This is the corrected
in-image lift: adjacency between the D-cell and a strip cell
is governed by the SAME interval that defines the strip cell
— the P6 error was assuming in-plane adjacency transfers to
the image; the true statement is that the wall trace of D on
{v=0} is exactly closure(I_σ), so the V–D contact is the
CHORD over I_σ and nothing else.

**(iii) The inventory.** With the positive-length convention,
the only possible positive-length contacts between distinct
cells of one class are:

  (a) V–D across {v = 0, u ∈ I_σ, u > 0};
  (b) H–D across {u = 0, v ∈ J_σ, v > 0};
  (c) C00–V across {u = 0, v < 0} (σ = σ⁰ only; needs
      lo(I_σ⁰) = 0);
  (d) C00–H across {v = 0, u < 0} (σ = σ⁰ only; needs
      lo(J_σ⁰) = 0);
  (e) C00–D and V–H: never positive-length — the closures
      meet only at preimage{(0,0)}, a single point.

Proof: work in the image plane, where the class regions are
V(σ) = {v ≤ 0, u ≥ 0, u ∈ I_σ} (a vertical strip segment at or
below the u-axis), H(σ) = {u ≤ 0, v ≥ 0, v ∈ J_σ} (a
horizontal strip segment at or left of the v-axis),
C00 = {u ≤ 0, v ≤ 0} (quadrant), D(σ) = {u > 0, v > 0} ∩
(σ-halfplanes) — each intersected with the box's preimage.
Two cells can share positive-length boundary only on the two
layer-1 wall lines {v = 0} and {u = 0} (elsewhere the
chambers' interiors are disjoint). On {v = 0} the closures
present are: closure(V), with trace {u ∈ closure(I_σ), u ≥ 0};
closure(C00), with the full negative ray {u ≤ 0, v = 0};
closure(H), with the full negative ray {u ≤ 0, v = 0} when
0 ∈ closure(J_σ) — i.e. exactly when lo(J_σ⁰) = 0 for the
σ⁰-class (H's strip extends to u = −∞ within the region
definition, so its trace is the whole ray, not a point);
closure(D), with trace closure(I_σ) ∩ [0, ∞) by the lift
identity (ii) — the strip forms pre_j(u, 0) = W2[j][0]·u +
b2[j]. The positive-length overlaps on this wall are then
exactly: D–V on closure(I_σ) ∩ [0, ∞) (contact (a)), and
C00–H on {u < 0} when lo(J_σ⁰) = 0 (contact (d)) — D–V's
overlap with C00's ray is the single point u = 0, and V–H do
not both touch the wall at any u < 0 (V's u-range is ≥ 0).
The {u = 0} wall is symmetric: D–H on closure(J_σ) ∩ [0, ∞)
(b), C00–V on {v < 0} when lo(I_σ⁰) = 0 (c), corners
otherwise. Cross-wall pairs meet only at preimage{(0,0)}:
C00–D and V–H (contact (e), never positive-length). ∎

**Key domination (used in Lemma C):** the contact pieces (c)
and (d) are preimages of RAYS containing the image point
(0,0): {u = 0, v ≤ 0} ∋ (0,0) and {v = 0, u ≤ 0} ∋ (0,0).
Hence their opening scales satisfy
**m_(c) ≤ B_cross and m_(d) ≤ B_cross**, where
B_cross := L∞(z_of(0, 0)) is the corner-crossing norm — the
preimage of (0,0) belongs to both rays, so the L∞-min over
each ray is at most L∞ of that point.

## 2. Lemma B (chord-growth: the races are finite, exact,
## and monotone)

For a contact piece P (a segment {v = 0, u ∈ [lo, hi]}, a ray
{u = 0, v ≤ 0}, or the corner point), define its **race**
r(P) := min L∞ over z_of(P) — an exact rational: the L∞-norm
is piecewise linear on the line z_of(P) (a genuine line, since
det ≠ 0 makes T⁻¹ nondegenerate), so the min over a segment
sits at an endpoint or an x/y/±-diagonal kink (the four
candidate families in seg_linf_min); over a ray additionally
at t = 0 or such a kink (ray_linf_min); over the corner it is
B_cross itself.

**(i) Finiteness.** z_of(P) is a nonempty segment/ray/point
of a nondegenerate line; L∞ is coercive on it (→ ∞ along the
line), so the min is attained and finite.

**(ii) The opening criterion.** The contact (a) has a
positive-length shared piece inside the box at scale B iff
some point of the OPEN chord {v = 0, u ∈ int(I_σ), u > 0} has
preimage in the open box, iff **B > r(P)** (the min is
attained on the closed piece; the open-box version needs B
strictly above it; boundary-equal cases put the shared piece
on the box boundary, length zero inside). Same for (b)–(d);
(e) never opens.

**(iii) Monotonicity.** The box grows by inclusion in B, and
each contact piece in the box is the preimage ∩ box — so once
a contact is open at B it is open at every B' > B. ∎

This is the chord-growth law of the P6 dissection in exact
form: along each layer-1 wall the shared chord's u-extent
inside the box grows linearly in B (u_max(B) = (469B −
16611)/21248 for s92's V–D chord), and the class pockets
exactly while some chord falls short of the class's trace
interval.

## 3. Lemma C (aliveness-below-race: the pocket window)

For a class σ define the **aliveness scales** a_X := min L∞
over the box-free defining region of cell X (exact, by the
same piecewise-linear argument; region_linf), and B₂(σ) :=
the second-smallest of {a_X : X ∈ {V, H, D, C00}, a_X finite}
(∞ if fewer than two cells ever exist). Define
B_racemax(σ) := max of the races of the contacts (a), (b)
— plus B_cross when σ = σ⁰ (the probe's formula) — over the
cells alive at the scale in question.

**(i) Below B₂: no pocket.** If B ≤ B₂ then at most one cell
of σ is alive at B (a cell is alive at B iff B > its aliveness
scale — same open-box convention); by Lemma A(i) the class
region is a single convex cell or empty — connected.

**(ii) Above B_racemax: no pocket.** If B > B_racemax(σ)
then every contact of the inventory (a)–(d) that can ever open
is open (each contact's race is ≤ the max; for σ = σ⁰ the ray
contacts (c), (d) have races ≤ B_cross by Lemma A's key
domination, and B_cross is in the max). Every alive pair of
cells is then in one component via the contact graph — whose
non-point edges are exactly (a)–(d) — so the class region is
connected. (Contacts (e) never open and never connect.)

**(iii) The window.** A class σ can therefore pocket only at
scales B with B₂(σ) < B ≤ B_racemax(σ). ∎

The probe's closing_formula implements B₂ as the second-
smallest of the computed slot alivenesses and B_racemax as
the max over its race set (raceV over I_σ, raceH over J_σ,
and B_cross for σ⁰), restricted to classes with B₂ <
B_racemax (the never-pocketing exclusion), and
**B\*_net = max over qualifying classes of B_racemax**.

## 4. Theorem (soundness of B\*_net)

For a k₁ = 2 net with det ≠ 0 and not both-void (the σ⁰-void
scope exclusion of the probe — see §5), the net is pocket-free
at every scale B > B\*_net, and B\*_net is an exact upper
bound on the closing scale: every pocket heals by
floor(B\*)+1 at the latest.

Proof. By Lemma C a class σ can pocket only on
(B₂(σ), B_racemax(σ)], and B_racemax(σ) ≤ B\*_net for every
qualifying class by the definition of the max (non-qualifying
classes have B₂ ≥ B_racemax and never pocket, also by Lemma
C). At B > B\*_net ≥ B_racemax(σ) the window is exhausted for
every class — no class can pocket. (With the profile
machinery's closed-cell convention the boundary case
B = B\*_net itself is covered when B\* is not an integer by
the floor/ceil razor convention; the 14/14 razors machine-
verified the boundary behavior on the corpus under the
machinery's own convention.) ∎

## 5. Scope exclusions (both machine-confirmed)

- **Both-void (σ⁰ killed on both strips):** some j has
  b2[j] = 0 with W2[j][0] > 0 (kills V(σ⁰): the form is
  u-positive on the whole strip, so I_σ⁰ = ∅) and some j′
  with b2[j′] = 0, W2[j′][1] > 0 (kills H(σ⁰)). The σ⁰ class
  then has cells {C00, D} meeting only at the corner —
  contact (e) — so it pockets at EVERY scale: permanent. The
  formula's exclusion fired on exactly the P7 void
  construction. (Corpus nets never have b2 = 0 — the
  ±k/64, k ≥ 1 rule — so this is a constructed-only scope.)
- **Parallel walls (det = 0):** u, v are then both affine in
  a single linear functional ℓ of (x, y); every class's
  per-chamber ℓ-interval is box-INDEPENDENT (the box only
  truncates the strip at its ends), so a pocket arising from
  non-chaining intervals never heals — the P7 L2 parallel
  construction, permanent at 2 and 10⁶. The chord-growth
  mechanism degenerates: the "chords" are ℓ-constant.

## 6. SIDE-CONDITION S (sharpness — the honest open edge)

Soundness (§4) uses only B_cross ≥ m_(c), m_(d). SHARPNESS —
the razor half "pocketed at floor(B\*)" — requires B\*_net to
be exactly the LAST contact scale among pocket-relevant
classes. The one place the formula can overestimate: a σ⁰
class whose binding contact is a ray (c)/(d) with race
m < B_cross while B_cross is the class's B_racemax — the
formula then waits for the corner when the ray opened earlier.
The scratch diagnostic (scratch-sigma0-side-contacts.py,
2026-11-23) shows the ENABLER is ubiquitous (lo(I_σ⁰) = 0 on
14/14 corpus survivors) but the overestimate never binds on
the corpus: all 14 two-sided razors passed, i.e., every net
was still pocketed at floor(B\*) — so on every corpus net the
argmax class's binding contact was a genuine chord race (or
the corner itself), not an early ray. The general sharpness
lemma therefore remains MACHINE-VERIFIED, NOT PROVED; the
per-net sharpness check is computable (compare m_(c), m_(d)
against B_racemax whenever a σ⁰ class argmaxes) and is
recorded as the formula's one open side obligation. A
constructed counterexample net (σ⁰ class, ray-dominated
closing) would demote sharpness to "sound upper bound only"
without touching the three-tier law's qualitative tiers.

## 7. Cross-references

- The P6 dissection and the s92 razor (B\* = 1941257/16415):
  hypotheses/H046-cut-communication-region-index.md, P6/P7
  sections; h046p6_adjudicate.py.
- The formula: h046p7_probe.py §"the closing formula" —
  this document proves exactly the three obligations named in
  the P7 adjudication's scope-honesty paragraph, plus the
  domination fact that repairs the σ⁰ side-contact gap the
  first writing pass surfaced.
- The P8 permanence lemma (tier 3) is proved in the P8
  registration (the monotonicity lemma); nothing here depends
  on it.
