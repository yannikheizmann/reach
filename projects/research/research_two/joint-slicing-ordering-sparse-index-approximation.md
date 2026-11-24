# Joint Slicing, Ordering, and Sparse-Index Approximation of Matrices

## Research question

Given matrices of different sizes, how can we choose same-shaped subcomponents, order them, and assign possibly nonconsecutive integer indices so that a simple function of those indices approximates the components well?

The intended application is compact neural-network weight representation. The immediate mathematical problem concerns arbitrary finite collections of matrices.

**Status:** exploratory formulation and proposed algorithm. The mathematical deductions below are established under their stated assumptions; compression benefits and novelty of the combined method are unvalidated. No experiments accompany this note.

## 1. Joint optimization formulation

Given matrices $W_1,\dots,W_L$, choose:

- A common block shape $h\times w$.
- An admissible slicing scheme $S$, producing blocks $B_1,\dots,B_N$.
- A permutation $\pi$ of the blocks.
- Integer indices $1\le t_1<\dots<t_N\le T$, not necessarily consecutive.
- A predictor $g_\theta:\mathbb{R}\to\mathbb{R}^{h\times w}$.

The approximation is

$$
B_{\pi(i)}\approx g_\theta(t_i).
$$

A general objective is

$$
\min_{h,w,S,\pi,t,\theta}
\sum_{i=1}^{N}\left\|B_{\pi(i)}-g_\theta(t_i)\right\|_F^2
+\lambda C(g_\theta)
+\mu C(S,\pi,t).
$$

The terms penalize reconstruction error, predictor complexity, and layout/index complexity, respectively. The admissible slicing family must be specified: regular tiles, shifted grids, strips, or more general partitions are different search spaces.

Boundary blocks require an explicit policy, such as padding with masks or separately encoded remainders. Padding must not contribute artificial reconstruction error. Any associated metadata or remainder storage must be counted.

For actual compression, a more operational formulation is

$$
\boxed{
\min\;\text{total encoded bits}
\quad\text{subject to reconstruction error}\le\varepsilon.
}
$$

The bit count includes the quantized predictor, block shape and slicing instructions, component-to-index mapping, matrix shapes, and any residuals. Predictor parameter count alone is not a storage measurement.

For neural-network deployment, matrix reconstruction error and network-function error are separate criteria. Small weight error alone does not guarantee preservation of outputs or task performance.

## 2. Why gaps can matter

Consider flattened blocks

$$
b_1=(0,0),\qquad b_2=(1,2),\qquad b_3=(100,200).
$$

No affine function fits these blocks exactly at consecutive indices $1,2,3$, in this or any other ordering. At indices $1,2,101$, however,

$$
g(t)=(t-1,\;2(t-1))
$$

fits them exactly.

**Deduction:** nonuniform indices can simplify the predictor by expressing nonuniform progress along its image.

Two different objects must be distinguished:

- **Geometry:** the path followed in block-value space.
- **Parameterization:** the speed of movement along that path.

Gaps change parameterization. They cannot make noncollinear vectors lie on the image of an affine predictor.

### Information can move into the indices

For distinct integer scalar values $x_i$, assigning $t_i=x_i+c$, with a suitable integer offset $c$, makes the predictor $g(t)=t-c$ exact. Its simplicity does not imply compression: the indices now carry the values. Repeated values require a different construction if indices must be unique.

Consequently, index range, precision, and encoding cost cannot be free. Either bound them explicitly or include their actual description length in the objective.

## 3. Closest identified research

This is a targeted initial literature scan, not an exhaustive novelty audit.

