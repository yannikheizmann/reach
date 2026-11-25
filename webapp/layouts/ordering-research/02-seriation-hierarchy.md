# Seriation and Ordering under Hierarchy Constraints
## Research report for the "reach" radial tree (Area 2: cyclic ordering of children + subtree flips)

**Scope.** Given the reach tree (760 nodes, 759 tree edges, 115 typed cross-edges; families → directions → hypotheses → experiments/claims/literature), we must choose, at every internal node, (a) the **cyclic order of its children** and (b) recursively the **orientation (flip) of each subtree**, so that every subtree occupies a contiguous angular sector, strongly related branches end up angularly close, cross-edges are short and cross little, and the picture is stable across fold/unfold. This report covers the seriation literature that applies: optimal leaf ordering, Gruvaeus–Wainer, PQ-trees and consecutive-ones constraints, spectral and circular spectral seriation, minimum (circular) linear arrangement, TSP-based seriation, and exact dynamic programming for small sibling sets — with explicit attention to *attraction to nodes outside the current subtree*.

**Verification.** All key bibliographic facts below were checked against publisher pages, arXiv, JSS, CRAN, or full-text PDFs during this research session (Nov 2026). Items I could **not** independently verify are marked **[unverified]**. A consolidated list appears in §13.

---

## 1. Problem statement, notation, objectives

### 1.1 Setup

- Tree $T = (V, E_{\text{tree}})$, rooted; each node $v$ has children $\mathrm{ch}(v) = (c_1, \dots, c_k)$, $k \le \sim 40$.
- Cross-edges $X$: typed (tested-by, cites, informs, follows, reuses, same-family), weighted $w_e \ge 0$ (type-dependent weights are a design choice; e.g. `tested-by` stronger than `cites`). Only 14 cross-edges join different top-level families, 12 join directions within a family, 88 are deeper.
- Radial layout: depth → radius; every subtree occupies a contiguous angular sector; sector angular width of child $c_i$ at node $v$ is $\omega_i$ (e.g. proportional to $\log(\text{size})$ or to size), $\sum_i \omega_i = \Omega_v$ (the sector of $v$).

**Decision variables.** At each internal node $v$: a cyclic permutation $\sigma_v$ of $\mathrm{ch}(v)$. Recursively, the set of leaf orders (or circular orders) consistent with subtree contiguity is exactly the set of *frontiers of a PQ-tree whose P-nodes are the internal nodes of $T$* (§4), or, in the linear-arrangement literature, the set of **projective arrangements** of $T$ (§7.3).

### 1.2 Objectives

Let $\theta(u) \in [0, 2\pi)$ be the angular position eventually assigned to node $u$.

- **(O1) Cross-edge length (calmness):**
$$\min \; \sum_{(u,v) \in X} w_{uv} \, d(\theta(u), \theta(v)), \qquad d = \text{arc} = R\, \min(|\Delta\theta|, 2\pi - |\Delta\theta|)$$
  (or chord $2R \sin(\Delta\theta/2)$, or squared arc distance — squared variants penalise long edges disproportionately, which is usually what you want visually).
- **(O2) Crossings.** Two cross-edges $(u_1,v_1), (u_2,v_2)$ drawn as straight chords cross *if their endpoints alternate in the global circular order* (first-order criterion; exact geometry also depends on radii, but alternation dominates). So O2 = count/minimise alternating pairs — a **circular crossing minimisation** condition on the leaf order (NP-hard in general; see §7.4).
- **(O3) Adjacency quality.** At every boundary between consecutive sibling sectors, the "facing ends" of the two subtrees should attract each other (this is exactly what Gruvaeus–Wainer and optimal leaf ordering optimise, §3).
- **(O4) Stability.** Folding/unfolding a subtree must not reshuffle unrelated sectors (§9.6).

**Crucial observation about unequal widths.** Classical seriation objectives are expressed over *ranks* $1..n$ (positions on a line). In a radial layout with very unequal branch sizes, what matters is *angular* (arc-length) distance, i.e. the layout analogue of the **single-row facility layout problem (SRFLP)** with unequal department lengths (§9.3), not the equal-slot MLA. The exact DP in §8 is written for the unequal-width case.

---

## 2. Classical background: seriation, Robinson matrices, C1P

Seriation predates computers: **Robinson (1951)**, "A method for chronologically ordering archaeological deposits," *American Antiquity* 16(4):293–301 — order objects so that a similarity matrix is *maximal on the diagonal and decreases away from it*. A symmetric matrix $A$ is a **Robinson (R-)matrix** if $A_{ij} \le A_{i,j+1}$ and $A_{i+1,j} \le A_{ij}$ in the lower triangle (moving away from the diagonal, entries are non-increasing); $A$ is **Robinsonian** (a *pre-R matrix*) if some simultaneous row/column permutation makes it an R-matrix. Seriation = find that permutation; with noise, find a permutation minimising deviation from Robinson form.

