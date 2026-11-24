# E17 machinery review (adversarial): exp-017 `tropics.py` vs the previously-validated machinery

Auditor: independent critic subagent (TASK E17). Repo: `/Users/yannikheizmann/github/research`.
Module under review: `experiments/exp-017-tropical-sizes-probe/tropics.py` (388 lines).
Reference machinery: `experiments/exp-014-exact-structure-sizes-e2/run_exp014.py` (`analyze`),
`experiments/exp-002b-trained-state-merging/run_exp002b.py` (`unit_cons_from_state`, `transition`),
`experiments/exp-004-nonidentifiable-pairs/run_exp004.py` (`dim2d`),
`experiments/exp-007-deep-frontier/run_exp007.py` (`deep_path_data`),
`experiments/exp-003-gauge-canonicity/run_exp003.py` (`build_dadd_full`).
Method: line-by-line convention comparison + an exact-arithmetic validation run
(`audits/scratch-critic/e17-check.py`, `e17-check2.py`) covering all 408 nu-family grid nets,
the exp-016 six, and 9 generic probes (n2 ∈ {1..5}, W1 ≠ I, dead rows, zero forms, constant
forms, duplicate rows, b3 ≠ 0, strip/half-plane parents, level-1 zero-form and always-dead units).
No git operations were performed.

## 1. `subset_cells` implements exactly the exp-014 conventions — VERIFIED

Reference (`run_exp014.py:70-105`): forms = machinery `sig2` rows (`:74`); identical nonzero
affine forms deduplicated into `distinct` with `form_index` in first-appearance order
(`:75-85`); zero forms — `r == (0,0) and bb == 0` — excluded, mapped `None` (`:79-80`);
combos enumerated over the k *distinct* forms only, against the reduced sigma
`red_sigma` (`:89-93`); a sign-combination is a cell iff `dim2d(cons) == 2` (`:94`);
zero rows get bit 0 in the realizing path vector (`:97-99`); machinery term =
`outW · masked(sig2)` (`:100-105`), where masking contributes only `s == 1` bits
(`run_exp002b.py:136-142`).

`tropics.py:93-138` (`subset_cells`): dedup map `fidx`/`distinct` in first-appearance order
(`:109-112`); zero-form test `r == (0, 0) and bb == 0` → `rd[j] = None` (`:106-107`) —
identical to `run_exp014.py:79`, and note a *constant nonzero* form (`r==(0,0)`, `bb≠0`) is
correctly KEPT as a distinct form (exercised by D5 row 2 `((0,0),1)` and probes); constraints
built from the reduced/deduped forms `red` (`:114-118`); `dim2d(cons) != 2: continue`
(`:119`); per-cell `bits[j] = None` for zero rows (`:125-127`); weighted term accumulates
only `b == 1` rows, `t += w * form` (`:128-135`) — matching the reference machinery's
masked transition (only `s=1` bits contribute, `run_exp002b.py:136-142`). Parent restriction:
`tropical_box` keeps parents with `dim2d(cons1) == 2` on the given box (`tropics.py:206-210`),
which for `box_cons = rp.box_constraints(2)` is exactly exp-014's `dims1 == 2` parent set
(computed identically in `run_exp007.py:53-56`).

One benign deviation, verified harmless: exp-014's cell `term` is the machinery's level-3
state key (includes the output bias `b3`; `run_exp014.py:105` via `run_exp007.py:68`),
while `subset_cells`'s `term` drops `b3`. `b3` is net-constant, and `glue_count` uses key
*equality* only, so components are identical — confirmed empirically: `f_B == f_regions`
for probes with `b3 = 5, 7, 3` (G1, G5, G8) and for all 421 family nets (0 mismatches).

Empirical cross-check (strongest evidence): `tropical_box(net, SMALL, with_paths=True)` vs
`e14.analyze(net)` agree exactly on per-parent `(cells_all, z_all, paths_s, law_ok)` and on
`f_B == f_regions`, `fd_total == fd_paths` for all 408 grid nets, the six, and all 9 generic
probes — including dead-row nets (D4, D5, G2, G5), duplicate-row nets (G4), zero/constant-form
nets, and a level-1 zero-form unit (G8, duplicated parents).

## 2. `glue_count` criterion and call-site keys — VERIFIED

