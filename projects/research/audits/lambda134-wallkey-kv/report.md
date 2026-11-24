# λ134 — WALL-KEY κ_v: the exact parameter-side functional-wall census (unit 150, wave-7 candidate C-2)

**Status: LANDED (2026-11-21) — BAR-EXACT-KEY FIRES at 100.000% (8,821/8,821
per-wall functional-set agreement, zero mismatches); BAR-CHEAP fires (ratio
0.0142); F1 clean (856/856); F2 = 0. The availability caveat DISSOLVES.**
**Date opened: 2026-11-21. Spec basis: `audits/lambda133-creative-candidates/report.md` §C-2 (frozen) + the ORCHESTRATOR ADJUDICATION at its end (BINDING corrections/gates). Lane: λ134, unit 150.**

---

## 0. BINDING GATES (inherited from the λ133 adjudication — read before anything else)

1. **First-hand-read gate (FIRST TASK, before any novelty-bearing prose):** full-text first-hand
   engagement of the two flagged adjacent works — **arXiv:2607.07778** ("A law of robustness for
   two-layer neural networks with arbitrary weights") and **arXiv:2609.32695** ("Affine Geometry of
   Gaussian ReLU Networks via Conditional Kac-Rice Formulas") — via `https://arxiv.org/html/<id>v1`.
   A dated δ-facts layer goes into this report BEFORE any prose that touches novelty. Per the λ133
   pre-scan's expectations (TO BE VERIFIED FIRST-HAND, NOT ASSUMED): 2607.07778 uses
   k(f) := the number of DISTINCT KINK HYPERPLANES as a parameterization-independent complexity
   measure for BOUNDS — an analytic input, no computation route needed; 2609.32695 is EXPECTATIONAL
   Kac-Rice counting at init — no exact per-net decision procedure, no census validation, no
   cost-key join. The orchestrator adjudicates the δ-facts.
2. **Compute policy:** minutes-scale only, nice 19; the exp-039 integrity sweep is running as HEAVY
   SERIAL (do not touch it); λ94 is another minutes-scale lane; the cap is 2 — this lane is the
   second slot.
3. **Discipline:** exact Fractions everywhere; never import probe_l92.py or l78-fg-p1-verify2.py
   (stateful module-level execution); never import the λ128 lane's code as the verification engine —
   the segment-machinery LINEAGE is copied verbatim with provenance into this lane's own probe file;
   validation is against the FROZEN census records. Read-only EXCEPT
   `audits/lambda134-wallkey-kv/`. Targeted `git add` only. Incremental commits (prefix
   "λ134 wallkey:"), push every commit.

---

## 1. THE OBJECT (frozen from λ133 C-2)

**κ_v(N) := the functional-wall count of N computed EXACTLY from the parameters alone**, by 1D
piecewise-affine analysis:

- enumerate the candidate kink lines — the L1 unit walls; the per-L1-state reader mask lines (the
  λ128 `reader_lines` inventory);
- clip each to the certified box;
- decide per line whether the jump of f across it is nonzero somewhere, by exact per-subsegment
  affine analysis along the line. The jump of f across a wall = Σ_j outw_j × the jump of g_j; each
  reader term is decided per constant-L1-state subsegment by exact rational affine algebra — the
  λ128 KVis/segment machinery's lineage, extended from per-reader visibility to the f-level
  aggregated jump, handling reader masking, cross-reader cancellation, and coincident-wall
  aggregation EXACTLY.

**Claims:**
- (i) n_functional WITHOUT the census — an exact PARAMETER-side decision procedure (not a
  statistical feature — the λ131 constraint);
- (ii) a parameter-side-available cost key: λ131's near-sufficient key (n_functional, c) at
  R² 0.9728/0.9760 loses its availability caveat if κ_v matches;
- (iii) the census-incomplete stratum's status (the 1,067 box_exceeds_certified nets: does κ_v
  decide them where the census machinery was rescued?).

**Scope:** the 8,821-net clean denominator (frozen census records carry BOTH the params and the
per-wall functional flags — the validation join is fully frozen, verified first-hand by the
orchestrator); architecture [2,2,2,1]; exact Fractions; the census's own functionality semantics
(base_rate_census.py l.400–460: functional ⟺ ∃ subsegment with nonzero sides_jump) read and
declared verbatim as the target definition.

**NO stream builder is needed — structurally moot (declared): the frozen census records carry the
parameters; build_params() is never called; the SINGLE-CALL rule is vacuously satisfied.**

## 2. MECHANISM (grounded, frozen)

- λ131: n_functional alone R² ≈ 0.972808 against c_geo (the adjudicated near-sufficient cost key)
  but is CENSUS-side — "the wall census is the price of the near-sufficient key"; every
  parameter-side STATISTICAL feature ≤ 0.4416. The unexplored route: an exact DECISION computation
  from parameters.
