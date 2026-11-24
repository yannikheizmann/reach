# NOTE-5 — Sheaf-theoretic local-section gluing for ReLU representations: the vacuous-cohomology dichotomy and the arrangement-confinement law

**Consolidated mathematical note. Composed 2026-11-22.**
**Audience: an outside mathematician/ML researcher with no access to this project's internal machinery.** Every load-bearing number carries an exact repository path. Session-internal coinage is expanded on first use.

---

## 0. Abstract (plain language)

A ReLU network computes a piecewise-linear function: input space is cut into polygonal cells, one affine formula per cell. The exact "representation" is this partition plus the per-cell formulas — and many parameter settings realize the *same* function, so the representation can jump while the function stays fixed. This note examines a classical framing: describe the representation as **local pieces attached to cells, glued by consistency rules across shared faces** — the "sheaf" picture. Measurable gluing failure (a nonzero cohomology class) would have been an interpretability invariant: a certificate of *which* local data cannot be assembled globally, and *where*.

An exact census of 414 designed toy networks found the opposite: the gluing obstruction **vanishes identically** on this universe — pieces glue uniquely (up to one global scaling) everywhere, wall-stratum members included. One hoped-for direction is therefore **vacuous, and was closed as such**. What survives is a finer law: when one parameter is perturbed, the representation's changes are not hosted by the perturbed unit's own cut-line, but are confined to the *moving arrangement* — every cut-line the perturbation shifts. That law (arrangement confinement) was confirmed twice: post-hoc in-sample (6147/6147), then — the decisive test — preregistered out-of-sample (728/728).

---

## 1. What goal this serves

**Interpretability via locality, at toy scale.** The strand's goal property is recorded as "INTERPRETABILITY via locality (local-to-global bookkeeping of wall data). Scale: toy" (`knowledge/FRONTIERS.md` lines 153–156). The concrete questions: does the sheaf layer add invariants that the project's exact representation does not already carry (answer: no — §3.1), and is exact per-cell data *local* under parameter perturbation, so that small weight changes require only small certified rebuilds (answer: yes, with a refined confinement law — §3.3)?

**Compute/storage, honestly modest.** The measured incremental-vs-full rebuild advantage is a factor **2.1 uniform** over the registered cost model (`experiments/exp-029-terminal-sheaf-census/README.md` §"Ops") — measurable, but the prereg's kill-criterion note records that no real-net compute claim is made (`knowledge/frontiers/FE/PREREGISTRATION-FE-P1.md` §5d; exp-029 README "Kill-criterion note").

**Honest marginality.** The strand's standing posture is recorded in the line-of-sight table: **"Line of sight: MARGINAL — probe-gated, not scheduled"** (`knowledge/FRONTIERS.md` lines 156–159): one cheap falsifier would decide whether the surviving locality thread has content or is a second vacuity, and it fires only if it passes the decision test. No further work is owed by default.

---

## 2. Definitions from scratch

Everything below is defined over the project's concrete finite objects. No category theory is needed beyond these definitions; nothing is asserted at a level of generality the experiments did not test.

### 2.1 The networks and the audited universe

Two families, all exact rational arithmetic, no sampling:

