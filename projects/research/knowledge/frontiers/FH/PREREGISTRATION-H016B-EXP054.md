# PREREGISTRATION — H016B / exp-054: the trained-differential
# additive-separability census (the H≡0 decision procedure on exp-024's
# frozen trained cohort + matched random control)

**Status: FROZEN 2026-11-21 (orchestrator freeze act; drafted same date
by the H016 trained-differential prereg-drafter lane — λ95; design-only:
reading + drafting + seconds-scale reads/JSON joins only; NO census run,
NO cohort retraining, NO edits to any frozen artifact). FREEZE REVIEW
RECORD (orchestrator, first-hand): (1) the §2.3 transfer lemma's algebra
verified (|rat(v)−v| ≤ 1/512 from the 1/256 tie rule; per-layer triangle
propagation; the −2δ path via H-space; the 8δ meaningfulness threshold);
(2) the cost correction verified (sec_convert totals 27,298 s ≈ 7.6 h on
this cohort per results-run3.json — independently found by the
orchestrator's exp-042 cost-defect layer, c4cfc6b); (3) the 8/36 W=0
list verified; (4) the D-B claim verified PRECISELY: LB_rect|W vs
‖H‖∞|W/4 = 0/28 strict rect wins + 3 ties on the landed exp-049 cohort
(the orchestrator's initial 27/28 probe checked the wrong comparison —
full-box LB_rect vs LB_H — retracted); (5) D-A/D-B/D-C adaptations
ADJUDICATED: all three ACCEPTED (D-A forced by the cost datum; D-B
verified with the rect-dominance asymmetry honestly registered; D-C the
60 s/net certificate-stage cap); (6) the λ92 rider UPGRADED at freeze:
the orchestrator's detector screen (audits/scratch-exp042-landing/
detector-screen-45.py, commit c4cfc6b) certified the SAME 45-net cohort's
region machinery correct IN ADVANCE (44/45 no-coincidence by the λ92
sufficient-simple condition; fold-a0-s1 flagged then verified exactly
clean — both A≠B class lines coincident-rescued, 0 certified-box grid
fails) — the "delegated to the exp-042 landing" note is superseded by
this COMPLETED certificate; (7) stale pointer noted: the draft's citation
of routing-fidelity-45.py refers to that file's pre-supersession content
(now a SUPERSEDED notice — the naive ~7.6 h design; see c4cfc6b).
Executor slot: `experiments/exp-054-h016-trained-differential/
run_exp054.py`, to be written ONLY per this freeze, status REGISTERED
NOT LAUNCHED (LAUNCHED = False, the orchestrator's one-line flip +
`--launch` launch act, house pattern). The census is seconds-to-minutes
scale per the registered design below (§5 first-hand cost honesty: the
remit's "~3 s" premise is CORRECTED there by the frozen exp-024
actuals) — but preregistration is BINDING BEFORE ANY RUN regardless of
scale: no ad hoc runs. Results PROVISIONAL until a NEW λ-numbered
second hand (GOAL.md §28 rules 11/13).

Provenance and mandate: this is the follow-up prereg that
exp-049's frozen §1.3 pre-registered as "a separate prereg if ever
pursued" (the H016 record's tail: "The trained differential remains
design-only (a separate prereg if ever pursued)"; STATE.md parks it
with "float-cohort rationalization is the blocker" — resolved
first-hand in §2 below: the parked note is STALE). The random-side
census LANDED and FOLDED (exp-049: 0/28 generic separable with exact
witnesses, 414/414 degenerate separable all collapse-explained; λ85
ACCEPT; F-C fold registered) — the trained side is the fold's open
differential.

## §1 The question

**Is the additive-separability pocket's TRAINED side different from
its random side?** The random side is settled: on the [2,2,2,1]
universe the pocket is EXACTLY the degeneracy pocket (exp-049: 0/28
generic LCG-cohort nets separable, each with an exact
vertex-certified witness + rigorous |Δ|/4 and ‖H‖∞/4 lower bounds;
414/414 degenerate nets separable, all collapse-explained; λ85
ACCEPT; folded into F-C boundary theory per the H016 record's
pre-committed rule). The trained side was never run: exp-049's frozen
§1.3 registered it DESIGN ONLY, with the bars explicitly deferred to
this follow-up prereg ("pre-committing bars for an unrun stratum from
the drafting lane would be a post-hoc trap; the follow-up prereg
freezes them").

The differential, on the fold's own terms. Training could act in two
opposite directions, and BOTH outcomes are informative:

- **Training could collapse nets INTO the degeneracy pocket** —
  producing separable (or near-separable) trained nets at a higher
  rate than the 0/28 random side. First-hand warning that this is a
  live possibility: the frozen exp-024 record shows **8/36 trained
  nets with W = 0 region walls** (read first-hand from
  results-run3.json: pwl3-a1-s0, pwl3-a1-s2, pwl3-a2-s1, xor4-a2-s0,
  xor4-a2-s2, fold-a1-s1, bump-a0-s0, bump-a2-s2 — across ALL FOUR
  tasks, not just bump) — i.e. full affine collapse already happens
  under training, and an affine net is trivially separable.
- **Training could keep nets generic** — 0 separable beyond trivial
  collapse, exactly like the random side's 0/28.

Either way the fold's F-C boundary theory gets a trained-side anchor:
a generic trained side extends the certified non-separability boundary
statement to trained functions; a pocket-side result exhibits trained
instances INSIDE the (folded) pocket. The instrument is the SAME
registered H ≡ 0 decision procedure (u(x₁) := f(x₁,0), v(x₂) :=
f(0,x₂), H := f − u − v + f(0,0); the (cell × u-strip × v-strip)
refinement; vertex-certified biconditional with both proof
obligations) — the global functional equation f = g₁ + g₂, NOT a
wall-by-wall quantity.

**Companionship + non-duplication (binding scope note):** exp-042
(H008 pocket-tilt, in flight) measures a DIFFERENT trained-vs-random
differential on the SAME 45-net cohort — per-wall GRADIENT-JUMP
CONSTANCY (wall-jump constancy, the Kahlert–Chua pocket criterion),
a local/wall-resolved instrument. exp-054's instrument is the GLOBAL
additive functional equation. Different instruments, different
falsifiers, same cohort: the two censuses are companions, not
duplicates; each lands on its own prereg and its own second hand.
exp-054 does NOT re-derive, re-run, or pre-empt exp-042's census or
its landing sweep (§6 delegates the cohort's full-box routing
fidelity there).

## §2 The blocker resolution (first-hand; the exact scope statement
## + the transfer lemma, derived with proof)

### §2.1 The parked note is STALE — the cohort IS exactly rationalized

STATE.md parks the trained differential with "float-cohort
rationalization is the blocker". First-hand resolution (exp-024
census.py read directly): the blocker as stated does not exist. The
frozen cohort construction (census.py:219–239, 264–270, 611–662) is:

1. `train_mlp` (float64, seeded: seed = 1000+100·ti+10·ai+si) →
   float weight tensors Ws, bs;
2. `rationalized_net(sizes, Ws, bs)`: every weight/bias v →
   `rat(v) := floor(256·v_exact + 1/2)/256` — the exact dyadic value
   of the float64 v, rounded to the 1/256 grid, ties toward +∞
   (registered tie rule). The result is a `rp.Net` with EXACT
   Fraction weights — exact by construction, no floats anywhere in
   the stored net;
3. **G-2 drift gate:** max |f_rat − f_float| over the registered
   64×64 probe grid (−2 + 4i/63, both axes) ≤ 1/16, per net; failures
   EXCLUDED + logged. Frozen outcome (results-run3.json, read
   first-hand): **attrition 0/36 trained + 0/9 random** — all 45 nets
   passed.

So the parked question inverts: there is no float-arithmetic
obstacle to exact certification — the question is what the
certificate on f_rat says about the float-trained function f_float.
That is a transfer question, and it resolves cleanly in three
statements (§2.2 scope, §2.3 lemma with proof, §2.4 corollary), plus
one recorded observation that makes the whole lemma belt-and-braces
(§2.5 — recorded, NOT registered as scope).

### §2.2 The exact scope statement (the registered claim boundary)

**The census decides f_rat — the RATIONALIZED trained net — and the
differential claim is scoped to rationalized-trained vs
matched-random. NO float-trained claim is registered beyond the
conditional corollary of §2.4.** This is the honest scope for three
first-hand reasons:

- The rationalized net IS this programme's canonical trained-cohort
  object: exp-024's census, the exp-039 integrity work, and exp-042's
  pocket-tilt census all define "the trained cohort" as the
  rationalized net behind the drift gate. Scoping exp-054 identically
  is what makes the two trained-side censuses companions on one
  cohort.
- The drift gate certifies closeness ONLY on the 64×64 probe grid
  over the DATA box [−2,2]² — it is a measured grid datum, not a
  uniform box bound, and it says nothing uniform about the certified
  box (first-hand: the cohort's certified boxes are huge — M ranges
  over ≈332–1196 trained / ≈1146–2417 random, results-run3.json —
  the far field where f_rat and f_float genuinely diverge).
- Separability is an EXACT identity; a uniform 1/16-closeness to a
  separable function is NOT separability. Any wording that smuggles
  "trained nets are non-separable" from "rationalized trained nets
  are non-separable" without the corollary's explicit constants is a
  breach of this scope.

### §2.3 The transfer lemma (derived here, with proof)

**Setup.** Fix one cohort net with sizes [2, h₁, h₂, 1]. Let
f_float := the exact PWL function of the float64-trained weights
(each float64 is an exact dyadic rational, so f_float is an EXACT
function of Fractions — this is census.py's own `net_from_float`
construction, line 226; no approximation is involved), and f_rat :=
the same architecture with rat(w) weights. Per-weight error: for
every weight and bias v, **|rat(v) − v| ≤ 1/512** exactly (proof:
rat(v) is the unique multiple of 1/256 minimizing |rat(v) − v| —
k = floor(256v + 1/2) is the nearest integer to 256v, ties upward —
so |256v − k| ≤ 1/2 with equality only at ties, hence
|rat(v) − v| ≤ 1/512). Let X ⊆ [−4,4]² be any closed rational box
containing the origin (the two registered cases: X = W := [−4,4]²
the frozen comparability box; X = D := [−2,2]² the data box).

**Lemma (per-layer exact propagation).** Define, all as exact
Fractions from the float weights:
- ρ := sup_{x∈X} (|x₁| + |x₂|) (= 8 for W, 4 for D);
- ε₁ := (ρ + 1)/512;
- A1_j := max over the 4 corners of X of |w¹_j·x + b¹_j| (affine
  sup on a box is at a vertex);
- ε₂_k := (1/512)·Σ_j (A1_j + ε₁) + ε₁·Σ_j |w²_float,kj| + 1/512;
- A2_k := Σ_j |w²_float,kj|·A1_j + |b²_k| (triangle bound — no
  arrangement needed);
- **δ_X := (1/512)·Σ_k (A2_k + ε₂) + ε₂·Σ_k |w³_k| + 1/512**, with
  ε₂ := max_k ε₂_k.

Then **‖f_rat − f_float‖∞,X ≤ δ_X.**