- λ128: the 1D segment analysis machinery (wall parametrization, clip intervals, ≤3-piece affine
  sign analysis per crossing, purity/masking tests) is machine-verified at stream scale (26,952
  instances, 0 corroboration failures) — same architecture, same pinned stream as the census
  universe.
- The census's per-wall functionality (base_rate_census.py l.417–441) is itself a sampled-decidable
  version of exactly this 1D jump question (5 points per subsegment of an affine-per-subsegment jump
  function — exact for affine jumps; "anomalous" subsegments are where its routing failed, NOT
  where the mathematics is undecidable).
- κ_v's construction: candidate-line inventory; dedup by exact normalized (a,b,c); jump aggregation
  with cancellation/coincidence handling.

## 3. PROBE SPEC (L0–L3, frozen)

- **L0 (seconds): semantics pin** — copy the census's sides_jump/functional definitions VERBATIM
  from `audits/lambda105-census-base-rate/base_rate_census.py` (l.400–460 area) as the target
  definition; declare κ_v's construction (candidate-line inventory, dedup by exact normalized
  (a,b,c), jump aggregation with cancellation/coincidence handling). The census's functionality is:
  functional ⟺ ∃ subsegment with nonzero sides_jump (its 5-point sampling is exact for
  affine-per-subsegment jumps; "anomalous" subsegments are routing failures, not mathematical
  undecidability).
- **L1 (seconds): pilot on the first 100 denominator nets in net-id order** — κ_v per net vs the
  stored n_functional AND the per-wall functional sets (per-wall join, not just counts); project the
  full cost.
- **L2 (minutes): the full 8,821-net join** — every mismatch recorded per net and classified
  (definitional artifact vs machinery gap).
- **L3 (seconds): the cost datum on a declared 300-net subsample** — κ_v wall-clock vs the frozen
  census_seconds column.

## 4. FROZEN BARS (pre-committed; read exactly as frozen)

- **BAR-EXACT-KEY:** per-wall functional-set exact agreement on ≥ 99% of the 8,821 nets (count
  agreement ≥ 99.5%) AND every mismatch classified to a named definitional artifact — the
  availability caveat DISSOLVES (the cost key is parameter-side-exact).
- **BAR-NOT-KEY:** per-wall agreement < 95% OR ≥ 5% unclassifiable mismatches — κ_v is NOT the
  census's key (the caveat STANDS as a measured negative: a real boundary on the 1D machinery).
- **BAR-CHEAP (secondary, non-gating if BAR-EXACT-KEY fires):** median κ_v cost ≤ 0.25× median
  census_seconds on the subsample.
- **Third zone (95–99%):** graded reporting, no elevation — declared.

## 5. FALSIFIERS (frozen)

- **F1:** any κ_v-computed jump disagreeing with a direct exact f-evaluation spot-check (5-point
  per-subsegment, the census's own semantics) on a declared 20-net audit subsample — **KILL**.
- **F2:** a net where κ_v's candidate inventory misses a census-functional wall (a missing line
  family) — recorded per net, feeds BAR-NOT-KEY.
- **F3:** floats anywhere in the decision path — **KILL**; Fractions only.

## 6. COST + FALLBACK (frozen)

- Pilot seconds; full ≤ 20 CPU-min.
- **Declared fallback:** if the 100-net pilot projects > 20 CPU-min, run the stratified 2,000-net
  subsample (by n_functional value + class) and report as SUBSAMPLE-GRADE, never silently full.
- Minutes-scale only, nice 19; coexistence with the heavy-serial sweep is within policy.

## 7. FIRST-HAND-READ GATES (declared; discharged in §8 before any novelty-bearing prose)

- arXiv:2607.07778 and arXiv:2609.32695, full text, δ-facts dated layer below — each: what ITS
  object is, what it claims, and the precise deltas from κ_v. The orchestrator adjudicates.

## 8. δ-FACTS LAYER (first-hand reads — discharged 2026-11-21 BEFORE any novelty-bearing prose)

**Method:** full text of both papers fetched and read first-hand via
`https://arxiv.org/html/2607.07778v1` and `https://arxiv.org/html/2609.32695v1` (full saved
transcripts in this lane's session; abstracts, main results, proof overviews, numerical-check
sections, and appendix structures all read; keyword sweeps for computation-route content performed
on both). The λ133 pre-scan's expectations are **VERIFIED first-hand below, with nuances recorded**.

### 8.1 arXiv:2607.07778 — Shmalo, "A law of robustness for two-layer neural networks with arbitrary weights" (Jul 2026, cs.LG)