- **The ν-family** (408 members): architecture [2,2,3,1] — inputs x₁,x₂; first hidden layer u₁ = ReLU(w·x₁ + δ), u₂ = ReLU(x₂); second layer rows z₁ = z₂ = u₁ − ν·u₂ (a duplicated row, by design) and z₃ = u₂; output row (1, −1, 1). The defining feature: **the forward function is f = σ(x₂) = max(x₂, 0) for every parameter triple (w, δ, ν)** — an exact parameter redundancy: one function, hundreds of encodings (`experiments/exp-013-*/run_exp013.py`, header + `net_wnu`, lines 25–32; the function claim is the file's own docstring).
- **Six designed nets** D1, D1p, D2, D3, D4, D5 (architecture [2,2,2,1]), including the **anti-signed species carriers D4, D5** — members of a degeneracy census ("species" S1–S5) from an earlier experiment; D5 is the constant net f ≡ 1 (`knowledge/frontiers/FE/PREREGISTRATION-FE-P1.md` §0, §5b).

Total: **414 members**. "Toy" means exactly this: small, exactly computable, chosen so that both the function and its canonical representation are machine-checkable in ℚ.

### 2.2 The base space: the FD-cell complex

Each net's kink lines (where some ReLU argument vanishes) cut a certified bounding box into convex polygons. The project's exact machinery enumerates these as **FD cells** — the cells of the "fully-determined" parent/joint decomposition: each 2-cell carries (a) a *parent* s — the sign pattern of first-layer activations on it, (b) a *joint combo* t — the sign pattern of second-layer pre-activations, and (c) a *terminal term* — the affine formula the output takes there (`knowledge/frontiers/FE/PREREGISTRATION-FE-P1.md` §1). The **FD-cell complex** is the finite regular cell complex of these 2-cells, their shared edges (1-cells, identified by exact rational geometry), and corners (0-cells), with pinned lexicographic edge directions and CCW 2-cell orientations. Its incidence numbers satisfy Σ_γ [σ:γ][γ:τ] = 0, machine-checked on every member (gate G-FE-1, 414/414; exp-029 README "Gates").

### 2.3 Stalks: the local pieces

For each cell σ, define the **stalk** V_σ = the ℚ-vector space spanned by the terminal terms of all pieces incident to σ, concretely represented as 3-dimensional coefficient vectors of ambient affine forms, taken **modulo the functions vanishing on σ**: a 2-cell has trivial vanishing ideal; an edge kills its own line equation (quotient ≅ 2-dim); a vertex kills two independent forms (quotient ≅ 1-dim). If the incident terms are all zero on σ, the stalk is the zero space (PREREGISTRATION-FE-P1 §2 "PRIMAL"). Small example: for the net f = max(x₂,0), on a 2-cell in the half-plane x₂ > 0 the unique incident term is x₂, so V_c = span{x₂} (1-dim); on any cell in x₂ ≤ 0 the term is the constant 0, so V = 0.

### 2.4 The two gluing objects (and an honest convention fork)

Restricting a function from a cell to its face gives maps V_τ → V_σ (τ a coface of σ). The literature's language was pinned against the fetched source (Hansen–Ghrist, *Toward a Spectral Theory of Cellular Sheaves*, arXiv:1808.01513v2, §2.2, Defs 4–6), and the prereg records a **convention fork**: function restriction travels coface → face, which by those definitions is a cellular **cosheaf**; the scout's words "terminal sheaf" named that object. To make "cohomology" unambiguous, the prereg pinned **two** computable objects and reports both (PREREGISTRATION-FE-P1 §2):

- **The terminal cosheaf T_Θ** (the function-direction object). Its **gluing space** Γ(T_Θ) := { (v_c) over all 2-cells : v_c ∈ V_c and v_c, v_c′ agree on every interior face shared by c, c′ } — all ways the local affine pieces can be assembled into one consistent global assignment. Boundary faces impose nothing. This is the classical "global sections" object and is what the predictions call "H⁰".
- **The dual sheaf S_Θ := T_Θ^∨** (the primary cohomology object): stalk at σ is Hom(V_σ, ℚ); the face-to-coface maps are precomposition with restriction — a cellular sheaf in the pinned citation's Def 4 sense. Cohomology is computed by the cited §2.2.2 recipe verbatim: C^k = ⊕_{dim σ = k} S_Θ(σ); (δ^k x)_τ = Σ [σ:τ]·S_{σ⊴τ}(x_σ); dimensions by exact RREF rank arithmetic: dim H¹ = (dim C¹ − rank δ¹) − rank δ⁰, etc. A **control** object with all-affine stalks (T_Aff / S_Aff) runs in parallel.

### 2.5 Walls, U-walls, A-walls, carriers

A **parameter wall** is a value of a swept parameter at which the network's canonical *representation* (cell partition + per-cell terms + live/dead status) jumps, even though — as in the ν-family — the forward function does not change. Sweeping the bias δ at fixed (w, ν), the registered wall set is the closed-form list
**W(w, ν) = { −2|w|, +2|w| } ∪ ( { 2ν + 2|w| } if ν > 0 )** — re-derived by the auditor from the frozen class map (`audits/critique-l66a-exp029-cohomology.md` item (3)). The two wall types:

- **U-walls** δ = ±2|w|: the kink line of the *perturbed unit itself*, u₁ (its line w·x₁ + δ = 0), enters/exits the box.
- **A-walls** ("tilted walls") δ = 2ν + 2|w| (ν > 0): geometrically, the **L_A crease** — the second-layer z₁-kink line at parent (1,1), with x-space form (w, −ν, δ) — exits the box through a corner. (That this is the wall's true nature is itself the discovery of §3.3.)

The **carrier** of a wall is the individual line whose box-event hosts it. **Wall members** are parameter settings sitting exactly on a wall (101 family members in the census: 56 δ-on-wall plus the ν = 0 reader-sign wall members; exp-029 README lines 60–62).

### 2.6 Arrangement confinement

For a δ-move (perturb the bias δ from one off-wall value to another), the **moved arrangement** is the set of all kink lines whose x-space position depends on δ: the u₁-line (w, 0, δ) and, per parent s, the second-layer rows' kink lines (W₁·diag(s)·W₀, W₁·diag(s)·b₀) — at parent (1,1) in this family, the L_A crease (w, −ν, δ). Fixed lines (e.g. z₃'s line x₂ = 0) are excluded. **Arrangement confinement** is the law: *every combinatorial entry of the representation that changes under the move has its region (old or new position) adjacent to some line of the moved arrangement* — changes are confined to the moved arrangement, **not** to the moved hyperplane (the u₁-line, the line whose equation contains the perturbed parameter directly).

---

## 3. The results, with explicit status labels

All findings below were executed first-hand under a pre-committed registration protocol (preregistrations committed before any run), then **REGISTERED only after independent second-hand audits accepted them** — λ66 (both chunks) for exp-029 on 2026-11-20, λ67 for exp-030 on 2026-11-20 (`knowledge/FRONTIERS.md` rows 962–963; exp-029 README dated layer 2026-11-20).

### 3.1 The H¹-dichotomy prediction, and its honest outcome: one direction closed as VACUOUS

**The prediction (pre-registered).** The hoped-for theorem ("H¹-dichotomy", scout prediction P-FE-1, quoted verbatim in `knowledge/frontiers/FE/PREREGISTRATION-FE-P1.md` §5b): H¹ = 0 for all interior (non-wall) members; H¹ ≠ 0 occurs *only* on wall strata, if at all on members exhibiting the "anti-signed escape species". Cohomology would then *detect* representation-degeneracy: a nontrivial gluing obstruction exactly where the encoding is degenerate. The prereg pre-committed the falsifier in the same breath: *"H¹ ≡ 0 everywhere including wall members ⇒ cohomology is vacuous in this class (register the softness theorem, close direction (b) at this scope)."*

**The outcome (REGISTERED, F-29.1 — a negative).** The falsifier fired exactly:

- **H¹(X;S_Θ) = 0 on 414/414 members** — including **all 101 wall members** and the anti-signed species carriers D4, D5. H² = 0 everywhere.
- **Γ(T_Θ) = 1 on 414/414**: the gluing space is, on every net, exactly the one-dimensional family λ·f (global rescalings of the function itself) — no independent gluings exist anywhere.
- H⁰(X;S_Θ) = 0 on 413 members; = 1 on D5 alone (the constant net: its dual sheaf is the constant sheaf on a connected complex — the global constants).
- Controls behave nontrivially (Γ(T_Aff) ∈ {5,6}; H¹(X;S_Aff) = 3 on 411 members, 2 on 3), so the vanishing is a property of the *terminal* data, not of the linear algebra.

Sources: `experiments/exp-029-terminal-sheaf-census/README.md` "P-FE-1"; frozen per-member records `experiments/exp-029-terminal-sheaf-census/results-e029.json`. **Status: REGISTERED on λ66 ACCEPT (both chunks)** — `audits/critique-l66a-exp029-cohomology.md` items (1)–(2): the cohomology recipe re-derived verbatim from the fetched Hansen–Ghrist §2.2.2, two members fully hand-computed, and a **fully independent reimplementation reproduced all 414/414 stored records with zero differences** (scratch: `audits/scratch-l66a/recompute.py`, `recompute-all.log`).

**What kind of negative this is.** It is a *constructive vacuity on the designed universe*, not a general impossibility: the cohomology was actually computed, member by member, and found identically zero — so the obstruction-theoretic proof route "does not exist in the [2,·,·,1] universe" (`knowledge/FRONTIERS.md` row 962, which marks the H¹-dichotomy theorem **DEAD** at this scope). The registration records the scoping three times (exp-029 README: "Scope: the frozen 2-hidden-unit universe; acyclicity beyond it is untested"), and λ66-B confirmed the scoping is honest (`audits/critique-l66b-exp029-falsifiability.md` item (8)). What would make it non-vacuous: one non-degenerate net outside this family with H¹(S_Θ) ≠ 0 (§6).

### 3.2 The locality thread: confirmed, then refined by refutation

Also from exp-029, all REGISTERED via λ66:

- **F-29.2 (off-wall locality):** certified ε-perturbations (ε = half the exact distance to the nearest registered wall) change **zero** combinatorial entries on 352/352 certified runs. The registered wall set is complete for the compared data — *rescoped* by the README's dated addendum: completeness is certified only within the ε-intervals swept; the sharpest untested wall candidate (δ = −2ν − 2|w|) was probed and found inert (masked-form post-ReLU argument), and full-line completeness was assigned to the successor experiment.
- **F-29.3:** wall-crossing class changes are exact on 296/296 clean single-wall crossings.
- **F-29.4 (a refutation):** the preregistered clause "changes confined to cells adjacent to the *moved hyperplane's* old and new positions" is **REFUTED**: 17/296 clean crossings — every one a tilted (A-)wall — have changes nowhere near the u₁-line.
- **F-29.5 (the mechanism, machine 37/37 + hand-pinned):** at the tilted wall the u₁-line is *outside* the box at both old and new positions (|δ| ≥ 2|w| there), and all changed entries touch the **co-moving L_A crease**: the tilted wall δ = 2ν+2|w| is the **L_A-exits-box corner event**, not a u₁-line event. (λ66-B re-verified at 47/47 list items and noted the 37-vs-47 distinct-case/list-item conflation as a wording defect, conclusion unaffected.)
- **F-29.7:** incremental/full rebuild ops factor **2.1 uniform**.

Sources: exp-029 README §"P-FE-2", "Mechanism"; `mechanism-check.txt`, `fd-findings-check.txt`; λ66-B items (5), (8).

### 3.3 The arrangement-confinement law: post-hoc 6147/6147 → preregistered out-of-sample 728/728

The 17 refutations forced the corrected law (§2.6). Its evidence chain — **REGISTERED as F-29.6 (in its refutable restatement, via λ66) and F-30.4 (via λ67 ACCEPT)**:

1. **Post-hoc, in-sample (exp-029, disclosed as failure-informed):** on all 296 clean crossings, **6147/6147 changed entries** are adjacent to some δ-coupled moving kink line (`experiments/exp-029-terminal-sheaf-census/posthoc-arrangement-confinement.txt`). λ66-B's falsifiability audit (`audits/critique-l66b-exp029-falsifiability.md` items (6)–(7)) recorded the honest qualifications that became the registration's content: (a) the moving sets are small (1 geometric line for 5749 entries, 2 for 398) and failure is realizable (68 unchanged entries fail the same adjacency test), so the law is falsifiable, not vacuous — but (b) the predicate's **base rate is ~98%** (unchanged path entries pass 3074/3125 = 98.4%; dims1 575/592 = 97.1%), and 6100/6147 passes are trivial u₁-adjacency already covered by the refuted clause; the genuinely new content is the **47 L_A-carried entries (0.8%)** — the F-29.5 mechanism restated census-wide; (c) the post-hoc census enumerated A-side changes only — **2091 B-only (new-side) path changes were never tested by the run**; the auditor tested them: all 2091 pass; (d) a shared-substrate circularity in the moving-line extraction is structurally present but was demonstrated *not realized* (independent closed-form parameter derivation of the moving lines agrees exactly in 1016/1016 both-feasible cases and is a conservative superset otherwise). The registration therefore required a fresh preregistered confirmation.
2. **Preregistered, out-of-sample (exp-030 / FE-P2 — the scientifically stronger number).** A new preregistration was committed (commit e523c31) **before any run**, on 16 (w, ν) combos entirely outside every previously touched grid (w ∈ {3, 1/2, −1/2, −3}, ν ∈ {1/3, 3, 4, −1/3}), with pre-committed falsifiers: any changed entry failing confinement ⇒ "F-29.6 DIES". Result: **ALL pre-registered predictions hold** (`experiments/exp-030-wall-carrier-outofsample/README.md`): wall formula complete 60/60 certified off-wall invariant + real 44/44 crossings fire; **U-wall carriers = the u₁-line (680/680 changed entries)**; **A-wall carriers = the co-moving L_A crease with specificity (48/48 L_A-adjacent, none u₁-adjacent, all at parent (1,1))**; **arrangement confinement 728/728**. λ67 then accepted (6/6 VERIFIED, `audits/critique-l67-exp030-outofsample.md`): all 16 combos independently recomputed with **0 mismatches**; the frozen run rerun **byte-identically**; the one execution bug shown print-only (patched rerun: per-record data identical, exactly 44 spurious findings and 0 others); and five adversarially chosen fresh combos outside *both* grids probed with ¼-step δ-sweeps — **no falsifier found**.
3. **Closed-form extension (recorded in the registration row).** The law was subsequently confirmed in its refutable **closed form** on a fresh out-of-cohort universe (exp-040 / FE-P3): 0 falsifiers over 2,405 *symmetrically enumerated* changed entries (the B-only gap closed: 893 included), with **stronger** base-rate separation (0.89/0.86 vs the in-cohort 0.98/0.97) — F-40.1 registered via λ77 ACCEPT 2026-11-21 (`knowledge/FRONTIERS.md` row 963 and adjudication block, lines 965–985).

**Why 728/728 is the stronger number.** The 6147 census was designed *after* seeing the 17 failures — the adjacency operationalization was chosen with the answer in view (the record says so itself), its enumeration was one-sided, and its line extraction shared substrate with the objects tested. The 728/728 run predicated its falsifiers on paper first, on a universe chosen with no prior exposure, under an adjudication contract where any single failing entry kills the law. It is smaller because it was designed to be decisive rather than comprehensive; comprehensiveness was then restored by the closed-form, symmetric-enumeration extension (exp-040).

---

## 4. Worked example: the sheaf and the confinement instance of fam(w=1, δ=3, ν=1)

All numbers in this section are recorded hand computations from the λ66 audits (`audits/critique-l66a-exp029-cohomology.md` item (1), lines 25–41; `audits/critique-l66b-exp029-falsifiability.md` item (5)); the interpretation of the δ⁰ kernel is re-derived here from those recorded cell data.

**The net.** u₁ = ReLU(x₁+3), u₂ = ReLU(x₂); z₁ = z₂ = u₁ − u₂, z₃ = u₂; f = max(x₂, 0) — a ν-family member with (w, δ, ν) = (1, 3, 1).

**The FD-cell complex** (on the net's certified box): the lines x₁ = −3 (u₁'s kink), x₂ = 0 (z₃'s kink) and the z₁-wall x₂ = x₁ + 3 (which exists only inside the parent-(1,1) region {x₁ ≥ −3, x₂ ≥ 0}) give **5 two-cells, 14 edges, 10 vertices**: P00 = {x₁ ≤ −3, x₂ ≤ 0} and P10 = {x₁ ≥ −3, x₂ ≤ 0} (both terminal term 0), P01 = {x₁ ≤ −3, x₂ ≥ 0} (term x₂), and the parent-(1,1) region split by the z₁-wall into a triangle A and a quad B (both term x₂).

**Stalks.** On the x₂ > 0 cells the ambient form is x₂, so every nonzero stalk is ℚ·(x₂) (1-dim): the three 2-cells P01, A, B; 7 edges (three top-edge segments, the two box side-edges upward, the x₁ = −3 segment, the wall segment); 4 vertices — the top-edge corners/intersections. All cells on or below x₂ = 0 have zero stalks (all incident terms vanish there). Every dual restriction map is the identity (the function x₂ everywhere), so S_Θ is the constant sheaf *pattern* on the nonzero-stalk cells — but the four nonzero-stalk vertices each hang off an edge whose other endpoint has zero dual stalk Hom(0, ℚ) = 0, which is what kills sections.

**Cohomology (exact RREF ranks).** dim C⁰ = 4, dim C¹ = 7, dim C² = 3; the δ⁰ matrix (7 edges × 4 vertices) has rank 4 — injective, because each of the 4 "hanging" edges isolates its top vertex's value (the other endpoint contributes 0) — so **H⁰(S_Θ) = 0**; the δ¹ matrix (3 two-cells × 7 edges, CCW signs) has rank 3, so **H¹ = (7 − 3) − 4 = 0** and **H² = 3 − 3 = 0**. Identical to the stored record.

**The gluing space.** Γ(T_Θ) = {(0, 0, λx₂, λx₂, λx₂) : λ ∈ ℚ}: the shared x₁ = −3 segment forces the P01 and A scalars equal (x₂ does not vanish on it), the shared wall segment forces A = B, and the x₂ = 0 boundary faces impose 0 = 0. So **Γ = 1** — the only gluings are global rescalings of f, on this member as on all 414.

**The confinement instance (the same member's wall crossing).** Its registered walls are W(1,1) = {−2, 2, 4}; δ = 3 sits in the gap below the tilted wall 4. Cross it: δ: 3 → 5. The u₁-line x₁ = −δ moves −3 → −5, *outside the box [−2,2]² at both positions*. The L_A crease x₂ = x₁ + δ sweeps across the box corner: at δ = 3 it crosses the box as the segment (−2,1)→(−1,2); at δ = 4 it passes exactly through the corner (−2, 2) (2 = −2 + 4); at δ = 5 it is gone (x₂ = x₁ + 5 ≥ 3 > 2). Exactly 3 changed paths — the parent-(1,1) wedge paths (1,1),(0,0,1), (1,1),(0,1,1), (1,1),(1,0,1) — change: e.g. the (0,0,1) region is the triangle (−2,1),(−2,2),(−1,2), whose boundary *contains* L_A as its hypotenuse, and becomes empty. All changed entries touch L_A (old or new position); none touches any u₁ position (`mechanism-check.txt` first three rows; hand-pinned coordinate-by-coordinate in λ66-B item (5), 21 machine-confirmed checks). This single crossing is simultaneously the refutation instance of single-hyperplane confinement (F-29.4) and the archetype of the arrangement-confinement law (F-29.6/F-30.4).

---

## 5. Nearest prior work (with exact deltas, from the project's scan records)

The prior-art record for this strand lives in the frozen scout report `knowledge/frontiers/FE/scout-FE-report-2026-11-19.md` (14 source-backed web queries; two spot-checked first-hand as genuine: Seely arXiv:2511.11092 and Kapranov–Schechtman arXiv:1403.5800 — `knowledge/FRONTIERS.md` lines 710–712) plus the §29 novelty-audit line for the confinement law (`knowledge/FRONTIERS.md` row 963; scan line in `knowledge/NOVELTY-SCAN-LOG.md`). Deltas as recorded:

1. **Hansen & Ghrist, "Toward a Spectral Theory of Cellular Sheaves" (arXiv:1808.01513).** The *language and recipe* used verbatim (stalks, restrictions, sections, cellular cochain cohomology §2.2.2) — the toolkit this strand imports; no neural-network function application. Adjacent foundational work in the same scan: Curry, *Sheaves, Cosheaves and Applications* (arXiv:1303.3255); Hansen–Ghrist, *Learning Sheaf Laplacians from Smooth Signals* (2019).
2. **Seely, "Sheaf Cohomology of Linear Predictive Coding Networks" (arXiv:2511.11092; PMLR v282:478-491) — the nearest neighbor.** Writes a network's inference as a cellular sheaf, computes H⁰/H¹, reads H¹ as irreducible error patterns. Recorded deltas: (i) linear PC nets only — no ReLU, no hyperplane arrangements; (ii) the sheaf lives on the *compute graph*, not the input-space cell complex; (iii) no function representation, no storage, no perturbation locality (scout query 11).
3. **Kapranov–Schechtman, "Perverse sheaves over real hyperplane arrangements" (arXiv:1403.5800); Bapat (2018); Yuzvinsky (arXiv:2008.13700).** Constructible/perverse sheaves over real arrangements as quiver representations on the sign-vector face poset — which is exactly this project's parent/joint poset, i.e. the standing theory of the *base space*. Deltas: pure mathematics, no neural-network connection, no compute claims; the strand's definitional duty was to engage it, not re-invent it (scout query 6).
4. **Feature/data sheaves in ML: Hansen–Gebhart, *Sheaf Neural Networks* (arXiv:2012.06333); Bodnar et al., *Neural Sheaf Diffusion* (arXiv:2202.04579); Grant & Wang, *Gluing Local Contexts into Global Meaning* (NeurIPS 2026); Zhang et al. survey (arXiv:2502.15476).** Sheaves over *data* (graphs, tokens, paraphrase pairs), with H⁰/H¹ read as consistency/disagreement of features. Delta: an entirely different object — never the sheaf of a ReLU net's own local affine forms over its own arrangement. The survey itself concedes "a dearth of papers depicting actual utility of cohomology in positive degrees for general sheaves" (§3.3.2) — of which this strand's F-29.1 is a concrete instance.
5. **For the confinement law specifically (the §29 novelty audit, row 963):** Hanin–Rolnick 2019 [S-07] (perturbation qualitatively ruins region structure — no locality law); Patel–Montúfar ICML 2025 [D-26] (local complexity *averaged* over parameter perturbations — no per-move statement); Grigsby–Lindsey 2022 / Brandenburg et al. 2024 (genericity/measure-zero machinery — no move-level confinement). Recorded unclaimed delta: **the exact per-move confinement law with out-of-cohort confirmation**. Related caution quoted in the scan: Yokoyama (arXiv:2601.19056): "We do not use nonvanishing of H¹ by itself as a general obstruction criterion."
6. **Computational infrastructure:** Kastner–Shaw–Winz, cellular sheaf cohomology in Polymake (arXiv:1612.09526) — exact cohomology on polyhedral complexes exists as tooling; the project's needs were met by its own exact-RREF implementation.

**Recorded limitation of prior-art coverage:** the sheaf-side coverage is one scout-pass deep (14 queries, 2 works verified first-hand); the project's central citation register `knowledge/sources.md` carries **no dedicated sheaf-theoretic entries** (its nearest lines concern exact piecewise-affine extraction, e.g. [A-24] Robinson–Rasheed–San 2019, a different strand). No exhaustive literature search for the confinement law beyond the §29 scan line is on record.

---

## 6. Honest scope and limitations

- **The universe is designed, small, and exact.** 414 members of two hand-built families; 2-dimensional inputs; rational arithmetic. Nothing here is a statement about trained networks at scale.
- **The vacuity boundary of F-29.1.** "H¹(S_Θ) ≡ 0" is a constructive vacuity *on the designed universe*. It would be made non-vacuous by a single non-degenerate net outside the 2-hidden-unit family with H¹(S_Θ) ≠ 0; whether acyclicity persists out-of-family is the recorded open "softness scope question" (`knowledge/FRONTIERS.md` lines 705–706; exp-029 README follow-up 3). The convention fork (cosheaf vs sheaf; "H⁰" read as Γ(T_Θ)) is disclosed in the prereg and preserved here (§2.4).
- **Direction (c)'s refined status.** Single-hyperplane confinement is REFUTED (17/296); what survives is arrangement confinement, registered *with* its thinness numbers (98.4%/97.1% in-cohort base rates; 47/6147 nontrivial carriers) — the registration explicitly carries those, not the bare 6147/6147 (`audits/critique-l66b-exp029-falsifiability.md` item (7)). The stronger, symmetric, closed-form confirmation is exp-040's (base rates 0.89/0.86).
- **A-wall carrier generality is open.** All A-wall evidence lives in the ν-family form (duplicated rows (1,−ν)); whether a tilted-wall analogue exists for generic second-layer rows is the recorded open thread (λ67 item (5), scoped; exp-030 README follow-up 2).
- **The F-B bridge is a note, not a claim.** The carrier classification is recorded as "the geometric side" of a walls ⟺ pruned-type-jumps law; the type-side correspondence is explicitly left open (exp-030 README; λ67 item (6)).
- **Probe-gated posture.** The strand stands at "MARGINAL — probe-gated, not scheduled" (`knowledge/FRONTIERS.md` lines 156–159): the sheaf-cohomology layer is closed at this scope; the live content (locality + wall-type classification) proceeds only if a decision-changing question fires the §30-1 test.

---

## 7. Artifact appendix (exact paths)

**The experiments.**
- `experiments/exp-029-terminal-sheaf-census/` — FE-P1. `README.md` (findings F-29.1..F-29.7, adjudications, dated addendum, dated λ66 layer); `run_exp029.py` (PIN header + dated bug-fix layers); `run3-output.txt` + `results-e029.json` (the frozen run); **preserved halt/bug runs**: `run1-output-GFE1-HALT.txt` (G-FE-1 halt, prim_line fix), `run2-output-CONF-BUG.txt` + `results-e029-run2-CONF-BUG.json` (the BBOX sign-typo bug, recurring-error class 9); `smoke_e029.py` + `smoke-output.txt`; `debug_gfe1.py`; `debug_conf.py`–`debug_conf4.py` (debugging trail); `debug_conf5.py` + `mechanism-check.txt` (17-failure mechanism, 30/30); `debug_conf7.py` + `fd-findings-check.txt` (7 fd-loop entries); `debug_conf6.py` + `posthoc-arrangement-confinement.txt` (6147/6147); `probe-wall-completeness.py` + `probe-wall-completeness-output.txt` (the −2ν−2|w| probe).
- `experiments/exp-030-wall-carrier-outofsample/` — FE-P2. `README.md`; `run_exp030.py`; `run-output.txt` (frozen execution 2); `results-e030.json` (per-combo walls, off-wall runs, per-entry adjacency).

**Preregistrations and prior-art records.**
- `knowledge/frontiers/FE/PREREGISTRATION-FE-P1.md` (definitions §1–2, predictions §5b with the pre-committed falsifier, hand-pins).
- `knowledge/frontiers/FE/PREREGISTRATION-FE-P2.md` (out-of-sample universe §0, predictions §1, pre-committed kill criteria §4).
- `knowledge/frontiers/FE/scout-FE-report-2026-11-19.md` (14-query prior-art scan; §6 kill criteria).
- `knowledge/FRONTIERS.md` — F-E section (line 659 onward: "direction (b) CLOSED (cohomology vacuous); direction (c) survives REFINED"); line-of-sight entries lines 153–159; registration rows 962–963 and the λ77 adjudication block (lines 965–985).

**Second-hand audit records (the registration evidence).**
- `audits/critique-l66a-exp029-cohomology.md` (chunk A: recipe re-derivation; hand computations for fam(w=1,d=3,ν=1) and D5; 414/414 independent recompute; wall-set re-derivation; BBOX containment; run-2/run-3 census-half identity) + scratch `audits/scratch-l66a/` (`recompute.py`, `item3.py`, `item4.py`, `recompute-all.log`).
- `audits/critique-l66b-exp029-falsifiability.md` (chunk B: L_A hand-pin; circularity analysis + closed-form cross-check 1016/1016; base rates 98.4%/97.1%; the 2091 B-only extension; the refutable restatement) + scratch `audits/scratch-l66b/` (`audit5_handpin.py`, `audit67_census.py`).
- `audits/critique-l67-exp030-outofsample.md` (λ67: all-16-combo recompute, 0 mismatches; byte-identical rerun; print-only bug demonstration; adversarial fresh combos) + scratch `audits/scratch-l67/` (`l67_audit.py`, `l67_part2.py`, `l67_audit_output.txt`, `l67_part2_output.txt`, `e4/`).

**External source pinned by the prereg.** Hansen & Ghrist, arXiv:1808.01513v2 §2.2 (fetched live at prereg time; recipe re-verified live by the λ66-A auditor).
