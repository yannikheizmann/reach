# λ181 (unit 197) — W13-B VALUE-LADDER-4B: the 11-value grid's remaining ids 1001..2000 built and the recurrence count read at the MATCHED 2,000-net scale — λ178 §13.3's named cohort-size confound settled both ways

- **Status: SKELETON — write-first, frozen and committed + PUSHED BEFORE any
  implementation or measurement (the λ79/λ90/λ134/λ135/λ136/λ155/λ165/λ172/λ178
  lesson). Results append below as dated layers only, never retro-edited.
  PROVISIONAL (§28 two-hands regime) until the orchestrator's first-hand
  adjudication.**
- **Fired**: 2026-11-22 (clock-read at compose: Sun Nov 22 04:30:08 CET 2026),
  by the orchestrator per the wave-13 register's ADJUDICATED disposition
  (audits/lambda179-wave13-register/report.md §W13-B l.162 + the adjudication
  layer: "W13-B FIRES NOW (slot 2 — the matched-scale read, independent of
  W13-A)"). Lane: **λ181 / unit 197**, minutes-class compute lane, nice 19,
  **≤ 15 CPU-min hard ceiling (all stages incl. the wrapper re-run)**, single
  process (no parallel heavy work launched from here; exp-045's heavy tail
  alive — read-only process-table check this session: PID 55101, ~362 CPU-min —
  coexistence within the minutes policy, NEVER touched, never screened
  against as if free).
- **Spec basis (binding, read FIRST-HAND in full BEFORE this file was
  written)**: the wave-13 register §W13-B (audits/lambda179-wave13-register/
  report.md l.162, the frozen bar row + the grounded-datum column) + the
  register's orchestrator adjudication layer (l.195–223, the firing ruling:
  "every fired lane transcribes its bar VERBATIM from this register; every
  lane consumes its own unit singly at close (the next fired lanes take
  λ180/196 and λ181/197)"); the firing prompt (this lane's register-item
  transcription); **audits/lambda178-value-ladder4/ IN FULL** (report.md
  incl. §0–§13.4 + the adjudication layer — THE direct predecessor whose
  §13.3 named the cohort-size confound this lane settles: "a
  same-cohort-size 5th point (if ever fired) would settle the raw-count axis
  cleanly"; its §2 F2 formula, §3 declared grid, §5 operationalizations,
  §6 wrapper protocol are the machinery this lane REUSES VERBATIM);
  `l178_grid_census.py` (the pinned 11-value generator — sha256 re-hashed
  first-hand this session == 179f9eec6a711016116af1f7df77b0c1a8acc4a74b3ddf5
  dd0e55d17a73b2fbb, re-pinned byte-exact at L0) + `l178_executor.py` (the
  generalized pipeline whose stage bodies this lane reuses importlib-direct;
  the accounting functions reused from `l155_lineshare.py` itself, loaded
  importlib-direct; Engine-1 `cellcensus.py` sha256 asserted at load ==
  18f7c247da783ab36d2b6585f7333d8b724bd5a114314e5e84c8ea20a5973e91,
  re-hashed first-hand this session); the λ178 frozen machine records
  (re-pinned first-hand this session, sha256[:16]: census-records-grid11.jsonl
  9abdcf2e54aa4347 / l178-grid-l1.json 8e360e7908ee548c /
  l178-grid-l1-lines.jsonl cea3f1e0871059ed /
  l178-grid-l2.json 37181152f70acd8b); **audits/lambda155-line-share/**
  (the four riders binding every restatement) + λ165 + λ172 (the frozen
  comparison columns); STATE.md tail convention; the CRITIC-PROTOCOL ledger
  tail (NEXT FREE λ180/196, held by the concurrently-firing W13-A lane
  λ180/196 per the adjudication's own slot assignment — this lane consumes
  **λ181/unit 197** at its close, unit = λ+16 arithmetic: 181+16=197 ✓,
  verified first-hand against the ledger tail this session; the tail is
  RE-READ in full before EVERY commit — if W13-A's amendment has not yet
  landed, this lane's amendment still advances the marker past THIS lane's
  unit only per the single-consumption protocol, appends only, never a
  retro-edit, never a double-consume; any discrepancy = a dated note).

---

## 0. BINDING GATES (declared before any work)

1. **First-hand reads (DONE at skeleton time, BEFORE this file was
   written)**: all substrates listed in the header; the register §W13-B row
   in full; the λ178 lane in full incl. its adjudication layer §13; the
   ledger tail first-hand. **The lane's own targeted novelty scan runs AFTER
   this skeleton is committed (control probe first; failures recorded +
   retried; scan-grade only) and lands as the dated §8 layer** (the λ174/λ179
   register precedent); the standing engaged set carried; no scan treated as
   exhaustive.
2. **Compute policy**: ≤ 15 CPU-min total hard ceiling (all stages incl. the
   wrapper re-run); nice 19; single process; ps-audit at run start (exp-045
   heavy tail alive ~362 CPU-min, PID 55101 — coexistence within policy,
   NEVER touched); minutes-lane discipline (no parallel heavy work).
3. **Discipline (binding)**: exact `fractions.Fraction` in EVERY line key,
   count, byte sum, reference count, P\*, and bar decision (F3: any float in
   a line key, count, or accounting path = KILL; floats only in timing
   records and declared display-descriptive columns, never decision paths;
   the λ170 §11.7 display-column rule: the ≥ 778 / ≥ 50% / ≥ 90% / ≥ 95%
   comparisons via exact integer cross-multiplication, NEVER from ≈
   displays). NEVER sign-only dedup (the λ150 G2 lesson — the frozen engine
   runs the normalization, sha-pinned at load, never reimplemented).
   `probe_pair87.py` and `l78-fg-p1-verify2.py` NEVER imported. Read-only
   EXCEPT `audits/lambda181-value-ladder4b/` (+ the STATE.md tail at close +
   the ONE dated CRITIC-PROTOCOL amendment at close). **The concurrent W13-A
   lane's files (audits/lambda180-*/) NEVER opened, never read, never
   staged** (its status read at the ledger tail + git log only, never
   depended on, never screened against as if free); **the closed λ178 lane's
   files read-only throughout** (its `census-records-grid11.jsonl` is joined
   BYTE-EXACT, never rewritten, never appended to — this lane's builds go to
   THIS directory's own records file, asserted ≠ the λ178 path in source);
   exp-045 NEVER touched; the untracked verify-output.txt NEVER staged.
   Targeted git adds only (never `git add -A`). Results PROVISIONAL (§28);
   both-way bar reading; graded middles reported as measured, never
   elevated; bar text VERBATIM, never shopped.

---

## 1. The object (register §W13-B l.162, read verbatim at firing)

> **W13-B VALUE-LADDER-4B**: The 11-value grid's remaining ids 1001..2000
> built; the recurrence count read at the matched 2,000-net scale — settles
> λ178 §13.3's named cohort-size confound.

**The confound being settled (λ178 §13.3 verbatim context, read first-hand)**:
λ178 measured the 11-value grid's recurrence count **609 on the F2-fallback
1,000-net cohort** (clean denominator 942) while λ172's 778 — the family's
first rise — was measured at **2,000-net scale** (clean denominator 1,871).
The raw-count clause compared across cohort sizes; λ178's §13.3 adjudicated
read: "the raw-count 'peak at 9 values' is measured-on-this-cohort, its
cohort-size confound standing; a same-cohort-size 5th point (if ever fired)
would settle the raw-count axis cleanly." **THIS LANE IS THAT POINT**: it
builds the grid's REMAINING ids 1001..2000 (the second half of λ178's own
declared 2,000-net cohort — λ178's F2 fallback stopped at 1,000; the scope
1001..2000 was λ178's own declared second half, never built) and reads the
recurrence count on the **COMBINED 2,000-net cohort** (the 1,000 registered
λ178 records, joined byte-exact and never re-measured, + this lane's 1,000
new ones) — the raw count read at the SAME built-cohort scale as λ172's 778.

**The decisive question**: does the raw count at matched scale sit **≥ 778**
(the raw-count "peak at 9" dissolves into the cohort-size artifact; the
family's rise extends at matched scale) or **< 778** (the cardinality-axis
boundary is real)? Both readings pre-registered, never shopped.

**λ155's riders (binding on every restatement — ALL FOUR carried on every
restatement this lane makes)**: (a) the line table is a declared AUXILIARY
structure — per-net and per-class accounting only, never a corpus-level
primary-storage claim; (b) the P-grid is convention-dependence-as-data —
every restatement carries the grid's own value(P) grid; (c) the
discrete-grid mechanism is NAMED on every restatement; (d) no
continuous-distribution claim (the 2609.32695 Kac-Rice boundary: there
exact recurrence is measure-zero) and no asymptotic claim.

**The mixed-convention axis (stated on every restatement)**: the 5-value
integer grid → the 7-value quarter-grid → the 9-value integer grid → the
11-value integer grid (5-int → 7-quarter → 9-int → 11-int); this lane
measures the FOURTH convention at matched 2,000-net scale, never a new
convention.

---

## 2. THE FROZEN BARS + FALSIFIERS (transcribed VERBATIM from the register
## §W13-B l.162 / the firing prompt — quote, never paraphrase)

