# NOTE-8 — The weight-prediction bake-off: every predictor family loses to the entropy-coding baseline at toy scale — and exact structural canonicalization wins (all lanes adjudicated; the directive's consolidated deliverable)

**Consolidated mathematical note. Draft composed 2026-11-22.**
**Status: COMPLETE — ALL LANES ADJUDICATED (2026-11-22). Six predictor
families measured dead (P1, P2, P3, P5, P4, P6); the dictionary/LZ
family closed by the frozen records (§4); the canonical-form family
(P7) WINS — the first and only family to register. The independent
axes (§8.1–8.2) and the pre-registered selection criteria (§8.3)
were frozen before wave-2 results; §8.4 carries the completed grid,
the top-2 recommendation per those criteria, and the final honest-kill
headline. This note is the pivot directive's consolidated deliverable.**
**Audience: an outside mathematician/ML researcher with no access to this
project's internal machinery.** Every load-bearing number carries an exact
repository path or was re-pulled from the frozen artifacts at composition.
The directive governing this thread is
`oversight/USER-DIRECTIVE-2026-11-22-broad-pivot.md`; the judging law is
H032 (`hypotheses/H032-predict-exact-residual-description-length.md`).

**Plain-language question (§30 rule 22):** when a small neural network is
stored as numbers, does ANY weight-prediction scheme — predict most
weights from a model, code the remainder — beat simply entropy-coding the
raw quantized weights, at matched certified function error? Goal
property: **storage**. Scale: **toy** (the exp-024 trained cohort; no
real-net claim).

---

## 0. Abstract (plain language)

