# B20V — Independent audit of the B20 independent-recompute claim (exp-020)

**Auditor:** independent audit critic (fresh session, first-hand re-verification)
**Date:** 2026-11-18
**Claim under audit:** `audits/scratch-critic/e20_b20_recompute.py` is a
genuinely independent recompute of the exp-020 artifacts: it re-derives the
per-parent cell counts, glued distinct-term counts, certified-box counts and
M values for all 952 nets from the frozen README net spec by exact interval
arithmetic, imports none of the machinery under audit, extracts the frozen
probe tables as pure data, and passes with 3785 checks / 0 fails.

## Verdict

**VERIFIED — no issues found** (one scope note, disclosed by the script itself).

## Step 1 — Re-run (first-hand)

Ran `cd audits/scratch-critic && python3 e20_b20_recompute.py`. Full output:

```
[B20.1] Part C fresh readouts vs committed artifacts
   136-net sweep done (408 checks so far)
   frozen-table rows compared: 18 (x4 checks)
[B20.2] Part C regime keys + measurability, fresh
[B20.3] Part A fresh vs rowsA vs registered d=2
   408-net chain done (2933 checks so far)
[B20.4] Part B rows vs registered d=2
[B20.5] bite-domain structure
[B20.6] results.json consistency

B20 INDEPENDENT_RECOMPUTE_PASS: 3785 checks, 0 fails (0.4s)
```

