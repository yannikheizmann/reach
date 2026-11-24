# D20 — exp-020 records-discipline audit (independent critic)

Repo: `/Users/yannikheizmann/github/research`; experiment
`experiments/exp-020-d3-wall-inventory`. Method: load
`results/results.json` and recount from raw fields (len of row dicts,
tally sums, report fields); independently recompute the Part C
change-pair/coincidence structure from the committed `key_sigs` +
`meta.grid` using the `keyC` definition read out of `run_exp020.py`;
diff `git show 27ce43e:...README.md` against the current README;
read STATE.md finding 24 and logs/cycles.md session 13.

## Verdict

**FLAW — minor and localized.** Every mandated headline number,
the correction-log discipline, the commit ordering, STATE.md
finding 24, and cycles session 13 all verify against the committed
artifacts. The single genuine mismatch is a descriptive
sub-breakdown in analysis.md §3 (one change-pair misbooked between
two category bullets, +1/−1), plus a trivial arithmetic slip in
§8's cost sentence. No registered prediction, verdict, tally,
key count, or coincidence count is affected.

## 1. Cross-check analysis.md vs results.json — verified

All numbers recomputed directly from the committed JSON (159,801
bytes ≈ "160 KB" as claimed; committed in e14f483, working tree
clean):

| Claim (analysis.md) | Recount from results.json | |
|---|---|---|
| 15 registered predictions, all PASS | 15 rows in the §2 table; tally holds 14 `P-*` entries (P-C2 is report-verdict by construction) all `fail: 0`, plus P-C2 report `const_violations: 0`, `unclassified` absent → 0 | ✓ |
| 6,071 checks, 0 fails | sum of all tally `pass` = 6071; sum of all `fail` = 0; `fails: []`; run-output.txt `checks: pass=6071 fail=0` | ✓ |
| 952 nets (408 A + 408 B + 136 C) | len(rows): 408/408/136 = 952 | ✓ |
| change-pairs 266/257/91 | P-A5_report `n_change_pairs: 266`; P-B4_report `257`; P-C2_report `91` (by_type sums also 266/257/91) | ✓ |
| coincidences 0/0/10 | `n_coincidences: 0 / 0 / 10` | ✓ |
| keys 18/17/27 | len(key_sigs) = 18/17/27; reports `n_keys: 18/17/27` | ✓ |
| costs 157.1 s (A+B) + 85.3 s (C), 260.6 s wall | meta.cost `parts_A_B_seconds: 157.1`, `part_C_seconds: 85.3`, `wall_seconds: 260.6` | ✓ |

Additional verified claims: P-A0..P-C4 per-prediction check counts
match the §2 table exactly (408/408/816/408/408/409/816/408/816/1/3/
36/680/28; P-C2 = report); C-map 408, C-mirror-thm 9/9, C-bite 9/9
(= 5 NEG_DS + 4 adjacency checks, matching both "C-bite 9/9" in
analysis §3 and "C-bite 5/5" in STATE finding 24 — different
subsets, both true); 18 frozen probe rows ("pc_pred reproduces
frozen probe rows: 18 OK" — recorded as failure-only, hence absent
from the 6,071, consistent with the §2 note); calibration output
C1 408/408, C2/C3 18/18 keys, C4 136/136, C5 confirmed; probe arc
files preserved (run-1 traceback, run-2 FAIL, run-5 306/306).

The 10 Part C coincidences were independently recomputed from
`key_sigs` + `keyC` (247 adjacency pairs → 91 changes, 10
coincidences, 0 unclassified; by_type reproduced exactly): they are
7 × (2,ν)~(3,ν) at ν ∈ {−2,−1,−1/2,0,1,3/2,2}, plus
(4,1/2)~(5,1/2), (4,1)~(5,1), (5,3/2)~(7,3/2) — exactly the 10
enumerated in analysis.md §3 and STATE finding 24. (Note: the
JSON's `coincidence_examples` stores only the first 8
(`coincC[:8]` in run_exp020.py); the analysis's full enumeration is
nevertheless correct per my independent recount.)

### Mismatch found (minor, prose-level)

analysis.md §3, the five-bullet locus breakdown:

> "- ν=0 reader-sign: 30 (pure) + 5 (with corner walls)"

results.json `partC.P-C2_report.by_type` gives ν=0 pairs with
corner-wall flags = 1 + 3 = **4** (`"nu=0 reader-sign+corner-wall
delta=4nu+2|w|": 1` and `"nu=0 reader-sign+corner-wall-double
delta=4nu+2|w|+corner-wall-single delta=2nu+2|w|": 3`), not 5. And:

> "- corner-wall-double δ=4ν+2|w|: 1 (pure) + 7 (combined)"

by_type gives double-wall pairs beyond the pure one = 1+1+3+2+1 =
**8**, not 7. The two errors are the same single pair booked
twice-wrong: the pure double+single change **(3,1/2)→(4,1/2)**
(a δ-direction pair at ν=1/2 carrying exactly the two corner-wall
flags, `by_type "corner-wall-double...+corner-wall-single...": 1`)
was tallied under "ν=0 with corner walls" instead of "double
combined". The pair sits at ν=1/2 — it has no ν=0 flag under any
reading. Both bullet lists still sum to 107 flag-memberships and
the 91-pair total is unaffected; the other three bullets (ν=1:
28+6, edge: 16+1, single: 4+9) match the JSON exactly. Impact:
none on any prediction, verdict, or headline number — it is a
descriptive miscount in the §3 prose.

