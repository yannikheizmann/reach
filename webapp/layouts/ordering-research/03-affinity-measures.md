# Report 03 — Measuring relatedness between branches: affinity measures for the radial ordering of "reach"

**Scope of this report.** The ordering algorithm (choosing the cyclic order of children and the orientation of each subtree) needs, as input, a quantitative statement of *how much each pair of branches wants to sit next to each other*. This report is about producing that statement — and nothing else. It covers:

1. how to normalize sparse, typed link counts between groups (association strength, cosine, Jaccard, inclusion, PMI/NPMI, degree-corrected / modularity-style observed-vs-expected, exact null models);
2. how to *lift* leaf-level cross-edges up the hierarchy into affinities between ancestors, in a way that is stable when nodes are folded/unfolded;
3. how to *densify* the almost-empty graph with random-walk and kernel similarities (personalized PageRank, heat kernel / diffusion maps, Katz, SimRank);
4. how to combine the six edge types with weights (including a data-driven way to set the weights with zero labels);
5. how to combine structural with textual similarity (TF-IDF, BM25, embeddings) — essential here, because with 115 cross edges most branch pairs have **no structural evidence at all**;
6. what the science-mapping community (VOSviewer, Boyack & Klavans, Börner) actually does, and which of their choices transfer to us.

Everything is sized to the actual dataset: **n = 760 nodes, 759 tree edges, 115 cross edges (14 between top-level families, 12 between directions inside a family, 88 deeper), 6 edge types, per-node text (titles, summaries, documents)**. All algorithms below run comfortably in < 1 s on a laptop at this size; complexity is nevertheless stated, because the visualization will eventually grow.

---

## 1. The interface: what the ordering algorithm should receive

For every internal node `p` (family, direction, hypothesis, claim-hub …) with children `c_1 … c_k` and their subtrees `T_1 … T_k`, the affinity module should output:

- **`A^p`** — a symmetric, non-negative `k × k` matrix. `A^p[i,j]` is the *demand* that `T_i` and `T_j` be angularly close. `A^p[i,i] = 0`. Semantics: any ordering/seriation objective of the form "minimize Σ A_ij · g(angular distance)" can consume it directly (TSP-style adjacency, banded seriation, spectral ordering, or the specialized circular-tree objectives of report 02/04).
- **`B^p`** — a `k × m` "anchor" matrix, where `m` is the number of siblings of `p` at `p`'s parent. `B^p[i,Y]` = fused affinity between `T_i` and the parent-level sibling sector `Y`. This is what decides **flips**: a subtree's orientation should point its most externally-connected descendants toward the outside world they connect to.
- **A fallback order** (e.g., by descending subtree size) for nodes where `A^p` carries no information at all (`k = 2`, or all evidence zero).

Desiderata, in order of importance:

1. **Sparsity-robust** — at the root, exactly 14 edges constrain the family order; everything else must come from text.
2. **Size-corrected** — sibling subtree sizes range from 1 node to ~100; raw edge sums would make big branches "related to everything".
3. **Symmetric and non-negative** — asymmetric (inclusion) or signed (Pearson) similarities make circular seriation ill-posed.
4. **Deterministic and bounded-ish** — one noisy edge should not flip a family-level sector; the picture must be *calm*.
5. **Fold-consistent** — collapsing/expanding a subtree should not reorder the rest of the picture.
6. **Cheap** — must be recomputable (or incrementally updatable) on every fold/unfold.

---

## 2. Evidence inventory and the three traps

Available evidence of proximity between branches:

- **Cross-edges** (115): the only *explicit* relational evidence. Six types: `tested-by`, `cites`, `informs`, `follows`, `reuses`, `same-family`.
- **Text** (all 760 nodes): titles, summaries, longer documents. Dense, but a weaker, more diffuse signal than a curated edge.
- **Tree edges** (759): *not* proximity evidence. Two siblings are "connected" through their parent by construction — that similarity is uniform across all sibling pairs and therefore carries zero information for ordering. Worse, paths through the tree are *size-biased*: a big subtree would look similar to everything. **Tree edges must be excluded from every similarity kernel below.** They enter only through (a) the definition of groups (lifting), (b) the level at which an edge "votes", and (c) the anchors.

The three traps, named:

- **T1 — sparsity.** At the family level there are 14 edges for up to ~`k(k−1)/2` sibling pairs; at direction level, 12 (plus decayed votes from deeper edges). Most `A^p[i,j]` entries have *zero direct evidence*. Remedy: densification (§5) + text fallback (§7–8).
- **T2 — size imbalance.** A 100-node direction and a 2-node direction will accumulate very different edge counts from the same wiring tendency. Remedy: observed-vs-expected normalization (§3.4).
- **T3 — deep-edge voting.** An edge between two distant *leaves* technically constrains the order at every ancestor of their LCA. Letting one deep edge flip a top-level sector would be visually catastrophic. Remedy: geometric decay of an edge's vote as you go above its LCA (§4.2).

---

## 3. Normalizing link counts between groups

### 3.1 Raw weights

Give every cross-edge a scalar weight, combining multiplicity and type:

```
w(u,v) = Σ_t  α_t · m_t(u,v)
```

where `m_t(u,v)` is the number of type-`t` links between `u` and `v` (usually 0/1) and `α_t` the type weight (§6). Let `E_X` denote the set of cross-edges with at least one endpoint inside group `X`, and define the **lifted observed weight** between two disjoint groups `X`, `Y`:

```
W(X,Y) = Σ_{u∈X, v∈Y} w(u,v)          (call W_XY)
s(X)   = Σ_{Y' ≠ X} W(X,Y')           (cross-strength of X)
W_tot  = Σ_{X<Y} W(X,Y')
p(X)   = s(X)/W_tot
```

All similarity measures below are functions of `W_XY`, `s_X`, `s_Y`, `p_X`, `p_Y`.

### 3.2 The four classic co-occurrence measures

These are exactly the four measures analyzed by **van Eck & Waltman (2009, JASIST 60(8):1635–1651)** — the reference study behind VOSviewer's normalization, and the single most relevant paper for our problem.

