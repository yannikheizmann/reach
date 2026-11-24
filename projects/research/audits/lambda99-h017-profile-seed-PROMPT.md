# λ99 (unit 115) — H017 SEED-TEST IMPLEMENTATION (worker prompt; fired by the orchestrator 2026-11-21 night)

You are a worker lane in a research programme (repo:
/Users/yannikheizmann/github/research — GOAL.md binding). Your task
is ONE bounded implementation + verification job: run the H017
coincidence-profile candidate's registered seed test, first-hand,
exactly as frozen in hypotheses/H017-coincidence-profile-canonical-type.md
("Cheapest falsifiable test"). Your results are PROVISIONAL
(§28 two-hands regime): the orchestrator will adjudicate on
landing. Work ONLY in audits/lambda99-h017-profile-seed/ (create
it). DO NOT modify any frozen artifact; DO NOT touch
experiments/exp-042-h008-pocket-tilt (a run is in flight); DO NOT
launch any heavy/serial compute — everything here is seconds-scale
on one CPU. All arithmetic exact (fractions.Fraction); NO floats in
any verdict path (floats only for display).

## WRITE-FIRST MANDATE (binding)

Before ANY analysis: create
audits/lambda99-h017-profile-seed/report.md with the full skeleton
(status per bar = PENDING, dated, the bars listed below), commit
it, THEN implement. Update the report incrementally and commit
after every stage. Push at the end (and at each commit).

## The task

Implement the coincidence profile P(N) for [2,2,2,1] nets and run
the frozen seed test:

### P(N) (per the H017 record "The proposed representation")

1. Level-1 census: P2a (rows k,i with u_k = κ·u_i EXACTLY — same
   zero line including bias: W1_k = κ·W1_i ∧ b1_k = κ·b1_i,
   κ ≠ 0), P2b (zero rows: W1_i = (0,0) ∧ b1_i = 0), with
   normalized line data (λ92 R1 normalization: first nonzero of
   (a,b) forced +1) and exact κ ratios.
2. Per FULL-DIM parent state s: the live masked forms, distinct
   forms grouped into proportionality classes by geometric zero
   line (normalized), and per class the CLASS-SUM PAIR
   (Σ_{c_d>0} w_d c_d, Σ_{c_d<0} w_d c_d) as exact rationals with
   the derived glue-vs-kink verdict (equal sums ⟺ A==B ⟺ the
   class line is a non-kink of f across that contact).
3. Derived flags: which hamming≥2 parent pairs share a boundary
   line; coincident-rescue (a class line already present as a
   wall / surviving hamming-1 contact); the sufficient-simple
   verdict (λ92 §2.5 l.195–205).
4. κ(N) := a hash of the profile under SCALE-INVARIANT
   normalizations (class representatives canonically normalized so
   the rescaling/permutation gauges of part (b) leave it fixed;
   document your normalization choice in the report — it is a
   declared convention, not a claim).

### The prediction rules (frozen λ92 characterization — quote-checked)

- Assert-skip sources (λ92 §2.2): P1 pairs (same-parent, ≥2-bit
  differing combos, all differing forms pairwise proportional =
  regime-B class) with EQUAL f-terms, and P2 pairs (P2a/P2b
  cross-parent hamming-2 sharing the level-1 line) with equal
  terms — where NOT transitively merged and with an in-box
  two-sided segment. Equal-terms criterion (§2.3): the class-sum
  equality (faces λ<0: w_0 = λ·w_1; λ>0: w_0 = −λ·w_1).
- P2b rescue: P2b-detected builder nets are CLEAN (λ92 [D]: 6/6
  grid-clean — the zero row's bit imposes no constraint; surviving
  hamming-1 pairs fire). The profile MUST predict rescue here.
- P2a builder nets (non-skip): MISROUTE (λ92 [D]: 6/6 misroute).
- Regime-B A≠B face: at-risk (missing-wall hazard); the derived
  flags (in-box two-sided segment, rescue walls) must separate
  misroute (n=968, n=3906, n=7843) from clean (n=1, n=2152, n=3019,
  and the other clean witnesses). If your flags cannot separate
  them, RECORD THE DISAGREEMENT HONESTLY — that is a legitimate
  seed outcome (a Weaken), NOT something to paper over.

### The joins (bars, pre-committed; any failure = recorded, exit 1 on the affected bar only — other bars still run)

- J1 (140 skip nets): recompute P(N) for every stored skip net;
  your derived face/kind classification (D1-λ<0 / D1-λ>0 /
  P2a-coincident / P2b / D2-D3-cross-parent) and the predicted
  missed-edge parent structure must agree 100% with the frozen
  per-record data in audits/scratch-l92/probe-l92-results.json
  (phaseB.records — each has params, missed edges with parent
  states, and the aggregate faces/kinds: D1-same-parent 70,
  D2/D3-cross-parent 84; faces D1-lam<0 65, P2a-coincident 84,
  D1-lam>0 5).