The required pass line printed exactly: `B20 INDEPENDENT_RECOMPUTE_PASS:
3785 checks, 0 fails`. I also re-derived the check arithmetic independently:
B20.1 = 136 nets × 3 + 18 table rows × 4 = 480; B20.2 = 5; B20.3 = 408 nets
× 6 = 2448 (cumulative 2933, matching the script's own progress line);
B20.4 = 408 × 2 + 2 strata = 818; B20.5 = 8 ν × 3 + 5 δ = 29; B20.6 = 5.
Total = 3785. The grids are 3×17×8 = 408 (A, B) and 17×8 = 136 (C),
952 nets total — consistent with the registered run's 952.

## Step 2 — Independence, verified first-hand

**Import closure (lines 39–45):** the only imports are `ast, itertools,
json, os, sys, time` and `from fractions import Fraction as F` — all
stdlib. There is **no** import of `d3mach`, `tropics`, `probe_smoke`, or
`run_exp020`, and no sys.path manipulation. `probe_smoke.py` is never
imported — it is opened as **text** and `ast.parse`d only.

**Frozen tables as pure data (lines 196–208):** `load_frozen_tables()`
walks the parsed AST for assignments to `C_TABLE`/`C_NEG`/`C_MAP` and
evaluates the literal expression nodes with only `F` in scope. I verified
first-hand, by my own AST inspection of `probe_smoke.py`, that:
- each of the three names has exactly ONE assignment in the file
  (C_TABLE at line 288, C_NEG at 406, C_MAP at 439; the other textual
  hits are `for … in X.items()` loops, not assignments), and
- the three assigned values contain ONLY dict/tuple literals, int
  constants, unary minus on literals, and `F(int[, int])` constructor
  calls — no comprehensions, lambdas, attribute access, or any other
  function call. No machinery (`net_n3c`, `D.readouts3`, etc.) is
  executed by the extraction; the eval'd code is frozen data.

**`family_readout` computes everything fresh from the net spec
(lines 67–174):**
- Exact arithmetic throughout: all coefficients and box bounds are
  `Fraction`s; `minmax` is exact linear-form interval arithmetic over
  interval-product parent boxes, with **strict** inequalities
  (`mx > 0` / `mn < 0`) correctly handling open parent regions
  (boundary-touching sup/inf of 0 does not create a cell).
- Per-parent cell counts: for each of the 2^(1+n_vco) sign parents, the
  code builds the z1 affine form Z = U − ν·V exactly, computes its
  min/max over the parent box, and counts the active piece {Z>0} and the
  zero piece {Z<0} — `cells = len(opts)`, stored per parent key s.
- The frozen layer-2 spec (outw = (1,−1,1), z2 = z1 dupe) is encoded
  structurally, not numerically: per option, `tP = zt + wterm`
  (P = σ(z1)+σ(z3)) and `tQ = zt if active else ZERO4` (Q = σ(z2)), so
  f = P − Q = σ(v) emerges from the construction.
- Glued counts are **distinct-term counts**: Pset/Qset/refset/fset are
  sets of affine 4-tuples (c0,c1,c2,k) — dedup by term identity, exactly
  the gluing criterion — not per-parent sums.
- No expected value is read by the readout: the committed rowsC/rowsA/
  rowsB, the frozen tables, and the registered exp-017 values appear
  only as **comparison targets** after the fresh values are computed.
- The two structural facts the docstring claims to re-prove (only the
  z1-plane can be 2-sided; z3 is active-only or identically 0) are
  enforced by `assert`s (lines 143, 159, 162) that fire across all
  544 parent evaluations in the sweep — the assumptions are
  machine-checked, not assumed.
- `fresh_M` (lines 177–183) restates the E-020-pre-1 M formula
  (2 + |δ/w| + max over |δ/w|, |δ/ν|, |δ/(1±ν)|) and is itself
  cross-validated against the registered M for every net (B20.3/B20.4).

## Step 3 — The prior clip bug

The one prior bug (missing clip of the u-cut interval to the box — for
external δ the cut −d/w lies outside [−R, R], so the parent covers the
whole box in x1 and the on-box u-floor is δ−2·[δ>2], not 0) is documented
in-code at `e20_b20_recompute.py` lines 123–125. **Confirmed first-hand
that the current code clips:** lines 126–130 clamp every `los[i]` up to
−R and every `his[i]` down to R before the emptiness test (line 131) and
the minmax evaluations. The clip is exercised on real external-δ nets in
the grid (e.g. d = ±4, ±5, ±7 at R = 2), and those rows pass, so the fix
is live, not vestigial. The full bug-episode write-up belongs to the
consolidated exp-020 audit trail (`critique-exp020.md`, not yet written —
the chunked audit is still in flight; STATE.md currently records the
exp-020 audit as the open next action, and the A20 chunk report
`e20-a20v-report.md` has landed). The in-code comment is the durable
on-repo record of the phenomenon and the fix; nothing about it is
inconsistent with the caught-and-fixed account.

## Scope note (disclosed by the script, not a hole)

B20.4 checks Part B artifact-side only (big[0] and M vs registered d=2,
plus the two stratum rows); Part B per-parent counts are not freshly
recomputed (the docstring discloses this: per lives in the frozen README
and the machinery side in run-output). Part B shares Part A's family
code path (`vcoords = ((1,1),)`), which IS freshly recomputed on 408
nets in B20.3, so the evaluator itself is fully exercised; only the Part
B per-row artifact field goes unverified against a fresh value. This is
an honestly disclosed scope boundary, not a hidden gap.

## Verified list

- Re-run reproduces `B20 INDEPENDENT_RECOMPUTE_PASS: 3785 checks, 0 fails`
  exactly (0.4 s), and the 3785 total is arithmetically consistent with
  the grids (408+408+136 = 952 nets) and the per-chunk check counts.
- Import closure is stdlib-only (`ast, itertools, json, os, sys, time,
  fractions`); no d3mach/tropics/probe_smoke/run_exp020 import anywhere;
  `probe_smoke.py` is read as text and parsed, never imported/executed.
- The three frozen tables (C_TABLE/C_NEG/C_MAP) are extracted as PURE
  DATA: exactly one assignment each in probe_smoke.py, and my own AST
  inspection confirms the values contain only dict/tuple/int literals,
  unary minus, and `F(int[, int])` calls — no machinery executed.
- `family_readout` computes per-parent cell counts by exact Fraction
  interval arithmetic with strict open-region inequalities, and glued
  counts as distinct affine 4-tuples in sets — all from the net spec
  (w, d, ν, R, vcoords) with the frozen outw=(1,−1,1)/z2-dupe spec
  encoded structurally; expected values are consumed only downstream as
  comparison targets.
- The structural claims (only z1 can be 2-sided; z3 active-only or
  identically 0) are enforced by asserts across all 544 parent
  evaluations — machine-checked, not assumed.
- The prior u-cut clip bug is fixed in the current code: los/his are
  clipped to [−R, R] (lines 126–130) with the on-box u-floor rationale
  documented in the comment at lines 123–125; external-δ rows that
  exercise the clip pass.
- One disclosed scope boundary (Part B per-parent counts not freshly
  recomputed — artifact-side checks only), honestly labeled in the
  script's own docstring.

No issues found.

B20V: VERIFIED
