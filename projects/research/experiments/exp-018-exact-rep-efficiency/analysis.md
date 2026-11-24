# exp-018 analysis — the exact representation DOES win (scoped)

Run: ALL_TABLE_CHECKS_PASS, 6,223 checks, 0 fails (README §9).
Everything below is at the registered scope: d = 2, single output,
nets [2,2,{2,3},1], exact rational arithmetic, exact op/byte models
(README §2), universe = 408 family + six designed nets. No
asymptotic or wall-clock claims.

## F-1 Evaluation: the region representation beats the circuit, 414/414

Worst-case exact operation counts (dense model, registered):

- family: 10 vs 31 (3.1×) — evaluate one wall line (5 ops), one
  table index, one affine term (4 ops) vs 5 u-rows/z-rows + output.
- D1/D1p/D2/D4: 15 vs 24 (1.6×); D3: 15 vs 31 (2.1×); D5: 5 vs 24
  (4.8×).

Mechanism: the circuit pays for every parameter (including dead
rows, including forced signs); the region representation pays only
for f's own kink structure (W ≤ 2 walls here) plus one term. The
gap is exactly the compiled-away computation.

## F-2 Storage: wins precisely when the function is simpler than its parameterization

- **408/408 family: 154 B vs 320 B (2.08×).** Every family net
  computes f = σ(x₂) (the z₁/z₂ dupe cancels under outw = (1,−1,1));
  the region object is 2 pieces + 1 wall + a 2-entry table. The
  parameterization hides this; the exact machinery exposes it
  mechanically.
- **D5: 57 B vs 256 B (4.49×)** (f ≡ 1: one piece, no walls).
- **D3: 300 B vs 320 B (1.07×)** — the win comes from dead-row
  padding (D3 carries an extra dead row; its function equals D1's).
- **D1/D1p/D2/D4: 300 B vs 256 B — LOSS (1.17×).** These functions
  genuinely have 4 pieces + 2 walls ≈ the net's 15 parameters; the
  honest accounting says the exact rep is slightly larger.

The win/lose boundary is *mechanically detectable*: it is exactly
`16·3·(P+W) + 2^W + 8 < 16·#p + 16`, i.e. function complexity vs
parameter count, both computed exactly by the programme's machinery.
No heuristics. Registered as such (P-B) and confirmed, including
the four losses.

## F-3 Canonicalization: 414 parameter points → 5 function objects

- The whole 408-net ν-family collapses to **one** region object.
- D1 ≡ D2 ≡ D3 (three parameterizations, dead rows differ) → **one**
  object, byte-identical.
- Universe total: 5 distinct objects (family σ(x₂); D1/D2/D3;
  D1p; D4; D5).

This is the interpretability payoff stated in the goal: the exact
representation answers "which functions are these, really?" — for
this universe, mechanically and exactly. The exp-016 ε₂-invisibility
phenomenon (same f, different dead structure inflating FD-paths) is
the same coin's other side: the circuit/reader structure carries
information the function does not.

## F-4 The three-way order: function-level < computation-level < circuit

| | ops | bytes |
|---|---|---|
| REGION (function-level) | best (10/15/5) | best (154/300/57) |
| CELLS (computation-level) | middle (26/21/21) | **worst** (599/551/501, 451, 500) |
| NET (circuit) | worst (31/24) | middle (320/256) |

The computation-level structure (the QDADD-shaped per-parent object
the programme has studied since exp-013) is NOT a good storage
format — it pays for every parent's form list and cell table — but
it still beats the circuit on evaluation (dead rows dropped, forced
signs compiled). The function-level object dominates it strictly.
Registered (P-D) and confirmed 414/414 on all three sub-claims.

## F-5 A small exact proposition, machine-checked

**The minimal routing line set for f is exactly the wall set** (lines
containing a dim-1 face between adjacent cells of different
f-terms). Necessity: at an interior point of such a face, every
other line is locally constant, so no other line can separate the
two sides. Sufficiency: pattern regions (over the wall set) are
convex; a convex region meeting two pieces would have to cross a
wall face, which lies on a wall line — contradiction. Orientation
canonicalization ((a,b) ~ (−a,−b)) is required so one geometric
line is one wall (E-018-b's probe-caught inversion aside, this is
load-bearing for pattern well-definedness).

*Audit-driven precision (E18, main-agent-side review; conclusions
unchanged):* (i) the necessity argument needs the choice of a face
point off every other line — always possible since a face has
infinitely many relative-interior points and only finitely many
line crossings. (ii) The sufficiency argument needs the vertex
case: pieces may touch at a point without a shared face; but every
boundary point of a piece still lies on a wall line (at a vertex,
the fan of cells around it contains a consecutive in/out pair
sharing a dim-1 edge through the vertex — a wall face), and an
open convex pattern region cannot contain a point of a wall line
(it would meet both sides, contradicting its constant strict
sign). (iii) Tie-correctness at points on wall lines: the
tie→+ pattern is always realized strictly in the adjacent + sector
(crossing lines give a (+,+) sector; same-geometric-line
degeneracies are excluded by canonicalization), and the selected
piece's closure contains the point, so continuity gives
g_P(x) = f(x).

Consequence: the decision complexity of f (for this routing model)
= (#pieces, #walls): f's planar-subdivision complexity. This is the
concrete anchor for OQ6 (lower bounds for ANY exact representation
as a decision structure): any halfspace-query decision structure for
f must in particular distinguish the two sides of every wall face,
and locally no other query line can do so — suggesting #walls is a
lower bound on the number of *distinct* query lines any such
structure needs (conjecture-grade; not proven here — a decision
tree could re-use lines adaptively, and the formal model of OQ6 is
not yet fixed).

## F-6 Honest costs

Conversion: median 99 dim2d calls / 45 ms per family net (one-time);
the retained model is self-sufficient (the net is discarded — grid
gates verify exact equality of routed evaluation vs the net on
[−4,4]² step 1/2 for all 414 nets, plus [−M,M]² step 1 for the six).
At this scale the savings are ~21 ops/evaluation (family): the
break-even in op-count terms is ~10²–10³ evaluations against the
~10² dim2d-call conversion. No wall-clock speedup is claimed.

## Positioning relative to pilot-001

Pilot-001 measured a *naive* per-region list with vertex
descriptions: 5.4–37× storage loss (negative result, stands).
Exp-018 measures the *minimal glued* form (pieces + walls + table):
the storage loss reverses into a win exactly where the function is
simpler than the parameterization. No contradiction: different
objects, both honestly measured. The pilot's lesson (naive exact
forms lose) refines to: **the naive form loses everywhere; the
minimal form loses only when the function itself is as complex as
the parameters** (D1-class), and wins big exactly on
parameterization redundancy (the dupe family, dead rows, constants).

## What this experiment does NOT establish

- No claim beyond d = 2, [2,2,{2,3},1], this universe.
- The family's 2.08× storage win is one function seen 408× — the
  per-net fact is that the machinery *detects* the collapse, not
  that 408 independent wins were found.
- The wall-count lower-bound connection to OQ6 is conjecture-grade.
- Wall-clock performance, asymptotics, general architectures: out
  of scope (M005 Remark 3's third family question remains open).

## Follow-ups

1. REGION machinery beyond d = 2 (the wall/pattern construction is
   dimension-generic in principle; the certified box is 2D-specific)
   — joins M004/M005 §7.5's d > 2 agenda.
2. OQ6 sharpening: formalize the decision-structure model; try to
   prove #walls as a lower bound on distinct query lines (F-5).
3. The audit (critic cadence): chunked, re-run/review-type chunks
   only (the envelope from exp-017).
