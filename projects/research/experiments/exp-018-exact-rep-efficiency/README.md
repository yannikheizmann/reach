# exp-018 — exact-representation evaluation/storage efficiency (E2)

Status: REGISTERED (frozen tables §4, predictions §5). Not yet run.
Registration date: 2026-11-18. Precedes any run of §6.

## §0 Corrections

- **E-018-a** (probe run-2, pre-run, registration error in a
  secondary table). §4.3 claimed "Cells: C = 1,1,1,2 per parent (at
  (1,1) both z₁-signs are feasible)". FALSE for ν ≤ 0: at parent
  (1,1) = {u₁ > 0, u₂ > 0}, z₁ = u₁ − ν·u₂ > 0 is FORCED when
  ν ≤ 0 (z₁ = u₁ + |ν|·u₂ with both terms positive), so
  **C(1,1) = 2 ⟺ ν > 0**. This is consistent with exp-017's frozen
  per-class tables (CIm/CIIb/CIIIp list cells_full = 1 at (1,1)),
  which the registration failed to check. Corrected: ΣC = 5 (ν > 0),
  4 (ν ≤ 0); CELLS bytes 599 (ν > 0), 551 (ν < 0, ν ≠ −1),
  501 (ν ∈ {0, −1}); CELLS ops unchanged (k_max = 2 always); REGION
  tables unaffected (f = σ(x₂) never reads z₁). 14 probe FAILs, all
  `bytes_cells` on ν ≤ 0 family nets; outputs preserved
  (probe-output-run1/2.txt).
- **E-018-b** (probe run-1, pre-run, machinery/probe code). (i)
  reps.py built the wall constraint pairs as (bit-1, bit-0) but
  indexed them by the bit value — an indexing inversion that
  scrambled the pattern table (D1 checks failed 4/4 patterns);
  fixed to (bit-0, bit-1) with index == bit value. (ii) the probe
  passed `None` as the net to grid_check (crash). Both fixed before
  any registered run; registered tables unaffected. The exp-017
  standing warning (bit/index confusion in adjudication code)
  applies; here the bug was in the machinery under test, caught by
  the registered-table checks.

## §1 Question, scope, context

**Question (E2 core).** Does the programme's exact representation — now
computable in *minimal glued form* thanks to exp-014/017 — measurably
improve **evaluation cost** (exact operation count to compute f(x)) or
**storage** (exact serialized bytes of a self-sufficient retained model),
relative to the original parameter circuit, on the censused universe?

**Scope (honest limits, binding).**
- Universe: the 408-member ν-family of exp-013 (all with outw = (1,−1,1),
  so the z₁/z₂ dupe cancels and f = σ(x₂) identically — the family
  collapse is itself an exp-013/017 finding) plus the six designed nets
  of exp-016. Total 414 nets, d = 2, single output, exact rationals.
- Metrics are **exact counts**: scalar operations and serialized bytes
  under the registered models of §2. No wall-clock claims about
  evaluation; no asymptotic claims; no claims beyond this universe.
- Conversion (building the exact rep from the net) is a **one-time**
  cost, reported honestly (§2.4): it is large relative to one
  evaluation and the experiment does not claim otherwise.
- Pilot-001 measured a *naive* region list (per-region vertex
  descriptions) and found a 5.4–37× storage loss. Exp-018 measures the
  *minimal* region form (glued pieces + wall lines + routing table),
  which is a different object; no contradiction is claimed or implied.

## §2 Representations and registered cost models

### §2.1 NET — the parameter circuit

The original `rp.Net([2,2,n2,1], …)`. Parameters: W1 (n1×d), b1 (n1),
W2 (n2×n1), b2 (n2), W3 (1×n2), b3 (1). Parameter count
`#p = n1·d + n1 + n2·n1 + n2 + n2 + 1`.

**Evaluation protocol** (worst case, dense): for each layer-1 row i:
dot W1[i]·x (d mult + (d−1) add), add b1[i] (1 add), ReLU (1 compare
— the compare includes the select). Layer-2 row j: same shape over the
n1 masked values (n1 mult + (n1−1) add + 1 add + 1 compare). Output:
n2 mult + (n2−1) add + 1 add. Every scalar mult, add, and compare
counts as 1 op; each is counted, none elided (dense model, including
multiplication by 0).

