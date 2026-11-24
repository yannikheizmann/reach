# λ111 (unit 127) — W4-3 SEED TEST: the certified resolution ladder r(N) (H023 candidate)

Fired: 2026-11-21 (afternoon), orchestrator slate wave 4, lane W4-3.
Worker lane: λ111. Status: PROVISIONAL (§28) until the orchestrator's
first-hand re-verification and adjudication. Binding prompt:
audits/lambda111-resolution-ladder-PROMPT.md. Ratified candidate
definition: audits/lambda107-wave4-synthesis/report.md §W4-3 (read in
full before this run). Infrastructure lineage: H018 (the
stored-(core, δ) framing + the closed-form exact-rational δ-constants)
as repositioned INFRASTRUCTURE grade by λ102; the exp-024 frozen
45-net cohort; the exp-054 frozen §2.3 transfer lemma implementation
(NOT the un-launched census — `LAUNCHED = False` there is untouched;
only its frozen library functions are imported).

**WRITE-FIRST DECLARATION.** This skeleton — definitions, the
rationalization convention, the certification predicate, the ladder
step set, the cohort, the verification protocol, the budget fallback
rule, and the PRE-REGISTERED both-way bars with a PENDING verdict —
is committed BEFORE any implementation or run. The bars are FROZEN at
that commit. Anything below marked [FROZEN] may not change after that
commit without a fresh, explicitly-scoped prereg (§20 discipline).

Verdict: **PENDING** (dated 2026-11-21; no run has happened).

---

## 1. The object [FROZEN]

