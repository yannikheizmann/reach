# M005/EXP-016 — Claim-A v3 scoping note: the COMPLETED escape classification

Dated: 2026-11-19 (this window, immediately after erratum E-4 /
finding 107 — commit baa5ba1; written while the block-algebra
framework is fresh in context, per the probe-53 scoping-first
pattern). Status: SCOPING (no registration yet; the design draft
is the next artifact). Second hand (λ58) on E-4 IN FLIGHT at
writing.

## 0. The target

**Theorem (Claim-A v3, the completed escape classification —
target statement).** In the fully-cutting minimal class ([2,2,2,1],
W1 = I, both level-1 units cutting the closed box B, arbitrary
level-2 weights/biases, arbitrary output weights, closed
convention, both certificate levels): every self-pair tuple
(ε₁, ε₂, π₁, π₂) with ε₂ ≠ 0 that passes T1+T2 belongs to one of
the escape families:

  (E-i) BLOOM: some flipped row's masked form vanishes
        identically on every parent (c_j = 0 and w_j = 0 — note:
        at the all-inactive parent EVERY row's form is c_j, so a
        row blooming at (0,0) needs c_j = 0, and blooming
        EVERYWHERE needs the row to read no live u);
  (E-ii) DUPLICATE: the flipped bits are π₂-compensated by
        proportional masked forms (a duplicate/anti-duplicate
        group);
  (E-iii) D1-PATTERN COMPOUND: bloom at some parents +
        forced-with-segment at the others, T2-passage via the
        mixed-parent swap; T3-killed unless the terminal is
        constant (E-3);
  (E-iv) ANTI-SIGNED STRICTLY-FORCED PAIR: both rows strictly
        one-signed at every parent with c₁c₂ < 0 (E-4; T3
        trivially passes for σ = id — a FULL transport with
        non-constant f);
  (E-v) TERMINAL-CONSTANT degeneracies (D5-type).

Plus the standing corollary: the PURE fourth mechanism (an
output-dead row that is a genuine interior cutter at EVERY
feasible parent, with a T1+T2-admissible flip) is IMPOSSIBLE —
trivially, because at the all-inactive parent every row's masked
form is the constant c_j (forced or blooming, never a cut).

