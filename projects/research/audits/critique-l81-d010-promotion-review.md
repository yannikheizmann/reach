# λ81 — D010 promotion-package adversarial review (2026-11-21)

**Auditor:** λ81 (UNIT ONE HUNDRED ONE; remit appended at
knowledge/CRITIC-PROTOCOL.md:5002–5005). **Object:** the D010 landing
adjudication (logs/decisions.md:86–130) and the CE-B promotion package
(M010, M011, the map.md bullet, the sources.md tail entry). **Method:**
full read of the λ80 three-pass record; first-hand re-runs of both
λ80 probes; whole-tree grep for theorem statements and per-hit flag
check; commit-chain verification; hand comparison of the W=4
addendum and the five novelty deltas. CPU: seconds-scale probes only
(lambda80-verify-probe.py ~79 s; lambda80-recheck-probe.py ~2 s).

## VERDICT: PROMOTION SOUND — 0 CATCHES. No reversal warranted.

All seven remit checks PASS. Minor non-blocking observations are
listed at the end.

## (1) Two-hands standard — PASS

λ80's record (audits/scratch-exp038-landing/
ceb-sharp-bound-VERIFICATION-lambda80.md, 556 lines, three passes)
is real, complete, and supports each promoted claim:

- **Pass 1** (record lines 1–312, commit 7c8fe09): full re-derivation
  of §§0–10 against verbatim machinery semantics; the §5 prose
  machine-falsifications are genuine and specific (regime A fires —
  exhibits M4/P1a; the non-coincident crossing-free silence channel —
  P2a; one-side pairs impossible at c ≠ 0); verdict "theorem NOT
  FALSIFIED, 224/224, but NOT promotion-ready."
- **Pass 2** (record lines 316–480, commit 353b015): re-check of the
  repaired §5 (commit 06428a8) — regime split CONFIRMED exact against
  reps.py:113–115/185–195 and tropics.py:106–135; partial-column-sum
  law CONFIRMED; every use-site rescue hand-verified (C5/C6/C7/C8);
  one honest self-correction (M1 is regime B λ=−1, not equal-forms —
  record lines 452–468); verdict STANDS, one wording-pass away.
- **Pass 3** (record lines 484–556, commit 5d53eac): all four
  wording-pass edits verified FAITHFUL; verdict **PROMOTION-READY**;
  one residual clause named (§6(c) regime-A class-sum≠0 sub-branch).
