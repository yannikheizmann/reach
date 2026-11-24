# NOTE-10 — Function-description floors: the canonical region form
# is the storage unit; the function-side floor is a complexity
# measure, not a storage win (H045 / P-M45 arc)

**Status:** CONSOLIDATED NOTE (§30 rule 27) for the confirmed
H045 thread. Evidence chain: prereg
`audits/h045-function-description-floors/skeleton.md` (amended
sha16 `fc4404fa94a7d2da`) + executor `42d075ace4b74b48`;
landing `results-h045.json` + `run-output-h045.txt`; X-run
evidence `run-output-h045-xrun1.txt`; second-hand ACCEPT
(session `ses_dfab4e8fdffenlz7VNKIy48Yrm`, 2026-11-22, all
numbers recomputed, 0 mismatches; three minor objections
preserved — two landed as dated wording corrections, recorded
below where they touch this note's claims); LEDGER lines
990–994. Hypothesis record: `hypotheses/H045-function-description-
floors.md` (scan verdict SCOPED-NOVEL).

## 0. Plain-language question and answers

**Question (one sentence):** when we describe *what a small ReLU
network computes* — its exact input–output behavior on a box —
rather than how it happens to be parameterized, how short can an
exact description get, does the region-based form this programme
already stores come within a machine tolerance of that limit, and
do two networks computing the *same function* then necessarily
share one canonical code?

Three answers, all measured on frozen corpora under one declared
bit-cost convention:

- **A (canonical form ≈ optimal):** the stored canonical region
  form is within **13 bits** of the intrinsic floor, corpus-wide
  — far inside the 64-bit machinery tolerance — so it stands as
  *the* storage unit; no extra minimization layer is warranted.
- **B (shared codes):** all **91/91** certified function-equal
  network *pairs* share the floor code **byte-for-byte**,
  including pairs whose parameterizations are provably unrelated
  by the standard reparameterization symmetries.
- **C (honest negative, sign-reversed):** describing the
  *function* is **not** cheaper than describing the *parameters*
  at trained-toy scale: parameter lists beat the function-side
  floor by ≈318 bits on average. The floor is therefore a
  per-function **complexity measure** (interpretability), not a
  compression device.

## 1. Definitions (self-contained; session jargon expanded)

A **ReLU network** here is a fully-connected rational-weight
network f: ℝ² → ℝ, sizes [2, h1, h2, 1], evaluated exactly over
ℚ. Such f is continuous piecewise-affine; on a fixed box B it
has finitely many **affine pieces** separated by **kink walls**
(linear pre-activation thresholds made active). The programme's
machinery (the "wall-carrier" / masked-form representation,
built by `R.build`) stores the exact function on B as: the
**wall list** (each wall an affine triple (a, b, c) meaning
a·x + b·y + c = 0, in a canonical primitive form, sorted), the
**pattern table** (per region: which side of each wall it lies
on, with the affine term active there), and per-piece affine
**terms** (nested (gradient, constant) pairs). "Canonical"
means: primitive-normalized walls, sorted order, ranked keys —
invariant to how the network's derivation happens to scale,
sign, or order them.

Three exact **code lengths** (bits, one declared encoder; count
headers included; rationals as canonical "num/den" strings):

- **L_param:** the serialized parameter list (per layer: rows +
  bias as nested lists with count headers) — the minimal
  *parameter-side* description.
- **L_canon:** the canonical region form **as stored** — sorted
  wall list, dense pattern table with per-key piece index,
  per-piece term list (no cross-piece dedup), piece count.
- **L_floor:** the **intrinsic minimal form** within the same
  encoder family — real walls only (a wall is REAL iff two
  realized regions meeting across it have different terms;
  otherwise PHANTOM and excluded), the table restricted to the
  real bits, terms DEDUPED across pieces in canonical order,
  pieces re-keyed to canonical ranks.

**K_mach = 64 bits** — the declared encoder's O(1) ambiguity
(count headers and structural fields at ≤8 walls / ≤16 pieces).
Any gap below K_mach is machinery-dominated and never adjudicated
as a finding: this is the operational honesty bar that keeps
"13 bits" from being shopped as a real redundancy discovery.

**Corpora (frozen):** the exp-024 trained cohort (45 small
rational nets, tags `tr-*`); the λ78 corpus (103 distinct nets
forming 91 certified **function-equal pairs** — the "TWINS";
certification is an exact f-equality proof on the box, and some
pairs are *beyond the standard gauge action*, i.e. no sequence
of known reparameterizations relates them); the ν-family (12
constructed nets). All codes computed on the **pinned common
box** B = [−2, 2]²: canonicity is **(function, box)-canonical**
— native per-net certified boxes differ, and f-equal nets may
legitimately diverge off the common box (observed: pair 7 vs 22
below y = −2), so every comparison is box-scoped by design.

## 2. The confirmed laws

### Law A — near-optimality of the canonical form (W-H45(a))

max(L_canon − L_floor) = **13 bits** < K_mach = 64, with **0/160**
nets at or above 64 anywhere: cohort 45 max 13 (mean 22/45 ≈
0.49 bits), λ78 103 max **0**, ν 12 max **0**. Phantom-wall
tally **0** corpus-wide: no stored wall is phantom, i.e. the
machinery never stores a kink the function does not actually
kink across. Decision consequence (this is what makes it a
research unit, §30 rule 21): the canonical region form **stands
as the storage unit** — all later storage comparisons in this
programme go against L_floor directly, and no minimization
layer is built (the ≥64-bit redundancy datum W-H45(b) does not
fire; there is nothing systematic to strip).

Attribution (per the second-hand correction, LEDGER 994): the
13-bit max gaps (tr-bump-a1-s0, tr-bump-a2-s1) come from the
floor's **table re-keying** (pieces re-ranked canonically), not
from dedup; the two term-dedup nets (tr-fold-a1-s2, tr-fold-a2-s0)
cost **9 bits each** — a same term shared by two non-adjacent
pieces held once instead of twice.

### Law B — function-equal nets share one code (TWINS gate)

All **91/91** certified f-equal pairs — including the
beyond-gauge λ78 witnesses whose parameterizations provably
cannot be related by the standard symmetries — have
**byte-identical** canonical serialized floor codes; the
within-pair L_canon spread is **0**. The (function, box)-
canonical minimal form *is* the shared code within the declared
family, up to K_mach. This was pre-registered as a falsifiable
gate (divergence would have falsified function-canonicality as
machinery residue), and it survived — including on the five
pairs that initially diverged (see §4).

### Honest negative C — the floor is not a storage win
### (W-H45(c), sign-reversed on the trained cohort)

Pre-registered direction: L_param − L_floor ≥ 64 systematically
would show parameters are NOT the storage unit. Measured
**sign is reversed**: cohort mean gap_param = −14326/45 ≈
**−318 bits** (parameters cheaper), strongly bimodal — the
floor-favored subpopulation is 17/45 nets at ≥ +64 (max +436),
of which **16 are one-piece trivial nets** plus tr-fold-a1-s0
(2 pieces, L_floor 265) — i.e. the degenerate/near-degenerate
set, not "trivial functions" wholesale (second-hand correction
1, LEDGER 994) — while rich-function nets are parameter-favored
down to **−2702** bits. The λ78 leg (max 43) and ν leg (max 22)
are entirely machinery-dominated. Reading: **L_floor is a
per-function complexity measure** — an interpretability-grade
answer to "how complex is what this net computes?" — **not a
compression device at trained-toy scale**. Storage-efficiency
claims stay parameter-side; this sharpens exp-024's
trained-scale storage falsification (H036) into exact bits
against a declared floor.

## 3. Examples

- **Pencil (C1 control):** f = ReLU(x−y) on [2,2,2,1], outw =
  [1, 0]: one wall (1,−1,0), two dim-2 regions, terms
  {((0,0),0), ((1,−1),0)}. The full floor payload is hand-
  countable — 55 bits — and the encoder reproduces the hand
  count exactly (two orchestrator hand-count errata at smoke
  time were caught by the battery itself, then fixed).
- **Term-dedup (C3 control):** a function with two pieces
  sharing one term — the floor holds the term once; the 9-bit
  dedup costs on tr-fold-a1-s2/a2-s0 are exactly this class.
- **The re-keying pair:** tr-bump-a1-s0/a2-s1 pay the corpus-
  max 13 bits purely from canonical piece re-ranking — the
  cheapest illustration that L_canon > L_floor gaps are
  encoder-surface effects, not function structure.

## 4. Instrument lesson (recorded, load-bearing for Law B)

The first full run's TWINS gate found **5/91** pairs with
non-byte-identical floor codes. First-hand diagnosis (81-point
exact f-equality grids per pair: 0 differing points on all 5;
primitives, restricted tables, deduped terms and piece counts
identical) showed all five divergences were **derivation-scale
artifacts**: the machinery stored walls in derivation scale
(e.g. (0,2,0) vs (0,1,0)), invisible on 1-wall nets. The fix
(primitive-canonicalize every stored wall + track orientation;
rank key bits by the sorted primitive wall list) made the
payloads invariant to derivation scale, scale sign, and storage
order; the smoke twins subset now permanently includes the
known scale-diverging pair (group 7), so this class can never
again pass a smoke and fail a full run. X-run evidence is
preserved (`results-h045-xrun1.json`). The clean re-fire then
landed 91/91 byte-identical.

## 5. Scope and what is NOT claimed

- **Toy scale only:** 45 trained tiny nets + constructed
  families; no real-net claim (the scaling leg is registered
  but user-gated).
- **Declared family only:** L_floor is the canonical minimal
  element of the *declared* encoder family — no Kolmogorov
  claim over all exact description schemes; K_mach carries the
  family choice explicitly.
- **Box-scoped:** all canonicity is (function, box)-canonical.
- **No storage-efficiency claim for the function side at
  trained scale** — that direction is falsified (Law C) and
  stays falsified; the programme's storage axis is
  parameter-side, its interpretability axis now has an exact
  per-function complexity measure.
- **Not an extraction claim:** exact region *representation* is
  prior work (OpenBox, Chu et al., KDD 2018 and its line) —
  per the §29 repositioning, this thread's contribution is
  canonicality, the floor comparison, and the shared-code law.

## 6. Nearest prior work and exact deltas (scan-verified,
## ≥3 per §29 rule 17)

From the registration scan (SCOPED-NOVEL;
`audits/scan-h045-mdl-floors-2026-11-24/report.md`, two hits
orchestrator-verified first-hand at the abstracts):

1. **Zhang & Bölcskei, arXiv 2602.00266** — complete
   identification of ReLU nets via Łukasiewicz-logic normal
   forms. DELTA: zero coding-theoretic content — no floor, no
   codelength comparison, no shared-code law. (Binding: novelty
   never resides in "a canonical per-function form exists".)
2. **Koutschan, Ponomarchuk & Schicho, arXiv 2406.02421** —
   computable minimal-arity CPWL representation with a
   minimality theorem. DELTA: minimality in ARITY, not bits; no
   two-part code, no floor.
3. **Koike-Akino, arXiv 2611.07233** — compression over
   function-preserving equivalence classes (the quotient view).
   DELTA: the measured code target is serialized PARAMETER
   bytes; no function-side floor.
4. **Shaw et al., arXiv 2509.22445 (ICLR 2026)** —
   Kolmogorov-grounded description-length objectives for
   Transformers. DELTA: parameter/prior-side objectives; the
   function-side code is the explicitly named open gap.
5. **Chen, Garudadri & Rao, NeurIPS 2022** — function-side
   complexity (piece/component counts) feeding network-size
   UPPER bounds. DELTA: no codes, no floors, no canonicity.

Traps recorded at scan: lossy pruning rate–distortion;
weight-capacity bounds (class-level, not per-function);
proxy-complexity lines; exact-but-parameter-side compression;
MDL segmentation (noisy data, not the exact function). The
programme-internal boundary: exp-024 (H036) falsified
wall-carrier *storage* at trained scale; this note quantifies
that falsification in exact bits and repurposes the floor as
the interpretability measure.

## 7. Open legs (registered, user-gated)

- **Scaling leg:** real nets / larger boxes — does Law A's
  ≤13-bit margin survive arrangement growth? Does Law C's
  bimodality persist at real scale?
- **K_mach tightening:** a sharper machinery constant would
  shrink the honesty bar itself.
- **Beyond-family floors:** floors under other exact encoder
  families (the honest scope clause above is the standing
  boundary on Law A/B's strength).