*Proof.* Layer 1: |z¹_rat,j(x) − z¹_float,j(x)| ≤ |Δw¹_j||x₁| +
|Δw¹_j||x₂| + |Δb¹_j| ≤ (ρ+1)/512 = ε₁ for all x ∈ X. ReLU is
1-Lipschitz, so |relu(z¹_rat,j) − relu(z¹_float,j)| ≤ ε₁ and
|relu(z¹_rat,j)| ≤ |relu(z¹_float,j)| + ε₁ ≤ A1_j + ε₁. Layer 2:
|z²_rat,k − z²_float,k| ≤ Σ_j (|Δw²_kj|·|relu(z¹_rat,j)| +
|w²_kj|·|relu-difference|) + |Δb²_k| ≤ ε₂_k. Iterating the same two
bounds through the linear output layer gives δ_X. Every constant is
an exact Fraction; evaluating them is a handful of corner evals and
sums — milliseconds. ∎

**Known-answer battery face (binding, §3):** the executor computes,
per net, the EXACT grid drift d* := max over the 64×64 probe grid of
|f_rat(grid pt) − f_float(grid pt)| — BOTH sides exact (f_rat via
net_eval on the rationalized net; f_float via net_eval on the
`net_from_float` net; the grid points are Fractions) — and asserts
**d* ≤ δ_D** (the measured restricted sup cannot exceed the uniform
bound; a violation is an arithmetic bug in the lemma's
implementation → assert-class divergence → VOID, never patched) and
**d* ≤ 1/16** (the frozen G-2 gate, now exact — the original
max_drift used a float64 forward pass; the exact recomputation must
confirm gate membership; a d* > 1/16 net is attrited per the frozen
rule).

### §2.4 The transfer corollary (conditional; reported per net, never massaged)

Let H_X(g)(x) := g(x) − g(x₁,0) − g(0,x₂) + g(0,0) for x ∈ X (all
four points lie in X for origin-symmetric X; this is the full-box H
restricted to X). H is linear in g and |H(g)(x)| ≤ 4‖g‖∞ (exp-049's
frozen §4(b) algebra, re-verified by λ85). Hence:

1. **(Distance transfer)** ‖H(f_float)‖∞,X ≤ ‖H(f_rat)‖∞,X + 4δ_X,
   and |d_X(f_float) − d_X(f_rat)| ≤ δ_X, where
   d_X(f) := inf{‖f − s‖∞,X : s separable on X}.
2. **(Separable case)** if f_rat is CERTIFIED separable (H ≡ 0 on
   the certified box), then s := f_rat is itself a separable witness:
   **d_X(f_float) ≤ δ_X** — the float-trained function is within
   δ_X of the additive family on X. (No claim outside X.)
3. **(Non-separable case)** if f_rat is certified NON-separable,
   then for any separable s: ‖f_rat − s‖∞ ≥ ‖H(f_rat)‖∞,X/4 (exp-049
   §4), so
   **d_X(f_float) ≥ ‖H(f_rat)‖∞,X/4 − 2δ_X**. The corollary is
   MEANINGFUL iff ‖H(f_rat)‖∞,X > 8δ_X; the executor reports h_X,
   δ_X, and the meaningfulness flag per net with exact values.
   Meaningless cases are recorded as such — never dropped, never
   rescaled.

The corollary is an explicitly-stated OUTPUT of exp-054 (per net:
δ_W, δ_D, exact drift d*, both flags), not a bar input (§4).

### §2.5 Recorded observation (NOT registered scope; freeze-time
### orchestrator option, default OFF)

The float-trained function f_float is itself EXACTLY representable
(net_from_float: dyadic Fractions; exp-024 used it for the
equivalence face), so a DIRECT exact census on the float net —
deciding f_float's separability on its own certified box with the
same instrument, no transfer constants at all — is in principle
possible. It is **NOT registered here**: it would change the frozen
cohort convention (breaking companionship with exp-024/exp-039/
exp-042), its cost is unsized first-hand (dyadic denominators at
2⁻⁵² scale through the arrangement machinery; projection only),
and the remit's scope discipline says anything stronger than §2.4
requires its own machinery decision. Recorded as a freeze-time
orchestrator option: the orchestrator MAY fold a float-net secondary
stratum at freeze (the instrument is arch-generic), but the default
registered design stands without it and NO float-net claim is
promised.

**VERDICT of the blocker reassessment (for the orchestrator's
freeze review): the transfer lemma IS derivable cleanly (§2.3 proof;
conditional corollary §2.4 with per-net exact constants); the
primary scope is the rationalized cohort (§2.2) with the corollary
carried as a per-net output. The parked "blocker" is dissolved:
float claims are neither needed for the differential nor promised
beyond §2.4.**

## §3 Frozen conventions

### §3.1 The instrument — exp-049's engine, IMPORTED (the re-derivation
### question settled by exp-049's own prereg rules)

Exp-049's prereg §2 imposed independent re-derivation of the geometry
engines on ITS executor, with the recorded reason "the smoke's
scratch geometry had two bugs found during the smoke" — i.e. the
re-derivation requirement was relative to UNTRUSTED smoke code, and
its product, `run_exp049.py`, is now the λ85-ACCEPTED frozen
instrument. The house rule that follows (exp-049 prereg §2
"Machinery" + the frozen-loader pattern used by exp-024 and exp-049
themselves): verified frozen instruments are imported unmodified.
**Exp-054's executor therefore imports `run_exp049.py` as a library
(module-import-safe first-hand: module-level count-asserts + frozen
loaders only, `__main__`-guarded) and reuses VERBATIM, with no edits
or re-derivation: `net_cells`, `arrangement_walls`, `strip_cuts`,
`refine_certificate`, `corroboration_slices`, `build_factor`,
`wall_hits_open_W`, the `FevalCache` (L1 law), and the full §7.3
battery.** Re-deriving the certificate engines would FORK the
instrument and destroy comparability with the landed exp-049
random-side values. The geometry/certificate engines are NOT
re-derived; recorded reason: λ85-accepted frozen instrument
(second-hand verified incl. an independent geometry re-derivation
and end-to-end re-runs, exp-049 README erratum layer).

