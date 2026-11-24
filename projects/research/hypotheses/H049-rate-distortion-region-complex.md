# H049 — Rate-distortion curves for the region complex: which code object to store at a certified error budget (embryonic; scan verdict SCOPED-NOVEL)

**Status:** P1 LANDED W 2026-11-23 (results block below; the
direction is the honest negative — weights dominate every
certified lossy budget at toy scale; the complex's advantage
is confined to the exact regime). Registered 2026-11-23; §28-C
generation batch, record 1 of 3. Family: INFORMATION THEORY /
rate-
distortion — outside the exact-representation family (§28 rule
14). Rule-16a scan LANDED 2026-11-23 (queries phrased from the
claim: "rate distortion quantization piecewise linear /
certified error"; sources.md checked): verdict **SCOPED-NOVEL**
— the lossy-compression line is mature and PARAMETER-SIDE;
nobody uses the region complex as the code object with
certified sup-norm distortion in exact arithmetic. NOVELTY-SCAN-
LOG entry booked alongside this record.

## Plain-language question (§30 rule 22)

**"The programme can store a net as weights or as its canonical
region complex. Quantize either one to b bits and the decoded
artifact errs from the true function by some worst-case amount
on the box. That error is computable EXACTLY — in rational
arithmetic, no sampling — for both code objects using the
programme's certified machinery. So: on the toy corpus, what do
the two bits-vs-certified-error curves look like, and does the
complex dominate — i.e., is structure the better code object at
every error budget — or is there a crossover?"** Goal property:
STORAGE (which artifact to store at a given fidelity budget —
the storage goal's central operational decision). Scale: toy
(the exp-024 corpus nets + the H048 pair universe; minutes-class
exact computation per net).

## Prior work and the honest novelty position (scan
2026-11-23; orchestrator-verified at the abstracts via the
search results)

1. **Gao et al., "Rate Distortion For Model Compression: From
   Theory To Practice" (ICML 2019; PMLR v97) — already
   [B-20] in sources.md.** Extends classical R(D) to model
   compression; distortion = EXPECTED distance between f_w and
   f_ŵ over a data distribution. DELTA: statistical distortion
   over inputs; parameter-side code; no certified sup-norm, no
   exact arithmetic, no structure-side object.
2. **Isik et al., "An Information-Theoretic Justification for
   Model Pruning" (ICML 2022; arXiv 2102.08329).** R(D) for NN
   weights with a distortion metric upper-bounding output
   perturbation; yields pruning as the optimal-compression
   shape. DELTA: upper bound (not exact error), parameter-side.
3. **Conzelmann–Bamler–Cerwu, "Reducing Storage of Pretrained
   Neural Networks by Rate-Constrained Quantization and Entropy
   Coding" (2025; CERWU).** Explicit minimization of bit rate vs
   introduced error, sub-bit-width rates, saliency-dependent.
   DELTA: the error is per-weight/local, weights-only; the code
   object is never the extracted region structure.
4. **QEBVerif (2023, Springer).** Sound+complete CERTIFIED
   quantization-error verification for NNs (interval analysis +
   MILP fallback). The certification machinery exists —
   parameter-side. DELTA: certifies weights-quantization error;
   no structure-side code object; no exact-arithmetic
   evaluation of a decoded complex against the true function.
5. **Permute-Quantize-Fine-tune (CVPR 2021) — already [J-03] in
   sources.md.** Explicit rate-distortion connection for weight
   compression; "approximate/lossy; not exact residuals, not
   certified function-level error" (per the existing annotation).
6. Classical anchors: Kolmogorov–Tikhomirov ε-entropy (the WP-T
   anchors) — the class-level theory; this record measures
   INSTANCE-level certified tradeoffs on concrete nets.

**The unclaimed delta:** the code object is the CANONICAL REGION
COMPLEX (wall coordinates + per-cell affine terms); the
distortion is the exact sup-norm function error over the box,
computed in rational arithmetic by the same certified instrument
for BOTH arms; quantization acts on wall/term entries on one
side and weight entries on the other. Fair both-arms-exact
comparison of the two code objects' certified R(D) behavior.

## Cheapest informative test (probe design sketch; no
## instrument exists yet)

On ~10 corpus nets + the H048 ν/tr pair universe: for each net
and each bit budget b ∈ {8, 6, 4, 3, 2, 1}: (a) dyadic-quantize
the weights, decode, compute the EXACT sup-norm error of the
decoded net vs the true function on the box via the certified-ε
machinery; (b) dyadic-quantize the complex's wall parameters and
per-cell term entries, decode, and compute the exact error of
the decoded complex (handling decoded-complex degeneracies:
walls that no longer intersect the box, merged/split cells — the
exact evaluator must reject or repair, never silently accept).
Report bits (raw entry counts; optionally entropy-coded) vs
certified error, per net, both arms. Minutes-class per net.

## Support / weaken / refute (rule 21: the outcome changes a
## decision)

- **W (support):** the complex's curve dominates on
  structure-heavy nets (predicted from H032's structure-beats-
  parameters law and H045's floors) → DECISION: at a given
  certified error budget, store the complex; the storage
  artifact choice becomes a measured curve, not a thesis.
- **K (weaken):** a crossover exists (weights cheaper at high
  distortion, complex cheaper near zero) → the decision rule
  becomes budget-dependent; still a decision-changing datum.
- **Refute-as-a-contribution:** the decoded-complex arm cannot
  be certified (degeneracy handling intractable) — then the
  record books the obstruction honestly and the complex loses
  the "certifiably compressible" property.

## Failure cases and honest risks

Quantized walls can cross box corners and flip cell
combinatorics (the decoded complex may be geometrically
inconsistent); the evaluator must detect this, not average over
it. Degenerate nets where complex entry count ≈ weight count
probe the law's boundary. No claim about real nets (user-gated
scale-up); no claim about entropy-coding optimality.

## Binding riders (from the scan; a prereg must carry all)

1. Mandatory citations: Gao et al. [B-20], Isik et al.
   (2102.08329), CERWU (Conzelmann–Bamler–Cerwu 2025), QEBVerif
   (2023), PQF [J-03], plus the classical ε-entropy anchors.
2. BOTH arms evaluated by the SAME certified instrument; no
   sampled-fidelity numbers anywhere in the measurement.
3. Decoded-complex degeneracies are detected and reported, never
   silently repaired.
4. Scope: toy corpus, instance-level curves; no class-level
   R(D) theorem claim.

## Line of sight (§30 rule 25)

This unit moves the STORAGE goal directly: it measures the
bits-per-certified-error exchange rate for the programme's two
candidate storage artifacts and decides which to store at a
given fidelity budget. Toy scale; minutes-class compute; the
probe would close the "which code object" question with a curve
instead of an assumption.

## REGISTRATION — H049-P1 (2026-11-23; bars frozen BEFORE any
## instrument exists)

Unit P1 registered: the certified bits-vs-error curves on the
frozen 9-net H044 universe (4 ν + 3 trained tr-bump + pencil +
pencil2), both arms exact (weights quantization vs complex
quantization; dyadic ladder b ∈ {1,2,3,4,6,8,12,16,24} +
exactness ceilings), degeneracies detected never repaired,
both-arms-exact sup-norm evaluation via the H048-P2 polygon
machinery reused verbatim. Frozen W/K/X bars + the pinned
hand controls (pencil@b=8 = 0; pencil2@b=2 = 0 — hand-verified
in advance in the skeleton) at:
**audits/h049-rate-distortion/skeleton.md**. The unit's
decision: which code object to store per certified error
budget — measured table replacing the assumption. No instrument
exists at this commit; smoke before the registered fire.


## LANDED — H049-P1, 2026-11-23 (W-H49 FIRES; the decision
## datum landed — and the direction is the honest negative)

Instrument: audits/h049-rate-distortion/h049p1_probe.py (exact
Fractions; H048-P2 polygon machinery reused verbatim; the
H44 9-net universe via the same loaders). One pre-fire crash
(a decoded cell can clip to empty at coarse quantization —
the None-poly guard was missing) fixed BEFORE the clean
re-fire; nothing booked from the crashed attempt; the re-fire
re-smoked clean. Results:
audits/h049-rate-distortion/results-h049p1.json +
run-output-h049p1.txt (P-DET byte-identical; all §5 legs
green: exactness ceilings exact at b_max_W in {0,1,8} and
b_max_C in {0,1,16,23,24}; pinned hand controls 0 exactly;
manufactured degeneracy detector fires; arm-W area sums all
32). 8.0 s CPU.

**The measured table (first-hand from the JSON):** at toy
scale, under the frozen uniform per-entry dyadic quantization
(b fractional bits; integer part uncharged — identical
convention both arms), **the WEIGHTS code object dominates
the region-complex code object for every certified lossy
budget tested**:

1. **Trained nets (the structure-rich case the question is
   about): weights dominate on PAYLOAD bits alone.**
   tr-bump-a0-s0: 19–152 bits vs 54–432 at every matched
   error (45/256 down to 1/256 then 0); a1-s0 and a2-s1:
   weights reach error 0 at 160/200 bits while the complex
   needs 2376/2691+. The complex pays twice: MORE numeric
   entries (walls + per-cell terms vs parameters — a0-s0: 54
   entries vs 19) AND DEEPER composed denominators (b_max_C
   in {16, 23, 24} vs b_max_W = 8 — wall forms and terms are
   sums/products of weight entries, roughly doubling bit
   depth). First-hand ≤-budget dominance (the
   decision-relevant semantics — "which artifact at budget
   β"): WEIGHTS on all three trained nets; the probe's
   exact-level verdicts (CROSSOVER on a1/a2) come from error
   levels only one arm's ladder happens to hit — both
   readings reported, the ≤-budget one governs the storage
   decision.
2. **Brittleness (the K-flavored datum, sub-majority so K
   does not fire: 7/85 rows):** the decoded complex is
   DEGENERATE at coarse budgets on 2 of 3 trained nets (a1:
   b in {3,4}; a2: b in {1,2,3,4,6}) — ALL holes, ZERO
   overlaps (quantized walls shrink cells and no neighbor
   grows to claim the territory; the decoded cell map stops
   being a function). Weight quantization degrades
   gracefully: 0 degenerate rows anywhere (a quantized PLNN
   is always a total function).
3. **Manufactured nets:** payload-EQUAL on the
   integer-entry nets (both arms hit error 0 at b = 0); the
   complex wins payload-only on exactly one net
   (nu-1|-7|-1/2: 15 vs 19 bits at ε = 0) — and loses all 9
   once structure overhead is counted (STRUCT_C in
   [26, 612] bits vs STRUCT_W in [7, 8]).

**The booked law (decision changed, rule 21):** the region
complex's certified-storage advantage is CONFINED TO THE
EXACT REGIME — H032/H045's structure-beats-parameters law
holds at ε = 0 and INVERTS for every certified error budget
ε > 0 tested at toy scale: store quantized weights for lossy
budgets, the canonical complex only for exact storage. The
record's H032/H045-based prediction ("complex dominates on
structure-heavy nets") is REFUTED at toy scale for lossy
budgets — the skeleton's W bar was direction-neutral by
construction, and the direction is the negative. Scope
riders honored: this is the NAIVE-CODEC baseline (per-entry
dyadic quantization of the extracted complex; no entropy
coding, no wall factorization, no relative encoding —
smarter complex codecs could move the crossover and remain
open); both arms evaluated by the same certified instrument;
degeneracies detected, never repaired. Observed cross-check:
on a0-s0 the two arms' errors coincide exactly at b in
{1..6} (two independent code paths agreeing — a0's
near-pass-through layer 2 makes its quantized complex
reproduce the quantized-weight net's function); on a1/a2 the
arms differ, as they must.

**K-H49 did not fire** (degenerates are a 7/85 minority).
**X-H49 did not fire on the run of record** (the pre-fire
crash was fixed before the clean re-fire).
