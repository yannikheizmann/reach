# H033 — the IBP looseness probe — PREREGISTRATION (write-first, frozen BEFORE any run)

Probe lane for hypothesis `hypotheses/H033-certified-epsilon-one-sided-scaling.md`
(embryonic, scan done 2026-11-22). All results PROVISIONAL (§18/§28)
until the orchestrator adjudicates.

**Plain-language question:** the bake-off's ε-gates are ONE-SIDED (a
certified UPPER bound on sup_B|f − g| suffices). Plain interval bound
propagation computes such upper bounds in time linear in the net. How
many BYTES does that cheapness cost, measured against the frozen
exact-rational ε values? **Goal property: STORAGE; scale: trained toy
corpus.** The exact frozen values are IMPORTED, never recomputed.

## 1. BINDING conventions

### 1.1 Corpus (deterministic rebuild, the WP-H §1.1 convention verbatim)

The frozen exp-024 census population: **36 TRAINED nets** (4 tasks × 3
archs × 3 seeds), rebuilt DETERMINISTICALLY from the registration
artifact `experiments/exp-024-trained-net-scale-probe/census.py`
(IMPORTED via importlib, never re-transcribed); the 9 random controls
are rebuilt too and used ONLY for the loader controls. The population
object is the RATIONALIZED net (k/256 exact weights). Loader-divergence
controls P1–P4 (WP-H §4, verbatim): trained/random key sets == frozen
exactly; sizes equal; recomputed drift BITWISE equal to frozen drift_f
on 45/45 and ≤ 1/16; final_mse bitwise equal on 36/36. Any mismatch =
BLOCKER. The probe's IBP run consumes the 36 TRAINED nets only
(H033's declared population); random controls carry no IBP numbers.

### 1.2 Imports (frozen reference data — NEVER recomputed)

- **Exact ε:** ε_cert(net, b) := sup_{x∈B}|f_W − f_W′_b|, B = [−2,2]²,
  exact rational, imported per (net, b) from
  `audits/wp-harness-protocol/results-wph.json`,
  trained[tag].curve[b].err (string → Fraction). NO recomputation of
  any certified ε anywhere in this lane.
- **Byte curve:** ent_bytes(net, b) imported from the same curve
  (identical quantized symbols ⇒ identical bytes; importing forbids
  byte shopping). bytes*(ε) fields imported AND re-derived from the
  imported curve as an import-integrity check (P-import).
- **Certified-constancy classification:** the 14 certified-constant
  tags from
  `audits/wp-p1-shared-template/results-wpp1.json`
  classification.const_tags (the orchestrator's first-hand certified
  closure; fold-a1-s0 NONconstant); the **22 certified-nonconstant**
  trained nets = complement (asserted: 14 + 22 = 36).
- **Box B = [−2,2]², sweep b ∈ {0..10}, gates ε ∈ {1/16, 1/256}**
  (exact Fractions), q_b(v) = floor(2^b·v + 1/2)/2^b (ties toward +∞)
  — all frozen by the WP-H skeleton §1; the HC4 battery pins q_b.

## 2. The challenger instrument: plain IBP on the difference network

For reference W and candidate W′ = W′_b, the **difference network**
D(x) := f_{W′}(x) − f_W(x), encoded as the joint two-branch network:
input x ∈ R²; hidden units h1′, h2′ (candidate branch) and h1, h2
(reference branch); output unit = W3′·h2′ + b3′ − W3·h2 − b3 (a single
linear form). NO symbolic preprocessing, NO correlation tracking, NO
cancellation of identical subnetworks — plain IBP, the H033 record's
declared challenger.

**Propagation (exact rational interval arithmetic — DECLARED EXACT;
no floats, no outward rounding; soundness is structural, not
rounding-based; a float in a value path raises, RED-verified):**
- input intervals [−2,2], [−2,2];
- each unit's pre-activation interval = the term-wise interval
  evaluation of its linear form Σ_j w_j·[lo_j, hi_j] + bias over the
  incoming interval box (a single linear form ⇒ this IS its exact
  range over that box);
- ReLU enclosure relu([lo,hi]) := [max(lo,0), max(hi,0)] (monotone ⇒
  exact enclosure of the given interval);
- **ε_IBP(net, b) := max(|lo|, |hi|)** of the output linear form's
  interval over the (h2, h2′) box.

**Soundness theorem.** For every layer, the propagated interval vector
encloses the true reachable set {h_layer(x) : x ∈ B}; hence
ε_IBP(net, b) ≥ sup_{x∈B}|D(x)| = ε_cert(net, b). *Proof:* induction
on layers; the base intervals are the exact input box; a linear
form's interval evaluation over a box containing the reachable set
contains the image of the reachable set; the ReLU enclosure contains
the image of the enclosure. ∎ (P-S turns this into a per-point check
against the frozen exact values.)

**Declared looseness mechanisms (measured, not hidden):** (i) the
dependency problem — marginal boxes ignore correlations of units
through the shared x from layer 2 on (layer-1 enclosures are exact
per unit: linear form + monotone ReLU on the full box); (ii)
identity-blindness — at b ∈ {8,9,10}, W′ = W exactly, but the output
form evaluates over the doubled box h2 × h2′, so ε_IBP need not be 0
(HC3 below is the toy witness; E0-IBP records the full-corpus price).
The exact instrument's E0 (ε_cert = 0 at identity) is NOT a bar for
the challenger — IBP's failure to certify identity is itself data.

## 3. Hand cases + RED controls (the smoke battery; run first)

Expected values computed BY HAND here (exact rationals):

- **HC1 (tent vs zero net):** h1 = [0,2], [0,1], [0,0]; h2 =
  relu([0,2] − 2·[0,1]) = [0,2]; out = [0,2] ⇒ **ε_IBP = 2**
  (ε_cert = 1; soundness 2 ≥ 1).
- **HC2 (relu(x₁) vs relu(x₁)+1/4):** out = [0,2] − ([0,2]+1/4) =
  [−9/4, 7/4] ⇒ **ε_IBP = 9/4** (ε_cert = 1/4).
- **HC3 (relu(x₁) vs relu(relu(2x₁)/2) — same function):** out =
  [0,2] − [0,2] = [−2,2] ⇒ **ε_IBP = 2** (ε_cert = 0) — the
  identity-blindness witness: plain IBP cannot certify exact equality.
- **HC4:** q_b tie rule pins: q_0(1/256)=0, q_0(1/2)=1, q_0(−1/2)=0,
  q_1(3/4)=1, q_1(1/3)=1/2 (the WP-H §2 frozen values).
- **RED-enclosure (unsound enclosure MUST be caught):** corrupted
  eager-ReLU rule relu([lo,hi]) := [relu(hi), relu(hi)] on HC1 gives
  h2 = [0,0] ⇒ ε_corrupt = 0 < ε_cert = 1 — the soundness check
  (ε ≥ ε_cert) MUST fire.
- **RED-float:** a float weight in the difference-net value path MUST
  raise (declared type guard).
- Determinism: the battery re-run in-process → byte-identical.

## 4. Production self-checks (P-bars; any failure = KILL, record, stop)

- **P1–P4:** loader-divergence controls (§1.1), verbatim WP-H §4.
- **P-import:** frozen wph JSON integrity — 36 trained keys, 11-point
  sweep with curve[b]["b"] == b, err strings parse as exact Fractions,
  stored bytes_star_{1_16,1_256} == min over imported curve on 36/36
  (both gates); classification import 14 + complement 22 ⊆ keys.
- **P-S (SOUNDNESS — non-negotiable):** ε_IBP(net,b) ≥ ε_cert(net,b)
  as EXACT Fractions on all 36 × 11 = 396 points. Any violation = KILL.
  (P-S subsumes a grid-domination check: ε_cert ≥ grid max already.)
- **E0-IBP (recorded, not a kill):** ε_IBP at b ∈ {8,9,10} per net —
  the identity-certification price of plain IBP (exact ε is 0 there).
- **P7:** the full production computation run twice in-process →
  byte-identical serialization.

## 5. Frozen bars (never shopped)

- **bytes*_IBP(ε) := min{ent_bytes(b) : ε_IBP(b) ≤ ε}** (ent_bytes
  imported from row zero; None if no feasible b in the sweep).
- **L := median over the 22 certified-nonconstant nets of
  (bytes*_IBP(1/16) − bytes*(1/16))** — defined iff all 22 are
  feasible at the 1/16 gate; otherwise reported as null with the
  infeasibility counts (the per-net penalty table is mandatory
  either way). The 1/256 gate reported as context throughout.
- **VERDICT-SCALES** iff all 22 feasible at 1/16 AND L ≤ 2 bytes
  (H033: "small penalty (≤2 bytes median) ⇒ the instrument scales,
  real-net question unparks").
- **VERDICT-IMPOSSIBLE** iff ≥ 12 of the 22 nonconstant nets have
  min_{b ≤ 8} ε_IBP(b) > 1/16 (H033: "1/16 gate infeasible at b ≤ 8
  on most nets ⇒ exactness is load-bearing, scoped impossibility
  datum"). Checked FIRST; the two verdicts cannot both register.
- Otherwise **MIXED**, with exact numbers, both gates, no smoothing.
- Recorded per (net, b): ε_IBP (exact string), the imported ε_cert,
  the looseness factor ε_IBP/ε_cert (exact; None where ε_cert = 0);
  per net: bytes*_IBP at both gates, the penalty, the minimal
  feasible b. Predictions (both ways honest): layer-1 enclosures are
  exact per unit, so all looseness enters at layers 2/3 through the
  dependency problem over a width-4 box with trained weights of
  magnitude up to several — the prediction is the IMPOSSIBLE
  direction (multiplicative blow-up through two hidden layers), but
  the nets are small and shallow and the probe runs because the
  answer is not a foregone conclusion at h1, h2 ≤ 4.

## 6. Executor + outputs

One script (`executor.py`), ONE process, `nice -n 19`, ≤ 10 CPU-min
(expected: well under 1 min wall — the census rebuild ≈ 14 s as
measured by WP-H, then 396 interval propagations in exact Fractions).
Smoke battery first; the registered run proceeds only if the battery
behaves as preregistered. Outputs: `results-h033.json` (per-net
per-b exact ε_IBP strings, imported ε_cert, factors, bytes*_IBP,
penalties, bars, verdicts), `run-output-h033.txt` (verbatim), and
`report.md` (≤ 150 lines; verdicts per frozen bars; the full per-net
table; surprises never silent; clock stamps verbatim from `date`).
Lane touches only `audits/h033-ibp-looseness/`; targeted git add only
(never `git add -A`; never stage `oversight/`). Commit order: this
skeleton FIRST, then executor, then run artifacts; push each
milestone. Commit messages: scientific outcome in ≤ 3 sentences.
