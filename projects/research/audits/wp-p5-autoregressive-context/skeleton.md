# WP-P5 — autoregressive/context coding of the weight symbols — PREREGISTRATION (write-first, frozen BEFORE any run)

Worker lane, fired by the orchestrator 2026-11-22 per
`oversight/USER-DIRECTIVE-2026-11-22-broad-pivot.md` (predictor
family #5: "autoregressive/token generators over quantized
weights" — realized here as its CHEAPEST honest form: conditional
entropy coding, no neural generator at this scale). Judged by
H032 (Corollary 1 per net; model self-costs priced; K-amortization
declared per L3). Instrument, corpus and row zero =
`audits/wp-harness-protocol/` (adjudicated), IMPORTED, never
re-transcribed. All results PROVISIONAL (§18/§28) until the
orchestrator adjudicates.

**Plain-language question (§30 rule 22):** when we store a trained
net's weights, does coding each weight symbol GIVEN other symbols —
its position's history across nets (a corpus table), or its
predecessor in the same net (order-1), or its sign given its
magnitude — buy fewer bytes than the plain per-layer entropy code,
once we honestly pay for whatever table/context the decoder needs?
**Goal property: STORAGE; scale: trained toy corpus** (the frozen
exp-024 census corpus, 36 trained + 9 random, rebuilt
deterministically via the frozen census.py; P1–P4 loader
divergence controls verbatim).
**Unit test (rule 21):** the lane answers whether ANY amortizable
context model beats the mandatory entropy baseline (row zero) at
these corpus sizes net of table cost — H032's L3 clause predicts
the table cost kills unless the corpus is large; the interesting
datum is the K* break-even. No pooled statements beyond the
declared bar statistics; per-net curves are the deliverable.

## 1. The family: NO template, NO decoder — a conditional entropy model

The candidate net W′_b is IDENTICAL to row zero's at every budget b
(same q_b quantization, same sweep b ∈ {0..10}) — this family changes
only the CODE, not the candidate. Hence ε_cert(W, W′_b) is row zero's
frozen curve (`results-wph.json`), which this lane RECOMPUTES via the
imported WP-H instrument as a control and must match BITWISE (P-E);
the frozen values govern. All coding costs are ideal/arithmetic-coding
bit sums in float64 (the row-zero convention, declared; deterministic
on this machine).

Declared models (cheapest-first; symbol k at budget b is the integer
q_b(v)·2^b; layer streams = W_ℓ rows row-major then b_ℓ, row-major
across layers; "position" = index within the net's layer stream):

- **M-SEQ (order-0 per-position corpus table).** Per arch, the 12
  trained nets in canonical order (CEN.TASKS order, then seed s0..s2).
  Net 1 pays row zero (context-free anchor: per-layer plug-in, the
  harness convention). Net t ≥ 2 pays, per position p,
  −log₂((c_p(s_p)+½)/((t−1)+A/2)) — Krichevsky–Trofimov counts c_p
  from nets 1..t−1; A = 2W̄_A(b)+1, W̄_A(b) = max |k| over the arch
  corpus; the KT add-½ escape is the frozen parameter-free answer to
  unseen symbols (row zero needs no escape because its histogram is
  the stream itself). **No transmitted table field**: the decoder
  rebuilds the counts from already-decoded nets (the adaptive-
  arithmetic-coding convention, extended cross-net; Way S below).
  One alphabet field per corpus: ⌈log₂(2W̄_A+1)⌉ bits, conveyed
  before net 1, included in the corpus total. Per-net share =
  corpus_bytes/12 (equal shares, exact rational), corpus_bytes =
  ceil(total_bits/8).
- **M-SEQ1 (order-1 per-position-pair corpus table).** Same as M-SEQ
  but the context is the current net's symbol at position p−1 of the
  same layer (first position of each layer keeps order-0 counts);
  pair counts pooled over decoded nets; −log₂((c+½)/(m+A/2)) with
  m = t−1. The "table cost grows" design, priced by the same Way-S
  structure (the sparsity IS the cost — escapes everywhere).
- **M1A-plug (order-1 within-net, plug-in).** Per layer stream
  s_1..s_n: −log₂(c(s_1)/n) for s_1 (final symbol histogram) +
  Σ_{t≥2} −log₂(c(s_{t−1},s_t)/(n−1)) (final pair histogram). The
  pair table is model-cost-EXCLUDED by the SAME ideal-arithmetic-
  coding convention row zero uses for its symbol histogram (an
  order-1 adaptive arithmetic coder needs no transmitted table);
  declared with its bias direction: this FAVORS the lane. This is
  the family's one live falsifier (periodic/pair structure in weight
  streams — HC-B proves the falsifier is live).
