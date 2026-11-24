# NOTE-9 — The certified-ε boundary law: no standard certified-bound class serves the exact-function-error standard at even toy scale (three rungs measured, all adjudicated)

**Consolidated mathematical note. Draft composed 2026-11-22.**
**Status: COMPLETE — all three rungs (H033a plain interval propagation,
H033b fixed-rule CROWN, H033c adaptive subdivision + intervals)
executed under frozen pre-registrations and ADJUDICATED ACCEPT at
the machine record (first-hand recomputation of every load-bearing
count). The parent hypothesis record is
`hypotheses/H033-certified-epsilon-one-sided-scaling.md`; the probe
artifacts are `audits/h033-ibp-looseness/`,
`audits/h033b-crown-looseness/`, `audits/h033c-subdivision-depth/`.**
**Audience: an outside mathematician/ML researcher with no access
to this project's internal machinery.** Every load-bearing number
carries an exact repository path or was re-pulled from the frozen
artifacts at composition.

**Plain-language question (§30 rule 22):** to certify that a cheaper
representation of a small neural network is "close enough" to the
original — worst-case over all inputs in a box — do we need the
exact worst-case error, or can the standard cheap certified-bound
machinery (the kind used for adversarial-robustness certificates)
do the job at a small measurable cost? Goal property: **storage**
(the error standard of every certified-storage claim in this
programme); scale: **toy** (the 36-net exp-024 trained cohort; the
payoff question is real-net).

---

## 0. Abstract (plain language)

Every certified-storage or certified-substitution claim in this
programme is scored against a gate of the form ε ≤ 1/16 (or 1/256),
where ε is the worst-case |f − g| over the input box, computed
EXACTLY in rational arithmetic by an overlay-vertex scan (the
"exact instrument"). The exact scan is exponential in the box
dimension — the binding reason the certified pipeline is toy-scoped.
The gate is ONE-SIDED: a certified UPPER bound would suffice. The
standard certified-bound hierarchy computes exactly such upper
bounds in polynomial time. We measured, on the frozen corpus, what
happens when the hierarchy replaces the exact instrument: **all
three measured rungs fail catastrophically, and the failure has one
mechanism.** Plain interval bound propagation certifies the 1/16
gate on 0/22 nonconstant nets (best-case bound median 3.70 vs the
0.0625 gate). Fixed-rule CROWN backward linear bounds: 0/22 (median
best-case 2.74) — and CROWN does not even dominate plain intervals
pointwise (tighter on 157 of 396 points, looser on 108). Adaptive
subdivision (quadtree, exact rational intervals per leaf, 8192-leaf
budget): 16/22 still infeasible at the gate; where feasible the
median leaf count is 1684 (vs a "cheap" bar of 64). The mechanism is
the classical interval DEPENDENCY problem, sharpened into a law by
the identity datum: at budgets where the candidate equals the
original EXACTLY (so the true error is 0), no measured rung can
confirm this — not even subdivision at 8192-leaf resolution on ANY
of the 22 nonconstant nets — because confirming a difference is
identically zero requires the marginal dependency error to collapse
EVERYWHERE, which is precisely what the exact instrument's
machinery does by construction and what bound-propagation classes
do not. **The law: for the certified-ε standard, exactness is not a
toy-scale convenience; it is the only measured instrument that
works, at every rung of the standard certified-bound hierarchy.**
One recorded counterflow: subdivision DOES repair interval
cancellation on the certified-constant class (two constant nets
certify ε = 0 at 7 and 19 leaves where full-box intervals are
strictly positive) — refinement has real power exactly where the
function is degenerate, and loses it exactly where the function is
not.

## 1. Definitions (self-contained)

**The corpus.** 36 trained toy ReLU networks (4 regression tasks ×
3 architectures × 3 seeds, widths ≤ 4, depth 2–3 hidden layers,
2 inputs, 1 output), rebuilt deterministically from the frozen
registration artifact
`experiments/exp-024-trained-net-scale-probe/census.py` with weights
rationalized to k/256. The honest fight set is the **22
certified-nonconstant** nets (the certified-constant 14 are excluded
from bars; the classification is the first-hand certified closure in
`audits/wp-p1-shared-template/results-wpp1.json`).

