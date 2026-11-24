# NOTE-4 — The tropical type key and the refined wall–corner equality law

Consolidated mathematical note (frontier F-B), written 2026-11-22 for a reader who has
never seen this repository's internal machinery. Every load-bearing number carries an
exact file path. Statuses: PROVED / MACHINE-VERIFIED-ON-CORPUS / CONJECTURED, plus the
audit verdicts VERIFIED / FLAW as recorded in the frozen audit reports.

## 1. Abstract (plain language)

Replacing multiplication by addition, and addition by "take the larger", turns ordinary
algebra into *tropical* arithmetic — and in that arithmetic a ReLU network (units output
the larger of zero and a linear expression) is a difference of two "pick-the-max"
expressions. That correspondence is known (2018). This note records what our programme
added on top of it, in a deliberately tiny laboratory: a family of 408 small networks,
every one computing the very same simple function while its internal wiring varies. For
each network we compute a finite **type key** — a checklist of shape facts about its
pick-the-max expressions, read directly off the parameters. The confirmed law,
independently re-executed by a second audit team: the type key changes at exactly **144
of the 408** parameter settings, and those 144 are exactly the settings our separate
bookkeeping had already flagged as "walls" — places where the representation's
structure, not the computed function, changes. Neither side misses anything (144 = 144;
0 and 0 mismatches). A registered companion law says *which* shape facts flip at each
wall; one boundary-detail correction to it is included.

*(183 words.)*

## 2. What goal this serves

**Interpretability, at toy scale — honestly.** The strand's registered goal property:
"INTERPRETABILITY (the tropical type key reads representation degeneracy directly off
parameters) at toy scale" (knowledge/FRONTIERS.md:133–141, the F-B row of the
LINE-OF-SIGHT TABLE). The concrete promise: a cheap, purely combinatorial signature
that flags degeneracy strata of a representation without running the full census
machinery (knowledge/frontiers/FB/scout-FB-report-2026-11-19.md §5). No compute or
storage claim is made: the semiring-evaluation compute leg was NO-GO'd on documented
complexity walls; storage outside the degenerate pocket is barriered by monomial blowup
and tropical circuit lower bounds (scout report §3(c), §6; FRONTIERS.md:322–325). The
corpus is a designed family of 408 two-input, width-2/3 networks — a laboratory, not a
benchmark.

## 3. Definitions from scratch

### 3.1 Tropical (max-plus) arithmetic and the ReLU correspondence

The **max-plus semiring** is (ℝ ∪ {−∞}, ⊕, ⊗) with a ⊕ b := max(a, b), a ⊗ b := a + b.
A **tropical polynomial** is a finite maximum of affine functions, F(x) = max_i
(a_i·x + b_i); the affine functions are its "monomials". (The min-plus dual replaces
max by min; we use max.) Correspondence to ReLU nets: ReLU(ℓ(x)) = max(ℓ(x), 0) is a
tropical polynomial with two monomials; nonnegative-weight compositions stay tropical
polynomials, and arbitrary signs split the network function as **f = P − Q**, a
difference of two tropical polynomials (a *tropical rational map*) — positive-weight
part P, negative-weight part Q. The dictionary "linear regions ↔ Newton-polytope
vertices, decision boundaries ↔ tropical hypersurfaces" is **prior art**
(Zhang–Naitzat–Lim 2018; §6) and is *not* claimed here.

### 3.2 The laboratory family (exp-013)

One designed 3-layer family (experiments/exp-013-nu-family-phase-diagram/
run_exp013.py:37–43):

- **Layer 1** (2 units): u₁ = ReLU(w·x₁ + δ),  u₂ = ReLU(x₂).
- **Layer 2** (3 units): z₁ = z₂ = ReLU(u₁ − ν·u₂) (two *duplicate* rows — deliberate
  degeneracy), z₃ = ReLU(u₂).
- **Output**: y = z₁ − z₂ + z₃.

