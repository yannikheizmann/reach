# λ138 — EXP-042 TRUE-CLASSES REPAIR LANE (unit 154)

- **Session**: λ138, fired by the orchestrator at the λ94 CATCH-1
  adjudication (commit a59a6c3; the battery commit 8865d22).
- **Mission**: repair the descriptive data of exp-042's wall-class
  census — the frozen wall-jump conventions under-detect wall
  functionality on trained/control nets. The TRUE standard is the
  exact sampling-free second-difference test (the orchestrator's
  committed battery, `audits/scratch-orch-l94verify/` — README +
  t14-battery.txt + ctl-battery.txt — MY REFERENCE STANDARD).
- **Status**: SKELETON (write-first, frozen BEFORE any substantive
  work, per the λ79/λ90/λ136 lesson). All sections below are the
  frozen repair spec; results append incrementally as dated layers.

## The defect (ESTABLISHED by the orchestrator, commit 8865d22 — not re-litigated here)

The exp-042 census's frozen wall-jump conventions (the shared rep
pattern-table route, one midpoint sample per open subsegment, sliver
breaks, side offsets) under-detect wall functionality:

- walls recorded DEAD/NO-SEG that are truly CK-const — **13 on the
  T1∪T3 trained cohort**, including fully-sampled segments (e.g.
  fold-a1-s0 walls 3–4, n_sampled = n_segs);
- one wall recorded CK-const that is truly DEAD (fold-a1-s2 wall 7);
- SHEAF↔CK-const confusions in BOTH directions (3 on the control).

λ94's duty-2 census reproduced the recorded classes bit-exact — the
conventions are faithfully implemented; the CONVENTION ITSELF fails
on these arrangements. The exp-042 records stay FROZEN (tainted data
clearly labeled; never retro-edited); this lane produces the
corrected table alongside.

## F0 — the reproduction gate (BINDING)

Re-implement the exact sampling-free second-difference test myself,
with provenance to the orchestrator's README
(`audits/scratch-orch-l94verify/README.md`):

- For a continuous PWL f and a wall line (a,b,c) with on-box
  subsegments (corner-cut partition by the other recorded walls), a
  subsegment is FUNCTIONAL iff the second difference
  f(m+εn̂) + f(m−εn̂) − 2f(m) ≠ 0 at the subsegment midpoint m,
  n̂ = the wall's normal, ε an exact rational below half the nearest
  perpendicular crossing of another recorded wall (continuity forces
  the gradient jump parallel to n̂, so the test is exact — no
  sampling, no rep tables, no sliver conventions).
- Exact Fractions ONLY — no floats anywhere in the decision path.
- Nets rebuilt via the verified deterministic replay (census.py as
  library: train_mlp → rationalized_net → fix_output_bias → R.build),
  **mse byte-match asserted per net**, plus the frozen 1/256
  rationalization; the random control via census.py's registered
  exact rule (random_net(sizes, 7000+10·ai+si)).
- Wall inventories: the records' recorded lines (both censuses agree
  on them).

**F0 PASS CRITERION (binding)**: reproduce the orchestrator's
committed per-net results EXACTLY —

1. the 8/14 flat-rich set (fold-a0-s1, fold-a1-s0, fold-a2-s0,
   fold-a2-s2, pwl3-a0-s0, pwl3-a0-s1, pwl3-a2-s0, pwl3-a2-s2);
2. the control's true CK count 33/94 (per-net diffs matching
   ctl-battery.txt line for line);
3. fold-a0-s0's both-walls-CK-const sip-net verification;
4. the t14-battery.txt per-net lines (rec_stratum, W, truefunc,
   flat, npts, census-miss lists).

**F0 FALSIFIER**: ANY divergence from the reference standard ⟹ STOP,
investigate, record — never proceed on a divergent standard.

## L1 — the corrected class table

Per-wall TRUE classes for ALL 45 cohort nets (36 trained + 9
control), with the recorded class beside each (the full miss table,
stratified by miss direction):

