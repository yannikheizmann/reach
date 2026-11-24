# D17 — record discipline audit (exp-017-tropical-sizes-probe)

Auditor: independent critic subagent, 2026-11-18. Scope: the four D17 items only.
Method: direct line-level inspection of `experiments/exp-017-tropical-sizes-probe/`
(README.md, analysis.md, probe_smoke.py, run_exp017.py, probe-output-run1.txt,
probe-output.txt, run-output.txt, results/results.json); counts via grep; two
independent recomputations (certified-box M) with the current `tropics.py`. No git
operations; nothing in the experiment directory was modified.

---

## Item 1 — FAIL lines in `probe-output-run1.txt`: VERIFIED

**Count reported: exactly 18 failed checks.** The 18 failed check lines (format
`  FAIL  {msg}`, emitted by `check()` at probe_smoke.py L64–69) are at file lines
11, 89, 193, 297, 362, 388, 414, 453, 531, 635, 700, 726, 752, 791, 869, 973,
1038, 1064. A raw `grep -c FAIL` returns **37** — the 18 failed checks **plus**
the VERDICT line (L1112, `VERDICT: 18 FAIL(S) -- §0 correction log entries
required, tables re-frozen before the run`) **plus** an 18-line recap block
(`  FAIL: {msg}`, L1113–1130). The recap is the script's own end-of-run summary
(probe_smoke.py L269–273 prints the VERDICT then one `  FAIL: ` line per failed
check) and repeats the 18 failed checks verbatim, in the same order. The "18" is
the failed-check count, attested three ways inside the file (18 body `  FAIL  `
checks; `18 FAIL(S)` on L1112; 18 recap lines).

**Form check — all 18 pass.** Tuple layout is `(P_B, Q_B, refinement_B, f_B,
FD_total, P_R²)` (probe_smoke.py L78–80, run_exp017.py L138–140). Every failed
check is a `global` tuple mismatch `got == expected` with expected last entry 4
and got last entry 3:

- 1× CI, run1 L11: `FAIL  CI global (3, 3, 4, 2, 13, 3) == (4, 3, 4, 2, 13, 4)` —
  the required exception: **both P_B (entry 0: got 3 vs exp 4) and P_R² (entry 5:
  got 3 vs exp 4) wrong**. Its recap copy, L1113, is verbatim
  `  FAIL: CI global (3, 3, 4, 2, 13, 3) == (4, 3, 4, 2, 13, 4)` — exactly the
  form quoted in the task.
- 4× `(2, 1, 2, 2, 9, 3) == (2, 1, 2, 2, 9, 4)`: CIII rep (1,−3,1) at L89;
  walls (−1,−2,1) L193, (1,−2,1) L531, (2,−4,1) L869.
- 6× `(2, 3, 3, 2, 4, 3) == (2, 3, 3, 2, 4, 4)` (CIIa ν=1): walls (−1,2,1) L297,
  (−1,3,1) L362, (1,2,1) L635, (1,3,1) L700, (2,4,1) L973, (2,5,1) L1038.
- 7× `(1, 2, 2, 2, 3, 3) == (1, 2, 2, 2, 3, 4)` (CIIb ν=1): walls (−1,4,1) L388,
  (−1,5,1) L414, (−1,7,1) L453, (1,4,1) L726, (1,5,1) L752, (1,7,1) L791,
  (2,7,1) L1064.

1+4+6+7 = 18; no FAIL line of any other form exists (the recap lines duplicate
these and nothing else). All 18 are at ν=1 — exactly the "all and only the ν=1
stratum" claim of E-017-f (README L79–84, whose point list matches these 18 body
locations exactly).

## Item 2 — README §8 quotes vs the preserved outputs: VERIFIED (two presentational notes, one adjacent count discrepancy)

- L344 `total checks elapsed: 5.44 s` == run1 L1111 verbatim. ✓
- L345–346 run-1 VERDICT: hard-wrapped mid-word in the README code block
  (`…tables re-fr` / `eezed before the run`); concatenated it equals run1 L1112
  exactly. Content verbatim; the wrap is the only deviation. ✓
