# exp-052 — H013 iterative-root Tier-1 factorization census (EXECUTOR)

**STATUS: REGISTERED, NOT LAUNCHED.** `LAUNCHED = False` at the top of
`run_exp052.py`; it is flipped ONLY by the orchestrator's launch act
(a one-line queue edit after executor review — the exp-049/050/051
house pattern).  The only execution sanctioned at registration is
`--selftest` (run: 74/74 cases PASS, `selftest-output.txt`).

Frozen prereg (binding, all 13 sections):
`knowledge/frontiers/FH/PREREGISTRATION-H013-EXP052.md` — §13 freeze
items 3 (D1–D12 approved, D2 without the far leg) and 5 (executor
mandates) included.

## What this is

The S2 Tier-1 determinant-obstruction census on the full 28-net
exp-038 cohort (frozen `NETS` list, loaded via the frozen exp-028
`run_fc1.py::random_net` LCG loader — the ONLY external import,
UNMODIFIED) × the registered lift family {x1, x2, x1+x2} = **84
(net, lift) combos**, plus the secondary H-object census (28 rows,
det W2 < 0 kills, unconditional per M012).  Per combo the exact
decision: P = det(W3)·det(W2) and the fully-active region
R = {u > 0 : W2u + b2 > 0} decided exactly (row-sign shortcut /
zero-row degenerate branches / strict-inequality Fourier–Motzkin
over Q).  KILL ⟺ P < 0 ∧ R ≠ ∅; every verdict — kill AND
inconclusive — carries an exact certificate (§4 one-sidedness law:
an INCONCLUSIVE excludes NOTHING).  Kills get the §2.3 two-point
endpoint-checked validation.  Adjudication at the frozen §13.4 bars:
κ ≥ 9 → E; 1–8 → M; 0 → K; gate breach → X (forced MIXED).

## Files

- `run_exp052.py` — the executor.  CLI: `--selftest` (the §7
  battery; sanctioned at registration), `--launch` (refuses unless
  the orchestrator has flipped `LAUNCHED = True`; then runs the
  battery first — it gates ALL census output — and writes
  `run-output.txt` + `results-e052.json`).
- `selftest-output.txt` — the registration battery run (verbatim,
  74/74 PASS).
- (post-launch only: `run-output.txt`, `results-e052.json`.)

## The battery (the launch gate, §7.1 gate 3 — the λ82 law)

Exercises BOTH outcome classes and every registered control:
- **K1** (rand02/x1): the known-answer KILL — P = −29/6, J =
  [[−11/12, −119/36], [−1, 5/3]], det J = −29/6 = P, two-point
  endpoint-checked PASS; prereg witness (1/6, 19/3) verified with
  preacts exactly (157/18, 1/36); **K2–K9**: all eight no-kill
  combos with exact expected det products and verdicts, run
  END-TO-END through the production `analyze_net` path (the per-net
  region decision feeding the per-lift verdicts).
- **K4** (rand11/x2): P = −16/27 < 0 but region EMPTY (rowsign row
  0) — the kill must NOT fire.  **CΔ**: P = 0 with NONEMPTY region —
  INCONCLUSIVE-SINGULAR, never kill.  **CF**: FM-only emptiness with
  the certificate byte-matching §7.5's registered u2-interval
  ("u2 > 0 AND u2 < −1/2 with 0 >= −1/2").  **CE**: the constructed
  KILL with J = W2, det −3, bounded region, both prereg validation
  points verified exactly.
- **§7.7 FM degenerate units**: zero-row drop (b2 > 0), zero-row
  trivial (b2 ≤ 0, both 0 and −7/6), FM constant contradiction
  (coincident strict boundaries), parallel redundant boundaries,
  unbounded-nonempty (rand02) and bounded-nonempty (CE) — plus the
  D10-adjudicated rand02 recession value W2(1,1)ᵀ = (2/3, 2).
- **§2.4 identity gate** on all nine subsample combos (identity vs
  direct det W3, fail-loud) and every census combo at launch.