> **BAR-COUNT-RESOLVES-UP** fires iff recurrence ≥ 778 at 2,000-net scale
> AND no collapse clause (the raw-count "peak at 9" dissolves into the
> cohort-size artifact; the family's rise extends at matched scale);
> **BAR-COUNT-PEAK-CONFIRMED** fires iff < 778 at matched scale (the
> cardinality-axis boundary is real). The collapse clauses = λ178's frozen
> set VERBATIM (distinct lines ≥ 95% of slots; sharing < 50% of walled;
> P\* < 0). Both registrable; graded middles (a count in (609·2-projected,
> 778) without collapse; P\* non-monotone) reported as the measured table.

**λ178's collapse-clause set, carried VERBATIM (λ178 §2/§5, the frozen
operationalizations)**: distinct lines ≥ 95% of slots (A1:
distinct·20 ≥ 19·slots over slots > 0); sharing < 50% of walled (A2:
walled == 0 OR sharing_nets·2 < walled); P\* < 0 — arithmetically
unreachable when P\* is defined (e_l ≥ 1 ∧ n_l ≥ 2 ⟹ bytes-saved ≥ 0 ∧
references > 0), so the clause's substance is DEFINEDNESS (A3: an empty
recurrence table, refs == 0, reads toward the negative side, reported as
such, never shopped).

**Falsifiers / wrappers (frozen)**:
- **F1 = the join integrity check**: this lane's 1,000 new records +
  λ178's 1,000 registered → the combined L1/L2 must reproduce λ178's frozen
  1,000-net columns byte-exact as a subset — **divergence KILL** (two legs,
  §4.L0.4: LEG A the combined file's first 1,000 lines byte-identical to the
  frozen census-records-grid11.jsonl; LEG B the L1/L2 pipeline re-run on
  the λ178 subset byte-identical to the frozen l178-grid-l1.json /
  l178-grid-l2.json mod cpu_seconds + the recurrence-table jsonl
  byte-identical).
- **MACHINE WRAPPER VERDICT REQUIRED**: snapshot → re-run THIS lane's new
  pilot ids → byte-compare timing-class-only → restore byte-exact + sha;
  **the cost ledger ISOLATED on the wrapper re-run** (the λ172/λ178 binding
  lesson); verdict recorded in a machine record (the l178-wrapper.json
  pattern), never prose-only.
- **det stage**: this lane's records re-run byte-identical mod timing.
- **F2's formula explicitly NOT APPLIED** (declared scope — §3): the
  λ172/λ178 projected-vs-13-min formula does NOT bind this lane (the scope
  ids 1001..2000 is λ178's own declared second half, not a from-scratch
  full-cohort decision); the honest all-in cost is measured and recorded
  against the ≤ 15 CPU-min ceiling (§6).
- **F3 floats-kill** (the λ170 §11.7 rule, §0 item 3).

---

## 3. THE DECLARED SCOPE (frozen HERE, before any measurement)