The user directive of 2026-11-22 reframed the programme's
weight-compression thread as a breadth-first bake-off: ≥5 distinct
predictor families, residual coders and error standards as independent
axes, an **entropy-coding baseline mandatory in every comparison**, and
the honest possibility that "all predictors lose" is itself the
publishable finding. This note consolidates the bake-off. **The
mandatory baseline (row zero)** is ideal per-layer order-0 entropy coding
of the quantized weight symbols — model cost excluded, a declared
conservative choice — which lands at a floor of Σ_ℓ n_ℓ·log₂ n_ℓ ≈ 55–85
bits per net, median **7 bytes** at the certified-error gate ε ≤ 1/16 on
the honest 22-net fight set. **Wave 1 is closed: all five measured
families die** — shared-template/mean (P1), position-indexed linear and
bilinear (P2), low-rank/factorized in five sub-forms (P3), and
autoregressive context coding in five models (P5) — every one 0/22 on
the registration bar (≥ 25% under row zero on ≥ 11 of 22 nets), 0
strict wins for all self-costed variants. **Wave 2's first landing is
the same: the field's default family, VAE-latent (P4, eight columns),
dies on both sides of the amortization trade** — per-cell memorization
priced out by the decoder field (L2, 22/22 structural), per-corpus
residuals at raw scale from cross-seed chaos, and K\* = ∞ or ≥ 20.9 vs
K = 3/22 on the amortization ledger. **But the creativity slot
delivered the bake-off's positive result: the canonical-form family
(P7) — the one family that is not a predictor — WINS at the frozen
threshold** (11/22 nets ≥ 25% under row zero, 17/22 strict wins,
median 0.775×, largest win 7 → 3 bytes, identical at the stricter
error gate): half the trained corpus carries box-dead units, a
code-resident exact rule deletes them, and the entropy floor of the
*function* is genuinely below the entropy floor of the *weights*
(median 0.674× at b = 8). **A fresh-seed replication (36 new
same-recipe nets) confirms the win's existence — 15/21 strict wins,
floor shrink 0.687, mechanism rates matching — and honestly
re-scopes its magnitude: the ≥ 25%-under count (5/21 fresh vs 11/22
original) was a property of the original fight set, not a stable
rate.** Prediction is dead at this scale; structure
is not. The sharpest part of the
negative: for the per-net families the **fits succeed** — the predicted
structure is really there (exact rank-2 factorizations, residual radii
of 1/256) — and the **price kills it anyway**: the predictor's parameter
field alone exceeds the entire entropy floor on 22/22 nets, exactly as
the judging law (H032, clause L2) predicts. Two exceptions were
adjudicated and survive with rulings: one genuine but tiny
sibling-anchored win (1 of 22 nets, 6 vs 7 bytes, gone at a stricter
error gate) and one convention artifact (wins vanish under the binding
self-cost pricing). **The grid is complete: flow-density (P6), the
last family, dies on both sides at once** — the amortized model share
alone exceeds the whole floor on 22/22 (L2, from the density side),
and even a FREE density model loses (its own code lengths 10–28 B vs
row zero's 6–11 B, 22/22, matched certified gates), amortization
refuted at every cell. **The final recommendation per the
pre-registered criteria (§8.4): top-1 canonicalize-then-entropy-code
(P7 arm A; 17 self-costed strict wins, +40 net bytes, robust at both
gates); top-2 the P1-TJ conveyable sibling-anchor route (1 win,
conditional on a conveyed sibling; absent one, the entropy baseline
itself is the best of everything else measured). The honest-kill
headline the directive authorized, realized and sharpened: every
weight-prediction family loses to entropy coding the raw weights —
by a proved law — and exact structural canonicalization beats that
floor on 17 of 22 trained nets. Prediction cannot pay at this scale;
structure does.**

---

## 1. What goal this serves

The programme's storage thread had shown that exact representations beat
padded conventions (NOTE-7) but that training at toy scale does not
deliver exploitable sparsity (NOTE-6). The open question the directive
posed: is the remaining storage headroom reachable by **prediction** —
exploiting correlations among weights — rather than by representation
structure? The directive orders this attacked breadth-first across
predictor families, with an entropy-coding baseline in every comparison
and a theory thread ("even one provable statement would be a headline
result"). The theory thread delivered H032 — the predict+exact-residual
description-length law, promoted after a from-scratch proof audit — and
this note is its measured companion: the bake-off record.

---

## 2. Definitions from scratch

### 2.1 The corpus
The frozen exp-024 trained cohort
(`experiments/exp-024-trained-net-scale-probe/census.py`, rebuilt
deterministically; corpus integrity re-verified bitwise at every lane):
**36 trained nets** = 4 tasks (fold, bump, pwl3, xor4) × 3 architectures
× 3 seeds (s0–s2), rationalized at 1/256, all with the ≤ 1/16 training
drift gate; plus 9 random nets carried as context. Architectures:
a0 = [2,2,3,1] (19 params), a1 = [2,3,2,1] (20), a2 = [2,4,2,1] (25).
The working box for all error measurement is **B = [−2,2]², binding**.

### 2.2 Row zero — the mandatory entropy-coding baseline
`audits/wp-harness-protocol/` (skeleton 2c0be62; executor 176bef9;
`results-wph.json`). Row zero = **ideal per-layer order-0 arithmetic
coding of the b-bit quantized weight symbols**, ideal-code byte counts,
**model cost excluded** — declared and conservative: the baseline pays
nothing for its (empty) model, so any predictor must beat it while
paying its own model field. **Pencil-check of the exclusion's direction
(recorded because a reader will ask):** with all symbols distinct, row
zero charges the arrangement at n·log₂ n; an honest self-delimiting
alternative conveys the value multiset (≈ n·H(marginal) bits) plus the
arrangement at log₂(n!), for a potential saving of n·log₂ n − log₂(n!)
≈ 1.44·n − O(log n) ≈ 27 bits at n = 19. The measured value-set
supports are far too flat for that to pay: per-net distinct-value
supports reach hundreds of grid points at the working budgets (P5's Wn
column: 143 at b=4, 287 at b=5, 573 at b=6), so the value multiset
costs ≥ ~5 bits/symbol ≈ 95 bits at n = 19 — the exclusion LOWERS the
baseline exactly as the frozen skeleton declares, no honest code can
sneak below it at this corpus, and every kill and exception ruling
stands under both accountings. At b = 8 every layer's symbols are
distinct,
so the floor is Σ_ℓ n_ℓ·log₂ n_ℓ ≈ 55–85 bits/net — *not*
precision-limited: the floor plateaus from b ≈ 3–6 onward, and the
1/16 and 1/256 certified-error gates cost the same bytes (median **7**
on the nonconstant fight set; per-arch medians at the 1/16 gate: a0 7,
a1 7, a2 10). Entropy beats raw bit-packing on 45/45 nets, and sits
~40–60× below the padded 16·#p+16 storage convention — all
"compression" claims in this bake-off are measured against row zero,
never the padded convention (the H031/P-M1 accounting-dependence lesson,
applied).

### 2.3 The certified-error instrument (binding for all lanes)
ε_cert(W, W′) = sup_{x∈B}|f_W − f_W′|, computed exactly in rational
arithmetic by the overlay-vertex scan (both nets' layer-1 lines, their
pairwise intersections, box edges; pure evaluation, no LP), with RED
controls (dropped overlay, corrupted eval, float injection) all firing
and the integer path byte-equal to the frozen evaluator on probes.
Exactness is provable and verified: certified error exactly 0 at
b ∈ {8,9,10} on 36/36. Gates: ε ≤ 1/16 primary, ε ≤ 1/256 strict.

### 2.4 The constancy decomposition (the honest fight set)
**14 of the 36 trained nets compute a constant function — certified**,
by the sound instrument (certified error vs the constant-b3 net exactly
0 ⟺ constant), applied first-hand to all 36
(`audits/wp-harness-protocol/report.md`, dated correction layer). The
earlier curve-signature classifier misclassified **fold-a1-s0**, which is
nonconstant but near-constant (certified max deviation 106555/262144 ≈
0.4065 at the box corner (2,2); only 9 distinct values on a 65×65 exact
grid — the variation hides in a corner sliver). One certified constant
is constant **by cancellation**: bump-a0-s2 computes f ≡ 83/256 with
active hidden structure, so quantization wakes dead gates. Signature
tests are retired as constancy classifiers; **the honest fight is the 22
nonconstant nets**, and every family's registration bar is a hit on ≥ 11
of those 22 (≥ 25% under row zero, i.e. 4·pred ≤ 3·rowzero, at the
matched gate).

### 2.5 The judging law (H032)
The bake-off is scored by H032's Corollary 1 — the per-net, both-sides-
exact-integer description-length inequality: a predictor's charge
C(G) + residual coding must come in under row zero's bytes at matched
certified error. Binding riders: the **anti-smuggling clause** (a
transmitted copy of the weights at ρ = 0 scores exactly raw cost, no
win); **self-cost pricing** (the predictor's model field is priced in
full, always — never amortized for free); the three lose clauses —
**L1** radius cliff, **L2** dimension break-even (a d-parameter
per-net predictor wins only if d·⌈log₂M⌉ + side beats the radius gain),
**L3** amortization threshold K* = C(G)/(per-net gain) for shared
models.

---

## 3. The bake-off grid

Registration bar for every family: ≥ 11 of 22 nonconstant nets at ≥ 25%
under row zero at ε ≤ 1/16. "Median" = median charge ratio vs row zero
at the 1/16 gate over the 22 nets. **Structural kill** = the predictor's
parameter field alone (before any residual coding) already exceeds row
zero's whole charge — H032 L2's measured form.

| family (lane) | median ratio(s) @1/16 | hits (bar) | strict wins | structural kill | verdict |
|---|---|---|---|---|---|
| shared-template / mean (P1): TB, TM, TP | 3.88 / 4.72 / 2.14 | 0/22 | 0 | charge-dominated | **DEAD** |
| position-indexed linear/bilinear (P2, K=1 self-costed): g-lin, g-bil, g-shared | 3.29 / 4.14 / 2.14 | 0/22 | 0 | **22/22** | **DEAD** |
| low-rank / factorized (P3): S3, S1, X, S2, S4(K=3 amortized) | 3.71 / 3.86 / 4.14 / 5.43 / 3.14 | 0/22 each | 0 | **22/22** (all four per-net forms) | **DEAD** |
| autoregressive context (P5): M-SEQ, M-SEQ1, M1A-KT, MSG-KT | 3.14 / 3.15 / 2.71 / 3.00 | 0/22 each | 0 | K* = ∞ (all 33 LOO gains negative) | **DEAD** |
| VAE-latent (P4): per-cell vc-lin1/lin2/mlp1/mlp2 (K=3), corpus vs-lin1/lin2/mlp1/mlp2 (K=22), + VL-0 zero-latent control | 3.57 / 4.68 / 7.34 / 7.71 (per-cell); 1.57 / 2.00 / 2.43 / 2.71 (corpus) | 0/22 all 8 columns | 0 | 22/22 all 4 per-cell columns; vs-mlp2 22/22, vs-mlp1 20/22, vs-lin2 15/22; vs-lin1 + VL-0 killed by residual+latent (field honestly cheap, ~3 B) | K\* = ∞ (all three vs-lin/mlp2 columns: zero finite K\*); best finite K\* 20.9 vs K = 3/22 | **DEAD** |
| flow-density (P6): D1 per-cell Gaussian (K=3), D1c corpus (K=12), D2 conditional (skipped-by-rule) | 5.0 (min 4.36, max 6.14) | 0/22 (D1 and D1c) | 0 | **22/22 share-alone (L2)** AND **22/22 free-model code-length (steelman)**; L3 refuted at K=3 (no positive-gain cell, K\* undefined on all 11 cells) | **DEAD** |
| canonical-form (P7): arm A (dead-unit removal + permutation tag; exact, certified per step) | **0.775** (both gates) | **11/22** (≥25% under) | **17/22** (both gates) | n/a — no per-net parameter field; only the charged +1-byte C7 tag | code-resident rules (C(G) amortized per L3, K → all users) | **WINS — FIRST FAMILY TO REGISTER** |

Sources: `audits/wp-p1-shared-template/report.md`,
`audits/wp-p2-position-linear/report.md`,
`audits/wp-p3-lowrank/report.md` + `results-wpp3.json`,
`audits/wp-p4-vae-latent/report.md` + `results-wpp4.json`,
`audits/wp-p5-autoregressive-context/report.md` + `results-wpp5.json`,
`audits/wp-p6-flow-density/report.md` + `results-wpp6.json`,
`audits/wp-p7-canonical-form/report.md` + `results-wpp7.json`;
all adjudicated ACCEPT (or orchestrator-executed with the same standard)
2026-11-22. At the strict gate ε ≤ 1/256: every dead family's row is
identical (0/22, 0 wins); P7's win is identical at both gates (17/22
strict wins, median 0.775).

---

## 4. The mechanism — why everything loses

The kill is **not** a fitting failure. The fits succeed: P3's cross-layer
predictor reaches residual radius 1/256; S2 finds exact rank-2
factorizations; the alternating least-squares solves agree with
Eckart–Young to machine epsilon; P2's linear fits leave median residual
radius ρ∞ ≈ 1.22 weights (genuinely smaller than the raw spread). The
signal — low-dimensional structure in trained toy weights — **exists**.
It is **unpayable**: the predictor's own parameter field (C(G) = 5 + d·w
bits for the per-net families; 339–966 bits/arch for P5's corpus tables)
already exceeds the entire entropy floor (≈ 55–85 bits/net) on 22/22
nets. This is H032's clause L2 verified in the strongest possible form:
not "the amortization doesn't pan out at this corpus size" but "the
per-net price of exploiting the structure is larger than the structure's
entire information content." Trained toy weights are predictable-entropy
but not position-predictable. **The one lossless family outside the
eight lanes — dictionary/LZ-style substring coding — is closed by the
same records:** row zero's per-layer order-0 model already prices all
position-independent repeat structure (a repeated symbol pays
−log₂(count/n), cheaper than a first occurrence), and at the floor
budgets the streams carry only 1–4 repeated symbols per net (verified
from the frozen curve records' per-layer distinct counts; the maximum
is xor4-a1-s2 with 16 of 20 distinct) — there is no substring structure
left for a dictionary to find; and cross-net corpus coding is P5's
BAR-C route, measured dead (§5.2).

## 5. The exceptions, with rulings — and the one family that wins

### 5.0 P7 — not an exception: a family WIN (registered at threshold,
adjudicated 2026-11-22)
The canonical-form family — the bake-off's creativity slot and the one
family that is not a predictor — **wins**. **B-WIN registers at the
frozen threshold: 11 of 22 nonconstant nets land ≥ 25% under row zero
(17/22 strict wins, 5 honest losses, 0 ties, both verdict sets
identical at the stricter ε ≤ 1/256 gate); median charge ratio 0.775 at
both gates; the largest win is bump-a0-s1 at 7 → 3 bytes**
(`audits/wp-p7-canonical-form/report.md` + `results-wpp7.json`; every
number re-verified first-hand at adjudication: the 17/11/5/0 recount
digit-for-digit, both gates' charges recomputed from the certified
per-budget curves plus the charged tag on all 22 nets, every row-zero
byte cross-checked against frozen `results-wph.json`).

