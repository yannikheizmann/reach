# NOTE-6 — The trained-scale boundary: what exp-024 falsified about exact representations of trained networks

**Consolidated mathematical note. Composed 2026-11-22.**
**Audience: an outside mathematician/ML researcher with no access to this project's internal machinery.** Every load-bearing number carries an exact repository path. Session-internal coinage is expanded on first use.

---

## 0. Abstract (plain language)

A neural network built from rectified-linear (ReLU) units computes a piecewise-flat function: flat on each cell of a partition of input space, with sharp creases along cell boundaries. This research programme studies whether the crease pattern itself can serve as a second, *canonical* form of the network — computed exactly, in rational arithmetic, and determined by the function rather than by the particular parameter values, so that any two networks computing the same function yield the identical object. That promise matters practically only if the crease pattern is small. This note consolidates the pre-registered experiment that asked whether *training* makes it small: a census of 36 small, exactly-converted, trained networks plus 9 random controls, with hypotheses and numeric pass/fail thresholds frozen in writing before any run. The answer is no. Trained networks carry too many creases for the canonical form to beat the original parameter encoding: the evaluation-cost hypothesis failed on all three architectures tested (falsifier counts 6, 4, 6 against thresholds of 6, 6, 8 walls), and the storage hypothesis failed — only 10 of 36 trained networks (27.8%) stored smaller than their parameters. The programme's scope was amended accordingly: exact forms are pursued as interpretability and boundary theory, not as an efficiency route.

---

## 1. What goal this serves

This note answers the **COMPUTE/STORAGE question at trained scale, negatively**: for the programme's exact representation, training at this scale does *not* deliver the sparsity that would make the representation cheaper than the network itself (hypotheses H-A and H-B, both falsified). The **interpretability leg survives**, and the programme's binding scope amendment restates it: the walls programme continues as (i) interpretability/canonicity theory and (ii) *the boundary theory of when exactness is cheap* — never inference efficiency at trained scale (`GOAL.md` §27, lines 575–612; `knowledge/FRONTIERS.md` dated layer lines 26–34 and the F-A line-of-sight entry, lines 119–132).

---

## 2. Definitions from scratch

### 2.1 ReLU network, cells, and the function's walls
A ReLU net is an alternating composition of affine maps and coordinate-wise max(·, 0). Its output function f is piecewise affine: input space is cut by finitely many affine lines (in the 2-input case) into convex cells, and f is affine on each cell. The **walls of the function** — the object counted as W in the census — are the *required crease lines*: the set of affine lines that each contain at least one shared boundary face between two adjacent cells with *different* affine pieces, canonicalized so that one geometric line counts once (orientation flip identified), minimal in the sense that dropping any line merges two pieces and no other line is required (`experiments/exp-018-exact-rep-efficiency/README.md` §2.2, lines 87–101).

### 2.2 Parameter wall (a degeneracy value of the parameter encoding)
The parameter encoding of a ReLU architecture is massively redundant: many parameter values compute the same function. Fix an architecture and record, for each parameter value θ, the **structure class** K(θ) — the combinatorial data of the induced cell partition (region dimensions, which patterns are full-dimensional, the partition of full-dimensional cells by equality of their affine pieces). A **parameter wall** is a parameter value at which K is *not locally constant* (`math/notes/M007-wall-taxonomy.md` §1, line 77: "A wall is a point where K is not locally constant"). Along any algebraic curve through parameter space, K is piecewise constant with finitely many walls (Proposition 0, proved, same note §2, lines 79–97).

