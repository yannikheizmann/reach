# H057 — The certified corruption-damage geometry of representations (embryonic; scan verdict SCOPED-NOVEL)

**Status:** P1 REGISTERED (skeleton frozen 2026-11-23,
audits/h057-corruption-damage-geometry/skeleton.md — bars
before instrument; the embryonic record and scan stand as
registered; see the P1 registration section at the tail). Family: FAULT TOLERANCE / error
containment — OUTSIDE the exact-representation family (§28
rule 14; the currency is certified damage geometry, not a new
exact representation). Rule-16a scan LANDED 2026-11-23
(queries phrased from the claim; abstracts verified
first-hand): verdict **SCOPED-NOVEL** — the 2024–2026
bit-flip defense literature is very active but ALL of it
takes the dense parameter form as the storage substrate and
defends it at the weight level: BitFlipScope 2025
(arXiv:2512.22174, localization + recovery in LLMs),
WeightSentry 2025 (per-weight range checks), DeepNcode 2024
(arXiv:2405.13891, binary-code protection for quantized
weights), SAVE (USENIX ATC 2025, runtime inference
verification), FlipGuard (EMNLP 2025), SAR 2024
(sharpness-aware training-time robustness), BLINK 2026
(BN-integrity checkpoints). The certified comparison of WHERE
THE REPRESENTED FUNCTION breaks — damage-set geometry per
storage format for the SAME function at matched corruption —
is unoccupied. NOVELTY-SCAN-LOG entry booked alongside this
record.

## Plain-language question (§30 rule 22)

**"When one stored constant corrupts, does the region form
break the represented function only locally (inside one
cell) while the dense form breaks it everywhere — and when
does the region form do WORSE?"** Goal property: STORAGE
(representation choice for unreliable media) + the integrity
of every other property the programme prices. Scale: TOY
(the frozen 9-net universe, exact rationals). **Decision the
outcome changes:** which representation to persist where
bit-rot or adversarial bit-flips are expected — the
storage-format decision H049 (lossy price) and H052
(verification bill) feed but neither prices.

## Central insight

The damage set of a corrupted constant is
REPRESENTATION-STRUCTURED. In the region form: a corrupted
TERM damages exactly its own cell's interior (local by
construction — the containment property no dense weight
has); a corrupted WALL mislocates every query whose
comparison flips — a whole band, potentially half the box
(the region form's structural fragility; the phantom-wall
class of H052-P1 and the dead-unit phantom-wall instance of
H054-P1's smoke are the same phenomenon wearing a corruption
hat). In the dense form: a corrupted weight fans through all
downstream units (global support), with magnitude graded by
depth and width. **The measured two-sided law:** damage-set
area × sup-magnitude per corruption class per
representation, exactly, on the corpus — and the naive
"the region form is safer" is expected FALSE for the wall
class, which is precisely why the census is informative:
the answer decides the format, it does not flatter either
one.

## The mechanism to be measured

Frozen corruption model (certified, symmetric): for each
artifact, each stored constant c → c' where c' is c ± one
unit at a fixed relative step (e.g. the dyadic neighbor at
the constant's storage precision — H049's entry-quantization
grid supplies the step), the mutation enumerable and exact.
Per mutation: the DAMAGE SET {x ∈ box : f_corrupted(x) ≠
f_true(x)} — for the region form computed exactly from the
changed complex (term corruptions: the changed cell; wall
corruptions: the re-located band), for the dense form the
fan-out damage — certified sup-magnitude and exact area on
the 65² grid + closed-form where derivable. Reported per
representation × corruption class: damage area, sup
magnitude, area×magnitude (the damage bill), and the
worst-constant census (which constants are catastrophic per
format — dense exponent-class flips vs. region wall-class
flips).

## Expected failure cases (honest)

- Damage geometries statistically indistinguishable across
  formats (no representation structure) ⇒ park with the
  null.
- Wall-class fragility so dominant that the region form is
  net-worse at every realistic corruption mix ⇒ the honest
  verdict confines the region form to reliable-media
  storage; recorded as a law, not a defeat.

## Cheapest informative test

The corruption census: minutes-class, exact arithmetic,
reuses H052's mutation machinery and the H049 stored cells/
terms verbatim. A falsifier firing early (e.g. a dense
single-weight corruption whose damage set is provably
LOCAL — a dead-weight corruption — collapsing the
global-support premise) is a first-class finding.

## What supports / refutes / follows

