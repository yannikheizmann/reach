# λ205 (unit 221) — W15-F REALIZATION-EXTENDED: the λ194 zero-bias-locus enter/leave structure and realization rigidity across the architecture-family boundary

- **Status**: PREREGISTRATION SKELETON — committed FIRST per the
  write-first mandate, BEFORE any implementation or measurement, and
  PUSHED before the registered run. The governing text is the
  wave-15 register's **A4 RE-DRAFT** (audits/lambda197-wave15-
  register/report.md §A4, landed with commit 0d3fe4b — the amendment
  GOVERNS; the register §2's original W15-F text is SUPERSEDED and is
  transcribed at §1a below for the record, never fired). PROVISIONAL
  (§28 two-hands regime) until the orchestrator's first-hand
  adjudication.
- **Fired**: 2026-11-22 (stamp rule: composed at clock-read
  "Sun Nov 22 08:23:28 CET 2026", copied verbatim), by the
  orchestrator per the amended register's disposition (W15-F fires as
  slots free, after W15-E's λ204/220 close; the register §3's original
  W15-F label λ203/219 superseded TWICE — first by the renumbering
  amendment → λ204/220, then by RENUMBERING AMENDMENT 2 → **λ205/221,
  which GOVERNS**; both superseded label sets carried here per the
  renumbering amendments' both-label-sets rule). Minutes-class,
  write-first, **≤ 5 CPU-min ceiling (all stages incl. the wrapper
  re-run)**, nice 19.
