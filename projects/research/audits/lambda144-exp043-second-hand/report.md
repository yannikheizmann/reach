# λ144 (unit 160) — exp-043 SECOND HAND: independent verification plan

Status: PLAN COMMITTED BEFORE SUBSTANTIVE WORK (write-first mandate).
Lane: second-hand verification of the exp-043 H007 decoration-gap landing
(commit 65764fb, adjudicated ACCEPT-provisional at bd98b15). I re-derive; I do
NOT adjudicate, do NOT repair, do NOT touch the executor lane's files.
Read-only EXCEPT this audits directory + the CRITIC-PROTOCOL tail registration
at lane close. Targeted git adds only; `git status` checked before every
commit; verify-output.txt and other lanes' files are NOT mine. never import
probe_l92.py / l78-fg-p1-verify2.py (stateful module-level execution).

Binding spec (frozen, read IN FULL by this hand):
`knowledge/frontiers/FG/PREREGISTRATION-H007-EXP043.md` — measured object
H(func) − H(arr) over the frozen E-FD-027-d 10k ensemble (LCG seed 20261120,
FG-P1 net construction and draw order verbatim); func_key = sha256 of the
FULL canonical region (FG-P1 convention: walls + terms + routing table of
reps.build); arr_key = sha256 of the sorted walls-only canonical tuple
([[str(a),str(b),str(c)]]); binding bars gap<0.1·H(func) ⟹
ARRANGEMENT-DOMINANT / gap>0.5 ⟹ DECORATION-DOMINANT / between = measured
middle; falsifier A (support < 50), falsifier B (refinement same-func ⟹
same-arr, fail loud); splits census + LCG-replay minimal-pair exhibits; the
join vs FG-P1b per-n func_key equality (amended 2026-11-21, pre-launch,
orchestrator-approved: join target = the post-repair column; splits-census
pair reads served by the post-repair column; measurement logic untouched).

All decision paths use exact strings/Fractions. Floats appear ONLY in the
final Shannon entropy (inherently float; summation-order tolerance 1e-9 per
F3, expected ~1e-12) and in reported fractions derived from it.

## Duties (each gets a CONFIRMED / DIVERGENT verdict at the end)

1. **CODE-DIFF AUDIT of the amendment.** `git log --follow` on
   `run_exp043.py` (expect: f1a6fc4 registration 2026-11-20 → 3deeabf
   amendment 2026-11-21 21:51:53 CET). Diff 3deeabf vs parent, line by
   line, against the DECLARED scope (dated header comment + join-target
   lines + the splits-census exhibit pair-read `by_n[nn]["func"]` now
   served by the post-repair column — the orchestrator-approved scope);
   verify measurement logic (net_at, region build, sha, H), the
   refinement check, the entropy computation, the binding bars, and the
   file-side P-B1 cross-check (must still read keys-fg-p1b.json's own
   rows verbatim) are untouched. Confirm by timestamps + commit order
   that the amendment layer AND results/postrepair-func-column-exp043.json
   were committed (3deeabf) BEFORE the run landed (results + transcript
   committed in the RUN LANDED commit).
