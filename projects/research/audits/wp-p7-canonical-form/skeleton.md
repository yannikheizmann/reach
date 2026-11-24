# WP-P7 — exact multi-gauge CANONICAL-FORM lane — PREREGISTRATION (write-first, frozen BEFORE any run)

Worker lane (the bake-off's creativity slot), fired by the orchestrator
2026-11-22 per `oversight/USER-DIRECTIVE-2026-11-22-broad-pivot.md`
and the WP-N adjudication retitles. All results PROVISIONAL (§18/§28)
until the orchestrator adjudicates. Liveness note: LIVENESS.md (commit
eb56a2a). Binding conventions INHERITED VERBATIM from
`audits/wp-harness-protocol/skeleton.md` (the frozen harness): box
B = [−2,2]², the overlay-vertex certified-error instrument, the q_b
census tie rule, per-layer empirical-entropy accounting (model cost
excluded, declared), the frozen exp-024 census corpus rebuilt via the
imported `census.py`, and `results-wph.json` as ROW ZERO. The loader,
instrument, and accounting are COPIED from the frozen WP-H executor
(commit 176bef9) — imported census.py is never re-transcribed, and
any divergence from row zero is a KILL (control T0 below).

**Plain-language question (§30 rule 22):** trained nets carry gauge
redundancy — hidden units can be permuted, rescaled, sign-flipped, or
be entirely dead without changing the computed function. If we strip
that redundancy away EXACTLY (our own certified machinery, no learned
predictor, zero decoder side-field), how many bytes does the cheapest
honest description of each trained net cost at certified error ≤ 1/16
— and does the stripping shrink the entropy floor itself (fewer
symbols → less n·log₂n), or do trained weights carry no removable
structure at all? **Goal property: STORAGE; scale: the trained toy
corpus** (the frozen exp-024 census population, 36 trained + 9 random,
rebuilt deterministically). **Unit test (rule 21):** the answer is the
first lane scored in certified/byte units whose map is exact and
deterministic — H032's L2 per-net-dimension clause cannot price it
(there is no per-net parameter field at all: the canonicalization rules
live encoder-side; the decoder receives only the canonical net's
symbols). The question is whether the gauge redundancy it kills is
REAL in trained toy weights — measured, never assumed, both ways
frozen in §6.

**H032 ledger (Corollary 1 per net, declared before the run):** every
arm below is a deterministic exact reparameterization applied
ENCODER-side. The decoder reconstructs the candidate net from (i) the
canonical architecture, (ii) the budget b, (iii) the quantized symbol
streams. No predictor field, no per-net side parameters; the one-time
canonicalization rules are code-resident and never transmitted (the
decoder does NOT re-run them). The only side information is the
architecture/arm tag, charged in §2.4. The anti-smuggling clause is
satisfied by construction: at ε = 0 the arm charges the canonical
net's own symbol cost, never a transmitted copy of W (control B-EXACT
certifies function-preservation on B; the certified error is measured
directly by the adjudicated instrument on every candidate).

## 1. The canonicalization rules (cheapest-first; every value path exact rational)

Notation: net = sizes [2,h1,h2,1], layers (W1,b1),(W2,b2),(W3,b3),
all entries exact Fractions. Each rule is a function-preserving-on-B
reparameterization with an EXACTNESS ARGUMENT; every application is
additionally CERTIFIED in-run (ε_cert(before, after) = 0 per step, the
frozen instrument). A rule that cannot prove exactness is a declared
NON-RULE (§1.3) and is never applied.

### 1.1 Arm A — structural canonicalization (the primary arm)

- **C1 constant-folding (function-level).** Candidate constant
  c := f_W(0,0) (exact forward). If ε_cert(W, [2,0,0,1] with b3 = c)
  = 0, the canonical form is [2,0,0,1] with b3 = c. Exactness: the
  certified instrument itself (sup over B of |f − c| = 0). [2,0,0,1]
  is a legal instrument net (empty hidden layers; verified in the
  battery).
- **C2 box-dead layer-1 removal.** Unit i is dead iff
  max over the 4 box corners of u_i ≤ 0 (u_i affine ⟹ corner extrema).
  Then σ(u_i) ≡ 0 on B; remove row i of W1/b1 and column i of W2.
  Exactness: σ(u_i) ≡ 0 on B.