Supports if: the representation-structured damage law
confirms (region term-corruption damage ⊆ one cell with
certified area; region wall-corruption damage = the
mislocation band with certified area; dense corruption
global-support with depth-graded magnitude) on the corpus.
Refutes if the census shows no class structure. Consequences:
the storage-format decision gains its third priced leg
(verification bill H052, lossy price H049, damage bill
here); the artifact header may carry per-constant criticality
flags (which stored numbers must be ECC-protected — the
region form's wall constants vs the dense form's
high-fan-out weights); the dense-form defense literature's
per-weight framing gets its first exact cross-format
comparison at toy scale, the user-gated trained-scale leg
noted.

## Nearest works and the exact delta (rule 17)

1. **BitFlipScope 2025 (arXiv:2512.22174, fault localization
   + recovery for LLMs)** — localizes WHICH weight flipped,
   differential or self-referential, dense form only.
   DELTA: compares damage geometry ACROSS two exact
   representations of the same function; localization of the
   fault is assumed here (the corruption is the controlled
   variable, not the target).
2. **DeepNcode 2024 (arXiv:2405.13891, encoding-based BFA
   protection)** — raises the attacker's bit-flip cost via
   binary codes over QUANTIZED DENSE weights.
   DELTA: no codes and no attacker model; the certified
   damage-set geometry per format is the measured object,
   informing WHICH substrate codes should protect.
3. **WeightSentry 2025 (per-weight range checks)** —
   exploits float structure to detect/correct flips in dense
   weights. DELTA: format-agnostic exact arithmetic; the
   region form's constants (rational walls/terms) have no
   exponent-field structure — this record prices what its
   loss means.
Internal anchors: H052-P1 (the wall-lie classes = the
corruption hat), H054-P1 (the phantom-wall benign-flip
instance = the wall-corruption cousin at fp precision),
H049-P1 (the entry-quantization grid = the corruption step),
H043 (witness corpora), NOTE-7 (the certified
storage/compute boundary this extends to unreliable media).

**No instrument exists at this commit; fires only through a
full preregistration (bars before instrument; both formats
fully charged — dense fan-out and region wall/term classes
both enumerated, no silent cherry-picking of classes).**

## P1 registration (2026-11-23; skeleton frozen at
audits/h057-corruption-damage-geometry/skeleton.md, bars
frozen pre-instrument)

The preregistration landed with no executor in existence; the
instrument + smoke fire behind the heavy queue. The
hand-verification pass that preceded the freeze sharpened the
record in four ways (skeleton §0, dated, never silent): (1)
the corruption model is a MAGNITUDE LADDER c → c ± 2^k,
k ∈ {−8, −4, 0, 4} — bit-flips hit high bits, so a fixed-ulp
step would measure only the benign tail; the same absolute
ladder applies to both formats (matched semantics); (2) the
naive "dense damage is global" is FALSE in general and the
census measures the true taxonomy instead: a dense layer-1
weight corruption's damage is contained in the unit's ACTIVE
region, a layer-2 weight's in its sub-region, an output
bias's is global (area = the box) — the dense side has its
own classes (ACTIVE-REGION, BIAS-GLOBAL, DEAD-UNIT), so the
comparative law is class-conditioned, never pooled; (3) the
region side's containment is theorem-side and verified per
instance: TERM corruption damage ⊆ the corrupted cell,
PHANTOM-wall corruption damage = 0 (the function-invisibility
theorem, the same class as H056-P1 §0.2), the KINK-wall
banding is the measured part (area ≲ step × wall length
across the ladder); (4) damage sets are exactly computable
with no sampling — convex-cell overlay via clip_halfplane,
exact areas via poly_area2, PL sup-magnitude at refinement
vertices.

Frozen design in brief (skeleton §2–§8 is governing): the
census grid = both formats' every stored constant × both
signs × the 4-scale ladder; a frozen taxonomy R1–R4/D1–D3
with mandatory closure (an unclassifiable instance ⇒ X,
diagnose first). Bars: W-H57 = containment verified + band
scaling measured + phantom zero-damage + the dense classes
named + the class-conditioned matched-scale comparison
(region term damage strictly contained vs the majority of
dense constants exceeding the largest cell) ⇒ the
per-constant criticality flag lists per format + the
storage-format census; K-H57 = no representation structure in
the class-conditioned geometries ⇒ the naive slogan refuted
in its interesting direction, the tables are the deliverable;
X-H57 = any leg failure, floats, silently skipped
constants/scales/signs, unclassified instances, or post-freeze
ladder/taxonomy changes.

