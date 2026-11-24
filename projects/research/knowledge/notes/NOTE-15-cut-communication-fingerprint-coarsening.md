# NOTE-15 — Cut communication: the fingerprint-coarsening profile of the region index, the piece-visibility law and its trained-corpus fence

**Consolidation of the H046 thread** (hypotheses/H046-cut-
communication-region-index.md, CONFIRMED (TOY) 2026-11-23) per
the §27 consolidation quota — the last of the three notes due
for the newly confirmed threads (NOTE-13: H047; NOTE-14:
H048). Self-contained: every term defined on first use; every
number was produced by the committed instrument (audits/h046-
cut-communication/) and read first-hand by the orchestrator.
Statuses are explicit; the trivial parts are labeled trivial;
the law's fence is part of the confirmed content, not a
failure of the note.

## 1. Plain-language question and the scale line-of-sight

**Original question.** If a network is split between two
processors at a layer boundary, how many bits — worst case
over inputs — must cross the cut before the second processor
knows which affine piece the input lies in?

**Repaired question (the measured one; see §3).** When you
split a small network between two processors, how many of its
kink-regions can the second processor tell apart BY ITSELF —
and are the ones it cannot tell apart exactly those separated
by first-half kinks it never sees? **Goal property:** COMPUTE
(a lower-bound-side quantity for split/distributed inference);
**scale:** TOY (2-input exact-rational nets, brute-force
computable). Why it matters: the stored canonical region
complex gains COMPUTE-relevant derived objects — the
per-cut coarsening profile and the piece-visibility census —
the communication-side STORAGE→COMPUTE bridge datum pairing
NOTE-14's storage-side valuation.

## 2. Definitions

- **Frozen universe.** The programme's exact-rational toy nets:
  pencil and pencil2 (hand nets: f = ReLU(x−y); f =
  ReLU(x−1)+ReLU(x+1)−2ReLU(x)) and the 8 ν-family variants
  net_wnu(w, δ, ν) spanning the phase classes of the exp-013
  diagram (CI, CIo, CIm, CIIa, CIIb, CIII, CIIIo, CIIIp).
- **Trained corpus (tr-*).** Nets trained by gradient descent
  (float64, registered seeds, then rationalized with the
  tie rule floor(256v+1/2)/256) on toy teachers; still 2-input
  exact-rational objects — NOT real-net legs.
- **Box.** The pinned box [−2, 2]².
- **Region index and cells.** For a 2-hidden-layer net, the
  sign vectors s₁ (layer-1 units) and s₂ (layer-2 units),
  with the convention s = 1 ⟺ pre-activation > 0, s = 0 ⟺
  pre ≤ 0 (bloom regions included in s = 0). The CELLS are the
  positive-area regions of realized (s₁, s₂) pairs — each a
  convex polygon (with s₁ fixed, all downstream sign
  constraints are linear in x).
- **The cut.** The layer-1 cut: the "second half" = layers 2..L
  (its kinks are exactly s₂; the output layer has none).
- **Fingerprint class.** The set of cells sharing one s₂
  value — what the second half can intrinsically distinguish
  from its own input. N_fp := the number of classes.
- **Wall pieces and visibility.** Two adjacent cells share a
  boundary segment (a maximal such segment = a wall PIECE).
  The piece is VISIBLE if crossing it flips at least one s₂
  bit; INVISIBLE if it flips only s₁ bits.
- **Pocket.** A fingerprint class is POCKET-FREE if its cells
  form one connected component of the invisible-adjacency
  graph; otherwise each component is a POCKET.
- **Instrument.** Exact enumeration: for every (s₁, s₂) pair,
  the region is computed by Fraction halfplane clipping of the
  box (Sutherland–Hodgman, exact rational arithmetic; no
  grids, no sampling, no floating point); positive area keeps
  a cell. Adjacency = exact collinear positive-length edge
  overlap between cell polygons. The identically-zero-form
  rule: a bit with value 1 on a form that is identically
  zero given s₁ is infeasible; value 0 drops the constraint
  (this handles the degenerate "bloom" regions).

## 3. The anchor theorem and the K-repair of the question

**Anchor theorem (trivial, one line each direction).** Under
the stated model — Alice holds x, the net is public,
deterministic zero-error one-way protocol, Bob outputs the
region index r(x), worst case over the box — CC(r) =
⌈log₂ |Im(r)|⌉ = ⌈log₂ #cells⌉. Lower: Bob must distinguish
all realized cells. Upper: Alice sends the cell's index.