Secondary cosmetic slip, analysis.md §8:

> "Costs: 157.1 s (A+B) + 85.3 s (C) = 260.6 s."

157.1 + 85.3 = 242.4 ≠ 260.6; the three numbers individually match
`meta.cost` (260.6 is total wall including ~18 s of non-sweep
overhead), and the header (line 5–7) words it correctly
("260.6 s wall (Parts A+B 157.1 s, Part C 85.3 s)"), but the §8
"=" is arithmetically false as written.

## 2. README §0 correction log and git history — verified

- §0 contains all six entries in order: E-020-pre-1, E-020-pre-2,
  E-020-1, E-020-2, E-020-3, E-020-4, each dated/phased
  (pre-freeze / probe-caught / pre-run), matching
  `meta.correction_log` in results.json exactly.
- `git log --follow` on the README shows exactly two commits:
  27ce43e (registration FROZEN, 19:02) and 371f8ab (19:19); the
  run results were committed in e14f483 (19:26) — run script
  committed at 371f8ab BEFORE execution, as claimed.
- `diff <(git show 27ce43e:...README.md) README.md` is **pure
  additions** (two hunks: §0 lines 87–120, and the §4.3-area
  E-020-3 annotation, lines 461–477). E-020-pre-1/pre-2/1/2 text
  is byte-identical; nothing was rewritten.
- One nuance vs the audit brief: **E-020-3 was not present in
  27ce43e** — both E-020-3 and E-020-4 first appear in 371f8ab
  (the 27ce43e commit message lists only pre-1/pre-2/1/2). The
  append-only discipline still holds, and in the strongest form:
  E-020-3's original transposed direction word ("δ=−2|w| bites
  only from the LEFT") is preserved verbatim in the current README,
  with E-020-4 appended alongside correcting it ("no predicted
  VALUE changes — only the direction word") rather than E-020-3
  being silently edited. The brief's premise that E-020-3 predated
  371f8ab is incorrect, but the discipline conclusion it was
  testing is confirmed.

## 3. STATE.md finding 24 and logs/cycles.md session 13 — verified

- Finding 24: "15 registered predictions, 6,071 checks / 0 fails /
  952 nets / 260.6 s" ✓; Part A "266 change-pairs, 0 between-key
  coincidences" ✓; Part B "17 nonempty keys, 257 changes,
  0 coincidences" ✓; Part C "27 regime keys, 91 change-pairs all
  classified, exactly the 10 predicted between-key coincidences"
  ✓ (enumeration matches my recount); "M formula ... 952/952" ✓;
  "P-C4 28/28 ... all 7 internal δ-rows" ✓ (28 = 7×4 checks);
  "w↦−w conjugacy ... 9 witness points" ✓; calibration "18/18
  keys", "w-mirror 136/136" ✓ per calibration-output.txt.
- Session 13: "ALL_PASS — 6,071 checks, 0 fails, 952 nets
  (408+408+136), 260.6 s. All 15 predictions PASS" ✓; "(266
  changes, 0 coincidences)" ✓; "(17 nonempty keys; 257 changes,
  0 coincidences)" ✓; "27 regime keys, 91 changes all classified,
  exactly the 10 predicted" ✓; "18 (class, ν-piece) keys" ✓;
  "M formula 952/952" ✓; probe arc and calibration numbers ✓.
  Neither record uses the flawed §3 sub-breakdown, so neither
  inherits the miscount.

## Summary

Verified: 15/15 predictions PASS, 6,071/0, 952 (408+408+136),
266/257/91, 0/0/10, 18/17/27, 157.1 + 85.3 / 260.6 wall, all
per-prediction check counts, the 10-coincidence enumeration
(independently recomputed), C-bite 9/9 and 5/5, 18 probe rows,
calibration outputs, README §0 six-entry append-only log,
pure-addition diff 27ce43e→current, E-020-4 in the later commit
371f8ab with E-020-3's original wording preserved, STATE finding
24, cycles session 13.

Flaws (both confined to analysis.md prose; zero impact on
predictions, verdicts, or headline numbers):
1. §3 breakdown: "ν=0 reader-sign: 30 (pure) + 5 (with corner
   walls)" should be **+4**; "corner-wall-double δ=4ν+2|w|: 1
   (pure) + 7 (combined)" should be **+8** — the pure
   double+single pair (3,1/2)→(4,1/2) is misbooked into the ν=0
   bullet (it sits at ν=1/2).
2. §8: "157.1 s (A+B) + 85.3 s (C) = 260.6 s" — the "=" is false
   (parts sum to 242.4; 260.6 is total wall).

Suggested remedy (for the main agent, not executed here): a
one-line E-020-5-style annotation or analysis erratum noting the
§3 sub-tally misbooking, per the repo's append-only convention.
