# λ88 — INDEPENDENT ADVERSARIAL SECOND HAND — exp-052 (H013 iterative-root Tier-1 census)

**Unit ONE HUNDRED-EIGHT (λ88), fired 2026-11-21 on the exp-052 BRANCH-E
landing.** Fresh session, fresh code, adversarial mandate: FALSIFY the
landing. Scratch: `audits/scratch-l88/` (my verifier
`l88_verify.py` + full output `l88_verify-out.txt`, replay artifacts,
byte-exact backups of the registered artifacts). My writes were confined
to this report, that scratch dir, and the CRITIC-PROTOCOL tail; the
registered artifacts were restored byte-exact after the replay (verified
by `cmp` against the pre-replay backups AND a clean `git status` on the
experiment directory).

## VERDICT TABLE (up top)

| Item under attack | Verdict |
|---|---|
| exp-052 landing (BRANCH E, κ = 39/84; verdict distribution 39/37/8/0; ε = 6; τ = 11; the results layer as registered) | **ACCEPT** |
| CATCH-1 (cosmetic prose, README results layer only) | 1-word erratum suggested, no registered value affected |
| Every registered value in `results-e052.json` + `run-output.txt` | **CONFIRMED** (715/715 of my independent checks PASS; details below) |

**Overall: ACCEPT.** One cosmetic prose typo in the README results layer
(CATCH-1); zero defects in any registered value, encoding, gate,
adjudication, or claim wording. The landing withstood every
falsification attempt I mounted.

---

## 1. Deterministic replay

- Backed up the registered `run-output.txt`, `results-e052.json`,
  `selftest-output.txt` byte-exact to scratch; ran
  `nice -n 20 python3 run_exp052.py --launch` (Python 3.12.0, exit 0,
  battery-first 74/74 reproduced, no crash); diffed; **restored the
  registered artifacts byte-exact** (`cmp` clean; `git status` clean on
  the experiment dir — the repo state is untouched).
- `run-output.txt`: **byte-identical except 6 pure clock-jitter lines**
  (`diff` = 18 lines, all of them timing fields flickering between
  0.0001/0.0002 s and 0.0000/0.0001 s: the smoke-stages line, two TIME
  rows' seconds, two bracketed per-net progress lines, one "stage region
  done at" line). Every value row (NET/LIFT/KILLCERT/COHORT), every
  battery line, the kill map, the branch, the claim wording: identical.
- `results-e052.json`: **structurally identical modulo timing meta**
  (my strip-normalized comparison returned True; κ = 39/84, ε = 6,
  τ = 11, gate_breach False, branch E — all identical).

**CONFIRMED-1: the census is deterministically reproducible; the
registered artifacts are genuine single-run outputs of the checked-in
executor.**

## 2. Independent re-derivation (the heart)

**Method — deliberately different from the engine's.** I wrote my own
verifier (`audits/scratch-l88/l88_verify.py`) with NO import of
run_exp052.py's decision/region engines (only the frozen exp-028 LCG
loader, sanctioned). My region decision replaces the engine's
strict-inequality FM (u1-elimination, midpoint back-substitution) with
**lexicographic infinitesimal arithmetic over ℚ[ε]** (ε > 0
infinitesimal): the STRICT system {u₁ > 0, u₂ > 0, W₂u + b₂ > 0} is
feasible over ℚ ⟺ {u₁ ≥ ε, u₂ ≥ ε, W₂u + b₂ ≥ ε} is feasible over
ℚ[ε] (proof in the verifier docstring: ⇒ slacks are positive rationals
≥ ε; ⇐ from u = u⁰ + εu¹ with every slack s⁰ + εs¹ ≥ ε, the rational
point u⁰ + δu¹ is strictly feasible for all sufficiently small rational
δ > 0 — δ constructed explicitly from the finitely many sign threats).
FM then runs on ≥-constraints with ℚ[ε] right-hand sides, **eliminating
u₂ first** (the engine eliminates u₁ first) — and I ran a second pass
eliminating u₁ as an internal cross-check; both orders had to agree.
Witnesses are extracted as u⁰ + δu¹ with exact δ, then verified against
all four strict inequalities. Degenerate cases (zero W₂ rows,
coincident/parallel boundaries) need no special-casing in this method —
they fall out of the uniform ε-encoding, which makes agreement with the
engine's flagged-branch machinery a genuine cross-validation rather
than a shared-convention echo.

