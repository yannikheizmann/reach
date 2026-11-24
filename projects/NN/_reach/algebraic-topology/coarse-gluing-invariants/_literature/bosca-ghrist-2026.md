# Neural Networks as Local-to-Global Computations

Builds a cellular sheaf from a feedforward ReLU network — one
vertex per intermediate quantity of the forward pass, restriction
maps encoding each computational step. The relevant cohomology
vanishes (unitriangular coboundary ⇒ relative cohomology = 0); the
forward pass is the unique harmonic extension.

Exact delta: the sheaf lives on the COMPUTATION GRAPH, not on the
input-space polyhedral decomposition of the function; the
cohomology is trivial by construction, so it is explicitly NOT a
distinguishing invariant. Closest terminological collision
("local-to-global", ReLU, sheaf) — completely different object.
