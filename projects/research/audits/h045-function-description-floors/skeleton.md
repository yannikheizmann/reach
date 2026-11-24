# PREREGISTRATION — H045 / P-M45: two-part description floors for
# the FUNCTION (canonical-form near-optimality + shared codes)

**Status: FROZEN at registration (2026-11-24).** Executor:
`audits/h045-function-description-floors/executor.py` (registered
with this skeleton; its sha16 recorded in STATE.md at
registration). Hypothesis record:
`hypotheses/H045-function-description-floors.md` (scan verdict
SCOPED-NOVEL,
`audits/scan-h045-mdl-floors-2026-11-24/report.md`; both
load-bearing NEW characterizations orchestrator-verified at the
abstracts: Zhang–Bölcskei 2602.00266 and Shaw et al. 2509.22445).
Riders §7 BINDING. Results PROVISIONAL until an independent
second-hand adjudication lands.

## §1 Plain-language question (§30 rule 22)

**"What is the shortest exact description of the FUNCTION a small
network computes (its affine pieces and their cells) — how close
is the programme's canonical region form to that floor, how do
parameter-vector codelengths compare to it, and do
independently-generated nets computing the same function
necessarily share the floor code?"** Goal property: STORAGE (the
function-side floor + the bit comparisons) + INTERPRETABILITY
(a principled per-function complexity measure — the exact object
the Kolmogorov line names as its open gap). Scale: toy (frozen
corpora, rational weights); the universal-machine constant is
controlled by FIXING the description machinery (§3).

## §2 Universe (frozen; sha16-pinned in the executor)

- The exp-024 cohort: 36 trained + 9 random nets (archs
  [2,2,3,1]/[2,3,2,1]/[2,4,2,1]), loaded via the WP-H corpus
  loader (`WPH.rebuild_corpus()` + `WPH.loader_controls(...)`,
  the FE-P3 loading pattern; WP-H pinned `4c94b6a9390c8a7a`).
