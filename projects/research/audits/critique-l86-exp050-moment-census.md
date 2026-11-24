# λ86 — INDEPENDENT ADVERSARIAL SECOND-HAND REPORT: exp-050 / H014 moment-fingerprint census

**Auditor:** λ86 (unit one hundred-six), fired 2026-11-21 on the
exp-050 EARLY (E) landing. Fresh session, fresh code, adversarial
stance: falsification attempted first. Scratch code + logs:
`audits/scratch-l86/` (indep_engine.py, json_checks.py,
walls_and_orientation.py, l86-indep-results.json). No landing
artifact was edited; the deterministic replay and the RED/GREEN test
ran in isolated trees under the opencode temp dir.

## VERDICT TABLE

| Item | Verdict |
|---|---|
| Landing (BRANCH EARLY (E), M\*=0, b=28/28) | **ACCEPT** |
| Catches | **0** |
| Mandatory edits | none |
| Observations (non-catches) | 2 (OBS-1, OBS-2) |

## 1. Deterministic replay (duty 1) — CONFIRMED-1

Re-ran the full census (`nice -n 20`, battery-first built into
`--launch`) in an isolated copy tree
(`…/T/opencode/l86-replay/experiments/exp-050-h014-moment-fingerprint/`,
exp-028 reached via symlink). Runtime 17.2 s (registered: 17.4 s;
LIGHT confirmed). Result:

- `results-e050.json`: **byte-identical modulo the `*_meta` timing
  fields** — every exact quantity (28×45+28×45 moment strings, 378
  pair rows, S_f, encodings, byte counts, flags, adjudication)
  reproduces. Key-set identical; the 129 diffs are ALL timing
  fields (`seconds_*`, `b_approx_meta` unchanged at 1.0).
- `run-output.txt`: identical line-for-line except wall-clock
  decimals and the output-path line (log of the comparison in
  scratch). Battery 51/51 PASS again, same order.

## 2. Crash-repair audit (duty 2) — CONFIRMED-2 (diagnosis true, repair minimal, RED/GREEN passes)

- **Diagnosis first-hand:** `git show 24d7177:…run_exp050.py` has the
  pre-repair caller
  `S = greedy_S_f(name, rec["_moms_B"], {g: by_name[g]["_moms_B"] …})`.
  `greedy_S_f` evaluates `moments[name][ab]`; with the single net's
  α-keyed dict as `moments`, `moments["rand02"]` is exactly the
  registered `KeyError: 'rand02'`. The convention-mismatch account is
  the true cause — not a cover story. The crashed transcript ends
  immediately after the W-caveat line, i.e. precisely at the first
  byte_accountings call, after the pair scan — consistent.
- **Repair minimal:** the 24d7177→4381ff0 diff of run_exp050.py is
  exactly (i) the LAUNCHED queue flip, (ii) the 4-line caller
  alignment (`all_moms_B` whole-cohort dict), (iii) the new battery
  case. Nothing else.
- **No upstream change:** attempt-1 transcript vs registered run:
  all 28 per-net OK lines, all 84 stage lines, the pair-scan line and
  the W-caveat line are identical modulo timing decimals. No
  registered quantity computed before the crash stage changed.