*One picture.* The registered toy instance: the [2, 2, 1, 1] net f = σ(σ(x₁) + σ(x₂) − 1) (σ = ReLU) has **five** function walls in the plane — the lines x₁ = 0, x₂ = 0, x₁ = 1, x₂ = 1, and x₁ + x₂ = 1 (`experiments/exp-024-trained-net-scale-probe/README.md` §0, dated correction of 2026-11-19, lines 21–27). Deform the parameters slightly and this five-line skeleton persists unchanged; only at special, degenerate parameter coincidences (lines merging, a unit going permanently dead on the box, a terminal piece-equality appearing) does the skeleton's combinatorics jump. Those coincidence values are the parameter walls. *Keep the two registers distinct:* parameter walls live in parameter space (the degeneracy theory, NOTE-3 and M007); the census below counts the function-side crease lines W at one fixed parameter value. The two are linked — the parameter-wall machinery is what computes the function-side partition exactly — but W is a count of lines in *input* space.

### 2.3 The canonical exact representation (REGION)
The **canonical exact representation** of a net is a self-contained encoding of its function, computed in exact rational arithmetic (every coefficient an exact Fraction) on a *certified box* — a bounding box proven to contain the full wall structure:

- **Pieces (P):** the connected components of live cells *glued* when their affine terms are equal; each piece carries its affine term (a, b), f = a·x + b on the piece (`experiments/exp-018-exact-rep-efficiency/README.md` §2.2, lines 81–86).
- **Walls (W):** the minimal crease-line set of §2.1.
- **Routing table:** a dense 2^W-entry table mapping each wall-side sign pattern to its piece id (lines 102–106).

Given the representation, the net can be discarded: f(x) is computed exactly for all x (line 119–121). Its **canonicity** — the surviving interpretability claim — is that it is determined by the *function*, not the parameters: any two nets computing the same function compile to the identical byte-canonical object (`knowledge/FRONTIERS.md` F-A line-of-sight, lines 119–126). Conversion correctness is verified per net: the representation must evaluate *identically* to the (rationalized) net on a 64×64 probe grid — the equivalence face (`experiments/exp-024-trained-net-scale-probe/README.md` §4, lines 146–151).

### 2.4 The registered cost models (recited verbatim from exp-018 §2)
For architecture [2, h1, h2, 1] with parameter count #p = 2·h1 + h1 + h2·h1 + h2 + h2 + 1:

- **NET** (the parameter circuit): `ops_NET = 5·h1 + h2·(2·h1+1) + 2·h2`; `bytes_NET = 16·#p + 16` (each rational stored as two signed 64-bit integers, plus a shape header).
- **REGION**: `ops_REGION = 5·W + 5`; `bytes_REGION = 16·3·(P+W) + 2^W + 8` (piece terms + wall lines at 16 bytes per rational, the dense routing table, a header).
- **The storage boundary** (the registered, exact per-net criterion): REGION wins on bytes iff `16·3·(P+W) + 2^W + 8 < 16·#p + 16`.

(`experiments/exp-024-trained-net-scale-probe/README.md` §2, lines 76–90, recited from `experiments/exp-018-exact-rep-efficiency/README.md` §2.1–2.2, lines 55–117.)

### 2.5 Wall-count sparsity and the storage win-fraction
- **Wall-count sparsity** is the hope that W stays small after training — small enough that evaluating the exact form (5W + 5 ops) undercuts evaluating the circuit (ops_NET). It is formalized as hypothesis **H-A** below. (The original draft *derived* H-A from a claimed bound W ≤ h1; the pre-run second hand machine-verified that bound FALSE on the counterexample of §2.2 — W = 5 > h1 = 2 — and H-A was downgraded to an explicit empirical hypothesis with numeric thresholds *before the run*; `experiments/exp-024-trained-net-scale-probe/README.md` §0, lines 21–36.)
- **Storage win-fraction** = the fraction of trained survivors on the win side of the registered byte boundary of §2.4, with the denominator being the G-2 drift-gate survivors (answerable only if ≥ 24/36 survive, else fresh registered seeds). It is formalized as **H-B**.

### 2.6 The hypotheses as falsifiable statements (frozen pre-run)
From `experiments/exp-024-trained-net-scale-probe/README.md` §5, lines 155–207 (frozen at the registration commit, 2026-11-19):