- L347 `FAIL: CI global (3, 3, 4, 2, 13, 3) == (4, 3, 4, 2, 13, 4)` == run1
  L1113 verbatim; L348 `FAIL: CIII global (2, 1, 2, 2, 9, 3) == (2, 1, 2, 2, 9, 4)`
  == run1 L1114 verbatim. ✓
- L349–351: bracketed multiplicity annotations, explicitly flagged editorial at
  L354–355. The FAIL text is verbatim and every bracket is **correct**: ×3
  (recap L1115/1121/1127; body (±1,−2,1), (2,−4,1)); ×6 (recap
  L1116/1117/1122/1123/1128/1129; body (±1,2,1), (±1,3,1), (2,4,1), (2,5,1)); ×7
  (recap L1118/1119/1120/1124/1125/1126/1130; body (±1,4,1), (±1,5,1), (±1,7,1),
  (2,7,1)). 1+1+3+6+7 = 18. ✓
- **"853 checks" claims.** Run 1: 835 lines starting `  PASS` + 18 check lines
  starting `  FAIL  ` = **853** checks (README L339); the per-type tally
  reconciles exactly (82 parents-set + 170 per-parent + 82 LAW + 82 global + 82
  FD-set + 82 f==σ + 82 f_B-vs-exp-014 + 3 gap-0 + 170 P-F = 835 family checks;
  6×3 = 18 six checks). Run 2 (`probe-output.txt`): **853** `  PASS` lines, 0
  FAIL anywhere (README L365). Both runs contain the identical 83 probe blocks
  (8 class reps + 74 walls + [six]). ✓
- Run-2 verdict block (README L369–370) == `probe-output.txt` tail verbatim:
  `total checks elapsed: 5.72 s`; `VERDICT: ALL_PASS -- corrected tables
  confirmed; freeze and proceed to the registered run`. ✓
- "Notable confirmed values" (README L373–375) all appear in run 2 as PASSes:
  L11 CI ν=1 (3,3,4,2,13,3); L89 CIII ν=1 (2,1,2,2,9,3); L297/362/635/700/973/
  1038 CIIa ν=1 (2,3,3,2,4,3); L388/414/453/726/752/791/1064 CIIb ν=1
  (1,2,2,2,3,3). ✓ "All vertex counts in {1, 2}" (L380–381): 0 occurrences of
  `verts 4` in either output. ✓
- **Adjacent discrepancy (in §8 prose, found during the above counts):**
  README L357 claims "§4.1 ALL confirmed at all **75** family probe nets" — the
  preserved output has **82** family probe nets (8 `[class]` rep blocks + 74
  `[wall]` blocks; 83 including `[six]`). Corroborating counts: 82 `FD set ==`
  lines, 88 `f_B == exp-014` lines (82 family + 6 six), 88 LAW lines. The same
  wrong "75" appears in analysis.md L110 ("f_B vs exp-014 analyze() (75 probe
  nets)").

## Item 3 — frozen tables in `run_exp017.py` vs README §4.1/§4.2/§4.3 + E-017-c/d/f: VERIFIED

- **TABLE_PER** (run_exp017.py L76–88) == README §4.1 (L182–191) entry for entry:
  CI (0,0)/(1,0)/(0,1)/(1,1) = (1,1,1,1,8,3)/(1,1,1,1,2,1)/(1,1,1,1,1,0)/(2,2,2,1,2,0);
  CIo (0,1)=(1,1,1,1,4,2) (the ν=0 bloom), (1,1)=(1,1,1,1,1,0); CIm all four
  parents as registered; CIIa (1,0)=(1,1,1,1,2,1), (1,1)=(2,2,2,1,2,0); CIIb
  (1,1)=(1,1,1,1,1,0); CIII/CIIIo/CIIIp (0,0)=(1,1,1,1,8,3) with (0,1)
  =(1,1,1,1,1,0)/(1,1,1,1,4,2)/(1,1,1,1,1,0). ✓ (probe_smoke.py L102–114 is
  character-identical.)
