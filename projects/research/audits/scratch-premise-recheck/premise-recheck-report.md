# Premise-Recheck Review — Parked/Discarded/Deferred Hypotheses vs. This Week's New Evidence

**Status: FINAL (CANDIDATE-only, PROVISIONAL)**
**Date: 2026-11-21**
**Lane: premise-recheck reviewer. Policy: GOAL.md §7 — revisit parked records when new evidence changes their premises.**
**Discipline: read-only + this report file only. No experiments run, no state changes, no commits. Every verdict cites the exact file + line/section read first-hand.**

## Remit

Sweep the parked inventory and check each record's central premise(s) against the five new evidence items:

- **(E1)** λ92 gluing-stratum characterization (audits/lambda92-gluing-stratum-characterization.md, FINAL)
- **(E2)** R1+R3 repair semantics (experiments/exp-018-exact-rep-efficiency/REPAIR-PREREG-R1R3.md, FROZEN)
- **(E3)** exp-041's adjudicated D023 findings (experiments/exp-041-fg2-jumpvector-skeleton/README.md + hypotheses/H003)
- **(E4)** H016B transfer lemma (knowledge/frontiers/FH/PREREGISTRATION-H016B-EXP054.md, FROZEN)
- **(E5)** RRS 2019 adjudication (knowledge/sources.md, dated addition 2026-11-21)

Skip: active lanes H007/H009/H010/H012/H016B/FC-P4 (frozen queue covers them).

## Evidence read log (first-hand)