- **RED/GREEN:** in a copy I reverted only the caller to the
  pre-repair form and ran `--selftest`: the NEW battery case fails
  with `KeyError: 'A'` (the synthetic netid — the same
  convention-mismatch failure mode as attempt 1's `'rand02'`)
  BEFORE any census path runs. The registered file is GREEN (51/51,
  twice reproduced). The new case WOULD have caught attempt-1's bug.

## 3. Independent quantity re-derivation (duty 3) — CONFIRMED-3 (the heart)

I wrote my own exact engine (`audits/scratch-l86/indep_engine.py`),
genuinely different from the executor's: **no Green's theorem, no
Sutherland–Hodgman, no import of run_exp050.py**. Polygon vertices by
my own brute-force constraint-intersection enumeration; the W-domain
polygons from the FULL constraint list (cell constraints + box
constraints) — clipping-free; monomial integrals by my own
triangle-FAN decomposition with affine pullback to the reference
triangle and the exact Beta-type integral
∫₀¹∫₀^{1−u} u^p v^q dv du = p!q!/(p+q+2)!; all Fractions. Cells/terms
from the frozen machinery, and **every cell of every sampled net
cross-checked by exact `net_eval` at the cell's vertex centroid**
against the affine term (verifying the ((t0,t1),tb) format
first-hand, 48 cells total).

Sample: rand02, rand01, rand04, rand25 (the transcript names) +
rand07, rand17 (my choosing). Result:

```
[rand02] M=81 cells=10 cellsW=9 bytes_region=808 (frozen col 808)  B mismatches: 0/45; W mismatches: 0/45
[rand01] M=2129/36 cells=6 cellsW=6 bytes_region=504 (frozen col 504)  0/45; 0/45
[rand04] M=488/21 cells=8 cellsW=8 bytes_region=600 (frozen col 600)  0/45; 0/45
[rand25] M=521/66 cells=6 cellsW=6 bytes_region=456 (frozen col 456)  0/45; 0/45
[rand07] M=1177/56 cells=9 cellsW=9 bytes_region=760 (frozen col 760)  0/45; 0/45
[rand17] M=142/3 cells=9 cellsW=7 bytes_region=856 (frozen col 856)  0/45; 0/45
```

That is **ALL 45 moments on BOTH domains for six nets** — including
42 α's of bidegree ≥ 2 per net (up to |α|=8), far beyond the "≥ 3
higher α's on one net" floor, so the integrator is validated at
orders the M\*=0 outcome never exercised. My coverage gates
(Σ cell areas = (2M)²; Σ clipped = 64) reproduce. My zeroth B moments
match the registered strings exactly and are pairwise distinct in the
sample. The registered `bytes_region` values reproduce the frozen
exp-018 column first-hand.

Cohort-wide, from the registered strings with exact Fractions
(`json_checks.py`): 28/28 distinct zeroth B values, 28/28 distinct
zeroth W values, **all 378 pairs separate at (0,0) on B and on W**;
every one of the 378 registered pair rows is internally consistent
(α_p=(0,0), m_p=0, the two quoted values match the registered moment
strings and differ). M\* = 0 stands.

## 4. The 378 erratum (duty 4) — CONFIRMED-4

- C(28,2) = 378; 276 = C(24,2) = 24·23/2 (checked).
- results-e050.json carries exactly 378 pair rows whose set equals
  {C(28,2) over the 28 registered nets} (checked exactly).
- No bar quantity depends on the count: M\* is a max over per-pair
  m_p; b is per-net. The "276" strings (log label, JSON key
  `pair_scan_276_B_PRIMARY`, `pair_scan_276x2`) are cosmetic
  misnomers over the 378-row scan — as the §14 layer pins.
- No retro-edit: the frozen prereg's §1 ("EVERY one of the 276 net
  pairs", line 39), §2.4 (line 106), §3 item 5 (line 144) and §8
  (line 323) STILL READ 276; `git diff 845aab5 4381ff0` on the
  prereg is **append-only** (the §14 dated layer, +23 lines at the
  tail, zero deletions). The H014 record carries its own dated
  erratum (lines 109–114) with the frozen probe spec text untouched.
  selftest-output.txt is unchanged since registration (still the
  50/50 registration transcript — the README's "verbatim
  registration" claim holds; the launch battery's 51/51 lives in
  run-output.txt).

## 5. Adversarial review of bars/gates/branch (duty 5) — CONFIRMED-5

- `adjudicate()` vs frozen §5 + §13 item 3: read line-by-line.
  E fires at `mstar <= 1 and b >= F(19,28)` — boundaries INCLUSIVE as
  frozen; STORAGE-KILL at `b <= 9/28` inclusive; storage-MIXED
  strictly between. The ratified gap-fill (2 ≤ M\* ≤ 3 ∧ b ≥ 19/28 →
  MID, storage LIVE) is implemented (a8/a9/a10/a11 battery cases pin
  b = 19/28, 9/28, 10/28 exactly). Registered outcome M\*=0, b=1
  hits the fully-specified frozen E cell — the gap-fill is not even
  load-bearing here.
- Forced-MIXED ordering: gate breach → escapes ≥ 5 → M\*=∞ → E/M
  branches, matching the frozen §5 and the launch-review text.
- λ82 denominator law: b = wins/(28 − escapes); denom = 0 ⇒
  escapes = 28 ≥ 5 fires MIXED first, so the `b = None` path in the
  E-branch guard is unreachable — no denominator games possible.
- D2 split is honest: both accountings reported per net, and the
  registered W-caveat output (whether W alone separates) is present
  and TRUE here (M\*_W = 0, 378 W-rows — rechecked from strings).
- D5/FING convention: byte counts re-derived as UTF-8 lengths of the
  pinned `FING:<netid>|0,0|<value>` strings — all 28 encodings
  exactly reconstruct from the registered moment strings; all 28
  netids fixed-width 6 chars (byte comparability holds; no hidden
  slack); delimiters identical across nets. The results layer's
  honest-reading caveats (pinned-format convention-dependence; single
  frozen cohort; "higher-order discriminating power untested") are
  present in the README and SUFFICIENT — the W-values-coincide caveat
  is additionally discharged empirically (28 distinct W values).
- Kink-escape flags: 0/28 registered; my own corner-straddle tests
  on rand02/rand07/rand17 reproduce kink_escape=False and
  n_walls_clip_W = 6/7/6 exactly (D2/D3 conventions verified
  independently).
- D4: min cohort M = 217/30 > 4 — B ⊇ W holds cohort-wide.

## 6. Prereg §10 second-hand items (duty 6) — all performed

1. **Moment arithmetic:** re-derived by a genuinely different exact
   route (fan + Beta integrals); all 540 comparisons agree. The
   orientation-counterexample attempt: a CW-ordered square has
   shoelace area −1 — the naive Green convention on it returns the
   NEGATIVE area; the executor's engine REFUSES CW rings (L2
   battery case verified in both transcripts and replay), mine
   asserts det > 0 per fan triangle. Both conventions are guarded;
   no counterexample within the convex-cell scope of this census
   exists (cells from the machinery are provably convex;
   my enumeration + fan handles collinear vertices).
