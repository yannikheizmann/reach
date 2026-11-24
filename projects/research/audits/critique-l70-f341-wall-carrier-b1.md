# Audit λ70 — F-34.1-CANDIDATE: the Wall–Carrier Law, b₁ direction (exp-034), second hand

**Unit 89 remit (CRITIC-PROTOCOL.md lines 4094–4114).** Adversarial
second-hand adjudication from first principles, compute-first: every
check below was re-executed in my own process from the frozen modules
(exp-026 `run_fb1b.py`, exp-028 `run_fc1.py`, exp-034 `run_exp034.py`
imported unmodified), exact `fractions.Fraction` arithmetic, with the
recurring-error class-10 cache guardrail (`fb._dp_cache.clear()`
bracketing every direct `type_key` call — the imported `canon_at`/
`safe_key`/`raw_key_at` paths already do this; my own `type_key` calls
in `rerun_l70.py`/`adjudication_l70.py` are bracketed the same way).

Scratch scripts and verbatim logs: `audits/scratch-l70/`
(`rerun_l70.py` + `rerun-l70.log`/`rerun-l70.json`, `taxonomy_l70.py`,
`adjudication_l70.py`). No git commands were run; no frozen file was
modified.

---

## (i) Independent re-derivation of the E1/E2/E3 taxonomy; missing-class hunt

**Method.** I re-implemented the predictor from the prereg text alone
(`taxonomy_l70.py::my_events`), from the net parameters, and compared
value sets against the frozen `run_exp034.predicted_events` for all 30
nets — after first deriving, from the masked-form algebra
(`tropics.masked_forms_direct`: z_j|s = W2_j·(x + (b₁, b₁[1])) + b₂_j),
that the whole level-2 scene (z-lines, their crossings, the parent
quadrant edges x₁ = −b₁, x₂ = −b₁[1]) is **rigid in u-coordinates**;
only the small box [−2,2]² (fixed in x-coordinates) moves relative to
it, at unit translation speed in x₁. This frame fact drives the whole
completeness analysis:

- **E1 (presence).** Parent∩box full-dim flips exactly when the box
  edge crosses the u₁-kink: (1,·) parents at b₁ = −2, (0,·) at b₁ = +2
  — exactly ±W, W = 2|w₁₁|+2|w₁₂| = 2 for identity W₁. ✓
