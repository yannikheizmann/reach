# Ordering siblings in radial hierarchies: graph-drawing theory for circular and radial layouts

**Report 1 of the ordering-research series — circular/radial layout theory as applied to "reach"**

*Written for: a 760-node radial tree (families → directions → hypotheses → experiments/claims/literature), leaves on the outer rim, contiguous angular sectors per subtree, 759 tree edges, 115 typed cross-edges (tested-by, cites, informs, follows, reuses, same-family), of which only 14 connect different top-level families, 12 connect different directions within a family, 88 are deeper. Goal: choose the cyclic order of children at every internal node plus the flip/orientation of each subtree inside its sector, so related branches sit angularly close, cross-edges are short and cross little, and the layout is calm and stable across fold/unfold.*

---

## 1. Problem statement and a key formalization

### 1.1 The decision variables

Let the hierarchy be a rooted tree T = (V, E_T) with all leaves notionally on the outer rim and every subtree occupying a contiguous angular sector. At every internal node v we must choose:

- a **cyclic order** π_v of its children c_1, …, c_k (a cyclic permutation), and
- an **orientation/flip bit** f_v ∈ {0, 1}: whether the local order, as drawn inside v's sector, runs clockwise or counter-clockwise relative to the global traversal.

Together, the set of all (π_v, f_v) induces a single **cyclic order σ of the leaves** on the rim: recursively, the leaf sectors appear in σ exactly in the child order of π_v, with the direction of traversal determined by the accumulated flip bits. Conversely, every "hierarchical" leaf order arises this way — σ is an interleaving of the sectors of siblings in some order and orientation.

### 1.2 The chord formalization (why leaf order is everything)

Draw the tree edges as radial curves respecting sector contiguity (e.g., Eades-style wedges, §3). Then:

> **Fact 1.** With sector-contiguous placement, tree edges never cross each other, independent of the sibling orders. All crossings involving only the tree are impossible; every crossing in the picture involves at least one cross-edge.

This is the radial analogue of the elementary observation that a tree drawn by the Reingold–Tilford / Eades wedge scheme is planar (Reingold & Tilford 1981; Eades 1992; Di Battista, Eades, Tamassia & Tollis 1999, ch. 3.1.1; radial level planarity holds trivially for trees — Bachmaier, Brandenburg & Forster 2005).

Now consider the cross-edges F. If both endpoints of a cross-edge are leaves, the edge is a **chord of a circle**, and the classical circular-layout machinery applies verbatim:

> **Fact 2 (chord crossing criterion).** Two chords (a,b) and (c,d) with endpoints at cyclic positions pos(·) ∈ {0,…,n−1} cross (when drawn inside the circle) **iff their endpoints interleave**: exactly one of c, d lies on the clockwise arc from a to b. Formally, with indices taken mod n, define for a chord e = (a,b) the open arc A_e = (pos(a), pos(b)). Chords e, e' cross iff |{pos(c),pos(d)} ∩ A_e| = 1 (Baur & Brandes 2004 use exactly this interleaving characterization; Bernhart & Kainen 1979 for the book-drawing equivalence).

Consequently, **for leaf-to-leaf cross-edges, the number of crossings depends only on the induced cyclic leaf order σ** — not on radii, not on where within its sector a leaf sits. And σ is fully controlled by the sibling orders and flips we are choosing. This reduces a big chunk of our problem to *circular crossing minimization over hierarchical permutations* — a constrained version of a classical NP-hard problem (§2.2). Cross-edges with an internal endpoint behave like chords whose endpoint "slides within a sector": the internal node's angle depends on the orders inside its own subtree too, so the same machinery applies with sector barycenters as anchors.

> **Practical consequence:** the objective decomposes into (i) a *combinatorial* layer — crossings and angular spans, functions of (π_v, f_v) alone — and (ii) a *geometric* layer — radii, within-sector placement, edge routing. We can optimize (i) combinatorially and then render (ii) deterministically. This is the single most useful structural insight from the circular-layout literature.

### 1.3 Objective functions

From the literature, three families of order-sensitive objectives:

1. **Crossing count** χ(σ) = #{(e,e') ∈ F×F : e, e' interleave}. The dominant readability metric since Sugiyama, Tagawa & Toda (1981); validated experimentally for node-link diagrams by Purchase (1997 — see verification notes).
2. **Ink / total angular span** (Gansner & Koren 2006): minimize Σ_{(u,v)∈F} d_θ(u,v), where d_θ(u,v) = min(|θ_u−θ_v|, 2π−|θ_u−θ_v|) is the cyclic angular distance. Shorter edges need less ink, produce fewer crossings, and read as "calm". Gansner & Koren showed that an ink-minimizing order is competitive on crossings while consistently better on length — crucially, ink is well-defined and informative even when **no crossings are possible** (sparse levels), where crossing count alone is degenerate.
3. **Bundling / stability terms**: how much a cross-edge's hierarchical bundle sweeps across other sectors (§4), and how far the order moves from a reference order under interaction (§6.5).

A good composite for us: minimize χ over cross-edge pairs with type weights w(e) (typed edges differ in importance: tested-by ≫ cites), then break near-ties with angular ink, then with semantic/stability terms. The lexicographic structure handles sparsity gracefully (§6.3).

---

## 2. Circular layout crossing minimization: theory and algorithms

### 2.1 The model: 1-page book drawings

Placing vertices on a circle and drawing all edges as straight chords inside is exactly a **1-page book drawing** (Bernhart & Kainen 1979): vertices on a "spine" (the circle cut at any point), all edges in one half-plane. Two edges in the same page cross iff their endpoint intervals interleave on the spine. Allowing some edges *outside* the circle gives a 2-page drawing; choosing the page assignment per edge is itself a nontrivial combinatorial problem (Klute & Nöllenburg 2018/2019; Masuda, Nakajima, Kashiwabara & Fujisawa 1990).

### 2.2 Complexity: what is provably hard

