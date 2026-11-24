# VERIFY-004 — Firsthand verification: Russell et al., ICLR 2025
# (lossless functional-equivalence-preserving compression)

Date: 2026-11-16. Method: the paper has no arXiv version; the ICLR
proceedings PDF is content-type-blocked from this environment and
OpenReview is bot-gated. The abstract was therefore verified from TWO
independent reproductions (mlanthology.org and
connectedresearchers.top), cross-checked against the
proceedings.iclr.cc abstract-page fragments returned by search — all
three agree word-for-word. The claims below are ABSTRACT-level
verbatim; body-level status (citations, proofs, experimental details)
is explicitly marked unverified. This limitation is recorded rather
than papered over.

## Paper

Joshua Russell, Ignacio Gavier, Devdhar Patel, Edward Rietman, Hava T.
Siegelmann, "Optimizing Neural Network Representations of Boolean
Networks", ICLR 2025 (poster; proceedings hash
f67852b3910e3aba21c951849b4531a6; OpenReview forum 1H90Gb9rJ9).

## Verified verbatim (abstract)

- Objects: neural representations OF BOOLEAN NETWORKS — "functions
  defined by complex Boolean networks are increasingly viable
  candidates for simulation through their neural network
  representation"; applications named: "high-throughput circuit
  simulation and placing neurosymbolic systems on the same hardware
  architecture". NOT general trained-ReLU-network compression.
- Premise (asserted, uncited in the abstract): "Optimizing them while
  preserving functional equivalence --lossless optimization-- is an
  NP-hard problem, and current methods only provide lossy solutions."
  "them" = the neural representations derived by the prior general
  translation method.
- Contribution: "a deterministic algorithm to optimize such neural
  networks in terms of neurons and connections while preserving
  functional equivalence", plus "an objective-aware algorithm that
  exploits representations that are shared among subproblems".
- Numbers: "reduce connections and neurons by up to 70% and 60%,
  respectively, in comparison to state-of-the-art" — UP TO (best
  case), against an unnamed-in-abstract "state-of-the-art" baseline;
  "up to 34.3x and 5.9x speedup" in OPTIMIZATION time "relative to
  naive and caching solutions" (not simulation-time speedups).

## Not verifiable from this environment (recorded honestly)

- Whether the body cites a proof/source for the NP-hardness premise.
- The identity of the "state-of-the-art" baseline and the benchmark
  suite; whether the 70%/60% are per-instance maxima or tail stats.
- The exact equivalence certification mechanism (per-edit local
  invariants? exhaustive finite-domain check? both?) and the input
  convention ({0,1}^n only vs a piecewise extension).
- Reviewer discussion (OpenReview bot-gated).

## Consequences for our programme (inferences, labelled as such)

1. The B-21 inference STANDS with sharpened premises: lossless
   (functional-equivalence-preserving) optimization is asserted
   NP-hard as a PREMISE in the Boolean-representation setting, and
   the practical response is deterministic, exactness-preserving
   heuristic compression — i.e., certified exactness via structural
   edits with local guarantees, not global size optimization. This
   matches our programme's shape (local move lemmas + canonical
   invariants), in a different (discrete) setting.
2. Positioning (Front B "nearest neighbor" sharpened): shared axis =
   exactness/losslessness; DIFFERENT object class (circuit-derived
   neural nets, Boolean-function equivalence over a finite domain)
   and DIFFERENT goal (size reduction toward a minimum vs our
   canonical uniqueness for comparison/interpretability). Their
   result neither supports nor undermines anything about
   continuous-domain trained-ReLU compression; our in-house evidence
   there remains exp-002b (merging is dead-branch-capped at toy
   scale).
3. No correction to any existing claim required: map.md's
   "−70%/−60%" now carries its verified qualifiers ("up to", vs
   "state-of-the-art", Boolean-representation setting, optimization-
   time speedups).
4. The "compress ⇒ collapse" folklore gap (B note 2) is unchanged:
   Russell's premise is about a specific optimization problem's
   NP-hardness — strictly weaker than any complexity-collapse claim.