OPEN (the unit's real content): is (E-i)–(E-v) COMPLETE? The
known misses of past searches (C1–C5 missed (E-iv)) demand a
SYSTEMATIC case analysis, not another grid.

## 1. The certificate semantics (pinned this window — the
## framework every lemma below is stated in)

- structure(net) (exp-015, verbatim): dims1[s] = dim of the
  closed parent region R_s ∩ B; paths[(s,t)] = dim of the closed
  joint region; terms[(s,t)] = state_key of the OUTPUT's masked
  affine form (matrix + bias) at (s,t), defined on FD joints.
- transports(A,B,level) admissible tuple (ε₁,ε₂,π₁,π₂) ⟺
  T1: dims1(s) = dims1(σ(s)) ∀s; T2: paths(s,t) =
  paths(σ(s), τ(t)) ∀(s,t) [full level; FD image-set version at
  fd level]; T3: terms(s,t) = terms(σ(s), τ(t)) on FD joints —
  where σ(s) = π₁(ε₁⊕s), τ(t) = π₂(ε₂⊕t) are AFFINE maps of the
  parent/bit cubes.
- **Self-flip admissibility = table invariance under (σ, τ).**
  T1 is VACUOUS in this class (all dims1 = 2 ⟹ every (ε₁,π₁)
  passes: σ ranges over all 8 affine maps of F₂²). The ε₂ ≠ 0
  condition lives entirely in T2+T3.
- The FD terminal form at (s,t) = Σ_k t_k v_k m_{k,s} + b_out
  (m_{k,s} = row k's masked form at s): an output-dead row (v_j =
  0) is TERMINAL-INVARIANT as a single bit; a live row's bit
  shifts the form by v_j·m_{j,s}.

## 2. The class's block taxonomy (the proof skeleton)

At parent s the masked form of row j is
  m_{j,s} = s₁w_{j1}(x₁+β₁) + s₂w_{j2}(x₂+β₂) + c_j,
and R_s is the closed sub-box of B cut by the two axis-aligned
u-lines:

- **B₀₀ (the all-inactive parent):** every row's form is the
  CONSTANT c_j. Block values ∈ {2, None}; the 2-set is the
  affine subcube T₀ = {t : t_k agrees with sign(c_k)} ⊕
  span{e_k : c_k = 0}.
- **Mixed parents (1,0)/(0,1):** every row's form is affine in
  ONE coordinate (x₁ resp. x₂). Block values ∈ {2, 1, None}
  (interval arithmetic in the single coordinate; dim-1 slots =
  pinning coincidences).
- **B₁₁:** genuinely two-variable forms. Block values ∈ {2, 1,
  0, None}.

**Lemma A (the corner argument, to be proved).** For every parent
s and row j, R_s's closure contains points where m_{j,s} = c_j
(the points on R_s's u-boundary edges where every ACTIVE u-term
sits on its zero set). Consequences: (A1) a row strictly forced
at a parent has sign = sign(c_j) there; (A2) at a mixed parent a
row is never forced with sign ≠ sign(c_j) — it is either forced
(sign(c_j)) or an interior/edge cut.

**Lemma B (parent-independence of the single-slot pattern).** If
both rows are strictly forced at every parent then (by A1) the
single-2-slot pattern t₀ = (sign(c₁), sign(c₂)) is
parent-independent: all four blocks are identical single-2-slot
tables.

**Lemma C (the anti-signed escape, to be proved — E-4's
mechanism).** Both rows strictly forced at every parent. Then the
T1+T2-passing ε₂ ≠ 0 tuples exist ⟺ c₁c₂ < 0, in which case they
are exactly the 8 tuples {(ε₁,π₁) any} × {(1,1), swap}
(τ(t) = swap(t⊕(1,1)) fixes t₀ = (1,0)/(0,1)); with σ = id, T3
passes trivially (the FD set is the single τ-fixed pattern per
parent) — a full transport, generically with non-constant f.
Same-sign (c₁c₂ > 0): τ must fix t₀ ∈ {(0,0),(1,1)}; swap gives
ε₂ = 0, id gives ε₂ = 0 — NO flip. [Machine-checked on the
designed Variants A/B/S this window, 29/29 round-2.]

**Lemma D (the (0,0)-column rigidity, to be proved).** For any
T2-invariance (σ, τ) with ε₂ ≠ 0: the affine image of the (0,0)
block's subcube structure under τ must coincide with the block at
σ(00). Two cases: (D1) σ(00) = 00 — then τ must stabilize T₀,
forcing supp(ε₂)-constraints from the free-set V = {c_k = 0} and
the translation π₂(ε₂) ∈ t₀'⊕π₂(t₀')⊕π₂(V) — the (E-i)/(E-iii)
escape factories; (D2) σ(00) ≠ 00 — then the target block must be
{2,None}-valued with a subcube 2-set, forcing both rows
non-touching-forced at σ(00) (the (E-iv) factory) — this is the
case past analyses (and the B16 grid) underexplored.

The classification proof = the complete case map over
(σ(00), π₂, the block-type coincidences), extracting for every
solution family the row profile, and checking each profile
against (E-i)–(E-v). The identified coincidence threats (each
needs its own sub-analysis): touching-forced pairs (dim-1 slots
must map among themselves); mixed-parent dim-1 slot patterns
matched to (1,1) dim-1 slots; duplicated zero-root coincidences.

## 3. Machine corroboration plan (registration, later)

A systematic census over a DESIGNED parameter grid that COVERS
the regimes past grids missed: small |w|·span vs |c| (the (E-iv)
regime), both-sign c-pairs, boundary-touching coincidences,
partial-bloom profiles — verifying exhaustively that every
T1+T2-passing ε₂ ≠ 0 hit in the grid falls in (E-i)–(E-v), with a
mechanical exemption classifier extending B16's (form-vanishing,
duplicate) with forced-pair and D1-pattern detectors. Exact
Fractions; count contract pre-registered.

## 4. Process plan

Scoping (this note) → design draft (Lemmas A–D full proofs + the
case map) → second hand at birth → registration (the census
engine + count contract) → run → records. The (λ58) adjudication
(of E-4 itself) lands first and may adjust the framework.

## 5. Sources

- exp-016 README §5 (E-3 + the new E-4 dated layer); analysis.md
  (the E-4 pointer); M005 §6.5 addendum (the Claim-A passage +
  the E-4 dated correction pointer).
- audits/exp016-E4-antisigned-pair/ (round-1 17/24 verbatim;
  round-2 29/29; the same-sign control; the D1/D4 calibrations).
- audits/scratch-critic/exp016-B16-main.{py,md} (the 630-search:
  its space, its criterion, its forced_everywhere computed-but-
  never-exempted).
- exp-015 run_exp015.py (structure()/transports(), verbatim) and
  its README §2.3 (Thm ε-B's F₀ — UNTOUCHED by E-4: the coset law
  holds with F₀ trivial for the (E-iv) escape).
