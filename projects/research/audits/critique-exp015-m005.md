# Critique: exp-015 + M005 §6.5 (2026-11-18)

Scope: the exp-015 admissible-sign census (registration, run,
results, record discipline) and the theory it delivered in M005 §6.5
(Thm ε-A + erratum E-1, Thm ε-B + erratum E-2, Thm 1″, Prop 2″-FD +
separation corollary, raw-state remark, Conjecture ε₁, honest scope).

## Method (honest statement)

Whole-task critic launches FAILED in this environment (4 background
+ 1 foreground with a self-contained brief: all completed with no
output; a trivial probe and a medium probe succeeded, establishing
that spawning works but long multi-step audits die silently).
The audit was therefore decomposed into INDEPENDENT CHUNKS: small,
fresh-context, self-contained tasks (either short mechanical checks
against repository artifacts, or short hand re-derivations from an
embedded neutral setup), each writing a report file under
`audits/scratch-critic/out-*.md`. Chunk findings were verified
first-hand by the main agent before any action (per the standing
rule that subagent findings are not evidence until verified). The
chunk files, briefs, and outputs are preserved verbatim under
`audits/scratch-critic/`.

## Chunk verdicts (all reports in audits/scratch-critic/)

- **A — fresh re-run + independent recomputation: PASS.**
  `run_exp015.py` re-run printed ALL_PASS: True with all eight
  prediction PASS lines; the agent additionally noticed the script
  overwrites results.json (making a naive stored-vs-fresh comparison
  circular), backed the files up, and RE-DERIVED the counts in a
  separate process: stored predicted == stored observed == freshly
  recomputed over all 24 classes. (out-A.md)
- **B1 — mirror-pair mechanism (Thm ε-A / E-1): VERIFIED.** Independent
  hand derivation: A=N(1,−3,1) and B=N(−1,3,1) pass T1 exactly at
  ε₁∈{(1,0),(1,1)} with π₁=id; T2 kills at the mapped blocks
  (all-dim-2 zero-form block vs 2-nonempty forced-positive block;
  a cube bijection cannot change a block's multiset). The E-1
  mechanism text is correct. (out-B1.md)
- **B2 — the F₀ coset (Thm ε-B): CHALLENGED then RESOLVED then
  CONFIRMED.** The first chunk (B2m) returned NOT-CONSISTENT,
  claiming the zero-form dupe rows force a unique FD joint t=111.
  Main-agent first-hand verification (machinery `structure()`/
  `transports()` + hand regions): the claim rests on misreading a
  zero form as forcing the active branch; under the closed
  convention both t-sides of m ≡ 0 are the full parent — the FD sets
  are the 8-slot bloom at (0,0) and the four t₃=1 slots at (0,1),
  and the census count 8 = 2 π₂ × 4 F₀-flips is exact
  (B2m-resolution.md). A clarified re-run (B2m2) INDEPENDENTLY
  derived the bloom, the inert action of {000,100,010,110}, the
  pinning of π₂'s position 3, and returned CONSISTENT. Verdict:
  the census/F₀ claim VERIFIED; the challenge was a critic error
  (the same form-vs-region subtlety as errata E-2/correction 7).
  (out-B2m.md, B2m-resolution.md, out-B2m2.md)
- **B3 — correction-7 wall split: VERIFIED.** Independent
  hand-computed joint tables: N(1,2,0) has the zero-form dupe rows
  on the (0,1)-wall (t₃-gated dims) while N(1,2,−1) has live |ν|u₂-
  cuts; the tables differ at exactly the t₃=1∧(dupe bit=0) slots —
  the ν-split is genuine and the erratum's mechanism is correct.
  (out-B3.md)
- **B5 — full counts-block consistency: PASS.** An independently
  written checker diffed ALL 576 ordered class-pair entries of
  results.json at BOTH levels against the expected table built from
  the registration: zero mismatches; 24×24 key set complete;
  diagonal fd == full everywhere. (out-B5.md)
- **C1c — Thm ε-A status label + E-1: S1–S4 all VERIFIED.**
  Independent re-derivation confirmed the T1-survivor claim, the
  T2 multiset kill, that "census-certified + general case open" is
  the honest label (not a claimed general proof), and that the
  first-version sentence "T1 kills all stratum combinations except
  the internal cone" is indeed refuted by the mirror pair (i.e., the
  erratum was warranted). (out-C1c.md)
- **D — record discipline: 5/5 VERIFIED + ONE FINDING.** analysis.md
  matches the artifacts (run-1 preserved with ALL_PASS false,
  key_uniform_bad=["CIIb-edge"], P_D n_bad=976, the P-A aggregation
  symptom 3-vs-12); the seven corrections, run-code errata, and both
  post-commit errata (E-1/E-2) are recorded transparently; final
  results ALL_PASS true. **FINDING (fixed):** the README P-A count
  line had 16 numbers for 15 strata (a duplicated "3", summing 411
  against its own "sum 408" note). Verified first-hand and fixed
  same day; the corrected 15-value line re-verified against the
  committed grid (sum 408) and the AXIS-fold arithmetic (11 folds +
  4 own classes). (out-D.md)

## Chunks that could NOT be run (harness limitation, recorded honestly)

- **B4 — origin-count hand derivation** (5 attempts, all silent):
  the content is independently covered MECHANICALLY by B5 (all 576
  entries, including origin+ 12, origin0 16, origin− 12 and the
  origin+↔origin− complement 12 at both levels, zero mismatches) and
  by the main agent's own first-hand derivation.
- **C1d — Thm ε-B / E-2 definition statements** (3 attempts, all
  silent): the core mechanism (zero-form flips inert; F₀ =
  {000,100,010,110}; 8 = 2×4) is independently confirmed by B2m2;
  the output-dead-live-row asymmetry (the unsound disjunct) was
  verified main-agent-side by hand (the X and ID micro nets: forced-
  sign forms give parent-dim vs dim-1 slots; the census X self=1,
  ID self=2 are consistent with no inert output-dead rows in the
  universe). NOT independently re-derived by a critic — labeled as
  main-agent verification.
- **C / C1 / C2 / C1a / C1b — single-pass whole-§6.5 proof-text
  audit** (7 attempts, all silent): replaced by the combination of
  C1c (Thm ε-A text) + B1/B3/B2m2 (the three load-bearing
  mechanisms) + D (record/scope checks incl. the honest-scope and
  errata-transparency items). A single fresh-eyes reading of the
  full section was NOT obtained; this is a coverage gap, not a
  discovered problem.

## Verdict summary

- **0 FLAW** in the audited artifacts after verification. One minor
  record flaw (the README P-A count line) was FOUND by a critic,
  verified, and fixed the same day. One critic challenge (B2m) was
  resolved as a critic error with documented first-hand evidence.
- **1 QUESTION carried forward** (from E-2, already in the record):
  the output-dead interior-cut row as a possible fourth invisibility
  mechanism — absent from the censused universe; a candidate for a
  future probe family.
- The census (ALL_PASS), its preserved run-1 miss, the correction-7
  split, the E-1/E-2-patched theory statements, and the honest
  scope labels all survived independent chunk-level verification.

OVERALL: 0 outstanding FLAW / 1 QUESTION / 7 chunk audits VERIFIED
(A, B1, B2[m+resolution+m2], B3, B5, C1c, D) with 2 coverage gaps
recorded (B4/C1d content covered mechanically/main-agent-side; no
single-pass full-section reading).
