# λ193 (unit 209) — W14-D RUNG-LEMMA: the scoped lower-bound lemma the λ187 firing opened

- **Fired**: 2026-11-22, 06:00:05 CET (STAMPED FROM THE CLOCK: `date` read at compose time — output "Sun Nov 22 06:00:05 CET 2026", copied verbatim; the timestamp-erratum binding rule), minutes-class lane (nice 19, **≤ 5 CPU-min hard ceiling**), per the wave-14 register §2 W14-D + §3 "FIRE AS SLOTS FREE … W14-D (λ193/209)" (audits/lambda189-wave14-register/report.md l.221–272 + l.458, ADJUDICATED). **PROVISIONAL §28** — every result below is provisional until the orchestrator's first-hand adjudication; nothing here is a FINDING.
- **The lane consumes λ193/unit 209** (193+16=209 ✓). RACE GUARD (binding, from the firing prompt): the marker currently stands at NEXT FREE λ192/208 (NOTE AT THIS MARKER), held by the in-flight W14-C GHOST-ATLAS lane (skeleton observed at git HEAD 1a6ddcb; its amendment NOT landed at this lane's opening — status read at the ledger tail + git log ONLY). `audits/lambda192-*/` is NEVER opened by this lane at any point. At close, ONE dated CRITIC-PROTOCOL amendment: the tail re-read before every commit; if W14-C's amendment has landed (consuming λ192/208, marker → λ193/209), consume λ193/209 advancing the marker to λ194/210; if NOT, record this lane's consumption as a held-label note WITHOUT moving the marker backward (never double-consume; appends only; any discrepancy a dated note reconciling the λ192/λ193 interleavings).
- **Mode**: minutes-class compute, nice 19, single foreground process per stage; exact Fractions in every verdict path (F3); floats display-only over integer byte sums.
- **Scope of writes**: `audits/lambda193-rung-lemma/` ONLY (+ the STATE.md tail registration with own labels λ193/unit 209 + the ONE dated CRITIC-PROTOCOL amendment at close). READ-ONLY everywhere else; closed lanes (λ105/λ109/λ136/λ142/λ151/λ187) read for substrate joins only, never written, never staged. `experiments/exp-045-h009-skeleton-timing/` (live heavy run) NEVER touched; `verify-output.txt` (untracked, repo root) NEVER staged; targeted git adds only, never `git add -A`.

## 1. THE OBJECT (frozen; transcribed VERBATIM from the register §2 W14-D item 1, l.223–234 — never paraphrased)

> "Draft and attempt the scoped lower-bound lemma the λ187 firing opened: on the planted P-SLIVER class at the frozen architecture, under the frozen per-junction byte convention (budget 112 B; 4× = 448 B; corner floor 3.09× ≈ 357 B; headroom ≈ 91 B), every move-anchored placement family that passes the non-evadability battery 10/10 must carry ≥ 14 distinct witnesses, and each witness costs ≥ 28 B in the declared encoding class (p87 = p87_swap = 28 B measured), so ≥ 392 B > 91 B — hence NO move-anchored family is simultaneously complete and ≤ 4×. **The λ142 CH-MIN UNADJUDICATED-FLAGGED status is CARRIED (the lemma's budget constant descends from it) — the firing prompt RESTATES the flag.**"

**The λ142 CH-MIN UNADJUDICATED-FLAGGED status is CARRIED and RESTATED here and wherever the budget constant appears below**: the CH-MIN chain-byte convention (λ142 l.228–235; corpus sum 8,386 B / mean 599/5 B) is substrate PROVISIONAL §28 landscape; every budget number in this lane descends from it.

First-hand re-verification this lane (before any placement work): the register §2 W14-D read IN FULL (l.221–272); the λ187 record verified first-hand — adjudicated ACCEPT at its report tail (commit chain per the ledger note; the register's own §6 pins 56d9994 for λ186+λ187): **BAR-RUNG-ABSENT FIRES**: no declared move-anchored family achieves 10/10 within ≤ 4× chain bytes on the planted P-SLIVER class under EITHER byte convention — MA-1 M-EDGE 10/10 at 28891/4193 ≈ 6.89× (k = 18 = 14 move-anchored + 4 corner floor at every cell; every catch move-anchored; per-cell WIT-MIN 143–234 B vs the 112-B co-report budget, OVER at every cell); MA-3 M-PIVOT in-budget (26331/8386 ≈ 3.14×) but BLIND 0/10 (its move-anchored component EMPTY on the class); MA-2 0/10 at 4.16×; MA-4 9/10 at 7.92×; the class junctions' own move bytes **p87 = p87_swap = 28 B** (results-l187.json budget.move_bytes; the co-report budget 4 × 28 = 112 B per cell); the box-anchored comparison column (corners evaded 10/10; W-INT 6/10; ¼-grid 2/10; W-VERT 0/10 at k = 29) reproduced field-level in λ187's F1; the corner floor 3.09× datum is the λ151 corpus convention (W-CORNER mean 3703/10 ≈ 370.30 B per chain vs CH-MIN mean 599/5 ≈ 119.8 B → 3703/1198 ≈ 3.09×). The λ187 surprise-4 seed verified: the ≤ 4× sub-region is corner-floor-dominated (floor alone 3.09×; ≈ 91 B ≈ 4–5 move-anchored witnesses of room; MA-1's non-evadable boundary footprint k_move = 14 at every cell).

## 2. THE BARS, VERBATIM (frozen; register §2 W14-D item 2, l.235–250 — never paraphrased, read both ways)

> "**BAR-LEMMA-LANDS** fires iff BOTH proof obligations land at the declared scope: (i) the WITNESS-COVER obligation — no placement in the declared family class covers two of the 14 footprint points (a covering/independence argument over the planted class's non-evadable boundary, exact-Fraction checked pairwise); (ii) the BYTE-FLOOR obligation — ≥ 28 B for every witness encoding in the DECLARED encoding class (or the lemma explicitly scoped to that class) → the programme's FIRST matching lower bound: the measured 6.89× vs the proved > 4× separation is certified structural, not empirical; λ151's trade-off gap closes as a theorem-shape. **BAR-LEMMA-BLOCKS** fires iff a covering shortcut exists (a declared family with k < 14 witnesses passing 10/10, or a < 28-B witness encoding inside the declared class) → the lemma dies and the SHORTCUT is the registrable datum: a cheaper complete family (a candidate for the ladder's actual missing rung, re-priced)."

## 3. Bar-reading discipline (pre-committed BEFORE any run; no bar-shopping)

- **The lemma's unit of account** (pre-declared): a family "carries" its per-cell witness set W(b, a, M); the ≥ 14 witness claim is read PER CELL (the λ187 datum the register's seed descends from is k_move = 14 at every one of the 10 member×box cells); the byte arithmetic is read per cell against the co-report budget 112 B = 4 × 28 B, with the corpus PRIMARY convention (threshold 4 × 599/5 = 2396/5 B per chain) co-reported (F2, both conventions re-read).
- **Obligation (i) — WITNESS-COVER**, read as its two components as the bar text states them: (i-a) the INDEPENDENCE half — no placement in the declared family class covers two of the 14 footprint points; discharged by enumerating the 14-point footprint per cell (exact Fractions, frozen into the machine record) and checking pairwise (all C(14,2) pairs per cell, all 10 cells) that the points are pairwise distinct and that no single witness point in the declared encoding coincides with two footprint points; (i-b) the COVER half — the premise that non-evadability forces the family to cover ALL 14 footprint points (else ≥ 14 carried witnesses cannot be concluded from the battery). BOTH components must land for (i); the cover half is where the lemma is most exposed and is examined FIRST, honestly, against the frozen λ187 record's own catching data.
- **Obligation (ii) — BYTE-FLOOR**: ≥ 28 B for every witness encoding in the DECLARED encoding class 𝔈 (§4 P4); the register's own parenthetical "(p87 = p87_swap = 28 B measured)" is the junction's own CH-MIN MOVE bytes (the budget unit), and the obligation is examined exactly as stated: the minimum per-witness byte cost, in 𝔈, over the witnesses the battery-passing families actually place on the class (the 140 footprint witnesses + the catching witnesses + the corner floor), vs 28 B. If the minimum is < 28 B inside 𝔈, the obligation fails and the shortcut is the datum (the BLOCKS bar's second disjunct).
- **BAR-LEMMA-LANDS** requires BOTH (i) and (ii) at the declared scope. **BAR-LEMMA-BLOCKS** fires on EITHER disjunct: a declared family with k < 14 witnesses (per cell) passing 10/10 + the battery, OR a < 28-B witness encoding inside 𝔈. Both outcomes registrable; a graded middle (one obligation lands, the other dies) is reported as the measured per-obligation table, never shopped.
- **The lemma dies honestly or lands honestly** — the CRITIC PIN ("the 28-B floor is YOUR encoding, not nature's"; kills only if the lane freezes an unscoped lemma) binds: the lemma is NEVER stated unscoped; every statement below carries the frozen scope (this architecture, this class, this byte convention, this encoding class, move-anchored families only — the λ187 rider's "no general statement" carried).

## 4. THE L0 PINS (frozen BEFORE any run; the skeleton commits them)

- **P1 — The lemma's quantifier scope (FROZEN FIRST).** ∀ move-anchored placement family F ∈ 𝒟 (P3): if F passes the non-evadability battery (§7) 10/10 on the planted P-SLIVER class at the frozen architecture ([2,2,2,1]; 14 canonical slots; the λ109 lineage), then (the lemma's claim, to be attempted) F carries ≥ 14 distinct witnesses per class cell, each costing ≥ 28 B in 𝔈 (P4), hence ≥ 392 B > the headroom above the corner floor under the frozen per-junction byte convention — concluding no F ∈ 𝒟 is simultaneously complete and ≤ 4×. Scope riders carried verbatim: this architecture; this class (the registered instance p87 (frozen-sub #223 rep vs #1705 vs) + the input-relabel sibling p87_swap, at the frozen 5-box ladder M ∈ {13/4, 15/4, 4, 9/2, 6} = 10 member×box cells); this byte convention (CH-MIN **UNADJUDICATED-FLAGGED carried**; WIT-MIN); this encoding class (P4); move-anchored families only; **NO general statement claimed** (the λ187 rider).
- **P2 — The 14-point footprint (enumerated and frozen from the λ187 record).** The footprint at a cell = MA-1's move-anchored component as registered: the in-box intersections of the deduped union kink(b) ∪ kink(a) with the 4 box-boundary lines (probe_l187.py `ma1_medge`, the λ109 E3 kink-line convention via λ151). The λ187 record pins k_move = 14 at EVERY one of the 10 cells (k = 18 with the corner floor) — the footprint's cardinality is constant across the ladder; the lane enumerates all 10 × 14 = 140 points at exact Fractions, freezes them in the machine record (results-l193.json), and asserts k_move = 14 per cell + the catching witnesses byte-equal vs results-l187.json (F1). The "non-evadable boundary" reading (the register's phrase) is examined against this enumeration: which footprint points are load-bearing (f_b ≠ f_a there) per cell, and which box edges the union lines exit through.
- **P3 — The declared family class 𝒟 (move-anchored placement families, never open-ended).** The λ187 §4 lineage: public rules W: (params(b), params(a), M) → finite point sets (B5: pure functions of the stored nets + the declared box; no divergence-region knowledge), whose move-anchored component is a sub-selection of the cell's 14-point footprint (P2) — i.e., the MA-1 construction and its public sub-selection rules (edge-restricted, line-restricted, canonical-order) — together with the four λ187 families themselves (MA-1 M-EDGE, MA-2 M-CROSS, MA-3 M-PIVOT, MA-4 M-MID) and W-VERT (the λ151 net-relative decision procedure) as reference members. All members carry the shared corner floor (the λ187 §4 convention). This is the natural closure the register's "declared family class" points at; it is declared BEFORE any measurement and never extended after (F3's no-post-hoc-additions discipline).
- **P4 — The declared encoding class 𝔈 (the p87/p87_swap family + declared extensions, never open-ended).** 𝔈 = {WIT-MIN (λ151 §4, frozen: per witness str(Fraction(x)) + ',' + str(Fraction(y)) + ',' + str(Fraction(v)), 2 comma bytes per witness, witnesses ';'-joined, (k−1) separators) — the encoding under which the λ187 per-cell wit_min fields were measured; WIT-COORD (the value-free relational sensitivity column, λ151 §4); the CH-MIN-lineage address-tagged witness form (1 address byte + str(x) + str(y) + str(v) + separator bytes, mirroring CH-MIN's per-changed-slot structure)}. Declared at L0; no encoding is admitted after the skeleton commits.
- **P5 — The register-parenthetical reconciliation duty (declared, honest).** The object's parenthetical "(budget 112 B; 4× = 448 B; corner floor 3.09× ≈ 357 B; headroom ≈ 91 B)" is re-derived at source against the frozen records: 112 B = 4 × 28 B reconciles exactly (the λ187 co-report budget); "3.09×" reconciles to the λ151 corpus datum (W-CORNER mean 3703/10 B per chain vs CH-MIN mean 599/5 B → 3703/1198 ≈ 3.0893×). The figures 448 B, 357 B, 91 B are NOT directly derivable from any frozen record identified at this skeleton (448 = 4 × 112; 357 = 3.09 × 115.5…; 448 − 357 = 91 is internally consistent but its unit is unidentified); the lane computes every candidate aggregate exactly (per-cell floor bytes; sums over the ladder; the corpus-mean analogs) at the results layer and either reconciles the parenthetical or records the discrepancy as a DATED NOTE — never silently adopted, never used to move a bar.
- **P6 — The machinery-scope pin.** NO fd27/λ142-executor import (the certified-box machinery is not needed: the ladder and the class are frozen; the M anchors are byte-matched against the λ187 record instead); probe_pair87.py NEVER imported (no λ136-class machinery touched → the λ136 five-step wrapper is NOT triggered; pair-87 params are taken from the frozen JSON records only, byte-matched against BOTH the λ105 census records AND the λ136 F2 record — the λ187 anchor pattern); no corpus re-run (P8). Copied machinery blocks (all pure exact-Fraction Python, each with its source pin): the λ142 generator block (lcg/make_net/net_n) + flatten_params/chain_bytes_min/junction_move_bytes (CH-MIN; **UNADJUDICATED-FLAGGED carried**) from probe_l187.py l.120–175 (itself λ142 l.392–535 verbatim); line_point/sigma/f_eval/kink_lines/box_lines/arrangement_vertices (λ109 atlas_census l.98–220 via λ151/λ187); w_corner/w_int/wit_min-class byte functions/mismatches/input_relabel + ma1_medge (λ187 §4). probe_l187.py itself never imported (closed lane, read-only join).
- **P7 — The B3 endpoint-slot scoping (declared).** B3 binds on the λ151 record's pinned endpoint construction (family-independent — the λ187 §5 declared scoping): its registered verdict (k = 10; stale mismatches 2/10 at (±13/2, −5/2)) transfers to every family identically and is byte-matched from results-l187.json. The family-OWN endpoint variants are placement DATA, never a bar leg (the λ187 §5 declaration): the λ187 four-family variants are byte-matched from the record; the shortcut family's own variant is co-reported as a NAMED-OPEN datum (it needs the fs-891 pre-repair machinery — deliberately not touched this lane, inside the ceiling discipline), never silently omitted.
- **P8 — The B4 inheritance argument + the corpus-pricing descope (declared).** No corpus re-runs (the ceiling's own wording: reasoning + exact-Fraction pairwise checks over the 14-point footprint). B4 (0 mismatches on all 826 stored λ109 steps at their admission boxes) holds for EVERY family in 𝒟 by the λ151/λ187-adjudicated records: W-VERT is the net-relative DECISION PROCEDURE (f_b = f_a on the whole closed admission box ⟺ equal at all W-VERT points), and its B4 pass over all 826 steps (λ187: f1.l1_aggregates_match true, corpus_mism 0, f1_failures empty — byte-matched) certifies every stored step f-equal on its whole box; on an f-equal-on-box junction NO placement can mismatch. The equality-box anchors (M ∈ {2, 3}) ARE recomputed for the shortcut family (cheap, exact). Corpus-side PRIMARY pricing of any NEW family is a NAMED RIDER (never claimed this lane); the per-cell co-report prices (exact, all 10 cells) are the declared-scope prices.
- **P9 — The shortcut-probe set (declared BEFORE any run, from the frozen λ187 record — the BLOCKS hunt is legitimate and pre-registered, never post-hoc).** SP-1 (the cover-side probe): the edge-restricted sub-family **SE-BL** ∈ 𝒟 — the union kink lines' intersections with the BOTTOM and LEFT box edges only, + the corner floor. Pre-registered rationale (from the λ187 record's own catching-witness table, read at the skeleton): every p87 catch is a bottom-edge point ((17/16, −13/4), (19/16, −15/4), (5/4, −4), (11/8, −9/2), (7/4, −6)) and every p87_swap catch is a left-edge point (the relabels) — the class's two divergence geometries exit the box through exactly those two edges; if SE-BL passes 10/10 with k_move < 14 per cell, battery-clean, the covering shortcut EXISTS. SP-2 (the byte-side probe): the minimum per-witness cost in 𝔈 over the class's own witnesses (the 140 footprint witnesses, the catching witnesses, the corner floor) vs 28 B — pre-registered arithmetic from the frozen record: the catching witness (17/16, −13/4) with stored value 0 costs len("17/16") + len("-13/4") + len("0") + 2 = 13 B < 28 B under WIT-MIN, so the probe is expected to fire; it is measured, not assumed.

## 5. THE FALSIFIERS (frozen)

- **F1 — field-level byte-exact vs results-l187.json** (divergence KILL): the planted-class fields this lane consumes are reproduced exactly: the 10-cell catching witnesses (coordinates, f-values, "move" tags), k = 18 / k_move = 14 / wit_min per cell (MA-1), move_bytes p87 = p87_swap = 28, the budget fields, the box-anchored comparison column if touched; pair-87 params byte-matched vs census[223]/census[1705] AND the λ136 F2 record; pair-16 anchors (endpoints via the stored chain; the sole 7→8 discontinuity) re-derived; the λ187 B2/B3/B4 fields byte-matched where consumed (P7/P8). Divergence = KILL, investigated never passed.
- **F2 — both budget conventions re-read**: the co-report (4 × 28 = 112 B per cell) and the PRIMARY corpus convention (4 × 599/5 = 2396/5 B per chain, CH-MIN **UNADJUDICATED-FLAGGED carried**) both computed exactly (Fractions); every verdict stated under both; disagreement = convention-data, reported honestly, never adjudicated by preference.
- **F3 — the battery clauses pinned at the λ151 record, never re-tuned** (§7); no post-hoc family additions to 𝒟 (P3) and no post-hoc encodings to 𝔈 (P4).

## 6. THE BYTE ARITHMETIC (frozen conventions, declared BEFORE any run)

- CH-MIN (λ142 l.228–235, via λ151 §4 / probe_l187 l.128–175): 14 canonical slots; per step the before/after diff; each changed entry = 1 address byte + len(str(Fraction(new_value))) + 1 separator; steps ';'-joined. A junction's own move bytes = the single-step serialization. **The λ142 table (sum 8,386 B / mean 599/5 B) is UNADJUDICATED-FLAGGED substrate; every budget constant below descends from it and carries the flag.**
- WIT-MIN (λ151 §4): per witness str(Fraction(x)) + ',' + str(Fraction(y)) + ',' + str(Fraction(v)) (2 commas), witnesses ';'-joined: WIT-MIN(W) = Σ [len(x)+len(y)+len(v)] + 2k + (k−1). WIT-COORD = Σ [len(x)+len(y)] + k + (k−1).
- Budgets: CO-REPORT per cell 4 × move_bytes = 4 × 28 = **112 B**; PRIMARY per chain 4 × 599/5 = **2396/5 B ≈ 479.2 B** (threshold against corpus-mean family bytes; corpus-side prices of new families are the P8 rider, never claimed).
- The lemma's arithmetic as registered, to be re-derived exactly: ≥ 14 witnesses × ≥ 28 B = ≥ 392 B vs the headroom above the corner floor; the headroom is computed exactly per cell (112 B − floor-bytes(cell)) and the register's 448/357/91 figures reconciled per P5.

## 7. THE NON-EVADABILITY BATTERY (pinned at the λ151 record; λ187 §5 semantics, never re-tuned)

- **B1 (the rung clause)**: the P-SLIVER class (p87 + p87_swap) caught on all 10 member×box cells of the frozen ladder — a family CATCHES a cell iff ≥ 1 of its witnesses w has f_b(w) ≠ f_a(w) exactly.
- **B2 (pair-16)**: the registered pair-16 junction (λ109 pair i=16, junction 7→8) caught at its registered catch box M = 15/4 (≥ 1 exact mismatch); recomputed for any family this lane evaluates (SE-BL's own catch computed, never inherited).
- **B3 (fs-891, the endpoint slot)**: pinned at the λ151 record's own endpoint construction — family-independent (P7); the registered verdict byte-matched from results-l187.json; family-own variants co-reported as placement data (P7).
- **B4 (F1 — no false positives)**: (a) 0 mismatches on the pair-87 equality boxes M ∈ {2, 3} (recomputed for any evaluated family); (b) 0 mismatches on all 826 stored λ109 steps at their admission boxes — via the P8 inheritance argument (W-VERT the decision procedure; its adjudicated B4 pass certifies the steps clean; no corpus re-run).
- **B5 (F2 — public placement)**: structural — every family ∈ 𝒟 is a pure function of (stored nets, declared box); asserted by construction + the quoted placement rules.
- **B6 (F3 — exactness)**: exact Fractions in every verdict path; byte comparisons exact-Fraction/integer inequalities; floats display-only over integer byte sums.

## 8. SUBSTRATES + PROVENANCE (locate-first-hand duty, discharged at this skeleton)

- The λ187 record + machine record: audits/lambda187-trajectory-witness/{report.md, results-l187.json, probe_l187.py} — read first-hand this lane; every copied block carries its source pin (P6). The λ151 machinery conventions: audits/lambda151-chain-witness/report.md §3–§5 (families, WIT-MIN, the class spec) — read first-hand. The λ142 CH-MIN lines: report.md l.228–235 via the λ187 probe copy — read first-hand.
- pair-87 census anchor: audits/lambda105-census-base-rate/census-records.jsonl (nets 223/1705); the λ136 frozen record: audits/lambda136-pair87-anatomy/results-l136.json (F2.census_params_rep/vs — JSON READS ONLY; probe_pair87.py never imported, so the five-step wrapper is not triggered).
- pair-16: audits/lambda109-gauge-orbit-atlas/results.json (pair i=16 chain; junction 7→8; endpoints via the λ142 generator anchors).
- The fs-891 endpoint: the λ187 record's registered fields (P7); the pre-repair machinery at 3721a37 NOT touched this lane (P7 descope, declared).

## 9. Scan record (executed BEFORE this skeleton's commit — control probe FIRST; scan-grade only, never load-bearing; no scan treated as exhaustive)

- **Control probe: LIVE** (websearch returned results first). Query "hyperplane arrangement point location preprocessing trade-off" → arXiv 1712.02913 (decomposing arrangements; the standing control hit, the λ183/λ185/λ187 precedent) re-observed; the Chazelle–Friedman point-location line; the Ezra–Sharir linear-decision-tree point-location bound — all classical point-location, object-disjoint.
- **The certified-lower-bound genre credits, engaged FIRST-HAND (register §0 + §2 W14-D item 6)**: **2606.04458** (Xie, "A Certified Lower Bound for Lebesgue's Universal Cover Problem") — read first-hand: a finite-cover argument over an admissible domain, non-witness domains certified by supporting local records, witness domains by inner-witness polygons — the methodological nearest (covering + witness-domain certificates); object-disjoint (planar universal covers; never witness PLACEMENT for network equality). **2606.09600** (Florath, "Formal Foundations and Proof-Carrying Certificates for q-ary Covering Codes in Lean 4") — read first-hand: certificate predicates for covering-number upper/lower bounds, the sphere-covering lower bound; object-disjoint (Hamming-space covering codes). **The Pătraşcu line** — engaged first-hand (the STOC'06 predecessor time-space trade-off; "Unifying the Landscape of Cell-Probe Lower Bounds", lopsided set disjointness): the space-vs-query-time lower-bound genre; object-disjoint (cell-probe data structures; never geometric witness placement at a byte budget). **The CAV 2022 shared-certificates credit** (Fischer, Sprecher, Dimitrov, Singh, Vechev, "Shared Certificates for Neural Network Verification") — read first-hand: proof-effort reuse via shared abstractions across inputs; object-disjoint (per-input robustness proofs; never placement families or lower bounds). **2003.04884** (Carlini–Jagielski–Mironov, "Cryptanalytic Extraction of Neural Network Models") — read first-hand: queries at ReLU critical points reveal parameters (the extraction-witness credit); object-disjoint (extraction of ONE net's parameters; never a placement family for cross-state f-equality).
- **The targeted query** ("certified lower bound witness placement byte budget move-anchored piecewise linear network equality certificate 2026") → the certificate-checking/soundness line (2512.24379 incremental certificate learning; 2512.24339 proof-carrying PWL verification; the ITP 2025 Imandra checker; 2301.08842 PLL certification limits; 2510.17622 JIT PL semantics) — all object-disjoint (verification pipelines and soundness limits, never byte-priced placement-family lower bounds). **NOTHING on byte-priced move-anchored witness placement lower bounds — the register's nothing-found RE-VERIFIED fresh this date.**
- **Claim-phrased variant** ("witness point placement lower bound byte cost equality testing piecewise linear functions adversarial evasion certificate") → Hanneke–Yang "Testing Piecewise Functions" (arXiv 1706.07669 — query-complexity lower bounds for property testing of piecewise functions on the line; the nearest vocabulary neighbour: query lower bounds + piecewise functions; declared delta: distributional property testing on ℝ, never box-certified placement for stored-chain f-equality at a byte budget) and a proof-carrying optimality preprint for finite identification under adversarial answer errors (byte-budget probe laws with isolation witnesses; object-disjoint: finite hypothesis catalogs, never PWA geometry) — recorded, deltas declared.
- **Verdict (scan-grade)**: SCOPED-NOVEL at the declared scope (the attempted object: a per-architecture, per-class, per-encoding-class witness-count × per-witness-byte lower bound for move-anchored placement families on a planted PWA class — no neighbour measures or bounds anything at this shape); trap MED-HIGH per the register (the CRITIC PIN is the live one; the defense is the scoping + BLOCKS, both bound into this skeleton). §29 claim-phrased novelty re-audit owed at the results layer against whatever lands.

## 10. Execution mandate (decomposed; small committed increments)

1. [x] this skeleton (write-first; bars VERBATIM both ways; L0 pins P1–P9 frozen; controls + scan recorded) — commit + push. [bec5c59]
2. [x] probe_l193.py (the copied pure-Fraction machinery with provenance; the footprint enumeration + F1 byte-exact asserts; the obligation analyses; SP-1/SP-2; the bar booleans; the cost ledger) — commit + push. [3ddc553]
3. [x] the registered run → results-l193.json + run log — commit + push. [3ddc553]
4. [x] the machine wrapper verdict (the l178/l187 idiom: snapshot → fresh nice-19 re-run to the ISOLATED wrapper-rerun/ outdir → byte-compare normalized on timing-class fields ONLY → the registered record re-hashed byte-unchanged) — WRAPPED-OK — commit + push. [6c57155]
5. [x] the dated results layer in this report (below) — commit + push.
6. [x] STATE.md tail registration (own labels λ193/unit 209) — commit + push. [7e148e1]
7. [x] the ONE dated CRITIC-PROTOCOL amendment per the race guard (§ header) — the else-branch: λ193/209 consumed IN PLACE, the marker NOT moved (stood at λ192/208, W14-C in flight, its files never opened); NOTE AT THIS MARKER for the W14-C close (advance past this consumed label to NEXT FREE λ194/210) — commit + push. [9651146]
8. [x] report to the orchestrator. [this conversation turn]

PARTIAL markers with explicit progress ACCEPTABLE; silence NOT. **Cost ceiling ≤ 5 CPU-min (nice 19)**; projection: the λ187 registered run was 8.09 CPU-s for a strict superset of the geometry this lane needs; this lane adds only the footprint enumeration + pairwise checks + one sub-family placement (all pure-Fraction over ≤ a few hundred points) — expected ≪ 1 CPU-min registered + the wrapper re-run; honestly accounted in the cost ledger. On push rejection or .git/index.lock: wait and retry, never force. If the execution threatens to collapse into artifact-verification without the lemma attempt itself, STOP and report.

*Status: skeleton frozen; ALL PROVISIONAL §28; the orchestrator adjudicates from results-l193.json, the cost ledger, the wrapper record, and the dated results layer.*

---

# THE DATED RESULTS LAYER — 2026-11-22, 06:07 CET (STAMPED FROM THE CLOCK; ALL PROVISIONAL §28)

**Verdict up front: BAR-LEMMA-BLOCKS FIRES ON BOTH DISJUNCTS; BAR-LEMMA-LANDS DOES NOT FIRE.** The scoped lower-bound lemma the λ187 firing opened is DEAD at its declared scope — and the death is itself the registrable datum the BLOCKS bar names: a cheaper complete family exists (SP-1) AND a sub-28-B witness encoding exists inside 𝔈 (SP-2). Registered record: `results-l193.json` (probe `probe_l193.py`, run log `run-output-l193.txt`, cost `l193-cost.json`, wrapper `l193-wrapper.json`). Both errata are recorded in §R6 below, never silent.

## R1. The bar, read both ways (per-obligation table)

| Obligation / probe | Verdict | The exact evidence (all exact Fractions/integer bytes) |
|---|---|---|
| (i-a) WITNESS-COVER independence half | **LANDS** | All 140 footprint points enumerated and frozen; all C(14,2)=91 pairwise distinctness checks PASS at every one of the 10 cells; the 4 corners disjoint from the footprint at every cell (k=18 datum reproduced byte-exactly). No 𝒟-witness coincides with two footprint points. |
| (i-b) WITNESS-COVER cover half ("non-evadability forces covering all 14") | **FAILS** | SP-1 fires: the pre-declared SE-BL sub-family (bottom+left edges + corner floor, skeleton P9) passes **10/10 with k_move = 7 < 14 at every cell** — catching exactly the registered 1-per-cell load-bearing witness — with a clean battery (B2 pair-16: 2 catches via the shared corner floor; B4a equality boxes M∈{2,3}: 0 mismatches; B3 pinned slot transfers family-independently; B4b inherited per P8; B5 public divergence-blind edge geometry; B6 exact). The battery forces covering **the load-bearing exits only**, not all 14 footprint points. |
| (ii) BYTE-FLOOR (≥ 28 B per witness in 𝔈) | **FAILS** | SP-2 fires: the minimum per-witness WIT-MIN over the 140 footprint witnesses is **5 B** (argmin the point (1, 4), f-value "0", on the top edge at M=4 — a non-load-bearing witness MA-1 itself places); the 10 registered catching witnesses cost **8–13 B** (e.g. (17/16, −13/4, v=0) → 13 B; (5/4, −4, v=0) → 8 B). WIT-COORD min 4 B; address-tagged min 5 B. Nothing in 𝔈 prices a witness at ≥ 28 B except by padding. |
| **BAR-LEMMA-LANDS** | **does NOT fire** | Requires BOTH (i) and (ii); (i-b) and (ii) both failed. |
| **BAR-LEMMA-BLOCKS** | **FIRES** | Cover shortcut (SP-1) AND byte shortcut (SP-2). The SHORTCUT is the registrable datum (§R4). |

**The λ142 CH-MIN UNADJUDICATED-FLAGGED status is RESTATED here (the budget constant's descent)**: the CO-REPORT budget 112 B = 4 × 28 B and the PRIMARY threshold 2396/5 B/chain = 4 × 599/5 B both descend from the λ142 CH-MIN table (sum 8,386 B / mean 599/5 B, byte-matched vs the λ187 record, never re-derived — no corpus pass); the flag is carried unchanged by every budget number in this layer.

## R2. The 14-point footprint, as enumerated and frozen (P2)

- **Structure**: the union kink(b) ∪ kink(a) carries **9 distinct lines** at every cell; **7 of the 9 cross every ladder box** (2 lines miss all five boxes entirely and contribute 0 exits — the naive "7 lines × 2 exits" reading of the λ187 k_move=14 datum is thus HALF right: it is 7 crossing lines × 2 exits, over a 9-line union). The exit maps are constant across the ladder: **p87: 7 bottom + 7 top; p87_swap: 7 left + 7 right** (mirrored by the input relabel). k_move = 14 at all 10 cells (byte-matched vs results-l187.json).
- **Load-bearing structure**: exactly **1 load-bearing point per cell** (f_b ≠ f_a) — on the **bottom** edge for p87, the **left** edge for p87_swap, at every box — matching the class's two divergence geometries (R exits the box only through the bottom edge; R′ only through the left). The other 13 footprint points per cell are f-equal witnesses MA-1 carries but the class does not force.
- **The honest reading of "the non-evadable boundary"**: the 14-point footprint is the non-evadability footprint of the **SLIVER CLOSURE** (the union-line arrangement ∩ box), not of the planted 2-member class. Per class cell the forced cover is: the 1 load-bearing exit + the shared corner floor. This is the structural reason the ≥ 14 lower bound could never land at this scope, and it is visible in λ187's own frozen record (mism_move = 1 per cell) — the lemma's cover premise was refutable from the firing data alone, before any new measurement.

## R3. The encoding class, as declared and measured (P4)

𝔈 = { WIT-MIN (λ151 §4, the wit_min fields' own convention); WIT-COORD; the CH-MIN-lineage address-tagged witness form } — declared at the skeleton, never extended. Measured minima over the 140 footprint witnesses: WIT-MIN **5 B** (with separator 6 B), WIT-COORD 4 B, address-tagged 5 B; over the 10 catching witnesses: 8–13 B. **The register's parenthetical "(p87 = p87_swap = 28 B measured)" conflates the JUNCTION's own CH-MIN move bytes (the budget unit, 28 B, byte-matched) with a per-witness floor — 28 B is not a witness floor in 𝔈; no witness in the class's placements costs anything near it.** This is recorded as the honest reconciliation of the object's own parenthetical, never as a silent correction.

## R4. The shortcut, re-priced exactly (the registrable datum)

**SE-BL** (public, divergence-blind: the union kink lines' in-box intersections with the bottom and left box edges, + the shared corner floor):

| Cell | k (move) | mism | WIT-MIN bytes | vs 112 B |
|---|---|---|---|---|
| p87 @ 13/4 | 11 (7) | 1 | 148 | OVER |
| p87 @ 15/4 | 11 (7) | 1 | 150 | OVER |
| p87 @ 4 | 11 (7) | 1 | 87 | **WITHIN** |
| p87 @ 9/2 | 11 (7) | 1 | 121 | OVER |
| p87 @ 6 | 11 (7) | 1 | 88 | **WITHIN** |
| p87_swap @ 13/4 | 11 (7) | 1 | 148 | OVER |
| p87_swap @ 15/4 | 11 (7) | 1 | 150 | OVER |
| p87_swap @ 4 | 11 (7) | 1 | 87 | **WITHIN** |
| p87_swap @ 9/2 | 11 (7) | 1 | 121 | OVER |
| p87_swap @ 6 | 11 (7) | 1 | 88 | **WITHIN** |

- **10/10 complete, battery-clean, at 7 move witnesses + 4 corners per cell** — vs MA-1's 10/10 at 14 + 4. The per-cell co-report price drops from MA-1's 143–234 B to SE-BL's 87–150 B; **within the 112-B co-report budget at M ∈ {4, 6} (4 of 10 cells), OVER at 13/4, 15/4, 9/2** — the small-box cells are corner-floor-dominated (floor 56–57 B of 112 B at 13/4, 15/4).
- **Honest scoping of what survived**: λ187's BAR-RUNG-ABSENT headline — no declared family 10/10 within ≤ 4× — still STANDS at the per-cell co-report read even against the shortcut (SE-BL is not uniformly within 112 B), and its PRIMARY-convention verdict is untouched here: **SE-BL's corpus-side price is the P8 NAMED RIDER, never measured this lane** (no corpus re-run; that measurement is a candidate next rung, minutes-class, if the orchestrator fires it).
- The per-edge census (structure data, never a bar leg): bottom-only catches all 5 p87 cells and misses all 5 swap cells; left-only the mirror; top/right catch nothing on the class — both load-bearing edges are required, which is exactly the class's two-geometry structure.

## R5. The register-parenthetical reconciliation (P5) — dated note, never silent

- **112 B reconciles exactly**: the λ187 co-report budget 4 × 28 B (move_bytes byte-matched p87 = p87_swap = 28).
- **"3.09×" reconciles exactly**: the λ151 corpus datum — W-CORNER mean 3703/10 B per chain vs CH-MIN mean 599/5 B per chain = **3703/1198 ≈ 3.0893×** (UNADJUDICATED-FLAGGED descent, carried).
- **448 B**: parses only as the arithmetic identity 4 × 112 = 16 × 28 — a second application of the 4× multiplier on top of the co-report budget. **No frozen-record budget equals 448 B.** The nearest exact candidate: Σ per-cell corner floor over the 10 cells = **428 B** (4.5% off), never claimed as the match.
- **357 B**: **no candidate re-derives it** (Σfloor per member ladder = 214 B; Σ MA-1 wit_min = 945/1,890 B; Σ SE-BL = 1,188 B; per-cell floor 28–57 B; per-cell headroom 55–84 B).
- **91 B**: parses only as 448 − 357 (internal to the unparsed pair). The exact per-cell headroom above the corner floor is 55–84 B.
- **Dated discrepancy note**: the register's 448/357/91 figures do not re-derive from the frozen records; the lane's exact per-cell arithmetic governs every verdict above; the figures are recorded here as unreconciled register prose, never adopted, never used to move a bar. (Moot for the lemma in any case: both obligations died before the headroom arithmetic was reached. For the record, the lemma's comparative claim 14 × 28 = 392 > headroom would have held under the exact numbers — 392 > 84 — but its two premises did not.)

## R6. Errata (recorded never silent; both diagnosed and corrected BEFORE their commits)

1. **Edge-sign defect (first registered attempt, pre-commit)**: the NEW λ193 edge labels inverted the λ109 box-line sign convention (the triple (a,b,c) is a·x + b·y + c = 0, so the box line (0,1,M) is y = −M, the BOTTOM edge). The first attempt mapped (0,1)→"top" etc., which mislabeled the exit map and implemented SE-BL on the **top+right** pair — the exact complement of the class's load-bearing exits (a coherent 0/10 measurement of the wrong edges). The copied machinery (ma1_medge, mismatches, wit_min, f_eval) and EVERY F1 byte-exact assert were unaffected (sign-label-free). Diagnosed from the load-bearing witness (17/16, −13/4) lying on y = −M; corrected; the registered record re-run IN FULL; the defect + first-run numbers preserved in `results-l193.json.erratum_edge_sign_defect` and this note (the λ185 defect-run-charge precedent).
2. **Wrapper cost-stage check defect (first wrapper invocation, pre-commit)**: the wrapper's structural cost check asserted stage == "registered-run" for BOTH ledgers, contradicting the probe's structural-isolation design (the isolated re-run labels its stage "wrapper-rerun"). The results byte-compare and the registered re-hash PASSED throughout; only that internal check was wrong. Fixed; wrapper re-run; verdict rewritten in full (final verdict **WRAPPED-OK**).

## R7. F1 / F2 / F3 outcomes

- **F1 — PASS (field-level byte-exact vs results-l187.json)**: the MA-1 10-cell map reproduced byte-exactly (k=18, k_move=14, mism/mism_move, the catching witnesses with coordinates/f-values/"move" tags, wit_min 143–234, budget_co, within_budget_co); move_bytes {p87: 28, p87_swap: 28} recomputed exactly; the MA-1 pair-16 B2 recomputed byte-exactly (k=8, mism=2, corner-caught); equality boxes {2: T, 3: T, 13/4: F} recomputed via the W-VERT decision procedure; corner f-equality at M=6; the B3 pinned slot byte-matched (k=10, stale 2/10); pair-87 params byte-matched against BOTH the λ105 census (nets 223/1705) and the λ136 F2 record (JSON reads only — probe_pair87.py never imported, the λ136 five-step wrapper NOT triggered); pair-16 endpoints generator-verified; corpus CH-MIN constants byte-matched (sum 8386, mean 599/5), never re-derived. `f1_failures: []`.
- **F2 — both conventions re-read, exact**: CO-REPORT 4 × 28 = 112 B per cell (MA-1 OVER at every cell; SE-BL within at 4/10 cells); PRIMARY 4 × 599/5 = 2396/5 B per chain (MA-1's registered corpus ratio 28891/4193 ≈ 6.89×, OVER; SE-BL's corpus price = the P8 named rider, never claimed). UNADJUDICATED-FLAGGED carried at every appearance.
- **F3 — pinned, never re-tuned**: the battery clauses B1–B6 as pinned at the λ151 record (skeleton §7); 𝒟 and 𝔈 as declared at the skeleton (P3/P4) — SE-BL and the SP-2 measurement were pre-declared at P9 BEFORE any run; no post-hoc additions.

## R8. Scan + genre-credit deltas (skeleton §9 recorded the full scan; this is the results-layer delta)

No new scan was needed at the results layer (the object died at measurement; no novelty claim lands to re-audit). The §29 claim-phrased novelty re-audit resolves as: **nothing to claim** — the attempted lemma is refuted, so the registrable content is the NEGATIVE result and the shortcut datum: (a) at this scope, placement-family lower bounds of the "k × per-witness-bytes" shape are unenforceable because the forced cover is the load-bearing exits only (a sub-selection family pays ≪ the closure's footprint), and the per-witness byte floor is an encoding artifact (5 B in 𝔈), not a structural constant — the CRITIC PIN ("the 28-B floor is YOUR encoding, not nature's") was the correct pin and the lemma died exactly where it pointed; (b) the genre credits (2606.04458, 2606.09600, Pătraşcu, CAV 2022, 2003.04884 — all engaged first-hand at the skeleton) remain object-disjoint; no neighbour measures anything at this shape, so no delta fires.

## R9. Cost honesty (vs the ≤ 5 CPU-min ceiling, nice 19)

Registered run **0.289 CPU-s** + wrapper isolated re-run **0.281 CPU-s** + wrapper driver 0.033 CPU-s ≈ **0.60 CPU-s ≈ 2% of the 300 CPU-s ceiling** (wall ≈ 0.3 s per stage). No corpus re-runs; no fd27/λ142-executor import; no probe_pair87.py import. The mandatory scan + skeleton preceded all implementation (skeleton bec5c59 pushed before probe_l193.py existed).

## R10. Surprises (registered)

1. The 9-line union with 2 box-missing lines (the "7 × 2 = 14" reading needed the 9/7 split recorded above).
2. MA-1's p87 exits are exclusively top+bottom (left/right for the swap) — no line exits through the class's non-load-bearing edges' neighbors, so the exit map is edge-pair-pure at every box.
3. The 5-B minimum witness is a NON-load-bearing top-edge point (1, 4) — the cheapest encodings sit nowhere near the divergence.
4. SE-BL lands WITHIN the co-report budget exactly at the mid/big boxes (M ∈ {4, 6}) and OVER at the small boxes — the small-box cells are corner-floor-dominated, inverting the intuition that smaller boxes are cheaper.
5. The two errata (§R6) — both sign/label-class defects in NEW λ193 code, both caught by the discipline (F1 byte-exact anchors + wrapper), neither touching copied machinery.
6. The register's 448/357/91 parenthetical does not re-derive (§R5) — and the "28 B measured" parenthetical is the junction's move bytes, not a witness floor (§R3).

## R11. What this lane hands the programme (PROVISIONAL §28, for adjudication)

- **BAR-LEMMA-BLOCKS fires on both disjuncts**; the lemma as registered is dead at the declared scope; the CRITIC PIN is vindicated (the byte floor was the encoding's, not nature's).
- **The registrable shortcut**: SE-BL — 10/10, battery-clean, k = 11 (7 move + 4 corners) per cell, per-cell co-report bytes 87–150 (within 112 at M ∈ {4, 6}); corpus-side price unmeasured (the named rider). A live candidate for the ladder's actual missing rung if a corpus-priced re-fire is wanted.
- **The structural finding**: λ187's k_move = 14 is the SLIVER CLOSURE's footprint; the class-forced cover is 1 load-bearing exit per cell + the corner floor; any lower-bound rung must therefore be argued over the CLOSURE's obligation structure (what forces the other 6 bottom/left exits?), not over the class's — a different lemma than the one fired, and the honest next-rung shape if the orchestrator wants one.
- The race-guarded ledger amendment + STATE tail follow this layer (mandate items 6–7).

*ALL PROVISIONAL §28 — the orchestrator adjudicates; every number above is machine-anchored in results-l193.json (sha 46fa295a…) with the WRAPPED-OK wrapper verdict.*

---

## ORCHESTRATOR ADJUDICATION LAYER (clock-read 2026-11-22, ~06:0x CET — λ193 CLOSED)

**ADJUDICATED ACCEPT — BAR-LEMMA-BLOCKS FIRES ON BOTH DISJUNCTS;
BAR-LEMMA-LANDS does not fire. The scoped lower-bound lemma died
exactly where the CRITIC PIN pointed, and the death is the
registrable datum: the hostile reviewer's shortcut EXISTS.**

### First-hand verification (independent of the lane)

- **Obligation (i-a) verified**: the footprint enumerated at exact
  Fractions — per-cell exit maps (e.g. p87@13/4: bottom 7 + top 7,
  k_move 14), all pairwise distinctness checks pass, corners
  disjoint. **Obligation (i-b) REFUTED (SP-1), verified at the
  record**: the pre-declared SE-BL sub-family passes the battery
  10/10 at k_move = 7 < 14 per cell — non-evadability forces covering
  only the 1 load-bearing exit per cell (bottom for p87, left for
  the swap) + the corner floor, never all 14. **Obligation (ii)
  REFUTED (SP-2), verified**: the min per-witness cost in the
  declared encoding class is 5 B (the argmin a NON-load-bearing
  top-edge point); the catching witnesses cost 8–13 B — the register's
  "28 B measured" was the junction's CH-MIN move bytes (the budget
  unit), never a witness floor.
- **The structural finding accepted**: 9 union kink lines, 7 crossing
  every ladder box (the "7×2" reading corrected); **k_move = 14 is
  the SLIVER CLOSURE's footprint, not the planted class's** — visible
  in λ187's own mism_move = 1 datum. Any live lower-bound rung must
  be argued over the closure's obligation structure.
- **The shortcut re-priced and scoped honestly**: SE-BL 10/10
  battery-clean at 87–150 B per cell (vs MA-1's 143–234), within the
  112-B co-report budget at M ∈ {4, 6}, over at 13/4, 15/4, 9/2 —
  **λ187's BAR-RUNG-ABSENT headline still stands at the co-report
  read even against the shortcut**; SE-BL's corpus-side PRIMARY price
  is the declared named rider (a candidate minutes-class re-fire).
- **F1 PASS verified**: MA-1's full 10-cell map byte-exact vs
  results-l187.json; pair-16, the pinned slot, the equality boxes
  transferred; move bytes 28/28; probe_pair87.py never imported.
  **F3 HELD** (the battery pinned; the family/encoding classes never
  extended post-skeleton). **F2**: both conventions exact; the λ142
  CH-MIN UNADJUDICATED-FLAGGED status CARRIED everywhere.
- **The register's 448/357/91 parenthetical discrepancy accepted as
  the lane's dated note**: 448 = 4×112 (and 16×28) reconcile as
  identities; 3.09× = 3703/1198 exact; the 357/91 figures are
  UNPARSED from the frozen records — never load-bearing, never
  adopted. A dated correction note lands on the register with this
  adjudication (the frozen bar text stands per §27).
- **The two errata accepted, honestly recorded**: the box-line sign
  inversion in the NEW edge labels (a coherent 0/10 of the WRONG
  edges — caught pre-commit by the F1/wrapper discipline, corrected,
  full re-run) and the wrapper cost-stage check. Never silent.
- **Wrapper WRAPPED-OK verified**: registered sha 46fa295a…
  byte-unchanged; diffs timing-class only. **Cost honest**: 0.60
  CPU-s ≈ 2% of the ≤ 5 ceiling.

### The adjudicated governing statement

The λ187 lower-bound agenda's first attempt is settled NEGATIVE at
its declared scope — and the negative is rich: the planted class
obliges only the load-bearing exit + corner floor (k_move 7
suffices for non-evadability); witness encodings inside the declared
class go down to 5 B; the 14-witness footprint belongs to the sliver
CLOSURE, not the class. The measured trade-off gap (MA-1's 6.89×
complete vs the 3.09× blind floor) stands, now with an interior
shortcut point (SE-BL) whose corpus-side price is unmeasured. The
live lower-bound question REFRAMES to the closure's obligation
structure — a different lemma than the one fired.

### Disposition

PORTFOLIO dated entry + the register's dated note + STATE window
landed by the orchestrator. Ledger: λ193/209 consumed IN PLACE
(9651146; the marker held at λ192/208 with the NOTE for the
in-flight W14-C lane — verified at the tail). Lane CLOSED.