- DEAD/NO-SEG → functional (CK-const or SHEAF);
- functional → DEAD;
- SHEAF ↔ CK-const (both directions);
- NO-SEG → OFFBOX (taxonomy-only relabels, listed separately).

Deliverable: `l138-trueclasses.json` in this lane directory
(per-net, per-wall: recorded class, TRUE class, TRUE jump values,
segment/sample counts).

## L2 — the stratum re-derivation

Re-derive every net's stratum from the TRUE classes per the prereg's
frozen stratum definitions (PREREGISTRATION-H008-EXP042.md):
collapsed (W=0); structural-in-pocket (W>0, all walls CK-const);
mixed; out-of-pocket (≥1 SHEAF wall); functional-affine (W>0,
nothing fires on-box — the registered implementation's stratum for
all-DEAD/NO-SEG/NO-SAMPLE).

Includes the pocket-flat analysis, implemented EXACTLY:

- a FLAT CELL = an arrangement cell whose affine piece has ZERO
  GRADIENT, decided by exact evaluation at cell interior points;
- the degeneracy pocket's definition per the prereg (the CK class:
  every functional wall CK-const).

**The load-bearing question**: do ANY sip flags change? The
recorded sip net fold-a0-s0 stands per the orchestrator's
verification. The open direction: a recorded-mixed/out-of-pocket net
whose TRUE classes are all-CK-const AND has a pocket flat cell.
Report every net's recorded-vs-TRUE stratum.

## L3 — the bar re-read

With the corrected data, re-read exactly as frozen, both-way, no
bar-shopping:

- **BAR-1**: sip fraction among non-collapsed T1∪T3 (recorded 1/14);
- **BAR-2**: T4 sip (recorded 0);
- **BAR-3**: control CK-wall fraction (expected TRUE 33/94 < 1/2 —
  re-read from my own table; recorded 19/94);
- falsifiers A/B/C;
- the descriptive datums the landing layers restated: per-task
  sheaf-net counts among non-collapsed nets (the λ132-corrected
  bump 3/7 / xor4 4/7 numbers are TAINTED by the SHEAF↔CK noise —
  re-measure), the collapsed counts, the learned-subset sip rate.

## L4 — the H019 descriptive re-derivation

Per-notion flat rates on the trained cohort under TRUE classes:

- concurrence-point (expected 8/14 — verify);
- constant-cell (12/14 per λ94 — verify);
- pocket-restricted (1/14);
- the three notions' disjointness on the cohort.

## Falsifiers (lane-level)

- **F0 divergence**: STOP + record (never proceed on a divergent
  standard).
- **ε-robustness KILL**: any net where my exact test disagrees with
  a direct full-f second-difference re-evaluation at a different ε.
- **Float KILL**: any float anywhere in the decision path.

## Discipline (binding)

Exact Fractions everywhere; never import probe_l92.py or
l78-fg-p1-verify2.py (stateful module-level execution); census.py
imported as a library (the registered replay/init machinery — NOT on
the forbidden list); read-only EXCEPT this lane directory, the H008
dated repair layer, and the experiment-dir REPAIR-NOTE.md; targeted
git add only (never git add -A); commit incrementally (prefix
"λ138 repair:"), push every commit (rejected push ⟹ fetch,
re-verify, push again). Minutes-scale compute, nice 19; the exp-039
sweep is HEAVY SERIAL — coexistence within policy, never touched.
Do NOT touch the λ94 report (the orchestrator adjudicates it) or
H019 (its correction layer lands separately — referenced as pending).
Exit only after committing the final report; partial states commit
honestly with a "PARTIAL" marker.

---

## DATED LAYER 2026-11-22 — F0 PASS (the reproduction gate)

**F0 PASSED — 0 failures** (`l138_battery.py`, 1.6 s wall for all 45
nets, nice 19; `l138-battery-results.json` in this directory):

1. **t14-battery.txt reproduced exactly**: every T1∪T3 per-net line —
   rec_stratum, W, truefunc, flat, npts, census-miss list — byte-equal
   on all 18 non-collapsed T1∪T3 nets.