- **Ledger**: this lane consumes **λ205 / unit 221** (205+16=221 ✓).
  Marker read FIRST-HAND this session at the CRITIC-PROTOCOL tail
  (knowledge/CRITIC-PROTOCOL.md, the l.7095 block): **NEXT FREE:
  λ205 / unit 221**, whose NOTE AT THIS MARKER pre-instructs THIS close
  verbatim ("λ205/221 is the held label of the W15-F
  REALIZATION-EXTENDED lane … it consumes λ205/221 at its own close
  per its own declared plan"). **RACE GUARD (the firing prompt's own,
  binding): the W15-G EQ-TERM DISCIPLINE TABLE lane (λ206/unit 222)
  fires CONCURRENTLY with this lane** — its skeleton is on the wall
  (97c32dc, which itself recorded "tail at opening NEXT FREE
  λ205/221 (W15-F in flight, files never opened)"); THIS lane holds
  λ205/221, THAT lane holds λ206/222; queue order preserved by
  pre-assignment; this lane NEVER opens the W15-G lane's files
  (audits/lambda206-*/ — existence read at the ledger tail + git log
  only, never depended on, never screened against as if free) and
  NEVER consumes λ206/222. At every commit the tail is RE-READ; if
  NEXT FREE reads anything other than λ205/221 at the close, the
  discrepancy is recorded as a dated note and the PRE-ASSIGNED label
  λ205/221 is used (never the concurrent lane's).

---

## 0. THE GOVERNING TEXT (register §A4, commit 0d3fe4b, VERBATIM)

> ## A4 — W15-F RE-DRAFTED (K5: census-scale bands on a 32-size probe —
> the "stable" clause could never fire; K6: the "0 ⇒ non-rigidity
> persists" gloss INVERTED λ194's adjudicated 0/32 = RIGID semantics;
> S6: the site-class rider missing)
>
> **The amended object (two SEPARATE legs, the conflated sub-experiments split):**
> - **LEG A — the matched-scale census (binding):** λ194's P1–P3 design
>   transferred to ONE neighboring (non-frozen) family pinned at
>   freeze: the same grid-pair structure, N = 1000 ids/cell,
>   enter/leave totals vs the bands [1112, 1854] / [1510, 2516] (now at
>   MATCHED census scale — both-way attainable; cost precedent λ194's
>   grid_census leg 3.92 CPU-s).
> - **LEG B — the 32-realization probe (report-only, the gloss
>   CORRECTED):** 32 single-entry walk-variants on the neighboring
>   family's host — **0 realized ⇒ rigidity EXTENDS across the family
>   boundary; ≥ 1 ⇒ rigidity is family-scoped (discovery)** (the
>   amended gloss matches λ194's adjudicated semantics; the original
>   "0 ⇒ non-rigidity persists" was backwards under every parsing).
> **Rider:** the SITE-CLASS rider (the W13-C kink-site L2 datum and the
> combo-site L1 datum are DISTINCT site classes — stated on every
> restatement) — ADDED (S6).
> **Pre-check (amended):** LEG A's statistic (enter/leave totals) is
> PRODUCIBLE by the declared census at the declared size (the λ194
> P1–P3 machinery at N=1000/cell — the scale match verified); both band
> outcomes attainable at census scale. **PASSES.** **N2 noted:** the
> enter band is rounded OUT, the leave band rounded IN — the §4
> "rounded out" gloss half-wrong, corrected here, immaterial to
> verdicts.

## 0a. The superseded original (register §2 W15-F, for the record only)

> ### W15-F — REALIZATION-EXTENDED · ≤ 5 CPU-min
>
> **The object (VERBATIM):** Extend λ194's realization probe outside
> the frozen family — run the same 32-realization probe on one
> neighboring (non-frozen) family and test whether the b2-locus
> enter/leave structure (enter 1483 / leave 2013) is stable across the
> family boundary, with the rigid count reported both-ways-informative.
>
> **Bars (FROZEN; the [DRAFT-PROPOSAL] bands CONFIRMED at freeze):**
> Probe size 32 (matching λ194's adjudicated probe for comparability);
> one neighboring family, pinned at freeze from the λ194 artifact's
> family neighborhood. **Bar: enter ∈ [1112, 1854] AND leave ∈
> [1510, 2516]** (each = the adjudicated value ± 25%, rounded out) ⇒
> the locus structure is stable across the family boundary; outside
> either band ⇒ persistence falsified. **Rigid count: report-only,
> both outcomes informative** (0 ⇒ non-rigidity persists; ≥ 1 ⇒
> rigidity is family-scoped — discovery); NOT a pass/fail clause
> (in-family 0/32 answers nothing about the outside).

SUPERSEDED by §0: the original conflated the 32-probe with
census-scale bands (K5 — the "stable" clause could never fire on a
32-size probe) and its realization gloss was inverted (K6 — corrected
at §0; the corrected gloss GOVERNS LEG B). The bands themselves were
CONFIRMED by the orchestrator at the register §4
("([1112, 1854] / [1510, 2516], rounded out from the adjudicated
anchors)") and are UNCHANGED by the amendment.

## 1. THE λ194 SUBSTRATE (read IN FULL first-hand this session,
## at source + at the machine record)

The frozen λ194 record (audits/lambda194-zero-bias-census/, ADJUDICATED
ACCEPT at 7c7fa3d + the critic-cycle amendment e02a4b2, the
A-KILL-1 corrected denominator GOVERNS) was read first-hand IN FULL:
report.md (838 lines, including §4 P1–P6, §12 the dated results
layer, the adjudication layer, and the dated amendment),
l194_executor.py (3,058 lines, all λ194 additions read at source),
results-l194.json (re-verified this session: enter_total 1483 /
leave_total 2013; per-arch a0 568/741, a1 452/642, a2 463/630; the
a1 transition rows 88/279/160/473, 50/198/153/599, 38/165/139/658;
lam_rho_violations_total 0; member_without_b2zero_total 0; the a1
cell columns member 367/248/203/177, c1-stratum 951/666/571/498,
c2-alloff 476/328/273/248; REALIZATION n_walk_variants 32,
n_realized_l2_flip 0, n_realized_stratum 0, host_baseline_ok true;
record sha256 cca070bc648e10948261794451f8d513db5e030531d851ee2cfb
6cbd54b3f421; executor sha256 6cf1d27fcfb949ae13064faeff29d120a062721
3cbfb6f949e827a9ed3c14882 — computed first-hand this session).

The λ194 machinery this lane reuses (the pinned instrument, F1
byte-copy idiom): `c7_grid_census` (the λ186 doors C1/C2/C4),
`l194_classify_hits` (the stratum signature: λ=ρ exactly ∧ s = the
single-bit state {i} ∧ b2[k] = 0; the λ=ρ identity machine-checked on
every stratum hit), `l194_census_cell` (one census cell: a FRESH
lgc-style stream per (grid × arch) cell, ids 1..N, the λ92
build_params draw idiom extended to the arch shape — W1 rows, b1, W2
rows, b2, outw), `GRIDS` (the λ181 rider's four value grids VERBATIM:
5-int `F(next(g) % 5 - 2)`, 7-quarter `F(next(g) % 7 - 3, 4)`, 9-int
`F(next(g) % 9 - 4)`, 11-int `F(next(g) % 11 - 5)`), the P1 pairing
(same stream position, same draw shape, different value mapping — the
enter/leave axis's pairing convention), `l194_perturb` /
`l194_walk_variants` / `l194_post_rebuild` / `l194_realization_flags`
/ `l194_obstruction` (the P5 realization probe: the pinned
post-rebuild sequence R.build → fix_output_bias → walls → masked
forms → walk → fit → glue, attributed via the PINNED λ176 module's
attribute_pair importlib-direct), and the wrapper pattern.

**The λ194 anchors (GOVERNING L0 pins, adjudicated):** enter 1483 /
leave 2013 — these are **THREE-ARCH TOTALS** (a0 568/741 + a1 452/642
+ a2 463/630; the sums re-verified first-hand this session at
results-l194.json bars.BAR-STRATUM-CONVENTIONAL, and against the
per-arch transition rows: 198+188+182 = 568 ✓, 160+153+139 = 452 ✓,
160+154+149 = 463 ✓, 281+253+207 = 741 ✓, 279+198+165 = 642 ✓,
283+183+164 = 630 ✓, grand totals 1483/2013 ✓). Bands: enter
[1112, 1854] = [floor(0.75·1483), ceil(1.25·1483)] (1112.25 → 1112;
1853.75 → 1854 — rounded OUT both ends); leave [1510, 2516] =
[ceil(0.75·2013), floor(1.25·2013)] (1509.75 → 1510; 2516.25 → 2516 —
rounded IN both ends) — the A4 N2 note VERIFIED at source, immaterial
to verdicts.

**Riders (BINDING, restated on every restatement of this lane's
objects):**
1. **The SITE-CLASS rider (S6, ADDED by A4, binding on every
   restatement):** the W13-C kink-site L2 datum and the combo-site L1
   datum are DISTINCT site classes. This lane's doors and realization
   probe live ENTIRELY in the combo-site class's machinery (the
   λ186 C1/C2 doors at COMBO pair sites); the kink-site datum is
   never mixed in, never re-measured here, carried as context only.
2. **λ=ρ structural with 0 violations on 8,933 stratum-C1 hits
   across the 12 census cells** (λ194's critic-corrected denominator,
   the A-KILL-1 amendment e02a4b2 — GOVERNS over the adjudication
   layer's non-tracing 3,662 figure; restated).
3. **Membership = the b2[k]=0 codim-1 locus** (λ194's adjudicated
   graded structure: member_without_b2zero = 0 in all 12 cells;
   membership tracks 1−(1−1/|grid|)^h2; restated).
4. **Identity-grade ≠ cost-grade** (λ190; no claim in this lane is an
   identity claim).
5. **f226537 never-structural-identity** (byte-identity claims
   against pinned files only; byte-distinct-under-a-convention the
   strongest claim anywhere).
6. **λ187 no-general-statement** (every claim frame-scoped; AT THIS
   SAMPLE riders carried on the census/probe reads).
7. **Per-cell/per-net counts only** (no pooled count read gates
   anything; enter/leave are per-id transition counts per cell pair,
   never pooled-grid statistics).

## 2. THE PIN: the neighboring (non-frozen) family

**PINNED AT FREEZE: a1 = [2, 3, 2, 1]** — the first NON-FROZEN member
of the λ194 artifact's family neighborhood.

**Provenance, stated numerically (the TRAP's demanded statement):**
the λ194 artifact's family neighborhood is the census.py ARCHS trio
pinned at the λ194 executor's own load-time assert
(l194_executor.py l.326: `assert L173.ARCHS ==
[[2, 2, 3, 1], [2, 3, 2, 1], [2, 4, 2, 1]]` — read first-hand at
source this session). The FROZEN family (λ194 P5's realization-probe
family) is **a0 = [2,2,3,1]** (the fold-a0 family; λ194 P5: "the
frozen architecture family = [2,2,3,1]", the host fold-a0-s1). The
neighborhood therefore contains exactly TWO non-frozen neighbors:
**a1 = [2,3,2,1]** (h1=3, h2=2) and **a2 = [2,4,2,1]** (h1=4, h2=2).
The pin a1 is chosen over a2 by three recorded grounds: (i) a1 is the
FIRST non-frozen member of the pinned trio (canonical order — the
least arbitrary pin available in the neighborhood); (ii) a1 already
carries an adjudicated synthetic-stratum presence in the record
lineage (the λ186 designed witness is a [2,3,2,1] synthetic — the F2
positive control, results-l186-witness.json sha cdace10c…); (iii)
a1's census columns exist in the frozen λ194 record (enter 452 /
leave 642), which makes the λ194-verbatim control leg BYTE-VERIFIABLE
(the pipeline control, §4 LEG-0) — an a2 pin would share ground (iii)
but not (i) or (ii). The pinned family's λ194 census column (the
control target): members 367/248/203/177, b2zero 372/249/203/178,
c1-stratum 951/666/571/498, c2-alloff 476/328/273/248, transitions
per pair (stay_in/leave/enter/stay_out) 88/279/160/473 →
50/198/153/599 → 38/165/139/658, enter 452 / leave 642, 0 λ=ρ
violations.

## 3. THE FREEZE-TIME SCALE VERIFICATION (the A6 duty discharged
## FIRST-HAND — THE CENTRAL FINDING OF THIS SKELETON, recorded never
## silent BEFORE any run)

The A6 template line (BINDING on every firing-prompt freeze): *"the
clause's statistic is PRODUCIBLE by the declared probe at the declared
size/ceiling, and each conjunct's cell set is NONEMPTY ON THE PINNED
ARTIFACT."* The firing prompt's pre-check adds: *"the scale match
verified at freeze; both band outcomes attainable at census scale."*
Discharged at freeze, first-hand, per clause:

- **PRODUCIBLE at the declared size: YES.** The enter/leave totals are
  PRODUCIBLE by the declared census at N=1000 ids/cell — the λ194
  P1–P3 machinery (byte-copied, §6) measures them directly on the
  pinned a1 family (4 cells: {5-int, 7-quarter, 9-int, 11-int} × a1;
  3 consecutive grid pairs; per-id membership transitions under the
  P1 same-stream-position pairing; N=1000 ids per cell).
- **Cell sets NONEMPTY ON THE PINNED ARTIFACT: YES.** Every conjunct's
  cell set is nonempty: the pinned family's 4 census cells and 3 grid
  pairs exist and are populated (the frozen λ194 a1 column: 367–177
  members, 139–160 enters per pair — all > 0).
- **"Both band outcomes attainable at census scale": FAILS AT THE
  LITERAL READING — THE RESIDUAL K5-CLASS SCALE DEFECT, recorded
  never silent.** The bands are anchored on the ADJUDICATED TOTALS
  (enter 1483 / leave 2013), which are **THREE-ARCH SUMS** (§1,
  verified first-hand). A ONE-family census at N=1000/cell — the
  literal amended design — produces per-family totals of order
  450/640 (λ194's own first-hand a1 column: **enter 452, leave
  642**; a2: 463/630; even the frozen a0: 568/741). The enter band's
  lower bound 1112 is ~2.0× the largest per-family total ever
  measured on this substrate; the in-band ("stable") outcome is
  therefore UNREACHABLE at the literal one-family N=1000/cell scale —
  the exact K5 error class (a clause that can never fire), surviving
  the A4 cure in a subtler form: the A4 pre-check's own "both-way
  attainable / PASSES" is TRUE only under a THREE-FAMILY-comparison
  reading of "census scale" (the anchors' production scale: 3 archs
  × 3 grid pairs × 1000 ids = 9,000 per-id comparisons), and the
  one-family transfer at N=1000/cell supplies 3,000 (exactly one
  third). This is recorded as a DATED DEFECT OF THE AMENDED TEXT
  (never a retro-edit of anything; the amendment GOVERNS regardless —
  see the design resolution below), and is the first item the
  adjudicator must rule on.

**The design resolution (frozen here, before any run): the literal
amended design is EXECUTED AS WRITTEN and registered as THE bar read
(the amendment governs; this lane never silently re-scales the
registered read), AND the scale-matched instrument is co-run and
co-registered as a REPORT-ONLY co-read so the adjudicator has both
readings in hand:**

- **LEG-A (registered bar read): the a1 census at the LITERAL amended
  design** — N = 1000 ids/cell, the same grid-pair structure, the
  fresh seed block 20261124 (verified unused repo-wide at freeze;
  the λ201 fresh-seed precedent — the frozen λ194-seed version of
  this exact census is ALREADY IN the frozen record as the a1 column
  and is re-run here only as the control leg LEG-0). Enter/leave
  totals vs the bands [1112, 1854] / [1510, 2516] exactly as the
  amended text directs. **Declared expectation (from the frozen a1
  column's rates: enter rates 0.160/0.153/0.139, leave rates
  0.279/0.198/0.165): enter ≈ 452 ± noise, leave ≈ 642 ± noise —
  OUTSIDE both bands ⇒ the literal bar reads PERSISTENCE FALSIFIED;
  the falsification is a SCALE ARTIFACT under the frozen band
  arithmetic (a one-family total compared against a three-family
  anchor), NOT a measured structural instability — the structural
  co-reads (per-pair enter/leave > 0, λ=ρ violations, membership
  rates) are registered alongside and expected to REPRODUCE the
  λ194-per-family structure exactly.**
- **LEG-A′ (report-only co-read): the SCALE-MATCHED census** — the
  same a1 census at **N = 3000 ids/cell** (one family × 3 grid pairs
  × 3000 ids = 9,000 per-id comparisons = the anchors' production
  scale, 3 archs × 3 pairs × 1000). Under the scale-matched
  expectation (3× the a1 rates: enter ≈ 1356, leave ≈ 1926), the
  totals land IN BAND ([1112, 1854] ∋ 1356; [1510, 2516] ∋ 1926) —
  the both-way-attainable reading the A4 pre-check asserts becomes
  TRUE at this scale, and genuine out-of-band outcomes remain
  reachable (a family with materially different membership or churn
  rates would exit the bands). This leg is REPORT-ONLY: it can move
  the registered verdict ONLY through the adjudicator's ruling on
  the recorded scale defect, never by this lane's own re-scaling.
- **LEG-0 (the pipeline control, λ200-precedent):** the a1 census at
  the λ194-verbatim design (frozen seed 20261120, N=1000/cell) must
  BYTE-REPRODUCE the frozen λ194 record's a1 columns (cells
  a1|{5-int,7-quarter,9-int,11-int} aggregates + transitions["a1"] +
  the per-id membership strings) — the reused-machinery control,
  run BEFORE any registered read is trusted. Divergence = KILL.

The A4 N2 note is carried: the enter band rounded OUT, the leave band
rounded IN — verified at source (§1), immaterial to verdicts.

## 4. LEG B — the 32-realization probe on the neighboring family's
## host (report-only; the K6-CORRECTED gloss GOVERNS)

**The host pin (frozen rule, deterministic, never shopped):** the
λ194 host was the stratum's TRAINED-cohort host (fold-a0-s1). The
pinned neighboring family a1 HAS NO trained host of the stratum class
— λ194's P4 b2-locus census (adjudicated) found zero b2-units ONLY in
fold-a0-s1 among ALL 24 trained cohort nets; every trained a1-family
net's b2 is fully nonzero. The neighboring family's host is therefore
**the FIRST MEMBER ID of the LEG-A census's a1|5-int cell** (the
fresh seed 20261124 block; member = λ194's membership: ≥ 1 stratum C1
hit OR ≥ 1 all-off C2 hit — which by the adjudicated
member_without_b2zero = 0 algebra always carries a zero b2-unit). The
host's numeric id, doors, stratum units, armed loci, wall count, and
values are recorded in the registered record at the run (the rule is
frozen HERE; the id is derived, never selected). The host is drawn
from the census value grid (a coarse-grid substrate), NOT the trained
rationalized grid — a substrate note recorded never silent: the
λ194 probe's comparability lives in the VARIANT STRUCTURE (the same
single-entry ±1/256 step family, the same post-rebuild sequence, the
same realization flags), not in the host's provenance; the
neighboring family has no trained stratum host to offer (the
no-arbitrary-object trap discharged by the deterministic rule).

