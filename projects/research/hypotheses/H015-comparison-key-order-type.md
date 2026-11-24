# H015 — The comparison key: a net as its induced order type on a canonical anchor set

Status: **ANSWERED-AT-SCOPE (M branch)** — the exp-051 census landed
and was adjudicated (λ87 ACCEPT, D019, 2026-11-21); see the dated
results layer at the tail. Exploratory per GOAL.md §18 before the
census; §29 re-audit still gates any FINDING-level claim.
PROMOTED at the orchestrator's wave-2 adversarial filter,
2026-11-21 — at PRIORITY 4, the wave's longest shot
(audits/creative-wave2-2026-11-21.md §W2-C; first-hand read; the §29
scan below is worker-grade and PROVISIONAL — re-audit before any
FINDING-level claim, rules 15–17).
Provenance: creative worker wave 2 (user-directive §28 quota).
Family: **combinatorial / information-theoretic** (order structure).

## Central insight

Fix a canonical finite rational anchor set A on the certified box
(canonicality from the box, not the net). Represent f by its induced
total preorder ⪯_f on A: x ⪯ y ⟺ f(x) ≤ f(y), exact Fractions. The
object is finite, lossless BY CONSTRUCTION for its query class
(threshold/comparison queries, which-input-wins, anchor-level
counterfactual ordering, monotonicity violations), and
function-identity-invariant. Human-facing object: a ranking, not a
region complex.

## Measurable-benefit claim + scope

Interpretability at cohort/small-net scale + a storage question with
a clean falsifier: does the canonically encoded order key (sorted
ranks + tie structure) cost fewer bytes than bytes_region, and does
it separate the cohort as sharply as func_key? The losslessness
claim is DEFINITIONAL for the anchor query class and must be scoped
honestly — NOT lossless for the function (grid-coarsening trap
analogous to E-028-d; must be flagged in any prereg).

## Cheapest falsifiable probe (seconds-scale)

Extract exact order keys for all 28 nets on the shared grid:
(a) pairwise separation matrix vs the func_key separation;
(b) canonical byte encoding vs bytes_region/bytes_dag; (c)
compressibility (rank-vector entropy — reuses the exp-039/exp-043
byte-model tooling). Both bad outcomes kill: keys fail to separate
(distinct functions, one order type) OR separate but cost more than
the region form. One-line killer: "the order key is both lossier
AND bigger."

## §29 scan (worker-grade, PROVISIONAL — re-audit before claims)

- Goodman–Pollack order types (classical) — point configurations;
  DELTA: function-induced order on a fixed anchor set, not
  realizability of point orders.
- Bayes-sufficient representations (arXiv:2606.04045) — abstract
  ℓ-sufficiency theory; must be cited as the framing neighbor; our
  claim is a concrete exact finite object with byte accounting.
- Anchor Points benchmarking (EACL 2024) — compresses the benchmark;
  opposite direction.
- Ranking-by-classifier (naive Bayes ranking) — ranks inputs from
  scores; never the induced order as the stored representation.
Verdict: **scoped-novel at scan level** — no located work treats the
induced comparison order as a canonical representation object.

## Not a rehash

Not exact-region (no cells stored); not H005/H007/H010 (key entropy
≠ order structure); not H012 (identification cost, not a stored
object); not exp-024 (byte comparison only; the trained-scale
efficiency line stays dead).

## Honesty line

Fastest falsification: probe leg (a) + leg (b) both negative —
lossier AND bigger — then the object answers only threshold queries
worse than the region form and dies.

**[DATED SCAN AMENDMENT 2026-11-21 (wave-2 novelty re-auditor —
SCAN-AMEND, folded; report audits/novelty-reaudit-wave2-2026-11-21.md):**
(1) The "ranking-by-classifier (naive Bayes ranking)" citation
is not locatable as stated — re-anchored to the **Probability
Ranking Principle** (Maron & Spärck Jones lineage) as the
ranking-from-scores backdrop. (2) The Anchor Points citation
needs title/author verification at prereg time (worker's link
verified as an EACL 2024 paper; exact bibliographic form to be
pinned). No anticipation located; the verdict stands
scoped-novel at scan level, now re-audited.]

**[DATED SMOKE NOTE 2026-11-21 (W2 probe-smoke worker — EXPLORATORY;
report audits/scratch-w2-smoke/):** order keys on the 3-net
subsample differ pairwise as objects, BUT the grid-coarsening trap
is LIVE and quantified: on certified-box-scaled grids the key is
mostly a far-field ranking with massive ties (up to 59/81 anchors
in one value class). Any prereg must tie the anchor grid to KINK
STRUCTURE, not the box; the record stays at priority 4 (the
"lossier AND bigger" killer remains the live risk).]

**[DATED NOTE 2026-11-21 (the exp-051 freeze review, D7 / §13 item
2): no bytes_dag column exists in the frozen reps.py (read
first-hand at the freeze — bytes_region = 16*3*(#pieces+#walls) +
2^{#walls} + 8 and bytes_net = 16*net_params + 16 are the only
byte columns). This record's mention of bytes_dag is superseded:
exp-051 registers bytes_region primary + bytes_net secondary;
bytes_dag = N/A.]**

**[DATED RESULTS LAYER 2026-11-21 — exp-051 landed, λ87 ACCEPT
(D019): the M branch (MIXED) fired, and the record's own K
prediction ("lossier AND bigger") HALF-fired — bigger yes (every
net), lossier NO (ft_P = 0). The census (clean attempt-2 after the
registered attempt-1 write-crash repair + the orchestrator's
production-path strengthening; 15.0 s; 73/73 battery; 28/28 nets;
|A_K| = 368):

- **ft_P = 0** — the pure comparison key separates all 378
  certified-distinct pairs on A_K; ft_V = 0; and **ft_P(A_2) = 0
  with Δ = 0** — the plain 81-point integer grid separates all
  378 pairs too. **The kink-tied anchor design buys NOTHING
  cross-net at this scope** (within-net ties are real but
  irrelevant: max multiplicity 71 on A_2, 59 on A_1).
- **b = 0/28** — bytes_V(A_K) 909–3865 vs bytes_region 304–904:
  the key is 1.86×–7.55× BIGGER for every net (605-byte minimum
  gap per λ87). The storage leg is DEAD at scope.
- Registered cross-instrument note (the same frozen cohort):
  H014's moment fingerprint separated the same 378 pairs with
  ONE rational per net at 25–33 bytes (11×–36× CHEAPER than
  bytes_region); this key achieves the same separating power at
  909–3865 bytes. At cohort scope the moment fingerprint
  DOMINATES the comparison key on both legs.

Honest landing: the anchor-order-type paradigm is a VALID but
VERBOSE distinction instrument whose anchor-set sophistication is
unjustified at this scope — a scoped NEGATIVE for the
representation candidate. λ87's catches are pinned in the prereg's
§15 (func_key ⟸ direction — from the λ78 FG-P1 adjudication) and
§16 (the D3 order-witness lemma false in general, fail-loud,
non-firing; the K∩D D-first pin) erratum layers. Scope caveats
bind: one frozen cohort; pinned encodings; §29 re-audit gates any
FINDING-level claim.]**