2. **COLUMN ASSEMBLY re-verified independently.** Rebuild the post-repair
   column from keys-fg-p1b.json + battery-r1r3-cohort-results.json by my
   OWN code (9,581 stored byte-matched + 247 gcorrupt + 32 sliver + 140
   g140; all keys 64-hex; emitted keys byte-exact vs the battery JSON;
   the battery's `stored` fields byte-match the file's stored keys; the
   file's null-func rows are exactly the G-140 net set) and byte-compare
   (func, stratum per n) against the committed
   results/postrepair-func-column-exp043.json.
3. **SPOT RE-DERIVATIONS from the LCG stream** (my own code, construction
   pinned from the prereg/executor: LCG(20261120), v() = F(next(g) % 5 − 2),
   14 draws/net in order W1(2×2), b1(2), W2(2×2), b2(2), outw(2),
   rp.Net([2,2,2,1], [(W1,b1),(W2,b2),([outw],[F(0)])]); func_key =
   sha(json.dumps(region, sort_keys=True, default=str)) = FG-P1 verbatim;
   arr_key = sha(sorted [[str,str,str]] walls-only tuple). Named spot
   nets (≥5, spanning the strata):
   - **n=70 and n=125** — the top minimal-pair exhibit: my arr keys must
     be EQUAL, my func keys must DIFFER, both must equal the column's
     entries, and the recorded walls/terms must match my rebuild.
   - **n=205** — sliver stratum (battery sliver list, W=6).
   - **n=17** — gcorrupt stratum (first battery gcorrupt row).
   - **n=113** — G-140 sweep-skip net (must BUILD under the repaired
     machinery; func key must byte-match the G-140 emission).
   - **n=1** — stored-matched stratum (trivial baseline).
   - **a degenerate nf=0 net** — located by my own scan (first n whose
     region has zero walls), rebuilt + keys verified vs the column.
   - **one duplicated-func pair from the column** (two n sharing one
     recorded func key, both outside the spot set) rebuilt to check the
     refinement invariant spot-wise: same computed func key ⟹ same arr
     key.
4. **THE H ARITHMETIC.** Recompute H(func) over the full-10k distribution
   from the committed column (Shannon base-2, my own code); compare vs
   recorded 11.51888108875786 within F3 tolerance (>1e-9 = prominent
   record). Verify distinct counts arr 6,399 / func 8,008 / par 10,000 /
   struct 5,030. Recompute gap = H(func) − H(arr) and gap_frac; verify
   gap 0.74783245599065 and fraction 6.4923%. Singleton fractions
   (arr 91.37% / func 96.73%): per-net arr keys are NOT stored by the
   frozen executor, so arr-side singleton fraction is verified
   ARITHMETICALLY from the recorded split distribution + distinct counts
   (I state which route I used); func-side is checkable directly against
   the column.
5. **THE SPLITS CENSUS.** Verify the 535/6,399 split count and the
   largest-24 class ARITHMETICALLY from the recorded data (sum of the
   recorded split_size_distribution = 535; its max key = 24; consistency:
   nets accounted, split multiplicity vs func-class count). Spot-verify
   ≥2 of the 5 LCG-replay minimal-pair exhibits end-to-end by my own
   rebuild (chosen: exhibit 1 nets 70/125 and exhibit 2 nets 306/986):
   same recorded arr_key, walls byte-identical, terms differing, both
   func keys equal the column's.
6. **THE BINDING-BAR REGIME VERDICT.** From MY recomputed numbers:
   6.4923% < 10% ⟹ ARRANGEMENT-DOMINANT fires; the >0.5 branch correctly
   ruled out (6.49% ≪ 50%); the middle reading correctly inapplicable.
   Falsifier A reading: 6,399 ≥ 50 ⟹ NOT ensemble-limited. Falsifier B
   reading: refinement PASS (my spot check + the executor's full-pass
   claim cross-read). All three against the prereg's verbatim bar text.

## Falsifiers (mine; firing = STOP, record, report — never adjudicate)

- **F0** my column rebuild diverges from the committed one → STOP.
- **F1** any float in a decision path (anything that changes a verdict,
  key, or set membership) → KILL.
- **F2** any spot re-derivation contradicting the recorded evidence →
  STOP, record exact evidence, report.
- **F3** my H recomputation differing beyond summation-order tolerance
  (>1e-9) → record prominently.
- **F4** the code-diff audit finds a change beyond the amendment's
  declared scope → STOP, record, report.

## Cost discipline

Minutes-scale, target ≤ 10 CPU-min: NO full-corpus re-run (the executor's
23 CPU-min pass stands; I re-derive spots, not the census; duty 2 and duty 4
are file-side arithmetic, not rebuilds). nice 19 where compute runs.
ps-audit done at lane start (clean). STAGE if a heavy non-exp-044 job
appears.

## Report at lane close

Verdict per duty (CONFIRMED/DIVERGENT), every divergence with exact
evidence, overall second-hand verdict (CLEAN / CATCHES-FOUND with
severity), then the CRITIC-PROTOCOL tail registration.

---
---

# RESULTS (lane close, 2026-11-21 ~22:21 CET — all work first-hand)

Commit chain: 3a97579 (plan, write-first) → 7f3407a (duties 2+4
file-side) → 0cf21e8 (duties 3+5 spot rebuilds) → this report + the
tail registration. Scripts: `duty2_4_column_and_H.py`,
`duty3_5_spot_rebuild.py` (my own code; construction pinned from the
prereg + the committed executor; never importing probe_l92.py /
l78-fg-p1-verify2.py; machinery loaded via run_fd27 exactly as the
prereg pins). Cost: ~2.5 CPU-min total (the 1,000-net spot scan +
file-side passes), nice 19, well under the 10 CPU-min target; no
full-corpus re-run; ps-audits at lane start and before compute (no
heavy job running; exp-044 artifacts present but not in flight).

## Duty 1 — CODE-DIFF AUDIT of the amendment: CONFIRMED

`git log --follow` on run_exp043.py: exactly two commits — f1a6fc4
(registration 2026-11-20 15:07) and 3deeabf (pre-launch amendment
2026-11-21 21:51:53). The diff 3deeabf^..3deeabf contains exactly
FIVE hunks, all within the orchestrator-approved scope:
1. dated amendment header comment (docstring);
2. the POSTREPAIR_KEYS path constant;
3. the join-target load block (abort if missing / not 10,000 rows)
   + `by_n = {r["n"]: dict(r, func=pr_func[r["n"]]) for r in fg_rows}`
   replacing `by_n = {r["n"]: r for r in fg_rows}`;
4. the "JOIN OK" print string (now names the post-repair column);
5. the results-JSON label `join_vs_fg_p1b` → `join_vs_postrepair_column`.
Untouched (verified absent from the diff): lcg/sha/H/net_at and the
main measurement pass; the refinement-invariance check; the splits
census code; the entropy computation; the binding-bar regime logic;
the file-side P-B1 cross-check (still iterates keys-fg-p1b.json's own
rows verbatim). NOTE (recorded, not a catch): the splits-census
exhibit pair reads change SEMANTICALLY through `by_n` (no textual
census diff) — exactly the disclosed, orchestrator-endorsed effect
(bd98b15 point 1: serving the stale stored column there would have
fabricated false minimal pairs via the 279 stale keys).
Ordering verified: the amendment commit carries the post-repair
column (50,002 lines) + the assembler + the README amendment layer at
21:51:53, BEFORE the run (launched 21:52; transcript written 22:16;
RUN LANDED 65764fb 22:17:14; adjudicated bd98b15 22:18:17). The
working-tree run_exp043.py is byte-identical to 3deeabf (empty git
diff); results/ is unchanged since 65764fb; only the README gained
the adjudication layer. The transcript itself carries the amended
print strings ("JOIN OK: … vs the post-repair column (amendment
2026-11-21)"), proving the run executed the amended script.

## Duty 2 — COLUMN ASSEMBLY re-verified independently: CONFIRMED

My own assembler (independent code, not a call of the executor's)
rebuilt the column from keys-fg-p1b.json +
battery-r1r3-cohort-results.json: strata disjoint and unique
(247 gcorrupt / 32 sliver / 140 g140; battery gnoreg_matched 9,581 ==
10,000 − 279 − 140); every one of the 279 battery `stored` fields
byte-matches the file's stored key; the file's null-func rows are
EXACTLY the G-140 net set; all 10,000 keys 64-hex; emitted keys
byte-exact vs the battery. **My rebuilt column is BYTE-IDENTICAL to
the committed postrepair-func-column-exp043.json — same sha256
(7d207290d55acfe5489f5ffe8202a50ae5f949856419c3f8b0ab6a46f54bdb84),
strata 9,581/247/32/140.** Cross-check: my 9,860-survivor-stratum
recompute reproduces the λ140-adjudicated D018 census numbers to the
digit (H_func 11.527527862565071, distinct 7,923). F0 NOT fired.

## Duty 3 — SPOT RE-DERIVATIONS from the LCG stream: CONFIRMED

Ten nets rebuilt from LCG(20261120) with my own harness (14 draws/net,
order W1(2×2),b1(2),W2(2×2),b2(2),outw(2); v() = F(next(g)%5−2);
func_key = sha256(json.dumps(region, sort_keys=True, default=str));
arr_key = sha256(sorted walls-only [[str,str,str]] tuple)). My
func_keys byte-match the committed column for ALL TEN, spanning all
four strata: n=1, 70, 125, 306, 986 (stored-matched), n=17
(gcorrupt-emitted), n=113 (g140-emitted — a pre-repair sweep-skip net
that BUILDS under the repaired machinery, byte-matching the G-140
emission: a spot confirmation of the skip-delta), n=205
(sliver-emitted, W=6 walls as the battery records), n=7 and n=14
(the duplicated-func pair chosen from the column: shared key
2417dec8a644…81038ada — which is the ensemble's LARGEST func class,
1,543 nets, the no-wall constant function). The degenerate nf=0 net
located by my own scan: **n=7** (walls exactly empty; arr_key ==
sha256 of the empty tuple). Refinement invariant spot-checked: nets
7/14 share my computed func key AND my computed arr key; pairwise
same-func ⟹ same-arr over all 9 distinct rebuilt func classes —
PASS. The 70/125 exhibit relation reproduced first-hand: MY arr keys
EQUAL, MY func keys DIFFER. F2 NOT fired.

## Duty 4 — THE H ARITHMETIC: CONFIRMED

From the committed column (full-10k, non-skip distribution — the
prereg's own H-scope): my H(func) = 11.518881088757860 vs recorded
11.51888108875786 — **Δ 0.0e+00, identical to every printed digit**
(F3 NOT fired; the orchestrator's Δ 6e-13 and mine are both
summation-order noise well inside 1e-9). distinct func 8,008 exact;
distinct par 10,000 and distinct struct 5,030 verified directly from
keys-fg-p1b.json; H_par 13.287712379549449 and H_struct
11.535025440577137 reproduced exactly. Gap: 11.518881088757860 −
10.77104863276721 = 0.747832455990650 = 6.4923% of H(func) — the
recorded gap_bits and gap_frac_of_H_func reproduced; the recorded
values' internal arithmetic is exact. **Honest scope note (as
pre-registered by the adjudication itself): H_arr is single-route
(the executor's full pass) — per-net arr keys are not in the run
artifacts and a full second route is a full re-run, which my mandate
forbids. My independent evidence for H_arr is structural + spot-level:
the arr_key convention verified end-to-end on 10 nets incl. both
exhibit pairs; the refinement invariant spot-checked; the coarsening
inequalities hold (H_arr < H_func, 6,399 < 8,008); and the verdict is
robust to any conceivable single-route error: flipping the regime
verdict would need H_arr ≤ 0.9·H_func = 10.366993, i.e. 0.404 bits
BELOW the recorded value — five orders of magnitude beyond
summation-order noise, and excluded at the convention level by my
exhibit rebuilds.** Singleton fractions: func-side verified DIRECTLY
from the column (7,746/8,008 = 0.967282717282717, exact); arr-side —
per-net arr keys not being recoverable from the artifacts — verified
ARITHMETICALLY (route stated per duty): the recorded fraction implies
exactly s = 5,847 singleton-net arr classes and 5,847/6,399
reproduces the recorded 0.913736521331458 to every digit; inequality
constraints hold (552 non-singleton arr classes ≥ 535 split classes;
4,153 nets in non-singleton arr classes ≥ 2,254 nets in non-singleton
func classes).

## Duty 5 — THE SPLITS CENSUS: CONFIRMED

Arithmetic from the recorded data (exact integers): Σ split-class
counts = 535 == recorded split_arr_classes; largest class = 24 with
exactly one class at that size (== recorded largest_split_n_funcs);
**the identity 8,008 − 2,144 = 6,399 − 535 = 5,864 holds** (func
classes living in split arr classes Σ size×count = 2,144; non-split
arr classes == singleton-func arr classes) — an exact-arithmetic
consistency web binding distinct_func 8,008, distinct_arr 6,399, the
535 count and the whole size distribution together. TWO of the five
LCG-replay minimal-pair exhibits verified end-to-end by my own
rebuild: exhibit 1 (nets 70/125) and exhibit 2 (nets 306/986) — in
each pair MY arr keys are equal, MY func keys differ, my arr_key ==
the recorded exhibit arr_key, my walls byte-identical to the recorded
walls (and within each pair), my terms byte-match the recorded terms
and differ within the pair (net 70 [[0,0],0],[[-2,0],2] vs net 125
[[0,0],0],[[-4,0],4] — the affine-decoration residue made concrete).
File-side P-B1 cross-check also re-derived by my own code from the
file's own rows: 242 (== recorded; recorded-not-gated, no bars).

## Duty 6 — THE BINDING-BAR REGIME VERDICT: CONFIRMED

The three frozen bars extracted from the prereg and matched against
the README's results-layer transcription: bars 1 and 3 verbatim
EXACT; bar 2 verbatim EXCEPT the inner quote marks around "store the
walls, decorate cheaply" (prereg: double quotes; README: single
quotes — a nesting artifact of the README's own outer double-quoting;
every number, regime label, and word otherwise identical). Recorded
below decision grade: cosmetic; the binding text lives in the frozen
prereg, which is intact. From MY recomputed numbers: gap fraction
0.064922 < 0.1 ⟹ **ARRANGEMENT-DOMINANT fires** (margin 3.5
percentage points — no boundary sensitivity; the comparison is
float-arithmetical but the margin is 54% of the bar); >0.5 branch
correctly ruled out (0.0649 ≪ 0.5); the middle reading correctly
inapplicable (the branches are mutually exclusive and the first
fires). Falsifier A: distinct arr 6,399 ≥ 50 ⟹ NOT ensemble-limited,
correctly read (falsifier_A_ensemble_limited false). Falsifier B:
refinement same-func ⟹ same-arr — executor full-pass (transcript
line, 0 violations), orchestrator-verified, and my spot checks PASS;
correctly read.

## Falsifier ledger (mine)

- **F0 (column rebuild divergence): NOT FIRED** — byte-identical.
- **F1 (float in a decision path): NOT FIRED** — every key, join,
  set-membership, count, and exhibit decision in my verification is
  exact string/integer/Fraction arithmetic; the only float
  comparisons are entropy deltas (recorded, tolerance 1e-9, actual
  0.0) and the bar comparison (margin 3.5 points, recorded).
- **F2 (spot re-derivation contradicting recorded evidence): NOT
  FIRED** — zero contradictions in 10 net rebuilds + 2 exhibits.
- **F3 (H recomputation beyond 1e-9): NOT FIRED** — Δ 0.0e+00.
- **F4 (code-diff beyond declared scope): NOT FIRED** — five hunks,
  all in scope; measurement logic untouched.

## Divergences recorded (both below decision grade, for the
## orchestrator — not adjudicated by this hand)

1. **COSMETIC (severity negligible):** README bar-2 transcription
   swaps the prereg's inner double quotes for single quotes (nesting
   artifact of the README's own quoting); "transcribed verbatim" is
   otherwise exact for all three bars. No bearing on any
   measurement, bar value, verdict, or decision path.
2. **Observation (not a divergence):** the executor's in-file
   amendment comment says "join-target lines ONLY"; the approved
   scope also covers the splits-census pair reads, which change
   semantically through `by_n` without any textual census diff.
   The README amendment layer + the adjudication disclose and endorse
   exactly this; recorded here for completeness.

## Overall second-hand verdict

**CLEAN.** All six duties CONFIRMED first-hand: the amendment diff is
exactly its declared, orchestrator-approved scope; my independent
column rebuild is byte-identical; ten LCG spot re-derivations
byte-match across all four strata with both exhibit pairs and the
refinement invariant reproduced end-to-end; the H arithmetic, the
distinct counts, the gap 0.747832455990650 bits = 6.4923% < 10%, the
split-census arithmetic, the singleton fractions (route stated), and
the falsifier readings all reproduce; no falsifier fired. One
cosmetic transcription note recorded above. The measured
ARRANGEMENT-DOMINANT verdict at probe grade is confirmed by this
second hand — promotion to H007's finding layer is now unblocked
pending the orchestrator's final adjudication per §28. H_arr remains
honestly single-route with strong structural + spot-level second-hand
support (scope note in duty 4) — any FINDING-level prose should carry
that single-route caveat as the adjudication already does.

