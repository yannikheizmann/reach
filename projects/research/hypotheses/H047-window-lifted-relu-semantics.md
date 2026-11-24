# H047 — Window-lifted ReLU semantics over finite fields: the table theorem, the degree law, and the compactness obstruction (embryonic; scan-cleared)

**Status:** CONFIRMED (TOY) 2026-11-23 — H047-P1 landed W
(table-lifting theorem + degree law machine-verified byte-exact
at toy scale with the D^l scaling repair; degree law sharpened
to exact form: deg(q) = p−1, roots(q) = roots(q−x) = (p+1)/2);
rider-4 citation checks CLEARED first-hand (one citation
amendment booked); the COMPACTNESS question stays OPEN
(empirically fenced: R_p needs 6 ops at p = 5, > 6 for p ≤ 17
at cap 6, constants free). **Consolidated as knowledge/notes/
NOTE-13-window-lifted-relu-finite-field-semantics.md (§27
quota, 2026-11-23).** Family: ALGEBRA / NUMBER THEORY
(finite-field semantics) — outside the exact-representation
family (§28 rule 14 mandate); registered 2026-11-23; rule-16a
scan LANDED 2026-11-23, verdict SCOPED-NOVEL — see
knowledge/frontiers/NOVELTY-SCAN-LOG.md; nearest works with
deltas below.

## Plain-language question (§30 rule 22)

**"Can a network's exact function be evaluated by doing all its
arithmetic modulo a single prime — and does everything 'real'
about ReLU then collapse into one lookup table that provably
cannot be replaced by a small formula?"** Goal property:
COMPUTE (word-size exact arithmetic without integer growth
across depth) + INTERPRETABILITY (a localization lemma: where
exactly the order-content of ReLU lives); scale: TOY.

## Central insight and mechanism

For a bounded universe (rational-weight ReLU nets on a rational
input box), all intermediate values can be scaled to integers
with a computable bound V (clear denominators: multiply inputs
by D and biases by D; positive homogeneity of ReLU makes every
pre-activation scale by D exactly). For any prime p > 2V+1,
every intermediate integer s has a unique residue in the window
(−p/2, p/2).

**Table-lifting theorem (constructive; to write down exactly and
machine-verify).** Define R_p : F_p → F_p, the window-positive-
part function: R_p(r) = r if the balanced representative of r is
≥ 0, else 0. Evaluating the net with affine layers reduced mod p
and R_p in place of ReLU reproduces the real evaluation exactly
(mod p), by induction on layers: pre-activations stay in the
window, and R_p decides the branch from the residue alone.

**Degree law (provable in one paragraph).** The unique reduced
polynomial representing R_p has algebraic degree ≥ V: it
vanishes on the V negative-window residues (so q has ≥ V
distinct roots unless q ≡ 0) and q − x vanishes on the V
positive-window residues. All of ReLU's order-content on the
universe is concentrated in R_p — a localization lemma.

**Compactness obstruction (the deep part — honestly open).**
High algebraic degree does NOT preclude small circuits (the
Legendre symbol χ(x) = x^{(p−1)/2} has degree (p−1)/2 and
circuit size O(log p)). The question: does the ADDITIVE window
sign admit a poly(log p)-size {+,−,×}-circuit, or does
residuosity-style hardness obstruct it? Note χ is the only
multiplicative candidate and provably mismatches the real
sign (a real-order artifact, not a multiplicative one). Proving
a superpolylog lower bound for an explicit F_p function is
likely a hard open problem — so the probe standard here is
EMPIRICAL minimal-size measurement for small p, never a claimed
theorem without proof.

Both outcomes are usable: compact lifting ⇒ exact word-size
inference + fast per-point identity refutation; no compact
lifting ⇒ a demarcation law for why ReLU resists finite-field
semantics.

## Nearest works and the exact delta (≥3, §29 rule 17)

1. **p-adic ReLU neural networks (arXiv:2603.00064, 2026)** —
   ReLU analogue over ℚ_p, ultrametric order, minimal-width
   universal approximation. Delta: different field (ℚ_p, not
   F_p), approximation property, no identity lifting of REAL
   nets, no compactness question.