**Run history, honestly recorded (the programme's auditor-defect
precedent applies to me too):** my verifier had FOUR auditor-side bugs
during development, all caught before any verdict was issued — most
importantly an inverted variable-orientation line in my FM
back-substitution that made my run-2 declare rand02's region EMPTY,
i.e. **the known-answer control rand02 (K1) caught MY bug exactly as
the prereg designed it to**; plus a missing `__mul__` dunder, a
`VERDICT=`-prefix compare slip, and a netid field-parse slip. All fixed;
the final run is 715/715 PASS. The intermediate outputs were overwritten
by successive runs (only the final output is preserved in scratch); the
bugged intermediate results are documented here and nowhere feed a
verdict.

### (a) det(W₂), τ = 11, the H-kill set

All 28 det(W₂) recomputed by my own `det2` from the frozen loader,
byte-equal to the registered values. **τ = 11 confirmed; the exact
H-kill set (mine):**
{rand01, rand02, rand05, rand07, rand09, rand11, rand14, rand22,
rand23, rand24, rand25} — byte-equal to the registered set.

### (b) The region decision, all 28 nets, by my ε-FM

My decision (both elimination orders agreeing) reproduces the registered
**22 NONEMPTY / 6 EMPTY** split exactly. For every NONEMPTY net the
REGISTERED witness was attacked (all four strict inequalities verified
with my own arithmetic) and passed, and my own independently
constructed witness also passed. For all 6 EMPTY nets my ε-FM produced
its own lexicographic contradictions — including the four row-sign
nets (rand11/14/15/25), i.e. **my method certifies all six emptinesses
independently of the row-sign shortcut**:

- rand11: u₁-interval empty, max lower ε > min upper −9/8 − 9ε/8;
- rand14: max lower 11/8 + 2ε > min upper −9/8 − 7ε/8;
- rand15: ε > −6 − 9ε;
- rand25: ε > −1/9 − 7ε/9;
- rand18: max lower 1/2 + 3ε > min upper −17/10 − 19ε/15;
- rand04: max lower 1 + 15ε/7 > min upper −17 − 30ε.

Certificate classes: the four ROWSIGN labels verified sound (each cited
row genuinely all-nonpositive AND non-zero, with b₂_r < 0 — checked in
code); the two FM-1D-CONTRACTION labels hand re-derived by direct
substitution: **rand04**: from row 1, u₁ > 1 + (9/7)u₂; then row 0 with
u₁ > 0 gives u₂ > 1/6 + (5/6)u₁ > 1 + (15/14)u₂ ⇒ −(1/14)u₂ > 1 ⇒
**u₂ < −14** ✓ (registered value); **rand18**: row 0 gives
u₂ > 11/7 + (11/7)u₁, row 1 gives u₁ > 1/2 + 2u₂ ⇒ u₂ > 11/7 + 11/14 +
(22/7)u₂ ⇒ −(15/7)u₂ > 33/14 ⇒ **u₂ < −11/10** ✓ (registered value).
**D-E2 compliance:** no W₂ row ≡ (0,0) exists anywhere in the 28-net
cohort (checked in code), so TRIVIAL-ZEROROW cannot fire at census; the
pinned branch order is nonetheless correctly implemented (zero-row
branch checked before row-sign in the engine) and exercised in the
battery units (b₂ = 0 and −7/6 → TRIVIAL-ZEROROW), which my own units
reproduce.

### (c) The 39 kills re-verified — ALL of them, not just 10

For **every one of the 39 kills** (a superset of the mandated 10;
includes rand02|x₁, the triple-kill nets rand08/rand09/rand10/rand17/
rand20/rand24/rand27/rand30 in full): my own det(W₃) direct AND my own
identity derivation (o₀h₁ − o₁h₀) agree and match the registered value
(gate 5); my own P matches; my own J = W₃W₂ and det(J) = P match the
registered KILLCERT byte-for-byte; the registered U0/U1 re-verified
strictly feasible with preacts matching; and the §2.3 two-point identity
verified twice — once at THEIR points with MY OWN nested evaluation and
MY OWN J, and once at **MY OWN two fresh strictly feasible points**
(constructed by my own second-witness rule, distinct from the engine's
D-E3 variant rule). 78 two-point identities, all exact.

