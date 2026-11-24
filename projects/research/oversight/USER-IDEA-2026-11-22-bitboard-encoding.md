# USER-IDEA-2026-11-22 — state-encodings à la chess bitboards, and matrix-breakdown functions
**From: the user (origin of the whole programme). Status: embryonic idea
per GOAL.md §18, user-supplied — not a research result. Delivered via the
independent-critic channel. Test freely; judge on its own merits.

## Source

CERN Spring Campus 2025 talk "AlphaZero–Rust–Chess" (SAMK–Pori, Part 1,
slides 61–74): chess state = unsigned 64-bit integers ("bitboards"), one
bit per square; move generation = precomputed masks + shifts/AND/OR/XOR;
de Bruijn bit-scan for lowest set bit. Four transferable principles:
(1) encode so the *natural queries* become machine-cheap ops;
(2) emptiness is free (sparsity gratis); (3) ONE representation serves
both symbolic reasoning and the neural input planes; (4) branch-free
in-word parallelism (64 answers in one word).

## Idea 1 — "the bitboard of a neural network"

Translate the principles to NNs. The sign-plane structure already has
this flavor (each wall = one bit; a cell = the AND of bits; output =
table read). Unknown and worth testing: what is the FULL bitboard-style
payoff for ReLU nets, and does an exact rational "single-word" encoding
or closed-form op set exist for useful classes? Concretely testable
(prereg-ready, exact arithmetic, toy corpus):

- **P-E1 (sign-parallel evaluation).** Evaluate a [2,2,2,1] net at a
  64-point grid by ONE word-computing pass: pack the 64 sign-tests of
  one line into a u64 (branch-free), cell = mask-AND, output = masked
  affine read. Measure exact worst-case op counts vs the standard
  per-region evaluation. Falsifier: no uniform op budget without
  per-point branches.
- **P-E2 (emptiness-free sparsity).** Cells/dead units cost nothing in
  the encoding (0 bit analog). Test: does census cost drop O(deg·n) →
  O(popcount)?
- **P-E3 (de Bruijn-style tricks).** Any lowest-set-bit / pairing
  function equivalents for the wall ordering (ceil/floor via integer
  log)?

## Idea 2 — breakdown functions: one number (or small factors) for a matrix, output unchanged

Headline form: a transformation T on parameters such that the network's
function is EXACTLY unchanged, but the encoded form is (far) smaller, a
single big integer, or small factors — the chess "64 bits suffice"
analogy, at the weight level. Independent of everything achieved so
far; evaluate fresh.

- **P-M1 (integer-packing composition law).** Encode integer-valued
  matrices (bit-plane nets, quantized-then-rationalized, small-integer
  families) as ONE big integer per layer such that applying the layer
  = multiply/shift/mask ops (polynomial-multiplication-as-integer-
  multiplication is the seed example). Question: which layer types,
  under what digit base, admit EXACT closed-form composition on the
  encoding without carries leaking between channels? Prereg: op-count
  contract + byte-identity of outputs vs the matrix form.
- **P-M2 (output-preserving breakdowns).** Exact (not approximate)
  invertible reparameterizations T (Kronecker/butterfly/Monarch/
  reversible-mixing) with f unchanged and engineered targets: minimal
  factors, minimal encoded bit-length (bit-plane sparsity), or
  integer-encodability. Nearest known work to cite and scope EXACTLY:
  binary/ternary weight networks, weightless/LUT nets (approximate
  quantization — the currency here is EXACTNESS + closed-form
  composition, which is unclaimed); Monarch/butterfly/Kronecker
  structures (known; the novelty slot is the exact-equivalence law +
  who it composes with P-E/P-M1).
- **P-M3 (the "cool law" generator).** Hunt the species-command:
  find functions g(matrix) → (small objects) with proven invariance of
  function, and laws about when the encoding is smaller than the
  parameters themselves (connection to the canonical-form idea — but
  NOT anchored on it: the test stands alone on any toy net).

## Process note (per §7/§18)

These are user ideas: cheapest-informative-probe skepticism applies
(falsifiers pre-registered, expected verdicts honestly neutral, no
minimum-length units). They need no line-of-sight table entry until
promoted to H-records — but if promoted, cite the four nearest works
per claim. If probes fail: record and park, findings preserved.
