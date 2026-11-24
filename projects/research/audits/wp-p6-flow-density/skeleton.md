# WP-P6 — learned density → arithmetic coding — PREREGISTRATION (frozen BEFORE any registered run)

Worker lane of the weight-prediction bake-off, fired by the orchestrator
2026-11-22 per `oversight/USER-DIRECTIVE-2026-11-22-broad-pivot.md`
(breadth order; cheapest-first; entropy baseline mandatory; honest kill
condition). Judge: H032 (Corollary 1 per net; model parameters are DATA,
priced; K-amortization per L3; arithmetic coding under the model gives the
code length — the model cost is the kill vector). Instrument + row zero:
the adjudicated WP-H harness (`audits/wp-harness-protocol/`, skeleton
2c0be62, executor + `results-wph.json`), imported, never recomputed.
PROVISIONAL §18/§28 until the orchestrator adjudicates.

**Plain-language question (§30 rule 22):** if a decoder already knows a
tiny trained net's task, architecture and seed-family (a 3-seed cell),
does an explicit STATISTICAL model of that family — a rationalized
diagonal Gaussian per coordinate, plus a pooled corpus-level variant —
make the exact weights cheaper to describe than plain per-layer entropy
coding of the quantized weights (row zero), once the model's own bytes
are paid? **Goal property: STORAGE; scale: the frozen exp-024 trained
toy corpus** (36 trained + 9 random, deterministic rebuild via the
frozen census.py, loader discipline copied verbatim from the WP-H
executor: P1–P4 controls, any mismatch = blocker).

**Scoped slot (WP-N adjudication respected):** NOT generation-by-flow
of weights (claimed by arXiv:2601.05052) and NOT a trained deep flow —
this lane is the residual-coder axis's statistical end: the
exact-residual composition on the integer grid with every side field
priced. The honest question is whether ANY learned density pays at this
corpus scale.

**Honest scale note (the farce, declared openly):** the per-cell model
has K = 3 samples for a ~20-parameter density (12 cells), the
corpus-level variant K = 12; 22 nonconstant nets carry the bars. The
point is the STRUCTURAL answer — does the density axis contain any
life at this scale — not the fit quality.

## 1. Declared models (cheapest first, all self-costed)

Coordinate vector = the net's parameters flattened row-major per layer
(W rows then bias, layers in order) — the WP-H stream order; #p =
3h1+h1h2+2h2+1 ∈ {19, 20, 25}.

- **D1 (per-cell diagonal Gaussian, K=3):** per (task, arch) cell, per
  coordinate i over the 3 seed values w1,w2,w3 (exact rationals):
  - μ_i = (w1+w2+w3)/3 exact; **μ̂_i = q(μ_i)**, the census tie rule
    floor(256·v+1/2)/256 on the 1/256 grid, exact Fractions;
  - σ²_i = population variance over 3 (exact Fraction); σ_f = float64
    sqrt (FIT ONLY — floats allowed in fits, never in value paths);
    **σ̂_i = max(q(σ_f), 1/256)**, same tie rule — the deployed
    parameters are exact dyadic rationals; floor 1/256 declared.
  - Deployed PMF per coordinate: the Gaussian N(μ̂_i, σ̂_i²), bins on
    the **2^b grid** (bin k = [k/2^b − 2^−b−1, k/2^b + 2^−b−1), ties
    toward +∞, matching q_b): mass of the coded symbol = Φ((c+2^−b−1
    − μ̂)/σ̂) − Φ((c−2^−b−1 − μ̂)/σ̂) for the quantized value c =
    q_b(w). The fit includes the target net's own cell (transductive,
    K=3 amortization) — declared as the FAVORABLE choice; the kill is
    conservative.
- **D1c (corpus-level, K=12):** per (arch, coordinate index), pooled
  over 4 tasks × 3 seeds; same rationalization; share = C_arch/12.
- **D2 (1-step triangle/affine flow):** implemented ONLY IF D1
  registers its primary bar (frozen conditional; expected skipped).