### (d) The 8 INCONCLUSIVE-EMPTY combos, and the rand11|x₂ question

All 8 emptinesses independently confirmed (all 6 nets empty per my
ε-FM; each of the 8 combos has P < 0 by construction of the verdict
tree). The full set, with my recomputed P: rand15|x₁ (−23/18), rand15|x₂
(−23/6), rand15|x₁+x₂ (−46/9), rand11|x₂ (−16/27), rand14|x₁ (−11/27),
rand14|x₂ (−44/9), rand14|x₁+x₂ (−143/27), rand18|x₂ (−5/6). No kill
fired on any of them ✓.

**Explicit verification of the remit's uniqueness question:** the
orchestrator's remit phrasing ("the landing implies rand11|x₂ is the
only one") is TRUE only within the 9-combo subsample; at cohort level
rand11|x₂ is 1 of 8 P<0-empty combos. **The landing itself never claims
cohort-level uniqueness** — the README calls rand11|x₂ "the sharp
conjunct case" as a known-answer anchor (the prereg's K4 framing), which
is accurate. No catch; registered for the adjudication record.

## 3. The S2 criterion's honesty

- **One-sign-class law machine-verified per combo:** I enumerated ALL 16
  piece slopes W₃D₂W₂D₁ (D₁, D₂ ∈ {0,1}²) for every one of the 84 combos
  and confirmed every determinant lies in {0, P} — 1,344 exact
  determinant computations. This directly rules out the counterexample
  class "an INCONCLUSIVE-POSITIVE combo with a hidden negative piece"
  and is an engine-independent proof of the S2 sign-class claim on the
  actual cohort. No cohort combo has P = 0 (my recomputation: 0
  singular combos — the registered 0 INCONCLUSIVE-SINGULAR is correct;
  also no net has det W₂ = 0, closing the singular-W₂ sub-case).