Since z₁ = z₂ identically, **y ≡ ReLU(x₂) for every (w, δ, ν)** — the forward function
is constant across the family; every statement below is about the *representation*, not
the function (knowledge/frontiers/FB/PROOF-ATTEMPT-wall-law.md:15–20). Universe: the
**408-net grid**, w ∈ {1, −1, 2} × δ ∈ 17 rational values × ν ∈ 8 values
(run_exp013.py:95–98). Input box [−2, 2]² (the "small box") plus a machinery-computed
**certified big box** [−M, M]² containing all relevant kink-line intersections
(experiments/exp-017-tropical-sizes-probe/tropics.py:19–21, 277).

### 3.3 Local vocabulary (session coinages, expanded)

- **Parent.** A sign pattern s ∈ {0,1}² of the layer-1 units, indexing the input-box
  cell where u₁, u₂ have fixed signs; "full-dim" = that cell is 2-dimensional. Four
  parents: (0,0), (0,1), (1,0), (1,1).
- **Masked form.** On parent s, each layer-2 unit restricts to an affine function.
  Workhorse example, at parent (0,1) (u₁ off, u₂ on): z₁|(0,1) = −ν·x₂,
  z₃|(0,1) = x₂, subset-sum {z₁, z₃} ↦ (1−ν)·x₂ (PROOF-ATTEMPT-wall-law.md:35–39).
  Three degenerate parameter values: **ν = 0**: z₁|(0,1) = 0 — a monomial dies
  (*reader-sign*: the rows stop reading u₂); **ν = 1**: {z₁,z₃} ↦ 0 — the pair-sum dies
  (*kink-cancellation*); **ν = −1**: z₁|(0,1) = x₂ = z₃|(0,1) — two distinct monomials
  coincide (raw-expansion coincidence).
