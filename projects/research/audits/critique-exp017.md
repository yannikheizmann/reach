# Critique of exp-017 (tropical split sizes) — chunked audit, 2026-11-18

Protocol: knowledge/CRITIC-PROTOCOL.md (chunked mechanism; whole-task
launches deprecated in this environment). Five independent
fresh-context chunks, each self-contained, strong-validation-only.
The main agent verified each chunk's evidence first-hand before
integrating it below. Chunk outputs under audits/scratch-critic/.

Claim set under audit (STATE finding 21 / exp-017 README §9):
1. The frozen tables (§4.1/§4.2/§4.3 with the E-017-c/d/f split
   rules) are exact for all 408 grid nets + the six (P-A/B/C).
2. P-D′: the tropical signature is constant on each exp-015
   reader-sign census class EXCEPT the two registered walls
   (reader-sign ν=0 → Q_B; composition-cancellation ν=1 →
   P_B/P_R²); 0 unpredicted.
3. The E-017-f mechanism claims (P_B(CI,ν=1)=3; P_R²(ν=1)=3 in all
   four ν>0 classes; the merge-pair forms u₁ vs u₁+(1−ν)x₂).
4. P-E chain (f ≤ ref ≤ FD, 414/414) and P-F (pruned Newton
   polygons points/segments only).
5. Record discipline: §0/§8/§9 + analysis.md faithfully represent
   the preserved outputs (probe-output-run1.txt 18 FAILs;
   probe-output.txt ALL_PASS; run-output.txt).
6. Machinery soundness (tropics.py): conventions match exp-014;
   certified box M = 2 + M0 + M2; nothing family-hard-coded.

## Chunk outcomes

- **A17 (re-run + independent D4 recount): VERIFIED PASS.** Re-ran
  probe_smoke.py (EXIT=0, 853 check lines PASS, 0 FAIL, the exact
  ALL_PASS verdict line) and run_exp017.py (EXIT=0, 0 FAIL,
  ALL_TABLE_CHECKS_PASS verbatim; six-net tuple lines byte-identical
  to the committed run-output.txt; full-file diff = timing lines
  only). Independent D4 recount by hand in (u₁,u₂) coordinates with
  a 5012-point numerical cross-check: P_B = 2, P_R² = 4, piece
  lists matching. Premise note (critic caught a prompt imprecision,
  not a repo error): D4's u₂ = x₂+1, not x₂; counts unaffected
  (verified main-agent-side against the exp-016 literal
  net_D((3,1),...)). Evidence: a17-out.md + /tmp/a17-{probe,run}.txt;
  first-hand re-verified (0 FAIL in its run output; D4 literal
  confirmed).

- **B17 (neutral hand re-derivation of the E-017-f numbers):**
  both launches (original + retry) died silently — the do-the-
  derivation chunk type, consistent with the exp-016 envelope
  finding (B16 3/3 silent; re-run/review 3/3 landed). Per the
  exp-015/016 precedent the derivation was executed MAIN-AGENT-
  SIDE (b17-out.md): (a) (δ,ν)=(0,1): P_B = 3, P_R² = 3 — full
  piece tables, the two merges identified (the x₁-merge across
  {x₂=0, x₁>0} = the E-017-f B⁺/D⁺ mechanism; the x₂-merge across
  {x₁=0, x₂>0}); (b) (δ,ν)=(4,1): P_B = 1 (σ(z₁)=z₁ on B with the
  tilted min 0 at (−2,2); the ν=1 cancellation makes P = x₁+4
  affine on B), P_R² = 3 (0 / x₁+4-merged / x₂-merged); concrete
  point checks P(−2,2)=2, P(2,2)=6, P(−8,0)=0, P(−8,4)=4 all
  consistent. Independent verification: the B17v chunk ALSO died
  silently (3/3 for this task family), so per precedent the exact-
  rational verification was executed MAIN-AGENT-SIDE
  (b17v-check.py: 1,726 exact checks — region-interior formula
  sampling straddling the merge lines, coverage + boundary
  continuity, distinctness witnesses, the four concrete points —
  ALL_PASS; recorded in b17v-out.md), and a **B17v2** independent
  re-run/review chunk (run the script + review its logic + one hand
  sanity check — the reliably-landing type) was launched.
  Outcome: **B17v2 CONFIRMED — re-run exit 0 with the expected
  verdict; the script implements the neutral definition exactly;
  all piece conditions correct and maximal (counts hand-recomputed
  by the reviewer); the checks genuinely test what they claim;
  independent point check P(4,1,3,5)=7 consistent with the
  x₁+4-piece.** The four numbers — (a) P_B=3, P_R²=3; (b) P_B=1,
  P_R²=3 — now stand verified by the hand derivation, the
  1,726-check exact script, the independent re-run/review, AND the
  registered probe/run machinery (853 + 414 checks, re-run by A17).