- **§7.6 join**: loaded params BYTE-EQUAL to the repair-lane JSON
  `params_firsthand` for rand02/11/25; all nine det W3 / det
  products / det W2 reproduced from the executor's OWN computation
  and byte-checked against the JSON; rand11/25 hand-proof row
  indices parsed and cross-checked; rand02 JSON witness checked.
- **Loader determinism** (double reload, byte-equal): nets
  {1, 2, 11, 25} in the battery; all 28 per net at census (gate 2).
- **END-TO-END production-path cases** (the twice-learned exp-050
  lesson): the mini-cohort CE/CΔ/CF through the FULL production
  `analyze_net` → `all_rows` chain, with NET/LIFT/KILLCERT rows
  byte-asserted against hand-derived expected encodings, cohort
  tallies (κ = 2, ε = 1, τ = 2), and adjudication branch coverage
  (κ = 9 → E, 8/1 → M, 0 → K, breach → X).
- **Single-net smoke** (rand02, full production path, real cohort
  net; NO census, NO results files): milliseconds.

## Design decisions and ambiguity dispositions (the D-pattern)

Every call beyond the prereg's letter, flagged for orchestrator
review before launch (also in the module docstring).  **D-E2 is a
flagged ambiguity resolution, not a silent guess.**

- **D-E1** FM eliminates u1 first (projects onto u2).  §2.2's
  certificate spec leaves u_i unpinned; u1-first byte-matches §7.5's
  registered CF certificate (the u2-interval).
- **D-E2 — FLAGGED AMBIGUITY.** A W2 row ≡ (0,0) with b2_r < 0
  satisfies BOTH the §2.2 trivial-certificate branch (b2_r ≤ 0) and
  the row-sign condition (all entries ≤ 0, b2_r < 0); the prereg
  lists the shortcut first but the L2 law makes the zero-row case an
  explicit flagged branch.  Resolution: the more specific zero-row
  branch is checked FIRST and labels it TRIVIAL-ZEROROW; row-sign
  still fires for every non-zero all-nonpositive row (K4 row 0,
  rand25 row 1 — both battery-verified).  Either label is a true
  certificate; only the label differs.  For the orchestrator to
  adjudicate.
- **D-E3** Witness back-substitution choice rule (midpoint /
  max+1 / min−1 / 1; a variant rule supplies the §2.3 second
  point).  The prereg requires "a rational witness" without pinning
  one; every witness is explicitly verified against all four strict
  inequalities, so any rule is sound.
- **D-E4** Battery loader-determinism scope is nets {1, 2, 11, 25}
  (the single-net smoke sanction bounds the battery); the full
  28-net double reload is census gate 2.
- **D-E5** A battery-only boundedness corroboration helper (exact
  recession-cone check) exercises §7.7's bounded/unbounded shapes
  and the D10 value.  NOT a registered census output, never gates
  one.
- **D-E6** Emptiness-certificate exhibition rule: if the max DIRECT
  lower bound (e.g. u2 > 0) already contradicts the min upper,
  exhibit that pair — this byte-matches the registered CF
  certificate; else exhibit (max lower, min upper).  Both are valid
  certificates.
- **D-E7** Certificate class labels (ROWSIGN, TRIVIAL-ZEROROW,
  FM-1D-CONTRACTION, FM-CONST-CONTRACTION, WITNESS; per-lift
  P-POSITIVE / P-SINGULAR / REGION-EMPTY:* / KILL-FULL).  The prereg
  says "labeled which" without pinning names.
- **D-E8** Row encodings (NET|, LIFT|, KILLCERT|, TIME|, COHORT|
  rows; delimiters "|", "=", ",", ";" identical across rows of a
  kind).  Timings live ONLY in TIME rows so value rows are
  byte-assertable.  The prereg mandates fixed format but not the
  exact format.
- **D-E9** H-object labels: H=KILL (det W2 < 0, M012
  unconditional) / H=NO-KILL (det W2 ≥ 0; no existence claim either
  way — §4).