**The ONE registered adaptation (flagged D-A/D-B/D-C for the
orchestrator's freeze adjudication; each deviation from a verbatim
`analyze_net` call, with first-hand reasons):**

- **D-A (skip the per-net `reps.build` pass; routing-free primary
  certificate).** exp-049's `analyze_net` stage 1 calls
  `reps.build(net)` for cross-asserts (M, n_cells), the D2
  rectangle family's region walls, `bytes_region`, and the
  collapsed classification inputs. First-hand cost truth: the frozen
  exp-024 actuals show `reps.build` on THIS cohort totals
  **27,260 s ≈ 7.6 h** (results-run3.json `sec_convert`:
  bump-a2-s1 4046 s, rnd-a2-s2 14,659 s, rnd-a2-s0 6902 s dominate) —
  the remit's seconds-scale premise dies on this datum. AND the
  build output for this cohort is exactly the λ92-suspect surface
  (§6). The registered replacement, per input:
  - M / n_cells cross-asserts → **frozen-record joins**: assert the
    certificate's (M, n_cells) EQUAL results-run3.json's per-net
    `M_box` / `n_cells` (and `final_mse`, `drift_f` byte-equality —
    the exp-042 precondition's bit-reproducibility discipline,
    upgraded to a per-net assert). Stronger than the original
    cross-assert (it also pins cohort reproducibility); mismatch →
    assert-class → VOID (never patched).
  - Region walls for the D2 rectangle family and the kink-escape
    flag → the **arrangement wall set** (already computed by the
    imported engine): kink-escape := NO ARRANGEMENT wall meets open
    W (a subset-conservative test: if it flags, f is provably affine
    on W, both ν-components provably 0 — the D4 consistency assert
    carries); the rectangle family is REPLACED by the H-only
    normalization below (D-B).
  - `bytes_region` → computed by a **LAZY `reps.build` for separable
    nets ONLY** (the byte-accounting consumer): first-hand, the
    separable stratum is exactly the wall-poor stratum — the 8
    known W=0 nets' frozen build actuals total ≈ **3.7 s** — so the
    lazy pass is seconds-scale by the frozen record.
- **D-B (primary normalization ν_H — the H component of exp-049's ν,
  taken alone).** exp-049's ν := max(LB_rect|W, ‖H‖∞|W/4)/8 needs the
  D2 rectangle family (region walls → build). First-hand
  justification for the H-only substitute: on the LANDED exp-049
  results, **LB_rect|W never strictly dominated ‖H‖∞|W/4 — 0/28 net
  wins, 3 exact ties** (results-e049.json, recomputed first-hand for
  this draft) — i.e. ν_H := (‖H‖∞|W/4)/8 = ‖H‖∞|W/32 EQUALS ν on
  the entire frozen random cohort and is a certified LOWER bound of
  ν in general. Registered consequences, stated honestly: trained
  ν_H values are lower bounds of the exp-049-defined ν (a
  rect-dominant trained net would be understated); the spectrum
  ratio r (§4) is computed over ν_H consistently within the
  trained spectrum; cross-side comparisons vs the exp-049 spectrum
  (484/5) and the matched random control carry this asymmetry in
  their wording. LB_rect|W is computed ONLY for nets whose lazy
  build ran (separable nets — where it is provably 0: Δ(f) ≡ 0 for
  separable f). β_H := (‖H(f)‖∞/4)/(2M) per-box secondary, same
  substitution.
- **D-C (the exp-049 60 s/net cap applies to the CERTIFICATE stages
  only** — stages 2–6 of analyze_net — with near-cap flagging at
  30 s; the frozen exp-049 actuals 0.09–1.28 s/net were at ≤ 5 cells
  while this cohort runs 4–26 cells (first-hand), so the projection
  is 0.1–5 s/net with the cap retained as the gate. The lazy
  builds of separable nets are governed by the frozen
  per-net actuals quoted in D-A instead of the 60 s cap.)

### §3.2 The cohort — exp-024's conventions VERBATIM (imported, as
### exp-042 did)

`experiments/exp-024-trained-net-scale-probe/census.py` is imported
as a library and used as the spec, unmodified:

- **Trained stratum (36):** tasks pwl3/xor4/fold/bump (T1–T4,
  teachers as registered at census.py:138–149); ARCHS = [[2,2,3,1],
  [2,3,2,1], [2,4,2,1]]; per-task data seeds TASK_SEED
  {pwl3:101, xor4:202, fold:303, bump:404}, X = 300 uniform(−2,2)
  samples; train_mlp(sizes, X, y, seed) full-batch SGD+momentum,
  epochs 400, lr 0.1, mu 0.9, init N(0,0.8)/N(0,0.5), LINEAR output,
  MSE; **seed = 1000 + 100·ti + 10·ai + si**; rationalized_net with
  the registered tie rule; G-2 drift gate ≤ 1/16 with exclusions
  logged (frozen datum: 0/36 attrition; ANY attrition is recorded,
  §4 answerability).
- **Matched random control (9):** `random_net(sizes,
  7000+10·ai+si)` — the exact-by-construction registered rule
  (census.py:198–216), same archs, same drift gate. THIS is the
  differential's random side (matched archs + matched exactness
  construction). The exp-038 28-net [2,2,2,1] LCG cohort (exp-049's
  stratum 1) is recorded as the BACKGROUND random-side datum —
  different universe, not the primary comparator.
