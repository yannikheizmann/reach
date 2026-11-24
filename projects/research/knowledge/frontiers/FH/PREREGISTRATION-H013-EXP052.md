# PREREGISTRATION — H013 / exp-052: the iterative-root Tier-1 factorization census

**Status: FROZEN 2026-11-21 — the orchestrator's freeze act; the
first-hand review layer is §13 (ALL §7 control values verified
first-hand against the frozen loader + hand re-derivation — the
first clean control table of the wave; D1–D12 approved; D10
adjudicated with a dated note at the λ84 report; bars confirmed).**
Drafted 2026-11-21 by the H013 prereg-drafter lane (NON-compute: reading + drafting + hand
arithmetic only; NO census run, NO engine execution). Executor: TO BE
WRITTEN only after freezing, as
`experiments/exp-052-h013-iterative-root-census/run_exp052.py`,
registered NOT LAUNCHED and appended to the frozen serial queue tail
(house pattern). Results PROVISIONAL until a NEW λ-numbered second
hand (rule 13). Sources read first-hand for this draft:
hypotheses/H013-iterative-root-factorization.md (ALL dated layers:
the record, the smoke note, the folded design-repair amendment, the
λ84 verification layer with S1/S2), math/notes/M012-width2-
determinant-obstruction-squares.md (PROVEN; scope flags binding),
audits/critique-l84-h013-lemma-f.md (the second hand; its §iv cohort
re-derivation and S2 are this battery's core),
audits/scratch-h013-repair/H013-REPAIR-CASE-ANALYSIS.md incl. the
DATED CORRECTIONS LAYER (A1 rank-1 sub-case, F1, E1, D1),
audits/scratch-h013-repair/h013_repair_checks_output.json (the join
target — provenance verified first-hand, §7.6),
audits/scratch-w2-smoke/w2_smoke.py lines 623–626 (the rand02/11/25
↔ netid 2/11/25 mapping, verified first-hand),
experiments/exp-038-dualpair-forms-census/run_exp038.py line 52 (the
NETS list), PREREGISTRATION-H015-EXP051.md (house format incl. §13/§14
freeze lessons), PREREGISTRATION-H014-EXP050.md (§13 controls
standard), GOAL.md §26–§27 (rule 8: both-way falsifiable bars,
pre-committed).

## §0 The central design problem, stated up front (do not paper over)

**Tier 1 is a ONE-SIDED kill instrument, and INCONCLUSIVE is its
dominant expected outcome.** The honest subsample lift tally is
1 KILL (rand02, h = x₁) / 8 inconclusive, and the 8 are CORRECT at
the piece level (positive det products, or all-singular cell slopes
by the row-sign proofs — the S2 layer, orchestrator-hand-verified).
A census whose likely landing is "mostly inconclusive" is legitimate
ONLY if the prereg pre-commits what each landing actually tells us.
This draft does three things, none of which hides the one-sidedness:

1. **Every verdict — kill AND inconclusive — carries an EXACT
   CERTIFICATE** (§2.5). An INCONCLUSIVE is never "no information":
   it is a certified scope statement (positive det product ⇒ no
   negative piece slope is possible AT ALL; zero product ⇒ every
   piece slope is singular — the F1 reading; empty fully-active
   region ⇒ the all-active pattern is unrealizable). The registered
   product in EVERY branch is the full per-combo decision table with
   certificates — a scoped map of where the obstruction CAN bite,
   not just where it does.
2. **The kill-count distribution itself is the both-way falsifiable
   object** (§5). The branches make "kills are common enough to
   matter" (E) and "Tier 1 never fires at cohort scale — it is not a
   practical instrument" (K) BOTH genuine, pre-committed landings,
   with a sparse-map middle (M) whose registered finding is the map
   itself. Per GOAL.md §27 rule 8, no strand survives on an
   unfalsifiable bar: each branch's consequence is pre-committed
   (§6).
3. **The law of the instrument, stated once and binding on every
   claim layer:** INCONCLUSIVE ≠ "is a square". Tier 1 can only
   EXCLUDE factorization (by M012/S1, within the width-2
   all-square family, for K = 2 only). It can never certify
   factorizability, and this census registers no existence claim of
   any kind.

**House arithmetic guard:** no pair-level question is registered
here (the census is per (net, lift), never cross-net). Wherever a
cohort pair count could appear it is C(28,2) = **378** (hand-derived;
the 276 miscount is twice-caught in the house record and does not
recur here because no pair scan exists in this design).

## §1 The object

The Tier-1 determinant-obstruction census on the full 28-net
exp-038 cohort × the registered lift family.

- **Cohort:** the full 28-net exp-038 cohort, NETS list verbatim:
  [2, 3, 5, 6, 15, 22, 23, 27, 30, 7, 8, 9, 10, 11, 12, 14, 16, 17,
  18, 19, 20, 21, 24, 26, 29, 1, 4, 25], loaded via the frozen
  `exp-028 run_fc1.py::random_net` LCG loader, imported UNMODIFIED.
  28 nets × 3 lifts = **84 (net, lift) combinations** — the census
  denominator.
- **The object per combination:** the lift F_h = (f, h): ℝ²→ℝ² of the
  census-form net f (W₁ = I, b₁, W₂, b₂, outw), with h ∈ {x₁, x₂,
  x₁+x₂} — the record's registered lift family (§4.2 table; queue
  item 2 "28-net × 3-lift"). F_h is itself a [2,2,2,2] census-form
  net with W₃ = rows (outw; h-row). The factorization question:
  F_h = G∘G for a width-2 all-square-layer ReLU net G (any depth —
  the S1 form)?
