# P-N1 — exact cross-layer motif census: does the per-net scheme's exact-form floor already beat the entropy floor? PREREGISTRATION (write-first, frozen BEFORE any run)

Probe lane for `hypotheses/H037-pernet-joint-optimization.md` (REGISTERED
2026-11-22, USER ADDENDUM-2 binding, scan-cleared). All results
PROVISIONAL (§18/§28) until the orchestrator adjudicates. **Both-way bars
frozen below, never shopped; either direction is a clean finding and is
reported honestly.**

**Plain-language question:** do byte-identical duplicate slices — whole
rows/columns/bias vectors repeating across the ENTIRE net, at
architecture-known addresses so nothing is transmitted for order — let a
single trained net be stored as motifs+labels for fewer bytes than the
imported entropy floor at the exact gate? **Goal property: STORAGE. Scale:
the frozen exp-024 trained cohort (36 nets; bars on the 22
certified-nonconstant; the 14 certified-constant nets are the
degenerate-win context, mirroring the H035 fight-set convention).**

## 1. BINDING imports (never re-derived, never recomputed)

1. **Corpus + conventions:** `audits/wp-harness-protocol/executor.py`
   (sha-pinned at load) — rebuild_corpus, quantize_layers, q_b,
   build_ipnet, certified_error, net_params; `results-wph.json` row zero
   (per net: `ent_bytes_b8` — the b=8 entropy floor, err = 0 by the
   imported curve on all 36 nets, verified at smoke; the b=8
   `raw_bytes`; `bytes_star_1_16`).
2. **Const classification:** `results-wpp7.json`
   `classification.const_tags` (the 14; imported, P-CONST-style
   certified_error re-derivation spot-checked at smoke).
3. **The net convention:** rationalized Fractions throughout; the b=8
   quantized tensor is FUNCTION-EXACT (certified err = 0, imported row
   zero; spot-asserted per fight net via certified_error == 0) — so the
   census operates AT THE MATCHED certified-error boundary (0).

## 2. The census (frozen)

- **Tensor:** per net, the b=8-quantized layers `quantize_layers(layers,
  8)` — exact Fractions on the q_8 lattice.
- **Slices (architecture-known addresses, nothing ordered transmitted):**
  every ROW of every weight matrix W_ℓ (ℓ = 0..2), every COLUMN of every
  W_ℓ, and each bias vector b_ℓ. A slice's value = its exact tuple of
  Fractions.
- **Motifs:** the distinct slice values over the WHOLE net (cross-layer:
  grouping is by exact tuple equality; different lengths never collide).
- **g:** the address→motif lookup (identity function; **bits(g) = 0,
  declared** — the structure is architecture-constant).
- **Reconstruction (the exactness certificate):** motifs + labels must
  rebuild the b=8 quantized tensor BYTE-EQUAL (P-RECON, per net). The
  certified function error of the reconstructed net vs the original is
  then the imported b=8 error = 0 — matched boundary, not asserted
  separately.
- **Labels:** per slice, its motif index.
  - **L_ent (PRIMARY):** label bits = Σ_slices −log₂(count(motif)/n_slices)
    (the label surprisal under the uniform-over-motifs model — the honest
    arithmetic-coding price of the motif vocabulary itself).
  - **L_strict (context):** fixed-length labels, ⌈log₂ k⌉ bits per
    slice.
- **Motif bytes:** each distinct length-m motif costs ceil(8·m/8) = m
  bytes — the IMPORTED raw convention (raw_bytes(b) = ceil(b·n_params/8)),
  never re-derived; asserted against the imported b=8 raw_bytes row at
  smoke.
- **L = motif_bytes + label_bytes + 1** (the +1 header byte, the
  member_bytes convention).

## 3. Baseline + bars (frozen)

- **Baseline:** `ent_bytes_b8` (the imported per-weight entropy floor at
  the exact gate). Contexts: b=8 raw_bytes; the minimal-exact-budget
  entropy floor (6 nets have exact gates below b=8 — recorded, not
  barred); headerless (L − 1).