- **E1** READ: `audits/lambda92-gluing-stratum-characterization.md` (461 lines, full). Key sites: verdict table L15–23; silent W-stratum derivation §2.4 (L157–174: A≠B face builds "fine" with functionally wrong rep); 140-skip decomposition §3.2 (L229–241: D1-λ<0 51 nets / D1-λ>0 5 / **D2a 84 — the MAJORITY**); silent-face census §3.4 (L279–313: est. **250–350 of 9,860 survivors ~2.5–3.5% carry functionally wrong region JSONs**; P2a builders 6/6 misroute; P2b 6/6 clean via hamming-1 rescue); downstream flags §4.2 (L364–374: exp-039 `func_key` certifies NOTHING on the silent stratum; canonicality direction also fails); repair R1/R3 §4.1.
- **E2** READ: `experiments/exp-018-exact-rep-efficiency/REPAIR-PREREG-R1R3.md` (750 lines, full). Key sites: FROZEN header L3–33 (launch gate = the exp-039 integrity sweep; "the exp-039 `func_key` column stays PROVISIONAL at the coincidence strata"); equality lemma §3 (L460–517: post-repair pieces = f_B UNCONDITIONALLY; no-regression corollary = byte-identical func keys on clean nets); R3 geometric invariant §2.4 (L350–417); **D018 a-fortiori note** §6 (L677–681: "the exp-039 README's expectation that the FG-P1 obituary STANDS a-fortiori updates ONLY from (i) the sweep's landing … and (ii) the post-repair recomputation"); no-retro-edit §7 (L693–721).
- **E3** READ: `experiments/exp-041-fg2-jumpvector-skeleton/README.md` (362 lines, full). Key sites: P1 false-as-stated / corrected statement L201–214 (28/28; nonzero perpendicular jump exactly on the FUNCTIONAL EXTENT); P2-recall FAILED on 3/144 L216–257; F8 census methodology REFUTED L296–299 (wrong coupon constant c=1 vs ē ≈ 0.42ε on the 48-point direction lattice; wrong miss event P(0) vs P(≤1); expected 2.32 vs 3 observed, P(≥3) ≈ 0.41); structural corollary **λ ∝ ε — the FINEST rung is hardest for small-ℓ_func walls** (L248–253); D023 repair layer L301–362 (CATCH-1: "exactly the two observed misses" FALSE — net 27 w2 is rank 6/144; CATCH-2: λ₀ = 6.638; CATCH-3: ē = 0.4167–0.4295·ε; CATCH-4: net 7 separation 4/11 → ε=1/4 stress set gains net 7).
- **E4** READ: `knowledge/frontiers/FH/PREREGISTRATION-H016B-EXP054.md` (762 lines, full). Key sites: transfer lemma §2.3 (L162–200: **|rat(v)−v| ≤ 1/512**, per-layer exact propagation, δ_X); corollary §2.4 (L215–239: separable ⟹ d ≤ δ; non-separable ⟹ d ≥ ‖H‖∞/4 − 2δ, meaningful iff h > 8δ); **blocker DISSOLVED** §2.1 (L107–135: the cohort IS exactly rationalized; "the parked note is STALE"); **λ92 rider §6** (L631–684: the certificate path touches reps.py ONLY via `canonical_line` — superset-erring, never invalidates — and `net_eval`; the defect sites are NOT on the certificate path); freeze record item 6 (L21–28: **the 45-net exp-024 cohort pre-screened — 44/45 no-coincidence by λ92's sufficient-simple condition; fold-a0-s1 flagged then verified exactly clean**); D-B (L328–345: on the landed exp-049 results LB_rect|W never strictly dominated ‖H‖∞|W/4 — **0/28 wins, 3 ties**).
- **E5** READ: `knowledge/sources.md` L279 (DATED ADDITION 2026-11-21). RRS 2019 = [A-24] Robinson–Rasheed–San arXiv:1910.03879: **ADJACENT-EXTRACTION** — extraction algorithm (net → explicit PWA) via naive bisection + LP; **naive per-region H-reps + full affine matrices** ("precisely the byte-expensive form our H005 storage obituary quantified as LOSING to the net in our scope"); no storage quantification; **NO canonicality, no keys, no dedup**; **NO degeneracy treatment ("coincident/proportional hyperplanes, the λ92 stratum, are never examined")**; walls not objects of study; standing role = existence/feasibility citation alongside [A-22] OpenBox, [A-23] Preto–Finger.

## A load-bearing shared fact

Many non-active records consumed the **28-net exp-038 [2,2,2,1] LCG cohort** (H003's ground truth, H004's planned cohort, H006's census, H013's battery, H014/H015's censuses, and the 8.5%/91.5% prior underwriting H008/H011). Per H008's dated measurement note (hypotheses/H008-representation-bias-pocket-tilt.md L439–440: "random W1 here vs **the fc1 W1=I pinned rule there**"), that cohort pins **W1 = I** — which makes the **D2a/P2 level-1 faces (the MAJORITY of λ92's strata: 84/140 skips; all sampled P2a misroutes) IMPOSSIBLE** (rows (1,0),(0,1) are non-proportional and nonzero). The **D1 level-2 face (proportional-distinct W2 forms) remains possible** — the FG-P1b census rate was ~56 skip + ~683 at-risk builders per 10,000 random-W1 nets, but the exp-038 stream is a different LCG stream and was never screened. **One parameter-level detector screen over 28 nets (seconds) closes this question for seven records at once** — re-test #1 below.

## Verdict table

| Record | Status | Verdict | Evidence | Cheapest informative re-test (CANDIDATE) |
|---|---|---|---|---|
| H001 DADD canonicity | in test (C1″ central) | PREMISE-INTACT | E5 strengthens the gap | none |
| H002 probe-Hermite | PARKED (negative) | PREMISE-INTACT | none of E1–E5 | none |
| H003 jump-vector skeleton | ANSWERED-AT-SCOPE (E) | PREMISE-INTACT (self-integrated E3; shared-cohort caveat) | E3 (its own D023); E1 (cohort) | shared screen (#1) |
| H004 distill-verify | preregistered (exp-048; executor deferred on FC-P4) | PREMISE-INTACT (cohort caveat noted) | E1 (cohort exposure only) | shared screen (#1) |
| H005 entropy storage floor | storage-leg obituary; ordering leg open | **PREMISE-CHANGED (managed)** | E1 §3.4/§4.2 + E2 D018 note; E5 (strengthens) | sensitivity bound now; post-sweep recompute already gated by E2 |
| H006 jump-sheaf | PARKED (novelty-refuted) | PREMISE-INTACT (park grounds); measurement layer carries E1 caveat | E1 (caveat only) | shared screen (#1) if measurements revived |
| H008 pocket tilt | exp-042 in flight | PREMISE-INTACT | E1 — cohort pre-certified (E4 freeze item 6) | none (gated); E4 corollary available for float-side interpretation |
| H011 pocket-directed regularization | embryonic, CONDITIONAL on exp-042 | **PREMISE-CHANGED (mild — motivating prior)** | E1 (census priors ride reps.build walls; 4 AssertionError skips ARE λ92-stratum nets) | shared screen (#1) + re-state the rarity prior |
| H013 iterative-root factorization | Tier-1 registered; question OPEN | PREMISE-INTACT | E1 (piece-slope legs unaffected; wall-proxy leg already demoted) | shared screen (#1) only if wall leg revived |
| H014 moment fingerprint | ANSWERED-AT-SCOPE; FINDING registered | PREMISE-INTACT (baseline error CONSERVATIVE for claim direction) | E1 | shared screen (#1) — hygiene for pinned numbers |
| H015 comparison key | ANSWERED-AT-SCOPE (negative) | PREMISE-INTACT (negative robust) | E1 | shared screen (#1) — hygiene |
| H016 separability census (folded side) | RESOLVED-BY-FOLD | PREMISE-INTACT | E4 §6.1 + D-B datum | none (fold rests on certificate verdicts) |
| F-D arrangement-compiled diagrams | DEMOTED/PARKED 2026-11-20 | PREMISE-INTACT (E1 STRENGTHENS the demotion) | E1 (mechanistic proof of "the 140 skips hide no finds") | none (revival conditions untouched) |
| F-C hinge expansions | FC-P1/P2/P3 landed; FC-P4 active (skipped) | PREMISE-INTACT | E5 (supports positioning); E1 (certificates defect-site-independent) | none |
| F-E sheaf gluing, direction (b) | CLOSED (cohomology vacuous) | **PREMISE-CHANGED (candidate, LOW confidence — cheap to resolve)** | E1 (wall-set completeness presumption) | two-step: read exp-029's wall path vs λ92 defect sites (read-only), then λ92 detectors on its 414-net universe (#2) |
| FG section (H002/H006 park notes, FG-P1/P1b landed) | parked notes mirror H-records; FG-P1b landed | PREMISE-INTACT / covered by H005+H003 rows | E1 | struct-key derivation check (fold into #3) |

**PREMISE-CHANGED count: 3** (H005 — managed; H011 — mild; F-E direction (b) — candidate pending a read-only check).

## Per-record detail

### H001 — Delta-affine state diagrams (`hypotheses/H001-delta-affine-state-diagrams.md`)

- Premise read: L3 "Status: **in test — C1 (canonicity) now the central claim**"; L15–18 prior-art gap ("TADS … explicitly NO canonicity … The canonicity gap is real").
- **PREMISE-INTACT.** The DADD machinery (carried-state transitions, exact-equality dedup, M002/M003 lemmas) is independent of reps.build's gluing adjacency — E1's defect sites (reps.py:185–188/:198, per E2 §1.1) are not on any DADD path. E5 confirms rather than erodes the canonicity gap: sources.md L279(ii) — RRS has "NO canonicality, no keys, no dedup machinery — irrelevant to func_key/arr_key-class claims." E5 is an extraction occupant, a weaker neighbor than TADS which H001 already handled.

### H002 — Probe-Hermite surrogate (`hypotheses/H002-probe-hermite-surrogate.md`)

- Premise read: L146–155 the park grounds — prior-art collision (Wang–Moin–Iaccarino; LUT-NN; active-learning/OED) and P3's wall-straddle mechanism; L163–166 "PARKED (negative result … revival requires a genuinely new angle".
- **PREMISE-INTACT.** None of E1–E5 addresses sampling-surrogate placement or its prior art; E5 is the opposite direction (extraction, not probing). Minor note (not a premise of the verdict): the record's P1 exact limit "converges to the exact region structure (REGION, exp-018/M006)" (L16) — REGION's build now has a known silent stratum (E1), so any hypothetical revival would first need the R1+R3 repair; this only reinforces the park.

### H003 — Jump-vector skeleton (`hypotheses/H003-jump-vector-skeleton-id.md` + exp-041 README)

- Premise read: L333–374 the D023 results layer (self-integrating E3). Ground truth: 154 walls / 144 functional on-box (README L196–199).
- **PREMISE-INTACT.** The record IS the E3 source; its own D023 layer integrates the corrected lemma, the corrected coupon model, and the F8 refutation. Residual E1 caveat: the 154-wall ground truth came from the census wall machinery on the 28-net cohort — the D1 face was never screened there. A missing wall would not create false recalls (registered claims concern detected walls), but could hide one. Covered by re-test #1.

### H004 — Distill-verify surrogate (`hypotheses/H004-distill-verify-surrogate.md`)

- Premise read: L3–10 (preregistered, executor deferred on FC-P4); P1 certifier L33–40 ("per-cell coefficient comparison … cell by cell, with no sampling"); L166–175 the λ82 correction layer (vertex-sup certification repaired to interval [L,U]).
- **PREMISE-INTACT.** The certifier compares per-cell coefficients of f−ĝ — cell decomposition and piece terms are correct on BOTH λ92 faces (skip face: over-split pieces carry identical terms, a refinement; silent face: pieces == f_B, only walls/routing wrong — E1 §2.3/§2.4). The λ82 correction layer already repaired the one soundness flaw found this cycle. Cohort caveat (28-net D1 face) covered by re-test #1.

### H005 — Arrangement entropy storage floor (`hypotheses/H005-arrangement-entropy-storage-floor.md`) — **PREMISE-CHANGED (managed)**

- Premise read: L125–128 — the obituary rests on exp-039's measured "H(func)/H(par) = **0.8677** (bars: ≥0.5 = REFUTED)"; L134–139 the status layer.
- **The changed premise:** exp-039's `func_key` = sha256 of the region JSON built by `reps.build`. E1 §4.2 (L364–374): "On W-stratum builders the JSON is … a functionally WRONG rep: the `func_key` column does not certify certified-box equality there, and the canonicality direction … also fails"; §3.4 (L301–313): est. 250–350 of 9,860 survivors affected. So the obituary's evidential basis is **PROVISIONAL at the coincidence strata** — exactly what E2's launch-gate header (L26–33) and D018 note (L677–681) pre-register: the obituary's a-fortiori standing "updates ONLY from (i) the sweep's landing … and (ii) the post-repair recomputation."
- **Delta and expected effect:** ≤ ~3.5% of keys are wrong-rep keys; the 0.8677 ratio can shift by at most the entropy contribution of ≤350 keys out of 10,000 — orders of magnitude too small to approach the 0.5 bar. The verdict is very likely robust; the premise ("func_key fingerprints the function for the whole ensemble") is nonetheless now known false on a stratum, and the FG-P1b struct-key ordering leg (the surviving open leg, L136–138) rests on a column derived from the same build and needs the same integrity check.
- **Strengthening from E5:** sources.md L279(i) names RRS's naive per-region store as "precisely the byte-expensive form our H005 storage obituary quantified as LOSING to the net in our scope" — the obituary gains a named occupant of the naive-extraction genre.
- **Cheapest informative re-test (CANDIDATE):** (a) NOW, no new machinery: a pencil/arithmetic sensitivity bound — the maximal entropy shift from ≤350 contaminated keys (and the 140 nulls) on H(func)/H(par); if desired, a seconds-scale JOIN re-computing 0.8677 with the 140 nulls excluded and the stratum bounded. (b) The definitive recompute on repaired keys of the affected set only is ALREADY GATED by E2 (G-CORRUPT/G-140 emissions + the D018 note) — no new lane needed; the orchestrator should merely note the obituary's number as stratum-provisional until then.

### H006 — Jump-sheaf storage (`hypotheses/H006-jump-sheaf-storage.md`)

- Premise read: L222–291 the dated verdict — "H006's central-insight NOVELTY claim is REFUTED at the object level — the jump-sheaf is a d=2 re-derivation/specialization of Kahlert–Chua's complete canonical PWL representation"; STATUS L290–291 "**PARKED (novelty-refuted at object level; measurements and F-C connection preserved)**".
- **PREMISE-INTACT.** The park grounds are the Kahlert–Chua object-level refutation — untouched by all five items (E5's RRS is an extraction algorithm, not a canonical PWL representation; it neither anticipates nor rescues the jump-sheaf object). Caveat only: the preserved measurements (L173–190: 142 walls, 130/142 sheaf-type, 169 nonzero runs) were computed from reps.build wall/piece data on the 28-net cohort — the D1 face was never screened there. The park verdict does not rest on those numbers; if the measurement residue is ever promoted ("only if a measurement claim becomes load-bearing", L276–278), run re-test #1 first.

### H008 — Pocket tilt / exp-042 (`hypotheses/H008-representation-bias-pocket-tilt.md`)

- Premise read: L57–64 P1 (the census instrument: "per-subsegment gradient jumps **via the pattern table**"); L243–249 prereg frozen.
- **PREMISE-INTACT — and pre-certified.** The pattern table is precisely E1's misroute surface, BUT E4's freeze record item 6 (L21–28) records that the orchestrator's detector screen "certified the SAME 45-net cohort's region machinery correct IN ADVANCE (44/45 no-coincidence by the λ92 sufficient-simple condition; fold-a0-s1 flagged then verified exactly clean — both A≠B class lines coincident-rescued, 0 certified-box grid fails)." The exp-042 cohort is therefore certified clean w.r.t. the λ92 strata before the fact. Additional note (candidate for the interpretation layer, not a premise change): E4's transfer corollary (§2.4) now supplies principled constants for the record's own flagged concern about float→rational drift interpretation (L111–115), should exp-042's findings ever be read float-side.

### H011 — Pocket-directed regularization (`hypotheses/H011-pocket-directed-regularization.md`) — **PREMISE-CHANGED (mild)**

- Premise read: L15–21 — "The census says the pocket is RARE under the random measure (**8.5% CK / 91.5% sheaf** on the biased cohort; **8.4/90.4** unbiased — depth-governed)."
- **The changed premise:** both census priors were computed from reps.build wall sets. (i) The unbiased census (H008 L429–431) recorded "20 survivors + **4 AssertionError skips** (recorded, the machinery's registered skip class)" — those 4 skips are λ92-stratum nets (the D1 equal-term face raises exactly that assert), and λ92 §3.2/§3.4 shows the same parameter families also carry **silent** A≠B members whose walls are missing — i.e., some "survivor" wall sets in both censuses may be incomplete, biasing the CK/sheaf fractions in an unknown direction. (ii) The biased 28-net cohort is immune to the D2a/P2 majority face (W1 = I pinned, H008 L439–440) but NOT to the D1 face, and was never screened.
- **Delta:** H011's motivating rarity prior is now uncertified at the wall-set level; its intervention substrate (exp-042's cohort) is fine (certified per E4 item 6), so only the "pocket is rare" motivation carries the caveat. If the screen finds affected nets, the prior numbers get re-stated with the screen's verdict — the CONDITIONAL structure of the record (both branches prereg honestly, L29–37) is unaffected.
- **Cheapest informative re-test (CANDIDATE):** re-test #1 (the λ92 parameter-level detector screen on the 28-net cohort; seconds), plus a one-line re-statement of the rarity prior citing the screen. Note the 24-net unbiased cohort can be screened the same way if that prior is ever cited again.

### H013 — Iterative-root factorization (`hypotheses/H013-iterative-root-factorization.md`)

- Premise read: L304–327 the exp-052 Tier-1 results layer — kills are determinant-sign facts about piece slopes (M012 Lemma F, PROVEN three hands).
- **PREMISE-INTACT.** The battery's load-bearing legs are algebraic (piece-slope dets), and piece slopes are correct on both λ92 faces (skip face = identical-term refinement; silent face = pieces correct, only walls/routing wrong — E1 §2.3–2.4); λ88's independent 16-pattern piece-slope sweep "confirms no hidden negative pieces" (L317–319). The wall-set leg that E1 COULD contaminate was already **DEMOTED** ("the smoke's odd-W 'class-union halving' proxy has NO proven force … kept as proxy only", L214–216). If the wall-census leg is ever revived, run re-test #1 first.

### H014 — Moment fingerprint (`hypotheses/H014-exact-moment-fingerprint.md`)

- Premise read: L120–158 the results layer — M\* = 0 (378/378 pairs separate at the zeroth moment); b = 28/28 (bytes_mom_W 25–33 **vs bytes_region 304–904, 10.9×–36.2×**); L160–220 the registered FINDING.
- **PREMISE-INTACT.** The separation leg is cell-exact and robust on both λ92 faces (an over-split refinement integrates to the same moments; correct pieces integrate correctly). The storage leg's baseline (bytes_region) can only be UNDERCOUNTED on a hypothetical misroute stratum (missing walls = fewer stored numbers) — i.e., the registered win is **conservative**: the true ratio would be larger, not smaller. λ86's fully independent engine (triangle-fan + Beta integrals, L141–150) corroborates. The registered FINDING's pinned numbers should nonetheless carry the cohort-screen hygiene note (re-test #1) before any broader claim.

### H015 — Comparison key (`hypotheses/H015-comparison-key-order-type.md`)

- Premise read: L103–135 — negative verdict: b = 0/28 (bytes_V 909–3865 vs bytes_region 304–904, 1.86×–7.55× BIGGER); ft_P = 0.
- **PREMISE-INTACT.** Same conservative-direction argument as H014: an undercounted bytes_region baseline makes the "bigger" verdict understated, never overturned; ft_P = 0 observed under the existing machinery cannot be false-negatived by a missing wall (a missing wall removes distinctions, and none were needed).

### H016 — Additive-separability census, folded side (`hypotheses/H016-additive-separability-census.md`)

- Premise read: L130–145 — RESOLVED-BY-FOLD: "0/28 generic cohort nets separable (each with an exact vertex-certified witness …); 414/414 degenerate nets separable, every one collapse-explained."
- **PREMISE-INTACT.** The fold rests on certificate verdicts (the H ≡ 0 biconditional with vertex-certified witnesses), and E4 §6.1 (L639–653) establishes first-hand that this certificate path is mechanically independent of the λ92 defect sites (only `canonical_line`, which errs toward supersets and "never invalidates the certificate", and ground-truth `net_eval` are on the path). The ν spectrum (484/5) is also robust: E4's D-B recompute (L328–335) shows LB_rect|W **never strictly dominated** ‖H‖∞|W/4 on the landed results (0/28 wins, 3 ties), so any hypothetical LB_rect contamination is immaterial to the registered spectrum ratio. The trained side is the active H016B lane — skipped.

### F-D — Arrangement-compiled decision diagrams (FRONTIERS.md L418–584)

- Premise read: L543–584 the dated demotion record — "the path-to-goal test fired … genuine codim-3 sharing coincidences … is EMPTY"; L559–560: "**The 140 skips hide no further finds (union-find adjacency overcounts, exhibited).**"; L578–584 parked sub-questions + "Revival requires NEW EVIDENCE, not re-argument."
- **PREMISE-INTACT — E1 strengthens it.** λ92 now PROVES the demotion record's adjacency claim mechanistically: every skip is an equal-term over-split with "the merged piece … perfectly expressible; nothing is merged away" (E1 §2.3, L147–153; §4.3 "Not a genuine representation boundary"). None of E1–E5 supplies the revival evidence (codim-3 sharing at larger W); E1's strata are codim-1/2 coincidences, dissolving into the already-named degenerate strata. E5 adds nothing F-D's own re-scope (RENTT/TADS, L422–430) didn't already handle.

### F-C — Exact hinge-polynomial expansions (FRONTIERS.md L254–413)

- Premise read: L254 header (FC-P1 landed, P-FC-1 REFUTED; F-D classification folded in); L323–349 the FC-P1 result; L880 FC-P2 landed (K=3 does not span, 28/28 certified); L915 FC-P3 landed.
- **PREMISE-INTACT.** The landed verdicts are certificate-based (separating-measure and cell-wise witness proofs), defect-site-independent by the E4 §6.1 argument; E5 supports F-C's positioning (RRS does "NO degeneracy treatment — their Alg. 1 bisects boundaries naively (coincident/proportional hyperplanes, the λ92 stratum, are never examined)" — degeneracy strata are exactly F-C's folded territory, and RRS's naive bisection is the genre F-C's certificates improve on). The open spanning-family question (K≥4, DM dual-pair forms) is untouched. FC-P4 is the active lane — skipped.

### F-E — Sheaf gluing, direction (b) (FRONTIERS.md L586–650) — **PREMISE-CHANGED (candidate, low confidence)**

- Premise read: L594–602 — "(Q1) ANSWERED NEGATIVELY at this scope: **H¹(X;S_Θ) = 0 on 414/414** including all 101 wall members … Direction (b) closes per the pre-committed falsifier."
- **The candidate premise change:** the closure presumes the sheaf census saw the **complete wall arrangement**. E1 establishes that wall enumeration on coincidence-stratum nets silently misses genuine kink walls (the A≠B face — E1 §2.4, L157–174), and a missing wall removes exactly the kind of boundary data whose gluing obstruction H¹ measures — i.e., on an affected net, H¹ = 0 could partly be an artifact of unseen walls rather than genuine softness. Whether this bites depends on exp-029's wall-enumeration path (not yet read by this lane) and on whether its 414-net universe contains D1-silent nets (never screened). LOW confidence: the universe is a designed ν-family (not the random LCG stream), and exp-029 may enumerate walls via a tropics-side path to which the defect does not apply.
- **Cheapest informative re-test (CANDIDATE, two steps):** (1) READ-ONLY (minutes): trace exp-029's wall/cell enumeration path against the λ92 defect sites (reps.py:185–188 one-bit filter, :198 `_hamming1_pairs`, :96–101 sign-not-scale) — if it never touches reps.build's adjacency, the closure stands and this verdict downgrades to PREMISE-INTACT; (2) if it does, run the λ92 parameter-level detectors over the exp-029 universe (seconds) and, on any hit, re-run the H¹ computation for the affected nets post-repair.

### Frontier-probe directories (step 5 sweep)

- `knowledge/frontiers/FC/` (scout + FC-P2/P3/P4 preregs): no PARKED/DEFERRED entries (grep); FC-P2/P3 landed (FRONTIERS L880, L915), FC-P4 active (skipped).
- `knowledge/frontiers/FE/` (scout + FE-P1/P2 preregs): no PARKED/DEFERRED entries; FE-P1/P2/P3 all executed; direction (b) closure treated above.
- `knowledge/frontiers/FG/`: FG-P1/P1b landed (FRONTIERS L700–713); H002/H006 park notes at FRONTIERS L777/L801 mirror the H-records (covered above). **Candidate note:** FG-P1b's struct_key column derives from the same reps.build region JSON family as func_key — its integrity at the coincidence strata should ride along with E2's sweep (fold into re-test #3's JOIN; no separate lane).

## Summary for the orchestrator

**PREMISE-CHANGED count: 3.**

1. **H005** (managed): the storage-leg obituary's evidential basis (exp-039 func_key = 0.8677) is stratum-provisional per E1 §3.4/§4.2; E2's D018 note already pre-registers the a-fortiori update path — the only new action is an interim cheap sensitivity bound + extending the integrity question to the struct_key column (FG-P1b's surviving leg).
2. **H011** (mild): the motivating "pocket is rare" prior (8.5%/8.4% censuses) rides reps.build wall sets that were never λ92-screened; the unbiased census's own 4 AssertionError skips are λ92-stratum nets. Conditionality structure unaffected.
3. **F-E direction (b)** (candidate, low confidence): the H¹=0 closure presumes complete wall data; unresolved until exp-029's wall path is checked against the λ92 defect sites. Most likely downgrades to intact on the read-only check.

Everything else: PREMISE-INTACT, with E1 repeatedly acting as a *strengthening* force (F-D's "skips hide no finds" now proven; H014/H015's negative/storage numbers conservative in the claim direction; E4 item 6 pre-certifying exp-042's cohort) and E5 uniformly confirming novelty positions (adjacent-extraction only, no canonicality/keys/degeneracy/walls — no parked record's novelty premise moved).

### Top 3 re-tests ranked by expected information per cost (all CANDIDATE; none proposed as state changes)

1. **The shared 28-net exp-038 cohort λ92 detector screen** — parameter-level exact tests (proportionality classes among W2 rows; the W1=I pin already excludes the D2a/P2 majority face), seconds of compute, zero new machinery. Decides at once: H003's ground-truth wall counts, H004's cohort hygiene, H006's preserved measurements, H013's (dormant) wall leg, H014's and H015's pinned byte baselines, and H011's rarity prior. Seven records, one seconds-scale probe — the highest information-per-cost item on the board. (The 24-net unbiased cohort can ride the same script.)
2. **exp-029 wall-path dependency audit + detector screen on its 414-net universe** — step 1 is pure read-only code tracing (minutes) against the three λ92 defect sites; step 2 (only if step 1 implicates reps.build) is the same seconds-scale detector screen. Resolves the only LOW-confidence premise-change candidate (F-E direction (b)'s H¹=0 closure) either way.
3. **H005 obituary sensitivity bound + struct-key integrity rider** — pencil-and-paper arithmetic bounding the maximal entropy shift of H(func)/H(par) = 0.8677 from ≤350 contaminated func_keys (+140 nulls), optionally a seconds-scale JOIN re-computing the ratio excluding the nulls; plus a one-line read-only check of whether FG-P1b's struct_key derivation touches the defect sites. Closes the one managed premise-change whose registered number is quoted as the family's obituary, without waiting for the (already-gated) heavy sweep.

*End of report.*

---

# ORCHESTRATOR ADJUDICATION (dated 2026-11-21 late; every re-test run
# first-hand this session; the lane's verdicts below are now ADJUDICATED)

## Re-test #1 (shared detector screen) — DONE, splits the shared caveat

- **28-net biased cohort (exp-038 stream, W1=I)**: 0/28 flagged by the
  generalized λ92 detectors (level-1 coincidences impossible under
  W1=I — verified from fc1.random_net; level-2 proportional-distinct
  pairs: NONE). All seven consumer records (H003, H004, H006, H011
  biased leg, H013, H014, H015) are certified clean — stronger than the
  earlier 17×17 grid check (which was resolution-bound; the detector
  screen is exact by the λ92 §2.5 sufficient-simple condition).
- **24-net unbiased udeep cohort (seed 20261121, zero biases)**:
  18/20 survivors flagged; **8 with A≠B class lines NOT in walls;
  3/20 with CERTIFIED actual misroutes on the census's own [−2,2]²
  box at step 1/4 (net 5: 6 fails; net 6: 140; net 10: 36)** — the
  labels were route-derived (rep["table"]/rep["terms"]), so those
  nets' wall counts AND labels are uncertifiable. H011's "mild"
  verdict UPGRADES to CONFIRMED premise-change on the unbiased leg;
  H008's DATED MEASUREMENT note gets a dated correction rider
  (written this session). 5 more survivors sub-grid-ambiguous
  (PROVISIONAL pending R1+R3).
- exp-042's BAR-3 verified SELF-CONTAINED (the run's own random
  control on the certified-clean 45-net cohort) — the in-flight run
  is unaffected.

## Re-test #2 (exp-029 path audit) — DONE, F-E (b) → PREMISE INTACT (certified)

- The H¹ census's cell complex is TROPICS-fed (masked_forms_direct +
  subset_cells + certified_box — the correct gluing machinery;
  run_exp029.py l.245-265 first-hand), NOT reps.build.
- The perturbation-locality half DOES use reps.build (l.654-655) —
  but the FULL 414-net universe screens clean first-hand: all 408
  ν-family members build OK, **0 grid fails on [−2,2]² step 1/4**,
  and the A≠B class line (x₂=0 at parent (0,1), present for every
  ν ≠ −1 member) is STRUCTURALLY RESCUED (it coincides with the
  level-1 unit's own kink line, which fires as a one-bit wall) —
  the class line is in every wall set; plus the 6 designed nets
  (D1, D1p, D2, D3, D4, D5): 0 fails, zero exposed configs.
  The lane's LOW-confidence candidate verdict is RESOLVED: intact,
  now with a first-hand certificate covering the entire universe.

## Re-test #3 (H005 sensitivity bound) — DONE, the obituary STANDS with exact margins

Pencil bound (exact arithmetic, worst-case over C ≤ 350 corrupt keys
among N = 9,860 survivors):
- Inflation direction (corrupt keys are distinct garbage classes that
  correction merges back): each corrupt singleton merging into a
  singleton class changes H by 2/N bits; C = 350 gives
  |ΔH| ≤ 350·(2/9860) ≈ **0.071 bits**. Merges into larger classes
  are strictly smaller.
- Paranoid deflation direction (ALL corrupt keys byte-collide into
  one class of mass 350/N, then scatter to 350 distinct true keys):
  |ΔH| ≤ (350/N)·[log2(350)] ≈ 0.0355·8.45 ≈ **0.300 bits** — requires
  350 distinct-parameter nets to emit byte-identical corrupt region
  JSONs (sha-level collision across distinct serializations:
  negligible; noted, not assumed away).
- Verdict: the adjudicated bounds [0.850, 0.877] survive ANY
  correction with margin (worst paranoid case H_true ≥ 0.850−0.30 =
  0.55 > 0.5; realistic case ≥ 0.78). The D018 a-fortiori note is
  now EXACT, not just directional. (The 140 post-repair new-builder
  keys change the distribution's support — handled by the already-
  registered post-sweep H recomputation, not this bound.)
- struct_key leg: struct_key = sha(e22.struct_key(e15.structure(net)))
  derives from the e3/e4 DADD machinery (deep_path_data), NOT reps.build
  (first-hand: exp-015 run l.87 + exp-007 l.39) — the λ92 defect sites
  are untouched. NEW CANDIDATE question registered (not a rider): does
  the DADD machinery have its OWN coincidence-stratum behavior? No
  current evidence; cheap post-repair probe = detector-flagged stream
  nets cross-checked DADD-terms vs tropics.

## Additional catch feeding the repair lane

udeep net 0's built region contains a literal **(0,0,0) wall tuple**
(always-true no-op constraint) — the λ97 repair's §2.3 line_norm
dedup key would divide by zero on it. Dated addendum added to the
staged λ97 prompt (degenerate (a,b)=(0,0) tuples excluded from the
key space, left in stored tuples, + a battery case).

## Final adjudicated verdict table (supersedes the lane's provisional one)

| Record | Lane verdict | ADJUDICATED verdict |
|---|---|---|
| H005 | PREMISE-CHANGED (managed) | CONFIRMED managed — bound now exact (±0.071 realistic / ±0.30 paranoid), sweep-gated recompute stands |
| H011 | PREMISE-CHANGED (mild) | CONFIRMED — unbiased leg corrupt-in-part (3/20 certified), biased leg certified CLEAN; riders written |
| F-E (b) | PREMISE-CHANGED (candidate, LOW conf.) | **RETRACTED — PREMISE INTACT** (414/414 first-hand clean certificate; H¹ tropics-fed; locality half on clean wall sets) |

Post-repair queue additions (seconds-scale, after the R1+R3 landing):
the udeep 24-net re-census (pinned stream) + the DADD-vs-tropics
coincidence cross-check on detector-flagged stream nets.
