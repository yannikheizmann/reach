# λ84 — H013 design-repair lemmas: the independent adversarial second hand

**Unit:** ONE HUNDRED-FOUR (λ84), remit recorded at the tail of
`knowledge/CRITIC-PROTOCOL.md` (dated 2026-11-21).
**Auditor:** independent second hand, fresh session, fresh code.
**Objects audited:** `audits/scratch-h013-repair/H013-REPAIR-CASE-ANALYSIS.md`,
`audits/scratch-h013-repair/h013_repair_checks.py` (+`_log.txt`,
`_output.json`), `audits/scratch-h013-repair/AMENDMENT-DRAFT.md`, and the
folded dated amendment layer in
`hypotheses/H013-iterative-root-factorization.md` (lines 108–235).
**Method:** every proof re-derived from scratch before comparison; every
machine claim reproduced by a fully INDEPENDENT battery
(`audits/scratch-l84/l84_independent_checks.py` +
`l84_independent_checks_log.txt`: **161 checks, 0 FAIL, 5.1 s**; fresh
evaluation-based far censuses — activity bits by direct preactivation
evaluation at exact far points, NOT the lane's leading-coefficient
machinery — cross-checked against my own independent arc enumeration, each
sweep proven exhaustive per instance by an arc-coverage certificate).
**Date:** 2026-11-21.

---

## VERDICT TABLE

