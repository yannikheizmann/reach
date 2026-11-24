# NOTE-3 — The wall-carrier law, with its scoped-novelty boundaries

**Consolidated mathematical note. Composed 2026-11-22.**
**Audience: an outside mathematician/ML researcher with no access to this project's internal machinery.** Every load-bearing number carries an exact repository path. Session-internal coinage is expanded on first use.

---

## 0. Abstract (plain language)

A ReLU network computes a piecewise-linear function, and the same function can be encoded by many different parameter settings — the encoding is redundant, and at certain special parameter values the network's internal "shape description" (how it cuts input space into linear pieces, and which neurons are live) changes abruptly. We call those values **parameter walls**: degeneracies in *how parameters encode the function*, not (usually) changes in the function itself.

The **wall-carrier law** says that walls are not diffuse: each wall is hosted — *carried* — by an identifiable individual unit or parameter, whose own geometric degeneracy (its cut-line leaving the region of interest, two lines becoming parallel, a bounding box blowing up) can be written down in advance as a closed-form list of candidate values. We machine-verified on a 30-network toy cohort, in three sweep directions, that *every* observed structural jump sits exactly at one of the predicted carrier events (202/202, 154/154, 118/118 — zero unexplained walls).

Two adjacent corollaries were later deflated, honestly: (i) a trained-cohort "one-seed concentration" reading deflates to placement chance (p = 1/9); (ii) the count of trained nets sharing a rare arithmetic carrier value is only marginally surprising (exact P(X≥2) ≈ 0.0283). The core law is untouched by these; its honest strength is stated in §3–§6.

---

## 1. What goal this serves

**Interpretability first, at toy scale.** The law is a unit-level attribution statement: it tells you *which single neuron or parameter* is responsible for *which* structural degeneracy of the representation. Degeneracies of the encoding become attributable, predictable, and enumerable in closed form.

**Compute/storage second, at census scale only.** The exact-representation bookkeeping (walls as jump loci of the canonical structure) feeds the programme's exact-compilation line. **Trained-scale efficiency is explicitly NOT claimed**: the trained-net census (exp-024, adjudicated 2026-11-20) *falsified* the hopes that training keeps wall counts small (H-A: 6/4/6 falsifiers at W≥6/6/8 across 3 architectures) or that the exact representation beats parameter storage after training (H-B: trained storage win-fraction 0.278 < 0.50) — `knowledge/FRONTIERS.md`, exp-024 row (line 960).

**Scale, honestly:** 2-input ReLU nets of architecture [2,2,2,1] (2+2 hidden ReLU units, 1 output); a 30-net pinned-LCG generic cohort (exp-034/035/036) plus a 24-net trained cohort (the arithmetic corollary, §3.3). A toy universe chosen because both sides — the function and its canonical structure — are exactly machine-computable there.

---

## 2. Definitions from scratch

### 2.1 ReLU network and its canonical structure
A ReLU net is an alternating composition of affine maps and coordinate-wise max(·,0). On each cell of a polyhedral partition of input space the function is affine; the exact *representation* is the partition plus the per-cell affine pieces. The project's **canonical type** (the observable used throughout) is the implementation-independent version of that representation: the exact cell partition of a fixed box, with pieces merged when their affine maps are equal ("equal-law merging"), plus the live/dead status of the second-layer masks, computed in exact rational arithmetic. Two parameter settings realizing the same function have the same canonical type: a fingerprint of the *encoding*, not just the input–output map.

### 2.2 Parameter wall
A **parameter wall** is a value of a swept parameter θ at which the canonical type jumps as θ varies (typically with the forward function held fixed along the sweep). Plain picture: turn a single knob; the network's blueprint keeps its shape for a while and then *snaps* at specific knob positions. A wall is **side-type** if the at-wall canonical key equals one of the two flanking keys, and **wall-only** if it equals neither — the type at the wall is genuinely new (at-wall keys are wall-*type*-dependent; λ71 item (iv), `audits/critique-l71-f351-wall-carrier-w11.md`).

