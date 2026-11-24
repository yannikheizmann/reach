# exp-013 analysis — 2026-11-16

Run: `python3 run_exp013.py`, 11.9 s wall (M1, CPU-only), exact
Fraction arithmetic. Full data: `results/results.json`.

## Outcome vs pre-registration

| Prediction | Outcome |
|---|---|
| P-1 map (408 points: exact FD path INDEX sets, not just counts) | **408/408 — pass, zero misses** |
| P-2 census (total AND per-w-slice) | **exact**: CI 100, C_I⁰ 25, C_I⁻ 75, C_IIa 28, C_IIb 76, C_III 52, C_III⁰ 13, C_III′ 39; slices 28/7/21/10/30/20/5/15 (w=±1) and 44/11/33/8/16/12/3/9 (w=2) |
| P-3 within-class (30 pairs/class, index-wise) | **240 pairs, 0 bad** |
| P-4 complement correspondence | **10/10 pairs transport exactly** (FD sets, dims, terminals under the dupe-row bit-complement at (0,1), identity elsewhere) |
| P-4 matching gap (exhaustive) | **0 of 24 unit-matching transports per pair** — the correspondence is NOT induced by any (π₁, π₂) |
| P-5 separation | only signature collision = the pre-registered C_III/C_III′ pair; 8 index-wise classes, 7 abstract signatures |
| P-6 function | 408/408 compute σ(x₂) |
| P-7 fingerprint | 408/408 = {0-map, x₂-map} (T-FP uniform) |
| P-8 w-mirror | 136/136 (w = −1 slice ≡ w = 1 slice) |
| P-9 naive (report) | sizes {2, 4, 5, 6, 9, 11, 12} — junk tracks parameter position, not class |

## What is now established

1. **The second phase diagram (M005 §6).** The ν-family's QDADD
   class over the (δ, ν) plane at w ≠ 0: **8 index-wise classes**
   with two NEW wall types beyond the w-family's:
   - the **reader-sign wall ν = 0**: the level-2 row stops reading
     u₂; on it the masked form m₁ vanishes at every s₁ = 0 pattern,
     and the dupe-kink-line argument fails — the **zero-form
     bloom** (t₁ ≠ t₂ paths become full-dim: 1 ↦ 4 paths at (0,1);
     C_I⁰ = 15 and C_III⁰ = 12 paths). The wall splits the
     internal cone (13 | 15 | 12) and the silent side (9 | 12 | 9)
     but NOT the δ > 2|w| regime (C_IIb across all ν ≤ threshold):
     the reader's sign only matters where s₁ = 0 patterns exist or
     the (1,1) parent is cut — a wall-TYPE asymmetry.
   - the **tilted corner wall δ = 2ν + 2|w|** (ν > 0): exp-009's
     |w| > 3/2 law is its ν = 1 slice, exactly as derived.
2. **THE SIGNED-MATCHING GAP (the headline).** C_III (ν > 0) and
   C_III′ (ν < 0) have identical signatures and isomorphic QDADDs
   via the dupe-row bit-complement — but NO unit matching induces
   it (Hamming weight obstruction, verified exhaustively: 0/24
   transports per pair). M005 Prop 2's matching family is therefore
   INCOMPLETE as stated: the correspondence condition requires
   **SIGNED matchings** (per-unit negation data; the depth-2 shadow
   of M003 N1/2.3's bitwise-complement correspondences — though
   strictly more general: here the forms negate only ON THE
   FEASIBLE PATTERNS (the s₁-terms of m₁ don't flip), so this is
   not a global form-negation move either). Recorded as **M005
   Prop 2′** with the ν-family as the motivating specimen.
3. **Constructibility principle: second instance, richer walls.**
   The class map is again locally constant with algebraic walls —
   now including sign walls (codimension-1 in ν, carrying a new
   degenerate mechanism) and a ν-tilted corner wall. Two families,
   three wall types total (edge, corner, sign), one principle.
4. **The bloom classes are genuinely new degenerate strata**: at
   ν = 0 the FD structure GAINS paths (the t₁ ≠ t₂ dupe paths
   become full-dim) — the first instances where the QDADD is LARGER
   than its neighbors on a wall (the naive intuition "walls only
   kill structure" fails).

## Honest notes

- Zero misses again — the second fully-clean pre-registration in a
  row (after exp-012). The hand derivation is a complete case
  analysis (side-trichotomy lemma + vertex method); the run
  verifies at 408 points covering every region and wall type.
- The complement correspondence was PRE-REGISTERED as an expected
  finding (the README's §4 predicted both the correspondence and
  the matching-gap obstruction before the run) — this was a
  designed probe, not a post-hoc observation.
- Scope unchanged: two families, one principle; no claim for
  general architectures. Prop 2′'s admissible-sign characterization
  (which sign patterns admit grade-matching transports in general)
  is NOT attempted.
- The internal-cone pair C_I vs C_I⁻ is NOT a complement pair
  (13 vs 12 paths — structurally distinct), pre-registered and
  confirmed: the complement structure is specific to the silent
  side where the (w, δ)-terms vanish from m₁.