- **W-N1 fires iff L_ent < ent_bytes_b8 on ≥ 8 of the 22** fight nets.
- **K-N1 fires iff L_ent ≥ ent_bytes_b8 on ≥ 15 of the 22.**
- Between: MIXED. Either way the finding is the scheme's EXACT-FORM FLOOR
  (the addendum's expectation: small payoff, mostly degenerate) and gates
  P-N2 (near-duplicate clusters) — a K here does NOT close the lane
  (P-N2/N3/N4 remain queued; a null across ALL FOUR closes it per the
  addendum).
- **Degenerate attribution (context, frozen):** wins on nets where the
  motif count k = 1 (all slices equal) or every winning slice is an
  all-zero row are marked DEGENERATE; the W bar counts them but reports
  the degenerate/nondegenerate split — the honest reading of "the
  dupe/dead machinery so far ran per-level".

## 4. Controls (all must fire; silence = FAIL)

- **P-RECON:** per net, motif+label reconstruction byte-equal to the b=8
  quantized tensor.
- **P-RAWCONV:** the imported b=8 raw_bytes == ceil(8·net_params/8) per
  net (the motif-bytes convention is the imported one).
- **P-B8EXACT:** per fight net, certified_error(original, b=8 quantized)
  == 0 (the matched-boundary claim, first-hand).
- **P-CONST:** certified_error(A, const f(0,0)-net) == 0 reproduces
  EXACTLY the 14 imported const_tags.
- **P-DET:** smoke and production each run twice; byte-identical
  serialization (volatile fields excluded).
- **RED-census:** a corrupted census (one label flipped) must FAIL
  P-RECON.
- **RED-float:** any float on the value path must raise.
- **Determinism + exactness:** all-Fraction value path; floats raise.

## 5. Smoke battery (hand pins, frozen)

- **HC-PN1-A (duplicate net, hand census):** [2,2,1,1],
  W1 = [[1/2,1/2],[1/2,1/2]], b1 = [0,0]; W2 = [[1,1]], b2 = [0];
  W3 = [[1]], b3 = [0] (b=8-exact values). Slices (12): W1 rows
  (1/2,1/2)×2, W1 cols (1/2,1/2)×2, b1 (0,0), W2 row (1,1), W2 cols
  (1)×2, b2 (0), W3 row (1), W3 col (1), b3 (0). Motifs (k=5):
  (1/2,1/2)×4, (0,0)×1, (1,1)×1, (1)×4, (0)×2. Motif bytes = 2+2+2
  +1+1 = 8. Label bits (exact product form 12¹²/(4⁴·1·1·4⁴·2²) =
  2⁶·3¹² ⇒ bits = 6+12·log₂3 ≈ 25.02) ⇒ label_bytes = ceil(25.02/8)
  = 4 (**exact integer-power comparison, never a float**). **L_ent
  = 8+4+1 = 13 bytes**; L_strict = 8 + ceil(12·⌈log₂5⌉/8) + 1 =
  **14**.
- **HC-PN1-B (near-no-duplicate net):** [2,2,1,1],
  W1 = [[1,0],[2,3]], b1 = [4,5]; W2 = [[6,7]], b2 = [8];
  W3 = [[9]], b3 = [10] (all b=8-exact). Slices (12): rows (1,0),
  (2,3); cols (1,2),(0,3); b1 (4,5); W2 row (6,7); W2 cols (6),(7);
  b2 (8); W3 row (9); W3 col (9); b3 (10). k = 11 (only the
  unavoidable 1×1 W3 row=col duplicate). Motif bytes = 6·2+5·1 = 17.
  Label bits = 12¹²/2² = 2²²·3¹² ⇒ 22+12·log₂3 ⇒ bytes = 6. **L_ent
  = 17+6+1 = 24**; L_strict = 17+ceil(12·4/8)+1 = **24**.
- **HC-PN1-C (multiplicity skew pin):** HC-PN1-A's census already
  pins the skew arithmetic (counts 4/1/1/4/2) — the exact
  integer-power label-byte comparison is asserted against both hand
  values above.
- The REDs above; the P-RAWCONV/P-B8EXACT assertions on two named
  imported nets.

## 6. Cost

Seconds-class per net (dictionary grouping over ~50 slices); the full
census over 36 nets + controls is minutes-class at nice 19 — laptop-cheap,
coexists with the heavy slot per policy.

## 7. Output

`results-pn1.json` (compact, one net per line) + `report.md`; wc -l of
the two together ≤ 150 verified before commit.

## §2-amendment — DATED PRE-RUN CORRECTION 2026-11-22 (hand-verification
## caught it BEFORE any run; the §12 pattern)

**Defect:** the frozen §2 charges a label for EVERY slice including
matrix COLUMNS — but columns are derivable from rows (and vice
versa): a column label pays for information the decoder already
has. That inflates L against the scheme and is NOT the exact-form
floor this probe is supposed to be.

**Correction (frozen before any run):**

1. **Transmitted slices = per-matrix CHOSEN-AXIS slices (rows OR
   columns) + the bias vectors.** The non-chosen axis is derived,
   never labeled. The axis choice is exactly the addendum's "the way
   the matrices are presented to g" — an architecture-constant
   presentation choice, made by the optimizer PER NET.
2. **The floor takes the min over all 2³ = 8 axis combinations**
   (3 weight matrices per net at these sizes), sharing the motif
   vocabulary across everything transmitted.
3. **Choice bits charged honestly:** 1 bit per weight matrix (3
   bits) — L is computed in BITS now:
   L_bits = motif_bits (8·Σ len) + label_bits (exact integer form,
   §2 unchanged) + 3 (choice) + 8 (header), L = ceil(L_bits/8).
   (L_strict context same, with fixed-length label bits.)
4. **P-RECON strengthened:** the rebuilt tensor from chosen-axis
   slices + biases alone must be byte-equal to the b=8 quantized
   tensor; the derived axis is asserted consistent (not labeled).
5. **Table-entropy context column added (protects a K verdict from
   the "you overpriced the motif table" objection):** the motif
   table's values entropy-priced under their own empirical
   distribution, reported as context; the BARS stay on the raw-priced
   frozen L (the imported convention).
6. **Hand pins recomputed** (transmitted slices: rows + biases for
   both — with these tensors the row axis is the pinned winner):
   - HC-PN1-A: n = 7 (W1 rows ×2, b1, W2 row, b2, W3 row, b3),
     k = 5, motif_bits = 64, label_bits = log₂(7⁷/2²) ≈ 17.65,
     L_bits = 64+17.65+3+8 → **L_ent = 12 bytes** (L_strict = 12:
     64+21+3+8 = 96 bits exactly).
   - HC-PN1-B: n = 7, all slices distinct, k = 7, motif_bits = 88,
     label_bits = log₂(7⁷) ≈ 19.65, L_bits → **L_ent = 15** (strict
     15). Both axes tie here (all-distinct) — the pin asserts the
     8-combo enumeration returns the tie honestly.
   - HC-PN1-C unchanged in role: the exact integer-power label-bit
     comparison asserted against both hand values.
7. **Batch-noted residual presentation variants** (recorded, never
   barred): whole-matrix flat slices (a degenerate axis case at
   1×1); per-matrix mixed axis; sub-slice blocks (P-N2's territory).

## §2-amendment-2 — DATED PIN CORRECTION 2026-11-22 (the amendment's
## own hand pins were wrong; the smoke caught them BEFORE production)

The §2-amendment asserted "with these tensors the row axis is the
pinned winner" — FALSE for HC-PN1-A: the column presentation wins
(W2's two columns (1),(1) collapse with W3's column into ONE
multiplicity-3 motif). And HC-PN1-B does not tie over all 8 combos
(W2's axis changes the slice count n). The census MACHINERY was
correct; the pins were wrong. Corrected frozen pins (each re-derived
by pencil AND cross-checked against the smoke's machine values; one
further pencil slip caught at the second smoke pass: in the rows
combo b2=(0) and b3=(0) are ONE motif of multiplicity 2, so
D = 2²·2² = 16, not 4 — L_ent = 12 unchanged):

- **HC-PN1-A floor:** L_ent = **10** (winner: any combo with
  W2-cols; 4 combos tie): n = 8, k = 4, motif_bits = 48,
  D = 2²·3³ = 432, Npow = 8⁸, L_strict = 10. Secondary pin — the
  rows-combo census directly: n = 7, k = 5, motif_bits = 64,
  D = 16, Npow = 7⁷, L_ent = 12, L_strict = 12.
- **HC-PN1-B floor:** L_ent = L_strict = **15** (winner: W2-ROWS —
  the W2-cols combo has n = 8, k = 8, motif_bits = 88, L = 16 and
  must NOT be picked); axis_ties = **4** (W1 and W3 axes free).
- **HC-PN1-C:** four integer-power pins — A-floor L_bytes(48, 8⁸,
  432) = 10; A-rows L_bytes(64, 7⁷, 4) = 12; B-floor L_bytes(88,
  7⁷, 1) = 15; B-rejected L_bytes(88, 8⁸, 1) = 16; plus the two
  boundary pins (16 bits → exactly 2 bytes; 17 bits → 3).

## §4 clarification — DATED 2026-11-22 20:14 (P-N1's first
## production pass caught it; verified by scratch)

P-CONST's comparison set is TRAINED-only: the imported const_tags
are the 14 TRAINED-const tags, and 2/9 RANDOM nets are also
functionally constant (rnd-a0-s0, rnd-a0-s2 — first-hand), which
the pre-clarification check wrongly counted as control failures.
Random-cohort consts are context (reported in results), never a
control failure. No bar, baseline, or other control changes.
