# PREREGISTRATION — exp-027 (probe FD-026): reduced ordered wall-DAGs

Date: 2026-11-19 (evening). Executor: FIRST-HAND (the subagent executor
path is down — 7 documented session deaths, λ62 attempts 1–7 + λ63; per
GOAL.md probes may be executed first-hand when executors die; designer ≠
executor separation preserved via the frozen scout design + this
pre-registration-first protocol). Design source: 
knowledge/frontiers/FD/scout-FD-report-2026-11-19.md §4 (quoted verbatim
below). Machinery (imported VERBATIM via importlib, never reimplemented):
exp-018 reps.py (build/route_eval/grid_check/canonical_line), exp-015
structure() (via exp-022 probe.py key_of/struct_key), exp-013 net_wnu +
WS/DS/NUS, exp-016 NETS (the six), exp-007 rp. Census conventions: tie
rule ≥ 0 → bit 1; exact Fractions; never round; pure CPU.

## §1 The object under test

A decision DAG over the exp-018 REGION data of a net:
- TESTS: the exp-018 WALL lines in the registered orientation-canonical
  order — `reps.build(net)["region"]["walls"]` = `sorted()` output of the
  canonicalized (a1,a2,c) triples. This fixed order is the "variable
  order". Test at node level i: bit = 1 iff a·x + c ≥ 0 (registered tie).
