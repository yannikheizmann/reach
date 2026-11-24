# H033c — the subdivision-depth probe — PREREGISTRATION (write-first, frozen BEFORE any run)

Probe lane for
`hypotheses/H033-certified-epsilon-one-sided-scaling.md` (the
subdivision rung of the certified-ε boundary probe). Parent record: plain IBP and fixed-rule
CROWN both measured DEAD at the 1/16 gate (H033, H033b); subdivision is
the record's named open remainder, carried by an UNMEASURED "fixes toy
scale trivially" assumption. This probe replaces the assumption with a
measurement. All results PROVISIONAL (§18/§28) until the orchestrator
adjudicates.

**Plain-language question:** subdivision + plain IBP certifies
anything in the limit (the exact scan is k → ∞), but WHAT DOES IT COST
AT THE 1/16 GATE, in leaves, on the toy corpus — is the record's
"trivially" true, or does the certified-bound route already need
near-partition-resolution in 2D? **Goal property: STORAGE (the
certified-comparison route); scale: trained toy corpus, B = [−2,2]².**

## 1. BINDING conventions

### 1.1 Corpus — the WP-H §1.1 convention verbatim

The frozen exp-024 census population: 36 TRAINED nets (4 tasks × 3
archs × 3 seeds) + 9 random controls, rebuilt DETERMINISTICALLY from
`experiments/exp-024-trained-net-scale-probe/census.py` (IMPORTED via
importlib, never re-transcribed); random controls used ONLY for the
loader controls. Population object = the RATIONALIZED net (k/256).
Loader-divergence controls P1–P4 (WP-H §4, verbatim): key sets ==
frozen exactly; sizes equal; recomputed drift BITWISE equal to frozen
drift_f on 45/45 and ≤ 1/16; final_mse bitwise equal on 36/36. Any
mismatch = BLOCKER.

### 1.2 Imports (frozen reference data — NEVER recomputed)

- **Exact ε:** ε_cert(net, b) imported per (net, b) from
  `audits/wp-harness-protocol/results-wph.json`,
  trained[tag].curve[b].err (string → Fraction). NO recomputation of
  any certified ε anywhere in this lane (the P-R machinery check
  below re-derives only the CHALLENGER quantity ε_IBP, never ε_cert).
- **Byte curve:** ent_bytes(net, b) imported from the same curve;
  bytes* fields imported AND re-derived (P-import, verbatim H033 §4).
- **Plain-IBP per-point ε:** ε_IBP(net, b) imported per (net, b) from
  `audits/h033-ibp-looseness/results-h033.json`,
  trained[tag].per_b[b].eps_ibp — used for the §3 scoping AND as the
  machinery-equality target (P-R).
- **Certified-constancy classification:** the 14 const_tags from
  `audits/wp-p1-shared-template/results-wpp1.json`; the 22
  certified-nonconstant trained nets = complement (P-class).
- **Box B = [−2,2]², sweep b ∈ {0..10}, gate ε = 1/16, identity datum
  ε = 0 at b = 8** — all frozen by the parent skeletons; q_b(v) =
  floor(2^b·v + 1/2)/2^b (HC4-pinned).

## 2. The instrument: adaptive quadtree subdivision + plain IBP per leaf

Difference network, per-subbox propagation, guards: ALL VERBATIM the
H033 §2 machinery (`audits/h033-ibp-looseness/executor.py`, commit
778ff03), with ONE generalization: the input intervals are the SUBBOX
(x0-then-x1 as declared below), not the full box. The root call on the
full box IS plain IBP (P-R pins this equality).

- **Subbox:** S = [a0,b0]×[a1,b1], exact rational endpoints (dyadic
  under bisection). Per subbox: plain IBP bound ε_IBP(S) = max(|lo|,|hi|)
  of the difference-output interval over S (exact Fractions; a float
  in a value path raises — RED-verified in the parent, re-verified here).
- **Split rule:** split S iff ε_IBP(S) > gate (strict); a leaf with
  ε_IBP(S) ≤ gate is CERTIFIED. Quadtree split: bisect x0-then-x1 (both
  dimensions), 4 children enumerated in lex order
  (x0-lo/x1-lo, x0-lo/x1-hi, x0-hi/x1-lo, x0-hi/x1-hi); worklist =
  LIFO stack, children pushed in reverse lex order so processing is
  DFS in lex order. The terminal leaf set is canonical (a box is split
  iff its own bound exceeds the gate; the created-box set is
  order-independent), so the leaf count at termination is a function
  of (difference net, gate) only — RED-order verifies this.
