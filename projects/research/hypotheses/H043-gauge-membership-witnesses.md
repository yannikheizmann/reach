# H043 — Gauge-membership certification of the certified f-equal witness class (embryonic; scan verdict ANTICIPATED-BY, claim scoped to the live sliver)

**Status:** EMBRYONIC, scoped down after the rule-16 scan (report:
audits/scan-h043-identifiability-2026-11-24/report.md). **Verdict:
ANTICIPATED-BY for the original classification framing — that
framing is DEAD and is NOT claimed** (degenerate-locus ReLU
symmetries are classified: Petzka–Trimmel–Sminchisescu 2020 for
2-layer; Ramakrishnan 2026 for shallow; Zhang–Bölcskei 2026
completely for non-degenerate nets). The live claim is the
concrete certified DATUM on the programme's own witnesses + the
conditionally-open certification sliver. Family: INVARIANT
THEORY / parameter identifiability — outside the
exact-representation family (§28 rule 14 mandate; F-G).

## Plain-language question (§30 rule 22)

**"The programme holds 91 certified pairs of small networks that
compute the same function on the box but hash differently under
the parameter-side key. Are those pairs related by the standard
parameter symmetries (unit permutation + positive rescaling) —
certified yes/no by exact rational arithmetic — or do they
witness symmetries beyond the standard gauge group? The answer
decides whether the canonicity defect is a gauge-bookkeeping
artifact (cheap fix: mod out gauge before hashing) or a
genuinely-degenerate phenomenon the canonical form must handle
structurally."** Goal property: INTERPRETABILITY (function
identity/canonicity) + STORAGE (the canonical hash's
correctness). Scale: toy (the frozen λ78 witnesses,
[2,2,2,1] rational-weight nets).

## Prior work and the honest novelty position (scan 2026-11-24;
## orchestrator-verified at the abstracts where marked)

1. **Ramakrishnan, "A Complete Symmetry Classification of
   Shallow ReLU Networks" (arXiv 2604.14037 — orchestrator-
   verified first-hand: "exploit the non-differentiability of
   the ReLU activation to provide a complete classification of
   the symmetries in the shallow case").** Occupies shallow
   classification. DELTA: shallow only; no certified
   box-restricted instance test; local identifiability from
   genericity left conjecture-adjacent per the scan.
2. **Petzka–Trimmel–Sminchisescu, NLDL 2020 (DOI 10.7557/18.5150;
   scan-fetched):** 2-layer complete characterization — "only
   degenerated situations allow additional transformations".
   DELTA: existence + case analysis; no exact-arithmetic
   certification procedure.
3. **Zhang–Bölcskei (arXiv 2602.00266 — orchestrator-verified
   first-hand):** complete MV-logic identification on the unit
   cube, integer/rational/real weights — **explicitly for
   NON-degenerate networks**. DELTA: the degenerate locus is
   precisely what its completeness excludes.
4. **Gegenfurtner–Grillo–Montúfar (arXiv 2605.18319 —
   orchestrator-verified at the abstract: generic 3-layer
   fibers, explicit semi-algebraic descriptions, polynomial-time
   equivalence test):** the generic case at depth. The companion
   discussion (per the scan, full text, citing Froese et al.)
   shows functional equivalence becomes coNP-hard once
   genericity is dropped — **BINDING GUARDRAIL: no depth ≥ 2
   completeness or general-test claim is made by this record.**
5. **Grigsby–Lindsey–Rolnick (ICML 2023):** hidden symmetries
   exist + mechanisms, no classification, no decision procedure.
   Adjacent: Stock–Gribonval (generic/admissible identifiability,
   degenerate set undescribed); Phuong–Lampert (perm+scale-only,
   non-increasing widths — the H042 binding prior); Lim et al.
   survey arXiv:2506.13018 (the symmetry taxonomy).

**ANCHOR ERRATUM (binding):** the title "Identifying and
Mitigating Symmetries in ReLU Networks (Rolle et al.)" —
suggested by the orchestrator's own scan prompt — DOES NOT EXIST
(scan query 3); it is a conflation caught by the adversarial
process. No record may cite it.

**The conditionally-open sliver (NOT claimed as occupied):** an
exact rational-linear-algebra decision procedure, proved sound
AND complete over the degenerate locus, for box-restricted
function identity at fixed SHALLOW architecture. The scan found
it unoccupied, with the explicit falsifier: Ramakrishnan's §6
computable minimal form may already decide degenerate-fiber
identity. This record claims only the DATUM below.

## Cheapest informative test (probe design)

Over all 91 frozen λ78 witness pairs ([2,2,2,1], exact ℚ): for
each of the ≤ 4 layer-permutation choices, solve the exact
linear system in the positive rational unit scalings (c1 for h1,
c2 for h2) implementing the gauge equations layer by layer
(row-matching W1/b1; column-consistency through W2 and the
output weights). Certify per pair: GAUGE-RELATED (exhibit the
permutation + scaling certificate) or NOT-IN-GAUGE (all
permutation branches inconsistent or non-positive). All 91
pairs are already certified f-equal on the box
(l78-fg-p1-verify-results.json; the FE-P3 INVAR leg re-certifies
them independently). Output: the tally {gauge, beyond-gauge} ×
group, with certificates. Minutes-class exact computation.

## Support / weaken / refute

Support = the tally lands; EITHER direction changes the F-A
canonicity program's next step (gauge ⇒ the canonical-hash fix
is mod-out-gauge, cheap; beyond-gauge ⇒ the defect is
structural, elevating the FE-P3 function-side gluing profile and
any degenerate-inclusive certificate work). Weaken = the exact
gauge search proves infeasible at [2,2,2,1] (unlikely: 4
permutation branches × small rational linear systems).
Refute-as-a-contribution = Ramakrishnan's minimal form shown to
decide our instances (then the probe remains a datum about OUR
witnesses, and the classification credit stays where the scan
placed it).