- **C3 box-dead layer-2 removal.** Unit j is dead iff
  max_{x∈B} g_j(x) ≤ 0. g_j is affine on each layer-1 cell; its max on
  B is attained at a vertex of a cell polygon, and every such vertex
  is a pairwise intersection of (layer-1 lines ∪ box edges) in the
  closed box (the WP-H vertex-sufficiency argument applied to one
  net's layer-1 arrangement). Exactness: σ(g_j) ≡ 0 on B.
- **C4 zero-consumption removal.** All-zero W2 column i (layer-1 unit
  consumed by nobody) → remove unit i. All-zero W3 entry j → remove
  layer-2 unit j. Exactness: the unit's output never reaches f.
- **C5 constant-signal folding.** Layer-1 unit i with W1 row (0,0):
  u_i ≡ b1[i]; if b1[i] ≤ 0 it is C2-dead; else σ(u_i) ≡ b1[i] on B
  — fold: b2[j] += W2[j][i]·b1[i] for all j, remove unit i. Layer-2
  unit j with W2 row all-zero: g_j ≡ b2[j]; if ≤ 0 it is C3-dead;
  else fold b3 += W3[0][j]·b2[j], remove unit j. Exactness: the
  folded constant equals the unit's on-B contribution pointwise.
- **C6 proportional-row merging (the scaling gauge, discrete part).**
  Layer-1 units i,k with (W1_i, b1_i) = c·(W1_k, b1_k), c > 0:
  σ(u_i) = c·σ(u_k) globally — merge into the lexicographically
  smaller row: W2[:,k] += c·W2[:,i], remove i. Layer-2 analog with
  W3. Exactness: ReLU positive homogeneity σ(cu) = cσ(u), c > 0.
- **Fixpoint.** Apply C2 → C3 → C5 → C4 → C6 in that order, repeated
  until no rule fires (each step exact ⟹ the fixpoint is exact; C4
  can empty a layer and re-trigger the others). Then:
- **C7 permutation canonicalization.** Sort layer-1 units
  lexicographically by the rational tuple (W1 row, b1), permuting W2
  columns; sort layer-2 units by (W2 row, b2), permuting W3. Exact.
  **Declared byte-neutrality:** the per-layer symbol HISTOGRAMS are
  invariant (within-layer and within-row permutations), so under the
  frozen empirical-entropy accounting C7 changes ZERO bytes —
  registered as an invariance CONTROL (HC-C7): any deviation is a
  KILL. Permutation redundancy is real but row zero never charged
  it; killing it saves 0 bytes BY CONSTRUCTION. This is stated here
  so the honest null result is preregistered, not discovered.
- **C1 ordering.** C1 runs FIRST (it subsumes all structure); if it
  fires, the pipeline ends at [2,0,0,1].

### 1.2 Arm B — arm A + scale normalization (the continuous gauge)

- **C8 primitive scaling.** Per layer-1 unit i with integer-numerator
  row (numerators over the entry lcm): rescale (W1_i, b1_i) by
  c = 1/g (g = gcd of the row's numerators over the common
  denominator), W2[:,i] by g — i.e. normalize the row to PRIMITIVE
  INTEGER entries (the reps.line_norm idiom lifted to units);
  c > 0 so exactness is positive homogeneity. Layer-2 analog
  ((W2_j, b2_j) primitive-integer, W3[0][j] rescaled). Fires only
  when g > 1 (else identity). Exactness: σ(cu) = cσ(u), c > 0.
  This is the Phuong–Lampert scaling gauge (permutation + scaling
  are the only function-preserving transformations for
  non-increasing-width architectures — the declared scope; our
  corpora all have h2 ≤ h1 or near, and the rule is certified per
  step regardless). Arm B = arm A then C8 on the result. Byte
  prediction both ways (§6): primitive rows have SMALLER value
  diversity per unit but the rescaled columns leave the 1/256
  lattice, so b = 8 is no longer identity — arm B may LOSE the
  ε ≤ 1/256 gate entirely on some nets (floor None, recorded). If
  C8 fires nowhere on a net, arm B := arm A (declared equivalence;
  the run asserts no C8 step changed a value).

### 1.3 Declared NON-RULES (considered, proved NOT exact, never applied)

- **Naive ±-pair folding** (unit flip (w,b) → (−w,−b) with
  output-weight negation): σ(−u) = σ(u) − u, so the flipped pair
  differs by the affine remainder w·u, which the [2,h1,h2,1]
  family cannot absorb (no input skip; b3 absorbs constants only).
  RED control RED-wrong proves the instrument catches it. The
  exact sub-cases ARE covered: pair remainder constant ⟺ the unit
  is C5/C1-constant; pair contribution zero ⟺ C2/C3/C4-dead.
- **Always-on (affine-live) unit folding:** an always-on layer-1
  unit is a linear channel into the layer-2 gates; removing or
  re-anchoring it changes the gate GEOMETRY (the kink structure),
  not just an affine tail — no exact within-architecture rule
  exists (this is M004's RAₖ channel, which needs an affine carrier
  unit the family cannot add without changing width; recorded, not
  applied). The ±-pair CENSUS (rows i,k with u_k = −u_i exactly)
  is still measured and reported (predicted: fires 0 times on
  trained nets).
- **Arm-S flip search beyond the declared cap** (§1.4).

### 1.4 Arm S — the M004 shallow-key composition (function-level)

The corpus functions are depth-2 CPWL; M004's canonical key is
defined for shallow nets, where the per-hyperplane kink jump is
provably constant along the hyperplane. At depth, the jump can vary
BY SEGMENT (a [2,2,2,1] witness is constructed in the battery,
HC-S2). Arm S measures where trained corpus functions sit:

- **Kink census (exact).** For every line ℓ of the net's own
  arrangement (build_ipnet's line set: layer-1 lines + all masked
  forms; the arrangement refines f), walk the in-box segments
  (consecutive pairwise intersections of ℓ with the other lines and
  the box edges, sorted along ℓ; box-edge lines themselves excluded
  as kink candidates — an edge-coincident crease is never
  functional on B, M004's crossing trichotomy). Per segment: the
  exact midpoint m, an exact rational probe offset e (half the min
  of |a′·m + c′|/(1+|a′·a|) over other lines), gradients g± at
  m ± e·a computed exactly from the net's activation state, and
  J = ((g+ − g−)·a)/‖a‖². ℓ is FUNCTIONAL iff some in-box segment
  has J ≠ 0; the function is SHALLOW-KEYED iff every functional ℓ
  has the SAME J on all its in-box segments.
- **Compile (only if shallow-keyed).** Klist = the functional
  (primitive line (a1,a2,c), J) sorted; residual g, c fitted exactly
  at one off-arrangement point (∇f minus the live kink gradients;
  c = A(p) − g·p). Canonical form (M004 §2): one unit σ(a·x+c)·J
  per functional ℓ; if g ≠ 0 one affine carrier σ(g·x + (2‖g‖₁+1))
  with output constant c − (2‖g‖₁+1). Minimized form: flip-span
  subset search Σ_{i∈S} J_i a_i = −g (first in (size, lexicographic)
  order; cap #kinks ≤ 14, above which the canonical form is used and
  the cap recorded). **Embedding (declared, for instrument and
  accounting compatibility):** the shallow form is embedded in the
  depth-2 family as [2, K + carrier, 1, 1]: layer-2 unit reads all
  layer-1 outputs with weights J_i (and 1 for the carrier), bias
  M = 1 + Σ|J_i|·max-corner σ(t_i) (+ carrier extent), so the gate is
  ≥ 0 on B (σ(g) = g), and W3 = [1], b3 = (residual constant) − M.
  Exactness: σ(g) = g on B by the M ≥ bound; the certified scan must
  return 0 (P-can-S, 100% of compiled nets — a nonzero there is a
  contradiction between two exact computations and is recorded as a
  BLOCKER-class surprise, never smoothed).
- **Beyond-shallow specimens:** nets whose kink census has a
  segment-varying functional hyperplane are recorded as beyond-key
  (the deep boundary made concrete on trained nets); arm S is
  UNDEFINED for them (this is a phenomenon classification, not a
  rule failure).

## 2. Measurement protocol (frozen)

### 2.1 Corpus + row zero (verbatim WP-H)

Corpus rebuild, loader-divergence controls P1–P4, quantization sweep
b ∈ {0..10} with q_b ties toward +∞, certified error by the
overlay-vertex scan, raw AND entropy byte accounting (model cost
excluded — for tiny canonical streams this EXCLUDES more, i.e.
flatters the canonical arm; the degeneracy is flagged, never
silent), floor bytes*(ε) = min over feasible b of ent_bytes. All
copied verbatim from the WP-H executor (commit 176bef9).

### 2.2 The canonical arms' curves

Per net and per arm X ∈ {A, B, S}: candidate net := q_b(C_X(W));
curve over b ∈ {0..10} of (raw_bytes, ent_bytes, ε_cert(W,
q_b(C_X(W))) exact); floor_X(ε) := min{ent_bytes(b) : ε ≤ ε} + side
bytes (§2.4); None if infeasible. Canonicalization is applied ONCE
to the exact rational net, before quantization — declared (the map
is defined on exact inputs; §1.2 declares the quantization
interaction for arm B).

### 2.3 Canonicalization–quantization interaction

Declared: NOT re-applied per budget. The candidate is always
q_b(C(W)) — a well-defined net the instrument scores directly; no
composition ambiguity exists because the canonical form is a Net,
not a procedure. (Re-canonicalizing q_b(C(W)) would be a DIFFERENT
candidate family — noted, not run, out of frozen scope.)

### 2.4 Side-field accounting (frozen, conservative against this lane)

side_bytes(net, arm) = 1 if the canonical net differs from W as a
parameter object (sizes or values), else 0. The byte covers the
canonical architecture tag (h1′ ∈ 0..20, h2′ ∈ 0..4: 5 bits) AND the
arm selector (2 bits) — 7 bits ≤ 1 byte. Row zero pays NO tag (its
architecture is corpus-given, the same convention as WP-H/WP-P1).
This charges the canonical arm and never row zero: the conservative
direction for our win claim. No other accounting is used for any
bar; raw_bytes floors are reported as context only.

### 2.5 The composition census (entropy-floor shrink)

Per net at b = 8 (identity for arm A on removal-only nets): per-layer
(n, distinct, ent_bits) for the canonical vs original streams; the
WP-H flatness mechanism (ent ≈ Σ_ℓ n_ℓ·log₂ n_ℓ once symbols are
distinct) predicts removals shrink the floor by MORE than the removed
symbols' own share if they also shrink per-symbol costs. Reported
per net; never pooled beyond the declared bar statistics.

## 3. Hand cases (the smoke battery's known answers — all exact)

- **HC-C2a:** [2,2,1,1], u1 = x1−3 (dead on B), u2 = x1, W2 =
  [[1,1]], W3 = [1]: f = σ(x1) on B; C2 removes unit 1 → ε = 0.
- **HC-C2b (boundary):** u = x1−2: max_B u = 0 (at corner (2,·)) —
  σ(0) = 0, still dead; MUST be removed (the ≤ boundary is exact).
- **HC-C2c (affine-live, must survive):** u = x1+2: min_B u = 0 —
  NOT dead (σ(u) = u on B ≠ 0); MUST NOT be removed.
- **HC-C3a:** [2,1,2,1], g2 = h1 − 3 (max_B g2 = −1): removed, ε = 0.
- **HC-C3b (live, must survive):** g2 = h1 − 1.5 (max_B = 0.5 > 0):
  NOT removed.
- **HC-C4:** unit alive, W2 column zero → removed, ε = 0.
- **HC-C5:** u1 ≡ 2 constant-live: folded into b2, removed, ε = 0.
- **HC-C6:** u2 = 2·u1 rows merged (column summed), ε = 0.
- **HC-C1:** σ(x1) − σ(x1) net → [2,0,0,1], b3 = 0, ε = 0.
- **HC-C7:** declared permutation byte-neutrality on pwl3-a0-s0 —
  ent_bytes identical at ALL 11 budgets.
- **HC-C8:** row numerators with gcd 2: primitive rescale fires,
  ε = 0.
- **HC-S1 (the NOTE-1 E-pair, embedded depth-2):** θ₁ = σ(x1) −
  σ(−x1) + σ(x2) via an always-on pass-through layer-2 unit; key
  must be Klist = [((0,1,0), 1)] (t = x2, J = 1), g = (1,0), c = 0;
  g ∉ flip-span {(0,0),(0,−1)} → carrier; compiled net certified
  ε = 0 and byte-compared.
- **HC-S2 (beyond-shallow witness, [2,2,2,1]):** f = σ(x2) +
  σ(x2 − 2σ(x1)): the census MUST find the functional line {x2 = 0}
  with per-segment J = 2 (x1 < 0) vs J = 1 (x1 > 0) → beyond-key, no
  compile.
- **HC-W (WP-H hand cases):** HC1 = 1, HC2 = 1/4, HC3 = 0, HC4 tie
  rule — verbatim (the copied instrument must reproduce them).

## 4. RED controls (one per falsifier class; battery before run, same process)

1. **RED-wrong (a wrong rule MUST be caught):** the naive ±-flip of
   §1.3 applied to A = σ(x1) ([2,1,1,1]) gives f = −σ(−x1); the
   certified instrument MUST return ε = 2 (attained at x1 = ±2) ≠ 0,
   and the per-step certificate machinery MUST reject it as a
   canonical step.
2. **RED-key (a wrong shallow key MUST be caught):** HC-S2 compiled
   with the first-segment J anyway → certified ε MUST be ≠ 0 (the
   instrument is the only judge of function identity).
3. **RED-float:** a float weight and a float line coefficient each
   raise the type guard (copied verbatim).
4. **Determinism:** battery run twice in-process → byte-identical;
   production run twice in-process → byte-identical serialization
   (P7-style).
5. **T0 (row-zero reproduction, the WP-P1-grade control):** the
   recomputed row zero must match the frozen results-wph.json
   BITWISE on all 45 nets × 11 budgets (ent_bytes, raw_bytes, err
   strings) and on bytes* at both gates. Any mismatch = KILL, run
   stops.
6. **Machinery equality:** the integer forward path == reps.net_eval
   byte-equal on 4 declared corpus nets' CANONICAL forms (plus the
   original 4) over the full 64×64 probe grid; for degenerate
   canonical sizes, the direct constant check.

## 5. Production self-checks (any failure = KILL, record, stop)

- **P1–P4:** loader-divergence controls (verbatim).
- **B-EXACT (the exactness bar):** ε_cert(W, C_A(W)) = 0 exactly on
  45/45, AND every individual rule-step certificate = 0 (assert
  count reported). 100% required; any nonzero = instrument/rule KILL.
- **E0′ (identity control):** on nets where arm A changed the net by
  removals/permutation only (no value change), ε_cert(W,
  q_b(C_A(W))) = 0 EXACTLY for b ∈ {8,9,10} (lattice-preservation
  argument: removals and permutations preserve the 1/256 lattice).
  100% of the applicable set; the set's size is recorded (empty set
  recorded honestly).
