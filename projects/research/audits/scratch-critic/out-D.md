# CHUNK D audit output — record-discipline audit of exp-015-admissible-sign-census

Auditor: independent subagent, no prior context. Date: 2026-11-18.
Method: read analysis.md and README.md directly; loaded both large JSON
artifacts with python (`json.load`). No repository file modified except
this one; no git commands run.

---

## D1 — analysis.md claims the run-1 story — VERIFIED

File: `experiments/exp-015-admissible-sign-census/analysis.md`

- **(a) Stratum split caught via key-uniformity — CONFIRMED.** §1, the
  run-1 bullet list: "**P-H key-uniformity: a GENUINE prediction
  miss.** My registered stratum map lumped ν=0 with ν<0 at the δ=2|w|
  wall. The members genuinely split 9+3 by ν-sign (correction 7, §3
  below) — the run caught a stratum the hand analysis missed." §3
  heading repeats: "**C_IIb-edge splits 9+3 by ν-sign.**" The split is
  attributed specifically to the P-H key-uniformity check.
- **(b) Two check-implementation bugs — CONFIRMED.** §1: "**P-D (976
  "bad"): check-semantics bug, not a prediction miss.** The check
  compared the observed ε₁-SET against the predicted set with equality;
  pairs with EMPTY admissible sets (correctly ∅) failed vacuously.
  Even in run 1, `grid_eps1_hits = 0`..." and "**P-A aggregation
  bug:** multi-group classes were counted by overwrite instead of sum,
  masking the C_IIb-edge split in the printed counts (the partition
  data itself was correct)." Both bugs, the 976 figure, the empty-set
  equality semantics, and the overwrite aggregation are all stated.
- **(c) Run-1 output preserved — CONFIRMED.** Header: "The run-1
  output is preserved (`results/results-run1.json`)". The file exists
  at that path (54,656 bytes) and loads as valid JSON.

## D2 — preserved artifact results-run1.json — VERIFIED

File: `experiments/exp-015-admissible-sign-census/results/results-run1.json`
(loaded with python). Exact evidence:

- `ALL_PASS` = **false**. ✔
- `P_H_reduction` = `{"key_uniform_bad": ["CIIb-edge"], "spot_bad":
  [], "uc_bad": [], "pass": false}` — `key_uniform_bad` **contains
  "CIIb-edge"**. ✔
- `P_D_eps1`: `n_bad` = **976** (also `pass: false`,
  `grid_eps1_hits: 0`; the recorded bad entries show pairs with
  `observed: []` vs `predicted: [[0,0]]` — exactly the vacuous
  empty-set failures analysis.md describes). ✔
- `P_A_classes`: `observed_counts["CIIb-edge"]` = **3** while
  `predicted_counts["CIIb-edge"]` = **12** (`pass: false`) — the
  overwrite-aggregation symptom as claimed. ✔
- Corroborating arithmetic (python): run-1 grid-strata observed counts
  sum to 410; the final run's sum to 419; difference exactly **9** —
  the ν<0 group lost to the overwrite — and the final run's
  `CIIb-edge` (9) + `CIIb-edge0` (3) = 12 = run-1's predicted
  `CIIb-edge`. The 9+3 split story is arithmetically demonstrable from
  the two artifacts. Run-1's `P_A_classes` also lacks the
  `groups_per_class` field, which the corrected run added — matching
  the README's errata note ("corrected to per-class sums +
  groups-per-class == 1").

## D3 — README §3 corrections section — VERIFIED

File: `experiments/exp-015-admissible-sign-census/README.md` §3
("Pre-run corrections (probe-forced; recorded honestly)"). Intro:
"Seven registration corrections total: six caught BEFORE the run ...
and ONE caught BY the run's own key-uniformity check (correction 7,
recorded as a post-registration miss)". All seven numbered items are
present and match the audit's list:

1. "Bloom-freedom / forced-coset undercount" ✔
2. "M-R's ε₁ = (0,1)" ✔
3. "Axis-C_IIa/C_IIb fold" (the axis fold) ✔
4. "False 'wall automorphism drop'" (the wall-automorphism law) ✔
5. "U/C table-merge" ✔
6. "Stratum member counts, four C_IIa/C_IIb wall strata" — "the correct
   counts are **16/12/56/12**" ✔
7. "The C_IIb-edge ν-split (caught BY the first run execution — the
   one POST-registration miss, recorded honestly)" — adds stratum
   **C_IIb-edge0**, "splits 9+3", and notes "The first execution's
   output is preserved at results/results-run1.json" ✔

Plus the two required notes, both present verbatim:

- **Run-code errata note**: "Run-code errata (check implementation, not
  predictions — recorded honestly; the census data of run 1 was
  sound): (a) P-D compared the observed ε₁-set to the predicted set
  with EQUALITY — vacuously-empty admissible sets (976 false bads;
  grid ε₁-hits were 0 even then); corrected to subset +
  equality-when-nontrivial. (b) P-A aggregated multi-group classes by
  overwrite instead of sum, masking the ν-split; corrected to
  per-class sums + groups-per-class == 1." ✔