- **Leaf budget cap 8192:** a split is performed only if
  partition_size + 3 ≤ 8192 (partition = certified leaves + pending).
  If uncertified boxes remain when no split fits the budget:
  INFEASIBLE AT CAP (recorded honestly, with the leaf count at stop).
- **Soundness (inherited, H033 §2):** every leaf bound ≥ the true sup
  of |D| on that leaf ⇒ max over the final partition ≥ ε_cert.
- **Convergence (the load-bearing theorem).** For a box of width w
  (max side), every propagated unit interval has width ≤ L·w with L =
  the layer-wise Σ|w| constant (induction: a linear form's interval
  width ≤ Σ|w_j|·width_j; ReLU does not increase width), and the
  output interval contains the true range ⇒ the leaf bound is within
  L·w of the pointwise |D|. Uniformly on compact B: leaf bounds →
  sup|D| = ε_cert as the partition refines. Hence IF ε_cert < gate
  strictly, a finite certified leaf count EXISTS; if ε_cert > gate, NO
  sound certificate below the gate exists at ANY leaf count.
- **Mechanism (CORRECTED from the lane note — never silently):** the
  lane note says IBP is exact on kink-free subboxes. It is NOT: the
  dependency problem survives kink-freeness (witness: H033's HC3 —
  relu(x1) vs relu(relu(2x1)/2) on any subbox with x1 ≥ 0 is
  kink-free with true difference 0, yet the propagated bound is the
  box width > 0; interval subtraction [a,b]−[a,b] ≠ [0,0]). The leaf
  count is governed by the PL kink arrangement (which fixes the
  per-leaf true sup and where refinement concentrates) AND the
  interval-width decay of the dependency gap (∝ width, halving per
  level ⇒ ≈ 4^depth leaves under near-uniform refinement). The
  measurement quantifies exactly their product.

## 3. Pre-registered scoping (frozen; declared bias)

Per net, the measured quantity is:

  leaf_count(net) := min over the THREE budgets with smallest imported
  ε_IBP(net, b) (ties broken by b ascending) of the leaf count needed
  to certify ε ≤ 1/16 at that budget (cap 8192).

- **Selection is deterministic** (sort key (ε_IBP exact, b)); the
  three budgets are recorded per net. Rationale: the budgets where
  plain IBP is least loose are the best candidates for cheap
  subdivision; running all 11 budgets × 36 nets is not needed for the
  frozen bars.
- **Exact-feasibility precondition (soundness-derived):** if the
  IMPORTED ε_cert(net, b) > 1/16, no sound certificate exists at that
  budget — recorded INFEASIBLE-BY-PRECONDITION, no subdivision run
  (§2 convergence). ε_cert = gate exactly: run (certification then
  requires every leaf bound = gate; cap-burn expected, recorded).
- **Memoization (pure):** budgets with identical quantized nets
  (e.g., b ∈ {8,9,10} are identity on trained nets) give identical
  difference nets ⇒ identical runs; memoized by canonical
  serialization of (ref layers, cand layers, gate). No semantic
  change.
- **THE SCOPING BIAS, declared pre-run from the imported data:** the
  three smallest-ε_IBP budgets can ALL be exact-infeasible at 1/16
  even when other budgets are exact-feasible. By inspection of the
  imported frozen results, this occurs for ≥ 3 of the 22 nonconstant
  nets — fold-a1-s0 (scoped {0,1,2}: exact ε ≈ 0.39/0.61/0.39 > 1/16),
  pwl3-a2-s0 (scoped {1,3,4}: ≈ 0.48/0.19/0.096), xor4-a0-s0 (scoped
  {0,2,3}: ≈ 0.52/0.21/0.13) — so these nets register infeasible under
  the frozen scoping and the SUBDIVISION-DEEP bar's "any net
  infeasible" clause fires FROM SCOPING ALONE, whatever the measured
  leaf counts say. The report MUST decompose per-net infeasibility
  into infeasible-by-precondition (a scoping artifact, NOT a depth
  datum) vs infeasible-at-cap (a genuine depth datum); the
  depth-vs-dimension frontier is carried by the measured leaf counts
  on the nets with exact-feasible scoped budgets. Recorded per net
  (context, no extra runs): whether ANY budget in the full sweep is
  exact-feasible at 1/16 (imported).
- Scoped gate runs are recorded for all 36 trained nets (the 14
  constants are cheap context); the FROZEN BARS use the 22
  certified-nonconstant nets only.

## 4. The identity datum (frozen)

