# λ187 (unit 203) — C-6 TRAJECTORY-WITNESS: λ151's missing rung — move-anchored witness placements vs the box-anchored families on the planted P-SLIVER class

- **Fired**: 2026-11-22, 05:25:14 CET (STAMPED FROM THE CLOCK: `date` read at compose time — output "Sun Nov 22 05:25:14 CET 2026", copied verbatim; the timestamp-erratum binding rule), minutes lane (nice 19, **≤ 5 CPU-min hard ceiling**), per the wave-13 register §3 C-6 (audits/lambda179-wave13-register/report.md l.84–89 + table row l.167, ADJUDICATED "C-6/C-7 as budget allows"). **PROVISIONAL §28** — every result below is provisional until the orchestrator's first-hand adjudication; nothing here is a FINDING.
- **The lane consumes λ187/unit 203** (187+16=203 ✓). RACE GUARD (binding, from the firing prompt): the marker currently stands at NEXT FREE λ186/202; the C-7 L2-SWITCHER-LAW lane fires CONCURRENTLY holding λ186/202 — `audits/lambda186-*/` is NEVER opened by this lane (status at git log + the working tree only). At close, ONE dated CRITIC-PROTOCOL amendment: the tail re-read before every commit; if the marker stands at λ187/203 (C-7's amendment landed), consume it advancing the marker to λ188/204; if it still stands at λ186/202 (C-7 in flight), record this lane's consumption as a held-label note WITHOUT moving the marker backward — never double-consume, appends only, any discrepancy a dated note reconciling the interleaving.
- **Mode**: minutes-class compute, nice 19, single foreground process per stage; exact Fractions in every verdict path (F3); floats display-only over integer byte sums.
- **Scope of writes**: `audits/lambda187-trajectory-witness/` ONLY (+ the STATE.md tail registration with own labels λ187/unit 203 + the ONE dated CRITIC-PROTOCOL amendment at close). READ-ONLY everywhere else; closed lanes (λ109/λ136/λ142/λ151/λ105/λ92) read for substrate joins only, never written, never staged. `experiments/exp-045-h009-skeleton-timing/` (live heavy run) NEVER touched; `verify-output.txt` (untracked, repo root) NEVER staged; targeted git adds only, never `git add -A`.

## 1. THE OBJECT (frozen; transcribed VERBATIM from register §3 C-6 item 1, l.86)

> "λ151's missing rung: move-anchored witness placements vs the box-anchored families on the planted P-SLIVER class. [First-hand check: the P-SLIVER planted class + the rung language verified at audits/lambda151-chain-witness/report.md ✓.]"

First-hand re-verification this lane (before any placement work): λ151 measured ONLY box-anchored placements (W-CORNER k=4, W-INT 17×17, the ¼-grid — placements computable from the box alone) and the box-scoped net-relative decision procedure (W-VERT: in-box vertices of the arrangement of kink(b) ∪ kink(a) ∪ box edges at the certificate box) — never a placement anchored to the MOVE itself (the before/after pair jointly, or states along the parameter trajectory). The rung language verified at the λ151 record: "The honest valuation extends λ142's chain-lose datum one rung further" (report l.373, l.539, l.662) — the cost ladder (forms → chains → certificates) has a MISSING RUNG on the placement side: box-anchored families are measurably blind (corners 10/10 evaded, W-INT 6/10, ¼-grid 2/10) and the one non-evadable placement costs 7.95× the chain bytes; nothing was measured BETWEEN (move-anchored placements). The planted P-SLIVER class verified first-hand at the λ151 record §5 + L3: the registered instance (pair-87's nets: frozen-sub #223 rep vs #1705 vs, census-byte-matched, f-equal exactly on [−3,3]², divergence region {x > 1, y < −2x−1}) + the input-relabel sibling ({y > 1, x < −2y−1}), at the frozen box ladder M ∈ {13/4, 15/4, 4, 9/2, 6} — 10 member×box cells, f diverging on-box at every cell.

## 2. THE BARS, VERBATIM (frozen; register §3 C-6 item 2, l.87 — never paraphrased, read both ways)

> "**BAR-RUNG-EXISTS** iff a declared trajectory family achieves 10/10 at ≤ 4× chain bytes with the non-evadability battery clean; **BAR-RUNG-ABSENT** iff every declared family ≤ 4× misses ≥ 1 cell (opens the lower-bound lemma agenda)."

## 3. Bar-reading discipline (pre-committed BEFORE any run; no bar-shopping)

- **The 10 cells** = the 2 P-SLIVER members × the 5 boxes of the frozen ladder; every cell has f diverging on-box (λ151 L3 verified with interior witnesses at exact values). A family CATCHES a cell iff ≥ 1 of its witnesses has f_b(w) ≠ f_a(w) exactly. **10/10** = catches on all 10 cells.
- **"≤ 4× chain bytes", PRIMARY reading (the frozen corpus convention)**: the family's mean witness bytes per chain over the 70-chain λ109 corpus (per-junction witness sets summed per chain — the λ151 L1 table idiom) ≤ 4 × mean CH-MIN chain bytes = 4 × 599/5 = **2396/5 ≈ 479.2 B** (the CH-MIN convention frozen at λ142 l.228–235, re-derived first-hand in λ151 probe l.128–149 with the asserted corpus sum 8,386 B / mean 599/5). This is the frozen byte convention's own structure (the λ142/λ151 per-chain means).
- **"≤ 4× chain bytes", CO-REPORT reading (the per-junction convention)**: on every class-member junction, WIT-MIN(family at that box) ≤ 4 × CH-MIN(the junction's own single-step move bytes: the before/after 14-slot diff serialization). Disagreement between the readings = convention-data, reported honestly, never adjudicated by preference; the PRIMARY fires the bar.
- **Battery clean** = all clauses of §5 (B1–B6) pass for that family. A family achieving 10/10 with a dirty battery does NOT fire the bar (F3 control, binding).
- **BAR-RUNG-ABSENT** = among the declared families, every one within the ≤ 4× budget misses ≥ 1 of the 10 cells. A family catching 10/10 but over budget does NOT rescue (it is not "≤ 4×"); graded middles (10/10-but-over-budget; in-budget-but-blind) are reported as the measured per-family table, never shopped.
- **Falsifiers (programme-wide)**: F1 — a family's witness set flags a CLEAN junction (a placement defect; on truly f-equal-on-box junctions no exact placement can mismatch, so F1 firing = machinery defect — investigate, descope); F2 — any detection depending on defect knowledge in advance rather than a public placement rule computable from the stored nets + the declared box alone (the scheme is not a scheme); F3 — floats in any verdict path — KILL.

## 4. THE DECLARED TRAJECTORY FAMILIES (L0 pin 1 — the family list + placement rules, frozen BEFORE any run)

All families are public functions of (params(b), params(a), the declared box M) ONLY — pure exact-Fraction constructions; no battery-defect geometry enters any rule (B5/F2 structural). All four include the **shared corner floor** (the 4 box corners — the λ151 W-CORNER family folded in as the format's free floor, declared honestly: the floor alone is measured blind on P-SLIVER at 10/10 cells in λ151, so any P-SLIVER catch by a floored family comes from its move-anchored points; the per-cell catch decomposition reports floor-catches vs move-catches).

- **MA-1 M-EDGE (the move's kink footprint on the box boundary)**: all in-box intersections of the kink lines of the MOVE — the union kink_lines(b) ∪ kink_lines(a) (the λ109 E3 kink-line convention: L1 rows' lines + per-L1-state masked L2 lines, copied verbatim from the λ151 probe, itself λ109 atlas_census.py l.165–220 lineage) — with the 4 box-boundary lines, + the corner floor. Rationale: the λ151 P-SLIVER catches were exactly kink-line ∩ box-edge vertices; the move's boundary footprint is where an open wedge must exit the box.
- **MA-2 M-CROSS (cross-net kink intersections)**: all in-box intersections of a kink line of b with a kink line of a (cross-net pairs ONLY — pairs that exist only because there is a move), + the corner floor. Rationale: the divergence of a PWA difference is created where the two endpoint nets' folding structures interact.
- **MA-3 M-PIVOT (the changed-unit swept-line pivots)**: for each L1 unit i ∈ {0, 1} whose (W1 row i, b1[i]) differs between b and a: the intersection point of the unit's before-line (line_b(i)) and after-line (line_a(i)) — the pivot of the swept kink line — in-box only; parallel swept lines (direction unchanged, offset moved) recorded as no-pivot; + the corner floor. Rationale: the parameter trajectory's own swept geometry — the point the moving line pivots around. (L1 units only: the primitive sweeps; masked L2 lines are state-derived. Declared as such.)
- **MA-4 M-MID (the move's midpoint trajectory state)**: the parameter-midpoint state m = per-slot (a+b)/2 over the 14 canonical slots (exact Fractions); witnesses = in-box vertices of the arrangement of kink_lines(m) ∪ box edges at the certificate box (the λ109 E3 arrangement-vertex construction applied to the single midpoint state; corners included by construction). Rationale: as the parameters travel b → a the kink lines sweep; the midpoint state's arrangement samples the swept trajectory.

**The box-anchored comparison families** (frozen at the λ151 record, re-measured on the same class/boxes for the comparison table — the mechanism deliverable is move-anchored VS box-anchored): W-CORNER (k=4), W-INT (17×17, step 2M/16), the ¼-grid (step 1/4), W-VERT (the complete net-relative decision procedure — the λ151 non-evadable 7.95× anchor).

## 5. THE NON-EVADABILITY BATTERY (L0 pin 2 — the clauses pinned at the λ151 record, frozen BEFORE any run)

- **B1 (the rung clause)**: the P-SLIVER class (registered instance + input-relabel sibling) caught on all 10 member×box cells of the frozen ladder.
- **B2 (pair-16)**: the registered pair-16 junction (λ109 pair i=16, junction 7→8) caught at its registered catch box M = 15/4 (≥ 1 exact mismatch); the registered [−2,2]² MISS co-reported as placement data, never a bar leg.
- **B3 (fs-891, the endpoint slot)**: pinned at the λ151 record's own endpoint construction — W(end) = in-box arrangement vertices of the TRUE fs-891 net at its certified box M = 13/2; the STALE pre-repair artifact's route_eval must mismatch ≥ 1 witness (λ151 measured 2/10 at (±13/2, −5/2), stale-routed −1 vs true 0). DECLARED SCOPING (honest, at L0): the λ151 record pins the endpoint slot's construction (report §3: "Per ENDPOINT (the fk witness), the box is the endpoint net's OWN certified box"); the rung's object is JUNCTION placement, so B3 binds on the record's pinned endpoint construction (family-independent) — with each family's OWN endpoint variant (the move degenerating to the identity move b = a) CO-REPORTED as placement data.
- **B4 (F1 — no false positives)**: (a) 0 mismatches on the pair-87 equality boxes M ∈ {2, 3} (the registered f-equality exactly on [−3,3]²); (b) the λ151 F1 corpus battery extended to every declared family: 0 mismatches on ALL 826 stored λ109 steps at their admission boxes (any mismatch investigated as a stored-chain or placement defect, never silently passed).
- **B5 (F2 — public placement)**: structural — every family is a pure function of the stored nets + the declared box; asserted by construction and by the quoted placement rules.
- **B6 (F3 — exactness)**: exact Fractions in every verdict path; byte comparisons exact-Fraction inequalities; floats display-only over integer byte sums.

## 6. THE 4× CHAIN-BYTE BUDGET (L0 pin 3 — the frozen byte conventions + the arithmetic, declared BEFORE any run)

- **Chain bytes**: CH-MIN (λ142 l.228–235, copied verbatim in the λ151 probe l.128–149): parameters flattened in the canonical order (14 slots, addresses 0..13); per step the before/after diff; each changed entry = 1 address byte + len(str(Fraction(new_value))) + 1 separator byte; steps joined by ';'. A junction's own move bytes = the single-step serialization (no joiners). The corpus re-derivation asserts the frozen sum 8,386 B / mean 599/5 B (the λ142 table, UNADJUDICATED-FLAGGED, reproduced byte-exactly in λ151 — substrate verification, not adjudication; the flag carried).
- **Witness bytes**: WIT-MIN (λ151 §4): per witness str(Fraction(x)) + ',' + str(Fraction(y)) + ',' + str(Fraction(v)) (2 commas), witnesses joined by ';' → WIT-MIN(W) = Σ [len(str(x)) + len(str(y)) + len(str(v))] + 2k + (k−1); WIT-COORD (value-free) the sensitivity column.
- **The budget (PRIMARY, corpus convention)**: mean family witness bytes per chain ≤ 4 × 599/5 = 2396/5 ≈ 479.2 B. **CO-REPORT (per-junction)**: WIT-MIN ≤ 4 × the junction's own move bytes on every class member; corpus per-junction means co-reported.
- **Honest projection (never a target)**: the λ151 ladder anchors — corners 3.09× (blind), W-VERT 7.95× (complete). MA-1 is the boundary subset of W-VERT's placement; its corpus ratio lands between the anchors — WHICH SIDE OF 4× IS THE RUNG'S MEASUREMENT. MA-2/MA-3 are sparse (k small); MA-4 single-state.

## 7. THE CONTROLS (F1/F2/F3) + the λ136 WRAPPER RULE (binding)

- **F1 = the λ151 substrate reproduction** (the P-SLIVER planted class re-verified at the record BEFORE any placement work; divergence = KILL): (a) pair-87 params byte-matched against the λ105 census records AND the λ136 F2 record (the λ151 anchor pattern); (b) the λ136 F2 record re-verified LIVE via the λ136 wrapper import (below); (c) the λ151 L3 evasion map for the box-anchored families reproduced EXACTLY (corners evaded 10/10; W-INT 6/10 — evaded at all boxes < 9/2; ¼-grid 2/10 — first contact exactly 15/4; W-VERT 0/10 with the 1/29 catch at every box); the divergence regions + interior witnesses at exact values; the equality-box anchor (equal at M ∈ {2, 3}, not at 13/4); corner f-equality at M = 6; (d) pair-16 (2/8 W-VERT catch at 15/4 via the two left box corners; 0/289 at [−2,2]²; the registered 217 on the step-¼ grid) + fs-891 (k = 10 endpoint witnesses; 2/10 stale mismatches at (±13/2, −5/2), −1 vs 0; the pre-repair 27-fail grid; both fk keys byte-matched: stale c094495d… / repaired 9daeede3…).
- **F2 = the frozen-byte-convention budget arithmetic**: the 4× budget computed from the frozen conventions (declared §6), executed exactly (Fraction inequalities); the CH-MIN corpus re-derivation asserted (599/5).
- **F3 = the non-evadability battery at the λ151 record's clauses** (§5): a family achieving 10/10 with a dirty battery does NOT fire the bar.
- **The λ136 wrapper rule, ALL FIVE STEPS (binding verbatim)**: pin-verify (sha256 of probe_pair87.py == the registered pin 249e517999d96e14c1445f93c573bb89d37c68ce20c89bfd7355d7f6ad2e9e84) → snapshot (results-l136.json read byte-exact pre-import) → import (importlib-direct; SystemExit caught; the import re-runs the λ136 pre-F2 pipeline + the F2 substrate cross-check and writes the F2-stage record at the checkpoint — the wrapper is robust to wherever top-level execution stops) → restore (the snapshot written back) → byte-compare (restored == pre-import, sha). The five steps reported in the probe output + machine record. **probe_pair87.py is NEVER bare-imported.** Bonus verification: the F2 content the import writes is compared against the frozen record's F2 key (canonical JSON) — the substrate cross-check reproduced LIVE.
- **Machine wrapper verdict REQUIRED** (the l178-wrapper.json pattern): snapshot (results-l187.json + the cost ledger) → fresh nice-19 re-run of the FULL registered stage to a separate path (the registered record NEVER overwritten; the sha equality IS the restore verification) → byte-compare normalized on timing-class fields ONLY → the registered record re-hashed byte-unchanged; **any persistent cost ledger ISOLATED on the re-run** (removed → fresh on re-run → original restored byte-exact, sha-verified).

## 8. SUBSTRATES + PROVENANCE (locate-first-hand duty, discharged at the skeleton)

- The 70 λ109 chains: audits/lambda109-gauge-orbit-atlas/results.json (tiers 38@2 / 31@C / 1@4; Σ 826 steps). The λ151 machinery: audits/lambda151-chain-witness/probe_l151.py — every needed block COPIED VERBATIM with dated provenance (the λ142/λ109 lineage headers it carries); probe_l151.py itself never imported (closed lane, read-only join).
- The λ136 frozen record + instrument: audits/lambda136-pair87-anatomy/{results-l136.json, probe_pair87.py} — the sha pin above; the wrapper five steps binding on ANY import.
- The pair-87 census anchor: audits/lambda105-census-base-rate/census-records.jsonl (nets 223/1705).
- The fs-891 battery: audits/scratch-l92/integrity-sweep-results.json + the pre-repair machinery at commit 3721a37 (git show into a session-temp tree at run time, never committed into the lane — the λ151 pattern; repair commit 8d91804).
- **λ142 UNADJUDICATED-FLAGGED carried**: the CH-MIN chain-byte table is substrate PROVISIONAL §28 landscape in this lane's restatements, exactly as in λ151.

## 9. Scan record (executed BEFORE this skeleton's commit — control probe FIRST; scan-grade only, never load-bearing; no scan treated as exhaustive)

- **Control probe: LIVE** (websearch returned results first). Query "hyperplane arrangement point location preprocessing trade-off" → arXiv 1712.02913 (decomposing arrangements; the standing control hit, the λ183/λ185 precedent).
- **The register's targeted query, VERBATIM**: "trajectory-based certificate placement adversarial verification reachable set anchor points neural network 2026" → the star-set reachability line (Tran et al. 2019; NNV3 arXiv 2609.30050 — reachable-SET anchoring for input-set safety verification), trajectory-PREDICTION adversarial attacks (Tan et al. ICML 2023 — adversarial attacks on trajectory-prediction models; a different "trajectory"), the FOCAL lab listing (the CAV 2022 Shared Certificates genre credit re-observed), a NeurIPS listing "Localized Certificate Repair" (control-systems certificate repair; different object). **NOTHING on trajectory/move-anchored witness PLACEMENT families with non-evadability batteries — the register's nothing-found RE-VERIFIED fresh this date.**
- **Claim-phrased variant**: "witness point placement soundness completeness piecewise linear function equality test set certification adversarial evasion" → the model-extraction critical-point WITNESS discovery line (Jagielski et al. arXiv 2003.04884 §5.3 — witnesses to critical points found by INTERPOLATING between query points; genre neighbour: interpolation-witness vocabulary; declared delta: their witnesses locate critical points of ONE net for parameter extraction, never a placement FAMILY for cross-state f-equality certification on a stored-chain format), the PL certification soundness/complepleteness line (Leino arXiv 2301.08842 — certification-procedure completeness limits; never placement families), the classical verifiers (Reluplex/BaB/MIP).
- **arXiv export API over HTTPS**: query all:"witness placement" AND all:"neural network" (date-sorted) → EMPTY.
- **Verdict (scan-grade)**: SCOPED-NOVEL at measurement level; trap LOW (the CAV 2022 shared-certificates genre credit carried from the register; the 2003.04884 interpolation-witness note added as the freshest vocabulary neighbour, delta declared). The fired lane's own mandatory first-hand reads: discharged at the λ136/λ151 records (first-hand, this session); no new mandatory-read flag raised.

## 10. Execution mandate (decomposed; small committed increments)

1. [x] this skeleton (write-first; bars VERBATIM both ways; families + battery + budget frozen at L0; controls + wrapper + scan recorded) — commit + push.
2. [ ] machinery + substrate: probe_l187.py (the λ151 machinery copied verbatim with provenance; the four MA families; the λ136 five-step wrapper; the F1 anchors asserted) — commit + push.
3. [ ] the registered run: the full battery (F1 substrate reproduction → family placements → the 10-cell evasion map → the corpus byte table → the battery clauses) → results-l187.json + run log — commit + push.
4. [ ] the machine wrapper verdict (seven-step protocol §7; cost ledger isolated) — commit + push.
5. [ ] the dated results layer in this report: the bar read both ways with the per-family table (placements k, bytes, cells achieved/missed, battery verdicts); F1/F2/F3 outcomes; cost honesty vs the ceiling; surprises — commit + push.
6. [ ] STATE.md tail registration (own labels λ187/unit 203) — commit + push.
7. [ ] the ONE dated CRITIC-PROTOCOL amendment per the race guard (§ header) — commit + push.
8. [ ] report to the orchestrator.

PARTIAL markers with explicit progress ACCEPTABLE; silence NOT. **Cost ceiling ≤ 5 CPU-min (nice 19)**; the projection: the λ151 probe ran 10.3 CPU-s for a superset of the F1 battery; the λ136 import ≈ 1.5 s; the wrapper re-run ≈ doubles the registered run — comfortably inside, honestly accounted in l187-cost.json. On push rejection or .git/index.lock: wait and retry, never force. If the execution threatens to collapse into artifact-verification without the move-anchored placement mechanism, STOP and report.

---

## DATED RESULTS LAYER (2026-11-22, 05:28:51 CET — STAMPED FROM THE CLOCK: `date` read at compose time, output "Sun Nov 22 05:28:51 CET 2026", copied verbatim; ALL PROVISIONAL §28; every number first-hand from the registered machine record results-l187.json, sha fcaeff1d833e3f5b…)

**HEADLINE (PROVISIONAL): BAR-RUNG-ABSENT FIRES; BAR-RUNG-EXISTS does not.** The registered run measured all four frozen trajectory families on the planted P-SLIVER class: the only declared family within the ≤ 4× chain-byte budget (MA-3 M-PIVOT, corpus ratio 26331/8386 ≈ **3.14×**) misses **10/10** cells — its move-anchored component is EMPTY on the class (both members' L1 sweeps are parallel: 2 changed units, 1 direction-preserving sweep, **0 pivots in-box at every box**; the family degenerates to the corner floor, which λ151 already measured blind at 10/10) — so **every declared family ≤ 4× misses ≥ 1 cell, the frozen ABSENT clause's exact read**. The lower-bound lemma agenda OPENS with a measured seed: non-evasion IS achievable in the move-anchored direction — MA-1 M-EDGE (the move's kink footprint on the box boundary) catches **10/10, every catch move-anchored** (the λ151-recorded catching-witness class reproduced: e.g. (17/16, −13/4) with f 0 vs 1/4; (5/4, −4) 0 vs 1; (7/4, −6) 0 vs 3) at k = 18 (vs W-VERT's 29) — but it costs 28891/4193 ≈ **6.89×** the chain bytes corpus-side (143–234 B per class cell against the 112 B per-junction co-report budget, OVER at every cell). The rung between λ151's anchors (3.09× corners-blind / 7.95× W-VERT-complete) is now MEASURED, not empty: it contains a non-evadable move-anchored family at 6.89× — and the ≤ 4× sub-region contains only placements measurably blind on this class.

### The per-family table (the bar read both ways; every cell/byte first-hand from results-l187.json)

| family (placement rule as frozen §4) | class catches (10 cells) | catching witnesses (exact) | corpus k min/max | PRIMARY ≤ 4×? (mean B/chain vs 2396/5) | CO-REPORT per-junction? (per cell vs 4 × 28 = 112 B) | battery (B1–B6) |
|---|---|---|---|---|---|---|
| **MA-1 M-EDGE** (move kink footprint ∩ box boundary + corner floor) | **10/10** (all move-anchored; 1 catch/cell) | e.g. (17/16, −13/4): f 0 vs 1/4; (5/4, −4): 0 vs 1; (7/4, −6): 0 vs 3 | 4/14 | NO — 28891/4193 ≈ **6.89×** (28891/35 ≈ 825.46 B) | NO — OVER at all 10 cells (143–234 B) | CLEAN (B2 2 catches, corner-floor; B3 pinned slot caught; B4 0; B5; B6) |
| **MA-2 M-CROSS** (cross-net kink intersections + corner floor) | **0/10** — every cross-intersection lies ON a divergence-region boundary, where f agrees by continuity (the wedge apex (1, −3) included: f-equal) | none | 4/9 | NO — 34901/8386 ≈ **4.16×** (the near miss) | NO — OVER at all 10 cells (114–143 B) | CLEAN |
| **MA-3 M-PIVOT** (changed-unit swept-line pivots + corner floor) | **0/10** — the move-anchored component EMPTY on the class: changed_units 2, parallel_sweeps 1, pivots_in_box 0 at every box (k = 4 = corner floor alone) | none | 4/5 | **YES — 26331/8386 ≈ 3.14×** (376.16 B) | YES — WITHIN at all 10 cells (28–57 B) | CLEAN — and blind |
| **MA-4 M-MID** (parameter-midpoint-state arrangement vertices) | **9/10** — missed at M = 13/4 BOTH members; first contact exactly 15/4 (the ¼-grid's own threshold, a fresh coincidence datum) | (9/8, −15/4): 1/2 vs 1; at M=6 three catches (9/4, −6), (9/8, −6), (10/7, −6) | 4/18 | NO — 33225/4193 ≈ **7.92×** | NO — OVER at all 10 cells (228–317 B) | CLEAN |

**The box-anchored comparison column (F1-reproduced exactly, the mechanism deliverable)**: corners evaded 10/10 (0/4 at every cell); W-INT evaded 6/10 (first contact 9/2); the ¼-grid evaded 2/10 (first contact exactly 15/4); W-VERT 0/10 (1/29 at every cell) — the λ151 L3 evasion map reproduced field-level, plus its L1 corpus aggregates byte-exact (826 steps; k_vert 4/7730/18; byte sums corner 25,921 / int 2,552,926 / vert 66,638 / ends 20,154; f1_failures 0).

### THE THREE-WAY CONTROL OUTCOMES

- **F1 (the λ151 substrate reproduction): PASS, field-level.** (a) pair-87 params byte-matched (λ105 census = the λ136 F2 record); (b) **the λ136 five-step wrapper executed with the live F2 re-verification**: pin-verify sha256 249e5179… MATCH → snapshot 35,360 B (sha 78048a9016ee7669…) → import under the wrapper (the module's top-level ran the FULL λ136 pipeline to completion here — record keys all 10 at stop, a STRONGER live re-derivation than the incident's F2-checkpoint truncation; the recorded divergence class does not arise under the wrapper) → the import's F2 content BYTE-MATCHES the frozen F2 key → restore → byte-compare BYTE-EXACT (78048a9016ee7669… both sides); (c) the planted-class evasion map, interior witnesses (10/10 cells, exact f-values), equality boxes (M ∈ {2, 3} equal, 13/4 not), corner f-equality at M = 6 — all reproduced EXACTLY vs results-l151.json; (d) pair-16 (2/8 W-VERT catch at 15/4 via the two left box corners; 217 on the ¼-grid; 0/289 at [−2,2]²) + fs-891 (both fk keys byte-matched; the 27-fail grid first (−13/2, −5/2) −1 vs 0; endpoint slot k = 10, stale mismatches 2/10 at (±13/2, −5/2)) reproduced EXACTLY. Divergence KILL never triggered.
- **F2 (the frozen-byte-convention budget arithmetic): PASS, exact.** CH-MIN corpus re-derived (sum 8,386 B, mean 599/5 — asserted); the class junctions' own move bytes computed exactly: **p87 = 28 B, p87_swap = 28 B** (co-report budget 112 B); PRIMARY threshold 2396/5 ≈ 479.2 B; every ratio an exact Fraction (28891/4193, 34901/8386, 26331/8386, 33225/4193). Both budget readings AGREE on every family's verdict (MA-3 within, the others over) — no convention-data disagreement on the bar read.
- **F3 (the non-evadability battery at the λ151 record's clauses): PASS — the battery is CLEAN for all four families; the budget is the discriminator, never the battery.** B2: all four catch pair-16 at 15/4 (2 catches each — all via the shared corner floor, 0 move-anchored catches there, the λ151 corner-catch datum carried); B3: the pinned endpoint slot (the λ151 record's own construction, family-independent) catches the stale artifact 2/10 — and the family OWN endpoint variants co-reported: MA-1 and MA-4 catch 2/10 (their identity-move placements contain the kink∩edge points), MA-2 and MA-3 0 (corner floor only — the λ151 ground_k = 0 datum's echo); B4: equality boxes + the full 826-step corpus battery clean for all four (0 mismatches); B5 structural (every placement a pure function of (stored nets, box)); B6 exact (Fractions in every verdict path; floats display-only). **A family achieving 10/10 with a dirty battery does not fire the bar — measured: the one 10/10 family (MA-1) is battery-clean and fails ONLY the byte clause.**

### MACHINE WRAPPER VERDICT: PASS (l187-wrapper.json)

Snapshot (registered results-l187.json sha fcaeff1d833e3f5b…; l187-cost.json sha 7c53b2450d40c429…) → fresh nice-19 re-run of the FULL registered stage to the ISOLATED outdir wrapper-rerun/ (returncode 0, 8.4 s wall; the registered record NEVER overwritten) → byte-compare normalized on timing-class ONLY (meta.seconds, meta.cpu_seconds removed): **0 leaf diffs** — every bar boolean, cell datum, byte sum, battery clause, and the λ136-wrapper record IDENTICAL across runs → the registered record re-hashed byte-UNCHANGED (the sha equality IS the restore verification) → **the persistent cost ledger ISOLATED on the re-run** (the rerun's ledger lives in its own outdir, stage "wrapper-rerun"; the registered ledger re-hashed byte-unchanged).

### Cost honesty (vs the ≤ 5 CPU-min ceiling)

Registered run **8.09 CPU-s** (l187-cost.json: run:start+run:done, single nice-19 foreground process); wrapper re-run 8.4 s wall (post-registration verification compute, the λ177/λ180/λ183 reading); the λ136 wrapper import ≈ 1.3 s inside each run; all-in lane compute ≈ 17 CPU-s ≈ **0.28 CPU-min ≈ 5.7% of the ceiling**. One display-class artifact recorded never silent: the run log carries a trailing blank-space run between the final P() lines (interleaved buffered stdout of the wrapped λ136 import; the machine records — pure json.dump — are clean).

### Surprises (recorded, never silent)

1. **MA-1's catches are exactly the λ151-recorded catching-witness class** — the same single arrangement vertex per cell (kink-line ∩ box-edge points, e.g. (17/16, −13/4)), i.e. the complete family's P-SLIVER detection content survives the drop from 29 to 18 witnesses, but NOT below: the byte price stays ≥ 5.1× the junction's own move bytes on every cell (143/28 at M=4) and 6.89× corpus-side.
2. **MA-2's structural lesson**: cross-net kink intersections are precisely the WRONG anchor for open-region divergence — they lie ON the divergence region's boundary, where the PWA difference vanishes by continuity (0/10 catches with k = 14: the apex (1, −3) is itself f-equal).
3. **MA-4's first contact at exactly 15/4** — the same box threshold as the ¼-grid's, from a completely different (trajectory-state) placement: a coincidence datum, mechanism prose not claimed.
4. **The ≤ 4× region is a corner-floor neighborhood**: the corner floor alone costs 3.09× (the λ151 datum), leaving ≈ 91 B ≈ 4–5 move-anchored witnesses of budget room; the class's non-evadable boundary footprint needs 14 (MA-1) — the measured seed for the lower-bound lemma agenda (scoped to this architecture + the P-SLIVER class + the declared families; no general statement claimed).
5. The λ136 wrapper import ran the FULL pipeline to module end (all 10 record keys) rather than stopping at the F2 checkpoint the incident layer described — the stronger live re-derivation; the five-step discipline held identically (restore byte-exact verified).

*Status: PROVISIONAL (§28) — lane execution complete through the wrapper verdict; the STATE.md tail registration + the ONE dated CRITIC-PROTOCOL amendment follow; the orchestrator adjudicates from results-l187.json, l187-cost.json, l187-wrapper.json, and this layer.*

---

## ORCHESTRATOR ADJUDICATION LAYER (clock-read 2026-11-22, ~05:4x CET — λ187 CLOSED)

**ADJUDICATED ACCEPT — BAR-RUNG-ABSENT FIRES (the lower-bound lemma
agenda opens with a measured seed); BAR-RUNG-EXISTS does not fire:
no declared family achieves 10/10 within the ≤ 4× budget — the only
in-budget family (MA-3 M-PIVOT, 26331/8386 ≈ 3.14×) is BLIND on the
planted P-SLIVER class (0/10, its move-anchored component EMPTY —
corner floor alone, λ151-measured blind); the one 10/10 family
(MA-1 M-EDGE) is over budget under BOTH byte conventions.**

### First-hand verification (independent of the lane)

- **The bar arithmetic verified at the record**: in-budget families
  = {MA-3} only (both budget conventions AGREE on every family — no
  convention-data disagreement); MA-3 misses all 10 cells → the
  ABSENT clause's "every declared family ≤ 4× misses ≥ 1 cell" reads
  exactly; rung_exists false.
- **The per-family table verified**: MA-1 M-EDGE 10/10 all
  move-anchored (6.89× primary / 143–234 B co-reported — OVER both);
  MA-2 M-CROSS 0/10 (4.16×, over) — the structural lesson verified:
  cross-net kink intersections lie ON the divergence boundary where
  f agrees (the apex (1,−3) f-equal); MA-4 M-MID 9/10 (7.92×, over;
  first contact exactly 15/4 — the ¼-grid's own threshold); MA-3
  3.14× within, blind.
- **F1 PASS field-level**: the planted-class evasion map, interior
  witnesses, equality boxes, pair-16 (2/8, 217, 0/289), the fs-891
  endpoint slot (2/10 at (±13/2, −5/2) — the family variants
  co-reported: MA-1/MA-4 catch, MA-2/MA-3 not, exactly as the record
  shows), and the L1 corpus aggregates ALL byte-exact vs
  results-l151.json; f1_failures empty.
- **The λ136 five-step wrapper verified**: pin 249e5179… → snapshot
  78048a90… → import (the FULL λ136 pipeline to module end —
  stronger than the incident's F2-checkpoint stop) → **live F2
  byte-match** → restore byte-exact; probe_pair87.py never
  bare-imported. The lane's own machine wrapper: PASS, 0 leaf
  diffs, registered record byte-unchanged, cost isolated.
- **F2 exact**: class move bytes p87 = p87_swap = 28 B; CH-MIN
  8386 B / mean 599/5 re-asserted (the λ142 UNADJUDICATED-FLAGGED
  status carried honestly); both budget readings agree on every
  verdict.
- **The battery clean for all four** — the budget is the
  discriminator, never the battery (B2 via the corner floor; B3 the
  pinned slot with variants co-reported; B4 equality boxes + the
  826-step corpus; B5/B6 clean).
- **Cost honest**: 8.09 CPU-s registered + 8.4 s wrapper ≈ 0.28 of
  ≤ 5 CPU-min (5.7%) — the cheapest measurement lane alongside C-1.

### The adjudicated governing statement

λ151's missing rung is measured: non-evasion IS achievable
move-anchored (MA-1 catches 10/10 at k=18, reproducing the exact
catching-witness class) but NOT within the 4× budget — the ≤ 4×
sub-region is a corner-floor neighborhood (floor alone 3.09×, ≈ 91 B
of room; the class's non-evadable boundary footprint needs 14
witnesses). λ151's trade-off gap now has an interior measured point
at 6.89×. The lower-bound lemma agenda opens with a measured seed.
Scoped to this architecture + class + declared family set; no
general statement claimed. MA-2's structural lesson is registrable:
cross-net kink intersections are the wrong anchor for open-region
divergence — they lie on its boundary where the PWA difference
vanishes.

### Disposition

PORTFOLIO dated entry + STATE window landed by the orchestrator.
Ledger: λ187/203 consumed IN PLACE (2dee8ff — C-7 in flight at its
close; the marker held at λ186/202, then advanced past by C-7's
amendment to λ188/204 — the interleaving verified at the tail).
Lane CLOSED.