- **Model-refinement note**: "Model refinement (NOT a correction — the
  registered P-F numbers stand, but the model is now exact, verified
  against the machinery code): raw DADD k2-states are ONE PER FEASIBLE
  LEVEL-1 PATTERN..." (with the own-class raw/fdk2 predictions:
  origins 2/2, tilted-axis 2/2, UC 2/2, R 2/2, ID 4/4, IL 4/4, X 4/4). ✔

## D4 — final results.json — VERIFIED

File: `experiments/exp-015-admissible-sign-census/results/results.json`
(loaded with python). Exact evidence:

- `ALL_PASS` = **true**. ✔
- `P_H_reduction` = `{"key_uniform_bad": [], "spot_bad": [], "uc_bad":
  [], "pass": true}` — `key_uniform_bad` is **empty**. ✔
- Corroboration: every section reports `pass: true`; `P_A_classes`
  observed == predicted for all 24 classes, with `CIIb-edge` = 9 and
  `CIIb-edge0` = 3 (the corrected split) and `n_classes` = 24;
  `P_D_eps1`: `n_bad: 0, grid_eps1_hits: 0`; `universe` =
  `{nets: 429, grid: 408, axis: 15, micro: 6}` (408+15+6 = 429 ✔).

## D5 — honesty cross-check, analysis.md §6.5 — VERIFIED

Section 6.5 "Post-commit errata (self-caught during critic-audit
preparation)" records exactly the two post-commit proof-text errata as
self-caught:

- **E-1 (Thm ε-A proof gap)**: "The written proof claimed T1 kills all
  ε₁ ≠ 0 candidates except internal-cone pairs. FALSE: mirror pairs
  ... PASS T1 ... Corrected statement: the T1-survivor classes are
  (i) internal-cone, (ii) mirror L0×L1, (iii) same-side s₂-flips; the
  kill is the T2 slot-table mismatch" — the claimed T1-survivor gap,
  with the label honestly downgraded ("general-(w,δ,ν) case analysis
  OPEN"). ✔
- **E-2 (Thm ε-B F₀ definition)**: "The FD-level F₀'s 'or output
  weight 0' disjunct alone is UNSOUND ... Repaired F₀ = dim-symmetric
  ... AND terminal-invariant (zero form on FD-relevant parents, or
  output weight 0). Every observed |F₀|=4 coset is a form-vanishing
  case ... no observed coset relied on the broken disjunct." ✔
- **Census data never affected — stated explicitly**: "The census DATA
  was never affected — both flaws are in written mechanisms, and in
  both cases the enumeration had already certified the true
  statement." ✔
- **Self-caught — stated**: "they were caught by the main agent's own
  hand re-derivation during audit preparation" (and the section header
  itself says "self-caught"). ✔

---

## Additional observation (outside the D1–D5 claim set; not counted)

While cross-checking D2/D4 I found one minor textual blemish in
README.md §4 (line 253), recorded here for completeness with evidence:
the P-A registered-prediction line reads "counts
100/25/75/16/12/56/9/3/3/8/40/12/10/3/30/9 — order C_I, C_I⁰, C_I⁻,
C_IIa-int, C_IIa-edge, C_IIb-int, C_IIb-edge, C_IIb-edge0, C_IIb-tilted,
C_III-int, C_III-edge, C_III⁰-int, C_III⁰-edge, C_III′-int,
C_III′-edge (sum 408 — corrections 6–7)". As written it lists **16
numbers for 15 named strata** and sums to **411**, contradicting its
own "(sum 408)" note — evidently a duplicated "3" (the C_IIb-edge0
count) where the intended list is
100/25/75/16/12/56/9/3/8/40/12/10/3/30/9 (15 numbers, sum 408). The
intended reading is fully consistent with the record: correction 6's
corrected table (100/25/75/16/12/56/12/8/40/12/10/3/30/9, sum 408) with
C_IIb-edge 12 split 9+3 by correction 7, and with results.json's
per-stratum counts after subtracting the 11 axis nets folded into GRID
strata (17→16, 60→56, 42→40, 12→10, 32→30). This typo does not
falsify any audited claim (D1–D5) and the authoritative artifacts are
internally consistent (final run observed == predicted on all 24
classes, ALL_PASS true), so it is noted, not counted as a FLAW.

---

## Verdict

All five numbered claims check out against the named files, with the
JSON evidence matching the prose record exactly (including the 976
false bads, the observed-3-vs-predicted-12 aggregation symptom, the
9+3 split arithmetic across the two artifacts, and the empty vs
non-empty key_uniform_bad lists).

OVERALL: 0 FLAW / 5 VERIFIED
