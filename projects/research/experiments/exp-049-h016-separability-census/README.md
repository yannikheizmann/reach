# exp-049 — H016: the certified additive-separability census

**STATUS: EXECUTOR REGISTERED, NOT LAUNCHED.** The census is the
orchestrator's launch act (flip `LAUNCHED = True` in
`run_exp049.py` — a one-line queue edit — then `--launch`). The only
execution performed at registration is the §7.3 self-test battery
(`--selftest`, sanctioned by the freeze layer): **29/29 cases PASS**
(transcript: `selftest-output.txt`).

## Frozen prereg (binding, incl. the orchestrator FREEZE layer)

`knowledge/frontiers/FH/PREREGISTRATION-H016-EXP049.md`
@ commit `1870ad14310476af0d822d48f57f670ea3976c7d` (2026-11-21).
The executor docstring carries the §2 biconditional proofs, the
discharged proof obligations (i) slice-affinity and (ii) the
COINCIDENT-wall case, the L1–L3 laws, and the registered DECISIONS
D1–D7 (ambiguity dispositions, each flagged for orchestrator review
before launch).

## What is registered

- `run_exp049.py` — the executor:
  - §2 H-procedure (anchor (0,0), slices u/v, residual H, exact
    strip cut sets from wall crossings — no grids, the
    (cell × u-strip × v-strip) refinement, vertex-certified
    biconditional; the ¼/½/¾ spot-checks retained as corroboration
    only).
  - Independently RE-DERIVED geometry engines (exact vertex
    enumeration, CCW ordering with the L2 sign law, exact convex
    clipping, exact shoelace); `w2_smoke.py` neither imported nor
    copied. L1: the only cache is content-keyed (exact Fraction
    pairs; no `id()` anywhere).
  - §3 registered outputs per net (verdict, exact witness, LB
    components, ν (primary, per-kink) and β (secondary, per-box),
    n_cells/n_walls/M/n_subregions/strip counts/per-stage seconds;
    byte accounting for separable nets with the pinned canonical
    two-factor encoding vs the exp-018 `bytes_region` convention).
  - §4 both bounds: the classical |Δ|/4 over the pre-committed
    kink-proximal rectangle family (Base/G sets, index-gap ≤ 2,
    exact midpoints; LB_rect and LB_rect|W) and the H-sup bound
    (‖H‖∞ and ‖H‖∞|W, vertex-exact with exact clipping to
    W = [−4,4]²); LB := max of both; kink-escape flagging.
  - §7 gates in code: exact-Fraction certification (floats only as
    marked `*_approx` renderings), exact coverage identity
    Σ subregion areas = (2M)² per net (mismatch → VOID, never
    patched), the §7.3 known-answer battery at start (must pass
    before any census output), 60 s/net K-analog cap with
    CERT-INFEASIBLE recording, §5 branch adjudication per the
    frozen rules (decisions D5/D6).
  - §1 strata: the 28-net cohort (frozen NETS list, exp-028
    `run_fc1.py::random_net` LCG loader imported unmodified) + the
    414-net degenerate universe (exp-013 `net_wnu` 3×17×8 = 408 +
    the six exp-016 D-nets; import-time STOP-not-guess count
    checks). Trained differential: DESIGN ONLY, not implemented
    (prereg §1.3).
  - CLI: `--selftest` (battery only), `--launch` (refuses unless the
    orchestrator's LAUNCHED=True), census writes `run-output.txt` +
    `results-e049.json` here.

## Projection (from §8 first-hand sizing + registration self-test)

Cohort census ≈ 3–10 s, degenerate pass ≈ 5–15 s, total well under a
minute single-CPU at nice 20 (LIGHT per the freeze layer). Controls
run end-to-end in 0.03–0.07 s each. Any net within 2× of the 60 s cap
is flagged regardless of the gate outcome.

## LAUNCH REVIEW (orchestrator, 2026-11-21 — the launch act's prerequisite)

Registration reviewed first-hand: self-test battery REPRODUCED by the
orchestrator (29/29 PASS, seconds-scale); executor structure checked
(LAUNCHED=False at run_exp049.py:275 with the orchestrator-only flip
comment; re-derived geometry engines present; 29 asserts; per-net
n_cells/M cross-assertions against reps.build).

**D1–D7 ALL APPROVED**: D1 (arrangement-wall-set cut superset — extra
cuts never invalidate a vertex certificate; cost-only risk, covered by
the 60 s cap + near-cap flagging) ✓; D2 (rectangle family on region
kink walls — a max over a smaller valid family only lowers LB_rect,
never invalidates) ✓; D3 (bytes_sep format pinned as registered;
format-dependence flagged; merged-breakpoint count feeds the F-branch
collapse criterion) ✓; D4 (kink-escape = no region wall meets the open
box, with the both-components-vanish consistency assert) ✓; D5 (MIXED
forcing ordered first, then S/E/F) ✓; D6 (min ν = 0 → MIXED, no
denominator games — the λ82 lesson) ✓; D7 (M < 4 degenerates to
full-box values by the same frozen formulas) ✓. The transversal-only
crossings reading matches the discharged obligation (ii). The
machinery boundary (frozen exp-017 functions called directly, cross-
asserted per net) is approved as read-only use of the same frozen
machinery.

**Development bug accepted**: the pairwise-intersection sign-negation
(invisible against origin-wall controls) was caught by the writer's own
battery, fixed, and pinned by the off-origin battery case — the L3
rationale working as designed; recorded here, not hidden.

LAUNCH DECISION: GO. The census is LIGHT (projected well under a
minute); the orchestrator flips LAUNCHED=True and invokes --launch.

## RESULTS LAYER (dated 2026-11-21; PROVISIONAL until the λ85 second hand)

**LANDED** (fresh complete run after the attempt-1 crash — see the
repair note below): total 35.8 s single-CPU nice 20, self-test
battery 33/33 PASS immediately before launch, transcript
run-output.txt + results-e049.json.

### Registered outcomes (adjudicated against the frozen §5 bars)

- **Stratum 1 (28-net cohort): S28 = 0/28 separable.** Every net
  carries an EXACT non-separability witness (vertex-certified on
  the registered refinement; e.g. rand02: witness (395/174,
  195/58), H = 385/348) and a rigorous distance lower bound
  LB = max(LB_rect, ‖H‖∞/4). Coverage gate exact 28/28; kink
  escapes 0; VOID/CERT-INFEASIBLE 0.
- **ν spectrum (per-kink PRIMARY normalization)**: min 0.00434
  (rand10), median 0.0654, max 0.4201 (rand27); max/min = 96.8 —
  an INFORMATIVE spectrum (≫ the ≥4 informativeness bar; the
  certified non-separability strengths spread two orders of
  magnitude across the cohort).
- **Stratum 2 (414-net degenerate universe): 414/414 separable,
  ALL collapse-explained** (≤ 1 interior breakpoint per factor,
  the collapse criterion len(bps)−2 ≤ 1 under the FIXED chain
  semantics).
- **BRANCH: FOLD (F) — pocket = degeneracy pocket.** Per the frozen
  §5 F rule and the H016 record's pre-committed fold: additive
  separability on the [2,2,2,1] universe EXACTLY characterizes
  the collapsed/degenerate configurations — no generic cohort net
  is separable, every degenerate one is, with trivial (≤1
  breakpoint) factors. **Folded into F-C boundary theory; NO new
  frontier is opened.** The ν spectrum + witnesses are the fold's
  boundary-theory material (certified non-separability strengths
  of the generic nets).
- Cost honesty: cohort 0.09–1.28 s/net (projection 0.1–0.3 held
  except rand19 at 1.28 s — well under the 60 s cap; no
  near-cap flags); degenerate ≤0.04 s/net; total 35.8 s vs the
  prereg's "<1 min" projection.

### Repair note (attempt 1, honest record)

Attempt 1 (launch commit 9610dff + flag flip) CRASHED on the
FIRST degenerate net: `ValueError: max() iterable argument is
empty` (run_exp049.py:883 corroboration loop). Diagnosis (confirmed
first-hand on the crash net by the orchestrator): `build_factor`'s
merge loop skips same-slope pieces but keeps the appended piece's
STALE interval end, so the breakpoint chain terminated early for
any factor with a merge (u-factor chain [−16,7] instead of
[−16,16]; v-factor [−16,0,7/2] instead of [−16,0,16]) — points
beyond the stale end had no covering piece. The battery's
separable control had NO merge case (the L3 gap). The crash
prevented a silently-wrong encoding rather than causing one.
Repair: one line (chain end = cuts[-1], the domain end) + FOUR
regression battery cases (constant/trailing-mid/merge chains +
reconstruction). Attempt-1 transcript preserved:
run-output-attempt1-CRASHED.txt. The repaired run is a FRESH
COMPLETE census (deterministic; supersedes attempt 1 entirely —
no partial reuse). Stratum 1 of attempt 1 (28/28 non-separable,
identical per-net values where visible) is consistent with the
fresh run; only the fresh run is the registered result.

### ERRATUM (dated 2026-11-21, from λ85's ACCEPT audit)

The results layer's "median 0.0654" is the **upper-middle (15th) order
statistic** (113/1728 ≈ 0.06539), not the standard even-count median,
which is **893/13824 ≈ 0.06460** (mean of the 14th = 49/768 and 15th
order statistics). No bar input is affected: the spectrum
informativeness bar reads max/min only (484/5 = 96.8 exact, both
first-hand re-verified by the adjudicator and by λ85). The same
figure appears in the D013/STATE landing entries — corrected by this
erratum, not retro-edited.