### 2.3 Wall taxonomy, part 1: the four-type locus (a theorem at d = 2)
For 2-input depth-2 nets, walls of the structural class provably lie in an explicit **four-type locus** Λ = Λ_zero ∪ Λ_pair ∪ Λ_conc ∪ Λ_term — zero constraint forms; proportional ("squeezing") form pairs; concurrent line triples (box lines included); terminal equalities. **Theorem 1 (walls ⊆ Λ; the class is constant off Λ) is PROVED at d = 2**, with the d>2 generalization a recorded proof architecture, not a theorem: `math/notes/M007-wall-taxonomy.md` §4 (with the Λ-closedness repair history at §11(7)); status summary at `knowledge/open-questions.md` lines 23–32.

### 2.4 Wall taxonomy, part 2: carrier events E1–E4 (the law's working taxonomy)
When one parameter is swept, Theorem 1's abstract classes specialize to a finite, closed-form **carrier-event taxonomy** — candidate wall values computable in advance from the net's weights (`experiments/exp-035-w11-wall-carrier/README.md` §finding; `audits/critique-l71-f351-wall-carrier-w11.md` item (i)):

- **E1 — presence exits.** The swept unit's kink line leaves the small box [−2,2]². In the w₁₁ direction with pinned identity W1: the u₁ kink line x₁ = −b₁₀/w exits iff |b₁₀| = 2|w|, i.e. **w = ±b₁₀/2** — two candidate values, closed form.
- **E2 — masked z-line geometry.** Each second-layer unit's masked constraint line (the "z_j-line") crosses a box corner, an edge, or another z-line on the boundary; all candidate values are affine or strictly 1/w in the swept parameter, hence rational and enumerable.
- **E2′ — parallelism/row degeneracy**, concentrating at w = 0 (calm in-cohort: always co-located with E4 there).
- **E3 — row-combination coincidences.** The coded E3 equation proved to be *pure over-prediction* (286 in-range values, all calm; the true coincidence condition also concentrates at w = 0) — harmless, since over-prediction cannot hide a wall (λ71 item (i) + Questions/1).
- **E4 — certified-box blow-up** (new class, discovered in exp-035). At w = 0 exactly, the certified bounding box degenerates: **M(w) ≈ b₁₀/|w|** blows up structurally. This produces the cohort's only wall-only points (30/30 nets).

### 2.5 Carrier
The **carrier** of a wall is the individual unit or parameter whose own degeneracy event hosts it: an E1 wall is carried by the swept unit u₁ (its kink line exiting the box flips its presence bit); an E2 wall by the second-layer unit j whose z_j-line geometry changes; an E4 wall by the swept parameter itself (w₁₁ = 0), whose certified box blows up. The law (§3) says the carrier list is *predictive*: enumerate the carriers' events, and you have enumerated all walls.

### 2.6 One-seed placement (trained-cohort corollary vocabulary)
The 24-net trained cohort (families of sibling seeds: same task and architecture, different random seeds) was censused for exact rational **zero-sum coincidences** — full-matrix sums of ≥2 parameter-grid entries adding to exactly 0 (the "T = 15" discovery: fold-a0-s0 with 9, xor4-a0-s1 with 6; `knowledge/FRONTIERS.md` line 939). All of a family's coincidences landed on a single seed (fold-a0: 9/0/0 on seed 1200; xor4-a0: 0/6/0 on seed 1101). **One-seed placement** names the question: is it surprising that the structure sits on one particular seed? The exchangeable unit is the *orbit* (a set of co-determined orderings of one coincidence; sizes {3,6} structurally — the S3 orbit-divisibility lemma, λ223).

### 2.7 Carrier count (trained-cohort corollary vocabulary)
A distinct, arithmetic-layer sense of "carrier": a net *carries* the rare rational value 123/256 if that value appears in one of its parameter grids. The **carrier count** is how many of the 24 trained nets carry it: exactly **x = 2 of 24** (fold-a0-s0 via grid_W2; xor4-a0-s1 via grid_w3) — `audits/lambda228-carrier-significance/report.md` §1.1; `knowledge/FRONTIERS.md` line 951 (λ220). The two senses of "carrier" (unit-level geometric host in the law; value-level arithmetic host in the corollary) are related by theme only; §3.3's deflations concern the corollary.

---