**ITS object.** A proof of the Bubeck–Li–Nagaraj conjecture (a "law of robustness") for two-layer
networks with **arbitrary (unbounded) weights** and any continuous piecewise-linear activation,
up to one logarithmic factor, on data drawn from 𝕊^{d−1} (d≥3) or N(0, I_d/d): any width-m
two-layer network fitting n noisy labels ε below the noise floor must have
Lip(f) ≥ c₀ε·√(n/(m̄·log(C₀m̄nd/ε))) with m̄ = (K−1)m+1 (Theorem 1.2), and simultaneously for all
widths ≤ M (Corollary 1.4).

**What it claims (the k(f) content).** The width enters only through the realized kink structure:
**k(f) := the number of distinct hyperplanes H_{u,t} carrying a nonzero kink of the canonical
representation inside D.** Theorem 1.5 ("Realized kink-count law"): every realized two-layer
piecewise-linear function with k(f) ≤ n obeys the same bound with m̄ replaced by **k(f)+1**,
"irrespective of how many redundant hidden units were used to parameterize it." The mechanism is a
**canonical form** (Lemma 2.2: rewrite f on D as ⟨v,x⟩+c+Σ α_j ReLU(⟨u_j,x⟩−t_j) with ‖u_j‖=1,
α_j ≠ 0, hyperplanes pairwise distinct **as sets** — masked, cancelled and coincident kinks are
excluded *by the rewriting's construction*, degenerate units funneled into the affine part) plus a
**rigidity lemma** (|α_j| ≤ 2L on the ball, d≥3; |α_j|√(1−t_j²) ≤ 2L on the sphere) — kinks on
distinct hyperplanes cannot cancel at a generic point — which bounds the canonical parameters and
yields metric entropy without any parameter bound. Prop. 3.3: **rigidity genuinely fails at d=2**
(on 𝕊¹ no absolute constant exists; the generic-point argument is unavailable there).

**Precise deltas from κ_v** (pre-scan expectation VERIFIED, with these first-hand sharpenings):
1. **k(f) is an analytic INPUT to bounds, not a computed quantity** — confirmed. Nowhere does the
   paper give, or need, a route to COMPUTE k(f) (or the per-hyperplane nonzero-kink decision) from
   an arbitrary parameter set. The canonical form of Lemma 2.2 is an existence rewriting; §11's
   "Numerical checks" are explicitly "sanity checks on the constructions and constants; no
   statement in the paper depends on them," and they sample Lipschitz constants of random canonical
   networks (planted ±10⁶ pairs "which canonicalization merges") — a keyword sweep of the full
   text finds no algorithm, census, decidability, or computation-route discussion at all.
2. **κ_v's object is the decision route itself, at the scale and geometry where their analytic
   mechanism provably does not reach**: input dimension 2 (a certified box in ℝ²), where their own
   Prop. 3.3 shows the generic-point rigidity argument fails — κ_v replaces measure/genericity
   with exact per-subsegment rational algebra per net, handling reader masking, cross-reader
   cancellation, and coincident-wall aggregation EXACTLY (the very cases the canonical form
   excludes by fiat and the Gaussian-genericity literature excludes almost surely).
3. **No validation target, no census, no cost-key role**: no frozen corpus, no per-wall functional
   flags, no census-incomplete stratum, no availability caveat — κ_v's claims (i)–(iii) are absent
   from the paper's conceptual space (their k(f)+1 is a bound parameter, never a measured column).

### 8.2 arXiv:2609.32695 — Özkan–Hirsch, "Affine Geometry of Gaussian ReLU Networks via Conditional Kac–Rice Formulas" (Sep 2026, stat.ML)

**ITS object.** How the affine geometry of **finite Gaussian ReLU networks** is "created at random
initialization and reorganized by supervised training." Definitions: an **activation switch** is a
sign-changing zero of a hidden preactivation; a **scalar kink** is a nondifferentiability point of
the scalar output. Main theorems: for 1D input, an **exact finite-width conditional Kac–Rice
formula for the EXPECTED number of activation switches** along an interval (Thm 2.1:
E R_N(I) = Σ_ℓ n_ℓ∫_I ρ_ℓ + o(N), Cauchy-type layerwise intensities under proportional width
growth); for d ≥ 2, the analogous expected (d−1)-Hausdorff measure of the scalar-kink set (Thm 2.2).

**What it claims.** (a) A **visibility estimate**: the expected number of switches that do NOT
produce scalar kinks is negligible — masking (all downstream routes blocked) has probability
2^{−n_r} per layer and cancellation is excluded by Gaussian genericity (the downstream sensitivity
D_u is a nonzero polynomial, nonzero almost surely) — E[S_N−V_N] ≤ Σ_r 2^{−n_r}·E S_N = o(1)
(eq. 3.2). (b) Empirically (Breast Cancer Wisconsin, widths (64,64)/(64,64,64), 50 split–seed
combinations): the initialization formula accurately predicts measured switch counts along held-out
segments (e.g. 47.14 predicted vs 46.49±3.3 measured within-malignant); after training, switch
counts **decrease within-class (−24.1%/−22.5%) and increase between-class (+18.6%)** — "training
redistributes rather than merely contracts affine complexity." The trained-side statements are
explicitly empirical; the Gaussian theorems are not asserted for trained weights.

**Precise deltas from κ_v** (pre-scan expectation VERIFIED — "expectational Kac-Rice counting at
init; no exact per-net decision procedure, no census validation, no cost-key join" — with TWO
first-hand nuances that must be recorded):
1. **VERIFIED: the theorems are expectational.** The counting object is an EXPECTATION over the
   Gaussian ensemble (conditional Kac–Rice identities + covariance propagation to deterministic
   limits). Masking and cancellation are handled **almost surely under the Gaussian measure**
   (Lemma A.2 "Finite Gaussian geometry": nondegeneracy "reduce[s] to nonzero polynomials"),
   never by per-net exact algebra. Their own framing: "limiting Gaussian descriptions ... do not
   by themselves control the finite-network zero geometry" — but the finite-network control they
   give is still measure-one genericity, not a decision procedure.
2. **NUANCE (recorded honestly): they DO possess an exact per-net 1D measurement device** — for
   the Monte Carlo/empirical studies, "all switches are located exactly by solving linear
   equations on inherited cells," "no grid in the path parameter is used," region counts
   "computed exactly by piecewise-affine propagation" (verify_theorem.py; Appendices D/E/G). This
   is a per-net 1D piecewise-affine computation — the same mathematical family κ_v's machinery
   belongs to. But: (i) it measures **switches along a prescribed chord/interval**, not
   functional-wall status on a certified box; (ii) the switch→scalar-kink step is NOT decided
   exactly — visibility is settled by a **floating-point slope-comparison tolerance test** (their
   own footnote: 6/159,100 segment measurements where "the slope change at the switch has
   relative size about 10⁻⁹ and therefore falls below the tolerance of the slope-comparison
   test"); (iii) it is deployed on Gaussian-initialized (or trained) generic nets — the census
   universe's degenerate strata (dead units, exact cancellations, coincident walls) are exactly
   the measure-zero configurations their Lemma A.2 excludes almost surely, so the device is
   never asked to decide them; (iv) no exact rational arithmetic anywhere in the decision path.
3. **No census validation, no cost-key join** — verified: there is no frozen stored corpus with
   per-wall functional flags, no join to any cost/compile-decision key, no census-incomplete
   stratum; validation is Monte Carlo against the analytic expectation (Tables 1–2) and
   class-conditioned segment statistics on one real dataset. κ_v's claims (i)–(iii) — an exact
   parameter-side decision procedure validated per-wall against a frozen census, the
   availability-caveat resolution, and the census-incomplete stratum's status — have no
   counterpart.
4. **Domain/semantics delta**: their kink-set measure lives on a ball D (Crofton chord
   estimation) or interval; the census semantics κ_v must reproduce are box-clipped walls with
   per-subsegment sides_jump decisions — a different measurement contract.

**Both first-hand-read gates DISCHARGED.** The λ133 pre-scan's expectations were verified (not
assumed); the two nuances (2609.32695's exact per-net chord measurement with a tolerance-based
visibility test; 2607.07778's d=2 rigidity failure making the analytic route unavailable exactly
at κ_v's scale) are recorded above and STRENGTHEN the δ — they delimit what the adjacent works
genuinely possess. Submission to the orchestrator for adjudication of this δ-facts layer: the lane
proceeds to the frozen L0–L3 probe (this layer was written before any novelty-bearing prose;
novelty discussion in the final report will cite these facts, not the pre-scan).

## 9. COMPOSITION NOTE (frozen)

κ_v's per-wall jump analysis computes per-subsegment JUMP VALUES along each wall as a by-product —
persist them (a per-wall jump-pieces sidecar) so λ137 (SHEAF-PREV) can inherit the machinery as a
pure join; one machinery, two registered objects.

## 10. RESULTS (written incrementally as the probe runs)

### L0 — semantics pin + construction declaration (2026-11-21)

**The census's functionality semantics, copied VERBATIM from
`audits/lambda105-census-base-rate/base_rate_census.py`** (the frozen target
definition; l.378–386 and l.406–446, themselves the verbatim run_fg2.py
l.215–225 lineage):

```python
    def sides_jump(d, p):
        """run_fg2.py l.215-225, verbatim."""
        pi, _ = pattern_and_onwall(p)
        bit = 1 << (W - 1 - d)
        if pi not in table or (pi ^ bit) not in table:
            return None
        g1 = terms[table[pi]][0]
        g0 = terms[table[pi ^ bit]][0]
        return (g1[0] - g0[0], g1[1] - g0[1])
```

```python
        functional = False
        n_zero_sub = 0
        sub_anom = 0
        for (u, v) in subs:
            pjs = []
            anomaly = False
            for kk in range(1, 6):
                t = u + (v - u) * F(kk, 6)
                j = sides_jump(d, seg_point(s, t))
                if j is None:
                    anomaly = True
                    break
                pjs.append(j)
            if anomaly:
                sub_anom += 1
                continue
            if any(j != (F(0), F(0)) for j in pjs):
                functional = True
            else:
                n_zero_sub += 1
```

I.e. **a wall is functional ⟺ ∃ subsegment with nonzero two-sided gradient
jump of the f-level affine pieces**; subsegments are the box-clipped wall
segments cut at crossings with the other on-box lines; the 5-point sampling is
exact for the affine-per-subsegment jump (the gradient difference is CONSTANT
per subsegment — both adjacent affine pieces are fixed), so κ_v deciding the
same constant exactly at ONE interior point per subsegment is the same
mathematics. "Anomalous" subsegments are routing failures — **zero occurred in
the entire stored census** (verified first-hand: 0/10,000 records with
`n_anomalous_subseg` > 0 or undetermined walls), so the stored flags are
routing-clean everywhere.

**Declared substrate facts (all verified first-hand):**
- The census box is **[−4,4]²** (`M_BOX = F(4)`, base_rate_census.py l.87);
  `certified_M` is the region rep's separate certification bound. The frozen
  clean denominator = status `ok` ∧ not `stratum.flagged` = **8,821 nets**
  (verified by recount); `census_box_exceeds_certified` within it = **1,067**
  (verified by recount — both numbers match the λ105 report exactly).
- **No stream builder is needed — structurally moot (declared):** the records
  carry `params`; `build_params()` is never called; the SINGLE-CALL rule is
  vacuously satisfied.
- **The census's walls are a strict SUBSET of the candidate inventory**
  (first-hand, reps.py l.178–209): a line becomes a census wall only at an
  adjacency of live cells with DIFFERENT f-level affine terms (same-parent
  one-reader-bit pairs → the reader's per-state mask line; cross-parent
  one-unit-bit pairs → the L1 unit line). κ_v's candidate inventory (the
  `origin_lines` construction verbatim: all nonzero-row L1 unit walls ∪
  per-L1-state mask lines of LIVE readers) therefore ⊇ census walls;
  non-functional inventory extras are a DECLARED census-side definitional
  artifact (lines with no term change on the box — masked, unread, or outside
  their state regions), NOT functional disagreements. The F2 direction
  (a census-FUNCTIONAL wall missing from κ_v's inventory) is recorded per net.
- **Zero origin violations among clean nets** (first-hand recount: all 70
  origin-violation nets are in the flagged stratum, and every violating wall is
  the degenerate `(0,0,c)` line of a zero-weight L1 row, always off-box,
  carrying no functionality).

**κ_v's construction (declared):**
1. Candidate inventory = the `origin_lines` construction VERBATIM (copied with
   provenance into `kv_probe.py`; never imported).
2. Dedup by exact normalized (a,b,c) — **with a dated first-hand correction to
   the frozen spec's wording**: sign canonicalization alone (`canonical_line`,
   the spec's apparent referent) is NOT sufficient — the same geometric line
   enters the inventory at different scales (e.g. net 2: the L1 wall `(0,2,2)`
   of unit 1 coincides with reader 1's state-(0,1) mask line `(0,4,4)`, both =
   {y = −1}). κ_v therefore dedups by **primitive normalization** (scale to
   coprime integers, then sign-canonicalize) — a unique key per geometric
   line. The census stores such a coincident line exactly once (the producing
   adjacency's tuple): a reader mask line coinciding with an L1 wall can never
   produce a same-parent one-bit adjacency (every parent region lies strictly
   on one side of each L1 wall), so the census never double-adds it — κ_v's
   un-normalized analysis would have double-counted the wall (found on net 2
   at machinery bring-up, 4-vs-3, fixed by the normalization).
3. Clip each line to [−4,4]² (`seg_of_line` VERBATIM); cut each on-box segment
   at crossings with every other on-box inventory line; per subsegment, decide
   the two-sided gradient jump of f exactly at the interior midpoint: per side,
   the L1 activation state (signs of the L1 wall functions; for the wall's own
   unit, the side determined by the wall normal), then each LIVE reader's
   state under that L1 state (sign of its masked affine form; for the wall's
   own reader-mask coincidence, by the wall normal), then f's one-sided
   affine piece Σ_active outw_j·(fs_j·x + b2_j). Reader masking, cross-reader
   cancellation, and coincident-wall aggregation are all handled EXACTLY by
   this per-side state computation (cancellation is the exact sum;
   coincidence is the state computation at the merged line). An exact
   continuity self-check (the two one-sided pieces agree at the midpoint) is
   asserted per subsegment.
4. Functional ⟺ ∃ subsegment with nonzero gradient difference; per-wall
   pieces (u, v, Δa) persisted as the λ137 sidecar.

**Machinery provenance:** all copied-verbatim pieces and their line references
are declared in `kv_probe.py`'s module docstring; probe_l92.py,
l78-fg-p1-verify2.py, base_rate_census.py, and the λ128 lane's code are NEVER
imported (the λ128 lineage enters only as verbatim-copied constructions);
validation is against the frozen census records only. Exact Fractions
everywhere in the decision path (F3); floats only in timing records (the
census's own convention).

**Bring-up validation (pre-pilot, recorded honestly):** first 200 clean nets
— 200/200 functional-set agreement, 200/200 count agreement; extended smoke
2,000 nets — 2,000/2,000 both, ~1.9 s wall (projected full 8.3 s ≪ the
20 CPU-min budget — the declared subsample fallback is NOT triggered).

- [PENDING — L1 pilot]

### L1 — pilot, first 100 denominator nets in net-id order (2026-11-21)

Run: `nice -n 19 python3 kv_probe.py pilot` → `pilot100.json`. **100/100
functional-set agreement, 100/100 n_functional count agreement, 0 mismatches.**
Wall 0.092 s; median κ_v 0.76 ms/net. **Cost projection for the full 8,821:
8.1 s ≪ 20 CPU-min — the declared stratified-2,000 subsample fallback is NOT
triggered; the FULL run is the declared route.**

### L2 — the full 8,821-net join (2026-11-21)

Run: `nice -n 19 python3 kv_probe.py full` → `full-join.json` +
`jump-pieces-sidecar.jsonl` (5.7 MB, the λ137 composition sidecar). Wall
8.62 s, median 0.80 ms/net.

**RESULT: 8,821/8,821 nets (100.000%) per-wall functional-set exact agreement;
8,821/8,821 (100.000%) n_functional count agreement; ZERO mismatch nets.**
Σ n_functional: census 23,180 = κ_v 23,180 (identical totals).

Stratum breakdown (recorded exactly):
- census-COMPLETE stratum: 7,754/7,754 agree (100.000%);
- census-INCOMPLETE (`box_exceeds_certified`) stratum: **1,067/1,067 agree
  (100.000%)** — κ_v decides the entire rescued stratum from the parameters
  alone and reproduces every rescued flag exactly (claim (iii) resolved: the
  rescue was correct, and the stratum's data is now certified by an
  independent exact parameter-side route).

Falsifier/structure bookkeeping (recorded per net in the join):
- **F2: 0 nets** — no census-FUNCTIONAL wall is missing from κ_v's candidate
  inventory; moreover **0 census on-box walls of ANY flag** are missing from
  κ_v's inventory (full coverage check, 8,821 nets) — no missing line family.
- **Flag disagreements: 0.** Census-undetermined walls: 0 (none exist in the
  records).
- Non-functional κ_v inventory extras (the declared census-side artifact —
  the census stores only term-change lines, reps.py l.178–209): present in
  7,748 nets, 17,582 extra lines total, **every one non-functional** — none
  affects any functional set.

### L3 — the cost datum, declared 300-net subsample (first 300 clean nets in net-id order) (2026-11-21)

Run: `nice -n 19 python3 kv_probe.py cost` → `cost300.json`. Median κ_v
0.000711 s vs median frozen `census_seconds` 0.050 s → **ratio 0.0142
(κ_v is ~70× cheaper than the census per net)**.

### F1 — the direct exact f-evaluation audit, declared 20-net subsample (ranks 1, 442, 883, …, 8380, stride 441) (2026-11-21)

Run: `nice -n 19 python3 kv_probe.py audit` → `audit20.json`. Nets: 2, 492,
997, 1497, 1998, 2497, 3016, 3512, 4024, 4536, 5035, 5550, 6049, 6548, 7055,
7534, 8031, 8520, 9020, 9516. At every audited point (the census's own
5-point-per-subsegment grid on the census's own subsegment structure + the
midpoint of every κ_v subsegment), κ_v's computed gradient jump was compared
to a DIRECT exact f-evaluation jump (pure parameter-side f at ε-offsets with
exact no-line-crossing verification; the jump is decided by exact rational
arithmetic, not the affine machinery).

**RESULT: 20/20 nets — every pointwise comparison agrees (856/856 audited
points; 7 points skipped as exactly-on-foreign-inventory-line coincidences,
recorded per net — measure-zero, and immaterial: every κ_v subsegment
midpoint is audited, and the jump is constant per subsegment, so the direct
functional set is decided COMPLETELY, not sampled). All 20 functional sets
match. F1 does NOT fire — no KILL.**

### The bars, read EXACTLY as frozen

- **BAR-EXACT-KEY: per-wall functional-set exact agreement on ≥ 99% of the
  8,821 nets (count agreement ≥ 99.5%) AND every mismatch classified to a
  named definitional artifact.** Measured: **100.000%** (8,821/8,821) per-wall
  functional-set agreement; **100.000%** count agreement; **zero** mismatches
  (the classification clause is vacuous — there is nothing to classify).
  **BAR-EXACT-KEY FIRES.**
- **BAR-NOT-KEY: per-wall agreement < 95% OR ≥ 5% unclassifiable mismatches.**
  Measured: agreement 100%, unclassifiable 0. **Does not fire.**
- **Third zone (95–99%):** not entered.
- **BAR-CHEAP (secondary, non-gating given BAR-EXACT-KEY): median κ_v cost ≤
  0.25× median census_seconds on the subsample.** Measured: 0.0142 ≤ 0.25.
  **FIRES.**

### Honest verdict

**κ_v IS the census's exact key.** The functional-wall census of the 8,821-net
clean denominator is recoverable BIT-EXACTLY from the stored parameters
alone — every per-wall functional flag and every n_functional count, at
1/70 of the census's median cost — by the 1D piecewise-affine route with
exact rational arithmetic, validated against the frozen census records
(L2), cross-validated by direct exact f-evaluation (F1, 856/856 pointwise),
with no missing line family (F2 = 0) and no floats in the decision path (F3
clean by construction). Consequences, per the frozen claims:

1. **(i) n_functional WITHOUT the census** — an exact parameter-side decision
   procedure exists at this scale: κ_v is it (the λ131 adjudicated constraint
   "a parameter-side-only decision rule does not exist at this scale beyond
   the class baseline" is RESOLVED POSITIVE by measurement: the rule is the
   1D piecewise-affine jump analysis).
2. **(ii) the availability caveat DISSOLVES** — λ131's near-sufficient key
   (n_functional, c) at R² 0.9728/0.9760 is now parameter-side-available:
   n_functional is computable exactly from the parameters in ~0.8 ms/net
   median; the wall census is no longer the price of the key.
3. **(iii) the census-incomplete stratum's status is DECIDED** — all 1,067
   `box_exceeds_certified` nets decided exactly parameter-side, agreeing with
   every rescued census flag (the rescue is verified correct; the stratum
   needs no rescue under κ_v).

**Composition (per the frozen note):** the per-wall jump-pieces sidecar
(`jump-pieces-sidecar.jsonl`: per net, per wall, per subsegment — the exact
subsegment range and the two-sided gradient jump) is committed for λ137
(SHEAF-PREV) to inherit as a pure join; one machinery, two registered
objects. The sidecar's jump pieces are exactly the SHEAF/CK-const/DEAD
indicator inputs (a wall is SHEAF iff ≥ 2 distinct nonzero jump pieces,
CK-const iff a single constant nonzero jump, DEAD iff zero everywhere on
the box).

**δ-facts bearing (from §8, first-hand):** the two flagged adjacent works
delimit but do not contain this result — 2607.07778 uses the functional-kink
count k(f) as an analytic input to bounds with no computation route (and its
own d=2 rigidity failure shows the generic-point route is unavailable
exactly at this input dimension); 2609.32695 possesses an exact per-net 1D
chord measurement for Gaussian-generic nets but decides visibility by a
floating-point tolerance test, excludes the degenerate strata almost surely,
and has no census, no per-net wall decision on a box, and no cost-key join.
κ_v's measured object — the exact, box-relative, per-wall functional census
from arbitrary (including degenerate) parameters, validated per-wall against
a frozen 8,821-net census — is not claimed by either. (The orchestrator
adjudicates the δ-facts layer; this verdict's novelty bearing is subordinate
to that adjudication.)

**Either outcome was registrable; the measured outcome is the key.** No
bar-shopping: the bars were frozen at commit 89d4551 before any measurement,
and are read above exactly as written.

---

*Status: LANDED — the bars were frozen at commit 89d4551 before any
measurement and read exactly as written; the δ-facts layer (§8) awaits the
orchestrator's adjudication; the jump-pieces sidecar is committed for λ137
(SHEAF-PREV) to inherit as a pure join.*

---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (late night): ACCEPT — BAR-EXACT-KEY CONFIRMED at the ceiling by the orchestrator's OWN INDEPENDENT decision route; the λ131 availability caveat is DISSOLVED; H029 gains the dated κ_v resolution layer

The first-hand battery (the orchestrator's own computations; the
lane's code never used as the verification engine):

1. **Record joins**: clean denominator 8,821 ✓; box_exceeds
   within it 1,067 ✓; Σ n_functional over the clean denominator =
   23,180 ✓ (matches the lane's Σ claim exactly); cost300: median
   κ_v 0.711 ms vs census 50 ms, ratio 0.0142, BAR-CHEAP pass ✓.
2. **THE INDEPENDENT FUNCTIONALITY ROUTE (a different mathematical
   test, not the lane's machinery)**: for a continuous PWL f, a
   wall is functional at a subsegment iff the second difference
   f(m+εn̂) + f(m−εn̂) − 2f(m) ≠ 0 at the subsegment midpoint m,
   with n̂ = the wall normal and ε an exact rational below half the
   nearest perpendicular wall-crossing distance (continuity forces
   the gradient jump parallel to n̂, so the test is exact). The
   orchestrator's own implementation, its own sample, its own
   subsegment reconstruction (box-clipped, cut at crossings with
   the other on-box census walls — the reconstruction's subsegment
   counts matched the census's stored n_subseg on every wall
   checked): **20/20 census-functional=True walls confirmed
   functional (all fired the test); 30/30 census-functional=False
   walls confirmed non-functional (none fired; 15 from
   zero-functional nets, 15 from mixed nets — the true-negative
   side tested deliberately after the first sample happened to
   contain only true-positives).** Both sides agree with the
   census's stored flags AND therefore with κ_v's 100% join.
   (Honesty note: the orchestrator's own first pass had the
   normal/direction swapped — (b,−a) is ALONG the wall, not across
   it — producing an all-False artifact caught immediately by its
   uniformity; the λ132-recorded first-pass-bug pattern, now
   seconded by the orchestrator.)
3. **δ-facts spot-verified first-hand against both papers**:
   2607.07778's "Proposition 3.3 (Failure of rigidity at d = 2)"
   and "rigidity genuinely fails on the circle 𝕊¹" confirmed
   verbatim — κ_v operates exactly where their generic-point
   mechanism provably does not reach; 2609.32695's
   slope-comparison tolerance test confirmed (their own six
   exceptions "fall below the tolerance" in one trained network,
   relative size ~10⁻⁹) together with the pervasive almost-surely
   degenerate exclusions and the exact per-net 1D chord
   verification ("exactly by solving linear equations on inherited
   cells") — the δ-facts layer's nuances are accurate and both
   STRENGTHEN the deltas as recorded.
4. **The L0 primitive-normalization correction** is an honest
   bring-up catch (net 2's coincident (0,2,2) ≡ (0,4,4)), recorded
   in the report with the right fix; **audit20**: all 856
   pointwise agreements + all functional sets match, 7 skipped
   degenerate subsegments declared (never silently dropped); the
   sidecar structure verified (per-wall subsegment ranges + exact
   two-sided gradient-jump pieces — λ137's pure-join inheritance
   is real).

**Registrable outputs:** (i) **κ_v IS the census's exact key —
BAR-EXACT-KEY at the ceiling: 8,821/8,821 per-wall functional-set
agreement (100.000%), zero mismatches, Σ n_functional 23,180
reproduced**, the box_exceeds stratum decided 1,067/1,067 by an
independent exact parameter-side route (the census rescue
verified); (ii) **the λ131 availability caveat DISSOLVES** — the
near-sufficient cost key (n_functional, c) at R² 0.9728/0.9760 is
now parameter-side-exact and ~70× cheaper than the census
(BAR-CHEAP: median 0.711 ms vs 50 ms) — H029 gains the dated κ_v
resolution layer; (iii) the λ131 adjudicated constraint ("no
parameter-side decision rule exists at this scale beyond the
class baseline") is RESOLVED POSITIVE by measurement: the rule
exists — it is the 1D exact jump analysis; the STATISTICAL
features were the wrong search family; (iv) the sidecar (exact
per-subsegment jump pieces for all 8,821 nets) — λ137's substrate.

The lane's discipline is exemplary: skeleton-first, δ-facts before
any novelty prose, Fractions-only, one honest spec correction,
never silent. λ134 is COMPLETE.