Leaf count to certify ε = 0 at b = 8 (exact ε is EXACTLY 0 there —
identity quantization), gate 0, cap 8192, for ALL 36 trained nets. A
leaf certifies 0 iff its propagated output interval is exactly
[0,0] — at identity this happens iff every output-connected path is
interval-degenerate on the leaf (typically: both branches fully in
their dead zone, output biases equal). The 12/36 point-collapsed nets
(parent E0-IBP) certify with 1 leaf; the prediction for the rest is
infeasible at cap (the active region of a nonconstant net admits no
finite dead-zone cover), but intermediate leaf counts are possible
and recorded — surprises never silent.

## 5. Hand cases + RED controls (the smoke battery; run first)

Expected values computed BY HAND here (exact rationals), reusing the
H033 HC nets verbatim. Subbox analysis of HC2 (A = relu(x1), B =
relu(x1)+1/4): on a subbox, ma = max(a1,0), mb = max(b1,0); out =
[1/4 + ma − mb, 1/4 + mb − ma]; bound = 1/4 + (mb − ma). So: subbox ⊆
x1 ≤ 0 ⇒ bound 1/4; a1 ≥ 0 ⇒ 1/4 + width; crossing ⇒ 1/4 + b1. Root
= 9/4 (parent HC2 ✓).

- **HC-S1 (HC2, gate 1/2):** level-1 x1 ≤ 0 leaves certify (1/4);
  x1 ≥ 0 halves carry bound 1/4 + width, split until width = 1/4
  (depth 4) where bound = 1/2 = gate ⇒ certified (split iff STRICTLY
  above). Leaves = 2 (depth 1) + 128 (depth 4) = **130**. FROZEN.
- **HC-S2 (HC2, gate 9/4):** root bound 9/4 ≤ gate ⇒ **1 leaf**.
- **HC-S3 (HC2, gate 1/4, smoke cap 64):** exact ε = 1/4 = gate;
  precondition does not fire; every a1 ≥ 0 or crossing leaf has bound
  > 1/4 strictly at any width ⇒ **infeasible at cap** (negative-side
  leaves certify at 1/4; the stop count is order-tied, not frozen).
- **HC-S4 (HC3 identity witness, gate 0, smoke cap 16):** subboxes ⊆
  x1 ≤ 0 certify ([0,0]); every subbox touching x1 > 0 has bound =
  width > 0 ⇒ **infeasible at cap** (partial certification observed).
- **HC-S5 (HC1 tent, gate 2):** root bound 2 ≤ 2 ⇒ **1 leaf**.
- **HC4:** quantization tie pins verbatim (q_0(1/256)=0, q_0(1/2)=1,
  q_0(−1/2)=0, q_1(3/4)=1, q_1(1/3)=1/2).
- **RED-order:** HC-S1 re-run with children pushed in lex order
  (corrupted order) ⇒ leaf count MUST still be 130 (canonicality).
- **RED-unsound (eager ReLU, HC1, gate 1/8):** the parent's eager
  rule gives root bound 0 ⇒ certifies with 1 leaf, but exact ε = 1 >
  1/8 ⇒ the certificate-validity check (certified ⇒ imported exact ≤
  gate) MUST fire.
- **RED-float:** a float weight in a difference-net value path raises.
- **Root-equality:** the subdivision root bound == the parent's
  ibp_eps on HC1/HC2/HC3 (2, 9/4, 2) — machinery equality.
- Determinism: the battery re-run in-process ⇒ byte-identical.

## 6. Production self-checks (P-bars; any failure = KILL, record, stop)

- **P1–P4:** loader controls (§1.1) verbatim.
- **P-import / P-class:** frozen wph/wpp1 integrity, verbatim H033 §4
  (36 keys, 11-point curves, err strings parse exact, bytes*
  re-derivation, 14+22 partition).
