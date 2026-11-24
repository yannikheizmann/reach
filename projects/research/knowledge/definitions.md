# Definitions and Notation

Working definitions used by our own artifacts. Statuses: definition (fixed),
with notes where a definition is ours vs standard (verify against sources).

## D1 ReLU network (definition)
`N = ((W_1,b_1),...,(W_L,b_L))`, `W_l` real matrices, defines
`f(x) = z_L` with `z_0 = x`, `a_l = W_l z_{l-1} + b_l`,
`z_l = relu(a_l)` for `l < L`, `z_L = a_L` (linear output). Hidden units:
pairs `(l, j)`, `l < L`, `j` in width of layer `l`. `m` = number of hidden
units. Weights/biases are finite reals (in code: exact rationals).

## D2 Activation pattern (definition; standard in spirit, ours in form)
`s : hidden units -> {0,1}` (1 = active, i.e. pre-activation ≥ 0).

## D3 Masked affine form (definition)
Under pattern `s`, define affine forms `g_{l,j}(x) = w·x + c` for hidden
units by induction: `g_{1,j}` = row `j` of `W_1 x + b_1`; for `l > 1`,
`g_{l,j} = W_l (s-masked vector of previous forms) + b_l` where the masked
form of unit `(l-1,i)` is `s(l-1,i) · g_{l-1,i}`. Note `g_{l,j}` depends only
on `s` restricted to layers `< l`.

## D4 Pattern region (definition)
`P_s = { x in R^d : for every hidden unit (l,j): s(l,j)=1 => g_{l,j}(x) >= 0,
and s(l,j)=0 => g_{l,j}(x) <= 0 }`. `P_s` is a (possibly empty) polyhedron.
On a bounded box `B` we use `P_s ∩ B`.

## D5 Pattern affine map (definition)
`(A_s, c_s)`: composition of the masked forms through the output layer;
`f(x) = A_s x + c_s` for all `x in P_s` (proved in math/notes/M001).

## D6 Linear region (standard; verify against source)
Full-dimensional connected cell of the complement of the union of activation
boundaries. Distinct linear regions have distinct active sets on their
interiors; a pattern region is a union of closures of linear regions (may be
disconnected? — check: P_s is convex, hence connected; note this difference:
each P_s is ONE convex piece, possibly equal to the closure of one cell
plus lower-dimensional boundary pieces).

## D7 Representation of a network (working definition for this programme)
A data structure D plus an evaluation procedure such that D represents N on a
domain Ω iff eval(D, ·) agrees with f_N(·) on Ω. Properties to state per
representation: exact vs approximate; construction cost; evaluation cost;
storage; access model (e.g., point queries, region queries, symbolic queries
such as "is f_N(x) > t for all x in Q?" — interpretability-relevant).