| Item | Verdict | One-line reason |
|---|---|---|
| Lemma A (slope factorization) | **VERIFIED statement; written proof has a GAP (Catch A1)** | True — I give a complete proof; the lane's proof text misses the degenerate constant-piece→wall case and asserts a false cover claim |
| Lemma B (sign closure) | **VERIFIED** | Trivial multiplicativity via A; example independently reproduced |
| Lemma C (conditional square-root) | **VERIFIED (conditional, correctly labeled)** | Chain rule; the smoke's ℚ 2×2 square-root characterization re-derived from first principles and machine-confirmed correct (5008 cross-checks, roots constructed and squared) |
| Lemma D (cone-crossing refutation) | **VERIFIED** | Width-4 realization, idempotence, far census {I, diag(1,−1)}, genuine crossing — all independently reproduced |
| Lemma E (2-cycle trace pairing) | **VERIFIED (Catch E1 on the example's label)** | tr(AB)=tr(BA); example's traces/dets/census reproduced; but the case analysis mislabels the L3 net "census-form" — false |
| Lemma F (width-2 determinant obstruction) | **VERIFIED — ACCEPTED for promotion** (Catches F1, A1; Strengthenings S1/S2) | Proof re-derived from scratch (self-contained version provided); 600-net/2516-slope independent battery incl. 173 singular-Δ nets: 0 violations |
| (ii) Machine battery audit | **VERIFIED** (minor notes) | Enumeration is genuinely exhaustive (arc partition), not sampled; validations do what the log claims; 5 wording/precision catches |
| (iii) Amendment faithfulness | **FAITHFUL with 2 exceptions** (Catches AM1 draft-only, W1 folded) | Statuses correctly labeled; the folded text is cleaner than the source (drops the false iff); one over-general parenthetical carried in |
| (iv) Cohort §4 | **VERIFIED 4/4** | H dets {detW₂,0,0,0}; rand02 h=x₁ kill slope J, det −29/6 exact; rand11/25 row-sign arithmetic exact; plus two new observations (SMOKE-REC, D1) |

**Overall: ACCEPT.** Lemma F may promote to PROVEN (durable-note status) with
two mandatory dated proof-precision edits (A1, F1 — replacement texts below;
no claimed value changes). All catches are proof-precision or wording-level;
zero machine values in the record are wrong; zero verdicts change.

---

## CATCHES (prominent, in priority order)

### A1 — Lemma A's written proof has a gap (statement TRUE; repair required before promotion, since Lemma F's in-record proof cites Lemma A)

`H013-REPAIR-CASE-ANALYSIS.md` §3.1, lines 101–107. Two defects in the
written proof:

1. **"finitely many, covering ℝ²" is false.** The regions
   R(c,c') = {x ∈ c : G(x) ∈ c'} (c, c' OPEN pieces) cover
   ℝ² ∖ (walls(G) ∪ G⁻¹(walls(G))), not ℝ². Whenever some point maps onto
   a wall — generic, e.g. G(x) = (x₁,|x₂|) maps the x₂=0 line onto itself —
   points are missing from the cover.
2. **The degenerate interface is unhandled.** The remit's targeted edge:
   where a piece of G is CONSTANT (zero slope — possible for ReLU nets,
   all units dead: G ≡ c̄) and c̄ lies ON a wall of G, we have
   R(c, c') = ∅ for every open c', and a maximal affine piece Q of F can
   exist (F = G(c̄) constant on the whole piece, slope 0) that intersects
   NO full-dim R(c,c'). The written step "the slope equals the slope on
   any intersecting full-dim R" then has no R to appeal to. The
   CONCLUSION still holds — slope 0 = A_{c'}·A_c with A_c = 0 ∈ S(G) —
   but the proof as written does not establish it. (Why the
   affine-on-open-regions argument otherwise survives: for a
   NON-constant affine map, the preimage of a line lies in a line —
   measure zero, empty interior — so walls ∪ G⁻¹(walls) has empty
   interior and every open piece of F meets a full-dim R; the constant
   case is exactly the exception, and it is the positive-measure case
   the remit asked about.)

**Repair text (two sentences, to be dated into the record at Lemma A):**

> The R(c,c') cover ℝ² ∖ (walls(G) ∪ G⁻¹(walls(G))). If no piece of G is
> constant, G⁻¹(walls) is a finite union of segments (the preimage of a
> line under a non-constant affine map lies in a line), so the complement
> is open dense and every piece of F meets a full-dim R(c,c') and has
> slope A_{c'}A_c. If G is constant, ≡ c̄, on a piece P (slope A_P = 0 ∈
> S(G)) and c̄ lies on a wall, then F is constant on P (slope 0), and any
> piece of F meeting P has slope 0 = A_{c'}A_P for any c' — still a
> product of two slopes of G. ∎

Note for promotion mechanics: Lemma F does NOT actually need this repair —
see the self-contained proof under Lemma F below, which the orchestrator may
substitute; then Lemma A's promotion can be handled on its own track.

### F1 — the case analysis's "det J > 0 iff both composition factors are fully active" is false when Δ = 0

`H013-REPAIR-CASE-ANALYSIS.md` §3.6, lines 184–185. When Δ = 0, both
factors fully active still give det J = Δ² = 0, so "det J > 0 iff" fails
(the obstruction itself remains true-but-weaker: all piece slopes singular).
The correct statement: *if Δ ≠ 0, det J > 0 iff both factors are fully
active; if Δ = 0 every piece slope of G∘G is singular.* **Not carried into
the folded amendment** (its Lemma F text, hypotheses file lines 171–184, omits
the iff) — so this is a case-analysis-level correction only. This answers
the remit's "Δ = 0 case: is the conclusion then vacuous-but-true?" — the
conclusion det J ≥ 0 is TRUE and not merely vacuous: it is the substantive
statement that squares of singular-Δ width-2 nets have ALL piece slopes
singular; and the obstruction claim ("any F with a det < 0 piece slope is
not such a square") needs **no** nonempty-fully-active hypothesis — that
hypothesis is needed only when APPLYING the battery to a given net (to
exhibit the negative slope), not for the lemma.

### E1 — the L3 example is mislabeled "census-form"

`H013-REPAIR-CASE-ANALYSIS.md` §3.4, line 154: "G(x) = Ax + v·relu(x₁) … — a
census-form one-hidden-layer net (pieces split by sign x₁, slopes A and
B = A+ve₁ᵀ)". **False.** Census form (the lane's own §1 vocabulary, lines
22–25) is W₁ = I, width 2; its slope pairs are W₂D, i.e. differ by zeroing
whole columns of W₂, and its pieces are split by BOTH coordinates' sign
lines. Here A and B = A + ve₁ᵀ are both rank 2 (det 1), but a width-2
one-hidden-layer net has at most ONE rank-2 slope (W₂W₁, when both
factors nonsingular); every other activity pattern has rank ≤ 1. Also, the
parenthetical "pieces split by sign x₁" contradicts census form (which
splits by sign x₁ AND sign x₂). The example IS a genuine one-hidden-layer
ReLU map of width 4 — G(x) = (A[:,0]+v)·relu(x₁) − A[:,0]·relu(−x₁) +
A[:,1]·relu(x₂) − A[:,1]·relu(−x₂), W₁ rows (1,0),(−1,0),(0,1),(0,−1) —
which I machine-verified equals the two-piece map on a 49-point exact grid
(Scratch §E; the lane's L3 machine check used only the abstract two-piece
evaluator, so the lane never tested any ReLU realization of this G).
Lemma E needs none of this (it is about general PWL G), so the lemma is
unaffected; the label is wrong and, left uncorrected, invites an
in-family claim the example cannot support.

### W1 — the folded amendment's "W₂ alone never appears" is false as a general claim

`hypotheses/H013-iterative-root-factorization.md`, lines 228–231: "W₂ is a
far slope of NO lift (lift slopes are W₃D₂W₂D₁ — W₂ alone never appears)".
As a **cohort** fact (the 9 subsample combos) it is machine-checked and I
reproduced it (Scratch §L: W₂ ∉ far slopes on all 9). As a **general**
claim — which the parenthetical states as a mathematical reason — it is
FALSE, with a runnable counterexample: any net with **outw = (1, 0)** lifted
with **h = x₂** has W₃ = I, hence all-active far slope W₃W₂ = W₂ itself. I
machine-realized this counterexample on rand02's W₂ (outw set by hand):
J = W₂ realized and two-point-validated at pattern ((1,1),(1,1)), with
det(W₃)det(W₂) = −29/9 < 0 — i.e. for such a net the smoke's det test
would be the *right* matrix after all. Fix: scope the sentence to the
cohort ("on the subsample's 9 (net, lift) combinations, machine-checked"),
or add "(unless W₃ = I, i.e. outw = (1,0) with h = x₂)". The adjacent
conclusion (smoke's test does not obstruct the cohort lifts) stands.

### AM1 — AMENDMENT-DRAFT.md mis-attributes a two-hidden-layer fact to Lemma F (draft only; NOT carried into the folded amendment)

`AMENDMENT-DRAFT.md`, lines 139–140: "The correctly-typed census (per Lemma
F, every lift far slope has det ∈ {0, det(W₃)·det(W₂)})". Lemma F is a
statement about squares of one-hidden-layer width-2 nets; the quoted fact
is direct determinant multiplicativity about the two-hidden-layer lift
itself (as the case analysis correctly says at §4.2, line 239–241: "same
multiplicativity"). This is exactly the wording the remit warned about —
the one place in the record where a reader could take Lemma F to cover the
[2,2,2,2] case. The folded amendment does NOT contain it (verified:
hypotheses file §4 attributes lift slopes correctly). Fix in the scratch
draft or leave with this report's note (the draft is superseded by the
folded layer).

### SMOKE-REC (new observation) — the smoke's recorded 1×2 "far-field slopes" are unrealized for rand11/rand25

`audits/scratch-w2-smoke/w2_smoke.py` lines 488–490 compute
`far_field_slope_A_1x2` as outw·W₂ ALGEBRAICALLY (the all-active row), with
no realization check; the smoke report (§2, lines 151–152) presents the
three values as "the far-field slope … recorded exactly". I machine-verify
(the Scratch §L checks): outw·W₂ equals the smoke record on all three nets;
it is a REALIZED far slope of f only for rand02 (fully-active region
nonempty); for rand11 and rand25 the lane's own C3 emptiness proofs make
the all-active row UNREALIZABLE — the recorded "far-field slopes" for those
two nets are fictitious (true far rows are different). Nothing registered
rests on it (the smoke's leg (b) was already adjudged ill-typed and
superseded), but the repair lane's record never flags this, and the smoke
report line remains misleading. Recommend a dated note at the smoke report.

### D1 — the §1 "far cone" definition admits cones the enumeration does not cover (definitional precision; no verdict affected)

`H013-REPAIR-CASE-ANALYSIS.md` §1, lines 17–18: "a far cone is an unbounded
2D region on which F is affine". Under this LITERAL definition, unbounded
2D regions with a 1D (ray) recession cone also qualify — and the arc
enumeration (the lane's and mine) does not cover them. Concrete instance
(my Scratch §L): the rand11 h=x₁ lift is constant (slope 0, det 0) on the
unbounded strip {x₁ < −1/3, −1/3 < x₂ < 13/6} — a "far cone" literally, with
far slope J = 0 that appears in NO census (the lane's JSON census for
rand11/x₁ has 5 patterns; the strip's pattern ((0,1),(0,0)) is absent).
So the claims "COMPLETE enumeration" (§1, line 41) and "all realized lift
far slopes enumerated exactly" (§4.2, line 251) are true only under the
intended reading — far cones with 2D recession cones (constant pattern on
an open arc of directions). **No verdict is affected**: slope determinants
are pattern-determined (det ∈ {0, detW₃detW₂} for ANY realized pattern,
strip or not), so (a) no negative-det slope can hide in a missed strip for
these nets, and (b) the kill logic is piece-level anyway (see S2). Fix:
add "(equivalently: an unbounded region whose recession cone is 2D; the
enumeration covers exactly these)" or a dated note at §1.

---

## (i) LEMMAS A–F, one by one (re-derived from scratch, then compared)

### Lemma A — VERIFIED statement; written proof gapped (A1 above)

My derivation, before reading comparison: let P_i be the open arrangement
cells of G, G = A_i x + t_i on P_i. R_{ij} = P_i ∩ (A_i x + t_i)⁻¹(P_j) are
open convex polyhedra; on R_{ij}, F = G∘G is affine with slope A_jA_i. The
union of the R_{ij} is ℝ² ∖ (walls ∪ G⁻¹(walls)). Case 1: no piece of G is
constant ⇒ the removed set is a finite union of segments (preimage of a
line under a non-constant affine map ⊆ a line) ⇒ empty interior ⇒ every
open piece Q of F meets some R_{ij} in an open set, and since F is affine
on Q and on that open set, slope(Q) = A_jA_i. Case 2 (the remit's
degenerate interface): G ≡ c̄ on piece P (A_P = 0 ∈ S(G)), c̄ possibly on a
wall. Then F ≡ G(c̄) is CONSTANT on P (slope 0); any maximal piece Q of F
meeting P has slope 0 = A_{c'}·A_P — a product of two slopes of G. Every
far slope is a piece slope (a far cone's slope is attained on its open
2D interior), hence also a product. ∎ — This matches the lane's
conclusion; the lane's written proof covers Case 1 sloppily (false cover
claim) and Case 2 not at all (A1).

### Lemma B — VERIFIED

det(A_{c'}A_c) = det A_{c'} · det A_c ≥ 0; contrapositive: a negative
product forces both factors nonzero of opposite signs. Trivial from A; no
issues. Machine corroboration independently reproduced (Scratch §B: my
evaluation-based census of G = (x₁, x₂+|x₁|) gives exactly {(+,+), (−,−)},
dets {1,1}, matching the lane's L2; the crossing-with-nonnegative case is
my §E, matching L3).

### Lemma C — VERIFIED (conditional; the square-root machinery is correctly characterized)

Statement: if both composition factors are the SAME piece of G (the
parenthetical "(both factors the same piece)" pins the intent; the
preceding sentence's "G maps that piece's far part back into the same
region" is convoluted and could be tightened, but the hypothesis is about
G and correctly declared non-derivable-from-F), then J = A², det J ≥ 0, and
over ℚ J must pass the rational-square-root test. Chain rule — sound.

The remit's question — is the ℚ 2×2 canonical-form test correctly
characterized? — I re-derived the characterization from first principles
independent of both implementations: for nonscalar M ∈ ℚ^{2×2}, any square
root X commutes with M = X², so X ∈ ℚ[M] (centralizer of a nonscalar 2×2
matrix); writing X = xM + yI and using Cayley–Hamilton gives y² = x²·det M
and x²(tr M + 2s) = 1 with s² = det M (either sign of s); det M = 0 forces
y = 0 and x²·tr M = 1; tr M = det M = 0 (nilpotent nonscalar) has no root
(since X⁴ = 0 ⇒ X nilpotent ⇒ X² = 0 ≠ M). Scalar λI ≠ 0 always has the
root [[0,λ],[1,0]] (the derogatory case — roots need not lie in ℚ[M]);
0 has root 0. **The smoke's `sqrt2x2` (`w2_smoke.py` lines 409–452)
implements exactly this characterization, correctly** — I wrote a fresh
implementation from my derivation and cross-checked: 8 adversarial hand
cases (incl. diag(2,8)→no; [[2,1],[1,1]]→yes with root [[1,1],[1,0]],
which I verified squares; scalar −I→yes) plus 5000 random rational
matrices: 5008/5008 agreement, every positive verdict verified by
constructing X and checking X² = M (163 constructed roots squared).
My own exploration initially produced an arithmetic slip (I evaluated
1/(t−2s) as 1/5 instead of 1/1 on [[2,1],[1,1]]); re-derivation caught it,
and the case becomes a positive test in my battery — the characterization
is genuinely sound.

### Lemma D — VERIFIED

relu(t)+relu(−t) = |t| and relu(t)−relu(−t) = t: both checked by hand; the
width-4 realization W₁ rows (1,0),(−1,0),(0,1),(0,−1), b = 0, W₂ rows
(1,−1,0,0),(0,0,1,1), c = 0 gives G(x) = (relu x₁ − relu(−x₁), relu x₂ +
relu(−x₂)) = (x₁, |x₂|) EXACTLY (an identity, not just on-grid; I also
machine-confirmed on a 49-point exact grid). G∘G = G is then exact
idempotence (||x₂|| = |x₂|); machine-confirmed. Far census: v₂ > 0 ⇒
J = I (det 1); v₂ < 0 ⇒ inner piece c₁ = '−', G(x) = (x₁, −x₂) has second
coordinate > 0 ⇒ c₂ = '+', J = A₊A₋ = diag(1,−1), det −1 — a GENUINE
crossing; my evaluation-based census reproduces {I, diag(1,−1)} with the
crossing verified at the far point (x₂ < 0, G(x)₂ > 0). The lane's L1
claims match exactly.

### Lemma E — VERIFIED (Catch E1 on the example's label)

tr(A₂A₁) = tr(A₁A₂) (cyclic); det equal by multiplicativity — sound as
stated, conditional on the 2-cycle hypothesis (about G, as declared). The
example: A = [[0,1],[−1,0]] (det 1), B = A + ve₁ᵀ = [[−2,1],[−1,0]]
(det 1). Hand-computed: B² = [[3,−2],[2,−1]], AB = [[−1,0],[2,−1]],
BA = [[−1,−2],[0,−1]], A² = [[−1,0],[0,−1]]; tr(AB) = tr(BA) = −2; all
dets 1; the far census of the two-piece square is exactly {BB, AB, BA, AA}
with both crossings realized — every one of these values matches the lane's
L3 log line byte-for-byte, and my independent census machine-reproduces it
with per-slope two-point validation (Scratch §E). E1 (the "census-form"
mislabel) is the only defect; the example is width-4-realizable, which I
machine-verified (the lane did not).

### Lemma F — VERIFIED; ACCEPTED for promotion (the promotion candidate)

**My proof (re-derived, self-contained — does not need Lemma A):** For
G(x) = W₂relu(W₁x+b₁)+c, W₁, W₂ ∈ ℚ^{2×2}: on any region of constant inner
activity pattern D₁ ∈ {0,1}², G(x) = W₂D₁(W₁x+b₁)+c is affine. The outer
preactivation W₁G(x)+b₁ = (W₁W₂D₁W₁)x + const is then affine in x; on any
region of constant outer pattern D₂ ∈ {0,1}² — with the convention that an
identically-zero outer preact has relu ≡ 0, consistent with either bit —
G∘G is affine with slope W₂D₂W₁W₂D₁W₁, and

  det = det W₂·det D₂·det W₁·det W₂·det D₁·det W₁ = Δ²·(d₁d₁'d₂d₂') ∈ {0, Δ²},

Δ = det W₁ det W₂ (multiplicativity of det — valid for singular W₁, W₂
verbatim). The combined inner+outer arrangement has finitely many lines;
every maximal affine piece of G∘G intersects some constant-(D₁,D₂) open
region (the degenerate constant-piece case is a constant-D₁ region — the
all-dead cell — and is covered by the same formula with D₁ = 0), so EVERY
piece slope of G∘G has det ∈ {0, Δ²} ≥ 0. Hence any PWL F: ℝ²→ℝ² with a
piece slope of det < 0 is not the square of any width-2 one-hidden-layer
ReLU net. ∎ This is the lane's proof modulo (a) the citation of Lemma A
(replaceable by this direct argument, which handles the degenerate case
uniformly) and (b) the F1 iff slip. **The lane's conclusion is correct.**

**Scope-edge answers required by the remit:**

- *Singular W₁/W₂:* verified — det multiplicativity is unconditional; Δ = 0
  ⇒ every piece slope of G∘G is singular; the conclusion is substantive
  (not vacuous), and the obstruction needs no fully-active hypothesis.
- *"The all-active far cone is always realized" (§4.1, line 226):* verified
  — for H(x) = W₂relu(x+b₁)+b₂ the all-active region {x + b₁ > 0} is a
  translated open quadrant: nonempty, unbounded, 2D recession cone, for
  EVERY b₁ ∈ ℚ². H's four activity regions are exactly the four
  translated quadrants, all realized, so H's far dets are exactly
  {det W₂, 0, 0, 0} — machine-confirmed on all three nets with per-quadrant
  two-point validation (Scratch §H).
- *One-hidden-layer necessity / two-hidden-layer consistency:* Lemma F is
  applied ONLY to one-hidden-layer G throughout the record — verified at
  every occurrence (case analysis §3.6, §4.1–4.3; folded amendment §2/§4;
  the lift-slope fact is correctly attributed to "same multiplicativity" in
  the case analysis §4.2). The one place with a two-hidden-layer wording
  risk is the draft's "per Lemma F" (AM1) — draft-only. Note, however,
  that the one-hidden-layer hypothesis is SUFFICIENT but NOT NECESSARY:
  see Strengthening S1.

**Independent machine corroboration (beyond the orchestrator's re-run):**
my fresh battery — 600 width-2 nets, NEW seed, zero entries allowed
everywhere plus targeted singular rows (173/600 nets have Δ = 0, closing
the sampling gap I note in the battery audit below), plus a constructed
degenerate instance whose all-dead cell maps ONTO a wall (the Lemma-A
degenerate case realized in-family: all far dets ∈ {0, Δ²}, the all-dead
pattern present with J = 0, F constant at the all-dead point) —
**2516 validated far slopes, 0 violations of det ∈ {0, Δ²}**; arc census
vs evaluation-based sweep agree on 40/40 cross-checked nets with
per-instance coverage certificates (Scratch §F2).

### Strengthenings discovered by this audit (non-blocking; free for the orchestrator to register)

**S1 — Lemma F extends to ANY all-square-layer width-2 architecture (any
depth).** One-line proof: every piece slope of a width-2 depth-L ReLU net
is W_L D_{L−1} … W₂ D₁ W₁ with all W_i ∈ ℚ^{2×2} and D_i 0/1 diagonals, so
its determinant is (∏ det W_i)·(activity bits) ∈ {0, ∏ det W_i} — ONE sign
class — and products of two such (Lemma A / direct composition) give
{0, (∏ det W_i)²}. The width-2 (square layers), not the depth, is what
closes the Cauchy–Binet loophole. Corroborated: 60 random depth-2 census
nets, 155 validated far slopes of G′∘G′, 0 violations of det ∈ {0, Π²}
(Scratch, ad-hoc probe; the first probe run had my own boundary-direction
sampling bug — 7 spurious "violations" all traced to two-point differences
straddling kinks, e.g. 10125/7 = 2025·(5/7) with the offset leaking in;
fixed by the pattern-constancy discipline, honest history recorded).
Consequences: the H-kill (3/3) and the rand02 h=x₁ lift-kill ALSO exclude
census-form [2,2,2,2] factors, not just one-hidden-layer ones — the kills
are stronger than claimed.

**S2 — the Tier-1 lift kill is exactly decidable at the piece level by C3
alone.** For a census-form lift, det < 0 piece slopes exist ⟺
det(W₃)det(W₂) < 0 AND the fully-active region {u > 0 : W₂u+b₂ > 0} is
nonempty (a nonempty region is OPEN — strict inequalities — and on it the
lift is affine with slope W₃W₂, det = det W₃ det W₂; conversely a negative
piece slope must be the all-active pattern). No far realization is needed
for the kill; the far census realizes it automatically when the region's
recession cone is 2D (as for rand02: the region contains u₀ + t(1,1),
t ≥ 0, since W₂(1,1)ᵀ = (2/3, 13/6) > 0). This SIMPLIFIES the registered
28-net battery design (queue item 2): the feasibility decision (C3-style,
exact 2D strict LP) plus the det sign IS the Tier-1 verdict, and it fires
MORE often than the far-based test (a net with det product < 0 and a
bounded-but-nonempty fully-active region kills at the piece level even
though its far census is all-zero). For the current subsample no verdict
changes: rand02 h=x₂/x₁+x₂ have det product > 0 (no negative piece slope
possible at all); rand11/rand25 have every CELL slope singular (the row
proof — verified on the exact parameters: rand11 W₂ row 0 = (−4/3, −2/3),
b₂₀ = −4/3; rand25 W₂ row 1 = (−3/2, −1/6), b₂₁ = −1/6; all ≤ 0 with
strictly negative bias ⇒ the layer-2 unit is dead at EVERY x, since
relu(x+b₁) ≥ 0 always ⇒ d₂₀ = 0 (resp. d₂₁) in every slope ⇒ det = 0) —
so all 8 "inconclusive" verdicts are correct at the piece level, not
merely at the far level.

---

## (ii) MACHINE BATTERY AUDIT — `h013_repair_checks.py`, line by line

**Does the code check what the log claims? Yes.** Specifics:

- **How are the 1807 "validated far slopes" validated?** Per net
  (`far_slopes_square_of_widthk` → `validate_far_slopes_square_widthk`,
  lines 315–410): each enumerated (d₁,d₂) pattern's slope J is confirmed
  by an exact two-point difference at an exact far point (T = 10⁷, offsets
  3/7, 5/7 — lines 389–409), with the pattern's preactivation signs
  confirmed AT that point by direct evaluation (lines 390–399); a pattern
  with no found far point raises loudly (line 403 — no silent skips);
  `ok == n` is asserted per net (line 631). 1807 is the summed census count
  over the 400 nets; the log's per-net accumulation matches. Minor note:
  the lane's validator does NOT re-confirm the pattern at x+e₁/x+e₂ (the
  two-point segment endpoints) — my validator does, and is therefore
  slightly stronger (bits equal at both endpoints of an affine preact ⇒
  constant on the segment ⇒ affinity rigorous); a false pass of the lane's
  check would require an exact slope coincidence across a within-distance-1
  pattern change at distance 10⁷ — a measure-zero degeneracy that would in
  practice fail loudly. Precision remark only.
- **Is the far-cone enumeration exhaustive or sampled?** EXHAUSTIVE — no
  sampling in the census itself: the boundary set is a complete SUPERSET
  (rows of W₁ + rows of W₁W₂D₁W₁ over ALL 2^k inner patterns — lines 350–
  356; spurious lines only refine, never hide — and I verified the
  leading-coefficient/constant algebra, including the silence-channel
  const term at lines 339–340, independently); the direction circle is
  partitioned at the exact rational boundary directions and ONE strictly
  interior test direction per arc is taken (lines 144–173, 358–363). The
  case analysis's claim "COMPLETE enumeration — no sampling" (§1, line 41)
  is TRUE under the intended recession-2D reading — modulo D1 (strip
  cones under the literal definition) and one subtlety I verified sound:
  `resolve_activity` is passed const = b₂[j] (line 228) where the true far
  constant is (W₂D₁b₁)_j + b₂_j — correct exactly because it is used only
  when the row is identically zero, whereupon the b₁-term vanishes.
  Fragile-but-correct; worth a comment.
- **Sampled checks described as sampled?** Yes — the three sampled parts
  are honestly labeled: the far-point search grids (validation witnesses,
  not census), the C3 witness grid (a positive-finder: finding a witness
  proves nonemptiness; emptiness is never inferred from the grid — the
  hand rule fires or the instance is flagged "UNRESOLVED (flag for
  prereg)", lines 762–764 — good discipline), and the L4/L5 random draws
  (corroboration, labeled as such). **No sampled check is described as
  exhaustive — no catch here.**
- **L5 "validation 1/1" — what was validated:** exactly the witness's ONE
  negative-det far slope — sign confirmation at an exact far point +
  two-point difference identity for J (lines 664–671); the witness's other
  census slopes were not validated (fine for the purpose; the log does not
  claim more). I independently recomputed the witness from the log's
  matrices: my evaluation-based census finds the negative pattern
  ((0,1,1),(1,1,0)) with det = −192, validated, and my census agrees with
  my arc enumeration with a coverage certificate (Scratch §F1).
- **Minor code findings (non-blocking):** (a) L4's zero-suppression
  `F(randint(-3,3)) or F(1)` (lines 621–623) never samples a zero in the
  FIRST column of W₁/W₂ — singular nets are covered only via proportional
  rows; my battery closes this gap (173/600 singular-Δ nets, 0
  violations). (b) Dead code at line 134 (`g = ... or 1` immediately
  overwritten). (c) The S1 self-test docstring (lines 472–473) is WRONG:
  net0's F is (2relu(x₁), 3relu(x₂)), NOT "relu(relu(x)) = relu(x)", and
  its listed far slopes "{I, diag(1,0), diag(0,1)}" are wrong (actual:
  {diag(2,3), diag(2,0), diag(0,3), 0}); the load-bearing parts (pattern
  expectation and J-validation against the true evaluator) are correct —
  cosmetic. (d) Timing quotes drift across the record: 6.7 s (case
  analysis line 8) vs 7.07 s (its own log line 48) vs 6.99 s (orchestrator
  header) — cosmetic. (e) I verified the second self-test's hand-computed
  census (net1) completely by hand (all four patterns incl. the
  forced-activity resolutions d₂ = (1,1), (1,1), (0,1), (0,1)) — correct.

---

## (iii) AMENDMENT FAITHFULNESS — folded layer vs the case analysis

The folded layer (`hypotheses/H013-iterative-root-factorization.md`,
lines 108–235) is **faithful with two exceptions**:

1. **W1 (carried in):** the over-general "W₂ alone never appears"
   parenthetical (lines 228–231) — see Catch W1.
2. **AM1 (NOT carried — to the folder's credit):** the draft's "per Lemma
   F" mis-attribution is absent from the folded text, which correctly
   states "lift slopes are W₃D₂W₂D₁" without a Lemma-F attribution.

Positives verified: the folded Lemma F text omits the case analysis's
false Δ=0 iff (F1) — an improvement; statuses are correctly labeled
("Proof statuses below remain PROVEN-locally / machine-evidenced until the
λ84 second hand verifies them", lines 119–120); §4 is correctly scoped as
a subsample ("machine-evidenced, subsample rand02/11/25", line 218); the
H-kill is correctly stated UNCONDITIONALLY with the correct history
("stronger than the smoke's square-root framing, which was the same-cone
Lemma C reading", lines 226–227); the orchestrator review header (lines
108–122) accurately describes the re-verification it performed; the odd-W
demotion is recorded as ACCEPTED (lines 120–122); the lift tally 1/8 and
the cohort phrasing match the machine record. No strengthening of claims
was detected anywhere in the fold.

---

## (iv) COHORT §4 — independent re-derivation (frozen LCG loader, exact Fractions)

All numbers below reproduced by my own evaluation-based censuses (Scratch
§P1–§L; every far slope validated with the stronger endpoint-checked
two-point discipline; every sweep instance carries an arc-coverage
certificate):

- **Params (first-hand):** rand02/11/25 reloaded via
  `exp-028 run_fc1.py::random_net`; W₂, b₁, b₂, outw byte-match the smoke's
  recorded JSON params on all three nets (a triangulation the lane also
  performed; mine is independent). det W₂ = −29/9, −8/9, −37/18 — all
  < 0, matching the smoke and the lane. The three det(W₃) values per net
  are mutually consistent with a single (o₀, o₁) = outw (I verified:
  detW₃(x₁) = −o₁, detW₃(x₂) = o₀, detW₃(x₁+x₂) = o₀−o₁ on all three
  nets) and match the lane's JSON.
- **H far dets {det W₂, 0, 0, 0} on all three:** CONFIRMED — the four
  translated-quadrant slopes W₂D₁ all realized and validated; matches the
  lane's JSON and log.
- **rand02 h = x₁ REALIZED negative-det far slope:** CONFIRMED — exactly
  one negative-det far pattern, the all-active ((1,1),(1,1)), with
  J = [[−11/12, −119/36], [−1, 5/3]], det = −29/6, matching the lane's
  JSON byte-for-byte; row 0 of J = outw·W₂ = (−11/12, −119/36) = the
  smoke's recorded rand02 far-field row (realized, since rand02's
  fully-active region is nonempty). rand02 h = x₂ realizes det 319/54 and
  h = x₁+x₂ realizes 29/27 (both positive) — matches.
- **rand11/rand25 empty-fully-active proofs:** CONFIRMED on the exact
  parameters — rand11 W₂ row 0 = (−4/3, −2/3), b₂₀ = −4/3; rand25 W₂
  row 1 = (−3/2, −1/6), b₂₁ = −1/6; in each case all row entries ≤ 0 and
  the bias < 0, so (W₂u+b₂)_r < 0 for all u ≥ 0 (strictly negative bias
  term): the fully-active region is empty. The quotes in the case analysis
  table (§4.2, lines 248–249) are exact. The stronger claim (every CELL
  slope of every lift singular, hence inconclusive at every level for
  every linear lift) is sound (the dead unit has d-bit 0 in every slope;
  see S2). rand02's witness u = (1/6, 19/3) verified strictly feasible.
- **Census agreement:** my two independent censuses (arc + sweep) agree
  with each other AND with the lane's JSON census (pattern keys AND slope
  matrices AND dets) on all 9 (net, lift) combos; W₂ is a far slope of no
  lift on all 9 (empirical claim reproduced).

---

## Honest disclosure of this auditor's own process

My battery's first run had four defects, all found and fixed before any
verdict: exploratory syntax garbage from the drafting pass (compile-caught);
a bits-tuple unpacking mismatch in the H section; a %–format slip; and —
the substantive one — my sweep initially sampled directions LYING ON
boundary lines, where the far point's pattern is determined by the offset,
not the direction, producing spurious non-cone patterns (this is what
surfaced D1's strip example). The final battery is 161 checks / 0 FAIL /
5.07 s; the two probe re-runs for W1's counterexample and S1's
corroboration are preserved in this report's transcript (the S1 probe's
bugged first output — 7 spurious violations, offset-contaminated — is
described above rather than deleted).

## Disposition requested of the orchestrator

1. **Lemma F: ACCEPT for promotion to PROVEN** with two mandatory dated
   edits (no value changes): fold the A1 repair text into Lemma A (or
   replace Lemma F's Lemma-A citation with the direct self-contained proof
   reproduced above), and correct the §3.6 iff per F1. With those edits the
   M012-style durable record for Lemma F may proceed; I recommend its scope
   line cite the width-2 all-square-layer form (S1) since the proof is
   depth-agnostic and it makes the record stronger, but this is the
   orchestrator's call.
2. Date the E1 correction (L3 example is width-4-realizable, not
   census-form) into the case analysis.
3. Date the W1 scoping fix into the folded amendment's §4 (one clause).
4. Date a note at the smoke report's §2 far-field-slope record
   (SMOKE-REC): the recorded 1×2 rows are the algebraic all-active rows,
   unrealized for rand11/rand25.
5. Consider dating the D1 definitional qualifier at §1 of the case
   analysis (recursion-2D reading of "far cone").
6. Battery-design note for the registered 28-net run (S2): the Tier-1
   kill is exactly det(W₃)det(W₂) < 0 ∧ fully-active region nonempty
   (piece level; the C3-style feasibility decision suffices — the far
   census is optional corroboration). This strengthens the planned
   battery's power at zero cost.

Non-blocking observations are recorded above (validation semantics,
const-subtlety, L4 zero-suppression, dead code, self-test docstring,
timing drift). No outstanding blocker. **Verdict: ACCEPT.**

**[DATED NOTE 2026-11-21 (the exp-052 freeze review, D10 — caught by
the H013 prereg-drafter lane; adjudicated by the orchestrator after
first-hand verification against the frozen loader): this report's S2
corroboration text renders rand02's W₂(1,1)ᵀ as "(2/3, 13/6)";
the true value on the recorded params (W₂ = [[−1, 5/3],[11/ 6, 1/6]],
row sums 2/3 and 11/6 + 1/6 = 2) is **(2/3, 2)**. Cosmetic — both
readings are strictly positive, so the "positive components ⇒
recession direction (1,1)" conclusion is unaffected; no verdict,
machine value, or certificate changes. The first-hand verification
probe (loader-computed params) is recorded in the exp-052 freeze
layer.]**