- J2 (the 16 grid-probe witnesses, phaseD.grid_probes): predicted
  misroute/clean/rescue verdicts agree 100% with the recorded
  build status + grid_fails.
- J3 (detector census + 500 clean controls): recompute the
  parameter-level detectors over the full 10,000-net LCG stream
  (the pinned fc1/universe stream — see below) in seconds; your
  aggregate counts must match phaseD exactly (rb2 candidate nets
  828; A==B 161, A≠B 683; faces λ<0 A≠B 561, λ<0 A==B 160, λ>0
  A≠B 254, λ>0 A==B 30; lvl1 nets 375 (P2a 203, P2b 172);
  wbuilder 679, p2a_builder 118). Then take 500 nets with EMPTY
  profiles (no coincidence configs): all 140 skip nets must have
  NONempty dangerous profiles (100%), none of the 500 controls
  may be in the skip set, and build+exact-grid-probe a sample of
  20 of the 500 controls (17×17 or the λ92 grid convention) to
  confirm clean builds + 0 grid fails.
- J4 (the f-equal twins — the decisive key-invariance witness):
  (i) n=2193 (D1-λ>0: W2 ((2,−1),(1,−2)), b2 (−2,−1), outw
  (1,−2); parent (1,0): forms (−4,4,−2)/(−2,2,−1), λ = 1/2,
  outw₀ = 1 = −λ·outw₁): construct its f-equal twin by the
  class-row rescaling gauge — replace level-2 unit d's (W2 row,
  b2) by (μ·row, μ·b2) and outw_d by outw_d/μ for a positive
  rational μ ≠ 1 (σ(μ z)/μ = σ(z), so f is UNCHANGED — verify f
  equality exactly on a grid). (ii) n=175 (D2a κ=1: W1 rows
  identical ((−1,−2) twice), b1 (2,2)): construct its f-equal twin
  by the permutation gauge (swap the two identical units' rows
  AND their downstream W2 columns AND outw entries — verify f
  equality). BAR: κ(N) == κ(N′) on BOTH twins while the
  arr_keys differ (compute arr_key via the frozen exp-039
  convention or, simpler and acceptable, the raw parameter
  serialization difference — document which). κ divergence on an
  f-equal pair = the KILL.

### Kill conditions (frozen by the H017 record)

Any ground-truth disagreement (J1/J2 misclassification where the
profile claims a definite verdict), or key divergence on the
f-equal pair (J4). Report them loudly; do not soften.

## Machinery + data pointers (READ THESE FIRST)

- The λ92 characterization (the prediction rules' source):
  audits/lambda92-gluing-stratum-characterization.md §2.2–2.3
  (l.98–155), §2.5 (l.195–205), §3 (witness parameters, l.245–262),
  §3.2 (l.229–243), §4.1 (the R1 normalization).
- The frozen ground truth: audits/scratch-l92/probe-l92-results.json
  (READ ONLY).
- **WARNING: DO NOT import audits/scratch-l92/probe_l92.py — it
  executes at module level and OVERWRITES the frozen JSON
  (line 614).** Instead, COPY the small parameter-level functions
  you need (class_sums l.77, prop_ratio l.64, norm_line l.86, the
  LCG stream/net construction l.116–165) into your script with a
  dated provenance note ("copied verbatim from probe_l92.py l.NN").
  For geometry needs (masked forms, certified box, subset cells),
  use the same imports probe_l92.py uses (tropics/e2b/e4 via the
  exp-018/027 stack — see its _load block l.42ff) — loading THOSE
  modules is safe.
- The net stream: the [2,2,2,1] universe via the pinned LCG (see
  probe_l92.py l.116–165: lcg(seed), v(), mknet(i); the 10k scan
  is nets i = 1..10000; the 140 skips = the func-null entries in
  the frozen exp-018 results — probe_l92.py l.159 shows how it
  read them; use the same frozen source file it names there,
  READ ONLY).
- H017 record: hypotheses/H017-coincidence-profile-canonical-type.md.

## Deliverables

1. audits/lambda99-h017-profile-seed/profile.py (the P(N)
   implementation + κ(N)), join_seed.py (the J1–J4 battery),
   run-output.txt (full stdout of the battery run).
2. report.md: dated, per-bar PASS/FAIL with exact numbers, the
   declared normalization convention for κ, any disagreements
   enumerated per net, honest verdict vs the H017 record's
   Support/Weaken/Refute clauses.
3. A dated results layer appended to
   hypotheses/H017-coincidence-profile-canonical-type.md ONLY IF
   all bars pass or the failures are cleanly characterized (state
   which; if anything is ambiguous, leave the record untouched
   and say so in your report — the orchestrator adjudicates).
4. STATE.md: append one dated bracketed entry summarizing your
   outcome. Do NOT edit anything else in STATE.md.
5. Commit (git add -A; conventional message prefixed
   "λ99 H017 seed:") and push at each stage.

Report at the end: a concise summary of every bar with numbers.