**The quantized candidates and the exact instrument.** For budget
b ∈ {0..10}, q_b(v) = floor(2^b·v + 1/2)/2^b (ties toward +∞)
quantizes every weight; b ≥ 8 is the identity (weights are k/256).
The certified error ε_cert(net, b) = sup_{x ∈ B} |f_{q_b(w)}(x) −
f_w(x)| on the box B = [−2,2]², computed EXACTLY in rational
arithmetic by the overlay-vertex scan of the WP harness
(`audits/wp-harness-protocol/`, skeleton §1; the certified
instrument of record for the whole programme). All exact ε values
and byte curves used below are IMPORTED from
`audits/wp-harness-protocol/results-wph.json` — never recomputed by
the probes.

**The difference network.** D(x) = f_{W′}(x) − f_W(x), encoded as
the two-branch network over the shared input x; each branch carries
its own units; the output is one linear form over both branches'
last hidden layers. The certified-bound classes are applied to D
with NO symbolic preprocessing and NO cancellation of identical
subnetworks — the honest steel-man of the class.

**The ε-standard (the thing being priced).** A representation is
admissible at gate g iff a CERTIFIED upper bound on sup_B|D| is ≤ g.
The exact instrument computes the supremum itself; the challengers
compute upper bounds. Soundness (never violated in any run, checked
per-point: H033a/b P-S 396/396; H033c per-run P-S/P-S2 plus the
P-R-396 machinery-equality control) means every challenger bound is
≥ the imported exact ε.

## 2. The three rungs (each frozen before its run; all adjudicated)

### 2.1 Rung 1 — plain interval bound propagation (forward mode)

Interval enclosures propagated layer by layer (linear forms:
term-wise = exact per form; ReLU: the monotone enclosure
[max(lo,0), max(hi,0)]). ε_IBP = max(|lo|, |hi|) of the output form
over the doubled last-hidden-layer box.
**Result (`audits/h033-ibp-looseness/`, registered run 9fc439f):**
0/22 nonconstant nets certifiable at 1/16 at ANY budget in the sweep
(the frozen IMPOSSIBLE bar was ≥ 12/22); best-case per-net bound
median 3.70 vs the 0.0625 gate (best net 2.95×, worst 157×); at
identity budgets (b ≥ 8, true ε = 0) the bound is strictly positive
on all 22 (up to 39.6). The price lands exactly on the fight
population: 13/14 certified-constant nets certify at 1/16 with
penalty 0; the one exception (pwl3-a1-s1) is constant by
cancellation.

### 2.2 Rung 2 — fixed-rule CROWN (backward linear bounds)

Symbolic linear forms in x propagated backward with the standard
fixed CROWN relaxations (crossing ReLU over [lo,hi]: upper = secant
λ(z − lo), lower = λz with λ = hi/(hi−lo); sign-rule per-term
assembly). The shared-x coefficients of the two branches subtract
EXACTLY, so input-level correlations are tracked — the rung's
entire hope. Corner evaluation over B is exact for linear forms.
**Result (`audits/h033b-crown-looseness/`, registered run c02e886):**
0/22 at 1/16; best-case median 2.74 (best net 3.10×); identity-blind
on 24/36 (max ≈ 54.9); soundness 396/396. Recorded as data:
fixed-rule CROWN does NOT dominate plain IBP pointwise — tighter
157, equal 131, looser 108 of 396 points. Two dated pre-run
corrections in the record: the HC3 hand value 4/3 → 1 (the shared-x
coefficients cancel exactly — the one real gain of the rung, visible
only on that witness) and the RED-control pin 3/4 → 1/4 (caught by
the smoke battery refusing to run).

### 2.3 Rung 3 — adaptive subdivision + intervals per leaf