## 3. The law, with its honest status

### 3.1 Statement
**Wall–Carrier Law.** Fix a net and a one-parameter sweep with the forward function held constant. Then (a) every jump of the canonical type sits *exactly at* a predicted carrier event from the closed-form E-taxonomy, and (b) every canonical component that changes at the wall is *attached to* the carrier's event (the union law: jumps are unions of carrier-attached components).

### 3.2 Status labels
- **Skeleton (where walls can live): PROVED at d = 2** — M007 Theorem 1 (walls ⊆ the four-type locus Λ; the class is constant off Λ): `math/notes/M007-wall-taxonomy.md` §4. The general-d extension is a recorded proof architecture, not a theorem (`math/notes/M008-wall-law-general-d.md`).
- **The carrier law itself: MACHINE-VERIFIED-ON-CORPUS, not proved in general.** Registered evidence, all exact-rational, all second-hand-audited:

  | Surface | Direction / family | Result | Source |
  |---|---|---|---|
  | exp-035 (30-net cohort) | w₁₁ rotation | **202/202** intervals resolved; **K1 = 0** (no wall off the predicted list); 142 side-type + 60 wall-only instances; 580/752 predicted events calm (shadowing heavy) | `audits/critique-l71-f351-wall-carrier-w11.md` items (i),(ii),(v) |
  | exp-034 (30-net cohort) | b₁ translation | **154/154** resolved; walls all at E1/E2 linear-in-b₁ events | `knowledge/FRONTIERS.md` line 991 |
  | exp-036 (30-net cohort) | outw[0] output weight | **118/118** resolved, **0 K1 + 0 K2** (first fully clean direction); off-grid wall-only points proved scan-invisible → augmented grid mandatory | `knowledge/FRONTIERS.md` line 993 |
  | exp-030 (designed family) | δ-moves | walls = carrier box-events: **44/44**; carriers **680/680**; 48/48 | `knowledge/FRONTIERS.md` line 989 |
  | exp-031 (union law) | — | per-point unions byte-identical, independently re-executed **144/144**, K1–K4 zero | `knowledge/FRONTIERS.md` line 989 |

- **Second-hand audit of the flagship direction (λ71, UNIT 90, 2026-11-20): 5/5 VERIFIED** — `audits/critique-l71-f351-wall-carrier-w11.md` (verdict summary): the E-taxonomy re-derived from first principles with an adversarial missing-class hunt (a dense 4×-resolution rescan at step 1/64 over all 30 nets: **202/202 change points at predicted events, zero at unpredicted w**); the 30-net scan independently re-run with **zero discrepancies** (`audits/scratch-l71/s2_replicate.py`, `audits/scratch-l71/s2_output.txt`); the E4 adjudication re-executed with the anti-rescue boundary machine-verified 30/30 and the superset law 30/30; the corrected attachment map independently re-adjudicated 202/202 (`audits/scratch-l71/s5_readjudicate.py`).
- **CONJECTURED beyond:** the general statement across architectures, depths, and generic (non-identity) first-layer weights is not claimed; see §6.

### 3.3 DATED corollary corrections — the honest deflation history
These concern the **trained-cohort arithmetic corollary** (§2.6–2.7), an adjacent surface of the same degeneracy programme. They are part of the law's honest scope, recorded exactly as the machine records state them.