- The λ78 certified f-equal witnesses: all member nets of the 91
  frozen pairs (verify2 generator pinned `50349696aa510ade`,
  ast-extraction; audit file `8d4a15a35bb31123`, verify file
  `3b9d206840101aa5`; the P-G43 universe protocol verbatim —
  12 groups, members[0] vs the verify file's pairs).
- ν-sample: the FIRST 12 ν-nets in the FE-P3 universe
  construction order (`for w in M13.WS: for d in M13.DS: for nu
  in M13.NUS:`, take the first 12 tags; M13 pinned
  `1ca299738abdd867`) — the declared toy-scale ν leg.
- The region-form machinery: `R.build` (reps.py pinned
  `25b56075435dc402`) — canonical walls (line_norm: leading
  nonzero coefficient +1, sign-canonical), pieces (maximal
  connected equal-term cell unions — the machinery ALREADY
  merges), terms (exact Fractions per piece), the dense pattern
  table, and `piece_patterns`.

## §3 The bit-cost convention (declared description machinery)

- A rational v = num/den in lowest terms, den > 0:
  **C(v) = |num|.bit_length() + den.bit_length()** (v = 0 →
  num=0, den=1 → C = 1). Integers code as n/1 (uniform +1).
- A list L of length k: **C(L) = Σ C(x) + k.bit_length() + 1**
  (self-delimiting count header). Nested lists code recursively.
- The box and the input dimension are COMMON CONSTANTS of all
  three codes (excluded from every count).
- **The machinery constant, QUANTIFIED (rider 3):** the declared
  encoder's O(1) ambiguity at this scale — count headers and
  structural fields with ≤ 8 walls and ≤ 16 pieces — is
  **K_mach = 64 bits**. Any comparison whose gap is < K_mach is
  machinery-dominated and NOT adjudicated as a finding (the
  K-bar's operationalization).

## §4 The three codes (all under §3; P-DET-safe serialization)

1. **L_param(net):** the serialized parameter list (per layer:
  rows + bias as nested lists, each with count headers) — the
  minimal parameter side, bits.
2. **L_canon(net):** the canonical region form AS THE PROGRAMME
  STORES IT: the wall list (canonical triples, sorted), the dense
  pattern table (realized keys in sorted order + per-key piece
  index), the per-piece term list (NO cross-piece dedup), the
  piece count.
3. **L_floor(net):** the INTRINSIC MINIMAL form — the declared
  floor within the same encoder family:
   - Real-kink classification: wall d is REAL iff ∃ realized
     patterns k1 ≠ k2 with k1 ⊕ k2 = bit_d and
     table[k1] ≠ table[k2] (two pieces meet across it);
     otherwise PHANTOM (no term change anywhere along it).
   - The real-wall table = the restriction of the stored table to
     the real bits (well-defined: a real-pattern region is
     convex — an intersection of half-spaces — hence lies in one
     piece; every realized real-pattern is the restriction of a
     realized stored pattern).
   - Terms DEDUPED across pieces, canonical term order (sorted
     tuple order).
   - Pieces in canonical order: by (term-table index, minimal
     realized real-pattern key). The table re-keyed to canonical
     piece ranks.
   - The floor code = (real walls sorted, restricted table,
     deduped term table, piece count) under §3.
   - **The floor code is FUNCTION-CANONICAL by construction**
     (kink locus, pieces, terms are function-determined) — this
     is a TESTED claim, not an assumption (the TWINS gate, §5).
   - Honest scope: L_floor is the canonical MINIMAL ELEMENT of
     the declared family, not a proven minimum over all exact
     description families (no Kolmogorov claim; the O(1)
     machinery constant carries the family choice — rider 3).

## §5 Legs

1. **CONTROLS (any failure = X-H45):**
   - C1 hand-check: a constructed single-kink net whose wall,
     pieces, terms and full §3 bit counts the orchestrator
     derives BY HAND at smoke time; the encoder must reproduce
     the hand numbers exactly.
   - C2 phantom-wall: a constructed net with a provably-phantom
     wall (a unit wall the function does not kink across) — the
     floor must EXCLUDE its bits; L_canon must INCLUDE them.
   - C3 term-dedup: a constructed function with two pieces
     sharing one term — the floor's term table must hold it ONCE.
2. **GATES (any failure = X-H45):**
   - TWINS: for each of the 91 λ78 pairs, the two members'
     canonical SERIALIZED floor codes must be BYTE-IDENTICAL
     (not merely equal length) — divergence falsifies the
     function-canonicality claim (machinery residue = falsity).
   - Corpus integrity: the cohort loader controls pass (the
     WP-H pattern); R.build must succeed on every universe net
     (any WallCompletenessError = X-H45).
   - P-DET: the full measurement runs TWICE in-process; the two
     results JSONs byte-identical (no floats/timestamps;
     Fractions as strings; fixed enumeration order).
3. **MAIN:** the per-net triple table (L_floor, L_canon,
   L_param) + gaps (L_canon − L_floor, L_param − L_floor) over
   the whole universe; corpus statistics (max/mean gaps, gap
   histograms); the twins table (byte-identity gate results +
   within-pair L_canon/L_param spreads).

## §6 Bars (frozen; lean adjudication per §30 rule 27)

- **W-H45 (the decision datum):** the gap table lands.
  (a) max(L_canon − L_floor) < K_mach corpus-wide ⇒ the
  near-optimality datum: the canonical region form is
  near-optimal within the declared family (a storage-side
  theorem candidate; decision: the canonical form stands as the
  storage unit and later storage comparisons go against
  L_floor directly). (b) gaps ≥ K_mach on a systematic pattern
  ⇒ the redundancy datum: phantom walls + term duplication cost
  measurable bits (decision: add the minimization layer to the
  canonical storage — a cheap, concrete F-A successor).  (c)
  L_param − L_floor systematically ≥ K_mach ⇒ parameters are
  NOT the storage unit (exp-024's storage-axis falsification,
  now in bits against a function-side floor; decision:
  storage-efficiency claims go function-side).  The TWINS gate
  holding (byte-identity on all 91 pairs) ⇒ the storage-side
  canonicity candidate: f-equal nets share the floor code, so
  the canonical minimal form IS the shared optimal code within
  the declared family up to K_mach — and the λ78 witnesses'
  beyond-gauge datum (P-G43) gives it teeth: parameterizations
  provably unrelated by the standard gauge action still tie at
  the function-side floor. All arms change decisions; none is a
  null.
- **K-H45 (park):** every reported gap < K_mach (all three
  comparisons machinery-dominated) ⇒ the probe parks at toy
  scale with the honest negative; any scaling leg is user-gated
  (§27/§28).
- **X-H45 (falsifiers):** any control failure; TWINS divergence;
  R.build failure on any universe net; loader-control failure;
  P-DET divergence; crash (exit 2). Any X-H45 ⇒ no adjudication;
  diagnose, dated amendment, re-smoke, clean re-fire.

## §7 Binding riders (from the scan; carried verbatim)

1. Position against Zhang–Bölcskei and minimal-arity (cite
   2602.00266, 2406.02421); NEVER claim canonical forms as new.
2. Every comparison reports the TRIPLE (function-side floor,
   canonical-form codelength, minimal parameter codelength),
   with each prior exact-compression result (Serra et al.;
   Koike-Akino 2611.07233; Farrugia-Roberts 2306.02834)
   explicitly sided as PARAMETER-side.
3. The shared-optimal-code sub-question engages identifiability
   (Grillo–Montúfar; Grigsby et al. 2306.06179) and QUANTIFIES
   the universal-machine constant (K_mach = 64 bits, §3; the
   floor is O(1)-ambiguous; an uncontrolled constant would
   swallow the comparison).
4. No lossy/pr-proxy siding: the probe is exact and function-side
   only; no rate-distortion, no parameter-information bounds.

## §8 Cost, smoke, and fire

R.build on ~240 small nets + exact Fraction bit-arithmetic:
minutes-class (the FE-P3 precedent ran heavier profiles on 408
ν-nets). Whole-job ceiling 900 s process_time. Smoke battery
(SMOKE_ONLY, captured before WP-H import): pins, loader
controls, C1–C3 hand/constructive checks, the TWINS gate on a
3-pair subset, P-DET on the subset. Fire (only after smoke
green): `cd audits/h045-function-description-floors && nice -n
19 python3 executor.py > run-output-h045.txt 2>&1`. Exit 0
clean / 1 X-H45 / 2 crash. The probe is minutes-class and
independent of the heavy chains (P-S40 → P-V41 → FE-P3; H035 →
exp-046).

## §9 AMENDMENTS (dated, pre-fire, append-only; the AMENDED text
## GOVERNS; the frozen text above is never retro-edited)

**AMENDMENT 1 — BOX PINNING (clock-read 2026-11-22 22:27:22 CET,
at executor authoring, BEFORE the registered fire).** All three
codes (L_param, L_canon, L_floor) and the TWINS gate are computed
on the PINNED COMMON BOX [-2,2]^2 — the WP-H comparison box
(WP-H `BOX = 2`, frozen binding), the box on which the λ78
f-equality datum is certified. First-hand smoke finding that
forces this: `tropics.certified_box(net)` is PER-NET
(M = 2 + M0 + M2; net 7 → M = 9/2, net 22 → M = 4), and net 22's
function is NOT constant on its own certified box below y = -2 —
the λ78 twins are f-equal only on the common box, and their
native-box floor codes legitimately diverge (observed: pair
7-vs-22 diverged on native boxes; byte-identical on the pinned
box). Mechanism: a runtime override of
`tropics.certified_box` in the executor (pinned reps.py
`25b56075435dc402` UNTOUCHED). Soundness: the certificate formula
gives M >= 2 always, so every native certified box CONTAINS
[-2,2]^2 — no net loses validity; each net's native M is recorded
per-net as provenance. §3's "the box and the input dimension are
COMMON CONSTANTS of all three codes" is thereby ENFORCED rather
than assumed; §4's function-canonicality claim is refined to
"(function, box)-canonical"; §5's TWINS gate reads "on the pinned
common box".

**AMENDMENT 2 — C2 RE-SCOPE (same clock, same authoring window).**
First-hand smoke finding: BOTH constructed cancellation nets (the
naive `ReLU(s) - ReLU(s)` and the scale-cancellation
`ReLU(ReLU(s)) - (1/2) ReLU(ReLU(2s))`, two DISTINCT live forms)
yield walls_canon = 0 — R's stored wall set is already
function-relevant on them; no stored-phantom wall is
constructible by these routes. C2 (§5) is re-scoped to the
DEGENERATE CONSISTENCY control: the constructed cancellation net
must give canon == floor == the trivial code (0 walls, 1 piece,
1 term, gap 0). The phantom-wall axis of §4's floor construction
is measured by the corpus itself: the per-net
(walls_canon - walls_floor) tally in the main table — any
instance > 0 is phantom-wall evidence, and 0 corpus-wide feeds
the W-H45(a) near-optimality datum. C2 failure still = X-H45.

**COST BASIS (§8 stands unchanged — no amendment).** Measured
first-hand under the pinned box (2026-11-22): the 57-net universe
(45 cohort + 12 ν) builds in 261.9 s CPU single-pass, worst net
tr-bump-a2-s1 208.4 s alone; the 103 distinct λ78 member builds
3.2 s total; ZERO R.build failures on any corpus net (soundness
pre-flight). Two P-DET passes ≈ 545 s < the frozen 900 s
process_time ceiling — §8 stands.

**AUTHORING ERRATA (never silent; the smoke battery caught each
one pre-fire).** (1) The C1 hand count was mis-derived twice
before the correct 55 bits: the first derivation (49) used the
flat term shape instead of the machinery's nested (gradient,
constant) shape; the second (53) missed the +1 in the two inner
count headers. The encoder was right each time; the corrected
hand derivation (55 = 10 + 13 + 23 + 5 + 4) is the executor's
frozen constant. (2) The first C3 draft placed its walls at
x = ±2 — ON the box boundary — so its outer pieces were dim-1
and vanished (3 pieces, not 4); C3's walls are at x = -1, 0, 1,
all interior. (3) The freeze stamp in the Status line reads
2026-11-24 while the machine clock reads 2026-11-22 at this
amendment's compose — recorded, never shopped.

**AMENDMENT (2026-11-22, X-H45 DIAGNOSED — the amended text
governs):** the first full run FIRED X-H45: the TWINS gate found
5/91 pairs with non-byte-identical floor codes (groups 7, 8, 10:
frozen-sub 380 vs 532 and 380 vs 859; frozen-sub 1223 vs fresh 6
and vs fresh 1096; frozen-sub 223 vs 1705). First-hand diagnosis
(scratch script, 81-point exact f-equality grid per pair): ALL 5
are DERIVATION-SCALE artifacts in the floor code's WALL
component — the machinery stores region walls in derivation
scale, not primitive form (the same instrument fact FE-P3
recorded), so f-equal members whose derivation scales differ
(e.g. stored wall (0,1,0) vs (0,2,0); (1,−1,−3) vs (2,−2,−6);
(2,1,1) vs (4,2,2)) got different wall bits. Primitive forms,
restricted tables, deduped terms, piece counts: IDENTICAL on all
5 pairs; f-equality: 0/81 differing grid points on all 5. The
X-run evidence is preserved (run-output-h045-xrun1.txt,
results-h045-xrun1.json). THE FIX (executor): both payload
builders (_prim_walls) primitive-canonicalize every stored wall
(divide by the leading coefficient), track ORIENTATION (a
negative scale factor inverts the bit convention — flipped to
the primitive affine > 0 convention), re-rank key bits by the
SORTED primitive wall list (canon_payload: full keys;
classify_and_floor: restricted keys over the sorted primitive
real-wall list) — making both payloads invariant to derivation
scale, scale sign, AND storage order; duplicate primitive walls
are X-class. The smoke twins subset now includes the KNOWN
scale-diverging pair (group 7: frozen-sub 380 vs 532) so this
class can never again pass a smoke and fail a full run. Re-smoke
then clean re-fire per the X-protocol; the L_canon/L_floor
columns are re-measured coherently under the amended (correct)
definitions.