2. **Polynomial approximations for privacy-preserving ReLU
   inference (arXiv:2011.05530)** — proves ReLU is NOT
   uniformly approximable by integer-coefficient polynomials on
   [−1,1] (a parity obstruction; their Theorem 1), recalling
   Ferguson's lemma that intervals of length ≥ 4 admit only
   the polynomials themselves. Delta: approximation by
   polynomials; our question allows ARBITRARY F_p-functions
   (tables) and asks about EXACT semantics and compact
   circuits — the exact analogue of their negative result.
   [DATED CITATION AMENDMENT 2026-11-23: first-hand full-text
   check (HTML v4): the length-≥4 lemma is Le Baron Ferguson's
   (Amer. Math. Monthly 2006; their ref [10]), NOT this paper's
   — their own result is the [−1,1] parity failure via
   Ferguson's Lemma 2 conditions. The delta is unaffected.]
3. **Expressivity of shallow networks over finite fields
   (arXiv:2607.17090)** — neuromanifold cardinality over F_p
   with Frobenius-type activations. Delta: counting expressivity
   of native F_p nets, not lifting real nets.
4. **Schwartz–Zippel / polynomial identity testing** — the
   classical black-box polynomial fingerprint. Delta: ReLU nets
   are not polynomials; the piece structure is precisely the
   obstruction object (and the reason a lift must carry a
   table).

## Cheapest informative test

(a) Implement the table-lifting on the frozen toy universe:
exact rational evaluation vs mod-p table evaluation on all grid
points + random points INCLUDING wall-crossing neighborhoods —
agreement must be byte-exact everywhere; any failure is either
a window-overflow bug (fixable condition) or a refutation of
the naive statement. (b) Machine-verify the degree law's two
root counts for small p. (c) Small-p circuit search: exhaustively
measure minimal {+,−,×}-circuit sizes of R_p for p = 5, 7, 11,
13, 17 — a growth profile, honestly labeled empirical.

## Falsifiers / support

Support = byte-exact lifting on the universe + the degree law
verified. Weaken = lifting needs per-net window repairs (the
clean universal statement is false; a scoped version survives).
Refute-the-conjecture (a finding!) = a polylog-size circuit
family for R_p — exact word-size inference becomes real, and
the obstruction story dies. Refute-the-theorem = any input
where mod-p table evaluation disagrees with exact evaluation
after the window conditions are verified to hold.

## Consequences if it works

A clean localization law (all of ReLU's real-order content = one
window-sign lookup) + either an exact-arithmetic evaluation
route or a demarcation impossibility; feeds H048 (the lift is
the exact arithmetic H048's query-cost law can run on —
interchangeability per §26 rule 3).

## Binding riders

1. Toy-scale only; p is astronomically large for real nets —
   no real-net claims.
2. State the circuit basis {+,−,×,constants} BEFORE measuring;
   table semantics allowed, their O(p) storage cost always
   reported alongside (§6: no hidden costs).
3. The compactness question must never be stated as a theorem
   without proof; empirical size profiles are labeled empirical.
4. Mandatory citations: 2603.00064, 2011.05530, 2607.17090,
   Schwartz–Zippel; scan is search-abstract grade — first-hand
   verification of the two load-bearing nearest works
   (2603.00064, 2011.05530) required before any promotion.

## DATED PROBE REGISTRATION 2026-11-23 (H047-P1; bars fixed before fire)

**Statement repair found during smoke design (K-class, booked
regardless of outcome).** The record's scaling claim ("multiply
inputs by D and biases by D; positive homogeneity makes every
pre-activation scale by D exactly") does NOT yield INTEGER
intermediates at depth ≥ 2 in general: a rational layer-2 weight
times an integer (D-scaled) layer-1 activation can stay
fractional. The correct construction is the PER-LAYER scale
S_l = D₀·D^l (D₀ = input-grid denominator, D = lcm of all
weight/bias denominators): integer weights D·W_l, integer biases
S_{l+1}·b_l, integer inputs S₀·x; then by induction every
intermediate s_l is an integer and the homogeneity identity
ReLU(S·z) = S·ReLU(z) propagates the scaling layer by layer.
The table theorem SURVIVES with this refinement.

**Instrument** (smoked, rev 2): scratch h047_probe.py; smoke
results: lift byte-exact on 4,424 points (8k-class) × 3 primes
> 2V+1 with 0 byte/branch/window violations (N1, V = 179,200,000,
p ≈ 3.58e8 — non-vacuous); degree law OK at p=5; circuit size > 4
at p=5. The rev-1 smoke was VACUOUS (a sieve cap bug yielded no
primes) — nothing was booked from it; caught before booking.

**W (support):** (a) 0 byte-mismatches, 0 branch-decision
mismatches, 0 window violations, for ALL THREE frozen nets (N1
1-4-1; N2 1-3-3-1, depth 3 — stresses the D^l scaling; N3 2-4-1)
on ≥ 8k random + dense-grid + near-wall integer points, each
against the 3 smallest primes > 2V+1; AND (b) the degree law
verified for p ∈ {5, 7, 11, 13, 17, 29, 101} (roots(q) ≥ (p−1)/2,
roots(q−x) ≥ (p+1)/2, interpolation exact).

**K (weaken):** lifting needs further per-net repair beyond the
D^l scaling, or holds only in a stricter p range — the statement
is scoped and the thread survives.

**X (refute the theorem):** any point whose window conditions are
verified to hold (all intermediates |s| < p/2, checked exactly)
at which mod-p R_p evaluation disagrees with exact evaluation —
the table-lifting theorem is false as stated; booked immediately,
dated, with the counterexample.

**(c) exploratory — EMPIRICAL ONLY (rider 3).** Minimal circuit
sizes of R_p, basis {+, −, ×} over F_p with constants FREE
(stated before measuring per rider 2; the convention favors
compactness, so any measured lower bound is stronger), dedup BFS
over truth tables, cost cap 6 with per-p time caps (90–330 s;
honest "time-cap@level" or "> cap" labels). R_p's table cost (p
entries) reported alongside every size. A polylog-growth family
would be a POSITIVE finding (exact word-size inference; the
compactness obstruction story dies); slow growth supports the
obstruction question's difficulty. Either outcome is booked as
measured, never as a theorem.