- **D-E10** The rand11/25 join cross-check parses "row 0"/"row 1"
  from the JSON hand-proof strings and compares to the engine's
  ROWSIGN row index.
- **D-E11** CE/CΔ/CF run through the full production 3-lift path
  (the prereg registers them at h = x2 only); the other lifts'
  expected values are hand-derived and battery-asserted (CE: x1
  P = 0 SINGULAR, x1+x2 P = −3 KILL with J = [[1,−2],[−1,−1]];
  CΔ: all P = 0; CF: x1 P = 0, x1+x2 P = −8 EMPTY).
- One battery-unit fix during registration (recorded): the first
  constructed FM-constant unit (b2 = (1,0)) actually surfaces as a
  1D interval contradiction (u2 > 0 ∧ u2 < 0) — a true but
  non-constant certificate; replaced by the coincident strict
  boundaries u1+2u2 > 2 ∧ < 2 (b2 = (−2,+2)), which eliminate to
  exactly "0 > 0 with 0 >= 0" (this is also the concrete realization
  of the prereg's "u_i > a ∧ u_i ≤ a"-flavored coincident-boundary
  certificate form).

No other ambiguities or apparent prereg defects were hit: every
§7.3–§7.7 hand value reproduced exactly on the first battery run.

## Cost honesty (§8 projection)

Exact 2×2 rational arithmetic throughout: three determinant products
+ one exact FM decision (four strict inequalities, one elimination
pass) + per-kill two-point evaluations per net.  Measured: **~0.2 ms
per net** (battery smoke), so the 84-combo census projects to well
under 1 s of compute (loader + assembly + adjudication dominated),
versus the 60 s/net house cap — ≥ 5 orders of margin.  The census
also runs the battery first (~2 s incl. loader import) and the
28-net double-reload determinism gate.  LIGHT compute under the CPU
policy's seconds-scale clause.

## LAUNCH REVIEW (orchestrator, 2026-11-21 — the launch act's prerequisite)

Registration reviewed first-hand: self-test battery REPRODUCED by
the orchestrator (74/74 PASS); the --launch refusal gate verified
live (refuses while LAUNCHED = False).

**D-E2 RATIFIED (dated pre-launch clarification, before any census
data exists — the exp-050 §5-gap-fill precedent):** a W₂ row ≡ (0,0)
with b₂_r < 0 satisfies BOTH the §2.2 trivial-branch condition and
the row-sign condition — both are TRUE emptiness certificates for
that case, so only the LABEL differs. Pinned rule: the more
specific TRIVIAL-ZEROROW branch is checked FIRST; row-sign fires
for all non-zero nonpositive rows (K4/row 0 and rand25/row 1
verified in the battery). The prereg's prose ordering (row-sign
listed first) is a presentation order, not a registered priority.
The second hand adjudicates against this pinned rule.

The writer's one registration-time battery-unit correction (the
FM-constant unit rebuilt on coincident strict boundaries, b₂ =
(−2,+2) → the registered "0 > 0 with 0 ≥ 0" certificate form) is
RECORDED and sound — the first attempt was true-but-not-the-
registered-form, and the replacement concretely realizes the
prereg's certificate class. The known-answer discipline working.

LAUNCH DECISION: GO. Census projects well under 1 s compute
(measured ~0.2 ms/net on the smoke); the orchestrator flips
LAUNCHED = True and invokes --launch.

## RESULTS LAYER (2026-11-21 — PROVISIONAL until the λ88 second hand)

Registered outcomes (verified first-hand against results-e052.json +
run-output.txt):

- 28/28 nets OK; battery-first 74/74; 84 combos over the 3-lift
  family; loader determinism attested per net; cohort compute
  **0.008 s** (LIGHT, ≥ 5 orders of margin under the cap).