For a net N of the frozen exp-024 cohort and a candidate quantization
grid 1/g (g = the grid denominator): **the resolution ladder** is the
per-rung status of the closed-form exact-rational δ_D certification
(H018's machinery: the certified core + the δ-tube constants) when
N's parameters are rationalized to that grid. **r(N) := the MINIMAL
g on the frozen ladder such that the exact δ_D certification still
holds on the frozen certification box.** A per-net storage invariant
with a certificate — the exact-arithmetic answer to the PTQ
bits question (bits/weight ≈ log2 r(N) + sign, grid declaration
excluded; descriptive only, no byte-table claim in this lane).

### 1.1 The rationalization convention (generalized; [FROZEN])

The exp-024 registered tie rule `rat(v) = floor(256·v + 1/2)/256`
(census.py:219–223; ties toward +∞), applied to every float64 weight
and bias (each an exact dyadic rational), generalized to grid
denominator g:

    rat_g(v) := floor(g·v + 1/2)/g        (ties toward +∞)

with the exact per-parameter bound **|rat_g(v) − v| ≤ 1/(2g)** for
every real v (achieved at ties). At g = 256 this is byte-identical
in behavior to the frozen cohort rule (the anchor rung).

### 1.2 The generalized §2.3 constants (two engines; [FROZEN])

The frozen exp-054 `transfer_constants(Ws, bs, lo, hi)`
(run_exp054.py:415–453, frozen; the λ96-accepted transcription of the
H016B §2.3 lemma) is generalized by the SINGLE substitution
q := 1/(2g) at every site where the frozen code hard-codes 1/512
(sites enumerated: `eps1 = (rho+1)·q`; `eps2_k = q·Σ_j(A1_j+eps1)
+ eps1·Σ_j|w²_kj| + q`; `delta = q·Σ_k(A2_k+eps2) + eps2·Σ_k|w³_k|
+ q`; `rho`, `A1`, `A2` — function-scale, grid-independent —
unchanged). Both engines are COPIES with dated provenance notes
(mandate: never import probe_l92.py; frozen code is copied, not
re-derived from the defect-carrying scratch tree):

- **Engine E1** ("production transcription"): the generalized
  transfer_constants_g, copied term-for-term from the frozen
  exp-054 implementation (provenance note in the script header).
- **Engine E2** ("hand literal arithmetic"): the interval-structured
  independent transcription generalized from H018's frozen
  hand-computed battery (audits/scratch-h018-delta-census/
  h018_delta_census.py:110–151, dated 2026-11-21 — itself written
  from the lemma statement, not from the production code), with
  q = F(1,512) → q = F(1, 2g).

**Frozen certification box:** D = [−2,2]² (the data box: the frozen
64×64 probe grid lives there and the frozen G-2 drift gate is a
D-face). δ_W (the W = [−4,4]² box) is OUT OF SCOPE for the ladder
(declared; a different box is a different object per §20).

### 1.3 The certification predicate [FROZEN] — and the recorded garble

**Recorded garble/tension (λ100/λ101 lesson — recorded, then
resolved):** the ratified W4-3 text defines r(N) := min{k :
δ_D(k) ≤ τ_ref}, τ_ref = 1/16 (the closed-form constant under the
tolerance), while the λ111 prompt requires a positive control
"r(N) ≤ 256 must hold for every net or the machinery is broken".
These are INCOMPATIBLE as stated: H018's frozen seed measured the
cohort's δ_D(256) spread at 0.036–8.23 (6/36 trained nets above 1),
so δ_D(256) ≤ 1/16 fails for a large fraction of the cohort under
the ratified reading — the positive control would then mislabel a
healthy, H018-corroborated outcome as "machinery broken". The
λ111 prompt's own verification bullets ("fresh-point exact evaluation
within the δ-tube vs the certified core"; "exhibit the exact failure
point") are only satisfiable by a predicate with realizable
witnesses. **Resolution (frozen here, before any run):** the prompt's
phrase "the exact δ_D certification" is read as H018's validated
two-face certification — the exact machinery faces H018's own seed
battery checked on every net it touched ("brute exact-grid
corroboration d* ≤ δ_D and d* ≤ 1/16"):

**PRIMARY predicate [FROZEN]:** for net N and rung g,

    CERT(g, N)  ⟺  d*_g(N) ≤ δ_D^{(g)}(N)   (F1: the δ-tube face)
                 ∧  d*_g(N) ≤ 1/16           (F2: the frozen G-2 gate)

where d*_g(N) := max over the frozen 64×64 probe grid (census.GRID)
of |f_{core_g} − f_{float}|, BOTH sides exact (net_eval on both nets,
exp-054's frozen exact_grid_drift face), core_g := the net with every
float64 parameter mapped through rat_g, f_float := the net_from_float
twin; δ_D^{(g)} := the E1/E2 closed-form constant. F2 is exp-024's own
frozen attrition rule (G-2, exact face; frozen record: attrition
0/45). F1 failing is an arithmetic bug (assert-class → machinery
anomaly, never patched). **r(N) := min{g ∈ {2,…,256} : CERT(g, N)}.**

**SECONDARY ladder (the ratified W4-3 object; descriptive, NO bars
of its own):** r_cf(N) := min{g ∈ LADDER : δ_D^{(g)}(N) ≤ 1/16},
marked ∞ when no rung qualifies. Reported per net with the honest
expectation (W4-3's own risk note + the H018 seed spread) that it is
≥ 256 or ∞ for much of the cohort. Both readings are thereby
preserved; neither is silently dropped.

### 1.4 The ladder step set [FROZEN]

LADDER := g ∈ {2, 4, 8, 16, 32, 64, 128, 256, 512, 1024} (the
prompt's example set, frozen verbatim). The primary exact-grid faces
(d*_g) are computed on the sub-ladder {2, 4, 8, 16, 32, 64, 128, 256}
— rungs at-or-below the training resolution: finer rungs cannot
lower r(N) because g = 256 certifies for every net by the frozen 0/45
attrition record (re-verified live as the positive control), and the
minimal-g question lives at-or-below training resolution. The
closed-form constants δ_D^{(g)} are computed on the FULL LADDER
(including 512, 1024) so the secondary r_cf is well-formed. Any
non-monotonicity of the per-rung map is recorded per net, never
massaged.

## 2. The cohort [FROZEN]

The FULL frozen exp-024 45-net cohort: 36 trained (4 tasks × 3
architectures × 3 seeds) + 9 random matched control, rebuilt through
exp-054's frozen `rebuild_net`/`cohort_spec` production path (exp-024
conventions verbatim: train_mlp, rationalized_net, random_net,
net_from_float). Strata reported separately; the bars adjudicate on
the full-45 denominator (the prompt's "45-net trained cohort" is
itself mildly garbled — the cohort is 36 trained + 9 random;
recorded, both strata run). Cohort reproducibility pins (assert-class
→ machinery anomaly on mismatch): byte-equality joins to the frozen
results-run3.json — final_mse for every trained net, drift_f for all
45 — plus the frozen battery-slice joins (bump-a0-s0, pwl3-a0-s0:
stored δ_W/δ_D/d* strings byte-equal).

## 3. Pre-registered both-way bars [FROZEN at this commit]

- **BAR-HEADROOM:** r(N) is meaningfully below the 1/256 training
  grid on a majority: **#{N : r(N) ≤ 64} ≥ 23 of the 45** (strict
  majority; "meaningfully below" := at least two full rungs = ≥ 2
  bits/weight of certified headroom below the frozen convention).
  Fires ⇒ the certified-storage headroom is real: certificates
  survive coarser grids than training used; per-net ladder tables
  reported. (W4-3's original ≥ 25% / k ≤ 6 line is reported
  descriptively alongside, not adjudicated.)
- **BAR-FLOOR:** r(N) = the training grid on a majority:
  **#{N : r(N) = 256} ≥ 23 of the 45.** (The prompt's "(or above)" is
  unsatisfiable under the frozen predicate — r(N) ≤ 256 for every
  net by the frozen 0/45 attrition record — recorded, not silently
  dropped.) Fires ⇒ the certification needs the full training
  resolution; the storage question CLOSES at the floor — an honest
  negative that is itself the boundary-theory datum.
- **Neither count ≥ 23 ⇒ MIXED:** the per-net ladder tables are the
  finding; no post-hoc refinement (a different cut is a fresh
  prereg).
- **Positive control (machinery gate, pre-committed):**
  r(N) ≤ 256 for EVERY net — i.e. CERT(256, N) live-re-verified on
  all 45. ANY failure ⇒ verdict MACHINERY-ANOMALY, bars NOT
  adjudicated, recorded honestly (per the prompt: "or the machinery
  is broken").
- Both bars count disjoint sets (r ≤ 64 vs r = 256); they cannot
  both fire. If the budget fallback (§5) reduces the denominator,
  the strict-majority thresholds recompute to the COMPLETED
  denominator and the breach is declared in the results layer.

## 4. Verification protocol (pre-commit; [FROZEN])

- **V0 — the λ96 hand-pair re-verification (BEFORE any census bar
  is read; W4-3 seed-test item (a)).** The frozen hand-built pair
  (run_exp054.py:1460–1502: sizes [2,1,1,1], all weights odd
  multiples of 1/512) must reproduce at the anchor rung g = 256:
  δ_D = **269091/134217728** (the frozen λ96 value) through BOTH
  engines exactly, and at the NEW grid level g = 64 the hand-derived
  frozen value
  **δ_D^{(64)} = 271023/33554432**
  (hand derivation, pinned here before the run: q = 1/128;
  eps1 = 5/128; A1 = 17/512; eps2 = q·(A1+eps1) + eps1·(7/512) + q
  = 73/8192; A2 = 119/262144; δ_D = q·(A2+eps2) + eps2·(11/512) + q
  = 2455/33554432 + 6424/33554432 + 262144/33554432 =
  271023/33554432) through BOTH engines exactly; per-weight
  |rat_64(v) − v| ≤ 1/128 checked exactly; brute probe-grid
  corroboration |f_{core_64} − f_float| ≤ δ_D^{(64)}.
- **V1 — two-engine δ constants, exhaustive:** E1 == E2 EXACTLY on
  every (net, rung) pair of the full LADDER (45 × 10 = 450 pairs).
  At g = 256 the generalized formula must reduce to the frozen
  production constants (byte-equal to exp-054's transfer_constants
  output on every net).
- **V2 — frozen-record byte-joins:** final_mse (36 trained) and
  drift_f (all 45) byte-equal to results-run3.json; bump-a0-s0's
  δ_W/δ_D and both battery-slice nets' d* byte-equal to
  results-e054-battery-slice.json.
- **V3 — second engine per claimed certification:** for each net's
  claimed r(N) rung and the g = 256 control rung: a fresh-point
  battery on the 63×63 interior grid x = −2 + 4i/65 (i = 1..63;
  provably disjoint from the frozen 64×64 probe grid — 63i = 65j
  has no solution in range), evaluated by an INDEPENDENT hand
  forward evaluator (literal Fraction arithmetic written from the
  net definition; agreement with net_eval spot-asserted): (i) the
  hand-rationalized core layers equal E1's core layers exactly;
  (ii) |f_{core_g} − f_float| ≤ δ_D^{(g)} at ALL fresh points
  (assert-class: violation = machinery anomaly); (iii) the fresh max
  vs 1/16 recorded — the G-2 gate is a probe-grid convention, a
  fresh point above 1/16 where δ_D > 1/16 is possible and is
  recorded as the pre-registered caveat face, never massaged.
- **V4 — exact failure points:** every claimed FAILURE at rungs
  coarser than r(N) exhibits its exact witness probe-grid point
  x* with |f_{core_g}(x*) − f_float(x*)| > 1/16, re-verified through
  the independent hand path (V3's evaluator + hand-rationalized
  layers). No failure without an exhibited, re-verified witness.
- **V5 — positive control:** as in §3 (CERT(256, N) for all 45,
  live).

## 5. Budget + frozen fallback rule [FROZEN]

Minutes-scale MAX (auditor budget). The script measures per-net cost
after the first 5 nets and projects the total. Frozen fallback order
(declared, never silent): (1) the fresh battery drops to the 33×33
odd-index subgrid (x = −2 + 8k/65; still disjoint); (2) the random
stratum is dropped (bars then on the trained-36, strict majority
≥ 19); (3) the trained stratum is halved in frozen tag order
(trained-18, majority ≥ 10). Any fired fallback is DECLARED in the
results layer and the full census is named as the follow-up.
Estimated full cost: ~6–12 min (d* faces dominate: 45 nets × 8 rungs
× 4096 exact two-net evaluations + fresh batteries).

## 6. Constraints compliance

- Read-only on the repo EXCEPT audits/lambda111-resolution-ladder/
  (this directory). No record, portfolio, or STATE edits.
- NEVER import probe_l92.py (present at audits/scratch-l92/
  probe_l92.py; not imported — the ladder touches no region-build /
  routing machinery at all, so the λ92 defect sites are not on this
  lane's path; recorded as a scope note). All engine code is COPIED
  from frozen sources with dated provenance notes.
- UNTOUCHABLE, verified untouched: experiments/exp-042-h008-pocket-tilt,
  audits/lambda109-gauge-orbit-atlas, and the λ112 lane (no λ112
  directory is created by this lane).
- Exact Fractions throughout; int coefficients coerced at load —
  this lane loads no coefficient files (nets are rebuilt
  deterministically and byte-joined to the frozen record; the
  constraint is honored vacuously, recorded).
- tropics.certified_box (census.py:341; returns (constraints, M) —
  scalar second) is NOT used by the ladder (no certified box needed;
  recorded).
- The exp-054 census itself is NOT launched (LAUNCHED stays False;
  frozen library functions imported only — the same import pattern
  as H018's frozen seed script).

## 7. Pre-run status

No implementation exists yet at this commit (write-first). Verdict:
**PENDING.** The dated results layer (§8) will be appended only
after the run, with the bars adjudicated exactly as frozen above.

---

## 8. DATED RESULTS LAYER 2026-11-21 (post-run; appended after the skeleton commit)

Run: `ladder_l111.py` (this directory; frozen prereg at commit
ba926bc, bars frozen BEFORE any run); raw output
`run-output.txt`; machine-readable `results-l111.json`. Wall:
**71.6 s** (minutes-scale; NO budget fallback fired — the full
63×63 fresh battery and all 45 nets ran as preregistered).
**385/385 checks PASS, zero fails.** All results PROVISIONAL (§28)
until the orchestrator's first-hand re-verification.

### 8.1 V0 — the λ96 hand-pair re-verification (before any bar)

ALL PASS: at the anchor rung g = 256 both engines reproduce the
frozen λ96 values exactly (δ_D = 269091/134217728, δ_W =
269779/134217728, byte-equal also to the frozen production
`delta_box`); at the NEW grid level g = 64 both engines match the
prereg-pinned hand value **δ_D⁶⁴ = 271023/33554432** exactly (the
hand derivation frozen in §4 of the prereg — the generalization is
pinned by an independently-hand-computed value, not by the code);
per-weight tie/rounding bounds achieved exactly (every nonzero hand
weight an exact 1/512 tie at g=256; max |rat₆₄(v)−v| = 3/512 ≤
1/128); brute probe-grid corroboration at g=64: 787071/134217728 ≤
δ_D⁶⁴; hand_forward == net_eval on spot points.

### 8.2 VERDICT (per the frozen bars): **BAR-HEADROOM FIRES**

**r(N) ≤ 64 on 44/45 nets (≥ the strict-majority threshold 23).**
The certified-storage headroom is REAL on this cohort: the exact
δ_D certification survives quantization grids substantially coarser
than the 1/256 training convention on 44 of 45 nets.
**BAR-FLOOR is refuted at this scope: 0/45 nets need r(N) = 256**
(not a single net requires the full training resolution; the
coarsest certified grid needed anywhere is 128, on exactly one
net). W4-3's original ≥ 25%/k ≤ 6 line (reported descriptively):
44/45 = 98% ≥ 25%. Positive control: **r(N) ≤ 256 for all 45 nets
live-re-verified** (CERT(256) on every net: d*₂₅₆ ≤ 1/16 and ≤
δ_D²⁵₆; no machinery anomaly anywhere).

r(N) histogram over the 45: g=2: 10, g=4: 1, g=8: 13, g=16: 3,
g=32: 10, g=64: 7, g=128: 1, g=256: 0. Trained-36: {2: 9, 8: 7,
16: 2, 32: 10, 64: 7, 128: 1} (median at the 16/32 boundary ≈ 5–6
bits/weight incl. sign, vs the 9-bit training convention);
random-9: {2: 1, 4: 1, 8: 6, 16: 1}. The one net outside the
headroom line: xor4-a1-s0 (r = 128 — one rung below training, still
below). The r = 2 nets are the near-affine/small-weight stratum
(incl. the known W = 0 nets).

### 8.3 Per-net ladder table (all 45; exact strings in results-l111.json)

| net | stratum | r(N) | bits/wt (log2r+1) | r_cf (secondary) | d*₂₅₆ (≈) | fresh max @ r (≈) |
|---|---|---|---|---|---|---|
| pwl3-a0-s0 | trained | 64 | 7 | 1024 | 0.0139 | 0.0541 |
| pwl3-a0-s1 | trained | 32 | 6 | 1024 | 0.0294 | 0.0501 |
| pwl3-a0-s2 | trained | 32 | 6 | 1024 | 0.0071 | 0.0282 |
| pwl3-a1-s0 | trained | 2 | 2 | 1024 | 0.0016 | 0.0296 |
| pwl3-a1-s1 | trained | 2 | 2 | ∞ | 0.0016 | 0.0296 |
| pwl3-a1-s2 | trained | 2 | 2 | ∞ | 0.0016 | 0.0296 |
| pwl3-a2-s0 | trained | 64 | 7 | 1024 | 0.0077 | 0.0188 |
| pwl3-a2-s1 | trained | 2 | 2 | 1024 | 0.0016 | 0.0296 |
| pwl3-a2-s2 | trained | 32 | 6 | 512 | 0.0095 | 0.0462 |
| xor4-a0-s0 | trained | 32 | 6 | 512 | 0.0065 | 0.0196 |
| xor4-a0-s1 | trained | 64 | 7 | 512 | 0.0056 | 0.0291 |
| xor4-a0-s2 | trained | 8 | 4 | 512 | 0.0033 | 0.0311 |
| xor4-a1-s0 | trained | **128** | 8 | 1024 | 0.0135 | 0.0288 |
| xor4-a1-s1 | trained | 2 | 2 | 512 | 0.0017 | 0.0100 |
| xor4-a1-s2 | trained | 32 | 6 | 256 | 0.0029 | 0.0195 |
| xor4-a2-s0 | trained | 2 | 2 | ∞ | 0.0017 | 0.0100 |
| xor4-a2-s1 | trained | 64 | 7 | 1024 | 0.0101 | 0.0535 |
| xor4-a2-s2 | trained | 2 | 2 | ∞ | 0.0017 | 0.0100 |
| fold-a0-s0 | trained | 16 | 5 | 1024 | 0.0142 | 0.0573 |
| fold-a0-s1 | trained | 64 | 7 | 512 | 0.0074 | 0.0228 |
| fold-a0-s2 | trained | 32 | 6 | 256 | 0.0048 | 0.0302 |
| fold-a1-s0 | trained | 32 | 6 | ∞ | 0.0232 | 0.0137 |
| fold-a1-s1 | trained | 2 | 2 | ∞ | 0.0019 | 0.0137 |
| fold-a1-s2 | trained | 32 | 6 | 1024 | 0.0096 | 0.0625 |
| fold-a2-s0 | trained | 64 | 7 | ∞ | 0.0109 | 0.0506 |
| fold-a2-s1 | trained | 2 | 2 | 1024 | 0.0019 | 0.0137 |
| fold-a2-s2 | trained | 64 | 7 | ∞ | 0.0071 | 0.0504 |
| bump-a0-s0 | trained | 8 | 4 | ∞ | 0.0019 | 0.0488 |
| bump-a0-s1 | trained | 8 | 4 | 256 | 0.0036 | 0.0368 |
| bump-a0-s2 | trained | 8 | 4 | 1024 | 0.0019 | 0.0488 |
| bump-a1-s0 | trained | 32 | 6 | 512 | 0.0040 | 0.0505 |
| bump-a1-s1 | trained | 32 | 6 | 512 | 0.0091 | 0.0531 |
| bump-a1-s2 | trained | 8 | 4 | ∞ | 0.0019 | 0.0488 |
| bump-a2-s0 | trained | 8 | 4 | 512 | 0.0019 | 0.0488 |
| bump-a2-s1 | trained | 16 | 5 | 512 | 0.0060 | 0.0581 |
| bump-a2-s2 | trained | 8 | 4 | 1024 | 0.0019 | 0.0488 |
| rnd-a0-s0 | random | 4 | 3 | 128 | 0 | 0.0313 |
| rnd-a0-s1 | random | 8 | 4 | 128 | 0.0017 | 0.0430 |
| rnd-a0-s2 | random | 2 | 2 | 128 | 0 | 0.0618 |
| rnd-a1-s0 | random | 8 | 4 | 128 | 0.0008 | 0.0356 |
| rnd-a1-s1 | random | 8 | 4 | 64 | 0 | 0.0123 |
| rnd-a1-s2 | random | 8 | 4 | 128 | 0.0011 | 0.0542 |
| rnd-a2-s0 | random | 8 | 4 | 128 | 0 | 0.0234 |
| rnd-a2-s1 | random | 8 | 4 | 128 | 0 | 0.0513 |
| rnd-a2-s2 | random | 16 | 5 | 128 | 0 | 0.0235 |

(bits/wt = log2 r + 1 sign bit, grid declaration excluded —
descriptive only, per the prereg; no byte-table claim in this lane.)

### 8.4 The two ladders tell two honest stories (the recorded garble,
resolved and vindicated)

- **PRIMARY r(N)** (the exact two-face certification: realized
  exact drift within the δ-tube AND within the frozen G-2 gate):
  headroom essentially universal — 44/45 at ≤ 2 bits/weight below
  the training convention, median trained r at the 16/32 boundary.
  The certified core answers the PTQ bits question at the
  REALIZED-drift level.
- **SECONDARY r_cf(N)** (the ratified W4-3 closed-form object:
  δ_D^{(g)} ≤ 1/16): **r_cf ≥ 256 on 26/45, ∞ on 10/45, below 256
  only on 9 (8 of them the already-coarse random nets + rnd-a1-s1
  at 64)** — the closed-form certificate's TIGHTNESS saturates at
  the training grid, exactly as the W4-3 risk note anticipated
  ("δ grows ~2^k per coarsening"). Under this reading the cohort
  would have answered FLOOR-like — which is why the prereg froze
  BOTH: the prompt's positive control is unsatisfiable under the
  closed-form reading (H018's frozen δ_D(256) spread 0.036–8.23),
  and the two-face reading is the one H018's own seed battery
  validated. Both answers are recorded; neither is dropped.
- **Non-monotonicity is real and recorded:** 5 pairs certify at a
  coarser rung while a finer rung fails (pwl3-a0-s2 [32→64],
  fold-a0-s0 [16→32], fold-a1-s0 [32→64], bump-a2-s1 [16→32],
  rnd-a2-s0 [8→16]) — quantization error is not monotone in g;
  r(N) := min is well-defined regardless; never massaged.

### 8.5 Verification summary (per claimed certification / failure)

- Two-engine δ constants: E1 == E2 EXACTLY on all 45×10 = 450
  (net, rung) pairs; at g = 256 the generalization reduces to the
  frozen production constants on every net (byte-equal).
- Cohort reproducibility: 36 final_mse + 45 drift_f byte-joins to
  the frozen run3 record PASS; core₂₅₆ layers byte-equal to the
  frozen rationalized nets (36/36 trained); battery-slice joins
  PASS on bump-a0-s0 (d*, δ_D, δ_W; pwl3-a0-s0's slice record is
  stored null in the frozen file — recorded, skipped honestly).
- Fresh-point second engine (independent hand forward, hand
  rationalization): at every net's r(N) rung and the 256 control —
  357,210 fresh-point evaluations on the 63×63 denominator-65 grid
  (provably disjoint from the probe grid) — the drift stayed within
  the closed-form δ_D^{(g)} tube EVERYWHERE (zero violations), and
  additionally ≤ 1/16 everywhere (the pre-registered caveat face
  never fires: the G-2 gate holds on the fresh grid too, not just
  the probe convention).
- Failure witnesses: all 122 coarser-rung failures exhibit an
  exact probe-grid point with |drift| > 1/16, each re-verified
  through the independent hand path (exact Fraction equality with
  the production value) — the failures are real, not machinery
  artifacts.
- hand_forward == net_eval spot-asserted on every net (both nets);
  positive control live on all 45.

### 8.6 Honest scope + caveats

1. The G-2 face (F2) is a SAMPLED-grid face: the frozen 64×64
   probe grid + the 3969 fresh points (≈ 8058 exact points/net).
   The box-uniform closed-form statement at rung r(N) is the tube
   δ_D^{(r)}, which for most nets EXCEEDS 1/16 (the r_cf ladder) —
   so the headroom claim is "realized exact drift stays within the
   training tolerance at coarser grids", corroborated on two
   disjoint exact grids, not "box-uniformly certified ≤ 1/16 by
   the closed form alone" (that stronger claim is exactly the r_cf
   ladder, which sits at ≥ 256). Both quantities are per-net
   records in results-l111.json.
2. Scale: 2D [2, h≤4, ·, 1] tiny trained nets, one frozen cohort,
   one frozen tie rule, one frozen tolerance. NO claim beyond this
   scope (no trained-scale inference claim, §27; a different
   grid/tolerance/box is a different object, §20).
3. The exp-024 frozen G-2 record is the FLOAT-face (max_drift >
   1/16 → attrition, 0/45); this lane's live EXACT-face check
   (d*₂₅₆ ≤ 1/16 on all 45) is a strengthening corroborated with
   huge margins (largest d*₂₅₆ = 0.0294).
4. PROVISIONAL (§28) until the orchestrator re-verifies first-hand.
   Cheap re-verification path: rerun `ladder_l111.py` (~72 s,
   deterministic); spot-audit V0 and any row of §8.3 against
   results-l111.json.

**LANDED VERDICT: BAR-HEADROOM (44/45 nets certify at r(N) ≤ 64,
≥ the frozen 23/45 threshold; BAR-FLOOR refuted at 0/45; positive
control holds on all 45; every certification two-engine verified,
every failure witnessed and hand-re-verified). The certified-storage
headroom is real on the frozen exp-024 cohort — the exact-arithmetic
answer to the PTQ bits question is a per-net ladder, not a single
cohort bit-width, and it sits mostly 2–6 bits/weight below the
training convention.**

---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (afternoon): ACCEPT — BAR-HEADROOM stands; the recorded garble is confirmed a defect in the ORCHESTRATOR's own W4-3 prompt; the two-ladder resolution is principled and binding

First-hand re-verification performed before acceptance:

1. **Full re-run (71.5 s):** byte-matching on every headline
   number — the r(N) histogram (2:10, 4:1, 8:13, 16:3, 32:10,
   64:7, 128:1, 256:0), headroom 44/45, floor 0/45, the
   secondary r_cf (≥256 on 26/45, ∞ on 10/45), the 5
   non-monotone pairs recorded-not-massaged, 385 checks with
   ZERO FAILS, the in-run V4 witness hand-path re-verified. The
   re-run left only timing-field residue (restored; tree clean).
2. **The garble confirmed as MY prompt defect (§28 rule 8):** the
   ratified W4-3 closed-form predicate (r := min{k : δ_D(k) ≤
   1/16}) is genuinely incompatible with the prompt's positive
   control given H018's frozen δ_D(256) spread (0.036–8.23; 6/36
   trained nets above 1). The lane's resolution — H018's
   validated two-face certification (realized exact drift ≤
   δ-tube ∧ ≤ the frozen G-2 gate) as PRIMARY, the ratified
   closed-form object preserved as the SECONDARY descriptive
   ladder — preserves both readings, freezes BEFORE any run,
   and delivers the honest two-story result: the CERTIFICATION
   has 2–6 bits/weight of headroom on 44/45 nets while the
   closed-form CERTIFICATE'S TIGHTNESS saturates at training
   resolution (r_cf ≥ 256 or ∞ on 36/45). That separation is
   itself a registrable datum: H018's closed-form constants are
   CONSERVATIVE on this cohort, not tight.
3. **Bars read against the frozen skeleton:** mechanical and
   correct (headroom threshold 23/45 frozen pre-run; 44/45
   clears it; floor refuted 0/45).
4. **The positive control re-verified live in the re-run**
   (CERT(256) on all 45; the frozen 0/45 attrition record
   corroborated).

**VERDICT: ACCEPT — H023 opens at SEED-TESTED (POSITIVE,
headroom):** the certified-storage question closes with the
per-net ladder answer — the exact δ_D certification survives
quantization grids 2–6 bits/weight coarser than the 1/256
training convention on 44/45 frozen exp-024 nets (median at the
5–6 bits/weight boundary; one net at 128; none at 256). The
exact-arithmetic answer to the PTQ bits question at this scope
is a per-net invariant, not a cohort bit-width. The secondary
closed-form ladder's saturation datum (H018's constants
conservative on this cohort) is carried into the H018 record's
follow-on notes via the H023 record.