`glue_count` (`tropics.py:141-165`) is exp-014's gluing verbatim (`run_exp014.py:115-143`):
union-find; pair considered only if `key(ca) != key(cb)` fails (`:158` ↔ `:131`); edge iff
`dim2d(consA + consB)` is 1 or 2 (`:160-161` ↔ `:133-137`); components =
`len({find(a)})` (`:165` ↔ `:143`). Call sites (`tropics.py:235-250`):
- `regions_f` per parent: key `sc[1]["term"]` (f-term) over live cells (`:235-236`);
- `P_B`/`Q_B`: key `term` over J+/J− cells (`:246-247`);
- `ref_B`: key `(sc[1]["termP"], sc[1]["termQ"])` over live cells (`:248-249`) — the joint
  refinement; `termP`/`termQ` are built per live cell from bit==1 rows only with weights
  `wP = outw|J+`, `wQ = -outw|J−` (`:220-234`), and since J+, J− ⊆ live, P and Q are indeed
  affine on every live cell;
- `f_B`: key `term` over live cells (`:250`).
Consistency: `term == termP − termQ` on every live cell (wF = signed outw over live rows,
`:194-196`), and dead rows carry weight 0 in `wAll` (`:197`), matching the machinery's
`outW·masked(sig2)` term. All verified by the empirical sweep above (f_B vs the reference
f_regions across 421 nets).

## 3. `masked_forms_direct` algebra + the `sig2` cross-assert — VERIFIED

Algebra: on a level-1 state s (σ(u_i) = u_i if s_i=1 else 0),
`z_j|s = Σ_{s_i=1} W2[j][i]·(W1[i]·x + b1[i]) + b2[j] = (Σ_{s_i=1} W2[j][i]·W1[i])·x +
(b2[j] + Σ_{s_i=1} W2[j][i]·b1[i])` — exactly what `tropics.py:81-88` computes
(`r0/r1 += w·W1[i][0/1]`, `bb = b2[j] + Σ w·b1[i]`). This is precisely the reference
machinery's own transition: `run_exp002b.py:127-143` builds
`M2[j][k] = Σ_{s_j=1} W[j][i]·M[i][k]`, `v2[j] = b[j] + Σ_{s_j=1} W[j][i]·v[i]` with
`W, b = net.layers[1]` (level-1→2), i.e. the same masked affine forms, used by exp-014
through `levels[1]["sigmas"]` (`run_exp007.py:61-62`, `run_exp003.py:121-138`).
Verified numerically: probe-point identity check (all states × rows × 5 probe points,
exact Fractions) passed on all probed nets.

