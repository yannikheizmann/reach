# E38 / M007 λ21 audit report — VERDICT: PASS (132/132 checks)

Fresh independent recomputation of the registered (λ21)/probe 23
claims: the μ1p frame/degree laws on the constructed instances
(math/notes/M007-wall-taxonomy.md §6.7 addendum 14, the μ1p block;
probe math/m007_sidefree_probe23.py, run-3 registered output).

## Verdict

**PASS.** The recompute script
(`e38_recompute.py`, output `e38_recompute-out.txt`): **132
checks, 132 PASS, 0 FAIL**, exit 0. Ground truth throughout:
DIRECT SUBSTITUTION of the concrete slice parametrization at
every grid t (exact Fractions, stdlib only, no probe imports);
the μ1p composition formulas (grad/const, degree ≤ 2 in t)
were then verified COEFFICIENT-BY-COEFFICIENT against that
ground truth — the auditor re-derived every frame from the μ1p
case analysis, not from the probe's code. Every law reproduced:

- **P23-1** (I1, the registered slice origin (0,0,−2)): B|slice
  grad (−2, t), const −4 EXACTLY — the t-cancellation visible
  IN the composition formula (the t¹ coefficient
  a_B¹·x₀⁰ + a_B⁰·x₀¹ + c_B¹ = −2+2 = 0), degree 0.
- **P23-2** (I2, λ=2): a(t)×a⁰ = 0 (A_t = (1+2t)A₀); the three
  fixed points on every plane; the restricted B IDENTICAL to
  P23-1 (constant frame ⟹ entry data unchanged).
- **P23-3** (I3 pure translation): no constant point (A_t = t on
  the A₀=0 grid); the linear frame satisfies the pin; B grad
  (−2, t), const 2t−4 (degree 1); E grad (t, 0), const −t²/2
  with the μ1p t² coefficient a_E¹·x₀¹ = −1/2.
- **P23-4** (I4 rotation, the (p23-2)(i) corrected origin
  x₀⁰=(0,1,0), i.e. the operative pin A_t = (x₁−x₂+1)+t(x₃+1)):
  a(t)·v₁ = a(t)·v₂(t) = 0, v₁×v₂(t) ≠ 0; A_t(x₀(t)) = 0; E
  under the MOVING frame grad (t, −t²/2) with Z¹ᵀa_E¹ = −1/2,
  const −t²/2 with BOTH composition coefficients (t¹ = 0, t² =
  −1/2) — the (p23-2)-corrected value.
- **P23-5** (I5 rescale-translate): the (α,β) system
  {α=0; 2α+β+1=0; 2β=0} inconsistent (exact + grid + sweep); the
  rational particular solution satisfies the pin; const_E =
  −t²/(2(1+2t)) RATIONAL with P_E = (1+2t)·const_E = −t²/2 =
  the μ1p P_f formula; the three-way tie {E, G₂, X1P} solved
  from the RATIONAL and the (1+2t)-CLEARED systems — IDENTICAL
  (u, s, v) at every grid t, all five equal to the registered
  run-3 values (e.g. t=−1/4: (−37/20, −37/20, 2/5); the
  auditor's closed forms s = (t²−t+2)/(t−1), v = 2t/(t−1));
  the cleared rows verified coefficient-wise as (1+2t)× the
  rational rows with ALL cleared coefficients polynomial of
  degree ≤ 2 (E: u-coeff t+2t², rhs −t²/2; G₂: rhs 2+3t−2t²;
  X1P: rhs 2+7t/2).
- **P23-6** (D4 branch_A under the constant frame): B (−2, t |
  −4), F (0, 1 | −t), G (0, −1 | 2−t) — the (p23-2)(iii)
  CORRECTED F/G constants (the docstring's pre-correction line
  keeps the swapped values, frozen by discipline; the
  correction block + run-3 govern, and both were verified
  here) — all six coefficient functions affine in (w, t).
- **Item 7**: the registered run-3 output re-parsed: 89
  per-check PASS lines + the ALL PASS verdict line (= the
  registered "90" count convention), 0 FAILs; all five printed
  P23-5d tie solutions equal this audit's independent solves;
  the P23-6 t=0 row shows the corrected F/G constants.

No registered value needed correction. The (p23-1)/(p23-2)
corrected values are exactly the form-derived ones.

## PROVENANCE (honest — the standing protocol again)

This chunk was launched ONCE as a fresh-context subagent per
the one-launch-then-immediate-fallback discipline
(ses_e0e6e8a0fffeyIbM6yIfUG2drU); it completed with NO text
response and wrote NO file — the same silent-death failure mode
as E34/E36/E37. The main-agent fresh-implementation fallback ran
immediately (provenance: main agent, same pattern as
E34/E36/E37).

Process slips in the AUDITOR's own script, documented (they
never touched the verdict layer — the substantive law checks
passed from the first execution): (1) the first execution
reported 7 FAILs, all in the audit script's own comparison
layers — a coefficient-shift bug in the cleared-row literals
(−(1+2t) written as [0,−1,−2] instead of [−1,−2,0]), a regex
that broke on nested parentheses in the Fraction-print parsing,
and a substring probe for the P23-6 output row; (2) a second
literal error (the X1P u-coefficient after clearing is 1+2t,
not t+2t² — the rational u-coefficient is 1, not t). Both fixed;
the fixed script passes 132/132. The buggy intermediate outputs
were not tee'd to files (a recording slip, documented here);
the bug classes and their fixes are stated above in full.

Tally: E29–E38 ALL PASS. Main-agent-provenance entries: E34,
E36, E37, E38. Subagent infra remains UNRELIABLE (four silent
deaths across the queue); the one-launch-then-fallback
discipline continues to work as designed.