- **The battery (registered, exact):** the S2 Tier-1 decision per
  (net, lift) — a negative-det piece slope of F_h exists ⟺
  det(W₃)·det(W₂) < 0 AND the fully-active region
  {u > 0 : W₂u + b₂ > 0} is nonempty (u = x + b₁). This is an EXACT
  feasibility decision (C3-style rational linear inequalities) plus a
  determinant sign: it IS the Tier-1 verdict. The far-slope census is
  NOT implemented (D2): per the S2 layer it is optional corroboration
  only, and §7's CE control registers the divergence class (a kill
  the far route would have missed) as a hand-derived known answer
  instead of as an engine.
- **Secondary census (registered output, no branch — D3):** the
  H-object H = W₂·relu(x + b₁) + b₂ per net (the record's queue item
  1): H-kill ⟺ det W₂ < 0, UNCONDITIONAL (the all-active far cone is
  a translated open quadrant, always realized — M012). Discharged
  here because it is 28 exact determinant computations, seconds-
  scale, and shares the loader.

**No pair scan, no cross-net comparison, no trained differential, no
box dependency** (D9): the decision is pure piece-level algebra; the
frozen certified-box machinery is not invoked anywhere in this
census.

## §2 The registered instruments

### 2.1 The S2 Tier-1 criterion (the verdict machinery)

For a census-form lift F_h with W₃ = rows(outw; h-row), every piece
slope of F_h is W₃D₂W₂D₁ with D₁, D₂ ∈ {0,1}² activity diagonals
(constant-pattern regions; the zero-preact convention assigns bit 0),
so det(slope) = det(W₃)·det(W₂)·(d-bits) ∈ {0, det(W₃)det(W₂)} — ONE
sign class (direct multiplicativity, valid for singular factors
verbatim). Hence (S2, orchestrator- and λ84-hand-verified):

**KILL ⟺ det(W₃)·det(W₂) < 0 AND {u > 0 : W₂u + b₂ > 0} ≠ ∅.**

On that (open, convex) region the lift is affine with slope
J = W₃W₂, det J = det(W₃)det(W₂) < 0; by M012 (S1 form, any depth),
F_h is then not the square of any width-2 all-square-layer ReLU net.
Conversely a negative-det piece slope must be the all-active pattern
(any zero activity bit forces det 0), so the criterion is EXACT —
both directions.

**Registered decision tree (fixed order, so the certificate class
is determined):**
1. Compute det(W₂), det(W₃) exactly (Fractions). det-product P :=
   det(W₃)·det(W₂).
2. If P > 0: verdict INCONCLUSIVE-POSITIVE (certificate: P — no
   negative piece slope possible, regardless of the region; the
   region decision is still REPORTED as structure).
3. If P = 0: verdict INCONCLUSIVE-SINGULAR (certificate: P = 0 ⇒
   every piece slope of F_h singular — the F1 reading; the battery
   can never fire at P = 0).
4. If P < 0: decide the fully-active region exactly (§2.2). Nonempty
   ⇒ **KILL** (certificate: P, the rational witness u, and J = W₃W₂
   with det J = P, two-point validated §2.3). Empty ⇒
   INCONCLUSIVE-EMPTY (certificate: the emptiness proof §2.2).

### 2.2 The fully-active-region feasibility decision (exact, both ways)

Region R := {u ∈ ℚ² : u₁ > 0, u₂ > 0, (W₂u + b₂)₁ > 0, (W₂u + b₂)₂ >
0} — four strict linear inequalities in two unknowns. Registered
decision procedure (independent re-derivation mandated, L1–L3 laws):

- **Row-sign shortcut (sufficient emptiness certificate, the
  rand11/25 pattern):** if some row r of W₂ has all entries ≤ 0 and
  b₂_r < 0, then (W₂u + b₂)_r ≤ b₂_r < 0 for all u ≥ 0 ⇒ R = ∅.
  Certificate: the row index + the sign check.
- **General decision: exact Fourier–Motzkin elimination over ℚ** on
  the four strict inequalities (2 variables ⇒ one elimination pass;
  terminating, exact). Nonempty ⇒ rational witness u by
  back-substitution (all four strict inequalities then verified
  explicitly). Empty ⇒ certificate = the eliminated contradictory
  1D interval (u_i > a ∧ u_i < b with a ≥ b, or u_i > a ∧ u_i ≤ a,
  or a constraint 0 > c with c ≥ 0), exhibited exactly.
- **Degenerate branches (L2 law, each self-tested):** a W₂ row ≡ 0
  makes its constraint 0·u + b₂_r > 0 — either vacuously true
  (b₂_r > 0, drop it) or trivially false (b₂_r ≤ 0, R = ∅ with the
  trivial certificate). Parallel/coincident constraint boundaries
  are handled by FM verbatim; every degenerate case is an explicit
  flagged branch, never a silent drop.

Note the region depends on (W₂, b₂) ONLY — a per-NET property shared
by all three lifts of that net. The census therefore decomposes
per net: region verdict once, then up to three sign decisions.

### 2.3 Kill-certificate validation (piece-level, no far machinery)

For each KILL: exhibit two strictly feasible rational points u₀, u₁
(both verified in R; the segment [u₀, u₁] ⊂ R by convexity), evaluate
the lift exactly at x_i = u_i − b₁ by direct nested evaluation, and
assert (F(u₁) − F(u₀)) = J·(u₁ − u₀) exactly with preactivation
signs confirmed AT BOTH endpoints (the λ84 stronger endpoint-checked
discipline). This validates the slope algebra end-to-end without any
far-census engine. The VERDICT rests on the S2 criterion (§2.1);
this validation is corroboration of the machinery, not the verdict's
basis.