2. **ctl-battery.txt reproduced exactly**: every control per-net
   rec_CK/true_CK/diffs line and the totals 94 walls / rec_CK 19 /
   true_CK 33.
3. **The 8/14 flat-rich set**: fold-a0-s1, fold-a1-s0, fold-a2-s0,
   fold-a2-s2, pwl3-a0-s0, pwl3-a0-s1, pwl3-a2-s0, pwl3-a2-s2 —
   exactly the pinned set, no more, no fewer.
4. **fold-a0-s0 sip verification**: both walls TRUE CK-const ✓.
5. **mse byte-match**: asserted per trained net (deterministic replay
   + frozen 1/256 rationalization); control seeds per the registered
   rule; certified-box M values match λ94 stage-1's recorded M for
   all 33 nets it covered.
6. **ε-robustness falsifier PASSED**: the full battery re-run at
   ε = crossing/8 gives IDENTICAL classes on all 45 nets (and
   re-passes every t14/ctl check); λ = sd/(ε(a²+b²)) is
   ε-independent within a cell, as the README claims.
7. **No floats in the decision path** — λ, sd, ε, all geometry in
   exact Fractions; floats only in the mse replay assertion.

### Reconstruction decisions (MODEL S, recorded honestly)

The orchestrator's battery script is NOT committed — only its README
semantics and its two outputs. Two underdetermined points had to be
reverse-engineered from the committed files; both are recorded here
with their evidence:

- **CK-const aggregation is FIRED-ONLY** (README, line: "CK-const ⟺
  all fired subsegments share one jump value; SHEAF ⟺ ≥2 distinct"):
  dead subsegments do NOT break constancy. Evidence beyond the README
  text: ctl-battery's 4 SHEAF→CK-const diffs are zero-and-nonzero
  walls (e.g. rnd-a0-s1 w4: one fired stretch, λ = 59/192, dead
  elsewhere) — any all-sampled aggregation would read them SHEAF.
- **The t14 census-miss list reports LIVE-STATUS FLIPS only**
  (not-live {DEAD, NO-SEG, NO-SAMPLE} ↔ live {CK-const, SHEAF,
  OFFBOX}); live→live relabels are NOT listed. Evidence: 8 T1∪T3
  walls recorded SHEAF whose fired-only TRUE class is CK-const
  (pwl3-a0-s0 w2–w3, pwl3-a0-s1 w0–w1, fold-a0-s1 w2, fold-a2-s2
  w5/w6/w9 — all zero-and-nonzero, single fired λ) are ABSENT from
  t14-battery.txt. This also resolves the fold-a2-s0 wall 3
  milestone: its fired jump (λ = 10005/65536) matches the recorded
  census jump exactly, validating the second-difference test; its
  fired-only class CK-const is a live→live relabel against the
  recorded SHEAF, hence unlisted.
- **ctl-battery's diffs list CK-STATUS flips only** (its purpose is
  BAR-3): NO-SEG→OFFBOX relabels are CK-irrelevant and absent from
  the committed file. The F0 ctl comparison therefore filters my
  full miss list down to CK-status changes.
- **OFFBOX semantics (uniform)**: a wall with no ±4 on-box segment
  is tested along its certified-box segment with the same exact
  second-difference test (the recorded wall inventory is certified
  complete there; the ε-neighborhood is capped to stay inside the
  box, which is strictly safer and exactness-preserving): fires →
  OFFBOX; never fires → NO-SEG (a not-live relabel agreeing with the
  recorded bucket). This reproduces t14's 6 OFFBOX lines exactly
  (fold-a2-s1 w0/w1/w3, pwl3-a0-s2 w0, pwl3-a1-s1 w1, pwl3-a2-s0
  w0). Honest caveat: the committed ctl output cannot discriminate
  "the ctl script did not explore beyond ±4" from "it explored but
  reported CK-flips only"; I adopt the uniform exploration for the
  L1 table (both readings agree on every BAR-3-relevant number —
  true_CK = 33 either way, since OFFBOX/NO-SEG walls never count as
  CK).