**Consequence.** The thread's original question ("is CC(r)
ever strictly below the fingerprint size?") answers NO with
no measurement. The nontrivial quantity — preregistered as a
dated K-class repair before any fire — is the
FINGERPRINT-COARSENING PROFILE: cells per fingerprint class,
with the hypothesis that the coarsening is governed by WALL
VISIBILITY.

## 4. Measured content I: the hand universe (probe H046-P1)

Validation: the census matches the certified H044 complexes
read first-hand from results-h044.json (pencil 2 cells /
pencil2 4 / the degenerate ν-net nu-1|-7|0 2 — all exact).
Smoke: 20/20 hand-derived checks (including the CI net's
predicted 5-cell / 4-fingerprint structure) before the fire.

| net | class | N_cells | N_fp | class sizes | law |
|---|---|---|---|---|---|
| pencil | – | 2 | 2 | [1,1] | PASS |
| pencil2 | – | 4 | 4 | [1,1,1,1] | PASS |
| ν (1,−1,1) | CI | 5 | 4 | [1,1,1,2] | PASS |
| ν (1,−1,0) | CIo | 4 | 4 | [1,1,1,1] | PASS |
| ν (1,−1,−1) | CIm | 4 | 3 | [1,1,2] | PASS |
| ν (1,2,1) | CIIa | 3 | 3 | [1,1,1] | PASS |
| ν (1,2,0) | CIIb | 2 | 2 | [1,1] | PASS |
| ν (1,−3,1) | CIII | 2 | 2 | [1,1] | PASS |
| ν (1,−7,0) | CIIIo | 2 | 2 | [1,1] | PASS |
| ν (1,−3,−1) | CIIIp | 2 | 2 | [1,1] | PASS |

