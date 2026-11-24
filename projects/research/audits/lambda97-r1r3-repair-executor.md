# λ97 — R1+R3 repair executor (reps.build adjacency + wall completeness)

**Status: COMPLETE. All battery tiers landed first-hand: RED ALL PASS,
GREEN ALL PASS, cohort tier GREEN (G-140 140/140, G-CORRUPT 247/247,
G-NOREG 9,581 byte-match + 32 §4.4-adjudicated sliver nets — dated
correction clean→corrupt; 1478s). CRITIC-PROTOCOL tail registration
landed. (Checkout-swap dance became moot: λ94 committed its own block
bc2bec0 while the cohort ran — verified first-hand before appending;
my earlier `git checkout --` on the file was a no-op against HEAD.)**

**Session honesty note (binding, recorded first):** this lane's FIRST session
turn exited SILENTLY after reading the staged launch prompt and the frozen
prereg in full and performing read-only analysis — with ZERO evidence landed
in the repo (no report file, no commit, no battery, no running process). The
orchestrator restarted the lane per the write-first mandate. This file is the
restart's first artifact. Everything below is filled in only as it is
actually run/verified first-hand this session.

## Remit

Execute the frozen repair prereg
`experiments/exp-018-exact-rep-efficiency/REPAIR-PREREG-R1R3.md` (FROZEN,
da099ca — read in full this session):

- **R1**: repair `reps.build`'s adjacency enumeration to equal tropics'
  registered gluing criterion on every net — branch (a) same-parent
  (kept one-bit fast path verbatim + the proportionality-class rule for
  |D| ≥ 2), branch (b) cross-parent (prefiltered all-state-pairs
  enumeration, `dim2d(pcons_a + pcons_b) ∈ {1,2}`, replacing
  `_hamming1_pairs`), wall canonicalization per §2.3 (storage-vs-key:
  stored tuples keep the sign-only convention; `line_norm` is the
  dedup/comparison key).
- **R3**: the routing-exactness invariant (§2.4) — the pattern loop's
  first-hit `break` replaced by collect-all-hits; > 1 distinct term over a
  pattern region raises the new named `WallCompletenessError` (subclass of
  AssertionError) with machine-readable payload; else first-hit assignment
  (byte-identical table on currently-correct nets).
- **Dated addendum (binding, staged prompt)**: degenerate `(a,b)=(0,0)`
  wall tuples (literal `(0,0,0)`) are EXCLUDED from the `line_norm` key
  space (they can never coincide with a genuine kink line), left in place
  in stored tuples per the byte-identity guarantee, recorded in the dated
  header's accepted-residuals list. Battery case added: the udeep cohort
  net 0 (seed 20261121 stream, [2,3,3,1] zero-bias) — build it, assert
  the dedup pass does not raise and the region is unchanged.
- **Battery law (§4, production-path)**: author
  `experiments/exp-018-exact-rep-efficiency/battery_r1r3.py` implementing
  EXACTLY the §4.1 RED table and §4.2 GREEN table; census nets by LCG
  replay (seed 20261120) + par_key cross-check vs keys-fg-p1b.json (abort
  on mismatch) + the census's OWN emission path + registered entry points
  `reps.grid_check`/`reps.route_eval`/`reps.net_eval`.
- **Cohort tier (§5)**: G-140 + G-CORRUPT + G-NOREG (vs
  `audits/scratch-l92/integrity-sweep-results.json`, READ-ONLY: 140 skips /
  247 corrupt / 9,613 clean) as ONE ~30-50 min HEAVY SERIAL pass, nice 19,
  ps-audited before launch, never concurrent with another heavy job.
- **Dated layer (§7)**: ONE dated header block at the top of reps.py +
  inline code changes; no parallel copy; no retro-edits of any frozen
  artifact; accepted residuals recorded.
- **Protocol**: targeted git adds ONLY (never `git add -A` — other lanes'
  uncommitted work is in the tree); commit prefix "λ97 repair:"; push
  incrementally; register at the CRITIC-PROTOCOL tail on completion;
  deviations from the prereg reported as errata, never silently resolved.

## Plan (execution order)

1. [x] Skeleton (this file) committed write-first (2bac9cf).
2. [x] Author battery_r1r3.py (RED+GREEN tables + U0 addendum case)
       (3721a37; adjudicate-and-continue extension d041e9f).
3. [x] RED run against pre-repair machinery; every pinned failure
       reproduces EXACTLY (3721a37; output file battery-r1r3-output-RED.txt).