- **P-can-S:** every compiled arm-S net certifies ε = 0 (§1.4).
- **P5 (self-error):** ε_cert(W, W) = 0 on all 45 (verbatim).
- **Writer asserts:** every serialized ε is an exact Fraction string.

## 6. Frozen both-way bars (never shopped)

- **B-CONST (constancy census):** my certified C1 classification
  must reproduce WP-P1's frozen 14-tag constant list EXACTLY
  (results-wpp1.json classification.const_tags); any divergence is
  a first-class surprise (two instruments disagreeing), investigated,
  never smoothed.
- **B-WIN (the primary bar, on the 22 certified-nonconstant trained
  nets):** canon_floor(1/16) := min over arms of floor_X(1/16) vs
  row-zero bytes*(1/16). **REGISTERS iff ≥ 11 of the 22 nonconstant
  nets land ≥ 25% under row zero** (the directive's example
  threshold); the REVERSE is registered with equal prominence:
  n_unchanged (canon_floor == row zero) and n_worse (canon_floor >
  row zero), with the full per-net table. Both outcomes are
  publishable; neither is softened.
- **B-WIN-256 (context):** the same at ε ≤ 1/256 (arm B/S may be
  infeasible there; None recorded, never treated as a win).
- **B-ENT (the composition/entropy-floor bar):** median over the 22
  nonconstant nets of canon-ent-bits(arm A, b = 8) / row-zero
  ent-bits(b = 8). REGISTERS (floor SHRINKS) iff median ≤ 0.85;
  the honest reverse (median = 1, no shrink) is the expected outcome
  on nets with no removable structure and is reported as such.
