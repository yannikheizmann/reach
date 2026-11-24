# H033b — the CROWN-class rung — REPORT (orchestrator-executed)

Verdict per the frozen bars (skeleton f48511f + dated corrections
4c56f8d, 93a7349): **VERDICT-IMPOSSIBLE @1/16 REGISTERS.** Fixed-rule
CROWN cannot certify the 1/16 gate on ANY of the 22
certified-nonconstant nets at ANY budget in the sweep — 0/22
feasible (bar: ≥ 12/22 infeasible); infeasible at ALL b ≤ 8 on
22/22; the 1/256 gate likewise 0/22. L (the ≤ 2-byte scales price)
is undefined. The parent record's impossibility datum now GENERALIZES
across the standard certified-bound hierarchy's first two rungs:
forward intervals (H033a) and backward linear relaxations (this
probe) both fail the ε-standard even at toy scale. Exactness is
load-bearing.

## The measured price (best case, per net, min over the sweep)

- ε_CROWN best-case over the 22: median **2.739** vs the 0.0625 gate
  (best net **3.10× the gate**; worst 140×); IBP's best-case median
  was 3.70 (best 2.95×) — fixed-rule CROWN tightens IBP by ≈ 25% in
  the median and still misses the gate by a factor of 3 at best.
- Looseness factor ε_CROWN/ε_exact at b = 4: median 26.0 (5.3–53.2);
  IBP's was 30.4. Same order, same mechanism: crossing-unit secant
  looseness compounding through trained weights of magnitude several.
- **P-tight (recorded, not a bar): fixed-rule CROWN does NOT dominate
  plain IBP pointwise** — over the 396 (net, b) points: tighter 157,
  equal 131, looser 108. E0 worst datum: CROWN's max bound at
  identity ≈ 54.9 vs IBP's 39.6. The two rungs are incomparable
  pointwise; both are far above the gate everywhere that matters.

## The mechanism (unchanged in kind from H033a, now two-rung)

- **Identity-blindness persists:** ε_CROWN = 0 at the identity
  budgets (b ≥ 8) only on 12/36 nets — the same point-collapsed
  class as IBP; strictly positive on 24/36 (up to ≈ 54.9) where the
  exact instrument certifies exactly 0. The shared-x symbolic
  tracking cancels input-level correlations EXACTLY (HC3's
  corrected hand value 1 shows this) but cannot repair the per-unit
  term-wise ReLU relaxation.
- **The price lands on the fight population:** 13/14
  certified-constant nets are certifiable at 1/16 with penalty 0
  (the one exception is again pwl3-a1-s1, constant-by-cancellation);
  on the 22 honest-fight nets the gate-usefulness is exactly zero at
  both gates.

## Soundness (non-negotiable): PASS 396/396

ε_CROWN ≥ the imported frozen exact ε at every (net, b) point, exact
Fraction comparison, recomputed independently at adjudication. The
exact ε values and byte curves were imported (results-wph.json,
results-h033.json), never recomputed.

## Discipline record

- Two DATED PRE-RUN CORRECTIONS, both honest, both before the
  registered run: (i) HC3's hand value 4/3 → 1 (faulty hand pass
  used a spurious crossing interval; the corrected trace shows the
  shared-x coefficients cancel exactly — the rung's one real gain,
  visible at identity in HC3); (ii) the RED-relaxation control's
  pinned value 3/4 → 1/4 (the corruption threads through every
  crossing unit in both branches) — the smoke battery REFUSED to
  run on the wrong pin (exit 1, registered run not performed), the
  correction was committed (93a7349), and the rerun passed with
  the RED control firing below exact as required.
- Smoke battery: 27 checks, 0 fails (hand cases 7/4, 5/4, 1 all
  PASS; HC4 tie rule; RED-relaxation fires; RED-float raises;
  battery ×2 byte-identical).
- Registered run: 1467 checks, 0 fails; determinism ×2
  byte-identical serialization; ONE process, nice 19, 10.5 s wall;
  census heavy slot (PID 55101) untouched.
- Orchestrator-executed (two background lane attempts died silently
  with zero artifacts — the lane-death taxonomy's self-execute
  threshold); execution is first-hand by construction; the §18/§28
  standard is met by the machine record + the hand-traced smoke
  cases computed before any code ran.

## What this probe does NOT rule out (the honest remainder)

α-CROWN slope optimization (a further rung — the fixed secant/origin
rules here are not optimized), joint difference-network relaxations
(relaxing D's two branches TOGETHER rather than term-wise), and
subdivision (exact on 2D toy boxes in the limit — but it inherits the
dimension curse that motivates scaling, so it is not a real-net
route). The law so far: for the certified-ε STORAGE standard, the
plain and CROWN certified-bound classes are unusable at even toy
scale; the exact rational instrument is not a toy-scale convenience
but the only measured thing that works.

Artifacts: results-h033b.json (per-net per-b exact ε_CROWN strings,
imported ε_exact/ε_IBP, factors, bytes*_CROWN, penalties, bars),
run-output-h033b.txt (verbatim), executor.py, skeleton.md. Clock: start Sun Nov 22 15:32:31 CET 2026, end 15:32:55, wall 10.5 s.