**The 32 walk-variants (probe = 32 is a FALSIFIER; the count is
preserved by a frozen derivation):** the λ194 P5 rule was host-shape-
specific: ALL single-entry ±1/256 perturbations of {b1 (h1), W1
(h1×2), w3 (h2), b2 non-stratum units (h2−z, z = the host's zero
b2-unit count), W2 (h2×h1)}, with the STRATUM'S OWN b2 zero-units
PINNED (perturbing them destroys the configuration instead of
realizing it — the λ194 pin), b3 excluded (an equal shift of every
cell's term — invariant by construction). For a0-with-z=2 this
yields exactly 16 entries × 2 signs = 32. **The rule does NOT
transfer at the raw count: for the a1 shape (h1=3, h2=2) the full
analog set is 18−z entries (36−2z variants; z=1 → 34, z=2 → 32) —
recorded never silent as the second freeze-time finding (the
amendment's "same 32-realization probe" presumes the a0 shape). The
frozen derivation preserving the FROZEN count: the λ194 P5
ENUMERATION ORDER (b1, then W1, then w3, then b2 non-stratum, then
W2 in (k-major, j-minor) order), TRUNCATED AT 16 ENTRIES × 2 signs =
exactly 32 walk-variants.** If the host has z=2 the truncation is
inactive (the full analog set IS 16 entries); if z=1 the truncation
drops the LAST W2 entry(ies) (the dropped entries recorded in the
registered record, never silent). The 4 census-only b2-sensitivity
variants (±1/256 on each of the host's stratum b2 zero-units, doors
only, no walk — the codim-1 fragility datum) are co-run as a
report-only co-read (the λ194 P5 precedent).

**The realization tests (λ194 VERBATIM):** (i) REALIZED-L2-FLIP — any
equal-term pair of class combo with an l2 unit among its switchers;
(ii) REALIZED-STRATUM — a combo pair on an l1 wall whose parent-state
pair is exactly {all-off, {i}} (i the wall's l1 unit) with a stratum
unit k among the l2 switchers. The host runs as variant 0 (the
baseline, NOT among the 32); a host baseline that ALREADY realizes a
flag is a discovery-grade datum recorded never silent (the
flip-capable configuration realized in-family without any
perturbation).

**THE CORRECTED GLOSS (K6, GOVERNS; the original register gloss is
SUPERSEDED):** **0 of the 32 realized ⇒ rigidity EXTENDS across the
family boundary; ≥ 1 realized ⇒ rigidity is family-scoped
(discovery).** This matches λ194's adjudicated 0/32 = RIGID
(UNREALIZED in-family) semantics; the original's "0 ⇒ non-rigidity
persists" was backwards under every parsing. NOT a pass/fail clause —
report-only, both outcomes informative. The obstruction datum
(the all-off ↔ {i} adjacency term gaps at the segment midpoints,
exact Fractions) is co-reported per λ194 §12.4 (explanatory, never
load-bearing).

**Declared LEG-B guard (frozen):** the host pin is FIXED (no
re-pinning, no shopping); a hard stop at **150 CPU-s** on the LEG-B
leg (process CPU, measured across the variant loop); if hit, the
partial probe is reported with a SCOPE LABEL (the λ193/A5 idiom),
never silently truncated, never silently blown.

## 5. Falsifiers (frozen, per the amended text + the firing prompt)

- **LEG A:** enter or leave outside its band ([1112, 1854] /
  [1510, 2516]) ⇒ persistence falsified (the registered read, with
  the §3 scale-defect finding and the LEG-A′ co-read registered
  alongside — never silent, never shopped).
- **LEG B:** probe ≠ 32 (comparability broken) ⇒ the LEG-B read is
  invalid (the truncation derivation exists precisely to hold this
  falsifier off; any count ≠ 32 in the registered record fires it).
- **Cost:** run > 5 CPU-min (300 CPU-s, all stages incl. the wrapper
  re-run) ⇒ descope discipline violated; the declared per-leg guards
  (LEG-B hard stop 150 CPU-s; LEG-A/A′ trivial at ~1.3/~4 CPU-s
  projected from the λ194 3.92 CPU-s 12-cell precedent) keep the
  ceiling governing, never the appetite.
- **LEG-0 control:** divergence from the frozen λ194 a1 column ⇒ KILL
  (the reused-machinery control; no registered read is composed from
  a divergent pipeline).
- **TRAP (MED), discharged:** the neighboring-family choice PINNED AT
  FREEZE from the λ194 artifact's family neighborhood (a1 = [2,3,2,1],
  §2, provenance stated numerically) or the probe measures an
  arbitrary object.

## 6. The executor (the F1 byte-copy idiom, frozen shape)

This lane's executor (l205_executor.py) is a BYTE-COPY of the
registered λ194 executor (l194_executor.py, sha256
6cf1d27fcfb949ae13064faeff29d120a0627213cbfb6f949e827a9ed3c14882 —
computed first-hand this session; asserted at load) + ONLY marked
'---- λ205 ADDITION' blocks: (a) path redirections to this lane's
directory (results-l205.json, l205-cost.json, the wrapper rerun path
in $TMPDIR — the λ194 lane's own files READ-ONLY); (b) a seed
parameter on the census-cell machinery (default = the copied
behavior 20261120; the fresh block 20261124 and the scale-matched
N=3000 leg passed explicitly — marked, never disguised as inherited);
(c) the λ205 registered stage (mode `run` REDEFINED for this lane:
LEG-0 control + LEG-A + LEG-A′ + LEG-B + the machine bar fields; the
inherited λ194 stage and all other inherited modes preserved, never
invoked); (d) the wrapper control check adapted to this lane's
record; (e) the LEG-B host derivation + the 32-variant truncation +
the b2-sensitivity co-read. The copied file's own load-time pins
(λ173 279849a6…, λ176 ab0673d6…, λ180 9c28deb0…, λ186 c4a36193…,
the ARCHS trio assert) run unchanged inside it; the doors run through
the COPIED c7_grid_census, never reimplemented. F3 (exact Fractions
in every decision path) inherited verbatim from the pinned chain.

## 7. The wrapper + cost (frozen)

The λ172/l178/l186/l194 wrapper rule, all five steps: snapshot (this
lane's results-l205.json + the executor) → a fresh nice-19
subprocess re-runs the FULL registered stage into an isolated
$TMPDIR path (never the repo) → leaf-diff census TIMING-CLASS-ONLY
(times/drift records + this lane's DECLARED timing-derived leaf
paths, extended per the λ194 first-invocation precedent if new
timing-embedded paths surface, dated never silent) → the registered
record verified byte-unchanged (the sha equality IS the restore
verification) → l205-wrapper.json; verdict declared never silent.
The persistent cost ledger (l205-cost.json, the copied _cost_stamp)
is ISOLATED on the re-run (the λ172 rule; the wrapper-run dispatch
redirects COSTLOG). **Cost ceiling ≤ 5 CPU-min (300 CPU-s), all
stages.** Projected from the λ194 measured precedent (grid_census
3.92 CPU-s for 12×1000 door-only nets): LEG-0 ≈ 1.3 CPU-s (4×1000),
LEG-A ≈ 1.3 CPU-s, LEG-A′ ≈ 4 CPU-s (4×3000), LEG-B ≈ 5–30 CPU-s
(33 post-rebuild sequences on a coarse-grid a1 host; the λ194
realize leg was 5.36 CPU-s for 33 sequences at 3 walls — a
coarse-grid host carries more walls; the 150 CPU-s hard stop guards),
wrapper ≈ doubles the registered stage. All-in projected well under
the ceiling; the honest measured cost recorded at the close.

## 8. The scan (MANDATORY, run PRE-skeleton; control probe FIRST;
## scan-grade only)

- **Control probe: LIVE** (a targeted query answered correctly this
  session; the websearch integration functional; failures would be
  recorded never silent).
- **2611.15300 — MANDATORY first-hand read (register §0's genre-kin
  for W15-F): DONE** (abstract depth, this session). "Sharp
  Covering-Number Bounds for Feedforward ReLU Networks via Parameter
  Symmetries" (Deng–Shen–Xiong): quasianalytic parameter maps
  preserving the network function = positive channel scaling +
  permutation; covering-number bounds with the complexity exponent
  reduced S → S−H. **The declared DELTA (binding):** this lane's
  object is a MEASURED zero-bias (b2[k]=0) codim-1 stratum
  membership census across value-grid conventions on an
  architecture-family boundary, plus a frozen-family
  single-entry-perturbation realization probe, on exactly-rational
  discrete grids — NO covering-number claim, NO symmetry-quotient
  claim, NO parameter-identifiability claim; object-disjoint genre
  kin (the register's own note: "genre kin to W15-F's
  realization/locus structure" — the kinship is the
  parameter-structure-to-function-realization lens, nothing
  measured here).
- **Targeted queries run (2):** (a) "ReLU network realization locus
  degeneracy stratum neighboring architecture family census" —
  surfaced: Petersen–Voigtlaender inverse stability / realization-map
  degeneracy (NeurIPS 2019; parameter-vs-realization degeneracy,
  generic, no measured discrete-grid stratum census), 2605.03601
  (Grillo–Montúfar identifiable parameters — the standing genre note,
  identifiability-genericity, object-disjoint), JMLR 20-830 depth
  degeneracy at initialization (object-disjoint), 2606.07728 discrete
  geometry of region complexes (connectivity/diameter, no stratum
  membership); (b) "zero bias locus membership convention grid
  perturbation probe architecture family boundary piecewise linear
  network exact rational" — surfaced: OpenBox (KDD 2018 — the known
  exact-region extraction line, per-claim re-audited §29),
  reverse-engineering (Rolnick–Kording), boundary-piece counting
  (Piwek 2023), tropical rational function decision boundaries
  (Brandenburg–Loho–Montúfar). **NO subsuming anticipation on any
  surface**: no surfaced work measures a zero-bias masked-form
  stratum's per-id membership enter/leave across value-grid
  conventions on one architecture family against another's anchored
  bands, or probes a flip-capable-but-unrealized configuration's
  realization under a declared single-entry perturbation family
  across a family boundary. Never exhaustive; the claim-phrased §29
  novelty standard is NOT invoked by this lane (a census/probe
  transfer, not a novelty claim).

## 9. Hygiene (frozen)

NEVER touch `experiments/exp-045-*/` (the live heavy run; read-only
process-table check at run start, never relaunched, never screened
against as if free); NEVER open `audits/lambda206-*/` (the
CONCURRENT W15-G lane's files — status read at the ledger tail +
git log only, never depended on, never screened against as if free;
the W15-G skeleton's own commit 97c32dc recorded the reciprocal
never-open of THIS lane's files); closed lanes read-only for
substrate joins only (λ194/λ186/λ180/λ176/λ173 read first-hand this
session; results-l194.json read-only, never written, never staged);
`probe_pair87.py` / `l78-fg-p1-verify*.py` NEVER imported (asserted
at run end, inherited from the pinned chain); the untracked
verify-output.txt NEVER staged; wrapper-rerun outputs left untracked
(the λ192/λ193/λ199/λ202/λ203 precedent); targeted git adds only;
push after every commit; single foreground process per mode; nice 19
(set by the pinned chain import); the clock-read stamp rule at every
compose.

## 10. Surprises protocol (frozen)

Any register-level discrepancy (a LEG-A′ co-read landing OUTSIDE the
bands — the scale-matched falsification would be STRUCTURAL, not
scale; a host baseline already realizing a flag; a walk-variant
realizing either flag; a wall-count explosion; a λ=ρ violation on
any stratum hit; a member without a zero b2-unit) is recorded in the
dated results layer NEVER silent, reconciled against the frozen
records, and — if it contradicts an adjudicated λ194 number — the
λ194 layer governs and the discrepancy is a dated note, never a
retro-edit.

## 11. The ledger plan + race guard (frozen)

At close: ONE dated CRITIC-PROTOCOL amendment consuming **λ205/221**
(205+16=221 ✓), advancing the marker to **NEXT FREE: λ206 / unit
222** (206+16=222 ✓ — the CONCURRENT W15-G lane's held label; landing
the marker at a consumed label would set up a double consumption,
forbidden — the λ182 skip precedent; W15-G's close advances past it).
The marker tail is RE-READ before EVERY commit. Current first-hand
read: **NEXT FREE λ205/221** (THIS lane's own held label — consume
normally). The race-guard branches (the firing prompt's own, binding):
(a) if at the close NEXT FREE reads λ205/221: consume normally;
(b) if it reads anything else (e.g. the concurrent W15-G lane's close
has landed, or an unanticipated interleaving): record the discrepancy
as a dated note and use the PRE-ASSIGNED label λ205/221 (never
overwrite the concurrent lane's amendment; never consume λ206/222;
the queue order is preserved by pre-assignment). Appends only, never
a retro-edit, never a double-consume.

## 12. The plan (to close)

1. Commit + PUSH this skeleton (write-first) — done at this commit.
2. Implement the executor (the λ194 byte-copy + the marked λ205
   additions, §6); smoke; the registered run (LEG-0 → LEG-A → LEG-A′
   → LEG-B, one process, nice 19).
3. The wrapper (§7); the isolated cost ledger; honest cost vs the
   300 CPU-s ceiling.
4. The dated results layer: LEG A read BOTH ways vs BOTH bands with
   exact counts (the registered literal read + the scale-defect
   finding + the LEG-A′ co-read); LEG B read with the CORRECTED K6
   gloss; LEG-0 control outcome; the scan record; surprises.
   ALL PROVISIONAL §28 — the orchestrator adjudicates from the
   machine records.
5. STATE.md tail entry + the ONE dated CRITIC-PROTOCOL amendment
   (§11); push everything; report back.

---

## 13. THE DATED RESULTS LAYER (2026-11-22, stamped from the clock:
## "Sun Nov 22 08:39:14 CET 2026", copied verbatim)

Registered record: **results-l205.json** (sha256
`a389dcbdf418a4f699254e9a44cd2fd60b088d5470bdcb8c8a4ba7bf086f593d`,
byte-unchanged through both wrapper invocations — verified twice).
Executor: l205_executor.py (committed 361858d pre-run; the dated
wrapper-machinery amendment below landed POST-registration, the
λ194 first-invocation precedent, the registered record NEVER
touched; current sha256
`71c96072f9aa7dd7196762a01608f0b92d591a2f6de7084511c0c8d6df67f847`).
ALL PROVISIONAL §28 — the orchestrator adjudicates from the
machine records.

### 13.0 Verdict up front

- **LEG-0 (control): CLEAN — byte-equal.** The reused λ194
  pipeline BYTE-REPRODUCES the frozen record's a1 columns at the
  λ194-verbatim design (seed 20261120, N=1000/cell): cells
  byte-equal ✓, transitions byte-equal ✓, per-id membership
  strings byte-equal ✓; measured enter 452 / leave 642, members
  367/248/203/177 — the frozen anchors exactly.
- **LEG-A (the registered bar read, LITERAL): PERSISTENCE
  FALSIFIED at the literal scale — enter 442, leave 678, OUTSIDE
  BOTH bands** ([1112, 1854] ∌ 442; [1510, 2516] ∌ 678). This is
  the §3 freeze-time finding MEASURED, exactly as declared before
  any run: the falsification is a SCALE ARTIFACT of the amended
  text's own band arithmetic (a one-family N=1000/cell total
  compared against a THREE-ARCH anchor), never a measured
  structural instability — the structural co-reads reproduce the
  λ194 per-family structure exactly (per-pair enter/leave all >
  0; 0 λ=ρ violations; 0 members without a zero b2-unit).
- **LEG-A′ (report-only co-read, scale-matched N=3000/cell):
  IN BAND BOTH — enter 1337 ∈ [1112, 1854], leave 1970 ∈
  [1510, 2516].** Under the scale-matched reading the A4 pre-check's
  "both-way attainable" becomes TRUE, and the measured totals sit
  in-band (expected ≈1356/1926 from 3× the frozen a1 rates;
  measured 1337/1970 — within ~1.4%/2.3% of projection). This leg
  moves the registered verdict ONLY through the adjudicator's
  ruling on the recorded scale defect (§13.2), never by this
  lane's own re-scaling.
- **LEG-B (report-only, K6-corrected gloss): SCOPE-LABELED
  PARTIAL — the frozen §4 hard-stop guard FIRED at 150 CPU-s;
  14 of the 32 declared walk-variants measured; 0 realized either
  flag among them; the host baseline does NOT realize.** The
  full-scope corrected-gloss read is NOT DELIVERED (never silently
  promoted); the partial datum is registered with the mandatory
  SCOPE LABEL (§13.4).
- **Machine wrapper: PASS after ONE declared first-invocation
  defect correction** (the λ194 first-invocation precedent, dated
  never silent, §13.5/§13.6): 19 leaf diffs ALL timing-class, 0
  non-timing; the controls blocks byte-equal; the registered
  record re-hashed byte-unchanged across both invocations.

### 13.1 LEG-0 — the reused-machinery control (CLEAN)

The a1 census at the λ194-verbatim design (frozen seed 20261120,
N = the frozen record's own pilot-chosen 1000) byte-reproduces the
frozen results-l194.json a1 columns: the four cell aggregates
(a1|{5-int, 7-quarter, 9-int, 11-int}), the transitions["a1"]
table, and the per-id membership strings — all three byte-equal
(LEG-0 control block, results-l205.json leg0_control). Measured:
members 367/248/203/177; the transitions byte-identical to the
frozen rows (stay_in/leave/enter/stay_out 88/279/160/473 →
50/198/153/599 → 38/165/139/658) — enter 452 / leave 642, the
frozen anchors exactly. 0 λ=ρ violations; 0 members without a
zero b2-unit. **The KILL falsifier does not fire; every registered
read below is composed from the controlled pipeline.**

### 13.2 LEG-A — the literal registered bar read (both ways,
exact counts)

N = 1000 ids/cell, seed 20261124 (the fresh block, verified
unused at freeze), 4 cells × 3 consecutive grid pairs, the P1
same-stream-position pairing, per-cell/per-id counts only (never
pooled):

| pair | stay_in | leave | enter | stay_out |
|---|---|---|---|---|
| 5-int→7-quarter | 116 | 283 | 152 | 449 |
| 7-quarter→9-int | 61 | 207 | 160 | 572 |
| 9-int→11-int | 33 | 188 | 130 | 649 |

**enter 442 / leave 678** (frozen a1 column at seed 20261120:
452/642 — the fresh-seed totals within ~2.2%/5.6% of the frozen
rates, exactly the declared noise class). Members per cell:
399/268/221/163. 0 λ=ρ violations on all stratum hits; 0 members
without a zero b2-unit.

**The registered read vs the amended bar: enter 442 ∉
[1112, 1854] AND leave 678 ∉ [1510, 2516] ⇒ PERSISTENCE FALSIFIED
(the registered read, executed AS WRITTEN, never shopped).**
Read BOTH ways, never silent: (i) the falsification is the
pre-declared §3 scale artifact — the bands are anchored on the
THREE-ARCH totals 1483/2013 (a0 568/741 + a1 452/642 + a2
463/630), while the literal one-family N=1000/cell census supplies
exactly 3,000 per-id comparisons (one third of the anchors'
9,000 production scale); the in-band outcome was UNREACHABLE at
this scale by frozen arithmetic (the enter band's floor 1112 ≈
2.0× the largest per-family enter total ever measured on this
substrate); (ii) the structural co-reads registered alongside
reproduce the λ194 per-family structure exactly — every per-pair
enter/leave > 0, the membership ladder 399>268>221>163 monotone
in grid width as the λ186/λ194 membership law 1−(1−1/|grid|)^h2
demands, λ=ρ exact on every stratum hit, membership = the
b2[k]=0 codim-1 locus throughout. **The amendment GOVERNS
regardless; the scale defect is a DATED DEFECT OF THE AMENDED
TEXT recorded at the skeleton §3 (never a retro-edit), and the
adjudicator rules on it with both readings in hand.**

### 13.3 LEG-A′ — the scale-matched report-only co-read

N = 3000 ids/cell (one family × 3 grid pairs × 3000 ids = 9,000
per-id comparisons = the anchors' production scale), seed 20261124:

| pair | stay_in | leave | enter | stay_out |
|---|---|---|---|---|
| 5-int→7-quarter | 328 | 812 | 452 | 1408 |
| 7-quarter→9-int | 160 | 620 | 484 | 1736 |
| 9-int→11-int | 106 | 538 | 401 | 1955 |

**enter 1337 ∈ [1112, 1854] ✓; leave 1970 ∈ [1510, 2516] ✓ —
IN BAND BOTH** (the A4 pre-check's "both-way attainable at
census scale" becomes TRUE at this scale; genuine out-of-band
outcomes remain reachable — a family with materially different
membership or churn rates would exit the bands). Members per
cell: 1140/780/644/507 (the N=1000 rates 399/268/221/163 scaled
×3: 1197/804/663/489 — the scale-matched census sits ~2–5% below
3× the fresh-seed N=1000 block, consistent with the same
underlying rates). 0 λ=ρ violations; 0 members without a zero
b2-unit. REPORT-ONLY: this co-read moves the registered verdict
ONLY through the adjudicator's ruling on the §13.2 scale defect.

### 13.4 LEG-B — the 32-realization probe, SCOPE-LABELED PARTIAL
(the frozen §4 guard FIRED; the K6-corrected gloss governs)

**The host (the frozen deterministic rule, derived never
selected):** the FIRST MEMBER ID of the LEG-A census's a1|5-int
cell (seed 20261124) = **id 3**; b2 = [−2, 0] (z = 1, the
stratum unit k=1); doors c1 4 / c2 1 / c4 0 (3 stratum C1 hits,
armed locus [1,0], member True); rebuilt wall count 8 (vs the
λ194 trained host's 3); 38 adjacent pairs, 18 equal-term pairs,
12 glued cells. The host is a coarse-grid census net, not a
trained rationalized net — the substrate note carried (skeleton
§4): the a1 family has NO trained stratum host (λ194 P4:
fold-a0-s1 unique); comparability lives in the variant
structure.

**The variant derivation (probe = 32, the falsifier's target):
CLEAN.** The λ194 P5 enumeration order truncated at 16 entries ×
2 signs = **exactly 32 walk-variants** (n_walk_variants 32,
probe_is_32 True — the count preserved by the frozen derivation,
the falsifier held off AT THE DESIGN COUNT). The host's z = 1 ⇒
the full a1 analog is 18 entries (36 variants) ⇒ the truncation
is ACTIVE, dropping the LAST 2 W2 entries in (k-major,
j-minor) order: W2[1][1], W2[1][2] (both signs, recorded in the
registered record, never silent). **The skeleton §4 arithmetic
slip, corrected as a DATED NOTE never a retro-edit:** the
skeleton's parenthetical raw-count figures for a1 ("18−z entries,
36−2z variants; z=1 → 34, z=2 → 32") are the a0 formula carried
over — the correct a1 analog (h1=3, h2=2) is **19−z entries =
38−2z variants** (z=1 → 36, z=2 → 34); the truncation is ACTIVE
at either z; the frozen DERIVATION (truncate at 16 entries × 2
signs = 32) is unaffected and governs.

**The run: the declared 150 CPU-s hard stop FIRED.** The a1
coarse-grid host costs ~4.5–27 CPU-s per post-rebuild variant
(walls 8→10 for the W1 −sign variants; 40 equal-term pairs) —
~370 CPU-s projected for the full 33-sequence probe, an order of
magnitude over the skeleton §7's 5–30 CPU-s projection. The
guard stopped the loop at 159.255 CPU-s after the host baseline +
**14 of the 32 walk-variants** (all 6 b1 variants + the first 8
W1 variants; unmeasured: W1[2][*], w3, b2[0], and the 8 kept W2
variants). The partial probe is registered WITH THE SCOPE LABEL
(the λ193/A5 idiom), never silently truncated, never silently
blown; the boundary (14 walk-variants both wrapper re-runs —
9–17 s CPU margins) is recorded in the wrapper record.

**The measured partial read (report-only, both ways):**
- **0 of the 14 measured walk-variants realize either flag**
  (REALIZED-L2-FLIP 0; REALIZED-STRATUM 0); the host baseline
  does NOT realize (and its doors byte-match its selection
  census — host_baseline_doors_ok True).
- **The corrected K6 gloss CANNOT be read at full scope — the
  full-scope "0 of 32 ⇒ rigidity EXTENDS across the family
  boundary" is NOT DELIVERED.** The honest partial read: 0 of the
  first 14 (all b1 + W1) — direction-consistent with rigidity
  extending, scope-labeled PARTIAL, never promoted. The
  probe≠32 falsifier read BOTH ways, never silent: (i) the DESIGN
  probe IS 32 (the falsifier's own target — the count preserved
  by the frozen truncation derivation — held off); (ii) the RUN
  is 14/32 under the fired declared guard, and on the run-count
  reading the LEG-B read is INVALID at this scope (the registered
  scope note's own wording). The adjudicator rules with both
  readings.
- **The census-only b2-sensitivity co-read (2z = 2 variants, the
  skeleton's "4" presumed z=2): the codim-1 fragility datum
  REPRODUCES** — ±1/256 on the stratum's own b2[1] exits the
  configuration ENTIRELY (all door counts 0, member False, no
  zero b2-unit remains), both signs.
- **The obstruction datum (explanatory, never load-bearing —
  λ194 §12.4): a DISCOVERY-GRADE CONTEXT DATUM recorded never
  silent.** The λ194 trained host's unrealizability was
  term-gap obstruction (0 identically-zero gaps at its all-off↔{i}
  adjacencies). THIS host is qualitatively different: the
  equal-term coincidence gap ≡ 0 is **PRESENT at 2 of its 3
  all-off↔{i} adjacencies** (both on the L_1 wall, parents
  exactly {all-off, {1}}), yet realization still fails — the
  missing ingredient is **SWITCHER-ABSENCE, not term obstruction**
  (the combo pairs there carry only the l1 switcher l1:1; NO l2
  unit switches on the shared segments). On the coarse-grid a1
  substrate the flip-capable configuration sits one ingredient
  (an l2 switcher) from realization at the term level — the
  λ186/λ194 flip-capable-but-unrealized idiom with the term
  precondition already met. Never a bar input; AT THIS SAMPLE
  only (rider 6).

### 13.5 Surprises, recorded never silent

1. **The LEG-B hard stop FIRED (the lane's headline surprise).**
   The skeleton §7 projected LEG-B ≈ 5–30 CPU-s from the λ194
   trained-host precedent (5.36 CPU-s at 3 walls); the pinned a1
   coarse-grid host measures 8 walls / 18 equal-term pairs at
   baseline and up to 10 walls / 40 pairs under W1 −sign
   perturbations — ~4.5–27 CPU-s per variant, ~370 CPU-s
   projected for the full probe. The frozen guard did exactly its
   declared job (never silently blown); the projection defect is
   recorded as a DATED DEFECT OF THE SKELETON (never a
   retro-edit).
2. **The skeleton §4 raw-count arithmetic slip** (a0 formula
   carried over for a1; §13.4) — corrected as a dated note; the
   frozen derivation unaffected.
3. **The wrapper FIRST-INVOCATION DEFECT** (§13.6): one
   timing-derived leaf at a non-times path
   (leg_b.leg_b_process_cpu_s — the guard's own measured CPU) +
   the copied λ194 control check misreading the declared scope
   label as a divergence; both corrected dated per the λ194
   first-invocation precedent (the declared
   TIMING_DERIVED_LEAF_PATHS extension + the controls-block
   byte-equality adaptation), the registered record never
   touched; the first invocation's FAIL record preserved as
   l205-wrapper-first-invocation.json.
4. **The host's gap≡0 term-coincidence datum** (§13.4) —
   qualitatively new context vs the λ194 obstruction idiom.
5. **The cost falsifier's two readings** (§13.6) — the wrapper-
   inclusive phrasing vs the λ204-adjudicated wrapper-isolated
   reading; both stated.
6. NO λ=ρ violation anywhere (LEG-0/LEG-A/LEG-A′ and every LEG-B
   stratum hit); NO member without a zero b2-unit anywhere; no
   WitnessAmbiguous exceptions in any run variant
   (n_exceptions 0 across the 15 run sequences).

### 13.6 The machine wrapper + honest cost

**First invocation (as committed, 361858d): FAIL** — 20 leaf
diffs (19 timing-class + 1 non-timing: leg_b.leg_b_process_cpu_s
"159.255 vs 162.505"); the copied unchanged-control check read
False (controls_all_clean False in BOTH records BY the declared
scope label). **The dated wrapper-machinery amendment** (marked
λ205 ADDITION in the executor, committed with this layer): the
LEG-B hard-stop boundary class declared timing-derived
(leg_b_process_cpu_s, n_variants_run, hard_stop_note, and the
variants prefix length when it differs — when both records are
hard-stopped the variants lists compare on the COMMON PREFIX,
the boundary difference counted as ONE timing-class diff); the
unchanged-control check adapted to kill-None + the controls
blocks byte-EQUAL (skeleton §6(d)'s declared adaptation duty).
**Second invocation: PASS** — 19 leaf diffs ALL timing-class
(the times trees; the stripped boundary leaves recorded in the
wrapper record: leg_b_process_cpu_s 159.255 vs 163.279,
n_variants_run 14 = 14, boundary stable); 0 non-timing; the
controls blocks byte-equal; **the registered record re-hashed
BYTE-UNCHANGED (a389dcbd… = a389dcbd…, the sha equality IS the
restore verification — never overwritten)**. Wrapper artifacts:
l205-wrapper.json (PASS, sha a86f9867…; re-run sha cc5c02c5…)
+ l205-wrapper-first-invocation.json (FAIL, sha 9f2a6718…;
re-run sha bb7dadfe…).

**Honest cost (both readings stated, never silent):** the
registered stage measured **164.455 CPU-s process CPU**
(l205-cost.json, l205-run:start 0.352 → done 164.455) ≈ 2.74
CPU-min = **54.8% of the ≤ 5 CPU-min (300 CPU-s) ceiling** under
the λ204-ADJUDICATED WRAPPER-ISOLATED reading (the ceiling reads
on the registered side; the wrapper re-run is isolated
post-registration verification compute — the λ204 close's freeze
declaration, orchestrator-adjudicated ACCEPT). The wrapper
re-runs are isolated in $TMPDIR/l205-wrapper-cost.json (never
the registered ledger — verified: the registered l205-cost.json
carries ONLY the registered run's two stamps): first invocation
167.863 CPU-s, second 168.708 CPU-s. Under a WRAPPER-INCLUSIVE
reading the all-in would read ≈ 333 CPU-s > 300 — that reading
was declared incoherent at the λ204 freeze and adjudicated; both
readings are here for the adjudicator, the descope-discipline
falsifier NOT fired under the governing reading, and the LEG-B
150 CPU-s hard stop held the registered leg at its declared
guard (never the appetite).

### 13.7 The falsifiers, read at the machine records

| falsifier | fires? | the machine read |
|---|---|---|
| LEG A enter/leave outside bands | **FIRES (the registered read)** | enter 442 ∉ [1112, 1854], leave 678 ∉ [1510, 2516] ⇒ persistence falsified — WITH the §13.2 scale-artifact finding + the in-band LEG-A′ co-read registered alongside, never silent, never shopped |
| LEG B probe ≠ 32 | design-count: NOT fired (32 ✓); run-count: fired by the scope label (14/32) | both readings in §13.4 |
| run > 300 CPU-s | NOT fired under the governing wrapper-isolated reading (164.455 CPU-s = 54.8%); the inclusive reading stated | §13.6 |
| LEG-0 divergence ⇒ KILL | NOT fired | byte-equal ✓ (§13.1) |
| TRAP (MED) neighboring-family pin | discharged at freeze | a1 = [2,3,2,1], numeric provenance §2 |

### 13.8 Riders, restated on the reads (binding)

The SITE-CLASS rider: every door and realization test here lives
in the COMBO-pair-site class's machinery (the λ186 C1/C2 doors at
combo pair sites; the W13-C kink-site L2 datum a DISTINCT site
class, carried as context only, never re-measured, never mixed
in). λ=ρ structural with **0 violations on every stratum hit
measured this lane** (LEG-0/LEG-A/LEG-A′/LEG-B all zero — the
λ194 critic-corrected denominator 8,933 carried as the standing
context). Membership = the b2[k]=0 codim-1 locus (verified: 0
members without a zero b2-unit across all three censuses +
LEG-B). Identity-grade ≠ cost-grade; f226537 (byte-identity
claims against pinned files only — LEG-0 is byte-distinct-
content-equality under the frozen pinned record, the strongest
claim available); λ187 no-general-statement (every read AT THIS
SAMPLE, frame-scoped); per-cell/per-net counts only (the
enter/leave totals are per-id transition counts per cell pair,
never pooled-grid statistics).

### 13.9 Artifacts

- results-l205.json (sha256 a389dcbd…, the registered record)
- l205-wrapper.json (PASS, sha a86f9867…) +
  l205-wrapper-first-invocation.json (FAIL, sha 9f2a6718…)
- l205-cost.json (the registered cost ledger, sha cc9cf04c…)
- l205_executor.py (sha 71c96072…; committed 361858d pre-run,
  the dated wrapper-machinery amendment post-registration)
- the frozen substrates READ-ONLY: results-l194.json (sha-asserted
  cca070bc… at load), l194_executor.py (sha-asserted 6cf1d27f…)
- the isolated $TMPDIR wrapper re-run artifacts left untracked
  (the λ192/λ193/λ199/λ202/λ203 precedent)

ALL PROVISIONAL §28 — the orchestrator adjudicates from the
machine records.

---

## ORCHESTRATOR ADJUDICATION LAYER (clock-read 2026-11-22,
"Sun Nov 22 08:40:49 CET 2026" read verbatim at compose — λ205 CLOSED)

**ADJUDICATED ACCEPT — LEG-A PERSISTENCE FALSIFIED AS WRITTEN AT THE FROZEN PIN, the falsification adjudicated a SCALE ARTIFACT of the amended §A4 text's own three-arch band arithmetic (the pre-declared §3 freeze-time defect, never a structural instability); the λ194 per-family census structure extends to the neighboring family UNDISTURBED; LEG-A′ IN BAND BOTH at the anchors' production scale; LEG-B SCOPE-LABELED PARTIAL under the fired guard — the K6-corrected gloss NOT delivered at full scope, direction-consistent never promoted; the SWITCHER-ABSENCE datum a registrable discovery-grade context co-datum.**

### First-hand verification (independent of the lane; the machine record re-read at source)

- **LEG-A verified at the record**: results-l205.json leg_a.census — enter_total 442 / leave_total 678; band_read enter_in_band False, leave_in_band False, persistence_falsified True; the per-pair transitions 152/160/130 enters, 283/207/188 leaves — every per-pair enter/leave > 0 (band_read comparison re-read verbatim: per-id membership transition counts per cell pair under the P1 pairing, never pooled).
- **The scale-artifact diagnosis verified arithmetically (the ruling)**: the bands [1112,1854]/[1510,2516] are anchored on the THREE-ARCH totals 1483/2013 (a0 568/741 + a1 452/642 + a2 463/630 — the bands block re-read at the record); a one-family N=1000/cell census supplies exactly 3,000 per-id comparisons = ONE THIRD of the anchors' 9,000 production scale; the enter band floor 1112 ≈ 2.0× the largest per-family enter ever measured on this substrate (484). **The in-band outcome was UNREACHABLE at the frozen scale by frozen arithmetic** — and the defect was pre-declared at the skeleton §3 BEFORE any run (dated, recorded never silent). THE AMENDED TEXT GOVERNED and was executed AS WRITTEN, never shopped: the registered verdict is PERSISTENCE FALSIFIED, with the adjudicated diagnosis attached as a DATED DEFECT OF THE REGISTER, never a structural discovery.
- **The structural co-reads verified**: 0 λ=ρ violations on every stratum hit (leg_a, leg_a_prime, leg0 all zero at the record); 0 members without a zero b2-unit anywhere; the membership ladder 399/268/221/163 (N=1000) and 1140/780/644/507 (N=3000) monotone in grid width per the 1−(1−1/|grid|)^h2 law — **the λ194 per-family census structure extends to the a1 = [2,3,2,1] neighboring family undisturbed**.
- **LEG-A′ verified**: leg_a_prime.band_read in_band_both True (enter 1337 ∈ [1112,1854], leave 1970 ∈ [1510,2516]); report_only True at the record (the co-read moves the verdict ONLY through this ruling — which it now has); the projection check re-derived: 3× the frozen a1 rates 1356/1926 vs measured 1337/1970 (~1.4%/2.3%); at the anchors' production scale the A4 pre-check's "both-way attainable" becomes TRUE.
- **LEG-B verified at the record**: n_walk_variants 32 (the design count — the probe≠32 falsifier held off at the DESIGN reading); n_variants_run 14; 15 sequences in the record (host + 14 variants); **0 of the 14 measured variants realize either flag; host_baseline_realizes_flag False; host_baseline_doors_ok True**; hard_stop_note present verbatim; leg_b_process_cpu_s 159.255. **The 150-s guard question ruled: the guard FIRED correctly** — the declared budget was crossed at the first post-variant check after variant 14; the 9.255-s reading is the check-granularity of the variant-cost (~4.5–27 CPU-s/variant on the 8-wall coarse-grid host), never a silent blow. **The K6-corrected gloss read is SCOPE-LABELED PARTIAL and STAYS SO: "rigidity extends across the family boundary" is NOT delivered at 14/32; the partial datum (0/14, all b1 + W1-prefix) is direction-consistent, registered with the mandatory scope label, never promoted.**
- **The b2-sensitivity datum verified as a co-read**: ±1/256 on the stratum's own b2[1] exits the configuration entirely — the codim-1 fragility datum REPRODUCES on the neighboring family (context-grade).
- **THE DISCOVERY-GRADE CO-DATUM (the missing-ingredient separation)**: the a1 coarse-grid host's equal-term coincidence gap≡0 is PRESENT at 2 of its 3 all-off↔{i} adjacencies yet realization still FAILS — the missing ingredient is **SWITCHER-ABSENCE, not term obstruction** (the λ194 trained host: 0 gaps — term obstruction; this host: the term precondition already met). **A REGISTERABLE CONTEXT CO-DATUM distinguishing two unrealizability mechanisms on one substrate** — explanatory, never load-bearing, AT THIS SAMPLE only (the λ187 scope rider). Named as seed data for a wave-16 candidate probe (never fired here).
- **LEG-0 verified**: leg0_control byte_equal True (cells/transitions/memberships) vs the frozen results-l194.json (sha-asserted cca070bc… at load); measured columns enter 452/leave 642, members 367/248/203/177 — the frozen anchors exactly. The KILL falsifier does not fire.
- **Wrapper + cost verified**: first invocation FAIL preserved (l205-wrapper-first-invocation.json, 1 non-timing diff = leg_b.leg_b_process_cpu_s — the guard's own measured CPU, timing content at a non-times path) — **the λ194/λ201 first-invocation precedent applied correctly**: the defect correction a DATED executor addition (committed with the registered run, the registered record NEVER touched), the second invocation PASS (19 leaf diffs all timing-class, 0 non-timing, boundary stable 14=14, the registered record re-hashed byte-unchanged a389dcbd… both invocations). Cost honest: registered 164.455 CPU-s = 54.8% of the ≤ 5 CPU-min ceiling under the λ204-adjudicated wrapper-isolated reading (the wrapper re-runs 167.863 + 168.708 CPU-s isolated in $TMPDIR, never the registered ledger); the inclusive reading stated never silent, NOT governing.
- **Race guard verified first-hand at the ledger**: branch (b) — λ205/221 consumed IN PLACE (the held-label precedent; first and only appearance; unit arithmetic 205+16=221 ✓); the NEXT FREE marker UNCHANGED at λ207/223 (never moved, never re-pointed at a consumed label); λ206/222 never consumed here; the λ206 close's interleaving note (08:25:57, d872a1a) pre-instructed exactly this disposition — no double consumption, no retro-edit. Close chain verified: 610a1e8 → 361858d → c885480 → 240a4e4, all pushed.
- **The skeleton's dated defects adjudicated (the honesty data)**: (i) the §4 arithmetic slip (the a0 formula "18−z/36−2z" carried over; the a1 analog 19−z entries = 38−2z variants; the frozen 16-entry truncation derivation UNAFFECTED — governs); (ii) the §7 LEG-B projection off by an order of magnitude (5–30 CPU-s projected, ~370 actual — the guard caught it exactly as designed); both corrected as dated notes never retro-edits.

### The adjudicated governing statement

The W15-F outcome, scoped per λ187 (AT THIS SAMPLE, frame-scoped, the frozen substrate + the pinned neighboring family): **the λ194 per-family census structure (membership = the b2[k]=0 codim-1 locus; λ=ρ exact; the monotone membership ladder; per-pair churn all > 0) extends to the first non-frozen neighboring family a1 = [2,3,2,1] undisturbed at both census scales**; the registered persistence bar FALSIFIED as written — adjudicated a freeze-time scale defect of the amended text (three-arch bands vs a one-family census at ⅓ production scale), never a structural instability, with the LEG-A′ production-scale co-read IN BAND BOTH confirming the diagnosis; the LEG-B realization probe direction-consistent with rigidity extending but UNCONFIRMED at full scope (0/14 under the fired guard); the unrealizability mechanism on the coarse-grid host is SWITCHER-ABSENCE with the term precondition met — a second mechanism distinct from the λ194 trained host's term obstruction, registered as context.

### Disposition

PORTFOLIO dated entry + STATE window landed by the orchestrator. Ledger: λ205/221 consumed in place (240a4e4), NEXT FREE λ207/223. **WAVE-15 FULLY ADJUDICATED: all 8 fireable surfaces resolved (λ199–λ206; W15-X negative at its gate; W15-H resting per the register) — the wave-15 KB close fires next (λ207/223), then the wave-16 register.** Lane CLOSED.
