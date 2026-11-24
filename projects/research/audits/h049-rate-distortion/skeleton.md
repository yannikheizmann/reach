# H049-P1 skeleton — the certified bits-vs-error curves: weights vs region complex as the stored code object

Registered 2026-11-23 (embryonic record:
hypotheses/H049-rate-distortion-region-complex.md; scan verdict
SCOPED-NOVEL, NOVELTY-SCAN-LOG 2026-11-23). Bars FROZEN at this
commit; no instrument exists yet. Registration precedes the
probe per the preregistration discipline.

## §1 The unit (§30 rules 21–22)

**Plain-language question:** "A net can be stored as weights or
as its canonical region complex. Quantize either code object to
b bits per entry and the decoded artifact errs from the true
function by a worst-case amount on the box that is computable
EXACTLY, in rational arithmetic, for both arms. What do the two
certified bits-vs-error curves look like on the frozen 9-net
universe — does one code object dominate, or is there a
crossover, and where does the complex become brittle?"
**Goal property:** STORAGE (which artifact to store at a given
certified error budget — the operational core of the storage
goal). **Scale:** toy (the frozen 9-net universe; minutes-class
exact computation). **Decision the outcome changes:** the
storage-artifact choice per error budget; today it is an
assumption, after this unit a measured table.

## §2 Frozen universe (reused verbatim)

The 9 nets of H044's `load_universe()` (executor.py, committed):
nu-1|-7|-2, nu-1|-7|-1, nu-1|-7|-1/2, nu-1|-7|0,
tr-bump-a0-s0, tr-bump-a1-s0, tr-bump-a2-s1, pencil, pencil2.
Box: [-2,2]² (H044's pinned box; poly_area2 convention: box
area-sum = 32). Machinery reused verbatim: H048-P2's
clip_halfplane / poly_area2 / net_cells (joint_cells not needed
— the refinement here is true-cells × decoded-cells), H044's
load_universe.

## §3 The two code objects and the quantizer

- **Dyadic quantizer (both arms, identical):** for entry
  rational q and budget b: q̂ = round_half_up(q·2^b)/2^b, exact
  Fractions. b-ladder FROZEN: b ∈ {1, 2, 3, 4, 6, 8, 12, 16,
  24} ∪ {b_max(arm, net)} where b_max = the smallest b at which
  the arm's quantization is exact (every entry already dyadic).
- **Arm W (weights):** quantize EVERY weight and bias entry of
  the net. Decoded object = the net with quantized entries (a
  PLNN). Certified error: the sup over the box of |f − f̂|,
  computed exactly as the max over the joint refinement (each
  true cell × each decoded net cell, clipped) of the affine
  difference at the refinement polygon's vertices (an affine
  function attains its max of |·| at a convex polygon's
  vertices; exact).
- **Arm C (complex):** the canonical complex = H048-P2
  net_cells output: per cell, (pattern, ORDERED form list
  (a,b,c,keep_pos), affine term (α,β,γ) — the term extracted
  exactly by composing the pattern's active units in Fractions;
  forms are stored AS EXTRACTED from the weights (no rescaling;
  the scale freedom is not exercised — stated honesty point).
  Quantize ONLY numeric entries: the deduplicated wall-form
  triples (a,b,c) and the per-cell term triples (α,β,γ); the
  combinatorial structure (form lists in order, patterns) is
  stored exactly. Decode: per original cell, clip the box by
  its QUANTIZED forms IN ORDER (the P2 convention: s1 forms
  first) → decoded cell; assign the quantized term.
  **Degeneracy rule (binding):** the decoded complex is a
  function only if its cells' exact area-sum = 32 AND no two
  decoded cells overlap (checked by pairwise clipping). Any
  failure at a (net, b) ⇒ that point is reported DEGENERATE —
  the complex cannot be coarsened that far; NEVER repaired,
  NEVER silently accepted. Certified error (when
  non-degenerate): max over true-cell × decoded-cell clipped
  refinements of |term − term̂| affine difference at vertices.

## §4 Bits accounting (FROZEN; both overheads reported)

- Arm W payload bits(b) = (#weight entries + #bias entries)·b.
- Arm C payload bits(b) = (#unique wall forms·3 + #cells·3)·b.
- Structure overhead (b-independent, reported alongside, never
  hidden): Arm W = the architecture (sizes vector, as in
  sources.md's established convention); Arm C STRUCT =
  Σ_cells [(k1+k2) pattern bits + n_forms(cell)·⌈log2(#unique
  walls)⌉]. The headline curve plots error vs payload bits;
  the dominance verdicts are computed BOTH on payload-only and
  payload+STRUCT (the two can differ; both reported).

## §5 Legs (any leg failure = X-H49)

1. **Exactness ceiling:** at b ≥ b_max(arm, net) the arm's
   certified error is EXACTLY 0 (both arms).
2. **Pinned hand control:** pencil, arm C, b = 8: every pencil
   entry is already dyadic ⇒ decoded complex byte-equal to the
   true complex ⇒ error EXACTLY 0; pencil, arm W, b = 8: same.
   The pinned nontrivial control: pencil2, arm C, b = 2: walls
   x∈{-1,0,1} quantize to {-1, 0, 1} EXACTLY; the terms
   (0,0,0),(−1,0,1),(1,0,1) exact at b=2 ⇒ error EXACTLY 0 at
   b=2 as well (a hand-verified row of the table, pinned in
   advance here).
3. **Manufactured degeneracy detector check:** a deliberately
   over-coarsened case (e.g., ν-1|-7|-1/2 at b=1) must either
   land non-degenerate with a certified error or be flagged
   DEGENERATE — the detector must fire on at least one
   manufactured input OR the smoke must construct one
   synthetically (clip test with a shifted wall) and verify
   the flag.
4. **P-DET:** fully deterministic; second pass byte-identical.
5. **Evaluator sanity:** joint-refinement area sums = 32 at
   every evaluated (net, b, arm) leg (coverage before error).

## §6 Bars

- **W-H49 (the decision datum):** for every universe net and
  every b in the ladder, BOTH arms produce certified numbers
  (or an explicit DEGENERATE flag), all §5 legs green, and the
  per-net verdict — complex-fewer-bits-at-every-matched-error,
  weights-fewer, or CROSSOVER(with its exact location) — is
  decidable from the exact table; the storage-artifact
  decision becomes measured. The DIRECTION is the result; no
  direction is assumed in advance.
- **K-H49 (weaken/park):** the table lands but arm C is
  DEGENERATE for a majority of (net, b) rows below the
  exactness ceiling — the complex is brittle under entry
  quantization (combinatorial flips), the comparison lives only
  in a narrow regime; park with the brittleness datum (itself
  decision-relevant: coarsening a stored complex is unsafe;
  weight quantization degrades gracefully).
- **X-H49 (falsifiers):** ANY §5 leg failure; any nonzero error
  at or above an exactness ceiling; any silent acceptance of a
  degenerate decode; any sampled/floating-point number in the
  measurement. Any X ⇒ no adjudication; diagnose first-hand,
  dated amendment, re-smoke, clean re-fire.

## §7 Smoke (before the registered fire)

Run the pencil + pencil2 + ν-1|-7|-1/2 subset at b ∈ {1, 8} +
the §5.3 manufactured detector check. All legs green before the
full ladder fires.

## §8 Outputs

results-h049p1.json (per net: per-b rows for both arms —
payload bits, STRUCT bits, certified error or DEGENERATE,
area-sum checks, timing) + run output. Adjudication
first-hand from the JSON against these frozen bars; one LEDGER
line at booking; commits ≤3 sentences (rule 23).