- **Claim wording:** the registered E claim in the output byte-matches
  the frozen §5 fixed wording (checked programmatically, including the
  "each an unconditional theorem-instance per combo" clause and the
  in-family scoping); the §6 E consequence matches; the one-sidedness
  law line in `run-output.txt` is correct ("an INCONCLUSIVE excludes
  NOTHING. INCONCLUSIVE is not 'is a square'."); the H=NO-KILL labels
  carry the no-existence-claim wording; nothing in the output makes a
  width-3, K ≥ 3, general-PWL, or existence claim. **CATCH-1 below is
  the only wording defect found, and it is in the README paraphrase,
  not in any registered output.**

## 4. The §7 controls — hand-recomputed

All §7.3–§7.7 values re-derived by my own hand arithmetic (shown in my
working) AND by my own code, all agreeing with the frozen prereg, the
engine, and the join JSON:

- K1 (rand02|x₁): det W₂ = −29/9; det W₃ = 3/2; P = −29/6; J =
  [[−11/12, −119/36], [−1, 5/3]]; det J = −29/6 = P; prereg witness
  (1/6, 19/3) strictly feasible with preacts (157/18, 1/36) — all
  reproduced by my own arithmetic. **D10 value: W₂(1,1)ᵀ = (2/3, 2)**
  (−1+5/3, 11/6+1/6) ✓ — the λ84 slip stays corrected.
- K2/K3: 319/54, 29/27 (positive) ✓. K4 (rand11|x₂): P = −16/27 < 0,
  EMPTY via row 0 = (−4/3, −2/3), b₂₀ = −4/3 ✓ — the kill correctly
  does NOT fire. K5/K6: 28/27, 4/9 ✓. K7–K9 (rand25): 37/54, 74/27,
  185/54 ✓; rand25 region EMPTY via row 1 = (−3/2, −1/6), b₂₁ = −1/6 ✓.
- CE: det W₂ = −3, witness (1/2,1/2) → preacts (5/2,5/2); second point
  (1/2,1/4) → (3, 9/4); recession cone {0} (d₁ ≥ 2d₂ ∧ d₂ ≥ 2d₁ ⇒
  3d₂ ≤ 0); no far realization (v₁ > 2v₂ ∧ v₂ > 2v₁ impossible); J = W₂,
  det −3; D-E11 lifts: x₁ P = 0 SINGULAR, x₁+x₂ det W₃ = 1, J =
  [[1,−2],[−1,−1]], det −3 KILL ✓.
- CΔ: det W₂ = 0, P = 0 on all lifts, region NONEMPTY (witness (1/2,
  1/2) → (1/2, 2)), SINGULAR everywhere, never kill ✓. CF: det W₂ =
  −8, rowsign inapplicable, hand FM: u₁ > 1 + 3u₂ ⇒ u₂ > 1 + 3u₁ >
  4 + 9u₂ ⇒ **u₂ < −1/2**, contradiction with u₂ > 0 ✓ (my ε-FM
  independently derives the contradiction in the u₁-projected form).
- FM degenerate units: zero-row drop (b₂ = 5 > 0), zero-row trivial
  (b₂ ∈ {0, −7/6} — both), coincident strict boundaries, parallel
  redundant boundaries — all reproduced by my machinery; the
  registered battery-unit correction (b₂ = (−2,+2) coincident
  boundaries → "0 > 0 with 0 ≥ 0") is sound.
- **§7.6 join:** loader params byte-equal to the JSON
  `params_firsthand` for rand02/11/25; all nine det W₃ and det products
  byte-equal to the JSON; the nine expected verdicts reproduced (1
  KILL / 8 INCONCLUSIVE); the rand11/25 hand-proof row indices (0/1)
  agree with the engine's ROWSIGN rows.

## 5. Adversarial bar/gate review

- **Adjudication:** κ = 39 ⇒ E is the unique correct branch (39 ≥ 9; no
  gate breach; X not forced). My own re-implementation of the frozen
  bars confirms the partition is exhaustive and exclusive at the
  boundary numbers (9 → E, 8 → M, 1 → M, 0 → K, breach → X; X overrides
  at any κ).
- **60 s/net cap:** implemented in code (`CostInfeasible`), never near
  firing (max per-net total ≈ 0.0007 s; all TIME rows < 0.001 s;
  near_cap False on all 28). Cohort honesty: sum of per-net totals
  0.0048 s ≤ registered cohort compute 0.008 s ✓ (the difference is
  loader/assembly/logging, consistent with the reported stage split).
- **Void rule:** `safe_analyze` records VOID/INFEASIBLE and forces X
  (breach flag); no net hit it (all 28 status OK, gate_breach False,
  determinism attested per net — verified in the JSON).
- **Encodings byte-attacked:** 28 NET rows (11 fields, fixed key
  order), 84 LIFT rows (8 fields), 39 KILLCERT rows (10 fields), 28
  TIME rows, 1 COHORT row; delimiters identical per row kind; no
  decimal-float leakage in any value row (floats confined to the
  clearly-marked TIME fields); KILLCERT↔KILL bijection exact (39/39);
  every NET and LIFT row byte-consistent with the JSON record for its
  net; the registered selftest-output says 74/74 with zero FAIL lines,
  and the replay reproduced the battery 74/74.

## 6. Counterexample search (what I tried, and how each attempt died)

1. **A registered witness failing a strict inequality:** all 22
   witnesses + all 78 kill-endpoint points checked against all four
   strict inequalities with my own arithmetic — none fails.
2. **A NONEMPTY-certified net actually empty:** impossible per my
   independent ε-FM (agrees 22/6 with both elimination orders) and per
   the concrete verified witnesses (a strictly feasible rational point
   is an existence proof).
3. **An EMPTY-certified net actually nonempty:** all six independently
   refuted by my own lexicographic contradictions (listed in §2b) —
   machinery fully disjoint from row-sign.
4. **An INCONCLUSIVE-POSITIVE combo with a negative-det piece:** ruled
   out by the 16-pattern enumeration on all 84 combos (every piece det
   ∈ {0, P}).
5. **P = 0 misclassification:** no combo has P = 0 and no net has
   det W₂ = 0 (0-SINGULAR count correct, singular sub-cases vacuous).
6. **FM boundary-equality edge:** the engine declares EMPTY iff
   max(lower) ≥ min(upper) on the projected variable — correct because
   the projection of a nonempty open region is open, so a nonempty
   strict region always yields a strictly positive projected interval;
   my ε-method handles the same edge uniformly and agrees.
7. **Two-point validation passing while the verdict is wrong:** the
   verdict rests on the S2 criterion, not on the validation; my
   independent S2 recomputation (P + region) agrees on all 84, and my
   own two-point identities at my own points corroborate the machinery.
8. **Scope smuggling in the claim layers:** none found (§3); the only
   wording defect is CATCH-1, a typo that weakens rather than
   overclaims.

## CATCHES

- **CATCH-1 (cosmetic, prose-only; mandatory-edit NOT required for
  acceptance).** `experiments/exp-052-h013-iterative-root-census/README.md`
  line 222: "a KILL excludes factorization in-family; **an INCLUSIVE**
  excludes NOTHING" — should read "an **INCONCLUSIVE**". The registered
  `run-output.txt` (line 327) carries the correct wording, so no
  registered artifact is affected; this is the README's paraphrase of
  it. Class: the D10/λ84 prose-slip family. Suggested remedy: a dated
  one-word erratum at the README line (orchestrator's call).

No other catches. In particular: no arithmetic defect in any §7
control, no verdict mismatch, no encoding defect, no gate breach, no
adjudication error, no overclaim in any registered claim layer.

## CONFIRMED (the load-bearing ones)

- CONFIRMED-1: deterministic replay byte-identical modulo timing
  jitter; registered artifacts genuine and restored unmodified.
- CONFIRMED-2: all 84 verdicts, κ = 39, the 39-entry kill map, ε = 6,
  τ = 11 with the exact H-kill set, and the 39/37/8/0 distribution —
  reproduced by my own exact arithmetic with a region engine disjoint
  from the registered one.
- CONFIRMED-3: the S2 one-sign-class law holds on the cohort (16-piece
  enumeration, all 84 combos); 0 singular-P combos.
- CONFIRMED-4: all 39 kill certificates (J, det J = P, two-point
  identities at registered AND my own points) verified independently.
- CONFIRMED-5: the full §7.3–§7.7 control table and the §7.6 join
  reproduce; D10 stays (2/3, 2); rand04/rand18/CF FM certificates
  hand re-derived.
- CONFIRMED-6: κ = 39 → E is the unique correct adjudication; no gate
  breached; bars exhaustive and exclusive.

## Strengthenings (non-blocking)

- The 16-pattern piece-slope enumeration is a cheap (milliseconds),
  engine-independent corroboration of the S2 sign-class law; it would
  make a good standing battery unit for any successor census on this
  family.
- The lexicographic ℚ[ε] strictness encoding treats all degenerate FM
  branches uniformly (no case machinery to get wrong); future second
  hands on strict-feasibility censuses could reuse it as a
  structurally-different second opinion. Caveat from my own run
  history: the ε-method's witness extraction must keep the lex order
  discipline (s⁰ < 0 is lex-negative regardless of s¹) — my run-2 bug
  is the cautionary example, and the known-answer controls are what
  catch it.

## Summary for the orchestrator

I attacked the exp-052 landing with a fully independent verifier —
lexicographic ℚ[ε] Fourier–Motzkin (both elimination orders), my own
witness constructions, my own nested lift evaluation, a 16-pattern
piece-slope enumeration on all 84 combos, hand re-derivations of every
§7 control, a byte-attacking pass over the encodings and gates, and a
deterministic replay — and failed to break it: 715/715 independent
checks pass, the replay is byte-identical modulo clock jitter, all 84
verdicts and every certificate reproduce, the S2 law holds with no
singular or hidden-negative-piece case anywhere, the §7 control table
and §7.6 join verify, and κ = 39 → E is the unique correct branch with
no gate breach. The one defect found is a cosmetic README typo ("an
INCLUSIVE excludes NOTHING", line 222) in the paraphrase layer — the
registered output itself is correct. My own verifier needed four
bug-fixes to get here, one caught by the prereg's own rand02 known-answer
control — recorded honestly, and the final 715/715 run is the archived
artifact. **Verdict: ACCEPT** (with a suggested dated one-word erratum
for CATCH-1 at the orchestrator's discretion).