**The wall→PIECE refinement (dated).** The registered
wall-level phrasing ("a first-half wall is invisible iff
crossing it never changes any downstream bit") is imprecise:
CI's reader wall x = 1 is a direct counterexample — visible
piece below the corner junction (flips s₂[0,1]), invisible
piece above it (flips only s₁[0]). The measured law is at
wall-PIECE level. The size-2 classes in CI and CIm arise
exactly on invisible pieces. The toy law — s₂-classes ==
invisible-piece-adjacency components — passes 10/10 on the
hand universe; only CI shows extra = 1 bit at ceiling
granularity (the ceiling'd quantity is coarse; the raw
class-size profile is the finer datum).

## 5. Measured content II: the trained corpus and the fence
## (probe H046-P2)

**The registration error the smoke caught (dated amendment).
** The first fire failed against the bar as written (a0
census 4 ≠ certified 48); nothing was booked from that run.
Diagnosis: the certified `n_cells_realized` counts
CANDIDATE-line BFS cells, not sign-pattern cells — proof:
a0 is [2,2,3,1], so at most 2⁵ = 32 sign patterns exist, but
the certified count is 48 > 32. The two notions coincide on
the hand nets, which is why the P1 validation worked. The
repaired validation: (a) the certified TERM-STRUCTURE
prediction for a0 (f affine: 0 real walls, 1 pattern key, 1
piece) — reproduced exactly (4 sign-pattern regions, all
carrying the identical constant term (0, 0, 83/256): a
trained net with a fully DEAD second layer); (b) EXACT
EVALUATION AGREEMENT — every region's output term equals the
net's ground-truth evaluation at ≥ 4 exact interior probes:
147/147, 0 mismatches; #distinct terms ≤ certified
n_real_pattern_keys on all three.

| net | sizes | cells | fp | max class | vis/invis | law |
|---|---|---|---|---|---|---|
| tr-bump-a0-s0 | [2,2,3,1] | 4 | 1 | 4 | 0/4 | PASS |
| tr-bump-a1-s0 | [2,3,2,1] | 16 | 4 | 6 | 11/14 | **FAIL** |
| tr-bump-a2-s1 | [2,4,2,1] | 17 | 3 | 7 | 8/19 | PASS |

**The counterexample (the finding).** a1's class s₂ = (0,1) =
cells {2, 7, 11} SPLITS into two invisible-components: pocket
{2, 11} (joined by one invisible piece flipping only s₁[0])
and the isolated pocket {7}. Mechanism, machine-verified
first-hand: cell 7's only wall crossing is the visible piece
into the all-inactive band {6, 10, 14} (s₂ = (0,0)); every
path between the pockets crosses walls that INDIVIDUALLY flip
s₂ bits in a parity round trip. The same downstream pattern
is realized in two disconnected input-space pockets because
the per-s₁ affine forms of the layer-2 units differ across
layer-1 walls.

**The repaired law (fenced).** Invisible-piece components
always REFINE s₂-classes (crossing an invisible piece
preserves s₂ — machine-checked on all 13 measured nets);
EQUALITY holds iff every class is pocket-free. The hand
universe (10/10) and 2/3 of the trained corpus are
pocket-free; a1 has a two-pocket class. The candidate lemma
("s₂-classes are invisible-path-connected for 2-hidden-layer
nets") is FALSE as stated — resolved negatively, fenced, with
the pocket count per class as the profile's new structural
datum.

## 6. The interchangeability booking (§26 rule 3)

The canonical stored complex gains exactly computable
COMPUTE-relevant derived objects: (a) the per-cut
fingerprint-coarsening profile (N_cells, N_fp, class sizes,
pocket counts); (b) the piece-visibility census. The second
half's intrinsic resolution is ⌈log₂ N_fp⌉ bits; the class-
size profile is the extra traffic beyond it. Together with
NOTE-14's storage-side discount, these are the boundary
theory's two measured interchangeability datums.

## 7. Nearest prior work and exact deltas (§29 rule 17)

1. **Gazelle (Juvekar et al., USENIX Security 2018);
   CrypTFlow2; Meteor; CoPriv/PrivQuant (2023–24).** The 2PC
   secure-inference line measures and optimizes PROTOCOL
   BYTES. Delta: engineering cost of cryptographic protocols,
   not the combinatorial deterministic communication
   structure; no exact worst-case quantity, no
   region-structure law.
2. **SplitLLM / split-inference systems line (2024).** Optimal
   layer placement for throughput. Delta: systems
   optimization; no lower-bound theory tied to the piece
   structure.
3. **Kushilevitz–Nisan, Communication Complexity (1997).**
   The classical theory (rank/disclosure lower bounds).
   Delta: never applied to piecewise-affine region indices;
   this setting is an exactly computable toy where the
   partition is a certified geometric object. (Positioning
   entry; contrast class.)
4. **Grohe–Standke–Steegmans–Van den Bussche, Query Languages
   for ML Models (ICDT 2025 / STACS 2026).** Logic-based
   queries over FNN functions. Delta: declarative query
   evaluation, not communication. (Verified first-hand in the
   H048 window.)

## 8. Honesty rails

- The anchor theorem is trivial — its value is the question
  repair, and it is labeled as such.
- The piece-visibility law is a FENCED REGULARITY, not a
  theorem: 12/13 measured nets pocket-free, one machine-
  verified counterexample, refinement direction always true.
- The ceiling'd extra-bits quantity is coarse at toy scale;
  raw class sizes are the finer datum.
- a0 is a degenerate trained net (constant function, dead
  second layer) — its datum counts for the law and the
  profile's extreme (0 intrinsic bits), and the trained-net
  corroboration rests on a1/a2, of which a1 is exactly where
  the toy law broke.
- Both smoke failures (P1's hand-geometry checks; P2's
  registration error) were caught before booking; nothing
  was booked from buggy or mis-barred runs; the amendment is
  dated in the record.

## 9. Open problems

1. **The corpus-wide pocket census.** All 36 trained + 9
   random corpus members: pocket incidence (fraction of nets
   with ≥ 1 multi-pocket class), trained-vs-random delta,
   per-arch breakdown. The natural bounded battery;
   preregistered aggregates before firing.
2. **A theorem form of the refinement:** under what
   structural condition on the layer-2 forms are classes
   provably pocket-free? (The hand-universe regularity
   suggests: few walls, no wrapped active regions.)
3. **Real-net legs** (user-gated per STATE.md).
4. **Deeper cuts.** This universe has one meaningful cut
   (after layer 1); deeper nets would give a per-cut profile
   ladder.

## 10. Provenance

- Record: hypotheses/H046-cut-communication-region-index.md
  (registration, scans, P1 preregistration + results + the
  wall→piece refinement, P2 preregistration + amendment +
  results + the fence; read in full at consolidation).
- Instruments (COMMITTED, unlike the temp-only H047/H048
  probes — a §24 verifiability improvement applied from this
  record on): audits/h046-cut-communication/h046_probe.py,
  h046p2_probe.py, with full outputs and results JSONs.
- Booked: knowledge/LEDGER.md, H046 entries 2026-11-23
  (P1 + promotion 6b0cedd; P2 e278524).

## DATED ADDENDUM 2026-11-23 (post-P4/P5; keeps this note current)

Open problem 2 above ("under what structural condition are
classes provably pocket-free?") is now RESOLVED as a closed
pair — and the note's hand-universe guess (few walls) was
half right, with the boundary one lower than the P3 corpus
hint suggested:
- **P4 (K-land):** pockets occur at k₁ = 2 (trained 6.0%,
  random 2.95%, 1340-net battery, two machine-verified
  counterexamples — wall-trace decoupling; the P3-era "k₁ ≥ 3"
  suggestion was an underpowered artifact, retracted).
- **P5 (W):** THEOREM — at k₁ = 1 every fingerprint class is
  pocket-free (proof in the record: layer-2 forms are
  constant on the all-dead piece, so every other class is a
  single convex cell, and the σ⁻ class chains through its
  near-wall strip; all branches machine-checked).
So the pocket threshold is k₁ = 2 EXACTLY at toy scale, and
the remaining theorem-form question is the general
trace-decoupling characterization for k₁ ≥ 2 (record, open
residue). See hypotheses/H046-*.md, dated P4/P5 blocks.

**Dated addendum 2 (2026-11-23, post-P6):** the box-scale leg
of the threshold law is now measured. P6 (K-land; record,
dated block) shows the k₁ = 2 pockets are BOX-TRANSIENT for
non-parallel walls: at a box large enough to contain every
crossing, 23/25 P4 pockets heal and 12/300 fresh pockets
appear — but every one of the 14 survivors' pockets HEALS by
box 10⁴ (14/14), and the dissected mechanism (the box-image
parallelogram's wall chord falling short of the class's trace
interval) yields an exact healing threshold for the exemplar
net — B* = 1941257/16415 ≈ 118.26 — CONFIRMED by the machine
at unit resolution (pocketed at B = 118, pocket-free at
B = 119). Meanwhile 10/10 k₁ ≥ 3 pockets PERSIST at box 10⁶.
The three-tier law stands: k₁ = 1 pocket-free (proved),
k₁ = 2 (det ≠ 0) transient windows, k₁ ≥ 3 persistent at
least to 10⁶ (permanence open — the next unit).

**Dated addendum 3 (2026-11-23, post-P7):** the closing
formula is now exact and machine-verified: for k₁ = 2 with
non-parallel walls and no σ⁰-void, every pocket heals at the
computable scale B\*_net (the max of exact chord-vs-interval
races; 14/14 two-sided razors, the exemplar threshold
reproducing the hand derivation exactly) — B\*_net is a new
derived column of the coarsening profile. Permanent pockets
are CONSTRUCTED on the two k₁ = 2 escapes (parallel walls;
the σ⁰-void: b2 = 0 units killing both axis strips) and at
k₁ = 3 (structural third wall; chamber-absence — the
dissections show the components do not touch at all,
correcting the earlier point-contact guess). At k₁ ≥ 3 both
kinds occur (20 of the 30 P4 k₁ ≥ 3 pockets healed by
box 100; 10 persist to 10⁶). The full arc: P1–P7 in
hypotheses/H046-*.md; instruments and raw results in
audits/h046-cut-communication/.

**Dated addendum 4 (2026-11-23, post-P8): the three-tier law's
permanence residue is closed — and permanence is decidable.**
H046-P8 (registered f917735, amended 83cc91a before the clean
re-fire) proves the monotonicity lemma — pattern regions
convex, invisible adjacency weight-fixed and box-monotone,
every shared wall piece delimited by the net's line-pair
vertices — so at B\\* = 2·max|vertex|+ 2 (exact, per net) the
adjacency graph IS the unbounded one and disconnection there is
permanence. All 10 persistent k₁≥3 corpus nets and all three
constructions check PERMANENT with zero healing; sharper: every
B\\* ∈ [2, 190207] ≪ 10⁶, so the P6-verify 10⁶ data was already
the limit structure. Tier 3 closes: k₁≥3 pockets come in both
kinds — 20/30 transient by box 100, 10 permanent (proved, not
persisted). One honest instrument note is part of the record:
the first fire X'd on a seed-table slip, and two of the
wrong-net counts had coincidentally matched — the per-class
structure comparison, not count equality, is the load-bearing
check.