- **Deterministic reproducibility is a GATE:** per-net byte-equality
  of final_mse and drift_f vs results-run3.json (D-A) + the exact
  grid drift d* (§2.3) within a registered tolerance-free assert
  d* ≤ min(δ_D, 1/16) — the exact face of the frozen float64 gate.
- **fix_output_bias is applied wherever a REGION rep is evaluated**
  (the routing-fidelity check of §6; the battery's grid_check face).
  It is NOT needed in the certificate path — first-hand verified:
  `refine_certificate`/`build_factor`/`FevalCache` evaluate the NET
  via `net_eval` (= `rp.forward`, b₃-correct), never `route_eval`;
  exp-024's own 436-check all-pass run on these b₃ ≠ 0 nets is the
  standing corroboration. The battery adds explicit b₃ ≠ 0 controls
  to pin this for THIS instrument (§3.4).

### §3.3 The box + the normalization question — resolved as exp-049
### resolved it, followed verbatim

- **Certified box per net:** B = [−M, M]² from the frozen
  `certified_box` (imported machinery), as exp-049. First-hand
  cohort profile: M ≈ 332–1196 (trained), ≈ 1146–2417 (random) —
  every certified box strictly contains W = [−4,4]² (exp-038's
  frozen comparability box), so exp-049's decision D7 (M < 4
  degeneracy) never triggers; all nets are W-interior-complete.
- **Normalization:** exp-049's resolution is followed — **per-kink
  PRIMARY** (the working-box-restricted quantity; the ν family,
  here ν_H per D-B), **per-box SECONDARY** (β family, here β_H).
  The recorded exp-049 reason (certified boxes are huge relative to
  kink structure; per-box values are box-scale-dominated) applies
  with extra force on this cohort (M up to ≈2417). The working box
  W := [−4,4]² is retained VERBATIM for cross-side comparability
  with the landed exp-049 spectrum — do NOT re-scale it to the
  cohort's data box (D is used only inside the transfer corollary).

### §3.4 The battery (all must pass before any census output)

1. Exp-049's full §7.3 battery VERBATIM (29 asserts + the merge
   regression cases; imported, unmodified) — the geometry/certificate
   engines' known-answer controls.
2. **NEW b₃ ≠ 0 controls (mandatory for this cohort — exp-049's
   controls all had b₃ = 0; every trained net has b₃ ≠ 0):**
   (i) f = relu(x₁) + relu(x₂) + 7/13 CERTIFIED separable, with the
   u-factor breakpoints [−M, 0, M] and slopes [0, 1] exactly as in
   exp-049's control (i), proving the b₃ shift rides only in the
   constant; (ii) the known-NON-separable mixed net + b₃ = 7/13
   REJECTED with the same witness/H values as exp-049's control
   (ii) — H is translation-invariant in the additive constant
   (H(f + c) = H(f); two-line check, stated in the executor doc).
3. **Transfer-machinery controls:** (i) a hand-built pair (float
   net, rat net) with a hand-computed δ_D — the executor's δ_D must
   match the hand value exactly; (ii) the exact-drift assert d* ≤ δ_D
   on ≥ 2 cohort nets (and d* ≤ 1/16, the exact G-2 face).
4. **Cohort-join controls:** ≥ 2 cohort nets' (final_mse, drift_f,
   M_box, n_cells) byte-equal to results-run3.json.
5. **Known-answer stratum control:** one known-collapsed net (e.g.
   bump-a0-s0, frozen datum W=0, affine) must CERTIFY separable with
   BOTH factors affine (0 interior breakpoints) — the C0
   classification's end-to-end known answer (exp-042's pipeline smoke
   independently corroborated bump-a0-s0's affine collapse).
6. **Universe count contract (STOP-not-guess):** 36 trained + 9
   random = 45; a per-net check-count contract recomputed from the
   code before the run (the exp-024 G-3 discipline); failed runs
   preserved verbatim; no randomness in the analysis (rngs only in
   data generation).

## §4 Frozen predictions + both-way-falsifiable bars (pre-committed
## at freeze; no post-hoc refinement without a fresh prereg — the
## exp-049 §5 discipline; these bars were deferred to THIS prereg by
## exp-049's frozen §1.3, which is why they may be set here with the
## random side known)

### §4.1 Strata (mechanical, per net; classification is
### certificate-driven, routing-free)

