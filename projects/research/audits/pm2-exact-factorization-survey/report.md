# P-M2 SURVEY — report.md (PROVISIONAL until orchestrator adjudicates)

Inputs: skeleton.md (prereg, 1a05b5c) + survey.md (979c7d0).
Question: is the exact-output-preserving factorizable set a thin
stratum for generic weight matrices, and does any published line claim
exactness + closed-form composition as its currency for NN
representations?

## Per-claim verdicts (details + sources in survey.md)

- **SC-A (genericity/thinness): ANTICIPATED-BY (as content).** The
  thinness is elementary and is the operating premise of the entire
  nearest-structured-matrix genre (Van Loan–Pitsianis 1993 is an
  approximation problem because generic matrices do not factor); the
  dimension-counting machinery is explicitly published in the
  NN-algebraic-geometry line (arXiv:2309.13736, 2408.17221,
  2508.18408) and in Dao 2019's hierarchy statement (all N×N matrices
  only at linear depth). No located source states it as a standalone
  weight-matrix theorem; none needed to.
- **SC-B (exactness + composition as currency): ANTICIPATED-BY for the
  currency; the factorization slot is EMPTY-BY-MATHEMATICS.** Exact
  function-preserving reparameterization of NNs is an occupied, active
  genre — network morphisms/FPTs (arXiv:2410.11038; Simsek 2021),
  exact compression via ReLU-stability (LEO/ISA), and, sharpest,
  arXiv:2611.07233 (Nov 2026): compression over the function-
  equivalence quotient with exact gauge families incl. low-rank FACTOR
  gauges. But every exact transformation in that genre is a gauge or
  degeneracy move (parameter-count-preserving or architecture
  changing); Phuong–Lampert (ICLR 2020) classify the generic exact-
  reparameterization group as permutation+scaling ONLY. No line claims
  exact structured FACTORIZATION + composition for generic matrices —
  because provably none exists (SC-A). The unclaimed slot is unclaimed
  because it is empty, not overlooked.
- **SC-C (LUT/weightless, binary/ternary): ANTICIPATED-BY (confirmed
  approximate).** Weightless (ICML 2018) is lossy in its own title,
  with random Bloomier errors and mandatory retraining; LUT-NN (2023)
  declares three levels of approximation; Boo–Sung 2017 ternary LUT
  coding accepts 0.36–1.34% error; BNN/XNOR are binarized surrogates.
  None claims exact function preservation. The exactness differentiator
  in the INGEST stands, but as a negative boundary only. [Citation fix
  for the orchestrator: the ternary LUT-coding paper is Boo & Sung
  2017, not "Park–Kim–Park 2017" as the INGEST addendum and prior scan
  line state.]
- **SC-D (Monarch/butterfly): ANTICIPATED-BY (confirmed approximate).**
  Monarch's dense-to-sparse path is an explicit Frobenius PROJECTION
  (its Theorem 1, self-described "analogous to Eckart–Young"); Parker
  1995 is an LU-pivoting tool; butterfly/kaleidoscope are trained or
  approximate parameterizations with error-guarantee variants
  (arXiv:2411.04506); the exact side exists only as identification
  WITHIN the class (arXiv:2110.01230) or exact recovery if already
  factorizable.

## GO/NO-GO for the follow-on P-M2 cohort probe

**NO-GO** (recommendation: do not run the cohort thinness probe as an
empirical measurement; retire P-M2 with these findings preserved, per
§13-style convention).

Reasoning:
1. **The probe's outcome is foretold by elementary mathematics.** For
   a random rational cohort, exact membership in any fixed
   subquadratic-parameter factorization class is a measure-zero event
   (SC-A); for the bounded-integer regime of the exact-fit substrate,
   a counting argument gives the same conclusion (factorizations into
   bounded-integer factors are exponentially outnumbered by
   bounded-integer matrices). A probe measuring ~0% would confirm
   what a half-page lemma proves.
2. **The trained-weight case is already empirically answered by the
   literature's own benchmarks.** Kissel–Diepold 2023 measures
   nonzero approximation error for all four structure classes on
   pretrained vision weights; Monarch's D2S fine-tuning accepts
   "comparable accuracy", not identity. Real trained matrices are
   known not to be exactly factorizable; a cohort measurement adds a
   number, not a decision-relevant fact.
3. **The remaining unclaimed content is not a probe.** The only open
   sliver the survey found — the DISCRETE bounded-integer counting
   variant of the genericity argument (small-integer factors vs
   small-integer matrices) — is resolvable by hand as a counting
   lemma, citable alongside Van Loan–Pitsianis, Phuong–Lampert, and
   Dao 2019. If the orchestrator wants anything from P-M2, it is that
   lemma plus this survey's boundary statement, not compute.
4. **The decision the probe was supposed to inform is already made by
   the survey.** Per the INGEST, P-M2's promotable content hinged on
   exactness + composition being unclaimed currency. It is claimed
   (adjacently, by the gauge/exact-compression genre) and impossible
   (generically) as a factorization claim. Running the probe would
   not change that verdict in either direction.

Honest both-ways note: if the orchestrator's frozen-cohort question is
instead "do OUR exact-fit small-integer weights sit on the stratum
more often than random" (trained exact-fit nets could in principle be
more structured), that is a genuinely unanswered empirical question —
but nothing in the INGEST's decision logic rides on it, and the survey
found no published line that would make the answer novel; it would be
an internal boundary datum only. Flagging it so the NO-GO is scoping,
not suppressing.

## Sources rollup (for sources.md if anything is ever promoted)

Van Loan–Pitsianis 1993 (Kluwer; TR 92-109) | Cai–Chen–Xiao KoPA
JMLR 2022 | Dao et al. ICML 2019 (BP hierarchy) | Dao et al. ICML 2022
(arXiv:2204.00595, Monarch) | Vyas et al. kaleidoscope
(arXiv:2012.14966) | Parker 1995 tech reports | arXiv:2110.01230
(butterfly identification) | arXiv:2411.04506 (butterfly error
guarantees) | Kissel–Diepold 2023 (NGC 41:697–722) | Reagan et al.
ICML 2018 (Weightless) | Tang et al. 2023 (LUT-NN, arXiv:2302.03213) |
Boo–Sung 2017 (arXiv:1707.03684) | Phuong–Lampert ICLR 2020 |
arXiv:2410.11038 (FPT theory) | Simsek et al. 2021; Martinelli et al.
2023 | LEO arXiv:2001.00218; ISA NeurIPS 2021 | arXiv:2611.07233
(exact gauges, Nov 2026) | arXiv:2306.02834 (losslessly-compressible
proximity) | arXiv:2309.13736, 2408.17221, 2508.18408 (neurovariety/
genericity) | BinaryRelax arXiv:1801.06313; CSQ arXiv:2212.02770
(vocabulary trap); GPTQ-as-Babai arXiv:2507.18553.