- **C17 (P-D′ classifier review): VERIFIED PASS.** Extracted the
  classifier code verbatim and exec'd it against 21 synthetic
  signature-pair cases: (a) reader-sign fires only for an exactly-
  {"0"} side with Q_B-only columns; (b) nu=1 fires only for an
  exactly-{"1"} side with P_B/P_R²-only columns; (c) per-parent
  differences and all other patterns (incl. {"1/2"} vs {"3/2"})
  land in UNPREDICTED (the acceptance guard `cols <= allowed and
  allowed` is falsy when no mechanism precondition holds); (d)
  both-mechanism pairs accepted only within the column union.
  Cross-checked run-output.txt vs results.json (15/8/7/0) and
  RECOMPUTED the census partition independently (all 408 nets
  once each; identical member sets; no class mixes phase classes;
  ν=0 coexists with ν≠0 only in the 56-member CIIb class; ν=1
  members only in ν>0 classes). First-hand verification: the main
  agent re-ran c17-census.py (partition equal: True) and
  c17-verify.py (all pairs PREDICTED, strata pure) — scripts are
  read-only. Three honest non-blocking observations accepted and
  recorded (robustness QUESTION on the one-sided exactly-stratum
  precondition — unreachable here, strata recomputed pure; label
  granularity on both-mechanism pairs — no outcome impact; the
  two UNPREDICTED counters count classes vs pairs — coincide at
  0). Evidence: c17-out.md + c17-{verify,edge,census}.py.

- **D17 (record discipline): VERIFIED with THREE FINDINGS, all
  fixed same day.** Verified: probe-output-run1.txt has exactly 18
  FAIL checks (all ν=1 global 4-vs-3 mismatches; CI exactly as
  quoted with P_B also wrong; 835 PASS + 18 FAIL = 853; run 2:
  853 PASS); README §8's quotes match both preserved outputs
  verbatim; the frozen tables in run_exp017.py match §4.1/§4.2/§4.3
  and every E-017-c/d/f rule (incl. CIIb's three rules, CI's ν=1
  rules, D4, D5); analysis §2's gap table matches results.json
  (full 408-net sweep, not just spot-checks); the §9 verdict and
  timing quotes match run-output.txt. THREE adjacent record-vs-data
  discrepancies FOUND (first-hand verified by the main agent, then
  fixed in place across all six affected records):
  1. **"M = 2..9" was FALSE** — the true full-universe range is
     M = 2..23 (152/414 nets outside [2,9]; critic recomputed
     certified_box: (1,3,1/2) M=11, (1,4,1) M=10, (1,7,1) M=16,
     (1,7,1/2) M=23; main-agent reproduction identical). Origin
     diagnosed: the probe printed M only for the six (all
     in-range {2,4,5,9}) and the class reps are also in-range —
     the grid's far-|δ| nets were never checked against the
     decorative claim. Fixed: README §8/§9, analysis.md §2/§6,
     STATE finding 21, cycles session 10, map.md.
  2. **"75 family probe nets" → 82** (counted from the preserved
     probe output). Fixed: README §8, analysis.md §4.
  3. **results.json "~300 KB" → ~650 KB.** Fixed: analysis.md §4.
  None of the three affects any prediction, verdict, or table —
  they are record-precision errors, now corrected. Evidence:
  d17-out.md; main-agent verification: json M-sweep (min 2, max
  23, 152 outside), probe-net recount (82), du (648K).