- **B-S (the shallow-key census, descriptive both ways):** counts
  n_keyed (certified compiled) / n_beyond (segment-varying
  specimens) over the 36 trained; the byte comparison of arm S
  where compiled (predicted: LOSES on most nonconstant nets —
  the exp-024 wall counts W ∈ {2..15} predict 4·K+7 canonical
  params vs ~19–25 structural params, crossover at K ≤ 3 — and WINS
  only on near-simple functions; the constant class subsumes its
  extreme). The first trained-net beyond-key specimens, if any, are
  a headline finding either way.
- **B-PM (±-pair census, descriptive):** count of exact ±-row pairs
  in the corpus layers (predicted 0 on trained nets; the RED-wrong
  control proves the wrong version would have been caught).
- **B-RND (context):** the same pipeline on the 9 random controls
  (they are expected to carry MORE dead structure; per-net curves
  reported, no bar).

**Frozen predictions (both ways, from prior registered artifacts
only):** the exp-024 census (results-run3.json) records grid-dead
units on 27/36 trained nets and exp-024 wall counts W ∈ {0..15}; the
WP-P1 adjudication fixed the certified constant class at 14/36.
Therefore: (i) arm A is PREDICTED to fire (removals) on most of the
22 nonconstant nets — but the census "dead" test is GRID-based
zero-contribution, a strict SUPERSET of my exact gate-off/zero-
consumption rules (cancellation-dead units are NOT removable), so
the exact-removal count is predicted SMALLER than the census count —
the cancellation fraction is the surprise-rich zone and is reported
as a three-way Venn (gate-off / zero-consumption / census-only);
(ii) 5 nonconstant nets have NO census-dead units (bump-a1-s0,
bump-a1-s1, bump-a2-s1, fold-a1-s2, xor4-a1-s0) — predicted
UNCHANGED by arm A unless C6 merges fire (the census test cannot
see proportional merges); (iii) the constant class collapses to ~1
byte (0-byte ent streams + 1-byte tag — the singleton-stream
degeneracy of the frozen accounting, flagged in every table);
(iv) B-WIN is predicted to hinge on whether exact removals reach
enough symbols on enough nets: removing 3+h2 symbols from a
19–25-symbol net at the all-distinct plateau saves ~3–4 bytes of a
~7–11-byte floor — near the 25% bar; either side is a clean
finding. (v) B-ENT predicted to register IFF removals fire broadly.
No prediction here was obtained from any new run of mine.

