# WP-T description-length lane — preregistration skeleton

- Lane: `audits/wp-theory-desclen/` (WP-T THEORY lane of the 2026-11-22 broad-pivot
  wave; directive `oversight/USER-DIRECTIVE-2026-11-22-broad-pivot.md` §2: "even one
  provable statement would be a headline result").
- Question (plain language, rule 22): **when does PREDICT + EXACT-RESIDUAL beat
  ENTROPY CODING of raw quantized weights?** If a quantized weight vector lies within
  a known radius of something a decoder can be told cheaply, how many bits does the
  exact description really cost — counted honestly, every side field priced — and
  when is that number strictly better than the entropy-coded baseline? Both ways.
- Status: PROVISIONAL §18/§28. The orchestrator proof-audits from scratch; every
  lemma below is proved from first principles, cite-free, with explicit
  side-information accounting (the H031 lesson: state every byte the decoder must
  know; never shop accountings).
- Adjudication: the orchestrator adjudicates; this file freezes the statement, the
  proof, the example numbers, and the machine-corroboration bars before any run.
- The PROOF is the deliverable; the machine part (§11) is optional corroboration.

## 0. The headline, stated up front (proved as Corollary 2)

**If a corpus of K weight vectors (each n quantized coordinates on a grid of N = 2W̄+1
values) lies within a certified grid radius ρ of a predictor whose one-time
description costs C(G) bits, then PREDICT+EXACT-RESIDUAL describes every net exactly
in at most C(G)/K + ⌈log₂N⌉ + ⌈n·log₂(2ρ+1)⌉ bits per net (Mode 1: per-net radius
field; the corpus-radius Mode 2 amortizes the ⌈log₂N⌉ too) — and this
beats EVERY possible prefix code of the raw weights (the optimal entropy coder
included) in expectation by at least**

  **Δ = H(W) − C(G)/K − ⌈log₂N⌉ − ⌈n·log₂(2ρ+1)⌉ bits per net (when Δ > 0),**

**where H(W) is the true joint entropy of one net's weights. The win needs BOTH:
(1) a radius condition — the residual box must be information-theoretically smaller
than the weights (log₂(2ρ+1) < H(W)/n net of slacks; at ρ = W̄ the predict route is
structurally worse than even raw fixed-length storage), and (2) a model-cost
condition — the predictor's description amortized per net must be smaller than the
radius gain (C(G)/K + side fields < n·[per-coordinate gain]); at small n or small
corpus K the model cost eats the gain and the route LOSES.** All quantities exact,
all side fields priced, all ceilings explicit. Full statement and proof in §3–§5;
honest lose clauses L1–L3 in §6; hand numbers in §7.

## 1. Setting, conventions, and the side-information ledger

### 1.1 The grid

Weights are quantized on a grid of resolution ε within a known range [−R, R], with
R/ε =: W̄ a positive integer. A weight vector is then an integer vector
w ∈ ℤ^n with |w_i| ≤ W̄; the real weight is w_i·ε. Every count below is in integer
grid units; the translation between real radius r and integer radius is Lemma C1
(§2.8). N := 2W̄+1 = the number of grid values per coordinate = range/ε rounded up
in the symmetric convention.

### 1.2 What "describes exactly" means

A **description scheme** is a pair (E, D): encoder E maps an object to a binary
string; decoder D maps strings back to objects. The scheme is **exact** on an
object o if D(E(o)) = o. The **length** of the description is |E(o)|. Two scheme
families are used:

- **Fixed-length fields**: E(o) has a length that is a fixed function of format
  constants (n, W̄, ρ, …) known from the corpus format. Concatenation of fixed-length
  fields is trivially parseable (the decoder computes each boundary from the
  constants). Exactness of such a scheme reduces to injectivity of the field maps.
- **Prefix-free codes**: no codeword is a prefix of another; concatenated
  codewords parse uniquely (Lemma T4a below). Used for the entropy baseline.

### 1.3 The two routes compared

- **PRED (predict + exact residual)**: tell the decoder the predictor (G-field, cost
  C(G) bits), tell it the certified residual radius ρ (ρ-field), tell it the exact
  residual (residual field). Decoder reconstructs w = ĝ + residual exactly.
- **BASE (entropy coding of raw weights)**: no predictor; describe w directly, using
  the best of the two proved baseline schemes (raw enumerative, or per-coordinate
  Shannon under the shared corpus marginal p). The bake-off's mandatory row zero.

### 1.4 Side-information ledger (FROZEN — the H031 lesson; every field priced)

| What the decoder must know | Cost | Charged to |
|---|---|---|
| n, W̄ (grid/format constants) | T_grid := ⌈log₂n⌉ + ⌈log₂(W̄+1)⌉ bits, once per corpus | BOTH routes (cancels; stated, never hidden) |
| The corpus marginal p (if the BASE route entropy-codes under p) | 0 if p is a fixed shared prior; C(p) amortized if corpus-estimated | BASE only — and the theorem charges it 0 (the STRONGEST baseline; charging it only helps PRED) |
| G-field width C(G) and the predictor-family map ("how to compute ĝ from the field") | format constant; map description C_map amortized over the corpus (0 if the family is a shared prior, e.g. the bake-off fixes "linear map" corpus-wide) | PRED only |
| G-field content (the predictor's parameters / template) | C(G) bits: once per corpus (shared template) or once per net (per-net parameters) | PRED only |
| ρ-field: the certified radius | ⌈log₂N⌉ bits (carries any ρ ∈ {0,…,2W̄}), per net in Mode 1; or a corpus constant ρ₀ in Mode 2 (amortized) | PRED only |
| Residual field | n·⌈log₂(2ρ+1)⌉ (per-coordinate form) or ⌈n·log₂(2ρ+1)⌉ (enumerative form), per net | PRED only |

**Never shopped**: both ρ-charging modes (per-net = conservative; corpus-constant =
cheaper) are stated with exact costs; the registered example numbers use the
conservative Mode 1 unless labeled. No field is ever free by silence.

### 1.5 The predict route's two modes

- **Mode 1 (per-net radius)**: ρ conveyed per net; per-net cost
  C(G) + ⌈log₂N⌉ + n·⌈log₂(2ρ_k+1)⌉ (per-coordinate) or
  C(G) + ⌈log₂N⌉ + ⌈n·log₂(2ρ_k+1)⌉ (enumerative), ρ_k the net's own certified radius.
- **Mode 2 (corpus radius ρ₀)**: radius is a corpus-format constant; per-net cost
  n·⌈log₂(2ρ₀+1)⌉ (per-coordinate) or ⌈n·log₂(2ρ₀+1)⌉ (enumerative); one-time costs
  C(G) + ⌈log₂N⌉ amortize over the K nets.

## 2. Toolkit — proved from first principles

Everything below is self-contained; the only external facts are integer arithmetic
and the definition log₂ = ln/ln 2.

### 2.1 T1 (log facts)

For x > 0: **ln x ≤ x − 1**, equality iff x = 1. Hence for x > 0:
**−log₂ x ≥ (1 − x)/ln 2**, equality iff x = 1.
*Proof.* f(x) := ln x − x + 1 has f′(x) = 1/x − 1, which is > 0 on (0,1), = 0 at 1,
< 0 on (1,∞); so f has a unique maximum f(1) = 0, i.e. f(x) ≤ 0 with equality only at
x = 1. Multiplying ln x ≤ x − 1 by −1 gives −ln x ≥ 1 − x; divide by ln 2. ∎

> **Orchestrator correction 2026-11-22 (from-scratch proof audit, dated, not
> smoothed):** the original second sentence read "Substituting x → 1/x gives
> ln(1/x) ≤ 1/x − 1, i.e. −ln x ≥ 1 − x" — the substitution actually derives
> −ln x ≤ 1/x − 1, a DIFFERENT inequality, not the claimed −ln x ≥ 1 − x. The
> claim itself is true and follows directly from the first sentence (multiply
> ln x ≤ x − 1 by −1), which is how T6 uses it; the audit verified T1's claim,
> T6's use, and all downstream results. Prose fixed as above; no mathematical
> content changed.

### 2.2 T2 (pigeonhole, fixed-length)

If objects from a finite set S are described injectively by fixed-length binary
strings of length L, then |S| ≤ 2^L, so **L ≥ ⌈log₂|S|⌉**.
*Proof.* There are exactly 2^L binary strings of length L; injectivity needs at
least |S| of them. ∎

### 2.3 T3 (enumerative field coding)

Let A be a finite set with a decoder-computable bijection rank: A → {0,…,|A|−1}
(computable inverse unrank). Then any a ∈ A is describable by a fixed-length field of
exactly **⌈log₂|A|⌉ bits**: write rank(a) in binary, zero-padded to ⌈log₂|A|⌉ (valid
since |A|−1 < 2^{⌈log₂|A|⌉}); the decoder parses the field and outputs unrank. By T2
this field length is optimal among fixed-length exact fields for all of A. ∎

**Instantiation (residual digits).** For the box B∞(0, ρ) := {v ∈ ℤ^n :
‖v‖∞ ≤ ρ} (boxes around any center ĝ reduce to this by translating v ↦ v − ĝ,
a bijection the decoder applies for free): per coordinate, d_i := v_i + ρ ∈
{0,…,2ρ} is a bijection of the coordinate's residual range with {0,…,2ρ}, so each
coordinate is a field of
⌈log₂(2ρ+1)⌉ bits (**per-coordinate form**, total n·⌈log₂(2ρ+1)⌉).
**Enumerative form**: rank(v) := Σ_{i=0}^{n−1} d_i·(2ρ+1)^i is a bijection onto
{0,…,(2ρ+1)^n − 1}. *Injectivity proof:* if v ≠ v′ differ, let j be the largest index
with d_j ≠ d′_j; then |rank(v) − rank(v′)| ≥ |d_j − d′_j|(2ρ+1)^j −
Σ_{i<j}|d_i − d′_i|(2ρ+1)^i ≥ (2ρ+1)^j − 2ρ·Σ_{i<j}(2ρ+1)^i =
(2ρ+1)^j − ((2ρ+1)^j − 1) = 1 > 0. *Surjectivity/unrank:* given r, d_0 = r mod
(2ρ+1) (all other terms are multiples of 2ρ+1), then recurse on ⌊r/(2ρ+1)⌋ — an
explicit decoder-computable inverse. So the whole box is one field of
⌈log₂((2ρ+1)^n)⌉ = **⌈n·log₂(2ρ+1)⌉** bits. The enumerative form is never longer
than the per-coordinate form (⌈n·x⌉ ≤ n⌈x⌉ for x ≥ 0): the saving
n⌈x⌉ − ⌈nx⌉ is 0 when x is an integer and always < n bits; both are stated, the
sharper one registered.

### 2.4 T4 (Kraft inequality)

If C is a finite prefix-free set of binary strings, **Σ_{c∈C} 2^{−|c|} ≤ 1**.
*Proof.* For a string c = c₁…c_ℓ let z(c) := Σ_{k=1}^ℓ c_k 2^{−k} ∈ [0,1) (the real
0.c₁…c_ℓ) and I(c) := [z(c), z(c) + 2^{−ℓ}) ⊆ [0,1), of length 2^{−ℓ}.
**Claim (nested ⟺ prefix):** for binary strings u, v: I(u) ∩ I(v) ≠ ∅ if and only if
one of u, v is a prefix of the other (and then the shorter's interval contains the
longer's).
*Direction 1 (prefix ⇒ nested).* If u is a prefix of v, write v = u·t (|t| = |v|−|u|).
Then z(v) = z(u) + z(t)·2^{−|u|} ∈ [z(u), z(u) + 2^{−|u|}), so I(v) = [z(v),
z(v)+2^{−|v|}) ⊆ [z(u), z(u) + 2^{−|u|}) = I(u) (using z(t) + 2^{−|t|} ≤ 1).
*Direction 2 (neither prefix ⇒ disjoint).* Then the first differing position k
exists with k ≤ min(|u|,|v|); wlog u_k = 0, v_k = 1. Write z₀ for the common prefix
value (bits 1..k−1). Then z(v) ≥ z₀ + 2^{−k}, while z(u) ≤ z₀ + Σ_{j=k+1}^{|u|}
u_j 2^{−j} ≤ z₀ + (2^{−k} − 2^{−|u|}), so z(u) + 2^{−|u|} ≤ z₀ + 2^{−k} ≤ z(v):
I(u) ends before I(v) begins (half-open intervals) — disjoint. ∎(claim)
By the claim, prefix-freeness makes all I(c) pairwise disjoint subsets of [0,1), so
Σ|I(c)| = Σ 2^{−|c|} ≤ 1. ∎

**T4a (unique parsing).** A concatenation of codewords from a prefix-free code
parses uniquely: at any stream position, two distinct codewords cannot both match
the stream ahead (one would be a prefix of the other). So a per-symbol prefix code
extends to an exact vector code by concatenation. ∎

### 2.5 T5 (Shannon's construction — Kraft converse, explicit)

Let lengths (ℓ_s)_{s∈S} over finite S satisfy Σ_s 2^{−ℓ_s} ≤ 1. Fix a decoder-known
total order on S; sort by INCREASING length (stable, ties by the given order —
decoder-computable). Let σ_k := Σ_{i<k} 2^{−ℓ_i} (partial sums in sorted order) and
let c_k be the ℓ_k-bit binary expansion of σ_k.
*(a) σ_k is an integer multiple of 2^{−ℓ_k}*: every i < k has ℓ_i ≤ ℓ_k, so each
2^{−ℓ_i} is a multiple of 2^{−ℓ_k}; hence the expansion exists with exactly ℓ_k
digits and z(c_k) = σ_k. *(b) The intervals I(c_k) = [σ_k, σ_k + 2^{−ℓ_k}) are
disjoint and inside [0,1)*: σ_k + 2^{−ℓ_k} = Σ_{i≤k} 2^{−ℓ_i} ≤ 1 by hypothesis; and
for k < j, σ_j ≥ σ_k + 2^{−ℓ_k}, so I(c_j) starts at or after I(c_k) ends. *(c)* By
the T4 claim, disjoint dyadic intervals imply no codeword is a prefix of another:
**the code is prefix-free with exactly the given lengths, constructively.** Decoding:
the decoder rebuilds the same codebook and parses by T4a. ∎

> **Correction 2026-11-22 (recorded, not smoothed):** the first draft of this
> section sorted by DECREASING length, with the divisibility inference backwards
> (2^{−ℓ_i} is a multiple of 2^{−ℓ_k} iff ℓ_i ≤ ℓ_k, not ≥). The machine run caught
> it (executor R3 hit the σ_k-multiple assertion on lengths [1,1,2]) before any
> registered artifact was produced; the math above is the corrected construction.
> The DECREASING-order σ_k is in general NOT a multiple of 2^{−ℓ_k} (witness:
> lengths [2,1] in that order: σ_2 = 1/4, not a multiple of 1/2), so the original
> draft's codewords were ill-formed; the INCREASING order is Shannon's.

### 2.6 T6 (Shannon lower bound: no prefix code beats entropy in expectation)

Let W be a random object on finite S with distribution P (entropy
H(P) := Σ_s P(s) log₂(1/P(s)), P(s)=0 terms dropped), and let L(s) be the codeword
lengths of ANY prefix-free code. Then **E[L] ≥ H(P)**.
*Proof.* m_s := 2^{−L(s)}; T4 gives Σ m_s ≤ 1. Now
E[L] − H = Σ_s P(s)(L(s) + log₂ P(s)) = Σ_s P(s) log₂(P(s)/m_s)
[since log₂ m_s = −L(s)]. By T1 (with x = m_s/P(s), noting this needs P(s) > 0;
P(s) = 0 terms contribute 0 to both sides):
Σ_s P(s) log₂(P(s)/m_s) ≥ (1/ln 2)·Σ_s P(s)(1 − m_s/P(s)) =
(1/ln 2)(1 − Σ_s m_s) ≥ 0. ∎ Equality iff P(s) = m_s ∀s and Σm = 1
(i.e. lengths are exactly the "ideal" −log₂ P(s) — in general unattainable for
non-dyadic P, so the bound has a real gap ≥ 0 that only enumerative/arithmetic
schemes narrow; noted for honesty).

### 2.7 T7 (chain rule and subadditivity)

For jointly distributed discrete (X, Y): H(X,Y) = H(X) + H(Y|X) with
H(Y|X) := Σ_{x,y} P(x,y) log₂(1/P(y|x)); and **H(X,Y) ≤ H(X) + H(Y)**.
*Proof.* Chain rule: expand log₂(1/(P(x)P(y|x))) and split the sum. Concavity of
h(u) := u log₂(1/u) on [0,1] (h″(u) = −1/(u ln 2) < 0; h(0) := 0) gives, by Jensen
with weights P(x): H(Y|X) = Σ_x P(x)·Σ_y h(P(y|x)) ≤ Σ_y h(Σ_x P(x)P(y|x)) =
Σ_y h(P(y)) = H(Y). Induction: for a random vector W = (W_1,…,W_n),
**H(W) ≤ Σ_i H(W_i) ≤ n·H(marginal)**. ∎

### 2.8 C1 (rounding to the grid) and C2 (clipping)

**C1.** If the real predictor ḡ ∈ ℝ^n satisfies ‖w·ε − ḡ‖∞ ≤ r (real weight units),
and ĝ_i := the nearest grid point to ḡ_i/ε (any fixed tie rule), then
‖w − ĝ‖∞ ≤ ⌊r/ε + 1/2⌋. *Proof.* |w_i − ĝ_i| ≤ |w_i − ḡ_i/ε| + |ḡ_i/ε − ĝ_i| ≤
r/ε + 1/2; the left side is an integer, so it is ≤ the floor. In particular, if r is
a multiple of ε (r = με), the integer radius is ≤ μ = r/ε exactly. ∎
**C2 (clip is safe).** For any real a: |w_i − clip(a, −W̄, W̄)| ≤ |w_i − a| whenever
|w_i| ≤ W̄. *Proof.* If |a| ≤ W̄ both sides are |w_i − a|. If a > W̄:
|w_i − W̄| = W̄ − w_i ≤ a − w_i = |w_i − a| since a > W̄ ≥ w_i; symmetric for
a < −W̄. ∎ So WLOG the certified predictor is on-grid (|ĝ_i| ≤ W̄), which keeps the
conveyable radius in {0,…,2W̄} (both w and ĝ in-grid ⇒ |w_i − ĝ_i| ≤ 2W̄) and is
never worse than the raw predictor.

## 3. Theorem A (PREDICT + EXACT-RESIDUAL — exact cost, assumption-free)

**Claim.** Fix the corpus format of §1.4 (n, W̄, field widths, predictor family;
T_grid charged to both routes). Suppose the decoder, from the G-field (a fixed
C(G)-bit string), deterministically computes ĝ ∈ ℤ^n with |ĝ_i| ≤ W̄ (C2 makes this
WLOG), and suppose the conveyed radius ρ ∈ {0,…,2W̄} satisfies ‖w − ĝ‖∞ ≤ ρ. Then w
has an exact description of length

  **L_pred(w) = C(G) + ⌈log₂N⌉ + n·⌈log₂(2ρ+1)⌉ bits (per-coordinate form)**

or **C(G) + ⌈log₂N⌉ + ⌈n·log₂(2ρ+1)⌉ bits (enumerative form)**, N := 2W̄+1 — and
each field length is optimal for its task among fixed-length fields (T2/T3).

*Proof (the scheme, field by field; parse boundaries come from fixed widths).*
1. **G-field** (C(G) bits, fixed width, content σ_G): by the format's convention the
   decoder computes ĝ = family_map(σ_G) ∈ ℤ^n, |ĝ_i| ≤ W̄. Nothing about w is
   assumed here; ANY deterministic map is allowed — including "look up a table": the
   table's content is inside σ_G and is priced at C(G). This is the anti-smuggling
   clause: information hidden in the predictor is paid for at full description
   price (H031 lesson applied).
2. **ρ-field** (⌈log₂N⌉ bits, fixed width): carries any ρ ∈ {0,…,2W̄} (N values fit
   in ⌈log₂N⌉ bits by definition of ceiling). The encoder writes a valid certified
   bound (e.g. the true ‖w − ĝ‖∞, or a corpus constant in Mode 2).
3. **Residual field**: the vector v := w − ĝ lies in the box B∞(0, ρ); by T3 the
   per-coordinate form uses n fields of ⌈log₂(2ρ+1)⌉ bits (digit d_i = v_i + ρ ∈
   {0,…,2ρ}), the enumerative form uses one field of ⌈n·log₂(2ρ+1)⌉ bits
   (rank Σ d_i(2ρ+1)^i). Decoder computes v, then w = ĝ + v. Exactness: T3's maps
   are bijections, so D(E(w)) = w with certainty — no probabilistic assumption, no
   distribution, per-instance. ∎

**Mode restatements.** Mode 1 (per-net ρ): per-net cost C(G) + ⌈log₂N⌉ +
residual(ρ_k). Mode 2 (corpus ρ₀): per-net cost residual(ρ₀) with one-time
C(G) + ⌈log₂N⌉ amortized over K nets.

**Sanity (the theorem contains the raw baseline).** Trivial predictor: family_map ≡
0 is a format constant (C(G) = 0), ρ = W̄ (valid for every in-grid w, by definition
of the grid): L = 0 + ⌈log₂N⌉ + ⌈n·log₂N⌉ — i.e. the raw enumerative description plus
one small ρ-field. The theorem degenerates correctly.

**Sharpness.** Given (ĝ, ρ) already known to the decoder, the residual field length
is exactly optimal as a fixed-length exact field for the whole box (T2: the box has
(2ρ+1)^n elements). The bound is per-instance (an easy w, e.g. w = ĝ, costs only
C(G) + ⌈log₂N⌉), and it is tight as a uniform guarantee. A variable-length residual
code can beat it on non-uniform residuals — that is the hybrid route A″ (§5.4), also
proved; the fixed-length field is the P-M1-spirit exact packing.

## 4. Theorem B (the baselines, exact)

**B1 (raw enumerative — "log₂(range/ε) per coordinate").** With no predictor and the
radius a format constant (ρ = W̄, no per-instance ρ-field), every in-grid w is
described exactly by ⌈n·log₂N⌉ bits (T3 enumerative on the full grid box), and this
is optimal among fixed-length schemes (T2). Note ⌈n·log₂N⌉ ≤ n⌈log₂N⌉.

**B2 (per-coordinate Shannon under the shared marginal p — the mandated row zero).**
Let p = (p_j)_{j=−W̄}^{W̄}, all p_j > 0, be decoder-known (ledger §1.4). Define
ℓ(j) := ⌈−log₂ p_j⌉. Then Σ_j 2^{−ℓ(j)} ≤ Σ_j 2^{log₂ p_j} = Σ_j p_j = 1, so by T5 a
decoder-computable prefix-free code with lengths ℓ(j) exists; by T4a the
concatenation c(w) := c(w_1)…c(w_n) is an exact description of w with length

  **L_shannon(w) = Σ_{i=1}^n ⌈−log₂ p(w_i)⌉ bits.**

Properties (all from the definitions): −log₂ p_j ≤ ℓ(j) < −log₂ p_j + 1, so
−log₂ Π_i p(w_i) ≤ L_shannon(w) < −log₂ Π_i p(w_i) + n; if all p_j are powers of 2
(dyadic), L_shannon(w) = −log₂ Π_i p(w_i) exactly. Under i.i.d. coordinates with
marginal p, n·H(p) ≤ E[L_shannon] < n·H(p) + n (the lower side because ℓ ≥ −log₂ p
pointwise, so E[L] ≥ Σ E[−log₂ p(w_i)] = n·H(p)); so B2 lands within n bits above
the entropy.

**B3 (the mandated baseline, made strongest).** Define
**L_base(w) := min(⌈n·log₂N⌉, L_shannon(w))** — the better of raw-enumerative and
Shannon per instance (both schemes are decoder-computable from the ledger; a real
harness reports both; taking the min is the honest strongest baseline). The
predict route must beat THIS.

**B4 (information-theoretic floor).** For ANY prefix-free scheme describing whole
nets (with any side information already in its own ledger), if nets are drawn i.i.d.
from μ on the grid with joint per-net entropy H(W):
**E[total length per net] ≥ H(W)** (T6 applied to the whole-vector code), and
**H(W) ≤ n·H(marginal)** (T7). If coordinates are independent, H(W) = n·H(marginal).
This is what "beating entropy coding" ultimately means: going below the floor is
impossible for ANY code; the predict route wins exactly when its DETERMINISTIC upper
bound sits below the floor that every code pays. **Scope note (honest):** the floor
is proved for prefix-free codes; every fixed-length format is prefix-free (distinct
equal-length codewords are never prefixes of one another), so all concrete schemes
here are covered. The extension to all uniquely-decodable codes (McMillan) is NOT
needed and NOT claimed.

## 5. Corollaries — the win conditions, exactly

### 5.1 Corollary 1 (per-instance win vs the mandated baseline — no probability)

For every net w, **PRED beats the mandated baseline on this net iff**
  **C(G) + ⌈log₂N⌉ + res(ρ) < L_base(w)**,
where res(ρ) is the residual field (per-coordinate or enumerative, mode-dependent)
and L_base(w) = min(⌈n·log₂N⌉, Σ⌈−log₂p(w_i)⌉). Both sides are exact integers a
harness can compute per net; the bake-off's per-net comparison IS this inequality.
Proof: Theorem A gives "≤"; B3 gives the baseline's exact cost; subtract. ∎

### 5.2 Corollary 2 (the headline: beats EVERY prefix code, in expectation)

Let the corpus be K nets, i.i.d. ~ μ with per-net joint entropy H(W). Suppose a
predictor with one-time description C(G) (charged once, amortized) achieves
certified radius ρ_k ≤ ρ₀ for every net. **Mode 1 (per-net radius field)**: PRED's
per-net cost is ≤ C(G)/K + ⌈log₂N⌉ + ⌈n·log₂(2ρ_k+1)⌉ ≤ C(G)/K + ⌈log₂N⌉ +
⌈n·log₂(2ρ₀+1)⌉ =: U (enumerative residual; the per-coordinate residual form raises
the last term to n·⌈log₂(2ρ₀+1)⌉). **Mode 2 (corpus-radius format constant)** shaves
the ρ-field to ⌈log₂N⌉/K. In both modes **PRED strictly beats every prefix-free code
of the raw nets — the optimal entropy coder included — whenever U < H(W), with
expected margin per net ≥ Δ := H(W) − U > 0 bits.**
*Proof.* PRED is a fixed-length exact scheme, so its per-net expected cost is exactly
its deterministic bound ≤ U (Theorem A; worst-case radius ρ₀ bounds each instance's
field). Every prefix-free code has expected per-net cost ≥ H(W) (B4/T6). Subtract. ∎
If additionally the coordinates are independent (stated assumption),
H(W) = n·H_marg and the condition reads
  C(G)/K + ⌈log₂N⌉ + ⌈n·log₂(2ρ₀+1)⌉ < n·H_marg,
i.e. **the per-coordinate radius condition log₂(2ρ₀+1) < H_marg must hold NET of the
amortized model cost** — the directive's target form, now with every slack priced.

### 5.3 Corollary 3 (the d-condition: effective dimension and the break-even)

If the G-field carries d integer parameters, each in a decoder-known range of at
most M values (e.g. b-bit parameters, M = 2^b), then by T3 the G-field costs
C(G) = d·⌈log₂M⌉ per net (per-net parameters — the hardest case for PRED, no
amortization), plus C_map := the parameterization's AMORTIZED per-net share (0 if
the family is a shared prior; its one-time cost divided by K otherwise). Substituting
into Corollary 2's condition (independent-coordinate form, Mode 1):
  **d·⌈log₂M⌉ + C_map + ⌈log₂N⌉ + ⌈n·log₂(2ρ₀+1)⌉ < n·H_marg**,
solved for d:
  **d < d_be := (n·H_marg − ⌈n·log₂(2ρ₀+1)⌉ − ⌈log₂N⌉ − C_map) / ⌈log₂M⌉.**
The **effective dimension of the predictor family must be below the break-even
d_be** — this is the exact, fully-priced form of the intrinsic-dimension anchor:
prediction pays iff the weights' effective dimension d fits inside the information
the radius buys. d ≥ d_be ⇒ LOSES even at infinite corpus (L2 below).

### 5.4 Corollary A″ (the hybrid row: predict + entropy-coded residuals)

The residual field may itself be Shannon-coded under a shared residual marginal q on
{−ρ,…,ρ}: by B2 applied to the residual alphabet, per-net cost
C(G) + ⌈log₂N⌉ + Σ_i ⌈−log₂ q(w_i − ĝ_i)⌉. The floor comparison (Cor 2) then needs
H(residual) in place of log₂(2ρ+1): the hybrid wins iff the RESIDUAL entropy, not the
residual RANGE, beats the raw entropy net of model cost. Theorem A's fixed-length
field is the certified/worst-case coder (it needs no residual model and is exact for
any residual); A″ trades that robustness for a smaller typical field. Both rows
exist in the bake-off's residual-coder axis; this corollary prices the second.

## 6. The lose clauses (both-way honesty — the theorem says when PRED LOSES)

**L1 (radius-structural lose: "r comparable to range ⇒ no win").** If ρ₀ = W̄ the
residual box IS the full grid: ⌈n·log₂(2ρ₀+1)⌉ = ⌈n·log₂N⌉, so PRED's per-net cost ≥
raw enumerative + positive side terms (C(G)/K + ⌈log₂N⌉-share) for every corpus size
K — strictly worse than B1, hence worse than L_base ≤ B1. **No amount of
amortization or model cleverness rescues ρ₀ = W̄.** More generally (Cor 2): no win
unless log₂(2ρ₀+1) < H(W)/n net of slacks; the break-even radius is
ρ_be ≈ (2^{H_marg} − 1)/2 in the independent-coordinate form — the residual box must
be information-theoretically smaller than what it replaces.

**L2 (model-cost lose: "C(G) large at small n ⇒ no win").** Per-net parameterized
predictors never amortize: win iff d·⌈log₂M⌉ + C_map + side < n·[H_marg −
log₂(2ρ+1)]-ish (Cor 3). Small n shrinks the right side toward zero, so even d = 1
at coarse precision loses: the predictor's own description does not fit inside the
radius gain. The hand example E3 shows a 1-bit flip either side of the break-even.

**L3 (amortization lose).** One-time predictors (shared templates) win only above
the break-even corpus size: per-net PRED-excluding-G must beat the baseline
(⌈log₂N⌉ + res(ρ₀) < L_base, i.e. the radius gain must clear the per-net side
fields first), and then win overall iff K·[per-net gain − per-net side] > C(G),
i.e. **K > K* := C(G)/(per-net radius gain − per-net side fields)**. Small corpora
pay the whole model per net and lose. E1 shows K* = 32/15 ⇒ win iff K ≥ 3.

**Honesty clause (what a win does NOT mean).** A win is an accounting statement, not
a semantics claim: e.g. G may literally BE a transmitted copy of w (ρ = 0, C(G) =
⌈n·log₂N⌉) — then PRED's cost equals the raw cost and the theorem records NO win.
The accounting is cheat-proof because C(G) is always the full description price of
whatever the decoder must be told (§3, field 1). Conversely, the theorem does not
claim small (C(G), ρ) EXIST for trained weights — that is the bake-off's empirical
question, outside this statement (§9).

## 7. Hand-checkable example (all numbers exact, pencil-verifiable)

**Setup.** n = 8 coordinates, grid W̄ = 7 (N = 15 values −7…7; e.g. ε with R = 7ε).
Uniform marginal p_j = 1/15. Power table for checking:
3⁸ = 6,561; 5⁸ = 390,625; 7⁸ = 5,764,801; 9⁸ = 43,046,721; 11⁸ = 214,358,881;
13⁸ = 815,730,721; 15⁸ = 2,562,890,625. Two-power neighbors: 2¹² = 4,096,
2¹³ = 8,192; 2¹⁸ = 262,144, 2¹⁹ = 524,288; 2²² = 4,194,304, 2²³ = 8,388,608;
2²⁵ = 33,554,432, 2²⁶ = 67,108,864; 2²⁷ = 134,217,728, 2²⁸ = 268,435,456;
2²⁹ = 536,870,912, 2³⁰ = 1,073,741,824; 2³¹ = 2,147,483,648, 2³² = 4,294,967,296.

**Baselines (exact).** Raw enumerative: ⌈8·log₂15⌉ = ⌈31.255⌉ = **32 bits**
(2³¹ < 15⁸ ≤ 2³²). Per-coordinate Shannon (uniform): 8·⌈log₂15⌉ = 8·4 = **32 bits**.
L_base = 32. (Both baseline schemes agree here — a neutral row zero.)

**Residual field table** (enumerative form R(ρ) := ⌈8·log₂(2ρ+1)⌉; per-coordinate
form R′(ρ) := 8·⌈log₂(2ρ+1)⌉ in parentheses):

| ρ | 2ρ+1 | R(ρ) | R′(ρ) |
|---|---|---|---|
| 0 | 1 | 0 | 0 |
| 1 | 3 | 13 | 16 |
| 2 | 5 | 19 | 24 |
| 3 | 7 | 23 | 24 |
| 4 | 9 | 26 | 32 |
| 5 | 11 | 28 | 32 |
| 6 | 13 | 30 | 32 |
| 7 | 15 | 32 | 32 |

(Pencil check, ρ = 1: 3⁸ = 6,561 ∈ (2¹², 2¹³] ⇒ R = 13. ρ = 4: 9⁸ = 43,046,721 ∈
(2²⁵, 2²⁶] ⇒ 26. ρ = 7: 15⁸ ∈ (2³¹, 2³²] ⇒ 32.)

**E1 (WIN — amortized template; the radius buys more than the model costs).** A
corpus of K = 3 nets; one shared template t (any fixed on-grid vector), described
once: C(G) = 32 bits (enumerative). Each net lies within ρ = 1 of t (certified).
Mode-1 per-net cost: ρ-field 4 + residual 13 = 17 bits. Total PRED = 32 + 3·17 =
**83 bits vs BASE total 3·32 = 96: WIN by 13 bits (13.5%).** Single net (K = 1):
32 + 17 = 49 > 32: **LOSE by 17** — amortization made visible. Break-even:
32 + K·17 < 32K ⟺ 32 < 15K ⟺ **K* = 3** (K = 2: 66 > 64, lose by 2; K = 3: win).
Mode 2 (corpus-constant ρ): total = 32 + 4 + 3·13 = 75 — reported, not registered
(conservative Mode 1 is the registered number).

**E2 (LOSE — radius; clause L1).** A free, shared, perfect-format template
(C(G) = 0, infinite corpus) but a bad radius: ρ = 7 = W̄. Per-net PRED = 4 + 32 =
36 > 32: **LOSE by 4 bits per net, structurally, at every corpus size** (the
residual box is the whole grid). Even Mode 2 only ties raw (32 vs 32) and loses to
any non-uniform baseline. The full per-net table (free template, Mode 1): ρ ≤ 4 wins
(margins 28, 15, 9, 5, 2 bits), ρ = 5 ties (32), ρ ≥ 6 loses — the radius condition
is a cliff, exactly as L1 says: e.g. at ρ = 6 the residual field alone (30) plus the
ρ-field (4) already exceeds the baseline.

**E3 (LOSE/WIN — model budget; clause L2, the d-condition).** Per-net parameterized
predictor (d parameters at b bits: C(G) = d·b per net, no amortization), radius ρ = 1.
Per-net PRED = d·b + 4 + 13 = d·b + 17 vs 32: **win ⟺ d·b < 15; tie at d·b = 15.**
Examples: d = 2, b = 7 (budget 14): 31 bits, **wins by 1**. d = 2, b = 8 (budget 16):
33 bits, **loses by 1**. d = 1, b = 15: 32 bits, **exact tie**. Break-even budget
table (B_be(ρ) := 28 − R(ρ)): ρ = 0: 28 bits; ρ = 1: 15; ρ = 2: 9; ρ = 3: 5; ρ = 4:
2; ρ = 5: 0; ρ ≥ 6: negative — no parameter budget wins at ρ ≥ 6 (radius first, then
budget). This is Corollary 3 with numbers: the effective dimension must fit inside
the radius gain.

Every number above is reproducible with the power table and a pencil; the machine
part (§11) re-derives them exactly.

## 8. Bridge to the bake-off (what plays what)

- **ε, R, W̄, N**: the harness's quantization step and range for the exp-024 corpus;
  W̄ = R/ε per layer's quantizer; the theorem applies per weight VECTOR (per tensor),
  with per-tensor side fields amortizing corpus-wide exactly as in Mode 2.
- **G**: the predictor's output set as the harness computes it. Linear/bilinear
  family: G = {g(θ)} with θ the transmitted coefficients — d = number of
  coefficients, b = their fixed-point precision (the harness must declare it; d·b is
  C(G)). Template family: G = one shared vector, C(G) = its enumerative cost,
  amortized over corpus size K. Hypernetwork/latent: d = number of transmitted
  latent parameters; the generator's own description is C_map, amortized corpus-wide
  (≈ 0 per net) — but it must be STATED, never silently zero. Diffusion/autoregressive
  generators: same accounting (C_map amortized; the sampler's seed/latent is the
  per-net G-field).
- **ρ**: the harness measures each net's actual ℓ∞ residual radius
  ‖w − ĝ‖∞ on the quantized grid (or any certified upper bound; Mode 1 conveys it in
  the 4-bit-style ρ-field at ⌈log₂N⌉ bits, Mode 2 uses a corpus-level certified
  radius). The bake-off's residual-radius histogram feeds this directly.
- **H_marg / H(W)**: measured per-coordinate entropy of the quantized corpus (the
  baseline's model p) — the baseline row zero; H(W) estimated from the corpus if the
  expectation-mode comparison is run (flagged as plug-in estimate).
- **The comparison itself**: Corollary 1 is the bake-off's per-net inequality — both
  sides exact integers (PRED: C(G) + ⌈log₂N⌉ + R(ρ); BASE:
  min(⌈n·log₂N⌉, Σ⌈−log₂p(w_i)⌉)). The theorem guarantees the SHAPE (when a win is
  even possible; the cliff at ρ_be; the break-even budget); the corpus supplies the
  numbers (whether trained weights actually sit near cheap low-d sets — NOT claimed
  here).
- **The certified-error instrument (honest note)**: this statement is WEIGHT-space
  only. The certified function-level error is a different unit: nothing here prices
  it, and no function-level claim is made. The honest connection is one sentence:
  the residual ball B∞(ĝ, ρ) is simultaneously (a) what the residual field
  ⌈n·log₂(2ρ+1)⌉ prices, and (b) the input the existing certified-box/Lipschitz
  machinery consumes to certify function-level error — so the same certified radius
  that makes description cheap makes the error certificate tight; the description
  statement does not quantify the second, and the bake-off must measure it
  separately.

## 9. Scope declaration — what this statement does NOT claim

1. **No trained-corpus empirical claim.** Whether ANY predictor family achieves
   small (C(G), ρ) on trained weights is the bake-off's job; this statement is the
   law the bake-off's numbers get judged against.
2. **No existence claim for good predictors.** The theorem is conditional on (G, ρ,
   C(G)); it does not construct them.
3. **No function-level error claim.** Weight-space description only (§8 note).
4. **No compute claim.** Description length ≠ inference cost; nothing here says
   prediction is fast.
5. **No novelty claim for the machinery.** Enumerative coding, Kraft/Shannon bounds,
   and two-part codes are textbook; the claimed delta is the assembled, fully-priced
   law with sharp constants, both-way honesty clauses, and the bake-off mapping —
   novelty scan per §29 happens at promotion, not here.
6. **Expectation-mode statements assume a weight distribution** (i.i.d. corpus;
   independent coordinates where stated); the per-instance Corollary 1 is
   assumption-free. The two-part-code optimality reading (predict route ≈ a two-part
   MDL code realizing the chain rule H(θ) + H(W|θ)) is INTERPRETATION, flagged
   unproved, not part of the deliverable.
7. **Fixed-length residual fields are a choice**, not a claim of optimality among
   variable-length residual coders (A″ prices the hybrid row).

## 10. Predictions (stated before any run)

- Machine corroboration (§11): predicted ALL PASS — the proofs above are the
  deliverable; the run only checks the implementation matches them and hunts
  boundary effects (e.g. ρ = 2W̄ field overflow, rank edge cases).
- The hand-example numbers (§7) predicted to reproduce exactly.
- No surprise is expected in the math; any surprise is reported, never smoothed.

## 11. Machine corroboration (optional part — bars frozen before the run)

- **Bar A — EXACTNESS (registers iff 100%)**: on all preregistered instances
  (§11.1), the full 3-field PRED scheme round-trips byte-identically
  (decode(encode(w)) = w as integer tuples), and field lengths equal the formulas
  exactly.
- **Bar B — FORMULA-MATCH (registers iff 100%)**: residual-box cardinalities,
  R(ρ)/R′(ρ) values, and every §7 table entry (83/96, 49/32, K* = 3, budget 15,
  tie/lose margins) reproduce exactly.
- **Bar C — RED-EDGE (registers iff every RED fires exactly at its edge and passes
  one notch on the safe side)**: R1 declared radius one below true ⇒ decode corrupts;
  at the true radius ⇒ passes. R2 residual field one bit short ⇒ pigeonhole
  collision exists (verified exhaustively on small boxes). R3 lengths violating
  Kraft ⇒ T5 construction overflows [0,1) and is rejected. R4 per-coordinate Shannon
  under uniform p reproduces the raw fixed lengths; enumerative ≤ per-coordinate
  everywhere on the grid of (n, W̄, ρ).
- **Determinism**: full battery re-run in-process bit-identical.
- Corroboration is seconds of CPU (nice 19); the proof is the deliverable.

### 11.1 Instance preregistration (frozen)

- Round-trip (Bar A): all (n, W̄, ρ) with n ∈ {1,2,3}, W̄ ∈ {1,2,3},
  ρ ∈ {0,…,min(2W̄,3)}; ĝ from the frozen LCG, clipped (C2); w from the LCG inside
  the box; exhaustively ALL box elements when (2ρ+1)^n ≤ 256, else 64 seeded random
  elements.
- Full-scheme round-trip incl. G-field: all n ∈ {1..4}, W̄ ∈ {1..4},
  ρ ∈ {0,…,min(2W̄,4)}, 8 LCG seeds each; G-field simulated as a parameter blob of
  ⌈log₂M⌉-bit fields (M = 2W̄+1), C(G) computed by the same T3 rule.
- LCG (pm1 convention): state′ = (1103515245·state + 12345) mod 2³¹; seeds frozen in
  executor.py.
- RED controls R1–R4 as specified in Bar C; determinism re-run.

## 12. Cost, reporting, commit order

Commit order (never deviated): this skeleton FIRST, then executor.py, then run
artifacts (results-wpt.json, report.md ≤ 120 lines, clock stamps verbatim). Light
compute only. Report surprises, never silently. Final lane report = statement in
plain language + win/lose conditions + proof status + example numbers + commit chain
+ honest status.
