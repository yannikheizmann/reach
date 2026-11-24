# WP-PW3 — the orderer formalized + the greedy-vs-optimized gap (H036 P-W3) — note (no run: the datum is banked in P-W1's registered record)

P-W3 is the formalization leg of the H036 lane (USER ADDENDUM
2026-11-23, binding): "ordering formalized, greedy-vs-optimized
gap". The gap MEASUREMENT is the registered P-W1 datum (audits/
wp-pw1-weight-curve/results-pw1.json, bars.B3, commit d0ed75d —
recomputed twice byte-identical, 412 checks 0 fails); this note
supplies the formal object and records the law. No new compute:
every number cited below is from the registered run.

## 1. The ordering problem (formal)

Given n slices s_1 … s_n ∈ ℝ^m (arm S: the net's scalar weights
and biases, m = 1; arm C: per-layer weight-matrix columns, m =
layer width) and the distance d = L1 (the declared metric — exact
rational on the value path), the orderer must choose a permutation
π minimizing the open path length

    L(π) = Σ_{i=1}^{n-1} d(s_{π(i)}, s_{π(i+1)}).

This is the SHORTEST-HAMILTONIAN-PATH instance on the complete
graph with edge weights d (the open TSP). The scheme's step 2
("order") is exactly this problem; the scheme's accounting (P-W1)
charges ⌈log₂(n!)⌉/8 bytes to transmit π when it is a chosen
(per-net) object.

## 2. The scalar case is CLOSED-FORM (theorem)

**Theorem (scalar optimality of the sort).** For m = 1 and any
metric d, every permutation satisfies L(π) ≥ max_i s_i − min_i s_i
(the RANGE), and the sorted order attains L = range exactly.

*Proof.* The path visits both the maximum and the minimum points;
travelling between them along the path accumulates at least their
distance by the triangle inequality, so L(π) ≥ range. The sorted
order visits the points in monotone order, so its consecutive
distances sum telescopically to exactly max − min. ∎

So for arm S the orderer is NOT a search problem: the optimum is
the sort, computable in O(n log n). The all-starts greedy
nearest-neighbor heuristic MEASURED on the corpus equals this
optimum on every net (below), but the theorem needs only the sort.
(The P-W1 executor asserts the range bound in-run and
cross-checks brute force n ≤ 5 against the sorted route in the
smoke battery.)

## 3. The vector case: exact algorithms, measured gap

For m > 1 the problem is the open TSP (NP-hard by the standard
TSP reduction). The P-W1 executor implements exact brute force
(n ≤ 6) and Held–Karp (n ≤ 14; smoke-checked against brute force
on a 5-point instance), and the all-starts greedy heuristic. The
corpus's column counts are tiny (per-layer n_ℓ ≤ 4), so exact is
free.

**The recorded gap law (the registered P-W1 datum):** on ALL 45
corpus nets, BOTH granularities, greedy = exact optimum — the gap
ratio L_greedy/L_opt is exactly 1.0 in all 90 instances (arm S:
45/45; arm C: 45/45). **"Greedy suffices" — recorded either way,
per the addendum, and the measured answer is that ordering EFFORT
buys zero path length at toy scale.**

## 4. Consequence for the scheme (the lane's synthesis)

At toy scale the orderer is a solved object: closed form on
scalars (§2), exact-for-free on tiny columns (§3). The gap datum
therefore REDIRECTS the scheme's failure to its true locus: the
ordering freedom contributes ZERO path-length or byte improvement
(bars B3: bytes_greedy = bytes_opt on every net), while its
transmission cost — ⌈log₂(n!)⌉/8 = 7–11 bytes at n = 19–25 — is
what kills the scheme against the entropy floor (P-W1 B1, 0/45).
The one real structure the ordering axis exposes (the sorted/
quantile mechanism, P-W1 B2; surviving canonicalization at 10/11,
P-W2) is exactly the structure that is NOT cheaply transmittable:
decoder-side sorting of undecoded values is circular. The
formalizer's conclusion: at toy scale, slice → order → fit g →
restore is dead on every measured axis, and the orderer — the
lane's one candidate for a formal novel object — closes as a
theorem-plus-datum, not an open question.

## 5. Scale-up statement (queued, not fired)

At real-net scale (thousands of slices per net), the gap question
REOPENS as a genuine one: greedy vs optimized on large open-TSP
instances over high-dimensional column points is a real algorithmic
question, and the permutation charge grows only as O(n log n) bits
against payloads that grow as O(n). The lane's second axis (the
H036 record's real-net scale-up) is QUEUED on real-corpus
availability; no scale-up claim is made from the toy corpus.