- **M1A-KT (order-1 within-net, self-costed).** Same but sequential
  adaptive KT: −log₂(½/(A_n/2)) for each layer's first symbol, then
  −log₂((c+½)/(m+A_n/2)) with running pair/context counts; alphabet
  field per net ⌈log₂(2W̄_n(b)+1)⌉ bits PRICED (W̄_n = the net's own
  max |k|). The conservative sibling of M1A-plug.
- **MSG-KT (sign given magnitude, self-costed).** Per net: magnitudes
  |k| coded under within-layer adaptive KT over alphabet
  A_m = W̄_n(b)+1 (field ⌈log₂(W̄_n+1)⌉ priced), then each nonzero
  magnitude's sign under binary KT: −log₂((c(m,sgn)+½)/(c(m)+1))
  (c(m) = magnitude count including the current — the decoder knows
  m before the sign; sums to 1). "Magnitude given position" is
  covered a fortiori by M-SEQ (symbol|position is finer); declared,
  no separate run. Order-2 within-net is parked a fortiori (pair
  sparsity at n ≤ 12 kills order-1 first; the datum will show it).

Null/identity: MSG-plug (magnitudes and signs under FINAL plug-in
histograms) equals row zero EXACTLY by the chain rule
(−log₂(c_s/n) = −log₂(c_|s|/n) + −log₂(c_s/c_|s|)) — not a scored
model; it is the R-identity control.

## 2. Byte accounting BOTH WAYS (the H031 lesson; never shopped)

- **Way S (sequential, free-field, PRIMARY, lane-favorable):** the
  corpus is the deliverable; anchors are corpus members decoded
  first and the table is rebuilt from them — no transmitted table
  field, exactly as row zero's own histogram is not transmitted.
  Bias direction declared: favors this lane; if the family dies
  here it dies under every stricter accounting. Per-net share for
  corpus models = corpus_bytes/12.
- **Way F (field-priced, strict):** the table is a field priced as
  data by the WP-P1 convention — the anchors convey the table's
  content, so every net pays BOTH its anchor role (full row zero,
  "no free field") and its target role (under-table). **Theorem
  (transductive structural kill): Way-F per-net share =
  (Σ_nets rz(n) + Σ_nets ut(n))/K ≥ (Σ_nets rz(n))/K = the row-zero
  corpus share, strict (ut(n) > 0 for every net over a finite
  alphabet).** So the transductive table can NEVER beat row zero;
  reported as numbers, no run needed for the inequality itself.