### 2.4 The det W₃ identities (registered consistency gate)

For outw = (o₀, o₁): det W₃(h = x₁) = −o₁, det W₃(h = x₂) = o₀,
det W₃(h = x₁+x₂) = o₀ − o₁ (h-rows (1,0), (0,1), (1,1); verified
on all three subsample nets by λ84 §iv). The executor computes BOTH
the identity value and the direct 2×2 determinant; they must agree
exactly, fail-loud (gate 5).

### 2.4b Hard requirements (the exp-049/050/051 laws, binding)

The executor re-derives every new component (the S2 decision tree,
FM with degenerate branches, certificates, encodings) independently
with its own self-tests; **the executor must NOT import or copy any
scratch engine** (`w2_smoke.py`, `h013_repair_checks.py`, or anything
under audits/ — the twice-recorded scratch-bug lesson); the ONLY
external import is the frozen `exp-028 run_fc1.py` loader. (L1) no
`id()`-keyed caches; (L2) every degenerate case an explicit flagged
branch with a self-test; (L3) the self-test battery is the §7 control
table end-to-end and must exercise BOTH outcome classes before any
cohort output exists.

## §3 Registered outputs (all exact; Fractions throughout)

Per net (28 rows):
1. Params b₁, W₂, b₂, outw (exact Fraction strings) + loader
   determinism attestation (double reload, byte-equal).
2. det(W₂); H-object verdict (KILL iff det W₂ < 0, with the M012
   unconditional certificate; secondary census, D3).
3. Fully-active-region verdict: NONEMPTY (witness u, all four
   strict inequalities verified) or EMPTY (certificate: row-sign or
   FM contradiction, labeled which).
4. Per lift h ∈ {x₁, x₂, x₁+x₂} (3 rows): det W₃ (identity and
   direct, both), P = det(W₃)·det(W₂), the verdict with its
   certificate class (§2.1 tree), and for kills the slope J = W₃W₂
   with det J and the two-point validation record.

Cohort level: κ := # KILLs among the 84 combos; the per-net kill
counts κ_net ∈ {0,1,2,3}; ε := # nets with EMPTY region; τ := # nets
with det(W₂) < 0; the full map (which nets/lifts, which certificate
classes); wall-clock per net and per stage; the branch adjudication
(§5). Encodings fixed-format, identical delimiters across rows
(second-hand item 5 attacks this).

## §4 Epistemic grades (registered, binding on any claim layer)

- The S2 criterion is EXACT and BOTH-WAYS at the piece level
  (orchestrator + λ84 hand-verified; the 8 subsample inconclusives
  are correct at the piece level). Every verdict is a theorem-grade
  statement about F_h RELATIVE TO the width-2 all-square-layer
  K = 2 factor class ONLY.
- **One-sidedness law:** a KILL excludes factorization in-family; an
  INCONCLUSIVE excludes NOTHING (it is a certificate about the
  BATTERY's power on that combo, never about G's existence). No
  results layer may word an inconclusive as evidence against — or
  for — factorizability.
- No box, no sampling, no floats in any reported value (D9; floats
  only as clearly-marked decimal renderings of exact values).

## §5 Registered predictions and bars (both ways; DRAFT numbers,
## pre-committed at freeze; no post-hoc refinement without a fresh
## prereg — §27 rule 8)

Let κ := # KILL verdicts among the 84 (net, lift) combinations.

- **E — OBSTRUCTION-BITES:** κ ≥ 9. Fixed claim wording: "the
  width-2 all-square determinant obstruction (M012/S1) bites at
  cohort scale on the registered lift family: κ/84 certified
  exclusions (each an unconditional theorem-instance per combo);
  Tier 1 is a practical first-pass instrument for H013's census
  programme." Consequence (§6): Tier 1 stays in the battery; the
  kill map + structural correlates is the registered finding.
- **M — SPARSE-MAP:** 1 ≤ κ ≤ 8. Fixed claim wording: "the
  obstruction bites only sparsely (κ/84); the registered finding is
  the scoped kill map — each kill a certified unconditional
  exclusion — plus the structural map of where the obstruction CAN
  bite (per-net det products and region feasibility); Tier 1 is an
  exact but sparse instrument on this family."
- **K — NEVER-FIRES-AT-SCALE:** κ = 0. Fixed claim wording: "on the
  exp-038 cohort's registered lift family, the Tier-1 determinant
  kill fires on 0/84 combinations: the M012 obstruction, though
  PROVEN, does not bite at cohort scale for the lift factorization
  question. Tier 1 is not a practical instrument on this family and
  is retired from the H013 battery; the census's finding is the
  structural map (per-net det products, region feasibility strata).
  H013's boundary leg must proceed via the N1/N2-type wall
  conditions; the storage leg stays dead at cohort scale."
- **X — forced MIXED:** any gate breach (§7); any FM instance the
  registered procedure cannot decide (flagged, never guessed); any
  loader nondeterminism; any join mismatch (§7.6); any control
  failure. MIXED stays MIXED; full tables; no post-hoc refinement
  without a fresh preregistration.

**Bar rationale (flagged, D4):** the honest subsample point estimate
is 84/9 ≈ 9.3 kills (1 KILL / 9 combos). E fires at κ ≥ 9 — the
obstruction is at least as common as the subsample extrapolation
(cohort-structural, not a subsample fluke); M is strictly sparser
than the extrapolation; K is its own pre-committed negative (the
brief's "so sparse it is not a practical instrument" branch, made
exact at zero). Every branch genuinely fires: the drivers (det W₂
signs, outw geometry, b₂ signs across 28 LCG nets) are unknown a
priori — the subsample had det W₂ < 0 on 3/3 with 1 kill, so both κ
= 0 and κ ≥ 9 are live outcomes. ε and τ are REPORTED with no bars
(D8: no principled both-way bar for stratum sizes at n = 28 — the
exp-051 D8 precedent; attaching arbitrary numbers would be
dishonest).

