# λ237 (unit 253) — the multi-wall certified compression curve — PREREGISTRATION (write-first, frozen BEFORE any run)

Worker lane, fired by the orchestrator 2026-11-22. Object: H020's OPEN
flag ("the JOINT multi-wall deletion levels — the whole-box minimax
affine (~39 refined vertices) — the natural next computation if the
filtration is ever pushed to the box scale"; H020 dated discharge
layer, l.415–420), building on λ108's DISCHARGED minimax affine
coarsening (audits/lambda108-minimax-coarsening/, adjudicated ACCEPT).
Plain question: **how much structure does a certified error ε shed
from a network's skeleton — JOINTLY across the whole arrangement, not
just one wall?** Goal: STORAGE. Scale: toy (the frozen 28-net exp-038
LCG cohort, loaded exactly as audits/lambda112-bytes-sc1-census/
l112_bytes_sc1_census.py loads it). All results PROVISIONAL (§28)
until the orchestrator adjudicates. POOLED COHORT STATEMENTS FORBIDDEN
— per-net curves only (the sole permitted cohort numbers are the
pre-registered bar statistics below).

## 1. The Lemma-2 extension to joint wall-set deletion (stated and PROVED)

Notation follows λ108's frozen definitions (report.md l.85–124): A =
the rep's wall list (rational lines), box B = [−4,4]² (the frozen
exp-041 data box, identical to the witness scope of λ108 and to
λ112's W; the certified box is provenance only). S ⊆ walls a deleted
wall-SET. A∖S = the arrangement of the remaining walls; its
full-dimensional cells on B are the coarsened cells.

**Lemma 2′ (joint refined-vertex reduction).** Let C be a coarsened
cell (full-dim cell of A∖S on B), D_C = the walls of S whose line
meets closure(C), and cons(C) = C's signed remaining-wall constraints
+ box. Let V(C) = all points p ∈ C that arise as the intersection of
two distinct lines from cons(C) ∪ D_C. Then for every affine g:
sup_{x∈C} |f(x) − g(x)| = max_{v ∈ V(C)} |f(v) − g(v)|.

*Proof.* (⊇) V(C) ⊆ C by construction, so max over V(C) ≤ sup over C.
(⊆) The refined complex of C is C cut by the D_C lines; since
D_C ⊆ A's walls, its cells are exactly the cells of the ORIGINAL
arrangement A inside C, on each of which f is affine (the rep fact:
f is affine on every full-dim cell of A; both λ108 M9e and the frozen
columns verify this machinery). h = f − g is continuous on C and
affine on each closed refined cell. sup over compact C is attained at
some x*; x* lies in a closed refined cell R; h|R affine on the
polytope R, so it attains its max over R at a vertex of R. Every
vertex of R is the intersection of two of R's defining lines, which
are among cons(C) ∪ D_C, and lies in R ⊆ C — hence in V(C). So
sup_C |h| = max over refined-cell vertices ≤ max_{V(C)} |h|. ∎

Note V(C) may contain non-extreme points (mid-edge intersections,
interior D_C-intersections, D_C crossings on zero-kink extents); each
such point v lies in a closed refined cell R with h|R affine, so its
constraint |h(v)| ≤ max over R's vertices is IMPLIED — extra points
never change the LP optimum. Cutting by zero-kink deleted walls is
therefore SAFE (the λ108 single-wall zero-jump no-op generalizes).

**Lemma 3′ (per-cell joint minimax; λ108 Thms 1/3 verbatim).** On
each coarsened cell C the minimax affine value d(C) := min_{g ∈ Aff(C)}
sup_C |f − g| exists, is a single exact rational, and equals the LP
value min t s.t. |f(v) − g(v)| ≤ t ∀v ∈ V(C) — the SAME exact LP as
λ108 (Lemma 2′ reduces it). d(C) = 0 ⟺ some affine function
interpolates f at ALL of V(C) (if it does, h vanishes at every
refined-cell vertex, hence identically; if not, sup > 0) — the
machine's exact rank-consistency shortcut, used as a certified
d=0 detector that skips the LP.

**Theorem (joint certified error).** d(S) := max over coarsened
cells C of A∖S on B of d(C), where cells with D_C = ∅ contribute 0
(f affine there). The certified compression object is the coarsened
complex with the per-cell minimax affine terms (λ108's frozen
"d_τ := max over coarsened cells" convention, per-cell independent —
a possibly discontinuous PWL reconstruction); d(S) is its EXACT
certified sup-error on B, the sup attained on recorded refined
vertices. [Scope note, declared: a CONTINUOUS coarsening would need a
bigger joint LP across cells and is NOT this lane; λ108's frozen
per-cell convention is followed.]

