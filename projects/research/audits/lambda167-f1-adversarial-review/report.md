# λ167 / unit 183 — ADVERSARIAL REVIEW of FINDING F-1 (the λ158 equal-term cell-gluing promotion, via λ164)

**Lane:** λ167 (unit 183) — NON-COMPUTE adversarial critic.
**Date:** 2026-11-22. **Status at close:** COMPLETE — verdict below. ALL PROVISIONAL §28 — the orchestrator adjudicates this critique.
**Artifacts attacked, read FIRST-HAND:** `hypotheses/PORTFOLIO.md` l.757 (the F-1 canonical entry, extracted in full); `audits/lambda164-glue-promotion/report.md` IN FULL (698 lines); `audits/lambda158-piece-glue/report.md` IN FULL (958 lines, incl. the adjudication layer, addendum, f226537 correction); `audits/lambda158-piece-glue/results-l158.json` (re-derived numerically, Python for arithmetic/JSON only); λ115 `results-pointloc.json`, λ135 `results-l135.json`, `experiments/exp-028-hinge-expansions/run_fc1.py` l.86–110, `STATE.md` adjudication windows, `GOAL.md` §29; the external works listed in §6 (incl. **arXiv:2610.36864 at full-text depth**, the only E-graded item the dossier read at abstract depth that carries canonical-text load).

**Discipline held:** no corpus runs, no probe executions, `probe_pair87.py` never imported (no audit module imported at all); Python used ONLY for arithmetic and JSON reading; no promoted record, PORTFOLIO, dossier, or machine record modified by this lane. WRITE-FIRST held: the skeleton (frozen verdict framework + attack surfaces + plan) committed + pushed at **839c782 BEFORE the reading pass**.

---

# FROZEN SKELETON (commit 839c782, pushed BEFORE the reading pass — retained verbatim per the λ164 in-file pattern)

## VERDICT FRAMEWORK (frozen BEFORE the reading pass — this section is not amended after reading)

- **FATAL** (promotion re-opens): a subsuming anticipation found with first-hand evidence, OR a soundness gap in the measured claim itself — a number in the F-1 text that does not trace to a record field, a promotion-bar clause not actually met.
- **MUST-FIX** (dated correction layer required; promotion stands amended): a credit gap (missing or mis-strengthened credit line), a scope phrase implying more than measured, an engagement thinner than declared in §7R.
- **NOTE-ONLY** (recorded, no action): display conventions, phrasing preferences, non-load-bearing observations.

**Final tally must state one of:** PROMOTION-STANDS / PROMOTION-STANDS-AMENDED (with the must-fix list) / PROMOTION-REOPENS (with the fatal list, with evidence).

## ATTACK SURFACES (each attacked independently; classified per the frozen framework)

1. **Canonical text vs machine record.** Re-derive every number in the F-1 entry first-hand from `results-l158.json`: the means as exact Fractions; ν̄; R1/R2; the 15 ν=1 nets; the 10/15 vs 5/15 split; mechanism counts; composite range. Name location for any transcription slip, any number not tracing to a record field, any display rounding presented as exact.
2. **Scope-creep.** Does any sentence of F-1 claim beyond the frozen 28 / THESE conventions / measured quantities? Target the pinned prohibitions: no asymptotic claim, no architecture-generalization claim, no claim about trained networks, no claim outside the frozen 28. Attack phrasings for implied generality ("at this architecture", "cohort-wide", "the derived structure BEATS…").
3. **Boundary argument (§5R).** P1 region lattice vs P2 function atlas. Is the P2-as-compiled-point-location-structure operationalization genuinely absent from engaged literature? Probes: (a) explicit-MPC delta declaration — is "no per-query exact-op-cost census with a kill-bar anywhere in that line" supportable from the dossier's reading or absence-of-evidence overreach? (b) LUT-inference line (2302.03213 / 2404.05872 / 2408.06003) — delta declared approximate; is any of them exact anywhere? (c) 2610.36864 read at full-text depth (arxiv HTML): does Proposition 3.5 (Frobenius-tolerance merging of nearly identical operators) or anything else come closer to subsumption than the dossier claims?
4. **Credit completeness.** Missing credit lines the evidence implies (λ157/λ163 assembly anatomy? λ115 lineage? Bayat–Johansen–Jalali / Sarnak–Tarjan strength?). Attack for both over-crediting (novelty dilution) and under-crediting (honesty gaps).
5. **Promotion bar execution.** §4 bar: "RECOMMEND-PROMOTE iff every engaged work's delta survives full-text contact AND the boundary argument is sound." Was any engagement thinner than full-text? Do scan-grade (E-graded) items carry load they shouldn't? Was the boundary argument verified against ALL evidence or only the three pivotal quotes?
6. **Fresh scan (control probe FIRST; websearch unreliable; NO scan exhaustive).** Targeted queries for the exact adjacency: exact piecewise-linear atlas compilation; equal-affine piece merging with measured query cost; function-region coarsening for inference cost; exact hybrid-systems reachability with merged affine dynamics (partitions — closer cousin than explicit MPC?); piece merging in SMT/MILP preprocessing. Anything post-2026-11-22 or missed by the dossier's scan.

## PLAN