Adaptive quadtree splitting of B (deterministic order), plain IBP
per subbox, splitting only leaves whose bound exceeds the gate;
per-net leaf count at 1/16 minimized over the three
smallest-plain-IBP-ε budgets (scoping pre-registered; its bias
decomposed honestly: exactly 3 nets — fold-a1-s0, pwl3-a2-s0,
xor4-a0-s0 — are infeasible by the scoping precondition alone).
**Result (`audits/h033c-subdivision-depth/`, registered run
a211168):** 16/22 infeasible within the 8192-leaf cap (13 at-cap on
exact-feasible budgets — genuine depth data); the 6 feasible minima
{55, 1405, 1651, 1717, 3631, 3697} have median 1684 (the CHEAP bar
was 64). **All 22 identity-infeasible at cap.** The rung's
mechanism note was corrected BEFORE the run (the orchestrator's
prompt claimed "IBP is exact on kink-free subboxes" — FALSE, the
HC3 witness refutes it: the output form's marginal hidden-layer
boxes remain larger than the true 2-dimensional trace even when
every unit is sign-definite; the lane froze the correction in the
skeleton, commit 33d4689).

## 3. The mechanism: identity-blindness is the dependency problem

Each rung's inability to certify ε = 0 at the identity budgets is
the sharpest form of the classical interval dependency problem, and
the identity datum of rung 3 turns it into a law-like statement.
At identity, D ≡ 0 pointwise; a kink-free leaf would give an exact
0 ONLY IF the difference form's evaluation over the marginal
hidden-layer box collapsed — but the marginal box is a product over
units whose values are coupled through the shared 2-dimensional x,
so the term-wise evaluation overestimates by the width of that
coupling. Confirming D ≡ 0 by refinement therefore requires
shrinking every leaf until the coupling widths vanish — i.e.,
resolving the function's full piecewise structure — which is
exactly what the exact overlay-vertex scan computes once, by
construction. The empirical proof: a net that certifies the 1/16
GATE in 55 leaves (bump-a0-s1) still cannot certify self-equality at
8192 leaves. **Cheap bounds lose exponentially to the geometry they
refuse to compute.**

## 4. The recorded counterflow (refinement repairs cancellation)

Subdivision strictly dominates full-box intervals on the
degenerate class: pwl3-a1-s1 (constant by cancellation — the one
constant net even full-box IBP could not certify) reaches ε = 0 at
**7 leaves**; pwl3-a2-s1 at 19. Refinement has genuine power
exactly where the function is degenerate (unit enclosures collapse
quickly with box diameter) and loses it exactly where the function
is not. This is the same asymmetry the bake-off's canonical-form win
exposes from the other side (NOTE-8 §5.0): degenerate structure is
where cheap methods pay.

## 5. The law, stated exactly, with scope

**Law (measured; three adjudicated rungs).** For the certified-ε
standard on the 22-net nonconstant fight set: no measured rung of
the standard certified-bound hierarchy (forward intervals; backward
fixed-rule linear bounds; their adaptive-subdivision refinement at
8192-leaf resolution) certifies the 1/16 gate on more than 6/22
nets, and none confirms exact self-equality on ANY of the 22, while
the exact rational instrument certifies every one of these
quantities exactly.

**Scope, stated exactly.** (i) Toy scale, 2 inputs, widths ≤ 4 — the
law is a fortiori evidence for, not a proof about, higher
dimensions. (ii) The FIXED-rule CROWN and PLAIN-subdivision variants
only: α-optimized slopes (needs an exact LP) and joint
pair-coupled relaxations (exploiting the two branches' shared
input geometry in (s,t)-space) are unmeasured and are the honest
open rungs; both are cost-escalating implementations. (iii) The law
concerns the ε-STANDARD of certified storage/substitution — it does
not impugn certified-bound machinery for its home use (local
adversarial robustness certificates, where the region is a small
ball around a data point and the loose constants are tolerable).
The gap is a statement about what the ε-standard demands (a GLOBAL
sup over a large box, of a DIFFERENCE of two networks, at
gate-scale precision), not about the machinery in the abstract.

## 6. Nearest prior works (≥3, exact deltas; from the logged scans)