**Theorem (monotonicity).** S ⊆ S′ ⟹ d(S) ≤ d(S′). *Proof.* Every
cell C′ of A∖S′ is a union of cells R of A∖S. Let g′ be optimal for
S′; on each R ⊆ C′, g′|R is affine, so sup_R|f−g′| ≥ d(R); hence
sup_{C′}|f−g′| ≥ max_{R⊆C′} d(R), and d(S′) = min_{g′} max_{C′} sup
≥ max over all R (each R lies in some C′) = d(S). ∎ Corollary: the
per-net ladder d(S_k) is a nondecreasing staircase in k, and
d(S_k) ≥ max_{w∈S_k} d({w}) (each single-wall optimum is available
to the S_k-cell LP as one affine piece per refined cell). Both are
machine-checked (P6/P7); a violation is a machinery KILL.

No genuine obstruction found: the extension is the single-wall proof
with "one deleted wall" → "the D_C lines". If the machine run
contradicts any stated theorem, that is a (B)-side outcome recorded
honestly (STOP and record).

## 2. Frozen design (per net; no pooling)

1. Loader: EXACTLY λ112's idiom — run_fc1 via importlib from
   experiments/exp-028-hinge-expansions/run_fc1.py (guarded; verified
   import-safe by λ112), fc1.random_net(k), reps = fc1.reps,
   rep = reps.build(net), walls = rep["region"]["walls"] coerced with
   F() AT LOAD. Cohort = the frozen NETS list verbatim (28 nets).
   Loader-divergence controls: rep wall count == exp-051's frozen
   n_walls column 28/28; stored exp-041 wall lines == rebuilt rep
   walls IN ORDER (J1) 28/28 (the λ108 M9a discipline).
2. Per-wall single-wall certified errors d({w}) via the λ108 M9
   machinery COPIED VERBATIM (off-box sampled verification → 0; DEAD
   → J2–J4 no-op → 0; functional → per-nonzero-subsegment merged cell
   via seg_mid, refined vertices, exact LP, max over deduped cells).
   Witness control: net 2 wall 4 d = 6545/13092 byte-exact, plus the
   full net-2 per-wall table byte-exact vs the λ108 report values.
3. Ladder: order walls by ASCENDING (d({w}), wall index) — frozen
   tie-break by rep order, no shopping. Deletion levels k = 0,1,2,…:
   S_k = the first k walls in that order; per level compute d(S_k) by
   the joint path (§1), plus structure counts: walls_left = n − k,
   n_cells = # full-dim cells of A∖S_k on B (area-coverage checked:
   Σ cell areas == 64 exactly per level), n_zero_cells (D_C = ∅ or
   rank-consistent → d = 0 certified). Per crossed cell: V(C)
   RECORDED (strings), f-values recorded, d(C) exact Fraction, argmin
   recorded; the LP is exact throughout (see §5 solver).
4. Per-net stopping rule (operational, frozen): compute levels
   k = 0,1,2,… sequentially; STOP after the first level with
   d(S_k) > 1/16 (the gate exit, recorded) or after k = n (all walls
   deleted). Deterministic per-net op-cap: if the lane's exact-LP op
   counter exceeds 3,000,000 for that net, descope that net's
   remaining deeper levels (recorded explicitly — descope levels
   NEVER the cohort). k* := max{k : d(S_k) ≤ 1/16} (well-defined by
   monotonicity; d(S_0) = 0; a descoped-not-yet-crossed net records
   k* as its last completed level, flagged as a lower bound).
5. Descriptive per-net readout (NOT a bar): bytes_after at k* via the
   frozen e018 convention applied to the coarsened complex
   (16·3·(n_cells + walls_left) + 2^walls_left + 8) — the STORAGE
   context datum only.

## 3. FROZEN both-way bars (pre-declared exactly; never shopped)

- Gate ε = 1/16 (exact Fraction). Wall-shed fraction (per net) :=
  k*/n_walls. "Reach 3-wall deletion under the gate" := n_walls ≥ 3
  AND d(S_3) ≤ 1/16.
- **(A) SUBSTANTIAL:** median over the 28 nets of the wall-shed
  fraction ≥ 25% → the compression curve is a law-candidate.
- **(B) CONFINED:** median < 25%, OR fewer than half the nets (i.e.
  < 14) reach 3-wall deletion under the gate → the certified ε-tier
  is single-wall-deep.
- Honest middle allowed (neither branch's threshold cleanly met —
  report MIXED with the exact numbers). Headline: median shed at
  the 1/16 gate + range [min, max] over the 28 nets.

## 4. KILL falsifiers (any fires → the run records KILL and stops)

