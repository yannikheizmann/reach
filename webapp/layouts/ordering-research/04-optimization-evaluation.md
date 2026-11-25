# Ordering Optimization & Evaluation for the "reach" Radial Tree

**Area report 4 of the ordering-research series: objective functions, exact and heuristic optimization, stability, determinism, and empirical evaluation for cyclic child orderings in a radial tree with typed cross-edges.**

*Prepared for the reach project: 760 nodes, 759 tree edges (families → directions → hypotheses → experiments/claims/literature), 115 typed cross-edges (tested-by, cites, informs, follows, reuses, same-family); 14 cross-edges between top-level families, 12 between directions of a family, 88 deeper. Written 2026-11-24. References marked **[V]** were verified against online sources during this survey; **[U]** means standard/unrecalled-but-not-independently-verified; **[D]** means derived in this report (proof or proof sketch given).*

---

## Table of Contents

1. [Problem statement and notation](#1-problem-statement-and-notation)
2. [Objective functions](#2-objective-functions)
3. [Exact optimization for small sibling sets](#3-exact-optimization-for-small-sibling-sets)
4. [Local search: moves, iterated local search, simulated annealing](#4-local-search)
5. [The flip / orientation pass (crossing refinement)](#5-the-flip--orientation-pass)
6. [Multi-level and coarse-to-fine schemes; sparsity](#6-multi-level-and-coarse-to-fine-schemes)
7. [Layout stability and the mental map](#7-layout-stability-and-the-mental-map)
8. [Determinism and tie-breaking](#8-determinism-and-tie-breaking)
9. [Quality metrics and empirical evaluation protocol](#9-quality-metrics-and-evaluation)
10. [Recommended pipeline for reach](#10-recommended-pipeline-for-reach)
11. [Open questions and risks](#11-open-questions-and-risks)
12. [References](#12-references)

---

## 1. Problem statement and notation

### 1.1 Data model

- Tree `T = (V, E_t)`, rooted at `r`; `|V| = 760`. Every node has a level: root → families → directions → hypotheses → leaves (experiments / claims / literature).
- For an internal node `v`, `ch(v)` is its ordered-in-the-future child set, `k_v = |ch(v)|` (ranges from 2 to ≈ 40).
- `subtree(v)` = set of nodes below `v` (including `v`); `L(v)` = its leaf count (fixed data, independent of any ordering).
- Cross edges `E_x` (115), each `e = (a, b)` with a type `t(e)` and a scalar weight `w_e = w_{t(e)}`.
- `LCA(a,b)` = lowest common ancestor in `T`.

### 1.2 Decision variables

- For every internal node `v`, a **cyclic order** `σ_v` of `ch(v)`. At the root this is a cyclic order of the families; at every deeper node the children occupy a **sector** (contiguous angular interval) of the parent's sector, so the natural reading is a linear order anchored at the clockwise-start of the sector (the *sector-start convention*). We treat `σ_v` as a linear order `π_v : {1..k_v} → ch(v)` under this convention; the root additionally quotients by rotation.
- The **leaf cyclic order** `Λ(σ)` is the composition of all `σ_v` plus sector-start conventions. It is *tree-consistent*: every subtree occupies a contiguous arc. Conversely every tree-consistent cyclic leaf order arises this way.
- Because the objectives below are invariant under reversing any `σ_v`, the quadratic optimization stage leaves each node's order ambiguous up to reversal. That residual binary choice per node — equivalently, whether a subtree's block is read clockwise or counter-clockwise — is the **flip variable** `f_v ∈ {0,1}`, resolved by a dedicated crossing pass (Section 5). "Subtree reversal" as a local-search move = toggling `f_v` for the subtree's root (or equivalently replacing `σ_v` by its reverse).

**Decision-space size:** `∏_v k_v!/2 ≫ 10^1000` for this tree. Brute force over leaf orders is hopeless; the saving grace is the separability theorem of Section 2.3.

### 1.3 Geometry (for evaluation; the optimizer mostly avoids depending on it)

- Each leaf's angular position is derived from `Λ`: leaf angular width is (up to a per-leaf label allowance) uniform, so a sector's angular width is `s(x) = α · L(x)` for child `x` (normalize `Σ s = 2π`); a node's angle = center of its sector.
- Cross edges are drawn as straight chords (or annulus arcs); tree edges as radial curves inside their sectors. Tree edges of a properly nested radial layout never cross each other; all crossings involve cross-edges.

### 1.4 What "good" means

1. **Proximity:** endpoints of strongly related nodes should be angularly close (short chords).
2. **Few crossings:** cross-edge chords should cross each other and tree edges rarely; the arc of a chord should pass through few foreign sectors.
3. **Calmness:** smooth size gradients within sibling groups rather than salt-and-pepper arrangements; no jittery micro-orderings where there is no signal.
4. **Stability:** folding/unfolding and data updates should move nothing that doesn't have to move (the *mental map*, Misue et al. 1995 **[V]**).

---

## 2. Objective functions

### 2.1 Typed weights

Every cross edge carries `w_e = w_{t(e)}`. Suggested defaults (to be tuned by ablation, Section 9.5):

| type | default `w` | rationale |
|---|---|---|
| tested-by | 1.0 | strongest claim of proximity (experiment ↔ hypothesis) |
| follows | 1.0 | deliberate successor relation |
| reuses | 0.9 | methodological continuity |
| informs | 0.6 | weaker directional influence |
| cites | 0.5 | bibliographic, often many, weaker visual claim |
| same-family | 0.4 | reinforces tree grouping; mostly redundant with sector contiguity |

Scale all weights ×100 and use **integers** throughout the optimizer (determinism, Section 8).

### 2.2 Aggregated sibling weights

For each internal node `v` and children `i, j ∈ ch(v)`:

```
W^v[i][j] = Σ { w_e : e = (a,b) ∈ E_x, LCA(a,b) = v,
               a ∈ subtree(i), b ∈ subtree(j) }          (i < j by child id)
```

Computation: walk each of the 115 cross edges, find its LCA `ℓ`, add `w_e` into `W^ℓ[child(ℓ,a)][child(ℓ,b)]`. Cost `O(|E_x| · depth)` ≈ 500 operations. **Every edge contributes at exactly one node** — the level where its endpoints diverge. The 88 deep edges land on hypothesis/experiment-level nodes, the 12 direction-straddling edges on direction nodes, the 14 inter-family edges on the root. Sparsity at the top of the tree is therefore genuine signal sparsity, not an aggregation failure (see §6.3).

### 2.3 The primary objective: weighted sectoral distance — and the separability theorem

Define, for node `v` and children `i, j` at positions `p = π_v^{-1}(i)`, `q = π_v^{-1}(j)`:

- **boundary-count distance** (root: cyclic): `d_v(i,j) = min(|p−q|, k_v−|p−q|)`; elsewhere (sector): `d_v(i,j) = |p−q|` — the number of sibling boundaries separating the sectors, i.e. the number of sibling sectors a chord between the two sectors must traverse at this level.
- **angular (end-to-end) distance**: `D_v(i,j) = Σ_{c=min(p,q)}^{max(p,q)−1} s(π_v(c+1))` — the angular measure of the sectors between them (end-to-end; the cut-decomposable variant, see §3.2).

**Objective:**

```
C(σ) = Σ_e w_e · d_{LCA(e)}(child(LCA(e),a), child(LCA(e),b))
     = Σ_v Σ_{i<j} W^v[i][j] · d_v(π_v(i), π_v(j))
     = Σ_v C_v(π_v)
```

**Theorem (separability) [D].** *`C(σ) = Σ_v C_v(π_v)` where each `C_v` depends only on `π_v`. Consequently the global minimum of `C` over all tree-consistent orders is the product of per-node minima, and the nodes can be optimized **exactly, independently, and in parallel**.*

*Proof.* For edge `e = (a,b)`, both `a` and `b` lie in the subtree of `v = LCA(a,b)` but in different children `i, j`. The number (resp. angle) of sibling sectors of `v` separating `a` and `b` depends only on the positions of `i` and `j` in `π_v`, since each child sector is contiguous at every coarser level and both endpoints' finer positions are inside those two sectors. At any node above `v` the endpoints share a child sector (contribution 0); at any node below `v`, at most one endpoint is present (contribution 0). Summing `w_e · d_v(i,j)` over edges grouped by `LCA(e) = v` and regrouping pairs yields `Σ_v Σ_{i<j} W^v[i][j] d_v(π_v(i), π_v(j))`. ∎

This is the single most important structural fact for the reach problem: **the natural hierarchical proximity objective is exactly separable**, so "optimize every sibling set" is not a heuristic decomposition — it is global optimization of `C`. Caveats (what `C` does *not* capture): (i) fine angular distance inside the two endpoint sectors ("boundary-hugging" unary terms, §6.4); (ii) all crossing structure (Sections 2.4, 5); (iii) adjacency aesthetics (§2.6). These are handled by refinement passes that are *conditioned* on the separable stage, which is why the coarse-to-fine story (Section 6) is clean here.

Two distance variants:
- **Boundary-count** (`d_v = |p−q|`): interpretable ("how many sibling boundaries does this chord cross"), robust to unequal branch sizes at the counting level, and uniform-weights make the DP cheapest. Use for reporting.
- **Angular end-to-end** (`g`-weighted cuts): accounts for very unequal branch sizes (crossing one huge sibling costs more than crossing a tiny one) and is *still* exactly solvable per node by the DP of §3.2. **Recommend this as the primary objective**; sector widths `s(x) ∝ L(x)` are fixed data.

If any top-level sector exceeds π (one family with more than half the mass), the "shorter arc through the parent sector" reading breaks at that node; then either use the cyclic distance there too, or (better) split/zoom that family — a layout policy decision, not an optimization one. Flag it in CI.

### 2.4 Crossing objectives

For chords drawn straight inside the circle of leaf angles, two chords cross iff their four endpoints alternate around the circle. Two exact facts [D]:

**Lemma 1 (alternation criterion).** If sectors `S_1…S_m` are contiguous and nested (radial tree sectors), and four points `x,y,p,q` lie in sectors `S_x, S_y, S_p, S_q` that are pairwise **distinct at their join node** `u` (the lowest node containing all four), then chords `(x,p)` and `(y,q)` cross iff `S_x, S_y, S_p, S_q` alternate under `σ_u`. Hence crossings between edge pairs whose four endpoints occupy four distinct child sectors at their join node are determined by `σ_u` alone: define

```
A_v(σ_v) = # { edge pairs (e,f): all four endpoints in four distinct
               children of v, alternating under σ_v }
```

and the sum `Σ_v A_v` is a per-node-separable *proxy* for the total crossing count.

*Proof sketch.* Contiguity of each child sector means the cyclic order of the four leaves is the order of the four sectors at `u`, refined arbitrarily inside them; alternating sectors ⇒ alternating endpoints ⇒ crossing (Jordan curve argument), non-alternating ⇒ never alternating endpoints. ∎

**Lemma 2 (incompleteness).** Pairs whose endpoints share a sector at their join node (e.g. both edges leave the same family from two nearby hypotheses) are *not* captured by any `A_v`; their crossings depend on orders inside the shared sector, coupling levels. They are handled exactly by the flip pass and the final evaluation (Section 5), and they dominate when many edges emanate from one subtree — exactly the reach situation (88/115 edges are deep).

So: use `A_v` as a cheap separable crossing term (optional, additive with weight `μ ≈ 0.5` boundary-crossing units), and treat the **true** crossing count — computed on actual coordinates — as the objective of the flip pass and as a reported metric. Also count separately:

- `X_cc` = crossings among cross-edge chords,
- `X_ct` = crossings of cross-edge chords with tree edges (a chord passes through foreign sectors; each such crossing is a tree edge cut through).

Both computable exactly by orientation tests in `O(|E_x|²)` resp. `O(|E_x||E_t|)` (≈ 13K and 87K tests for reach — trivial), or by sweep line at `O((m+X) log m)`.

**Complexity note (hardness).** Minimizing circular crossings is NP-complete (Masuda, Kashiwabara, Nakajima & Fujisawa, ISCAS 1987 **[V]**); even minimizing one-page/linear crossings with a *fixed* vertex order is NP-hard (Masuda et al., IEEE Trans. Computers 1990 **[V]**), but that fixed-order problem reduces to MAX-CUT and is tractable in practice (Buchheim & Zheng, COCOON 2006 **[V]**) — relevant if you ever route chords on two annulus layers (inside/outside), cf. Gansner & Koren's exterior routing **[V]**. The weighted-cyclic-distance problem per node is the *Minimum Circular Arrangement* problem: NP-hard even to approximate within `o(log n)` in general (Liberatore, J. Algorithms 2004, O(log n)-approx **[V]**; Ganapathy & Lodha, STACS 2004 **[V]**), and is a Quadratic Assignment Problem with circulant/interval distance matrix (Koopmans & Beckmann 1957 **[V]**; Burkard et al. 1998 **[V]**; exact QAP beyond n≈20–30 is generally intractable, Loiola et al. 2007 **[V]**). Our instances are tiny (k ≤ 40) and ultra-sparse (115 nonzero pairs distributed over the whole tree), which changes the practical picture entirely.

### 2.5 Edge stretch (angular length)

`Δ(e)` = angular distance between the endpoints' rendered positions; `Stretch(e) = Δ(e) / Δ_min(e)` with `Δ_min(e) = (s(i)+s(j))/2` = center-to-center distance if the two sectors were adjacent at their LCA (i.e., the best achievable) [D, proposed]. Report the distribution (median, p90, max) per edge type. `Σ w_e Δ(e)` is the natural "ink" objective (shorter edges = less clutter; Gansner & Koren 2006 optimize exactly this in circular layouts **[V]**) but it is **not** separable (depends on within-sector positions), so use it in the refinement passes and for evaluation, not as the per-node DP objective.

### 2.6 Adjacency-similarity sums

Maximizing `Σ_{consecutive pairs} sim(i,j)` over sibling orders (sim = −W or a content-similarity) is a max-weight Hamiltonian path — the ordering problem solved by *optimal leaf ordering* for binary hierarchies (Bar-Joseph, Gifford & Jaakkola, Bioinformatics 2001, DP in O(n⁴) time / O(n²) space **[V]**). Adjacency sums only constrain consecutive pairs and ignore stretch; they are a good **secondary, lexicographic tie-break objective** at nodes where the primary `W^v` is sparse (put same-type siblings next to each other; then size-descending so fans look calm). Bar-Joseph et al.'s flipping formulation is also the cleanest precedent for treating subtree reversal as a first-class optimization variable.

### 2.7 Recommended composite objective (lexicographic, all integer)

1. `C = Σ_v C_v(π_v)` with angular end-to-end distance (primary);
2. optional `+ μ Σ_v A_v(π_v)` crossing-proxy term (μ = 25 on the ×100 scale) at nodes with enough edges to make it meaningful;
3. secondary tie-break: same-type adjacency sum, then monotone size gradient, then lexicographic by child ID (deterministic canonical form);
4. tertiary (only on re-solves): `+ λ·K(π, π_prev)` anchor term (§7.3), λ ≈ 1–5% of C's scale.

---

## 3. Exact optimization for small sibling sets

### 3.1 Which nodes are exact?

| situation | method | exact for |
|---|---|---|
| root (cyclic order of families, k small) | brute force over `(k−1)!/2` circular orders, or ILS if k > 11 | k ≤ 11 in ms; k=12–13 in seconds |
| internal sector nodes, k ≤ ~20 | **subset DP** below | guaranteed optimum of `C_v` |
| k > 20 (up to 40) | signal-contraction + ILS (Section 4) | heuristic, but the effective signal dimension is small |

### 3.2 The subset DP for sectoral (linear) arrangement [D]

This is the workhorse: it solves `min_{π} Σ_{i<j} W[i][j] · Σ_{c=min}^{max−1} g(π(c+1))` — i.e., boundary-count distance (`g ≡ 1`) or angular end-to-end distance (`g(x) = s(x)`) — exactly.

**Cut decomposition.** For a linear order `π` with prefix sets `S_c = {π(1..c)}`, a pair `(i,j)` with positions `p < q` is separated by every cut `c ∈ [p, q−1]`, hence

```
Σ_{i<j} W[i][j]·dist(i,j) = Σ_{c=1}^{k−1} g(π(c+1)) · w(δ(S_c)),
w(δ(S)) = Σ_{i∈S, j∉S} W[i][j].
```

(For `g ≡ 1` this is the classical identity that linear-arrangement cost equals the sum of cut weights of the nested prefix chain; the gap-weighted version with the weight attached to the element *following* the cut gives exactly the end-to-end angular distance, because the arc between positions `p` and `q` traverses precisely the sectors `p+1 … q`.)

**DP.** Over subsets `S ⊆ ch(v)`:

```
f(∅) = 0
f(S ∪ {x}) = min over reachable states of  f(S) + g(x) · w(δ(S))        x ∉ S
answer = f(V)   (the cut at c=k has w(δ(V)) = 0, so including it is harmless)
```

Each prefix chain corresponds bijectively to an order, and appending `x` to the chain adds exactly the cost of the new cut `c = |S|` crossed by the pairs in `δ(S)` (pairs `(s,x)` included). Backtracking gives `π_v`.

**Incremental cut weights:** `w(δ(S∪{x})) = w(δ(S)) + rowSum(x) − 2·W(x,S)`, with `W(x,S)` computed in `O(|S|)` per transition.

**Complexity:** `O(2^k · k²)` time, `O(2^k)` space, k ≤ 20 ⇒ ≤ 4×10⁸ elementary steps worst case; with the sparsity of `W` (few nonzeros) the inner row sums are near-free, and memoized `w(δ)` over subsets makes it comfortable. Practically: k ≤ 18 is instant (<50 ms), k = 20–22 is seconds; beyond that switch to ILS. `f(∅)` bookkeeping trivially supports lexicographic tie-breaking (prefer smaller child-ID predecessors).

*Sanity check (hand-verified)*: k=3, W: ab=1, ac=1, bc=10. Orders: (a,b,c): cuts δ({a})=2, δ({a,b})=11 → 13 ✓ equals `1·|ab|+2·|ac|+1·|bc| = 1+2+10`. (a,c,b): δ({a})=2, δ({a,c})=11 → 13. (b,a,c): δ({b})=11, δ({a,b})=2 → 13. (b,c,a): δ({b})=11, δ({b,c})=1 → 12. (c,a,b): δ({c})=11, δ({a,c})=2 → 13. (c,b,a): δ({c})=11, δ({b,c})=1 → 12. Optimum 12 with b,c adjacent ✓ (a should sit at an end, far from the 10-weight pair).

**Why no subset DP for the true cyclic distance** `min(|p−q|, k−|p−q|)` [D]: a pair's cyclic distance is the number of cuts on its *shorter* arc, and "which arc is shorter" is a per-pair global property (depends on the pair's separation), so the cost does not decompose as `Σ_c f(S_c)` and the DP state loses the pairwise bookkeeping. Options at the root: (a) brute force (families are few); (b) note the cyclic order is the *only* circular object and solve it with ILS; (c) feed the per-node instance (k ≤ ~15) to a sparse QAP branch-and-bound (Burkard et al. 1998 **[V]**). If you must DP an approximate cyclic objective, cut the circle at the heaviest-weight child and solve linear DPs for each of the k cut choices (O(k·2^k·k²)) — an upper-bound heuristic, since `cyclic ≤ linear` cost for any fixed cut.

### 3.3 Branch and bound (optional)

For the root's cyclic problem and for `k ∈ (20, 40]` if you ever want certificates: depth-first placement with a Gilmore–Lawler-style bound — for each child `x`, match its sorted outgoing weights to the sorted list of feasible cyclic distances (1,1,2,2,…,⌊k/2⌋) for a per-child bound; halve the sum of child bounds (pairs counted twice). With ≤ 14 nonzero-weight pairs at the root this prunes to near-nothing. Not required for the recommended pipeline; listed because it's the honest exact tool when ILS quality is questioned. Precedent: QAP B&B and bounds literature (Burkard et al. 1998 **[V]**; Loiola et al. 2007 **[V]**).

---

## 4. Local search

### 4.1 Move set for a sibling order `π` (k items)

| move | definition | Δ-cost evaluation | notes |
|---|---|---|---|
| adjacent transposition | swap `π(p), π(p+1)` | `O(k)` (only pairs involving the two moved items change; use prefix sums of W rows) | cheapest escape moves; defines adjacent-swap local optimality |
| swap (2-opt style) | exchange `π(p), π(q)` | `O(k)` | essential for k large; classic TSP 2-opt ancestry (Lin 1965 **[V]**) |
| Or-opt (segment insertion) | move a block of length `s ∈ {1,2,3}` from position p to q | `O(k)` | Or 1976 PhD thesis **[V]**; excellent cost/effort ratio; handles "this sibling belongs next to that one" |
| block reversal | reverse `π(p..q)` | **0** on symmetric distance objectives (invariance!) | only meaningful in crossing-aware passes; equivalent to flipping descendants |
| rotate (root only) | cyclic shift | 0 at root | canonicalize instead (§8) |

Because `W^v` is sparse, Δ-costs are dominated by the few nonzero pairs touching the moved children — store `W` row-wise as sparse maps and Δ evaluations are `O(nnz)` rather than `O(k)`.

A full best-improvement sweep costs `O(k³)` worst case (`k²` moves × `O(k)` Δ) = 64K ops at k=40 — microseconds. First-improvement sweeps are cheaper and fine here.

### 4.2 Construction heuristics (multi-start seeds)

1. **Greedy cheapest-insertion (TSP-like):** start from the two children with the largest `W[i][j]`; repeatedly insert the child `x` at the position minimizing the added cost `Σ_j W[x][π(j)]·(new distances)`. Deterministic with ID tie-breaks.
2. **Barycenter / median relaxation (Sugiyama-style):** initialize positions arbitrarily, iterate `pos(x) ← weighted median of {pos(j) : W[x][j] > 0}`, re-sort, 10–20 sweeps. This is the spirit of Gansner & Koren's circular edge-length minimization **[V]** and of Sugiyama barycenter crossing reduction (Sugiyama, Tagawa & Toda 1981 **[V]**). Use as an additional seed, not as the solver (it is a local stress scheme, no optimality).
3. **Deterministic fallback order** (also used whole-node when `W^v ≈ 0`): group by child type, then size-descending `L(x)`, then ID (§6.3).
4. **Previous order** (stability warm start on re-solves).

Multi-start: run all seeds, keep the best after descent. This is cheap and makes ILS robust without tuning.

### 4.3 Iterated local search (recommended metaheuristic)

Framework per Lourenço, Martin & Stützle (2003) **[V]**:

```
solveNode(v):
  S* ← argmin over construction seeds s of LocalSearch(s)      # includes prev-order warm start
  for iter in 1..BUDGET(v):                                   # BUDGET = 200·k cost evaluations
    s ← perturb(S*)                                           # random double-bridge analogue:
      pick two random segments of length ⌈k/8⌉, exchange them  # (TSP double-bridge; preserves blocks)
      or: 3 random Or-opt moves of random length
    s ← LocalSearch(s)                                        # first-improvement over all moves
    if cost(s) < cost(S*) − 0 or (tie): S* ← s                # strict improvement; ties by tie-break chain
  return canonical(S*)                                        # §8
```

Properties that matter for us: (i) every returned solution is certified *locally optimal* (all moves non-improving), so the pipeline's output is auditable; (ii) with fixed PRNG seed it is fully deterministic; (iii) no parameters beyond budget; (iv) per-node cost is bounded and tiny (total for the tree: < 0.5 s single-threaded, embarrassingly parallelizable *deterministically* because of separability — nodes don't interact).

### 4.4 Simulated annealing — when and why not

SA pedigree in graph drawing is Davidson & Harel (1996, ACM TOG) **[V]**; mental-map-preserving SA exists (Lee, Lin & Yen 2005/2011 **[V]**). SA's strengths: escapes shallow local optima smoothly, one knob-ish. Weaknesses for reach: schedule tuning per instance (initial temperature from the Δ distribution, cooling α≈0.95/sweep, reheats), no local-optimality certificate at stopping, output depends on the run even with a fixed seed unless carefully engineered, and the TSP literature's hard-won lesson — well-tuned ILS/Lin–Kernighan dominates SA at these sizes (Johnson & McGeoch 1997 **[V]**; Lin–Kernighan 1973 **[V]** as the archetype of variable-depth local search). **Recommendation: deterministic ILS as the production solver. Keep one SA variant in the evaluation harness purely as an independent check** ("is ILS leaving quality on the table?"), with fixed seed, `T_0` set for ~80% initial acceptance, geometric cooling, 2 reheats; report seed-sensitivity of both (Section 9.5). If SA ever beats ILS by more than ~1% on `C`, the ILS budget is too small — raise it, don't switch.

### 4.5 Signal contraction for the 40-sibling nodes [D, heuristic]

At large nodes most `W[i][j]` are zero (115 nonzero pairs tree-wide!). Contract: (1) keep children with any nonzero incident weight ("signal carriers", usually ≤ 10); (2) optimize only their relative order (DP or ILS on the contracted instance); (3) re-insert zero-signal children deterministically in gaps by the fallback order (type, size, ID), optionally with one Or-opt sweep restricted to moves that don't change the relative order of signal carriers. This is near-optimal whenever the omitted children are truly weight-free and turns the 40-sibling worst case into a ≤ 10-item exact problem plus bookkeeping. Report the contraction rate in CI so you notice when it stops being valid.

---

## 5 The flip / orientation pass

After the separable stage, every `σ_v` is fixed **up to reversal** (reversal leaves `C_v` unchanged). The 2^d residual choices (d ≈ number of internal nodes, ~300+ with fanout) determine the fine interleaving of sectors and therefore all the crossing structure that Lemma 2 says is not captured by the separable stage.

**Decision variables:** `f_v ∈ {0,1}` for each internal `v` whose subtree contains at least one cross-edge endpoint (others are pinned to 0 — flipping a subtree with no chord endpoints changes no crossing and only churns the leaf order). For reach: at most 230 relevant flip bits.

**Objective on coordinates:** `Φ = X_cc + X_ct (+ 0.2·Σ w_e Δ(e) optionally)`.

**Evaluation machinery:** maintain leaf angular ranks; `X_cc` for m=115 chords by brute-force orientation tests `O(m²)` ≈ 13K ops (or `O(m log m)` by inversion counting via a Fenwick/BIT after cutting the circle at angle 0 — the same technique Six & Tollis use to count crossings in circular drawings **[V]**); `X_ct` by `O(m·|E_t|)` segment tests ≈ 87K ops, or count chord-vs-radius intersections in `O(m·depth·k)`. Per-candidate flip cost is thus well under a millisecond.

**Algorithm:** deterministic coordinate descent — repeatedly flip the single bit with the best negative Δ, tie-break by node ID, until no improving flip (guaranteed convergence, each flip strictly decreases Φ). Then an ILS wrapper: perturb by flipping 2–4 random bits, re-descend, accept improvements; budget ~1000 descents. This mirrors the "reversal of cluster order + neighbor swap" heuristics that the circular-layout literature found effective for inter-cluster crossings (CiSE spring embedder, Doğrusuz et al., TVCG 2013 **[V]**; Baur & Brandes' crossing-reduction moves for circular layouts, WG 2004 **[V]**).

**Final polish (optional):** constrained 2-opt over the *global* leaf order restricted to swapping adjacent sibling-subtree blocks (preserves sector contiguity), evaluated on true `Φ`. Catches residual inter-level crossings the per-level machinery can't see. Keep it small (adjacent blocks only) so stability isn't damaged.

Note: if you render with hierarchical edge bundling (Holten & van Wijk, InfoVis 2006 **[V]**) the perceived crossings change; run the flip pass on the *unbundled straight-line* rendering (well-defined crossing counts) and treat bundling as pure rendering on top.

---

## 6 Multi-level and coarse-to-fine schemes

### 6.1 The tree *is* the multilevel hierarchy

Walshaw's multilevel force-directed drawing (JGAA 2003 **[V]**) coarsens graphs by matching adjacent vertices and refines level by level — the generic recipe. For reach, no artificial coarsening is needed: the taxonomy supplies the levels, cross edges aggregate bottom-up into `W^v`, and the separability theorem says the levels don't even interact *for the primary objective*. The coarse-to-fine pattern therefore applies only to the *coupled* concerns:

### 6.2 Recommended two-and-a-half-pass scheme

1. **Pass 1 (parallel, exact):** per-node DP/ILS on `C_v` (Section 3). No ordering between nodes is required — independence is a theorem, and this makes parallelism deterministic (§8).
2. **Pass 2 (top-down conditioned refinement for crossings):** fix the root's cyclic order; then, descending, resolve flips level by level: at each level the crossing structure inherited from above is now fixed, and the coordinate descent of Section 5 (run over the whole tree but in a top-down priority order) settles orientations where they matter most (long inter-family chords) first.
3. **Pass 2.5 (optional, iterate once):** fold crossing information back into weights — edges that currently cross get a small temporary weight bump `+β` — re-run Pass 1 warm-started, re-run Pass 2. One iteration is usually plenty; monitor `Φ`.

### 6.3 Handling sparsity and zero-signal nodes

- A node with `W^v = 0` has `C_v ≡ 0`: **every order is optimal**, and a noise-driven optimizer would produce arbitrary, unstable output. Rule: when total weight below threshold ε (e.g. < 1.0 on the ×100 scale), use the deterministic fallback order (type-grouped, size-descending, ID) and skip search. This single rule is the main defense of "calmness" and of stability under edits.
- Partial sparsity (a few nonzero pairs): run signal contraction (§4.5) — search only among signal carriers, place the rest by fallback.
- **Unequal branch sizes:** the angular DP already charges crossing a large sibling proportionally. If you want fan-shaped calmness in addition, add the size-gradient tie-break (children sorted size-descending within equal-cost classes produce smooth fans). Do not over-normalize: an edge spanning a huge sibling *should* pay.
- **Many siblings (40) vs few (2–3):** k=2–3 nodes are solved exactly by the DP trivially (or enumeration); make sure the fallback order doesn't override a real signal for k=2 (there are only two orders — pick the better one, always exact).

### 6.4 Optional: boundary-hugging unary refinement [D]

The separable objective prices the *between-sectors* part of a chord only. The within-sector parts are unary terms: for edge `e=(a,b)` and each node `v` on the path from `a` up to (but excluding) `LCA(a,b)`, `a`'s distance to the sector boundary facing `b` is `Σ` (angles of siblings positioned before/after `a`'s ancestor-child in `π_v`). After Pass 1 fixes which side `b` is on, these become per-node unary costs `u^v(x)` pulling child `x` toward the relevant sector end, and the *same DP* solves `Σ_{i<j} W d + Σ_x u(x)·pos(x)` exactly (add `u(x)·|S|`-style term on the transition — the position of `x` is |S|+1 at append time). One conditioning iteration is cheap and makes deep chords hug sector rims facing their partners instead of dangling mid-sector. Purely optional polish; measure with `Σ w_e Δ(e)`.

---

## 7 Layout stability and the mental map

### 7.1 Concept

Misue, Eades, Lai & Sugiyama (1995, "Layout Adjustment and the Mental Map", JVLC 6(2):183–210) **[V]** distinguish layout *creation* from layout *adjustment* and formalize the mental map via invariance models — orthogonal ordering (relative up/down/left/right), proximity relations, and point distances. (Note: the paper is often mis-attributed with "Reingold" as an author; the authors are Misue, Eades, Lai, Sugiyama.) For a radial layout the circular analogues are natural: **cyclic order** (who is next to whom), **angular displacement** (how far a node moves), and **sector adjacency** (which families/directions touch). Empirically, mental-map preservation helps for some task classes and its value is contested for others (Purchase, Hoggan & Görg, GD 2006 **[V]**; Archambault & Purchase 2013 **[V]** summarizing a decade of experiments). For reach — a *reading* and *navigation* tool where users build long-term memory of a research landscape — the case for stability is strong; Kaufmann & Wiese (GD 2002) **[V]** is the closest precedent: they preserve circular drawings under graph changes; Diehl & Görg ("Graphs, They Are Changing", GD 2002) **[V]** and Frishman & Tal (TVCG 2008) **[V]** give the general dynamic-drawing machinery; Friedrich & Eades (JGAA 2002) **[V]** cover smooth morphing between layouts.

### 7.2 Structural (free) stability: fold/unfold invariance

Because the source of truth is the set of per-node orders `{σ_v, f_v}` and the leaf order is a pure composition:

- **Fold** node `v` = replace its interval in the leaf order by `v` itself. All other nodes keep their exact positions; every surviving relative order is unchanged. *Zero displacement by construction.*
- **Unfold** = restore the cached interval. Again zero displacement.
- Cache `{σ_v, f_v}` keyed by a content hash of (subtree nodes, relevant edge multiset, weights version). On re-render, unfold = cache lookup; never re-optimize what the user merely peeked at.

This is worth stating as a hard invariant and testing in CI: **fold/unfold cycles must produce bit-identical layouts for all unfolded nodes.** It also means the only stability problem left is genuine *data change* (new nodes/edges/weights), which is where the anchor machinery below applies.

### 7.3 Anchored re-optimization for data changes

When node `v`'s data changes (or its ancestors'), re-solve only the dirty chain (LCA-affected nodes), warm-started, with a **stability term**: penalize Kendall distance to the previous order,

```
K(π, π₀) = #{(i,j) : π orders i,j differently than π₀}
```

Two exact implementations:

1. **DP-native [D]:** add to the transition `λ·#{s ∈ S : pos₀(s) > pos₀(x)}` when appending `x` (a Fenwick tree over `pos₀`-ranks gives `O(log k)` per transition; total `O(2^k k log k)`). The accumulated penalty is exactly `λ·K(π, π₀)`. For the root, first align `π₀` under the best rotation and reflection (2k alignments, trivial to scan) so global flips aren't double-punished.
2. **ε-optimal selection:** run the plain DP, backtrack to enumerate all solutions within `(1+ε)` of optimal (small ε, e.g. 2%), pick the one minimizing `K`. Cleaner semantics ("never lose more than ε quality for stability") but more bookkeeping.

Choose `λ` (or ε) so that the stability term is 1–5% of `C`'s per-node scale; **hysteresis guard:** if re-solving changes `C_v` by less than δ (e.g. 1 unit), keep the old order untouched — prevents churn from micro-updates. Frishman & Tal's per-node displacement budgets **[V]** are the force-directed analog of this idea; ours is discrete and exact.

### 7.4 Stability metrics (for the evaluation protocol)

For two states of the same dataset (or before/after an update):

- **Weighted median angular displacement:** `δ(x) = angular distance between old and new position of x`, weighted by visibility (leaves and ring-heavy nodes count more), report median and p90 in "mean leaf angle" units.
- **Circular rank correlation:** `τ_c = 1 − 2·min_{rotation r, reflection} K(π, r(π₀)) / (n(n−1)/2)` (Kendall τ adapted; the min over the 2n dihedral alignments handles circularity) [D, proposed]. Also Spearman footrule on aligned ranks as a robust alternative. Bridgeman & Tamassia (JGAA 2000) **[V]** is the reference framework for validating drawing-difference metrics.
- **Pairwise-order preservation:** % of node pairs whose relative cyclic order is unchanged.
- **Anchor quality:** does the new optimum coincide with the old among ε-ties (it should, by construction).

---

## 8 Determinism and tie-breaking

Full determinism (same input → same layout, forever, across machines) is cheap and should be non-negotiable for a research-map tool (screenshots in papers, regression tests, trust).

1. **Integer arithmetic:** all weights ×100; sector angles only at render time; the optimizer never compares floats.
2. **Canonical forms:** at the root, rotate so the smallest-ID family is at angle 0 and the order reads lexicographically smaller of the two directions (kills the rotation/reflection ambiguity). At inner nodes the sector-start convention fixes rotation; reversal ambiguity is resolved by the flip pass with the rule "flip only on strict improvement, tie-break by node ID".
3. **Stable sorts everywhere** (Timsort) with total comparison keys (type, then size, then ID) — no comparator may return 0 for distinct items.
4. **Seeded PRNG:** seed = hash(dataset) (e.g. FNV-1a of the sorted edge list + weight-version). Prefer counter-based RNGs (Philox/Threefry) or mulberry32 with the seed threaded explicitly; never `Math.random()`.
5. **Deterministic parallelism:** per-node independence (separability) means embarrassingly parallel with zero reduction-order hazards. If Pass 2 is parallelized over flip candidates, pre-sort candidates by (Δ, node ID) and take a fixed winner rule.
6. **DP tie-breaks:** predecessor choice by lexicographic chain (smallest ID sequence); store exact-cost equality as strict equality on integers.
7. **Manifest:** log {weights version, algorithm version, seed, objective values per node} with the layout; a layout is reproducible from (dataset, manifest).

---

## 9 Quality metrics and evaluation

### 9.1 Metric suite (all computed on rendered coordinates)

| metric | definition | cost | notes |
|---|---|---|---|
| `X_cc` | crossings among cross-edge chords | O(m²) ≈ 13K ops | the headline clutter metric |
| `X_ct` | cross-edge × tree-edge crossings | O(m·759) ≈ 87K | a chord cutting tree structure is worse than chord-chord crossing for tree readability — keep separate |
| chord-arc sector traversals | # sibling boundaries geometrically crossed by the chord | O(m·depth·k) | continuous version of the objective; catches what the proxy missed |
| `Σ w_e Δ(e)` | weighted angular edge length | O(m) | "ink" (Gansner–Koren objective **[V]**) |
| stretch distribution | `Δ(e)/Δ_min(e)` per §2.5 | O(m) | report median/p90 per type |
| boundary-crossing score | `C` and per-level `C_v` | O(m) | the objective itself; report per level |
| crossing-proxy gap | `Σ_v A_v` vs. true `X_cc` | — | measures how much the flip pass mattered |
| angular resolution | min angle between adjacent siblings at each node | O(n) | label/legibility guard |
| runtime | wall-clock per stage | — | budget < 1 s total |

### 9.2 Analytic null expectations [D]

For m chords with endpoints at **distinct** node positions under a **uniformly random circular order**, two vertex-disjoint chords cross with probability exactly 1/3 (of the 6 cyclic arrangements of the four labeled endpoints, 2 alternate). Hence

```
E[X_cc] = (1/3) · ( C(m,2) − Σ_v C(d_v, 2) )    d_v = # cross-edges incident to node v
```

(chords sharing an endpoint never cross). For reach, m=115 ⇒ C(115,2)=6555 minus shared-endpoint corrections — compute exactly from `d_v`. This gives a parameter-free baseline: report the **crossing ratio** `X_cc / E[X_cc]` (< 0.5 is good, ~1.0 means the optimizer did nothing). Similarly `E[Σ w Δ] = Σ w_e · E[Δ]` with `E[Δ] ≈ π/2` for random pairs (mean cyclic distance on the full circle; use Monte Carlo for tree-consistent random orders instead — see below). Variance/σ via 1000-sample Monte Carlo; report z-scores. Derivation mine; the 1/3 fact is classical (it underlies random chord-crossing arguments), flagged [D].

**Tree-consistent null:** uniform random *tree-consistent* leaf orders (random `σ_v` per node, canonicalized) — the honest null for our constrained space; 1000 samples is milliseconds given the compositional structure.

### 9.3 Baselines (report all, per level and aggregated)

1. **Random** (tree-consistent null, mean±σ, plus the analytic expectations above).
2. **Alphabetical / insertion-ID order** — the "do nothing" baseline; typically ≈ random.
3. **Size-sorted / type-grouped fallback** everywhere (the no-cross-edge-signal variant of our method).
4. **Barycenter/median relaxation** (Sugiyama-style sweeps, Gansner–Korean spirit) — the classic cheap competitor.
5. **Adapted Bar-Joseph leaf ordering** on the similarity matrix `−W` — the bioinformatics-standard sibling-order optimizer **[V]** (note it maximizes adjacent similarity only; expected to lose on stretch/crossings).
6. **Our pipeline ablations:** DP-only (no flip pass), ILS-only (no DP, k≤20), no-stability-anchor, untyped weights (all w=1), no-signal-fallback (search everywhere).

### 9.4 Null models for the *data* (beyond order nulls)

- **Rewired cross-edges:** keep the tree and the per-node typed degree sequence, rewire the 115 edges uniformly at random. If our optimizer's gains on the real data are much larger than on rewired data, the ordering is exploiting genuine structure (good). If they're the same, the cross edges carry no hierarchical signal and the picture will look arbitrary no matter what (bad — tell the researchers).
- **Shuffled type weights:** checks that the type weighting matters (if all weightings score the same, drop the types).

### 9.5 Reporting protocol

- Per-level breakdown (family / direction / hypothesis) of `C_v`, crossings, stretch — the brief's "at every level of the hierarchy".
- Per-edge-type breakdown of stretch and crossing involvement.
- Effect sizes with bootstrap CIs over 1000 resamples; paired comparisons vs. baselines on identical data (no need for multiple datasets beyond reach itself).
- **Seed sensitivity:** std of final objective over 20 seeds for the stochastic components (should be ~0 for the deterministic pipeline; report SA's for contrast).
- **Stability scenarios:** scripted fold/unfold sequences (assert zero displacement — a test, not a statistic); synthetic incremental updates (add 1/5/20 hypotheses/experiments/edges over 10 steps) reporting §7.4 metrics per step.
- **Synthetic stress suite:** generated trees crossing fanout {2, 5, 10, 20, 40} × depth {2..5} × cross-density {0, 10, 50, 200} × clusterability {low, high}: verifies sparsity fallbacks, contraction validity, runtime scaling, and that degenerate cases (single family, star fanout) don't crash the geometry (sector > π guard).
- **CI regression:** golden-dataset snapshot tests — metrics must not regress beyond tolerance; fold/unfold invariance asserted; determinism asserted (re-run must be byte-identical).
- **Optional human check:** small within-subjects study (n ≥ 12) with tasks like "which node is X most related to besides its parent?", "trace this cross-edge", "what changed after the update?" (accuracy, time, confidence), following the aesthetics-evaluation tradition of Purchase (GD'97 **[V]**-via-citation; JVLC 2002 metrics **[V]**) and Huang, Hong & Eades (JGAA 2007) **[V]**. Not a substitute for the quantitative suite; a sanity check that the metrics correlate with human experience.

---

## 10 Recommended pipeline for reach

Concrete, in dependency order. Estimated total runtime: **< 1 s single-threaded** for 760 nodes; deterministic; re-runnable on every data change.

1. **Preprocess.** Integer type weights (defaults §2.1, ×100); compute `L(x)`, sector widths; compute `W^v` for all internal nodes (O(115·depth)); detect `W^v ≈ 0` nodes → mark "fallback".
2. **Per-node solve (parallel, independent):**
   - k ≤ 2: trivial (pick better of the two orders; exact).
   - 3 ≤ k ≤ 20, weight above ε: **subset DP** (angular end-to-end distance, `g(x)=s(x)`), with stability term λ·K if re-solving a changed node.
   - k > 20: signal contraction + DP/ILS on carriers + fallback placement of the rest.
   - Root: if k_families ≤ 11, brute force the true cyclic objective; else ILS with the full move set.
   - ILS budget: 200·k cost evaluations; moves: adjacent transposition, swap, Or-opt(1–3); double-bridge perturbation; strict-improvement acceptance; ID tie-breaks.
3. **Canonicalize** all orders (root anchor, sector-start convention, lexicographic direction).
4. **Flip pass:** coordinate descent + small ILS over the ≤ 230 relevant flip bits, objective `Φ = X_cc + X_ct (+0.2·Σ w Δ)`, brute-force orientation-test evaluation; flip only on strict improvement.
5. **Optional polish:** adjacent-block constrained 2-opt on true `Φ`; one boundary-hugging unary iteration (§6.4). Skip both if metrics are already at target.
6. **Emit** `{σ_v, f_v}` + manifest (weights hash, seed, per-node objective values); renderer derives coordinates in O(n). Fold/unfold = cache projection; data changes = dirty-node re-solve with anchor + hysteresis.
7. **Evaluate** the full metric suite in CI (Section 9); publish the evaluation notebook with the baselines table for the real dataset.

What I would *not* do: SA in production (tuning, nondeterminism); global leaf-level optimization (destroys stability and separability); crossing-count objectives as the primary target (NP-hard, noisy at m=115 — treat as refinement/metric); force-directed anything here (the radial skeleton is fixed — only order is free).

---

## 11 Open questions and risks

- **Sector > π:** if one family holds > half the mass, sectoral-distance semantics degrade at that node. Policy fix (split/zoom) or cyclic distance there. Detect in CI.
- **Cross edges incident to internal nodes** (e.g., hypothesis↔hypothesis "follows"): handled by using sector centers as their positions; fine for the objective, slightly odd for stretch metrics — report them separately if they dominate.
- **Bundle rendering** (Holten) will visually merge parallel chords; the optimizer optimizes the straight-line picture. Decide the rendering before trusting `X_cc` as the readability proxy.
- **Whether typed weights matter at all** is an empirical question — the §9.4 null decides; if not, simplify.
- The Bar-Joseph comparison baseline is defined for binary trees; adapting it to arbitrary fanout requires either binarizing the tree or using it only at binary nodes — note this when reading the numbers.
- Author-correction note: the mental-map paper is Misue–Eades–Lai–Sugiyama (1995), *not* with Reingold as sometimes cited.

## 12 References

**Problem foundations / hardness**
- Koopmans, T.C. & Beckmann, M. (1957). Assignment problems and the location of economic activities. *Econometrica* 25(1):53–76. **[V]** (origin of QAP)
- Garey, M.R., Johnson, D.S. & Stockmeyer, R.L. (1976). Some simplified NP-complete graph problems. *Theoretical Computer Science* 1(3):237–267. **[U]** (MLA NP-hardness; standard)
- Garey, M.R. & Johnson, D.S. (1983). Crossing number is NP-complete. *SIAM J. Algebraic Discrete Methods* 4:312–316. **[U]**
- Masuda, S., Kashiwabara, T., Nakajima, K. & Fujisawa, T. (1987). On the NP-completeness of a computer network layout problem. *IEEE ISCAS*:292–295. **[V]** (circular crossing minimization NP-complete)
- Masuda, S., Nakajima, K., Kashiwabara, T. & Fujisawa, T. (1990). Crossing minimization in linear embeddings of graphs. *IEEE Trans. Computers* 39(1):124–127. **[V]** (fixed-order linear crossing NP-hard)
- Buchheim, C. & Zheng, L. (2006). Fixed linear crossing minimization by reduction to the maximum cut problem. *COCOON 2006*, LNCS 4112:507–516. **[V]**
- Ganapathy, M.K. & Lodha, S. (2004). On Minimum Circular Arrangement. *STACS 2004*, LNCS 2996:394–405. **[V]**
- Liberatore, V. (2004). Circular arrangements and cyclic broadcast scheduling. *Journal of Algorithms* 51(2):185–215. **[V]** (NP-hard, O(log n)-approx; prelim. ICALP 2002)
- Burkard, R.E., Çela, E., Pardalos, P.M. & Pitsoulis, L.S. (1998). The Quadratic Assignment Problem. In *Handbook of Combinatorial Optimization*, vol. 3, Kluwer:241–337. **[V]**
- Loiola, E.M., de Abreu, N.M.M., Boaventura-Netto, P.O., Hahn, P. & Querido, T. (2007). A survey for the quadratic assignment problem. *EJOR* 176(2):657–690. **[V]**

**Circular / radial / crossing-reduction drawing**
- Six, J.M. & Tollis, I.G. (1999). A Framework for Circular Drawings of Networks. *GD'99*, LNCS 1731:107–116. **[V]**; journal version: *J. Discrete Algorithms* 4(1):25–50, 2006. **[V]**
- Baur, M. & Brandes, U. (2004). Crossing Reduction in Circular Layouts. *WG 2004*:332–343. **[V]**
- Gansner, E.R. & Koren, Y. (2007). Improved Circular Layouts. *GD 2006*, LNCS 4372:386–398. **[V]**
- He, H. & Sýkora, O. (2004). New Circular Drawing Algorithms. *ITAT 2004* (described as unpublished manuscript in the graph-drawing handbook). **[V-as-cited]**
- Doğrusöz, U., Belviranli, M.E. & Dilek, A. (2013). CiSE: A Circular Spring Embedder Layout Algorithm. *IEEE TVCG* 19(6):953–966. **[V]** (cluster-order reversal + neighbor-swap heuristics)
- Bar-Joseph, Z., Gifford, D.K. & Jaakkola, T.S. (2001). Fast optimal leaf ordering for hierarchical clustering. *Bioinformatics* 17(Suppl 1):S22–S29. **[V]** (O(n⁴)/O(n²) optimal leaf-order DP; subtree flipping)
- Holten, D. & van Wijk, J.J. (2006). Hierarchical Edge Bundles: Visualization of Adjacency Relations in Hierarchical Data. *IEEE InfoVis 2006*. **[V]**
- Sugiyama, K., Tagawa, S. & Toda, M. (1981). Methods for Visual Understanding of Hierarchical System Structures. *IEEE Trans. SMC* 11(2):109–125. **[V]** (barycenter)
- Di Battista, G., Eades, P., Tamassia, R. & Tollis, I.G. (1999). *Graph Drawing: Algorithms for the Visualization of Graphs*. Prentice Hall. **[V-as-cited]**
- Nicholson, T.A.J. (1968). Permutation procedure for minimising the number of crossings in a network. *Proc. IEEE* 115:21–26. **[V-as-cited]** (earliest crossing heuristic)

**Local search / metaheuristics**
- Lin, S. (1965). Computer solutions of the traveling salesman problem. *Bell System Tech. J.* 44:2245–2269. **[V]** (2-opt/3-opt)
- Lin, S. & Kernighan, B.W. (1973). An Effective Heuristic Algorithm for the Traveling-Salesman Problem. *Operations Research* 21(2):498–516. **[V]**
- Or, I. (1976). *Traveling Salesman-Type Combinatorial Problems and Their Relation to the Logistics of Regional Blood Banking*. PhD thesis, Northwestern University. **[V]** (Or-opt)
- Held, M. & Karp, R.M. (1962). A Dynamic Programming Approach to Sequencing Problems. *SIAM J. Applied Math.* 10(1):196–210. **[V]** (subset DP archetype)
- Lourenço, H.R., Martin, O.C. & Stützle, T. (2003). Iterated Local Search. In Glover & Kochenberger (eds.), *Handbook of Metaheuristics*, Kluwer:321–353. **[V]**
- Johnson, D.S. & McGeoch, L.A. (1997). The Traveling Salesman Problem: A Case Study in Local Optimization. In Aarts & Lenstra (eds.), *Local Search in Combinatorial Optimization*, Wiley:215–310. **[V]** (SA vs. ILS/LK evidence)
- Davidson, R. & Harel, D. (1996). Drawing graphs nicely using simulated annealing. *ACM Trans. Graphics* 15(4):301–331. **[V]**
- Walshaw, C. (2003). A Multilevel Algorithm for Force-Directed Graph-Drawing. *JGAA* 7(3):253–285. **[V]**

**Stability / mental map / evaluation**
- Misue, K., Eades, P., Lai, W. & Sugiyama, K. (1995). Layout Adjustment and the Mental Map. *J. Visual Languages & Computing* 6(2):183–210. **[V]**
- Kaufmann, M. & Wiese, R. (2002). Maintaining the Mental Map for Circular Drawings. *GD 2002*, LNCS 2528:12–22. **[V]**
- Diehl, S. & Görg, C. (2002). Graphs, They Are Changing. *GD 2002*, LNCS 2528:23–30. **[V]**
- Friedrich, C. & Eades, P. (2002). Graph Drawing in Motion. *JGAA* 6(3):353–370. **[V]**
- Frishman, Y. & Tal, A. (2008). Online Dynamic Graph Drawing. *IEEE TVCG* 14(4):727–740 (EuroVis'07 best paper). **[V]**
- Bridgeman, S. & Tamassia, R. (2000). Difference Metrics for Interactive Orthogonal Graph Drawing Algorithms. *JGAA* 4(3):47–74. **[V]**
- Purchase, H.C. (1997). Which aesthetic has the greatest effect on human understanding? *GD'97*, LNCS 1353. **[V-as-cited]**
- Purchase, H.C. (2002). Metrics for Graph Drawing Aesthetics. *J. Visual Languages & Computing* 13(5):501–516. **[V]**
- Purchase, H.C., Hoggan, E. & Görg, C. (2007). How Important Is the "Mental Map"? — An Empirical Investigation of a Dynamic Graph Layout Algorithm. *GD 2006*, LNCS 4372. **[V]**
- Huang, W., Hong, S.-H. & Eades, P. (2007). Effects of sociogram drawing conventions and edge crossings in social network visualization. *JGAA* 11(2):397–429. **[V]**
- Archambault, D. & Purchase, H.C. (2013). The "Map" in the mental map: Experimental results in dynamic graph drawing. *Int. J. Human-Computer Studies* 71(11). **[V]**
- Lee, Y.-Y., Lin, C.-C. & Yen, H.-C. (2011). Mental map preserving graph drawing using simulated annealing. *Information Sciences* (also GD 2005 / APVis 2006). **[V]**
- Bannister, M.J. & Eppstein, D. (2014). Crossing minimization for 1-page drawings of graphs with large treewidth (one-page crossing FPT). *GD 2014*; improved in *IPEC 2017*. **[V-as-cited]**

**Derived in this report (marked [D] in text):** the per-node separability theorem (§2.3); the gap-weighted subset DP and its incremental cut-weight transitions (§3.2); the DP-embedded Kendall stability penalty (§7.3); the partial crossing-separability lemmas (§2.4); the analytic random-order crossing expectation (§9.2); signal contraction (§4.5); boundary-hugging unary refinement (§6.4). These are consistent with, but not directly taken from, the cited literature.
