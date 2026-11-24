# λ175 (unit 191) — C-1 GLUE-ANATOMY: the glue phase's internal op anatomy across the 28 primaries

- **Status**: SKELETON (write-first mandate; committed + PUSHED BEFORE any implementation or measurement). The header, the object, the bars FROZEN VERBATIM both ways, the falsifiers F1/F2/F3, the plan L0/L1/L2, the cost ceiling, AND the L0 frozen elements below (the two glue-op conventions re-derived at source with pins; the op-class taxonomy with the classification rules declared per machinery line BEFORE any run; the declared elimination cut; the F1 reconciliation targets; the declared F3 descope cohort) are frozen at this commit. The novelty scan (control probe first), the executor, the registered run, and the dated results layer land as dated layers AFTER this skeleton is committed. PARTIAL markers acceptable; silence NOT.
- **Fired**: 2026-11-23, per the wave-12 register (audits/lambda174-wave12-register/report.md §4 C-1 + the dated register layer §C-1, the binding preregistration, read IN FULL first-hand this session) + the orchestrator adjudication 5a40373 ("C-1 λ175/191 + C-2 λ176/192 FIRED per the minutes cap"). This lane consumes **λ175/unit 191** (the NEXT FREE marker set by λ174's amendment ceadc55, read first-hand this session at CRITIC-PROTOCOL l.6977–6979; unit = λ+16 arithmetic: 175+16=191 ✓) and writes the ONE dated CRITIC-PROTOCOL amendment at its close → **NEXT FREE: λ176/unit 192** (176+16=192 ✓). The concurrent C-2 TRAINED-ANATOMY lane (λ176/192) runs on another candidate — this lane's amendment covers ONLY its own unit (single consumption, the λ172 idiom); if the tail marker is already advanced past λ176/192 at this lane's close, NO double-consume — the state is recorded and the lane stops.
- **Mode**: COMPUTE (minutes-class, ≤ 10 CPU-min, nice 19, single process, `__main__`-guarded). Fired per the adjudicated disposition "FIRE (conservative #1)".
- **Scope of writes**: `audits/lambda175-glue-anatomy/` ONLY (+ the STATE.md lane-close tail + the ONE dated CRITIC-PROTOCOL amendment at close). READ-ONLY everywhere else. `verify-output.txt` (untracked, repo root) is NOT mine and is NEVER staged; `experiments/exp-045-h009-skeleton-timing/` (PID 55101, ALIVE ~314 CPU-min at this lane's opening, results directory EMPTY — verified read-only at the process table this session) is NEVER touched, never relaunched, never screened against as if free. Other lanes' files (incl. the concurrent C-2 lane's) NEVER opened.
- **Results status**: PROVISIONAL (§28 two-hands) — every number below awaits the orchestrator's first-hand adjudication.

## 1. The object (the register §C-1 item 1, binding)

λ171's cost map named the glue phase the stream-side line's NEW dominant build phase (43.70% of P, dominant on 23/28 — "the merge that wins per-query is the most expensive build phase"), and its own close named the anatomy as the next surface (verbatim: "The glue phase's internal anatomy (the 9,077 new-code site ops vs copied shares on rand02) is named as the next surface"). **GLUE-ANATOMY := the glue phase's internal op-class decomposition across the 28 primaries**: per net, every counted glue-phase op classified into (i) NEW-CODE site ops (the merge machinery's own arithmetic — comparisons, candidate construction, convexity checks), (ii) OUTPUT-COPY ops (copying term data into the output structure — the product's own construction), (iii) PROBE-COPY ops (copying for comparison/candidate testing — recomputing or duplicating data the machinery already holds). THE DECISIVE QUESTION: is the copied share (rand02: 23,487 of 32,564 = 72.1%) reducible comparison-machinery (a declared memoized/elimination cut exists) or intrinsic output bookkeeping (the term-triple writes ARE the output)? The question is load-bearing for the whole glue-optimization line: irreducible output-copying must be separated from reducible probe-copying BEFORE any future glue-cost bar is frozen. Claims: COMPUTE — the glue floor's anatomy measured exactly; the reducible share named; the honest new glue floor map delivered. SCOPE: the 28 primaries; the λ115/λ135 op conventions; the λ171 pipeline convention PRIMARY; the λ158 census convention co-reported.

## 2. The bars (FROZEN VERBATIM from the register; read BOTH WAYS after measuring)

- **BAR-GLUE-REDUCIBLE**: the probe-copy class ≥ 50% of the glue-phase total on ≥ 20/28 nets AND the declared elimination cut reproduces product identity 28/28 where applied — the copied share is substantially a comparison-machinery artifact; the new glue floor measured exactly per net.
- **BAR-GLUE-INTRINSIC**: the output-copy class ≥ 50% of the glue-phase total on ≥ 20/28 nets — the glue phase's cost is the output's own construction; the intrinsic glue floor named.

Both registrable; graded middles reported as the measured per-net table. The bar decisions are EXACT (the λ170 §11.7 display-column rule: boolean claims NEVER written from ≈ displays — exact cross-multiplication 2·class ≥ total, integers only).

## 3. Falsifiers (FROZEN VERBATIM)

- **F1**: the per-net site-total reconciliation vs the frozen λ171 phases_measured.glue column (28/28 byte-exact; any divergence KILL — instrument defect), with BOTH λ158 glue-op conventions re-derived at source at L0 and carried (composite/pipeline 32,564-class PRIMARY; the census 57,434-class co-reported — rand02: composite {glue 32,564, site_glue_new 9,077}; census {site_new 9,071, copied 48,363, total 57,434}), never silently normalized.
- **F2**: floats/ENUM_GUARD inside the counted decomposition — KILL.
- **F3**: over-budget → the declared 6-net stratified descope (rand02/rand14 + four cohort-spread picks) + the recorded projection, reported never silent.

## 4. The plan (the register §C-1 item 3) + cost

- **L0 (seconds)**: the pins — the λ158 glue machinery + the λ171 executor sha-asserted importlib-direct; BOTH conventions' definitions re-derived at source and frozen; the op-class taxonomy frozen (new-code / output-copy / probe-copy, classification rules declared per machinery line BEFORE any run); the F1 reconciliation target frozen.
- **L1 (seconds–minutes)**: the instrumented glue-phase re-run over the 28 primaries (the λ158 machinery extended with class counters; dual counters; NO pipeline re-derivation of the other phases — the other five phases' counters are re-executed as machinery necessity and asserted byte-equal the frozen columns as a CONTROL, never reported as new measurements); the battery: F1 reconciliation (28/28), product identity (the re-run's glue product byte-identical to the frozen λ158 glued structure via `struct_divergences`), the per-net class table.
- **L2 (seconds)**: the class-shares table; the cohort taxonomy; the reducible-cut design sketch IF BAR-GLUE-REDUCIBLE fires (the declared elimination cut priced, never run this lane — see §5.4's dated interpretation note); the verdict, bars read VERBATIM both ways.
- **Cost**: ≤ 10 CPU-min (the λ158 per-net glue machinery is seconds-class; the whole 28-net instrumented re-run projects ≤ 3 CPU-min at the λ158/λ171 measured wallclocks), nice 19, single process, `__main__`-guarded, `sys.dont_write_bytecode`.

## 5. The L0 frozen elements (declared BEFORE any run)

### 5.1 Substrate pins (sha256[:16], asserted at load)

- `audits/lambda157-derive-skip/l157_derive_skip.py` = `41ba22c0cb66cc00` (pinned by λ158's own L0)
- `audits/lambda157-derive-skip/results-l157.json` = `da0f042cf2714abe`
- `audits/lambda158-piece-glue/l158_piece_glue.py` = `8ebc0ea7ee55e255`
- `audits/lambda158-piece-glue/results-l158.json` = `b471a7a30a030324`
- `audits/lambda171-endtoend/l171_endtoend.py` = `57e700f35f83f643`
- `audits/lambda171-endtoend/results-l171.json` = `60598af10fab8365`

The λ158 module is imported importlib-direct (its own L0 sha-asserts the λ157 module + results at load); the λ171 executor is imported importlib-direct (its module-level L0 re-asserts the whole substrate chain — λ169/λ163/λ135/λ115/pointloc pins + the §5 front-load re-derivation — and must pass). `probe_pair87.py` NEVER imported (declared; no meet-search anywhere in this lane).

### 5.2 BOTH glue-op conventions re-derived at source (frozen; never silently normalized)

The λ158 glue machinery (`glue_cells`, l.277–483) counts, per invocation of a **copied sub-window** (`_win()`/`_unwin(pre)` — the CF counter deltas inside the window), the ops of the COPIED λ115/λ157 machinery; the **new-code SITE counters** (`_lt`/`_le`/`_gt`, `_satisfies`, `_area2`, and the `SITE["add"] += 1` at l.417) count the λ158 glue's own arithmetic. Under `wrap=True` the discipline is `site == cnt − copied` per class (λ158's F2 assert, l.811–816 and l.600–602).

- **CONVENTION-A (composite/pipeline; PRIMARY — the λ171 convention)**: the GLUE phase inside λ158's `composite_skip` (l.563–567): `glue_cells(walked, ctx, wrap=True)` over the WALKED cells (the λ157 `walk_cells` output AFTER `derive_pieces` populated `term` — the walked cells carry `poly`, so `_build`'s `cell_vertices` window NEVER fires). The phase total = `_tot(cnt)`; the record columns: `composite.phases.glue` (= λ171's `phases_measured.glue`) and `composite.site_glue_new` = `_tot(site)`. Frozen pins (rand02): **glue 32,564 = site 9,077 + copied 23,487**; cohort sums glue 433,143 / site 123,400 (re-derived first-hand from results-l158.json + results-l171.json this session, byte-equal both records on all 28).
- **CONVENTION-B (census; co-reported)**: λ158 `process_net`'s standalone glue run (l.804–837): `glue_cells(cells135, ctx, wrap=True)` over the λ135 `derive_structure` enumerated cells (battery context, OUTSIDE every counted pipeline; the `cells135` records LACK `poly`, so `_build`'s `cell_vertices` window fires per input cell). The record column: `glue_ops = {total, site_new, copied}`. Frozen pin (rand02): **total 57,434 = site_new 9,071 + copied 48,363**.
- The conventions differ in (i) the accounting window (B includes the per-input-cell `cell_vertices` construction; A's walked cells carry their polys from the walk phase), and (ii) the input cell ORDER (walked combo-sorted vs cells135 derive-order), which changes the deterministic merge loop's attempt sequence — hence site 9,077 (A) vs 9,071 (B). Both are re-derived, both carried, every table row labeled by convention.

### 5.3 The op-class taxonomy (FROZEN — classification rules per machinery line, BEFORE any run)

**The machinery lines of λ158's `glue_cells`** (all read at source this session):

| Line | Window / counter | Content |
|---|---|---|
| L1 B-POLY | `_build`'s `cell_vertices` window (l.317–319) | the input cell's polygon (fires ONLY on inputs lacking `poly` — convention-B only) |
| L2 B-EDGES | `_build`'s `_edges_of` window (l.320–322) | the input cell's edge table |
| L3 B-CKEYS | `_build`'s `_ckeys_of` window (l.320–323) | the input cell's canonical line keys |
| L4 CAND-POLY | `_try_merge`'s `cell_vertices(candcell)` window (l.407–409) | the merge candidate's polygon |
| L5 F-EDGES + F-CKEYS | `_finalize`'s `_edges_of`/`_ckeys_of` windows (l.424–429) | the merged cell's edge table + keys |
| SITE lines (new-code) | `_shared_segment` scans (GA8 census l.338–348, GA6 merge loop l.431–465, GLUE-FP gate l.466–476), `_satisfies` (l.165–176), `_area2` (l.179–203), the l.417 add | the λ158 glue's own comparisons, candidate containment, convexity/area checks |

**The class rules (destiny-resolved at the fixpoint; frozen):**

- **NEW-CODE := every SITE op** (all site lines, both conventions).
- **OUTPUT-COPY := copied-window ops whose computed data is carried in the phase's returned product** — the final glued cells at the fixpoint (`glue_cells` returns `{"cons", "combo", "term", "poly", "members"}` per cell; `poly` is consumed downstream by the verify phase's vertex battery): (a) the L1 window of an input cell that SURVIVES to the fixpoint unmerged; (b) the L4 window of the LAST successful merge producing each surviving merged cell. (In convention-A, (a) never fires — the walked cells' polys are input-carried by reference, zero counted ops, the honest accounting.)
- **PROBE-COPY := every other copied-window op**: ALL L2/L3/L5 windows (edge tables + canonical keys are internal comparison indexes — recomputed from `cons`+`poly` the machinery already holds, never carried in the returned glued cells, never consumed downstream); L4 windows of BLOCKED attempts and of intermediate merged cells later subsumed; L1 windows of input cells later merged away.

**Grounding of the rules in the register's own definitions**: output-copy = "the product's own construction" (data IN the product); probe-copy = "copying for comparison/candidate testing — recomputing or duplicating data the machinery already holds" (the edge tables/keys are re-derivations from held data serving only the adjacency comparison; blocked/subsumed candidates are discarded probe data). The per-line × per-class census is recorded per net, so any coarser per-line reading is reconstructable from the table (the graded-middle clause's honest outlet); the PRIMARY taxonomy is the destiny rule above.

**Front-load (the λ163 class, declared)**: the class-shares sum to the phase total BY CONSTRUCTION (NEW + OUTPUT + PROBE == the convention's total; asserted per net per convention) — the F1 reconciliation is the gate, the shares are the measurement.

### 5.4 The declared elimination cut (frozen BEFORE any run) + the dated interpretation note

**THE DECLARED CUT — the repeat-attempt memo cut** (the λ169 S1a-first memo template applied to the glue merge loop): memoize `_try_merge` results by the key (members(A), members(B), ka). Soundness: a live cell is uniquely identified by its member tuple (the merge loop's live cells are disjoint unions of input indices; a successful merge consumes both parents, so their member tuples never recur); a BLOCKED attempt's result depends only on (A, B, ka) — data-identical inputs give data-identical results; hence every repeat attempt recomputes an identical result and is skipped WITHOUT changing the attempt sequence, the merge decisions, or the product. Eliminated ops: every repeat attempt's full op window (the L4 candidate-poly construction + the site containment/area checks). Only blocked results are memoized (successful pairs never recur).

**Product identity gate (the bar's clause 2)**: the cut run's glued product == the uncut run's product == the frozen λ158 composite product (`struct_divergences == []` AND full equality), 28/28. The cut's census co-reported (fewer attempt records — the frozen λ158 census remains the UNCUT convention).

**DATED INTERPRETATION NOTE (the bar-vs-plan tension, resolved never silently, BEFORE any run)**: BAR-GLUE-REDUCIBLE's second clause requires "the declared elimination cut reproduces product identity 28/28 where applied"; the plan's L2 sketch says the cut is "priced, never run this lane". The consistent reading frozen here: the DECLARED cut named in the bar (the repeat-attempt memo above) IS applied — its cost is seconds-class, inside the ceiling, and the register's own disposition rationale ("decisive both ways — the reducible branch opens the glue-optimization line with a priced cut") demands the bar be decidable; the "priced, never run" clause binds the FURTHER cut designs (the maximal probe-elimination redesign — the edge-table-free shared-segment scan), which are priced in the L2 sketch and NEVER run this lane. The new glue floor per net = total − probe-copy (the design-sketch price, the maximal declared elimination); the memo cut's MEASURED savings are a lower bound on the reducible share (both reported, never conflated).

### 5.5 The F1 reconciliation targets (frozen)

Per net, 28/28 byte-exact, any divergence KILL (instrument defect):
1. Convention-A `cnt` total == λ171 `phases_measured.glue` == λ158 `composite.phases.glue`;
2. Convention-A `site` total == λ158 `composite.site_glue_new`; copied total == glue − site (per class AND per total);
3. the other five phases' totals (re-executed as machinery necessity) == the frozen λ158 `composite.phases` columns (CONTROL, never a new measurement);
4. Convention-B totals == λ158 `glue_ops` {total, site_new, copied};
5. the instrumented run's per-line counters sum byte-exact to the same per-class totals (the decomposition exhaustive);
6. the instrumented run's census (convention-B) == the frozen λ158 record census (n_adj_pairs, n_equalterm_pairs, n_merges_done, n_merges_blocked, n_glued_cells);
7. product identity: the instrumented run's glued product (convention-A) == `composite_skip`'s own glued product, and the structure built over it == the frozen composite structure via `struct_divergences` (== []) AND full equality.

### 5.6 F2/F3 discipline (frozen)

- **F2**: exact integers/Fractions in every decision path (the bar cross-multiplications included); zero floating arithmetic in any counted or decision path (floats survive only in named timing fields); ENUM_GUARD snapshotted around EVERY counted window and asserted unchanged; the `derive_structure` battery-context call recorded per net (convention-B's input production fires `cells_of` OUTSIDE every counted pipeline, the λ158 precedent).
- **F3**: the declared 6-net stratified descope cohort (if over-budget): **rand02** (max glue 32,564), **rand14** (min glue 2,916), **rand07** (32,173), **rand22** (24,206), **rand09** (25,611, an MF-1 miss net), **rand15** (4,436) — a spread across the measured glue range; the descope + the recorded projection reported never silent. (Projection: NOT expected to fire — see §4 cost.)

### 5.7 The negative bars binding this lane (carried by name)

- **λ157's localization ruling (updated)**: the assembly′ share (λ171: asm_glu′ 205,978 = 20.78% of P) and the λ169 byte price (0.0650 B/op uni16 / 0.0226 B/op fing) co-reported on every glue-cost restatement; enumeration-elimination never re-asserted.
- **F-1's MF bindings + the FULL credit list** on every gluing-line restatement (the glue phase IS the F-1 mechanism's build side): GTM 2008 (Geyer–Torrisi–Morari) + WMY 2009 (Wen–Ma–Ydstie) + Lee–Preparata 1977 / Kirkpatrick 1983 / Aytekin 2022 + 1810.03370 (the conditioning acknowledgment) + Gamba 2202.11749 + 1711.02114 (three-author ICML 2018) + Plate 2609.31380 + LEO 2001.00218 + BJJ 2011 + Sarnak–Tarjan; MF-1 exact fractions (rand02 57/653, rand09 211/326, rand18 1161/1304); MF-2 (Q(net) span 1,301–1,306); MF-3 (cohort-mean, never cohort-wide).
- **λ163's front-loading**: §5.3's by-construction sum declared; the decisive new content = the class split + the reconciliation gates + the cut.
- **λ170 §11.7**: exact cross-multiplication for every boolean; ≈ displays never bar-carrying.
- **λ172's cost-ledger isolation**: the wrapper re-run at close ISOLATES the cost ledger (this executor keeps NO persistent ledger — fresh process per run; the re-run's record byte-compared mod timing only, then the registered record restored byte-exact).
- **λ173's scope rule**: this lane's cohort is the BUILT 28 — never a trained-side restatement; the trained side is C-2's object.

## 6. Novelty scan plan (dated layer, after this skeleton is committed + pushed)

Own targeted scan, scan-grade only, never load-bearing: the websearch integration FIRST with a TRIVIAL CONTROL PROBE (dead integration recorded, never silenced; failures recorded, retried); then 2–4 targeted queries on this lane's axis — **exact piecewise-region merge machinery op-cost decomposition / compile-time cost anatomy of PWA merging**; the standing flags carried: **2610.01369** (trained-PWL region merging with retraining — the MANDATORY first-hand read if reachable, the abstract pull at minimum); the GTM 2008 + WMY 2009 classical-home credits; the F-1 credit list (§5.7). The register's wave-12 scan findings (the MPC line counts regions/memory, never a merge phase's internal op classes; Fortune–van Wyk/Yap primitive-overhead established, never an op-class census; 2611.25969 PWLNet the freshest exact-PWL-cost genre entry, re-engaged by THIS fired lane) carried, re-checked where adjacent. NO scan treated as exhaustive.

## 7. Hygiene + ledger (frozen)

exp-045 (PID 55101, alive ~314 CPU-min at opening, results EMPTY) NEVER touched (verified read-only this session); probe_pair87.py NEVER imported; the untracked `verify-output.txt` NEVER staged; targeted `git add` ONLY; push after every commit; ALL RESULTS PROVISIONAL §28. At close: the STATE.md lane-close tail (own labels λ175/unit 191) + the ONE dated CRITIC-PROTOCOL amendment consuming λ175/unit 191 → NEXT FREE: λ176/unit 192 — SINGLE consumption; if the tail marker is already advanced past λ176/192 by the concurrent C-2 lane's close, NO double-consume, the state recorded, the lane stops.

---

## 8. DATED LAYER 2026-11-23 — THE NOVELTY SCAN (scan-grade only, never load-bearing)

**Provenance**: the websearch integration was **LIVE** (the control probe — "hyperplane arrangement point location preprocessing trade-off" — returned results first, per the standing discipline). Then this lane's own targeted queries on its axis: "exact piecewise affine region merging implementation op cost decomposition compile-time arithmetic operations counting 2026"; "neural network piecewise linear partition merge phase cost anatomy redundant computation elimination exact arithmetic November 2026"; "explicit MPC polyhedral partition region merging memory overhead internal operations bookkeeping cost". **No fresh work (< 6 months) decomposes a merge phase's internal op classes** — the MPC line re-confirmed at the classical home (regions/memory/throughput only: MathWorks explicit-MPC, the Bemporad survey line, the dominant-polytope and lattice-PWA reduction line — the GTM 2008 + WMY 2009 credits binding); nothing on op-class anatomy of exact PWA merging.

**2610.01369 — the MANDATORY first-hand read (reachable; the abstract pulled in full this session)**: Tamura & Tanaka, "From Redundancy to Minimality: Fixed-Point-Guided Hierarchical Reduction of Learned Piecewise-Linear Dynamics" (Oct 1 2026, cs.LG). Their object: a fixed-point-guided hierarchical REDUCTION of AL-RNNs — progressively LINEARIZING selected ReLU units, merging neighboring linear regions and graph nodes, with each reduced candidate RETRAINED under parent guidance; a symbol-level minimality certificate (≥ Q fixed points requires ≥ Q FP-containing symbols); the Chua system at 3 ReLU units (20% → 71% seed-macro success). **Declared delta (first-hand)**: their merging is a capacity-REDUCTION strategy with retraining for recurrent dynamics; λ175's object is the exact op-class COST ANATOMY of a frozen merge machinery under frozen op conventions on a frozen built cohort — no retraining, no capacity change, exact-integer counters with reconciliation kill-bars and product-identity gates. Disjoint objects; the shared vocabulary ("merging linear regions + redundancy") confirmed vocabulary-only. No overlap; the flag is discharged for this lane.

**Verdict**: scan-grade SCOPED-NOVEL at measurement level (the register's wave-12 verdict re-confirmed on this axis); trap risk LOW. NO scan treated as exhaustive. The standing engaged set carried, not re-flagged.

## 9. DATED RESULTS LAYER 2026-11-23 — THE MEASURED ANATOMY (PROVISIONAL, §28)

**Close chain (all pushed)**: skeleton a8e7d65 (write-first) → machinery + ALL-GATES-GREEN smoke (rand02 + rand14) → THE REGISTERED RUN (28/28, all gates first-try, nice 19, single process, wallclock 25.74 s ≈ 0.43 CPU-min = 4.3% of the ≤ 10 CPU-min ceiling; F3 never engaged) → the wrapper re-run (below) → this layer.

**F1 — CLEAN 28/28 (the kill-bar held)**: every net byte-reconciled BOTH conventions: conv-A glue total == λ171 `phases_measured.glue` == λ158 `composite.phases.glue` (cohort 433,143 ✓ byte-equal the register's grounding); conv-A site == `site_glue_new` (cohort 123,400 ✓); the other five phases re-executed as machinery necessity byte-equal the frozen columns (control, never new measurements); conv-B totals == `glue_ops` (cohort total 838,898; conv-B site_new cohort 123,257 — order-dependent, differs from conv-A's 123,400, both pinned per net in the record); my instrumented counts byte-equal the IMPORTED frozen machinery's own site/cnt/copied per class per net (both conventions); the conv-B census byte-matches the frozen λ158 record census (full JSON equality, 28/28). **No divergence anywhere. The decomposition is exhaustive by construction and gated: NEW + OUTPUT + PROBE == the phase total per class per net.**

**THE PER-NET CLASS TABLE (convention-A, the λ171 pipeline convention, PRIMARY):**

| net | glue total | new-code | output-copy | probe-copy | probe ≥ ½ | plurality |
|---|---|---|---|---|---|---|
| rand02 | 32,564 | 9,077 | 3,700 | 19,787 | ✓ | probe |
| rand03 | 8,079 | 2,427 | 1,448 | 4,204 | ✓ | probe |
| rand05 | 3,572 | 1,050 | 1,209 | 1,313 | ✗ | output |
| rand06 | 23,402 | 6,374 | 5,605 | 11,423 | ✓ | probe |
| rand15 | 4,436 | 1,269 | 1,698 | 1,469 | ✗ | output |
| rand22 | 24,206 | 6,778 | 4,623 | 12,805 | ✓ | probe |
| rand23 | 19,137 | 5,526 | 3,888 | 9,723 | ✓ | probe |
| rand27 | 18,392 | 5,293 | 4,055 | 9,044 | ✓ | probe |
| rand30 | 3,563 | 1,033 | 1,210 | 1,320 | ✗ | output |
| rand07 | 32,173 | 8,729 | 4,452 | 18,992 | ✓ | probe |
| rand08 | 25,943 | 6,918 | 6,673 | 12,352 | ✓ | probe |
| rand09 | 25,611 | 7,257 | 5,619 | 12,735 | ✓ | probe |
| rand10 | 3,688 | 1,076 | 1,273 | 1,339 | ✗ | output |
| rand11 | 2,900 | 1,060 | 227 | 1,613 | ✓ | probe |
| rand12 | 19,338 | 5,560 | 3,912 | 9,866 | ✓ | probe |
| rand14 | 2,916 | 1,064 | 227 | 1,625 | ✓ | probe |
| rand16 | 3,567 | 1,033 | 1,223 | 1,311 | ✗ | output |
| rand17 | 26,760 | 7,313 | 4,345 | 15,102 | ✓ | probe |
| rand18 | 23,020 | 7,359 | 3,160 | 12,501 | ✓ | probe |
| rand19 | 24,149 | 6,363 | 6,667 | 11,119 | ✗ | probe |
| rand20 | 26,553 | 7,234 | 4,324 | 14,995 | ✓ | probe |
| rand21 | 8,094 | 2,427 | 1,464 | 4,203 | ✓ | probe |
| rand24 | 8,107 | 2,427 | 1,470 | 4,210 | ✓ | probe |
| rand26 | 16,299 | 4,599 | 3,894 | 7,806 | ✗ | probe |
| rand29 | 15,020 | 4,260 | 4,035 | 6,725 | ✗ | probe |
| rand01 | 3,724 | 1,062 | 1,300 | 1,362 | ✗ | output |
| rand04 | 23,479 | 7,563 | 3,107 | 12,809 | ✓ | probe |
| rand25 | 4,451 | 1,269 | 1,713 | 1,469 | ✗ | output |

**THE COHORT TAXONOMY (conv-A, exact integers)**: total 433,143 = **new 123,400 (28.49%) + output 86,521 (19.98%) + probe 223,222 (51.53%)**. Probe ≥ 50% on **14/28** (exact 2·probe ≥ total; the ≥ ½ nets: rand02/03/22/23/07/11/12/14/17/18/20/21/24/04); output ≥ 50% on **0/28** (output share range 227/2,916 rand14 ≈ 7.78% .. 1,713/4,451 rand25 ≈ 38.49%); probe share range 1,469/4,451 rand25 ≈ 33.00% .. 19,787/32,564 rand02 ≈ 60.76%. **Plurality: probe on 26/28, output on 2/28 (rand15, rand25)** — the probe class is the cohort-majority AND the per-net plurality nearly everywhere, but it crosses the 50% per-net line on only half the cohort.

**THE CONVENTION-B CO-REPORT (the census 57,434-class; never normalized)**: total cohort 838,898 = new 123,257 + output 141,895 (16.91%) + probe 573,746 (68.40%); **probe ≥ 50% on 28/28** (min rand14 3,027/5,701 ≈ 53.10%), output ≥ 50% on 0/28. The two conventions' site totals differ (order-dependent scans; rand02 9,077 vs 9,071) while their CENSUSES are byte-identical per net (below). **The convention-dependence is itself the datum**: under the census accounting window (which includes the input-cell polygon reconstruction — L1_BPOLY, itself probe-dominated 350,524/405,898 — cells that merge away), clause 1's probe share crosses 50% on every net; under the pipeline convention (the walked cells carry their polys in), it does on half. Any future glue-cost bar MUST pin the convention (the register's own §C-1 pin, here measured load-bearing).

**THE PER-LINE ANATOMY (conv-A cohort; the taxonomy's machinery lines, destiny-resolved):**

| line | windows | ops | class |
|---|---|---|---|
| L4 CAND-POLY (surviving merged cells' polys) | 133 | **86,521** | OUTPUT |
| L4 CAND-POLY (blocked + subsumed candidates) | 212 | **137,360** | PROBE |
| L2 B-EDGES (input edge tables) | 435 | 39,106 | PROBE |
| L3 B-CKEYS (input line keys) | 435 | 16,925 | PROBE |
| L5A F-EDGES (post-merge edge tables) | 235 | 21,717 | PROBE |
| L5B F-CKEYS (post-merge line keys) | 235 | 8,114 | PROBE |
| SITE (new-code: ga5_contain 86,392 + ga5_area 16,335 + ga8_scan 8,726 + ga6_scan 7,941 + fp_* 4,006) | — | 123,400 | NEW |

**The decisive structural fact**: the copied share (309,743) is dominated by CANDIDATE CONSTRUCTION (L4: 223,881 = 72.26% of copied), NOT by the comparison indexes (L2+L3+L5: 85,862 = 27.72% of copied). Within L4, the discarded candidates (212 windows — 100 blocked non-convex attempts + 112 subsumed intermediates) carry 137,360 ops and the 133 surviving merged-cell polys carry 86,521. Conv-B adds L1_BPOLY 405,898 (67 output / 368 probe windows).

**THE DECLARED ELIMINATION CUT (applied; the bar's clause 2)**: the repeat-attempt memo (§5.4) ran on all 28 nets — **product identity 28/28 CLEAN** (the cut run's glued product == the uncut product == the frozen λ158 composite structure: `struct_divergences == []` AND full equality; the conv-B census byte-match re-asserted). **Savings: 10,974 ops cohort (2.53% of the phase; 20 memo hits, 325 fresh of 345 logical attempts)** — the honest datum: the λ158 merge loop does NOT substantially repeat attempts (it converges in ~1–2 sweeps; the fixpoint gate re-attempts only the residual equal-term adjacencies); memoization alone barely dents the phase. The reducible mass lives elsewhere (the sketch below).

**THE REDUCIBLE-CUT DESIGN SKETCH (priced, NEVER run this lane — the maximal probe elimination):** (i) the L4:probe class (137,360) — blocked-pair candidates could be screened by an incremental validity test that never constructs the full candidate poly (the containment check needs only the parents' boundary chains against the candidate's cons — derivable by edge-splicing the two parents' polygons along the shared edge, O(vertices), never the O(cons²) pairwise-crossing `cell_vertices`); the same splice constructor shrinks the OUTPUT class's price (86,521) without touching the output DATA — the surviving polys are intrinsic, their per-poly construction cost is method-bound; (ii) the L2/L3/L5 index classes (85,862) — the shared-segment test can read the overlap interval directly from cons+poly per pair, never materializing per-cell tables; (iii) conv-B's L1:probe (350,524) — the census window's input reconstruction, avoided entirely in the pipeline convention. **Priced new glue floor (design sketch, never run): total − probe = 209,921/433,143 ≈ 48.46% of the current phase** — the honest map any future glue-optimization bar must start from, with the measured per-net floors in results-l175.json (`floor.new_glue_floor`: rand02 12,777; rand14 1,291; cohort 209,921).

**THE ORDER-ROBUSTNESS DATUM (a surprise, recorded)**: my conv-A census is byte-identical per net to the frozen conv-B census (equalterm pairs 291, merges done 235, blocked 100, attempts 345, glued 200 — cohort AND per-net on the compared fields) despite the different input orders — the deterministic merge loop produces the same merge SET under both orders on this cohort, while the op counts are order-dependent (site 9,077 vs 9,071 on rand02). The census is order-robust; the cost anatomy is not. Also a **premise-precision note (documentary, never silent)**: the register §C-1's mechanism quote "291 equal-term pairs → 235 merges + 100 blocked" is the λ158 COHORT aggregate (`equalterm_pairs_total` 291, `merges_total` 235, `blocked_total` 100 — re-derived first-hand this session), not rand02's per-net census (rand02: 19 equal-term pairs, 14 done, 10 blocked, 25 attempts); the skeleton's rand02 pins (§5.2) were correct and are the pins of record.

**THE BARS, READ VERBATIM BOTH WAYS (exact cross-multiplication, never ≈ displays):**
- **BAR-GLUE-REDUCIBLE**: "the probe-copy class ≥ 50% of the glue-phase total on ≥ 20/28 nets" — **MEASURED 14/28 < 20: clause 1 FAILS**; "AND the declared elimination cut reproduces product identity 28/28 where applied" — **MEASURED 28/28 CLEAN: clause 2 PASSES**. The bar requires both: **DOES NOT FIRE.**
- **BAR-GLUE-INTRINSIC**: "the output-copy class ≥ 50% of the glue-phase total on ≥ 20/28 nets" — **MEASURED 0/28: DOES NOT FIRE.**
- **THE PRE-COMMITTED GRADED MIDDLE, reported as the measured per-net table (above)**: the copied share is NEITHER substantially a comparison-machinery artifact NOR the output's own construction — it is a genuine mixture: the probe class is the cohort-majority (51.53% conv-A; 68.40% conv-B) and the per-net plurality (26/28), dominated by DISCARDED-CANDIDATE construction (L4:probe 137,360 — 44.4% of the probe class), with the intrinsic output class real and second-largest (19.98%) — second to probe and near-parity with it on the small near-parity nets (rand05/10/16/25/30/01/15, where the output share peaks at 33.00–38.49% and output IS the plurality on rand15/rand25, the only two such nets) — and the comparison indexes (27.72% of copied) real but secondary. The convention-dependence (conv-B probe ≥ 50% on 28/28 vs conv-A 14/28) is recorded as data: the answer to "reducible or intrinsic" is **convention-pinned and mixture-shaped — the separation the register demanded BEFORE any future glue-cost bar is frozen is now measured: any such bar must (a) pin the convention, (b) treat L4 candidate construction (not the edge indexes) as the dominant reducible surface, and (c) carry the 133-poly output class as the intrinsic core.**

**Negative bars honored**: the assembly′ share co-reported on every glue-cost restatement (λ171 frozen: asm_glu′ 205,978 = 20.78% of P 991,105; the glue share 43.70%) + the λ169 byte price (52,755 B / 18,309 B for 811,796 saved ops = 0.0650 / 0.0226 B per saved op); the F-1 MF bindings + FULL credit list carried (GTM 2008 + WMY 2009 + Lee–Preparata/Kirkpatrick/Aytekin + 1810.03370 + Gamba 2202.11749 + 1711.02114 + Plate 2609.31380 + LEO 2001.00218 + BJJ 2011 + Sarnak–Tarjan); λ163's front-load (the class-sum-by-construction declared and gated); the λ170 §11.7 rule (every boolean above from exact integer comparisons); the λ173 scope rule (built-28 cohort, never a trained-side claim).

**F2/F3**: F2 clean — zero floats in any counted or decision path (floats only in `times_sec`); ENUM_GUARD asserted unchanged around every counted window; the `derive_structure` battery-context calls recorded per net (fires `cells_of` OUTSIDE every counted pipeline, the λ158 precedent). F3 never engaged (25.74 s ≈ 4.3% of the ceiling; no descope).

**Wrapper re-run (the λ172 cost-ledger isolation lesson)**: the registered record (sha256[:16] **5e6f96c0d67d4850**) snapshotted → the executor re-run in a FRESH process (no persistent cost ledger exists — structurally immune to the stale-ledger artifact class) → **DETERMINISTIC: 28 diffs, ALL timing-class (the per-net `times_sec.total` floats), ZERO others** → the registered record restored byte-exact (re-verified 5e6f96c0d67d4850). Total lane cost incl. smoke + wrapper: ≈ 56 CPU-s ≈ 0.93 CPU-min, ≈ 9.3% of the ceiling, nice 19, single process per run.

**Hygiene**: exp-045 (PID 55101, alive ~314 CPU-min at opening, results EMPTY) NEVER touched; probe_pair87.py NEVER imported; the untracked `verify-output.txt` NEVER staged; targeted git adds only; push after every commit; the concurrent C-2 lane's files NEVER opened.

*ALL PROVISIONAL §28 — the bar read, the class table, the cohort taxonomy, the priced floor, and every number above await the orchestrator's first-hand two-hands adjudication against results-l175.json.*