## Broader consequences

The tally types the λ78/λ92 canonicity defect. A beyond-gauge
outcome would hand the degenerate-symmetry literature
(Petzka/Ramakrishnan/Grigsby) a certified, concrete,
box-restricted witness corpus at depth 2 — the regime their
theorems exclude — and a concrete target for the certification
sliver; a gauge outcome closes the defect with a cheap,
publishable fix (mod-out-gauge canonical hashing).

## Binding riders (from the scan; a prereg must carry all)

1. Mandatory citations: Petzka et al. (10.7557/18.5150),
   Ramakrishnan (2604.14037), Zhang–Bölcskei (2602.00266),
   Grigsby et al. (2306.06179), Stock–Gribonval (2107.09370),
   Gegenfurtener et al. (2605.18319); the
   classification-existence framing is RETITLED, never claimed.
2. Scope limit: ONE fixed small architecture, instance-level
   certification only; depth ≥ 2 general claims are blocked
   (coNP-hardness guardrail).
3. Box-vs-R^d obligation: gauge-membership implies R²-equality;
   non-gauge pairs are labeled "beyond-gauge (box-scoped)",
   never "R²-inequivalent".
4. Never cite the phantom "Rolle et al." anchor.

## LANDED — P-G43, 2026-11-24 (W-H43 arm (b) CONFIRMED, the
## strong outcome)

**Tally: 0 GAUGE-CERTIFIED / 91 NOT-IN-GAUGE / 0 AMBIGUOUS —
split: 0/17/0 NONCONST (the decision-relevant class), 0/74/0
CONST (the trivial class).** All controls and gates green
(positive gauge-copy certifications on both const and nonconst
sources, dead-unit free-path, all-branch-refuted negative;
cross-check vs the frozen files; class agreement; P-DET
byte-identical; 364/364 branch refutations are forced-equation
refutations — 302 L3, 62 L1 — each naming the violated
definition-level constraint; orchestrator spot-verified a
nonconst pair's refutations first-hand and re-certified its
f-equality independently, err = 0). Results:
audits/h043-gauge-membership/results-h043.json (executor sha16
e43abce345b0fcfd; skeleton sha16 763da5842fd2ef2b).

**The finding:** the λ78 canonicity-defect class contains ZERO
gauge pairs — none of the 91 certified f-equal witness pairs is
related by unit permutation + positive rescaling. **The func_key
defect is STRUCTURAL, not gauge bookkeeping**: these are
beyond-gauge (box-scoped) f-equalities — degenerate-locus
phenomena at depth 2 with certified instances on NONCONSTANT
functions (17 pairs across 5 groups), the exact regime the
published classifications exclude (Petzka 2020 two-layer;
Ramakrishnan 2026 shallow; Zhang–Bölcskei 2026 non-degenerate).

**Decision changes (the unit's purpose, per rule 21):**
1. F-A: the parameter-side mod-out-STANDARD-gauge canonical-hash
   fix is REFUTED for this defect class — no gauge pairs exist
   for it to collapse. [DATED REFINEMENT 2026-11-24, per the
   second-hand adjudication's preserved objection: the original
   landing prose said "the only route"; the probe certifies only
   that the STANDARD gauge action (permutation + positive
   rescaling) fails on these 91 instances of one [2,2,2,1]
   box-scoped cohort — richer parameter-side normalizations
   (the degenerate-locus transformations the classification
   literature studies) remain OPEN, and function-side
   canonical-by-construction is the only route WITHIN THE
   PROGRAMME'S CURRENT SCOPE.] FE-P3's gluing profile (equal on
   these very pairs per its INVAR leg) is the live
   function-side-separator candidate — FE-P3's landing
   adjudication inherits this datum.
2. The certified corpus (91 beyond-gauge box-scoped pairs, 17
   nonconst) is now standing evidence for the degenerate-symmetry
   literature positioning — and for the conditionally-open
   shallow certification sliver, whose falsifier (Ramakrishnan's
   §6 minimal form deciding degenerate-fiber identity) remains
   open but now has concrete instances to test against.

Riders honored: no classification claim; no depth ≥ 2 general
claim; all pairs labeled box-scoped.

**CONFIRMED by second-hand adjudication 2026-11-24** (file:
audits/h043-gauge-membership/second-hand-adjudication.md; status
CONFIRM): smoke 14/14 re-run; the FULL measurement independently
re-derived in-process, byte-identical to the landed results JSON
(P-DET re-verified); 12/12 spot branches reproduced by the second
hand's OWN exact Gaussian-elimination solve of the §3 system —
each refuted even without positivity (system inconsistent
outright), reasons matching the recorded ones verbatim; sha16
integrity of executor + skeleton + all 5 pins re-verified; a
label-caveat audit (defaulted free unknowns can never
manufacture a violation; 0 L2-labeled reasons in the record)
resolved to NO soundness gap. X-H43 did not fire. TWO objections
preserved on the record: (1) the consistency gate is VACUOUS on
the witness universe (0 certified pairs → 0 in-probe f-equality
re-certifications; the 91 witnesses' f-equality is carried by
the frozen λ78 record + cross-check, plus 3 first-hand spot
re-certifications) — this objection CLOSES at FE-P3's landing,
whose INVAR leg re-certifies all 91 pairs first-hand;
(2) the scope-wording objection, resolved by the dated
refinement above. [Registration note: the prereg's "λ-numbered
adjudication" phrase is old-idiom; under the §30 lean regime the
adjudication registers as this dated record + the committed
second-hand file + one LEDGER line — the dormant wave-marker
ledger is NOT consumed (λ236 remains held for W19-X).]**
