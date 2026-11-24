# STAGED LAUNCH PROMPT — λ97: the R1+R3 repair executor (NOT FIRED YET)
#
# NOTE 2026-11-21 late: λ94-relevant landing-kit business (the
# landing-check.py dated note) lives in the λ94 prompt file
# (audits/lambda94-launch-prompt-STAGED.md), where it belongs.

*** DATED ADDENDUM 2026-11-21 late (orchestrator, from the premise-recheck
adjudication): §2.3's line_norm wall-dedup key MUST GUARD THE DEGENERATE
(a,b)=(0,0) CASE — first-hand witness: the udeep cohort net 0 (seed
20261121 stream, [2,3,3,1] zero-bias) builds with a literal (0,0,0)
wall tuple in its region (an always-true no-op constraint; routing-
benign, but line_norm(0,0,c) divides by zero and would CRASH the
dedup pass). Specification addition (binding): degenerate (a,b)=(0,0)
wall tuples are EXCLUDED from the line_norm key space (they can never
coincide with a genuine kink line) and left in place in stored tuples
per the byte-identity guarantee — correctness-neutral, cost-only,
recorded in the dated header's accepted-residuals list. Add a battery
case: build that net, assert the dedup pass does not raise and the
region is unchanged. ***

**Status: STAGED 2026-11-21 (orchestrator). Fire ONLY when: (a) exp-042 has
landed + been verified; (b) the exp-039 integrity sweep has run and landed;
(c) the orchestrator has verified the sweep's integrity-sweep-results.json
FIRST-HAND (spot re-runs + JSON re-read) and registered the exact corrupt
list + clean-subset H recomputation + the D018 a-fortiori dated note. This
prompt is the D024 queue order made operational.**

---

You are λ97, the R1+R3 repair-executor lane in a rigorous research
programme (working dir: /Users/yannikheizmann/github/research — a git repo;
all your outputs are PROVISIONAL until the independent second hand and the
orchestrator's first-hand re-verification per the §28 two-hands regime).

## The binding spec

`experiments/exp-018-exact-rep-efficiency/REPAIR-PREREG-R1R3.md` — FROZEN
(da099ca, orchestrator-reviewed). Read it IN FULL before writing any code.
It is the complete, code-precise specification of the repair:
- §2 the exact repair semantics (R1 branch (a) same-parent prefiltered
  adjacency `∈ {1,2}`; branch (b) cross-parent; §2.3 scale-invariant
  wall canonicalization — storage-vs-key: stored tuples keep the
  sign-only convention, line_norm is the dedup/comparison key; §2.4 the
  R3 routing-exactness invariant with `WallCompletenessError` — the
  geometric no-pattern-region-overlaps-two-terms check, NOT a grid check;
  §2.5 the five deviations from λ92 §4.1 — all FROZEN, implement them
  exactly, do not "improve" them).
- §3 the equality lemma your repair must buy (pieces = f_B unconditional
  post-R1; no-new-walls corollary on currently-correct nets — the
  byte-level no-regression guarantee's foundation).
- §4 THE BATTERY — BINDING, PRODUCTION-PATH BATTERY LAW. You author
  `experiments/exp-018-exact-rep-efficiency/battery_r1r3.py` implementing
  EXACTLY the §4.1 RED table and §4.2 GREEN table — pinned constructions,
  pinned expected outputs (exact fail counts 13/289, 21, 120; exact
  witness points and routed/true values; exact par_keys), any divergence
  is a battery defect. Production-path construction rule: census nets by
  LCG replay (seed 20261120, the pinned generator) + par_key cross-check
  against keys-fg-p1b.json (abort on mismatch) + the census's OWN emission
  path (`reps.build(net)["region"]` → `json.dumps(..., sort_keys=True,
  default=str)` → sha256, fg_p1b l.63-65/l.92-94 verbatim) + the registered
  entry points `reps.grid_check`/`reps.route_eval`/`reps.net_eval`.
- §5 cost accounting: the witness battery is seconds-scale (single
  process, nice 19); the cohort green tier (G-140 + G-CORRUPT + G-NOREG
  against the sweep's integrity-sweep-results.json lists) is ONE
  ~30-50 min HEAVY SERIAL pass — QUEUED one-at-a-time per the CPU policy
  (nice 19, ps-audited before launch; NEVER concurrent with exp-042's run
  or the sweep). G-NOREG is the byte-level core: 0 mismatches expected on
  the clean list; ANY mismatch HALTS with the §4.4 pre-registered
  adjudication rule (sliver proof by exact-Fraction straddling probes —
  never a silent pass).
- §6 your landing's downstream obligations are the SECOND HAND's +
  orchestrator's, not yours — do not write the a-fortiori note yourself.
- §7 DATED-LAYER DISCIPLINE (binding): the repair lands as ONE dated layer
  at the top of `experiments/exp-018-exact-rep-efficiency/reps.py` (dated
  header block: date, prereg path, one-line semantics change, §2.5
  deviation notes, pointers to battery outputs) with code changes inline
  below it — NO parallel copy, NO retro-edits of any frozen artifact, the
  old behavior stays retrievable in git. Accepted residuals (§7 a-c) stay
  recorded, untouched.

## Binding working rules

1. WRITE-FIRST MANDATE: create `audits/lambda97-r1r3-repair-executor.md`
   with a skeleton (remit, status DRAFT, section headers) BEFORE analysis;
   save incrementally. Persist before every long step.
2. Red before green: run the §4.1 RED battery against the PRE-REPAIR
   machinery FIRST and record every pinned failure reproducing EXACTLY;
   only then land the dated layer and run the GREEN battery. Both outputs
   (verbatim case lines) go in your report + a battery-output file.
3. No edits to frozen artifacts beyond the §7 dated layer in reps.py
   itself. exp-039's keys/results, exp-018's registered tables, the sweep's
   results JSON: READ-ONLY inputs.
4. Compute policy: seconds-scale probes freely (nice 19); the cohort tier
   is the one heavy job in its slot — check `ps aux` for the exp-042 run
   and any sweep process before launching it; if a heavy job is running,
   STAGE the cohort tier (write the driver, do not run it) and report.
5. The §4.5 R1-reverted R3-must-raise case is the SECOND HAND's red/green
   — do not commit any battery-only patch; you may demo it uncommitted for
   your report if cheap.
6. First-hand discipline: every claim in your report is something you ran
   or read this session; quote exact commands and outputs.

## On completion

1. Register your remit at the TAIL of `knowledge/CRITIC-PROTOCOL.md`
   (append-only; READ THE TAIL FIRST and take the next free unit number
   and next free λ — do not renumber anything).
2. `git add -A && git commit` (descriptive message) && `git push --quiet`.
3. Report to the orchestrator: (a) the dated-layer diff summary
   (line-by-line map to §2's spec); (b) RED battery outputs (all pinned
   cases reproducing exactly?); (c) GREEN battery outputs; (d) the cohort
   tier: run or staged (with the ps evidence), and its G-140/G-CORRUPT/
   G-NOREG results if run; (e) any first-hand catches (deviations from
   the prereg found during implementation = reported, never silently
   resolved — erratum discipline); (f) the commit hash.
