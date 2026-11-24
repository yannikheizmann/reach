# B21v — Independence review of the B21 recompute (exp-021)

Subject: `audits/scratch-critic/e21_b21_recompute.py` (B21), run output
`audits/scratch-critic/e21_b21_output.txt` (462,882 checks / 0 fails),
report `e21_b21_report.txt`. Reviewer method: full read of B21 (532 lines),
`experiments/exp-021-region-at-d3/reps3.py`, and
`experiments/exp-019-d3-extension/d3mach.py`; then a READ-ONLY independent
re-run of B21's entire verification over all 952 nets (mirroring `main()`
without its file write), plus targeted cross-validation experiments. All
reviewer computations used `PYTHONDONTWRITEBYTECODE=1` and wrote no files.

Reference data: `e21_results_ref.json` is byte-identical (`diff -q`) to the
committed `experiments/exp-021-region-at-d3/results/results.json`.

---

## Item 1 — INDEPENDENCE: **VERIFIED**

**Imports.** B21's imports are exactly `json`, `os`, `sys` (top, lines 25–27),
`fractions.Fraction` (28), `itertools` (29), and `collections.Counter`
(inside `main()`, line 514). No `importlib`, no `sys.path` manipulation, no
`reps3`/`d3mach`/`rp`/`tropics`. The only repo file it opens is
`e21_results_ref.json` (the committed snapshot, used as comparison data) and
it writes only `e21_b21_report.txt`. Confirmed by grep over all
`import`/`from` statements: stdlib only.

**No shared execution path.** Zero code is imported from the repo, so no
execution is shared. Mechanism comparison, B21 vs reps3:

| Aspect | reps3.py (committed pipeline) | B21 (recompute) |
|---|---|---|
| cell/parent structure | `unit_cons3` sign constraints + certified big box + `D3.dim3d` feasibility per parent and per combo (`subset_cells3`) | no cells at all; per-parent interval full-dim test (exact because L1 rows touch disjoint coordinates, asserted loudly at line 369 if violated) |
| pieces | union-find gluing of adjacent cells (one-bit combo pairs + cross-parent one-u-bit, each gated by `dim3d(consA+consB) ∈ {2,3}`), cross-checked by `glue_count3` | distinct affine terms observed at generic samples; each sample's term independently validated by a fresh `forward()` evaluation (`term==f`, 446,698 checks) |
| walls | added when adjacent feasible cells with different terms share the differing form/u plane | one-bit-differing candidate-pattern pairs among samples with different terms (no feasibility solver involved) |
| routing table | enumerate all 2^W patterns, `dim3d` against every cell | patterns read off samples; per-sample verification against the committed table AND committed terms; "table fully hit" coverage check |
| C_s | `subset_cells3`: `dim3d(cons) == 3` per combo | sample witnesses + `poly_dim3` (vertex affine rank) fallback per non-witnessed combo |
| M | `certified_box3`: M0 from pairwise line-feet + triple intersections, M2 from axis intercepts over all kink planes incl. monomial-difference planes | closed-form family restatement `2 + |δ/w| + max intercepts`, cross-checked per net against committed M (952/952) |

These are genuinely different mechanisms with different failure modes: a bug
in `dim3d`, in the gluing/adjacency logic, in `unit_cons3`, in the certified
box, or in the table enumeration would not be reproduced by B21's
sampling/witness logic, and vice versa. Concretely different-derived things
that agree: wall sets (geometrically), terms, pieces, per-parent k_s/C_s
totals, M, and the four ν-class bytesC structure.

**Scope limits (notes, not flaws — inherent to a recompute-against-committed
design):**
- The registered cost models (`ops_net`/`bytes_net`/`ops_region`/
  `bytes_region`/`ops_cells`/`bytes_cells`), the family builders, the
  `canonical_plane` sign rule, and the distinct-nonzero-forms rule are
  restatements of the same registered definitions (necessarily — they are the
  object under test). These checks are transcription-level: they cannot catch
  a wrong registered model itself, only a wrong committed value.