- **TABLE_GLOB** (run_exp017.py L92–101) == README §4.2 base rows (L205–212):
  CI (4,3,4,2,13,4); CIo (4,2,4,2,15,4); CIm (4,4,4,2,12,4); CIIa (3,3,3,2,4,4);
  CIIb (2,2,2,2,3,4); CIII (2,1,2,2,9,4); CIIIo (2,1,2,2,12,4); CIIIp
  (2,2,2,2,9,4). ✓ Q_B column (3,2,4,3,{1,2},1,1,2) matches E-017-c (README L39–43);
  refinement column (4,4,4,3,2,2,2,2) matches E-017-d L52; f_B=2 and FD totals
  (13,15,12,4,3,9,12,9) match.
- **expect_global** (run_exp017.py L114–129) implements the §4.2 split
  annotations exactly: CI & ν=1 → t[0]=3 (E-017-f(i), README L75 "P_B(CI, ν=1)
  = 3", L85 "§4.2 CI row P_B 4→3 at ν=1"); CIIa & ν=1 → t[0]=2 (E-017-d L47
  "CIIa ν=1: P_B 3→2"); CIIb & ν=1 → t[0]=1 (E-017-d L48 "CIIb ν=1: P_B 2→1");
  CIIb & ν=0 → t[1]=1 (E-017-c L42 "Q_B(CIIb) 1 → {1 iff ν=0, 2 iff ν≠0}");
  ν=1 & class ∈ {CI,CIIa,CIIb,CIII} → t[5]=3 (E-017-f(ii), L78–79/L86 "P_R² …
  = 3 at ν=1", "P_R² column 4→3 at ν=1 for CI/CIIa/CIIb/CIII"). Nothing else
  is ν=1-dependent, matching E-017-f L89–90 ("Q_B, refinement_B, f_B, FD_total
  and ALL of §4.1 are ν=1-independent"). Task-named values confirmed: CIIb base
  (2,2,2,2,3,4) with ν=1→P_B=1, ν=0→Q_B=1, ν=1→P_R²=3; CI ν=1 → P_B=3 and
  P_R²=3. ✓ (probe_smoke.py L130–145 identical logic; the run-1 output confirms
  these were the pre-E-017-f expectations: CI expected (4,3,4,2,13,4) at L11,
  CIIa ν=1 expected (2,3,3,2,4,4) at L297 — i.e. E-017-d applied, E-017-f not
  yet, exactly the documented history.)
- **TABLE_SIX** (run_exp017.py L104–111) == README §4.3 (L239–244) plus the
  P_R² seventh entry: D1/D1p (4,1,4,4,8,2)+4; D2 (4,1,4,4,7,2)+4; D3
  (4,1,4,4,13,2)+4; **D4 (2,1,2,2,4,2,4)** and **D5 (1,1,1,1,6,2,1)** exactly as
  the task quotes; D4's P_R²=4 is the README §4.3 prose value ("D4's
  pruned_global(P) = 4", L247–248; §9 P-C "P_B = 2, P_R² = 4"). All six tuples
  PASS verbatim against the machinery in both probe runs (run1 L1086–1109). ✓

## Item 4 — analysis.md §2 vs `results/results.json`: table rows VERIFIED; adjacent prose claim DISCREPANT

Required spot-checks (results.json `nets`, glob = [P_B, Q_B, ref, f_B, FD_total,
P_R²] as strings):

- **(1,0,1/2)**: class CI, glob `["4","3","4","2","13","4"]` → glob[0]=glob[5]=4,
  gap 0 at a ν≠1 member — analysis §2 L58 row "CI/CIo/CIm | 4 → 4". ✓
- **(1,3,1/2)**: class CIIb, glob `["2","2","2","2","3","4"]` → P_B=2, P_R²=4,
  gap 2 — L60 row "CIIb | 2 → 4". ✓
- **(1,−3,1)**: class CIII, glob `["2","1","2","2","9","3"]` → P_B=2, P_R²=3 at
  the ν=1 member — L61 row "CIII | 2 → 4 | 2 → 3". ✓

Full sweep of **all 408 grid nets** grouped by (class, ν=1 vs ν≠1), collecting
observed (P_B, P_R²): CI (4,4) / (3,3); CIo (4,4); CIm (4,4); CIIa (3,4) / (2,3);
CIIb (2,4) / (1,3); CIII (2,4) / (2,3); CIIIo (2,4); CIIIp (2,4) with no ν=1
members — exactly the table at analysis.md L58–62, including the "— (no ν=1
members)" cell and the ν=1 gap story at L66–69 (CIII gap 2→1 at ν=1 while
CI/CIIa/CIIb keep theirs). D4: glob `["2","1","2","2","4","2","4"]` → P_B=2,
P_R²=4 (L64–65). Every row of the §2 table is faithful to results.json. ✓