**Consecutive-ones property (C1P).** A 0/1 matrix has C1P for columns if columns can be permuted so that the 1s in each row are consecutive. **Fulkerson & Gross (1965)**, "Incidence matrices and interval graphs," *Pacific J. Math.* 15:835–855 linked C1P to interval graphs; **Booth & Lueker (1976)** gave a linear-time test using PQ-trees (§4). Seriation generalises C1P: a C1P matrix, after mapping row $S$ to a 0/1 "cut" similarity, is a conic combination of elementary block matrices whose optimal orderings coincide (**Atkins, Boman & Hendrickson 1998**, §5; **Fogel, Jenatton, Bach & d'Aspremont 2015**, §5.4).

**Surveys to read:**
- **Liiv (2010)**, "Seriation and matrix reordering methods: An historical overview," *Statistical Analysis and Data Mining* 3(2):70–91.
- **Behrisch, Bach, Henry Riche, Schreck & Fekete (2016)**, "Matrix Reordering Methods for Table and Network Visualization," *Computer Graphics Forum* 35(3):693–716 (EuroVis 2016 STAR). — 35 reordering algorithms in six families, with practical guidance. (The prompt's "Behrisch et al. 2016" is this CGF/EuroVis STAR. There is also a follow-up user-guided system: Behrisch et al., "GUIRO: user-guided matrix reordering," *IEEE TVCG* 26(1):184–194, 2019.)
- **Hahsler, Hornik & Buchta (2008)**, "Getting things in order: An introduction to the R package *seriation*," *Journal of Statistical Software* 25(3):1–34, doi:10.18637/jss.v025.i03; plus **Hahsler (2017)**, "An experimental comparison of seriation methods for one-mode two-way data," *European J. Operational Research* 257(1):133–143.
- **Díaz, Petit & Serna (2002)**, "A survey of graph layout problems," *ACM Computing Surveys* 34(3):313–356 (for arrangement problems).
- **Wilkinson & Friendly (2009)**, "The History of the Cluster Heat Map," *The American Statistician* 63(2):179–184 (history of dendrogram+matrix seriation in practice).

---

## 3. Optimal leaf ordering (OLO) and dendrogram seriation

### 3.1 The OLO problem and the Bar-Joseph–Gifford–Jaakkola DP

**Problem.** Given a binary tree with leaves $1..n$ and leaf-dissimilarity $d$, a leaf order is determined by flipping left/right at each of the $n-1$ internal nodes — $2^{n-1}$ orders. **OLO** minimises the *sum of distances between consecutive leaves*:

$$\min \; \mathrm{PL}(\lambda) = \sum_{i=1}^{n-1} d(\lambda_i, \lambda_{i+1}).$$

**DP.** For an internal node $v$ with children $v_L, v_R$, and leaves $a, b$ of $v$, define

$$M_v[a,b] = \min \Big\{ \mathrm{PL}(\text{order of subtree}(v)) \;:\; \text{leftmost leaf} = a,\; \text{rightmost leaf} = b \Big\}.$$

The extremes of $v$'s order must lie in *different* children, so for $a \in \mathrm{leaves}(v_L)$, $b \in \mathrm{leaves}(v_R)$:

$$M_v[a,b] = \min_{c \in \mathrm{leaves}(v_L),\; e \in \mathrm{leaves}(v_R)} \Big( M_{v_L}[a,c] + d(c,e) + M_{v_R}[e,b] \Big),$$

and symmetrically for $a \in v_R, b \in v_L$. The answer is $\min_{a,b} M_{\text{root}}[a,b]$; back-pointers reconstruct the flips.

**Complexity.** **Bar-Joseph, Gifford & Jaakkola (2001)**, "Fast optimal leaf ordering for hierarchical clustering," *Bioinformatics* 17(Suppl. 1):S22–S29, doi:10.1093/bioinformatics/17.suppl_1.S22: each pair $(u,w)$ of leaves is computed exactly once — at their least common ancestor — giving $O(n^2)$ table entries, each entry a minimisation over up to $O(n^2)$ pairs; **worst-case $O(n^4)$ time, $O(n^2)$ space**, with additional practical speed-ups (early termination of search paths) that make it fast in practice. The R package `cba` (`order.optimal`) and `seriation` (`reorder.hclust(method="OLO")`) document the implementation as $O(n^3)$; `scipy.cluster.hierarchy.optimal_leaf_ordering` implements the same algorithm. (Note: several R packages cite the 2001 paper with "Demaine" as an author — Demaine is an author of the 2003 *k-ary* follow-up, not of the 2001 paper.)

**k-ary trees (directly relevant — reach is not binary).** **Bar-Joseph, Demaine, Gifford, Srebro, Hamel & Jaakkola (2003)**, "K-ary clustering with optimal leaf ordering for gene expression data," *Bioinformatics* 19(9):1070–1078, doi:10.1093/bioinformatics/btg030 — extends the endpoint-pair DP to nodes with many children: a $k$-ary node is handled by considering all $k!$ child orders… no: they decompose $k$-ary merges into binary ones, but the DP formulation above generalises directly: for a node with children $c_1..c_k$, the state is (leftmost child-side extreme, rightmost extreme) and the transition is over *pairs of adjacent children at the join*, which is exactly a shortest-Hamiltonian-path structure on "boundary leaves" (see §3.4 and §8).

**What OLO gives reach.** OLO is the right tool for the **flip decisions inside a subtree** once the *order of the children* is fixed, because its objective is precisely "adjacent things should be similar" at the finest granularity, and it is *optimal* for that objective, not greedy. Its limitation: it only sees **adjacent-leaf pairs** — long-range cross-edge attraction (O1) is invisible to it. §8.3 shows how to extend the DP with "ports" for external attraction.

### 3.2 Gruvaeus–Wainer (GW): the greedy local rule

**Gruvaeus & Wainer (1972)**, "Two Additions to Hierarchical Cluster Analysis," *British J. Mathematical and Statistical Psychology* 25:200–206, doi:10.1111/j.2044-8317.1972.tb00491.x. When two ordered clusters $A, B$ are merged, form one of $(A,B), (A',B), (A,B'), (A',B')$ ($'$ = reversed) **minimising the distance between the two boundary objects that become adjacent**. This is a $O(1)$-per-merge greedy version of OLO's join criterion (choose the touching pair, don't re-optimise globally). Implementations: `gclus` (Hurley), `seriation` (`method="GW"`), documented to optimise `Path_length` restricted by the dendrogram. Complexity: $O(1)$ per merge once boundary objects are tracked, so $O(n)$ after the dendrogram is built.

**Use in reach:** GW is an excellent cheap fallback (or warm start for OLO), and — importantly for stability (§9.6) — it is *deterministic and local*: unfolding a distant subtree never affects a merge it isn't part of.

### 3.3 Dendrogram seriation with general cost functions: DendSer

**Earle & Hurley (2015)**, "Advances in Dendrogram Seriation for Application to Visualization," *J. Computational and Graphical Statistics* 24(1):1–25, doi:10.1080/10618600.2013.874295 (R package **DendSer**). Instead of forcing the path-length objective, optimise a *visual* cost function over the flip space — e.g. `costLS` (least squares / 2-SUM-like), `costPL` (path length), `costLPL` (lazy path length), `costARc` (anti-Robinson form), `costBAR` (banded anti-Robinson) — by iterating node reorderings up/down the dendrogram (GW as initial step). This is exactly the architecture reach needs at each internal node: **fix a cost function, then search the flip space node-by-node**, using the GW rule as a move and the exact DP (§8) where affordable. Earlier heuristic: **Morris, Asnake & Yen (2003)**, "Dendrogram seriation using simulated annealing," *Information Visualization* 2:95–104 (avoid SA in production for stability reasons, §9.6).

Related R infrastructure: `seriation` also registers DendSer methods (`DendSer_ARc`, `DendSer_BAR`, `DendSer_PL`, `DendSer_LPL`). Hurley's `gclus` implements GW-style reordering: Hurley (2004), "Clustering Visualizations of Multidimensional Data," *JCGS* 13(4):788–806.

### 3.4 OLO as a TSP, and why the sibling problem is a TSP on "boundary representatives"

If we contract each child subtree to its two **boundary leaf options** (each child $c_i$ contributes a left-extreme $\ell_i$ and right-extreme $r_i$ leaf, fixed once the child's internal order is chosen up to flip), then ordering children and choosing flips to minimise adjacent-boundary attraction is a **shortest Hamiltonian path** through a bipartite structure: adjacent children $c_i, c_{j}$ contribute the "join cost" $d(r_i^{\text{chosen side}}, \ell_j^{\text{chosen side}})$. This is precisely the classical reduction of leaf-ordering to TSP noted in the seriation literature (Lenstra 1974; Lenstra & Rinnooy Kan 1975; Hahsler et al. 2008; the seriation package's `TSP` method solves exactly this Hamiltonian-path criterion), and it is the form in which §8's exact DP handles $k$ children with flips.

---

## 4. PQ-trees and consecutive-ones constraints: the language of contiguity

**Booth & Lueker (1976)**, "Testing for the consecutive ones property, interval graphs, and graph planarity using PQ-tree algorithms," *J. Computer and System Sciences* 13(3):335–379, doi:10.1016/S0022-0000(76)80045-1.

- A **PQ-tree** is a rooted tree whose leaves are the items; children of a **P-node** may be permuted arbitrarily, children of a **Q-node** may only be reversed. Its **frontier** (left-to-right leaf order) ranges over exactly the permutations satisfying a family of "these sets must occur consecutively" constraints; the C1P test (and all satisfying permutations) is computed in time **linear in the input size** (amortised; the constants and template machinery are notoriously intricate — a simpler test without PQ-trees: **Hsu (2002)**, "A simple test for the consecutive ones property" **[venue not verified]**; and PC-trees of **Shih & Hsu (1999)**, "A new planarity test," *Theoretical Computer Science* 223(1–2):179–191).

**Why this matters for reach.** The space of leaf orders reachable by permuting children and flipping subtrees *is* the set of frontiers of the PQ-tree obtained from $T$ by making every internal node a P-node (and, where you want to *lock* a child order, a Q-node). Consequences:

1. **Hard constraints can be intersected.** If the domain says "these five hypotheses form a programme block," that is a consecutive-ones constraint on a set; PQ-tree REDUCE operations prune the feasible frontiers in linear time. You can enforce hard contiguity/adjacency constraints *before* optimising a soft objective within the remaining space.
2. **Seriation = optimising a soft objective over a PQ-tree frontier set.** This is exactly how Atkins–Boman–Hendrickson frame their spectral algorithm (they use PQ-trees to enumerate the R-matrix-compatible orders recovered from tied Fiedler values), and how the Matlab package **PQser** implements spectral seriation: **Concas, Fenu & Rodriguez (2017)**, "PQser: a Matlab package for spectral seriation," arXiv:1711.05677; and **Concas, Fenu & Rodriguez (2023)**, "The seriation problem in the presence of a double Fiedler value," *Numerical Algorithms* 92(1) (arXiv:2204.03362) — the degenerate-Fiedler case, which **will occur in reach** at sparse levels (§9.4).
3. **Circular consecutive-ones** (sets consecutive on a circle) is the circular analogue; testing is due to Tucker **[unverified — I could not confirm the exact reference]**; PC-trees are the modern tool. For reach this is the right formalism for *cyclic* orders with hard block constraints.

A related combinatorial fact worth knowing: C1P of the "node × ancestor-path" incidence matrix is what guarantees that a laminar family (our subtree sectors) can always be simultaneously realised — laminar families trivially satisfy C1P, which is why the radial contiguity scheme is well-defined at all. For circular-ones and interval-graph background see also **Meidanis, Porto & Telles (1998)**, "On the consecutive ones property," *Discrete Applied Mathematics* 88:325–354.

---

## 5. Spectral seriation (linear)

### 5.1 The 2-SUM relaxation and the Fiedler vector

**Problem (2-SUM).** Given similarity $A \succeq 0$ on $n$ items, find $\pi$ minimising

$$\phi(\pi) = \sum_{i<j} A_{ij} \, (\pi(i) - \pi(j))^2.$$

**Fogel, Jenatton, Bach & d'Aspremont (2015)**, "Convex Relaxations for Permutation Problems," *SIAM J. Matrix Analysis and Applications* 36(4):1465–1488, doi:10.1137/130947362 (earlier: NIPS 2013) prove that for pre-R (Robinsonian) similarity matrices, **seriation and 2-SUM are equivalent**: solving 2-SUM solves noiseless seriation.

**Relaxation.** Replacing $\pi \in \{1..n\}$ by $x \in \mathbb{R}^n$ with $x \perp \mathbf{1}, \|x\|=1$:

$$\min_{x \perp \mathbf{1},\, \|x\| = 1} x^\top L x, \qquad L = \mathrm{diag}(A\mathbf{1}) - A,$$

whose solution is the eigenvector of the *second-smallest* eigenvalue of $L$ — the **Fiedler vector** (**Fiedler 1973**, "Algebraic connectivity of graphs," *Czechoslovak Math. J.* 23(98):298–305; **Fiedler 1975**, "A property of eigenvectors of nonnegative symmetric matrices and its application to graph theory," *Czechoslovak Math. J.* 25(100):619–633). **Sorting the Fiedler vector yields the ordering.**

**The exactness theorem.** **Atkins, Boman & Hendrickson (1998)**, "A Spectral Algorithm for Seriation and the Consecutive Ones Problem," *SIAM J. Computing* 28(1):297–310, doi:10.1137/S0097539795285771, Theorem 3.3: *if $A$ is irreducible pre-R with simple Fiedler value whose Fiedler vector has no repeated values, then the permutations that sort the Fiedler vector increasingly/decreasingly produce R-matrices, and no other permutations do.* The algorithm is correct (not just heuristic) in the noiseless case; it is also *the* theoretical justification for using spectral ordering as a heuristic on noisy data.

**Practical lineage:** spectral envelope reduction (Barnard, Pothen & Simon 1993, *Proc. Supercomputing '93*, 493–502 — the `QAP_2SUM`/`Spectral` criteria in `seriation`); **Ding & He (2004)**, "Linearized cluster assignment via spectral ordering," *ICML '04* (the `Spectral`/`Spectral_norm` methods in `seriation`, normalised Laplacian variant). Statistical guarantees: **Natik & Smith (2021)**, "Consistency of spectral seriation," arXiv:2112.04408 **[publication venue not verified]**.

### 5.2 Robust/noisy/semi-supervised extensions (important for reach)

- **Fogel et al. (2015)** (above) give convex relaxations over doubly-stochastic matrices that (a) are more robust to noise than the raw Fiedler sort, and (b) **allow linear structural constraints** — e.g. "node $a$ must be placed left of node $b$" — i.e. *semi-supervised seriation*. This is directly useful: users may pin a child sector ("direction X should be next to direction Y"), and the QP keeps everything else near the spectral solution.
- **Fogel, d'Aspremont & Vojnovic (2016)**, "Spectral Ranking using Seriation," *J. Machine Learning Research* 17:1–45 (NIPS 2014 as "SerialRank") — adapts seriation machinery to ranking from pairwise comparisons; useful template for turning typed cross-edges into similarities.
- **Recanati, Servant, Vert & d'Aspremont (2018)**, "Robust seriation and applications to cancer genomics," arXiv:1806.00664 **[arXiv preprint; apparently unpublished in a journal]** — robustified 2-SUM loss for outlier-dominated similarity matrices (their application: genome assembly with false-positive read overlaps — structurally the same failure mode as reach's sparse, noisy cross-edges).
- **Degenerate Fiedler values:** when the sibling graph is disconnected or symmetric, the Fiedler value is multiple; the ordering is then not unique and *unstable*. Concas–Fenu–Rodriguez (above) analyse the double-Fiedler case and enumerate admissible permutations via PQ-trees. Practical fix: regularise (§9.4).

### 5.3 Where spectral seriation sits in reach's pipeline

At each internal node $v$ with children $c_1..c_k$: build the **quotient similarity** $A^{(v)}_{ij} = $ total cross-edge weight between subtree($c_i$) and subtree($c_j$) (formula in §9.1), compute the Fiedler vector of its Laplacian, sort → linear order of the children. This handles $k = 40$ in milliseconds ($O(k^2)$ dense), needs no seeds, is deterministic for a fixed matrix, and degrades gracefully to *some* order when the signal is weak. It ignores sector widths and the circle; §6 fixes the circle, §8 fixes the widths and exactness.

---

## 6. Circular seriation

Reach's orders are **cyclic**, not linear: the first and last child of the root are neighbours. Two families of methods:

### 6.1 Circular Robinson structure and the two-eigenvector spectral method

**Recanati, Kerdreux & d'Aspremont (2018)**, "Reconstructing Latent Orderings by Spectral Clustering," arXiv:1807.07122 **[arXiv preprint; apparently unpublished at a venue — per the author's own publication list]**; code: `github.com/antrec/mdso`.

- A **circular-R matrix** (their Def. 1.2): symmetric, entries *non-increasing then non-decreasing* as you move away from the diagonal in a row (i.e. the similarity of points on a circle, each having a unique "antipode"). Seriation on a circle = recover the circular order from a permuted circular-R observation. 1-D spectral ordering provably fails here.
- **Spectral method.** For a *circulant* circular-R matrix, the Laplacian's first two non-trivial eigenvectors are discrete cosine/sine waves $u_2(i) \propto \cos(2\pi i / n)$, $u_3(i) \propto \sin(2\pi i/n)$; the latent position of item $i$ is recovered as the **angle** $\theta_i = \mathrm{atan2}(u_3(i), u_2(i))$, and the circular order is $\theta$ sorted. They prove guarantees in the circulant (idealised) case, and show — key practical finding — that using **$d > 2$ Laplacian eigenvectors** (a "filamentary" multidimensional embedding, then ordering points along the filament) makes the method dramatically more robust to noise and outliers (their DNA-read experiments: sparse outlier edges from genome repeats break the 1-D/2-D spectral method but not the multi-dimensional one). Origins of circular seriation: Hubert, Arabie & Meulman (circular Robinson generalisations; see their book **Hubert, Arabie & Meulman (2001)**, *Combinatorial Data Analysis: Optimization by Dynamic Programming*, SIAM); earlier applied use in planar tomographic angle ordering (Coifman et al. 2008, cited therein). Related diffusion-map background: **Coifman & Lafon (2006)**, "Diffusion maps," *Applied and Computational Harmonic Analysis* 21:5–30 **[details from memory — volume/pages not re-verified this session]**.

**This is the single most on-point published algorithm for reach's root-level problem.** Applied use in reach: take the quotient similarity $A^{(v)}$, form the Laplacian embedding in 2 (or 3–4) dimensions, sort by angle → cyclic child order. Complexity $O(k^2)$ per node. Robustness to the sparse outlier edges that `cites`-type cross-edges create is documented in their experiments.

### 6.2 Angular-order practice in the seriation package

`seriation` implements exactly this trick as standard methods: `MDS_angle` ("order by the angular order in the 2D MDS projection space, split by the largest gap") and `PCA_angle` (same in PCA space), plus `AOE` for correlation matrices (**Friendly 2002**, "Corrgrams," *The American Statistician* 56(4):316–324). The "split by the largest gap" step converts a circular order to a linear one and is also how you should render the first/last sector boundary. Also relevant: `R2E` rank-two-ellipse seriation (**Chen 2002**, "Generalized Association Plots," *Statistica Sinica* 12(1):7–29) — the 2 largest principal components trace an ellipse whose angular order seriates the matrix.

### 6.3 Angular synchronization (when you have *relative-direction* evidence)

**Singer (2011)**, "Angular synchronization by eigenvectors and semidefinite programming," *Applied and Computational Harmonic Analysis* 30(1):20–36, doi:10.1016/j.acha.2010.02.001. Given noisy measurements of *offsets* $\delta_{ij} \approx \theta_i - \theta_j \bmod 2\pi$ on a sparse graph, build the Hermitian matrix $H_{ij} = w_{ij} e^{i\delta_{ij}}$ ($0$ where unmeasured) and take the **top eigenvector** $v_1$; the estimate is $\hat\theta_i = \arg v_1(i)$. Provably stable even with a huge fraction of uniformly random outliers; SDP relaxation as a stronger alternative. Use case in reach: an *incremental* mode — after any layout pass you have provisional angles $\theta^{(t)}$; every cross-edge $(u,v)$ then provides a pairwise offset preference $0$ (or a target spread), and synchronization smoothes all angles jointly without re-running global seriation; also the natural tool if edges ever carry directional semantics (`follows`, `informs`).

### 6.4 Combinatorial circular seriation (recognition) — for completeness

If a dissimilarity is exactly circular-Robinson, compatible circular orders can be found combinatorially: **Armstrong, Guzmán & Sing-Long (2021)**, "An Optimal Algorithm for Strict Circular Seriation," arXiv:2106.05944 **[journal status not verified]** — $O(n^2)$; **Carmona, Chepoi, Naves & Préa (2022/23)**, "A simple and optimal algorithm for strict circular seriation," arXiv:2205.04694 — $O(n \log n)$ computation + $O(n^2)$ verification. Not directly needed (our data is far from exactly circular-Robinson), but these papers contain clean definitions of the several non-equivalent "circular Robinson" notions. For Robinsonian (linear) recognition: **Préa & Fortin (2014)**, "An optimal algorithm to recognize Robinsonian dissimilarities," *J. Classification* 31:351–385; Laurent & Seminaroti's LexBFS-based algorithms **[details unverified]**.

---

## 7. Minimum linear arrangement and its circular/projective variants

### 7.1 MinLA: complexity and approximations

**Minimum linear arrangement:** $\min_\pi \sum_{uv \in E} |\pi(u) - \pi(v)|$.

- **NP-complete** for general graphs: **Garey, Johnson & Stockmeyer (1976)**, "Some simplified NP-complete graph problems," *Theoretical Computer Science* 1(3):237–267. (Weighted versions and bipartite/interval restrictions stay hard — Even 1975; Cohen et al. 2006, cited in the KIT thesis "Minimum Linear Arrangement revisited", 2022.)
- **Trees are polynomial:** **Shiloach (1979)**, "A minimum linear arrangement algorithm for undirected trees," *SIAM J. Computing* 8(1):15–32 — $O(n^{2.2})$; **Chung (1984)**, "On optimal linear arrangements of trees," *Computers & Mathematics with Applications* 10(1):43–60 — $O(n^2)$ and $O(n^{\lambda})$, $\lambda > \log_3/\log_2 \approx 1.585$; correction of a subtle error in Shiloach's paper: **Esteban & Ferrer-i-Cancho (2017)**, *SIAM J. Computing* 46(3):1146–1151. Rooted-tree variant solved already by **Adolphson & Hu (1973)**, "Optimal linear ordering," *SIAM J. Applied Math.* 25:403–423, in $O(n \log n)$.
- **Approximations for general graphs:** Even–Naor–Rao–Schieber, divide-and-conquer via spreading metrics (*JACM* ~2000) gives $O(\log n)$; **Feige & Lee (2007)**, "An improved approximation ratio for the minimum linear arrangement problem," *Information Processing Letters* 101:26–29 — SDP-based $O(\sqrt{\log n \log\log n})$ (with Charikar–Rao and Rao–Richa building blocks; exact attribution chain per Naor–Schwartz below).

**Why it matters for reach.** If you weight each tree edge by 1 and each cross-edge by its type weight and *minimise total edge length subject to subtree contiguity*, you get the "projective/planar MinLA with extra edges" problem. Pure MinLA (tree edges only) is solvable — even in linear time under contiguity constraints (§7.3) — but adding the 115 cross-edges as length-minimisation terms makes the joint problem NP-hard in general (it generalises weighted MinLA). The correct response is *not* global optimisation but the level-wise DP of §8, which is exact for the quantities it models and cheap.

### 7.2 Circular arrangement (the cyclic version of MinLA)

- **Liberatore (2004)**, "Circular arrangements and cyclic broadcast scheduling," *Journal of Algorithms* 51(2):185–215, doi:10.1016/j.jalgor.2003.10.003 (preliminary versions: ICALP 2002, pp. 1054–1065; INFOCOM 2002). Defines the **undirected circular arrangement (UCA)** problem — arrange vertices on equally spaced circle points minimising total *shortest-arc* edge length, $\sum_{uv} w_{uv} \min((\pi(v)-\pi(u)) \bmod n, (\pi(u)-\pi(v)) \bmod n)$ — proves **NP-hard** and gives an $O(\log n)$-approximation.
- **Naor & Schwartz (2008)**, "The Directed Circular Arrangement Problem," **[manuscript/approx-conference paper; venue not fully verified]** — $O(\log n \log\log n)$ for the directed case; notes that UCA inherits the $O(\sqrt{\log n \log\log n})$ factor; and proves a useful structural fact: **an $\alpha$-approximation for UCA yields a $2\alpha$-approximation for (linear) MinLA** — i.e. circular and linear arrangement are approximation-interconvertible.
- Practice for circular layouts (nodes on a circle, minimise edge length): **Gansner & Koren (2006)**, "Improved Circular Layouts," *Proc. Graph Drawing 2005*, LNCS 3843, Springer **[pages not verified]** — iterative **mean/median placement**: place each node at the (circular projection of the) mean/median of its neighbours' current angles, repeat; cheap, deterministic, and effective; strictly better when combined with exterior edge routing. This is an excellent *polish* step for reach's root level after spectral circular ordering.

### 7.3 The exact match: *projective* MinLA on trees = ordering children under subtree contiguity

In the dependency-grammar/graph-layout literature, a linear arrangement of a rooted tree is **projective** iff **the yield of every vertex forms a contiguous interval** of positions (equivalently: planar one-page drawing with the root uncovered; see **Kuhlmann & Nivre (2006)** and **Alemany-Puig & Ferrer-i-Cancho (2022)**, "Linear-Time Calculation of the Expected Sum of Edge Lengths in Random Projective Linearizations of Trees," *Computational Linguistics* 48(3):491–520, which states the definition verbatim). **Projective arrangements are exactly reach's decision space** (choose child order + flips at every node ⇔ choose a projective arrangement).

- **Iordanskii (1974)**, "Minimal numberings of the vertices of trees," *Dokl. Akad. Nauk SSSR* 218(2):272–275 — $O(n)$ for planar MinLA of trees.
- **Hochberg & Stallmann (2002)** (NC State thesis; also a WG-era paper **[exact publication venue unverified]**) — $O(n)$ planar MinLA; an error in HS was corrected by **Alemany-Puig, Esteban & Ferrer-i-Cancho (2022)**, "Minimum projective linearizations of trees in linear time," *Information Processing Letters* 174, doi:10.1016/j.ipl.2021.102397 — **$O(n)$-time optimal projective MinLA**, also relating the Gildea–Temperley sketch (GT; linguistics motivation: "Optimizing grammars for minimum dependency length" **[venue/details unverified]**) and the Park–Levy NAACL 2009 analysis.
- Structure of optimal projective arrangements (useful intuition): recursively, at each vertex the immediate subtrees are arranged in size-informed order on both sides of the vertex; extremal (MaxLA) variants provably sort subtrees by size (**Alemany-Puig, Esteban & Ferrer-i-Cancho, "The maximum linear arrangement problem for trees under projectivity and planarity," Information Processing Letters, 2024**).

**Takeaway:** the *pure* "order + flip to minimise sum of tree-edge lengths under contiguity" problem is solved in linear time. Reach's version adds cross-edge weights and *angular* geometry — that is where the new design (quotient matrices + anchor ports + exact DP) is needed; §8.

### 7.4 Crossings

Circular crossing minimisation (order vertices on a circle to minimise chord crossings) is NP-hard, and stays hard with fixed rotation systems: **Pelsmajer, Schaefer & Štefankovič (2009)**, "Crossing Numbers of Graphs with Rotation Systems" **[venue not verified; preprint of July 2009]** — computing the crossing number of a graph *with given rotation system* is NP-complete, even allowing each rotation to flip. Relevance: in reach, the cyclic order chosen at every internal node *is* the rotation system at that hub for all edges incident to its subtree; once orders are fixed, crossings are determined — so crossings must be *inside the ordering objective*, not fixed afterwards. The alternating-endpoints criterion (§1.2) lets you count crossings between cross-edges incrementally inside the DP of §8 (each pair of cross-edges whose four endpoints alternate). Two-sided circular layout crossings: **Klute & Nöllenburg**, "Minimizing Crossings in Constrained Two-Sided Circular Graph Layouts," *Proc. SoCG 2018*, LIPIcs 99:53; *J. Computational Geometry* 10(2):45–69 (2019).

---

## 8. TSP-based seriation and exact DP for sibling sets (with flips and external attraction)

### 8.1 TSP formulation

**Classics:** **Lenstra (1974)**, "Clustering a Data Array and the Traveling-Salesman Problem," *Operations Research* 22(2):413–414 — seriation = find a shortest Hamiltonian path through the objects with dissimilarities as costs (so that successive objects are similar); **Lenstra & Rinnooy Kan (1975)**, "Some simple applications of the travelling salesman problem," *Operational Research Quarterly* 26(4):717–733. The `seriation` package's `TSP` method does exactly this (arbitrary insertion + 2-opt; the `BEA_TSP` variant for data matrices; the infrastructure lives in the companion R package `TSP`: **Hahsler & Hornik (2007)**, *JSS* 23(2):1–21). For cyclic seriation, use a Hamiltonian **tour** instead of a path — the tour directly *is* a circular order; for linear, a path.

**When it is the right model:** TSP-on-dissimilarity optimises only *adjacent* pairs (path length). It is exactly right for the **join costs at sector boundaries** (O3), and wrong as a sole objective for long-range attraction (O1) — long edges don't care about adjacency. The seriation literature's answer: use path length *plus* anti-Robinson/2-SUM criteria (DendSer's cost functions, §3.3; `seriation` criteria `AR_deviations`, `LS`, `2SUM`, `Inertia`, `Path_length`, `Gradient_raw/weighted`, `ME`, `BAR`).

**Solvers.** Exact: **Held & Karp (1962)**, "A dynamic programming approach to sequencing problems," *J. SIAM* 10(1):196–210 — $O(k^2 2^k)$ time, $O(k 2^k)$ space; feasible to $k \approx 17$–$20$ (each internal node of reach has $k \le 40$, so exact TSP is for small nodes only). Heuristic: 2-opt / Or-opt ($O(k^2)$–$O(k^3)$ per pass); **Lin–Kernighan–Helsgaun (LKH)** — Helsgaun (2000), *EJOR* 126(1):106–130 **[from memory — not re-verified]**; Concorde (Applegate, Bixby, Chvátal & Cook, *The Traveling Salesman Problem: A Computational Study*, Princeton UP, 2006 **[from memory — not re-verified]**) — near-optimal for $k=40$ routinely.

### 8.2 The exact sibling-order DP (reach's core algorithm candidate)

**Problem (per internal node $v$).** Children $c_1..c_k$ with sector widths $\omega_1..\omega_k > 0$; attraction matrix $A_{ij} \ge 0$ (from lifted cross-edges, §9.1); external **anchor** costs — for each child $i$, a cost function $\alpha_i(\theta)$ over angles (attraction of subtree($c_i$) to nodes *outside* subtree($v$), §9.2); join costs $J(i^{\text{side}}, j^{\text{side}})$ between facing ends of adjacent children (from OLO-style boundary-leaf distances, §3.4). Sector is the arc $[\alpha, \alpha + \Omega]$, $\Omega = \sum_i \omega_i$.

**Key decomposition (makes the DP exact).** Model child $c_i$ by its sector *centre* $\theta_i$. For children ordered $\sigma(1..\!k)$:

$$d(\theta_{\sigma(p)}, \theta_{\sigma(q)}) \;=\; \sum_{p < m < q} \omega_{\sigma(m)} \;+\; \tfrac{1}{2}(\omega_{\sigma(p)} + \omega_{\sigma(q)}) \quad (\text{arc distance, linearised within the sector}).$$

Hence the pairwise attraction cost decomposes over **cuts**:

$$\sum_{p<q} A_{\sigma(p)\sigma(q)} d(\theta_{\sigma(p)}, \theta_{\sigma(q)})
 \;=\; \sum_{p=1}^{k} \omega_{\sigma(p)} \cdot \mathrm{cut}_p \;+\; \tfrac12 \sum_i \omega_i \, \mathrm{deg}_i,$$

where $\mathrm{cut}_p = \sum_{p' < p,\; q > p} A_{\sigma(p') \sigma(q)}$ is the attraction *crossing the boundary after position $p$* — and **$\mathrm{cut}_p$ depends only on the set $S_p$ of the first $p$ children**, not on their internal order. (This is the same gap-cut identity that underlies MinLA and the "sum over cuts" view of linear arrangement; it is what makes frontier-style DPs work — see Cygan et al., *Parameterized Algorithms*, Springer, 2015, ch. on cutwidth **[from memory]**.)

**DP.** Let $f(S, j, o)$ = minimal cost of the prefix in which exactly the children in $S$ fill the first $|S|$ slots, $j$ is the last placed child, and $o \in \{+,-\}$ is $j$'s flip/orientation (which of $j$'s boundary ends faces the right). Transition, placing child $m \notin S$ next:

$$f(S \cup \{m\}, m, o_m) \;=\; \min_{j, o} \Big[ f(S, j, o) + \omega_m \!\! \sum_{i \in S,\; q \notin S\cup\{m\}} \!\! A_{iq} \;+\; \alpha_m\big(\theta_m(S \cup \{m\})\big) \;+\; J\big(j^{o}, m^{o_m}\big) \Big],$$

where the anchor angle $\theta_m(S \cup \{m\}) = \alpha + \sum_{i \in S} \omega_i + \omega_m/2$ is computable from $S$ alone, and $J(j^o, m^{o_m})$ is the boundary join cost between the chosen facing ends (from the children's boundary-leaf matrices — this is where *flips of the children* enter, exactly as in OLO/GW). Final answer: $\min_{j,o} f(V_{\text{ch}}, j, o)$, plus (if the sector is a full circle at the root) a closing join cost between last and first child.

**Complexity.** $O(2^k \cdot k^2)$ states×transitions (a factor 4 for orientations): exact for $k \lesssim 20$–$22$ in milliseconds–seconds; **not** for $k = 40$.

- **Circular geodesic caveat.** The cut decomposition is exact for *linearised* arc distance, which equals true circular arc distance whenever the sector span $\Omega < \pi$ (all pairs' shortest arc stays inside the sector). This covers all internal nodes with parent sectors below half a circle. For the root ($\Omega = 2\pi$) and very large families: solve the circular adjacency (tour) objective exactly with Held–Karp if $k \le 20$, or with the spectral-circular seed (§6.1) + 2-opt/insertion polish otherwise, then *rotate the cut*: for each of the $k$ candidate cut positions re-run the linear DP restricted to that split and keep the best — a standard rotation heuristic giving a valid (not proven optimal) circular solution.
- **Sparsity helps.** If the lifted attraction matrix $A$ is sparse (it is: 115 cross-edges total), the DP can be run over *frontier* states (only children with unresolved attraction matter), shrinking the effective state space well below $2^k$; this is the classic frontier/pathwidth DP (Cygan et al. 2015 **[from memory]**).

### 8.3 Attraction to nodes OUTSIDE the current subtree ("ports")

This is the part the classical dendrogram literature (OLO, GW, DendSer) does **not** handle — their objectives only see leaves *inside* the tree. Three mechanisms, in increasing strength:

1. **Anchor cost vectors (used by the DP above).** For every cross-edge $(x, u)$ with $x \notin \mathrm{subtree}(v)$, $u \in \mathrm{subtree}(c_i)$: precompute, per child $c_i$, the total attraction $W(x, c_i) = \sum_{u \in \mathrm{subtree}(c_i)} w(xu)$ (plus, if desired, its angular *centroid* inside $c_i$'s sector). With provisional angles $\theta_x^{(t)}$ for all external $x$ from the previous pass, define
$$\alpha_i(\theta) \;=\; \sum_{x \notin \mathrm{subtree}(v)} W(x, c_i) \cdot d(\theta, \theta_x^{(t)})$$
   (any distance kernel — arc, chord, or squared). This is a *separable per-child cost* — it slots into the DP without changing the state space, and it is how the layout "knows" that a direction with many external citations should sit at the family boundary facing its citing family.
2. **Virtual/ghost leaves in the OLO pass.** When running bottom-up OLO to fix intra-subtree orders, attach to each internal node two virtual leaves representing the *aggregated external attraction to its left and right port*; boundary-leaf distances to these ghosts make the flip choice at every node external-attraction-aware. (This is the GW join rule with outside information.)
3. **Two-pass self-consistency (successive relaxation).** Angles depend on orders depend on angles. Iterate: pass 1 bottom-up (OLO/GW with tree+cross-edge distances, no anchors) → provisional angles → pass 2 top-down (per node, re-run the §8.2 DP *including* anchor costs, with children's internal orders frozen so only orders+flips at this node change) → update angles → repeat 2–3 rounds. Monitor the O1 objective; it decreases monotonically if each DP is exact for its local model, and in practice converges in 2–3 rounds. This is the practical embodiment, at every level, of the "optimise within a constraint set defined by the current solution" scheme that DendSer (§3.3) uses within one dendrogram and that spectral seriation with constraints (§5.2) uses globally.

---

## 9. Applying all this to reach — level-by-level design

### 9.1 Lifting cross-edges to quotient attraction matrices

For an internal node $v$ with children $c_1..c_k$, define the **quotient attraction**

$$A^{(v)}_{ij} \;=\; \sum_{\substack{(u,x) \in X \\ u \in \mathrm{sub}(c_i),\, x \in \mathrm{sub}(c_j)}} \tau\big(\mathrm{type}(ux)\big) \cdot \gamma^{\,\mathrm{depth}(\mathrm{lca}(u,x)) - \mathrm{depth}(v)},$$

i.e. every cross-edge contributes to *every* level from its LCA downward, geometrically damped by $\gamma \in (0,1]$ per level. Design points:

- **The 88 deep edges are not wasted:** they lift all the way up and dominate the orders at the levels where direct sibling edges are absent. This is the main answer to "sparsity at a level": there is almost always signal one or two levels up.
- **Type weights $\tau$:** make `tested-by`/`same-family`/`reuses` strong, `cites` weak — cite edges are numerous and noisy; consider capping each node's total outgoing cite-mass so a heavily cited literature node cannot drag a whole sector.
- **Mass normalisation:** optionally divide $A_{ij}$ by $\sqrt{s_i s_j}$ (subtree sizes) to prevent big subtrees from dominating by mass alone; keep an unnormalised term with weight $\eta$ to preserve raw attraction. Both effects matter with very unequal branch sizes.

### 9.2 External anchors (cross-level and cross-family)

The 14 family↔family and 12 direction↔direction edges are exactly the anchors of §8.3(1). Because the *cyclic order* of a family's sectors is decided one level up, an anchor term lets the family-level optimisation place related directions at the *facing boundary* rather than merely "somewhere near" — cyclic order alone cannot express "at the edge next to you", but the anchor cost $\alpha_i(\theta)$ does.

### 9.3 Unequal branch sizes → circular SRFLP view

With sector widths $\omega_i$ (not equal slots), the per-node problem is the **circular single-row facility layout problem (circular SRFLP)**: arrange departments of given lengths on a line/circle minimising weighted centre-to-centre distances. SRFLP is NP-hard, and MinLA is its equal-length special case — see **Hungerländer & Rendl (2013)**, "A computational study and survey of methods for the single-row facility layout problem," *Computational Optimization and Applications* 55(1):1–20; exact SDP+cutting-plane global solutions to ~30 departments: **Anjos & Vannelli (2008)**, *INFORMS J. Computing* 20(4):611–617; survey **Kothari & Ghosh (2011)**, "The Single Row Facility Layout Problem: State of the Art" (IIMA WP 2011-12-02); multi-row SDP: **Hungerländer & Anjos (2015)**, *EJOR* 245(1):46–61. For $k \le 20$ the exact DP of §8.2 *is* a circular-SRFLP solver with anchors; for $k$ up to 40, the SDP machinery is overkill for a live UI — use the DP within $\Omega<\pi$ and spectral+polish at the top.

### 9.4 Sparsity / no signal at a level

When $A^{(v)}$ is empty or disconnected:

1. **Lifted edges first** (§9.1) — usually non-empty one level up.
2. **Inherited anchors** — if the parent had anchors, keep ordering children by them.
3. **Regularised spectral:** solve on $A^{(v)} + \varepsilon (\mathbf{1}\mathbf{1}^\top)$ or $A^{(v)} + \lambda K$ where $K$ is a prior kernel (e.g. similarity of node *titles* via embeddings — reach nodes carry text). $\varepsilon$-regularisation guarantees connectivity (a Fiedler vector exists) and fixes the degenerate/multiple-Fiedler instability documented by **Concas, Fenu & Rodriguez (2023)** (*Numerical Algorithms* 92(1); arXiv:2204.03362).
4. **Stable canonical fallback:** if still no signal, keep the dataset's natural order (creation order / stable IDs), never a random or hash order — this preserves §9.6.

### 9.5 Many siblings vs few

| $k$ (children) | Method |
|---|---|
| 1, 2 | orientation only (flip choice via GW/DP join cost) |
| 3–20 | exact DP §8.2 (linear if $\Omega<\pi$; rotation heuristic at root), anchors included |
| 21–40 | spectral circular (§6.1, $d=2$–4 eigenvectors) or TSP-tour (LKH / insertion+2-opt) seed → local DP polish in sliding windows (window DP of width ~12, exact per window) → 2-opt on the true objective |
| any, with hard constraints | PQ-tree REDUCE first (§4), then optimise within feasible frontiers |

All per-node costs are tiny: spectral $O(k^2)$; DP $O(2^k k^2)$; window polish $O(w \cdot 2^w k)$.

### 9.6 Stability under fold/unfold

- **Aggregation-consistent objectives.** Because $A^{(v)}$ is a *sum* over cross-edges, folding a descendant does not change $A^{(v)}$ at $v$; the *cyclic order* at $v$ is invariant under folds/unfolds of things *below* $v$ to the extent that widths and anchors don't flip the DP's argmin. To maximise this: (a) make the primary order decision on the **rank-space DP with equal slots** or on the lifted matrix only (fold-invariant), then adjust positions with widths in a second step that only *shifts* boundaries; (b) tie-break every minimisation by a stable key (e.g. subtree creation order) so exact ties never reshuffle.
- **Determinism.** Avoid simulated annealing / genetic methods (ARSA, GA in `seriation`) in production: they are randomised and non-reproducible across sessions. Spectral, GW, OLO, DP, 2-opt-from-fixed-seed are all deterministic.
- **Incremental updates.** On unfold: run the DP only along the unfolded path (the child's internal order is computed fresh; ancestors keep their orders; only their *widths* change, which shifts boundaries but not orders). On cross-edge insertion: re-run the DPs of the affected LCA-to-leaf path. On angle-only refinements: use angular synchronisation (§6.3) which is smooth by construction.
- **Measure it.** Stability metric: Kendall $\tau$ (circular variant) of each node's child order between fold/unfold states; plus total cross-edge arc length (O1) and crossing count (O2) as quality metrics; all three are cheap to evaluate and the `seriation` package's criterion functions (`AR_deviations`, `Path_length`, `2SUM`, `Inertia`, `LS`, `BAR`, `Gradient_weighted`) provide off-the-shelf baselines for matrix-level evaluation.

### 9.7 Orientation/flips

Flips are cheap and local: a flip of subtree $c_i$ changes only (a) which of its boundary ends faces each neighbour (join costs $J$), and (b) the internal angular positions of its descendants. Therefore: decide **orders** first (they dominate crossings and long-range structure), then **flips** bottom-up (GW rule with ghost-leaf ports, or exact when the child set is small), then re-check orders once with the true boundary costs. This factorisation is exactly the GW/OLO/DendSer architecture, ported from dendrograms to sectors.

---

## 10. Recommended pipeline (concrete)

```
PRECOMPUTE (per dataset version):
  for each cross edge (u,x): type weight τ, LCA(u,x)
  for each internal node v: lifted quotient A^(v) (all levels, γ-damped)

ORDER (offline or on-demand, deterministic):
  pass 0  root: if k ≤ 20 → exact circular DP (rotation heuristic over cuts)
               else → spectral circular (2–4 Laplacian eigenvectors of A^(root), sort by atan2)
                       → polish: window DP + 2-opt on true objective (O1+O3 terms)
  pass 1  top-down over levels:
            per node v: anchors α_i(θ) from current angles of outside nodes
            if k small → exact DP §8.2 (anchors + join costs + width-aware cuts)
            else        spectral on A^(v) (+εJ regulariser) → window DP polish
            flips of children fixed afterwards by GW/OLO with ghost ports
  pass 2  recompute angles (sector widths), redo pass 1 once or twice;
          stop when cyclic orders unchanged (usually 2 rounds)

FOLD/UNFOLD (interactive):
  unfold: build new subtree order bottom-up (GW/DP) with anchors frozen;
          ancestors unchanged; boundaries shift smoothly
  fold:   nothing recomputed (aggregation-consistent A^(v) guarantees order stability)
  tie-breaks: always by stable node key
```

Deterministic, no random restarts, all per-node work polynomial and small; worst per-node cost at $k=40$ is the spectral solve plus window DP ≈ milliseconds.

---

## 11. Complexity summary

| Component | Time | Notes |
|---|---|---|
| GW reorder | $O(n)$ post-dendrogram | greedy, local |
| OLO (BJJ 2001) | $O(n^4)$ worst, $O(n^3)$ implementations cited; $O(n^2)$ space | exact for path-length objective |
| OLO, per node with $k$ children (our DP over endpoints) | $O(k^2)$ table, $O(k^4)$ naive join — use TSP-style $O(k^2 2^k)$ | see §3.4/§8 |
| Spectral (linear) | 1 Fiedler vector of $k\times k$ | $O(k^2)$ dense |
| Spectral circular | 2–4 eigenvectors | $O(k^2)$ |
| Held–Karp exact TSP/tour | $O(k^2 2^k)$, $O(k 2^k)$ space | $k \lesssim 20$ |
| Exact sibling DP (widths+anchors+flips) | $O(2^k k^2)$ | exact for $\Omega < \pi$; rotation heuristic at root |
| Window DP polish | $O(w 2^w k)$ per pass, $w \approx 12$ | any $k$ |
| 2-opt on true objective | $O(k^2)$–$O(k^3)$ per pass | any $k$ |
| PQ-tree REDUCE (hard constraints) | linear in input (amortised) | Booth–Lueker 1976 |
| Projective MinLA on trees (reference) | $O(n)$ | Alemany-Puig et al. 2022 |
| MinLA on trees (unconstrained, reference) | $O(n^{2.2})$ / $O(n^\lambda)$ | Shiloach 1979 / Chung 1984 |

---

## 12. What to steal, ranked

1. **Per-node exact DP with cut decomposition** (§8.2) — the only formulation that is simultaneously cyclic-aware, width-aware, anchor-aware and *exact* for small sibling sets; nothing in the seriation canon packages all four.
2. **Spectral circular ordering via two Laplacian eigenvectors** (Recanati et al. 2018, §6.1) — the scalable, noise-robust method for the 21–40-sibling nodes and the root.
3. **Lifted quotient matrices** (§9.1) — make deep cross-edges inform shallow orders and make folding order-stable.
4. **OLO/GW as the flip layer** (§3) — decades-tested, deterministic, local.
5. **PQ-trees as the constraint language** (§4) — if hard grouping constraints ever appear.
6. **Anchors + two-pass self-consistency** (§8.3) — the principled answer to "attraction outside the subtree".
7. **Angular synchronization** (§6.3) — for smooth incremental updates.
8. **Facility-layout (SRFLP) literature** (§9.3) — unequal-width ordering has an entire OR literature with exact SDP solvers should $k \le 30$ matter at the root.

---

## 13. References, with verification status

**Verified this session (publisher/arXiv/JSS/CRAN/PDF checked):**
Robinson 1951, *American Antiquity* 16(4):293–301. — Fulkerson & Gross 1965, *Pacific J. Math.* 15:835–855. — Booth & Lueker 1976, *JCSS* 13(3):335–379, doi:10.1016/S0022-0000(76)80045-1. — Shih & Hsu 1999, *TCS* 223(1–2):179–191. — Meidanis, Porto & Telles 1998, *Discrete Appl. Math.* 88:325–354. — Fiedler 1973, *Czech. Math. J.* 23(98):298–305; Fiedler 1975, *Czech. Math. J.* 25(100):619–633. — Atkins, Boman & Hendrickson 1998, *SIAM J. Comput.* 28(1):297–310, doi:10.1137/S0097539795285771. — Bar-Joseph, Gifford & Jaakkola 2001, *Bioinformatics* 17(Suppl.1):S22–S29, doi:10.1093/bioinformatics/17.suppl_1.S22 (O(n⁴)/O(n²) space per the paper itself). — Bar-Joseph, Demaine, Gifford, Srebro, Hamel & Jaakkola 2003, *Bioinformatics* 19(9):1070–1078. — Gruvaeus & Wainer 1972, *BJMSP* 25:200–206. — Hurley 2004, *JCGS* 13(4):788–806. — Earle & Hurley 2015, *JCGS* 24(1):1–25, doi:10.1080/10618600.2013.874295. — Morris, Asnake & Yen 2003, *Information Visualization* 2:95–104. — Hahsler, Hornik & Buchta 2008, *JSS* 25(3):1–34. — Hahsler 2017, *EJOR* 257(1):133–143. — Hahsler & Hornik 2007 (TSP pkg), *JSS* 23(2). — Lenstra 1974, *Oper. Res.* 22(2):413–414. — Lenstra & Rinnooy Kan 1975, *Oper. Res. Quarterly* 26(4):717–733. — Held & Karp 1962, *J. SIAM* 10:196–210 (via JSS refs). — McCormick, Schweitzer & White 1972, *Oper. Res.* 20(5):993–1009. — Chen 2002, *Statistica Sinica* 12(1):7–29. — Friendly 2002, *American Statistician* 56(4):316–324. — Tsafrir et al. 2005, *Bioinformatics* 21(10):2301–2308. — Bezdek & Hathaway 2002, IJCNN. — Barnard, Pothen & Simon 1993, Supercomputing '93. — Ding & He 2004, ICML '04. — Brusco, Koehn & Stahl 2008, *Psychometrika* 73(3):503–522. — Brusco & Stahl 2005, Springer book. — Hubert & Schultz 1976, *BJMSP* 29:190–241. — Hubert, Arabie & Meulman 2001, SIAM book. — Liiv 2010, *Stat. Anal. Data Mining* 3(2):70–91. — Behrisch et al. 2016, *CGF* 35(3):693–716; GUIRO, *TVCG* 26(1):184–194 (2019). — Wilkinson & Friendly 2009, *Am. Statistician* 63(2):179–184. — Fogel, Jenatton, Bach & d'Aspremont 2015, *SIMAX* 36(4):1465–1488, doi:10.1137/130947362 (NIPS 2013 version). — Lim & Wright 2014, NIPS 27, 2168–2176. — Fogel, d'Aspremont & Vojnovic 2016, *JMLR* 17:1–45 (SerialRank, NIPS 2014). — Singer 2011, *ACHA* 30(1):20–36, doi:10.1016/j.acha.2010.02.001. — Recanati, Kerdreux & d'Aspremont 2018, arXiv:1807.07122 (preprint). — Recanati, Servant, Vert & d'Aspremont 2018, arXiv:1806.00664 (preprint). — Concas, Fenu & Rodriguez 2017, arXiv:1711.05677 (PQser); 2022/23 double-Fiedler paper, *Numerical Algorithms* 92(1) + arXiv:2204.03362. — Armstrong, Guzmán & Sing Long 2021, arXiv:2106.05944 (preprint). — Carmona, Chepoi, Naves & Préa 2022, arXiv:2205.04694 (preprint). — Préa & Fortin 2014, *J. Classification* 31:351–385. — Garey, Johnson & Stockmeyer 1976, *TCS* 1(3):237–267. — Shiloach 1979, *SIAM J. Comput.* 8(1):15–32; correction Esteban & Ferrer-i-Cancho, *SICOMP* 46(3):1146–1151 (2017), arXiv:1511.01061. — Adolphson & Hu 1973, *SIAM J. Appl. Math.* 25:403–423. — Chung 1984, *Comput. Math. Appl.* 10(1):43–60. — Iordanskii 1974, *Dokl. Akad. Nauk SSSR* 218(2):272–275. — Alemany-Puig, Esteban & Ferrer-i-Cancho 2022, *IPL* 174 ("Minimum projective linearizations of trees in linear time"). — Alemany-Puig & Ferrer-i-Cancho 2022, *Computational Linguistics* 48(3):491–520 (projectivity definition, Kuhlmann & Nivre 2006). — Alemany-Puig, Esteban & Ferrer-i-Cancho, MaxLA under projectivity/planarity, IPL 2024 (via ScienceDirect). — Feige & Lee 2007, *IPL* 101:26–29. — Liberatore 2004, *J. Algorithms* 51(2):185–215 (ICALP 2002: "Circular Arrangements", pp. 1054–1065). — Naor & Schwartz 2008, "The Directed Circular Arrangement Problem" (preprint/APPROX-era paper; UCA↔ULA 2α transfer). — Gansner & Koren 2006, "Improved Circular Layouts", Graph Drawing 2005, Springer (PDF at graphviz.org). — Klute & Nöllenburg 2018 SoCG / 2019 *JoCG* 10(2):45–69. — Hungerländer & Rendl 2013, *Comp. Optim. Appl.* 55(1):1–20. — Anjos & Vannelli 2008, *INFORMS J. Computing* 20(4):611–617. — Kothari & Ghosh 2011, IIMA WP 2011-12-02. — Hungerländer & Anjos 2015, *EJOR* 245(1):46–61. — Díaz, Petit & Serna 2002, *ACM Computing Surveys* 34(3):313–356. — seriation package methods/criteria vignette (CRAN, v1.6.0 list: DendSer, GW, OLO, ARSA, BBURCG/BBWRCG, QAP_*, Spectral(_norm), TSP, MDS_angle, PCA_angle, AOE, R2E, SPIN, VAT, BEA(_TSP), CA, LLE, PCA, MDS variants, isomap, optics, GA, GSA, SGLS, enumerate).

**Not independently verified this session (treat details with care):**
Helsgaun 2000 (LKH), *EJOR* 126(1):106–130 (standard but from memory). — Applegate, Bixby, Chvátal & Cook 2006, *The Traveling Salesman Problem: A Computational Study*, Princeton UP (from memory). — Cygan et al. 2015, *Parameterized Algorithms*, Springer (from memory; for frontier/cutwidth DP). — Coifman & Lafon 2006 diffusion maps, *ACHA* 21:5–30 (from memory). — Even, Naor, Rao & Schieber, "Divide-and-conquer approximation algorithms via spreading metrics," *JACM* ~47(4) (via secondary sources; exact volume unverified). — Pelsmajer, Schaefer & Štefankovič 2009, "Crossing Numbers of Graphs with Rotation Systems" (venue unverified; preprint read). — Hsu 2002, "A simple test for the consecutive ones property" (venue unverified). — Tucker's circular-ones testing reference (unverified). — Gildea & Temperley's venue for the GT algorithm sketch (unverified; described via Alemany-Puig et al. 2022). — Hochberg & Stallmann publication venue beyond the 2002 thesis (unverified). — Kuhlmann & Nivre 2006 exact bibliographic entry (definition verified via CL 2022). — Laurent & Seminaroti's LexBFS-based Robinsonian recognition papers (titles/volumes unverified; described via Carmona et al.). — Armstrong et al. 2021 and Carmona et al. 2022 journal status (arXiv versions verified). — Natik & Smith 2021 consistency of spectral seriation (arXiv verified; venue unverified). — Gansner & Koren page numbers (LNCS 3843; pages unverified). — `cba` package's $O(n^3)$ claim for OLO is the package author's; the BJJ paper itself states $O(n^4)$ worst case with practical improvements.

---

*Report ends. Companion areas (radial geometry, crossing-aware layout, text/labels) are out of scope here by design; §1.2 flags the interface points.*
