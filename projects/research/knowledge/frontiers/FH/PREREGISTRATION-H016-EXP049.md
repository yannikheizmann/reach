# PREREGISTRATION — H016 / exp-049: the certified additive-separability census

**Status: DRAFT — NOT FROZEN; orchestrator review pending; freezing is an
orchestrator act.** Drafted 2026-11-21 by the H016 prereg-drafter lane
(NON-compute: reading + drafting + seconds-scale design self-checks only;
no census run). Executor: TO BE WRITTEN only after freezing, as
`experiments/exp-049-h016-separability-census/run_exp049.py`, registered
NOT LAUNCHED and appended to the frozen serial queue tail (house
pattern). Results PROVISIONAL until a NEW λ-numbered second hand
(rule 13). Sources read first-hand for this draft:
hypotheses/H016-additive-separability-census.md (all dated layers),
audits/scratch-w2-smoke/W2-SMOKE-REPORT-2026-11-21.md + w2_smoke.py,
PREREGISTRATION-H004-EXP048.md incl. the λ82 correction layer,
PREREGISTRATION-H012-EXP046.md, GOAL.md §26–§27.

## §1 The object

The certified additive-separability census. For a PWL net f on its
certified box B = [−M, M]²: is f(x₁,x₂) = g₁(x₁) + g₂(x₂) EXACTLY
(decided, not sampled)? Three strata:

1. **Cohort census (the primary object):** the full 28-net exp-038
   cohort (NETS list verbatim: [2, 3, 5, 6, 15, 22, 23, 27, 30, 7, 8,
   9, 10, 11, 12, 14, 16, 17, 18, 19, 20, 21, 24, 26, 29, 1, 4, 25],
   loaded via the frozen `exp-028 run_fc1.py::random_net` LCG loader,
   imported unmodified).
2. **Degenerate-family pass (the honest kill-condition stratum, where
   separability is most plausible):** exp-028's collapsed
   configurations, ALL of them — the 408 family nets (exp-013's
   `net_wnu(w,d,nu)` universe: 3 WS × 17 DS × 8 NUS) + the six D-nets
   (D1, D1p, D2, D3, D4, D5; exp-016 NETS) = **414 nets**.
