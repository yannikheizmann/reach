# H057-P1 skeleton — the certified corruption-damage geometry
# census: damage-set area × sup-magnitude per corruption class
# per storage format

Registered 2026-11-23 (embryonic record:
hypotheses/H057-certified-corruption-damage-geometry.md;
scan verdict SCOPED-NOVEL, NOVELTY-SCAN-LOG 2026-11-23, batch 3
record 3 of 3). Bars FROZEN at this commit; no instrument
exists yet. Registration precedes the probe per the
preregistration discipline. Fires BEHIND the heavy queue.

## §0 Registration-time design findings (dated, pre-instrument,
## never silent — the hand-verification pass that preceded this
## freeze)

1. **The corruption model must be a MAGNITUDE LADDER, not a
   fixed ulp.** Bit-flips hit HIGH bits too (the 2024–26
   defense literature's exponent-bit datum), so a fixed
   ±2^-p step would measure only the benign tail. Frozen
   model: each stored constant c → c ± 2^k for
   k ∈ {−8, −4, 0, 4} — from ulp-class to high-bit-class —
   the SAME absolute ladder applied to BOTH formats' constants
   (matched corruption semantics).
2. **The naive "dense damage is global" is FALSE in general,
   and the census measures the true taxonomy instead of
   assuming it.** A dense layer-1 weight corruption changes f
   only inside the corrupted unit's ACTIVE region (~half the
   box); a layer-2 weight's damage is contained in its unit's
   active region (a sub-region); an output-bias corruption
   shifts f everywhere (damage area = the whole box). The
   dense side has its own damage classes — ACTIVE-REGION
   (contained but large), BIAS-GLOBAL (area = box). The
   comparative law is then an honest measured statement, not
   a slogan.
