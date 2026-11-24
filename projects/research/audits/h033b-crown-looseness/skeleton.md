# H033b — the CROWN-class rung — PREREGISTRATION (write-first, frozen BEFORE any run)

Second rung of the certified-ε boundary probe for
`hypotheses/H033-certified-epsilon-one-sided-scaling.md` (plain IBP
measured DEAD: 22/22 infeasible at the 1/16 gate, identity-blind on
the whole fight set; adjudicated 12a742e). This rung prices the
**CROWN-class backward linear bound** — the canonical next rung named
by the parent record. ORCHESTRATOR-EXECUTED (both background attempts
died silently with zero artifacts; the lane-death taxonomy's
self-execute threshold reached). All results still subject to the
§18/§28 standards; execution is first-hand by construction, and the
hand cases below were computed BY HAND before any code ran.

**Plain-language question (the parent's, one rung down):** can the
standard backward linear relaxation certify the bake-off's ε-gates
where plain forward intervals cannot — and if not, the impossibility
datum generalizes across the standard certified-bound hierarchy.
**Goal property: STORAGE; scale: trained toy corpus.**

## 1. BINDING conventions (all inherited verbatim from H033a skeleton §1)

Corpus: the frozen exp-024 census population, 36 TRAINED nets rebuilt
deterministically from `census.py` (IMPORTED via importlib); loader
controls P1–P4 verbatim. Imports: exact ε per (net, b) and byte
curves from `results-wph.json` (NEVER recomputed);
certified-constancy classification (14 const / 22 nonconst) from
`results-wpp1.json`. Box B = [−2,2]², sweep b ∈ {0..10}, gates
{1/16, 1/256}, q_b tie rule — all frozen. P-import, P-class verbatim.

## 2. The challenger: fixed-rule CROWN on the difference network

Difference network D(x) := f_{W′_b}(x) − f_W(x), two branches over the
shared input x ∈ B. **Fixed-rule CROWN** (Zhang et al. 2018 backward
mode; NO slope optimization — the α-rung is explicitly NOT claimed):

- A FORWARD IBP pass per branch (the H033a machinery, exact rational
  intervals) supplies each hidden unit's pre-activation interval
  [lo, hi] over B.
- Backward linear-form pass, all forms linear in (x₀, x₁) + constant,
  exact rationals throughout (a float in a value path raises,
  RED-verified):
  - relu relaxations given [lo, hi]: hi ≤ 0 ⇒ exactly 0 (both
    bounds); lo ≥ 0 ⇒ exactly z (both); crossing (lo < 0 < hi) ⇒
    λ = hi/(hi−lo); upper = λ·(z − lo), lower = λ·z.
  - upper(branch) = Σ_j W3[j]·B_j + b3 with B_j = upper-relax(relu
    z2,j) if W3[j] ≥ 0, lower-relax if W3[j] < 0; inside each
    relax, z2,j's linear form is assembled per-term with the same
    sign rule on W2, and relu(z1,k) relaxations use the layer-1
    forward intervals (z1,k is linear in x — its forward interval is
    its exact range). lower(branch) symmetric.
  - D bounds: U := upper(cand) − lower(ref); L := lower(cand) −
    upper(ref). The shared-x symbolic forms subtract coefficient-wise
    (input-level correlations tracked exactly — the rung's entire
    hope).
- **ε_CROWN := max(max over the 4 box corners of U(x), max over
  corners of −L(x)).**

**Soundness theorem.** Each per-term relaxation is pointwise valid on
B given sound forward enclosures (H033a's theorem); sums preserve
validity; corner evaluation is exact for linear forms. Hence
L(x) ≤ D(x) ≤ U(x) on B and ε_CROWN ≥ ε_cert. ∎ (P-S turns this into
a per-point check against the imported frozen exact values.)

## 3. Hand cases + RED controls (computed BY HAND here; frozen)

Using the WP-H §2 nets, ε values of |f_cand − f_ref|:

- **HC1 (tent vs zero):** z2 ∈ [−2,2] (λ=½); z2's lower form = −1,
  upper form = 3/2 (x-terms cancel); U = ½, L = −7/4 ⇒
  **ε_CROWN = 7/4** (exact 1; IBP 2 — CROWN strictly tighter here).
- **HC2 (relu(x₁) vs relu(x₁)+1/4):** U = ¼ + (½x₁+1) − ½x₁ = 5/4,
  L = ¼ + ½x₁ − (½x₁+1) = −¾ ⇒ **ε_CROWN = 5/4** (exact ¼; IBP 9/4).
- **HC3 (identity witness):** **DATED PRE-RUN CORRECTION
  2026-11-22 (before the executor ran): the originally declared 4/3
  contained a hand-calculus error — the candidate's layer-2
  pre-activation enclosure is ½·relu([−4,4]) = [0,2], which is
  NONNEGATIVE, so the crossing rule never fires there (the faulty
  hand pass used a spurious crossing interval [−1,2]). Corrected
  trace: f_B's linear-form bounds are (½x₁, ½x₁+1), f_A's are
  (½x₁, ½x₁+1) — the shared-x coefficients cancel EXACTLY:
  U = (0,0,1), L = (0,0,−1) ⇒ ε_CROWN = 1** (exact 0; IBP 2) —
  still **identity-blind**: fixed-rule CROWN also cannot certify
  exact equality (predicted; E0-CROWN records the corpus-wide price).
  The verdict bars (§5) are untouched — they do not depend on the
  hand cases. HC1 = 7/4 and HC2 = 5/4 verified unchanged by the
  same careful retrace.
- **HC4:** the frozen q_b tie rule battery (verbatim H033a).
- **RED-relaxation:** using the crossing LOWER rule (λ·z) as the
  UPPER bound on HC1. **DATED PRE-RUN CORRECTION 2026-11-22 (the
  smoke battery caught it before the registered run): the pinned
  value is 1/4, not the originally declared 3/4 — the corruption
  threads through EVERY crossing unit in BOTH branches (the original
  prediction implicitly corrupted only the output-layer ReLU), and
  the layer-1 corrupted uppers collapse both z2 forms to (0,0,1/2),
  hence eps_RED = 1/4 < exact 1 — the soundness check still fires,
  which is the control's purpose.** The registered run was correctly
  NOT performed on the failed battery (exit 1).
- **RED-float:** a float weight in a value path raises.
- Determinism: battery ×2 byte-identical.

## 4. Production self-checks (P-bars; any failure = KILL, record, stop)

P1–P4, P-import, P-class verbatim H033a. **P-S (SOUNDNESS —
non-negotiable): ε_CROWN(net,b) ≥ ε_cert(net,b) exact Fractions on
all 396 points.** **P-tight (recorded, NOT a bar):** per-point
CROWN-vs-IBP comparison (min_{b} ε side-by-side; counts tighter /
equal / looser) — CROWN is not claimed to dominate IBP pointwise.
**E0-CROWN (recorded, not a kill):** ε_CROWN at b ∈ {8,9,10} per net.
**P7:** production ×2 byte-identical. Writer asserts exact-Fraction
strings (verbatim H033a).

## 5. Frozen bars (never shopped; identical forms to H033a)

- bytes*_CROWN(ε) := min{ent_bytes(b) : ε_CROWN(b) ≤ ε} (ent_bytes
  IMPORTED from row zero; None if infeasible in the sweep).
- L := median over the 22 nonconstant nets of
  (bytes*_CROWN(1/16) − bytes*(1/16)); defined iff all 22 feasible;
  else reported null with the infeasibility counts + the mandatory
  per-net penalty table. 1/256 gate as context throughout.
- **VERDICT-SCALES** iff all 22 feasible at 1/16 AND L ≤ 2 bytes.
- **VERDICT-IMPOSSIBLE** iff ≥ 12 of the 22 nonconstant nets have
  min_{b ≤ 8} ε_CROWN(b) > 1/16 — checked FIRST (the datum
  generalizes across the certified-bound hierarchy: a
  boundary-theory law for the ε-standard). The two cannot both
  register.
- Otherwise **MIXED**, exact numbers, both gates, no smoothing.
- Predictions (both ways honest, frozen): the shared-x coefficient
  cancellation is real but the term-wise relu treatment keeps the
  crossing-unit looseness; the prediction is IMPOSSIBLE again
  (deeper-tail: trained weights of magnitude several through two
  hidden layers), but HC1's strict tightening (7/4 < 2) and the exact
  corner evaluation leave SCALES genuinely live at this rung — the
  probe runs because the answer is not a foregone conclusion.

## 6. Executor + outputs

One script (`executor.py`), ONE process, `nice -n 19`, ≤ 10 CPU-min
(expected ≪ 1 min beyond the ~14 s census rebuild, ×2 for P7). Smoke
battery first; the registered run proceeds only if it behaves as
preregistered. Outputs: `results-h033b.json`, `run-output-h033b.txt`
(verbatim), `report.md` (≤ 150 lines, wc-verified). Lane touches only
`audits/h033b-crown-looseness/`; targeted git add only. Commit order:
this skeleton FIRST, then executor, then artifacts. Commit messages:
scientific outcome in ≤ 3 sentences.