**Op formula (d = 2, n1 = 2):**
`ops_NET = n1·(2d+1) + n2·(2n1+1) + 2·n2 = 5·n1 + 7·n2`.

**Bytes:** `bytes_NET = 16·#p + 16` — each rational as two signed 64-bit
integers (numerator, denominator), plus a 16-byte shape header
(4 × int32).

### §2.2 REGION — the function-level canonical form

The maximal-affine-region representation of f itself:
- **Pieces**: the connected components of live cells glued by equal
  f-term (exp-014's gluing criterion, on the certified big box; the
  certificate guarantees the box contains the full wall structure).
  Each piece carries its affine **term** (a, b): f = a·x + b on the
  piece. No cross-piece term dedup (registered).
- **Walls**: the set of affine lines containing at least one shared
  dim-1 face between two adjacent cells with *different* f-terms.
  Mechanically: same-parent cell pairs differing in exactly one form
  bit (wall = that form's zero-set), or adjacent-parent cell pairs
  differing in exactly one u-bit (wall = that u-form's zero-set),
  confirmed by dim2d(consA+consB) ∈ {1,2}, with term(A) ≠ term(B).
  Lines are *orientation-canonicalized* before dedup — (a,b) and
  (−a,−b) are the same geometric line; canonical form flips to a
  first-nonzero-positive leading coefficient — so one geometric line
  is one wall (without this, two opposite-normal copies of one line
  would create degenerate flat patterns). This set is *minimal*:
  every wall line is required (drop it and two pieces merge in some
  region) and no other line is required (any convex wall-pattern
  region meets exactly one piece — the wall-face argument of the
  registration analysis).
- **Routing table**: dense, 2^W entries (W = #walls); entry = piece id
  (1 byte; P ≤ 255 in this universe). Pattern convention at a query x:
  sign(a·x + b) ≥ 0 ⟹ bit 1 (tie toward +). Unassigned patterns
  (empty regions, e.g. parallel-line gaps) never occur at any x and
  are omitted.

**Evaluation protocol** (worst case): evaluate all W wall lines
(each: d mult + (d−1) add + 1 add + 1 compare = 2d+1 = 5 ops), form the
pattern, one table index (1 op), evaluate the piece's term
(d mult + (d−1) add + 1 add = 2d = 4 ops).

**Op formula:** `ops_REGION = 5·W + 5`.

**Bytes:** `bytes_REGION = 16·(d+1)·(P + W) + 2^W + 8` — terms and wall
lines at 16 bytes per rational, the dense routing table, and an 8-byte
header (P, W as int32).

The REGION rep is a **self-sufficient retained model**: given the rep,
the net can be discarded; f(x) is computed exactly for all x ∈ R²
(pattern regions are global; the grid gates of §6 check this).

### §2.3 CELLS — the computation-level live-structure form

The two-level structure mirroring the computation (the QDADD-shaped
object): level 1 = the n1 u-forms (a, b) each with its ReLU sign;
level 2 = per parent s, the k_s distinct nonzero *live* masked forms
(exp-014 convention: zero forms excluded, constant-nonzero forms kept)
with per-cell sign patterns and the cell's f-term.

**Evaluation protocol** (worst case, deepest parent k = k_max):
n1 u-evals (5 ops each), 1 parent index, k_max form evals (5 ops
each), 1 cell index, term eval (4 ops).

**Op formula:** `ops_CELLS = 5·n1 + 5·k_max + 6`.

**Bytes:**
`bytes_CELLS = 16·(d+1)·(n1 + Σ_s k_s + Σ_s C_s) + 2^n1 + Σ_s 2^{k_s} + 8`
— u-forms, per-parent forms, per-cell terms (all 16 B/rational), the
parent routing table (2^n1 entries, 1 byte), per-parent dense cell
tables (Σ 2^k_s), 8-byte header. C_s = live cells at parent s.

### §2.4 Conversion accounting

Building either exact rep from the net is one-time. Registered
reporting units: (a) the count of dim2d calls (the dominant exact
geometric primitive, counted across the whole per-net analysis:
certified box, per-parent cells, adjacency checks, pattern
assignment); (b) wall-clock seconds (context only, Apple M1, exact
arithmetic). No efficiency claim is made about conversion.

## §3 Universe

- Family: all 408 (w, δ, ν) from exp-013's grid (WS × DS × NUS),
  `net_wnu`: [2,2,3,1], u₁ = w·x₁+δ, u₂ = x₂; rows z₁ = σ(u₁)−νσ(u₂),
  z₂ = σ(u₁)−νσ(u₂) (the dupe), z₃ = σ(u₂); outw = (1,−1,1).
  **f = σ(z₃) = σ(x₂) for every member** (the dupe rows cancel
  exactly: coefficient sum 1 + (−1) = 0).
- The six (exp-016): D1, D1p, D2, D3, D4, D5 — definitions verbatim
  from `run_exp016.py`. Consequence used in §4: D1, D2, D3 have the
  *identical* function f = σ(σ(x₁+1)+σ(x₂+1)) (their differences are
  in dead rows: D2's z₁-bias +2, D3's extra dead row z₂ = 2σ(u₁)−σ(u₂);
  outw = (0,·,1) in all three).

## §4 Registered hand tables (frozen)

### §4.1 Family REGION (uniform across all 408)

f = σ(x₂). Pieces: P₀ = {x₂ < 0}, term (0,0,0); P₁ = {x₂ > 0}, term
(0,1,0). Walls: W = {(0,1,0)} (the line x₂ = 0, arising as the u₂-bit
wall between term-0 cells (parents (0,0),(1,0)) and term-x₂ cells
(parents (0,1),(1,1))). Routing table: 2 entries: (−)→P₀, (+)→P₁.
P = 2, W = 1, 2^W = 2.

**The REGION object is identical for all 408 nets** (the
parameterization varies in rows f never reads). This collapse is the
registered canonicalization claim P-C.

### §4.2 The six — REGION objects

Derived by hand from the definitions (all big-box/global):

| net | f | pieces (terms) | walls | table |
|-----|---|----------------|-------|-------|
| D1 | σ(σ(x₁+1)+σ(x₂+1)) | 4: (0,0,0), (1,0,1), (0,1,1), (1,1,2) | 2: (1,0,1), (0,1,1) | 4 entries |
| D2 | same as D1 | same | same | same |
| D3 | same as D1 | same | same | same |
| D1p | σ(σ(x₁)+σ(x₂)) | 4: (0,0,0), (1,0,0), (0,1,0), (1,1,0) | 2: (1,0,0), (0,1,0) | 4 |
| D4 | σ(σ(x₁+3)+σ(x₂+1)) | 4: (0,0,0), (1,0,3), (0,1,1), (1,1,4) | 2: (1,0,3), (0,1,1) | 4 |
| D5 | 1 (constant) | 1: (0,0,1) | 0 | 1 (empty pattern) |

Derivation notes (registered, so the probe can adjudicate): for
f = σ(σ(x₁+c)+σ(x₂+e)) the four pieces are the (u₁,u₂) quadrants —
{u₁≤0,u₂≤0}: 0; {u₁>0,u₂≤0}: u₁; {u₁≤0,u₂>0}: u₂; {u₁>0,u₂>0}:
u₁+u₂ (positive forced, no further split) — and the kink line
{σ(u₁)+σ(u₂)=0} never touches the mixed quadrants (there z₂ > 0 is
forced), so the walls are exactly the two u-lines. D5: z₂ ≡ 1 (a
constant-nonzero form), f = σ(1) = 1.

### §4.3 CELLS spot tables

Live rows only (dead rows excluded). Family: live rows z₁, z₂, z₃
(outw (1,−1,1) — all live). Per parent (s₁,s₂): k = 0 at (0,0);
k = 1 at (1,0) (form u₁ = (w,0,δ); z₂ dedups onto z₁; z₃ masked to 0);
at (0,1): forms −ν·x₂ = (0,−ν,0) and x₂ = (0,1,0): k = 2 (ν ∉ {0,−1}),
k = 1 (ν = 0: zero form; ν = −1: dedup onto z₃'s form); at (1,1):
forms (w,−ν,δ) and (0,1,0): k = 2 always. Cells: C = 1,1,1 at
(0,0),(1,0),(0,1) (z₁ sign forced at (0,1): sign(−ν)·sign(x₂));
at (1,1): **C = 2 ⟺ ν > 0** (z₁ = u₁ − νu₂ is sign-forced positive
for ν ≤ 0 — E-018-a), i.e. Σk = 5 (ν ∉ {0,−1}) or 4 (ν ∈ {0,−1});
ΣC = 5 (ν > 0) or 4 (ν ≤ 0); k_max = 2.

- Family, ν > 0: Σk = 5, ΣC = 5 → bytes = 16·3·12 + 4 + (1+2+4+4) + 8 = 599.
- Family, ν < 0, ν ≠ −1: Σk = 5, ΣC = 4 → bytes = 16·3·11 + 4 + (1+2+4+4) + 8 = 551.
- Family, ν ∈ {0,−1}: Σk = 4, ΣC = 4 → bytes = 16·3·10 + 4 + (1+2+2+4) + 8 = 501.
- Family ops: 5·2 + 5·2 + 6 = 26 (k_max = 2 always).
- D1/D1p/D2/D4 (live row (1,1), bias 0): k = 0,1,1,1 per parent
  (Σk = 3), C = 1 each (ΣC = 4), k_max = 1 → bytes = 16·3·9 + 4 + (1+2+2+2) + 8 = 451; ops = 21.
- D3 (live row z₃ = (1,1) row, bias 0): same as D1: 451 B, 21 ops.
- D5 (live row (0,0)+1: constant-nonzero form everywhere): k = 1 per
  parent (Σk = 4), C = 1 per parent (ΣC = 4), k_max = 1 → bytes =
  16·3·10 + 4 + 8 + 8 = 500; ops = 21.

### §4.4 Predicted ops/bytes summary

ops_NET = 5·n1 + 7·n2 (family n2=3: 31; six n2=2: 24; D3 n2=3: 31).
bytes_NET = 16·#p + 16 (family/D3: #p = 19 → 320; other six: #p = 15 → 256).

| cohort | ops NET | ops REGION | ops CELLS | bytes NET | bytes REGION | bytes CELLS |
|---|---|---|---|---|---|---|
| family (408), ν > 0 | 31 | 10 | 26 | 320 | 154 | 599 |
| family, ν < 0, ν ≠ −1 | 31 | 10 | 26 | 320 | 154 | 551 |
| family, ν ∈ {0,−1} | 31 | 10 | 26 | 320 | 154 | 501 |
| D1, D1p, D2, D4 | 24 | 15 | 21 | 256 | 300 | 451 |
| D3 | 31 | 15 | 21 | 320 | 300 | 451 |
| D5 | 24 | 5 | 21 | 256 | 57 | 500 |

REGION bytes: family = 16·3·3 + 2 + 8 = 154; D1-class = 16·3·6 + 4 + 8 = 300; D5 = 16·3·1 + 1 + 8 = 57.

## §5 Predictions (registered before any run)

- **P-A (evaluation win).** ops_REGION < ops_NET for **414/414** nets:
  family 10 < 31 (3.1×), D1/D1p/D2/D4 15 < 24 (1.6×), D3 15 < 31
  (2.1×), D5 5 < 24 (4.8×).
- **P-B (storage, mixed — registered honestly).** bytes_REGION <
  bytes_NET for **410/414**: all 408 family (154 < 320, 2.08×), D3
  (300 < 320, 1.07×), D5 (57 < 256, 4.49×). **Loss** for D1, D1p, D2,
  D4 (300 > 256, 1.17×). The family win is the dupe collapse (the
  parameterization hides that all 408 compute the same function);
  D3's win is dead-row padding; D5's win is the constant function.
- **P-C (canonicalization).** The REGION object is *identical*
  (terms, walls, table — byte-identical serialization) for: D1 ≡ D2 ≡
  D3 (three different parameterizations, one function), and for all
  408 family nets (one function object for a 408-point parameter
  family).
- **P-D (computation-level vs function-level vs circuit).**
  (i) CELLS ≥ REGION on both metrics, 414/414 (ops 26 ≥ 10, 21 ≥ 15,
  21 ≥ 5; bytes 599/551/501 ≥ 154, 451 ≥ 300, 500 ≥ 57).
  (ii) CELLS still beats the circuit on evaluation: ops_CELLS <
  ops_NET for 414/414 (26 < 31; 21 < 24).
  (iii) CELLS loses storage to the circuit for 414/414
  (599/551/501 > 320; 451 > 256; 500 > 256).
- **P-E (correctness gates, all must hold).**
  (i) Piece count per net == the machinery's big-box f-component
  count (family 2 everywhere; six 4,4,4,4,4,1).
  (ii) Wall sets == §4.2 exactly (family {(0,1,0)}; D1/D2/D3
  {(1,0,1),(0,1,1)}; D1p {(1,0,0),(0,1,0)}; D4 {(1,0,3),(0,1,1)}; D5 {}).
  (iii) Grid equality: for every net, for every grid point of
  [−4,4]² step 1/2 (17×17 = 289 points, exact rationals), the REGION
  rep's routed evaluation equals the net's f(x) exactly; additionally
  for the six, the coarse certified-box grid [−M,M]² step 1.
  (iv) All ops/byte formulas evaluate to the §4.4 table.
  (v) Every pattern realized at any grid point is assigned (routing
  table surjective on realized patterns); no unassigned pattern is
  hit.
- **P-F (conversion, expectation not claim).** Per-net conversion:
  dim2d calls O(10²–10³), wall-time O(0.05–0.5 s) on this machine.
  Conversion dwarfs a single evaluation's savings; it is one-time and
  the retained model replaces the net entirely.

## §6 Run protocol

1. Build each net (exp-013's `net_wnu`, exp-016's NETS) via the frozen
   sources; recompute the certified big box (tropics, E17-fixed).
2. Per net: per-parent live cells (tropics' `masked_forms_direct` +
   `subset_cells`, live rows), cross-parent and within-parent
   adjacency (dim2d ∈ {1,2}), union-find gluing by equal f-term →
   pieces; walls from different-term adjacent pairs (dedup by line);
   dense pattern assignment (2^W patterns × cells, dim2d == 2).
3. Cross-assert piece count == tropical_box big-box f_B.
4. Compute ops/bytes per §2 formulas; grid gates per P-E(iii).
5. Record per net: counts, object (terms/walls/table, deduplicated by
   hash in storage), ops/bytes for all three reps, conversion
   dim2d-call count and seconds. Aggregate: P-A..P-F verdicts.
6. Output: results/results.json (compact, deduped objects), stdout
   table, run-output.txt.

## §7 Probe (pre-run adjudication)

Subset: the six + one family representative per class/stratum (CI,
CIo, CIm, CIIa, CIIb ν>0, CIIb ν=0, CIIb ν=1, CIII, CIIIo, CIIIp,
CI ν=1, CIIa ν=1, CIII ν=1, CIm ν=−1) — at least 15 family nets.
The probe checks on each: P-E(i)–(v) in full (pieces, walls, terms,
patterns, ops, bytes vs §4.1–§4.4) + grid equality. All FAILs are
recorded and fixed by erratum (§0) before any registered run; the
probe output is preserved verbatim.

## §8 Probe output

Three probe executions (all pre-run, all preserved):

- **run-1** (probe-output-run1.txt): crash + 4 pattern-table FAILs
  on D1. Root causes (E-018-b): reps.py's wall-constraint pairs were
  built (bit-1, bit-0) but indexed by bit value (inversion); the
  probe passed `None` as the net to grid_check. Fixed.
- **run-2** (probe-output-run2.txt): the six ALL PASS (incl. both
  grids and the P-C identity D1≡D2≡D3); family: 14 FAILs, all
  `bytes_cells` on ν ≤ 0 nets. Root cause (E-018-a): registration
  error in §4.3 (C(1,1) = 2 claimed universally; true iff ν > 0).
  §4.3/§4.4/§5-P-D corrected; REGION tables unaffected.
- **run-3** (probe-output.txt): **ALL_PASS. 447 checks, 0 fails.**
  The six (full checks: pieces, terms, walls, pattern maps, ops,
  bytes for all three reps, grid [−4,4]² step 1/2 + [−M,M]² step 1)
  + 27 family representatives covering every (class, ν-stratum)
  combination (16 combos: CI/CIm/CIo/CIIa/CIIb/CIII/CIIIo/CIIIp ×
  ν ∈ {<0, 0, 1, >0} as available) + the P-C uniformity checks
  (family: one object; D1≡D2≡D3; D1 ≢ D1p).

The registration is frozen with the E-018-a-corrected tables.

## §9 Run results

Three executions (all preserved):

- **run-1** (run-output-run1.txt): 6,223 checks, **1 FAIL** — the
  P-F magnitude check itself used a hard bound of 100 dim2d calls
  against the registered "O(10²–10³)" claim; the true median is 99
  (min 68, max 116), which satisfies the registered claim. A check
  bug, not a data issue; fixed to test the registered magnitude.
- **run-2** (stdout overwritten by run-3's tee before preservation —
  recorded here honestly): all 6,223 checks PASSED, then the script
  crashed writing results.json (Fraction not JSON-serializable; the
  `M` fields). Fixed by serializing `M` as a string.
- **run-3** (run-output.txt): **ALL_TABLE_CHECKS_PASS. 6,223
  checks, 0 fails. Total wall-time 20.3 s.**
  results/results.json = 108 KiB.

**Verdicts (all registered predictions confirmed at universe scale):**

| prediction | verdict |
|---|---|
| P-A evaluation win | **414/414**: ops_REGION < ops_NET (family 10 < 31, 3.1×; D1-class 15 < 24, 1.6×; D3 15 < 31, 2.1×; D5 5 < 24, 4.8×) |
| P-B storage (mixed) | **410/414 wins**: 408/408 family (154 < 320, 2.08×), D5 (57 < 256, 4.49×), D3 (300 < 320, 1.07×); losses exactly the registered D1/D1p/D2/D4 (300 > 256, 1.17×) |
| P-C canonicalization | family = **1 object** for 408 nets; D1 ≡ D2 ≡ D3 (identical objects); **414 nets → 5 distinct objects** |
| P-D three-way order | (i) CELLS ≥ REGION both metrics 414/414; (ii) ops_CELLS < ops_NET 414/414 (26 < 31, 21 < 24); (iii) bytes_CELLS > bytes_NET 414/414 (599/551/501 > 320; 451 > 256; 500 > 256) |
| P-E correctness | all gates: pieces/terms/walls/pattern tables/ops/bytes == §4 per net; grid [−4,4]² step 1/2 exact equality on all 414; [−M,M]² step 1 on the six; f_B cross-asserts inside build() all held |
| P-F conversion | family: dim2d calls min 68 / median 99 / max 116 per net; wall-time 16.9 s total (median 45 ms, max 76 ms per net) — one-time, honest, no claim |

Certified boxes: M ∈ [2, 23] across the universe (six: D1 5, D1p 2,
D2 5, D3 5, D4 9, D5 4); all machinery re-used is the E17-fixed
tropics core, byte-identical re-verification of exp-017 not required
(no tropics edits were made in this experiment).

---

**[Dated note 2026-11-19 (a LATENT BUG found by exp-024's G-1 gate;
the frozen record above is NOT edited):]** reps.build's piece terms
are the cells' masked-form sums WITHOUT the output bias b3, and
reps.route_eval returns that term directly — so the REGION rep as
built evaluates f − b3. This was invisible here because ALL 414
exp-018 nets have b3 = 0 (the six verified directly; the 240
family nets by net_wnu construction). The bug is evaluation-
constant-only: the b3 shift is constant across cells, so term
EQUALITY (the gluing criterion), the walls, W, P, the piece count,
the routing table, and every ops/bytes number in the frozen record
are unaffected. The correction lives as a DATED LAYER in
exp-024's census.py (fix_output_bias), applied after build; the
grid_check equivalence face then passes with the bias included
(G-1: 28/28). Machine-verified 2026-11-19: the [2,4,2,1] shape
smoke with b3 = −1 failed grid_check 4096/4096 with got = want + 1
before the fix; clean after.