| Measure | Formula | Family | Properties |
|---|---|---|---|
| Association strength (AS) | `W_XY / (s_X · s_Y)` | probabilistic | strongest size correction; estimates an *intensity*; **unstable for small counts** |
| Cosine / Salton | `W_XY / √(s_X · s_Y)` | set-theoretic | bounded [0,1]; moderate size correction |
| Jaccard | `W_XY / (s_X + s_Y − W_XY)` | set-theoretic | bounded [0,1]; the only one that punishes *dis*-junction explicitly |
| Inclusion | `W_XY / min(s_X, s_Y)` | set-theoretic | **asymmetric** → unusable for ordering |

Their analysis (theoretically and with simulations): all four are highly correlated for well-populated data; AS has the cleanest probabilistic interpretation (it estimates `P(link | both present)` up to constants) and corrects for size most aggressively, but with few co-occurrences AS is dominated by noise; the set-theoretic measures are more stable in the small-count regime; inclusion's asymmetry is a defect. **For our counts (mostly 0–3 edges per group pair) the raw AS is too noisy to use alone** — this is the quantitative reason we must shrink it toward a text prior (§8).

A useful identity (worth stating because it unifies §3.2 with §3.4):

```
AS_XY = W_XY/(s_X s_Y)   =   (1/W_tot) · R_XY,   where  R_XY = W_XY / E_XY
```

i.e., **association strength is the observed/expected ratio in disguise** (see the configuration null below, where `E_XY = s_X s_Y / W_tot`).

### 3.3 PMI and NPMI (information-theoretic normalization)

With `p_XY = W_XY / W_tot`:

```
PMI(X,Y)  = log [ p_XY / (p_X · p_Y) ]
NPMI(X,Y) = PMI(X,Y) / ( − log p_XY )        ∈ [−1, 1]
```

NPMI (Bouma 2009, *Proceedings of GSCL*, 31–40) fixes PMI's unboundedness and its undefined-at-zero behavior, and is the calibrated choice in collocation extraction. Two problems for us:

- **NPMI systematically favors rare pairs**: when `p_XY → 0⁺` (one edge between two small groups), `−log p_XY` is large, and even a single link scores near +1. With branch sizes spanning 1–100 this *amplifies* exactly the small-branch noise we are trying to remove.
- At `W_XY = 0` it must be clipped to −1 and loses all gradation.

Verdict: use PMI/NPMI only as a *diagnostic* (e.g., to eyeball which pairs are over-represented per edge type); do not feed it to the ordering objective.

### 3.4 Degree-corrected observed-vs-expected (modularity-style)

The configuration-model null: rewire the same weighted stubs at random; the expected weight between groups is

```
E_XY = s_X · s_Y / W_tot
```

(This is precisely the kernel of modularity — Newman & Girvan 2004, *Phys. Rev. E* 69, 026113: `Q ∝ Σ (A_ij − k_i k_j/2m)` — and of the degree-corrected stochastic block model — Karrer & Newman 2011, *Phys. Rev. E* 83, 016107, where `E[w_ij] = θ_i θ_j ω` with `θ_i = k_i/2m`.) From it define:

```
Ratio (lift):        R_XY = (W_XY + ε) / (E_XY + ε)
Residual:            D_XY = W_XY − E_XY
Dice residual:       A_XY = (W_XY − E_XY) / (W_XY + E_XY + ε)
```

The **Dice residual** is our favorite: bounded in (−1, 1], zero-mean under the null, no rare-pair inflation, and behaves like a cosine of the *surplus* linkage. ε ≈ 0.1–0.5 prevents division blowups when both counts are tiny.

**Exact small-count null (optional but recommended for sanity checks):** with counts this small, the analytic null can be evaluated exactly. Treat `s_X` of X's stubs as draws without replacement from `W_tot` stubs, `s_Y` of which belong to Y; `W_XY` is then hypergeometric, and

```
pval = Pr[ Hypergeom(W_tot, s_Y, s_X) ≥ W_XY ],      affinity = 1 − pval   (or −log pval)
```

This is the logic of the **Raup–Crick** index from paleontology (Raup & Crick 1979, *Journal of Paleontology* 53(5):1213–1227), one of the oldest calibrated, size-corrected co-occurrence measures, still standard in ecology (Chase et al. 2011 use it for exactly our problem shape: sparse presence/absence, wildly unequal group sizes). With multi-edges the hypergeometric is an approximation, but at these magnitudes an exact enumeration is trivially affordable.

### 3.5 Smoothing for the small-count regime