1. ✅ Skeleton written, committed, pushed (WRITE-FIRST) — before any artifact reading.
2. Reading pass: PORTFOLIO F-1 → λ164 dossier in full → λ158 record (JSON + report) → lineage (λ115, λ135, λ148, λ157, λ163, STATE.md windows).
3. Surface 1 recomputation by hand with exact Fractions (Python for arithmetic/JSON only).
4. Surfaces 2–5 textual adjudication, each independently classified.
5. Surface 6 fresh targeted scan after the control probe.
6. Full-text reads where load-bearing (2610.36864 at minimum).
7. Verdict per the frozen framework; tally + recommendation.
8. STATE.md tail (λ167/unit 183) + ledger amendment per the pre-declared branch rule.
9. Commit + push after every substantive step.

---

# DATED RESULTS LAYER (2026-11-22 — the reading pass + scan COMPLETE; the skeleton above stands FROZEN at 839c782; every layer below is DATED, nothing above is retro-edited)

## §1. SURFACE 1 — the canonical text vs the machine record (re-derived first-hand)

Every load-bearing number in the F-1 entry was re-derived from `results-l158.json` with exact Fractions:

| F-1 claim | Re-derivation from the record | Verdict |
|---|---|---|
| glued mean-of-means 14.8020 | 28236356442673633081/1907609653071832080 = 14.801957… → 14.8020 | **TRACES** (byte-identical to the aggregate field; per-net means sum to it exactly) |
| frozen S 15.1238 | 28850294821366795471/1907609653071832080 = 15.123794… → 15.1238 | **TRACES** |
| S′ 18.2697 | 17425765453960922731/953804826535916040 = 18.269739… → 18.2697 | **TRACES** |
| ν̄ = 945024923606887483/857319440936435713 ≈ 1.1023 | recomputed as (m_S′−m_glued)/(m_S′−m_S) from the 28 per-net exact means: **identical Fraction**, 1.1023020… → 1.1023 | **TRACES** (exact) |
| R1 25/28 | recomputed per-net exact comparisons: 25 (15 ν=1 + 10 ν>1 beats) | **TRACES** |
| R2 28/28 | recomputed ν ≥ 1/2 per net: 28 | **TRACES** |
| the 3 misses | rand02 57/653 ≈ 0.0873; rand09 211/326 ≈ 0.6472; **rand18 1161/1304 = 0.89034…** | see **MF-1** below |
| all ν ≥ 0.75 | 3275/3332 = 0.9829; 3409/4253 = 0.8016; 3520/4681 = 0.75198 (barely) | **TRACES** (exact, holds) |
| 15 nets ν = 1 EXACT | recomputed: 15; list matches the λ158 report exactly | **TRACES** |
| 10/15 cell-count coincident; 5 STRICTLY COARSER | re-joined against λ135's `lambda115_cells` column: 10 coincident; coarser = rand15 5v6, rand25 5v6, rand12 7v8, rand23 7v8, rand26 8v9 — byte-consistent with the f226537 correction | **TRACES** (the correction layer is exact) |
| the 6–22 subdivision | n_cells135 min 6 max 22; glued 4–10 | **TRACES** |
| 235 convex merges (93 zero-hinge, 142 flat-cancel) | recounted from `merge_records` boolean flags: 93 + 142 = 235 | **TRACES** |
| 100 blocked | recounted: 100 (attempts 345 = 335 + the adjudication's named 10 no-op re-attempts — verified) | **TRACES** |
| 291 equal-term adjacent pairs | sum of per-net `n_equalterm_pairs` = 291 | **TRACES** |
| composite 0.5235–0.8559× derive_skip | min rand07 63699/121673 = 0.523526…; max rand14 6249/7301 = 0.855910…; all 28 < 1 | **TRACES** (see N-1 on the λ158 report's net attribution) |
| the registered 1.21× gap (λ135) | per-net S′/S recomputed from the l158 record: span 1.00632–1.47693, mean 1.20846 → "1.21×" | **TRACES** |
| scope pins (28 primaries, rand13/rand28 excluded; seed 1000·k+7; LCG 1664525/1013904223 mod 2³²; [2,2,2,1] identity-first + b1, dense W2 + b2, single nonzero output row, zero output bias; zero-rejection on W2/outw) | verified at `run_fc1.py` l.86–110 (`random_net`) line-by-line | **TRACES** |
| kink-escape 0/28 | traces to H027 (l.50) / the λ112 record | **TRACES** |
| PI/G1 clean 28/28 | mism_135/mism_D/mism_glued/dual_bad/green/cov_bad/refine_bad all zero on every net; red_fired == n_query everywhere; plain/CF + composite divergences all empty | **TRACES** |
| Q(net) ~1,301–1,314 queries | the frozen 28's `n_query` spans **1301–1306** (identical in results-l158.json and results-pointloc.json); **1,314 belongs to non-cohort `sec_w*` nets** in the λ115 record (sec_w5_i0); λ135's own report pinned the cohort range correctly ("~1,301–1,306", l.454) | see **MF-2** |
| census table (λ158 report §Results) | all 5 spot-checked rows + all column sums match the JSON exactly | **TRACES** |

**Surface-1 verdict:** NO FATAL transcription defect; every measured number traces to a record field. Two canonical-text defects found (MF-1, MF-2), both of the display-rounding/scope-descriptor class, neither load-bearing for any bar.

---

## §2. SURFACE 2 — scope-creep in the F-1 phrasings

Checked every sentence of the canonical text against the pinned prohibitions (no asymptotic claim, no architecture-generalization, no trained-network claim, no claim outside the frozen 28):

- The canonical statement's operative sentence is precise: "CLOSED AND OVERTURNED **at the cohort mean**", with the 3 misses named, the f226537 correction binding, and "at this architecture" as a scoping rider. ✓
- "the derived location structure's **uniform** per-query debt" — accurate: S′/S is strictly > 1 on 28/28 (span 1.0063–1.4769, recomputed). ✓
- **DEFECT (MF-3):** the NOVEL-CONTRIBUTION sentence says "the gap closes and overturns **cohort-wide** at this architecture". Per-net, the gap is *halved-or-more* on 28/28 (R2) and *overturned* on 10/28 (ν>1) — it is NOT overturned on rand02/rand09/rand18. "Overturns cohort-wide" implies per-net overturning and overstates the measured result by exactly the 3-net residue the same entry names. The precise form is already present in the same entry ("at the cohort mean"); the novelty sentence's "cohort-wide" is the loose restatement. **MUST-FIX** (scope phrase implying more than measured).
- No asymptotic/generalization/trained-network phrasing found anywhere in the entry. The "STATUS: FINDING (… restatements outside this scope are NOT covered)" close-out is correct discipline. ✓
- "the programme's first full-§29-validated FINDING promotion" — accurate **with the qualifier** (H007/exp-043 was promoted to FINDING grade earlier the same day WITHOUT a §29 full-text novelty dossier; F-1 is the first through one). See N-7: the qualifier must never be dropped in restatement.

---

## §3. SURFACE 3 — the §5R boundary argument

**The P1/P2 anchor holds.** The distinction is the literature's own (1711.02114 Definition 1 + footnote 1); the orchestrator verified the footnote verbatim at source, and my own full-text read of the surrounding literature (2610.36864's §3.1 defines regions by activation patterns exactly as the dossier says; Zanotti 2503.13001 uses the function-side merge as a WLOG normalization) is consistent with it. The merge predicate, measure, and kill-bar are exact; the f226537 correction blocks the elevation trap. **SOUND.**

**(a) The explicit-MPC delta declaration — the negative claim is overbroad as written (MF-4).** The F-1 credit (3) states: "measurement (no op-cost census with a kill-bar **anywhere in that line**)". The antecedent "line" is "explicit MPC — the CLASSICAL HOME of the idea" — the whole classical home, which the SAME entry's credit (5) declares to include "the point-location trade-off line: Bayat–Johansen–Jalali 2011". BJJ 2011's own title is "Using **hash tables to manage the time-storage complexity in point location** problem: Application to Explicit MPC" (Automatica 47(3):571–577, 2011) — the MPC point-location subline DOES measure and manage per-query cost; that is its entire reason for existing. So "no op-cost census anywhere in that line" is false on the broad reading and in **internal tension with credit (5) of the same text**. What no MPC work does — confirmed by my fresh scan — is measure the **merge-induced per-query op delta** with anything like a kill-bar falsifier discipline; the merging subline's purposes are memory footprint / minimal polyhedra count. The claim is true only when "that line" is narrowed to the equal-gain **merging** subline and the census is qualified as "of the merge-induced delta". **MUST-FIX:** dated correction layer narrowing the sentence; the surviving novelty (merge × measured per-query delta × kill-bar) is untouched.

**(b) The LUT line — delta holds.** 2302.03213 (LUT-NN) verified at the abs page this lane: outputs are "the **approximated** outputs without computations" (centroid lookup) — approximate, hardware-side. 2404.05872 (TabConv) and 2408.06003 (LUT Tensor Core) are the same quantized-lookup family. **None is exact anywhere; none subsumes.** ✓

**(c) 2610.36864 at FULL-TEXT depth (my own read, arxiv HTML, body + appendices).** The dossier engaged it scan-grade (abstract + snippet); it carries canonical-text load ("CORROBORATES the boundary"), so I read it in full. Findings: the functional-equivalence quotient (§3.6) is a **label-clustering of data-supported regions for an MI estimator** — equivalence is on the LINEAR PART only (A_ω = A_ω′, "the bias c_ω is a region-dependent offset and is **excluded**"), the ε=0 quotient is exact, larger ε merges under a **relative Frobenius** criterion (Eq. 7), greedy first-encounter clustering (Algorithm 1), order-dependent (App. F/G.7), with NO geometry (no adjacency, no convexity, no partition rebuilt), NO compiled point-location structure, NO per-query op census, NO evaluation-cost claim — their "computational cost" remarks (§3.5) concern the ESTIMATOR's cost. **The dossier's "CORROBORATES rather than subsumes" verdict is CONFIRMED first-hand — and the load it carries in the F-1 text is now full-text-backed (by this lane's read).** One micro-imprecision in the dossier: it attaches the Frobenius tolerance to "Proposition 3.5"; Prop 3.5 is the tight-lower-bound statement, the tolerance is Eq. 7 in "Computing the quotient" (N-8). Notably, their linear-part-only equivalence is *coarser than λ158's* in one axis (same slope, different bias → merged) — a different, non-comparable relation, further from subsumption than a naive reading would suggest.

**Boundary verdict: SOUND as an argument; the negative credit-deltas need the MF-4 narrowing. No subsuming anticipation found on any boundary probe.**

---

## §4. SURFACE 4 — credit completeness

**Under-crediting (honesty gaps):**

- **MF-5 (the largest finding of this review): the classical-home credit is INCOMPLETE and partly misattributed.**
  - **MISSING: Geyer–Torrisi–Morari, "Optimal complexity reduction of polyhedral piecewise affine systems", Automatica 44(7):1728–1740 (2008)** (cited ~158; pinned this lane at the publisher pages, DBLP, and the author's PDF page). The OCR line: "derive an **equivalent** representation that is **minimal in the number of polyhedra** by replacing polyhedra **with the same (affine) function** by new sets of polyhedra of minimal cardinality" — exact same-affine merging of a polyhedral partition, convexity-aware ("**most of these unions are not convex**" — the λ158 GA5 blocked-merge phenomenon, named in the classical literature in 2008), NP-hardness noted (Chazelle 1984), applied to explicit MPC controllers in the follow-up literature (e.g., the 2015 CSTR explicit-MPC application: "optimally merge regions of the controller with the same affine function"). **This is the nearest classical MERGE-OPERATION cousin — nearer than the MATLAB `simplify` line the F-1 cites — and it is absent from the dossier's scan, the dossier's credit list, and the F-1 text.** It does NOT subsume (object = PWA systems/controller partitions; measure = polyhedra COUNT — "complexity … reduced by roughly 90%", with 7–11 h OFFLINE computation times; no per-query op census, no kill-bar, no NN-derived product), and it falls INSIDE the classical home the F-1 already concedes ("equal-gain adjacent-region merging is ESTABLISHED INDUSTRIAL PRACTICE in explicit MPC") — which is precisely why the promotion survives it. But a credit line claiming to name the classical home must name the work that actually performs exact same-affine convexity-aware merging. (Corroboration bonus, recorded: OCR's non-convex-union remark independently confirms the λ158 100-blocked census as a real classical phenomenon.)
  - **MISSING: Wen–Ma–Ydstie, "Analytical expression of explicit MPC solution via lattice piecewise-affine function", Automatica 45(4):910–917 (2009)** — the lattice-PWA line whose own observation is "an explicit PWA controller from multi-parametric program often consists of **many regions that have same affine functions**" (their M < M count = the λ158 equal-term census's MPC-side analog, named in 2009), reporting "good performance regarding **both the storage and online calculation**". This is the Kahlert–Chua lineage's MPC instantiation (the family the programme's own λ115 L column measures, mean 60.4455 — dearer). It does not subsume (the lattice form abandons the partition for max-min evaluation; it does not glue cells; no op census with a kill-bar), but it is the classical work that most explicitly ties same-affine redundancy to ONLINE EVALUATION performance, and it is missing.
  - **MISATTRIBUTED in the compression:** F-1 credit (3) bundles "MATLAB MPC Toolbox `simplify 'exact'`; **Tøndel–Johansen–Bemporad 2003**; **Kvasnica–Hledík–Fikar CDC 2012**" as the classical home of equal-gain merging. The dossier's own §7R.6 labels TJB 2003 "**explicit-MPC complexity**" (not a merging work), and Kvasnica–Hledík–Fikar 2012 is **partial selection** (a subset-selection memory reduction, not region merging — verified at the publisher pages this lane). Of the three works the F-1 names, only the MATLAB toolbox (per the dossier's own doc-depth pin) is a merging mechanism. The compression misattributes the practice to two works that do not perform it, while omitting the one (OCR) that does.
- **MF-6: λ158's own declared mandatory point-location credits were dropped.** λ158 §10 (binding, "inherited verbatim from λ115/λ135/λ157"): "**Lee–Preparata 1977 / Sarnak–Tarjan 1986 / Kirkpatrick 1983** — the classical compiled-evaluation and point-location credits" and "**Aytekin 2022** — the nearest NN-side point-location precedent", carried by ANY point-location structure claim the lane reaches. F-1 is exactly such a claim ("compiling the function atlas as a point-location structure") yet credits only BJJ 2011 + Sarnak–Tarjan 1986. The λ164 §9R binding list omitted them too — the dossier's requirement was thinner than the record's own standing discipline. **MUST-FIX:** add Lee–Preparata 1977, Kirkpatrick 1983, Aytekin 2022 to credit (5).
- **MF-7 (light): E1 (Serra–Ramalingam 1810.03370) is absent from the F-1 credits while the dossier's own engagement record grants it "noticed (credit)"** — the MAPS metric is "explicitly conditioned on 'when adjacent linear regions map to distinct affine functions': same-affine adjacency is acknowledged and EXCLUDED". F-1 credit (2) assigns "the equal-affine-adjacency OBSERVATION" SOLELY to Gamba et al. (2022); E1's acknowledgment is earlier (AAAI 2020). Under-credit vs the dossier's own record. **MUST-FIX (light):** extend credit (2) to name E1's conditioning-clause acknowledgment alongside E4's observation.
- **Internal lineage (NOTE-ONLY):** the F-1 text names λ115, λ135, λ157, λ158, λ164 but not **λ148** (the product-structural finding whose resolution — "term-essential PER CELL, NOT per REGION" — the F-1 states as its own clause without attribution) and not **λ163** (the assembly anatomy, landed ~15:00 before F-1's ~15:30, which explains the composite sentence's assembly shrinkage the F-1 co-opts from λ158's composite co-report). Neither is load-bearing for the FINDING's external novelty claim; the λ158 PORTFOLIO entry attributes both correctly. Recorded for lineage completeness.

**Over-crediting (novelty dilution): NONE FOUND.** The five credit lines do not credit any work for something it did not do (the Gamba/E3/MPC credits are accurate at the claimed strength); the novelty statement's three components (operationalization, census, measured result) are not conceded to anyone. The one dilution risk is the opposite direction: because the classical home is conceded so strongly, the F-1's novelty leans ENTIRELY on "operationalization + measurement on the NN-derived object" — which my scan confirms no engaged or surfaced work has.

---

## §5. SURFACE 5 — the promotion bar's execution (§4 of the frozen dossier)

The frozen bar: "RECOMMEND-PROMOTE iff every engaged work's delta survives full-text contact AND the boundary argument is sound."

- **The five full-text engagements (E1–E5):** the dossier's §9R verdict is faithful to its §7R records; the three pivotal quotes (E3 footnote 1, E2 §1.5 novelty statement, E4 §2.4) were verified verbatim at source by the orchestrator — I re-checked the E3 footnote claim's role and the E2/E4 characterizations against the dossier's full-text records and my own reads of adjacent literature; no misquote surfaced. E1's MAPS clause and E5's LEO definitions were engaged full-text by the lane but NOT re-verified verbatim at adjudication — a defensible reading of "every PIVOTAL quote" (the three carry the boundary), recorded as N-5.
- **The scan-grade items and the load they carry:** this is where the bar's execution is thinner than the canonical text's confidence.
  - **The explicit-MPC classical line — the heaviest-loaded scan-grade item (a categorical positive credit + the categorical negative of MF-4) — was NOT read at full-text:** the MathWorks `simplify` doc **403'd at the dossier's session and 403'd again at mine** (re-verified this lane); its semantics rest on "the earlier session's surfacing" — i.e., a SECOND-HAND pin, honestly declared by the dossier but second-hand nonetheless. Kvasnica–Hledík–Fikar 2012 was "confirmed via websearch" (title/venue/abstract depth, not full text). TJB 2003's first-hand verification lives in the λ120 record (declared). **MUST-FIX (with MF-4/MF-5): the correction layer must record the depth actually achieved for the classical-home credit and narrow the negative claim accordingly.** I note that my own fresh scan has now partially closed this gap first-hand (OCR 2008 and Wen 2009 pinned at publisher/author pages with direct quotes; BJJ 2011's scope pinned from its title/abstract; the LUT papers verified approximate at abs) — no subsuming anticipation emerged, so the bar's OUTCOME stands even though its execution depth on this line was thinner than "full-text".
  - **2610.36864** carried scan-grade load into the canonical text ("CORROBORATES the boundary"); now full-text-confirmed by this lane (§3c). No improper load remains.
  - **No scan-grade item decides the promotion**: the §9R verdict's subsumption logic rests on E1–E5 (full-text) + the MPC line as CREDIT (not as threat). The bar's letter ("every ENGAGED work's delta survives full-text contact") is met for the engaged set as the dossier defined it; the execution gap is that the line carrying the heaviest CREDIT load was the thinnest read. Classified under MF-4/MF-5 rather than as a bar failure.
- **Was the boundary argument verified against ALL the evidence?** The adjudication verified the three pivotal quotes; the boundary's other legs (the empirical record — machine-verified; the exactness of predicate/measure/kill-bar — verified in the λ158 record) were verified at the λ158 adjudication and re-verified numerically by this lane. The one unverified leg was the MPC classical-home negative — MF-4. **No bar clause fails; one clause's evidence base needs the dated narrowing.**

---

## §6. SURFACE 6 — the fresh targeted scan (control probe FIRST; NO exhaustive claim)

**Provenance:** websearch LIVE this session — **control probe passed FIRST** (1810.03370 → correct authors/venue), unlike the λ152/λ153/λ158 dead-pass sessions; every query recorded below; publisher/author pages and arXiv fetched over HTTPS. NO scan is exhaustive (the standing rule).

**Queries run:** (1) Serra–Ramalingam control probe; (2) Bayat–Johansen–Jalali point-location online-evaluation cost; (3) MATLAB MPC simplify region-merging semantics; (4) Kvasnica–Hledík–Fikar partial selection; (5) hybrid-systems reachability merged affine dynamics partitions; (6) minimization/merging of PWA representations same-affine; (7) NN-side exact region merging with query cost (2026); (8) SMT/MILP preprocessing polyhedra merging; (9) Geyer–Torrisi–Morari citation pin; (10) Wen–Ma–Ydstie lattice pin. Full-text-depth fetches: arxiv 2610.36864 (HTML, body + appendices), arxiv 2302.03213 (abs), arxiv 2503.13001 (abs); publisher/DBLP/author pages for the Automatica/classical items.

**Outcomes (all scan-grade unless noted):**

1. **Geyer–Torrisi–Morari 2008 (OCR)** — surfaced by query (6): the nearest classical same-affine merging cousin, convexity-aware — **the dossier's scan MISSED it** → MF-5. Delta declared (§4 above): object = PWA systems/controller partitions; measure = polyhedra count (complexity reduced ~90%); no per-query op census, no kill-bar. **Not subsuming; CREDIT-REQUIRED.**
2. **Wen–Ma–Ydstie 2009 (lattice-PWA for explicit MPC)** — surfaced by query (2)/(6): same-affine-region redundancy explicitly named (M < M); reports storage AND online-calculation performance — **missed by the dossier's scan** → MF-5. Delta: the lattice form abandons the partition (max-min over unique affine functions); no gluing; no op census with a kill-bar. **Not subsuming; CREDIT-REQUIRED.** (Same family: Bayat's 2012 Comments on it; the 2021+ "error-free lattice MPC" continuation; the Kahlert–Chua lineage the programme already credits in λ158 §10.)
3. **Zanotti 2503.13001 (Mar 2025, NN-side)** — an exact adjacent-piece MERGE lemma ("merge two adjacent pieces by subtracting a function…"; "we can assume f_P ≠ f_Q … by merging sets where the same affine function applies") — but as a **WLOG normalization and construction step for a linear-size NN representation theorem**; no compiled structure, no op census, no measurement. **Not subsuming**; worth a scan-grade mention in future boundary restatements.
4. **BJJ 2011 + the BST/truncated-BST line + "Efficient point location via subdivision walking"** — the MPC point-location line, rich with per-query time-storage measurements — none does equal-gain merging, none is an NN-derived product, none uses kill-bar discipline → the evidence for MF-4's narrowing.
5. **Hybrid-systems reachability:** region/location merging exists (stability-verification "merge regions to increase efficiency" remarks; exact RPM polyhedra merging for reachable-set representation complexity, arXiv 2210.08339; Uppaal Coshy's approximate similar-cell merging; IMITATOR's convex parameter-state merging) — all merge for SET/state-space representation or verification efficiency, none is a function-atlas point-location cost census, none exact-with-kill-bar on an NN product. **No closer cousin than explicit MPC found.**
6. **SMT/MILP verification line** (Reluplex lineage; 2512.24339 proof-carrying PWL verification): pattern enumeration and exact encodings; no equal-affine region coarsening for query cost. **Negative.**
7. **LUT line:** 2302.03213 verified approximate at abs (see §3b). **Delta holds.**
8. **2610.36864:** full-text read (§3c) — **corroborates, not subsumes; confirmed first-hand.**
9. **Nothing fresher than 2026-11-22** found on the exact adjacency (exact atlas compilation, equal-affine piece merging with measured query cost).

**Scan verdict: NO SUBSUMING ANTICIPATION FOUND.** The scan's two MISSES (OCR 2008, Wen 2009) are credit gaps (MF-5), not subsumptions — both fall inside the classical home the F-1 already concedes, and neither measures per-query op cost of a merge.

---

## §7. THE TALLY (per the frozen framework)

### FATAL — NONE
No subsuming anticipation found (my independent scan — mounted at the dossier's weakest point, the classical merging literature it under-read — found no work that compiles an NN-derived function atlas, glues equal-affine pieces, and measures the per-query exact-op-cost delta against frozen alternatives with a kill-bar). No number in the measured claim fails to trace to the machine record (every one re-derived exact). Both frozen promotion-bar conditions were genuinely met. **The promotion does not re-open.**

### MUST-FIX — 7 items (ONE dated correction layer amends the F-1 entry; the promotion stands amended)
- **MF-1** (canonical text): "the 3 misses ≤ 0.89 ops/q" is **false in exact arithmetic** — rand18's miss is 1161/1304 = 0.89034… > 0.89. Amend to ≤ 0.90 (or "< 0.891", or the exact fraction). [PORTFOLIO l.757; propagated from λ158 report l.725/823-825 and adjudication "all ≤ 0.89 as reported".]
- **MF-2** (canonical text): "Q(net) ~1,301–1,314 queries" — the frozen 28's range is **1,301–1,306** (1,314 = non-cohort sec_w5_i0 in the λ115 record; λ135 report l.454 has the correct cohort pin). Amend the scope phrase.
- **MF-3** (canonical text): "the gap closes and overturns **cohort-wide**" → "closes on every net and overturns **at the cohort mean**" (per-net overturning fails on rand02/rand09/rand18 — the same entry's own residue).
- **MF-4** (canonical text, credit (3)): narrow "no op-cost census with a kill-bar **anywhere in that line**" to the equal-gain **merging** subline / to "no census **of the merge-induced per-query delta** with a kill-bar" — the broad reading contradicts credit (5) in the same text (BJJ 2011's own title is a per-query time-storage census).
- **MF-5** (canonical text, credit (3)): restructure the classical-home credit — ADD **Geyer–Torrisi–Morari 2008** (OCR: exact same-affine, convexity-aware merging — the nearest classical merge-operation cousin) and **Wen–Ma–Ydstie 2009** (same-affine-region redundancy named, storage + online-calculation reported); MOVE TJB 2003 (complexity anchor) and Kvasnica–Hledík–Fikar 2012 (partial selection, not merging) out of the merging-practice parenthetical into their correct roles.
- **MF-6** (canonical text, credit (5)): ADD the λ158-declared mandatory point-location credits dropped from the promotion: **Lee–Preparata 1977, Kirkpatrick 1983, Aytekin 2022**.
- **MF-7** (canonical text, credit (2)): the equal-affine-adjacency noticing is shared — ADD **Serra–Ramalingam 1810.03370** (AAAI 2020, the MAPS conditioning clause) alongside Gamba et al. 2022, per the dossier's own E1 record ("noticed (credit)").

### NOTE-ONLY — recorded, no action
- **N-1:** the λ158 report's composite sentence mislabels the range endpoints ("75889/126815 ≈ 0.5235 (rand02) … 12599/14800 ≈ 0.8559 (rand11)" — arithmetically 0.5984 and 0.8513; the true min/max are rand07/rand14). The F-1 canonical text carries only the correct range values — **unaffected**; evidence-record display defect.
- **N-2:** the **"3.6×" payback claim** ("the glue phase paid 3.6× over by the assembly shrinkage alone") in the λ158 report / adjudication layer / STATE window / λ158 PORTFOLIO entry is arithmetically untraceable (rand02: assembly shrinkage 67,120 vs composite glue phase 32,564 → 2.06×; incl. verify → 2.56×; net savings → 1.56×; the nearest 3.6 is the assembly shrink FACTOR 92,313/25,193 = 3.665). It was endorsed "as reported" at adjudication without recompute. **ABSENT from the F-1 canonical text; non-gating.** A λ158-record dated note is recommended at the orchestrator's discretion.
- **N-3:** "100 blocked non-convex" compresses the record's block criterion ("non-convex union OR area inequality"); the JSON carries no per-block reason field, so the record does not itemize the split. Count exact; compression originates in the λ158 report; non-load-bearing.
- **N-4:** the f226537 correction layer verified exact and byte-consistent (10/15 coincident; the 5-coarser list) — exemplary; no action.
- **N-5:** the adjudication's "every pivotal quote" = the three NN-side quotes; E1/E5 quotes were lane-verified only. Defensible reading; recorded.
- **N-6:** the MathWorks doc 403'd again this lane (matches the dossier's honest declaration); the classical-home semantics rest partly on a second-hand pin — covered by MF-4/MF-5, no separate action.
- **N-7:** "first full-§29-validated FINDING promotion" is accurate only WITH the §29 qualifier (H007 preceded without a §29 dossier); restatements must keep the qualifier.
- **N-8:** dossier micro-imprecision: the Frobenius tolerance is Eq. 7 ("Computing the quotient"), not Proposition 3.5 itself; substance unaffected.
- **N-9:** internal lineage: F-1 does not name λ148 (whose product-structural finding its "PER CELL, NOT per REGION" clause resolves) or λ163 (whose assembly anatomy explains its composite sentence's shrinkage); the λ158 entry attributes both correctly. Non-load-bearing for the external novelty claim.

---

## §8. RECOMMENDATION

**PROMOTION-STANDS-AMENDED.**

The FATAL checks fail to fire: the measured claim is sound to the last exact Fraction; the promotion bar was genuinely met on its outcome; the strongest adversarial attack mounted at the promotion's weakest point (the classical merging literature, which the dossier under-read) surfaced credit gaps, not a subsuming anticipation — the two missed classical works (Geyer–Torrisi–Morari 2008; Wen–Ma–Ydstie 2009) fall INSIDE the classical home the F-1 already concedes, and neither measures per-query op cost. The promotion's novelty architecture (concede the merge as classical; claim the operationalization-on-the-NN-object + the exact census + the measured kill-bar-verified result) is robust — arguably STRENGTHENED by this attack, since the nearest classical cousin's own non-convex-union remark corroborates the λ158 blocked-merge census as a real phenomenon.

But the canonical text needs ONE dated correction layer (MF-1..MF-7): two false-as-stated numerals (the ≤ 0.89 bound; the 1,314 query range), one scope overstatement ("cohort-wide"), and four credit-line repairs (the MF-4 narrowing; the OCR/Wen additions; the TJB/Kvasnica role fixes; the dropped point-location credits; the E1 noticing credit). None of these touches a bar, a measured value, or the novelty verdict; all of them touch the honesty standard the §29 mandate exists to enforce.

**This critique is itself PROVISIONAL §28 — the orchestrator adjudicates it.** This lane does not modify the F-1 entry, the dossier, or any machine record.

---

## Dated log

- 2026-11-22: lane fired. Skeleton (frozen verdict framework, attack surfaces, plan) committed + PUSHED at **839c782** BEFORE the reading pass. Reading pass: F-1 canonical text (full line 757 extraction), λ164 dossier in full, λ158 report in full (incl. adjudication + addendum + correction layers), results-l158.json re-derived numerically (exact Fractions, arithmetic/JSON only), λ115/λ135 records joined (cell counts, query sets), run_fc1.py scope pins, STATE.md windows, GOAL.md §29.
- 2026-11-22 (external): websearch control probe PASSED first; 10 targeted queries; full-text-depth reads: arXiv 2610.36864 (HTML, body + appendices — the dossier's scan-grade load item carrying canonical-text weight), LUT-NN abs (approximate confirmed), Zanotti 2503.13001 abs; publisher/author-page pins: Geyer–Torrisi–Morari 2008, Wen–Ma–Ydstie 2009, Kvasnica–Hledík–Fikar 2012, BJJ 2011, TJB 2003 (λ120 lineage); MathWorks doc fetch 403'd (re-verified, matches the dossier's declaration).
- 2026-11-22: THIS dated results layer committed + pushed. Verdict per the frozen framework: **PROMOTION-STANDS-AMENDED** (7 MUST-FIX items, 9 NOTE-ONLY, 0 FATAL). STATE.md tail written with own labels λ167/unit 183; ledger handled per the pre-declared branch rule (§Ledger below).

---

## ORCHESTRATOR ADJUDICATION LAYER (2026-11-22, ~18:30 CET) — λ167
## ADJUDICATED ACCEPT: PROMOTION-STANDS-AMENDED — 0 FATAL,
## 7 MUST-FIX (all verified first-hand before the correction layer),
## 9 NOTE-ONLY. The correction layer is EXECUTED (the dated
## PORTFOLIO entry; the orchestrator's hand, per §28).

First-hand verification of every MUST-FIX before execution:

1. **MF-1 VERIFIED EXACT**: rand18's gap = 69/4 − 21333/1304 =
   1161/1304 ≈ 0.8903 > 0.89 (recomputed from results-l158.json's
   means fields; rand02 57/653 and rand09 211/326 exact too). The
   F-1 text's "≤ 0.89" was false in exact arithmetic — a genuine
   transcription defect, now corrected.
2. **MF-2 VERIFIED**: the cohort n_query span is 1,301–1,306 (all
   28 records; no 1,314) — the F-1 scope descriptor carried the
   dossier's slip; corrected.
3. **MF-3 VERIFIED** (text-level): the F-1 novelty sentence's
   "cohort-wide" implied per-net overturning; the entry's own
   3-miss residue contradicts it; corrected to the cohort-mean
   form.
4. **MF-4 VERIFIED** (text-level): the internal tension between
   credits (3) and (5) is real — BJJ 2011's subject is per-query
   point-location cost; the negative claim narrowed to the
   merging subline + the merge-induced delta.
5. **MF-5 VERIFIED FIRST-HAND AT MULTIPLE SOURCES**: GTM 2008
   pinned at the author's own PDF (tobiasgeyer.org/GeTM08_OptRed.pdf:
   "minimal in the number of polyhedra... merged polyhedra...
   branch and bound on the markings") + Bemporad's encyclopedia
   entry ("joined together, provided that their union is a
   convex set (an optimal merging algorithm was proposed by
   Geyer et al. (2008))") + the Franklin-Institute 2018 summary
   ("merging regions which share the same PWA control law");
   WMY 2009 pinned at ScienceDirect + OpenAlex + citing papers
   (same-affine redundant-parameter removal tied to online
   calculation AND memory). The misattribution (TJB 2003 =
   complexity; KHF 2012 = partial selection) confirmed. THE
   REVIEW'S LARGEST FINDING STANDS: the dossier's scan missed
   the actual classical merge-operation work; the correction
   adds it, and GTM 2008's convexity condition INDEPENDENTLY
   CORROBORATES λ158's 100-blocked non-convex census. The
   promotion survives both additions (object/measure/kill-bar
   deltas; both inside the already-conceded classical home).
6. **MF-6 VERIFIED** (λ158 §10 l.537–540 confirmed: Lee–Preparata
   1977 / Sarnak–Tarjan 1986 / Kirkpatrick 1983 + Aytekin 2022
   as binding standing credits for any point-location structure
   claim — F-1 is one; the credits added).
7. **MF-7 VERIFIED** against the dossier's own §7R E1 record
   (the MAPS conditioning-clause acknowledgment): credit (2)
   extended.

**RULING on the bar-execution depth point** (the review's §
"was the bar execution thinner than declared on the classical
line"): the §9R verdict's subsumption logic rested on E1–E5
(full-text) + the MPC line as CREDIT, not threat — the bar's
letter was met for the engaged set as defined; the credit-depth
gap is real and is now closed FIRST-HAND (this adjudication's
fetches + the review's own pins). No bar clause fails; the
promotion's outcome is UNCHANGED by the correction.

**The two NOTE-ONLY λ158-record display defects** (composite-
endpoint labels rand02/rand11 → rand07/rand14; the "3.6×"
glue-payback display, true rand02 value ≈ 2.06×) recorded in
the correction entry (JSON authoritative; neither appears in
the F-1 text; non-gating).

**THE PROGRAMME-LEVEL TAKEAWAY**: the adversarial review
STRENGTHENED the finding — the classical-home concession now
names the actual merge-operation lineage (GTM 2008), the
blocked-merge census gained an independent classical
corroboration, and every number in the canonical text now
traces exactly. The corrected F-1 is the restatement of
record. The credit-completeness discipline (MF-6): standing
declared credits are BINDING on every downstream restatement —
registered as a standing rule for all future promotions.