- **2026-11-20/21 (λ216, wave 16): the T = 15 headline deflates to grid-chance.** At the per-net grid-uniform null (10,000 exact draws/net), xor4's 6 sits *below* its null p95 of 9 (the pre-registered falsifier fired); fold's 9 sits in the pre-declared open middle band. Surviving: **LEG-1**, the one-seed concentration facts, byte-exact. `knowledge/FRONTIERS.md` line 949.
- **2026-11-20 (λ220, wave 17): the independence framing downgrades.** The two hit nets' mechanisms draw on the *same rare ingredient* 123/256 — shared-ingredient-rare stands (the value is carried by exactly the two hit nets of 24); the significance question was explicitly left unregistered. `knowledge/FRONTIERS.md` line 951.
- **2026-11-22 (λ227, wave 18): the one-seed placement layer DEFLATES TO PLACEMENT CHANCE.** At orbit granularity (the registered exchangeable unit): **p_fold = 3·(1/3)³ = 1/9** (chance-level; ≥ 1/20 by 2.22×); **p_xor4 = 1 — single-orbit vacuity** (a 1-orbit family necessarily concentrates: zero concentration evidence). The robustness leg agrees (grid-null concentration rates q_fold = 40740947333/250000000000 ≈ 0.163, q_xor4 = 12571389677/50000000000 ≈ 0.251, both ≥ 1/20). Three independent exact derivations byte-agree (lane run, orchestrator recomputation, pre-firing critic). `audits/lambda227-placement-calibration/report.md` §2 + adjudication layer; `knowledge/FRONTIERS.md` line 954. **Survives:** the concentration *facts* stand byte-exact (fold-a0 9/0/0 on seed 1200; xor4-a0 0/6/0 on seed 1101). **Deflates:** the *surprise reading* — LEG-1's "survives-the-deflation" gloss is corrected. **Still open:** the *precondition-seed-residual* question (why only one seed per family carries the arithmetic preconditions), gated on training-dynamics surfaces, never a census.
- **2026-11-22 (λ228, wave 18): the carrier-count significance is MARGINAL.** Under the per-net-uniform lattice null, with the 24 frozen per-net probabilities P_i (Σ P_i ≈ 0.2656540344, exact Fraction), the exact heterogeneous Poisson-binomial gives

  > **P(X ≥ 2) = 65231895830403128348308915247841381518442925620716476192540523958214167601 / 2303755466204261080946355558322967406384182145857756320040449591581081600000 ≈ 0.02831546003356043**

  — inside the frozen marginal band [1/100, 1/20): the observed count x = 2 of 24 is *neither* surprising *nor* cleanly plausible. Registered "never a verdict beyond the value." The look-elsewhere selection (123/256 was *chosen* as the co-carried value) is declared and deliberately unaccounted (the value-universe denominator was never computed). Three independent exact derivations byte-agree (DP convolution, closed form, orchestrator's DP). `audits/lambda228-carrier-significance/report.md` §1.2–§1.4 + adjudication layer; `knowledge/FRONTIERS.md` line 955.

**Net honest position:** the geometric carrier law (§3.1–3.2) stands at machine-verified strength in its registered universes; the trained-cohort *statistical* story around carriers has been deflated twice — to placement-chance (λ227) and to marginality (λ228) — with the exact arithmetic mechanics (λ214's Lemma-F forcing stratum, `knowledge/FRONTIERS.md` line 947) and the byte-exact facts intact, but no residual headline-surprise claim.

---

## 4. Worked example: a smallest net exhibiting a carried wall

The cohort's nets are already minimal: [2,2,2,1], first layer pinned to the identity (u₁ kink line vertical, u₂ kink line horizontal), random W2/b₂/outw, b₁₀ ≠ 0 on all 30 nets. Sweep w = w₁₁ over [−6,6].

**An E1 wall carried by unit u₁.** The u₁ kink line sits at x₁ = −b₁₀/w. As w rotates toward 0 the line sweeps across the small box [−2,2]² and exits exactly when |b₁₀| = 2|w| — the two closed-form values **w = ±b₁₀/2** (specializing the recorded formula: with b₁₀ = 1, walls at w = ±1/2). At those w, u₁'s region-of-interest presence flips, and with it the canonical type: a wall *carried by the single unit u₁*, at a value predictable from b₁₀ alone (λ71 item (i)).

**The E4 wall-only point carried by the parameter itself.** At w = 0 exactly, the certified bounding box degenerates — its size behaves as M(w) ≈ b₁₀/|w|. Recorded instance (net 30): **M(0) = 46/15 vs M(±ε) = 82313246/15** — five orders of magnitude (λ71 item (iii)). The at-0 canonical key differs from *both* flanking keys (wall-only, 30/30 nets); the corrected E4 attachment map applies at exactly the 60 wall-instances (30 nets × 2 intervals) and is provably inert away from w = 0 (no non-zero-interval mechanism on any of the 202 intervals contains a surviving part).

**What the law buys here:** before running anything, the E-list predicts all wall candidates; the dense 1/64 hunt then found 202/202 change points at predicted events and **no wall at any unpredicted w** (`audits/scratch-l71/s4_dense.py`, `audits/scratch-l71/s4_output.txt`).

---

## 5. Nearest prior work: the §29 scoped-novelty boundaries

The programme runs adversarial novelty scans (§29 of its frontiers protocol) before registering findings; the wall-carrier claim was scanned twice (initial C4 pass and a dedicated deeper pass), verdict **scoped-novel** both times, with the boundary recorded as exact deltas. Sources: `knowledge/frontiers/NOVELTY-SCAN-LOG.md` lines 59–66 (C4) and 157–173 (C4-deep pass 2); `audits/novelty-reaudit-2026-11-20.md`, Claim 4 (lines 275–327).

1. **Grigsby, Lindsey, Rolnick — "Hidden Symmetries of ReLU Networks" (ICML 2023, arXiv:2306.06179).** Parameter-space degeneracy as symmetry/fiber structure of the parameter–function map (per-neuron scaling/permutation actions, functional dimension). **Exact delta:** no wall taxonomy of *where the canonical structural type of the representation jumps*, no carrier-event laws, no shadowing statistics; their genericity machinery is complementary (they work in the generic regime; walls are precisely the non-generic loci).
2. **The loss-landscape degeneracy line: Cooper 2018; "Using Degeneracy in the Loss Landscape for Mechanistic Interpretability" (arXiv:2405.10927); Zhao, Walters, Yu — "Symmetry in Neural Network Parameter Spaces" (survey, arXiv:2506.13018).** **Exact delta:** degeneracy there means free directions/manifolds of the loss landscape; nobody gives codim-1 loci where a canonical representation's type changes with a predictive carrier law (our E1/E2/E4 events at 154/154 and 202/202).
3. **Nurisso, Leroy, (Petri,) Vaccarino — "Topological obstruction to the training of shallow ReLU networks" (NeurIPS 2024) + "Topology and geometry of the learning space of ReLU networks" (ICLR 2026).** **Exact delta:** training-geometry singularities (conserved quantities, invariant hyperquadrics, learning-space connectedness), not representation-canonical-type jump laws; a different observable.
4. **Deeper-scan additions (pass 2): Brandenburg–Loho–Montúfar (arXiv:2403.11871) — parameter-space subdivisions by decision-boundary combinatorial type and dichotomy fans; Patel–Montúfar (ICML 2025) — local complexity *averaged* over parameter perturbations; "The Symmetries of Three-Layer ReLU Networks" (2026) — the generic-regime symmetry line continued.** **Exact delta:** all four query batches across the adjacent space (C4 initial, F-33.1, C4-deep, F-29.6) converge on genericity/symmetry/averaging; **no codim-1 canonical-type-jump locus law with a predictive carrier attachment was found anywhere.** The scan obligation is discharged at this depth with an automatic re-trigger cadence (`knowledge/frontiers/NOVELTY-SCAN-LOG.md` lines 157–173, 246–249).

**The unclaimed delta, stated once:** the parameter-space *carrier attachment* — jumps = unions of components attached to enumerable closed-form carrier events — with byte-identity at census scale, in exact rational arithmetic, as a law about the representation at fixed function.

---

## 6. Honest scope and limitations

1. **Cohort-structural, not universal.** The λ71 taxonomy-completeness derivation uses the pinned identity first layer (w₁₂ = 0); the generic-W1 universe is *not* covered by that audit (the code's w₁₂ ≠ 0 enumeration was verified only at w₁₂ = 0; λ71 Questions/2). A generic-W1 experiment needs its own taxonomy derivation.
2. **Toy scale.** [2,2,2,1], 2-input; sweeps in registered ranges (|b₁| ≤ 12; w ∈ [−6,6]). No claim at width, depth, or realistic data scale.
3. **Resolution limits, analytically discharged.** The 1/64 dense hunt cannot exclude wall *pairs* closer than 1/64 in one calm sub-interval; the analytic completeness argument (all events rational, families enumerated) is primary, the scan secondary (λ71 Questions/3). Separately, exp-036 proved some off-grid wall-only points are *scan-invisible* to equal-flanking-key grids (irrational quadratic roots), mandating an augmented grid before reuse (`knowledge/FRONTIERS.md` line 993).
4. **Taxonomy caveats recorded by the auditor.** The coded E3 class is pure over-prediction (never fired, harmless); E2′ is in-cohort always co-located with E4, so "E2′ calm in-cohort" is a co-located claim by construction (λ71 item (v)); the E4 corrected map is broader than the observed phenomenon needs, but the breadth is mechanism-derived and provably inert away from w = 0 in this run (λ71 item (iii)).
5. **The forward function is constant along the sweeps** — the law is about the *representation/encoding*, never about function changes.
6. **The trained-cohort statistical layer is deflated** (§3.3): no headline-surprise claim survives λ216/λ227/λ228 at this sample; all readings carry the λ187 AT-THIS-SAMPLE rider (the frozen 24-net cohort and its sibling-seed structure — never a corpus-general claim). The precondition-seed-residual question remains open, gated on training-dynamics surfaces.
7. **Trained-scale efficiency NOT claimed** (§1; exp-024 H-A/H-B falsified).
8. **Machine-verified, not proved, beyond d = 2.** Only the four-type-locus skeleton is a theorem, and only at d = 2; the E-taxonomy carrier law is corpus-verified in the registered universes.

---

## 7. Artifact appendix (exact paths)

**Primary audit (flagship direction, λ71 / finding 351):**
- `audits/critique-l71-f351-wall-carrier-w11.md` — the full second-hand adjudication: taxonomy re-derivation, 30-net replication (202/202, K1 = 0, 14 K2), E4 adjudication, wall-only semantics, calm counts 580/752.
- `audits/scratch-l71/` — machine-evidence scripts + verbatim outputs: `s1_invariants.py`, `s2_replicate.py` (+`s2_output.txt`), `s3_adjudication.py` (+`s3_output.txt`), `s4_dense.py` (+`s4_output.txt`, the 1/64 dense hunt), `s5_readjudicate.py`, `common.py`.

**The registered experiment:**
- `experiments/exp-035-w11-wall-carrier/` — README.md (the F-35.1 statement + E1–E4 taxonomy), run_exp035.py, results-e035.json, adjudication_exp035.py, adjudication-e035.json, run-output.txt, adjudication-output.txt; prereg `knowledge/frontiers/FB/PREREGISTRATION-FB-P5.md`.

**Proof skeleton:**
- `math/notes/M007-wall-taxonomy.md` — Theorem 1 (walls ⊆ four-type locus Λ), PROVED at d = 2, with erratum/repair trail; `math/notes/M008-wall-law-general-d.md` — the d>2 generalization architecture (not a theorem).

**Novelty boundaries (§29 scans):**
- `knowledge/frontiers/NOVELTY-SCAN-LOG.md` — C4 line (59–66), C4-deep pass-2 line (157–173), discharge note (246–249).
- `audits/novelty-reaudit-2026-11-20.md` — Claim 4 (lines 275–327): three nearest works + exact deltas.

**Deflation records (dated corollary corrections):**
- `audits/lambda227-placement-calibration/report.md` — one-seed placement calibration: p_fold = 1/9, p_xor4 = 1 (single-orbit vacuity), robustness q-values, orchestrator adjudication (2026-11-22); machine record `results-l227.json`.
- `audits/lambda228-carrier-significance/report.md` — carrier-count significance: exact P(X ≥ 2) ≈ 0.02831546003356043, marginal band, look-elsewhere rider, orchestrator adjudication (2026-11-22); machine record `results-l228.json`.

**Programme context rows:**
- `knowledge/FRONTIERS.md` — F-A strand header (line 187) and Claim-A row (line 58); wall-law/carrier rows (989–993); exp-024 trained-census row (960); arithmetic-census → deflation rows (939, 947, 949, 951, 954, 955 — λ204, λ214, λ216, λ220, λ227, λ228).
- `knowledge/open-questions.md` — wall-inventory status (lines 23–32).

*Corrections to this note: by dated layers only. All readings carry the AT-THIS-SAMPLE rider of their source records.*