- **H-A (ops):** for every surviving trained net, `ops_REGION < ops_NET` — equivalently W ≤ 5 at [2,2,3,1] and [2,3,2,1] (5W+5 < 31 and < 33) and W ≤ 7 at [2,4,2,1] (5W+5 < 42). **Falsified per architecture by any surviving net with W ≥ 6 ([2,2,3,1], [2,3,2,1]) or W ≥ 8 ([2,4,2,1]).**
- **H-B (storage):** ≥ 50% of trained survivors sit on the win side of the byte boundary. **Falsified if the trained win-fraction < 50%**, with the honest record then being "training does not simplify below parameterization at this scale" (lines 175–186).
- (Two further registered hypotheses are not the subject of this note but are quoted for completeness in §4: **H-C** pattern-sharing medians, **H-D** size laws — both confirmed.)

---

## 3. The census design, with status labels

**[REGISTERED — pre-run]** The preregistration is `experiments/exp-024-trained-net-scale-probe/README.md` §0/§5 plus the registered literals in `census.py` (teachers, seeds, training conventions, thresholds, the probe grid, the count contract 28 + 9·surv + 2), declared frozen at the registration commit of 2026-11-19. There is no separate PREREGISTRATION.md; the second hand noted and accepted this (`audits/critique-l75-exp024-adjudication.md`, lines 7–10, 210–211).

**[REGISTERED — cohort]** d = 2, single output, three-layer ReLU nets. Architectures: [2,2,3,1], [2,3,2,1], [2,4,2,1]. **Trained population: 4 tasks × 3 architectures × 3 seeds = 36 nets**; tasks are exact-rational teachers (a 3-piece piecewise-linear function, the 2-bit XOR indicator on quadrant signs, the fold-ridge |x₁| − x₂/2, a smooth bump); training is float64 numpy, SGD + momentum (epochs 400, lr 0.1, momentum 0.9, MSE), n = 300 uniform rational training points in [−2,2]², seeds fixed and registered (`experiments/exp-024-trained-net-scale-probe/README.md` §3.1–3.3, lines 93–120). **Random control: 9 untrained initializations** (weights ±k/64 scaled by 1/fan-in, fixed seeds).

**[REGISTERED — the honest trained→exact bridge]** Trained floats are *rationalized*: every weight/bias rounded to k/256 (nearest, ties toward +∞); a drift gate (G-2) requires max |f_rational − f_float| ≤ 1/16 over the 64×64 probe grid, failing nets excluded and logged as attrition (§3.4, lines 122–133). Every census object is computed on the rationalized net in exact arithmetic; no exactness claim depends on drift (λ75 item (v)).

**[RUN RECORD — attrition reported honestly]** run-1 crashed (a latent output-bias bug in the frozen exp-018 machinery — piece terms omitted the output bias b3, invisible in exp-018 where all 414 nets had b3 = 0, fatal for trained nets; preserved verbatim in `results/census-run1-CRASH.txt`, fixed by a dated layer in census.py); run-2 was killed externally by a harness restart after consuming 366 CPU-minutes with zero data (no checkpointing; dated note, README lines 287–314); **run-3 LANDED 2026-11-20: 27320.1 s ≈ 7.6 h CPU; survivors 36/36 trained + 9/9 random, attrition 0; G-1 regression 28/28; machine FAILS 0; the count contract 28 + 9·45 + 2 = 435 real checks, 0 failed** (README dated results layer, lines 316–354; `results/results-run3.json` `counts`).

