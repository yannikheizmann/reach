# WP-PW2 — canonicalize-BEFORE-slice (H036 P-W2, the lane's headline) — PREREGISTRATION (write-first, frozen BEFORE any run)

Worker lane, fired by the orchestrator 2026-11-23 per
`oversight/USER-ADDENDUM-2026-11-23-weight-curve-scheme.md` (BINDING:
P-W2 = "gauge-fix channels via the programme's correspondence
machinery BEFORE slicing" — a step-0 before the user's five scheme
steps, which are restated faithfully below; the do-not-dilute clause
binds) and `hypotheses/H036-weight-curve-slice-order-fit.md` (P-W1
LANDED: B1 0/45 — the scheme as stated is dead at toy scale by the
measured permutation wall; B2's 25-net perm-free signal = quantile /
distribution modeling of SORTED scalars). All results PROVISIONAL
(§18/§28) until the orchestrator adjudicates. Binding conventions
INHERITED VERBATIM: WP-H (commit 176bef9: box B = [−2,2]², the
overlay-vertex certified-error instrument, the q_b tie rule,
per-layer empirical-entropy accounting, the frozen census import)
via the P-W1 executor (audits/wp-pw1-weight-curve/executor.py,
sha-asserted at load, READ-ONLY — its amendment-4 perm accounting,
families, orderers, and exact-LSQ pipeline are the shared
machinery); and the P7 canonical-form machinery
(audits/wp-p7-canonical-form/executor.py, sha-asserted at load,
READ-ONLY — `canonicalize_A` only, arm A: C1 → fixpoint{C2,C3,C5,
C4,C6} → C7, exact with per-step certificates, `eps_cert(W, C_A(W))
= 0` on 45/45 in the P7 run).

**Plain-language question (§30 rule 22):** if we first put each
trained net into its exact canonical form (free, certified), do its
weights then lie near a curve well enough that curve + residuals
beats just storing the canonical weights? **Goal property:
STORAGE; scale: toy** (the frozen exp-024 census population; the 22
nonconstant trained nets are the bar population, 9 random nets the
context controls; the 14 certified-constant nets are EXCLUDED per
the P7 precedent — a [2,0,0,1] constant has nothing to curve).
**Unit test (rule 21):** either answer changes the lane's decision
— B-K1 firing promotes the POST-HOC-canonicity headline (scoped vs
ILWP's training-time regularizer); B-K1 failing parks the lane's
toy-scale continuation and re-labels the P7 win as entropy-coupled
— both change the frontier map.

**Why this is a genuine test, not a demonstration (frozen before
the run):** P7's C7 canonical unit order is a LEXICOGRAPHIC SORT of
each unit's own (weight-vector, bias) — a VALUE-DERIVED order (the
first-column weights of each layer are non-decreasing along it). So
the canonical order is a real candidate carrier for part of the B2
quantile gain, which required value-sorted orders. Against it: the
lex sort is not a magnitude sort (only the first coordinate is
monotone), and P7's dead-unit removal strips exactly the value
multiplicity the quantile curve feeds on. The two forces are
opposed; the measurement decides.

## 1. The scheme (verbatim-faithful restatement; P-W2 prepends step 0)