- **Type key (KEY 2).** The canonical pruned tropical *type*: a finite, purely
  combinatorial signature built from (i) per full-dim parent: the monomial labels
  (bit-tuples over the side's live rows; P-side rows z₁, z₃, Q-side row z₂), grouped
  into classes by equal exact affine form, **pruned to the surviving upper-hull
  classes** (keep only monomials maximal somewhere on parent ∩ certified box — the
  Newton-polytope / concave-envelope reduction), plus small-box cell counts
  cells_P(s), cells_Q(s) with a (−1,−1) infeasibility marker; (ii) four **glued piece
  counts** on the small box — P_B, Q_B, ref_B, f_B: pieces after merging
  sign-combination cells carrying equal P-forms / Q-forms / (P,Q)-pairs / full forms
  (tropics.py:17–18, 246–251), nicknamed **small_glob**; (iii) the same four counts on
  the certified box (**big_glob**: P_R2, Q_R2, ref_R2, f_R2). Exact rationals
  internally; only the discrete structure is recorded, so key equality is
  byte-identity of finite data. Full definition: exp-026 PREREGISTRATION.md:24–41.
- **Jump point / W_trop.** p = (w, δ, ν) is a jump point if KEY 2 changes under at
  least one of the six axis perturbations p ± ε·e_i (ε = 1/256; i ∈ {w, δ, ν}). No
  false positives; a missed stratum would need to be tangent to all three axes —
  impossible for codimension 1 (PREREGISTRATION.md:42–50).
- **Wall.** A locus in *parameter space* across which the canonical representation's
  structure changes while (here) the function does not. The machinery-registered
  inventory **W_FA2** = grid points on: ν = 0 (reader-sign), ν = 1 (kink-cancellation),
  δ = ±2|w| (**strength edges** — the line w·x₁ + δ = 0 enters/exits the box),
  δ = 2ν + 2|w|, ν > 0 (**tilted / corner wall**). PREREGISTRATION.md:52–57.
- **Shadowed.** Degenerate loci that are *not* walls: ν < 0 tilted loci and corner loci
  δ = −(2ν + 2|w|) whose touched corner lies outside the (1,1)-parent (exp-022's
  registered refinement; PREREGISTRATION.md:110–115).
- **Sliver.** At ν → 0 the wedge {0 ≤ u₁ < ν·x₂} collapses to a sliver hugging the
  u₁-line, present iff that line cuts the box: |δ| ≤ 2|w|
  (ANALYSIS-FB2-carrier-correspondence.md:29–40).
- **Mech.** The recorded list of KEY-2 components differing between a base key and its
  perturbed key (see §5). **Carrier:** the geometric box-event a wall is (e.g. edge
  walls: the u₁-line exiting/entering the box kills/births parents). **Second hand
  (λ-numbers):** independent audit sessions that re-derive or re-execute results
  before registration ("two hands at birth").

### 3.4 The two law-forms

- **The =-law (equality law; finding 112 core, F-26.1): W_trop = W_FA2** as sets of
  grid points — the canonical tropical type jumps exactly on the registered wall
  locus and nowhere else.
- **The ≤-law (sliver sub-law, F-26.6 side):** at a ν = 0 reader-sign point, the
  component parent(1,1).cells jumps **iff** the sliver is present, iff **|δ| ≤ 2|w|**
  (non-strict form; the strict form uses |δ| < 2|w|). Which boundary points mismatch
  which form is exactly what ERRATUM E-26.1 corrects (§4.4).

## 4. The results

Registration: finding 112 (F-26.1/26.2/26.3 core) and F-26.6 REGISTERED 2026-11-20 on
second-hand λ63 ACCEPT (knowledge/CRITIC-PROTOCOL.md:4107–4138, UNIT 86 adjudication;
status paragraph knowledge/FRONTIERS.md:282). λ63 audited six items: **5/6 VERIFIED,
1 FLAW** (audits/critique-l63-finding112.md:245–271) — the flaw is the E-26.1
exception-set correction; it does not touch the equality law.

### 4.1 F-26.1, the =-law. STATUS: MACHINE-VERIFIED-ON-CORPUS, independently re-executed

Run 2 (adjudication run, exact rationals, ε = 1/256):

```
W_FA2 points: 144; W_trop (KEY 2) points: 144
falsifier A (wall, NO jump): 0     falsifier B (jump, NOT wall): 0
```
(experiments/exp-026-wall-corner-locus-equality/fb1b-run-output.txt:17–20; per-point
data fb1b-results.json, verdict block `wfa: 144, wtrop: 144, fa: 0, fb: 0`.)

λ63 did not just re-tabulate: it **re-ran the entire census** (408 points × 6
perturbations, machinery imported verbatim, exact Fractions; scratch
audits/scratch-l63/) at a *finer* diff vocabulary than the original key. Three
independent determinations agree (strata math = 144; fb1b jump flags = 144; re-run =
144; falsifier lists empty both ways), and all 264 non-jump points have an **empty diff
in all six directions at the finest vocabulary** — the equality is not an artifact of
the coarse key (critique-l63-finding112.md:34–67). A **census law, not a theorem**
(§4.6, §7).

### 4.2 F-26.2/26.3/26.4/26.5, the companion rows. STATUS: MACHINE-VERIFIED-ON-CORPUS + λ63 VERIFIED

- **F-26.2 (mechanisms).** Each wall species is detected by a characteristic key part:
  ν = 1 purely by glue-merges (P_B / P_R² drops); CIII-side reader-sign purely by
  surviving-label-class structure at parent (0,1) where every glued count is constant;
  edges and corner walls by per-parent counts + P_B. Component frequencies over the 144
  jump points: parent(1,1) 147, small_glob 124, parent(0,1) 114, big_glob 88, parents
  (1,0)/(0,0) 24 each (exp-026 README.md:57–66). λ63: edge+ 24/24, edge− 24/24, tilted
  8/8 with **zero deviations**; fb1b's mech matches the re-run token-for-token at all
  144 points (critique-l63-finding112.md:70–97).
- **F-26.3 (shadowed calm).** Every shadowed locus is CALM under KEY 2 — tropical
  visibility tracks the shadowing refinement exactly (README.md:66–73); λ63: calm even
  at the finest vocabulary (critique-l63-finding112.md:235–242).
- **F-26.4 (mirror invariance).** KEY 2(w, δ, ν) = KEY 2(−w, δ, ν) for all 136 mirror
  pairs, 0 mismatches (fb1b-run-output.txt:25).
- **F-26.5 (three-way separation).** The RAW expansion has exactly one extra
  coincidence stratum, ν = −1: all 45 ν = −1 grid points show a raw-partition diff with
  zero KEY-2 diff, and no other raw-only stratum exists; hence **raw expansion ⊋
  canonical pruned form = machinery wall locus** (README.md:77–87;
  fb1b-run-output.txt:21–23). λ63 re-verified the run-1 structure this delimits: all 42
  run-1 false jumps ν = −1, partP-only (critique-l63-finding112.md:53–57).

### 4.3 Run 1 — the refutation that shaped the law (preserved verbatim)

Run 1 refuted the law as naively pre-stated: W_FA = 151 vs W_trop = 189; 4 falsifier-A
hits (all ν < 0 tilted — shadowed, over-included) and 42 falsifier-B hits (all ν = −1,
raw-partition-only — key over-detection). Three dated corrections (E-FB1-a/b/c) were
written before run 2 (PREREGISTRATION.md:91–119; fb1-run-output.txt:17–23). The
refutations are themselves data: they delimit the canonicalization (F-26.5) and confirm
the shadowing refinement tropically (F-26.3).

### 4.4 ERRATUM E-26.1 — the ≤-law's exception set

**STATUS: FLAW found by λ63; correction registered as part of F-26.6.**
The ANALYSIS note's sliver-law paragraph states the **≤-form** ("iff |δ| ≤ 2|w|", 48/51
agreement on the 51 reader-sign jump points) but named the 3 mismatches as the
**edge−-superposed** points (1,−2,0), (−1,−2,0), (2,−4,0). That identification is
wrong for the stated law; the note mixed the two boundary conventions
(critique-l63-finding112.md:100–148, the audit's single FLAW):

- **≤-form as stated:** the 3 mismatches are the **edge+-superposed** points **(1, 2,
  0), (−1, 2, 0), (2, 4, 0)** — sliver present (|δ| = 2|w|) but parent(1,1).cells
  absent from the first-direction mech (the edge+ pattern {parent(0,0).cells,
  parent(0,1).cells, small_glob} carries the jump). At the edge− points the ≤-law
  *agrees*.
- **Strict < form:** the mismatch set is exactly the edge− triple — the note's
  originally named exception set belongs to the strict law, not the one stated.
- The two readings agree everywhere except the six boundary points δ = ±2|w|; the
  count 48/51 is right either way.

The one-line erratum is a dated layer on the ANALYSIS note
(experiments/exp-026-wall-corner-locus-equality/ANALYSIS-FB2-carrier-correspondence.md:149–184),
and F-26.6 was registered **with** it (CRITIC-PROTOCOL.md:4132–4138). F-26.1/26.2/26.3
and the union law are unaffected.

### 4.5 F-26.6, the component–carrier correspondence

**STATUS: MACHINE-VERIFIED-ON-CORPUS (descriptive, in-grid) + REGISTERED (with
E-26.1); out-of-sample companion registered.**

**The law:** at every registered wall, the set of KEY-2 components that jump is exactly
the set of components attached to the wall's geometric carrier — edge walls flip exactly
the dying/born parents' components; the tilted wall kills exactly the parent-(1,1)
wedge components; reader-sign rewrites exactly the reader-form components (plus the
sliver's (1,1) cells when present); kink-cancel merges exactly the (0,1)-parent hull
forms (ANALYSIS-FB2-carrier-correspondence.md:49–69). Verified rows: edge+ 24/24,
edge− 24/24, tilted 8/8 (0 deviations, including all 8 superposed points); u₁-live
kink sub-law 8/8 (the 8 small_glob-absent points exactly the named dead set); the
2-point superposition residue (±1, 4, 1) verified as recorded — and superseded by the
note's own UNION CALIBRATION, which λ63's re-run confirms
(critique-l63-finding112.md:152–192).

Adversarial (is any "exact" row an artifact of vocabulary coarseness?): the glob tokens
ARE provably coarse (f_B never moves; P_B/Q_B split by stratum) **but no exactness row
breaks under full refinement** — the UNION law re-verifies with 0 violations over all
144 points at the finest grain, and the hidden sub-structure is itself lawful
(reader-carrier → Q_B, kink-carrier → P_B) (critique-l63-finding112.md:195–231).

**Out-of-sample companion.** The union form of the law (per-wall canonical component
patterns, the ≤-conditional load-bearing) was preregistered for fresh w ∉ {1, −1, 2}
and REGISTERED via second-hand λ68 ACCEPT 2026-11-20: 144/144 exact, all four kill
criteria zero, per-point unions byte-identical to the frozen record
(knowledge/frontiers/FB/PREREGISTRATION-FB-P2.md; CRITIC-PROTOCOL.md:4169–4189;
FRONTIERS.md:989). Fresh in w, still inside the designed ν-family form.

### 4.6 The general statement. STATUS: CONJECTURED (proof-attempt stage)

The census has no counterexamples; a closed-form derivation of the canonical pruned
type for the whole ν-family (all w ≠ 0, all δ, all ν) is written at note-level rigor
with a machine audit of 552/552 exact comparisons — recorded as CANDIDATE pending its
own second hand and the registered out-of-sample probe FB-P3
(knowledge/frontiers/FB/PROOF-ATTEMPT-wall-law.md:1–11). Not yet a registered theorem;
the 144=144 law stands on the census + independent re-execution.

### 4.7 The broader claim — degeneracy detection from parameters

**STATUS: open falsifiable test, NOT (yet) a result.** The strand's registered
path-to-goal test: "the tropical type key detects degeneracy OUT
of the designed family (walls ⟺ pruned-type jumps on random/cohort nets). FAILS if the
correspondence proves to be a family artifact" (knowledge/FRONTIERS.md:71–74). That
out-of-family test has **not** been executed; the line-of-sight verdict is "DEFENSIBLE
but thin" (FRONTIERS.md:133–141). §4.1–4.5 are scoped to the designed family (plus the
fresh-w extension).

## 5. Worked example: one wall, one calm point, one boundary catch

**The wall (w, δ, ν) = (1, 0, 1) — kink-cancellation.** The net is N(1, 0, 1); the
function is ReLU(x₂) as always. The registered wall is {ν = 1}. Tropical side (§3.3's
workhorse forms): at parent (0,1) the P-side subset-sum {z₁, z₃} has form (1−ν)·x₂,
which degenerates to the zero form exactly at ν = 1 — a monomial dies, glued counts
drop. The frozen per-point record (fb1b-results.json, key "(Fraction(1, 1),
Fraction(0, 1), Fraction(1, 1))"):

```
class: CI; strata: ["kink-cancel"]; wfa: true; jump: true
dirs: ["n+", "n-"]                    ← only ν-perturbations move the key
mech: ["small_glob…", "big_glob…"]     ← only glued counts move
```

The key is constant in all four w/δ directions and jumps only when ν crosses 1 —
detected purely by glue-merges, as F-26.2 predicts (exp-026 README.md:57–59). The point
counts on both sides of the =-law ledger: one of the 144 = 144.

**The calm point (1, −3, 1/2).** δ = −(2ν + 2|w|): a masked-form corner locus the
machinery SHADOWS (touched corner outside the (1,1)-parent). Record: strata
["shadowed-corner"], wfa: false, jump: false, dirs: [], mech: [] — calm on both sides;
the point appears among the predicted calm in fb1b-run-output.txt:24. Tropical
visibility tracks shadowing exactly (F-26.3).

**The boundary catch (1, 2, 0).** A reader-sign point superposed on the edge+ wall
(δ = 2|w|). The sliver is present, yet the recorded first-direction mech is
{parent(0,0).cells, parent(0,1).cells, small_glob} — parent(1,1).cells does not jump in
the first direction. This is one of the three ≤-law mismatches ERRATUM E-26.1 names
(§4.4; critique-l63-finding112.md:114–116).

## 6. Nearest prior work and the exact delta

The ReLU↔tropical **correspondence itself is owned by prior work** — the programme
claims zero credit for re-observing it (scout report §6, reason (i): "The
correspondence itself is thoroughly published — zero credit available for re-observing
it"). References below are from the frozen scout session's fetched sources
(scout-FB-report-2026-11-19.md §1–§2) and the 2026-11-20 novelty re-audit; none
invented.

1. **Zhang, Naitzat, Lim — "Tropical Geometry of Deep Neural Networks", ICML/PMLR 80,
   2018 (arXiv:1805.07091; repo anchor [C-01]).** Establishes: ReLU nets ≡ tropical
   rational maps; decision boundaries ↔ tropical hypersurfaces; linear regions ↔
   Newton-polytope vertices; depth separation; explicit monomial blowup with depth.
   **Delta vs this note:** generic-parameter dictionary; no normal-form statement for a
   *fixed* net, no degenerate-regime treatment, and no computed equality between a
   canonical type's jump locus and any registered wall inventory on a concrete
   universe. Our objects: the *pruned canonical* type key, its exact jump census, and
   the 144=144 equality.
2. **Lezeau, Walker, Cao, Bhatia, Monod (arXiv:2405.20174; [C-02]).** The first-party
   computational tropical framework: exact region computation from the tropical form
   with correctness proof, monomial pruning, Hoffman constants, TropicalNN.jl/OSCAR.
   **Delta:** generic-oriented; no function-preservation guarantee for pruning, no
   size/type laws against the weight list, nothing on the degenerate/wall regime. Our
   pruning is the *canonicalization* whose jump locus is the object of study.
3. **Brandenburg, Loho, Montúfar — "The Real Tropical Geometry of Neural Networks"
   (arXiv:2403.11871; [C-27]).** Subdivides *parameter space* of tropical-rational
   classifiers into semialgebraic pieces fixing the decision-boundary combinatorial
   type, plus a classification fan (normal fan of the activation polytope) — the
   closest published thing to "walls are tropical corner loci". **Delta (mandatory
   nearest neighbor per the novelty scans):** generic, decision-boundary-level
   observable; fans never computed for concrete architectures in exact arithmetic;
   degenerate measure-zero strata untreated. Our observable is the canonical
   *representation's* structural class at function-identity level, computed exactly,
   with a shadowing refinement distinguishing visible from invisible corner loci
   (FRONTIERS.md:288–297; knowledge/frontiers/NOVELTY-SCAN-LOG.md:81–96).
4. **Canonical-form uniqueness (classical + formalized).** Uniqueness of the
   upper-hull reduced tropical form is known, even Lean-formalized
   (tomdif/tropical-nets-lean); "Minimal Representations of Tropical Rational
   Functions" (arXiv:2205.05647) gives monomial-complexity minimality, unique in d = 1,
   conditional in d = 2, up-to-linear. **Delta:** canonicity of the *form* is theirs;
   new here is the *jump-locus law* of that canonical form, the three-way separation
   raw ⊋ canonical = walls (F-26.5), and its use as a degeneracy detector.
5. **Classical function-side jump objects (carrier-side nearest neighbors).**
   Kang–Chua 1977 ([C-28]; per-hyperplane jump coefficients), Griewank–Walther 2020
   (abs-linear kink structure), Brandenburg–Grillo–Hertrich ICLR 2025 ([C-26];
   breakpoints ⊆ facet union of every compatible complex). **Delta:** they own the
   *function-side* per-hyperplane jump decomposition; the unclaimed step — registered
   scoped-novel in the programme's novelty scan — is the *parameter-space carrier
   attachment* (jumps = unions of components attached to specific carrier events) with
   byte-identity at census scale (NOVELTY-SCAN-LOG.md:108–123; FRONTIERS.md:989).
6. **Jukna — Tropical Circuit Complexity (Springer 2023; survey arXiv:1406.3065).** A
   **barrier**, not a claimant: tropical circuits can be exponentially smaller than
   expanded tropical forms, with superpolynomial lower bounds. **Delta:** none claimed
   — this is why storage/compute claims here are scoped to the degenerate pocket or
   withdrawn (scout §3(a)/(c)).

**Summary of the exact delta.** Not the correspondence, not pruning, not canonical-form
uniqueness. New: (i) the **degenerate/box-restricted regime** — published tropical-NN
work is generic-oriented; nobody had computed either side (canonical-type jump locus;
registered wall inventory) exactly on a concrete enumerated universe with degeneracies
and compared (scout §3(b)(i)); (ii) the **refined equality law 144=144/0/0** with the
shadowing refinement; (iii) the **three-way separation** delimiting the right
canonicalization; (iv) the **type key as a cheap degeneracy detector** reading
structure directly off parameters — the strand's open out-of-family test (§4.7); (v)
the **carrier attachment** (F-26.6 with E-26.1) and its fresh-w out-of-sample
confirmation.

## 7. Honest scope and limitations

- **A census law, not a theorem.** Universe-scoped: 408 nets, 2 inputs, box [−2,2]²,
  closed boundary convention (exp-026 README.md:101–108); the general statement is at
  CANDIDATE/proof-attempt status (§4.6).
- **ε-perturbation test**: sound for codim-1 strata through grid points; does not
  certify absence of strata *between* grid points (README.md:109–111).
- **Designed-family risk.** The laboratory is one deliberately degenerate family
  (constant function, duplicate rows). Out-of-family detection is the open falsifiable
  test and may yet fail (§4.7); the fresh-w extension covers new w values, not new
  architectures.
- **First-direction vs union semantics.** Run-2 tabulations record the *first jumping
  direction's* diff only; all "jumped components" rows are first-direction claims
  unless stated otherwise, superseded — without retraction — by the union calibration
  (ANALYSIS note's PRECISION CORRECTION + UNION CALIBRATION, :89–145), both confirmed
  by λ63's re-run.
- **E-26.1 stands as part of the record.** The sliver-law exception-set error was real,
  caught by the second hand; the corrected statement is part of F-26.6's registration
  (§4.4). Three further prose-count slips on the FB-P2 side (kink 16→12, calm 48→52,
  reader 4+8) are dated errata, none load-bearing (PREREGISTRATION-FB-P2.md:103–117).
- **Vocabulary coarseness** of the glob tokens is real (f_B never moves; P_B/Q_B split
  by stratum) but no exactness row breaks under full refinement
  (critique-l63-finding112.md:195–231).
- **Scout-session tooling caveat (source reliability).** websearch was dead in the
  frozen scout session (zero results on every query, verified on 3 varied queries); all
  prior-art fetching ran via webfetch (DuckDuckGo HTML + the arXiv export API), every
  load-bearing source in the scout's table was fetched and read that session, and
  sources whose snippets did not show authors are flagged (scout report, line 4 — e.g.
  tropical-nets-lean's authors remain unrefereed/unclear). The 2026-11-20 novelty
  re-audit re-fetched its sources claim-phrased. No finite search proves absence; the
  standing rule keeps novelty characterizations without their ≥3-works scan PROVISIONAL
  — F-26.6's scientific status is untouched
  (audits/novelty-reaudit-2026-11-20.md:395–405).
- **No compute/storage claims.** Semiring-evaluation compute is NO-GO (min-plus
  products ≡ APSP; only approximate element-level log-domain hardware exists); storage
  only in the degenerate pocket, barriered by [C-01] blowup and Jukna's circuit bounds
  (scout §3, §6; FRONTIERS.md:322–325).
- **Known pointer slips (cosmetic, recorded):** the λ63 remit cited fb1-results.json
  where the 144=144 data lives in fb1b-results.json / fb1b-run-output.txt
  (critique-l63-finding112.md:59–62), and fb1b's final print line still says
  "results -> fb1-results.json" (fb1b-run-output.txt:28) — a stale print; λ63's re-run
  used the correct data and reproduced everything.

## 8. Artifact appendix (file paths)

- `knowledge/notes/NOTE-4-tropical-type-key.md` — this note.
- `audits/critique-l63-finding112.md` — the authoritative λ63 second-hand adjudication
  of finding 112 + F-26.6: Items 1–6, the 5/6 verdict, the E-26.1 FLAW evidence
  (:100–148), the fine-vocabulary re-run (scratch in `audits/scratch-l63/`, incl.
  `l63-rerun.json`).
- `experiments/exp-026-wall-corner-locus-equality/` — the primary experiment, two runs
  preserved verbatim:
  - `PREREGISTRATION.md` — KEY-2 / W_trop / W_FA definitions, predictions, the dated
    E-FB1-a/b/c correction layer (all before run 2).
  - `README.md` — F-26.1…F-26.5 statements, correction log, scope.
  - `run_fb1.py`, `fb1-run-output.txt`, `fb1-results.json` — run 1 (the 151/189
    refutation state, verbatim).
  - `run_fb1b.py`, `fb1b-run-output.txt`, `fb1b-results.json` — run 2 (the adjudication
    run; 144/144 verdict; per-point strata/jump/mech).
  - `ANALYSIS-FB2-carrier-correspondence.md` — the F-26.6 candidate note: PRECISION
    CORRECTION, UNION CALIBRATION, **ERRATUM E-26.1** (:149–184), λ68 dated note
    (:186–195).
- `knowledge/frontiers/FB/scout-FB-report-2026-11-19.md` — frozen scout report:
  prior-art table, tooling disclosure (line 4), novelty gap, GO/NO-GO.
- `knowledge/frontiers/FB/PREREGISTRATION-FB-P2.md` — union law's out-of-sample (fresh
  w) preregistration + dated prose-count errata.
- `knowledge/frontiers/FB/PROOF-ATTEMPT-wall-law.md` — the closed-form theorem
  (CANDIDATE; machine audit 552/552).
- `knowledge/FRONTIERS.md` — F-B status paragraph (:282), LINE-OF-SIGHT TABLE F-B row
  (:133–141), path-to-goal test (:71–74), component–carrier interchange row (:989).
- `knowledge/CRITIC-PROTOCOL.md` — UNIT 86 (λ63 adjudication, :4107–4138); UNIT 87
  (λ68 union-law ACCEPT, :4169–4189).
- `audits/novelty-reaudit-2026-11-20.md` — the §29 novelty re-audit
  (provisional-novelty regime incl. F-26.6, :395–405).
- `knowledge/frontiers/NOVELTY-SCAN-LOG.md` — claim-phrased scans (F-31.1 union law
  :108–123; wall-locus closed form :81–96).
- `experiments/exp-013-nu-family-phase-diagram/run_exp013.py` — family definition
  `net_wnu` (:37–43) and the 408-grid (:95–98).
- `experiments/exp-017-tropical-sizes-probe/tropics.py` — the tropical machinery
  imported verbatim (masked forms, tropical box, certified box, `pruned_hull`);
  internal prior art (exp-017 P-D′/P-F/P-E).
- Note: `audits/FINDING-2026-11-20-restriction-sign-drop.md` is a **different** finding
  (an exp-037 hinge-restriction sign bug, verified first-hand, no banked result
  invalidated) — it is *not* the E-26.1 record; do not conflate the two.