- **K1:** net 2 wall 4 single-wall error ≠ 6545/13092 through this
  lane's path (byte-exact), or the net-2 per-wall table diverges from
  the λ108 report values, or the joint path with S = {wall 4} ≠
  6545/13092.
- **K2:** the zero-jump stratum does not reproduce: the cohort-wide
  count of stored zero-jump subsegments (on-box walls) ≠ 231, or any
  of them fails the J2–J4 no-op check.
- **K3:** any reported error that is not an exact Fraction produced
  by the LP, or whose refined-vertex set is not recorded in the
  results (the writer type-asserts Fraction at every write; all
  V(C) serialized).
- **K4:** any pooled cohort curve/statement in the output (per-net
  keyed records only; the only cohort numbers are the §3 bar
  statistics; structural guard on the output dict).
- **K5:** cohort divergence from the λ112 loader (NETS list,
  wall-count column mismatches, J1 failures).
- **K6:** a monotonicity or single-vs-joint consistency violation
  (d(S_k) < d(S_{k−1}), or d(S_k) < max_{w∈S_k} d({w})) — contradicts
  §1's proved theorems → machinery KILL (record, never retro-fit).

## 5. Exact LP solver (the only new mechanics beyond λ108)

Per-cell values are computed by an exact EXCHANGE algorithm over the
λ108 row set (provably equal to λ108's exhaustive enumeration):

Seed the active set with both rows of 3 non-collinear refined
vertices (a full-dim cell always has them; this kills lineality, so
the restricted LP is pointed and bounded below). Repeat: solve the
restricted LP by λ108's exhaustive 4-basis enumeration over the
active rows (solve_ns, exact); scan ALL rows for the worst violation;
if none, the candidate is feasible for the full LP at the restricted
optimum, which is ≤ the full optimum ≤ (feasibility) the candidate's
t — hence EQUAL: exact. Else append the single most-violated row
(algorithm: each iteration adds a row that was not active — the
restricted optimum satisfies all active rows — so termination in
≤ 2m−6 iterations). All arithmetic exact Fractions; a float anywhere
in a value path raises (type guard). Smoke S1 additionally runs
λ108's ORIGINAL exhaustive enumeration on the witness and small
cells and requires byte-identical values (two algorithms, one
answer). For |V| ≤ 8 the joint path uses the exhaustive enumeration
directly (identical values, cheaper than exchange).

## 6. Smoke battery (must ALL pass before the registered run)

- S1 witness: net 2 wall 4 = 6545/13092 through BOTH the λ108-copy
  single-wall path AND the joint path with S = {4}; the full net-2
  per-wall table == λ108 report values; exchange == exhaustive on
  every net-2 cell (byte-identical).
- S2 census scope: net 2's zero subsegments 14/14 J2–J4 clean
  (λ108 M10); J1 order join on nets 2, 11, 27.
- S3 RED controls, one per falsifier class:
  (K1-RED) corrupt one witness f-value (+1) → the LP value MUST
  change (machinery sensitivity);
  (K3-RED) feed the LP a float → the type guard MUST raise; feed the
  writer a float d → the writer MUST raise;
  (K4-RED) feed the writer a deliberately pooled payload (a
  "cohort_curve" key) → the structural guard MUST raise;
  (K5-RED) "rand13" ∉ exp-051 frozen columns (fires) and a crossed
  J1 (net 2's rep walls vs net 3's stored lines) MUST fail.
- S4 determinism: the net-2 pipeline (singles + ladder) run twice,
  serialized byte-identical.
- S5 production write end-to-end: smoke writes results-l237-SMOKE.json
  through the SAME writer as production; parsed back; keys verified.

## 7. Executor + outputs

One script (l237_multwall.py), two modes (--smoke, --production).
Production self-checks (P-bars, all must pass before the verdict is
read): P1 witness K1; P2 net-2 table; P3 J1 28/28; P4 wall counts vs
e051 28/28; P5 census 231/231 clean; P6 monotone ladders; P7
joint ≥ max-single; P8 area coverage == 64 at every level; P9 writer
Fraction/vertex-set asserts; P10 K4 structural guard. Then §3 bars,
verdict, headline. Outputs: results-l237.json (per-net curves, all
V(C), exact strings), report.md (≤ 150 lines; per-net curve table;
verdict per bars; surprises never silent; clock stamps verbatim from
`date`). Compute: ≤ 10 CPU-min, ONE process per invocation, nice 19;
read-only outside this lane; probe_l92.py never imported (import path
run_fc1 → reps → tropics → e2b/e4 only, λ112-verified); λ108's
machinery COPIED with dated provenance, never imported.
