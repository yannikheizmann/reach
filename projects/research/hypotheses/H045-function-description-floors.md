# H045 — Two-part description floors for the function (not the parameterization): canonical-form near-optimality and shared codes (embryonic; scan-cleared)

**Status:** EMBRYONIC (registered 2026-11-24; rule-16 scan LANDED —
verdict SCOPED-NOVEL, report:
audits/scan-h045-mdl-floors-2026-11-24/report.md; the two
load-bearing NEW characterizations re-verified FIRST-HAND by the
orchestrator at the abstracts: Zhang–Bölcskei 2602.00266 = a
complete functional-equivalence characterization + unique
compositional normal form with ZERO coding-theoretic content;
Shaw et al. 2509.22445 = Kolmogorov-grounded description-length
objectives, parameter/prior-side, with the function-side
complexity explicitly the open gap). Family: INFORMATION THEORY /
MDL — outside the exact-representation family (§28 rule 14
mandate; F-G).

## Plain-language question (§30 rule 22)

**"What is the shortest exact description of the FUNCTION a small
network computes (its affine pieces and their cells) — how close
is the programme's canonical region form to that floor, how do
parameter-vector codelengths compare to it, and do independently
trained nets computing the same function necessarily share the
optimal code?"** Goal property: STORAGE (the function-side
description floor + the codelength comparisons) +
INTERPRETABILITY (a principled per-function complexity measure —
the exact object Shaw et al. name as the open gap). Scale: toy
(frozen corpora, rational weights); the universal-machine
constant is controlled by fixing the description machinery.

## Central insight

MDL for neural networks is parameter-side; the function-side
complexity is "less clear how to quantify" (Shaw et al.,
abstract first-hand). For exact rational piecewise-affine
functions on a box, the function-side two-part code is
COMPUTABLE: code the cell decomposition + the affine terms
exactly (rational-coefficient bit costs under a declared
convention) — giving a per-function FLOOR against which (i) the
programme's canonical region form, (ii) ANY parameter vector
computing the function, and (iii) alternative canonical forms
(the Łukasiewicz normal form) can be compared in bits.

## Prior work and the exact novelty gap (scan 2026-11-24; two
## orchestrator-verified at the abstracts)

1. **Zhang & Bölcskei, "Complete Identification of Deep ReLU
   Networks through Łukasiewicz Logic" (arXiv 2602.00266 —
   orchestrator-verified first-hand).** Complete
   functional-equivalence characterization via MV logic + a
   unique compositional normal form (substitution graph),
   integer/rational/real weight regimes. DELTA: zero
   coding-theoretic content — no floor, no codelength
   comparisons. BINDING: novelty cannot reside in "a canonical
   per-function form exists."
2. **Koutschan, Ponomarchuk & Schicho, "Representing
   Piecewise-Linear Functions by Functions with Minimal Arity"
   (arXiv 2406.02421, IEEE-TIT).** Computable minimal-arity CPWL
   representation with a minimality theorem. DELTA: minimality in
   ARITY, not bits; no two-part code, no floor.
3. **Koike-Akino, "Neural Compression over Equivalence Classes:
   Exact Gauges and Functional Rate–Distortion" (arXiv
   2611.07233, 2026).** Compression over function-preserving
   equivalence classes (the quotient view). DELTA: the measured
   code target is still serialized PARAMETER bytes; no
   function-side floor.
4. **Shaw, Cohan, Eisenstein & Toutanova, "Bridging Kolmogorov
   Complexity and Deep Learning…" (ICLR 2026, arXiv 2509.22445 —
   orchestrator-verified first-hand).** Asymptotically optimal
   description-length objectives grounded in Kolmogorov
   complexity, for Transformers. DELTA: parameter/prior-side
   objectives; the function-side complexity is the explicitly
   named open gap.
5. **Chen, Garudadri & Rao, "Improved Bounds on Neural Complexity
   for Representing Piecewise Linear Functions" (NeurIPS 2022,
   DOI 10.52202/068431-0520).** Function-side complexity measures
   (pieces q, components k) as inputs to network-size UPPER
   bounds. DELTA: no codes, no floors.
   Traps recorded (scan): lossy pruning rate-distortion (Isik et
   al.); weight-information bounds (Achille/Soatto — capacity,
   not per-function); proxy-complexity works (grokking, Neural
   Redshift, N2N); exact-but-parameter-side compression (Serra et
   al. NeurIPS 2021; Farrugia-Roberts 2306.02834); MDL
   change-point/segmentation (noisy data, not the exact
   function); VC/metric-entropy (class-level, not per-function).

**Verdict: SCOPED-NOVEL.** The floor/comparison/shared-optimal-
code program is unoccupied. The scan's falsity condition: any
existing work computing a shortest-exact two-part code over
piecewise descriptions AND proving canonical forms near-optimal —
the most dangerous near-miss being a fusion of Zhang–Bölcskei's
normal form with Shaw et al.'s description-length objectives
(none exists per the scan).

## Cheapest informative test (probe design)

On frozen corpora (the 45-net exp-024 cohort + ν-family samples
+ the λ78 certified f-equal witnesses), under ONE declared
bit-cost convention (declared description machinery for the
two-part code — cells + terms, exact rational bit costs):
compute (a) the two-part function-side code per net, (b) the
programme's canonical region form's codelength, (c) each net's
parameter-vector codelength. Outputs: the near-optimality gap
table (floor vs canonical form vs parameters), and the
shared-code question on the certified f-equal witnesses (do
twins always tie at the floor-code?). Hours-class, pure exact
computation on frozen artifacts; the λ78 witnesses give the
shared-code question a certified answer set for free.

## Support / weaken / refute

Support = measured gaps with a controlled constant (canonical
form within c bits of the floor corpus-wide — a near-optimality
theorem candidate; or systematically far from it — the
redundancy itself is the finding). Weaken = the
universal-machine constant dominates at toy scale (the probe
parks at toy scale; any scaling leg is user-gated per §27/§28).
Refute = the floor program proves ill-defined for the class
(found at design time — then the honest negative is registered)
or prior work found at prereg that already computes it.

## Broader consequences

A function-side floor turns "storage efficiency" from
parameter-counting into function-description theory (the honest
successor to exp-024's storage-axis falsification); the
shared-optimal-code question links directly to F-A canonicity
(if f-equal nets always share the floor-code, the canonical form
IS the optimal code up to the controlled constant — a
storage-side canonicity theorem candidate); and the per-function
complexity measure is the exact object the Kolmogorov-complexity
line names as its open gap.

## Binding riders (from the scan; a prereg must carry all)

1. Position against Zhang–Bölcskei and minimal-arity (cite
   2602.00266, 2406.02421); NEVER claim canonical forms as new.
2. Every comparison reports the triple (function-side floor,
   canonical-form codelength, minimal parameter codelength),
   with each prior exact-compression result (Serra et al.;
   Koike-Akino; Farrugia-Roberts) explicitly sided as
   parameter-side.
3. The shared-optimal-code sub-question engages identifiability
   (Grillo–Montúfar; Grigsby et al.) and QUANTIFIES the
   universal-machine constant (the floor is O(1)-ambiguous; an
   uncontrolled constant would swallow the comparison).