**Model cost (frozen, fixed-length integer fields — the assumption-free
price):** μ̂ = m/256 with |m| ≤ 2340 (pre-freeze measured corpus max)
→ **13 bits**; σ̂ = s/256 with s ∈ [1, 2840] (pre-freeze max) →
**12 bits**; 25 bits per coordinate. C_cell = #p·25 bits (475/500/625
for a0/a1/a2); per-net share = C_cell/K (exact Fraction; K=3 or 12).
The steelman context column reports model-cost-EXCLUDED bytes (if even
a free model loses, the kill is total). Meta-entropy pricing of the
model field itself is a declared non-goal (regress); the kill margin
(§self-prediction) makes the pricing choice non-verdict-critical.

## 2. Exactness discipline (ALL floats banned from value paths)

The density is FIT in floats (μ̂ from exact rationals; σ_f float);
deployed parameters are rationalized (§1 rules); every SCORED code
length is computed exactly by certified rational bounds — never
float-priced:

- **Q(s) = P(Z > s)**, s ≥ 0 rational: s < 7 by the alternating erf
  series (terms s^{2n+1}·(2/√π)/√2 /(2^n n!(2n+1)), Leibniz remainder,
  adaptive N); s ≥ 7 by the Mills ladder (repeated integration by
  parts — remainder sign and bound |r_k| ≤ (2k+1)!!/s^{2k+3} proved
  from the IBP identity, no asymptotic hand-waving) times certified
  e^{−s²/2} (alternating exp series for y ≤ 30; (e^−16)^m·e^−r
  decomposition beyond), all Fractions.
- **mass(A,B)** = Q-combination by sign region (split at 0); certified
  two-sided rational bounds, relative width ≤ 2^−11 per term.
- **log2 of a rational:** certified bounds via the ln series (z =
  (x−1)/(x+1), |z| < 1; alternating Leibniz for z<0, geometric-tail
  bound for z>0), divided by certified ln 2 (same series, once).
  π, √2 via Machin/isqrt — certified rationals, cached.
- **Byte pinning:** total bits = share + Σ_i (−log2 mass_i) with
  rational bounds; bytes = ceil(bits/8) declared ONLY if the bounds pin
  the ceiling; on straddle, refine precision ×16 (≤ 3 rounds,
  deterministic); still unpinned → recorded knife-edge, conservative
  UPPER byte used, flagged (expected 0).
- **Tail clip (bar-neutral, proven):** (DATED PRE-RUN CORRECTION
  2026-11-22: the frozen draft's "nearer edge" wording would also clip
  huge bins that STRADDLE the model center — mass ≈ 1, the family's
  best case; the correct rule is same-side.) A coordinate is
  OUT-OF-MODEL — an ESCAPE, bytes None, recorded — iff BOTH bin edges
  lie beyond 12σ̂ on the SAME side of μ̂ (mass ≤ Q(12) < 2^−103 →
  that coordinate alone ≥ 103 bits = 13 B > every row-zero floor, so
  no clipped point can be a win point). Straddling bins compute
  mass = 1 − Q(B) − Q(−A) exactly. Bin width ≤ 2^−1/σ̂ ≤ 128 bounds
  the far edge at 140σ — machinery covers it.

**Certified error:** the coded net at budget b is exactly WP-H's W′_b
(q_b of the rationalized net; bins on the 2^b grid round-trip it), so
ε_cert comes from the imported WP-H overlay-vertex instrument and MUST
equal the frozen row-zero error strings bitwise on all 36 trained ×
b ∈ {1..8} (P-E control; b=8 identity ε=0 subsumes E0′). Random
controls are non-dyadic (k/(64·fan-in)): the coded datum is the bin
center (nearest 1/256 point), the substitution error is measured and
reported as data (WP-P2 precedent: random nets have no identity
budget); P-E is trained-only.

## 3. Registered computation