- **Circular (1-page) crossing minimization is NP-hard** — Masuda, Nakajima, Kashiwabara & Fujisawa, ISCAS 1987 ("On the NP-completeness of a computer network layout problem"; the layout is: vertices on a circle, edges inside, minimize crossings). Verified.
- **Even with the vertex order on the spine fixed, minimizing 2-page crossings (page assignment) is NP-complete** — Masuda, Nakajima, Kashiwabara & Fujisawa, IEEE Transactions on Computers 39(1):124–127, 1990 ("Crossing minimization in linear embeddings of graphs"). Verified.
- **One-sided crossing minimization (OSCM)** — order one side of a bipartite 2-level graph against a fixed side — **is NP-hard** even under severe restrictions; **Eades & Wormald 1994** (Algorithmica 11:379–403) proved this and analyzed the classic heuristics: the **median heuristic is a 3-approximation**, the **barycenter heuristic can be Θ(√n) times worse**, though both perform far better in practice (Eades & Kelly 1986 introduced them for 2-layer reduction). Verified via Baur & Brandes's reference list; the approximation results are textbook.
- **Approximation:** Shahrokhi, Sýkora, Székely & Vrt'o (1996, "The book crossing number of a graph", J. Graph Theory 21(4):413–424) give an **O(log² n)-approximation** for book crossing number, referenced as the best approximation by Baur & Brandes (2004). Verified (paper itself not fetched).
- **Fixed-parameter tractability:** Bannister & Eppstein (JGAA 22(4):577–606, 2018) give FPT algorithms for 1-page crossing minimization on bounded-treewidth graphs, parameterized by the number of crossings; Kobayashi, Okada & Wolff (SoCG 2025) study recognition of 2-layer and outer-k-planar graphs (local crossing bounds), both problems NP-hard in general. Verified.
- **Our hierarchical variant:** choosing (π_v, f_v) to minimize chord crossings subsumes plain circular crossing minimization (take a root whose children are all leaves; π_root is then an arbitrary circular order). So it is NP-hard; I am not aware of a published hardness or algorithmic study of this exact *hierarchy-constrained* variant — the structure (order = interleaving of contiguous sub-sectors) is analogous to **hierarchical/clustered TSP and "hierarchical linear arrangement"** problems, which are also NP-hard but amenable to DP over the tree when sector sizes are small. **[Observation, not a citation.]**

The upshot: exact optimization is hopeless in general but our instances are tiny at each level (≤ ~40 siblings) and globally sparse (115 cross-edges → at most 6,555 edge pairs to score), so strong heuristics — and even exact ILP/DP at the top level — are entirely practical (§6.6).

### 2.3 Six & Tollis's CIRCULAR framework

Six & Tollis (J. Discrete Algorithms 4(1):25–50, 2006; earlier GD'99 paper; survey in Handbook of Graph Drawing and Visualization, ch. 9, pp. 285–315, CRC Press 2013) gave the standard two-phase framework, implemented in the Graph Layout Toolkit (predecessor ideas: Doğrusöz, Madden & Madden, GD'96, LNCS 1190:92–100; Mäkinen 1988, "On circular layouts", Int. J. Computer Math. 24:29–37):

1. **Initial placement** from a maximum (largest) **outerplanar subgraph**: an outerplanar graph has a crossing-free circular order, so its vertices are laid out in a valid outerplanar order (a triangulation-based recognition routine), giving a crossing-free "backbone".
2. **Insertion/refinement**: remaining vertices are inserted at crossing-minimizing positions, and each vertex is repeatedly moved to the position (possibly restricted to between its two neighbors — a "segment" move) that most reduces crossings.

The method is tailored to sparse graphs with a large planar periphery (telecom networks); Baur & Brandes (2004) measured it as the best previous heuristic but report their method beats it by up to ~20% on crossings, and Gansner & Koren (2006) show it ignores edge lengths entirely. **Transfer:** the "start from a planar/outerplanar backbone, then locally refine" pattern maps directly to our fold/unfold stability need — keep a backbone order stable and refine locally (§6.5).

### 2.4 Baur & Brandes (WG 2004): greedy-append + circular sifting — the workhorse

Baur & Brandes ("Crossing reduction in circular layouts", WG 2004, LNCS 3353:332–343; extended tech report 2004-14) is the paper to copy for local optimization. Two phases:

**Phase 1 — greedy append (initial layout).** Build a *linear* layout by repeatedly appending a vertex to one of the two ends of the current sequence (a circular layout is a linear layout with identified ends). Rules evaluated and compared in the paper:
- *Insertion order*: by maximum **connectivity** to already-placed vertices (|N(v) ∩ placed|, ties by fewer unplaced neighbors) — this beat degree-based and random orders;
- *Placement rule*: append at the end that minimizes the crossings **closed** with currently **open** edges (edges with exactly one placed endpoint) — the "**Crossings**" rule; alternatives (min |N(v) ∩ placed| at that end, balance) did worse.
Complexity: O((n+m) log n) with a priority queue (the secondary survey literature states the greedy phase at O((n+m) log n) and the sifting phase at O(n·m) per round).

**Phase 2 — circular sifting.** Iterate over vertices; for each vertex u, sweep it through all positions of the current cyclic order, keeping it where the crossing count is lowest. The efficiency trick (from layered-layout sifting, adapted to the circle): for each neighbor v of u, sort v's adjacency list by current position once per round; then when u moves past v, the crossing delta between edges incident to u and edges incident to v can be computed incrementally, and the total cost of testing all positions of u is O(n + deg(u)) plus O(Σ_v deg(v)) — i.e., one sifting round costs O(n·m) overall (Baur & Brandes's report gives the full recurrence; the earlier fetched survey summary confirms "shifting phase O(nm)"). Their experiments: both phases are needed; a good initialization dramatically reduces the number of sifting rounds required.

**Weighted case.** The paper's abstract explicitly highlights that **both phases generalize straightforwardly to weighted edges** — every "count of crossings" becomes "sum of weights of crossing edge pairs". For us this is essential: type the cross-edges (tested-by / cites / informs / follows / reuses / same-family) and weight crossings accordingly, e.g., making a crossing between a "tested-by" chord and anything cost more than a "cites"–"cites" crossing. Verified from the fetched abstract text.

**Transfer to sibling ordering:** sifting is exactly the right primitive for (a) re-ordering children at a single node, and (b) "flipping" — sifting a whole *block* of consecutive children (a subtree) through its parent's sector. Sifting a subtree block instead of a single vertex is a legitimate extension: the block's cost contribution as a function of position is still computed in one sweep, since all its edges' angular anchors move rigidly with it.

### 2.5 Gansner & Koren (GD 2006): ink, exterior routing, and bundling

"Improved Circular Layouts" (GD 2006, LNCS 4372:386–398) attacks the *other* problem of circular layouts — long edges and density — with three orthogonal techniques:

