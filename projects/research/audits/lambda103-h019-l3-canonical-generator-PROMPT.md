# λ103 (unit 119) — H019's L3: the canonical flat-generator question (theory worker lane; fired by the orchestrator 2026-11-22 early hours)

You are a worker lane in a research programme (repo:
/Users/yannikheizmann/github/research — GOAL.md binding). Task:
resolve H019's L3 — the ONE open mathematical item of the wave-3
repositioned candidate — with full rigor and machine verification
of small cases. Results PROVISIONAL (§28 two-hands); the
orchestrator adjudicates on landing.

## WRITE-FIRST MANDATE (binding)

Before any work: create
audits/lambda103-h019-l3-canonical-generator/report.md with the
full skeleton (question, definitions, plan, PENDING verdict,
dated), commit, then work. Update incrementally; commit each
stage; push at end.

## Background (absorb first; read the dated layers in full)

- hypotheses/H019-flat-expansion-spline-normal-form.md —
  especially the 2026-11-22 DATED §29 RE-AUDIT ADJUDICATION
  LAYER: the mathematical core (L1/L2/box-locality/witness
  exactness) is ANTICIPATED by Kahlert–Chua's complete canonical
  representation (UCB/ERL M89/32, 1989: Def. 8 δ = #boundaries −
  2; Theorem 1: affine ⊕ hinges ⊕ per-node localized
  g-generators; no redundant parameters; unique-coefficient
  algorithm). H019 is repositioned as that classical
  representation APPLIED per-net as the pocket/sheaf census
  object. L3 is confirmed as the one open mathematical item.
- audits/lambda100-h029-novelty-reaudit/report.md — the re-audit
  that forced the repositioning (read the verdicts + the
  orchestrator adjudication).
- audits/scratch-h019-dim-battery/ — the seed witnesses
  (h019_witness_*.py), incl. the declared-convention data point:
  for a 3-flat with l₃ = l₁ + 2·l₂, the generator
  φ = max(0, x₁, x₁+2x₂) is a valid flat generator (witness #2,
  β = 1 exact).

## The L3 question, sharpened (answer THIS, in order)

**Q1 (the decisive anticipation check — answer FIRST):** Does
Kahlert–Chua's own §4–5 construction ALREADY constitute a
canonical flat-generator basis — i.e., given the arrangement
(the concurrent lines' normalized coefficients) and the function's
jump data, are their nested-absolute-value g_{j,k} terms a FIXED,
canonically-indexed basis with UNIQUELY determined coefficients
(Theorem 1's no-redundant-parameters + the §4 unique-solvability)?
Read ERL M89/32 §§3–5 at full depth yourself (fetch
www2.eecs.berkeley.edu/Pubs/TechRpts/1989/Archive/ERL-89-32.pdf;
pdftotext works; extraction line numbers in the λ100/λ102
reports are reliable guides). If YES with no residual choice,
then L3-in-the-nested-abs-parametrization is ANTICIPATED (record
the locators; the honest residue is at most the max-family
parametrization question below). If there is a residual choice
(their c vs c′ signs; the two g-branches; the (a_{j1}, a_{j2})
basis choice at each node — check Eqs. (21)–(29) and Def. 8's
index map CAREFULLY for choice points), characterize it exactly:
what data must be fixed, and by what criterion, to make the
basis unique.

**Q2 (the max-family version — the actual L3):** H019's census
object uses MAX-family flat generators
(φ = max of k affine forms, or differences of such) rather than
nested absolute values. Given the classical nested-abs basis
(Q1), derive — or prove impossible — a CANONICAL choice within
the max family for a k-fold concurrence in the 2D box setting:
  (a) EXISTENCE: for every k-line concurrence in the box and
      every continuous PWL f in the arrangement's spline space,
      a max-family representation with coefficients uniquely
      determined by f's in-box jump data;
  (b) CANONICITY: the construction is equivariant under the
      arrangement's symmetries and independent of arbitrary
      choices (ordering of the k lines; which two are the "base
      pair"; sign conventions);
  (c) the declared-convention data point: witness #2's
      φ = max(0, x₁, x₁+2x₂) was a DECLARED convention for the
      l₃ = l₁ + 2l₂ flat — determine whether a general canonical
      rule reproduces it (or whether it was one of many equally
      valid choices, i.e., genuinely conventional).
Anchors to position against (from the re-audit): Ovchinnikov
[C-22] (max-min representations are NON-canonical in general);
Fu arXiv:2509.05894 §7 (the decomposition is non-canonical,
"after choosing a complementary subspace"; their worked example
is the same concurrent-triple with a max-difference generator);
Kahlert–Chua's nested-abs parametrization as the classical
alternative that may already be canonical.

**Q3 (machine verification, exact arithmetic):** whatever you
derive, VERIFY on the small cases exactly (Fractions, never
floats — int line coefficients divided in Python produce silent
floats; coerce at load):
  - the concurrent triple {x = 0, y = 0, x + y = 0} with the
    seed witness g = max(0, x, −y);
  - witness #2's arrangement (l₃ = l₁ + 2l₂, φ = max(0, x₁,
    x₁+2x₂));
  - at least one k = 4 concurrence (e.g., {x = 0, y = 0, x+y = 0,
    x−y = 0} — the 4-line pencil) and one PARTIAL-extent
    concurrence (a flat where some lines cross outside the box);
  - check your canonical rule against: uniqueness (two
    independent applications of the rule give the same
    generator), spanning (the generator's span equals the
    classical δ = k−2 increment on the case), and
    non-canonicity reproduction (show explicitly WHERE
    Ovchinnikov/Fu-type non-canonicity would enter if your rule
    failed).
Scripts are seconds-scale; write them under
audits/lambda103-h019-l3-canonical-generator/ with provenance
notes; never import probe_l92.py (module-level execution
overwrites frozen data); copy functions with dated notes.

## Pre-committed bars (declare in the skeleton BEFORE working)

- BAR-ANTICIPATED: L3-classical fires if Q1 yields a canonical
  basis with no residual choice (record locators).
- BAR-DERIVE: L3-derived fires if Q2(a)+(b) hold with machine
  verification on all Q3 cases.
- BAR-HAZARD: L3-impossible fires if you exhibit a concrete
  arrangement where every max-family basis choice leaves a
  residual f-dependent freedom (a Fu-type complementary-subspace
  choice) — i.e., prove the max family admits NO canonical basis
  there.
- A mixed outcome (canonical for k = 3, choice-laden for
  k ≥ 4, or box-extent-dependent) is a legitimate BAR-MIXED —
  state exactly which strata are canonical and which are not.

## Constraints

- Read-only on the repo EXCEPT
  audits/lambda103-h019-l3-canonical-generator/ (create it). Do
  NOT edit the H019 record or any other record — the
  orchestrator writes record layers after adjudication.
- Compute: seconds-scale only. DO NOT touch
  experiments/exp-042-h008-pocket-tilt (a run is in flight); do
  not run anything nice-19 or long.
- If any name/claim in THIS prompt looks garbled, record the
  failure and proceed with correct anchors (λ100/λ101 lesson).

Commit (prefix "λ103 L3:") and push. End with a concise verdict
summary: which bar fired, with the machine-verification counts.