**The mechanism — and why the law that killed every predictor does not
touch it.** Half the trained corpus carries **box-dead units** (units
that never activate on the certified box B = [−2,2]²): measured
exactly, certified, and removed by a **deterministic exact rule that
lives in the decoder's code** (C2/C3 dead-unit removal in the lane's
arm A). No parameter is fitted to the corpus; no per-net model field
exists; the only per-net side information is the permutation tag (C7),
charged honestly at +1 byte whenever it fires — conservative, since
the true tag costs log₂(k!) bits — and charged even on the 5 nets where
permutation canonicalization changes nothing (those 5 losses are the
honest C7-null: byte-identical symbol streams paying the tag, e.g.
bump-a1-s0 at 8 vs 7 bytes). Because the rules are code-resident and
exact, H032's L2 dimension break-even — the clause that structurally
killed P1–P5 — **has no target here**: there is no d·⌈log₂M⌉ parameter
field to price; the L3 amortization clause prices the one-time rules
over all users of the decoder, and the per-net charge is pure residual
(a shorter symbol stream, entropy-coded under the same convention as
row zero). The dead-unit structure is real information about the
function, and deleting it shrinks the floor itself: **B-ENT registers
— the median canonical-form entropy at b = 8 is 0.674× row zero's**
(the composition question the skeleton froze in advance, answered).

