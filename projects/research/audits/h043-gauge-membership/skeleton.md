# PREREGISTRATION — H043 / P-G43: gauge-membership certification of the λ78 f-equal witness class

**Status: FROZEN at registration (2026-11-24).** Executor:
`audits/h043-gauge-membership/executor.py` (registered with this
skeleton; the executor's own sha16 is recorded in STATE.md at
registration). Hypothesis record:
`hypotheses/H043-gauge-membership-witnesses.md` (scan verdict
ANTICIPATED-BY for the classification framing — honestly retitled;
this probe claims ONLY the certified datum). Scan report:
`audits/scan-h043-identifiability-2026-11-24/report.md` (binding
riders below). Results PROVISIONAL until a λ-numbered second-hand
adjudication lands (rule 13).

## §1 Plain-language question (§30 rule 22)

**"The programme holds 91 certified pairs of small networks that
compute the same function on the box but hash differently under
the parameter-side key. Are those pairs related by the standard
parameter symmetries — swapping same-layer units and positively
rescaling them — yes or no, certified by exact rational
arithmetic?"** Goal property: INTERPRETABILITY (function
identity/canonicity) + STORAGE (the canonical hash's correctness).
Scale: toy (the frozen λ78 witnesses; [2,2,2,1], rational weights).

## §2 Universe (frozen sources; sha16-pinned in the executor)

- `audits/l78-fg-p1-verify2.py` (sha16 `50349696aa510ade`) —
  the witness generator. `net_n` is loaded VERBATIM via
  ast-extraction of the FunctionDefs (lcg, make_net, net_n): the
  file has no `__main__` guard and importing the module would
  overwrite the frozen results file. Seeds: `witness_seed(src) =
  20261120` for "frozen-sub", else `20261122` (the λ78
  convention).
- `audits/l78-fg-p1-verify-results.json` (sha16
  `3b9d206840101aa5`) — the frozen 91-pair f-equal evidence:
  the PROBE UNIVERSE. Each pair = (group base member
  `members[0]`, pair member `p["vs"]`), with
  `exactly_equal_on_box` true in the frozen record.
- `audits/l78-fg-p1-audit-results.json` (sha16
  `8d4a15a35bb31123`) — group membership cross-check (the
  FE-P3 AMENDMENT-1 item-7 pattern): the 12 largest
  `split_groups_equal_fp_diff_fk`, `fp` and members must match
  the verify file; pair count must equal 91 exactly.
- `audits/wp-harness-protocol/executor.py` (sha16
  `4c94b6a9390c8a7a`) — `build_ipnet` + `certified_error` (the
  f-equality re-certification instrument). NOTE: WP-H clears
  `sys.argv` at import (its line 60); the smoke flag is captured
  before import.
- `audits/h042-function-space-dedup/executor.py` (sha16
  `b4ae3890ce45548e`) — prior internal art, cited for alignment:
  `gauge_clone` (h1-permutation + rescaling construction; this
  probe's `gauge_copy` follows the same construction pattern,
  EXTENDED to both hidden layers and the output weights, and
  paired with a certification/refutation DECISION procedure,
  which `gauge_clone` is not) and the `is_func_const`
  certified-box-constness PATTERN (there hard-wired to the
  exp-024 arch [2,2,3,1]; here re-implemented for [2,2,2,1]).
- `experiments/exp-027-reduced-wall-dags/run_fd27.py` supplies
  `rp.Net` indirectly via the pinned generators (unchanged from
  the FE-P3 loading pattern).

**Registration-time smoke finding (2026-11-24, pre-fire, part of
this registration):** the largest λ78 split group's base net
computes the CERTIFIED CONSTANT-ZERO function on the box (its
only live output path has h2 pre-activation ≤ −1 everywhere;
w3[0] = 0). The constant-function class is the known trivial
non-identifiable class (the P-D42 trivial-class finding: 31
box-const nets, 6 attractor values). The tally therefore SPLITS
by certified function class (const / nonconst) — the nonconst
pairs are the decision-relevant witness class; const-class
verdicts are recorded but adjudicated as the trivial class.

## §3 The instrument (exact ℚ; the gauge equations)

For a pair (θ = netA, θ' = netB) with layers
[(W1,b1),(W2,b2),(w3,b3)] (arch [2,2,2,1]), θ' is GAUGE-RELATED to
θ iff there exist permutations π1, π2 ∈ S₂ (mapping θ'-unit
indices to θ-unit indices) and POSITIVE rationals c1, c2
(per-unit rescalings) satisfying, for all i', j', k' ∈ {0,1}:

  (L1)  W1'[i',·] = c1[i']·W1[π1(i'),·]   and   b1'[i'] = c1[i']·b1[π1(i')]
  (L2)  W2'[j',k']·c1[k'] = c2[j']·W2[π2(j'),π1(k')]  and  b2'[j'] = c2[j']·b2[π2(j')]
  (L3)  w3'[j']·c2[j'] = w3[π2(j')]       and       b3' = b3

(These are exactly the parameter conditions under which the two
nets are related by the standard ReLU gauge action — unit
permutation + positive homogeneity rescaling — which implies
global function equality. Membership is symmetric; testing one
direction suffices.)

Branch semantics per (π1, π2) ∈ S₂×S₂ (4 branches):
- **CERTIFIED**: a full positive rational assignment (π1, π2,
  c1, c2) is EXHIBITED and every equation above is re-verified
  from scratch by an independent `verify_certificate` pass. A
  certificate is a witness, never a uniqueness claim.
- **REFUTED**: a FORCED equation is violated (each refutation
  records the specific failed equation). Forced = the unknown is
  uniquely determined by equations with nonzero coefficients:
  c1[i'] forced whenever θ's (W1 row, b1) is nonzero (via
  proportionality; the constant must also be > 0, since ReLU
  homogeneity is positive-only); c2[j'] forced by a nonzero
  w3'[j'] or a nonzero b2[π2(j')] or a nonzero layer-2 row
  coefficient given determined c1. A refutation is sound only
  when every unknown it relies on was forced.
- **UNDECIDED**: free unknowns (dead units: θ-side row and bias
  identically zero AND θ'-side identically zero; zero output
  weights on both sides) that cannot be resolved by the bounded
  forcing rules below. HONEST label — never coerced.

Bounded free-unknown resolution (the only FREE machinery): a
free c1[k'] may be (a) set to 1 if ALL its layer-2 column
equations are degenerate (both sides identically zero), or (b)
forced from a layer-2 equation with nonzero W2'[j',k'] and
determined c2[j'] (both j' candidates must agree and be positive,
then ALL equations re-verified; failure after forcing = REFUTED).
A free c2[j'] symmetrically via nonzero A-side coefficients or
the bias equation. TWO OR MORE simultaneously free unknowns that
interact (any non-degenerate equation involves both) ⇒
UNDECIDED. Anything the rules cannot decide ⇒ UNDECIDED.

**Pair verdicts:** GAUGE-CERTIFIED (≥1 branch certified);
NOT-IN-GAUGE (all 4 branches REFUTED — sound: each branch
refutation is forced); AMBIGUOUS (otherwise). Every verdict is
machine-checkable: certificates re-verify; refutations name
their failed forced equations.

## §4 Legs

1. **CONTROLS (run first; any failure = X-H43):**
   - Positive ×3 patterns — (i) identity permutations with
     c1=c2=(1,1) (trivial), (ii) π1=swap with c1=(5/3, 7/4),
     π2=id, c2=(1,1), (iii) π2=swap with c2=(2, 1/2) — each run
     on TWO sources: the group-0 base (the const-zero class;
     exercises degenerate structure) AND the first base member
     with a certified NONCONST function (the decision-relevant
     class). Each copy MUST certify in some branch AND
     re-certify f-equal (certified_error == 0) — the latter
     validates the gauge-action construction code against the
     certified instrument.
   - Positive-degenerate ×1: a constructed net with a dead h1
     unit, gauge-copied — MUST certify (exercises the
     free-unknown path) and be f-equal to its original.
   - Negative ×1: two generator nets with a certified DIFFERENT
     function (members ("frozen-sub",1) vs ("frozen-sub",2);
     runtime precondition certified_error > 0) — the solver MUST
     refute all 4 branches (a non-f-equal pair cannot be
     gauge-related; gauge ⇒ global equality). [Registration-time
     fix: single-entry perturbations of the group-0 base are all
     box-inert — the base is const-zero — so the negative control
     uses a certified-different generator pair instead.]
2. **GATES (any failure = X-H43):**
   - Cross-check: the verify file's groups match the audit
     file's 12 largest split groups (fp, members) and its pairs
     number exactly 91, all `exactly_equal_on_box`.
   - Function class: each pair's base member is classified
     const/nonconst by the certified test (certified_error vs a
     same-arch constant net at the origin value == 0); both
     members must agree (they are certified f-equal — a class
     disagreement is an X-H43 falsity).
   - Consistency: every GAUGE-CERTIFIED witness pair re-certifies
     f-equal on the box (certified_error == 0). A gauge
     certificate on a non-f-equal pair = executor falsity.
   - P-DET: the full measurement runs TWICE in-process; the two
     results JSONs must be byte-identical (no floats, no
     timestamps; Fractions as strings; fixed enumeration order).
3. **MAIN:** all 91 pairs through the solver; the three-way
   tally — reported OVERALL and SPLIT by function class (const /
   nonconst) — plus per-pair certificates/refutation records and
   class labels.

## §5 Bars (frozen; lean adjudication per §30 rule 27)

- **W-H43 (the decision datum):** the class-split tally lands.
  (a) ALL NONCONST pairs GAUGE-CERTIFIED ⇒ the λ78 func_key
  defect (on the decision-relevant class) is pure gauge
  bookkeeping: F-A's next step = mod-out-gauge canonical hashing
  (cheap, closes the defect class); const-class verdicts are
  recorded as the trivial class either way. (b) ≥1 NONCONST pair
  NOT-IN-GAUGE ⇒ certified depth-2, box-restricted BEYOND-GAUGE
  witnesses on a nonconstant function — the defect is
  structural; the record feeds the degenerate-symmetry
  literature (Petzka/Ramakrishnan/Grigsby) a concrete corpus in
  the regime their theorems exclude, and elevates FE-P3's
  function-side gluing profile as the separator. (b′) beyond-gauge
  verdicts ONLY in the const class ⇒ weakly informative (const
  nets are the known trivial non-identifiable class, per the
  P-D42 finding): the honest outcome is "no decision-relevant
  beyond-gauge witness at this scale"; F-A's mod-out-gauge fix
  is then justified for the nonconst class on the evidence of
  (a)-style gauge certificates wherever they occur. (c)
  AMBIGUOUS nonempty (either class) ⇒ the degeneracy map of the
  lattice cohort is the datum (which degeneracies actually
  occur, per-pattern). All arms change a decision; none is a
  null.
- **K-H43 (park):** ALL 91 AMBIGUOUS ⇒ the instrument's
  degeneracy scope was miscalibrated for the cohort; the probe
  parks per §13 with the honest negative (a stronger solver is
  prerequisite work, not this probe).
- **X-H43 (falsifiers):** any control failure; cross-check
  divergence from the frozen files; pair count ≠ 91; function
  -class disagreement within a pair; consistency-gate
  violation; P-DET divergence; crash (exit 2). Any X-H43 ⇒ the
  tally is NOT adjudicated; diagnose, amend dated, re-smoke,
  clean re-fire.

## §6 Cost, smoke, and fire

Whole-job ceiling: 900 s process_time (expected: seconds of
solver algebra + machinery import + ≤91 certified_error calls;
the FE-P3 INVAR precedent bounds re-certification cost). Smoke
battery (SMOKE_ONLY flag, captured before WP-H import): pins,
ast-extraction, cross-check, all controls, one real pair, and
P-DET on the subset — all green before any fire. Fire (only
after smoke green): `cd audits/h043-gauge-membership && nice -n
19 python3 executor.py > run-output-h043.txt 2>&1`. Exit 0
clean / 1 X-H43 / 2 crash. The H043 probe is minutes-class and
independent of the P-S40 → P-V41 → FE-P3 and H035 → exp-046
chains; it may fire alongside them per the one-heavy-job rule.

## §7 Binding riders (from the scan; carried verbatim)

1. Mandatory citations in any output record: Petzka et al.
   (10.7557/18.5150), Ramakrishnan (2604.14037), Zhang–Bölcskei
   (2602.00266), Grigsby et al. (2306.06179), Stock–Gribonval
   (2107.09370), Gegenfurtener et al. (2605.18319); the
   classification-existence framing is RETITLED, never claimed.
2. Scope limit: ONE fixed small architecture, instance-level
   certification only; depth ≥ 2 general claims are blocked
   (coNP-hardness guardrail).
3. Box-vs-R^d obligation: gauge-membership implies R²-equality;
   non-gauge pairs are labeled "beyond-gauge (box-scoped)",
   never "R²-inequivalent".
4. Never cite the phantom "Rolle et al." anchor.
