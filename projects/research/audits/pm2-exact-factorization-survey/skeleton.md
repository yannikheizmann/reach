# P-M2 SURVEY — skeleton.md (PREREG, committed BEFORE any searching)

Lane: `audits/pm2-exact-factorization-survey/` — literature-survey lane only
(no experiments, no compute; output is a survey record the orchestrator
adjudicates). All findings PROVISIONAL until orchestrator first-hand
verification. Parent record: INGEST-2026-11-22-bitboard-encoding.md
(P-M2 = "output-preserving structured factorizations", survey-first).
Prior scans already on the log (λ120 tail, 2026-11-22): approximate/lossy
genre occupied — Reagan ICML 2018 Weightless; structured-sparse ternary
LUT coding (Park–Kim–Park 2017); Kissel–Diepold 2023 survey. Tang et al.
2023 LUT-NN is on the λ120 scan line.

## THE QUESTION (plain language)

For a generic weight matrix, is the set admitting EXACT output-preserving
factorizations (Kronecker-product, butterfly, Monarch-style, or
small-integer exact factors) a thin stratum — and does any published line
already claim exactness + closed-form composition as its currency for
neural-network representations?

## SUB-CLAIMS, each phrased FROM THE CLAIM (external phrasing, not
## project vocabulary)

**SC-A (genericity/thinness of exact structured factorization).** The set
of matrices expressible as a single Kronecker product A⊗B (or a fixed
butterfly / Monarch / fixed-sparsity-pattern product with fewer free
parameters than the ambient space) is a low-dimensional algebraic
subvariety of matrix space — dimension m1n1+m2n2−1 (one scale quotient)
vs m1m2n1n2 ambient entries — hence measure-zero; a GENERIC matrix (e.g.
random rational entries) admits NO exact factorization of these types,
and any "factorization" of a generic matrix is necessarily approximate.
Sub-question: is this elementary dimension/thinness count already STATED
or USED as such in the NN-compression / structured-matrix literature
(e.g., as justification that nearest-Kronecker is approximation theory,
or that butterfly/Monarch are restricted-architecture approximations)?

**SC-B (exact-invariance + closed-form-composition lines).** Some
published line takes, as its CURRENCY for neural-network representations,
(a) EXACT function preservation under a reparameterization/substitution of
the weights (the realized input-output map is provably unchanged), AND
(b) a CLOSED-FORM composition law telling how the exactness composes
across layers (e.g., exact reparameterization of layer 1 composed with
layer 2 remains exact, with carry/isolation bounds). Literature to check:
exact-reparameterization / functionally-equivalent-networks literature;
low-memory exact substitutes; certified / provably-lossless quantization;
weight encodings with exactness guarantees.

**SC-C (LUT/weightless + binary/ternary: approximate-vs-exact status).**
The lookup-table/weightless line (Reagan et al. ICML 2018 "Weightless";
Tang et al. 2023 LUT-NN) and the binary/ternary weight lines
(Courbariaux 2016; Rastegari XNOR-Net 2016; Park–Kim–Park 2017 ternary
LUT coding) are APPROXIMATE/lossy weight encodings: the network function
changes; none of them preserves a generic trained matrix's exact
input-output map. Sub-question: confirm each line's approximate vs exact
status first-hand at the abstract/claim level, and check whether any
member claims exactness.

**SC-D (Monarch/butterfly: approximate-parameterization status).** The
Monarch line (Dao et al. 2022) and the butterfly lines (Parker 1995;
Vyas et al. 2022 "Low-rank... via butterfly factorization"; Chen et al.
2020? Butterfly Transform / De Sa et al. butterflies) are
approximate-parameterization / training- or inference-efficiency lines:
they impose the structure BEFORE or DURING training (or approximate a
trained matrix by projection), rather than exactly reparameterizing a
generic given matrix. Sub-question: confirm; note any statement of
generic-matrix non-representability / expressivity limits in these papers.

## SEARCH QUERIES (with terminology variants), preregistered

SC-A queries:
- "nearest Kronecker product approximation" Van Loan Pitsianis
- Kronecker rank decomposition set of Kronecker products dimension
  variety Segre
- "generic matrix" no exact factorization measure zero structured
- butterfly matrix parameterization expressivity generic matrix not
  representable dimension count
- Monarch matrix expressiveness approximation generic dense matrix
- low-rank matrices measure-zero set neural network compression generic
- algebraic variety structured matrices neural network parameter count

SC-B queries:
- functionally equivalent neural networks reparameterization exact
- exact reparameterization network preserve function exactly
- lossless weight compression neural network exact function preservation
- certified exact quantization neural network provably lossless
- low-memory exact substitute weight matrix provably identical outputs
- exact weight encoding carry isolation composition layers

SC-C queries:
- weightless lossy weight encoding neural network ICML 2018
- LUT-NN lookup table neural network quantization approximate
- binary weight network XNOR-Net approximate function change
- ternary weight coding lossy accuracy drop

SC-D queries:
- Monarch matrices Dao 2022 dense to structured approximation
- butterfly factorization Parker 1995 Vyas 2022 low-rank approximation
- butterfly transform neural network efficient training De Sa
- structured matrix training efficiency approximation versus exact

## VERDICT VOCABULARY (per NOVELTY-SCAN-LOG rules)

Per sub-claim, one of:
- **novel** — nothing in the located literature states/uses the claim's
  content;
- **scoped-novel** — the core content exists but the specific combination/
  scope is unclaimed (scope shrinkage RETITLES, never deletes);
- **anticipated-by** — a located source already states the claim's content
  (name the source; this KILLS the corresponding novelty credit for P-M2);
- **contradicted** — a located source states the opposite.

Survey standard: ≥3 nearest works per sub-claim with the EXACT delta
stated against each. Searches claim-phrased per rule 2 (never from the
project's own vocabulary alone).

## DELIVERABLES MAP

1. skeleton.md (this file) — committed+pushed BEFORE searching.
2. survey.md — per sub-claim: ≥3 nearest works, exact deltas, verdict.
3. report.md — per-claim verdicts + GO/NO-GO recommendation for the
   follow-on P-M2 cohort probe (would the probe's outcome still change
   a decision given the survey, or is the question already answered by
   the genericity argument?).
4. One scan-log line per sub-claim appended to
   knowledge/frontiers/NOVELTY-SCAN-LOG.md, marked "P-M2 survey".