| Work | Relevant location | Connection and distinction |
| --- | --- | --- |
| [NeRN — Learning Neural Representations for Neural Networks](https://arxiv.org/html/2212.13554v2), ICLR 2023 | §3.1, §3.3, Appendix D | Predicts weight kernels from coordinates and reorders kernels to promote smoothness using a traveling-salesman formulation. Explicitly discusses permutation-storage overhead. Does not establish the full joint formulation proposed here. |
| [SBS: Enhancing Parameter-Efficiency of Neural Representations for Neural Networks via Spectral Bias Suppression](https://arxiv.org/html/2509.07373v1), 2025 | §4.2 | Uses unidirectional weight ordering to improve coordinate-based prediction. A close baseline for ordering-based smoothing; not evidence that joint slicing and sparse-index optimization is new. |
| [Permute, Quantize, and Fine-tune: Efficient Compression of Neural Networks](https://arxiv.org/html/2010.15703v3), CVPR 2021 | §3.1–§3.2 | Optimizes grouping through network-preserving permutations and approximates resulting subvectors with codebooks, rather than a continuous curve. |
| [Principal curves in metric spaces and the space of probability measures](https://arxiv.org/html/2505.04168v2) | §2.1, §4 | Fits curves and infers ordering from unordered observations. Provides foundations for the curve-fitting and seriation aspects, not matrix-slicing compression. |
| [Multiple penalized principal curves: analysis and computation](https://arxiv.org/html/1512.05010v2), 2016 version | §2.2, §4 | Penalizes approximation error, curve length, and number of curve components; uses splitting and reconnecting during optimization. Offers a possible extension if a single curve is inappropriate. |

**Literature conclusion:** reordering weights to make a coordinate-based predictor easier to fit is already established. Novelty of the specific combination of value-dependent slicing, sparse integer indices, and total-description-length optimization remains unresolved.

## 4. A joint discrete–continuous algorithmic formulation

The slicing need not be fixed before ordering.

For one candidate shape $h\times w$, enumerate allowed candidate blocks $b$. Each candidate records its source matrix, covered entries, and values. Let $E$ be the set of all original entries, with matrix identity included in each entry's address.

Introduce binary variables

$$
y_{b,t}=\begin{cases}
1,&\text{select candidate block }b\text{ and assign index }t,\\
0,&\text{otherwise},
\end{cases}
\qquad t\in\{1,\dots,T\}.
$$

Require every original entry to be covered exactly once:

$$
\sum_{b:\,e\in b}\sum_{t=1}^{T}y_{b,t}=1
\qquad\text{for every }e\in E.
$$

Require each index to be used at most once:

$$
\sum_b y_{b,t}\le1
\qquad\text{for every }t.
$$

The inequality permits unused indices. For nonempty candidate blocks, exact coverage also prevents selecting the same block twice.

Minimize

$$
\sum_{b,t}y_{b,t}\left\|b-g_\theta(t)\right\|_F^2
+\lambda C(g_\theta)+\mu C(y).
$$

For padded boundary candidates, replace the norm by a masked norm over original entries. Feasibility depends on the candidate family and boundary policy; choose $T$ large enough to accommodate the selected blocks.

This formulation jointly selects blocks and assigns their positions on the predictor curve. The permutation is implicit in the selected indices.

### Proposed alternating solver

1. Enumerate a modest collection of common block shapes and admissible slicing families.
2. Initialize the predictor and a feasible slicing/index assignment.
3. With the predictor fixed, optimize candidate selection and index assignment.
4. With the selection and indices fixed, refit the predictor.
5. Repeat from several initializations.
6. Quantize and serialize each candidate representation; compare actual bytes at matched reconstruction error.

**Subproblem structure:**

- For fixed $g$ and additive selection/index costs, the discrete step is a binary linear optimization problem with exact-cover and index-capacity constraints.
- With slicing fixed as well, additive assignment costs reduce index selection and placement to a minimum-cost matching problem.
- A general compressed-layout cost $C(y)$ need not be additive; the matching reduction does not automatically apply to it.
- Refitting a fixed-basis linear predictor with squared loss is a least-squares problem. Other predictor families can yield nonconvex fitting problems.

**Limitations:** the full joint problem is not claimed to be efficiently globally solvable. Alternating optimization can get stuck in local minima. Even monotonic descent requires each accepted update to improve the same stated objective; surrogate improvements alone are insufficient.

For a first implementation, restrict slicing to regular tiles, grid offsets, and horizontal/vertical strips. Arbitrary groupings can make both optimization and layout encoding prohibitively expensive.

## 5. Approximation difficulty depends on the predictor family

Small distances between neighboring blocks are a useful proxy, not a universal definition of easy approximation.

Widely separated samples on a straight line admit a simple affine predictor with suitable indices. A short but tightly zigzagging path can require many linear pieces. Therefore, a shortest-path ordering need not minimize predictor size or description length.

### A polynomial-predictor lower bound

**Claim — proved under the assumptions below.** For a fixed slicing, flatten the blocks into row vectors $b_i\in\mathbb{R}^d$, where $d=hw$. Form the matrix $X\in\mathbb{R}^{N\times d}$ and center its columns to obtain $X_c$. If

$$
g(t)=a_0+a_1t+\dots+a_pt^p,
\qquad a_k\in\mathbb{R}^d,
$$

then, for unweighted squared Euclidean reconstruction error over complete, unmasked blocks,

$$
\min_{\pi,t,g:\,\deg g\le p}
\sum_i\left\|b_{\pi(i)}-g(t_i)\right\|_2^2
\ge \sum_{j>p}\sigma_j(X_c)^2.
$$

Here the singular values are in nonincreasing order. The bound holds whether indices are consecutive, sparse integers, or arbitrary real numbers.

**Proof.** All predicted vectors lie in the affine subspace

$$
a_0+\operatorname{span}\{a_1,\dots,a_p\},
$$

whose dimension is at most $p$. The least possible squared error of an affine subspace of dimension at most $p$ is the PCA residual $\sum_{j>p}\sigma_j(X_c)^2$. Polynomial-curve predictions are a restricted subset of such approximations, so cannot achieve smaller error. Reordering rows does not change the singular values. $\square$

**Interpretation:** this can cheaply rule out a slicing for a specified polynomial degree and error tolerance, independently of ordering or gaps.

**Caveat:** low affine rank is not sufficient for a good polynomial-curve fit. In particular, the bound can be zero while polynomial/index constraints still prevent an exact fit. It also does not automatically extend to masked, weighted, or function-level network error.

## 6. First discriminating experiment

**Question:** do learned slicing and sparse indices reduce total representation size at a fixed reconstruction error, beyond ordering fixed blocks?

Compare:

1. Fixed slicing, optimized order, consecutive indices.
2. Fixed slicing, optimized order and gaps.
3. Optimized slicing and order, consecutive indices.
4. Optimized slicing, order, and gaps.

Include original-order controls, direct quantization/entropy coding, and vector quantization. Start with affine and small piecewise-linear predictors before introducing a neural predictor.

Use simple structured examples and unstructured controls. Record reconstruction error, serialized bytes broken down by component, conversion cost, and reconstruction cost. For neural-network weights, separately evaluate output error or held-out task performance under a stated criterion.

The experiment should distinguish improvement from:

- Better components produced by slicing.
- Better placement along the curve.
- A more suitable predictor family.
- Information merely transferred into the slicing/index map.

## Working hypothesis

Optimize slicing for simple curve geometry and gaps for simple parameterization, while evaluating their combined description length.

This is a research proposal, not a demonstrated compression method or an established novelty claim.