### Erratum-corrected counts (orchestrator erratum 2026-11-21 late night) — CONFIRMED

My full-miss-table aggregates reproduce the corrected prose counts
exactly (the frozen skeleton above carries the pre-erratum prompt
numbers 13/3/…; the committed battery files + erratum are the
reference, per the orchestrator's instruction):

- **20** DEAD/NO-SEG→CK-const walls on the T1∪T3 non-collapsed
  cohort (12 DEAD + 8 NO-SEG); 13 is indeed the CONTROL's count
  (11 NO-SEG + 2 DEAD) ✓;
- **7** control SHEAF↔CK-const confusions (4 SHEAF→CK + 3 CK→SHEAF)
  ✓;
- **10** fully-sampled DEAD/NO-SEG→CK-const instances on T1∪T3
  (n_sampled = n_segs > 0), incl. fold-a1-s0 wall 3 (2/2); wall 4 is
  3/2 — the left-unsegmented failure mode ✓.

### Other per-cohort aggregates (for the L1 layer)

Full 45-net miss table (all disagreements, pre-listing-filters):
trained cohort: 1 CK-const→DEAD (fold-a1-s2 w7), 15 DEAD→CK-const,
15 NO-SEG→CK-const, 1 NO-SEG→SHEAF, 20 NO-SEG→OFFBOX, 41 live→live
relabels (39 SHEAF→CK-const, 2 CK-const→SHEAF), 12 not-live→not-live
relabels; control: 2 DEAD→CK-const, 11 NO-SEG→CK-const, 46
NO-SEG→OFFBOX, 7 live→live (the 4+3 SHEAF↔CK above), 7
not-live→not-live. The corrected per-net, per-wall table is in
`l138-battery-results.json` (L1 formats it as
`l138-trueclasses.json`).

**Next: L1 (corrected class table) → L2 (stratum re-derivation,
the load-bearing sip question) → L3 (bar re-read) → L4 (H019
descriptive re-derivation) → deliverables.**

---

## DATED LAYER 2026-11-22 — L1 (the corrected class table)

`l138-trueclasses.json` written (per-net, per-wall: line, recorded
class, TRUE class, exact TRUE fired jump values, recorded
n_segs/n_sampled, miss direction; full miss table stratified per the
L1 spec). Aggregates over all 45 nets (36 trained + 9 control):

| miss direction | T1∪T3 | T4 (bump/xor4) | ctl | total |
|---|---|---|---|---|
| not-live → functional | 20 | 11 | 13 | 44 |
| functional → not-live | 1 | 0 | 0 | 1 |
| live→live (SHEAF↔CK) | 8 | 33 | 7 | 48 |
| taxonomy-only: NO-SEG→OFFBOX | 6 | 14 | 46 | 66 |
| taxonomy-only: not-live→not-live | 4 | 8 | 7 | 19 |

- The 20 T1∪T3 and 13 ctl not-live→CK-const counts match the
  orchestrator erratum exactly (12 DEAD + 8 NO-SEG on T1∪T3; 11
  NO-SEG + 2 DEAD on ctl). The single functional→not-live case is
  fold-a1-s2 wall 7 (recorded CK-const, truly DEAD).
- The 8 T1∪T3 live→live relabels are the zero-and-nonzero walls
  recorded SHEAF whose fired-only TRUE class is CK-const (all
  single-fired-λ; see the F0 layer). The 33 T4 live→live relabels
  are the same shape on bump/xor4 — the λ132-corrected per-task
  sheaf-net counts are re-measured in L3.
- OFFBOX walls (66 across the cohort; live kink lines with no ±4
  census-box segment) are functionally real but touch no
  prereg-barred quantity on the census box; they are excluded from
  CK/SHEAF-flavored statistics by construction (a wall is OFFBOX
  only when it has no ±4 segment).

---

## DATED LAYER 2026-11-22 — L2 (stratum re-derivation; THE LOAD-BEARING ANSWER)

`l138-strata.json` written (`l138_l2_strata.py`: the registered
`net_stratum` rule applied VERBATIM to the TRUE classes; exact
flat-cell analysis, never the rep pattern table).

**Box note (recorded honestly)**: the exp-042 census's own box is
±2 (`run_exp042.py` LO/HI), so the RECORDED wall classes are ±2-box
classes; the battery's TRUE classes are ±4-box classes (the matched
comparators' box, per the battery README §5). The recorded-vs-TRUE
stratum comparison below is deliberately cross-box — exactly the
comparison the orchestrator's battery made.

### THE SIP FLAGS CHANGE — one T1∪T3 net flips to structural-in-pocket

- **fold-a2-s2: out-of-pocket → structural-in-pocket.** All 10
  walls are TRUE CK-const: the 3 recorded-SHEAF walls (w5/w6/w9)
  are zero-and-nonzero walls whose fired subsegments share one jump
  (the README's fired-only rule), and the 5 recorded
  NO-SEG/DEAD walls (w0/w1/w4/w7/w8) are the under-detected CK
  walls. The net HAS exact pocket flat cells (5 zero-gradient cells
  on the ±2 box; 26 on ±4) — it satisfies the full in-pocket
  condition, not merely the wall-class letter.
- **fold-a0-s0 stands** as recorded sip (both walls CK-const,
  orchestrator-verified).
- **xor4-a0-s0 (T2, descriptive): out-of-pocket → sip** (all 4
  walls TRUE CK-const; 4 flat cells on ±2).
- Control: **no sip net under either reading** (rnd-a0-s2
  functional-affine → mixed; rnd-a2-s1 mixed → out-of-pocket).

Other stratum changes: xor4-a0-s1 out-of-pocket → mixed;
bump-a0-s2 functional-affine → out-of-pocket (a TRUE SHEAF wall the
census missed).

**OFFBOX reading (honesty note)**: reading A (on-box — OFFBOX
walls are inert on the census box; the faithful mirror of the
implementation's "nothing fires on-box" comment) is primary. Reading
B (strict battery labels) differs ONLY on 5 all-inert nets with
OFFBOX walls (pwl3-a1-s1, xor4-a1-s1, fold-a2-s1, bump-a1-s2,
rnd-a0-s0: A=functional-affine, B=mixed); no sip or out-of-pocket
flag differs between readings, and every barred quantity below is
reading-invariant.

### Bars pre-read (full re-read in L3)

- **BAR-1**: T1∪T3 sip fraction 1/14 → **2/14** (fold-a0-s0 +
  fold-a2-s2). Still far below the ≥ 2/3 bar → BAR-1 still FAILS;
  the honest negative stands (H008 stays parked).
- **BAR-2**: 2/14 > T4's 0/7 (no all-CK bump net) → still HOLDS,
  now with a wider gap.
- **BAR-3**: 33/94 < 1/2 → HOLDS unchanged.
- Falsifiers A/B/C: all unchanged (A: 2/14 > control 0; B: T4 0 ≠
  2/14; C: BAR-3 holds).

### Exact flat-cell analysis + λ94 z1 cross-check

Flat cells (zero-gradient arrangement cells, vertical-slab
decomposition, dedup by sign pattern — λ94's convention — but the
gradient decided by EXACT f evaluation, never the pattern table):
my z1 counts match λ94's `z1_box2`/`z1_box4` on **every one of the
33 nets λ94 covered — zero mismatches**. λ94's constant-cell data is
exact (its numbers stand; the taint was confined to the wall-class
route). Collapsed nets: 1 flat cell iff f is constant — none are.

---

## DATED LAYER 2026-11-22 — L3 (bar re-read) + L4 (H019 descriptive re-derivation)

`l138-bars-l34.json` (`l138_l3_l4_bars.py`; reads only F0-passed
data; BAR-3 reported under both CK conventions).

### L3 — the bars, re-read exactly as frozen

- **BAR-1 (pocket-pull)**: T1∪T3 sip fraction **2/14** (fold-a0-s0,
  fold-a2-s2; recorded 1/14). Still far below the ≥ 2/3 bar →
  **BAR-1 still FAILS**; the honest negative stands, H008 stays
  parked. (2/14 > control 0/9 ✓ — the sub-condition holds.)
- **BAR-2 (teacher differentiation)**: 2/14 > T4's 0/7 (no
  all-CK-const bump net) → **HOLDS**, with a wider margin than the
  recorded 1/14 > 0/7.
- **BAR-3 (prior-baseline sanity)**: control CK-wall fraction —
  recorded 19/94; **TRUE 33/94** (the battery's fired-only rule);
  census-strict alternative (all-sampled-equal on the exact
  subsegments) **23/94**. Both conventions < 1/2 → **BAR-3 HOLDS,
  convention-robust** (thinner margin than recorded, as the
  orchestrator's README already noted).
- **Falsifiers A/B/C**: A false (2/14 > 0/9), B false (0/7 ≠
  2/14), C false (BAR-3 holds) — all unchanged.
- **Descriptives** (non-collapsed, ≥1 TRUE SHEAF wall): pwl3 2/6,
  fold 1/8, bump **4/7**, xor4 **2/7**, control 3/9. The
  λ132-corrected numbers (bump 3/7, xor4 4/7) were TAINTED by the
  SHEAF↔CK noise: under TRUE classes bump-a0-s2 joins the bump
  sheaf nets (+1) and xor4-a0-s1, xor4-a1-s2, xor4-a2-s1 leave the
  xor4 count (−2). Collapsed counts unchanged {pwl3 3, xor4 2,
  fold 1, bump 2}.
- **Learned subset** (final_mse < 0.1, T1∪T3): 10 nets, sip
  **2/10** (fold-a0-s0, fold-a2-s2; recorded 1/10).

### L4 — the H019 per-notion flat rates under TRUE classes

Pool: the 14 non-collapsed T1∪T3 nets.

- **Concurrence-point flats: 8/14** — the same 8-net set as λ94's
  stage-1 and the orchestrator's battery (a third independent
  route; unchanged).
- **Constant-cell flats: 12/14** — confirmed EXACTLY (the two
  z1_box2=0 nets are pwl3-a0-s0 and pwl3-a0-s1, as λ94 reported;
  my exact flat-cell counts match λ94's everywhere).
- **Pocket-restricted (the sip measure): 2/14** — recorded 1/14
  (fold-a0-s0); under TRUE classes fold-a2-s2 joins (all-CK-const
  walls AND exact pocket flat cells).
- **Disjointness**: the recorded story ("the sip net cannot concur
  by construction") no longer holds universally — fold-a2-s2 is in
  ALL THREE notions simultaneously (6 concurrence flats, 5 flat
  cells on ±2, sip). fold-a0-s0 remains concurrence-free (2 walls)
  but is constant-cell. The H019 landing layer's correction is
  REFERENCED AS PENDING (not written here — separate lane, per the
  mandate).

---

## DATED LAYER 2026-11-22 — FINAL VERDICT + deliverables landed

**F0**: PASSED (0 failures; battery reproduced the committed
reference standard exactly; ε-variant passed; no floats). The
reference standard was never diverged from.

**L1**: corrected per-wall class table for all 45 nets delivered
(`l138-trueclasses.json`); erratum counts (20 / 7 / 10) reproduced
exactly.

**L2 (load-bearing)**: YES — one T1∪T3 sip flag changes:
**fold-a2-s2, out-of-pocket → structural-in-pocket** (all-CK-const
walls + exact pocket flat cells). fold-a0-s0 stands. xor4-a0-s0
(T2, descriptive) also becomes sip. Control has no sip net under
either OFFBOX reading. Every barred quantity is
reading-invariant.

**L3**: BAR-1 2/14 — STILL FAILS (H008 stays parked; the honest
negative stands). BAR-2 2/14 > 0/7 — HOLDS. BAR-3 33/94
(battery-rule) / 23/94 (census-strict) — HOLDS,
convention-robust. Falsifiers A/B/C: none trigger (unchanged).

**L4**: concurrence-point 8/14 unchanged; constant-cell 12/14
confirmed exactly; pocket-restricted 1/14 → 2/14; fold-a2-s2
overlaps all three notions (H019 correction referenced as
pending — its own lane, per the mandate).

**Honest verdict**: the repair CONFIRMS the orchestrator's
adjudication end-to-end and closes the open L2 question with a
genuine change — the pocket-pull story's numerator doubles
(1/14 → 2/14) but the preregistered verdicts are UNCHANGED
(BAR-1's ≥ 2/3 bar was never close). The defect's material
consequences are confined to: the sip membership of fold-a2-s2,
the sheaf-net descriptive counts (bump 4/7, xor4 2/7), the
learned-subset sip rate (2/10), BAR-3's margin (19/94 → 33/94,
still < 1/2; 23/94 under the census-strict alternative), and
H019's pending notion-overlap correction. The λ132 sheaf counts
and the H019 pocket-restricted rate are the only numbers that
move in a direction that matters to downstream claims; both are
recorded here and propagated by pointer (not retro-edit).

**Provenance notes (recorded, not gate-relevant)**: the frozen
skeleton's defect paragraph carries the pre-erratum prompt counts
(13 / "walls 3–4" / 3); the orchestrator's dated erratum (20 /
wall-3-only / 7) and the committed battery files are the
reference, and this lane's aggregates reproduce them exactly.
The orchestrator's battery script itself is not committed — its
two underdetermined semantics points (the OFFBOX exploration and
the miss-listing filters) were reverse-engineered from the
committed outputs and are documented with evidence in the F0
layer above.

**Deliverables landed**: this report (all dated layers);
`l138_battery.py` + `l138-battery-results.json` (F0);
`l138_l1_table.py` + `l138-trueclasses.json` (L1);
`l138_l2_strata.py` + `l138-strata.json` (L2);
`l138_l3_l4_bars.py` + `l138-bars-l34.json` (L3/L4);
H008 dated repair layer (APPEND-ONLY, landed);
`experiments/exp-042-h008-pocket-tilt/REPAIR-NOTE.md` (pointer
note; the frozen records untouched). The λ94 report and H019 were
NOT touched, per the mandate.

**λ138 EXIT: repair complete.**






---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (late night): ACCEPT — the repair's load-bearing claims re-verified first-hand by the orchestrator's own independent exact route; ONE T1∪T3 sip flag flips exactly as reported; the frozen bars re-read correctly; the sheaf re-counts spot-verified; the orchestrator's own verification-battery bug (a line-convention mirror error) caught and fixed mid-adjudication — recorded honestly

The first-hand battery (the orchestrator's own exact second-difference
route, wall lines read under the census's a·x + b·y + c = 0
convention — see the bug note below):

1. **F0 CONFIRMED**: λ138's battery reproduces the committed
   reference standard (t14/ctl line-for-line). The orchestrator's
   own independent classification of the decisive nets agrees with
   λ138's table per wall, with matching jump values modulo the
   documented lam convention (λ138's lam = sd/(eps·n2) = 2× the
   orchestrator's D/(2·eps·n2); e.g. fold-a2-s2 wall 0:
   λ138 −80183/65536 ≡ orchestrator −80183/131072).
2. **THE SIP FLIP CONFIRMED**: fold-a2-s2 — all 10 walls truly
   CK-const (orchestrator-recomputed per wall); under the frozen
   stratum definition (W > 0, all walls CK-const) its stratum is
   structural-in-pocket. THE NON-FLIPS confirmed: fold-a0-s1
   (walls 0,1 truly SHEAF — two distinct jump values each) and
   pwl3-a0-s1 (wall 2 truly SHEAF) stay out-of-pocket. The W>0
   candidates were enumerable from the orchestrator's own
   committed battery (the all-functional W = truefunc nets:
   fold-a0-s0, fold-a0-s1, fold-a2-s2, pwl3-a0-s1 — exactly the
   four the flip question reduces to), so the flip set is CLOSED
   under two independent enumerations. fold-a0-s0's standing sip
   re-verified (both walls CK-const).
3. **BAR-1 = 2/14, STILL FAILS — the frozen text verified
   verbatim**: BAR-1 requires sip fraction ≥ 2/3 AND > the
   control's (0/9). 2/14 ≈ 0.143 fails the ≥ 2/3 leg; the verdict
   rule ("pocket-pull CONFIRMED iff BAR-1 ∧ BAR-2 ∧ BAR-3; any
   other combination = the honest mixture") is UNCHANGED: H008
   stays parked with the negative-leaning mixture, now at
   2/14. BAR-2 (2/14 > T4's 0/7) holds, wider. BAR-3 holds
   convention-robust (33/94 battery-rule; 23/94 census-strict;
   both < 1/2).
4. **The sheaf re-counts spot-verified on the orchestrator's own
   route**: bump-a1-s0 (3 truly-SHEAF walls) and xor4-a0-s2 (1)
   are sheaf-nets; bump-a0-s0 is collapsed (W=0, excluded). The
   full per-task joins (bump 4/7, xor4 2/7, fold 1/8, pwl3 2/6)
   reproduce from λ138's committed L1 table.
5. **The flat-cell analysis**: fold-a2-s2 has 5 exact flat cells
   on ±2 per λ138's pattern-exact enumeration (17 cells); the
   orchestrator's coarse grid probe finds the 2 largest (both
   f ≡ −109/128) and cannot refute the thin 3 (a 1/32-step
   grid misses sub-grid cells) — CONSISTENT; the flat-RICH fact
   is independently verified. xor4-a0-s0: 4 flat cells; the
   standing sip net fold-a0-s0: 1 — matching λ138's table.
6. **The H019 per-notion descriptives**: concurrence-point 8/14
   (three independent routes now), constant-cell 12/14 (λ94's z1
   + λ138 agree on every covered net), pocket-restricted
   1/14 → 2/14 (fold-a2-s2 joins; verified in the load-bearing
   part).

**THE ORCHESTRATOR'S OWN BUG (recorded — the instrument lesson,
now the 9th instance of the prose/instrument failure species)**:
the orchestrator's first verification pass today classified all
of fold-a2-s2's walls DEAD — because it read the recorded wall
lines as a·x + b·y = c instead of the census's actual
a·x + b·y + c = 0 convention, testing the ORIGIN-REFLECTED line
(not a kink line at all) for every wall. Caught by the collision
with two agreeing implementations (the committed battery + λ138's
F0), fixed, and the corrected route then CONFIRMED λ138 in full.
Lesson (binding, extends the stale-file lesson): when
re-deriving from stored records, pin the GEOMETRY CONVENTION from
the emission code (clip_endpoints/eps_at), never from memory.

**Registrable outputs** (now AUTHORITY, two routes): (i) H008's
BAR-1 measured value 1/14 → **2/14** (still fails; verdict
unchanged); (ii) the sip set under true classes: {fold-a0-s0,
fold-a2-s2} on T1∪T3, xor4-a0-s0 on T2 (descriptive); (iii) the
descriptive sheaf-net counts under true classes: **bump 4/7,
xor4 2/7** (superseding λ132's tainted 3/7 and 4/7 — λ132's
erratum stands as bookkeeping; these are the authoritative
numbers); (iv) H019's pocket-restricted notion 1/14 → 2/14, and
fold-a2-s2 sits in all three flat notions at once; (v) the
exp-042 census class columns are now SUPERSEDED by
l138-trueclasses.json for every downstream use.

λ138 is COMPLETE — an exemplary repair lane: F0 gate honored, the
load-bearing question answered with a closed enumeration, both
conventions (battery-rule and census-strict) reported to avoid
convention-shopping, and the mandate boundaries (H019, the λ94
report) respected exactly.