Cross-assert: `tropical_box` (`tropics.py:178-188`) iterates over every level-1 state
(`pd["dims1"]` holds all 2^n1 states, `run_exp007.py:53-56`), skips only states absent from
`levels[0]["trans"]` — i.e. states the reference machinery does not provide (infeasible on
its standard box, `run_exp003.py:121-127`) — and asserts
`mach == forms_all[s]` for every provided state, where `mach` is the machinery's own `sig2`
rows. Since `state_key` is a faithful serialization (`run_exp002b.py:103-105`), the stored
sigma equals `transition(sigma1, s)` exactly. Mutation tests confirm the semantics:
corrupting the direct form at a machinery-PROVIDED state trips the `AssertionError`;
corrupting one at a machinery-ABSENT state does not (D4: 2/4 states provided —
`u1 = x1+3 ≥ 1 > 0` on [-2,2]², so the `(0,·)` states are absent, exactly the docstring's
"always-active units, e.g. D4's u1" case, `tropics.py:70-74`; G9: 2/4 provided for the
always-dead dual). This is the correct design: absent states are needed on the big box
(D4's big box M=9 reaches `x1 ≤ −3`) and are only available from the direct computation.

## 4. `certified_box` certificate — SOUND (adversarial question answered: no)

The certificate (`tropics.py:277-325`): collect ALL relevant kink lines L = u-lines
(`:294-295`) + live z-lines at every state with `r ≠ (0,0)` (`:296-300`) + P/Q
monomial-difference lines at every state (same `_monomials` family `pruned_hull` uses,
`:301-307`, degenerate differences skipped `:306`); `M2` = max |axis intercept| |c/a_i|
(`:309-314`); `M0` = max |coordinate| over all pairwise intersections of L (`:315-321`);
`M = 2 + M0 + M2` (`:322`); box `[−M, M]²` (`:323-324`).

Adversarial question: can a winning region of a monomial on a parent quadrant have empty
interior inside `[−M,M]²` despite nonempty interior in R²? **No.** Reasoning:

(a) Completeness of L. Every boundary line of any live-composite region is collected:
winning regions in `pruned_hull` are cut by parent u-lines and monomial-difference lines
(the exact lines `:343-351` constrains with); the big-box cells glued by
`P_B/Q_B/ref_B/f_B` are cut by u-lines and live z-lines. So any region W is a polyhedron
whose every constraint's boundary line lies in L.

(b) W has a vertex v. Then v is the intersection of two non-parallel boundary lines of W,
both in L, so `|v|_∞ ≤ M0` (M0 maximizes over ALL pairs of L, a superset). W full-dim ⇒ its
tangent cone at v is 2-dimensional (a {0} tangent cone would force W = {v}), so interior
points of W exist at distance ε from v for arbitrarily small ε; `|q|_∞ ≤ M0 + ε < M`
since `M − M0 = 2 + M2 ≥ 2`. An open ball of radius min(dist(q, ∂W), M − |q|_∞) fits in
W ∩ box.

(c) W has no vertex. A 2-dim polyhedron without vertices has 1-dim lineality, forcing ALL
its constraint normals perpendicular to the lineality direction; hence W is a strip,
half-plane, or plane whose (one or two) boundary lines are in L. Its closest-to-origin
point p lies on a collected line `n·x = c` (or is the origin), and
`|p|_∞ = |c|·max(|n1|,|n2|)/|n|² ≤ |c|/|n| ≤ |c|/max(|n1|,|n2|) ≤ max(|c/n1|,|c/n2|) ≤ M2`
(using max(|n1|,|n2|) ≤ |n| = √(n1²+n2²)). Interior points δ-deep into W near p satisfy
`|q|_∞ ≤ M2 + δ|n| < M` for small δ (the strip has positive width since W is full-dim).
The plane case is trivial. The docstring's "parallel/strip degeneration" (`:283-285`) thus
covers exactly the half-plane as the one-sided limit, with the same M2 bound.

(d) The +2 slack. Any anchored point (vertex at ≤ M0, or strip/half-plane anchor at ≤ M2)
is ≥ 2 in ∞-norm from the box boundary (`M − M0 = 2 + M2`, `M − M2 = 2 + M0`), leaving
room for an open ball around a slightly-interior point; since `dim2d` is exact
(Fractions, vertex enumeration + implicit-equality rank, `run_exp004.py:36-63`), any
nonempty interior flips the dimension to 2 — no tolerance issues. (Any positive slack would
suffice for pure nonemptiness; +2 also covers the gluing-face argument below.)

(e) No spurious regions and preserved gluing. The box cannot create full-dim regions
(box ∩ W ⊆ W, so interior(box ∩ W) ⊆ interior(W)). And gluing is preserved: a dim-1 shared
face of two adjacent cells lies on a collected line; its bounded endpoints are pairwise
intersections of collected lines (≤ M0, hence the whole segment ⊆ box by convexity), a ray
has its bounded endpoint at such an intersection, and a full line has its closest point
within M2 — so `dim2d(consA + consB) ∈ {1,2}` on the box exactly when in R². Hence
P_B/Q_B/ref_B/f_B and `pruned_hull` survivors on the certified box equal the R² quantities.

Empirical stress: for all 408 grid nets, the six, and all 9 generic probes, the certified
box and a ~(100·M + 10⁴) box agree on P_B, Q_B, ref_B, f_B, per-parent live structure, and
pruned_hull survivor lists (0 mismatches); parallel-line/strip-parent probes (G2, G3)
specifically exercised the no-vertex degenerations.

**Scope caveat (ties to item 5):** the completeness of L in step (a) rests on the u-line
collection covering all level-1 rows, which holds only for n1 = 2 (see below).

## 5. Family hard-coding sweep — ONE width hard-code found (reported; not a hole within the declared family)

- **`tropics.py:294` — `for i in range(2):`** in `certified_box`: u-lines are collected
  only for the first two level-1 rows. This is the ONLY width hard-code in the module
  (everything else uses `net.sizes`, grep-verified: lines 78-215, 287-290). It is exact
  within the declared universe — the module docstring scopes it to "[2, 2, n2, 1]"
  (`tropics.py:3`), the 408 grid nets are `[2,2,3,1]` (`run_exp013.py:39`) and the six are
  `[2,2,n2,1]` (`run_exp016.py:57`) — but it makes the module **silently wrong for n1 ≥ 3**,
  with no guard or assertion.
  **Concrete instance** (demonstrated, exact arithmetic): net `[2,3,1,1]` with
  `W1 = [[1,0],[0,1],[1,1]]`, `b1 = (0,0,−500)`, `W2 = [[0,0,1]]`, `b2 = (500)`,
  `outw = (1)` (so u3-line at `x1+x2 = 500`, z1 = σ(u3)+500). `certified_box` misses the
  u3-line (row 2) and returns **M = 2**; `tropical_box` on that box gives **P_B = 1**, while
  boxes of ±2000 and ±10⁶ give **P_B = 2** — the true P_R² (P = 500 on `{x1+x2 ≤ 500}`,
  P = x1+x2 beyond; the far half-plane region's only boundary line is the uncollected
  u3-line, so no M0/M2 anchor exists). No error is raised; notably the small-box machinery
  mirror vs exp-014 *passes* even for this net (the conventions themselves are n1-generic),
  isolating the defect to `certified_box`. The one-line fix
  (`for i in range(net.sizes[1])`) yields M = 1002 and P_B = 2, matching the large boxes.
  Grading: reported as a **declared-scope boundary with a demonstrated out-of-family silent
  failure**, not a FLAW — the module claims only `[2,2,n2,1]` and every registered consumer
  (408 grid + six) is in-family. If the module is ever reused at n1 ≥ 3, this line must be
  fixed first.
- No nu/delta/w values or sign assumptions in the module: J+/J−/live/dead are derived from
  `outw` signs (`tropics.py:189-197, 289-291`); there is no assumption that a given row is
  positive, that `f = σ(x2)` (that is a runner-level family *check*,
  `run_exp017.py:231-232`, not a module assumption), and no pruning tied to 3 rows.
- Claimed genericity verified empirically: n2 ∈ {1,2,3,4,5} probes (G7 n2=1; D1/D4/D5/G3/G6
  n2=2; grid/D3/G1/G4/G8 n2=3; G2 n2=4; G5 n2=5), W1 ≠ I (G1, G5, G8, G9), dead rows,
  zero forms, constant nonzero forms, duplicate forms, b3 ≠ 0 — all agree with exp-014 and
  are certificate-stable. `hull2d_vertices` (`:357-388`) is general gift wrapping despite
  the "≤ 4 points" docstring. Input dimension 2 and a single output row are baked in
  (`run_exp004.py:36-63` is 2-D; `net.layers[2][0][0]` at `tropics.py:56`) — both declared
  and true of the entire framework.
- Minor notes (no action): `subset_cells`' `weights.get(j, F(0))` (`:132`) would silently
  zero-weight a row missing from the weights dict — all call sites pass complete dicts;
  `with_paths=True` compares machinery paths (computed on the standard box,
  `run_exp007.py:46`) against cells on the *passed* box, so it presumes
  `box_cons = rp.box_constraints` — the runner always satisfies this
  (`run_exp017.py:62,178,180`, big box uses `with_paths=False`).

## Empirical validation summary (audits/scratch-critic/e17-check.py, e17-check2.py)

- 408 grid + 6 six + 11 generic probes: `tropical_box(small)` ≡ `e14.analyze` on per-parent
  (cells, z, paths, law) and global (f_B ≡ f_regions, fd_total ≡ fd_paths): 0 mismatches.
- Certificate: certified box ≡ ~(100×M + 10⁴) box on P_B/Q_B/ref_B/f_B, per-parent live
  structure, pruned_hull survivors: 0 mismatches (421 nets).
- Algebra probe-point identity: passes on all probed nets/states/rows.
- Mutation tests: sig2 assert fires exactly on machinery-provided states.
- n1=3 instance: certified M=2 → P_B=1 vs true 2 (silent); one-line fix confirmed.
- Runtime ~46 s total, exact Fractions, CPU-only.

VERDICT: verified — subset_cells/glue_count/termP-termQ keys and masked_forms_direct mirror exp-014's conventions exactly (cross-checked on all 408 grid nets, the six, and generic probes), the sig2 cross-assert covers every machinery-provided state and fires correctly, and the certified-box argument is sound (vertex-within-M0 / no-vertex-closest-point-within-M2 / +2 slack, empirically stress-checked against ~100× boxes); one family hard-code reported: certified_box's `range(2)` u-line collection (tropics.py:294) is silently wrong for n1>2 nets (concrete instance: M=2 gives P_B=1 vs true 2) but is within the module's declared [2,2,n2,1] universe and all registered uses.