## 7. Executor + outputs

One script (`executor.py`), ONE process, `nice -n 19`, ≤ 10 CPU-min
(expected ≈ 1–3 min wall; the WP-P1 lane ran its strictly larger
scan load in 30 s). Smoke battery first; the registered run proceeds
only if the battery is clean. Outputs: `results-wpp7.json` (per-net
arm curves with exact Fraction strings, rule-firing records,
per-step certificate counts, kink census, classification, bars),
`run-output-wpp7.txt` (verbatim), `report.md` (≤ 150 lines;
per-net table vs row zero; verdicts per frozen bars with numbers;
surprises never silent; verbatim `date` stamps). Lane touches only
`audits/wp-p7-canonical-form/`; targeted git add only; exp-045's
heavy slot untouched; other lanes' directories and research-lean
untouched. Commit order: this skeleton FIRST (pushed), then
executor (pushed), then run artifacts + report (pushed).

---

**DATED PRE-RUN CORRECTION (2026-11-22, before any run):** §1.2's C8
scale factor was written "c = 1/g" — a transposition slip. The
governing intent (stated in the same sentence) is normalization to
PRIMITIVE INTEGER rows: with D = lcm of the row's entry denominators
and g = gcd of the integer numerators n = v·D, the factor is
**c = D/g** (positive rational; fires iff c ≠ 1, i.e. iff the row is
not already primitive-integer). Example: row (1/2, 1/4, 3/4) has
D = 4, n = (2,1,3), g = 1 → c = 4 → primitive-integer row (2,1,3),
column rescaled by 1/c. All other skeleton text unchanged; no bar,
control, or prediction is affected (arm B remains the declared
both-way experiment). HC-C8's known answer is updated accordingly.