- **P-import-H033:** the imported results-h033.json integrity — 36
  trained keys, per_b 11 rows with b == index, eps_ibp/eps_exact parse
  as exact Fractions, sound flags true on 396/396, ε_IBP constant
  across b ∈ {8,9,10} per net (the parent's E0-IBP property).
- **P-R-396 (machinery equality):** this lane's root-box evaluator on
  ALL 36 × 11 (net, b) points == the IMPORTED ε_IBP(net, b) EXACTLY
  (string equality). This re-derives the challenger quantity only —
  never ε_cert.
- **P-S-396 (soundness):** on all 396 points, recomputed root bound ≥
  IMPORTED ε_cert (one-sided; exact never recomputed).
- **Per-run bars:** for EVERY subdivision run (gate runs + identity):
  root bound ≥ imported ε_cert (P-S-run); the max over the final
  partition ≥ imported ε_cert; if the run CERTIFIES, imported ε_cert ≤
  gate (P-S2-run validity — the RED-unsound production analog; any
  violation = KILL).
- **P7:** the full registered computation run twice in-process ⇒
  byte-identical serialization.

## 7. Frozen bars (never shopped)

- **per-net leaf count:** §3 (min over the three scoped budgets;
  budgets infeasible-by-precondition or at-cap contribute no value).
  A net is INFEASIBLE iff none of its three scoped budgets certifies.
- **SUBDIVISION-CHEAP** iff all 22 nonconstant nets are feasible AND
  the median per-net leaf count ≤ 64 at 1/16 (the record's
  "trivially" confirmed; the depth-vs-dimension question becomes the
  frontier).
- **SUBDIVISION-DEEP** iff the median ≥ 4096 OR any of the 22 nets is
  infeasible at the 8192 budget (the certified-bound route needs
  near-partition-resolution even in 2D — the law's strongest rung).
  The two cannot both register (64 < 4096; feasibility is checked
  first).
- Otherwise **MIXED**, with exact numbers, the infeasibility
  decomposition (precondition vs cap), no smoothing. The median is
  reported over the feasible per-net minima with the feasible count;
  when any net is infeasible the DEEP clause governs the verdict and
  the median is context.
- **Identity datum (no bar, a datum):** leaf counts at gate 0, b = 8,
  all 36 nets; the count of 1-leaf nets, the count infeasible at cap,
  any intermediate values, and the max certified-leaf bound at stop.

## 8. Predictions (stated before the run, both ways honest)

- **Verdict: DEEP is expected a priori** — the scoping-precondition
  infeasibility of ≥ 3 nets (§3) fires the DEEP clause deterministically
  from imported data, independent of any subdivision run. The
  measurement's substance is therefore the per-net leaf counts.
- **Leaf counts:** the identity budgets (scoped for most nets) start
  from ε_IBP up to ≈ 9.8 vs gate 1/16 (ratios up to ≈ 157×); with
  near-uniform width-decay refinement, depth ≈ log2(4·L/gate) ⇒
  several nets projected OVER the 8192 cap (4^7 = 16384), others in
  the 4^2–4^6 band. Honest both ways: if the kink arrangement
  concentrates the sup and local interval constants are small away
  from it, adaptive relief could pull medians into the 64–4096 MIXED
  band; CHEAP (median ≤ 64) would require near-exact per-leaf
  behavior — the least likely outcome, and exactly the assumption
  this probe retires.
- **Identity datum:** 12 one-leaf nets (the point-collapsed class),
  the rest infeasible at cap; any exception is recorded loudly.

## 9. Executor + outputs + discipline

One script (`executor.py`), ONE process, `nice -n 19`, ≤ 30 CPU-min
budget. Estimate basis (measured on this machine, 2026-11-22): 207 µs
per subbox IBP evaluation on the widest corpus arch with 1/256-weight
nets ⇒ worst-case registered-run load ≈ (24 identity cap-burns + ~40
scoped gate runs) × 8192 evals × 2 (in-process determinism) + corpus
rebuild ×2 ≈ 1.1M evals ≈ 4 CPU-min + rebuild ≈ 5–8 CPU-min total.
If the projection had exceeded 30 CPU-min the lane STOPS and reports
the estimate instead of running (census job PID 55101 owns the heavy
slot — never touched).

Outputs: `results-h033c.json` (compact, one line per net: scoped
budgets with imported ε_IBP/ε_cert/ent_bytes, per-budget status and
leaf counts, per-net minimum, infeasibility decomposition,
exact-feasible-anywhere flag, identity datum; bars + verdicts),
`run-output-h033c.txt` (verbatim stdout), `report.md` (verdicts per
frozen bars; the 22-net table; the identity datum; controls; surprises
never silent; clock stamps verbatim from `date`). **Line budget:
results-h033c.json + report.md sum ≤ 150 lines, `wc -l`-verified
BEFORE the artifact commit** (the JSON is written compactly, one line
per net, to fit; the verbatim run-output file is not line-limited).

Smoke battery first; the registered run proceeds only if the battery
behaves as preregistered. Lane touches only
`audits/h033c-subdivision-depth/`; targeted git add only (never `git
add -A`; never stage `oversight/` or `hypotheses/`). Commit order:
this skeleton FIRST (frozen bars committed BEFORE the executor), then
executor, then run artifacts; push each milestone. Commit messages:
scientific outcome in ≤ 3 sentences. PROVISIONAL until the
orchestrator adjudicates.