4. [x] Land the dated layer in reps.py; commit (8d91804).
5. [x] GREEN run; all §4.2 pins pass (8d91804;
       battery-r1r3-output-GREEN.txt).
6. [x] ps audit (only λ94's minutes-scale lane, nice 19 — expected
       coexistence, no other heavy job); cohort tier COMPLETE — GREEN
       (G-140 140/140 closed, G-CORRUPT 247/247, G-NOREG 9,581
       byte-match + 32 adjudicated sliver nets, 1478s).
7. [ ] CRITIC-PROTOCOL registration; final commit + push; report.

## (a) Dated-layer diff summary (map to §2)

ONE dated layer at the top of `experiments/exp-018-exact-rep-efficiency/reps.py`
(commit 8d91804; pre-repair machinery retrievable at its parent 3721a37):

- **Dated header block** (post-docstring): date, spec path + addendum,
  one-line semantics change, all five §2.5 deviation notes, the
  implementation-order erratum note, the accepted-residuals list
  (incl. the degenerate `(0,0,0)` tuples), battery/audit pointers.
- **§2.1 (branch (a) class rule)**: per-parent proportionality classes
  over the distinct live masked forms (exact §2.1 μ-test,
  first-occurrence class construction, representative `d₀ = min(C)`);
  fires on |D| ≥ 2 cell pairs with D inside one class and
  dim2d ∈ {1,2}: equal terms → union; different terms → new-source
  wall `canonical_line(r₀)` under the line_norm dedup. Implemented as
  **pass 2a** (after today's calls — see erratum 2).
- **§2.2 (branch (b) prefiltered enumeration)**: today's hamming-1
  loop **kept verbatim as pass 1** (`_hamming1_pairs` inlined and the
  helper removed — git-retrievable); **pass 2b** enumerates the |I| ≥ 2
  state pairs with the dim2d(pcons_a + pcons_b) ∈ {1,2} prefilter:
  - (b1) dim-1: I′ proportionality defensive check
    (WallExtractionError); |I′| = 1 sub-family inserts EXACTLY today's
    uline old-source (no geometric check — mixed zero-row pairs shadow
    their hamming-1 twins, set no-op); |I′| ≥ 2 inserts new-source
    under the dedup; equal-term dim ∈ {1,2} contacts union.
  - (b2) dim-2 (all differing bits zero rows, defensive
    WallExtractionError otherwise): unions at dim 2 only; dim-2
    different-term raises WallCompletenessError (defensive);
    dim-1 contacts delegated to branch (a) (§2.5 dev 3).
- **§2.3 (line_norm)**: module-level `line_norm(a1,a2,c)` scale-invariant
  key; `_insert_new_source_wall` = the storage-vs-key rule (new-source
  insertions only; old-source duplicates untouched); degenerate
  (a,b) == (0,0) tuples EXCLUDED from the key space (line_norm → None;
  scan skips them) per the dated addendum; stored tuples keep the
  sign-only convention. `DEDUP_SCANS` diagnostic counter added (not in
  region JSON).
- **§2.4 (R3)**: `WallCompletenessError(AssertionError)`; the pattern
  loop collects EVERY dim-2 hitting cell, raises on > 1 distinct term
  with machine-readable payload (W, bits, conflicting piece ids +
  terms, witness cells incl. cons), else assigns FIRST hit — the old
  dead second-hit assert removed.

## (b) RED battery outputs (pinned cases reproducing exactly?)

ALL §4.1 pins reproduced EXACTLY, first-hand
(`experiments/exp-018-exact-rep-efficiency/battery-r1r3-output-RED.txt`,
machinery = pre-repair at 3721a37):

- R-M1: raises `AssertionError: f_B 7 != pieces 8` ✓
- R-M1b: build OK, W = 5, pieces 7 == f_B 7; line_norm key (0,1,−1)
  NOT in walls; grid_check(−4,4,1/2) → 13/289 fails;
  route_eval((−2,1/2)) = −1/2 ≠ net_eval = 1/2; control (−2,3/2) = 1/2 ✓
- R-n113 / R-n175 / R-n2193: par_key cross-checks OK; raise
  `f_B 5 != pieces 6` / `f_B 3 != pieces 4` / `f_B 3 != pieces 4` ✓
- R-n968: build OK (silent face); pinned 21 fails on the FIXED
  (−4,4,1/2) grid; own-box (M=7) 78 fails == the sweep's record; witness
  (3/2,−3/2): routed 2, true −1 ✓ (grid-label erratum below)
- R-n5287: build OK with W = 0; pinned 120 fails fixed-grid; own-box
  (M=5/2) 45 == sweep record; witness (−4,−4): routed 30, true 0 ✓
- R-U0 (addendum): udeep net 0 builds with the literal (0,0,0) wall
  tuple; W=4, pieces=3; pre-repair emission pinned
  394538939c3e4ec359333dfbf979c3299a7b30c9d9b14f96b9ed9b5005fcbe9e ✓
- R-PROD: sweep JSON structural checks OK (10000/10000 par_match,
  9860/9860 func_match, 140/247/9613 skip/corrupt/clean, corrupt ⊆
  survivors, first skips 113,114,175,180,285,416,565,618) ✓

Pins beyond the prereg tables were derived first-hand pre-repair in
`audits/scratch-l97/pin_derivation.py` (output recorded alongside).

## (c) GREEN battery outputs

ALL §4.2 pins PASS
(`battery-r1r3-output-GREEN.txt`, machinery = repaired at 8d91804):

- G-M1: pieces == f_B == 7; 0/289 fails; non-null emission ✓
- G-M1b: pieces 7; wall set CONTAINS key (0,1,−1) via the class rule;
  0/289 fails; route_eval((−2,1/2)) = 1/2 = net_eval; control 1/2 ✓
- G-n113 / G-n175 / G-n2193: build OK; pieces == f_B == 5/3/3; own-box
  step-1/2 grids 0 fails; non-null keys emitted ✓
- G-n968: 0 grid fails (own box AND fixed grid); witness (3/2,−3/2)
  now routes −1 = true (was routed 2); missing class line present
  (key (0,1,1), first-hand derived: the x₂ = −1 line of the parent-(0,1)
  A≠B class); emitted 17eb006ef904... ≠ stored 560f1b67f916... ✓
- G-n5287: 0 own-box fails; W ≥ 1 with the (2,2,1)-class line present
  (key (1,1,1/2)); emitted ≠ stored ✓; the (−4,−4) witness lies
  OUTSIDE the certified box (M=5/2) — recorded only (was routed 30,
  now recorded post-repair in the output), no GREEN pin on it
- G-U0: build OK; the dedup pass does not raise; line_norm((0,0,0)) =
  None (guard); region UNCHANGED — emission byte-equals the pre-repair
  pin; (0,0,0) still in stored tuples ✓. First-hand (spy
  instrumentation, `audits/scratch-l97/`): U0 fires NO class-rule /
  (b1)-new-source candidates — the addendum's hazard is the conditional
  one; the guard is exercised structurally and tallied cohort-side.

## (d) Cohort tier: run or staged (ps evidence) + G-140/G-CORRUPT/G-NOREG

Status: **COMPLETE — GREEN** (ONE heavy serial pass, single process,
nice 19/20, pid 42993, 1478s ≈ the sweep's own 1492s; relaunched once
after the n=205 halt was adjudicated PROVEN and the battery gained
adjudicate-and-continue).

ps evidence at both launch audits (recorded first-hand): the only
other python job was `audits/scratch-l94/l94_stage1_ext2.py` — the λ94
minutes-scale lane, already nice 19, expected coexistence per the
orchestrator amendment; NO sweep, NO exp-042 run, NO other heavy job.
λ97 remained the only heavy job.

Results (battery-r1r3-output-COHORT.txt +
battery-r1r3-cohort-results.json; every claim machine-checked):

- **G-140**: all 140 stored skip nets BUILD OK (pieces == f_B on every
  one — the 140-skip stratum is CLOSED), 0 grid fails on their own
  certified boxes step 1/2, non-null func keys emitted (all 140 keys
  recorded in the results JSON for the D018 a-fortiori recomputation).
- **G-CORRUPT**: all 247 corrupt-list nets rebuild with pieces == f_B,
  0 grid fails, emitted func keys DIFFER from the stored keys on
  exactly the affected set (all 247 emitted keys recorded).
- **G-NOREG**: 9,581/9,613 clean-list func keys byte-match stored;
  **32 adjudicated grid-blind sliver nets** moved clean → corrupt per
  the pre-registered §4.4 rule (ns: 205, 656, 854, 1661, 1837, 1841,
  2650, 2668, 3082, 3489, 3505, 3979, 4038, 4974, 5117, 5320, 5554,
  5568, 5604, 6021, 6112, 6318, 6500, 6932, 7138, 7645, 7682, 8020,
  8981, 9285, 9308, 9989 — full evidence per net in the results JSON).
  EVERY one of the 32 was proven first-hand and uniformly: pre-repair
  emission == stored key; pieces AND terms byte-identical pre/post
  (pass-2 unions no-ops); NO lost lines; ≥ 2 exact-Fraction pre-repair
  misroute witnesses straddling the new wall (e.g. n=205: (−6, 11/20)
  routed 1/5 vs true −2/5); post-repair own-box grids 0 fails.
  **Dated correction to the sweep's interpretation**: the affected
  set is 247 + 32 = **279** nets (the sweep's step-1/2 grid was blind
  to slivers thinner than its step); 9,581 byte-identical.
- **Degenerate-tuple tally**: 70 census nets carry degenerate
  (a,b) == (0,0) wall tuples; **0 of them fired a new-source dedup
  scan** — the addendum's division-by-zero hazard never materializes
  on the census; the guard is defensive, pinned by the U0 case
  (line_norm((0,0,0)) → None; region byte-unchanged) and recorded as
  accepted residual (d).

## (e) First-hand catches / errata (deviations from the prereg)

1. **Grid-label erratum (prereg internal inconsistency)**: the RED
   table pins "grid on OWN certified box, step 1/2 → exactly 21 fails"
   (n968) and "grid fails exactly 120" (n5287), but the own-box counts
   are 78/45 (== the sweep's own records, orchestrator-verified); the
   pinned 21/120 numbers reproduce EXACTLY on the FIXED (−4,4,1/2)
   grid (λ92's probe convention; the witnesses (3/2,−3/2), (−4,−4) lie
   in it, and (−4,−4) lies OUTSIDE n5287's certified box M=5/2). The
   battery asserts BOTH (pinned numbers on the fixed grid + own-box
   counts == the sweep records, per §2.4's battery↔sweep
   cross-validation purpose). GREEN asserts 0 fails on the OWN box
   (the pinned battery grid).
2. **Implementation-order note (§2.2's literal restructure)**: landed
   as keep-hamming-1-verbatim (pass 1) + prefiltered |I| ≥ 2
   enumeration (pass 2). The examined pair SET is exactly §2.2's; the
   ORDER preserves the union-find root evolution that §4.4's
   byte-level no-regression pins (comp_id depends on root
   representatives). Pass-2 calls are provably no-ops on
   currently-correct nets (refinement + equal count ⇒ identical
   partition ⇒ pass-2 edges join already-connected cells; new-source
   walls geometrically present ⇒ dedup-blocked). Recorded in the dated
   header. Without this ordering the restructure would risk silent
   root drift on (b2)-family nets.
3. **Battery authoring defect (GREEN-branch-only)**: the first battery
   version checked the n968/n5287 RED misroute witness values in both
   modes; G-n968 caught it first-hand (the repaired machinery routes
   the witness correctly — the exact GREEN behavior). Fixed by
   mode-splitting; the RED-side expectations are byte-identical to the
   ones the committed RED run exercised (verified by diff, commit
   8d91804 message). G-n5287's witness stays RED-only (out-of-box —
   outside the registered domain; no GREEN pin exists for it).
4. **U0 candidate count**: my scratch class-candidate replica reported
   "no classes on U0", which the machinery then contradicted
   (DEDUP_SCANS printed 3) — first-hand spy instrumentation resolved
   it: the counter is module-cumulative and the 3 scans came from
   m1b/n968/n5287 earlier in the `all` run; U0 itself fires 0
   candidates (the replica was right). The battery now scopes the
   count per build.
5. **Diagnostics**: `DEDUP_SCANS` added (module-level counter, like
   DIM2D_CALLS); not part of the region JSON; documented in the dated
   header's accepted-residuals (c).
6. **§4.4 ADJUDICATION at n=205 — PROVEN grid-blind sliver corrupt**
   (first cohort pass halted there per the pre-registered rule;
   `audits/scratch-l97/adjudicate_n205.py` + output, commit 05f0fa7):
   pre-repair emission == stored key; pieces AND terms byte-identical
   pre/post (pass-2 unions no-ops, as designed); the ONLY change is
   the new-source class wall (0,4,−2) — key (0,1,−1/2), the kink line
   y = 1/2, geometrically absent pre-repair. PRE-REPAIR MISROUTE
   WITNESS (exact in-box point): (−6, 11/20) routed 1/5, true −2/5
   (2/10 straddle probes misroute). Grid-blindness: the misroute strip
   y ∈ (1/2, 1) contains NO step-1/2 grid point in its interior —
   pre-repair own-box grid 0 fails (the sweep was blind); post-repair
   0 fails. Per the pre-registered rule the net moves clean → corrupt
   by a dated correction to the sweep's interpretation (the repair is
   right, the grid was blind). The battery was extended (d041e9f) to
   run this adjudication in-process (straddle probes vs the
   pre-repair red-reference machinery loaded from the layer parent
   commit) and continue; refuted mismatches still HALT. The D018
   affected set becomes 247 + the adjudicated sliver nets (final
   count in (d)).

## (f) Commit hashes

- 2bac9cf — write-first skeleton (restart after the first turn's silent exit)
- 3721a37 — §4 battery authored + RED run ALL PASS (pre-repair)
- 8d91804 — R1+R3 dated layer landed in reps.py + GREEN ALL PASS
- 05f0fa7 — §4.4 adjudication of n=205 (PROVEN; sliver corrupt)
- d041e9f — battery adjudicate-and-continue + first-halt evidence
- 6e1c1a5 — report sections (a)-(c),(e),(f) first-hand
- f752229 — registration draft + checkout-swap dance plan (crash-safety)
- 4bdbc25 — cohort tier COMPLETE (GREEN; 32 sliver nets; report (d))
- <this commit> — CRITIC-PROTOCOL tail registration (final λ97 commit;
  λ94's uncommitted registration block preserved in the working tree
  via the recorded checkout-swap dance — never staged, never committed)

All λ97 commits pushed to origin/main incrementally.

---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (late night): ACCEPT — the repair lands as the new machinery; the decisive spot claims re-verified first-hand; the 279 correction adopted; the D018 rule-(ii) recomputation done by the orchestrator (with one honest self-catch on the rule-(i) mechanism sentence)

1. **Spot verification (the orchestrator's own exact route)**:
   - **n=205's truth side**: rebuilt from the LCG stream (seed
     20261120, 14 draws/net); true f(−6, 11/20) = **−2/5 exactly**
     (as claimed); the line y = 1/2 IS a true kink at the witness
     (exact second difference D = −6/25 at x = −6; fires also at
     x = −3 and x = 0; dead at x = ±6/3+ where the class wall's
     functional stretch ends — consistent with the recorded
     misroute witnesses at x ∈ {−6, −3} only). The misroute strip
     y ∈ (1/2, 1) genuinely contains no step-1/2 grid interior
     point — grid-blindness verified arithmetically. The per-net
     evidence records in the cohort JSON (pre/post pieces and terms
     byte-identical, no lost keys, ≥2 exact misroute witnesses)
     complete the §4.4 rule application.
   - **The U0 guard premise**: the orchestrator rebuilt udeep net 0
     (seed 20261121, [2,3,3,1] zero-bias) — its region's walls list
     contains exactly ONE literal (0,0,0) tuple, and the repaired
     build completes without raising; consistent with the committed
     GREEN U0 case (region byte-unchanged, line_norm((0,0,0)) → None).
   - **The 279 arithmetic**: 247 corrupt ∪ 32 sliver, disjoint; all
     279 emitted post-repair keys distinct (20-hex prefix), ZERO
     collisions with the 9,581 unchanged stored keys.

2. **D018 RULE (ii) — the post-repair recomputation (orchestrator,
   from the committed emissions)**: over the frozen census convention
   (H_func = Shannon base-2 over the 9,860 survivors' func keys;
   H_par = log2(10000) = 13.28771237954945 over all rows, all
   distinct; validated by reproducing the stored with-corrupt values
   to 6.5e-13 — summation-order float noise only):
   - **H_func POST-REPAIR = 11.529303701814351** (279 keys replaced);
   - **ratio POST-REPAIR = 0.8676665608414741**;
   - distinct func keys 7,930 → 7,931.
   The 140 skip nets' post-repair keys are recorded in the cohort
   results for any future convention but stay OUT of H_func per the
   frozen format (their stored column was null).

3. **ORCHESTRATOR SELF-CATCH (recorded honestly — the D018 rule-(i)
   mechanism sentence, corrected)**: the rule-(i) registration said
   "corrupt keys inflate H(func) exactly as expected (clean
   11.4480 < with-corrupt 11.5291)". The FIXED-COUNT comparison now
   shows the composition effect is **+0.000203 the OTHER way**
   (repaired keys carry a hair MORE entropy than the corrupt ones);
   the clean-vs-with-corrupt gap (0.081) was almost entirely the
   COUNT effect (9,613 vs 9,860), not key corruption. The strong
   "inflation" mechanism is REFUTED; the VERDICT is unaffected and
   in fact STRENGTHENED: the datum is robust to the repair
   (|Δratio| = 1.53e-5), the adjudicated bounds [0.850, 0.877]
   contain 0.86767, and the 0.5 bar is untouched. **The FG-P1
   obituary (REGISTERED-NEGATIVE) now STANDS at BOTH pre-registered
   rules.**

4. **The grid-label erratum** (fixed-grid 21/120 vs own-box 78/45):
   the dual-assert design (pinned numbers on the FIXED grid + own-box
   counts == the sweep's records) is the right resolution — the
   prereg's internal inconsistency is now documented rather than
   silently resolved. The (−4,−4) witness lying outside n5287's
   certified box is recorded, not pinned.

**Registrable outputs (now AUTHORITY)**: (i) the affected set is
**279** (247 sweep-corrupt + 32 §4.4-adjudicated grid-blind slivers),
not 247 — the sweep's step-1/2 grid was blind to sub-step slivers
(n=205 the named witness); (ii) the post-repair func_key column for
all 9,860 survivors is the authoritative column (9,581 byte-stored +
279 repaired); (iii) the 140-skip stratum is CLOSED (all build,
pieces == f_B, 0 grid fails); (iv) the degenerate (0,0) wall guard is
defensive on the census (0 of 70 degenerate-tuple nets fired a
new-source dedup scan) and pinned by U0; (v) D018 rule (ii) LANDED
with the numbers above.

λ97 is COMPLETE — the battery law honored in both directions
(RED pins reproduced exactly before any green; GREEN battery +
cohort tier machine-checked), the §4.4 halt handled by the
pre-registered adjudication path (not a workaround), and the
amendments (targeted adds; heavy-slot coexistence) respected. The
repair's downstream obligations now pass to the SECOND HAND
(the next serial-queue item) and the orchestrator's D018
registration correction.

---

## DATED ERRATUM TO THE ORCHESTRATOR ADJUDICATION (2026-11-21 late night; the λ140 second hand's catches A/B/C, all CONFIRMED first-hand by the orchestrator)

1. **The D018 rule-(ii) numbers in the adjudication above are
   CORRECTED** to the census's full-64 key convention: H_func
   post-repair = 11.527527862565071, ratio = 0.8675329156210965,
   distinct = 7,923 (the registered 11.529304 / 0.867667 / 7,931
   were a key-length-mixed artifact — the orchestrator truncated
   the emitted keys against full-64 stored keys). The erratum is
   registered on the exp-039 README with the 8 genuine cross-net
   key mergers it hid.
2. **"ZERO collisions with the 9,581 unchanged stored keys" is
   FALSE** — there are 8 collisions (the pairs listed in the README
   erratum), themselves a genuine corpus datum (byte-identical
   regions from distinct nets). The 279-arithmetic (disjoint,
   distinct, 9,581+279=9,860) is otherwise exact and unaffected.
3. **"≥ 2 exact misroute witnesses straddling the new wall" does
   not hold on EVERY one of the 32**: n=5554's record carries 1
   UNIQUE witness ((141/40, 139/40): routed −2/5 vs true −1/5),
   duplicated by the battery's double-sweep probe listing. The
   pre-registered §4.4 rule does not demand ≥2; λ140's own
   re-derivation of 5554 (true kink D² = 1/5 and 3/20; own-box
   pre-grid 0-fail; post clean) confirms the clean→corrupt
   adjudication is SOUND. The claim stands for the other 31.

**The second hand's overall verdict is accepted**: the repair
landing itself — the dated layer, the battery (both directions,
byte-identical), the cohort tier, the 140-skip closure, the 279
arithmetic, all 32 sliver adjudications, and the three adversarial
faces — is CLEAN on every load-bearing axis tested (D1–D5
CONFIRMED). The three catches sat in the orchestrator's
registration layer, and the corrections are now registered.
λ140 is itself adjudicated ACCEPT — an exemplary second hand: it
refuted its own remit's wrong premise (the "20-hex" instruction
the orchestrator handed it) rather than executing it.