Let a net's certificate produce: separable yes/no; if separable, the
two factors with their interior breakpoint counts (merged canonical
form, exp-049's D3 encoding); ν_H, β_H; the §2.4 transfer outputs.
Classify:

- **C0 (trivially collapsed):** separable AND both factors affine
  (0 interior breakpoints each). Frozen prior (recorded, NOT a bar
  input, provisional pending routing fidelity): the 8 W=0 nets of
  results-run3.json. The certificate must CONFIRM each as separable;
  a C0 verdict on a net OUTSIDE that list (or a non-separable
  verdict on a net INSIDE it) is a RECORDED DIVERGENCE — routed to
  the §6 provisional machinery, never silently reclassified.
- **C1 (collapse-explained, non-trivial):** separable, not C0, with
  ≤ 1 interior breakpoint per factor — exp-049's frozen
  collapse-explained criterion, applied verbatim.
- **C2 (new-structure separable):** separable with some factor
  having ≥ 2 interior breakpoints.
- **G (generic):** certified non-separable, with exact witness,
  ν_H, β_H.

Count: S₀/S₁/S₂ = C0/C1/C2 counts among the trained survivors;
S_R := separable count among the matched random control (any
class). **The primary trained quantity is S₁ + S₂ — separable
beyond trivial collapse** (the exp-042 precedent: collapsed nets
are counted separately and NEVER as pocket evidence; here the C0
stratum's separability is a tautology of affine-ness, pre-known
from the frozen record — it is confirmation material, not a
finding).

### §4.2 Answerability gates (pre-committed; no denominator games —
### the λ82/D6 discipline)

- Drift-gate attrition: if trained survivors < 24 or random
  survivors < 6, the differential is NOT ANSWERABLE → recorded as
  such and parked; no bar adjudication proceeds over a short
  denominator (expected attrition 0 — frozen datum).
- Any battery failure, VOID, or CERT-INFEASIBLE net → the branch is
  MIXED (gate breach) and goes to the orchestrator; the census
  completes so the full state is visible (exp-049's safe_analyze
  rule).
- Kink-escape flags: if ≥ 5 trained nets are kink-escapes
  (arrangement-based flag, D-A), the spectrum sub-adjudication is
  un-adjudicable → MIXED. Flagged nets are excluded from the
  spectrum ratio and recorded, never silently dropped.
- If min ν_H over non-flagged G trained nets is 0 (a non-separable
  net whose H-support avoids W without being a kink-escape —
  exp-049's D6 case), the ratio is undefined → MIXED (no
  denominator games).

### §4.3 The branches (pre-committed, ordered — exp-049's D5 style)

1. **Gate breach (any §4.2 gate or §3.4 battery failure) → MIXED
   (gate breach).** Orchestrator; full per-net table.
2. **Random-side new structure:** any matched-random separable net
   of class C2 → **MIXED (random-pocket new structure)** — a
   separable random net beyond the collapse criterion would be new
   structure on the random side (the exp-049 28-net background was
   0/28; the matched control is expected 0/9 — NOT pre-judged, it
   is measured). Random-side C0/C1 separable nets are RECORDED
   (boundary-theory material: degeneracy-pocket instances in the
   exact random construction) and do NOT block the trained-side
   adjudication.
3. **Trained-side new structure:** S₂ ≥ 1 → **MIXED (trained
   new-structure separable).** PRE-REGISTERED FACT for the
   adjudicator (so this adjudication is pre-informed, not post-hoc):
   **T1's teacher is itself separable with a TWO-interior-breakpoint
   u-factor** (f* = relu(x₁+1) − relu(x₁−1) + x₂/2), so an
   exactly-learned T1 net would be C2 BY DEFINITION — a C2 verdict
   is only "new frontier structure" if it is NOT the teacher's own
   separable structure learned. The orchestrator adjudicates with
   this fact and the per-net mse values on the table (frozen T1
   final_mse range [0.0132, 1.036] — exact T1 learning is NOT the
   expected regime). No post-hoc refinement without a fresh prereg.
4. **Pocket-side, fold-continuation (S′F):** S₁ ≥ 1 ∧ S₂ = 0 →
   training produced NON-TRIVIAL separable nets and every one is
   collapse-explained (≤ 1 interior breakpoint per factor). **The
   result FOLDS into F-C boundary theory per the H016 record's
   pre-committed honesty line** (the pocket = the degeneracy
   pocket — now with trained-side instances: training enters the
   pocket exactly along the collapse boundary and never beyond
   it). NO new frontier. The trained-side anchor: the fold's
   boundary theory gains trained instances of collapse-into-pocket;
   the G-stratum's ν_H spectrum is the certified non-separability
   boundary material (reported whether or not the ratio clears the
   informativeness bar).
5. **Fold-continuation, empty non-trivial pocket (F′):** S₁ = 0 ∧
   S₂ = 0 → the trained pocket is EXACTLY the trivial-collapse
   (affine) stratum — training reaches separability only by FULL
   collapse, never by non-trivial decomposition. Sub-adjudication
   on the G-stratum spectrum (non-flagged trained nets): r :=
   max ν_H / min ν_H.
   - **r ≥ 4 (the exp-049 informativeness bar, carried verbatim) →
     F′-INFORMATIVE:** the fold's trained-side anchor lands —
     training keeps non-collapsed nets generic, with an informative
     certified non-separability spectrum (the trained-side boundary
     material; the registered secondaries of §4.4 compare it to
     the matched-random and exp-049 background spectra).
   - **r < 4 → KILL (the one-line negative):** 0 non-trivial
     separable trained nets AND a degenerate spectrum → park as a
     one-line negative ("the trained differential is uninformative
     at this scale: no pocket, no structure in the distances");
     H016B closes design-only-to-negative with no further work.
6. Any other outcome → **MIXED** (recorded, orchestrator, full
   table).

**Both ways informative (the §1 promise, pre-committed):** S′F and
F′-INFORMATIVE are both trained-side anchors for the folded F-C
boundary theory (instances-in-pocket vs certified-generic-spectrum);
the KILL is the honest negative the H016 record's honesty line
pre-committed; MIXED is a successful probe (gates and new structure
are findings, not failures).

### §4.4 Registered secondaries (reported, NO bars — n is small;
### descriptive only, the exp-042 statistical-honesty discipline)

- Three-way ν_H spectrum comparison: trained G-stratum vs matched
  random control (expected all-G) vs the exp-049 28-net background
  (484/5) — with the D-B lower-bound asymmetry carried in wording.
- Per-task breakdown (T1–T4) and per-arch (a0–a2); the T1
  separable-teacher stratum's ν_H vs the rest (does training toward
  a separable teacher move nets measurably closer to the additive
  family even without reaching it — the exact-arithmetic cousin of
  the H-statistic question; descriptive only).
- mse–ν_H correlation within task (does learning quality track
  additive-ness); the C0 stratum's task distribution (frozen prior:
  all four tasks — recorded for confirmation).