Per net (36 trained, 9 random context), sweep b ∈ {1..8}: code length
under the cell/corpus density (D1, D1c), model share added, certified
error imported-frozen-verified, feasible set {b : ε_cert(b) ≤ gate};
**bytes*_D1(gate) = min over feasible, non-escaped b of
ceil((share + code_bits)/8)**; gates ε ∈ {1/16 (primary), 1/256
(context)}. Row zero = frozen bytes* values, never recomputed. ONE
process, nice 19, ≤ 10 CPU-min; expected ~2–4 min wall. Determinism:
battery ×2 and production ×2, byte-identical serialization required.

## 4. Frozen both-way bars (never shopped)

Population: the 22 exact-nonconstant trained nets (WP-P1/P2's
adjudicated 14/22 decomposition); threshold "half" = 11.

- **BAR-1 (D1 registers):** ≥ 11/22 nets with
  bytes*_D1(1/16) ≤ 3/4·row-zero bytes*(1/16) — exact integer test
  4·D1 ≤ 3·rz. **Predicted: 0/22.**
- **BAR-2 (strict wins):** count of nets with D1 bytes strictly under
  row zero (context; registers iff ≥ 1). **Predicted: 0.**
- **BAR-1c (D1c, K=12):** same test for the corpus-level variant.
  **Predicted: 0/22.**
- **BAR-KILL (L2 structural, the honest kill-side registration):**
  model-share bytes ALONE ≥ row-zero bytes* on ≥ 11/22 (dead at zero
  residual before any code bit is spent). **Predicted: 22/22**
  (pre-freeze: share = 20/21/27 B vs rz 6–11 B).
- **BAR-KILL-STRONG (steelman):** code-length bytes ALONE
  (model cost EXCLUDED) ≥ row-zero bytes* on ≥ 11/22 — if this
  registers, even a FREE density model loses.
  **Predicted: 22/22** (pre-freeze heuristic).
- **BAR-L3 (amortization):** per cell, K* = C_cell/(per-net gain in
  bits) where gain = 8·(rz_bytes − D1_bytes) > 0; report max K* vs
  K=3. **Predicted: no positive-gain cell → L3 refuted at K=3
  (K* = ∞ on all 12), as in WP-P1.**
- **BAR-E (exactness):** P-E 288/288 bitwise (36×8), loader P1–P4
  173/173, self-error 36/36. Any failure = KILL, record, stop.
- D2 skipped-by-rule unless BAR-1 registers (recorded either way).

## 5. RED controls + smoke battery (run first, same process; registered run proceeds only if all pass)

1. **Hand cases (pencil, exact):** mass of the ±1/512 bin at (0,
  1/256) = 2Q(1/2) ∈ [0.38292, 0.38293], −log2 ∈ [1.3848, 1.3850]
   (DATED PRE-RUN CORRECTION #3 2026-11-22: the frozen draft's
   "[1.385, 1.387]" was a pencil slip — true value
   −log2(2Q(1/2)) = 1.3848665…, which the old interval did NOT
   bracket; corrected interval verified vs math.erfc);
  Q(8) ∈ [6.22e-16, 6.23e-16]; Q(6.5) ∈ [4.0e-11, 4.1e-11]; cell
  {(0, 0, 3/256)}: μ̂ = 1/256, σ̂ = 1/256 (floor), coded 3/256 at b=8 →
  t-edges 3/2, 5/2 → mass = Q(3/2) − Q(5/2) ≈ 0.06060 → −log2 ∈
  [4.044, 4.046]; model-cost pencil (DATED PRE-RUN CORRECTION
  2026-11-22: the frozen draft's "108 B" was an arithmetic slip; the
  correct pencil is share 475/3 bits + 100 code bits = 775/3 bits =
  32.29 B → **33 B**); tie rules q(±1/768) = 0.