0. **Canonicalize (this lane's step):** C_A via the imported P7
   machinery, exact, per-step certified, free (code-resident
   rules; the P7 side byte is charged in the c16 floor exactly as
   P7 froze it).
1. **Slice:** arm S = every weight + bias of the (canonical or
   original) net as scalar points; arm C = per-layer columns.
2. **Order:** the ADDRESS enumeration (code-resident, ZERO
   permutation bytes — this is the legitimate perm-freedom that
   P-W1's chosen orders lacked); SORT-CAN (diagnostic only) = the
   sorted order on the canonical net, permutation charged
   (amendment-4 accounting) AND uncharged (the B2-style
   reference).
3. **Fit g:** the P-W1 families G0/G1/G2/G3/K2/K3/T3 (exact
   rational LSQ; T3 rationalized basis).
4. **Restore:** quantized coefficients + quantized residuals (the
   P-W1 accounting: coefficient entropy + residual entropy [+ bias
   entropy for arm C]); every value path exact.
5. **Acceptance:** certified function-level error of the FULL
   chain (candidate vs the ORIGINAL net — canonicalization is
   eps = 0, so the chain error is the curve+residual error
   measured by the frozen instrument vs A_orig) vs parameter
   budget at the 1/16 gate — ALWAYS against BOTH baselines: row
   zero (rz16, WP-H) and the canonical floor (c16 = the rebuilt
   canonical curve's bytes*(1/16) + the P7 side byte), AND the
   degenerate lookup-table g (B4).

## 2. Arms (per net)

- **ADDR-ORIG:** original net, address order, both granularities
  (S + C), all families, b ∈ 0..10 — the perm-free address-order
  reference P-W1 did not compute (its arms used chosen orders).
- **ADDR-CAN:** canonical net, canonical address order, both
  granularities, all families, b ∈ 0..10 — the headline arm.
- **SORT-CAN (diagnostic):** canonical net, sorted scalar order,
  all families — perm charged (`bytes`) and uncharged
  (`bytes_noperm`), the B2-style quantile reference on the
  canonical net.

## 3. Frozen bars (two-sided)

- **B-K1 (headline):** does any ADDR-CAN arm (S or C, any family)
  beat BOTH baselines under the SIDE-SYMMETRIC accounting (fixed
  at draft review after scratch, PRE-registration — the curve arms
  reconstruct the CANONICAL SHAPE, so they pay P7's side byte
  exactly like the canonical floor does; the amendment-4 lesson
  applied at the right time)? Hit iff `arm_bytes < c16_raw` AND
  `arm_bytes + side < rz16` (the side-adjusted curve total must
  beat both floors; c16_raw = the canonical curve's bytes*(1/16)
  before the side byte, so the side cancels on that comparison).
  YES ⇒ POST-HOC canonicalization is a curve-compression
  precondition — the lane's positive headline (novelty perimeter
  point (v): ILWP's predictability intervention is training-time).
  NO ⇒ the P7 win is entropy-coupling, not curve-coupling; the
  lane parks toy-scale with the boundary law extended.
- **B-K2 (the addendum's question, measured directly):** per net,
  ADDR-CAN best bytes vs ADDR-ORIG best bytes at the gate — the
  delta isolates canonicalization's effect on curve-compressibility
  (the multiplicity interaction measured); median ratio + win/loss
  counts (the side byte noted per row — a fixed +1, not
  curve-compressibility); PLUS the explicit readout: P-W1's 25 B2
  winners — how many remain winners under SORT-CAN noperm (the
  "re-run P-W1's winning configurations" instruction, executed)?
  Survival charged honestly: `sort_can_noperm + side < rz16`.
- **B-K3 (mechanism diagnostic):** SORT-CAN noperm vs ADDR-CAN per
  net — how much of the quantile gain does the free canonical
  (lex) order capture?

## 4. Controls

- **T0 (WP-H row zero):** 3 declared nets, byte-match
  results-wph.json (err + ent_bytes, every b).
- **T0′ (P7 reproduction):** rebuilt `canonicalize_A` canonical
  sizes + fired-rules + the canonical curve (err + ent_bytes at
  every b) + floors byte-match results-wpp7.json on 3 declared
  NONCONSTANT nets (bump-a0-s1 — C2/C3-firing; bump-a1-s0 —
  C7-only; rnd-a1-s0 — random; the originally drafted third tag
  rnd-a0-s0 is certified-constant and was swapped at draft review,
  pre-registration — a constant net has no curve to check) plus
  the sizes/changed/floors check on ALL nonconstant nets and the
  const classification on all 45; any divergence is a KILL.
- **B4:** the table arm ≡ row zero (original nets) and ≡ the
  canonical curve (canonical nets), exact symbol-multiset checks,
  3 declared nets each.
- **RED battery:** the WP-H/P-W1 REDs verbatim (overlay,
  instrument, float, perm-sequence) + the amendment-4 perm
  hand-cases (cost-model constants are code — the run-1 lesson).
- **Determinism:** smoke ×2, production ×2 byte-identical.
- **Value-path guard:** floats only in cost-model reals and the
  declared T3 basis construction (rationalized before any value
  path).

## 5. Honesty rails (frozen)

- The B2 mechanism is declared: the quantile gain is generic
  value-distribution structure (random nets won MORE than
  trained). A B-K1 win that is merely the quantile mechanism
  leaking through the lex order must be identified as such (the
  random-context nets get the same readout; if random nets win
  B-K1 too, the finding is distribution-structure, not
  canonicity — reported exactly that way).
- The 14 constant nets excluded (P7 precedent).
- Deviations from this skeleton: dated amendments only, never
  silent.
- Runtime: ~2× P-W1's instrument load (≈ 4 min expected, ONE
  process, nice 19); abort + dated prune if > 2 h.

## 6. Frozen predictions (both ways, before the run)

- **P-A (sharpened null, from the B2 mechanism):** B-K1 fails on
  all 22 — the lex order captures little of the quantile gain and
  the removals strip its fuel; B-K2 ≈ 1 on C7-only nets, the
  delta driven by removal-fired nets' multiplicity loss.
- **P-B (the surprise):** some net where the lex order's
  first-column monotonicity carries enough structure that
  ADDR-CAN beats both floors — the POST-HOC headline fires.