## DATED PROBE RESULTS 2026-11-23 (H047-P1; W MET, X not
## triggered, K = the D^l repair; all numbers first-hand)

Battery: 9.3 s wall (nice 19), scratch h047_probe.py rev 2,
output h047-full-output.txt; every number below read from the
run by the orchestrator.

**(a) Table lifting — byte-exact everywhere.** N1 (1-4-1,
D = 420, V = 179,200,000): 12,124 points (8k random + dense grid
+ 123 near-wall) × 3 primes (p ≈ 3.584e8 + next two): 0 byte
mismatches, 0 ReLU-branch mismatches, 0 window violations.
N2 (1-3-3-1, DEPTH 3, D = 2520, V = 2.27e12, p ≈ 4.534e12):
12,124 points × 3 primes, all zero — the per-layer D^l scaling
survives depth. N3 (2-4-1, V = 6.7e8): 10,000 points × 3 primes,
all zero. **W(a) MET.**

**(b) Degree law — verified, and SHARPER than stated.** For
every p ∈ {5, 7, 11, 13, 17, 29, 101}: the reduced representative
q of R_p has FULL degree p − 1; roots(q) = (p+1)/2 exactly (the
(p−1)/2 negative-window residues PLUS 0); roots(q−x) = (p+1)/2
exactly (all nonnegative-window residues incl. 0); Newton
interpolation machine-checked exact at every point. The record's
"degree ≥ V" is verified with equality-plus-one in roots and
maximal degree — the window-sign function is degree-generic, ALL
of ReLU's order-content sits in one table, as claimed. **W(b)
MET.**

**(c) Circuit sizes — EMPIRICAL, cap-limited (rider 3).** Basis
{+, −, ×}, constants free (compactness-favoring). p = 5: minimal
size 6 ops. p ∈ {7, 11, 13, 17}: size > 6 (cost cap 6; reachable
function sets at cap: 8,419 / 40,792 / 73,070 / 187,090 — far
from saturation, so the caps bind, honestly labeled). Table cost
(p entries) is cheaper than any measured circuit at these scales.
No polylog-size family discovered; the compactness question
REMAINS OPEN exactly as the record predicted (both outcomes
usable; neither realized yet).

**Adjudication.** W MET in full; X never triggered (no
window-verified disagreement anywhere); K-class: the single-D →
D^l scaling repair (booked in the preregistration, theorem
survives). The central theorem-level claims (lifting + degree
law + localization) are machine-verified at toy scale; the
compactness obstruction is the open residue and is now
empirically fenced (≥ 7 ops needed for p ≥ 7 under the stated
basis at cap 6).

## DATED RIDER-4 CITATION VERIFICATION 2026-11-23 (promotion
## gate) — CLEARED, one citation amendment

First-hand checks by the orchestrator this window:
1. **arXiv:2603.00064** (Kiss–Pál, abstract + metadata,
   2026-11-04 v2): minimal width of universal p-ADIC (ℚ_p) ReLU
   analogue networks, L_q/C_1 approximation on compact opens.
   The recorded delta HOLDS exactly: ℚ_p not F_p; approximation,
   not exact lifting of real nets; no compactness question.
2. **arXiv:2011.05530** (Ali–So–Avestimehr, FULL TEXT HTML v4):
   polynomial surrogates (square vs x²+x) for privacy-preserving
   inference over F_p; their Theorem 1 proves ReLU is not
   uniformly approximable by integer-coefficient polynomials on
   [−1,1] via Ferguson's parity conditions. The recorded delta
   HOLDS (approximation vs our exact semantics with arbitrary
   F_p-functions/tables); ONE citation amendment booked above
   (the length-≥4 lemma is Ferguson's, not theirs).

**Promotion adjudicated (honest scope, §15).** What is now
machine-verified: the table-lifting theorem (byte-exact, three
nets incl. depth-3, with the D^l scaling repair), the degree law
in sharpened exact form (deg(q) = p−1; roots(q) = roots(q−x) =
(p+1)/2), and the localization claim's arithmetic content. What
remains OPEN: the compactness obstruction (empirically fenced
only: minimal {+,−,×}-circuit size of R_p is 6 at p = 5 and > 6
for p ∈ {7, 11, 13, 17} at cost cap 6, constants free). Status:
**CONFIRMED (TOY)** for the lifting + localization laws, with
the compactness question carried as the open residue — both of
its outcomes remain usable per the record's falsifier
asymmetry.