3. **Trained-cohort differential (exp-024's frozen nets): REGISTERED
   AS DESIGN ONLY — NOT RUN at exp-049.** A follow-up prereg (exp-049b
   or successor) may run it ONLY if the random-side census lands
   (i.e. if a branch fires that the trained side could differentially
   inform). Design (frozen here, executed nowhere): the exp-024 cohort
   via its frozen conventions — 4 tasks × 3 archs × 3 seeds
   (1000+100·ti+10·ai+si), rationalized (tie rule), G-2 drift gate
   ≤ 1/16 with exclusions logged (expected 0); same procedure per net;
   the differential question = certified separable fraction trained
   vs random. Its bars are NOT pre-committed here (pre-committing
   bars for an unrun stratum from the drafting lane would be a
   post-hoc trap; the follow-up prereg freezes them).

## §2 The registered decision procedure (per net, exact throughout)

The slice-residual H-procedure (provenance: the W2 smoke note upgraded
the probe from measurement to DECISION PROCEDURE; the smoke file is
cited as PROVENANCE, NOT as a trusted source — see the hard
re-derivation requirement below).

- **Construction.** Anchor a := (0, 0) ∈ B (B is origin-symmetric with
  M > 0; if the anchor lies ON a wall, f(0,0) is still well-defined —
  f is continuous — and every step below is unaffected; registered
  note). Slices u(x₁) := f(x₁, 0), v(x₂) := f(0, x₂). Residual
  **H(x) := f(x) − u(x₁) − v(x₂) + f(0,0)**.
- **Biconditional (the decision statement).** f is separable on B ⟺
  H ≡ 0 on B. (⇐: H ≡ 0 exhibits f = u + v − f(0,0), a sum of
  univariate functions. ⇒: for f = g₁+g₂, H = f − f(x₁,0) − f(0,x₂) +
  f(0,0) ≡ 0 identically.) Both directions are two-line algebra; the
  executor writes them out in the executor doc.
- **Refinement.** H is continuous PWL and AFFINE on each full-dim
  subregion of the (arrangement cell × u-strip × v-strip) refinement.
  Strip cuts at wall crossings: the u-strip cut set is
  **U := {x₁ ∈ [−M,M] : (x₁, 0) lies on some wall} ∪ {−M, M}**, i.e.
  ALL crossings of the slice line {x₂ = 0} with the wall set, exactly
  (no grid, no dyadic approximation — E-028d grid-slip discipline);
  V likewise on {x₁ = 0}.
- **Proof obligation (binding on the executor, replaces the smoke's
  affinity spot-checks).** The executor must PROVE: (i) u is affine on
  each closed strip between consecutive cut points — via: the
  components of (slice line) ∖ (∪walls ∪ ∂B) each lie in a single
  arrangement cell interior, where f is affine; consecutive distinct
  cut points bound one such component, and continuity closes the
  endpoints; AND (ii) the COINCIDENT case — a wall CONTAINING the
  slice line: then breakpoints of the slice restriction can occur only
  at crossings with OTHER walls (along a wall, the adjacent-cell
  structure changes only at wall-arrangement vertices, and any vertex
  ON the slice is a transversal crossing by another wall, hence in the
  cut set); if EVERY wall contains the slice, the restriction is
  affine outright (both adjacent affine pieces agree on it). This
  coincident-wall case is exactly adversarial item (a) of §10 and the
  executor's proof must discharge it explicitly, not by spot-check.
  (The smoke's ¼/½/¾ collinearity spot-checks are CORROBORATION ONLY
  and may be retained as such; they are not the certificate.)
- **Certificate.** Separability is certified ⟺ H = 0 at ALL vertices
  of ALL full-dim subregions (an affine function vanishing at a
  full-dim polygon's vertices vanishes on it; the full-dim subregion
  closures cover B — coverage itself gated, §7). NON-separability is
  certified by any single nonzero vertex value together with the
  point and the exact rational value (a rigorous witness).
- **Machinery.** The frozen census machinery (`reps.build`,
  `certified_box`, `net_eval`, the exp-018/exp-017 namespace) is used
  VERBATIM as ground truth — no replication of its loops (the smoke's
  light-weight replication was a smoke-only economy). ONLY the
  refinement geometry (exact polygon vertex enumeration, CCW ordering,
  exact convex clipping) is new code.

**HARD REQUIREMENT — independent re-derivation (binding).** The
executor must RE-DERIVE the geometry engines (polygon vertex
enumeration, orientation, clipping) INDEPENDENTLY, with its own
self-tests, and must NOT import or copy `audits/scratch-w2-smoke/
w2_smoke.py`. Recorded reason (the smoke's own report): the scratch
geometry had TWO bugs found and fixed DURING the smoke — a
Green's-theorem orientation slip and a Python `id()`-based cache
collision. Consequences registered as laws: (L1) no `id()`-keyed
caches anywhere (content-keyed only); (L2) every polygon area/shoelace
computation carries an orientation sign check (or an
orientation-free formulation); (L3) the self-test battery must include
known polygons AND the two known-answer control nets of §7.

## §3 Registered outputs (per net, all exact Fractions)

1. separable: yes/no (vertex-certified per §2);
2. if no: the exact witness (point coordinates + H value) — reported
   verbatim, no rounding;
3. the rigorous L∞ distance lower bound to the additive family
   (components + max, §4);
4. both normalizations of the bound (§4), with the per-kink value the
   pre-committed bar quantity;
5. n_cells, n_walls, M, n_subregions_checked, strip counts |U|, |V|,
   wall-clock seconds per net (and per stage);
6. if yes (separable): the exact univariate representation (both
   factors: ordered exact breakpoints + exact slopes + exact
   intercept) and the BYTE ACCOUNTING: bytes_sep := UTF-8 length of
   the canonical two-factor piecewise encoding, compared against the
   frozen bytes_region column (exp-018 §4 tables) — bytes_sep,
   bytes_region, and the ratio reported. (This is the measurable-
   benefit leg: 1D storage, two-lookup evaluation, GAM-style exact
   plots.)

## §4 The distance lower bound (rigorous, exact) — and the
## pre-committed design

Two registered lower-bound instruments, both rigorous, both exact.

**(a) The four-corner rectangle bound (smoke-provenance, classical).**
For any separable s and any axis-aligned rectangle
[xa,xb]×[ya,yb] ⊆ B: Δ(s) ≡ 0 and |Δ(g)| ≤ 4‖g‖∞ (telescoping), so

  **‖f − s‖∞ ≥ |Δ(f)|/4**,  Δ(f) := f(xa,ya)+f(xb,yb) − f(xa,yb) − f(xb,ya).

**(b) The H-sup bound (NEW — derived in this drafting lane, flagged
for orchestrator + second-hand scrutiny; two-line proof).** H is
linear in f and H(s) ≡ 0 for every separable s, so H(f) = H(f − s),
and pointwise |H(g)(x)| ≤ |g(x)| + |g(x₁,0)| + |g(0,x₂)| + |g(0,0)|
≤ 4‖g‖∞. Hence for every separable s:

  **‖f − s‖∞ ≥ ‖H(f)‖∞/4.**

‖H‖∞ is certified exactly at the subregion vertices of §2 (H affine
per full-dim subregion) at ZERO extra cost — and it is kink-local in
content (H of any affine function is identically 0, so the far field
contributes nothing to H's variation), which is precisely the property
the smoke's rectangle design lacked. The registered per-net distance
lower bound is **LB := max(LB_rect, LB_H)** with both components
reported; each is valid independently.

**Pre-committed rectangle design (for LB_rect).** The smoke's
box-corner rectangles were far-field-dominated (recorded reason); the
registered design MUST and does include kink-proximal rectangles:
- Base_x := U ∪ {x-coordinates of all pairwise wall intersections
  inside B} ∪ {x-coordinates of all wall ∩ box-edge intersection
  points}; Base_y likewise with V. All exact.
- G_x := sorted dedup of Base_x ∪ {exact midpoints of consecutive
  Base_x elements}; G_y likewise.
- Rectangle family R := all [xa,xb]×[ya,yb] with (xa,xb) a
  (1st or 2nd)-successor pair in G_x and (ya,yb) likewise in G_y
  (index gap ≤ 2 per axis). This family contains box-corner-adjacent,
  slice-proximal, AND arrangement-vertex-proximal (kink-proximal)
  rectangles by construction.
- LB_rect := max over R; LB_rect|W := max over R|W := rectangles fully
  inside the working box W := [−4, 4]² (exp-038's frozen comparability
  box; BOXLO/BOXHI convention).

**Normalizations (both reported; the bars pre-commit to per-kink).**
- Per-box (secondary, smoke continuity): β := max(LB_rect, LB_H)/(2M).
  The smoke's recorded reason: certified boxes are huge relative to
  kink structure (M = 81, 595/2, 521/66 on the subsample) and per-box
  values are box-scale-dominated.
- **Per-kink-region (PRIMARY, the bars): ν := max(LB_rect|W,
  ‖H‖∞|W/4)/8**, where ‖H‖∞|W is the certified H-sup over the
  working box (vertex-exact on the refinement clipped to W). The
  working box excludes the far field by construction and is the
  programme's frozen cross-net comparability scale.
- Honest flag: a net whose wall structure does not intersect W may
  have vacuous ν-components (both maxima 0); such nets are FLAGGED
  kink-escapes, reported with per-box values only, and EXCLUDED from
  the spectrum ratio denominator of §5 — recorded, never silently
  dropped. If ≥ 5 of the 28 nets are kink-escapes, the spectrum
  sub-adjudication is un-adjudicable → MIXED (no denominator games;
  the λ82 dropped-net lesson).

## §5 Registered predictions and bars (both ways; DRAFT numbers,
## pre-committed at freeze, no post-hoc refinement without a fresh
## prereg — §27 rule 8)

Let S28 := # separable among the 28 cohort nets; D414 := # separable
among the 414 degenerate-pass nets.

- **SEPARABLE-POCKET (S) branch:** S28 ≥ 1. Every separable cohort net
  gets the §3 byte accounting (the pocket's size is then the finding,
  with per-net univariate-vs-region storage comparison).
- **EMPTY-POCKET (E) branch:** S28 = 0 AND D414 = 0 → the pocket is
  EMPTY at every scale tested; the distance SPECTRUM becomes the
  finding, on the pre-committed normalization ν. Sub-adjudication
  (pre-committed): over the non-flagged cohort nets, let
  r := max ν / min ν. **Spectrum-INFORMATIVE if r ≥ 4** (the subsample
  already spread ≈6–14× at n = 3 under this design — see §8 sizing;
  a ≥4× cohort spread is structure worth boundary-theory work).
  **Spectrum-DEGENERATE if r < 4** → near-zero variance: the honest
  kill of the H016 record fires — park as a one-line negative, no
  frontier.
- **FOLD (F) branch — the record's pre-committed fold:** S28 = 0 AND
  D414 ≥ 1 AND every separable degenerate net is COLLAPSE-EXPLAINED
  ⟺ each of its two univariate factors has ≤ 1 breakpoint (the
  exp-028 recorded collapse modes: family nets collapsing to a single
  univariate hinge; D-net dead rows, e.g. D1 = relu(x₁+1)+relu(x₂+1))
  → the pocket is EXACTLY the degeneracy pocket: the finding FOLDS
  into F-C's boundary theory (separability ⟺ collapse) and NO new
  frontier is opened. This adjudication rule is pre-committed here
  because the H016 record pre-commits it.
- **MIXED:** any other outcome — in particular: a separable degenerate
  net that is NOT collapse-explained (a factor with ≥ 2 breakpoints:
  genuinely new structure), a kink-escape count ≥ 5, or any §7 gate
  firing. MIXED is recorded with the full per-net table and goes to
  the orchestrator; NO post-hoc refinement without a fresh-cohort
  preregistration.

Exploratory expectation (honesty, no claim): the smoke's 0/3
subsample and the drafting-lane sizing (11/11 sampled degenerate
configs separable, §8) point toward the F branch; the census decides.

## §6 The fold adjudication rule (restated; pre-committed)

If the pocket = exactly the degeneracy pocket (F branch), exp-049's
finding is folded into the F-C boundary theory (separability ⟺
collapse) as a dated layer on the F-C record — NOT a new frontier.
The orchestrator folds; this prereg only pre-commits the trigger
condition (§5 F).

## §7 Gates (pre-committed; the λ82 design lessons applied)

1. **Certification gate (K2-analog, absolute):** every reported value
   (separability, witnesses, LB components, ν, β, byte counts) must be
   EXACT-ARITHMETIC vertex-certified per §2/§4. Any sampling-based
   value in the results layer is a breach (floats permitted ONLY as
   clearly-marked decimal renderings OF exact values). The E-028-d
   grid-slip law applies: no dyadic or approximate strip cuts anywhere.
2. **Coverage gate (λ82: a certificate evaluated only on the
   construction's own points is vacuous):** the separability
   certificate must cover the WHOLE certified box, and this is
   verified independently of the certificate points: the exact sum of
   full-dim subregion areas (shoelace, Fractions, with the L1/L2
   orientation laws) must equal (2M)² EXACTLY, per net. Any mismatch
   → the run is VOID for that net and re-registered, never patched.
3. **Known-answer controls (scope gates to what can actually fail —
   the λ82 lesson that a cross-validation exercising only the zero
   case validates nothing):** the executor's self-test battery must
   pass, before any census output is reported: (i) the known-SEPARABLE
   control relu(x₁)+relu(x₂) is CERTIFIED separable; (ii) a known
   NON-separable control (e.g. the smoke's mixed net) is REJECTED with
   positive LB; (iii) known polygon/area cases for the re-derived
   geometry (unit square, a triangle, one irrational-vertex-style
   rational case).
4. **K-analog cost gate:** any single net whose full §2+§4
   certification exceeds **60 s** (single CPU, nice 20) is recorded
   CERT-INFEASIBLE with the stage reached; ≥ 1 such net FORCES the
   MIXED branch (the bar adjudication never proceeds over a
   short denominator).
5. **Void rule:** any assert-class divergence from the frozen
   conventions, or any gate 1–4 breach, voids the affected output;
   re-registration, never silent patching.

## §8 Cost honesty (registered; first-hand sizing where stated)

- Smoke subsample (provenance, scratch engine): 0.02–0.06 s/net for
  the smoke's smaller design (rand02/11/25; report §1 of the smoke).
- **Drafting-lane sizing self-check (2026-11-21, first-hand, seconds-
  scale, NOT a census run):** the FULL registered §2+§4 design
  (enlarged kink-proximal rectangle families + working-box restriction
  + H-sup) measured **0.1–0.3 s/net** on the three smoke nets
  (rand02: 2397 rectangles, 0.3 s; rand11: 0.1 s; rand25: 0.1 s;
  scratch post-fix engine — sizing only, the executor re-derives).
- **Degenerate-family pass sizing (first-hand, 11-net sample: all six
  D-nets + 5 family representatives across phase cells):**
  **≤ 0.02 s/net** (4–5 cells, ≤ 2 walls each, M ≤ 10). Full 414-net
  pass projected ≤ ~15 s.
- Projections from first-hand sizing: 28-net census ≈ 3–10 s;
  degenerate pass ≈ 5–15 s; **the whole of exp-049 is seconds-scale
  compute** (well under a minute single-CPU), run serially at nice 20
  in the frozen queue. The executor reports per-net and per-stage
  actuals; any net within 2× of the 60 s cap is flagged in the results
  layer regardless of the gate outcome.
- Trained differential (design-only, §1.3): not costed here beyond
  the H012-cohort census datum (~6 s mean per trained net for
  `reps.build`); its sizing belongs to the follow-up prereg.

## §9 Scope and novelty boundary (from the H016 record's verified
## anchors — binding on any claim layer)

The Δ₁Δ₂ mixed-difference separability criterion is CLASSICAL and in
active circulation (nearest neighbor: Di Cecco, "The Quadrilateral
Loss", arXiv:2607.20201 — training/behavioral side on sampled point
pairs; verified first-hand by the orchestrator, folded SCAN-AMEND
2026-11-21). NAM (arXiv:2004.13912) builds additive nets by
architecture; interaction detection (arXiv:1705.04977) and the
Friedman–Popescu H-statistic are weight-reading/sampled; GAM theory is
an estimation framework. **Novelty is scoped to the certification
package ONLY:** the exact vertex-certified decision procedure on the
refinement, the rigorous distance lower bounds (incl. the H-sup
bound), the census with byte accounting, and the degeneracy-pocket
boundary statement. Any results layer must say so; no claim beyond
that boundary. Also recorded: the H016 proposal's original per-cell
Δ₁Δ₂ sketch cannot decide anything by itself (affine-zero per cell by
construction — the smoke's finding); the registered object is the
H-procedure.

## §10 Second hand

A NEW λ-number (assigned at launch from the free sequence — NOT any
staged designation; rule 13). Mandated adversarial items:

1. **Biconditional airtightness at coincidences:** re-derive the §2
   proof obligation independently — in particular the slice/wall
   COINCIDENT case and the anchor-on-wall case; try to exhibit a net
   configuration where the strip cut set is incomplete under the
   registered rule.
2. **The bounds as stated:** verify |Δ(f)|/4 (classical) AND scrutinize
   the NEW ‖H(f)‖∞/4 bound (linearity of H, H(s) ≡ 0, the 4‖g‖∞
   triangle inequality); attempt a counterexample configuration.
3. **Independent re-derivation of the geometry engines** (the recorded
   smoke bugs are the reason); compare against the executor's on ≥ 3
   cohort nets + ≥ 2 degenerate nets + both known-answer controls.
4. Re-run ≥ 3 cohort nets end-to-end; confirm separability verdicts,
   witnesses, LB components, and the ν/β values to the exact rational.
5. Adjudicate the branch outcome against the §5 bars as frozen (no
   post-hoc refinement; a MIXED stays MIXED).

## §11 Draft status

This file is a DRAFT for orchestrator review. Nothing is frozen; the
bars and numbers above are DRAFT pre-commitments; freezing (with any
orchestrator edits folded as the frozen text) is an orchestrator act.
Exploratory observations cited (smoke report; drafting-lane sizing:
degenerate sample 11/11 separable, cohort-sample sizing 0.1–0.3 s/net,
per-kink spread at n = 3 already ≈6–14×) carry NO claim status
(GOAL.md §18) and inform expectation only — the census decides. No
STATE.md, hypothesis file, or other knowledge file was touched by this
drafting lane.

---

**[FROZEN 2026-11-21 — ORCHESTRATOR FREEZE LAYER (the header's DRAFT
status is superseded by this layer; the text above is frozen
VERBATIM, no edits):** reviewed in full first-hand. Freeze
adjudications: (1) the judgment call — the degenerate-family pass
is the FULL 414-net universe (408 family + 6 D-nets), not a
sample: approved (≤ ~15 s projected removes all sampling
objections at trivial cost); (2) the NEW ‖H(f)‖∞/4 bound —
VERIFIED FIRST-HAND by the orchestrator before freezing: H linear
in f; H(s) ≡ 0 for separable s = u+v by two-line algebra;
pointwise |H(g)(x)| ≤ 4‖g‖∞; H affine on each full-dim subregion
of the registered refinement, so ‖H‖∞ is vertex-exact — the bound
is sound and kink-local (H(affine) ≡ 0); the second hand's
mandated counterexample hunt (§10 item 2) stands; (3) the
original candidate's per-cell Δ₁Δ₂ sketch correctly recorded as
vacuous by construction (§9) — the registered object is the
H-procedure; (4) COMPUTE CLASSIFICATION: exp-049 is LIGHT
(seconds-scale: 28-net census ≈ 3–10 s + degenerate pass ≈ 5–15 s
projected from first-hand sizing; well under the 60 s/net cap) —
it is NOT a heavy-queue item: after executor registration with
the §7 self-test battery passing, the run is sanctioned under
the CPU policy's seconds-scale light-work clause (concurrent
with heavy jobs), serially within itself, nice 20; (5) executor
duty: written next per §2's hard independent-re-derivation
requirement (L1–L3 laws binding), registered NOT LAUNCHED with
the self-test battery passing; the run itself is a separate
orchestrator launch act after executor review. Freezing authority:
GOAL.md §26 prereg discipline; the drafting lane's provenance
(sessionID ses_e025fb6adffeWBgMMwqD8EeH1W) and sizing noted;
exploratory observations (11/11 degenerate sample separable;
subsample ν-spread ≈6–14×) carry NO claim status — the census
decides.]
