# NOTE-13 — Window-lifted ReLU semantics over finite fields: the table-lifting theorem, the exact degree law, and the compactness obstruction

**Consolidation of the H047 thread** (hypotheses/H047-window-
lifted-relu-semantics.md, CONFIRMED (TOY) 2026-11-23) per the
§27 consolidation quota. Self-contained: every term defined on
first use; every number below was read first-hand by the
orchestrator from the probe output (h047-full-output.txt) or
verified by the probe's exact arithmetic. Statuses are explicit;
nothing here is claimed beyond its evidence.

## 1. Plain-language question and the scale line-of-sight

**Question.** Can a rational-weight ReLU network's EXACT
function be evaluated by doing all arithmetic modulo a single
prime p — with ReLU replaced by one fixed lookup table — and is
that table then provably irreplaceable by a small arithmetic
formula?

**Why it matters for the programme's objective.** If yes with a
compact table-formula, exact inference runs in word-size
arithmetic with no integer growth across depth (COMPUTE and
STORAGE). If yes only with the full table, we get a precise
localization law: ALL of ReLU's real-order content in the
universe is concentrated in one explicit function R_p, plus a
demarcation statement of what resists finite-field semantics.
Scale: TOY — exact-rational nets on a rational box; p is
astronomically large for real nets and no real-net claim is
made (the record's rider 1).

## 2. Definitions

- **Universe net.** f : box → ℚ, a ReLU network with rational
  weights W_l, biases b_l, layers l = 1..L, inputs in a
  rational grid (denominator D₀) inside a rational box.
- **Denominators.** D := lcm of all weight and bias
  denominators; D₀ := the input grid's denominator.
- **Per-layer integer scaling.** S_l := D₀·D^l. The scaled net
  has INTEGER weights D·W_l, INTEGER biases S_{l+1}·b_l,
  INTEGER scaled inputs S₀·x, and intermediate pre-activations
  s'_l. (This per-layer form is the D^l REPAIR — see §5.)
- **Magnitude bound.** V := the interval-arithmetic bound, over
  the box, on all |s'_l| (computable from the scaled weights).
- **Window.** For a prime p, the balanced window is the
  representatives (−p/2, p/2); every integer s with |s| ≤ V has
  its balanced residue equal to itself once p > 2V+1.
- **The table.** R_p : F_p → F_p, R_p(r) := r if the balanced
  representative of r is ≥ 0, else 0 (the "window-positive
  part").
- **Lifted evaluation.** Replace every affine layer by the same
  layer reduced mod p, and every ReLU by R_p; all arithmetic in
  F_p.
- **Reduced representative.** q := the unique polynomial over
  F_p of degree < p with q(r) = R_p(r) for all r ∈ F_p.
- **Circuit basis.** {+, −, ×} over F_p with CONSTANTS FREE
  (stated before measuring; the convention favors
  compactness, so measured lower bounds are conservative).

## 3. Theorem 1 (table lifting) — proved, machine-verified

**Statement.** Let f be a universe net with scaling S_l and
bound V. For every prime p > 2V+1: lifted evaluation
(affine layers mod p, R_p in place of ReLU), started from
S₀·x, computes s'_L mod p, and the true output f(x) = s'_L/S_L
is recovered exactly from the balanced representative.

**Proof.** Two parts. (i) *Integer scaling:* by induction on
layers, s'_l = (D·W_l)·h'_{l−1} + S_{l+1}·b_l
= D·W_l·(S_l·h_{l−1}) + S_{l+1}·b_l = S_{l+1}·(W_l·h_{l−1} +
b_l) = S_{l+1}·s_l, using D·S_l = D·D₀·D^l = S_{l+1}; and
h'_l = ReLU(s'_l) = S_{l+1}·ReLU(s_l) by positive homogeneity
(ReLU(S·z) = S·ReLU(z) for integers S > 0). Every s'_l is an
integer by construction of D and S_{l+1}. (ii) *Window
fidelity:* all |s'_l| ≤ V < (p−1)/2, so each s'_l equals its
balanced residue, and R_p(s'_l) = ReLU(s'_l) mod p exactly —
the table decides the ReLU branch from the residue alone.
Affine layers commute with reduction mod p. ∎

**Machine verification (probe H047-P1, first-hand).** Three
frozen nets — N1 [1,4,1] (D = 420, V = 179,200,000, primes
p ≈ 3.584·10⁸ and the next two), N2 [1,3,3,1] DEPTH 3 (D =
2520, V = 2.27·10¹², p ≈ 4.534·10¹², stressing the D^l
scaling), N3 [2,4,1] (V = 6.7·10⁸) — evaluated exactly vs
lifted on 12,124 / 12,124 / 10,000 points (large random +
dense grid + near-wall integers) × 3 primes each: **0 byte
mismatches, 0 ReLU-branch mismatches, 0 window violations.**

## 4. Theorem 2 (degree law, exact form) — proved, machine-verified

**Statement.** For every prime p, the reduced representative
q of R_p has:
1. deg(q) = p − 1 (full degree);
2. roots(q) = (p+1)/2 exactly — the (p−1)/2 negative-window
   residues plus 0;
3. roots(q − x) = (p+1)/2 exactly — the (p−1)/2 positive-window
   residues plus 0.

**Proof.** R_p vanishes on the (p−1)/2 negative residues and at
0, so q has ≥ (p+1)/2 roots; R_p(r) = r on the (p−1)/2
positive residues and at 0, so q − x has ≥ (p+1)/2 roots.
Lower bounds only — the EXACT counts and full degree are
measured (a degree-< p−1 q or extra roots would be a
coincidence the probe would have caught). ∎ (Parts 2–3 are
verified, not proved here.)

**Machine verification.** For p ∈ {5, 7, 11, 13, 17, 29, 101}:
Newton interpolation machine-checked exact at every point;
deg(q) = p−1 and both root counts = (p+1)/2 for every p. The
window-sign function is degree-generic.

**Localization lemma (corollary).** All of ReLU's real-order
content on the universe is concentrated in the single function
R_p: the lifted net is a pure F_p-arithmetic object plus one
lookup, and any compactness question about the lift reduces to
R_p alone.

## 5. The D^l repair (K-class statement repair, dated 2026-11-23)

The thread's original scaling claim ("multiply inputs by D and
biases by D; positive homogeneity scales every pre-activation")
is FALSE at depth ≥ 2 in general: a rational layer-2 weight
times an integer scaled activation can remain fractional, so
single-D scaling does not give integer intermediates. The
correct construction is the per-layer scale S_l = D₀·D^l
(§2), found during smoke design, preregistered, and verified
through depth 3 (N2). The theorem survives with this
refinement; the repair is part of the confirmed content.

## 6. The compactness obstruction — OPEN, empirically fenced

High algebraic degree does NOT preclude small circuits: the
Legendre symbol χ(x) = x^{(p−1)/2} has degree (p−1)/2 and
circuit size O(log p). The question: does the ADDITIVE window
sign R_p admit a poly(log p)-size {+,−,×}-circuit, or does
residuosity-style hardness obstruct it? Note χ is the only
multiplicative candidate and provably mismatches the real
sign (a real-order artifact, not a multiplicative one).
Proving a superpolylog lower bound for an explicit F_p
function is likely hard — so the standard here is EMPIRICAL
measurement, never an unproved theorem (rider 3).

**Measured (EMPIRICAL, cap-limited, constants free):** minimal
circuit size of R_p is 6 ops at p = 5; > 6 for p ∈ {7, 11, 13,
17} at cost cap 6 (reachable function sets at cap: 8,419 /
40,792 / 73,070 / 187,090 — far from saturation, so the caps
bind; honestly labeled). The table's own storage cost (p
entries) is reported alongside every size and is cheaper than
any measured circuit at these scales. No polylog-size family
discovered. **Both outcomes remain usable** (the record's
falsifier asymmetry): compact lifting ⇒ exact word-size
inference; no compact lifting ⇒ a demarcation law for why
ReLU resists finite-field semantics.