1. **Ink-minimizing order.** Instead of crossings, minimize total edge length in circular space (Σ over edges of the number of steps between endpoints along the circle, i.e., angular distance). Their algorithm:
   - **Median/mean iteration:** treat each vertex's desired angle θ(v) as a continuous variable; repeatedly set θ(v) to the circular median (or mean) of its neighbors' current angles — an energy-based placement directly adapted from layered barycenter iterations. Each iteration is **O(n + |E|)**; they use O(n) iterations. Then derive the discrete circular order by **sorting on the angle**.
   - **Local refinement by dynamic programming:** because the median iteration only approximates the discrete problem, they run a DP-based local refinement on windows of the sorted order, which "explicitly considers the discrete nature" of crossing/length changes. (The exact DP window scheme is only sketched in the material I could fetch; I describe it here qualitatively — flagged in verification notes.)
   On Rome graphs their order matched CIRCULAR on crossings while being consistently better on length; combining their order with CIRCULAR's refinement ("MC") was consistently best on crossings. **Crucially for us: an order with no crossings left to remove is still meaningfully improvable by the ink objective.**
2. **Exterior edge routing.** Route a subset of edges *around the outside* of the circle as splines. They give an **optimal algorithm for selecting** the exterior set for a fixed order (the selection interacts: removing interior edges changes which exterior routes cross). Exterior routing "significantly reduces the number of edge crossings" and density. This generalizes the 1-page model to a constrained 2-page model later formalized by Klute & Nöllenburg.
3. **Edge bundling** of similar edges into shared spline routes to save ink.

**Transfer:** (i) adopt ink (angular span) as the primary tie-break/secondary objective at every level; (ii) route the 14 cross-family edges *outside the rim* — with sector-contiguous families these are exactly the edges whose interior chords would sweep across the whole disc; exterior routing turns them into calm outer arcs. Selection can be done greedily (exterior route each cross-family edge whose angular span exceeds π) — a sensible special case of Gansner–Koren's optimal selection.

### 2.6 Successors worth knowing

- **Two-sided circular layouts** — Klute & Nöllenburg (SoCG 2018, LIPIcs 99:53:1–53:14; journal version JoCG 10(2):45–69, 2019): for a *fixed* cyclic order, find the best set of exterior edges allowed ≤ k crossings each. They reduce this to **bounded-degree maximum-weight induced subgraphs (k-BDMWIS) of the circle graph** of the chords; NP-hard for arbitrary k, **polynomial for k = 1**, XP for fixed k. Experiments: allowing exterior edges one crossing each saves ~11% of crossings on average. The theory confirms exterior routing is a real optimization problem, not a drawing trick.
- **AVSDF+** — He & Sýkora ("New circular drawing algorithms", ITAT 2004) and successors improved the initial-ordering step ("Adjacent Vertices with Smallest Degree First"); secondary sources describe it as a strong initializer for sparse graphs. **[Details from survey literature, not the primary paper.]**
- **Clustered circular layouts** — CiSE (Doğrusoz, Belviranli & Dilek, IEEE TVCG 19(6):953–966, 2013): clusters on circles, spring embedder inside/outside; the sector idea ("each cluster occupies an arc") is our geometry. Multi-circular layouts (Baur & Brandes, GD 2007, LNCS 4875:255–267) treat *each cluster's members as placed on the cluster's own circle*, and the **order within each cluster** is optimized by — again — barycenter initialization plus sifting; their email-network example went from >75,000 to 57,400 crossings. This is the closest published formalism to "order siblings within a sector with respect to external edges" and validates the barycenter-then-sifting recipe at the micro level.

---

## 3. Radial tree drawing and radial level graphs

### 3.1 Eades 1992 and the wedge discipline

Eades ("Drawing Free Trees", Bulletin of the Institute of Combinatorics and its Applications 5:10–36, 1992; precursors: Bernard 1981) fixed the standard radial tree convention:

- Every subtree occupies an **annulus wedge** (sector) with apex at the root.
- **Angular allocation:** the wedge angle of a subtree is **proportional to its number of leaves** (variants: total node count, or user weights). A node is placed at the **center of its wedge**, on its ring (level).
- **Aesthetic:** the neighbors of a node should be roughly evenly distributed around it; radii per level are uniform.

