# MF-2 — Seriation/ordering under a total-description objective

**Mother-formulation note 2 (USER LINK DIRECTIVE 2026-11-22).
Status: scalar case PROVED (elementary) + greedy-sufficiency
MEASURED (90/90 toy instances, P-W3); vector case OPEN.
Domain-independent pure mathematics.**

## Setting

Given blocks b_1, …, b_N (points in a shared space) and a
predictor + residual coder, choose the ordering π to minimize
the TOTAL DESCRIPTION of the ordered sequence — the fit, the
residuals, and (the term classical seriation never prices) the
cost of TRANSMITTING π itself.

## The scalar case (PROVED; the P-W3 core, restated generally)

For scalars s_1, …, s_N and the open-path cost
C(π) = Σ_{i=1}^{N−1} |s_{π(i+1)} − s_{π(i)}|:

  min_π C(π) = max(s) − min(s), attained by the sorted order.

Proof: any ordering visits both the minimum and the maximum;
the total path length between those two visits is ≥ their
distance, and every other leg is nonnegative. The sorted
traversal connects them monotonically, spending exactly
max − min. ∎ (P-W3 formalized this as the orderer's open-TSP
instance on L1 slice distances and proved the scalar case
closed-form; the range bound is attained by sorting.)

**Greedy-sufficiency (MEASURED, not claimed as a theorem):** at
toy scale the nearest-neighbor greedy orderer attained the exact
optimum in all 90 instances (L_greedy/L_opt = 1.0 exactly) —
"greedy suffices; ordering effort buys zero bytes" (P-W3's
recorded law, frozen datum). Nearest-neighbor is NOT an
open-TSP-optimal heuristic in general vector spaces; the
vector case's complexity is the classical open-TSP NP-hardness
and is not re-litigated here.

## The total-description relocation (the measured content)

Under a TOTAL-description objective the ordering question
RELOCATES: the mathematically interesting orders are exactly the
ones whose transmission is problematic. The three regimes,
all measured (H036/P-W1..P-W3, frozen records):

1. **Carried (chosen) orders die at the permutation wall:** the
   order alone costs ⌈log₂(N!)⌉ bits (the information-theoretic
   price of a permutation, classical) — at toy scale 7–11 bytes,
   meeting the entire entropy floor by itself (P-W1: 0/45).
2. **Free canonical orders are curve-neutral:** the
   lexicographic order's fit quality is the canonical floor's
   (P-W2: median ratio 1.0 on nonconstant nets; apparent gains
   are pure dead-unit deletion).
3. **The sorted free order is the position-blind variant:** the
   sort costs ~nothing to transmit, the sequence becomes a
   function of its index BY CONSTRUCTION, and the information
   moves into the values — whose honest price is the gap-entropy
   (MF-3's corollary; the P-Q baseline).

**Open (first-class):** do there exist orderings that are BOTH
cheap to transmit AND curve-revealing — the joint half of the
mother-formulation (H038's empirical entry). No such family is
known in the scanned literature (2026-11-22 scan, the H038
registration); MF-1 bounds what any of them can achieve on the
fit side.

**Subsumption check (2026-11-22, batch note):** the apparent
middle class — sort by a TRANSMITTED projection (order π_u:
b·u nondecreasing, cost L(u) bits ≪ ⌈log₂ N!⌉; the natural
cheap-and-maybe-revealing family between carried and canonical
orders) — is subsumed by the standing screens, not a new axis:
its fit side is bounded by the SAME MF-1 PCA tail (any degree-p
index-fit, at any ordering, errors ≥ Σ_{j>p} σ_j²), and L(u)
enters the same total-bits accounting that P-J38 measured as
G0-dominated at toy scale. The H038 real-net leg's SVD
certificate therefore already prices this family: a rank-1-ish
covariance with tail small enough to amortize L(u) is exactly
what the screen tests. Recorded so it is not re-derived.

## Nearest works + exact deltas (≥3, §29 rule 17)

1. **Classical seriation / the Robinson problem** (Robinson
   1951; the anti-Robinson/seriation literature): owns
   "permute objects to place similar ones adjacent". Delta:
   classical seriation minimizes an adjacency criterion with
   the order as the OUTPUT; the mother-formulation prices the
   order as a TRANSMITTED OBJECT, which kills the carried-order
   regime structurally (P-W1's wall).
2. **Open TSP / shortest Hamiltonian path** (classical
   NP-hardness; the doc's TSP instance): owns the vector-case
   complexity of the pure-fit ordering. Delta: same relocation
   as (1) — the total-description objective makes the
   permutation cost a first-class term, changing which orders
   are viable rather than only which is optimal.
3. **Principal curves** (Hastie–Stuetzle 1989; the penalized
   principal-curve line the doc cites — arXiv 2505.04168
   "Principal curves in metric spaces and the space of
   probability measures" (Warren/Afanassiev/Kobayashi/Kim/
   Schiebinger, math.ST; seriation connection explicit in its
   abstract) and 1512.05010 "Multiple penalized principal
   curves: analysis and computation" (Kirov–Slepčev) — BOTH
   VERIFIED FIRST-HAND 2026-11-22: titles, authors, abstracts
   checked against the doc's claims; the debt is discharged): a
   smooth curve through points with free correspondence — the
   estimation-method cousin of the fit-side. Delta: no
   transmission-cost term, no total-bits objective.
4. **In-house frozen records** (P-W1/P-W2/P-W3): the measured
   laws above, toy scale, honest bars.

**Verdict: classical components (seriation, open TSP, principal
curves, permutation-coding cost); the measured contribution is
the relocation — under honest total-description accounting the
ordering axis degenerates into the three regimes above.**