**AMENDMENT-1 (2026-11-24, pre-instrument, GOVERNING — filed
at executor-authoring time, before any smoke or fire; skeleton
§9):** authoring against the actual stored format verified that
wall forms are stored PER CELL (duplicated across adjacent cells
at derivation scale, no wall table), so single-constant wall
corruption makes the complex INCONSISTENT — the damage measure
is a three-column decomposition (VALUE / AVAILABILITY /
AMBIGUITY-damage, with agreeing multi-coverage an integrity
flag); the phantom theorem is scoped to the VALUE column for
per-occurrence corruptions (one sign retracts into a band-scale
hole, the other overlaps the equal-term neighbor — the RED leg
re-frozen accordingly), and a NEW class R5 COHERENT-WALL (the
wall-table serialization's failure model: every scale-copy moves
coherently, the complex stays consistent, phantom walls give
TOTAL damage exactly 0) measures whether wall-table storage is
strictly more corruption-robust. Classification rules (R1–R5,
D1/D2/D3a/D3b), bill/criticality conventions, and the L∞
chord-length band-law convention are frozen in the amendment.
The bars' decision content is unchanged; the adjudication
reading is class- and column-conditioned as stated in §9.

**RESULTS — H057-P1 landed + adjudicated 2026-11-24 (instrument
audits/h057-corruption-damage-geometry/h057p1_probe.py; results-
h057p1.json; full 9-net census, k ∈ {−8,−4,0,4} × both signs;
13,414 checks, 0 FAILS; P-DET ×2 byte-identical; 24 s + 25 s
wall). W-H57 FIRES — all bars verified first-hand:**

- **Verification identities, every instance:** the U-identity
  (per-occurrence value-damage-0 theorem), S0 gates, D2
  (output-bias damage = area 32 = the box), D3b (dead-unit
  output weights zero), R5-phantom TOTAL-0 on ALL 220 consistent
  phantom instances, and the R5 no-overlap theorem (§9 item
  9(g), uniform-λ) on every wall instance — zero violations.
- **Kink band law (TOTAL/(chord·2^k)):** max 8.0045 (a1-s0);
  ν-nets 4; pencil 2047/1024; a2-s1 2.46 — the linear band law
  holds tightly corpus-wide including the trained trio
  (C ≈ 8 in 2×-shoelace units ≈ 4 true units).
- **D1 containment MEASURED (the H054 lesson honored):** the
  design prediction that W2[i][j] damage stays inside the
  column unit's active region is FALSIFIED at census scale —
  256/280 damaged W2 instances escape it; globally 839/936
  damaged D1 instances escape BOTH the row and column unit
  regions (93 contained in both, 4 row-only). Dense corruption
  damage is wall-BAND shaped, not unit-local. The b2-of-live-
  unit band-escapes-both-regions prediction is CONFIRMED
  (112/144).
- **Class-conditioned comparison (W(v)):** dense D1 damage
  areas exceed the largest cell on a large fraction of
  instances (pencil2 20/24 at k=−8 s=+1, 15/24 s=−1; trained
  trio comparable) while region-format value damage is
  cell-bounded by construction — the region format LOCALIZES
  corruption damage; the dense format does not.
- **Criticality lists per format (the deliverable):** region
  943 constants damaged (598 already at k=−8, the ladder's
  finest step); dense 139 (130 at k=−8) — both formats are
  most fragile at the FINEST corruption scale on this corpus.
- **Sweep datum (K-reading, AMENDMENT-2 corridor structure):**
  14 inconsistent R5 instances, all at step 2^4 ≥ corridor
  width (cell deletions; e.g. the ν inert wall (1,0,−7) sweeps
  x=7 → x=−9 and deletes BOTH cells: hole 32 = the entire
  box). The wall-table serialization is strictly more
  corruption-robust than per-cell storage EXACTLY for steps
  below the corridor width; at sweep steps it deletes cells —
  robustness is STEP-CONDITIONED, never absolute.
- **Three-column decomposition populated (per-occurrence
  rows):** hole>0: 2707, amb>0: 1460, val>0: 1224, agree>0
  (integrity flag): 326 — availability damage dominates the
  per-occurrence record.

**Process record (never silent):** AMENDMENT-2 + item 9(g)
(skeleton §9, dated pre-registered-fire) carry the corridor
scoping, the hand-verified pin corrections (the pre-v2 general
path UNDERCOUNTED multi-cell holes — ν 16→32, pencil2 8→16 —
caught by the battery pins and re-derived by hand from the
definitions), and the R5 no-overlap theorem (proved during
authoring: uniform-λ coherent moves never create changed-cell
overlaps; verified per instance). Two performance explosions
(subtract_all peel re-partitioning; recursive refinement
branching) were caught by the timed-cost discipline and fixed
before the registered fire; all diagnostics are committed
alongside the instrument.