- **κ = 39/84 — BRANCH E (OBSTRUCTION-BITES), at 4× the bar.**
  The frozen bar was κ ≥ 9 (the honest 84/9 ≈ 9.3 subsample
  extrapolation); the cohort delivered 39 — a 46% kill rate vs
  the subsample's 11%. The subsample DRASTICALLY underestimated
  where the obstruction bites. Registered claim (fixed §5
  wording): the width-2 all-square determinant obstruction
  (M012/S1) bites at cohort scale on the registered lift family —
  39/84 certified exclusions, each an unconditional
  theorem-instance per combo; Tier 1 is a practical first-pass
  instrument for H013's census programme.
- Verdict distribution: 39 KILL / 37 INCONCLUSIVE-POSITIVE /
  8 INCONCLUSIVE-EMPTY / 0 INCONCLUSIVE-SINGULAR.
- Region decisions: 22 nets NONEMPTY with verified witnesses;
  6 nets EMPTY (ε = 6: rand04/rand18 via FM 1D-contraction,
  rand11/rand14/rand15/rand25 via row-sign) — the empty nets can
  never kill (the criterion's second conjunct live on 6/28 nets).
- **H-object secondary census: τ = 11/28** nets have det(W₂) < 0 —
  eleven unconditional M012 theorem-instances (their one-hidden
  H-objects are not width-2 all-square squares, period). The
  subsample's 3/3 was unrepresentative in the other direction.
- Known-answer anchors reproduce in production: rand02|x₁ KILL
  (the λ84-era discovered kill), rand11|x₂ INCONCLUSIVE-EMPTY at
  P = −16/27 (the sharp conjunct case), rand25 all-positive.
- One-sidedness law registered in the output: a KILL excludes
  factorization in-family; an INCLUSIVE excludes NOTHING. The
  45 inconclusive combos are NOT evidence of squares.

Honest reading (registered): the E landing makes Tier 1 a live
battery leg for H013 — but the dominant-inconclusive design
expectation was WRONG at cohort scale (the drafter's own central
problem statement is answered the other way), and the 11/28 H-kill
count means the boundary leg (N1/N2) has a smaller live population
than the subsample suggested. Every claim is M012-scoped
(width-2 all-square, K = 2 squares only; no K ≥ 3 statements) and
stays worker-grade pending §29 re-audit.

Status: PROVISIONAL until λ88 (the NEW second hand) lands and is
adjudicated per §28.

## DATED ERRATUM (2026-11-21, the λ88 second hand, CATCH-1 —
## orchestrator's own prose above): line "an INCLUSIVE excludes
## NOTHING" should read "an **INCONCLUSIVE** excludes NOTHING".
## The registered run-output.txt carries the correct wording
## (verbatim from the prereg's one-sidedness law); the typo was
## introduced in THIS README's results-layer paraphrase by the
## orchestrator. One word; no registered quantity affected.

## ADJUDICATION LAYER (orchestrator, 2026-11-21 — λ88 ACCEPT, D020)

The landing is FINAL (no longer PROVISIONAL). λ88's ACCEPT verified
first-hand at adjudication: its independent verifier re-run by the
orchestrator (715/715 PASS). Its independent engine is structurally
disjoint (ℚ[ε] lexicographic infinitesimal FM — strictness encoded
algebraically, eliminating u₂ first with a u₁-first cross-check) and
reproduced all 84 verdicts, κ = 39, ε = 6, τ = 11, the kill map, the
39/37/8/0 distribution, all 39 kills' certificates (J, det J = P,
two-point identities at the registered AND fresh points), all 6
emptinesses (FM certificates hand re-derived), the 16-pattern
piece-slope honesty sweep (every piece det ∈ {0, P} — no hidden
negative pieces, no singular-P combos), the full control set, and
the bar partition. Eight counterexample attack classes all died.
CATCH-1 (the INCLUSIVE/INCONCLUSIVE prose slip — the orchestrator's
own paraphrase, not the registered output) is dispositioned by the
dated erratum above. The rand11|x₂ remit clarification is noted: the
landing never claimed cohort-level uniqueness for the sharp case
(1 of 8 P<0-empty combos at cohort level). λ88's own four
development bugs (incl. an inverted FM orientation that the
prereg's K1 known-answer control caught — the discipline working
exactly as designed) are recorded in its report.