- `masked_forms` is the same mathematical definition as
  `d3mach.masked_forms_direct3` (it *is* the net's semantics), freshly coded;
  crucially, every derived term is additionally validated per-sample against
  an independent fresh forward evaluation, which reps3 does not do per-sample.
- `poly_dim3` shares one design assumption with `dim3d`: both enumerate
  vertices as feasible triple intersections via exact Cramer solves (though
  with differently-written solvers: B21 loops determinant-column replacement;
  d3mach writes explicit cofactors). The *dimension test* differs (vertex
  affine rank vs implicit-equality rank) — see Item 2 for cross-validation.
- B21 counts pieces as distinct terms, not connected components. It therefore
  could not catch a hypothetical committed error that merged two *disconnected
  same-term* pieces. Immaterial here: distinct terms == components for these
  families (A/B: relu(x₁)/relu(x₁+x₂), 2 terms = 2 pieces; C:
  relu(x₁)+relu(x₂), 4 = 4), and the `terms==canonical object` multiset check
  plus the `pieces` count check pin the committed object from both sides.

## Item 2 — SOUNDNESS of the vertex-rank fallback: **VERIFIED**

**Theory.** `poly_dim3(cons)` enumerates all C(n,3) triple intersections,
keeps those satisfying every constraint, and returns the affine rank of the
feasible-point differences (−1 if none). For a *bounded* polyhedron
P = {r·x ≤ c} ⊂ R³: (i) every feasible triple intersection with independent
normals is an extreme point (if p = (q+r)/2 with q,r ∈ P, the three active
constraints force q = r = p), and every extreme point has ≥3 active constraints
with normals spanning R³, so the enumeration returns exactly the vertex set;
(ii) a nonempty bounded polyhedron is the convex hull of its vertices and has
at least one vertex, so empty vertex set ⟺ infeasible (−1 is correct);
(iii) dim P = dim aff(P) = affine rank of vertex differences, and dim P = 3
⟺ nonempty interior (a polytope has nonempty relative interior in its affine
hull). Hence vertex-affine-rank == 3 is an exact test for nonempty interior of
a bounded polytope. The rank computation is exact Gaussian elimination over
Fractions; the Cramer solve is exact.

**The asked edge case.** A full-dimensional bounded polytope with all vertices
on a common plane is impossible: P = conv(V) would then lie in that plane,
contradicting full-dimensionality. Confirmed impossible (this is precisely
why the test is valid for bounded sets). The one real caveat: the test is
invalid for *unbounded* systems (e.g. a full-dim wedge whose only vertices lie
on its base plane would rank 2). This never arises in B21: `cons` always
includes the ±M box (line 406: `cons = list(box) + [...]`), and B21's M is
checked equal to the committed M on all 952 nets, so the box is the certified
box.

**Empirical cross-validation (reviewer-run, read-only).**
- 2,981 random bounded systems (random rational constraints + box, with
  duplicates/redundancy injected): `poly_dim3` vs the repo's `D3.dim3d`
  (None→−1): **0 mismatches**, with the dimension distribution spanning
  {−1: 471, 0: 5, 1: 6, 2: 6, 3: 2493} — i.e. agreement on empty,
  lower-dimensional, and full-dimensional cases alike.
- All 7,090 actual fallback constraint systems arising in the 952-net run
  (box + parent + per-distinct-form sign constraints, for every non-witnessed
  combo): **0 verdict mismatches** vs `dim3d` (18 feasible, 7,072 infeasible).
- The constraint semantics match `subset_cells3` exactly: bit 1 ⇔ form ≥ 0 ⇔
  (−r, bb); bit 0 ⇔ (r, −bb); parent s[i]=1 ⇔ u_i ≥ 0; combos over DISTINCT
  nonzero forms via representative rows (same dedup rule as reps3's
  `distinct_live_forms`).

## Item 3 — BLIND SPOTS: **VERIFIED**

**Combos: can the 8³ grid cause a true combo to count as infeasible? No.**
C_s counts a combo if it is sample-witnessed OR `poly_dim3(cons) == 3`; every
non-witnessed combo goes through the exact fallback (lines 399–417). So the
grid can only ever *fail to witness* — it can never cause an undercount,
because the fallback checks exactly those misses, and it is exact (Item 2).
Sample witnesses are sound by construction (the witness satisfies box — all
samples lie in ±7M/9 ⊂ ±M — parent signs, and form signs by construction);
reviewer cross-check: all witnessed combos had `dim3d == 3` (0 unsound
witnesses). Empirically the fallback is genuinely load-bearing: it fired
7,090 times and recovered **18 feasible combos the grid missed** (0 solver
mismatches), so the "fallback covers exactly the grid misses" claim is
demonstrated, not vacuous.

**Walls: could a wall be missed if no sampled pair differs in exactly one
candidate bit? Structurally no, for these families.** The candidate set is
small (A/B: 3 planes; C: ≤7): the u-plane {x₀ = −δ/w}, the wall(s)
{x₁=0} / {x₁+x₂=0} / {x₂=0}, and ν-tilted form planes. Grid values are
symmetric about 0 (odd multiples of M/9), so wall-straddling partner pairs
exist coordinate-wise; the only obstruction is the tilted-plane bits, which
require a sampled x₀ with |w·x₀ + δ| outside a forbidden interval of
half-width ≤ 2|ν|M/9 (|ν| ≤ 2) around 0 (and, for C, a second interval around
ν·x₂). Since |δ/w| ≤ (M−2)/2 < 7M/9 (from M ≥ 2 + 2|δ/w|), the 8 sampled x₀
values have g = w·x₀ + δ spaced 2|w|M/9 ≥ 2M/9 with total span ≥ 14M/9; each
forbidden interval (width ≤ 4M/9) blocks ≤ 3 of the 8 values, so ≤ 6 are
blocked and ≥ 2 always work — a compatible straddling pair exists for every
(w, δ, ν) in the grid. This wall geometry ({x₁=0}, {x₁+x₂=0}, {x₁=0 ∧
x₂=0} spanning the box) is confirmed against the committed canonical objects
(A: 1 wall {x₁=0}; B: 1 wall {x₁+x₂=0}; C: 2 walls {x₂=0}, {x₁=0}).
Empirically: reviewer recount over all 952 nets found every wall detected with
**≥ 27 witness pairs** (minimum at B (1,−2,−2)); derived wall sets equal the
committed sets geometrically for all 952 nets (0 misses, 0 spurious). Two
further safety properties: samples are excluded when ON any candidate plane
(genericity, so >0 vs ≥0 never matters), and the term is provably constant on
open cells of the candidate arrangement (candidates include all u-planes and
all masked live forms, which determine the term), so a one-bit differing pair
with different terms genuinely certifies the plane as a wall. Note: the
bucketing stores only the first (bit, term) per key, which is conservative —
in adversarial configurations with ≥3 term classes per bucket it could
*miss* (never fabricate) a wall; irrelevant here (≤2 terms per bucket,
≥27 pairs).

Also checked: "committed table fully hit" passed 952/952, so no committed
pattern region lies entirely in unsampled space (outer shell or excluded
planes).

## Item 4 — plane_key comparison: **VERIFIED**

`plane_key` divides (a₁,a₂,a₃,c) by the first nonzero *coefficient* — a
sign-free normalization. Two tuples define the same zero set iff they differ
by a nonzero scalar (a,c) → (λa, λc), and the first-nonzero-coefficient
normalization is identical for λ > 0 and λ < 0, so plane_key is exact
geometric plane identity *including the constant*.

Reviewer property tests: (i) 2,000 random rational planes × 5 scalings each
(λ ∈ {2, −2, 1/3, −7/5, random}): key invariant under every nonzero
scaling — PASS; (ii) 3,000 random distinct planes: zero key collisions among
geometrically distinct planes (same key ⟹ exact scalar multiple, verified).

**Does the comparison still catch a wrong wall?** Yes. B21's derived walls
and the committed walls are compared as *sorted lists of keys*; a derived
wall with a wrong coefficient or constant is a different geometric plane and
produces a different key, so the equality fails (the run had 0 fails, meaning
all 952 derived sets matched). Positive-scaling identification is the
intended equivalence (reps3 canonicalizes sign only, not scale, so committed
and derived representatives of the same plane can carry different scalings —
e.g. B21 derives (0,2,0,0) for A (2,7,2) where the committed object has
(0,1,0,0)); a committed duplicate under scaling would break the list-length
equality and be caught. Independently of wall scaling, the committed table is
verified per-sample: pattern (committed tie convention ≥0 → 1, immaterial
since samples avoid all candidate planes) must be present in the committed
table and its committed piece's term must equal B21's *independently derived*
term (`committed_route_ok`), plus full table coverage — so a wrong committed
table/piece mapping is caught even if wall keys match.

## Item 5 — NUMBERS: **VERIFIED**

Reviewer full re-run (mirror of `main()` minus file writes, read-only):
**0 fails**, totals reproducing the output file exactly.

- **462,882 = 446,698 + 16,184.** Per net: one `term==f` check per generic
  sample (8³ = 512 grid points minus on-candidate-plane exclusions) plus
  exactly **17** row-level checks (M, pieces, W, route_ok,
  committed_route_ok, walls-geometric, terms, opsR, bytesR, table-fully-hit,
  table-size, sum_k, sum_c, bytesC, opsC, opsN, bytesN) — note: the audit
  framing says "~12 row checks"; the correct number is 17. Sample sums per
  family: A 206,592 (avg 506.4/net — 512 minus occasional 64-point plane
  hits), B 180,464 (avg 442.3 — always −64 for the {x₁+x₂=0} diagonal), C
  59,642 (avg 438.5 — −64 diagonal plus occasional extra hits); 206,592 +
  180,464 + 59,642 = 446,698; + 17×952 = 462,882 ✓; matches
  `e21_b21_output.txt` and `e21_b21_report.txt` ("checks 462882 fails 0").
- **952 nets** = 408 (A: 3w × 17δ × 8ν) + 408 (B) + 136 (C: 1w) ✓, matching
  `part{A,B,C}.n` in the reference JSON.
- **ν-class distributions** match the output byte-for-byte: A/B
  {791: 204, 727: 102, 661: 102}, C {1771: 68, 1579: 34, 1381: 34}, and
  204+102+102 = 408, 68+34+34 = 136. The class structure behind the counts
  (reviewer-verified per net): ν > 0 (4 values: 1/2, 1, 3/2, 2) → 791/1771
  (204 = 4·51, 68 = 4·17); ν ∈ {−2, −1/2} (generic negative) → 727/1579
  (102 = 2·51, 34 = 2·17); ν ∈ {0, −1} → 661/1381 (102 = 2·51, 34 = 2·17).
  This is exactly the four-ν-class registration of exp-021 §3.2 / E-021-1
  (positive / generic-negative / ν=0 zero-drop / ν=−1 dupe-merge), with the
  ν=0 and ν=−1 classes coinciding in bytesC totals as the README documents —
  corroborated by sum_k: A/B sum_k = 4 exactly on the ν ∈ {0,−1} nets
  (102) and 5 elsewhere (306); C sum_k = 10 on ν ∈ {0,−1} (34) and 13
  elsewhere (102).

---

## Verdict

**B21 is a genuinely independent, sound recompute.** All five items VERIFIED;
no FLAWs. Minor QUESTIONs (not flaws): (a) the recompute necessarily
restates the registered cost models / builders / canonical-plane rule, so
those comparisons are transcription-level only; (b) `poly_dim3` shares the
"vertices = feasible triple intersections" design assumption with `dim3d`
(both exact-Cramer), though the dimension tests differ and were
cross-validated with 0 mismatches on ~10k systems; (c) pieces-as-distinct-
terms could not catch a merge of disconnected same-term pieces (immaterial
for these families, where terms == components and the multiset/term equality
checks pin the committed object); (d) the audit framing's "~12 row checks" is
actually 17 — totals still reconcile exactly.