1. **Gründler, Maibaum & Petersen, "Certified and accurate
   computation of function space norms of deep neural networks"
   (arXiv:2603.06431, 2026).** Owns: certified GLOBAL function-space
   quantities (L^p, Sobolev norms) for NNs via interval arithmetic +
   adaptive Dörfler marking + certified quadrature, at practical
   scale. Delta: they certify INTEGRAL norms of a single network to
   a requested accuracy, with accuracy the deliverable; our rungs
   price whether the same machinery family can serve a STORAGE
   GATE (sup of a difference of two networks, one-sided, at fixed
   byte-relevant thresholds) — a different question with a
   measured negative answer at every cheap rung. H033c's adaptive
   quadtree is the 2D toy instance of their refinement idea; the
   leaf-count distribution (median 1684 where feasible, 16/22
   infeasible at 8192) is the datum their scale-first framing does
   not state.
2. **The IBP / CROWN / α-CROWN / auto_LiRPA line (fast certified
   output enclosures).** Owns: polynomial-time certified bounds at
   real-network scale, engineered for local robustness balls.
   Delta: applied to point-neighborhood enclosures of a single
   network, never to (a) the GLOBAL sup of the DIFFERENCE of two
   candidate representations over a whole box, nor (b) as the
   admissibility standard of a storage comparison. The composition
   ("bound-propagation as the ε-standard of a representation
   bake-off") and its measured failure (0/22, 0/22, identity-blind)
   are unclaimed as far as the logged scans show
   (`knowledge/frontiers/NOVELTY-SCAN-LOG.md`, 2026-11-22 entries).
3. **Complete verification: Bunel et al., JMLR 2020 (BaB); Jordan et
   al., NeurIPS 2019 (GeoCert).** Owns: EXACT verification of PLNN
   properties, with the recorded verdict that complete methods are
   NP-complete and "still far from scaling to realistic networks".
   Delta: our exact instrument sits deliberately inside their
   intractability shadow, and this arc's contribution is the
   observation the verification literature's exact-vs-cheap
   dichotomy does not surface for THIS use: the ε-standard is
   ONE-SIDED (upper bounds suffice), so the polynomial class was
   a live hope — and the measurement kills it, not the complexity
   theory: the cheap classes fail at TOY scale where everything is
   tractable, by the dependency mechanism (§3).
4. **(Context for the counterflow.)** The pruning/cancellation
   literature on degenerate units owns the observation that trained
   nets carry removable structure; the delta in §4 is the
   certified-degenerate datum: refinement repairs EXACT
   cancellation-constancy at single-digit leaf counts — the
   certified-constant classification's one IBP failure class is
   curable by 7 leaves.

## 7. Consequences for the programme

1. **The exact instrument is not replaceable at any measured rung**
   — the certified instrument of record for ε-classification,
   identity, and storage scoring keeps its role with a measured
   law behind it (previously: an unexamined convenience of toy
   scale).
2. **The real-net certified-storage question stays parked** — it
   now carries a precise unlock condition: an instrument that
   computes or tightly bounds global box-sup of network differences
   at gate precision at real-net scale; the two unmeasured rungs
   (α-LP, joint pair relaxations) are the named candidates, both
   cost-escalating; subdivision is measured and ruled out (the
   dimension curse compounds the §3 mechanism).
3. **The boundary theory of when exactness is cheap (GOAL §27 scope
   ii) gains its second consolidated pillar** (with NOTE-6): at toy
   scale, exactness is cheap (the overlay scan is milliseconds on
   these nets) and the cheap classes are not — the frontier's
   question is where this crossover moves as dimension grows, and
   the identity datum predicts it moves WITH the dependency
   problem's dimension exponent, not with the kink count.

**Verification posture.** All three probes ran under frozen
pre-registrations (both-way bars committed before executors), with
imported frozen references (exact ε from results-wph.json; plain-IBP
ε cross-checked by the P-R-396 machinery-equality control),
per-point soundness bars, hand-computed smoke witnesses, RED
corruption controls that fired, determinism ×2 byte-identical runs,
and first-hand adjudication at the machine record (every
load-bearing count recomputed independently at adjudication time).
Three dated corrections are preserved on the record: two
hand-value/pin corrections caught by pre-run controls, one
line-count miscount corrected immediately after the run.