- The §2.4 transfer corollary per net: δ_W, δ_D, exact drift d*,
  the meaningfulness flags (how many trained nets' non-separability
  certificates transfer to the float-trained function under the
  derived constants — a per-net honest datum, expected mostly
  vacuous given 4δ ≪ h is needed; recorded, never massaged).
- Byte accounting per separable net (exp-049 §3.6 verbatim, via the
  lazy build): bytes_sep vs bytes_region_e018_convention and the
  ratio — trivially favorable for C0 nets (affine factors); the
  interesting datum is any C1 net.

## §5 Cost (first-hand honest; queue discipline)

**The remit's cost premise is corrected by first-hand data.** The
drafting mandate projected "~45 nets × 0.06 s ≈ 3 s + cohort rebuild
~1 min". The 0.06 s/net figure is the W2-smoke subsample sizing, and
it does NOT transfer: the frozen exp-024 actuals show the dominant
per-net cost is `reps.build`, totaling **27,260 s ≈ 7.6 h across the
45 nets** (three pathological nets: bump-a2-s1 4046 s, rnd-a2-s2
14,659 s, rnd-a2-s0 6902 s; the wall-poor nets are sub-second —
first-hand from results-run3.json `sec_convert`). A verbatim
`analyze_net`-per-net design would therefore be a HEAVY serial job
(~7.6 h + certificate), not seconds-scale. The registered design
(§3.1 D-A/D-B/D-C) removes `reps.build` from the primary path and
restores the light classification honestly:

- **Cohort rebuild:** train_mlp ≈ 0.026 s/net × 36 ≈ 1 s (frozen
  actual) + random_net construction (instant) + rationalization
  (instant) + the exact drift gate d* (2 × 4096 exact `net_eval`
  per net ≈ 0.2–1 s/net → ≤ ~1 min all 45).
- **Certificate pass (the imported exp-049 engine stages 2–6):**
  frozen exp-049 actuals 0.09–1.28 s/net at ≤ 5 cells; this cohort
  runs 4–26 cells (first-hand) → projection 0.1–5 s/net, total
  ≤ ~4 min worst-case, expected 1–2 min. 60 s/net cap (D-C),
  near-cap flag at 30 s.
- **Transfer arithmetic (δ_W, δ_D):** milliseconds/net.
- **Routing-fidelity battery (§6):** the per-net probe-grid check is
  the exp-024 frozen 64×64 equivalence convention — ~1–2 s/net
  (exp-024's own equivalence face ran at this cost inside its
  census), ≤ ~2 min all 45.
- **Lazy builds (separable nets only):** ≈ 3.7 s total for the
  frozen W=0 list + any C1 (wall-poor by the same token; each
  individually flagged if it exceeds its frozen actual by > 2×).
