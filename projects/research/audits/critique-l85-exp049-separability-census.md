# CRITIQUE λ85 — exp-049 / H016: the certified additive-separability census (second hand)

**Unit:** UNIT ONE HUNDRED-FIVE (λ85), remit recorded at the tail of
`knowledge/CRITIC-PROTOCOL.md` (fired 2026-11-21 on the FOLD-branch
landing; the repair audit is a first-class remit item).
**Object:** `experiments/exp-049-h016-separability-census/` —
`run_exp049.py` (executor, post-repair), the FROZEN prereg
`knowledge/frontiers/FH/PREREGISTRATION-H016-EXP049.md` (read IN FULL
incl. the freeze layer), `README.md` (results layer + repair note),
`run-output.txt`, `results-e049.json`,
`run-output-attempt1-CRASHED.txt`.
**Adjudicated outcomes:** S28 = 0/28; 414/414 degenerate separable ALL
collapse-explained; ν-spectrum min 0.00434 / median 0.0654 / max
0.4201, ratio 96.8; BRANCH FOLD (F).
**Scratch:** `audits/scratch-l85/` (replay + all check scripts +
outputs). Total compute this unit: ~5 min single-CPU (sanctioned).

## VERDICT TABLE

| Check | Verdict | Evidence (first-hand) |
|---|---|---|
| (i) Deterministic replay | **VERIFIED** | full re-run 36.3 s (sanctioned; scratch copy, registered artifacts untouched): 28 cohort + 414 degenerate per-net records + adjudication ALL IDENTICAL to `results-e049.json` (every field, timing-metas excluded by design); transcript byte-identical after timing-number normalization; FOLD branch reproduced. `audits/scratch-l85/{run_exp049.py, run-output.txt, results-e049.json, compare_replay.py}` |
| (ii) Repair audit (first-class) | **VERIFIED** | see §2 below — the stale-end diagnosis confirmed by PRE-FIX reconstruction (chains [−16,7] / [−16,0,7/2] reproduce; `max()` empty-iterable crash class reproduces); the FIXED `build_factor` proven by a 2000-trial invariant fuzz (always spans `[cuts[0], cuts[-1]]`, tiles, reconstructs, canonical merges) + hand re-derivation of the crash net's u/v factors from its cut sets (U=[−16,7,16], V=[−16,0,7/2,16] re-derived from the net; canonical forms u: [−16,16] slopes [0]; v: [−16,0,16] slopes [0,1] CONFIRMED; f = u+v−f(0,0) exact on a 9×9 grid); `len(bps)−2` is the correct interior-breakpoint count; the 4 regression cases pin exactly the constant-merge / trailing-merge / mid-merge / reconstruction classes and WOULD have failed pre-fix. `audits/scratch-l85/repair_audit.py` (20/20 PASS) |
| (iii) Certificate soundness | **VERIFIED** | biconditional re-derived (both directions two-line, sound); obligations (i)/(ii) re-derived (see §3 for one precision note); adversarial coincident-wall probes P1/P2/P2b/P3/P4/P5 all decided CORRECTLY — in particular **P2b** (a hand-built net whose GENUINE kink wall x2=0 CONTAINS the u-slice, with u's real breakpoint at the transversal crossing x1=0 ON the coincident wall, and f non-separable by hand H(2,1)=−2) is correctly REJECTED with exact witness (2,2), H=−2, verified by DIRECT evaluation; all separable probes cross-checked by 400-point dense direct-H scans; the coincident case occurs in the registered degenerate universe itself (18/18 sampled nets have slice-coincident arrangement walls). `audits/scratch-l85/{debug_p2.py, debug_p2b.py, soundness_and_scans.py}` |
| (iv) The two lower bounds | **VERIFIED** | both proofs re-derived by hand (|Δ(s)|≡0 telescoping + 4‖g‖∞; H linear, H(s)≡0, triangle inequality, vertex-exactness on affine-per-subregion H); independent re-implementation of the D2 rectangle family recomputes LB_rect, LB_rect\|W AND the argmax rectangles exactly on rand02/rand10/rand27 (= the ν min/max nets); hsup_B attained at the stored argmax by direct evaluation and dominates 600 random rational H samples per net; ν/β normalization arithmetic exact per net (ν = max(LB_rect\|W, ‖H‖∞\|W/4)/8; β = LB/(2M)); spectrum min 5/1152, max 121/288, ratio 484/5 = 96.8 EXACT. One record-precision catch on the median (§4) |
| (v) The 414 collapse reading | **VERIFIED** | recomputed from the stored factors for ALL 414: ≤1 interior breakpoint per factor, zero offenders; distribution: 1 both-constant, 413 exactly-one-interior-bp-in-a-factor, ZERO factors with ≥2 under the STRICTEST reading; first-hand sample of 16 nets (all 6 D-nets + 10 family) with factors REBUILT from cut sets via an INDEPENDENT strip-cut + merge path — identical breakpoints/slopes, reconstruction exact at 60 random rational points per factor |
| (vi) The FOLD adjudication | **VERIFIED** | `adjudicate` (run_exp049.py:956–999) implements the frozen §5/D5 order: gate breaches (none: VOID/CERT-INFEASIBLE 0/442), non-collapse separables (none), kink-escapes ≥5 (0 flags), S28 ≥ 1 (no), D414 = 0 (no — 414), → F. No rule skipped; all inputs re-verified from the record; the fold statement matches the prereg §5/§6 pre-committed wording (§5 note below) |
| (vii) Adversarial hunt | **VERIFIED (0 branch-changing findings)** | all 28 cohort witnesses re-verified by DIRECT evaluation (point + exact nonzero H, independent of the refinement); coverage identity Σ areas = (2M)² exact for all 442 nets from the stored strings; all 414 separable nets have LB = 0 (rigorous-bound consistency); byte-ratio arithmetic exact ×414; kink-escape flags 0 with the D4 consistency asserts unfired; attempt-1 stratum-1 identical to the fresh run (28/28 lines, timing-stripped); max cohort time 1.283 s (README's rand19 1.28), no near-cap flags |

## CATCHES (PROMINENT)

### CATCH 1 (record precision, NON-BLOCKING): the ν-spectrum "median 0.0654" is NOT the median

The registered spectrum statistic "median 0.0654"
(`experiments/exp-049-h016-separability-census/README.md:115`,
`logs/decisions.md:252`) is the **upper-middle order statistic**
(ν_(15) = 113/1728 ≈ 0.065394), not the standard even-count median of
the 28 values: **(49/768 + 113/1728)/2 = 893/13824 ≈ 0.064598**.
Verified first-hand from the stored per-net ν strings
(`audits/scratch-l85/scans-out.txt`, "CATCH CONFIRMED" line). Impact:
NONE on the branch — the §5 informativeness bar reads max/min only
(r = 484/5 = 96.8, exactly as registered); the median is descriptive.
Remedy: dated one-word erratum at the two record locations (or an
explicit "upper-median" label). The registered min/max/ratio are all
EXACT and stand.

### NOTE 1 (proof-precision, non-blocking): obligation (ii)'s parenthetical is imprecise for coincident walls

`run_exp049.py:96–97`: "that line is not parallel to L (else it would
not meet L)" — a **coincident** wall IS parallel to L and meets L
everywhere, so the parenthetical as written does not exclude it. The
conclusion stands by a slightly different argument, which the
docstring's one-sided-cell machinery already contains and my hand
re-derivation supplies: two upper-side cells cannot be separated AT A
POINT of L by a line CONTAINING L (it lies along L and cannot split a
one-sided neighborhood), so any adjacent-cell change point on L is a
transversal crossing, hence in U. The adversarial probe **P2b**
exercises exactly this configuration (genuine coincident kink wall +
real breakpoint at a transversal crossing) and the certificate decides
correctly — empirically closing the gap. Precision-only; no
registered value affected.

### NOTE 2 (scope wording, non-blocking): the fold statement's "universe" reading

README results layer: "additive separability on the [2,2,2,1] universe
EXACTLY characterizes the collapsed/degenerate configurations". The
census supports this for the TESTED universe (28 generic + 414
degenerate); as a claim over the full architecture class it is the
pre-committed F-C boundary-theory fold (prereg §5/§6 pre-commit the
"separability ⟺ collapse" fold language, and the H016 record
pre-commits it), not a new census-verified universal. The README
matches the prereg's wording; record as-is, no action.

## §2 The repair audit (first-class) — detail

- **Diagnosis confirmed.** The pre-fix `build_factor` reconstructed
  from the README's description reproduces the truncated chains on the
  crash net's cut sets EXACTLY as recorded (u: [−16,7]; v: [−16,0,7/2])
  and reproduces the crash class (`ValueError: max() iterable argument
  is empty` at the corrobororation loop's piece locator, for any point
  beyond the stale end). The README's claim "the crash prevented a
  silently-wrong encoding rather than causing one" is right: the
  crash is in the FACTOR-BUILDING/corroboration stage, AFTER the
  separability certificate had already decided — and the crash net
  IS separable, so no verdict was at risk.
- **The fix is correct and minimal.** Post-fix
  (`run_exp049.py:645–667`): `bps = [p[0] for p in pieces] +
  [cuts[-1]]` — the chain starts at `pieces[0][0] = cuts[0]` (the
  first interval is always appended: `pieces` is empty) and ends at
  `cuts[-1]` BY CONSTRUCTION, so the merged chain ALWAYS spans
  [cuts[0], cuts[-1]]. Tiling: `bps[k+1] = pieces[k+1][0]` (the next
  appended piece's interval start) for k < last; the skipped
  (merged) intervals share the slope by the merge condition and the
  function is continuous PWL, so one affine function governs the
  whole merged interval — piece k's slope is valid on
  [bps[k], bps[k+1]]. Intercept bookkeeping: re-derived as
  `g(p[0]) − slope·p[0]` at the MERGED piece's own start
  (`run_exp049.py:663–666`) — correct for the whole merged interval
  (verified: the crash net's tail intercept is 0, re-derived from
  the merged start 0, not the stale 7/2). 2000-trial randomized
  invariant fuzz (random exact cut sets + PWL interpolants):
  domain-span, strict increase, reconstruction at all cuts and
  midpoints, and canonical-merge minimality hold in every trial.
- **`len(bps)−2` is the correct interior-breakpoint count**
  (`run_exp049.py:904–905`): `bps` includes both domain endpoints by
  the span proof, and the merge is canonical (no adjacent equal
  slopes — asserted in the fuzz), so the count of interior
  breakpoints is exactly `len(bps)−2`. The F-branch collapse
  criterion reads precisely this (D3's pinned semantics).
- **The 4 regression battery cases pin the bug class.**
  `run_exp049.py:1114–1138`: (case 1) constant-merge = the crash
  net's u shape; (case 2) trailing-merge = the crash net's v shape
  (the EXACT [−16,0,7/2,16] cut set); (case 3) mid-merge; (case 4)
  reconstruction at cuts/midpoints — the locus that CRASHED
  pre-fix (the midpoint of [7/2,16] lies beyond the stale end 7/2).
  Confirmed by running the pre-fix code against the battery's inputs:
  case 2's chain end is 7/2 ≠ 16, i.e. the battery FAILS pre-fix.
  The L3 gap (the original battery's separable control had no merge
  case) is genuinely closed.

## §3 Certificate soundness — hand re-derivations (summary)

**Biconditional.** (⇐) H ≡ 0 ⇒ f = u + v − f(0,0), a sum of
univariates. (⇒) f = g₁+g₂ ⇒ H = [g₁(x₁)+g₂(x₂)] − [g₁(x₁)+g₂(0)] −
[g₁(0)+g₂(x₂)] + [g₁(0)+g₂(0)] ≡ 0. Both directions sound; the anchor
(0,0) is legitimate even ON a wall (f continuous, single-valued on
shared boundaries — verified against the machinery's cell semantics by
the direct-evaluation witness checks).

**Obligation (i).** Components of the slice ∖ (arrangement walls ∪ ∂B)
lie in single cell interiors (walls = cell boundary lines by D1);
u affine on each; consecutive distinct U-points bound one component;
continuity closes endpoints. Sound. (One formal caveat, resolved by
(ii): when a wall CONTAINS the slice, the components of
slice ∖ walls are empty — the certificate's affinity on strips then
rests entirely on (ii), which the executor provides. The engine's
corroboration asserts cover this transition.)

**Obligation (ii) + U/V completeness.** The inter-cut-interval
one-sided-cell argument (single closed convex A⁺ meeting a one-sided
neighborhood of every point of I; same for A⁻; change points require a
separating line through a point of I, which must cross L transversally
— see NOTE 1 for the coincident-wall refinement — hence in U). The
"every wall contains L" degenerate: no transversal crossings, upper
side is a single cell, u affine outright — verified empirically by
probe P1. Wall-arrangement vertices ON the slice are crossings of the
coincident wall with a second line that crosses L transversally there
→ in U — verified empirically by P4 (both control walls crossing L at
one point) and P2b. **U/V are complete breakpoint supersets in all
cases; the transversal-only reading (D1's arrangement wall set,
strip_cuts at run_exp049.py:521–536) is correct.**

**Adversarial probes (iii), all decided correctly by the vertex
certificate:**
- P1 `relu(x2)`: every-wall-contains-slice; separable; u affine
  outright. ✓
- P2 `relu(x1)+2relu(x2)`: coincident wall x2=0 on the u-slice, u's
  real breakpoint at the transversal crossing 0; separable ✓ + dense
  direct-H 400/400 zero. ✓
- **P2b** `relu(relu x1 − 2 relu x2)+relu x1+relu x2`: GENUINE kink
  wall x2=0 containing the u-slice + non-separable (hand H(2,1)=−2);
  **REJECTED**, witness (2,2) H=−2 exact, direct-eval verified, dense
  scan corroborates. ✓ — this is the configuration the remit asked me
  to construct, and it is the hardest case for obligation (ii): a real
  u-breakpoint hiding ON a wall that contains the slice line, caught
  by the transversal-crossing cut. ✓
- P3 duplicate units (both slices coincident): separable, factors
  merge to double slope. ✓
- P4 (the frozen control): vertex-ON-slice double crossing; rejected
  with exact witness. ✓
- P5 `relu(x1)`: coincident wall on the V-slice; v affine outright. ✓
Additionally: the coincident case is not exotic — 18/18 sampled
degenerate nets have slice-coincident arrangement walls, so the
registered 414 separable positives exercise (ii) pervasively.

## §4 The bounds — hand re-derivations + recomputation

- **|Δ(f)|/4**: Δ(s) ≡ 0 for separable s (telescoping over g₁/g₂);
  |Δ(f)| = |Δ(f−s)| ≤ 4‖f−s‖∞. Sound, classical. ✓
- **‖H(f)‖∞/4**: H linear in f; H(s) ≡ 0; H(f) = H(f−s);
  |H(g)(x)| ≤ 4‖g‖∞ pointwise. Sound; kink-local (H(affine) ≡ 0);
  vertex-exact because H is affine per full-dim subregion and the
  sup of an affine function over a polygon is attained at a vertex.
  No counterexample found; the bound is tight-shaped but valid. ✓
- Independent recompute (`soundness_and_scans.py`): my own rectangle
  family (independent Cramer intersections + box-edge points + G
  midpoints + successor pairs) reproduces LB_rect, LB_rect|W and the
  argmax rectangles EXACTLY on rand02 (1837/108, 385/1392), rand10
  (17/36, 0), rand27 (2321/432, 4829/3456). hsup_B attained at the
  stored argmax by direct evaluation (1291/9, 25/12, 497/12) and
  dominates 600 random rational H samples per net. Normalization
  arithmetic exact per net. Spectrum: min 5/1152 (rand10), max
  121/288 (rand27), ratio 484/5 = 96.8 exact — all as registered
  (median: see CATCH 1).

## §5 The FOLD adjudication — against the frozen rules

Frozen §5 order, as implemented (run_exp049.py:971–997) and as
registered: (1) gate breaches — VOID/CERT-INFEASIBLE count 0 over all
442 records (recomputed from the record); (2) separable degenerate
not collapse-explained — 0 (recomputed from stored factors, §v above,
and under the strictest reading); (3) kink-escape count ≥ 5 — 0 flags,
each with the D4 both-maxima-zero consistency assert unfired;
(4) S28 ≥ 1 — no (0/28, every net carrying a direct-eval-verified
exact witness); (5) D414 = 0 — no (414/414); **→ FOLD (F)**. The
D6 denominator rule is E-branch-scoped and not reached. The code's
internal order of the three MIXED triggers (non-collapse before
esc) differs in sequence from the prereg's D5 prose enumeration but
not in substance (all three empty; the branch is forced identically
under any order). The fold statement ("pocket = degeneracy pocket",
folded into F-C boundary theory, NO new frontier) matches the prereg
§5/§6 pre-committed wording verbatim in content. NOTE 2 records the
one scope-reading caveat.

## §6 Adversarial conclusions

No branch-changing finding. Specifically hunted and NOT found: a
cohort net whose certificate could be wrong (all 28 witnesses
direct-eval-verified; hsup domination checks; the two suspected-hard
kink-locality configurations constructed and decided correctly); a
degenerate net not collapse-explained under stricter readings (0/414,
strictest reading included); a kink-escape misclassification (0
flags, consistency asserts unfired, and the one |W-rectangle-zero
net, rand10, has ν > 0 from ‖H‖∞|W — correctly NOT flagged); a
silently-wrong encoding from the repair (the crash fired BEFORE any
results write; attempt-1 stratum-1 identical to the fresh run 28/28;
the fresh run is complete and deterministic-reproducible).

## Bottom line

**ACCEPT.** The registered outcomes are genuine, exactly reproducible,
and correctly adjudicated: S28 = 0/28 with exact direct-verified
witnesses; 414/414 separable ALL collapse-explained (verified from
stored factors AND first-hand on 16 nets incl. all six D-nets via an
independent factor-rebuild path); ν-spectrum min/max/ratio exact;
BRANCH FOLD (F) per the frozen §5 rules with no rule skipped. The
repair (stale-end fix + 4 regression cases) is correct, minimal, and
provably pins the bug class. ONE non-blocking record-precision catch
(the ν "median" is the upper-middle order statistic, not the median —
CATCH 1; erratum recommended at README.md:115 and
logs/decisions.md:252; no branch input affected) and two non-blocking
precision notes (obligation-(ii) parenthetical wording; the fold
statement's "universe" scope reading). The FOLD registers and the
H016 record's status updates may proceed on this ACCEPT, with the
median erratum folded at the orchestrator's discretion.

*Audited by λ85, 2026-11-21. All checks first-hand; scripts and raw
outputs preserved under `audits/scratch-l85/` (replay census,
repair_audit.py 20/20, soundness_and_scans.py 62/62 incl. the CATCH
CONFIRMED line, compare_replay.py, debug_p2.py, debug_p2b.py).*