3. **The region side's containment is theorem-side.** A TERM
   corruption's damage set is provably ⊆ the corrupted cell
   (all other cells' terms are untouched); a PHANTOM-wall
   corruption has provably ZERO function damage (the
   function-invisibility theorem — the same theorem class as
   H056-P1 §0.2); a KINK-wall corruption's damage is the
   mislocation band (the measured part: area scaling ~
   step × wall length). These are verified per instance,
   never assumed.
4. **Damage sets are exactly computable — no sampling.**
   Both f_true and f_corrupted are PL on small convex-cell
   complexes; the damage set {f_c ≠ f_t} is a finite union of
   convex polygon pieces: overlay via pairwise convex-cell
   intersection (the clip_halfplane machinery), exact areas by
   poly_area2, sup-magnitude at the refinement's vertices
   (a PL max is attained at vertices). Certified area and
   sup-magnitude for every (format, constant, scale, sign).

## §1 The unit (§30 rules 21–22)

**Plain-language question:** "When one stored constant
corrupts at a given magnitude, WHERE does the represented
function break — is the region form's damage contained in one
cell or a thin band while the dense form's damage spreads
across its active region or the whole box — and which
constants are catastrophic in each format?" **Goal property:**
STORAGE (the format choice for unreliable media + per-constant
criticality flags for selective ECC). **Scale:** TOY (the
frozen 9-net universe, exact rationals; the census is
minutes-to-tens-of-minutes class). **Decision the outcome
changes:** which representation to persist where bit-rot is
expected, and which stored constants get integrity protection
(the criticality flag lists per format).

## §2 Frozen universe and machinery (reused verbatim)

The 9 nets of H044's `load_universe()` (loader 0eef35b).
Region artifacts: `net_cells` + `cell_terms` exactly as
stored (H049). Dense artifacts: the layer parameter tuples.
Damage overlay: pairwise convex-cell intersection via
clip_halfplane; exact areas via poly_area2; exact PL
sup-magnitude at overlay vertices + box corners. All
Fraction arithmetic.

## §3 The frozen corruption census

- **Region format constants:** every stored wall form
  (a, b, c) and every cell term (t0, t1, t2) — each corrupted
  independently.
- **Dense format constants:** every weight and bias in
  (W1,b1),(W2,b2),(W3,b3) — each corrupted independently.
- **Corruption:** c → c ± 2^k, k ∈ {−8, −4, 0, 4}.
- **Per (format, constant, k, sign) measured:** damage-set
  area (exact), damage sup-magnitude (exact), damage bill =
  area × sup-magnitude, and the CLASS label from the frozen
  taxonomy below. Both signs enumerated; no constant silently
  skipped (the full census grid present).
- **Frozen taxonomy:** REGION: R1 term-corruption (theorem:
  damage ⊆ the corrupted cell), R2 kink-wall corruption
  (predicted: banded — area ≲ step × wall length), R3
  phantom-wall corruption (theorem: damage = 0), R4
  form-degenerate corruption (a or b corrupted on a wall —
  re-classified at measurement if the behavior differs).
  DENSE: D1 active-region corruption (weight whose unit is
  active on a sub-region — damage ⊆ the active region,
  measured), D2 bias-global (output bias: damage area = the
  box), D3 dead-unit corruption (zero-weight constants — the
  a0-s0 dead unit: its bias corruption births/kills a wall
  globally). An instance classifiable as neither ⇒ X-H57
  (diagnose first, dated amendment — never silent absorption).

## §4 The measured quantities (FROZEN)

Per format: the per-constant criticality list (sorted by
damage bill at each scale), the class-tally table, and the
class-conditioned damage-area/sup-magnitude distributions.
The comparative table at matched (k, sign): region
term-corruption damage area vs the dense damage-area
distribution (the honest comparison is class-conditioned,
never pooled across classes).

## §5 Legs (any leg failure = X-H57)

1. **S0 exact-consistency gate** (the H052-P1 idiom, incl.
   area sums 32 per net).
2. **Hand-pinned pencil damage sets:** (i) one term
   corruption — damage set hand-recomputed (the cell minus
   the agreement line), area byte-exact; (ii) the output-bias
   corruption — damage area = 32 exactly; (iii) one
   kink-wall corruption at k = −8 — the band area
   hand-recomputed. Battery asserts byte-exact.
3. **RED phantom-wall control:** a phantom-wall corruption
   (the H052/H054 phantom instances) MUST show damage = 0
   (the §0.3 theorem's empirical leg; a nonzero damage
   falsifies the theorem ⇒ X, diagnose first).
4. **Containment verification:** every R1 instance's damage
   set verified ⊆ its cell (the overlay's cells all lie
   inside the corrupted cell); every R3 instance verified
   zero.
5. **Taxonomy closure:** every census instance classified;
   an unclassifiable instance ⇒ X-H57.
6. **Ground-truth float-freedom** + **completeness** (the
   full census grid present, both signs, all scales) +
   **P-DET** (two passes byte-identical).

## §6 Bars

- **W-H57 (the decision datum):** the census lands with all
  legs green AND the representation-structured damage law
  confirms: (i) every R1 instance contained (area ≤ its cell
  area at every scale) — verified, not assumed; (ii) every R2
  instance banded with area ≤ C·(wall length)·2^k for the
  measured C (the linear-scaling law across the ladder);
  (iii) every R3 instance zero-damage (the phantom theorem);
  (iv) the dense classes measured and named with the
  D2-global class at area = 32 and the D1 class contained in
  the active region; (v) at matched scale the class-
  conditioned comparison shows region term-corruption damage
  strictly contained while the majority of dense constants'
  damage areas exceed the largest cell. The deliverable: the
  per-constant criticality flag lists per format (the
  ECC-protection priority) + the storage-format census
  (region form's damage is structured and local in the term
  class, banded in the wall class; the dense form's damage is
  active-region or global).
- **K-H57 (the honest null):** the class-conditioned damage
  geometries show NO representation structure (region wall
  corruptions not banded, or dense corruptions not exceeding
  contained scale at matched corruption) ⇒ the naive
  "region-local vs dense-global" slogan is refuted in its
  interesting direction; the census tables are the
  deliverable; the storage-format decision keeps both
  formats with per-constant flags only. Park with the table.
- **X-H57 (falsifiers):** ANY §5 leg failure; any float; any
  silently skipped constant, scale, or sign; any
  unclassifiable instance absorbed silently; any post-freeze
  change of the corruption ladder, taxonomy, or overlay
  method without a dated amendment.

## §7 Smoke (before the registered fire)

pencil + tr-bump-a0-s0 at k ∈ {−8, 0}: the S0 gate; the three
hand-pinned pencil damage sets; the RED phantom-wall control
(zero damage); the containment verification on both nets; the
taxonomy closure on the subset; P-DET two passes on the
subset.

## §8 Outputs

results-h057p1.json (per format × net: the full census grid —
constant, k, sign, area, sup-mag, bill, class — plus the
criticality lists, class tallies, comparative table, leg
results, P-DET flag) + run output. Adjudication first-hand
from the JSON against these frozen bars; one LEDGER line at
booking; commit message ≤ 3 sentences (rule 23).
Minutes-to-tens-of-minutes class CPU; fires BEHIND the heavy
queue, nice 19. The trained-scale leg (real nets' constant
criticality) is the user-gated follow-up.

## §9 AMENDMENT-1 (2026-11-24, pre-instrument, GOVERNING —
## filed at executor-authoring time, before any smoke or fire)

Authoring the executor against the ACTUAL stored format
verified what the freeze could not: wall forms are stored
PER CELL, duplicated across adjacent cells at derivation
scale — there is NO wall table (H049 net_cells / H052
Artifact, commits 0eef35b / 6638730). Consequences, all
dated here and governing from now:

1. **Per-occurrence semantics confirmed; single-constant
   wall corruption makes the complex INCONSISTENT.** The two
   adjacent cells' stored copies of a shared wall diverge
   under any one-occurrence corruption. The damage measure
   is therefore a THREE-COLUMN decomposition, all exact:
   VALUE damage (area uniquely covered with term ≠ f_true,
   with sup-magnitude), AVAILABILITY damage (area covered by
   NO cell — the artifact computes nothing), AMBIGUITY
   damage (area covered by ≥2 cells with DISAGREEING terms
   — the artifact is ill-defined there); multi-coverage with
   AGREEING terms is an AMBIGUITY-OK integrity flag, not
   damage.
2. **The R3 phantom theorem is thereby SCOPED, not
   weakened.** A per-occurrence phantom-wall corruption has
   VALUE damage exactly 0 (theorem, verified per instance)
   but NONZERO band-scale availability/ambiguity-ok area —
   one sign retracts into a hole, the other overlaps the
   equal-term neighbor. The RED leg is re-frozen: phantom
   per-occurrence instances must show value damage 0 AND
   the one-sided hole/agree structure; a phantom instance
   with VALUE damage > 0 falsifies the theorem ⇒ X-H57,
   diagnose first.
3. **NEW CLASS R5 — COHERENT-WALL corruption (added,
   nothing dropped): the wall-table serialization's failure
   model.** Each unique wall (canonical integer form,
   sign-fixed) is ONE stored constant; corrupting it moves
   every scale-copy coherently (a, b unchanged;
   c_copy → c_copy + λ_copy·(±2^k)). The complex stays
   consistent — predicted and measured: no holes, no
   ambiguity — so a kink wall gives a pure VALUE band and a
   phantom wall gives TOTAL damage exactly 0: the strong
   zero-damage theorem holds only in the coherent model.
   R5 measures whether a wall-table serialization is
   strictly more corruption-robust than per-cell storage —
   a serialization-design datum for the artifact spec.
4. **Classification rules frozen.** R1 = term corruptions
   (every cell, zero-area cells included — damage 0 there,
   recorded). R2/R3 = c-corruptions, kink vs
   phantom/inert by the touching-cells rule: positive-area
   cells sharing a positive-length boundary with the wall's
   line, grouped by side; ≥2 distinct terms across sides ⇒
   R2 (kink), else R3 (phantom/inert; degenerate (0,0,c)
   forms are value-flat ⇒ R3). R4 = a- or b-coefficient
   corruptions (per the freeze, including degenerate forms
   birthing lines). R5 = coherent (kink/phantom sub-labels
   via the same touching rule).
5. **Dense taxonomy sharpened.** D2 = the output bias b3.
   D3 = the corrupted constant's unit is NEVER ACTIVE on
   the box in the true net (no positive-area cell with the
   unit's activation bit; computed exactly from the true
   cells' patterns), split D3a (input-side W1/b1/W2/b2 —
   corruption births/kills structure) vs D3b (output-side
   W3 — provably zero damage: dead-unit output constants
   need no ECC). D1 = everything else.
6. **Bill and criticality conventions.** bill = value_area
   × value_sup; availability/ambiguity damages are areas.
   Per-constant criticality flag = ANY column damaged at
   ANY (k, sign); ECC priority = ascending smallest-damaging
   k, then descending bill. Wall length for the band law =
   the L∞ chord length of the old line in the box (exact
   rational; the linear-scaling law is the upper bound
   area ≤ C·chord·2^k with C the measured max ratio;
   saturation at large k stays within the bound).
7. **Census-grid honesty.** Region: every stored form
   occurrence (per cell, per form — duplicate stored copies
   of one wall and zero-area cells' forms are all real
   stored constants) × coefficients {a,b,c} × the 4-scale
   ladder × both signs. Dense: every weight and bias × the
   same ladder. The smoke's measured cost re-estimates §8's
   runtime honestly (dated here if exceeded).

Adjudication reading (bars unchanged in decision content):
W-H57 (iii) applies to per-occurrence R3 on the VALUE
column and to R5-phantom on the TOTAL; W-H57 (ii) banding
is on the TOTAL columns; K-H57's structure reading is
class- and column-conditioned. All other §5 legs stand.

8. **AUTHORING NOTE (2026-11-24 ~05:40 CET, pre-instrument —
   executor-authoring findings, filed BEFORE any smoke or fire;
   supplements items 1–7, governs their implementation):**
   (a) **R5 wall-table content rule.** A wall-table serialization
   stores geometric walls — forms with (a, b) ≠ (0,0), grouped by
   canonical primitive integer form. Degenerate (0,0,c) forms carry
   no line and are NOT wall-table constants: they stay per-cell
   constants in both serializations and are covered exhaustively by
   the per-occurrence R3 census (item 4's degenerate rule). R5
   therefore enumerates canonical walls with (a,b) ≠ (0,0) only.
   (b) **D1 containment is MEASURED, never asserted.** The battery
   computes, per dense instance, both the row-unit and (for W2
   weights) the column-unit true-pattern containment readings over
   the damaged joint cells. Design-time analysis predicts the
   skeleton §0.2 wording is loose for layer-2 constants: a W2[i][j]
   corruption's damage is contained in the COLUMN unit j's active
   region (the wake region ⊆ {h1_j > 0}), and a b2[i] corruption of
   a live unit wakes/kills along a WALL BAND of pre_2,i = 0 —
   contained in neither unit's active region. The census measures
   all three behaviors; the W-bar (iv) reading at adjudication is
   class- and reading-conditioned. Asserting the naive containment
   would assume the result (the H054 max-jump lesson, applied).
   (c) **The per-cell DUPLICATE-COPY MASKING law (pencil,
   hand-derived at authoring).** A cell's stored form list can
   contain SEVERAL copies of the same wall (the pencil's cells
   store the wall x = y two and four times). Under the ∧
   reconstruction semantics, a single-occurrence corruption that
   LOOSENS the copy's halfplane is MASKED by the uncorrupted
   duplicates (new = ∧(moved, unmoved copies) = orig — all damage
   columns exactly 0), while a TIGHTENING corruption binds the cell
   harder and produces the band as an AVAILABILITY hole. The
   frozen hand-pins are therefore sign-sharp: pencil cell0 form0
   c at k=−8 sign+ (tighten) ⇒ hole = 2047/65536 (2×-shoelace
   units, hand-derived by exact integration of the diagonal strip
   ∫(4+u)du), and sign− (loosen) ⇒ ALL columns 0 (masked);
   pencil cell1 form0 c at k=−8 sign− ⇒ hole = 2047/65536, sign+ ⇒
   masked. Duplicate per-cell wall copies are thus measured as
   FREE single-occurrence fault tolerance for the loosening
   direction — a representation-structure datum the census
   surfaces, not an assumption it encodes.
   (d) **Units convention.** All areas in the record and pins are
   2×-shoelace (poly_area2) units — box = 32 — matching §5.2(ii)'s
   frozen "area = 32 exactly".

9. **AMENDMENT-2 (2026-11-24 ~06:20 CET, pre-registered-fire —
   filed after the first full-fire attempt was killed at the
   20-minute tool boundary with NO results written and NOTHING
   adjudicated; all findings below are first-hand from the killed
   run's progress file + timed diagnostics).**
   (a) **CORRIDOR SCOPING of item 3.** The claims "the complex
   stays consistent" and "a phantom wall gives TOTAL damage
   exactly 0" are TRUE exactly when the coherent move stays
   within the wall's CORRIDOR (bounded by the box and the
   nearest structure the swept line can cross); they are FALSE
   for moves that sweep past it. Measured first-hand: pencil2
   wall (1,0,−1) at k=+4 (step 16 on a width-4 box):
   INCONSISTENT, hole 8 + value 8; ν-net INERT wall (1,0,−7)
   (line x=7 outside the box, ZERO touching cells — its copies
   are tautologies) at k=+4: the sweep moves the line to x=−9,
   deleting a cell — hole 16. At k ∈ {−8,−4,0} every measured
   instance of both nets is consistent with total damage 0.
   (b) **The R5-phantom TOTAL-zero theorem is RE-FROZEN as:
   CONSISTENT R5-phantom instances have TOTAL damage exactly 0**
   (verified per instance; a violation is still X-H57).
   INCONSISTENT phantom instances record their damage as the
   SWEEP DATUM — a step-conditioned robustness failure that
   feeds K-H57's structure reading: the wall-table
   serialization is strictly more corruption-robust than
   per-cell storage exactly for corruption steps below the
   corridor width; at sweep steps it deletes cells. Adjudication
   reading updated accordingly: W-H57 (iii)'s R5-phantom leg
   applies to consistent instances; sweep datums are K-reading
   structure. Bars' decision content unchanged.
   (c) **Inert/external walls** (zero touching cells) are
   measured like any wall: small-step total 0 and sweep
   deletions are both part of the record (the ν-net wall is
   the registered example).
   (d) **Battery additions (governing, with §7):** ν-net
   nu-1|-7|-1 wall (1,0,−7): k=+4 s=+ ⇒ inconsistent, hole 16,
   amb 0, val 0, NO check-fail; k=0 s=+ ⇒ consistent, TOTAL 0.
   ν-net wall (0,1,0) k=0 s=+ ⇒ consistent, hole 0, amb 0,
   val 8 — the band law EXACT: chord 4 × step 1 = 8 (2×-area
   units). pencil2 wall (1,0,−1) k=+4 s=+ ⇒ inconsistent,
   hole 8, val 8.
   (e) **Implementation note (bounded general path).** The
   inconsistent-path three-column decomposition is implemented
   as a bounded algorithm: multi-cover regions from PAIRWISE
   changed-cell overlaps with canonical-pair deduplication (a
   multi-cover piece is accepted only from the pair of the two
   smallest covered changed cells) refined against remaining
   changed cells and the unchanged cells; single-changed-cover
   regions and holes by sequential subtraction. Exact, same
   columns, no refinement branching. Reason: the recursive
   refinement version exploded on tr-bump-a1-s0's 16-copy
   walls at k=4 (>5 min on one wall, first-hand timed); the
   smoke brute validation (fast path == general path) still
   governs.
   (f) **CORRECTION (2026-11-24 ~06:50 CET, same boundary, still
   pre-registered-fire, nothing adjudicated):** the numeric
   examples in (a)/(d) were first computed by the pre-v2 general
   path, which UNDERCOUNTED multi-cell holes (first-hand: ν-net
   16 vs the hand-derived 32; pencil2 hole 8 vs the true 16).
   Hand re-derivation from the definitions: the ν-net wall
   (1,0,−7) stores its tautological copy {x ≤ 7} in BOTH cells
   (λ=+1 each) — the k=+4 sweep to {x ≤ −9} kills BOTH cells,
   so hole = 32 = the ENTIRE BOX (not 16). pencil2 wall
   (1,0,−1): five copies, all four cells changed; cells 0–2 die
   ({x ≤ −1} → {x ≤ −17}), cell 3's two copies LOOSEN
   ({x ≥ −1} → {x ≥ −15}) so its new polygon (area 16, 2×
   units) covers 8 of the 24 dead area ⇒ hole = 16, value
   damage 8 (spill into the disagreeing dead territories), amb 0.
   The battery pins in (d) are corrected to these hand-verified
   values; the v2 bounded path must reproduce them exactly.
   The corridor-scoping CLAIMS of (a)–(c) are unchanged — only
   the example numbers were wrong.  The battery pins catching
   this is the pin discipline working: the |M|=1 brute
   validation cannot see multi-cell hole bugs.
   (g) **R5 NO-OVERLAP THEOREM (2026-11-24 ~07:10 CET, same
   boundary, pre-registered-fire; discovered while bounding the
   v2 general path after it too stalled on tr-bump-a1-s0's
   16-copy walls at k=4).** For a coherent single-wall
   corruption in which ALL copies of the wall share one scale
   lambda (uniform-lambda walls): (i) two changed cells on
   OPPOSITE sides of the wall never overlap — their moved
   copies are complementary halfplanes of the SAME new line
   (c + lambda*delta on both); (ii) two changed cells on the
   SAME side differ in some other unit bit b, and the b-wall's
   copy is stored in both with opposite keep_pos (if the
   b-form were identically zero, no cell with s_b = 1 could
   exist), so they stay separated by an UNMOVED wall; (iii) a
   changed cell can never reach unchanged territory (an s1
   wall is stored by every cell, so unchanged is empty; an
   s2 wall's copies exist exactly in the cells of one s1
   region, and the extender keeps all its s1-wall copies, so
   it stays inside that s1 region, which contains no unchanged
   cell).  Consequence: for uniform-lambda walls, R5 damage
   is holes + unique-coverage value ONLY — ambiguity damage
   and the agree flag are identically 0 — and the three-column
   decomposition is computable by SEQUENTIAL subtraction
   alone.  The battery/census VERIFIES the theorem per
   instance: a changed-x-changed overlap on a uniform-lambda
   wall falsifies it => X-H57, diagnose first.  MIXED-lambda
   walls (the same line stored at different derivation
   scales — e.g. an s1 form and a differently scaled composed
   s2 form canonicalizing together) are outside the theorem:
   their copies move by different amounts, overlaps are
   possible, and the bounded pairwise+dedupe refinement runs
   for them (rare; detected per wall from the lambda set).