- LEAVES (PRIMARY, the scout's pin): exp-018 PIECE ids ("leaves are
  exp-018 PIECE ids (affine (a,b) terms)"). L = distinct leaf nodes.
- LEAVES (E-mode, supplementary): deduplicated TERM ids — the
  function-representation variant (cross-piece term dedup, which
  exp-018's registered REGION model explicitly does NOT do). Reported
  alongside; all P1–P5 verdicts adjudicated in piece mode as registered;
  E-mode is the storage-improvement variant.
- SEMANTICS: the partial function g: {0,1}^W ⇢ pieces given by
  `region["table"]` (pattern int, MSB-first over the wall order).
  Soundness fact (derived, to be machine-checked): each wall-pattern
  region is convex and lies within one piece (adjacent cells with equal
  terms never differ in a wall bit, since walls are term-change lines);
  hence g is well defined.

## §2 Constructions (pre-registered definitions)

- A (naive): full ordered binary tree over the W bits, leaves = g values
  (dead = unrealizable pattern), then bottom-up structural reduction:
  R1 hash-cons (merge isomorphic subtrees: same test level, same
  children), R2-forced (a branch with no realizable continuation —
  structurally: reduced to the dead marker — is dropped, node replaced
  by the live child), R2s (low child node id == high child node id →
  node replaced by it). Deterministic, no choices.
- C (A with the opposite R2-strict tie-break): identical to A but IF a
  semantic-only elimination ever applies (see R2v-strict), C takes the
  high child where A takes the low child. (Only differs from A if
  R2v-strict fires; recorded.)
- C2 (independent assembly path): incremental trie insertion of the
  table patterns in a fixed scrambled order (pre-registered: sorted by
  (hash(str(pattern)) mod 2^30, pattern) — deterministic), then the same
  structural reduction. A genuinely independent code path from A.
- B (semantic hash-cons): bottom-up keyed by CONTENT: content(node) =
  the partial function {suffix assignment → value} over the table
  patterns under the node's prefix; constant-content subtree → leaf;
  equal-content children → merged (no choice); hash-cons on
  (level, content-id(lo), content-id(hi)).
- R2v-strict SCAN (post-hoc on A's output): a node whose two children
  are structurally distinct but route every realizable continuation to
  the same piece (table-restricted content equal) is a SEMANTIC-only
  elimination. PREDICTED: never fires on this universe. If it fires:
  recorded as the Bryant-break localization datum (the scout's §4
  falsifier-stakes: "P3 failing is NOT a failure — it would localize
  exactly WHERE Bryant's proof breaks").

## §3 Cost models (exp-018 §2 recited; boundary formulas pinned)

Recited verbatim (registered, frozen):
- bytes_REGION = 16·(d+1)·(P+W) + 2^W + 8, with d = 2 → 48·(P+W) + 2^W + 8.
- ops_REGION = 5·W + 5.
- bytes_NET = 16·#params + 16; ops_NET = 5·n1 + 7·n2.
- bytes_CELLS = 16·(d+1)·(n1 + Σ_s k_s + Σ_s C_s) + 2^n1 + Σ_s 2^{k_s} + 8;
  ops_CELLS = 5·n1 + 5·k_max + 6.

NEW, pinned here BEFORE any run (the "boundary formula analog of
exp-018 F-2" the scout requires):
- bytes_DAG(piece) = 16·3·(P + W) + 12·(N + L) + 8, where N = internal
  nodes, L = distinct leaf nodes, 12 B/node = int32 wall index + two
  int32 child slots (leaves are nodes with wall index = −1, low = piece
  id). Every byte counted; no elision; mirrors exp-018's discipline.
- bytes_DAG(term-mode) = 16·3·(T + W) + 12·(N' + L') + 8, T = #distinct
  terms.
- ops_DAG_query(x) = 5·(#tests on the path) + 4.
- EXACT IDENTITY (G-3, checked per net):
  bytes_DAG(piece) − bytes_REGION = 12·(N+L) − 2^W
  (term-mode: − 48·(P−T) additionally).
  The DAG wins storage ⟺ 2^W > 12·(N+L) − 48·(P−T).
- Sensitivity note pinned: an 8-byte-node variant (int16 slots) is
  recorded for every net; conclusions must be robust to it.

## §4 Universe

(a) The exp-013 ν-family: all 408 nets, enumeration verbatim:
    [(w,δ,ν) for w in WS for δ in DS for ν in NUS] via e13.net_wnu.
(b) The six exp-016 designed nets: D1, D1p, D2, D3, D4, D5 (verbatim
    e16.NETS).
(c) E-COHORT (extension layer, pre-registered HERE before any run;
    motivated by E-n1 below): five designed exact-rational nets
    engineered so the DAG machinery (dead branches, sharing, crossover)
    actually fires. All d=2, walls strictly inside [-2,2]:
    - X1 "triangle": [2,3,3,1], W1 = [[1,0],[0,1],[1,1]], b1 = 0;
      W2 = I3; outw (1,1,1); b3 = 0.  f = σ(x1)+σ(x2)+σ(x1+x2).
    - X2 "triangle-shares": same W1/W2; outw (1,1,−1); b3 = 0.
      f = σ(x1)+σ(x2)−σ(x1+x2).
    - X3 "slab": [2,2,2,1], W1 = [[1,0],[1,0]], b1 = (0,−1); W2 = I2;
      outw (1,−1); b3 = 0.  f = σ(x1) − σ(x1−1).
    - X4 "staircase-repeat": [2,4,4,1], W1 = [[1,0]]×4,
      b1 = (0,−1/2,−1,−3/2); W2 = I4; outw (1,−1,−1,1); b3 = 0.
      f = σ(x1)−σ(x1−1/2)−σ(x1−1)+σ(x1−3/2).
    - X5 "ladder": [2,8,8,1], W1 = [[1,0]]×8,
      b1 = (0,−1/4,−1/2,−3/4,−1,−5/4,−3/2,−7/4); W2 = I8;
      outw (1,−1,1,−1,1,−1,1,−1); b3 = 0.
      f = alternating sum of σ(x1−k/4), k = 0..7.

### §4.1 Hand-pre-registered predictions for the E-cohort
(derived by hand BEFORE the run; all falsifiable; exact Fractions)

| net | walls (sorted order) | P | T | realizable/dead | N | L(piece) | bytes_DAG(piece) | bytes_REGION | Δ (identity) |
|-----|----------------------|---|---|-----------------|---|----------|------------------|--------------|--------------|
| X1  | (0,1,0),(1,0,0),(1,1,0) | 6 | 6 | 6 / 2  | 5 | 6 | 572 | 448 | +124 |
| X2  | same                  | 6 | 5 | 6 / 2  | 5 | 6 | 572 | 448 | +124 (term-mode 512, +64) |
| X3  | (1,0,−1),(1,0,0)       | 3 | 3 | 3 / 1  | 2 | 3 | 308 | 252 | +56 |
| X4  | (1,0,−3/2),(1,0,−1),(1,0,−1/2),(1,0,0) | 5 | 4 | 5 / 11 | 4 | 5 | 548 | 456 | +92 (term-mode 488, +32) |
| X5  | (1,0,−7/4),(1,0,−3/2),…,(1,0,0) | 9 | 9 | 9 / 247 | 8 | 9 | 1028 | 1080 | **−52 (DAG WINS — the crossover)** |

X5 term table (hand): 0, x1, 1/4, x1−1/4, 1/2, x1−1/2, 3/4, x1−3/4, 1
(all 9 distinct). X4 terms: 0, x1, 1/2, 3/2−x1 (T=4 < P=5: the 0-term
repeats at both ends → term-mode leaf sharing fires). X2 terms:
0 (shared by regions (+,+,+) and (−,−,−)), −x2, −x1, x1, x2 (T=5<P=6).

Mean path (registered probe grid (−4,4,1/2), 289 points, hand-derived):
X3 = 28/17; X4 = 47/17; X5 as-built (sorted = reverse-ladder root) =
89/17, and the reversed permutation (forward ladder) = 68/17 = 4.0 —
PINNED: wall order changes query cost but not storage (both orders give
N=8, L=9 on X5). All < W (P4 PASS on cohort). Family = 1 = W (FAIL);
D1-class = 2 = W (FAIL).

## §5 Predictions (scout §4 quoted VERBATIM, then calibration)

- **P1 (SIZE)**: "bytes_DAG < bytes_REGION = 16·3·(P+W) + 2^W + 8 on ≥90%
  of the universe (the 2^W dense routing term is what the DAG removes).
  Boundary formula analog of exp-018 F-2 to be stated exactly before
  runs." — CALIBRATION (E-n1, dated here before the run): the frozen
  exp-018 §4 tables show W = 1 for ALL 408 family nets (f collapses to
  σ(x2): P=2), W = 2 for D1–D4, W = 0 for D5 — so 2^W ≤ 4 while
  12(N+L) ≥ 12: P1 is predicted to FAIL on 414/414 (deltas: family +34,
  D1-class +80, D5 +11). With the E-cohort: predicted FAIL on X1–X4,
  WIN on X5 (−52). Overall: 1/419 ≈ 0.24% ≪ 90% → **P1 predicted FAIL**;
  the honest successor law is the §3 identity with the crossover at
  2^W > 12(N+L) − 48(P−T) (first crossed at W = 8 on X5).
- **P2 (SANITY/BOUNDS)**: "DAG node count ≤ CELLS rep byte count on most
  of the universe; DAG ≥ W tests (each wall is required — exp-018
  minimality transfers) and leaves = P exactly." — Interpretation pinned:
  (a) bytes_DAG ≤ bytes_CELLS on ≥90% (predicted PASS: family 188 ≤
  501/551/599; six ≤ ~500s; cohort ≤ CELLS with 2^n1 ≥ 256 for X5);
  (b) N ≥ W (predicted PASS: N = W on family/slab/staircase/ladder,
  N > W on the D1-class and triangles); (c) L = P exactly in piece mode
  (predicted PASS: every piece has an interior point → reachable).
- **P3 (CANONICITY — load-bearing)**: "three independent constructions
  (naive full covector tree then reduce; bottom-up memoized per-cell
  assembly; reduction under different cell-enumeration orders) yield
  byte-identical reduced DAGs (hash equality) for every net tested.
  Deliberate negative control: permuted wall orders yield DIFFERENT
  reduced diagrams (order-sensitivity, the ROBDD analog)." —
  Constructions pinned as A/C2/B (§2; C is the tie-break variant).
  Predicted: A = B = C = C2 on all 419 (canonical serialization
  equality); the designed-universe part is VACUOUS (no reduction fires
  at W ≤ 2 with injective g — recorded honestly); the discriminating
  cases are X1–X5 (dead-branch pruning at 2/2/1/11/247 patterns;
  term-mode sharing on X2/X4). R2v-strict predicted to NEVER fire.
  Negative control (permutations): for W ≤ 4 nets ALL W! permutations;
  X5 (W=8): identity, reversed, rotations 1–4, shuffles (0,2,4,6,1,3,5,7)
  and (7,5,3,1,6,4,2,0) — 8 sampled. NO directional prediction is
  pinned for the control (the scout expects order-sensitivity; hand
  analysis of these small arrangements suggests (N,L) may be
  order-invariant here — the measurement adjudicates; if no permutation
  changes (N,L,serialization) on any net, that is recorded as a
  candidate observation: order-insensitivity at arrangement scale,
  contrasting Boolean ROBDDs).
- **P4 (QUERY COST)**: "mean path length over the registered probe grid
  < W (strictly fewer tests than the dense REGION evaluation) with
  exact mean ops recorded; and honest recording that at micro scale
  ops_DAG > ops_NET (expected — exp-018 already shows the forward pass
  wins ops at this size; the claim is relative to REGION, not to NET)."
  — Predicted: FAIL on the designed universe (mean path = W exactly:
  family 1, D1-class 2); PASS on X1–X5 (28/17 < 2, 47/17 < 4, 89/17 < 8,
  triangles < 3). Mean ops recorded exactly; ops_DAG vs ops_NET recorded
  honestly (family: ops_DAG = 9 < ops_NET = 31 — the claim is vs REGION:
  9 < 10 ✓).
- **P5 (CROSS-CHECK)**: "nets with equal exp-022 struct_key yield
  identical reduced DAGs (canonicity ↔ drift-free invariant alignment;
  any mismatch = a discovery about either object)." — Pin: DAG identity
  = canonical serialization (as-built). Predicted: no struct_key-equal
  pair with different DAGs on this universe (PASS); cross-tab recorded
  both directions: the 408 family nets have ONE DAG (identical f) while
  their struct_keys are expected to span MULTIPLE classes (exp-022
  per-class tables) — key strictly finer than function there; recorded
  as the expected asymmetry, not a violation. X-cohort struct_key
  computation is best-effort (machinery was censused at n1 ≤ 3; if
  structure() is infeasible at n1 = 8 it is skipped for X5 only, noted).

## §6 Gates (all must PASS or the run halts for a dated layer)

- G-1 REGRESSION: reps.build outputs must match exp-018 §4 frozen
  tables: every family net: P=2, W=1, bytes_REGION=154, ops_REGION=10;
  D1,D1p,D2,D3,D4: P=4, W=2, bytes_REGION=300, ops_REGION=15;
  D5: P=1, W=0, bytes_REGION=57, ops_REGION=5.
- G-2 CORRECTNESS: for every net, on the registered probe grid
  (−4,4,1/2): DAG eval (both modes) == reps.route_eval == net_eval at
  ALL 289 points, and no grid point fails to route.
- G-3 IDENTITY: bytes_DAG(piece) − bytes_REGION == 12(N+L) − 2^W
  exactly, per net (term-mode variant also).

## §7 Protocol

First-hand execution; pre-registration-first (this file precedes the
run); exact Fractions; outputs preserved verbatim (failed runs kept);
frozen as experiments/exp-027-reduced-wall-dags/; every finding
registered as CANDIDATE pending a genuine second hand (two-hands rule;
subagent path down, recovery protocol active). Honest negative results
are registrable (P1's predicted failure and the crossover successor law
are the probe's primary deliverables if they hold).
