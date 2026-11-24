# E27 audit — M007-wall-taxonomy.md §6.7 (λ8): root-shape dichotomy + corner closure

Target: the (λ8) block only, at lines 2514–2645 of `math/notes/M007-wall-taxonomy.md` ((λ8c) ends at 2645; (λ9) begins 2647). Registrations verified by targeted greps only. [Line refs updated: the note gained 27 lines above the block between the first read and this write; block content itself is unchanged, and (λ1)/(λ2a)/(λ4)/(λ7c) registration lines are unshifted.]

## 1. (λ8a)(i) — point-or-segment dichotomy of the argmax locus

Verdict: **SOUND.**
min(σ_aA⁰, σ_bB⁰) is the min of two affine functions, hence concave; the argmax set of a concave function over a convex set is convex (confirmed by the note's self-audit, lines 2563–2568); a convex subset of R² is a point, a segment, or 2-dimensional. 2-dim is excluded by (iii) (lines 2560–2562): an interior point of a 2-dim locus L has a ball around it inside L ⊆ the region, so it is an interior point of the region, where nondegeneracy of both affine entries forces both entries > 0, giving min > 0 and s(θ₀) > 0 — contradicting s(θ₀) = 0. Registered argument matches the required chain exactly. Cosmetic only (no logical effect): (iii) writes R_M(θ₀) where the statement uses R_{M′}(θ₀) — same region intended.

## 2. (λ8a)(ii) — segment in one pair-edge line; supporting line / proportional wall

Verdict: **SOUND** (registered at lines 2526–2537).
The locus segment is a nondegenerate straight segment in the union of the two non-parallel edge lines (on the locus min = 0, so each point has an entry = 0); a segment not contained in either line meets each in ≤ 1 point (≤ 2 total), so it lies in one edge line, other entry ≥ 0 there and > 0 except possibly at the apex (non-proportional pair). Wedge interior is globally excluded from R_{M′}(θ₀) (an interior witness would give s(θ₀) > 0, per the note's parenthetical); the edge line is supporting along L (a far-side region point with the other entry < 0 would, by convexity, connect to a locus point with other entry > 0 across the wedge interior inside R — contradiction), and the responsible entry (active affine constraint vanishing on ≥ 2 points of the segment, hence on the whole line; affine forms vanishing on a fixed line form a 1-dim space, per the self-audit) is proportional to the edge form, sign fixed by the side R occupies. The note compresses the convexity sub-step but its stated inputs make it valid.

## 3. (λ8b) ingredient chain (lines 2570–2599) and whether the conclusion follows

- (λ1) first-order law at a corner (min/max flip): **found**, line 2185, "*(λ1) First-order law at a corner (PROVED, hand; matrix data, ...)*" — registered PROVED. Yes.
- Wall-segment argument: **proved inline** in (λ8b) step (2), lines 2578–2585 (witness q has both entries > 0; continuity along each wall through q keeps them > 0, so R(t) contains wall segments through q). Self-contained. Yes.
- I4-q: **found**, line 2470, "**(λ7c) Corollary I4-q (PROVED)**" (the (λ7c) quadratic-constant depth-1-slice bridge cited at lines 2586–2587). Yes.
- Lemma λ (corner-apex vacuity/trichotomy): **found**, line 2322, "*(λ4) Lemma λ (k = 0 corner-apex vacuity firing; PROVED, ...)*". Yes.
- Auxiliaries: (λ2a) at line 2233 (PROVED); Prop F1 (stratum decomposition, dim = max) registered PROVED at line 526.

Conclusion follows: **yes.** Step (1) uses (λ1)+(λ2a) to force a first-order moving corner with rigid tracking (a fixed pinned corner gives s ≡ 0, contradicting (β) positivity near θ₀); step (2) turns that positivity into non-constant root dim and, via F1, a non-locally-constant k = 1 branch; step (3) applies I4-q (via (λ7c)) to get a firing k = 0 child; step (4) identifies its θ₀-point as the corner apex (both wall-values 0) so Lemma λ's double-vacuity fires it unless pinned, and pinned contradicts (β). Each link's output is the next link's input, so the assembled conclusion — every d = 2 clean matrix (β) with a corner-clamped point locus fires at depth ≤ 2 — follows.

## 4. Bracket 2026-11-19 at (λ8a)(ii) — third point-locus type (apex-tangency graze)

Verdict: **PRESENT + reasoning SOUND** (bracket at lines 2544–2559).
The bracket is dated 2026-11-19, references (λ11) (probe 14, family T), declares the two-type enumeration INCOMPLETE, adds the third type (apex on ONE wall in its relative interior, wedge cone ENTIRELY on the far side — the apex-tangency graze), preserves the original text, and notes the main point-or-segment claim is unaffected. Reasoning check: with a single containing wall, the region is locally a half-disk on the region side near p; a straddling cone would put an edge ray on the region side, and points near p on that ray (one entry = 0, other > 0, min = 0 = the argmax value) would lie in the locus — a segment locus, contradiction. Hence a one-wall point locus forces the full far-side cone. The "single containing wall" hypothesis licenses the local half-disk picture (≥ 2 walls is the already-enumerated wall-corner type). Sound.

---

**Overall: steps 1–3 SOUND; step 4 bracket PRESENT with SOUND reasoning.**