- **K* (the L3 break-even, the lane's headline datum):** the
  INDUCTIVE reading — anchors conveyed once (C(G) = Σ anchors'
  row-zero bits at the given b, paid as their own storage), then K
  new nets coded under the FROZEN table with honest out-of-sample
  per-net gain g = rz_bits(n) − ut_LOO(n) (ut_LOO = KT table from
  the other 11 nets, alphabet field share included). Per H032 L3:
  **K*(arch, b) = C(G)_bits / ḡ_bits if ḡ > 0, else ∞**; report
  per arch, per b, and min over b.

## 3. Population and bars (frozen, never shopped)

Population: the **22 nonconstant trained nets** (constancy by the
imported vertex-scan instrument: ε_cert(net, zero-net with
b₃ = f(0,0)) = 0), which must EXACTLY match the adjudicated 22-list
(P-C below): pwl3-a0-s0/s1/s2, pwl3-a2-s0/s2, xor4-a0-s0/s1/s2,
xor4-a1-s0/s2, xor4-a2-s1, fold-a0-s0/s1/s2, fold-a1-s0/s2,
fold-a2-s0/s2, bump-a0-s1, bump-a1-s0/s1, bump-a2-s1. Threshold
= ceil(22/2) = 11. Constants (14) and randoms (9, corpus K = 3 per
arch) are CONTEXT, reported per-net, never pooled into bars.

- **BAR-1 (family registers):** model M registers iff
  #{n : T*_M(n, 1/16) ≤ ¾·rz*(n)} ≥ 11 of 22, where T*_M = min over
  feasible b (frozen ε_cert(b) ≤ 1/16) of the per-net total bytes
  (within-net models: ceil(bits/8), fields included; corpus models:
  the arch share at that b). Exact rational test 4·T ≤ 3·rz.
- **BAR-2 (any strict win):** registers iff ≥ 1 net has
  T*_M(1/16) < rz*(1/16); every strict win recorded per-net, the
  P1-TJ precedent (wins at 1/256 recorded alongside).
- **BAR-C (corpus totals, context):** per arch, Way-S corpus share
  < the row-zero corpus share (Σ ent_bytes/12).
- **BAR-K (datum, not pass/fail):** min_b K*(arch, b) per arch.
- **Honest kill condition (the directive):** if no model registers
  BAR-1 and none has any strict win at either gate, the recorded
  finding is "no amortizable context model beats the per-layer
  order-0 code at K = 12/3, net of table cost" — publishable, park
  with the corpus preserved. Isolated wins are recorded, never
  smoothed.

## 4. RED controls + smoke battery (run BEFORE the registered run)

1. **Instrument import:** the WP-H battery's hand cases HC1 = 1,
   HC2 = 1/4, HC3 = 0 and the HC4 quantization ties, via the
   imported functions (proves the import is live).
2. **HC-A (KT hand):** m = 0, A = 3, symbol 0 → log₂ 3 =
   1.5849625007211563 bits.
3. **HC-B (order-1 falsifier live):** stream (a,b,a,b,a,b):
   order-0 plug-in 6 bits; order-1 plug-in 1 + 3·log₂(5/3) +
   2·log₂(5/2) = 5.854752972273343 < 6 — the battery proves the
   order-1 coder CAN win on periodic streams (tolerance 1e-9).
4. **HC-C (chain-rule identity):** MSG-plug == order-0 plug-in on
   declared streams (tolerance 1e-9; exact in reals).
5. **HC-D (corpus KT hand):** anchors [[0,1]] then net [0,2],
   W̄ = 2, A = 5: bits = −log₂(3/7) − log₂(1/7) = log₂(49/3) =
   4.029747343394052 (tolerance 1e-9) — **DATED PRE-RUN CORRECTION
   2026-11-22: the frozen prose above first said "4.0297438…", a
   hand-arithmetic slip in the 5th decimal caught by the smoke
   battery BEFORE any registered run; the value the battery
   verifies is 4.029747343394052.** HC-E: ⌈log₂ 5⌉ = 3.
6. **R-null:** the imported row-zero accounting reproduces the
   frozen `results-wph.json` ent_bytes BITWISE on 45 nets × 11
   budgets (row zero IS the family's null model).
7. **P-E (master cross-check):** the recomputed per-net curves
   (ent_bytes, raw_bytes, exact err strings, rounded ent_bits)
   match the frozen JSON bitwise on 45 × 11; ε = 0 at b ∈
   {8,9,10} on all 36 trained (E0′).
8. **R-corrupt:** swapping two anchor nets' streams in the
   M-SEQ table build MUST change the code lengths.
9. **R-float:** a float weight in a value path MUST raise (the
   imported _F/canonical_line guards, re-verified here).
10. **P-C:** the constancy classification == the frozen 22-list
    exactly (14/22).
11. **Determinism:** the battery twice, and the production twice,
    byte-identical.

## 5. Honest self-prediction (frozen, both ways; the L3 numbers)

1. **Way F is structurally dead by §2's theorem** — no run needed;
   numbers reported for the record.
2. **Cross-seed weight chaos** (P1's finding: LOO radii exceed the
   raw weight scale) predicts per-position corpus tables carry ≈ no
   concentration: M-SEQ/M-SEQ1 ≈ uniform coding + escapes. At b = 8,
   A ≈ 2·(max|k|) ≈ O(10³) → unseen symbols cost ≈ log₂ A ≈ 10
   bits vs row zero's ~46–70 bits/net plateau: predicted Way-S
   share ≥ 2× row zero. K* = ∞ predicted on all 3 archs at all b
   (ḡ < 0): the table's C(G) ≈ Σ 12 nets × ~55 bits ≈ 660–840 bits
   per arch can never amortize against a negative gain.
3. **M1A-plug** can win only where pair structure exists without
   full collapse; at the b ≥ 4 all-distinct plateau it beats row
   zero by only the bootstrap asymmetry ≈ 1–1.5 bits/net (< 1 byte
   after ceil); at coarse b row zero already collapses repeated
   symbols to 0 bits where KT/order-1 pays escapes. Predicted:
   BAR-1 does not register; BAR-2 (any strict win) MAY register on
   1–4 nets — recorded honestly either way.
4. **M1A-KT / MSG-KT:** strictly above row zero except where sign
   is degenerate (all-same-sign layers make MSG's sign cost ~1
   bit/symbol — still ≥ 0 net of its field). Predicted dead.
5. If everything dies as predicted, the finding is the directive's
   honest kill record for family #5 at this scale, with K* = ∞ the
   sharp datum: the corpus is 1–2 orders of magnitude too small for
   ANY amortizable context table (H032 L3, quantified).

## 6. Executor + outputs

One script (`executor.py`), ONE process, `nice -n 19`, ≤ 10
CPU-min (expected 2–4 min wall: corpus rebuild + 2× production =
990 certified-error scans + all coding arithmetic). Smoke battery
first; the registered run proceeds only if the battery passes.
Outputs: `results-wpp5.json` (per-net curves per model, shares, K*
tables, bars, exact Fraction strings), `report.md` (≤ 150 lines;
verbatim `date` stamps; per-net table vs row zero; verdicts per
frozen bars; surprises never silent). Lane touches only
`audits/wp-p5-autoregressive-context/`; targeted git add only;
nothing heavy (exp-045 owns the heavy slot).