**Exploratory expectation (honesty, no claim):** the subsample
structure suggests many nets have positive det products or empty
regions (inconclusive-dominant), with κ likely in M's range — but
the 25 unsampled nets' det W₂ signs and b₂ signs are genuinely
unknown to this drafter, and the census decides.

## §6 Kill and fold rules (pre-committed)

- **E:** Tier 1 remains a registered battery leg; follow-up (a
  future prereg) may extend the lift family (general affine h) or
  attack the N1/N2 legs; the §29 status stays worker-grade.
- **M:** the map is the finding; H013's boundary-theory leg proceeds
  with Tier 1 registered as a cheap exact first-pass, sparse; no
  storage-leg revival (no G existence is claimed or implied).
- **K:** Tier 1 is RETIRED from the H013 battery for this family
  (recorded with the map); H013's leg 1 (boundary theory) proceeds
  via wall-preimage/slope-factorization conditions (the record's
  registered-design queue items 4–5); the storage leg stays dead at
  cohort scale per the record's own honesty line. A K landing is a
  RESULT, recorded with equal prominence (the record's honesty line).
- No fold into another frontier is pre-committed (H013 is its own
  family). M012 is already a durable PROVEN note and is NOT
  re-adjudicated by this census; the census APPLIES it.

## §7 Gates and known-answer controls (pre-committed)

### 7.1 Gates

1. **Exactness gate:** every reported value exact-arithmetic
   (Fractions); any float-derived value in the results layer is a
   breach.
2. **Loader determinism gate:** each of the 28 nets loaded twice;
   params must be byte-equal; any divergence forces X.
3. **Control gate (launch gate):** the FULL §7.3–§7.6 control battery
   passes end-to-end BEFORE any cohort verdict is recorded; the
   battery must exercise BOTH outcome classes — kills (K1, CE) and
   no-kills (K2–K9, CΔ, CF) — the λ82 law that a battery seeing only
   one outcome validates nothing; plus the FM degenerate units
   (§7.7).
4. **Cost gate:** any single net whose full §2+§3 computation
   exceeds **60 s** (single CPU, nice 20) is recorded INFEASIBLE with
   the stage reached; ≥ 1 such net forces X. (Registered even
   though the projection is milliseconds/net — the house cap.)
5. **Identity gate:** det W₃ identities (§2.4) vs direct
   determinants agree on all 84 combos, fail-loud.
6. **Void rule:** any assert-class divergence or gate breach voids
   the affected output; re-registration, never silent patching.

### 7.2 Control families (the exp-050/051 §13 standard: expected
### values HAND-COMPUTED here, derivations shown, for the second hand
### to attack)

Record-anchored known answers K1–K9 (the 9 subsample combos; params
and expected values from the repair-lane JSON, provenance verified
first-hand §7.6, and independently hand-re-derived below — the
derivations are the drafter's own arithmetic, not copied) +
constructed nets CE, CΔ, CF (in the frozen [2,2,2,1] census
architecture with W₁ = I; confirmed by construction AND exact
evaluation).

### 7.3 The record-anchored control table (hand derivations)

**rand02** (params, JSON lines 72–94 first-hand: b₁ = (−5/3, −2),
W₂ = [[−1, 5/3],[11/6, 1/6]], b₂ = (−5/3, −4/3), outw = (−11/6,
−3/2)).

- det W₂ = (−1)(1/6) − (5/3)(11/6) = −1/6 − 55/18 = −58/18 =
  **−29/9** ✓ (JSON −29/9).
- **K1 — THE KNOWN-ANSWER POSITIVE, h = x₁.** det W₃ = −o₁ = 3/2
  (hand: W₃ = [[−11/6, −3/2],[1, 0]], det = 0 − (−3/2)(1) = 3/2).
  P = (3/2)(−29/9) = **−29/6 < 0**. Region witness u = (1/6, 19/3):
  (W₂u + b₂)₀ = (−1)(1/6) + (5/3)(19/3) − 5/3 = (−3 + 190 − 30)/18
  = 157/18 > 0; (W₂u + b₂)₁ = (11/6)(1/6) + (1/6)(19/3) − 4/3 =
  (11 + 38 − 48)/36 = 1/36 > 0; u > 0 ✓ — strictly feasible.
  **Expected: KILL.** Slope J = W₃W₂: row 0 = ((−11/6)(−1) +
  (−3/2)(11/6), (−11/6)(5/3) + (−3/2)(1/6)) = (11/6 − 33/12, −55/18
  − 1/4) = (−11/12, −119/36); row 1 = (−1, 5/3). det J = (−11/12)
  (5/3) − (−119/36)(−1) = −55/36 − 119/36 = −174/36 = **−29/6** ✓
  (= P, and byte-matching the record's realized far slope, which
  here is also a piece slope — the region's recession cone contains
  (1,1) since W₂(1,1)ᵀ = (2/3, 2) > 0, hand-derived; note the λ84
  S2 text renders this "(2/3, 13/6)" — a cosmetic arithmetic slip
  in the second hand's corroboration text, flagged D10; both
  readings are > 0, no verdict affected).
- **K2 — h = x₂:** det W₃ = o₀ = −11/6; P = (−11/6)(−29/9) =
  **319/54 > 0** ⇒ INCONCLUSIVE-POSITIVE (JSON 319/54 ✓).
- **K3 — h = x₁+x₂:** det W₃ = o₀ − o₁ = −11/6 + 3/2 = −1/3;
  P = (−1/3)(−29/9) = **29/27 > 0** ⇒ INCONCLUSIVE-POSITIVE ✓.

**rand11** (JSON lines 461–484 first-hand: b₁ = (1/3, 1/3), W₂ =
[[−4/3, −2/3],[−2/3, 1/3]], b₂ = (−4/3, −5/6), outw = (2/3, 7/6)).

- det W₂ = (−4/3)(1/3) − (−2/3)(−2/3) = −4/9 − 4/9 = **−8/9** ✓.
- **K4 — THE EMPTY-REGION-WITH-NEGATIVE-PRODUCT case, h = x₂**
  (real cohort data — the criterion's second conjunct exercised).
  det W₃ = o₀ = 2/3; P = (2/3)(−8/9) = **−16/27 < 0** (JSON −16/27
  ✓). Region: row 0 of W₂ = (−4/3, −2/3), all entries ≤ 0, b₂₀ =
  −4/3 < 0 ⇒ (W₂u + b₂)₀ = −(4/3)u₁ − (2/3)u₂ − 4/3 ≤ −4/3 < 0 for
  all u ≥ 0 ⇒ **EMPTY** (row-sign certificate). **Expected:
  INCONCLUSIVE-EMPTY despite P < 0 — the kill must NOT fire.**
- **K5 — h = x₁:** det W₃ = −o₁ = −7/6; P = (−7/6)(−8/9) = **28/27
  > 0** ⇒ INCONCLUSIVE-POSITIVE ✓.
- **K6 — h = x₁+x₂:** det W₃ = o₀ − o₁ = 2/3 − 7/6 = −1/2;
  P = (−1/2)(−8/9) = **4/9 > 0** ⇒ INCONCLUSIVE-POSITIVE ✓.

**rand25** (JSON lines 847–869 first-hand: b₁ = (−1/2, 7/6), W₂ =
[[11/6, −7/6],[−3/2, −1/6]], b₂ = (7/6, −1/6), outw = (−4/3, 1/3)).

- det W₂ = (11/6)(−1/6) − (−7/6)(−3/2) = −11/36 − 21/12 = −11/36 −
  63/36 = **−37/18** ✓.
- **K7 — h = x₁:** det W₃ = −o₁ = −1/3; P = **37/54 > 0** ⇒
  INCONCLUSIVE-POSITIVE ✓.
- **K8 — h = x₂:** det W₃ = o₀ = −4/3; P = **74/27 > 0** ⇒
  INCONCLUSIVE-POSITIVE ✓.
- **K9 — h = x₁+x₂:** det W₃ = o₀ − o₁ = −4/3 − 1/3 = −5/3;
  P = **185/54 > 0** ⇒ INCONCLUSIVE-POSITIVE ✓.
- (rand25's region is ALSO empty — row 1 = (−3/2, −1/6), b₂₁ =
  −1/6 < 0 ⇒ row-sign ⇒ (W₂u+b₂)₁ < 0 ∀u ≥ 0 — reported as the
  secondary structure certificate; the primary certificate per the
  §2.1 tree is the positive product.)

Expected cohort control tally: **1 KILL / 8 INCONCLUSIVE** on the
subsample, byte-matching the record — the census must reproduce this
exactly.

### 7.4 CE — the constructed known-answer exception (S2 fires where
### the far route would have missed; hand-derived in full)

Net (census form, W₁ = I): b₁ = (0, 0), W₂ = [[1, −2],[−2, 1]],
b₂ = (3, 3), outw = (1, 0); lift h = x₂ ⇒ W₃ = [[1, 0],[0, 1]] = I.

- det W₂ = (1)(1) − (−2)(−2) = 1 − 4 = **−3**. det W₃ = 1.
  **P = −3 < 0.**
- Region {u > 0: u₁ − 2u₂ + 3 > 0, −2u₁ + u₂ + 3 > 0}: witness
  u = (1/2, 1/2): 1/2 − 1 + 3 = 5/2 > 0; −1 + 1/2 + 3 = 5/2 > 0;
  u > 0 ✓ — **NONEMPTY**.
- **Bounded:** the recession cone {d ≥ 0: d₁ − 2d₂ ≥ 0, −2d₁ + d₂ ≥
  0} gives d₁ ≥ 2d₂ and d₂ ≥ 2d₁, hence d₂ ≥ 2d₁ ≥ 4d₂ ⇒ 3d₂ ≤ 0 ⇒
  d₂ = 0 ⇒ d₁ = 0: the cone is {0}, so R is bounded.
- **Why the far route misses:** an all-active FAR realization needs a
  direction v > 0 with W₂v > 0 componentwise: v₁ − 2v₂ > 0 and
  −2v₁ + v₂ > 0 ⇒ v₁ > 2v₂ and v₂ > 2v₁ — impossible. So the
  all-active pattern is never far-realized; every realized far
  pattern has a zero activity bit ⇒ every far slope singular ⇒ a
  far-census-only battery would read "no negative far slope" and
  MISS the kill. (This is the S2 layer's registered divergence
  class: a bounded-but-nonempty region kills at the piece level even
  when the far census reads all-zero.)
- **Expected: KILL** with J = W₃W₂ = W₂ (the outw = (1,0) ∧ h = x₂
  ⇒ W₃ = I case — W₂ itself is the all-active slope, the W1
  counterexample geometry), det J = −3; two-point validation at
  u₀ = (1/2, 1/2), u₁ = (1/2, 1/4) (u₁ feasible: 1/2 − 1/2 + 3 = 3
  > 0; −1 + 1/4 + 3 = 9/4 > 0 ✓).

### 7.5 CΔ and CF — the singular-product and FM-only-emptiness controls

**CΔ (Δ = 0; the criterion's both-ways behavior at a singular
product).** Net: b₁ = (0,0), W₂ = [[1, 2],[2, 4]] (det = 4 − 4 = 0),
b₂ = (−1, −1), outw = (1, 0), h = x₂ (W₃ = I, det 1). **P = 0.**
Region: witness u = (1/2, 1/2): 1/2 + 1 − 1 = 1/2 > 0; 1 + 2 − 1 =
2 > 0 — NONEMPTY. **Expected: INCONCLUSIVE-SINGULAR, not kill, even
though the region is nonempty** — every piece slope W₃D₂W₂D₁ has
det = 1·0·(bits) = 0 (the F1 reading: at P = 0 the battery can NEVER
fire, and the substantive statement is that all piece slopes are
singular). This is the complement failure-direction control (λ82:
the battery must also demonstrate when it does NOT fire).

**CF (empty region with NO row-sign certificate — the general FM
decision exercised).** Net: b₁ = (0,0), W₂ = [[1, −3],[−3, 1]],
b₂ = (−1, −1), outw = (1, 0), h = x₂ (W₃ = I). det W₂ = 1 − 9 =
−8; **P = −8 < 0**. No row of W₂ is all ≤ 0 (rows (1,−3), (−3,1)
each have a positive entry) — the row-sign shortcut does NOT apply.
Hand FM derivation: constraints u₁ > 0, u₂ > 0, u₁ − 3u₂ > 1,
−3u₁ + u₂ > 1. From the third: u₁ > 1 + 3u₂; substitute into the
fourth: u₂ > 1 + 3u₁ > 1 + 3(1 + 3u₂) = 4 + 9u₂ ⇒ 0 > 4 + 8u₂ ⇒
u₂ < −1/2, contradicting u₂ > 0. **Expected: INCONCLUSIVE-EMPTY**
with the FM contradiction as certificate (the derived interval
u₂ ∈ (0, ∞) ∧ u₂ < −1/2); the kill must NOT fire despite P < 0.

### 7.6 The corroboration join (provenance verified FIRST-HAND in
### this draft — the exp-051 §14 lesson applied)

Registered join: `audits/scratch-h013-repair/h013_repair_checks_
output.json`, blocks keyed "rand02"/"rand11"/"rand25" (JSON lines
71, 460, 846). **First-hand verification by this drafter:** the file
contains, per net, `params_firsthand` (b1, W2, b2, outw as Fraction
strings), `detW2`, `fully_active_region_witness` /
`fully_active_infeasibility_hand_proof`, and per-lift `detW3` and
`detW3*detW2` for all three lifts (lines 114–115, 229–230, 344–345,
500–501, 615–616, 730–731, 886–887, 1001–1002, 1116–1117 — all nine
combos present). **Name↔netid mapping verified first-hand:** the
smoke loader maps rand%02d to `fc1.random_net(k)` for k ∈ (2, 11,
25) (`w2_smoke.py` lines 623–626), and 2, 11, 25 are members of the
frozen NETS list. The executor asserts byte-equality of the loaded
params against the JSON blocks for all three nets and reproduces
the §7.3 expected values from its OWN computation (the join is
corroboration; the fresh computation is ground truth); any mismatch
is an investigation gate forcing X. No other cross-artifact join is
registered.

### 7.7 FM degenerate-branch self-test units (L2)

W₂ row ≡ (0,0) with b₂ entry > 0 (constraint vacuously true —
dropped, decision proceeds on the remaining three) and with b₂
entry ≤ 0 (R = ∅, trivial certificate). Plus one unbounded-nonempty
region (any subsample-witness net: rand02) and one bounded-nonempty
(CE) — all four region shapes exercised.

## §8 Cost honesty (registered)

Per net: three 2×2 determinant products, one exact FM decision (four
strict inequalities, two variables), per-kill two-point exact
evaluations. All operations are exact rational arithmetic on
small-denominator fractions; the projection is milliseconds/net,
whole census well under 10 s single-CPU serial at nice 20 — LIGHT
compute under the CPU policy's seconds-scale clause. The 60 s/net
house cap is registered anyway (§7 gate 4) with ≥ two orders of
margin; the executor reports per-net and per-stage actuals. No
census run was performed by the drafting lane (NON-compute mandate;
the only arithmetic performed was the §7 hand derivations).

## §9 Scope and novelty boundary (M012's flags bind; binding on any
## claim layer)

- **Width-2 ALL-SQUARE layers only** (the factor class), ANY depth
  (the S1 form). NO claim about width ≥ 3 factors (the explicit
  width-3 witness, G∘G far slope det = −192, exists), non-square
  architectures, or general PWL factors (Lemma D's genuine crossing,
  G(x) = (x₁, |x₂|), det = −1). Every kill claim carries the fixed
  wording: "not the square of any width-2 all-square-layer ReLU net
  (any depth)" — nothing stronger.
- **SQUARES (K = 2) only.** Iterative roots of order K ≥ 3 are NOT
  covered (M012 scope flag 2); this census makes NO K ≥ 3 statement
  in either direction.
- **Field-free proof, ℚ cohort:** M012's proof needs no field
  assumptions; the cohort and all certificates are exact ℚ.
- **Diagonal-readout evasion:** under reading (c) (f = π∘G∘G) the
  determinant question does not type-check (1×2 slopes); any negative
  result under (a) must state it does not extend to (c) — the
  record's registered purpose, carried here.
- **Novelty status stays worker-grade:** M012's §29 spot-check
  status (not independently re-scanned at promotion; re-audit
  REQUIRED before any FINDING-level elevation) and H013's §29
  (scoped-novel at scan level, first-hand-verified for the scan
  only) both stand unchanged; this census registers NO novelty
  claim and NO FINDING-level claim (rules 15–17).
- **Merge-or-kill honesty (answered):** Tier 1 is an APPLICATION of
  the PROVEN M012 note plus the PROVEN-locally/hand-verified S2
  criterion — the merge already happened at the instrument level.
  The census's residual delta is the cohort-scale application: the
  certified kill map, the one-sidedness census itself, and the
  pre-committed E/M/K adjudication of a one-sided instrument's
  practical value. If K fires, that is a legitimate, pre-committed
  negative landing (§6).

## §10 Second hand

A NEW λ-number (assigned at launch from the free sequence — NOT any
staged designation; rule 13). Mandated adversarial items:

1. **Hand-recomputation of the §7.3–§7.5 control tables BY HAND,
   independently of this draft's arithmetic** (the exp-050 §13 and
   exp-051 §13 precedent — BOTH freezes caught control-table
   arithmetic; any disagreement is a drafting bug to be corrected
   BEFORE freezing). Include the CE boundedness/recession-cone
   derivation and the CF FM contradiction.
2. **Independent re-derivation of the S2 certificates:** re-derive
   the piece-slope form W₃D₂W₂D₁ and the det formula from scratch;
   re-derive the ⟺ in both directions; attempt counterexamples — a
   negative-det piece slope with P ≥ 0; a realized all-active slope
   with det < 0 when P ≥ 0; a kill with an empty region; singular-W₂
   and singular-W₃ subtleties at P = 0 (the F1 edge).
3. **Attack the feasibility decision:** re-derive FM for strict
   inequalities; verify completeness (emptiness never inferred from
   sampling — the repair lane's own C3 discipline); attack the
   degenerate branches (zero rows, coincident boundaries) and the
   witness back-substitution; verify the row-sign shortcut is
   sound and strictly a shortcut (CF shows it is incomplete).
4. **Reproduction:** re-run ≥ 3 cohort nets end-to-end; confirm the
   §7.6 join (params byte-equal, all nine expected verdicts and
   certificate values); confirm loader determinism.
5. **Encoding/claim attack:** verify fixed-format encodings; verify
   the §5 partition is exhaustive and exclusive at the frozen
   numbers; attempt to construct a wording-level escape — any way a
   results layer could state more than the §9 scope allows (a
   width-3, K ≥ 3, general-PWL, or existence claim smuggled from a
   kill or an inconclusive); attempt to exhibit a cohort combo where
   the two endpoint-checked validations pass but the S2 verdict is
   wrong.
6. **Adjudication:** re-adjudicate the branch against the §5 bars as
   frozen; X stays X; scrutinize the D10 λ84-text slip flag.

## §11 Design decisions flagged for orchestrator review (the
## D-pattern; every call made on the orchestrator's mandates)

- **D1 — the registered lift family is exactly {x₁, x₂, x₁+x₂}**
  (the record's §4.2 table and queue item 2 "28-net × 3-lift"; the
  record's §1(a) "h ∈ {x₁, x₂, x₁+x₂, …}" open-ended ellipsis is
  NOT a registered extension — bars are never pre-committed for
  unrun scope). 84 combos. No discrepancy found between the brief
  and the record on the object; the record is the authority and was
  followed.
- **D2 — the far-slope census is NOT implemented.** The S2 layer
  makes it optional corroboration; the divergence class (kills the
  far route misses) is instead registered as the hand-derived CE
  control. Rationale: the far-arc machinery is where the recorded
  scratch bugs lived (three in the repair lane, λ84's own first-run
  sampling bug); the S2 piece-level route needs none of it. The
  orchestrator may mandate a far-census corroboration leg anyway —
  it is NOT required by this draft.
- **D3 — the H-object census included as a secondary registered
  output, no branch.** It is the record's queue item 1, seconds-
  cheap, shares the loader; τ is reported. The orchestrator may
  split it into its own prereg if a branch on τ is ever wanted (none
  is registered here — D8 reasoning).
- **D4 — bar numbers κ ≥ 9 / 1–8 / 0**, rationale = the subsample
  extrapolation 84/9 ≈ 9.3 (§5). Pre-committed; both extreme
  branches genuinely fireable.
- **D5 — the control table mixes record-anchored known answers
  (K1–K9) and constructed nets (CE, CΔ, CF + FM units)** so the
  battery exercises both outcome classes and both certificate
  directions (kills that must fire; P < 0 cases that must NOT fire —
  K4, CF; P = 0 that must not fire — CΔ). All expected values
  hand-derived in the draft (§7), per the exp-050/051 §13 standard.
- **D6 — FM as the general feasibility decision; row-sign as a
  registered sufficient shortcut** (the rand11/25 pattern), with CF
  proving the shortcut's incompleteness and the FM certificate class
  specified. Alternative (vertex enumeration of the closure) not
  registered — FM is simpler to self-test in 2D.
- **D7 — the join's provenance verified first-hand in this draft**
  (§7.6: the JSON demonstrably contains the three nets' params, the
  region certificates, and all nine combos' det products; the
  name↔netid mapping verified in the smoke loader code) — the
  exp-051 §14 structural-gate lesson applied BEFORE freezing, not
  after.
- **D8 — ε and τ reported, no bars** (no principled both-way bar
  for stratum sizes at n = 28; the exp-051 D8 precedent).
- **D9 — box-free design:** no certified-box, wall, or sampling
  dependency anywhere; the census is pure piece-level algebra. This
  is a deliberate divergence from the sibling preregs' box
  conventions and is claimed as a strength (nothing W-scoped to
  caveat).
- **D10 — λ84 text slip flagged:** the S2 corroboration's
  "W₂(1,1)ᵀ = (2/3, 13/6)" should read (2/3, 2) on the recorded
  rand02 params (11/6 + 1/6 = 2, not 13/6). Cosmetic; the conclusion
  (positive components ⇒ recession direction) is unaffected; both
  readings > 0. Candidate dated note at the λ84 report — for the
  orchestrator to adjudicate (this lane edits no other file).
- **D11 — status discipline:** this census produces worker-grade
  results only (§9); a K/M landing is recorded with equal prominence
  to E (the record's own honesty line); no M012 re-adjudication, no
  FINDING-level claim, §29 re-audit standing rule noted.
- **D12 — house arithmetic guard:** 84 = 28 × 3 combos (hand count;
  28 nets from the frozen NETS list, verified against
  run_exp038.py line 52 first-hand). No pair scan exists in this
  design; the C(28,2) = 378 guard note lives in §0 so the 276
  miscount class cannot recur.

## §12 Draft status

This file is a DRAFT for orchestrator review. Nothing is frozen; the
bars and numbers above are DRAFT pre-commitments; freezing (with any
orchestrator edits folded as the frozen text) is an orchestrator act.
Exploratory observations cited (the subsample 1/8 tally and its
certificate structure) carry NO claim status (GOAL.md §18) and
inform expectation only — the census decides. The drafting lane's
honest overall read, recorded for the orchestrator: the likely
landing is M (inconclusive-dominant, sparse kills), the census's
registered value in EVERY branch is the exact certificate table
(the scoped map), and the pre-committed K branch is the one that
would honestly retire the instrument. No STATE.md, hypothesis file,
or other knowledge file was touched by this drafting lane; the only
file written is this one.

## §13 FREEZE LAYER (orchestrator, 2026-11-21 — supersedes the §12
## draft status)

**FROZEN.** Orchestrator review complete, first-hand:

1. **ALL §7 control values verified first-hand — the first clean
   control table of the wave** (exp-050 and exp-051 each caught
   control arithmetic at freeze; this draft's arithmetic verifies
   throughout). The orchestrator ran an independent loader probe
   (the frozen exp-028 loader, no draft code): rand02
   (W₂ = [[−1, 5/3],[11/6, 1/6]], b₂ = (−5/3, −4/3),
   outw = (−11/6, −3/2)) with det W₂ = −29/9, the three lift
   products −29/6 / 319/54 / 29/27 and the K1 witness
   (W₂u+b₂ at u = (1/6,19/3) = (157/18, 1/36)) — all byte-equal to
   §7.3; rand11 (28/27, −16/27, 4/9) and rand25 (37/54, 74/27,
   185/54) with both row-sign certificates — all byte-equal. The
   constructed nets CE, CΔ, CF re-derived by hand at review (CE's
   det −3, witness (5/2, 5/2), recession cone {0}, the no-far-
   realization argument, and BOTH validation points; CΔ's zero
   product with nonempty region; CF's FM contradiction
   u₂ < −1/2 ∧ u₂ > 0) — all exact.
2. **D10 adjudicated:** λ84's S2 corroboration text slip
   (W₂(1,1)ᵀ rendered "(2/3, 13/6)"; true value (2/3, 2)) is
   VERIFIED against the loader; a dated note is appended at the
   λ84 report (cosmetic; conclusion unaffected). No change to any
   registered value here — the draft already carried the correct
   value.
3. **D1–D12 ALL APPROVED as drafted:** the 3-lift family per the
   record's §4.2 table (the ellipsis is not a registered
   extension — bars never pre-committed for unrun scope); D2
   WITHOUT the optional far-census leg (the CE control registers
   the divergence class as a hand-derived known answer; adding the
   bug-prone far-arc machinery would add surface with no new
   information — the orchestrator declines the far corroboration
   mandate); the H-object secondary census; the bar numbers; the
   control design; FM + row-sign; the join provenance (verified
   in-draft — the exp-051 §14 lesson correctly applied BEFORE
   freeze); ε/τ no-bar; box-free; D10; D11; D12.
4. **Bars CONFIRMED at the drafted numbers:** E (κ ≥ 9 — the
   84/9 ≈ 9.3 subsample extrapolation threshold), M (1–8, the
   sparse map), K (κ = 0 — Tier 1 retired, boundary leg via
   N1/N2), X (forced). Verified exhaustive and exclusive. The
   one-sidedness law (§4) binds every claim layer; K/M/E land
   with equal prominence.
5. **Executor-writer mandates (binding):** registered
   LAUNCHED = False; --selftest battery first (launch gates on
   it); the battery must exercise BOTH outcome classes (kills
   K1/CE; no-kills K2–K9/CΔ/CF) AND the FM degenerate units AND —
   the twice-learned exp-050 lesson — END-TO-END cases for the
   production calling paths (the per-net region decision feeding
   the per-lift verdicts; the output-row assembly), not just
   isolated units; exact Fractions; loader determinism gate; the
   §7.6 join asserted byte-equal (fail-loud); 60 s/net cap;
   per-stage timing.

Executor: to be written per the house pattern — the launch is a
separate orchestrator act after writer review (the exp-049/050/051
pattern, all crash lessons included).