- **E2 (z-line geometry).** Cell-count changes of the ≤2-line
  arrangement within the translating window occur only when: a
  z-line passes through a window vertex (the 6 fixed-x vertices are
  b₁-dependent equations; the moving parent-edge vertices give
  b₁-independent conditions — z_j at u₁ = 0 is W2_j1·u₂ + b₂_j —
  matching the prereg's remark); a vertical masked line reaches a box
  edge (x₁ = ±2); a two-line crossing point (u-fixed) crosses a
  **moving** box edge (u₁ = ±2 + b₁ → b₁ = u*ₓ ∓ 2). The prereg's
  other listed boundaries (x = −b₁, y ∈ {−b₁[1], −2, 2}) are u-fixed
  against a u-fixed crossing point — **structurally vacuous classes**
  in this direction; the frozen code implements them correctly as
  never-firing (`_affine_root` of a constant → None). My first
  independent implementation treated the x = −b₁ crossing as firing
  and disagreed on exactly one value per net; on re-derivation the
  frozen code is right and my bug. Final value-set comparison:
  **30/30 nets match exactly.**
- **E3 (coincidences).** See item (iv) — provably unable to fire.
- **Structural exclusions.** With n₂ = 2 there are at most two lines
  per parent, so no three-line concurrency class exists; parallelism
  of line pairs is b₁-independent (rows fixed); surv/big-box semantics
  are b₁-invariant (the certified box always contains all arrangement
  structure — its M is a max of |affine| functions of b₁ — and LP
  duality on the u-rigid system shows no feasibility pattern can
  flip). Consistent with the registered data: the 154 mechs use only
  `parent(*).cells` + `small_glob` parts; no surv/big/hull part
  jumped anywhere.
- **Adversarial hunt for a silently swallowed class.** The one
  mechanism by which the 1/16 scan could hide real walls is a
  *canceling pair*: two key-changing events inside one grid cell whose
  end-keys coincide, making the cell a non-jump interval. Empirically:
  cohort-wide there is exactly **1** non-jump cell containing ≥2
  interior predicted events; I flip-tested its events individually —
  **0 hidden walls** (`adjudication_l70.py` §B). Structurally, the
  u-rigidity makes single-feature in/out pairs Δb₁ = 4 apart (window
  width), never within one cell.

**VERIFIED** — taxonomy re-derived independently and complete for this
family/direction; value sets match 30/30; no missing firing class
(K1's 154/154 below is the empirical net); no silently swallowed wall.
Minor note (not a flaw): several prereg-listed E2 boundary classes are
vacuous in this direction (b₁-independent conditions) — the prereg
text over-lists, the code is correct.

## (ii) Re-run of the 30-net scan + flip tests; 154/154 + 0 K2

Full independent re-execution (`rerun_l70.py`, 1195 s, exact Fractions,
my own loop from the prereg §Adjudication, frozen machinery, guardrail
applied):

```
TOTALS: 154 jumps, 155 walls, 436 events, 282 calm
K1 fails: [(8, '47/16', '3', ['71/24', '3'])]
K2 fails: []
```

This reproduces the registered verdict bit-for-bit (`results-e034.json`:
154/155/436/282, K1 = [[8, '47/16','3', ['71/24','3']]], K2 = []). I
also cross-checked the frozen artifacts against each other (per-net
jump counts and event counts in `run-output.txt` vs
`results-e034.json`: no mismatches). Under the **corrected** criterion
I re-adjudicated all intervals myself from freshly computed keys
(`adjudication_l70.py` §A): **154/154 resolved, 0 fails**, and my
per-net confirmed-wall lists equal the frozen ones net by net (asserted
in the script). The corrected criterion is applied uniformly, not
fitted: my uniform re-application from scratch agrees.

**VERIFIED** — 154/154 resolved under the corrected criterion (the
registered K1 firing reproduced exactly and adjudicated below), 0 K2;
all registered tallies (154/155/436/282) reproduced independently.

## (iii) Adversarial examination of the adjudication layer (the load-bearing step)

The registered K1 demanded canon(w_m+ε) = canon(b) when a wall sits at
the right endpoint b — i.e. demanded the at-wall key equal the RIGHT
side. The corrected criterion demands the at-wall key equal ONE of the
two sides, strict equality on all interior segments. Questions: is
"at-wall = a side" structurally necessary here? Could a wall-only key
be silently accepted?

- **Empirical, all 155 confirmed walls, fresh keys**
  (`adjudication_l70.py` §D): at-wall key equals exactly one side at
  every wall — 70 left, 85 right, 0 both, **0 wall-only**. By type:
  E1− (b₁ = −2, all 30 nets) → LEFT side; E1+ (b₁ = +2, all 30) →
  RIGHT side (deterministically the *absent* side — the degenerate
  parent's cells read (−1,−1), the absent convention, at the wall);
  E2(1,1): 42 left / 57 right (birth- vs death-type geometry walls);
  E2(1,0): 31 left / 28 right. This confirms the adjudication's
  structural claim at birth-type, death-type, and presence walls.
- **Could a wall-only key be silently accepted?** No. The corrected
  criterion *rejects* a key that equals neither side (kb ∉ {left,
  right} → interval unresolved → K1 stays fired). The relaxation
  relative to the registered criterion applies only when b is exactly a
  wall, in which case there is no open segment (w_m, b) inside which
  anything could hide; all interior segments remain strict
  (any hidden wall strictly between confirmed walls flips the key and
  fails the check). So the corrected criterion cannot mask an
  unresolved interval; it only removes a side-convention false positive.
- **The exp-035 E4 datum (protocol lines 4128–4139) and its bearing.**
  Wall-only keys DO exist — at certified-box blow-up points (E4,
  w₁₁ = 0 in the w-direction: M(w) ~ b₁₀/|w| → ∞ keeps dead-side
  parents certified-present for w ≠ 0 and absent at 0). So
  "at-wall = a side" is NOT a universal convention — it is
  wall-TYPE-dependent. For exp-034 this is dispositive in the
  adjudication's favor, not against it: in the b₁ direction w₁₁ = 1 is
  fixed, and M(b₁) is a maximum of finitely many |affine| functions of
  b₁ (machine-sampled per net at b₁ = −12, 0, 12: bounded,
  O(10)–O(100), no blow-up; a blow-up point would require a swept row
  weight → 0, which cannot happen in a pure-bias sweep). Hence E4-type
  wall-only keys **cannot occur** in this direction, the corrected
  criterion's side convention is valid for every wall type this family
  produces, and — the scope warning — the criterion must not be
  reused in the w-direction, where it would wrongly reject E4 points.
  The exp-034 adjudication layer applies it only to b₁-direction
  walls.
- **The failing interval itself** (`adjudication_l70.py` §C, my own
  fine scan at step 1/1024 over [47/16, 3] with fresh keys): exactly
  one interior jump bracket, (3029/1024, 1515/512), containing the
  predicted wall 71/24 = 2.9583… exactly; the endpoint wall 3 produces
  no bracket because canon(3) = canon(3−ε) ≠ canon(3+ε) — the at-wall
  key equals the LEFT side, the birth-type structure claimed. This
  independently confirms the adjudication's checks (1)–(3), including
  after its own recorded fine-scan bound fix (the first attempt's
  `3*128` no-op bug was caught before use and honestly recorded).

**VERIFIED** — the corrected criterion is principled for this family
and direction, applied uniformly, 154/154 from fresh keys; at-wall =
one side holds at all 155 walls across birth-, death-, and
presence-type walls; no wall-only key exists or could be silently
accepted (the criterion rejects wall-only keys; M(b₁) cannot blow up
with w₁₁ = 1 fixed). The exp-035 wall-type-dependence datum scopes but
does not undermine the adjudication.

## (iv) E3 non-firing and the 282-calm count

- **E3 non-firing is structural, and I can prove it.** For every mask
  s and row j, the b₁-coefficient of the masked bias equals the masked
  row's x-component (α = row[0]); machine-verified over all 30 nets ×
  2 rows × 4 masks: **True**. Hence any pair of subset-terms with
  identical rows (the E3 structural precondition) has α-difference 0 —
  the bias difference is **constant in b₁**. Enumerating all
  row-equal term pairs cohort-wide: **1314 pairs — 550 identical
  (dedup), 764 with nonzero constant bias difference (never
  coincide), 0 with any b₁-dependent coincidence condition.**
  Consequently the E3 code paths can never emit an event value
  (solve_linear(0, β) → None), and indeed the frozen predictor's
  output contains **0 E3-tagged values** among all 455 predicted event
  values (tag census over in-range events: E1+ 30, E1− 30, E2(1,0)
  119, E2(1,1) 380; no wall in the cohort carries an E3 tag). This
  confirms the README's claim that form coincidences are
  b₁-independent in this direction — with the precise mechanism
  (u-frame rigidity: coincidences are conditions on u-fixed data).
- **282 calm count.** My independent re-run counts predicted in-range
  events calm by the ε = 2⁻²⁰ flip test: **282/436**, matching the
  registered count exactly. Shadowing (e.g. net k=1: 16 predicted
  events, 3 walls) is real and generic in this direction.

**VERIFIED** — E3 non-firing is structural (proof + machine check:
α = row[0] for all masks; 1314/1314 row-equal pairs b₁-constant; 0
E3-tagged events exist); 282/436 calm reproduced independently.

---

## Minor observations (QUESTION-level, none affecting the finding)

1. **Prereg over-lists vacuous classes** (the x = −b₁ and
   y-boundary crossing classes, moving-parent-edge vertices): in the
   b₁ direction these are b₁-independent conditions and can never fire.
   The run implements them harmlessly (dead paths). Documentation
   hygiene only; the claimed law is about the *firing* event set,
   which is complete.
2. **Scan resolution samples segment endpoints only.** Constancy of
   the canonical key on an open inter-wall segment is inferred from
   endpoint equality, so an exact canceling wall pair *inside one grid
   cell* would be invisible to the scan (it would not be a jump
   interval at all). I checked the only cohort cell where this was
   possible (1 non-jump cell with ≥2 interior events): clean. In any
   case such walls would sit at predicted values, so the *law*
   (jumps ⊆ predicted events) is unaffected; only the jump census
   could in principle undercount. Residual skepticism only — no
   counterexample exists in the cohort.
3. **E3 attachment map**: the run maps E3 → small_glob only, weaker
   than the prereg's "parents carrying the coinciding terms +
   small_glob". Conservative direction (a spurious K2 firing, never a
   silent pass), and moot since E3 never fires.

## Verdict

**No issues found; verified:** taxonomy independently re-derived and
complete (value sets 30/30, missing-class hunt clean, canceling-pair
cell clean); registered run reproduced exactly (154 jumps / 155 walls /
436 events / 282 calm, K1 firing reproduced, 0 K2); corrected criterion
independently re-applied to all intervals (154/154, fresh keys) and
adjudicated principled — at-wall key equals exactly one side at all
155 walls (birth-, death-, presence-type), no wall-only key possible
in this direction (M(b₁) bounded piecewise-affine, w₁₁ = 1 fixed; the
exp-035 E4 wall-type datum scopes but does not undermine it, and the
criterion would reject, not silently accept, a wall-only key); E3
non-firing structural (α = row[0]; 1314/1314 pairs b₁-constant; 0
E3-tagged events) and the 282-calm count reproduced. F-34.1-CANDIDATE's
b₁-direction claim holds at its registered scope as stated.