1. **The new ids: 1001..2000, in id order** — the second half of λ178's own
   declared 2,000-net variant-universe cohort (λ178 §3: "variant-universe
   net ids 1..2000 in id order … the 2,000-net prefix of the variant
   universe"; its F2 fallback built ids 1..1000 only). The id-generation
   convention is UNCHANGED: `census_net(nid, params[nid - 1])` with
   `params = build_params()` (the LCG stream `lcg_stream(20261120)`, the
   draw order, the architecture [2,2,2,1], the census box ±4, every
   exactness convention — the pinned `l178_grid_census.py` machinery,
   importlib-direct, sha re-pinned byte-exact at L0). Every parameter value
   of every new record lies in the declared 11-value set {−5,…,5} (asserted
   at L0 as a battery over the new ids' draws).
2. **The combined cohort (PRIMARY)**: the 2,000 records = λ178's 1,000
   registered records (joined BYTE-EXACT from the frozen
   `census-records-grid11.jsonl`, **never re-measured, never rewritten**)
   + this lane's 1,000 new records (ids 1001..2000). Clean denominator :=
   status `ok` ∧ ¬`stratum.flagged` (the λ134/λ155/λ165/λ172/λ178
   convention, applied WITHIN the combined cohort). **The full L1/L2
   columns are re-read on the COMBINED cohort** — the recurrence count,
   distinct/slots density, sharing/walled, LIVE ladders, the storage
   accounting, the P-grid, per-class P\*, the carrier read: ALL at matched
   2,000-net scale.
3. **The second-half co-report (SECONDARY, never gating)**: the L1/L2
   pipeline additionally run on this lane's 1,000 new records ALONE (ids
   1001..2000) — the per-half decomposition the confound question invites
   (does the new half alone look like λ178's first half? do the halves share
   their recurrence lines with each other?). Labeled SECONDARY throughout;
   the bars are read on the COMBINED cohort ONLY.
4. **The F2 formula NOT APPLIED (declared)**: λ178's 13-min F2 formula was
   its own from-scratch full-cohort decision; THIS lane's scope is the
   already-declared second half at a measured per-net cost (λ178's pilot
   mean 0.4511 CPU-s/net, wrapper 0.4386, run-average 0.488 — the register's
   correction #1 figures, re-verified first-hand this session at
   l178-pilot.json / l178-wrapper.json / l178-cost.json). The honest
   projection: build ≈ 7.3–8.2 CPU-min + wrapper ≈ 1.5 + overhead ≈ 0.1 →
   **all-in ≈ 9–10 CPU-min ≪ the ≤ 15 ceiling** (§6 records the measured
   truth; the pilot CONFIRMS the rate before the full build, never
   assumed).
5. **Declared honest consequences (front-loaded, the λ163 §5 class)**:
   (i) the new ids' per-net census cost, flagged rate, walls/net, and class
   composition are EXPECTED to match λ178's first half (same generator, same
   distribution, disjoint id draw) but are MEASURED and REPORTED, never
   assumed; (ii) the combined count is NOT predicted — the second half
   contributes its own recurrence lines (some shared with the first half's
   609, some new) and the dilution (54.92% singleton vocabulary at the
   first half) may deepen at 2,000 nets (more distinct lines → more
   singletons) or the added nets may push borderline lines over the ≥ 2-net
   threshold — both directions pre-registered; (iii) the per-net recurrence
   density (609/942 ≈ 0.646, the family's highest) is the λ178 shape datum
   the raw count conceals — at matched scale it is re-read as
   count/combined-clean and compared to λ172's 778/1,871 ≈ 0.416; (iv) the
   P\* ladder (7.856 → 8.458 → 8.765 → 8.846) is re-read with the combined
   point replacing the 1,000-net fourth point — monotone or turn, both
   registrable; (v) value(8) is read BOTH ways (PRIMARY and FULL-TABLE,
   never shopped).

---

## 4. THE PROBE (prereg spec, frozen; ≤ 15 CPU-min; nice 19)

### L0 — the pins + THE JOIN INTEGRITY CONTROL ("seconds"; F1 decisive)

1. **Engine pin**: λ127 `cellcensus.py` loaded importlib-direct via
   `l155_lineshare.load_engine`, sha256 asserted at load ==
   **18f7c247da783ab36d2b6585f7333d8b724bd5a114314e5e84c8ea20a5973e91**
   (re-hashed first-hand this lane).
2. **Generator + machinery pins**: `l178_grid_census.py` sha256 re-hashed ==
   **179f9eec6a711016116af1f7df77b0c1a8acc4a74b3ddf5dd0e55d17a73b2fbb**
   (the λ178-registered generator, byte-exact, REUSED importlib-direct —
   no copy made, nothing re-derived); the ast-diff RE-RUN and re-recorded:
   exactly the ONE declared grid expression differs BOTH vs the λ105
   ORIGINAL (`F(next(g) % 5 - 2)` → `F(next(g) % 11 - 5)`, the two
   constants 5→11 and 2→5) AND vs the λ172 copy (the λ165→λ172→λ178
   chain) — anything beyond it is a defect (KILL-class). The pipeline
   machinery is `l178_executor.py`'s `stage_l1_pipeline` /
   `stage_l2_pipeline` / `_build_ids` / `_strip_record_timing`, REUSED
   importlib-direct (never transcribed, never reimplemented); this lane's
   own `log_cost` writes ONLY to this directory's `l181-cost.json`
   (λ178's cost ledger is never written — asserted in source).
3. **The frozen-substrate pins** (re-hashed at L0 into `l181-l0.json`):
   λ178's census-records-grid11.jsonl (9abdcf2e54aa4347…, 1,000 records,
   ids 1..1000 verified sorted-unique), l178-grid-l1.json
   (8e360e7908ee548c…), l178-grid-l1-lines.jsonl (cea3f1e0871059ed…),
   l178-grid-l2.json (37181152f70acd8b…); the λ178-registered frozen
   columns re-pinned (denominator 942; distinct 2,097 over 3,818 slots;
   recurrence 609; sharing 875/884; LIVE 690/692; walled 884;
   bytes-saved 15,224 over 1,721 references; occurrences 2,330; P\*
   15,224/1,721 ≈ 8.846 floor 8; value(8) PRIMARY +1,456 / FULL-TABLE
   −3,416; e_l ∈ [6,13] mean 5,705/609; classes DEG 62/LOW 188/FR
   607/GEN 85 — all verified first-hand this session).
4. **THE JOIN INTEGRITY CONTROL (F1, built-in, decisive)**: LEG A — the
   combined records file (`l181-combined-records.jsonl`) is built by
   concatenating the frozen λ178 records file's BYTES (read-only) + this
   lane's new records file, and its first 1,000 lines are asserted
   BYTE-IDENTICAL to the frozen file; LEG B — the L1/L2 pipeline re-run on
   the λ178 SUBSET (the combined file restricted to ids 1..1000) into TEMP
   outputs must reproduce the frozen λ178 columns byte-exactly:
   `l1 == l178-grid-l1.json` and `l2 == l178-grid-l2.json` on every field
   except `cpu_seconds`, and the recurrence-table jsonl BYTE-IDENTICAL to
   `l178-grid-l1-lines.jsonl` (609 lines; top (0,1,−1) 26 nets).
   **Any divergence = F1 = KILL — the join corrupted the frozen records or
   the pipeline drifted; the probe is void.** The frozen λ178 files are
   read-only throughout (the substrate directory verified git-clean before
   and after every stage).
5. **The grid-value battery over the new ids' draws**: every parameter
   value of the new ids 1001..2000 (1,000 × 14 draws) lies in the declared
   11-value set; the λ178 full-universe battery (140,000/140,000 PASS,
   l178-l0.json) is carried as the frozen precedent, never re-asserted as
   new work.

### L1 — the second-half build ("minutes"; the census-build route)

1. **Pilot (BEFORE the full build — pilot-before-full, frozen)**: build the
   first 200 NEW ids (1001..1200), records appended to
   `census-records-grid11b.jsonl` (resumable, id order); per-net CPU
   mean/max; **the rate is CONFIRMED against the λ178 precedent (0.4511
   pilot / 0.4386 wrapper / 0.488 run-average CPU-s/net)** and the all-in
   projection is recomputed honestly:
   projected_all_in = spent_so_far + pilot_cpu + mean × 800 (remaining new
   ids) + the wrapper rebuild estimate (≈ pilot_cpu) + the L1/L2/det
   overhead (≈ 2 s), compared against the ≤ 15 CPU-min ceiling.
   **The declared cost gate (this lane's OWN rule, replacing the
   not-applied F2 formula)**: if the pilot-measured projection breaches the
   15 CPU-min ceiling, the cohort build STOPS at the largest id prefix
   keeping the projected all-in ≤ 15 CPU-min, the reduced combined scale is
   recorded never silent, and the bars are read at the measured scale with
   the confound standing (the matched-scale question then honestly
   UNSETTLED — recorded, never fabricated). Expected NOT to fire (a breach
   needs mean > ~1.0 CPU-s/net, > 2× the λ178 precedent).
2. **Cohort**: build the remaining new ids (1201..2000) in id order; one
   jsonl record per net; build_fail handling per the frozen conventions
   (counted, flagged-recorded, excluded from the clean denominator);
   flagged/ok split reported for the new half and the combined cohort.
3. **The combined file assembled + F1 re-asserted** (LEG A byte-compare +
   LEG B subset re-run, §4.L0.4) AFTER the build completes.

### L2 — the recurrence census + storage accounting + THE LADDERS RE-READ
### at matched scale ("seconds")

1. **The canon_lines pass** over the COMBINED cohort's clean denominator
   (PRIMARY on-box; the all-walls sensitivity co-reported, the
   λ155/λ165/λ172/λ178 convention); the line multiset; the recurrence table
   (lines in ≥ 2 distinct nets, machine record jsonl); the per-net class
   join (λ141's `group_of` VERBATIM, applied to the combined cohort's own
   census fields).
2. **The storage accounting** transcribed VERBATIM from λ155 L0 / λ165 /
   λ172 / λ178 (the λ142 conventions one granularity down): e_l =
   Σ(len(str(Fraction(v)))+1) over the canonical triple; representative =
   smallest net id inline; bytes-saved = Σ(n_l−1)·e_l; references =
   Σ(n_l−1); value(P) = bytes-saved − P·references at **P ∈ {0,1,2,4,8}**
   (PRIMARY) with the FULL-TABLE sensitivity (P × occurrences)
   co-reported; per-class member attribution; P\* as EXACT FRACTIONS
   (corpus, LIVE, per-class); composition of bytes-saved mass; e_l
   distribution.
3. **THE SECONDARY second-half run**: the same pipeline on the new 1,000
   records alone — the per-half decomposition (§3 item 3), never gating.
4. **THE LADDERS RE-READ AT MATCHED SCALE** (the decisive deliverables):
   the recurrence-count ladder with the combined point at 2,000-net scale
   (637 → 632 → 778 → **the combined count** — the ≥ 778 question); the
   per-clean-net density ladder (0.072 → 0.342 → 0.416 → **combined
   count/combined clean**, read against λ178's 0.646 first-half figure);
   the P\* ladder (7.856 → 8.458 → 8.765 → **the combined P\*** — exact
   Fraction monotonicity comparisons, never ≈ displays); the value(8)
   sign read BOTH readings; the density ladder (3.80 → 25.51 → 33.27 →
   **combined distinct/slots**); the LIVE-sharing ladder (100% ×3 →
   99.71% → **combined**); the carrier read (λ155's top axes' membership +
   mass in the combined table, and the combined table's own top axes);
   walls/net; the four-point comparison table with the combined point
   replacing the 1,000-net fourth point (the mixed-convention axis stated
   on every column).
5. **The bar-decision inputs** (exact Fractions/integers; the read is the
   report's).

---

## 5. OPERATIONALIZATIONS (frozen HERE, before any measurement — λ178's
## frozen §5 VERBATIM, the combined cohort read against its OWN class join,
## plus the matched-scale clauses)

- **Walled cohort W** := clean-denominator nets of the combined cohort
  with ≥ 1 ON-BOX wall entry (the λ155 PRIMARY wall scope). Co-asserted ==
  nets with ≥ 1 canonical line (canon_lines output nonempty); a divergence
  is reported (battery), the on-box-wall reading stays primary.
- **Live-class** := FLAT-RICH ∪ GENERIC per the COMBINED cohort's own class
  join. **live_walled** := LIVE ∩ W.
- **Sharing nets** := clean nets sharing ≥ 1 exact canonical line with a
  DIFFERENT clean net (the λ155/λ165/λ172/λ178 recurrence definition).
- **Slots** := total canonical line slots over the combined clean
  denominator; **distinct lines** := the canonical-line vocabulary size.
- **P\*** := the cohort-level corpus break-even bytes-saved/references,
  EXACT Fraction. Declared honestly (λ178's convention VERBATIM): with
  e_l ≥ 1 and n_l ≥ 2, bytes-saved ≥ 0 and references > 0 whenever the
  recurrence table is nonempty, so a DEFINED P\* is always ≥ 0 — the P\* < 0
  clause is arithmetically unreachable; P\* undefined (empty table, refs ==
  0) reads toward the negative side, reported as such. P\*_LIVE and
  per-class P\* co-reported; the value(P) grid IS the
  convention-dependence-as-data column.
- **BAR-COUNT-RESOLVES-UP** fires iff recurrence_lines ≥ 778 (the combined
  2,000-net cohort) AND NOT collapse-A1 AND NOT collapse-A2 AND NOT
  collapse-A3 — all exact integer comparisons (distinct·20 < 19·slots;
  W > 0 ∧ sharing·2 ≥ W; refs > 0 ∧ bs ≥ 0).
- **BAR-COUNT-PEAK-CONFIRMED** fires iff recurrence_lines < 778 (exact
  integer comparison; the collapse clauses co-reported either way, never
  gating this bar).
- **The graded middle, pre-committed both ways**: a measured count with
  **778 ≤ count < the 609·2 projection (= 1,218, the first half's naive
  doubling)** fires RESOLVES-UP's count clause while the per-net density
  falls below λ178's 0.646 — reported as the measured table (the rise
  extends, the per-net proliferation declines; never elevated either way);
  a count ≥ 778 WITH a collapse clause fires NEITHER bar cleanly — the
  measured table under BOTH readings, never resolved by shopping;
  P\* non-monotone at the combined point = the second graded middle,
  reported as measured.
- **Degenerate denominators**: W = 0 or live_walled = 0 → the corresponding
  clause CANNOT fire (reported as degenerate; the bar is never
  vacuous-passed).
- **Decision tree (pre-committed, both ways)**: measure all inputs →
  report BOTH bars' clause truth values + the graded middle as the measured
  table → the report's read names what fired, never more.

---

## 6. COST BUDGET + THE WRAPPER RE-RUN PROTOCOL (frozen)

- **Ceiling**: ≤ 15 CPU-min total (all stages, L0–L2 + det + wrapper).
  λ178's measured precedent: 0.4511 pilot / 0.4386 wrapper / 0.488
  run-average CPU-s/net (the register's correction-#1 figures). The honest
  projection: pilot ≈ 90 CPU-s (200 new ids) + cohort ≈ 360 (800 ids) +
  pins/join ≈ 1 + l1/l2 combined ≈ 0.3 + secondary ≈ 0.2 + det ≈ 0.5 +
  wrapper ≈ 95 (the 200-id rebuild + l1/l2 re-run) ≈ **547 CPU-s ≈ 9.1
  CPU-min ≈ 61% of the ceiling** — the register's ≈ 9–10 figure; the pilot
  CONFIRMS the rate and the §4.L1.1 cost gate decides (never assumed).
- **The F2 formula NOT APPLIED** (declared scope, §3 item 4); the honest
  measured all-in cost is recorded in `l181-cost.json` and the results layer
  against the ceiling, never silent.
- **Run discipline**: single process, `nice 19`, ps-audit at run start;
  the writer verified EXITED before any output is read; determinism — the
  l1/l2 stages re-run byte-identical (mod `cpu_seconds`, the
  λ105/λ134/λ155/λ165/λ172/λ178 timing-record convention; the
  recurrence-table files byte-identical).
- **THE WRAPPER RE-RUN AT CLOSE WITH THE COST LEDGER ISOLATED** (the
  λ172 §12.2 dated lesson, BINDING; the λ178/λ177 twice-confirmed pattern):
  (a) **ISOLATE THE COST LEDGER** — snapshot `l181-cost.json` + record its
  sha256, REMOVE it so any cost read is FRESH; (b) rebuild this lane's 200
  new pilot ids (1001..1200) from scratch into a TEMP records path (never
  touching the registered `census-records-grid11b.jsonl` or any λ178
  file), timing-stripped byte-compare every rebuilt census record against
  the registered new-records file's first 200 lines (the timing class per
  record: `census.build_seconds`, `census.census_seconds`) — generation
  determinism re-verified at pilot scale (the λ178 declared cost-bounded
  descope idiom carried: the pilot-scale rebuild carries the proof within
  the ceiling; the full-1,000 rebuild would cost ≈ +7.5 CPU-min and is
  never pre-empted here); (c) re-run l1+l2 on the COMBINED cohort into TEMP
  outputs, byte-compare mod `cpu_seconds` + the recurrence-table jsonl
  byte-identical; (d) restore the cost ledger BYTE-EXACT (sha256 asserted
  equal to the snapshot's), the wrapper's own cost appended after the
  restore; verdict recorded in `l181-wrapper.json`. **A wrapper verdict is
  REQUIRED — the λ176 prose-only gap never repeats.**

---

## 7. THE PREDECESSORS' FROZEN COLUMNS (the comparison targets, re-pinned
## first-hand this session from the frozen machine records)

**λ155 (5-value integer grid; l155-l1/l2.json)**: denominator 8,821; 904
distinct over 23,773 slots ≈ 3.80%; **recurrence 637** (per-clean-net
0.072); sharing 7,268/8,821 ≈ 82.4%; LIVE 4,403/4,403 = 100%; bytes-saved
179,664 / 22,869 refs; P\* ≈ 7.856 (floor 7); value(8) PRIMARY −3,288 /
FULL-TABLE −8,384.

**λ165 (7-value quarter-grid; l165-grid-l1/l2.json)**: cohort 2,000 /
clean 1,848; walled 1,646; 1,587 distinct over 6,221 slots ≈ 25.51%;
**recurrence 632** (per-clean-net 0.342); sharing 1,641/1,646 = 99.70%;
LIVE 1,087/1,087 = 100%; bytes-saved 39,193 / 4,634 refs; P\* ≈ 8.458 (8);
value(8) +2,121 / −2,935.

**λ172 (9-value integer grid; l172-grid-l1/l2.json — the 778 the matched
scale reads against)**: cohort 2,000 / clean 1,871; walled 1,724; 2,390
distinct over 7,184 slots ≈ 33.27%; **recurrence 778 (the family's first
rise)** (per-clean-net 778/1,871 ≈ 0.416); sharing 1,715/1,724 ≈ 99.48%;
LIVE 1,307/1,307 = 100%; bytes-saved 42,018 / 4,794 refs; P\* ≈ 8.765 (8);
value(8) +3,666 / −2,558.

**λ178 (the 11-value integer grid's FIRST HALF, ids 1..1000; l178-grid-l1/
l2.json — THIS LANE'S direct substrate)**: cohort 1,000 (the F2 fallback)
/ clean 942; walled 884; **2,097 distinct over 3,818 slots = 54.92%** (the
adjudicated display-corrected figure); **recurrence 609** (per-clean-net
609/942 ≈ 0.646, the family's highest); sharing 875/884 = 98.98%; **LIVE
690/692 = 99.71% (the family's first sub-100% point)**; bytes-saved 15,224
/ 1,721 refs (occurrences 2,330); e_l ∈ [6,13] mean 5,705/609 ≈ 9.37;
**P\* 15,224/1,721 ≈ 8.846 (floor 8)**; P\*_LIVE 13,225/1,493; per class —
DEG 55/6 ≈ 9.17 (floor 9), LOW 1,944/222, FR 11,753/1,323, GEN 1,472/170;
composition FR 77.20/LOW 12.77/GEN 9.67/DEG 0.36%; LIVE mass 13,225/15,224
≈ 86.9%; value(8) **PRIMARY +1,456 / FULL-TABLE −3,416**; classes DEG
62/LOW 188/FR 607/GEN 85; walls/net ≈ 4.09/4.05; sensitivity all-walls
2,124/615; top shared lines (0,1,−1) 26 / (0,1,1) 24 / (1,−1,0) 24 /
(0,1,0) 22 / (1,−1,−1) 18.

**The open question (this lane's decisive content)**: the raw count at
MATCHED 2,000-net scale — ≥ 778 (the peak-at-9 dissolves into the
cohort-size artifact) or < 778 (the cardinality-axis boundary is real)?
Plus the ladder re-reads (P\* monotone or turn; per-net density vs 0.646;
LIVE vs 99.71%; value(8) both readings; the carrier axes at matched scale).
All genuinely open; none predetermined (§3 front-load).

---

## 8. The lane's own targeted scan (DATED LAYER — runs AFTER this skeleton
## is committed; control probe first; failures recorded + retried;
## scan-grade only, never load-bearing; the riders binding)

**Plan (frozen)**: (1) the control probe first (the standing discipline:
"hyperplane arrangement point location preprocessing trade-off") — the
websearch integration's liveness check; (2) **2611.07233 re-engaged
FIRST-HAND** (the register's standing-engaged nearest work — abstract
fetched this date; the four-axis declared delta carried: cross-version
parameter gauges vs function-side measured structure classes;
representative-search storage vs storage-priced exact recurrence lines; and
THIS lane's axis — the generation convention's value-set cardinality at
MATCHED cohort size — entirely absent there); (3) **TWIG 2610.31931
re-engaged FIRST-HAND** (the register's freshest genre neighbour — weights
as shared discrete decisions; declared delta: a weight REPRESENTATION for
compression vs a generation-convention CARDINALITY census of exact
structural recurrence); (4) the targeted cohort-size-matched query set
("cohort size sensitivity exact recurrence census cross-network shared
hyperplanes"; "sample-size dependence duplicate structure detection neural
network ensembles discrete initialization 2026") — **the register's
finding "nothing on cohort-size-matched recurrence reads" re-verified
first-hand**; (5) the standing engaged set carried (2609.32695 Kac-Rice;
the Serra/Hanin–Rolnick/Balestriero–LeCun enumeration line; the
quantization/discrete-parameter line). NO scan treated as exhaustive.

---

## 8. THE DATED SCAN LAYER (2026-11-22, clock-read 04:31:00 CET — run
## AFTER the skeleton commit 99f674c, per the frozen §8 plan; scan-grade
## only, never load-bearing; the riders binding; no scan treated as
## exhaustive)

**Provenance**: the websearch integration was **LIVE** this session — the
control probe first ("hyperplane arrangement point location preprocessing
trade-off": results returned first, per the standing discipline; the
Meiser/vertical-decomposition/Chazelle line surfaced as expected). Then the
two register-flagged first-hand re-engagements + two targeted queries.

- **arXiv:2611.07233 (Koike-Akino, "Neural Compression over Equivalence
  Classes: Exact Gauges and Functional Rate-Distortion", Nov 4 2026) —
  RE-ENGAGED FIRST-HAND this date (abstract fetched)**: parameter-space
  gauge search + controlled functional perturbations for checkpoint
  compression (up to 23.4% Zstandard on SmolLM2/Qwen3). **Declared deltas
  (the λ152/λ155/λ165/λ172/λ178 four-axis set carried)**: cross-version
  parameter gauges of ONE trained model vs cross-net exact rational lines
  of independently generated ensembles; representative search vs
  storage-priced recurrence at a declared P-grid; and THIS lane's axis —
  the generation convention's value-set cardinality read at MATCHED cohort
  size — entirely absent there (their object never leaves one model's
  equivalence class).
- **arXiv:2610.31931 (Ali & Lefkimmiatis, TWIG — "Every Weight Is a Path of
  Shared Discrete Decisions", Oct 22 2026) — RE-ENGAGED FIRST-HAND this
  date (abstract fetched)**: weights as tree paths of shared discrete
  decisions (signs, power-of-two shifts, zero gates, shared tables);
  within-model weight-format compression, 9–15% fewer additions than GPTQ.
  Scan-grade genre note only: the shared-discrete-decisions vocabulary is
  adjacent, the object disjoint (a compression format for trained weights,
  never a cross-net recurrence census, never a generation-grid cardinality
  axis, never a cohort-size-controlled read). No first-hand-read flag
  required beyond this (not a measurement of exact structural recurrence).
- **The targeted cohort-size-matched queries** ("cohort size sensitivity
  exact recurrence census cross-network shared hyperplanes neural network
  ensembles"; "sample size dependence duplicate hyperplane detection
  piecewise linear partition enumeration discrete initialization grid neural
  networks November 2026"): **NOTHING found on cohort-size-matched
  recurrence-count reads** — the register's 2026-11-22 finding ("nothing on
  cohort-size-matched recurrence reads — W13-B") re-verified first-hand
  this date; the nearest surface hits are generic ensemble-size studies
  (prediction ensembles, never exact structural censuses) and the standing
  enumeration line. The axis remains unoccupied.
- **The standing engaged set carried** (not re-flagged): 2609.32695
  Kac-Rice (the continuous-regime boundary — rider (d)'s own credit);
  the Serra 1711.02114/1810.03370, Hanin–Rolnick 2019,
  Balestriero–LeCun 2401.11188, Gaines–Bi ICLR 2026 exact-region-
  enumeration line (all COUNT within one net; none measures cross-net
  exact line recurrence, none the cardinality axis at matched scale); the
  quantization/discrete-parameter line (2606.25087, 2601.21219, PARQ,
  2609.27932 — all compression/training-side, they MOVE parameters onto
  grids, never MEASURE a grid's structural datum).

**Verdict**: scan-grade SCOPED-NOVEL at measurement level; trap risk LOW
(the dedup/compression genre is occupied — 2611.07233 + TWIG both re-engaged
first-hand with deltas declared; the exact-cross-net cardinality axis AT
MATCHED COHORT SIZE is the stake, unoccupied); the riders + the
mixed-convention axis (5-int → 7-quarter → 9-int → 11-int) carried on every
restatement below.

---

## 9. STATUS: RESULTS LANDED (PROVISIONAL §28) — the bar read below is
## this lane's measured reading; the orchestrator's first-hand two-hands
## adjudication decides. Lane close follows: the STATE.md tail (own labels
## λ181/unit 197) + the ONE dated CRITIC-PROTOCOL amendment (consuming
## ONLY λ181/unit 197 → NEXT FREE: λ182/unit 198; unit = λ+16:
## 181+16=197 ✓, 182+16=198 ✓; the tail RE-READ in full before every
## commit; the concurrent W13-A lane holds λ180/196).

---

## 11. RESULTS LAYER (dated 2026-11-22, clock-read 04:42:23 CET; every
## number FIRST-HAND from this lane's committed machine records; exact
## integer/Fraction arithmetic in every decision path; floats only in
## timing records and the declared display-descriptive columns (the ≈
## displays); ALL PROVISIONAL §28 until the orchestrator's first-hand
## adjudication)

**Run provenance**: the committed chain **99f674c** (skeleton,
WRITE-FIRST, pushed before any implementation) → **7dff176** (the §8
scan layer) → the machinery + registered run (this layer; executor
`l181_executor.py`, single process, `nice 19` throughout; ps-audit at
run start — exp-045's heavy tail alive, PID 55101, ~365 CPU-min —
coexistence within the minutes policy, NEVER touched). **Cost: pins
0.335 + pins_bringup_failed_runs 0.673 + pins_superseded_passing_run
0.334 + pilot 104.570 + cohort 314.746 + join 0.157 + l1 0.123 + l2
0.066 + secondary 0.142 + det 0.300 + wrapper 103.677 = 525.12 CPU-s ≈
8.75 CPU-min ≈ 58.4% of the ≤ 15 CPU-min ceiling** (l181-cost.json —
every invocation charged, the two gate-failed bring-up pins runs
included, never silent). The writer process was verified EXITED before
any output was read; the frozen substrate directories verified
git-clean before and after every stage. **Determinism: l181-det.json
VERDICT PASS** — l1/l2 re-run byte-identical (mod `cpu_seconds`) and the
recurrence-table file byte-identical. **THE WRAPPER RE-RUN AT CLOSE:
l181-wrapper.json VERDICT PASS** (§11.6).

### 11.0 L0 — the pins + the machinery control (all PASS; the
### ast-diff byte-exact re-pin; one bring-up catch recorded never silent)

- Engine sha256 asserted at load ==
  **18f7c247da783ab36d2b6585f7333d8b724bd5a114314e5e84c8ea20a5973e91**
  (the λ150/λ155/λ165/λ172/λ178 pin, re-hashed first-hand this lane).
  Generator shas re-hashed, all three BYTE-EXACT vs the λ178-registered
  pins (l181-l0.json): original **b4bca892…5a864**, λ172 copy
  **e841d488…211b1b6**, λ178 copy **179f9eec…73b2fbb** — the pinned
  generator REUSED unchanged.
- **The ast-diff re-record: BYTE-EXACT vs λ178's registered record BOTH
  directions** (vs the λ105 ORIGINAL and vs the λ172 copy; 14
  unified-diff lines each; exactly the ONE declared grid expression
  `F(next(g) % 5 - 2)` → `F(next(g) % 11 - 5)`). **DATED BRING-UP CATCH
  (recorded never silent, the λ176/λ177 idiom)**: the first pins
  invocation compared this lane's own diff-header labels against λ178's
  registered record and FAILED its own gate (exit 3) — the ONLY
  differing line was the diff HEADER label ('AST-l181' vs the
  registered 'AST-l178'); all 14 substantive lines were byte-identical.
  Fixed to the registered labels (the comparand files ARE λ178's
  unchanged generator pair, so the byte-exact re-pin is the point:
  the generator is UNCHANGED). The two failed invocations (0.673 CPU-s)
  and one superseded passing duplicate (0.334) are charged honestly in
  the cost ledger — the gate caught its own labeling defect, exactly as
  designed.
- **The new-ids grid battery: PASS 14,000/14,000** — every parameter
  draw of ids 1001..2000 lies in the declared 11-value integer grid
  {−5,…,5} (l181-l0.json; the λ178 full-universe 140,000/140,000
  battery carried as the frozen precedent).
- The frozen-substrate sha re-pins: ALL FIVE BYTE-EXACT
  (census-records-grid11.jsonl 9abdcf2e…, l178-grid-l1.json 8e360e79…,
  l178-grid-l1-lines.jsonl cea3f1e0…, l178-grid-l2.json 37181152…,
  l178-l0.json 4cb2a655…).
- **THE PIPELINE CONTROL (the F1 machinery leg, run BEFORE any build
  spend): PASS** — the reused l178_executor L1/L2 machinery on the
  frozen λ178 1,000-net subset reproduces the frozen columns
  byte-exactly (l1/l2 equal mod cpu_seconds; the recurrence-table jsonl
  byte-identical; 609 lines, top (0,1,−1) 26 nets).

### 11.1 The pilot (ids 1001..1200; the rate CONFIRMED; the cost gate
### does NOT fire — the full declared scope stands)

200 new nets built, **0 build-fails, 12 flagged-ok**; mean **0.5223
CPU-s/net** (max 3.82) — **within the declared 1.25× band of the λ178
precedent** (0.4511 pilot / 0.4386 wrapper) but ~16% heavier than the
first half's pilot rate (a recorded mild surprise; the second half's
later cohort ids then measured LIGHTER — the 800-id cohort tail ran at
0.393, the all-1,000 build mean **0.419 CPU-s/net**, inside the λ178
band; within-cohort variance, measured never assumed). The honest
exact-Fraction all-in projection: 31508373200000017/50000000000000 ≈
**10.50 CPU-min ≤ the 15 ceiling** → **the declared §4.L1.1 cost gate
does NOT fire; decided_last_new_id = 2000; the full declared scope
(ids 1001..2000) IS the build** (l181-pilot.json; the λ178 F2 formula
NOT applied — declared scope, recorded never silent).

### 11.2 L1 — THE MEASUREMENT: the raw count at matched 2,000-net scale
### is **945 ≥ 778** — the raw-count "peak at 9" dissolves into the
### cohort-size artifact; the dilution partially REVERSES; LIVE
### universality RECOVERS exactness

The build: **1,000 new records (ids 1001..2000), 0 build-fails, 46
flagged (12 pilot + 34 cohort), new-half clean denominator 954**; the
new half's walls/net 4.096/4.062 ≈ the first half's 4.09/4.05 (the
halves exchangeable, the §3(i) expectation measured). The combined
2,000-net cohort: clean denominator **1,896** (= 942 first-half + 954
new-half; 2,000 − 104 flagged = 1,896 ✓); walls 7,763 total / 7,693
on-box ≈ **4.09/4.06 per net**.

Over the 1,896-net combined clean denominator (PRIMARY on-box reading):

- **Recurrence lines 945** (in ≥ 2 distinct nets) — vs λ172's **778 at
  the SAME 2,000-net built scale** (clean 1,871): **the count
  RESOLVES UP at matched scale** (945 ≥ 778, exact). The
  λ178 first-half count 609 was the cohort-size artifact λ178 §13.3
  named — now settled at matched scale, both ways below.
- **Distinct canonical lines 3,480 over 7,693 slots = 45.24%** (exact:
  3,480/7,693; the collapse arithmetic: 3,480·20 = 69,600 < 146,167 =
  19·7,693 — nowhere near the 95% collapse) — **the vocabulary
  dilution partially REVERSES at matched scale** (the 1,000-net
  half's 54.92% falls to 45.24% at 2,000 nets: adding nets pushes
  borderline lines over the ≥ 2-net threshold faster than new
  singleton vocabulary arises — the density axis is ALSO
  cohort-size-dependent, measured).
- **Sharing nets 1,750 of the walled cohort 1,760 = 99.43%** (exact:
  1,750·2 = 3,500 ≥ 1,760; battery: walled == canonical-nonempty, both
  1,760); of the full clean denominator 1,750/1,896 ≈ 92.3%.
- **LIVE-class sharing 1,381/1,381 = 100% EXACTLY** (FR 1,211 + GEN
  170; live_walled 1,381; exact: 1,381·10 = 13,810 ≥ 12,429 = 9·1,381)
  — **the family's first sub-100% LIVE point (λ178's 690/692 = 99.71%
  on the 1,000-net half) RECOVERS to exact universality at combined
  scale**: the two first-half LIVE non-sharers now share lines with
  new-half nets. DEG sharing 5/141 ≈ 3.5% (the line-level loser
  persists); LOW 364/374 ≈ 97.3%.
- Class sizes (the combined cohort's own join): DEG 141 (7.4%) / LOW
  374 (19.7%) / FR 1,211 (63.9%) / GEN 170 (9.0%).
- **Top shared lines — ALL small-integer axes**: (1,−1,0) in 44 nets;
  (0,1,−1) 42; (0,1,0) 37; (0,1,1) 36; (1,0,0) 33 — peak mass 44 nets
  (per-denominator 44/1,896 ≈ 2.3% vs λ172's 60/1,871 ≈ 3.2% at the
  same scale). **Mechanism, NAMED** (rider (c)): at the 11-value
  integer grid the canonical lines arise DIRECTLY as integer
  combinations of the drawn values; at matched scale the recurrence
  concentrates on the SAME small-integer axes both halves independently
  produce (the §11.2-secondary decomposition below: 749/945 lines span
  both halves).
- Shared-line stratification: 381 within-class (FR 373, GEN 5, LOW 3) /
  **564 spanning (59.7% of the 945)** — the FR×GEN-dominant spanning
  pattern carries at matched scale.
- Sensitivity (all-walls, never gating): 3,527 distinct / 955
  recurrence — no reading-flip anywhere.

**THE SECONDARY PER-HALF DECOMPOSITION (never gating; the confound's
own anatomy)**: the new half ALONE (clean 954) measures **607
recurrence lines over 3,875 slots (distinct 2,132, density 55.0%)** —
statistically the SAME count as the first half's 609 (the two halves of
the same generator are exchangeable, as the §3(i) front-load expected).
The combined 945 decomposes exactly (l181-secondary.json + the
read-only derived arithmetic over the machine records): **749
both-halves lines + 100 first-half-only + 96 new-half-only** (749 + 100
+ 96 = 945 ✓), and the 749 split further: **433 lines are in BOTH
halves' own recurrence tables** (the same axes independently
rediscovered by both halves — 433 of the first half's 609 identities
recur as identities in the new half's table), **154 in exactly one
half's table with a cross-half singleton partner, and 162 in NEITHER
half's table** (pure cross-half singleton-pair lines — the cohort-size
mechanism in the raw: each added net both strengthens existing lines
and pairs previously-singleton lines across halves). **This is the
measured anatomy of the confound: the raw count is not extensive in
the cohort (609 + 607 → 945, not 1,216) because the halves share their
axes; and it still clears the 778 bar with margin.**

### 11.3 L2 — the storage accounting + the four-point table at matched
### scale (λ142/λ155 conventions VERBATIM; exact integers)

bytes-saved **38,156 B** over **4,213 references** (5,158 occurrences
of the 945 shared lines; 5,158 − 945 = 4,213 ✓); e_l ∈ [6,14] B — mean
**9,155/945 ≈ 9.69 B** (the family's heaviest — vs λ172's 7,469/778 ≈
9.60 at the same scale).

**THE FOUR-POINT COMPARISON TABLE (the matched-scale fourth point
replacing the 1,000-net column; every λ155 rider carried on every
column; the mixed-convention axis STATED: 5-int → 7-quarter → 9-int →
11-int; λ155's frozen record carries no walled-cohort field — None
there BY CONSTRUCTION, never invented)**:

| field | λ155 — 5-value int | λ165 — 7-value quarter | λ172 — 9-value int | **λ181 combined — 11-value int (2,000 nets)** |
|---|---|---|---|---|
| clean denominator | 8,821 | 1,848 | 1,871 | **1,896** |
| walled cohort | None (no field) | 1,646 | 1,724 | **1,760** |
| on-box slots | 23,773 | 6,221 | 7,184 | **7,693** |
| distinct lines | 904 | 1,587 | 2,390 | **3,480** |
| vocabulary density | 904/23,773 ≈ 3.80% | 1,587/6,221 ≈ 25.51% | 2,390/7,184 ≈ 33.27% | **3,480/7,693 ≈ 45.24%** |
| recurrence lines | 637 | 632 | 778 | **945** |
| recurrence / clean net | 637/8,821 ≈ 0.072 | 632/1,848 ≈ 0.342 | 778/1,871 ≈ 0.416 | **945/1,896 ≈ 0.498** |
| sharing nets | 7,268/8,821 ≈ 82.4% | 1,641/1,646 = 99.70% | 1,715/1,724 ≈ 99.48% | 1,750/1,760 ≈ **99.43%** |
| LIVE sharing | 4,403/4,403 = 100% | 1,087/1,087 = 100% | 1,307/1,307 = 100% | **1,381/1,381 = 100%** |
| top shared line (nets) | (1,−1,0): 606 | (0,1,−1): 66 | (0,1,1): 60 | (1,−1,0): 44 |
| bytes-saved / references | 179,664 / 22,869 | 39,193 / 4,634 | 42,018 / 4,794 | **38,156 / 4,213** |
| occurrences | 23,506 | 5,266 | 5,572 | **5,158** |
| e_l min–max / mean | 6–12 / ≈ 9.28 | 6–13 / ≈ 9.29 | 6–14 / ≈ 9.60 | 6–14 / **≈ 9.69** |
| class sizes DEG/LOW/FR/GEN | 1,572/2,846/3,902/501 | 242/519/899/188 | 155/409/1,134/173 | 141/374/1,211/170 |
| LIVE mass share | 144,617/179,664 ≈ 80.5% | 31,310/39,193 ≈ 79.9% | 36,250/42,018 ≈ 86.3% | **33,184/38,156 ≈ 86.97%** |
| P* corpus (int floor) | 179,664/22,869 ≈ 7.856 (7) | 39,193/4,634 ≈ 8.458 (8) | 42,018/4,794 ≈ 8.765 (8) | **38,156/4,213 ≈ 9.057 (9)** |
| P* LIVE | 144,617/18,285 ≈ 7.909 | 31,310/3,680 ≈ 8.508 | 36,250/4,126 ≈ 8.786 | **33,184/3,657 ≈ 9.074** |
| sensitivity all-walls | 915/645 | 1,695/687 | 2,423/791 | 3,527/955 |
| walls/net total / on-box | ≈ 2.70 / ≈ 2.69 | ≈ 3.51 / ≈ 3.37 | ≈ 3.87 / ≈ 3.84 | ≈ 4.09 / ≈ 4.06 |

**value(P), PRIMARY — the four grids side by side (rider (b), the
P-grid-as-data column, four grids deep)**:

| P (B) | λ155 | λ165 | λ172 | **λ181 combined** |
|---|---|---|---|---|
| 0 | +179,664 | +39,193 | +42,018 | **+38,156** |
| 1 | +156,795 | +34,559 | +37,224 | **+33,943** |
| 2 | +133,926 | +29,925 | +32,430 | **+29,730** |
| 4 | +88,188 | +20,657 | +22,842 | **+21,304** |
| 8 | **−3,288** | **+2,121** | **+3,666** | **+4,452** |

**value(P), FULL-TABLE sensitivity**:

| P (B) | λ155 | λ165 | λ172 | **λ181 combined** |
|---|---|---|---|---|
| 0 | +179,664 | +39,193 | +42,018 | **+38,156** |
| 1 | +156,158 | +33,927 | +36,446 | **+32,998** |
| 2 | +132,652 | +28,661 | +30,874 | **+27,840** |
| 4 | +85,640 | +18,129 | +19,730 | **+17,524** |
| 8 | **−8,384** | **−2,935** | **−2,558** | **−3,108** |

- **Per-class P\* (exact Fractions)**: DEG **76/8 = 9.5 (floor 9)** (the
  DEG stratum's cell rises again — λ178's floor-9 55/6 → 76/8, still a
  tiny-mass cell); LOW 4,896/548 ≈ 8.93 (8); FR 29,523/3,245 ≈ 9.10
  (9); GEN 3,661/412 ≈ 8.89 (8); the λ142-L_live-nf≥1 secondary
  38,080/4,205.
- **Composition of the bytes-saved mass**: FR 29,523/38,156 ≈ 77.37% +
  LOW 4,896/38,156 ≈ 12.83% + GEN 3,661/38,156 ≈ 9.59% + DEG 76/38,156
  ≈ 0.20% — **LIVE mass 33,184/38,156 ≈ 86.97%**: the LIVE-side
  concentration continues up (λ155 80.5% → λ165 79.9% → λ172 86.3% →
  86.97%); DEG remains the line-level loser.

### 11.4 THE LADDERS RE-READ AT MATCHED SCALE (the decisive deliverables)

1. **THE RECURRENCE-COUNT LADDER at matched built-cohort scale**:
   **637 → 632 → 778 → 945** — **the family's rise EXTENDS at matched
   2,000-net scale** (945 ≥ 778, exact integer comparison; λ172 and
   this lane both measured on 2,000 BUILT nets — the register's
   matched-scale condition met; the clean denominators differ, 1,871 vs
   1,896, by the flagged rates — never silently normalized, the
   per-net track below is the scale-conservative read). **The raw-count
   "peak at 9" of λ178's 1,000-net fallback reading is DISSOLVED into
   the cohort-size artifact** — exactly the register's RESOLVES-UP
   reading.
2. **THE PER-CLEAN-NET DENSITY LADDER**: 637/8,821 ≈ 0.072 →
   632/1,848 ≈ 0.342 → 778/1,871 ≈ 0.416 → **945/1,896 ≈ 0.498** —
   **MONOTONE UP through all four conventions at matched scale** (the
   λ178 §13.3 per-net track 0.072 → 0.342 → 0.416 → 0.646 was
   small-cohort-inflated at its fourth point: the combined point
   0.498 sits BELOW the first half's 0.646 but ABOVE λ172's 0.416 —
   the family's per-net proliferation keeps rising at matched scale,
   the first half's 0.646 was the cohort-size artifact on this axis
   too). **The pre-committed graded middle, reported AS MEASURED
   (never elevated)**: 945 sits in the declared band 778 ≤ count <
   1,218 (the 609·2 naive doubling) — the rise extends WITHOUT
   doubling: the two halves share their axes (749/945 both-half
   lines, §11.2), so the count is sub-extensive in the cohort while
   still clearing the bar with a 167-line margin.
3. **THE P\* LADDER**: **179,664/22,869 ≈ 7.856 (floor 7) → 39,193/4,634
   ≈ 8.458 (8) → 42,018/4,794 ≈ 8.765 (8) → 38,156/4,213 ≈ 9.057
   (floor 9)** — **MONOTONE UP through all four conventions** (exact
   Fraction cross-multiplications, never from ≈ displays: 39,193·22,869
   > 179,664·4,634 ✓; 42,018·4,634 > 39,193·4,794 ✓; **38,156·4,794 =
   182,919,864 > 177,021,834 = 42,018·4,213 ✓** — the record's
   `Pstar_monotone` all-true). **The fourth point is the family's
   FIRST FLOOR-9 P\*** (38,156 = 9·4,213 + 239; `Pstar_fourth_ge_word8`
   = true, floor 9+): the break-even pointer price crosses the pinned
   word 8 for the first time, at matched scale, with the heaviest e_l
   mean (9.69) of the family.
4. **THE VALUE(8) SIGN READ, both readings never shopped**: PRIMARY
   **−3,288 → +2,121 → +3,666 → +4,452** — positive at the combined
   point and the **family's largest margin** (the matched-scale table
   is net-positive at the pinned one-machine-word pointer cost with
   more headroom than any predecessor); FULL-TABLE **−8,384 → −2,935 →
   −2,558 → −3,108** — negative on ALL FOUR grids, and as at λ178 the
   toward-zero weakening REVERSES (−2,558 → −3,108). The P-grid
   convention-dependence IS the datum (rider (b)).
5. **THE DENSITY + LIVE LADDERS**: density 3.80 → 25.51 → 33.27 →
   **45.24%** at matched scale (the 1,000-net 54.92% was the
   small-cohort reading; the dilution is real on the cardinality axis
   but COHORT-SIZE-DEPENDENT in magnitude, and non-monotone across the
   scale correction: 54.92% → 45.24% when the cohort doubles); LIVE
   sharing 100% ×3 → 99.71% (1,000-net half) → **100% (recovered
   exactly at combined scale)**; peak per-line mass 606 → 66 → 60 →
   **44** at matched scale (vs the 1,000-net half's 26 — also
   cohort-size-dependent).
6. **THE CARRIER READ at matched scale**: **ALL FIVE of λ155's top axes
   recur in the combined table** — (1,−1,0) in 44 nets (vs 606), (0,1,0)
   37 (vs 602), (1,1,0) 23 (vs 582), (1,0,0) 33 (vs 579), (1,1,1) 26
   (vs 560) — membership 5/5 CARRIES at matched scale; and the
   combined grid's own top-5 are ALL small-integer axes present in ALL
   THREE predecessors' tables ((1,−1,0): 44 here vs 606/62/43;
   (0,1,−1): 42 vs 538/66/49; (0,1,0): 37 vs 602/54/49; (0,1,1): 36 vs
   537/64/60; (1,0,0): 33 vs 579/55/47). **The small-integer-axes
   carrier law extends to matched scale on the four-convention family
   (5-int → 7-quarter → 9-int → 11-int): what carries the recurrence
   is the SMALL DISCRETE RATIONAL VALUE SET + the scale-canonical
   convention — direct integer combinations at both integer grids,
   proportional triples at the quarter grid — with both halves of the
   cohort independently rediscovering the same axes (the 433
   both-half-table identities, §11.2).**

### 11.5 THE BAR READ (bars VERBATIM per §2; read BOTH ways, never
### shopped)

1. **BAR-COUNT-RESOLVES-UP** — "fires iff recurrence ≥ 778 at
   2,000-net scale AND no collapse clause (the raw-count 'peak at 9'
   dissolves into the cohort-size artifact; the family's rise extends
   at matched scale)". **FIRES — all clauses exact**: (i) recurrence
   lines **945 ≥ 778** on the combined 2,000-net built cohort (exact
   integer comparison; l181-grid-l2.json `R1_recurrence_ge_778` =
   true); (ii) NO collapse clause: distinct 3,480·20 = 69,600 <
   146,167 = 19·7,693 (45.24% ≪ the 95% collapse; `A1` false);
   sharing 1,750·2 = 3,500 ≥ 1,760, NOT < 50% of walled (`A2` false);
   P\* = 38,156/4,213 ≈ 9.057 defined and > 0 (`A3` false — the P* < 0
   clause arithmetically unreachable per §5, reported as such); no
   degenerate denominator (walled 1,760 > 0, live_walled 1,381 > 0).
   **The raw-count "peak at 9" is DISSOLVED into the cohort-size
   artifact: λ178's 609 was the halved-cohort reading of a grid whose
   matched-scale count is 945 — the family's rise EXTENDS at matched
   scale (637 → 632 → 778 → 945 at 2,000-net scale for the last two
   points).**
2. **BAR-COUNT-PEAK-CONFIRMED** — "fires iff < 778 at matched scale
   (the cardinality-axis boundary is real)". **DOES NOT FIRE — the
   count clause fails** (945 ≥ 778, `B1_recurrence_lt_778` = false);
   the collapse clauses co-reported: none fires (§11.5.1(ii)). The
   cardinality-axis boundary named by λ178's BAR-LADDER-RISE-BREAKS on
   the raw-count axis was the cohort-size confound's own shape, NOT a
   boundary of the family at matched scale — λ178's BREAKS firing
   stands as the honest reading of ITS measured cohort (its own
   both-tracks note said exactly this) and is NOT retracted by this
   lane; its per-net track (0.646, the small-cohort inflation) is here
   measured at matched scale as 0.498 — still the family's
   second-highest, still above λ172's 0.416.
3. **The pre-committed graded middle, reported AS MEASURED (never
   elevated, never voiding the fired bar)**: **945 sits in the declared
   band (778, 1,218)** — RESOLVES-UP fires on its count clause while
   the count falls 223 short of the 609·2 naive doubling projection;
   the measured cause is the both-halves axis sharing (749/945
   both-half lines; 433 shared table identities; 162 pure cross-half
   singleton-pair lines — §11.2), i.e. **the raw count is
   sub-extensive in the cohort because the carrier axes saturate**:
   both halves independently produce the same small-integer axes, so
   doubling the cohort deepens the per-line mass (peak 26 → 44) rather
   than doubling the distinct-line count. The second graded middle
   (P\* non-monotone) DOES NOT arise: the P\* ladder stays monotone UP
   (§11.4.3). The measured table above is the complete both-ways read.

**λ155's riders, carried on every restatement (never merged into the
bar read)**: (a) the line table is a declared AUXILIARY structure —
per-net and per-class accounting only, never a corpus-level
primary-storage claim; (b) the P-grid is convention-dependence-as-data
— the four grids' value(P) tables carried side by side (§11.3), the
value(8) sign differing between the PRIMARY and FULL-TABLE readings on
this grid exactly as on λ155's and λ172's; (c) the discrete-grid
mechanism NAMED (§11.2/§11.4.6 — small discrete rational value set +
scale-canonical normalization; direct integer combinations at both
integer grids; the both-halves axis saturation at matched scale); (d)
no continuous-distribution claim (the 2609.32695 Kac-Rice boundary:
under continuous parameter distributions exact recurrence is
measure-zero — the four grids are four points INSIDE the discrete
regime) and no asymptotic claim. **The mixed-convention axis stated**:
5-int → 7-quarter → 9-int → 11-int; this lane measured the FOURTH
convention at matched cohort size, never a new convention.
BAR-COUNT-RESOLVES-UP firing does NOT retract λ178's BREAKS (read on
its measured cohort as measured, per its own frozen formula's
decision) — it settles the confound λ178 §13.3 named, at the scale
λ178's own declaration reserved for this read.

### 11.6 Falsifier status + the wrapper re-run + discipline

- **F1 (the join integrity control) does NOT fire — PASS both legs**:
  LEG A the combined file's first 1,000 lines BYTE-IDENTICAL to the
  frozen census-records-grid11.jsonl (sha 9abdcf2e…; the λ178 records
  joined by frozen bytes, never re-measured, never rewritten); LEG B
  the reused L1/L2 on the combined file's λ178 subset reproduces the
  frozen l178-grid-l1.json / l178-grid-l2.json byte-exactly (mod
  `cpu_seconds`) and the frozen recurrence-table jsonl byte-identically
  (609 lines; top (0,1,−1) 26) — **the grid, never the join, carries
  every measured difference; the probe is NOT void** (l181-f1.json;
  plus the machinery leg PASS at L0 before any build spend, §11.0).
- **The F2 formula NOT APPLIED — declared scope, recorded never
  silent**: this lane's scope (ids 1001..2000) is λ178's own declared
  second half, not a from-scratch cohort decision; the honest all-in
  cost 525.12 CPU-s ≈ 8.75 CPU-min = **58.4% of the ≤ 15 CPU-min
  ceiling** (l181-cost.json, every invocation charged incl. the
  bring-up runs; the pilot's own §4.L1.1 gate verified 10.50 projected
  ≤ 15 before the full build and did not fire).
- **F3 clean**: exact Fractions/integers in every line key, count, byte
  sum, reference count, P\*, cost-gate projection, and bar decision;
  floats ONLY in timing records and the declared display-descriptive
  columns (`Pstar_frac`, `Pstar_corpus_frac_display`, the ≈ displays,
  the pilot mean/max timing fields), never in a decision path.
- **THE WRAPPER RE-RUN AT CLOSE: l181-wrapper.json VERDICT PASS.**
  (a) the cost ledger was SNAPPED SHOT (sha256 recorded) + REMOVED
  before the re-run — any cost read FRESH (exactly 0), the λ172
  take-1 artifact class directly re-tested; (b) the 200 new pilot ids
  (1001..1200) rebuilt from scratch into a TEMP records path (the
  registered census-records-grid11b.jsonl and every λ178 file NEVER
  touched) — **all 200 rebuilt census records timing-stripped
  byte-identical to the registered new-records file's first 200 lines**
  (the timing class per record: census.build_seconds,
  census.census_seconds) — generation determinism re-verified at pilot
  scale (the λ178-declared cost-bounded descope idiom: the full-1,000
  rebuild would cost ≈ +7 CPU-min and is never pre-empted here); (c)
  l1+l2 re-run on the COMBINED cohort into TEMP outputs, byte-identical
  (mod cpu_seconds) + the recurrence-table file byte-identical; (d) the
  cost ledger restored BYTE-EXACT (sha256 asserted equal:
  ae31bacb…53fc6 both sides), the wrapper's own 103.68 CPU-s appended
  after the restore.
- Hygiene: `probe_pair87.py` and `l78-fg-p1-verify2.py` never imported
  (verified in source); exp-045 (PID 55101, alive ~365 CPU-min, results
  empty) never touched; **the concurrent W13-A lane's files
  (audits/lambda180-*/) never opened, never read, never staged** (its
  skeleton 1956228 noted at the git log only); the closed λ178 lane's
  files read-only throughout (git-clean verified; the records file
  joined by byte copy); the untracked verify-output.txt never staged;
  targeted git adds only; every commit pushed.

### 11.7 Verdict summary (PROVISIONAL / CANDIDATE until the
### orchestrator's §28 two-hands adjudication)

| bar / item | verdict | the numbers |
|---|---|---|
| BAR-COUNT-RESOLVES-UP | **FIRES (all clauses exact)** | recurrence **945 ≥ 778** at matched 2,000-net scale; no collapse: distinct 45.24% ≪ 95% (69,600 < 146,167); sharing 1,750·2 = 3,500 ≥ 1,760; P* defined > 0 |
| BAR-COUNT-PEAK-CONFIRMED | **DOES NOT FIRE** | 945 ≥ 778 (`B1` false); no collapse clause fires either |
| the confound (λ178 §13.3) | **SETTLED — the raw-count "peak at 9" was the cohort-size artifact** | 609 (1,000-net half) → **945 (2,000-net combined)**; the new half alone: 607 ≈ the first half's 609 (exchangeable halves); 749 both-half / 100 first-only / 96 new-only; 433 shared table identities + 154 + 162 pure cross-half singleton pairs |
| the graded middle (pre-committed) | **945 ∈ (778, 1,218) — reported as measured** | sub-extensive raw count: the carrier axes SATURATE (both halves rediscover the same small-integer axes); per-line mass deepens (peak 26 → 44) instead |
| the per-net ladder at matched scale | **monotone UP: 0.072 → 0.342 → 0.416 → 0.498** | the λ178 0.646 was small-cohort-inflated; the combined 0.498 still clears λ172's 0.416 |
| the P* ladder | **monotone UP; the family's FIRST FLOOR-9 point** | 7.856 (7) → 8.458 (8) → 8.765 (8) → **9.057 (9)**; 38,156·4,794 = 182,919,864 > 177,021,834 = 42,018·4,213; e_l mean 9.69 (the family's heaviest) |
| value(8) sign | **PRIMARY positive, the family's largest (+4,452); FULL-TABLE negative (−3,108), toward-zero weakening reversed** | PRIMARY −3,288 → +2,121 → +3,666 → **+4,452**; FULL-TABLE −8,384 → −2,935 → −2,558 → **−3,108** |
| LIVE universality | **RECOVERS exactness at matched scale** | 100% ×3 → 99.71% (1,000-net half) → **1,381/1,381 = 100%** |
| the density ladder | **45.24% at matched scale — the dilution is cohort-size-dependent in magnitude** | 3.80 → 25.51 → 33.27 → 54.92% (1,000-net) → **45.24% (2,000-net)** |
| the carrier read | **5/5 λ155 axes recur; the combined top-5 all small-integer, all in all three predecessors' tables** | (1,−1,0) 44; (0,1,−1) 42; (0,1,0) 37; (0,1,1) 36; (1,0,0) 33 |
| F1 (join integrity) | **PASS both legs byte-exact** | LEG A first-1,000-lines byte-identical (sha 9abdcf2e…); LEG B the subset L1/L2 == the frozen λ178 columns mod cpu; recurrence jsonl byte-identical |
| the wrapper re-run | **PASS (ledger isolated; 200 records timing-identical; l1/l2 byte-identical; ledger restored sha-equal)** | l181-wrapper.json; fresh spent_before = 0 |
| det | **PASS** | l181-det.json |
| cost | **8.75 CPU-min of ≤ 15 (58.4%)** — the honest all-in incl. the wrapper + the charged bring-up runs | l181-cost.json; the pilot's own gate: 10.50 projected ≤ 15, not fired |

**The honest scope of the fired positive**: the 11-value grid's
recurrence count at the matched 2,000-net built-cohort scale is 945 —
the family's rise extends (637 → 632 → 778 → 945 at the common
measured scale for the last two points), the raw-count "peak at 9"
dissolves into λ178's cohort-size artifact, and every λ178 shape datum
re-reads at matched scale with the small-cohort inflation removed:
per-net 0.646 → 0.498 (still above λ172's 0.416 — the four-point
per-net ladder monotone UP), density 54.92% → 45.24%, LIVE 99.71% →
100% (exact universality recovered), peak mass 26 → 44. The P* ladder
crosses the pinned word for the first time (9.057, floor 9) with the
family's heaviest e_l; value(8) holds its PRIMARY positive sign at the
family's largest margin (+4,452) while FULL-TABLE stays negative
(−3,108). The count is sub-extensive in the cohort (the pre-committed
graded middle): both halves independently rediscover the same
small-integer carrier axes (433 shared table identities), so the
cohort deepens per-line mass rather than doubling the count — the
measured anatomy of why the raw-count axis needed the matched-scale
read this lane was fired for. Every λ155 rider
(auxiliary-scope, P-grid-as-data, mechanism-named,
discrete-regime-only) and the mixed-convention axis
(5-int → 7-quarter → 9-int → 11-int) carry to every restatement.

*Next (decomposed, each step committed + pushed): the §8 scan layer → L0
(engine pin + generator/machinery pins + the ast-diff re-record + the
frozen-substrate pins + THE JOIN INTEGRITY CONTROL F1) → L1 (pilot on the
new ids 1001..1200 + the rate confirmed + the cost gate + the cohort build
1201..2000 + the combined file + F1 re-assert) → L2 (the combined-cohort
recurrence census + storage accounting + THE LADDERS RE-READ + the
secondary second-half run + the bar inputs) → the bar read VERBATIM both
ways → the dated results layer → the wrapper re-run (§6, ledger isolated)
→ the STATE.md tail (own labels λ181/unit 197) + the ONE dated
CRITIC-PROTOCOL amendment (consuming ONLY λ181/unit 197 → NEXT FREE:
λ182/unit 198; unit = λ+16: 181+16=197 ✓, 182+16=198 ✓; the tail RE-READ
in full before every commit — the concurrent W13-A lane holds λ180/196; if
its amendment has not landed, this lane's amendment advances the marker
past THIS lane's unit only, noting W13-A's in-flight status, appends only,
never a retro-edit, never a double-consume) → the report to the
orchestrator.*

---

---

## ORCHESTRATOR ADJUDICATION LAYER (clock-read 2026-11-22, ~04:4x CET — λ181 CLOSED)

**ADJUDICATED ACCEPT — BAR-COUNT-RESOLVES-UP FIRES all clauses exact;
BAR-COUNT-PEAK-CONFIRMED does not fire; the λ178 §13.3 confound is
SETTLED: the raw-count "peak at 9 values" was the cohort-size
artifact.**

### First-hand verification (independent of the lane)

- **The count**: recurrence **945 ≥ 778** at the matched 2,000-net
  scale (clean denominator 1,896) — recomputed from the L2 record ✓.
- **The collapse clauses all clear by wide margins** (recomputed):
  distinct 3,480·20 = 69,600 < 146,167 = 19·7,693 (45.24% ≪ 95%);
  sharing 1,750·2 = 3,500 ≥ 1,760 walled; P* = 38,156/4,213 ≈ 9.057
  defined > 0. **LIVE universality 1,381/1,381 = 100%** — λ178's
  "first sub-100% point" (99.71%) measured as the small-cohort
  artifact.
- **The P* ladder's 4th→5th step monotone UP verified by
  cross-multiplication**: 38,156·4,794 = 182,919,864 >
  177,021,834 = 42,018·4,213 — **the family's first floor-9 point**
  (7.856 → 8.458 → 8.765 → 8.846 → 9.057).
- **The per-net ladder at matched scale**: 945/1,896 = 0.4984 —
  above λ172's 0.4157 (the per-net rise extends at matched cohort
  size); λ178's 0.6465 measured as small-cohort-inflated (its
  942-net denominator).
- **The graded-middle sub-extensive structure** (pre-committed,
  reported as measured): 945 = 749 cross-halves + 100 new-half +
  96 registered-half; the halves exchangeable (609 vs 607
  within-half counts); carrier saturation (433 shared table
  identities); per-line mass deepens (peak 26 → 44); value(8)
  PRIMARY +4,452 (the family's largest) / FULL-TABLE −3,108 (the
  weakening reversed); density dilution partially reverses
  (54.92% → 45.24%).
- **Controls**: F1 join integrity PASS both legs (λ178's 1,000-net
  columns reproduce byte-exact as the combined cohort's subset;
  combined sha a3c0aee0…); machine wrapper PASS with the cost
  ledger ISOLATED and restored sha-equal; det PASS; L0 pins PASS
  (ast-diff byte-equal to λ178's registered diffs both directions;
  the new-ids battery 14,000/14,000).
- **Cost honest**: 525.12 CPU-s = 8.75 of ≤ 15 CPU-min (58.4%),
  including the ~1.0 CPU-s bring-up catch (the exit-3 gate caught
  diff-header-label-only mismatches; fixed to the registered
  labels; charged).
- **The ledger race resolved cleanly by ordering**: W13-A's
  amendment 63ab044 landed first; this lane's 40517c6 consumed
  λ181/197 singly → NEXT FREE λ182/198 (the in-flight W13-C lane's
  held unit — its race guard consumes it in place).

### The adjudicated governing statement (a dated layer over λ178;
### never a retro-edit; λ178's frozen read STANDS as measured)

At matched cohort size the value-set family's recurrence-count rise
EXTENDS: 637 → 632 → 778 → **945** (5-int → 7-quarter → 9-int →
11-int, the MIXED-CONVENTION axis stated on every restatement), the
P* ladder monotone UP through the family's first floor-9 point, the
per-net track monotone at matched scale, LIVE universality exact
100%, concentration deepening per line. λ178's BAR-LADDER-RISE-BREAKS
firing is not retracted — it read its frozen bar AS WRITTEN on its
measured 1,000-net F2-fallback cohort (§27) — but its substantive
"family's peak at 9 values" reading is SUPERSEDED: the raw-count
break was the 13-CPU-min ceiling's cohort-size artifact, settled
constructively by this lane at the scale λ172 was measured at. λ155's
four riders bind every restatement.

### Disposition

PORTFOLIO dated entry + STATE window landed by the orchestrator.
Lane CLOSED.