- **TOTAL: ≈ 5–10 min single-CPU at nice 20, serially within
  itself.** Classification: LIGHT-MINUTES — it fires in an
  auditor/verification slot per the queue discipline, NEVER
  preempting the heavy serial queue, and never concurrently with
  more than the program-wide budget of minutes-scale jobs (at
  registration time two minutes-scale jobs are in flight — exp-054
  does not launch until a slot is free; the launch is the
  orchestrator's act).
- The full-verbatim alternative (per-net `reps.build`, ~7.6 h) is
  NOT registered; if the orchestrator's freeze review overrides
  D-A, exp-054 must be re-classified HEAVY and re-queued behind the
  frozen serial tail — recorded here so the override carries its
  cost honestly.

## §6 The λ92 rider: routing fidelity + the corrupt-net provisional rule

**The census rides `reps.build` region machinery — lazily (D-A), but
it still touches it — and the λ92 finding (reps.py:185–188 one-bit
filter, :198 _hamming1_pairs, :96–101 sign-not-scale
canonical_line; the silent A≠B misroute stratum) therefore applies
to this experiment. Registered discipline:**

1. **First-hand dependency analysis (recorded; the second hand
   re-derives it):** the PRIMARY certificate path touches reps.py
   ONLY via `canonical_line` (in `arrangement_walls`) and
   `net_eval`. `canonical_line`'s defect mode is sign-not-scale:
   scale-variant representatives stay DISTINCT (verified first-hand
   at reps.py:96–101 — the sign flip is a bijection on
   representatives, no information is lost), so the arrangement wall
   set errs ONLY toward SUPERSETS, which per exp-049's frozen D1
   adjudication never invalidates the certificate (extra cuts only
   refine strips; affinity is preserved on smaller subregions).
   `net_eval` = `rp.forward` — ground truth, b₃-correct (exp-024's
   436-check all-pass run on these very nets). The λ92 defect sites
   (reps.py:185–188/:198 — the gluing adjacency) are NOT on the
   certificate path. The certificate verdicts are therefore
   mechanically independent of the known defect sites.
2. **The routing-fidelity check is part of the executor's battery
   (binding).** Template: `audits/scratch-exp042-landing/
   routing-fidelity-45.py` (deterministic rebuild → `R.build` →
   `fix_output_bias` → exact `grid_check`), applied per net with the
   **frozen 64×64 probe-grid box (−2,2)², step 4/63** — the cohort's
   own frozen equivalence convention (exp-024 census.py:502; the
   kink structure of trained nets lives in the data region, so the
   probe grid is the faithful fidelity face for THIS cohort).
   **Cost honesty (first-hand): the 45.py template's own grid choice
   — full certified box, step 1/2 — is infeasible here (M up to
   ≈2417 → 10⁷–10⁸ points/net, hours per net); the full-box sweep
   is DELEGATED to the exp-042 landing lane, where it is already
   pre-staged for the SAME 45-net universe — exp-054 does NOT
   duplicate it (the §1 companionship).** If the exp-042 landing
   sweep has produced its corrupt list before exp-054 fires, the
   executor cross-references it per net; else the probe-grid check
   is exp-054's own face and the full-box verdict stays pending.
3. **The corrupt-net rule (binding):** any net flagged corrupt by
   the probe-grid check, by the exp-042 landing sweep, or by a
   recorded C0/W=0 divergence (§4.1) is recorded, never silently
   dropped; **ALL of its outputs (verdict, stratum class, byte
   accounting, ν_H) are PROVISIONAL pending the R1+R3 machinery
   repair** (experiments/exp-018-exact-rep-efficiency/
   REPAIR-PREREG-R1R3.md) and the post-repair re-run. Per item 1,
   the certificate verdict is EXPECTED to survive the repair (it is
   defect-site-independent) — the provisional flag is the honest
   bookkeeping, not a doubt cast on the certificate mechanics.
4. **Byte accounting and the W=0 prior are the routing-dependent
   outputs** (both consume `reps.build`): they are reported with the
   provisional flag per net, and the §4.1 C0-divergence rule routes
   any disagreement to the provisional machinery.

## §7 Second hand + adjudication (per GOAL.md §28)

- Results are PROVISIONAL until a second hand by a NEW λ-number
  assigned at launch from the free sequence (NOT λ95, NOT any staged
  designation — rule 13). Per §28 rule 11, the second-hand prompt
  is SMALL: file paths for selective reading (this prereg,
  run_exp054.py, results-e054.json, the exp-049 prereg §2/§4, the
  exp-024 census.py, results-run3.json), never sources pasted
  inline; a larger-context model variant if available.
- **Mandated adversarial items:**
  1. **The transfer lemma (§2.3):** re-derive the per-layer
     propagation independently (the relu 1-Lipschitz step; the A2
     triangle bound's soundness; the 1/512 tie-rule bound); attempt
     a counterexample; re-verify §2.4's constants (the 4‖g‖∞ H-face
     and the h > 8δ_X meaningfulness threshold) and re-run the
     hand-value battery case.
  2. **The b₃ ≠ 0 controls** end-to-end (the new battery face this
     cohort requires) + exp-049's battery reproduction.
  3. **Re-run ≥ 3 cohort nets + ≥ 1 known-collapsed net end-to-end;**
     confirm verdicts, witnesses, ν_H, β_H, factors, and the
     transfer outputs to the exact rational.
  4. **Cohort reproducibility joins:** re-verify the per-net
     final_mse/drift_f/M/n_cells byte-equality vs results-run3.json
     on ≥ 2 nets under the auditor's own hands.
  5. **The ν_H substitution (D-B):** re-verify the 0/28
     rect-dominance datum on results-e049.json; audit the
     registered lower-bound asymmetry wording in the results layer.
  6. **The routing-fidelity discipline:** verify the probe-grid
     check ran per net; verify corrupt nets are flagged provisional
     and counted; re-derive the §6.1 dependency analysis
     (canonical_line superset-erring; net_eval b₃-correctness).
  7. **Adjudicate the branch against the §4 bars as frozen** — no
     post-hoc refinement; a MIXED stays MIXED; the KILL parks.
- The census never freezes any claim wording: the fired branch's
  wording is fixed by this prereg and remains PROVISIONAL until the
  second hand. The FOLD acts (S′F/F′ into F-C's record as a dated
  layer) are the ORCHESTRATOR's; this prereg only pre-commits the
  trigger conditions (§4.3). MIXED outcomes go to the orchestrator
  with the full per-net table. The H016 record's and STATE.md's
  park notes are updated by the orchestrator at landing (this lane
  touched neither).

## §8 Draft status, sources read first-hand, and what this lane did
## NOT touch

**Status: DRAFT-FOR-ORCHESTRATOR-REVIEW.** Nothing here is frozen;
the D-A/D-B/D-C adaptations, the §2.5 option, the bars, and the
cost classification are DRAFT pre-commitments for the orchestrator's
first-hand freeze review (the CLAIMA §12 / exp-049 freeze-layer
precedents). Sources read first-hand for this draft:
hypotheses/H016-additive-separability-census.md (all dated layers
incl. the RESOLVED-BY-FOLD tail);
experiments/exp-049-h016-separability-census/ (README, run_exp049.py
in full, results-e049.json — incl. the LB-component recomputation
0/28 rect-dominance); PREREGISTRATION-H016-EXP049.md (all sections
incl. the freeze layer and §1.3's deferred-bars rule);
experiments/exp-024-trained-net-scale-probe/census.py (in full) +
results/results-run3.json (cohort profile, W=0 list, M range,
sec_convert actuals, attrition 0); PREREGISTRATION-H008-EXP042.md
(the frozen pipeline + companionship);
audits/scratch-exp042-landing/routing-fidelity-45.py;
PREREGISTRATION-CLAIMA-CENSUS.md §12 (house freeze style);
knowledge/CRITIC-PROTOCOL.md units λ92/λ93 (the rider's context);
GOAL.md §28; STATE.md's parked note. Seconds-scale compute performed
by this lane, all reads/JSON joins: the results-run3.json /
results-e049.json queries quoted above (cohort profile, LB-component
dominance, build-actual totals); NOTHING was retrained, NO net was
rebuilt, NO census was run, no frozen artifact, hypothesis record,
STATE.md, or experiment file was edited; the only file created is
THIS prereg (plus the CRITIC-PROTOCOL tail registration, append-only).

Exploratory expectations (honesty, no claim status — the census
decides): the frozen priors point toward the F′ family (8/36
trivial-collapse; wall-rich trained nets at final_mse ≥ 0.013 are
poor candidates for exact separability), but S₁ ≥ 1 is a genuine
live possibility precisely because training collapses structure —
the bars are set so every outcome lands somewhere honest.