**Discrepancy (same section, prose above the table):** analysis.md L54
"Certified boxes (**M = 2..9**, exact)" — echoed at README L381–382 ("M = 2..9
across the probe universe") and README §9 L438 ("M = 2..9 across all 414 nets") —
is **contradicted by results.json**: the per-net `M` field spans **2..23** (26
distinct values including 11/4, 7/2, 13/2, 19/2, 25/2, 39/2), and **152 of 414
nets lie outside [2,9]** (e.g. (1,3,1/2) M=11, (1,4,1) M=10, (1,7,1) M=16,
(1,7,1/2) M=23). Recomputing `certified_box` with the current tropics.py
reproduces 11 / 10 / 16 / 23 exactly, so results.json is faithful to the
machinery and the prose claim is wrong. Likely origin: the probe only prints M
for the six (M = 5,2,5,5,9,4 — in range) and the class reps are also in range
(M = 2,2,2,8,8,8,8,8); the family/grid M values were never checked against the
claim. (Minor, same family: analysis.md L115 "results.json ~300 KB" vs actual
613,446 bytes ≈ 600 KB.)

Adjacent scope, checked in passing and consistent: README §9's quoted run
verdict and "28.3 s" match `run-output.txt` verbatim.

---

## Summary

| Check | Result |
|---|---|
| 1. 18 FAILs, all global 4-vs-3 mismatches, CI exception exact | VERIFIED (18 failed checks; file also carries the script-emitted VERDICT + 18-line verbatim recap, raw substring count 37) |
| 2. README §8 quotes vs outputs (verdicts, 18-FAIL, 853 checks) | VERIFIED (one mid-word line-wrap of the run-1 VERDICT quote; editorial brackets correct) — adjacent discrepancy: "75 family probe nets" is actually 82 |
| 3. Frozen tables (TABLE_PER/GLOB/SIX, expect_global) vs §4.1/4.2/4.3 + E-017-c/d/f | VERIFIED (every value, incl. CIIb rules, CI ν=1 rule, D4, D5) |
| 4. analysis §2 table vs results.json | Table rows VERIFIED (all spot-checks + full 408-net sweep) — adjacent discrepancy: "M = 2..9" claims vs results.json M = 2..23 (152/414 outside), recomputation-confirmed |

VERDICT: D17 items 1–4 verified — probe-output-run1.txt has exactly 18 FAIL checks (all ν=1 global-tuple mismatches with expected P_R²=4 vs got 3, CI exactly as quoted with P_B also wrong; 835 PASS + 18 FAIL = 853, run 2 853 PASS), README §8 quotes match both outputs verbatim, run_exp017.py's frozen tables match §4.1/4.2/4.3 and the E-017-c/d/f rules, and analysis §2's gap table matches results.json — but three adjacent record-vs-data discrepancies found in the audited sections: the "certified boxes M = 2..9" claims (analysis.md:54, README:381,438) are false against results.json (M = 2..23, 152/414 nets outside [2,9], confirmed by recomputation), "75 family probe nets" (README:357, analysis.md:110) is 82 in the preserved output, and results.json is ~600 KB not ~300 KB (analysis.md:115).