2. **Order determinism:** the canonical order is total (graded |α|,
   then α₁ descending — a total key; 45 distinct α's verified). On
   this cohort the item is TRIVIALIZED, honestly: α_p = (0,0) for
   every pair and |S_f| = 1 for every net, so no order-dependence can
   arise — I flag that this item was discharged trivially by the
   outcome rather than by a discriminating test, and note the
   battery's synthetic cases DO exercise nontrivial greedy/scan
   orderings.
3. **Byte normalization:** raw accounting recomputed — bytes_mom_B
   27–41 vs bytes_region 304–904, 28/28 raw wins as well, so the
   branch would NOT flip under raw bytes (the W-primary choice is
   not outcome-bearing on this cohort). Encoding hidden-slack
   scrutinized (fixed width, pinned format) — none found.
4. **Control table:** all 17 registered hand values re-derived by
   hand from M_c = I_a J_b + J_a I_b (I_k = 1/(k+2), J odd = 0 /
   even = 2/(k+1)) — e.g. M_c(0,0) = (1/2)(2)+(2)(1/2) = 2 ✓,
   (4,0) = (1/6)(2)+(2/5)(1/2) = 8/15 ✓, (4,2) = 1/9+1/10 =
   19/90 ✓, (4,4) = 2/15 ✓, (1,1) = 0 ✓ — zero disagreement with
   the CORRECTED §13-item-1 table (machine-checked too).
5. **Re-run ≥ 3 nets end-to-end:** 6 nets, all 90 moments each,
   plus gates, flags, bytes_region — done (CONFIRMED-3).
6. **Branch adjudication vs frozen bars:** done (CONFIRMED-5);
   no post-hoc refinement anywhere; MIXED not invoked.

## 7. Counterexample search (duty 7) — none found

- Two nets with equal ∫_B f refuting M\*=0: **does not exist** —
  378/378 pairs differ at (0,0), rechecked exactly from the
  registered strings, and 6/28 values independently re-integrated by
  my engine.
- Byte-accounting asymmetry: none — every net wins under BOTH
  accountings; ratios 10.9×–36.2× (recomputed).
- Greedy sub-optimality inflating S_f: structurally impossible here
  (|S_f| = 1, the absolute minimum for a distinguishing set, since
  any such set must be nonempty). Per the remit's honesty clause:
  the greedy-optimality §10 item is TRIVIALIZED by M\*=0 — I state
  this rather than performing it vacuously; the synthetic battery
  cases are the only nontrivial coverage the greedy path has, and
  they exist and pass.
- W-coincidence for a B-separated pair (the registered caveat):
  empirically absent (28 distinct W zeroth values).
- Adjudication misread: E requires M\* ≤ 1 ∧ b ≥ 19/28; both legs
  hold at their strongest reading (0 and 1).

## Observations (explicitly NOT catches)

- **OBS-1:** `adjudicate()` computes `denom = 28 − escapes` with the
  literal 28 rather than `len(good)`; with any VOID/INFEASIBLE net
  the reported b would use a denominator including the bad net. This
  cannot diverge from the prereg's literal §5 definition (which also
  reads 28 − #kink-escapes), and any bad net forces MIXED before b
  adjudicates anything — unreachable divergence, zero effect on this
  landing (0 bad nets). Recorded for the pattern's attention.
- **OBS-2:** `selftest-output.txt` remains the registration-era
  50/50 transcript while the post-repair battery is 51/51 (its
  launch transcript lives in run-output.txt). Consistent with the
  README's layering (registration transcript "verbatim") and the
  no-retro-edit discipline — but a future reader hunting the 51st
  case should be sent to run-output.txt.

## Strengthenings

None mandatory. Suggested (non-blocking, for the record): when a
future exp-050-family run has bad nets, consider recording b both
per the literal §5 denominator and per the good-net denominator in
the MIXED tables, so OBS-1 never becomes a reading ambiguity.

## Summary for the orchestrator

I attacked the exp-050 EARLY (E) landing from every angle in my
remit and failed to break it. The census replays deterministically
(all exact quantities byte-identical modulo wall-clock meta, 17.2 s
vs 17.4 s); the attempt-1 crash diagnosis is first-hand TRUE (the
registration-commit caller really does raise exactly KeyError
'rand02'), the repair is minimal and provably upstream-neutral, and
the RED/GREEN test shows the new battery case catches the reverted
bug; my own from-scratch exact engine — different in method (vertex
enumeration + triangle-fan Beta integrals, no Green, no
Sutherland–Hodgman, per-cell net_eval centroid cross-checks) —
reproduces all 45+45 moments for six nets including all higher
orders the outcome never needed, plus coverage gates, flags, and
the frozen bytes_region column; the 378 erratum is accurate,
append-only, and outcome-neutral; the adjudication code matches the
frozen bars with inclusive boundaries and an unreachable
denominator-zero path; all live §10 second-hand items are performed
(with the greedy/order items honestly flagged as trivialized by
M\*=0), and the counterexample search came up empty. Verdict:
**ACCEPT — 0 catches; the registered outcome BRANCH EARLY (E),
M\*=0, b=28/28, storage LIVE stands at the strongest reading, with
its convention caveats honestly registered.**