- **The residual clause was fixed BEFORE promotion, in place:**
  commit 5d53eac (2026-11-21 01:43) edits the proof draft §6(c)
  directly (diff verified first-hand: "regime A with class sum ≠ 0 ⟹
  the coincident axisY pair FIRES ⟹ 4th wall, or axisY ∥ L_1 …
  PARALLEL PAIR"), and 5d53eac precedes the promotion commit 93e734f
  (D010) in the log. Chain verified: 7c8fe09 → 06428a8 (repair) →
  353b015 (re-check + wording) → 5d53eac (residual clause) → 93e734f
  (promotion).

The 234-net arithmetic is consistent: 150 (pass-1 P5) + 46 + 28 = 224
(pass 1, record line 268) + 10 fresh re-check nets (record line 478)
= 234 (record line 554).

## (2) First-hand probe reproduction — PASS (5 exhibits reproduced)

Re-ran both probes myself (seconds-scale, sanctioned):

- **lambda80-verify-probe.py**: P5 built 150 nets, **0 counterexamples
  at W ≥ 3 simple**, and the (W, par, trip) signature table is
  **identical cell-for-cell** to λ80's report (record lines 263–266):
  (3,0,1)×8, (4,0,1)×1, (4,1,1)×30, (5,1,2)×9, (5,2,2)×21, (6,2,2)×16,
  (6,2,3)×4, (6,2,5)×1, (6,3,2)×1, (6,3,3)×8, (6,3,4)×5, (6,4,3)×3,
  (7,4,4)×26, (8,6,6)×7, (8,7,6)×1, (2,0,0)×8, (0,0,0)×1.
- **lambda80-recheck-probe.py**:
  - **C9a/M1 assert-stratum exhibit REPRODUCED**: W2 rows (1,−1)/(1,1),
    b1=(0,0), b2=(1,−1), outw=(1,−1) → `AssertionError: f_B 7 != pieces 8`
    (the reps.py:268–269 assert — verified first-hand at
    experiments/exp-018-exact-rep-efficiency/reps.py:268–269, with the
    term-equal gluing at 205–206 and the dedup at 113–115 exactly as
    M011 flag 2 and λ80 cite).
  - **C9b/M1b aligned twin builds**: W=5 par=1 trip=2 non-simple.
  - **C4 BEND identity**: OK 20/20.
  - **C5/C6/C7 regime exhibits** all reproduce with the recorded wall
    sets (C7: W=6 par=2 trip=3 with L_1 silent — the F1 rescue).

That is well beyond the required two exhibits.

## (3) Scope-flag propagation (binding duty) — PASS

Grep over M010|M011|"sharp bound"|"W ≥ 3"|"W ≥ 5"|"non-simplicity"
across the tree; every current statement of the theorems checked:

| Location | (a) wall-set notion | (b) build-returns | (c) assert-stratum flag |
|---|---|---|---|
| math/notes/M010-wall-arrangement-nonsimplicity-W5.md:22–26 | ✓ inline (Semantics) | ✓ line 25 | ✓ via explicit pointer to M011 line 25 |
| math/notes/M011-sharp-bound-W3.md:13–31, 56–68 | ✓ inline | ✓ line 16–17 (in the statement itself) | ✓ lines 61–66 (flag 2, with reps.py:268–269 + exhibit M1) |
| knowledge/map.md:133–148 ([ADJUDICATED] bullet) | ✓ inline ("fired-line sets") | ✓ named line 145 | ✓ named line 146 ("flagged regime-B λ<0 gluing assert stratum") |
| knowledge/frontiers/NOVELTY-SCAN-LOG.md:555–607 | ✓ inline (line 560) | ✓ line 601 | ✓ lines 601–602 |
| knowledge/STATE.md:2066–2069 (landing entry) | via "with scope flags" pointer to the durable notes | same | same |
| logs/decisions.md D010:109–119 | ✓ (line 111) | ✓ (line 111) | ✓ "FLAGGED not resolved" (line 112–113) |
| knowledge/sources.md:278 | n/a (source list, no theorem statement) | n/a | n/a |

Historical/frozen records (STATE.md dated pre-landing entries
1637–1740/1856/1971–1974; STATE-ARCHIVE; the frozen scratch probe/theorem
files; λ80's own report; the FC-P3 dated erratum) pre-date or
contemporaneously record the promotion and are exempt under the
frozen-record discipline; none states the theorems for reuse without
its then-current honest status. **No hit missing a required flag.**

## (4) W=4 sharpness correction — PASS

M010's sharpness note (lines 40–45) states: W = 4 realizable but
ALWAYS non-simple; the true simplicity boundary is W = 3. This
matches the dated addendum (B) verbatim in spirit
(audits/scratch-exp038-landing/ceb-nonsimplicity-THEOREM.md:193–205:
"W = 4 IS realizable (T4) but ALWAYS with a parallel pair … the
actual boundary is W = 3 … simple realized types top out at W = 2"),
and M010 correctly attributes the always-non-simplicity to M011's
W = 4 tree (M011 lines 52–53: full 9-assignment tree, all
parallel-free assignments closed). The addendum's "CONJECTURE: every
W ≥ 3 …" line is the frozen pre-proof status, superseded by the
promotion; M010's Evidence section identifies that file as the
retained working record, so no reader is misled.

## (5) Sources accuracy — PASS

knowledge/sources.md:278 vs knowledge/frontiers/NOVELTY-SCAN-LOG.md
(2026-11-21 CE-B entry, lines 555–607), all five deltas checked:

- [GL-22]/[GLR-23]: scan says genericity/full-measure with non-generic
  strata deferred (lines 566–572) — sources.md says exactly this. ✓
- [HR-19]: scan "average-case counts" (line 584) — sources.md
  "average-case region counts". ✓
- [Serra-18]: Zaslavsky-based counting (line 580) — matches. ✓
- [Pet-19]: scan "degeneracy of the PARAMETRIZATION MAP (inverse
  stability) … different degeneracy notion" (lines 587–589) —
  sources.md "parametrization-map degeneracy (inverse stability), a
  different degeneracy notion". ✓
- [UCLA-26]: non-generic case explicitly deferred (line 571) —
  matches ("substantially more intricate"). ✓

## (6) D010 wording — PASS (no overclaim)

- D010 (logs/decisions.md:111–113) names all three flags and states
  the assert stratum "FLAGGED not resolved" — it does NOT claim the
  stratum resolved.
- It does NOT claim census-net coverage beyond the quantifier: the
  theorems are stated over build-returns nets, and the certified
  cohort nets are build-returned by construction (they were produced
  by the machinery), so the FC-P3-erratum/D011 uses of "PROVEN M010"
  over 19 cohort nets at W≥5 (decisions.md:149; STATE.md:2144) are
  in-scope.
- "234 exact nets, zero counterexamples", "§5 prose falsifications
  found, repaired 06428a8, re-checked CONFIRMED, wording-passed,
  pass-3 PROMOTION-READY" — every clause verified against the record
  and the commit chain (check 1).
- Cosmetic only: "M11 [M011]" (decisions.md:109) — a bracket artifact;
  no semantic content.

## (7) Adversarial bottom line — the promotion is NOT premature

I attacked specifically: (i) is any part of M011 still prose-level?
No — every prose-level gap λ80 found (§5 regime split, L-FIRE
mechanism, §6(b)/(c) coincident-cancelled webs, §7 Case-5 inline
inference, caveat-6 regime-B correction) was repaired in place
(06428a8, 353b015, 5d53eac) and each repair was verified by λ80's
own closure webs in passes 2–3; I additionally verified the final
5d53eac clause edit against the diff and re-ran the supporting
exhibits. (ii) Is the W=4 tree really closed at arbitrary b1? The
draft states arbitrary-b1 scope at lines 10/17/342 and λ80 hunted
nonzero-b1 escapes (P3b: W=5 par=1 trip=2); the 150-net search draws
b1 from {0,±1,±2,±1/2}. No gap found. (iii) Does the build-returns
quantifier hide a material stratum? The assert stratum is nonempty
(M1 reproduced first-hand) but is exactly characterized to the
regime-B-λ<0-term-equal gluing level, flagged in three places, and
excluded from the quantifier everywhere the theorems are stated.
**Reversal is not warranted; the promotion stands.**

## Non-blocking observations (for the record)

1. M010's status line "…no caveat" (M010:3–4) sits in mild tension
   with the Semantics scope flags two paragraphs below; harmless
   (the flags are in the same note), but a future dated wording
   could say "no mathematical caveat; scope flags below."
2. The bare citations "PROVEN M010" in the D011-era records
   (logs/decisions.md:149; STATE.md:2144; the FC-P3 dated erratum at
   knowledge/frontiers/FC/PREREGISTRATION-FC-P3.md:121–123) do not
   restate the flags inline. They are dated correction records whose
   usage is cohort-scoped (build-returned by construction), so no
   catch — but any FUTURE reusable statement of M010 must carry the
   three flags, not a bare citation.
3. The frozen scratch theorem file retains its pre-proof "CONJECTURE"
   line (ceb-nonsimplicity-THEOREM.md:200) inside the dated addendum;
   correctly superseded by M010/M011 and labeled the working record;
   no action needed under the frozen-record discipline.

**Cumulative first-hand evidence for this review:** 160 fresh probe
nets run by λ81 (150 P5 + 10 recheck), 0 counterexamples; M1 assert
+ M1b + C4 + C5/C6/C7 + the byte-identical P5 signature table all
reproduced.