## 7. Nearest prior work and exact deltas (§29 rule 17)

1. **Kiss–Pál, p-adic ReLU neural networks (arXiv:2603.00064,
   v2 2026-11-04).** Minimal width of universal p-ADIC (ℚ_p)
   ReLU-analogue networks; L_q/C_1 approximation on compact
   opens. Delta: ℚ_p is not F_p; approximation, not exact
   lifting of REAL nets; no compactness question. Verified
   first-hand at the abstract (rider-4 gate, 2026-11-23).
2. **Ali–So–Avestimehr, polynomial surrogates for
   privacy-preserving inference (arXiv:2011.05530).** Proves
   ReLU is NOT uniformly approximable by integer-coefficient
   polynomials on [−1,1] (their Theorem 1, a parity
   obstruction), recalling Ferguson's interval lemma.
   Delta: they approximate by polynomials; we allow ARBITRARY
   F_p-functions (tables) and ask about EXACT semantics and
   compact circuits — the exact analogue of their negative
   result. [DATED CITATION AMENDMENT 2026-11-23, verified
   first-hand from the full text: the length-≥4 inapprox-
   imability lemma is Le Baron Ferguson's (Amer. Math. Monthly
   2006; their reference [10]), not this paper's own result —
   their own theorem is the [−1,1] parity failure.]