**The caveats, stated exactly.** (i) *Threshold fragility:* the
registration is exactly at the frozen bar (11 of 22; one net either
way flips it) — the lane declared this itself; the robust core is
17/22 strict wins plus the 0.674 floor shrink, both far from any
threshold. **DATED RE-SCOPE (2026-11-22, the WP-P7-R fresh-seed
replication, adjudicated first-hand): the fragile part did not
replicate — the ≥ 25% magnitude was fight-set-specific.** On 36
fresh same-recipe seed-disjoint nets (15/36 certified-constant, 21
in the honest fight set), the win's **existence replicates**:
15/21 strict wins vs the pre-registered threshold T = 11, median
b = 8 entropy ratio 0.687, mechanism rates matching (C3-dominant
box-dead removals 16/21, C7-only null class 5/21, ±-pairs 0) — but
only **5/21 land ≥ 25% under row zero** (R-WIN-25 does not
register; the deep-removal tail is rare on fresh seeds). The
honest re-scope, per §13: the original 11/22 ≥ 25% count quoted a
property of *those 22 nets*, not a stable rate; the replicable
finding is the win's existence (strict wins on ~2/3–3/4 of
nonconstant nets, floor shrink ~0.68–0.69) and NOT the ≥ 25%
magnitude (`audits/wp-p7r-canonical-replication/` — skeleton
frozen pre-run 3714049, bars pre-registered, recipe fidelity
certified by P-REPRO bitwise reproduction of the original corpus,
1348 checks 0 fails). (ii) *Box-scoping:* dead units are dead **on the certified
box**; the canonical form represents the function on B (exact there,
per-step certificates, ε = 0 on all 45 nets) — which is precisely the
quantity the bake-off scores (bytes at matched certified box-error;
row zero's quantized net is a global object, but its certified-error
score is also on B). The win is therefore a statement about
representing **the function on the certified box**, the same scope as
NOTE-7's storage records — not a claim about the net off the box.
(iii) *What did not contribute:* ±-pair folding found 0 pairs (as
predicted); the always-on/scaling gauges (C5/C6) never fired on
trained nets — **all byte wins are dead-unit removals**; arm B
(re-encoding under the shallow canonical key) fires on 29/45 but is
byte-infeasible at the gate on 28/29 (column denominators grow to
2¹⁶); arm S (the M004 shallow-key compile) is exact on 11 nets but
byte-dead (large-integer kink lines amplify quantization error past
1/256 at b ≤ 10). (iv) The 14 certified-constant nets are excluded
from the bars per the frozen 22-net convention (a constant's ~0-byte
representation would be a degenerate win; the lane flagged this
itself).