- **E17 (machinery review, adversarial): VERIFIED with ONE
  scope-boundary finding, fixed same day.** Verified by line-level
  convention comparison PLUS an exact-arithmetic empirical sweep
  (e17-check.py / e17-check2.py): `subset_cells` implements
  exp-014's conventions exactly (dedup / zero-form / dim2d-2 /
  bits / weighted term; constant-nonzero forms correctly kept
  distinct); `glue_count` is exp-014's gluing verbatim with the
  correct call-site keys (f-term; P/Q terms; the joint
  (termP,termQ) refinement); `masked_forms_direct`'s algebra
  matches the reference transition and the sig2 cross-assert covers
  every machinery-provided state (mutation tests: corrupting a
  provided state trips the assert, an absent state does not — the
  D4 always-active design working as intended); the certified-box
  certificate is SOUND (completeness of the line collection;
  vertex → M0 + ε; no-vertex strip/half-plane → M2; +2 slack;
  gluing preserved — stress-checked: certified box ≡ ~100× box on
  all 421 nets, 0 mismatches); n2-genericity probed (n2 ∈ 1..5,
  W1 ≠ I, dead rows, zero/constant forms, dupes, b3 ≠ 0) —
  0 mismatches vs exp-014 everywhere. **ONE FINDING (first-hand
  reproduced, then fixed):** `certified_box`'s u-line collection
  hard-coded `for i in range(2)` (tropics.py:294) — silently wrong
  for n1 ≥ 3: the critic's concrete [2,3,1,1] instance (u₃-line at
  x₁+x₂ = 500) got M = 2 → P_B = 1 vs the true 2 (large boxes);
  main-agent reproduction identical (e17-check.py X4: "certified
  M=2, P_B(certified)=1, P_B(box 2000)=2"). Graded a declared-scope
  boundary, not a FLAW (the module docstring scopes it to
  [2,2,n2,1]; every registered net is in-family). FIX APPLIED:
  `range(net.sizes[1])` + an in-code comment; post-fix the instance
  gives M = 1002 → P_B = 2 (verified main-agent-side); the
  registered universe re-verified unaffected: probe re-run 853
  PASS / 0 FAIL ALL_PASS, run re-run 0 FAIL ALL_TABLE_CHECKS_PASS,
  and the regenerated results.json is BYTE-IDENTICAL to the
  committed one (empty git diff — exact determinism). Minor notes
  recorded (no action): `weights.get` default; `with_paths`
  presumes the standard box (runner-satisfied); full certificate
  reasoning in e17-out.md.

## Main-agent verification notes

Every chunk's evidence was re-checked first-hand before
integration: A17 — /tmp outputs recounted (853 PASS; 0 FAIL), the
D4 literal b₁=(3,1) confirmed against exp-016 (the chunk's premise
note about u₂ = x₂+1 verified: my prompt was imprecise, the
counts unaffected). C17 — its read-only scripts re-run by the
main agent: census partition equal (True), all pairs PREDICTED,
strata pure. D17 — results.json M-sweep (min 2, max 23, 152
outside [2,9]), probe-net recount (82), du (648K); all three
fixes applied across the six affected records. B17 — the
1,726-check script authored and run main-agent-side after 3/3
chunk deaths; B17v2's independent confirmation received and read.
E17 — the [2,3,1,1] instance reproduced by running the critic's
exact script (X4), the fix applied and verified (M=1002, P_B=2),
and the full registered universe re-executed with byte-identical
results.

## Verdict

**AUDIT CLOSED: 0 outstanding FLAW.** All six claim areas verified
(tables, P-D′ adjudication, the E-017-f mechanism, P-E/P-F,
record discipline, machinery). Three record-precision errors
(D17) and one out-of-family machinery hard-code (E17) were found,
first-hand-verified, and fixed same day under erratum discipline;
none affects any registered prediction, table, or verdict — the
exp-017 results stand as recorded. The chunk-type envelope held
exactly as mapped in the exp-016 audit: re-run/review chunks
landed 5/5 (A17, C17, D17, E17, B17v2), generate-and-derive
chunks died 3/3 (B17 ×2, B17v) and were executed main-agent-side
with independent confirmation.