Complexity: linear time (as implemented in OGDF's RadialTreeLayout and the ELK radial layouter, both explicitly credited to Eades 1992 — verified in their documentation). Di Battista, Eades, Tamassia & Tollis's textbook (1999, ch. 3.1.1) canonicalizes it.

**Consequences for us:** (a) leaf-count-proportional allocation automatically gives huge sectors to big families and thin slivers to small ones — combined with the fact that **perimeter grows linearly with radius** (2πr), outer rings have proportionally more room; Bachmaier's radial Sugiyama (below) exploits this explicitly for level assignment. (b) Eades's scheme *separates* sector size (geometry) from sibling order (combinatorics): the wedge boundaries are determined by weights alone, and the only thing our optimization changes is *which wedge goes where and in which direction*. This is exactly the architecture that makes fold/unfold stability cheap (§6.5).

### 3.2 Balloon views and beyond

Melançon & Herman ("Circular drawing of rooted trees", CWI report INS-R9817, 1998) and Carriere & Kazman (1995) popularized **balloon layouts** (subtrees in circles attached to the parent) — same wedge/order questions, different enclosure. Radial focus+context and animation (Yee, Fisher, Duh & Greenberg, "Animated Exploration of Dynamic Graphs with Radial Layout", IEEE InfoVis 2001 — see verification notes) showed that **keeping angular coordinates stable across re-centering** is the key to readable animation, by construction: their layout preserves each node's angle relative to its parent.

### 3.3 Radial level planarity

Bachmaier, Brandenburg & Forster ("Radial Level Planarity Testing and Embedding in Linear Time", JGAA 9(1):53–97, 2005) define radial level planarity: vertices on k concentric circles, edges drawn strictly outward, monotone — no crossings. Characterization via **PQR-trees** (an extension of PQ-trees with R-nodes handling "rings", the radial obstructions); testing and embedding in **O(n)**. Angelini et al. later gave a conceptually simpler O(n⁴) (quadratic for proper levelings) algorithm via simultaneous PQ-ordering (per the Hanani–Tutte for Radial Planarity II paper, 2023, which also gives an algebraic crossing-parity test). **Transfer:** mostly a sanity check — with cross-edges present the instance is essentially never planar, but the *planarity machinery tells us what the sector constraints already guarantee*: if we contract all cross-edges, every tree layout is planar, so the crossing problem is *entirely* about F. For tree-only readability, any order is fine; that is why we may optimize orders *purely* for cross-edge quality without fear of breaking the tree rendering.

### 3.4 The radial Sugiyama framework (Bachmaier 2007) — radial crossing reduction done right

Bachmaier ("A Radial Adaptation of the Sugiyama Framework for Visualizing Hierarchical Information", IEEE TVCG 13(3):583–594, 2007; tech report with Forster, 2006) is the paper that tells us how crossing reduction differs on a circle vs. a line:

- Levels are concentric circles; edges are outward-monotone **spiral segments** (or radial straight lines); an edge may wind around the center, so each edge gets an integer **offset** ψ(e) counting how far it wraps.
- **Radial sifting:** sweep each vertex through positions on its level circle, updating incident edge offsets as it moves; the "parting" of incident edges around the opposite endpoint moves *against* the vertex's direction. One sifting round on a 2-level graph costs **O(|V|²·|E|)** (their Theorem 2). Radial barycenter/median adaptations are given too; experiments: radial drawings yield **~30% fewer crossings on average** than horizontal level drawings of the same graphs, because the level "lines" have no ends — crossing-relevant interleave constraints are cyclic, and edges can route around the center in two directions.
- The framework explicitly uses **the increasing perimeters of outer circles** when assigning levels.

**Transfer:** (i) cyclic interleave means *both* boundary conditions of a sector matter — an edge leaving a sector can exit clockwise or counter-clockwise; the flip bit of a subtree decides which. Bachmaier's offset/parting bookkeeping is the formal tool for scoring flip decisions exactly. (ii) The 30% figure quantifies how much a cyclic formulation beats a "cut the circle somewhere" (linear) formulation — when implementing per-level ordering, never cut the circle arbitrarily; treat orders cyclically.

### 3.5 Global k-level crossing reduction

Bachmaier, Brandenburg, Brunner & Hübner ("Global k-Level Crossing Reduction", JGAA 15(5):631–659, 2011) replace the level-by-level up/down sweeps of Sugiyama-style reduction with **sifting over all levels simultaneously** — moving a vertex considers crossings on every level it touches. 5–10% fewer crossings than one-sided 2-level reductions; quadratic time; **directly extends to radial and clustered level graphs** and provably avoids type-2 conflicts (crossings of dummy-dummy edges that prevent long edges from being straight).

**Transfer:** this is the published justification for our "don't optimize each node's children in isolation" concern: a purely local per-parent ordering ignores that the *same* cross-edge constrains several levels. A global sifting pass that can move a whole subtree within its parent's sector (and flip it), scoring *all* levels at once, is the analogue of their global sifting in our setting.

---

## 4. Hierarchical edge bundling and how ordering affects it

### 4.1 Holten 2006, precisely

Holten ("Hierarchical Edge Bundles: Visualization of Adjacency Relations in Hierarchical Data", IEEE TVCG 12(5):741–748, 2006) — the canonical technique for our exact data type (compound/inclusion graph + adjacency/cross edges):

- Render the hierarchy with any standard tree layout (his flagship example is a **radial/circular dendrogram** — the famous Flare package-imports image).
- Each cross-edge is drawn as a **uniform cubic B-spline** whose **control polygon is the tree path between its endpoints, with the least common ancestor (LCA) removed** (the LCA is dropped so sibling-to-sibling edges don't collapse onto the parent; only dropped when >3 control points remain).
- A **bundling parameter** β ∈ [0,1] interpolates control points (or spline points) between the straight line (β=0) and the tree path (β=1) — a straightening of the control polygon per point is used since results are visually similar and cheaper.
- **Rendering rules:** longer curves drawn *below* shorter ones and with lower alpha; color gradients encode direction; minimum compositing prevents occlusion of overlapping bundles.

### 4.2 What sibling order does to bundles

The *combinatorial* bundle (which tree-path segments the edge follows) is order-independent — the LCA and the path are fixed by T. But the **geometry** of the bundle, and how bundles interact, is entirely a function of positions, hence of sibling orders and flips:

1. **Adjacent sectors → rim-hugging bundles.** If the cross-edges run between two *adjacent* sibling sectors, the control polygon is a short arc near the rim; the bundle sweeps across nothing. This is the "calm" configuration.
2. **Opposite sectors → center-crossing bundles.** Cross-edges between angularly opposite sectors follow tree paths that pass near the center and fan across the whole disc, intersecting many other bundles — the clutter Holten's method mitigates but cannot eliminate.
3. **Many collinear nodes** (in the radial case: nodes along the same radial line) cause bundle overlap — Holten himself flags this; CactusTree (Dang et al., PacificVis 2017) is a layout modification aimed at that problem. Sibling order controls collinearity: rotating the sector order changes which nodes share radial directions.

So the order objectives translate into bundle language as: **minimize the angular span of each cross-edge's LCA-to-endpoint path** (so bundles hug the rim), and **minimize how many disjoint sector boundaries a bundle crosses** (so bundles don't interleave). Both are monotone in the same quantities as the ink objective (§1.3) and the chord-crossing count for leaf edges, which is why optimizing the chord layer also improves the bundling layer. Note also Holten's observation that HEB **reveals implicit adjacency between parents** — aggregated cross-edges between two subtrees materialize a visual edge between the two subtree roots. Fold/unfold exploits this: folding a subtree keeps its cross-edges attached near the fold point (§6.5).

### 4.3 Related bundling results

- Holten & van Wijk, "Force-Directed Edge Bundling" (EuroVis 2009 / Computer Graphics Forum 28(3)) — bundling without a hierarchy; cited here to note that HEB remains the right choice when a real hierarchy exists. **[Venue from memory.]**
- Gansner, Hu, North & Scheidegger, "Multilevel Agglomerative Edge Bundling for Visualizing Large Graphs" (IEEE PacificVis 2011, pp. 187–194) — a hierarchy is *built* for the bundling; inverse of our problem, but the agglomerative control tree confirms that bundling quality is governed by an auxiliary ordering problem much like ours. Verified citation.
- Skeleton-based edge bundling (Ersoy, Hurter, Paulovich, Cantareiro & Telea, IEEE TVCG 17:2364–2373, 2011) and an information-theoretic evaluation framework for bundling (IEEE TVCG, ~2020; reference details in verification notes) — evidence that bundling reduces clutter metrics, though systematic task-based evaluation of HEB specifically is thin (Dang et al. 2017 note the same).
- **Bundled crossing number** — Alam, Fink & Pupyrev (GD 2016, LNCS 9801:399–412): minimizing *bundle* crossings rather than edge crossings is itself NP-hard — a caution: optimizing the picture "through bundles" is not easier than optimizing chords; the chord-level objectives remain the right proxy.

---

## 5. Practice: sunbursts, radial dendrograms, chord diagrams, and the Cognitive Bias Codex

### 5.1 Sunburst / icicle sibling ordering

SunBurst (Stasko, Catrambone, Guzdial & McDonald, "An Evaluation of Space-Filling Information Visualizations for Depicting Hierarchical Structures", IJHCS 53(2000):663–694; interaction paper Stasko & Zhang, "Focus+Context Display and Navigation Techniques for Enhancing Radial, Space-Filling Hierarchy Visualizations", IEEE InfoVis 2000) fixes the radial space-filling convention: angle ∝ node weight (file size in their tool), levels on concentric rings, color for attributes. Their controlled study: performance trend favored Sunburst over Treemaps, and participants **strongly preferred it for conveying structure**. Sibling order in sunburst tools is typically *inherited from data or user-chosen semantics*, not optimized — the literature treats order as an input. The InfoVis-2000 paper's contribution (Angular Detail / Detail Inside / Detail Outside) is about **making small peripheral slices legible** — exactly our problem with up-to-40-sibling levels and unequal sizes: smooth animated focus+context keeps orientation ("smooth transitions help users maintain orientation within the complete information space"). A recent variant, Central-Layout Sunburst (CLSA, 2024), redistributes sectors for visual balance in unbalanced trees. **Transfer:** the *degree of freedom the sunburst literature leaves untouched (sibling order) is precisely the one the graph-drawing literature (§2–3) supplies tools for.** The calm radial-dendrogram aesthetic we want = sunburst geometry + graph-drawing ordering.

### 5.2 The Cognitive Bias Codex style

The Cognitive Bias Codex (Buster Benson's 2016 categorization of ~188 Wikipedia-listed biases into 4 problem quadrants; radial dendrogram rendering by John Manoogian III; maintained as Wikimedia Commons SVG, 2018) is the most famous example of the genre we are building. Points worth extracting — and its limits:

- It is a **two-level hierarchy rendered as a radial dendrogram**: 4 large contiguous quadrants (semantic top level), labeled groups inside, leaf labels around the rim, length-coded links. **It is not a published algorithmic result** — no ordering optimization; the top-level order is semantic (author-chosen), inner order effectively arbitrary. **[Informal source: blog post + Commons file page; verified as such.]**
- Its "calm" look comes from: **semantic contiguity at the top** (everything in a quadrant belongs together), **uniform radial depth** (2 levels only), and **labels parallel to the rim** — none of which required crossing minimization because **it has no cross-edges**.
- **Transfer:** at levels where cross-edge evidence is sparse or absent (our levels 1–2 have only 26 inter-sector cross-edges), *semantic* ordering (curated family order, alphabetical or chronological fallback) is what the codex genre actually uses, and it is what users read as intentional design. Reserve crossing/ink optimization for where the evidence (cross-edges) exists, and use semantic/deterministic orders elsewhere (§6.3).

### 5.3 Chord diagrams (Circos) — the closest engineering analogue

Circos (Krzywinski et al., "Circos: An Information Aesthetic for Comparative Genomics", Genome Research 19:1639–1645, 2009) popularized chord diagrams: **sectors on a circle with fixed sizes (data-defined), links/ribbons between sector intervals**. Sector *sizes* are fixed; the **only** freedom is the cyclic sector order and the order of links within sectors — structurally identical to our leaf-order problem with fixed sector weights. Circos ships an ordering optimizer, `orderchr` (tutorial: "Reordering Ideograms to Minimize Overlap"; verified from circos.ca):

- **Cross score:** for the set of links sorted by the angular position of their start, each pair (i,j) contributes +1 iff start/end positions interleave — precisely the chord crossing criterion (Fact 2).
- **Warmup (deterministic greedy):** pick the sector with the most links; place its link partners in order of average link position; repeat — designed for many-to-one link patterns; initialization is order-insensitive and reproducible.
- **Stochastic rounds:** simulated annealing on the cyclic order; the tutorial example improves crossings from 1164 to 124 (**89.35%**), showing how much headroom order optimization alone has.
- The TabularVis work (Papp & Kunkli, IVAPP/VISIGRAPP 2018, pp. 120–131) compares ordering heuristics for Circos-style table diagrams: **simulated annealing beat the bees algorithm** (~5% more crossings for bees) and both beat unsorted by a wide margin.

**Transfer:** this is the existence proof that SA over cyclic sector orders with the interleaving score is the pragmatic winner for small-to-medium instances; Circos's warmup→anneal pipeline is exactly the greedy-append→sifting pipeline of Baur & Brandes in a stochastic costume. Our top level (a handful of families) and every internal level (≤40 siblings) is *smaller* than typical Circos use, so we can afford stronger search per level.

---

## 6. Synthesis: a theory-grounded recipe for "reach"

### 6.1 The formal problem, stated once

Variables: (π_v, f_v) for each internal v. Induced: cyclic leaf order σ. Given: typed cross-edges F with weights w(e) per type and per level (we may want type- and level-dependent weights: an "experiment tested-by hypothesis" crossing matters more than "literature cites literature").

Objectives, in lexicographic or weighted-combination form:
1. **Weighted chord crossings:** χ = Σ_{(e,e') crossing} w(e)·w(e')·λ(type(e), type(e')). (Baur & Brandes's weighted generalization; Eades & Wormald's OSCM is the per-level local subproblem.)
2. **Angular ink:** Σ_{e=(u,v)∈F} d_θ(θ_u, θ_v) (Gansner & Koren), or the stronger version summing the angular span of the *tree path* each cross-edge bundles along (Holten control polygon span) — this is what actually minimizes bundle sweep; the two are highly correlated in practice.
3. **Boundary-crossing count:** for each cross-edge, the number of sector boundaries (at any level) its bundle crosses — a discrete, cheap-to-compute clutter proxy. Cross-family edges (our 14) cross 1 top-level boundary minimum; edges within a family cross 0.
4. **Stability:** distance of σ from a reference order σ₀ (Kendall-τ over cyclic orders), used as a penalty only during interaction (§6.5).

### 6.2 The per-level ordering engine (OSCM view)

Fix an internal node v with children c₁…c_k. Suppose everything *outside* v's sector is already placed (angles fixed). For each child cᵢ, project its subtree's cross-edges outward: each cross-edge from inside cᵢ's subtree to an external node x contributes an **anchor** at angle θ(x) with weight w(e). Now:

> Ordering the children of v given their anchor sets is an instance of **weighted one-sided crossing minimization / multi-anchored seriation**: each child is a "vertex on the inner level", its anchors are "neighbors on the fixed outer level", and we order the inner level. All the OSCM machinery applies: **median/barycenter heuristics (Eades & Kelly 1986; Eades & Wormald 1994), then sifting (Baur & Brandes 2004)**.

Concretely, the recommended per-node procedure:

1. **Aggregate anchors per child** via circular statistics: child cᵢ gets resultant vector R_i = Σ_e w(e)·e^{i·θ(x_e)} over its subtree's outgoing cross-edges; define its **anchor angle** as arg(R_i) (circular mean) — or, more robustly with widely-spread anchors, the **circular median** (the diameter minimizing circular mean deviation). Note the OSCM literature's lesson: **median is safe (3-approx), barycenter/mean can be badly off (Θ(√n))** — with very unequal anchor spread, prefer median.
2. **Sort children by anchor angle** (this order is provably crossing-free if each child's anchor set is a single point and anchors are distinct — the classic matching-monotonicity fact underlying barycenter).
3. **Sift**: sweep each child (or each child *block*) through the cyclic positions of its parent's sector, scoring exact weighted crossings + ink + boundary-crossings, keep the best position; repeat until no improvement. Because k ≤ 40 and the cross-edge count at any node is small, exact per-move scoring is cheap: each sifting round is O(k · (m_v + k)) with m_v = cross-edges touching v's subtree.
4. **Flip decision**: after ordering children, evaluate f_v ∈ {0,1} by scoring both orientations of the sector against the fixed exterior (the "inside-outside" tradeoff: the order children appear clockwise vs. counter-clockwise determines which side of the sector each subtree's external edges exit from). Bachmaier's radial-offset bookkeeping (§3.4) formalizes why both exits must be considered; in practice, just score both and take the better — this is a 2-case exact optimization, free.
5. **Propagate**: after π_v and f_v are fixed, recurse into each child's sector. The one-level-at-a-time scheme is the radial Sugiyama pattern; the global-sifting lesson (§3.5) says: after the top-down pass converges, run a few **bottom-up/top-down polishing sweeps** where each subtree is sifted *as a block* against its siblings with *all* levels' crossings scored — cheap because blocks move rigidly.

**Why this handles our specific pathologies:**
- **Sparsity (few/no cross-edges at a level):** if a node's children have no external anchors, χ and ink are flat — fall through the lexicographic chain (§6.3).
- **Very unequal branch sizes:** sector angles are weight-proportional (Eades), so a child's *position* is its sector's angular center; anchors compare at sector granularity, and sifting scores account for actual sector extents (two adjacent giant sectors with cross-edges between their far ends may be better flipped apart — sifting with true angular spans, not just ranks, catches this). This is a place where we must go *beyond* rank-based OSCM: score with angular distances (continuous positions), as Gansner–Koren's median iteration does, not with integer positions.
- **Many siblings (≤40):** sifting is O(k² ) per round at worst — trivial; SA (Circos-style) unnecessary but available.
- **Few siblings:** exact by enumeration (k! ≤ 24 for k ≤ 4; for k = 5–7, branch-and-bound with the crossing lower bound from interleaving counts works fine).

### 6.3 The lexicographic fallback chain (sparsity and calmness)

At levels/sectors with no or almost no cross-edge evidence, order by, in decreasing precedence:
1. Weighted crossings (as above) — meaningful only if ≥2 candidate orders differ;
2. Angular ink over *all* external anchors (Gansner–Koren);
3. **Semantic seriation**: we have titles/summaries/documents per node — build a text-similarity matrix S (e.g., embedding cosine), and order siblings by **spectral seriation**: the Fiedler vector of the graph weighted by S gives the relaxed minimum-2-sum linear order (Hall 1970; Fiedler 1973 — the quadratic-placement relaxation; the circular variant — take the two smallest non-trivial eigenvectors, embed, sort by angle — is standard practice, **flagged as folklore rather than a specific citation**). This is the principled version of "put related things next to each other" and it degrades to a stable, meaningful order with zero cross-edges.
4. **Deterministic keys** (creation date, alphabetical ID) — guarantees reproducibility and fold/unfold invariance where nothing else distinguishes options.

The Cognitive Bias Codex precedent (§5.2) legitimizes semantic/deterministic orders at the top; the Circos/GK06 precedent legitimizes optimization where edges exist. The composite above is the formal way to get both.

### 6.4 Geometric corollaries: sizes, radii, labels

- **Angle allocation:** sector angle = 2π·(visible weight)/(total weight), with weight = visible-leaf count (Eades). Enforce a **minimum sector angle** per leaf for label legibility (the SunBurst small-slice problem, §5.1) by capping the allocation and redistribulating (like Carriere–Kazman balloon radii or CLSA balance heuristics); the minimum angle interacts with ordering: a 2° sector cannot host a readable label regardless of order, but *placing* its cross-edges' partners adjacent at least keeps the chords short.
- **Radius scheduling:** since circumference grows as 2πr, set ring radii so that each level's required arc length (Σ node widths + gaps) fits: r_ℓ ≥ (required arc at level ℓ)/(2π) — this is the level-assignment trick of Bachmaier (2007). With 760 nodes, outer rings dominate; label-bearing leaves need the last ring sized by label length, not node count.
- **Rim labels:** order affects label collision only through angular density — the Stasko–Zhang focus techniques (Angular Detail etc.) are the escape hatch, but better sector ordering reduces the need.

### 6.5 Stability under fold/unfold — the cheap invariants

The mental-map literature (Misue, Eades, Lai & Sugiyama 1995 "Layout Adjustment and the Mental Map", JVLC 6(2) — see verification notes; Kaufmann & Wiese, "Maintaining the Mental Map for Circular Drawings", GD 2002, pp. 12–22 — for circular layouts specifically) and Yee et al. 2001 (radial, angular preservation) converge on the same operational rule:

> **Keep the cyclic orders; change only the geometry.**

Concretely for fold/unfold:
1. Compute (π_v, f_v) **once** on the full tree (the "full order" is the canonical mental map). Folding node v = removing the descendants of v from the *visible* set.
2. Re-derive angles only: sector weights become visible-leaf counts; **all remaining sectors keep their order and orientation**, so every surviving node keeps a *neighborhood-similar* angle. Animate radii/angles smoothly (Yee et al.; Stasko & Zhang's smooth transitions).
3. Cross-edges incident to folded-away nodes: aggregate to the **visible LCA** and attach at the fold point — Holten's HEB already produces exactly this "implicit parent adjacency" for free (§4.2), so folding needs no special edge handling beyond redirecting endpoints to the visible ancestor.
4. Unfolding re-expands the sector with its **frozen** internal orders — the unfolding subtree appears where it was before, read as growth, not reorganization.
5. If, after a *sequence* of folds, quality has degraded badly (many crossings re-introduced because their endpoints' sectors no longer exist), the option is a **constrained re-optimization**: sifting/free-flips allowed, but with a Kendall-τ penalty against the previous order (§6.1 objective 4) — the standard compromise in dynamic graph drawing. The key engineering point: crossing count is computable in closed form from orders alone, so the stability penalty is cheap.

A subtle but important scheduling fact: Eades allocation + frozen orders means *folding never reorders anything*; the only discontinuities are the sector-size changes, which are continuous in the animation parameter. This is the "calm and stable" property, obtained structurally rather than by optimization.

### 6.6 Exact methods where they're affordable

- **Top level (families):** with ~a handful of families and 14 inter-family edges, evaluate *all* cyclic orders if k ≤ 10 (or (k−1)!/2 with reversal equivalence) — or ILP. ILP sketch: binary y_{a,b} for "a before b in cut order" plus interleave-derived crossing variables x_{e,e'} for each pair of chords with big-M constraints — 115 edges give ≤ 6,555 pairs; solvable in seconds. **The hierarchical constraint makes the search space vastly smaller than unconstrained circular layout**: only interleavings of contiguous blocks are feasible, i.e., Π over internal nodes of (k_v − 1)!/2 · 2^{k_v} at worst — but for the top level alone it's just circular layout on ≤40 nodes, where Bannister–Eppstein-style FPT (by number of crossings) also applies in principle (our instance has few crossings, so FPT by k is attractive in theory).
- **Per-level with anchors fixed:** OSCM exact via ILP is well-studied and fast for k ≤ 40 with sparse anchors; median-then-sift will match exact in most sparse cases.
- **Global:** don't. Use the top-down + block-sifting sweeps (§6.2 step 5).

Cost sanity check for our dataset: 760 nodes, 115 cross-edges. A full pass of per-node median-sorting is O(Σ_v k_v log k_v + Σ_e path-work) ≈ linear in n; sifting rounds cost O(Σ_v k_v·(m_v + k_v)) with total cross-edge-touching work O(m·depth) ≈ 115·4 — i.e., **milliseconds**. There is no performance argument against exact per-level scoring or several polishing sweeps; recomputation on every fold/unfold is also trivially fast, which *enables* the frozen-order policy rather than fighting it.

### 6.7 The recommended pipeline, summarized

1. Weights: type weights (tested-by > informs/follows/reuses > cites/same-family), optionally per level.
2. Top-down: Eades sectors (weight = visible leaves), child order by circular-median anchor angle, then per-node sifting with exact angular scoring; flips decided per sector.
3. Boundary rule: the 14 cross-family edges considered at the top level; consider routing them **exterior** (Gansner–Koren §2.5; Klute–Nöllenburg §2.6) — with type-consistent styling (e.g., all "cites" exterior, all "tested-by" interior as HEB bundles).
4. Fallback chain where evidence is sparse (§6.3), with spectral seriation on text similarity as the semantic order.
5. Polish: 2–3 global sweeps of block-sifting (subtree-level moves and flips, all levels scored — the Bachmaier et al. 2011 global lesson).
6. Render with Holten HEB (β ≈ 0.85–0.95 typical) over the radial dendrogram; minimum compositing; longer bundles lower alpha.
7. Interaction: freeze orders across fold/unfold; animate geometry only; re-optimize only on explicit user request or heavy degradation, with a stability penalty.

---

## 7. References

**Circular layout / crossing minimization**
- M. Baur, U. Brandes. *Crossing reduction in circular layouts.* WG 2004, LNCS 3353:332–343, Springer. [verified]
- E. R. Gansner, Y. Koren. *Improved circular layouts.* GD 2006, LNCS 4372:386–398. [verified]
- J. M. Six, I. G. Tollis. *A framework and algorithms for circular drawings of graphs.* J. Discrete Algorithms 4(1):25–50, 2006. [verified via multiple reference lists]
- J. M. Six, I. G. Tollis. *Circular drawing algorithms.* In R. Tamassia (ed.), Handbook of Graph Drawing and Visualization, ch. 9, pp. 285–315, CRC Press, 2013. [verified]
- U. Doğrusöz, B. Madden, P. Madden. *Circular layout in the Graph Layout Toolkit.* GD'96, LNCS 1190:92–100. [verified via Baur–Brandes refs]
- E. Mäkinen. *On circular layouts.* Int. J. Computer Mathematics 24:29–37, 1988. [verified via reference lists]
- H. He, O. Sýkora. *New circular drawing algorithms.* ITAT 2004. [verified as existing; details from survey literature]
- M. Baur, U. Brandes. *Multi-circular layout of micro/macro graphs.* GD 2007, LNCS 4875:255–267. [verified]
- U. Doğrusoz, M. E. Belviranli, A. Dilek. *CiSE: A circular spring embedder layout algorithm.* IEEE TVCG 19(6):953–966, 2013. [verified]
- S. Masuda, T. Kashiwabara, K. Nakajima, T. Fujisawa. *On the NP-completeness of a computer network layout problem.* IEEE ISCAS 1987, pp. 292–295. [verified]
- S. Masuda, K. Nakajima, T. Kashiwabara, T. Fujisawa. *Crossing minimization in linear embeddings of graphs.* IEEE Trans. Computers 39(1):124–127, 1990. [verified]
- F. Shahrokhi, L. A. Székely, O. Sýkora, I. Vrt'o. *The book crossing number of a graph.* J. Graph Theory 21(4):413–424, 1996. [verified via reference lists]
- F. Bernhart, P. C. Kainen. *The book thickness of a graph.* J. Combin. Theory B 27(3):320–331, 1979. [verified via reference lists]
- F. Klute, M. Nöllenburg. *Minimizing crossings in constrained two-sided circular graph layouts.* SoCG 2018, LIPIcs 99:53:1–53:14; full version JoCG 10(2):45–69, 2019. [verified]
- M. J. Bannister, D. Eppstein. *Crossing minimization for 1-page and 2-page drawings of graphs with bounded treewidth.* JGAA 22(4):577–606, 2018. [verified]
- Y. Kobayashi, Y. Okada, A. Wolff. *Recognizing 2-layer and outer k-planar graphs.* SoCG 2025, LIPIcs 331, 65:1–65:16. [verified]
- P. Eades, N. C. Wormald. *Edge crossings in drawings of bipartite graphs.* Algorithmica 11:379–403, 1994. [verified via reference lists]
- P. Eades, D. Kelly. *Heuristics for reducing crossings in 2-layered networks.* Ars Combinatoria 21(A):89–98, 1986. [verified via reference lists]

**Radial trees and radial level graphs**
- P. Eades. *Drawing free trees.* Bulletin of the ICA 5:10–36, 1992. [verified]
- M. A. Bernard. *On the automated drawing of graphs.* 3rd Caribbean Conf. on Combinatorics and Computing, pp. 43–55, 1981. [verified via Di Battista et al. bibliography]
- G. Di Battista, P. Eades, R. Tamassia, I. G. Tollis. *Graph Drawing: Algorithms for the Visualization of Graphs.* Prentice Hall, 1999 (ch. 3.1.1, radial drawings). [verified]
- G. Melançon, I. Herman. *Circular drawing of rooted trees.* CWI Report INS-R9817, 1998. [verified]
- C. Bachmaier, F. J. Brandenburg, M. Forster. *Radial level planarity testing and embedding in linear time.* JGAA 9(1):53–97, 2005. [verified]
- C. Bachmaier. *A radial adaptation of the Sugiyama framework for visualizing hierarchical information.* IEEE TVCG 13(3):583–594, 2007 (tech report MIP-0603 with M. Forster, 2006). [verified]
- C. Bachmaier, F. Brandenburg, W. Brunner, F. Hübner. *Global k-level crossing reduction.* JGAA 15(5):631–659, 2011. [verified]
- P. Angelini et al.; and the Hanani–Tutte for Radial Planarity papers (Electronic J. Combinatorics 30(1), 2023). [verified as citations]
- K.-P. Yee, D. Fisher, R. Duh, B. Greenberg. *Animated exploration of dynamic graphs with radial layout.* IEEE InfoVis 2001. [citation from memory; existence confirmed via later papers]

**Bundling**
- D. Holten. *Hierarchical edge bundles: visualization of adjacency relations in hierarchical data.* IEEE TVCG 12(5):741–748, 2006. [verified]
- D. Holten, J. J. van Wijk. *Force-directed edge bundling.* EuroVis 2009 / CGF 28(3). [from memory]
- E. R. Gansner, Y. Hu, S. North, C. Scheidegger. *Multilevel agglomerative edge bundling for visualizing large graphs.* IEEE PacificVis 2011, pp. 187–194. [verified]
- O. Ersoy, C. Hurter, F. Paulovich, G. Cantareiro, A. Telea. *Skeleton-based edge bundling.* IEEE TVCG 17:2364–2373, 2011. [verified via reference lists]
- M. J. Alam, M. Fink, S. Pupyrev. *The bundled crossing number.* GD 2016, LNCS 9801:399–412. [verified via reference lists]
- T. Dang et al. *CactusTree: a tree drawing approach for hierarchical edge bundling.* IEEE PacificVis 2017. [verified]

**Space-filling, dendrograms, chord diagrams, stability**
- J. Stasko, R. Catrambone, M. Guzdial, K. McDonald. *An evaluation of space-filling information visualizations for depicting hierarchical structures.* Int. J. Human-Computer Studies 53:663–694, 2000. [verified]
- J. Stasko, E. Zhang. *Focus+context display and navigation techniques for enhancing radial, space-filling hierarchy visualizations.* IEEE InfoVis 2000. [verified]
- M. Krzywinski et al. *Circos: an information aesthetic for comparative genomics.* Genome Research 19:1639–1645, 2009. [verified]
- Circos tutorial: *Reordering ideograms to minimize overlap* (orderchr tool). circos.ca. [verified]
- G. Papp, R. Kunkli. *TabularVis — a Circos-inspired interactive web client…* VISIGRAPP/IVAPP 2018, pp. 120–131. [verified]
- B. Benson (categorization, 2016), J. Manoogian III (design), TilmannR (SVG). *The Cognitive Bias Codex.* Wikimedia Commons, 2018. [informal source, verified as such]
- K. Misue, P. Eades, W. Lai, K. Sugiyama. *Layout adjustment and the mental map.* J. Visual Languages & Computing 6(2):183–210, 1995. [from memory]
- M. Kaufmann, R. Wiese. *Maintaining the mental map for circular drawings.* GD 2002, pp. 12–22. [verified via reference lists]
- H. C. Purchase. *Which aesthetic has the greatest effect on human understanding?* GD'97, LNCS 1353:248–261. [from memory]
- K. Sugiyama, S. Tagawa, M. Toda. *Methods for visual understanding of hierarchical system structures.* IEEE Trans. SMC 11(2):109–125, 1981. [verified]
- E. M. Reingold, J. T. Tilford. *Tidier drawings of trees.* IEEE Trans. Software Eng. SE-7(2):223–228, 1981. [verified]
- M. R. Garey, D. S. Johnson, L. Stockmeyer. *Some simplified NP-complete graph problems.* Theor. Comput. Sci. 1:237–267, 1976 (optimal linear arrangement). [from memory]
- K. M. Hall. *An r-dimensional quadratic placement algorithm.* Management Science 17:219–229, 1970; M. Fiedler, *Algebraic connectivity of graphs.* Czech. Math. J. 23:298–305, 1973. [from memory — spectral seriation basis]

---

## 8. Verification notes

Everything above marked "[verified]" was checked against a fetched web source during this research (publisher pages, author PDFs, or multiple independent bibliographies). Items flagged "[from memory]" are standard results I could not fetch directly in this session and should be spot-checked before citing externally: Yee et al. InfoVis 2001 details, Holten & van Wijk 2009 venue, Misue et al. 1995 details, Purchase 1997 details, Garey–Johnson–Stockmeyer attribution of MinLA NP-hardness, Hall/Fiedler citations, and the spectral-circular seriation variant (which I characterize as folklore). Two further caveats: (a) the Gansner–Koren local-refinement DP is described qualitatively from their paper's own summary — I could not fetch the full algorithmic detail (their PDF is image-typed); (b) the complexity figures O((n+m) log n) / O(nm) for Baur–Brandes phases come from a secondary survey's summary with an n/m typo that I corrected against context — treat exact constants cautiously. No other files were modified in producing this report.