**Positioning (the honest headline changes shape, not truth):** the
bake-off's negative — *no predictor family beats entropy coding the
raw weights* — stands unchanged for all seven predictor families
measured. What P7 adds is the positive boundary datum: the entropy
floor of the raw weights is **not** the floor for representing the
*function*; exact structural canonicalization (deleting
function-irrelevant parameters) beats it on 17 of 22 trained nets at
matched certified error. Prediction is dead at this scale; structure
is not.

**Nearest works for the win (≥3, exact deltas, per the novelty
standard):** (1) the pruning literature — Han et al. 2015 (magnitude
pruning), LeCun's OBD, the neuron-pruning lines — **owns** deleting
unimportant or dead units as a compression device; the delta here is
the *pricing and the certificate*: pruning is scored by parameter
count or task metrics, never by bytes at matched **certified**
sup-distance with exact ε = 0 per-step certificates, and never against
the entropy floor of the raw weights — the datum "pruned-then-entropy-
coded beats entropy-coding-the-weights on 17/22 at equal certified
error" is the new measured content. (2) the weight-generation line —
DeepWeightFlow (arXiv:2601.05052), SANE — **owns** permutation-gauge
canonicalization as a *preprocessing for prediction*; the delta: P7
shows canonicalization **alone** (no predictor, no latent) already
pays at toy scale, with exact certificates — the gauge cleanup is not
merely an enabler, it is itself the winning mechanism. (3) the
lossless weight-codec line (ZipNN and kin) — **owns** sibling-anchored
lossless weight compression; the delta: those codecs code the weights
they are given, never delete function-irrelevant structure first, and
carry no certified-error accounting. The scoped claim: **the
combination** — exact box-dead-structure removal (classical) +
certified function-error instrument (this programme's) + fully-priced
byte bake-off against the entropy floor (this programme's) — is the
contribution; no single mechanism in it is new.


### 5.1 P1-TJ — a genuine conveyable sibling-anchor win (registered)
The free-template joint-cell route (TJ) registers on exactly one net:
xor4-a1-s2, charge **6 vs 7 bytes** (b = 3, ε = 31869/1048576 ≈ 0.0304
≤ 1/16). The win is real and conveyable — the sibling anchors (s0, s1)
are transmitted anyway for their own sake at full row-zero cost, so the
joint cell costs no side field — but it is 1 of 22 nets, 14%, and
**vanishes at ε ≤ 1/256** (TJ strict 0, median ratio exactly 1.0). A
verified effect, honestly registered, that changes no family verdict.

### 5.2 P5 M1A-plug — a convention artifact (ruled)
The plug-in pair-table context model posts BAR-2 strict wins: 4/22 at
ε ≤ 1/16, 9/22 at ε ≤ 1/256, every win exactly 1 byte. The
orchestrator's ruling at adjudication: under the binding H032 self-cost
pricing this is a **convention artifact** — the plug-in pair table is
not conveyable free (unlike P1-TJ's genuinely free sibling anchor); the
self-costed sibling model (M1A-KT) gets **0 wins**, verified. The
registration stands per the frozen prereg; the artifact label stands per
the law. Corroborating datum (BAR-K): the leave-one-out per-net gain of
the per-position corpus table is **negative on all 33 (arch, budget)
pairs** — from −26.42 bits/net (a0, b=0) to −310.66 (a2, b=10)
(`results-wpp5.json`, `corpus/trained/*/gbar_bits`) — so K\* = ∞: the
table is anti-information; no corpus size amortizes it.

---

## 6. The theory record

H032 (promoted 2026-11-22 from the WP-T proof audit, commit 2fa3469)
supplies the exact law the grid confirms: Theorem A (exact per-instance
cost of predict+exact-residual with the anti-smuggling clause), Theorem B
(the honest strongest baseline = min(raw enumerative, per-coordinate
Shannon) — row zero is this baseline's realized form), Corollary 1 (the
per-net inequality, both sides exact integers — the bake-off's judge),
Corollary 2 (the win condition and the three lose clauses), Corollary A″
(the hybrid row: predicted residuals must beat raw entropy *net of model
cost* — the P5 lesson in theorem form). All three lose clauses now have
measured confirmations: L1 (P3's radius cliffs), L2 (P2/P3's structural
kills, 22/22), L3 (P5's K\* = ∞). Nearest works (novelty deltas) are
carried in the H032 record — Kolmogorov–Tikhomirov ε-entropy and the
2026 generative-rate-distortion line own the bare covering-number law;
H032 owns the two-route comparison with side-field pricing and the
win/lose conditions in predictor terms.

---

## 7. What the grid means — and when the law says prediction would win

Seven of eight families are measured; six predictor families are dead
and one — the non-predictor, canonical-form (P7) — **wins** (§5.0).
P6's landing completed the grid: the flow-density family dies on both
sides at once — the amortized model share alone (20–27 B at the frozen
25 bits/coordinate, K = 3) exceeds the whole 6–11 B floor on 22/22
(the L2 kill, from the density side), and the steelman bar kills the
free-model fantasy too: even with the density model charged nothing,
its own code lengths (10–28 B) lose to row zero (6–11 B) on 22/22 at
matched certified gates, with the amortization refuted (no
positive-gain cell at any K).
The two adjudicated exceptions are one conveyable 1-net effect and one
pricing artifact. P4 added a mechanism the other families did not show:
the
VAE-latent family dies on **both** sides of the amortization trade —
per-cell (K = 3) the VAEs genuinely memorize their nets (reconstruction
MSE 0.061) but the decoder field alone (14.5–27.4 B per-net share)
exceeds the whole 6–11 B floor (the L2 kill, 22/22); per-corpus (K = 22)
the field share is small but cross-seed weight chaos leaves residuals at
raw scale (radii e.g. 437/256), so totals land at 1.57–2.71× row zero —
and the K\* ledger rules out every corpus size (vs-lin/mlp2 columns:
zero finite K\*, i.e. K\* = ∞). The negative is strong because it is
*mechanism-explained*,
not merely observed: the structure predictors find is real, and its
exploitation costs more than the structure carries. The honest-kill
framing the directive authorized — "all predictors lose ⇒ publishable
finding" — is already live for wave 1: at toy scale, on this corpus, at
matched certified error, **no tested predictor family beats entropy
coding the raw quantized weights, and the reason is a proved law**.

**The scale question, answered by the law (not by extrapolation).** The
natural objection to any toy-scale negative is "prediction wins at real
scale — that is why the field builds weight generators." H032's
Corollary 2 makes the objection *quantitative*: prediction wins iff

  C(G)/K + ⌈log₂ N⌉ + ⌈n·log₂(2ρ₀+1)⌉ < H(W)   (margin Δ exact),

i.e. iff the amortized model field plus the residual code beats the raw
entropy. This corpus pins the losing side of every term: n = 19–25
parameters per net; floors H(W) ≈ 55–85 bits; corpus K = 36 (so
amortization divides by at most 36); and the *smallest* parameter field
any family achieved — P2's linear map, 16 bits — still charged 21–29
bytes total against row zero's 7, because the residual stream dominates
(`audits/wp-p2-position-linear/report.md` per-net table). The measured
median ratios (2.14–5.43× across all self-costed families; the ruled
plug-in artifact's 1.00 excluded, §5.2) are the realized form of
that arithmetic: at this scale, every structure any family found
carries more description bits than the entropy it removes. The field's
real-scale generators (the DeepWeightFlow line, arXiv:2601.05052, and
kin) implicitly operate where all three terms flip: K → large
(C(G)/K → 0), n → 10⁶⁺ with claimed intrinsic dimension ≪ n (large
radius gain per parameter), and per-parameter entropy H(W)/n low
(heavily compressible marginals). No claim here contradicts them; the
bake-off's finding is the measured *other end* of the same law — and
H032's Δ formula is the exact yardstick any future scale-up must
beat. The one place the toy corpus itself flipped the condition is
instructive: P1-TJ's single win happened precisely where a shared field
was conveyed for its own sake (C(G) effectively 0) and the residual
symbols collapsed — 6 vs 7 bytes — confirming the law's terms, not
violating them.

---

## 8. The independent axes (frozen) and the recommendation (pending wave 2)

### 8.1 The residual-coder axis (frozen — H031)
The directive separates residual coding from prediction as an independent
axis. Its record: **H031 — exact integer-packing layer composition**
(`hypotheses/H031-exact-integer-packing-composition.md`; probe lane
`audits/pm1-integer-packing-probe/`; proved + machine-verified + first-hand
adjudicated 2026-11-22). A layer's integer weight matrix can be stored as
one big number and applied exactly by big-number multiplication with no
cross-talk — the compute composition works exactly; the **storage leg is
refuted by a structural law** (packing never saves space on this cohort).
For the bake-off this fixes the base composition: whatever predictor
survives, its residual stream composes with the entropy coder (Corollary
A″'s hybrid row), not with packing.

### 8.2 The error-standard axis (frozen)
Every comparison in this grid is at **matched certified function error**
— ε_cert from the overlay-vertex instrument (§2.3), gates ε ≤ 1/16
primary and ε ≤ 1/256 strict — never at matched weight-space distance.
The two gates cost the same bytes at the floor (§2.2), so the strict gate
is the honest discriminator and every family's death is reported at both.
This is the same certified-resolution ladder as NOTE-7 §2.4, applied to
the storage question.

### 8.3 Top-2 selection criteria (PRE-REGISTERED before wave-2 results)
Frozen now, before P4/P6/P7 land, so the recommendation cannot be shopped
post hoc:
1. **Eligibility:** a family ranks only by self-costed strict wins at
   ε ≤ 1/16 (H032 pricing; convention artifacts like P5 M1A-plug are
   labeled, never ranked).
2. **If any family has ≥ 1 self-costed strict win:** rank by wins, then
   by total bytes saved across the 22, then by median ratio at the
   strict gate; top-2 = the first two families.
3. **If no family has any self-costed strict win** (the live expectation
   given wave 1): top-1 = the entropy-coding baseline itself (row zero +
   the certified-resolution ladder as the error-standard knob) — the
   honest recommendation is the baseline; top-2 = the least-dead family
   by median ratio at ε ≤ 1/256, with any conveyable exception (P1-TJ
   class) noted verbatim.
4. **A wave-2 win above the bar overrides the expectation** and is
   reported with its mechanism before any recommendation is drafted.

### 8.4 The completed grid and the top-2 recommendation (FINAL — all
eight lanes adjudicated 2026-11-22; P6's landing closed the grid)

**The completed grid (§3):** six predictor families measured dead —
shared-template/mean (P1), position-indexed linear/bilinear (P2),
low-rank/factorized (P3), autoregressive context (P5), VAE-latent (P4),
flow-density (P6) — every one 0/22 on the registration bar, 0 strict
wins, with structural kills and/or K\* = ∞ amortization refutations
carrying the mechanism; the dictionary/LZ lossless family closed by
the frozen records without a lane (§4); and the one non-predictor
family — canonical-form (P7) — **wins** (17/22 strict wins, median
0.775, identical at both certified-error gates).

**The top-2 recommendation, per the pre-registered §8.3 criteria
applied exactly as frozen (clause 4 fired first: the win's mechanism
is §5.0):**

**Top-1: canonicalize-then-entropy-code (P7 arm A).** Eligibility: 17
self-costed strict wins at ε ≤ 1/16 (also the only family over the
registration bar: 11/22 at ≥ 25% under). Tiebreaks: +40 net bytes
across the 22 (45 saved on winners, −5 on the honest C7-nulls; +44 at
the stricter gate), median 0.775 at both gates. **The fresh-seed
replication (WP-P7-R) confirms this recommendation's basis — the
win's existence and floor-shrink mechanism replicate (15/21 strict
wins, median 0.687) — while re-scoping the ≥ 25% magnitude to the
original fight set (§5.0's dated re-scope).** The recommendation is
conditional on nothing measured: the rules are code-resident and
exact (per-step ε = 0 certificates), the only side cost is the
+1-byte permutation tag — charged even when canonicalization saves
nothing. *Scope:* it represents the function on the certified box
(§5.0 caveat ii) — the quantity every certified-error claim in this
programme scores.

**Top-2: P1-TJ, the conveyable sibling-anchor route** — by the frozen
rank-by-wins rule (1 self-costed strict win: xor4-a1-s2, 7 → 6 bytes
at ε = 31869/1048576). The pre-registered conveyable condition,
verbatim: the TJ route wins **only when a sibling net is being
conveyed anyway** — the anchor rides along for its own sake, so its
cost is not charged to the prediction. Absent a conveyed sibling, the
best measured option on a structure-free net is the entropy-coding
baseline itself (row zero) — which dominates every other family
measured (median ratios 2.14–7.71× against it).

**The final honest-kill headline (the directive's deliverable).** The
directive authorized the expectation in advance: *all predictors lose
⇒ publishable finding.* The bake-off realized it — and sharpened it:
at toy scale, on this corpus, at matched certified error, **every
weight-prediction family loses to entropy coding the raw quantized
weights, by a proved law** (H032: the parameter field exceeds the
structure's entire information content — L2, with the K\* = ∞ and
L3-refuted ledgers as the amortization refutations from every side).
**But the entropy floor of the weights is not the floor of the
function:** exact structural canonicalization — deleting the
box-dead units half the trained corpus carries, by code-resident
rules, with every side cost charged — beats that floor on 17 of 22
trained nets (median 0.775, +40 net bytes, robust at both gates;
existence REPLICATED on fresh seeds — 15/21, median 0.687 — with the
≥ 25% magnitude honestly re-scoped to the original fight set,
§5.0). Prediction cannot pay at this scale; structure does. The two
statements are the bake-off's single deliverable: a negative with a
proved mechanism, and the positive boundary datum that reshapes it.