Every ratio above is a maximum-likelihood estimate on 0–3 observations. Standard Bayesian smoothing (the IR literature's Lidstone/Jeffreys trick):

```
R̃_XY = (W_XY + κ₀·T_XY·E_XY + ε) / (E_XY + κ₀·E_XY + ε)
```

where `T_XY ∈ [0,1]` is the textual similarity of the two groups (§7) and `κ₀` a pseudo-count multiplier. This is the §8 fusion in one line: **when structure is silent, the ratio collapses toward the text prior instead of toward zero.**

### 3.6 Second-order (shared-neighbor) similarity

With so few direct edges, "X and Y both connect to the same third branch" is valuable proximity evidence — this is the bibliographic-coupling / co-citation insight of science mapping (Kessler 1963, *American Documentation* 14(1):10–25; Small 1973, *JASIS* 24(4):265–269 — both classics; see §6 for how they inform type weights). Group-level version with row-normalized lifted matrix `Ŵ` (`Ŵ_XY = W_XY / s_X`):

```
S2_XY = Σ_Z  Ŵ_XZ · Ŵ_YZ        (then re-normalized as in §3.4)
```

Cost: one `k × k` matrix product per level. Include it — it is the cheapest densification available and requires no hyperparameters.

### 3.7 Recommendation (node- and group-level structural normalization)

- Primary: **Dice residual** `A = (W − E)/(W + E + ε)` with the configuration null, computed per level (§4).
- If an unbounded "pull" is preferred by the ordering objective: **shrunken ratio** `R̃` from §3.5, clipped at ~10.
- Never: raw counts (size bias), inclusion (asymmetric), Pearson correlation (signed; also famously brittle for co-occurrence data — see van Eck & Waltman 2009 for the discussion), NPMI as the driver (rare-pair bias).

---

## 4. Lifting: from leaf edges to ancestor affinities

The heart of the matter: ordering decisions are made at family/direction/hypothesis levels, but 88 of 115 cross edges live deep. We need affinity between *subtrees*, not leaves.

### 4.1 Additive lifting and its fold-consistency

Define the lifted observed weight at internal node `p` with children `c_1…c_k`:

```
W^p[i,j] = Σ { w(u,v) :  u ∈ T_i, v ∈ T_j,  (u,v) ∈ E_cross }
```

**Proposition (fold-consistency).** `W^p[i,j]` depends only on the set of leaf-to-leaf cross pairs `(T_i × T_j) ∩ E_cross`. Collapsing (folding) levels *inside* `T_i` or `T_j` changes neither the leaf set nor the sum. Therefore the *sufficient statistics* of the structural affinity are invariant under fold/unfold; only the cheap renormalizations (`E`, text means, `κ`) adapt. Store the sums, not the matrices.

Proof: immediate, since the sum ranges over an unchanged index set. ∎

This is the single most important design decision for "stays stable when nodes are folded/unfolded": **all structural quantities are additive set-sums over leaf pairs; all normalization is recomputed deterministically from cached aggregates** (per-node: cross-strength, per-neighbor-group sums, mean embedding, PPR vector — see §10).

### 4.2 Which level does an edge vote at? (the LCA rule)

An edge `(u,v)` with `ℓ = LCA(u,v)` separates exactly two children of every ancestor `q` of `ℓ` (including `ℓ` itself, where it separates its own two branches). It is *invisible* above the level where both endpoints fall into the same sector — automatically, because then both are in one child subtree and the §4.1 sum simply never sees it. So:

- At `q = ℓ`: the edge is maximally specific — it directly demands adjacency of two particular children.
- At strict ancestors `q ⊳ ℓ`: it still constrains `q`'s children, but one edge is being spread over a coarser question.

Because of trap T3, weight the vote with a **specificity decay**:

```
contribution of edge (u,v) at level q:   w(u,v) · ρ^{depth(q) − depth(ℓ)},    ρ ∈ [0.5, 0.7]
```

With `ρ = 0.6`: an edge votes with full weight at its own LCA level, 60% at the level above, 36% two levels up. Deep edges (88 of them) then steer the deep orderings strongly and the family level gently — which is exactly the "calm at every level" requirement. Tune `ρ` by the fold-stability/crossing diagnostics of §11.

### 4.3 Fractional counting (do not let hubs manufacture affinity)

A single experiment that cites 10 papers inside one neighbouring subtree would create a large `W_XY` all by itself. The science-mapping fix is **fractional counting** (Perianes-Rodriguez, Waltman & van Eck 2016, *Journal of Informetrics* 10(4):1178–1195): each node spreads its influence over its link partners.

```
W^p_frac[i,j] = Σ_{u ∈ T_i}  ( Σ_{v ∈ T_j} w(u,v) ) / d_j(u)
```

where `d_j(u)` = number of distinct neighbors `u` has inside `T_j`. One node can then contribute at most ~1 per sibling pair, no matter how many parallel links it has. Use this whenever a `cites`-type hub could otherwise dominate a level; at our scale it costs nothing.

### 4.4 Group-level text profiles

For each subtree, cache:

```
emb(X)  = Σ_{u ∈ X} len(u) · e_u / Σ_{u ∈ X} len(u)      (length-weighted mean embedding, then L2-normalized)
T(X,Y)  = max(0, cos(emb(X), emb(Y)))                    ∈ [0,1]
```

Mean-of-embeddings is the standard, extremely stable aggregator; length weighting prevents 2-word titles being outweighed by long summaries. (An alternative profile — TF-IDF term vectors summed per group — is more interpretable in tooltips, but behaves worse for adjacency purposes because lexical overlap is brittle across paraphrase; keep it for explanation, not for ordering.)

### 4.5 Complexity

Let `n` = nodes, `m_c` = cross edges, `h` = tree height (≤ 4 here). Lifting all edges to all levels costs `O(m_c · h)` ≈ 500 operations. Assembling `A^p` at every internal node costs `O(Σ_p k_p²)` ≤ `O(n · k_max)` ≈ 30k cells worst case. Negligible. **The entire affinity layer is `O(n²)` or better everywhere; the binding cost in the whole system is the ordering solver, not this.**

---

## 5. Densification: walk- and kernel-based similarity

Direct edges give `A^p` high precision but ~95% zeros at upper levels. The fix: let similarity spread two or three hops. All classic methods below are evaluated at this scale in the link-prediction literature — most prominently **Liben-Nowell & Kleinberg (2003, CIKM; journal version *JASIST* 58(7):1019–1031, 2007)**, which remains the standard empirical comparison of proximity measures on sparse graphs.

**What graph to diffuse on.** `G_aug` = cross edges (type-weighted, `w(u,v)`) **+ a text-kNN graph** (each node's top `r = 5–10` neighbors by embedding cosine, edge weight `β_text · T(u,v)`, `β_text ≈ 0.3–0.5`). **Tree edges are excluded** (§2): including them makes every sibling pair similar through the parent (uniform, useless) and injects subtree-size artifacts into every kernel. On `G_aug`, the diffusion radius spans related-but-unlinked work — e.g., two hypotheses whose *experiments* cite the same literature get pulled together without any direct edge.

### 5.1 Personalized PageRank (PPR)

Page et al. 1999 (Stanford InfoLab tech. rep. — *classic; not re-verified this session*); personalization as in Haveliwala (2002, *WWW '02*, 517–526).

```
π_u = α_restart · e_u + (1 − α_restart) · π_u P ,    P = row-stochastic(G_aug)
```

`α_restart ≈ 0.15` (the PageRank classic). All-pairs PPR at n = 760: 760 power iterations × `O(|E_aug|)` ≈ 10⁷ flops — milliseconds-to-seconds; even storing the dense 760×770 kernel is 5 MB. Group signatures: `π(X) = mean of π_u over u ∈ X`; group similarity `cos(π(X), π(Y))` — this is the **anchor-vector representation** (§1, `B^p`) in one line, and it is what orientation/flip decisions should consume.

### 5.2 Heat kernel / diffusion maps

Kondor & Lafferty (2002, *ICML*, 315–322) introduced graph diffusion kernels; Coifman & Lafon (2006, *Applied and Computational Harmonic Analysis* 21(1):5–30) the diffusion-map geometry; Kloster & Gleich (2014, *KDD*) show heat-kernel diffusions beat PPR-style diffusion for local community identification in several regimes.

```
L_sym = I − D^(−1/2) · A_aug · D^(−1/2)
K_t   = exp(−t · L_sym)
sim_t(u,v) = K_t(u,v) / √(K_t(u,u) · K_t(v,v))
```

Pick `t` so the diffusion stays *local*: a good target is "most mass remains within one subtree", i.e., `t` ≈ (mean within-subtree hitting time)/2; in practice `t ≈ 0.5–2` with unit-normalized weights, then inspect the mass decay. Full eigendecomposition is `O(n³)` ≈ 4·10⁸ flops at n = 760 — one numpy call, a few seconds, exact.

### 5.3 Katz similarity

Katz (1953, *Psychometrika* 18(1):39–43):

```
S = Σ_{l≥1} β^l A_aug^l = β A_aug (I − β A_aug)^(−1),     0 < β < 1/λ_max(A_aug)
```

Liben-Nowell & Kleinberg found Katz (with low β) the most consistently strong structural predictor among common-neighbors, Adamic–Adar, PPR variants, and short-path counts — the standard empirical endorsement of short-path proximity on sparse graphs. Computation: `n` sparse linear solves, trivial here. **Recommended as the default densifier for the sibling matrices** (simple, one hyperparameter, no eigen machinery).

### 5.4 SimRank — optional, with a caveat

Jeh & Widom (2002, *KDD '02*, 538–543):

```
s(u,v) = C / (|N(u)|·|N(v)|) · Σ_{u'∈N(u), v'∈N(v)} s(u',v'),   s(u,u)=1, C≈0.8
```

SimRank measures *structural context* (are we referenced by similar things) rather than *proximity*. On a graph whose backbone is a tree, SimRank degenerates: siblings are similar because they share a parent, whole subtrees become uniformly similar, and the cross-edge signal drowns. Run it only on `G_aug` (cross + text-kNN), and only as a second diagnostic opinion. **Not recommended as the primary kernel for us.**

### 5.5 What we recommend

1. `S2` (§3.6, 2-hop overlap) — always, it is free.
2. Katz on `G_aug` with `β = 0.6/λ_max` — the default structural densifier.
3. PPR vectors **per node** — not for `A^p`, but as the anchor representation for flips/orientation (`B^p`) and for grouping external ties.
4. Heat kernel instead of Katz if/when a *distance*-like (not *path-count*-like) notion is wanted; the two agree closely at short radii.

---

## 6. Combining the six edge types

### 6.1 Default weights (a-priori, literature-informed)

```
same-family : 1.0    explicit statement of equivalence — the strongest demand for adjacency
follows     : 0.9    sequential work in the same line of inquiry
reuses      : 0.8    shared methods/data/artifacts — strong functional proximity
tested-by   : 0.8    operational hypothesis↔experiment link (curated, content-bearing)
informs     : 0.5    background support, direction unspecified
cites       : 0.3    weakest: a literature citation is diffuse evidence of proximity
```

The low rank of `cites` is not a stylistic choice: Boyack & Klavans (2010, *JASIST* 61(12):2389–2404) showed on 2M+ articles that **direct citation represents research fronts less accurately than co-citation or bibliographic coupling** — i.e., of all citation-like signals, the direct one is the noisiest. The Kessler/Small classics (§3.6) make the same point from 40 years of practice: proximity lives in *shared* references more than direct links. Since we cannot build coupling/co-citation from a 760-node corpus, `cites` gets the smallest weight but is not discarded — every edge still matters at these counts.

### 6.2 Data-driven weights — zero labels needed

Two label-free estimators, both computable from the current dataset in minutes:

1. **Text-agreement estimator.** For each type `t`, compare the mean embedding similarity of its endpoint pairs against the corpus background:
   ```
   γ_t = E[ T(u,v) | (u,v) has type t ] − E[ T(u,v) over random non-tree pairs ]
   α_t ∝ max(0, γ_t)   (then normalize so Σα_t = 6)
   ```
   A type whose endpoints are *also* textually similar is a coherent proximity signal; a type connecting textually unrelated nodes (pure citation bookkeeping) is demoted. This is an unsupervised consistency check between the two evidence channels, in the spirit of science-mapping validation (Boyack, Klavans & Börner 2005, *Scientometrics* 64(3):351–374, compare similarity approaches by agreement with external ground truth; we substitute text for ground truth).
2. **LCA-depth profile.** For each type, tabulate `depth(LCA(u,v))` of its edges. Types concentrated at shallow LCAs are *high-level binders* (they should get weight at upper levels); types concentrated at deep LCAs mostly steer fine-grained order. If a per-type decay is wanted, set `ρ_t` from this profile instead of using the global `ρ` of §4.2.

### 6.3 Multiplex formulations — and why we don't need them

The formal machinery for multi-type networks exists: multislice modularity (Mucha et al. 2010, *Science* 328(5976):876–878) couples per-type graphs through diagonal inter-layer links; the general multilayer formalism is Kivelä et al. 2014 (*Journal of Complex Networks* 2(3):203–271). With **6 types over 115 edges**, per-layer statistics are far too thin for any coupled-spectral machinery to be meaningful; the flat per-type-normalized weighted sum (§3.1 + §6.1) is the statistically honest choice. Revisit multiplex methods only if the graph grows two orders of magnitude.

One multiplex-derived *idea* worth keeping, though: Mucha et al.'s coupling strength `ω` plays the same role as our `ρ` (§4.2) — how strongly evidence propagates across "scales". Their sensitivity analyses support moderate coupling, not maximal — consistent with our `ρ ≈ 0.6`.

---

## 7. Text similarity

### 7.1 Corpus construction (do this first, it matters)

Raw per-node text is heterogeneous (a family has a 4-word title; a document node has pages). Build each node's text as **lifted + fielded**:

```
doc(u) = titles of all ANCESTORS of u  (root first, " > "-joined)
       + own title
       + summary
       + first ~500 words of the attached document(s)
```

Including ancestor titles costs nothing and *massively* disambiguates short leaf titles (an experiment called "Study 2" inherits "Direction X > Hypothesis 3"). Do not stem aggressively; do remove document boilerplate (references, headers) if the documents allow it.

### 7.2 TF-IDF cosine (the interpretable baseline)

Salton & Buckley 1988 (*Information Processing & Management* 24(5):513–523) is the canonical reference for tf·idf weighting (the vector model itself: Salton & McGill 1983 — *classic, not re-verified this session*):

```
tfidf(t,d) = tf(t,d) · log(N / df(t)),      cos_sim(d₁,d₂) = ⟨tfidf₁, tfidf₂⟩ / (‖tfidf₁‖·‖tfidf₂‖)
```

Good for exact-terminology agreement ("Bayesian optimal experimental design"), interpretable in tooltips ("these two hypotheses share the terms …").

### 7.3 BM25 (the strong lexical ranker)

Robertson & Zaragoza 2009 (*Foundations and Trends in Information Retrieval* 3(4):333–389):

```
score(d,q) = Σ_t  IDF(t) · f(t,d)·(k₁+1) / ( f(t,d) + k₁·(1 − b + b·|d|/avgdl) )
IDF(t) = log( 1 + (N − df + 0.5)/(df + 0.5) ),      k₁ ≈ 1.2–2, b ≈ 0.75
```

BM25's term saturation and length normalization fix tf-idf's pathologies (repetition ≠ relevance; long docs ≠ similar docs). Use it if you want a *lexical* kNN list per node — it is the better lexical ranker — but do not use it as the only channel: paraphrase and cross-lingual work is invisible to it.

### 7.4 Dense embeddings (primary channel)

Reimers & Gurevych 2019 (*EMNLP*, arXiv:1908.10084) — Sentence-BERT — established the "embed once, cosine forever" pattern: at n = 760, embedding every `doc(u)` costs seconds with any modern sentence-embedding model (SBERT family, E5/GTE/BGE-class models; pick one and **fix it** for determinism).

**Anisotropy fix (mandatory):** contextual/transformer embeddings occupy a narrow cone of the embedding space, so raw cosines are inflated and poorly separated. Center the embeddings (subtract corpus mean; optionally remove top principal component(s)) — the phenomenon and this standard fix trace to Ethayarajh 2019 (*EMNLP*, arXiv:1909.00512). After centering, use

```
T(u,v) = max(0, cos(ẽ_u, ẽ_v)),        T scaled to [0,1] by corpus statistics if needed
```

Embeddings capture what BM25 cannot: "we test the robustness of the model" ≈ "stress evaluation"; they are the only text channel that works at the *family* level, where fields are described by themes rather than shared vocabulary. (Historical aside: the latent-semantic answer to vocabulary mismatch is Deerwester et al. 1990, *JASIS* 41(6):391–407 — *classic, not re-verified this session* — whose SVD-on-TF-IDF is the cheap non-neural fallback if embeddings are ever unavailable.)

### 7.5 Fusion of text channels

Two text channels (lexical BM25/TF-IDF, dense embedding) can be fused by **Reciprocal Rank Fusion** (Cormack, Clarke & Büttcher, *SIGIR '09*, 758–759):

```
RRF_score(u,v) = Σ_channels 1/(60 + rank_channel(u,v))
```

RRF is rank-based, hence scale-free and robust to the two channels' incomparable score distributions; the paper's striking result is that this trivial formula beats every learned and weighted fusion it was tested against. In practice at 760 nodes, the embedding channel alone is usually sufficient; keep BM25 + RRF as a sanity/diversity check.

---

## 8. Fusing structure and text (the recommended formula)

The two channels have opposite characters: structure is **sparse, high-precision, curated**; text is **dense, medium-precision, diffuse**. The fusion must therefore be confidence-aware: structure should dominate where it exists, text should order everything else.

### 8.1 Scale harmonization

Keep `T ∈ [0,1]` (§7.4). Convert structural evidence to a **dimensionless lift** with the configuration null (§3.4), computed *at the level being ordered* (per §4.2 decay):

```
R^p[i,j] = ( W^p[i,j] + ε ) / ( E^p[i,j] + ε ),     E^p[i,j] = s^p_i · s^p_j / W^p_tot
```

`R ≈ 1` means "as linked as random wiring predicts"; `R = 0` means no evidence; `R = 5` is a strong pull. Clip `R` at `R_max ≈ 10` (one noisy curated edge must not flip a family; boundedness = calmness).

### 8.2 The shrinkage formula (primary recommendation)

```
A^p[i,j] = ( R^p[i,j] + κ_q · T^p[i,j] ) / ( 1 + κ_q )
```

Reading: the text prior is worth `κ_q` pseudo-observations of the lift. Behavior in all regimes:

- **No structural evidence** (`W = 0 → R = ε/(E+ε) ≈ 0`): `A ≈ κ/(1+κ) · T` — a clean, fully text-driven ordering. ✔
- **Strong structure** (`R = 5`, `T = 0.2`): `A ≈ (5 + 0.2κ)/(1+κ)` — structure dominates but text still breaks ties. ✔
- **Both agree** (`R = 4`, `T = 0.8`): `A` large — the pair is glued. ✔
- Symmetric, non-negative, deterministic. ✔

**Adaptive κ by evidence budget.** Levels differ wildly in how much structure they have (root: 14 edges; hypothesis level: dozens). Set

```
κ_q = κ₀ · max( 1,  k_q(k_q−1) / (2·W^q_tot)  ),     κ₀ ≈ 2
```

so text gets *more* authority exactly where structural evidence per sibling pair is scarce — at the top of the tree, where the visual stakes are highest.

Worked check (family level): suppose `k = 8` families, `W_tot = 14`, so `k(k−1)/2 = 28` pairs and ~0.5 weight per pair on average. Then `κ_q ≈ 2·28/14 = 4`: text is worth 4 pseudo-observations — families order mostly by thematic similarity, with the 14 real edges able to overrule text when they are strong. At a hypothesis level with `k = 6` and `W_tot = 30`: `κ_q ≈ 2·max(1, 15/30) = 2` — structure carries roughly a third more weight than at the root. Sensible.

### 8.3 Alternative: additive log-lift (if the ordering solver prefers additive scores)

```
A^p[i,j] = log2( 1 + R^p[i,j] ) + η · T^p[i,j],      η ≈ 0.5–1
```

Mathematically cruder (no confidence weighting) but monotone-equivalent in the structural term and trivially explainable ("+1 bit of surprise"). Keep it as the A/B variant for the solver-level tests of §11.

### 8.4 Assembly at each internal node `p`

1. `W^p[i,j]` ← additive lift with ρ-decay + fractional counting (§4.2–4.3), over type-weighted edges (§3.1, §6.1).
2. Optionally add the second-order term: `W^p ← W^p + ω₂ · S2^p` (`ω₂ ≈ 0.3`), or use Katz-densified node-level weights *before* lifting (§5.3) — do at most one of the two (they are correlated; double-counting inflates single-edge evidence).
3. `E^p`, `R^p` (§3.4, §8.1), clip at 10.
4. `T^p[i,j]` ← cosine of subtree mean embeddings (§4.4).
5. `A^p` ← shrinkage fusion (§8.2). Zero the diagonal. If `A^p` is all-zero (possible at deep, textless levels): fall back to subtree-size order and let the ordering solver's own stability rule apply.
6. `B^p` ← same fusion between each child subtree and each *parent-level sibling sector* (the anchors for flips; use PPR-vector cosine from §5.1 for the far-field part).

---

## 9. What the science-mapping tools actually do

The science-mapping community has spent 40 years on precisely our question — *how should fields/subfields be arranged given sparse links?* — with maps of 10⁴–10⁷ documents. Their pipeline answers are directly transferable; their output geometry (2D Euclidean maps) is not (we serialize to a circle — that is report 02's problem, fed by our matrices).

### 9.1 VOSviewer / the Leiden pipeline (van Eck, Waltman, Noyons)

The technical pipeline, in order (all verified):

1. **Counting** — co-occurrence/citation matrices, full or **fractional** counting (Perianes-Rodriguez et al. 2016, *J. Informetrics* 10(4):1178–1195). → our §4.3.
2. **Normalization** — **association strength** `c_ij/(n_i n_j)` (van Eck & Waltman 2009, *JASIST* 60(8)); the paper explicitly analyzes AS vs cosine vs Jaccard vs inclusion. → our §3.2–3.4 (we use the size-corrected, small-count-safe variants).
3. **Layout** — the VOS/SLV majorization technique (vs. classical MDS in van Eck, Waltman, Dekker & van den Berg 2010, *JASIST* 61(12):2405–2416); unified with clustering as one modularity-style framework in Waltman, van Eck & Noyons 2010 (*J. Informetrics* 4(4):629–635, "A unified approach to mapping and clustering of bibliometric networks"); scalable clustering via the smart local moving algorithm (Waltman & van Eck 2013, *Eur. Phys. J. B* 86:471). → for us the analog of "layout" is circular seriation; their finding that mapping and clustering should optimize *one* objective is the argument for letting our `A^p` feed a single ordering objective per node.
4. **Cluster-level maps** — the standard practice: build document-level similarity, *aggregate to ~500 subfield clusters, lay out the clusters*. Software survey: van Eck & Waltman 2010 (*Scientometrics* 84(2):523–538); book-chapter treatment of the whole pipeline: van Eck & Waltman 2014 ("Visualizing bibliometric networks", in *Measuring Scholarly Impact*, Springer, 285–320). → our §4 lifting is exactly this move, made fold-consistent.
5. **Text-based maps** — when linkage is sparse, VOSviewer maps co-occurring *terms* from titles/abstracts. → our §7 text channel, same rationale.

### 9.2 Boyack & Klavans — maps of science at subfield granularity

- **Mapping the backbone of science** (Boyack, Klavans & Börner 2005, *Scientometrics* 64(3):351–374): compared eight similarity approaches (co-citation × several normalizations, bibliographic coupling, inter-citation …) on 1M+ documents, validating which produces the most accurate, stable field structure. Takeaway for us: normalization choice measurably changes the map at scale — it is worth our §3.4 care — and validation-by-agreement is the right way to choose a measure.
- **Toward a consensus map of science** (Klavans & Boyack 2009, *JASIST* 60(3):455–476): aggregated **20 independently built maps** into a consensus map of ~554 subdisciplines — i.e., *field-level order derived by pooling sparse, heterogeneous evidence*, the direct ancestor of our "lift everything, fuse, then order".
- **Citation-approach accuracy** (Boyack & Klavans 2010, *JASIST* 61(12):2389–2404): direct citation < co-citation ≈ bibliographic coupling for representing research fronts. → our α weights (§6.1) and the primacy of *shared-neighbor* (S2) evidence over direct links.

### 9.3 Börner — tooling and the modular view

Börner's group (Sci2 Tool; *Atlas of Science*, MIT Press 2010 — *book, not re-verified this session*) packaged science mapping as a modular pipeline: data → network extraction (citation, co-authorship, **co-word**) → similarity normalization → clustering → layout. The transferable lesson for reach: keep the affinity layer a swappable module with an explicit contract (our §1), because the evidence types will grow (new edge types, better embeddings) without the ordering layer needing to change. The canonical review of the domain is Börner, Chen & Boyack 2003 (*ARIST* 37:179–255 — *not independently verified this session*); the tool landscape (including who normalizes and who doesn't) is reviewed in Cobo, López-Herrera, Herrera-Viedma & Herrera 2011 (*JASIST* 62(7):1382–1402).

### 9.4 Summary table

| Tool/tradition | Counting | Normalization | Level where order is decided | We copy |
|---|---|---|---|---|
| VOSviewer (Leiden) | full/fractional | association strength | cluster-level map (lifting!) | fractional counting; AS-family null; text fallback |
| Boyack & Klavans | several | compared empirically | 554-subdiscipline consensus | pooling heterogeneous evidence; direct-citation skepticism |
| Börner (Sci2) | citation/co-word | cosine etc. | 2D layout of clusters | modular pipeline; co-word maps when links sparse |
| reach (ours) | typed, fractional, ρ-decayed | Dice residual / shrunken lift | per-node circular seriation of `A^p` | all of the above, plus PPR anchors for flips |

---

## 10. The recommended pipeline, end to end

**Precompute once (on data change):**

```
1. doc(u) for all u        (lifted titles + summary + truncated documents)      §7.1
2. e_u = embed(doc(u)); center (and optionally drop PC1) → ẽ_u                   §7.4
3. T(u,v) = max(0,cos) for all pairs (n² = 578k cosines, < 1 s)                 §7.4
4. w(u,v) = Σ_t α_t·m_t(u,v) on the 115 cross edges                             §3.1, §6.1
5. G_aug = cross edges + top-r text-kNN (r = 5, β_text = 0.4)                   §5
6. PPR vectors π_u (α_restart = 0.15); Katz kernel on G_aug (β = 0.6/λ_max)      §5.1, §5.3
7. Per node cache: cross-strength s(u), per-neighbor subtree sums,
   mean embedding contribution, π_u                                             §4.1
```

**Per internal node `p` (on fold/unfold, from caches):**

```
for each internal p with children c_1..c_k:
    W[i,j]  = Σ over cross edges separating c_i, c_j, with ρ-decay & fractional counting   §4.2–4.3
    E[i,j]  = s_i·s_j / W_tot ;  R = clip((W+ε)/(E+ε), 0, 10)                              §3.4, §8.1
    Tg[i,j] = cos(mean emb(T_i), mean emb(T_j))                                            §4.4
    A[i,j]  = (R[i,j] + κ_q·Tg[i,j]) / (1 + κ_q),   κ_q = 2·max(1, k(k−1)/(2·W_tot))       §8.2
    B[i,Y]  = same fusion of (T_i, parent-sibling sector Y), far-field via cos(π(X), π(Y)) §1, §5.1
emit (A, B, fallback-order-by-size)
```

**Hyperparameter defaults:** `α` per §6.1; `ρ = 0.6`; `ε = 0.25`; `κ₀ = 2`; `R_max = 10`; `r = 5`; `β_text = 0.4`; `ω₂ = 0.3` (or Katz-densify — not both); `α_restart = 0.15`; BM25 `k₁ = 1.5, b = 0.75`; embedding model fixed per release.

**Complexities (n = 760, m_c = 115, m_aug ≈ 4000, h ≤ 4):**

| Step | Cost |
|---|---|
| embeddings | O(n · d_model) — seconds |
| text cosines | O(n² d) ≈ 0.2 GFLOP — < 1 s |
| PPR all-pairs | O(n · m_aug · iters) ≈ 10⁷–10⁸ — seconds |
| Katz all-pairs | O(n · m_aug · iters) — seconds |
| heat kernel (optional) | O(n³) ≈ 4·10⁸ — seconds |
| lifting + all `A^p`, `B^p` | O(m_c·h + Σk_p²) ≈ 10⁴–10⁵ — **microseconds–milliseconds per fold** |

The per-fold recompute (the interactive path) is dominated by the level assemblies — effectively free. The whole affinity layer is small enough to run *inside a `useMemo`* in the reach web app, with the precompute done at build time.

---

## 11. Validation and stability (how to know it worked)

1. **Held-out edge prediction** (the Liben-Nowell & Kleinberg setting): hide 20% of cross edges, rank all non-tree node pairs by fused `A` at the appropriate LCA level, measure AUC/precision@k against three baselines: text-only, structure-only, raw-count structure. The fusion must beat all three; if structure-only wins, `κ₀` is too high; if text-only wins on edge types like `same-family`, the `α_t` weights are wrong.
2. **Downstream objective**: for candidate variants (Dice residual vs log-lift vs AS; ρ ∈ {0.4, 0.6, 0.8}; κ₀ ∈ {1, 2, 4}), run the ordering solver and report **total cross-edge angular length** and **crossing count** of the final radial layout. The affinity matrix is a means; this is the end.
3. **Fold-stability**: compute the full order; fold every subtree at depth ≥ 2; recompute; unfold. Report **Kendall τ** between the family-level and direction-level cyclic orders across fold states. With additive lifting + deterministic renormalization, τ should be ~1 by construction; deviations expose solver nondeterminism (fix with seeded tie-breaking).
4. **Type-weight sanity**: per type, the text-agreement estimator `γ_t` (§6.2) should rank types in roughly the order of §6.1; large inversions mean the dataset's semantics differ from the priors — believe the data.
5. **Zero-evidence audit**: report per level how many sibling pairs have `W > 0` (drives a UI decision: at family level with 14 edges, do not draw cross-edge arcs above a length threshold — the picture is text-ordered there, and pretending otherwise would be dishonest).

---

## 12. References

**Verified this session (via publisher pages, arXiv, ACM DL, or the VOSviewer publication list):**

- Bouma, G. (2009). Normalized (pointwise) mutual information in collocation extraction. *Proceedings of GSCL*, 31–40.
- Boyack, K. W., Klavans, R., & Börner, K. (2005). Mapping the backbone of science. *Scientometrics*, 64(3), 351–374.
- Boyack, K. W., & Klavans, R. (2010). Co-citation analysis, bibliographic coupling, and direct citation: Which citation approach represents the research front most accurately? *JASIST*, 61(12), 2389–2404.
- Cobo, M. J., López-Herrera, A. G., Herrera-Viedma, E., & Herrera, F. (2011). Science mapping software tools: Review, analysis, and cooperative study among tools. *JASIST*, 62(7), 1382–1402.
- Coifman, R. R., & Lafon, S. (2006). Diffusion maps. *Applied and Computational Harmonic Analysis*, 21(1), 5–30.
- Cormack, G. V., Clarke, C. L. A., & Büttcher, S. (2009). Reciprocal rank fusion outperforms Condorcet and individual rank learning methods. *SIGIR '09*, 758–759.
- Ethayarajh, K. (2019). How contextual are contextualized word representations? Comparing the geometry of BERT, ELMo, and GPT-2 embeddings. *EMNLP 2019* (arXiv:1909.00512).
- Haveliwala, T. H. (2002). Topic-sensitive PageRank. *WWW '02*, 517–526.
- Jeh, G., & Widom, J. (2002). SimRank: A measure of structural-context similarity. *KDD '02*, 538–543.
- Karrer, B., & Newman, M. E. J. (2011). Stochastic blockmodels and community structure in networks. *Physical Review E*, 83, 016107.
- Katz, L. (1953). A new status index derived from sociometric analysis. *Psychometrika*, 18(1), 39–43.
- Kivelä, M., Arenas, A., Barthelemy, M., Gleeson, J. P., Moreno, Y., & Porter, M. A. (2014). Multilayer networks. *Journal of Complex Networks*, 2(3), 203–271.
- Klavans, R., & Boyack, K. W. (2009). Toward a consensus map of science. *JASIST*, 60(3), 455–476.
- Kloster, K., & Gleich, D. F. (2014). Heat kernel based community detection. *KDD '14* (arXiv:1403.3148).
- Kondor, R. I., & Lafferty, J. (2002). Diffusion kernels on graphs and other discrete input spaces. *ICML '02*, 315–322.
- Liben-Nowell, D., & Kleinberg, J. (2007). The link-prediction problem for social networks. *JASIST*, 58(7), 1019–1031 (conference version *CIKM '03*).
- Mucha, P. J., Richardson, T., Macon, K., Porter, M. A., & Onnela, J.-P. (2010). Community structure in time-dependent, multiscale, and multiplex networks. *Science*, 328(5976), 876–878.
- Newman, M. E. J., & Girvan, M. (2004). Finding and evaluating community structure in networks. *Physical Review E*, 69, 026113.
- Perianes-Rodriguez, A., Waltman, L., & van Eck, N. J. (2016). Constructing bibliometric networks: A comparison between full and fractional counting. *Journal of Informetrics*, 10(4), 1178–1195.
- Raup, D. M., & Crick, R. E. (1979). Measurement of faunal similarity in paleontology. *Journal of Paleontology*, 53(5), 1213–1227.
- Reimers, N., & Gurevych, I. (2019). Sentence-BERT: Sentence embeddings using Siamese BERT-networks. *EMNLP 2019* (arXiv:1908.10084).
- Robertson, S., & Zaragoza, H. (2009). The probabilistic relevance framework: BM25 and beyond. *Foundations and Trends in Information Retrieval*, 3(4), 333–389.
- Salton, G., & Buckley, C. (1988). Term-weighting approaches in automatic text retrieval. *Information Processing & Management*, 24(5), 513–523.
- van Eck, N. J., & Waltman, L. (2009). How to normalize cooccurrence data? An analysis of some well-known similarity measures. *JASIST*, 60(8), 1635–1651.
- van Eck, N. J., & Waltman, L. (2010). Software survey: VOSviewer, a computer program for bibliometric mapping. *Scientometrics*, 84(2), 523–538.
- van Eck, N. J., Waltman, L., Dekker, R., & van den Berg, J. (2010). A comparison of two techniques for bibliometric mapping: Multidimensional scaling and VOS. *JASIST*, 61(12), 2405–2416.
- van Eck, N. J., & Waltman, L. (2014). Visualizing bibliometric networks. In Y. Ding, R. Rousseau & D. Wolfram (Eds.), *Measuring Scholarly Impact* (pp. 285–320). Springer.
- Waltman, L., & van Eck, N. J. (2013). A smart local moving algorithm for large-scale modularity-based network community detection. *European Physical Journal B*, 86, 471.
- Waltman, L., van Eck, N. J., & Noyons, E. C. M. (2010). A unified approach to mapping and clustering of bibliometric networks. *Journal of Informetrics*, 4(4), 629–635.

**Cited as standard classics / secondary context — NOT independently verified this session (search endpoints were rate-limited/CAPTCHA'd at writing time; metadata from the author's knowledge — treat page numbers as approximate and re-verify before publication):**

- Börner, K. (2010). *Atlas of Science: Modeling and Mapping Science*. MIT Press.
- Börner, K., Chen, C., & Boyack, K. W. (2003). Visualizing knowledge domains. *Annual Review of Information Science and Technology*, 37, 179–255.
- Deerwester, S., Dumais, S. T., Furnas, G. W., Landauer, T. K., & Harshman, R. (1990). Indexing by latent semantic analysis. *JASIS*, 41(6), 391–407.
- Kessler, M. M. (1963). Bibliographic coupling between scientific papers. *American Documentation*, 14(1), 10–25.
- Page, L., Brin, S., Motwani, R., & Winograd, T. (1999). The PageRank citation ranking: Bringing order to the web. Stanford InfoLab Technical Report SIDL-WP-1999-0120.
- Salton, G., & McGill, M. J. (1983). *Introduction to Modern Information Retrieval*. McGraw-Hill.
- Small, H. (1973). Co-citation in the scientific literature: A new measure of the relationship between two documents. *JASIS*, 24(4), 265–269.
- (Optionally, for the ordering-consumer side, not this report's core:) Bar-Joseph, Z., Gifford, D. K., & Jaakkola, T. S. (2001). Fast optimal leaf ordering for hierarchical clustering. *Bioinformatics*, 17(Suppl. 1), S22–S29.

---

## 13. One-paragraph summary of the whole report

Normalize with an observed-vs-expected null (the van Eck & Waltman association-strength family, hardened for tiny counts with the Dice residual), never with raw counts or NPMI. Lift every cross edge to exactly the levels where it carries information — full vote at its LCA, geometric decay above — using additive sums so folding cannot change the evidence, and fractional counting so hubs cannot manufacture affinity. Densify with a 2-hop term plus Katz (or heat kernel) on cross edges + text-kNN, with tree edges excluded everywhere. Weight the six types with the literature-informed defaults (`same-family` > `follows` ≈ `reuses` ≈ `tested-by` > `informs` > `cites`), then check them against the data with the zero-label text-agreement estimator. Compute text similarity from lifted titles + summaries with a fixed, centered sentence-embedding model. Fuse the channels with a confidence-aware shrinkage, `A = (R + κ·T)/(1+κ)` with level-adaptive `κ`, so structure rules where it exists and text orders the (many) silent pairs. Ship `A^p` plus PPR-based anchor vectors `B^p` to the ordering solver, and validate by held-out edge prediction, the downstream crossing/length objective, and Kendall-τ fold stability.