**[SECOND-HAND — λ75 ACCEPT 2026-11-20]** An independent adversarial audit recomputed everything from the raw per-net records with its own scratch scripts: all six remit items **VERIFIED (6/6)** — the H-A falsifier counts {6, 4, 6} with the W-threshold ⇔ ops equivalence re-derived; the H-B fraction 10/36 = 5/18 exact; the H-C medians as exact fractions; **H-D recomputed on 10 independently rebuilt survivors** (7 trained across all tasks and architectures, 3 random) with the auditor's own |Q_H| and k_s loops, reproducing the stored W, P and Σcells exactly and passing grid_check on all 10; drift semantics; and the **+1-benign mechanism** — the final print's "436 (expected 435)" is a print-side double-count, the contract check itself compared 435 == 435 at call time, all 435 real checks ran, 0 failed. The orchestrator then re-ran the auditor's recompute script first-hand — every number reproduced (`audits/critique-l75-exp024-adjudication.md`, all sections; scratch in `audits/scratch-l75/`).

**[ADJUDICATED NUMBERS]** From the run-3 dated layer (README lines 316–354), second-hand verified:

- **H-A FALSIFIED — all three architectures.** Falsifier counts (surviving trained nets at/over the W ≥ 6/6/8 thresholds): **6 / 4 / 6**. Direct reading: only **20/36** trained nets have ops_REGION < ops_NET. Trained maximum W = 15 (net bump-a2-s1; the random control reaches 17).
- **H-B FALSIFIED.** Trained storage win-fraction **10/36 = 5/18 ≈ 0.278 < 0.50**, answerable over 36/36 survivors. Random control 0/9 on the win side — as pre-predicted.
- Context (confirmed legs, not this note's subject): **H-C** — median R/2^m (realized activation-pattern share) trained 0.25 < random 0.390625; sub-census prediction "duplicate-mask ≥ 50%" **missed** (11/36 = 0.306), recorded honestly; the unregistered "vs ~0% random" gloss on dead units was empirically wrong (random 5/9). **H-D** — the three exact size laws (W ≤ |Q_H|; per-parent cells ≤ 1 + k_s + C(k_s,2); P ≤ Σ cells) hold with 0 violations on every survivor.

**[NOVELTY — scoped]** A programme-level novelty re-audit classed the exp-024 claim *scoped-novel*: the qualitative core is anticipated in the literature; the exact, pre-registered quantification is not (§6 below; `audits/novelty-reaudit-2026-11-20.md` Claim 5, lines 331–368).

**[SCOPE AMENDMENT — BINDING]** On the day of landing, the user intervention recorded in `GOAL.md` §27 (lines 575–612) amended the programme: "exp-024 falsified the efficiency leg at trained scale: the walls line is now, honestly, not on a path to the fast/small-for-real-nets goal. Amend the scope: the walls programme continues only as (i) interpretability/canonicity theory and (ii) the boundary theory of when exactness is cheap — not as the main line toward inference efficiency."

---

## 4. One worked instance

**A falsifier, in full.** Net `pwl3-a0-s0` — the 3-piece piecewise-linear teacher, architecture [2,2,3,1], seed 0 — trained to final MSE 0.0326, rationalized with drift 0.0139 (≤ 1/16 ✓). From `experiments/exp-024-trained-net-scale-probe/results/results-run3.json` (key `trained["pwl3-a0-s0"]`):

| quantity | value | reading |
|---|---|---|
| parameters #p | 19 | `bytes_NET = 16·19 + 16 = 320` |
| walls W | **9** | ≥ 6 → a registered H-A falsifier for this architecture |
| pieces P | 11 | |
| ops_REGION / ops_NET | 50 / 31 | 5·9+5 = 50 > 31: the exact form *loses* on evaluation |
| bytes_REGION / bytes_NET | 1,480 / 320 | 16·3·(11+9) + 2⁹ + 8 = 960 + 512 + 8: the dense routing table alone (512 B) exceeds the whole parameter file |
| conversion cost | 5,666 dim2d calls, 21.68 s | exact-arithmetic conversion, Apple M1 CPU |

**The extreme trained case:** `bump-a2-s1` ([2,4,2,1], MSE 0.0043 — the best-trained net of the cohort): W = 15, P = 19, bytes_REGION = 16·3·34 + 2¹⁵ + 8 = **34,408 vs bytes_NET = 416** — an 83× blow-up, dominated by the 2^W routing-table term (32,768 of the 34,408 bytes).

**A win-side case, and the honest pattern:** `fold-a0-s0` (W = 2, P = 4, MSE 0.0204) wins narrowly: bytes_REGION = 300 < 320. But the win side as a whole is *not* populated by compact representations of rich learned structure — it is populated by training failures. First-hand reading of the raw records (this note's own verification, not a registered census claim): **8 of the 10 win-side trained nets have W = 0** — the trained function collapsed to a single affine piece, with final MSEs like 1.036 (pwl3-a1-s0) and 0.2499 on 0/1 targets (xor4-a2-s0); the other two have W ∈ {2, 3}. Conversely, the nets that genuinely learned their piecewise targets (low MSE) sit deep on the lose side. The honest headline is sharper than the bare 0.278: *whenever training at this scale produced real crease structure, the exact form lost on storage.*

---

## 5. Nearest prior work, with exact deltas

As recorded by the programme's novelty re-audit (`audits/novelty-reaudit-2026-11-20.md`, Claim 5, lines 331–368; full bibliographic entries in `knowledge/sources.md` [S-07, S-10, S-11], lines 147, 212, 233):

1. **OpenBox — Chu, Hu, Hu, Wang, Pei, "Exact and Consistent Interpretation for Piecewise Linear Neural Networks: A Closed Form Solution," KDD 2018 [S-10].** Extracts exact per-net region (local linear model) decompositions in closed form; their Table 3 + §5.4 reports active-region counts far below k^N on classification nets. **Delta:** OpenBox reports *sampled/active counts*; this census is the *complete certified-box partition in exact rational arithmetic*, with the minimal wall-line set as the functional object, evaluated against a *pre-registered* storage inequality per net.
2. **Hanin & Rolnick, "Deep ReLU Networks Have Surprisingly Few Activation Patterns," NeurIPS 2019 [S-07].** Average-case bounds and sampling showing realized activation-pattern counts far below the exponential ceiling, at initialization and (empirically) after training. **Delta:** average-case density bounds + sampling; no exact census, no storage/ops trade-off inequality, no trained-vs-random exact differential with pre-registered thresholds.
3. **Preto & Finger, "Regional, Lattice and Logical Representations of Neural Networks," LSFA 2024 / EPTCS 421 (2025) [S-11].** Empirical complexity of regional representations vs network size (per-net translation-size growth). **Delta:** translation-size growth curves; no exact per-net byte boundary, no falsifiable registered hypotheses of the H-A/H-B form, no exact rational arithmetic.
4. Context line: **Serra, Tjandraatmadja & Ramalingam, ICML 2018** (exact-region *counting bounds*; `knowledge/sources.md` line 269, entry A-02) — bounds on the number of linear regions, not a storage/sparsity census of a canonical form.

**The honest consequence, recorded by the re-audit itself (lines 360–368):** exp-024's falsifications *qualitatively confirm* the published picture — trained-net region counts are far below the exponential ceiling yet large and growing — so the discovery value is not qualitative; it is the **exact quantification** (the R/2^m medians 0.25 vs 0.390625, the exact per-net storage win/lose criterion, the H-D size laws verified on trained nets, and the attrition-0 census discipline), obtained falsiﬁably, with thresholds fixed before the run.

---

## 6. What the falsification does NOT establish

- **Not a universal impossibility.** The result falsifies two *pre-registered* hopes at one *registered* cohort: d = 2, three layers, widths ≤ 4, four teachers, one training protocol (400 epochs SGD+momentum), k/256 rationalization with a ≤ 1/16 drift gate, and the *registered cost models of §2.4* — including the dense 2^W routing table, which is the dominant cost term at large W (the 34,408-byte example above). A different routing structure, deeper/wider nets, other training regimes, or other input dimensions are *unmeasured*, and no claim is made about them (`experiments/exp-024-trained-net-scale-probe/README.md` §9, lines 243–252: "a PROBE, not a census; no distributional claims beyond the registered medians/fractions").
- **Not a failure of canonicity.** The exact representation was never falsified as a *description* — every conversion was verified exact (grid_check per net), and H-D confirmed the size laws hold on trained nets with zero violations. What failed is *cheapness*, not *correctness*.
- **The interpretability leg survives intact.** The byte-canonical, function-determined form (§2.3), the wall taxonomy and wall-carrier theory (`math/notes/M007-wall-taxonomy.md`; `knowledge/notes/NOTE-3-wall-carrier-law.md`), and the pattern-sharing leg (H-C: trained nets compress the realized activation-pattern dimension, median R/2^m = 0.25 vs 0.390625 random) all stand. The scope amendment (`GOAL.md` §27) makes interpretability/canonicity the goal-currency.
- **The boundary-theory restatement — the open direction.** The registered storage criterion `16·3·(P+W) + 2^W + 8 < 16·#p + 16` is a sharp, per-net, exactly-checkable boundary between "the exact form is smaller than the parameters" and not. The census measured *which side trained nets at this scale land on (mostly the lose side, and the win side correlates with training collapse)*. The surviving research question — the programme's frontier F-C, currency "when-is-exactness-cheap" (`knowledge/FRONTIERS.md` lines 75–81) — is to characterize *structurally* which functions and net families sit on the win side: for which piecewise structures does the merged-cell representation genuinely undercut its parameter encoding? The toy-scale positive side of that boundary theory is the proved wall law of M007; the trained-scale census is its first measured negative side, and this note is the boundary between them.

---

## 7. Artifact appendix (exact paths)

| artifact | path |
|---|---|
| Registration + hypotheses (frozen §0/§5) + dated run-3 + λ75 layers | `experiments/exp-024-trained-net-scale-probe/README.md` |
| Frozen registration artifact (all registered literals; the count contract) | `experiments/exp-024-trained-net-scale-probe/census.py` |
| Run-3 machine records (per-net W, P, #p, ops/bytes, patterns, drift) | `experiments/exp-024-trained-net-scale-probe/results/results-run3.json` |
| Run-3 verbatim output | `experiments/exp-024-trained-net-scale-probe/results/run-output-run3.txt` |
| Run-1 crash + run-2 kill, preserved verbatim | `experiments/exp-024-trained-net-scale-probe/results/census-run1-CRASH.txt`, `results/run-output-run1.txt`, `results/run-output-run2.txt` |
| Second-hand λ75 audit (6/6 VERIFIED; 10 independent rebuilds; +1 mechanism) | `audits/critique-l75-exp024-adjudication.md` (scratch: `audits/scratch-l75/`) |
| Novelty re-audit, Claim 5 (scoped-novel verdict + the three nearest works) | `audits/novelty-reaudit-2026-11-20.md` |
| Scope amendment (binding, quoted) | `GOAL.md` §27 (lines 575–612) |
| exp-024 row in the strand registry; F-A line-of-sight; scope note | `knowledge/FRONTIERS.md` (line 960; lines 119–132; lines 26–34) |
| Registered cost models + storage boundary (source of the recitation) | `experiments/exp-018-exact-rep-efficiency/README.md` §2 (lines 55–117) |
| Parameter-wall theory (the toy-scale positive side; Prop 0) | `math/notes/M007-wall-taxonomy.md` (§1–§2) |
| Bibliographic entries for S-07/S-10/S-11 | `knowledge/sources.md` (lines 147, 212, 233) |
| Sibling consolidated note (wall-carrier law; trained-cohort corollaries) | `knowledge/notes/NOTE-3-wall-carrier-law.md` |