3. **Expressivity of shallow networks over finite fields
   (arXiv:2607.17090).** Neuromanifold cardinality over F_p
   with Frobenius-type activations. Delta: counting
   expressivity of NATIVE F_p nets, not lifting real nets.
4. **Schwartz–Zippel / polynomial identity testing.** The
   classical black-box polynomial fingerprint. Delta: ReLU
   nets are not polynomials; the piece structure is precisely
   the obstruction object, and the reason a lift must carry a
   table.

## 8. Honesty rails

- Toy-scale only; p > 2V+1 is astronomically large for real
  nets (V grows like D^L times the box content). No real-net
  claim is made or implied.
- The exact root counts and full degree (Theorem 2, parts
  2–3) are MEASURED for the listed primes, not proved for all
  p here; part 1 and both root lower bounds are proved.
- Circuit sizes are EMPIRICAL and cap-limited; every "> cap"
  is labeled; constants were free (compactness-favoring).
- The table's O(p) storage is reported with every circuit
  size (no hidden costs).
- The smoke discipline: the rev-1 smoke was VACUOUS (a sieve
  cap bug produced no primes) and NOTHING was booked from it;
  rev-2 smoked clean before the fire.

## 9. Open problems

1. **Compactness (the thread's open residue).** Does R_p have
   a poly(log p)-size {+,−,×}-circuit over F_p? Measured fence
   so far: size 6 at p = 5, > 6 through p = 17 at cap 6.
   Re-open condition: any new circuit technique for additive
   window functions, or a proof of the demarcation.
2. **Root-count exactness for all p** (Theorem 2 parts 2–3 as
   a theorem): a one-paragraph proof likely exists via the
   symmetry r ↦ −r and q's coefficient structure; unproved
   here, verified on seven primes.
3. **Cross-feed (registered):** the lift is the exact-arithmetic
   substrate H048's query-cost law can run on — the
   interchangeability datum (one deterministic lifted
   evaluation vs 1/μ(D) oracle queries) is H048's measured
   content; and NOTE-12's tail anticipated finite-field
   fingerprints of the region complex as a potential storage
   lever — Theorem 1 makes that lift sound.

## 10. Provenance

- Record: hypotheses/H047-window-lifted-relu-semantics.md
  (registration, preregistration bars, probe results, rider-4
  verification, promotion — read in full at consolidation).
- Probe: h047_probe.py rev 2 (scratch, preserved with full
  output h047-full-output.txt under the session's temp
  artifacts; every number in §3–§6 read from that output).
- Booked: knowledge/LEDGER.md, H047 entries 2026-11-23;
  commit 3d13e48 (probe + promotion).