2. **R-calib (a uniform density must reproduce row zero):** the exact
  coder under per-layer EMPIRICAL p̂ at b=8 must reproduce the frozen
  row-zero ent_bits within 1e-5 bits on all 45 nets (byte knife-edges
  reported, never silent); and a dyadic UNIFORM PMF (1/4096) must give
  exactly 12 bits/symbol — the bound machinery pins log2 of a power of
  two exactly (|lo − 12| ≤ 2^−20, byte pinned).
3. **R-corrupt (corrupted density MUST change results):** swapping two
  coordinates' σ̂ in a declared cell changes the coded bits of the
  declared target net. MUST fire.
4. **R-float:** a float in any value path (σ̂ deployed, mass input,
  log2 input, bin index arithmetic) raises. MUST raise.
5. **R-escape:** a synthetic coordinate beyond 12σ̂ → escape recorded
  (bytes None), never silently clamped. MUST record.
6. **Determinism:** battery ×2, production ×2 — byte-identical.
7. **Machinery:** loader P1–P4 (WP-H discipline, copied); P-E bitwise
   (§4 BAR-E); b=8 identity ε = 0 on all 36 trained.

(DATED PRE-RUN CORRECTION #4 2026-11-22, instrumentation only: at b=1
the certified tail bound legitimately produces exact dyadic rationals
with ~2^11800-bit denominators; Python 3.12's default 4300-digit
int→str limit made `str()`/f-string formatting of those CORRECT bounds
raise. Executor lifts the serialization limit
(`sys.set_int_max_str_digits(0)`) and stops eagerly embedding raw
Fraction bounds in check messages. NO value path, frozen interval, or
check semantics changes.)

## 6. Honest self-prediction (REQUIRED, stated before the run — this lane self-declares as the most likely structural death of the wave)

Pre-freeze measurements (this lane, committed: corpus rebuilt via the
adjudicated loader, P1–P4 173/0; `prefreeze-notes.txt`,
`heuristic-notes.txt`): max |μ̂|·256 = 2340, max σ̂·256 = 2840 → 25
bits/coordinate; **cross-seed EXACT-constant coordinates: 1/256
(0.4%)** — the per-coordinate pooling mechanism that could have made
the density cheap is essentially ABSENT (WP-P1's cross-seed weight
chaos, confirmed); σ̂-floor coordinates: ≤ 1 per cell.

- **L2 (parameter-field kill):** model share alone = 20/21/27 B ≥
  row-zero bytes* on **22/22** — the family is dead at zero residual,
  exactly the WP-P1/WP-P2 mechanism, from the density side.
- **L3 (amortization):** no cell with positive per-net gain predicted
  → K* = ∞ on all 12 cells at K=3; D1c's K=12 does not save it
  (pooled σ̂ grows across tasks).
- **Predicted totals (float heuristic, 2^b-grid bins):** D1 bytes
  30–54 vs row zero 6–11, **median ratio 5.0 (min 4.36, max 6.14)**;
  free-model steelman: code alone ≥ rz on **22/22** — the kill is
  total: even a FREE per-coordinate density loses to per-layer symbol
  pooling, because 3 samples teach nothing transferable per
  coordinate while row zero pools 6–25 symbols per layer for free.
- **Predicted verdicts:** BAR-1/BAR-1c/BAR-2: 0; BAR-KILL:
  REGISTERS 22/22; BAR-KILL-STRONG: REGISTERS 22/22; BAR-L3: refuted;
  D2: skipped by rule. If ANY of these moves the other way, it is a
  surprise and will be reported as one, never smoothed.

## 7. Executor + outputs

`executor.py` (ONE process, nice 19); smoke battery → registered run →
P-bars → §4 bars + verdicts. Outputs: `results-wpp6.json` (per-net
curves with exact Fraction strings for certified errors, bound-pinned
byte counts, bars), `report.md` (≤ 150 lines, verbatim date stamps,
per-net table vs row zero, verdicts per frozen bars, surprises never
silent). Lane touches only `audits/wp-p6-flow-density/`; targeted git
add only; nothing heavy (exp-045 untouched); commit + push after every
milestone.
