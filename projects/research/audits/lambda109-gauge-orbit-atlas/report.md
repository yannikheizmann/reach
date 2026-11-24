# λ109 (unit 125) — W4-1 SEED TEST: the gauge-orbit atlas G(N) + the orbit-completeness census on the λ78 ground truth (H021)

**Fired**: 2026-11-21 (afternoon), per
`audits/lambda109-gauge-orbit-atlas-PROMPT.md`. **Lane**: W4-1
seed-test worker under the §28 two-hands regime — results
PROVISIONAL until the orchestrator adjudicates with first-hand
re-verification. **Registered candidate**: H021
(`audits/lambda107-wave4-synthesis/report.md`, W4-1 section, read in
full before this skeleton).

All arithmetic EXACT (`fractions.Fraction`); no floats in any verdict
path. Read-only on the repo EXCEPT this directory. Frozen artifacts
read-only. `probe_l92.py` is NEVER imported (module-level execution
overwrites frozen JSON); `l78-fg-p1-verify2.py` is likewise never
imported (module-level execution) — required functions are COPIED
VERBATIM with dated provenance notes. UNTOUCHABLE, honored:
`experiments/exp-042-h008-pocket-tilt` (in flight),
`audits/lambda105-census-base-rate` (landing in progress), and the
λ110 lane.

---

## 1. Prompt anchor / garble check (the λ100/λ101 lesson)

Every name, path, and claim in the prompt was checked against the
repo first-hand (this session, BEFORE this skeleton was written):

- `audits/lambda107-wave4-synthesis/report.md` — exists; W4-1 section
  (l.118–223) read IN FULL. The ratified candidate definition and the
  census question quoted in the prompt match it.
- `audits/lambda104-kappa-third-gauge/` — exists: `report.md` (read in
  full incl. the orchestrator ACCEPT adjudication), `probe_gauge.py`,
  `results.json`, `run-output.txt`,
  `run-output-attempt1-crash.txt`. M1/M3/M4 witnesses confirmed:
  M1 = dead row (0,0,0) → (1,0,−5), box-inactive on [−4,4]² (admitted
  on n=44, 0/289 and 0/1089); M3 = W2 column over a dead unit += 1
  (κ-SURVIVES 4/4, global); M4 = P2a-κ>0 recombination shear
  (W2[j][0], W2[j][1]) → (+1, −1/κ), keeps C_j = W2[j][0]+κ·W2[j][1]
  (κ-BREAKS 4/4, global). λ104's own caution (its §6/§E): the M4
  recombination family is CONTINUOUS (1 parameter per level-2 unit) —
  encoded in §4 below.
- `audits/critique-l78-fg-p1-entropy.md` l.73–75 and l.276 — verified:
  the 91/91 arrangement-vertex-proven f-equal pairs with different
  func_keys (sampled from the hunt's 93 split groups).
- `audits/l78-fg-p1-audit-results.json` — hunt.split_groups_equal_fp_
  diff_fk = 93 confirmed first-hand; the 12 largest groups (sorted by
  −size, stable) have stored members[:12]; reps are all `frozen-sub`;
  Σ min(len(members)−1, 11) = **91 pairs** (53 frozen-frozen, 38
  frozen-fresh) — matching
  `audits/l78-fg-p1-verify-results.json` (groups[].pairs[].vs,
  summary 91/91) exactly.
- `audits/lambda99-h017-profile-seed/profile.py` — exists; `lcg`,
  `v`, `build_params` read; seed 20261120, stream values
  `F(next(g) % 5 − 2)`, make order W1(2×2), b1, W2(2×2), b2, outw —
  IDENTICAL to λ78's verify2 `make_net` construction order (checked
  line-by-line). The fresh cohort stream is the same construction with
  seed 20261122 (λ78 audit script, stage 2).
- `experiments/exp-017-tropical-sizes-probe/tropics.py` —
  `certified_box(net)` at l.277 confirmed to return `(big, M)` with
  the SCALAR M SECOND (reps.py:151 unpacks `big, M =
  tropics.certified_box(net)`). M = 2 + M0 + M2 ≥ 2, so the certified
  box [−M, M]² always contains the ground-truth box [−2,2]².
- Machinery entry: `experiments/exp-027-reduced-wall-dags/run_fd27.py`
  exposes `rp` (raw-param `Net`/`forward`) and `reps`
  (exp-018 `build`/`route_eval`/`net_eval`), and is import-safe
  (`if __name__ == "__main__"` guard at l.486; the λ78 verify2 lane
  used exactly this loader). `reps.rp`, `reps.tropics` available.
- Dating note (recorded honestly): env date 2026-11-21; the prompt is
  dated 2026-11-21 afternoon — consistent. All layers below dated
  2026-11-21.

No garbled names found. One definitional tension found and resolved by
preregistration (§3, Tier structure): the prompt's G(N) definition
says moves are verified "on the certified box" (per-net, tropics),
while the λ104 move inventory was verified on the FIXED box [−4,4]²
and the λ78 ground truth lives on [−2,2]². Rather than silently
picking one, the preregistration declares ALL THREE admission tiers
with Atlas-C (the prompt's own wording) as PRIMARY for the bars.

## 2. The ground truth (locators + loading convention, frozen)

- The 91 pairs = for each of the 12 largest equal-fingerprint /
  different-func_key split groups (sorted by −size, stable — the λ78
  verify2 convention): rep = members[0], pairs = members[1:12]
  (≤ 11 each). Σ = 91. Cohorts: 53 `frozen-sub`×`frozen-sub`, 38
  `frozen-sub`×`fresh`.
- Each member is `(src, n)`: **raw 1-based index** into the pinned LCG
  stream of its seed (`frozen-sub` → 20261120, `fresh` → 20261122);
  nets rebuilt by the copied-verbatim λ78 `lcg`/`make_net`/`net_n`
  (verify2.py l.26–45, provenance note in the script header). For
  frozen-sub members n ≤ 2000 this equals `build_params()[n−1]` (the
  λ92 off-by-one convention) — cross-checked in the run.
- First-hand re-verification obligations (part of the run, preregistered):
  (a) arrangement-vertex exact equality on [−2,2]² for all 91 pairs
  (expect 91/91, matching λ78); (b) func_key recompute per endpoint
  (`fk = sha(region)` with `region = reps.build(net)["region"]`, the
  λ78 serialization) — the per-pair fk DIFFERENCE is verified
  first-hand (λ78 claims it; the hunt JSON stores members without fk,
  so it is recomputed); (c) stream fidelity: the frozen-sub nets'
  par_keys byte-match the frozen `keys-fg-p1b.json` (λ99 convention,
  2,000-prefix scope where applicable).

## 3. Definitions (frozen)

- **Net**: [2,2,2,1] with parameters (W1, b1, W2, b2, outw), all
  Fractions; two ReLU hidden layers, LINEAR output, output bias
  fixed 0. f(N)(x) = Σ_j outw[j]·σ(W2[j]·h(x) + b2[j]), h_i(x) =
  σ(W1[i]·x + b1[i]), σ = max(0, ·). (Output linearity confirmed from
  the λ78 rescale probes, which rescale outw; machine cross-checked
  against `rp.forward` in the run — any disagreement is a loud FAIL.)
- **Tier admission boxes** for a move T on net N:
  - **Atlas-C (PRIMARY — the prompt's definition):** the certified box
    [−M_c, M_c]² of the PRE-move net, M_c = tropics.certified_box(N)
    scalar (second return element).
  - **Atlas-4 (λ104's verified convention):** the fixed [−4,4]².
  - **Atlas-2 (the λ78 ground-truth box):** the fixed closed [−2,2]².
  A move "admitted at tier B" means f(T(N))(x) = f(N)(x) EXACTLY for
  all x ∈ B (verified per §6; for global moves, for all x ∈ ℝ² —
  which implies admission at every tier).
  Tier inclusion is NOT claimed in general (a certified box can have
  M_c < 4); the report states per-pair tier results side by side.
- **G(N) at a tier** := the declared inventory (§4) restricted to the
  moves admitted on N at that tier. **Atlas chain at tier B**:
  N = M₀ → M₁ → … → M_k = N′ with each step an admitted move ON the
  intermediate net (admission box evaluated on the pre-move net).
  **Connected at tier B** := such a chain exists (directed N → N′;
  the reverse direction is additionally tested and reported — at
  tiers 4/2 the status moves are symmetric within the inactive
  family, at Atlas-C the kill direction is generally inadmissible,
  see §5 lemma, and directionality is reported honestly).
- **Normalized L1 row shape**: the 3-vector (W1[i][0], W1[i][1],
  b1[i]) divided by the absolute value of its first nonzero component
  (positive rescaling only — the sign pattern of the first nonzero
  entry is gauge-invariant); dead row = (0,0,0). Analogously for L2
  rows (W2[j][0], W2[j][1], b2[j]).

## 4. The declared move inventory (frozen; the λ104 starting atlas + honest extensions; each admission verified EXACTLY per §6)

GLOBAL moves (f-preserving on ALL of ℝ² by algebraic identity;
machine-checked; sources named):

- **A1 (λ99 J4 / classical): L1 positive rescale** — c > 0:
  (W1[i], b1[i]) *= c; W2[:,i] /= c.
- **A2 (λ99 J4 / classical): L2 positive rescale** — d > 0:
  (W2[j], b2[j]) *= d; outw[j] /= d.
- **A3/A4 (λ99 J4 / classical): L1 / L2 unit permutation.**
- **A5 (λ104 M3, κ-survivor): dead-L1-unit column freedom** — for a
  dead L1 unit (row (0,0,0) ⇒ h ≡ 0): W2[:,i] arbitrary.
- **A6 (λ104 M2 family; honest extension of the inventory): const-dead
  L1 unification** — row (0,0,b), b ≤ 0 → (0,0,0) (h ≡ 0 both ways).
  λ104 registered M2 as f-preserving (its κ-DOMAIN event concerned κ's
  convention, not f); for the ATLAS it is admitted as a global move.
- **A7 (λ104 M4; GLR-23 mechanism (iv) at the P2a-κ>0 image): L1
  recombination shear** — L1 rows proportional with κ > 0 (3-vectors
  incl. bias): (W2[j][0], W2[j][1]) → (W2[j][0]+t_j, W2[j][1]−t_j/κ)
  per L2 unit j (C_j = W2[j][0]+κ·W2[j][1] invariant).
- **A8 (honest extension, M3 at L2): dead-L2-unit output-weight
  freedom** — W2[j] = (0,0), b2[j] ≤ 0 ⇒ g_j ≡ 0: outw[j] arbitrary.
- **A9 (honest extension, M2 at L2): const-dead L2 unification** —
  (0,0,b2 ≤ 0) → (0,0,0).
- **A10 (honest extension, M4 at the output): L2 recombination
  shear** — L2 rows proportional κ > 0 (incl. bias): (outw[0],
  outw[1]) → (outw[0]+t, outw[1]−t/κ).

BOX-SCOPED moves (admitted at tier B only; admission by EXACT
arithmetic; both endpoints of the move are tier-box-inactive
configurations for the moved unit):

- **B1 (λ104 M1, generalized): tier-box-inactive L1 unit freedom** —
  a unit with max_{x∈B} z_i(x) ≤ 0 (closed box ⇒ h_i ≡ 0 on B; for a
  row (a₁,a₂,b) and box [−L,L]²: max = L(|a₁|+|a₂|)+b, exact) may
  move (row, b1[i]) → ANY other tier-box-inactive configuration, and
  W2[:,i] → arbitrary (box-f-irrelevant). λ104's canonical M1 (dead →
  (1,0,−5)) is the Atlas-4 instance; at Atlas-C the revival target
  must be inactive on the pre-move net's certified box (e.g.
  (1,0,−(M_c+1))); at Atlas-2 the STREAM GRAZING family
  (2(|a₁|+|a₂|)+b ≤ 0, e.g. (±1,0,−2), (0,±1,−2)) becomes
  convertible with dead — a λ78-relevant family INVISIBLE at λ104's
  [−4,4]² convention (its arithmetic: 4(|a₁|+|a₂|)+b ≥ 2 > 0).
- **B2 (honest extension, level-2 box moves): tier-box-inactive L2
  unit freedom** — an L2 unit with z_j(x) ≤ 0 ∀x ∈ B (decided
  EXACTLY: z_j is PWL with kinks only on the L1 lines; its box max is
  attained at box corners, L1∩L1 intersections, and L1∩box-edge
  points — a finite exact vertex evaluation) may move (W2[j], b2[j])
  → any tier-box-inactive configuration, and outw[j] → arbitrary.
  (λ104 dropped level-2 box moves as "not cleanly decidable
  parameter-side" for its κ question; for f they ARE exactly
  decidable as stated, so the atlas includes them honestly.)

Considered and DROPPED (recorded, not silently): (i) negatively
proportional L1/L2 rows (κ<0): no compensation path in [2,2,2,1]
(λ104's own finding; unchanged here); (ii) "shadow-dead" units
(Σ_j outw[j]·W2[j][i] = 0 with a live row): NOT f-preserving in
general (σ's nonlinearity moves the other units' kink lines) —
no move admitted; (iii) const-ACTIVE rows ((0,0,b>0)): column
load-bearing — no move; (iv) outw = (0,0) nets: f ≡ 0 GLOBALLY, every
parameter change trivially preserves f — handled by the degenerate
cohort clause (§7), never as a special move.

**The λ104 continuous-family caution (binding, encoded):** A7 (and
A10) are CONTINUOUS families — the atlas is a GENERATING SET, likely
richer than any finite move list. Consequences preregistered: (1)
chains are CONSTRUCTIVE evidence of orbit membership; (2) a
non-membership verdict is only ever "not connected within the
declared inventory + composition bound (§5)"; (3) the (a)/(b)
distinction of BAR-WITNESS is decided by the tier pattern + the
invariance lemma (§5), never silently.

## 5. Census machinery (frozen design)

**Invariance lemma (the obstruction-witness engine; machine-verified
per move type in the run):** at every tier, a unit whose row is
ACTIVE on the GROUND-TRUTH box [−2,2]² (max_{[−2,2]²} z_i > 0) is
never modifiable by any declared move (admission at any tier requires
tier-box-inactivity of the pre-move configuration, and every tier box
⊇ [−2,2]²; global moves preserve normalized row shapes up to positive
rescale and permutation). Hence the multiset of [−2,2]²-active
normalized L1 row shapes is invariant under every declared move at
every tier. A pair with DIFFERENT [−2,2]²-active L1 row-shape
multisets is therefore PROVABLY unconnected at every declared tier —
a certified non-membership argument (BAR-WITNESS branch (a)
machinery). The analogous L2 statement is subtler (A5/A7 change W2
columns = L2 row entries), so L2-level obstructions are certified by
the canonical-form comparison + bounded search below, and the report
names exactly which parameter block differs.

**Canonical form canon_tier(N)** — a deterministic pipeline over the
declared move set, every stage LOGGED as explicit moves (all
Fractions; serialization = nested lists of str(Fraction), the
lexicographic minimum over the ≤ 2 L2 gauge permutations enumerated
before stage 1 — the L1 permutation gauge is absorbed by sorting; the
min-serialization closes the L1-sort↔L2-permutation circularity):

1. L1 row normalization (A1): each nonzero row 3-vector → first
   nonzero ±1 (columns inversely scaled).
2. A6 unification: const-dead L1 rows → (0,0,0).
3. A5 absorb: W2[:, dead] → 0.
4. A7 absorb: tied (identical normalized) L1 rows = the raw-positive-
   proportional κ>0 stratum: zero the second unit's column
   (W2[:,i] += κ·W2[:,i′]; W2[:,i′] = 0) — gauge-invariant merged
   column (proof sketch in the script; machine-verified).
5. Tier-status collapse (B1 at the tier box; A5 for new dead units):
   every tier-box-INACTIVE L1 unit → row (0,0,0), W2[:,i] → 0. At
   Atlas-C the box is [−M_c, M_c]² with M_c from
   tropics.certified_box(input net) — computed ONCE per canon input.
   (For stream nets this collapses const-dead everywhere, and the
   grazing family only at Atlas-2 — or at Atlas-C iff M_c = 2.)
5b. The analogous L2 collapse (B2 at the tier box; A8 for new dead
   units): tier-box-inactive L2 units → row (0,0,0), outw[j] → 0
   (activity decided by the exact vertex evaluation of §4-B2).
6. L1 sort (A3): sort units by (row 3-vector, W2 column)
   lexicographically.
7. L2 row normalization (A2): (W2[j], b2[j]) → first-nonzero ±1
   (outw inversely scaled).
8. A9 unification + A8 absorb: const-dead L2 rows → (0,0,0);
   outw[dead] → 0.
9. A10 absorb: tied L2 rows: outw[0] += outw[1]; outw[1] = 0
   (post-normalization κ = 1 form).
10. L2 sort (A4): sort by (row 3-vector, outw).

canon invariance is machine-verified in the run (random gauge
compositions applied to sample nets; canon must be byte-stable).

**Census decision per pair (N, N′), at each tier t:**
- Compute canon_t(N), canon_t(N′). Equal → **CONNECTED@t**: the
  explicit chain is N →(logged moves)→ canon_t(N) = canon_t(N′)
  →(inverses of N′'s logged moves, in reverse)→ N′; every inverse of
  a logged move is itself an admitted atlas move (A1/A3/A4/A5/A7/A8/
  A10 inverses trivial; A6/A9 inverses are the M2-family global
  moves; B-inverses stay inside the tier-inactive family).
- Not equal → bounded status-move BFS: states = canonical forms;
  edges = single-unit B1/B2 applications (targeted: move one unit
  toward the corresponding unit of the other side's canon under each
  of the ≤ 2 unit matchings; kill: inactive → canonical dead;
  revival: dead → the tier's canonical inactive target), each
  followed by re-canonicalization. **Composition bound (frozen):**
  ≤ 3 B-family moves per chain SIDE (≤ 6 per chain); global moves
  unbounded (fully absorbed by canon). This is λ107's declared
  mitigation ("decide the finite subproblem first; declare the
  composition bound in the prereg").
- Exhausted without a path → **UNCONNECTED@t (within the declared
  inventory + bound)**, with the near-miss diff recorded: which
  parameter blocks differ post-canon (L1 rows / W2 columns / L2 rows
  / b2 / outw) → names the missing move class.

**Chain-verification protocol (pre-committed, binding):** every step
of every claimed chain is verified by (≥ 2 independent exact engines,
0 disagreements allowed; any disagreement = loud FAIL, the pair is
demoted to UNVERIFIED and never counted as connected):
- **E1** — this lane's own exact forward evaluator (Fractions,
  written from the §3 formula, independent of the machinery): f-step
  equality on the exact 17×17 (step 1/2) and 33×33 (step 1/4) grids
  over [−4,4]².
- **E2** — the official machinery `reps.net_eval` (`rp.forward`) on
  the same grids, cross-checked against E1 value-by-value on both
  nets of the step.
- **E3** — an exact ON-BOX DECISION, independent implementation of
  the λ78 arrangement-vertex test: collect ALL kink lines of both
  step-nets (L1 lines; per-L1-state masked L2 lines; box lines),
  enumerate pairwise intersections inside the closed [−2,2]², evaluate
  f₁ − f₂ at each (f₁−f₂ affine on every cell; every 2D cell has ≥ 3
  non-collinear such vertices) ⇒ f₁ = f₂ on [−2,2]² exactly. Also
  used to decide the B2 L2-activity and the degenerate-cohort flag.
- **E4 (endpoints and fk only)** — the machinery route: `reps.build` +
  `route_eval` grid equality + the λ78 `exactly_equal` copied
  verbatim from verify2.py (machinery-walls arrangement test), plus
  the fk recompute (§2). If E4's per-endpoint build cost exceeds the
  minutes-scale budget, preregistered fallback: E4 on all 182
  endpoints (required for the fk/ground-truth re-verification) and on
  the FIRST 20 chain steps, E1–E3 on every step regardless.
- Chains are emitted machine-checkably in `results.json` (per step:
  move type, parameters, before/after params serialized) so the
  orchestrator can re-run the verifier.

**Degenerate-cohort clause (frozen):** a pair whose f|_[−2,2]² is
CONSTANT (decided exactly by E3 — all arrangement-vertex values
equal) is flagged DEGENERATE. On that stratum EVERY parameter change
preserves f on the ground-truth box, so a non-connectivity verdict
there is NEVER a hidden-symmetry witness — it is a definitional /
inventory-scope artifact (the finite inventory does not span the full
reparameterization group there), reported as such.

## 6. Admission verification per move type (frozen)

- Global moves A1–A10: algebraic identities (recorded in the script
  with one-line proofs) + machine check on the two exact grids on a
  battery of sample applications (E1/E2 agreement, 0 mismatches
  required).
- B1: closed-box inactivity by the corner formula
  max_{[−L,L]²}(a₁x₁+a₂x₂+b) = L(|a₁|+|a₂|)+b ≤ 0 (exact), both
  endpoints of the move; f-step equality then verified by E1–E3
  (h ≡ 0 on the box before AND after ⇒ the unit's box contribution is
  0 regardless of the column).
- B2: exact vertex-evaluation inactivity certificate (finite set:
  box corners, L1∩L1, L1∩box-edge), both endpoints; then E1–E3.

## 7. PRE-REGISTERED BOTH-WAY BARS (FROZEN AT THIS COMMIT — declared before ANY run; both falsifiable)

- **BAR-CONNECT:** ALL 91 proven pairs are connected by exact atlas
  chains (primary tier: Atlas-C) — then the atlas is a completeness
  candidate on the degenerate strata and the canonical-form program
  has its first constructive leg; the report must include the chain
  lengths, the move-type census per chain, and the hardest pair.
- **BAR-WITNESS:** at least one proven pair is NOT connected by the
  atlas (after exhausting the declared move inventory honestly,
  within the §5 composition bound) — then EITHER exhibit the exact
  obstruction witness (the pair + the certified non-membership
  argument — the §5 invariance lemma for L1-active rows, or the
  post-canon block diff + bounded-search exhaustion for L2-level
  differences) → a new hidden-symmetry candidate extending GLR-23,
  OR show the obstruction is an atlas-scope artifact (a near-miss
  chain — state exactly which move type is missing and why).
- **BAR-PARTIAL:** some connected, some not — report the split
  exactly; both sub-verdicts as above per pair.
- **Verdict logic (pre-committed):** read at the PRIMARY tier
  Atlas-C. CONNECT iff all 91 pairs (including any DEGENERATE-flagged
  ones) have fully verified chains at Atlas-C. WITNESS iff ≥ 1 pair
  is unconnected at Atlas-C. PARTIAL iff 1 ≤ connected < 91. The
  per-pair (a)/(b) classification uses the tier pattern:
  **(a) hidden-symmetry witness candidate** iff unconnected at EVERY
  declared tier (C, 4, 2) with non-degenerate f and a certified
  obstruction (invariance lemma or post-canon block diff + exhausted
  bounded search); **(b) atlas-scope artifact** iff connected at a
  wider declared tier (4 or 2) but not at Atlas-C — the near-miss
  chain at the wider tier is exhibited, and the missing move type is
  named (expected candidate: the certified-box convention blocking
  the [−2,2]²-grazing family). DEGENERATE pairs follow the same bar
  arithmetic but are never classified (a) (§5 clause).
- No retro-fitting: any post-freeze correction enters as a DATED
  LAYER; the bars are re-read exactly as frozen, never re-worded.

## 8. Verdict: **PENDING** (to be read against the frozen bars after the run; no result is assumed)

## 9. Deliverables layout

- `report.md` — this file; dated layers appended per stage.
- `atlas_census.py` — the implementation (copied-verbatim λ78/λ99
  stream + equality functions with dated provenance notes; the atlas
  engine; the canonicalization; the census; the chain verifier;
  results writer). `probe_l92.py` and `l78-fg-p1-verify2.py` NEVER
  imported.
- `run-output.txt` — full stdout of the run.
- `results.json` — machine-readable per-pair records (nets, params,
  fk digests, tier verdicts, chains with per-step verification
  counts, near-miss diffs, degenerate flags).

Status: SKELETON PHASE — bars frozen at this commit; implementation
and run follow; verdict lands as a dated layer.

**PROVISIONAL per §28 — the orchestrator adjudicates.**

---

## DATED LAYER 2026-11-21 (pre-run) — L-A: inventory extension (the prompt's "extend honestly if you find more") + §5 lemma correction

Recorded during implementation analysis, BEFORE any census execution
(no pair has been computed at this point — the bars above are
untouched and are re-read exactly as frozen).

**Two new GLOBAL f-preserving move types discovered and admitted
(honest extensions of the frozen inventory):**

- **A11 (non-live L2 unit irrelevance):** outw[j] = 0 ⇒ g_j enters
  f nowhere ⇒ (W2[j], b2[j]) arbitrary GLOBALLY. Canonical use: row →
  (0,0,0), b2[j] → 0. (This is the unit-level form of λ104's dropped
  candidate (iv) "outw=(0,0) ⇒ f ≡ 0", which λ104 excluded from its
  κ-witness pool but which is an exact f-preserving move family.)
- **A12 (zero-column L1 unit irrelevance):** W2[0][i] = W2[1][i] = 0
  ⇒ h_i enters f nowhere ⇒ (W1[i], b1[i]) arbitrary GLOBALLY.
  Canonical use: row → (0,0,0). (Distinct from λ104's dropped (ii)
  "shadow-dead" units, which had zero EFFECTIVE column
  Σ_j outw[j]·W2[j][i] = 0 — that family is NOT f-preserving and
  stays dropped; A12 requires the column EXACTLY zero.)

**Consequences for §5, recorded honestly:**

1. The §5 invariance lemma (active-row multiset) holds verbatim for
   the frozen A1–A10+B inventory, but A12 CAN modify a box-active row
   (a zero-column unit's row is f-irrelevant however active). The
   corrected certified-obstruction engine is therefore the canonical
   form itself: canon_tier is orbit-invariant under EVERY declared
   move of the extended inventory at its tier (design proof per move
   type recorded in the script; machine-verified by the canon
   stability battery over all strata), so canon_tier inequality
   certifies non-membership up to the declared composition bound
   (the BFS of §5 explores the residue within the bound; at tiers 4/2
   every B-move is canon-absorbing, so the bound is not binding
   there; at tier C the only non-canon-absorbing edges are
   column-carrying revivals, which are explored by the BFS within
   the bound).
2. Tier-structure finding (from the same analysis, to be
   machine-confirmed in the run): at tier C NO proper row is ever
   tier-inactive on its own certified box (its line is collected ⇒
   its intercept/intersections lie within M ⇒ max-box z > 0), so
   B1 at tier C applies only to const-dead rows — where A6 already
   applies globally; and at tier 4 the same holds for every
   stream-universe row (λ104's arithmetic). Hence for the 91
   ground-truth endpoints canon_C = canon_4 = the global canonical
   form, and canon_2 additionally collapses the [−2,2]²-grazing
   family (B1) and the [−2,2]²-inactive L2 units (B2).
3. The canon pipeline gains stages: A12 kill (after the A7 merge —
   so tied pairs reduce to one live unit + one dead unit) and the
   A11 kill (in the L2 block). Both are logged as explicit moves.

## DATED LAYER 2026-11-21 (pre-run) — L-B: verification-protocol correction (E1/E2 grid scope)

The skeleton's §5 E1/E2 wording fixed the verification grids at
[−4,4]². That is correct for tier-4 chains but WRONG for tier-2
chains (whose B1/B2 steps legitimately change f OFF [−2,2]² — a
[−4,4]² grid would miscount them as mismatches) and underspecified
for tier C. Corrected protocol (bars untouched; this makes the
verification faithful to each tier's admission claim):

- Per chain step at tier t, E1/E2 grids are taken OVER THE STEP'S
  ADMISSION BOX: tier 2 → [−2,2]² (17×17 step 1/4 + 33×33 step 1/8 —
  the λ78 fingerprint grids); tier 4 → [−4,4]² (17×17 step 1/2 +
  33×33 step 1/4 — the λ99/λ104 grids); tier C → the pre-move net's
  certified box [−M_c, M_c]² (17×17 step M_c/8 + 33×33 step M_c/16).
- E3 (the exact arrangement-vertex decision on [−2,2]²) is UNCHANGED
  and required for EVERY step at EVERY tier (the ground-truth
  equality witness).
- The [−4,4]² 17×17 mismatch count is additionally RECORDED AS DATA
  per step (expected > 0 exactly for tier-2-scoped steps — the
  scope-analysis signal), never as a verdict criterion.

---

## DATED LAYER 2026-11-21 — THE CENSUS RUN + VERDICT (all numbers first-hand, exact; PROVISIONAL per §28)

Run: `atlas_census.py` (this directory), stdout `run-output.txt`,
machine records `results.json` (per-pair nets, fk digests, tier
verdicts, full chains with per-step verification counts, near-miss
diffs). One clean run, 103 s, one CPU, exit 0 (pipefail). All
arithmetic exact Fractions. Frozen artifacts read-only;
`probe_l92.py` / `l78-fg-p1-verify2.py` never imported (copied
verbatim with provenance notes).

### [0] Integrity gates (all passed, all first-hand)

- Stream fidelity: **10,000/10,000 par_keys byte-match** the frozen
  `keys-fg-p1b.json` (λ99 convention, `profile.py` imported read-only).
- 65/65 frozen endpoints byte-equal `build_params()[n−1]` (λ92
  off-by-one convention confirmed on every frozen cohort member).
- Engine cross-check: own exact evaluator vs `rp.forward`: 0
  disagreements (17×17 on [−4,4]²) — the linear-output assumption is
  machine-confirmed.
- Canon battery: 12 strata samples × 3 tiers, **0 fails** (orbit
  invariance under A1–A12 + B1/B2, incl. the raw-κ A7 shear, the A11
  irrelevance, the A12 kill, the tier-2 grazing moves); canon
  idempotence on all 103 endpoint nets × 3 tiers.
- Witness-endpoint stability: 336/336 random global gauge
  compositions leave canon byte-stable on the 14 witness pairs'
  endpoints.
- Ground truth re-verified on ALL 91 pairs: my independent E3
  arrangement-vertex decision: 91/91 EQUAL; λ78's machinery
  `exactly_equal`: 91/91 EQUAL (cross-engine agreement 91/91);
  machinery route_check 0 fails on all 182 endpoints.

### [1] CATCH-λ78 (a first-hand ground-truth finding, recorded for the
### orchestrator — NOT a verdict input)

**37 of the 91 pairs share the SAME func_key between endpoints.**
The λ78 report's sentence "91/91 pairs are provably the same
function on the box with different func_keys" (critique-l78 l.73–77,
and the λ109 prompt's own ground-truth phrasing) is correct on
f-equality (**91/91 verified here, two engines**) but OVERSTATES the
per-pair func_key difference: the hunt's groups are SPLIT groups
(multiple fks per group), yet rep-vs-member pairs inside a group may
share an fk. My fk recompute (`sha(region)`, λ78 convention,
byte-verified against the frozen `keys-fg-p1b.json` "func" field:
144/144 match) gives **54/91 different-fk pairs, 37/91 same-fk**.
The frozen 91-pair LIST stands as the census sample (per the frozen
§2 loading convention); the strict-54 subset is reported alongside.
λ78's record is not edited by this lane. (Corroborating structure:
same-fk pairs are mostly gauge twins — 27/37 connected at every
tier, vs 4/54 for different-fk pairs.)

### [2] Census results (bars read at the PRIMARY tier, Atlas-C)

| Cohort | n | CONNECTED@C | scope-(b) @C | UNCONNECTED all tiers |
|---|---|---|---|---|
| full 91-pair list | 91 | **31** | **39** | **21** (14 witnesses + 7 degenerate) |
| strict 54 (fk differs) | 54 | **4** | **39** | **11** (9 witnesses + 2 degenerate) |

- Atlas-2 (the ground-truth-box tier, widest declared): **70/91
  connected**, every chain step verified (two+ engines, 0
  disagreements; per step: E1 own-evaluator grids over the step's
  admission box + E2 machinery grid + E3 exact arrangement-vertex
  decision on [−2,2]²; endpoints additionally machinery
  route_eval/`exactly_equal`).
- Chain lengths: 8–16 steps (connected-all-tiers mean 12.55;
  scope-artifact mean 11.21). Hardest chain: pair 18
  (frozen #197 vs fresh #176), 16 steps at tier 2 (move log in
  results.json; includes B1 grazing collapse + A11/A12 irrelevance
  kills + full gauge normalization on both sides).
- Move-type census (all 70 verified chains, forward+inverse steps):
  dominated by A1/A2/A3/A4 classical gauge (λ99 J4), the A11/A12
  f-irrelevance kills (the L-A extensions — load-bearing in 70/70
  chains), A5/A6/A8/A9 dead/const-dead absorptions, B1/B2 tier-2
  grazing collapses (31+15 forward uses — the scope-artifact
  mechanism), A7/A10 recombination shears (incl. 1 inv:A10 use).
  Full per-chain logs machine-checkable in results.json (each step:
  move type, before/after params — the orchestrator can re-run
  `verify_chain` directly).

### [3] The 39 scope-artifacts — branch (b): the obstruction is the
### ADMISSION-BOX convention, with the near-miss chains exhibited

- 38/39 are connected ONLY at Atlas-2: their difference lives in
  units that are **inactive on the ground-truth box [−2,2]²** but
  **active on [−4,4]² and on the certified box** — exactly the
  stream GRAZING family (2(|a1|+|a2|)+b ≤ 0, e.g. rows (±1,0,−2),
  (0,±1,−2)) that λ104's own [−4,4]² arithmetic (4(|a1|+|a2|)+b ≥ 2
  > 0) declared impossible, but which EXISTS at the λ78 box. The
  tier-2 chains (in results.json) exhibit the near-miss: the missing
  move at Atlas-C/Atlas-4 is B1/B2 AT THE GROUND-TRUTH BOX.
- 1/39 (pair 9, frozen #7 vs #48) is connected at Atlas-4 but NOT at
  Atlas-C: #48's certified box (M = 15) blocks a collapse that the
  fixed [−4,4]² convention admits — the certified-box tier is
  strictly the strongest admission convention (recorded as the
  Tier-structure finding of layer L-A, now first-hand).

### [4] The 14 witness candidates — branch (a): a certified
### hidden-symmetry witness class (new move-class candidates
### extending the GLR-23 catalogue)

Certified obstruction (per pair): canon_t inequality at ALL THREE
declared tiers + BFS exhaustion (depth ≤ 3 per side, NOT capped).
At tiers 4 and 2 every declared move is canon-absorbing (battery +
design proofs), so the non-membership there is **unconditional — no
composition of declared moves of any length connects them**; at
tier C the statement holds within the preregistered bound (the only
non-absorbing declared edges are column-carrying revivals, explored
and exhausted).

The obstruction class, concretely: the pairs have DIFFERENT
multisets of [−2,2]²-active (indeed box-CROSSING) L1 row shapes
while computing the same on-box f — e.g. pair 74 (frozen #380 vs
#532): active rows {(0,1,0), (1,−2,−1)} vs {(0,1,1)} — two active
unit decompositions vs one, at different wall positions, of the
SAME on-box function. No declared move can reposition or cancel a
box-crossing wall (the classical gauge preserves row shapes; A7
needs positive proportionality; B1/B2 need box-inactivity). The
missing move class is the **on-box wall-repositioning /
kink-cancellation family** — the class λ104 dropped as its
candidates (ii)/(iii) and GLR-23's catalogue does not cover (their
mechanisms require proportional or pattern-coincident structure;
these pairs have neither). 5 of the 14 witnesses even SHARE the
func_key (e.g. pair 76) — on these strata the declared atlas is
strictly FINER than the func_key: identical region JSONs, different
declared-atlas orbits.
The 7 degenerate unconnected pairs (f|_[−2,2]² constant) are
flagged per the frozen §5 clause: never witnesses (on that stratum
every parameter change is box-f-preserving; non-connectivity is a
definitional inventory-scope fact).

### [5] VERDICT, read against the FROZEN bars (no re-wording)

- **BAR-CONNECT does NOT fire** (31/91 < 91 connected at Atlas-C).
- **BAR-PARTIAL FIRES** (frozen logic: 1 ≤ connected(31) < 91): the
  split is reported exactly — 31 connected@C / 39 scope-artifacts /
  21 unconnected-everywhere (14 witnesses + 7 degenerate); the
  strict-54 split: 4 / 39 / 11 (9 witnesses + 2 degenerate).
- **BAR-WITNESS's condition also holds** (≥ 1 pair unconnected after
  honest exhaustion) and BOTH of its branches are instantiated per
  pair, exactly as its own text demands: the 14 (9 in the strict
  cohort) are **(a) exact obstruction witnesses** — a NEW
  f-preserving move class EXISTS at [2,2,2,1] (on-box
  wall-repositioning with kink cancellation), with machine-checked
  degenerate-stratum examples and certified non-membership under the
  declared atlas (extending GLR-23's mechanism list, as λ107's
  BAR-INCOMPLETE anticipated); the 39 are **(b) atlas-scope
  artifacts** with exhibited near-miss chains (the certified-box /
  [−4,4]² conventions vs the [−2,2]²-grazing family).
- The two bar conditions (WITNESS and PARTIAL) overlap on this
  outcome; PARTIAL is the more specific and is the headline, with
  the WITNESS sub-verdict machinery applied per pair — recorded
  transparently; the orchestrator adjudicates the final phrasing.

**VERDICT: BAR-PARTIAL (with BAR-WITNESS's both branches firing per
pair). The gauge-orbit atlas is a constructive completeness candidate
on 31/91 of the λ78 ground truth at the strict (certified-box) tier
and 70/91 at the ground-truth-box tier; the residue splits into a
certified NEW hidden-symmetry witness class (14 pairs, different
box-active wall decompositions of the same on-box f — a missing move
family beyond classical gauge + λ104 M1–M4 + irrelevance) and
admission-box convention artifacts (39 pairs, the [−2,2]²-grazing
family invisible at the λ104 convention). PROVISIONAL per §28 —
the orchestrator adjudicates; the H021 record is NOT edited by this
lane.**

### F. Honest FAIL/nuance records (never silenced)

1. **CATCH-λ78 (§[1] above)**: the λ78 "different func_keys" claim
   holds for 54/91 pairs, not 91/91 — recorded first-hand with the
   fk-convention byte-verified against the frozen keys file; the
   census covers the frozen 91-pair list AND reports the strict-54
   split.
2. **Skeleton §5 E3 grid-scope bug** — corrected pre-run by dated
   layer L-B (the skeleton's fixed [−4,4]² E1/E2 grids would have
   mis-verified tier-2 chains); no results existed when recorded.
3. **Canon idempotence bug found and fixed pre-run** (A12 ran
   before the L2 stages that re-zero L1 columns; fix = fixpoint
   pipeline, 6-round bound, loud failure if unbounded) — the battery
   and endpoint idempotence sweeps then passed 100%.
4. **Battery A7 test initially used the κ=1 shear on raw κ≠1 rows**
   (would have been an illegal move tested as legal) — caught during
   implementation review, fixed to the raw-κ shear (t, −t/κ) before
   any census run.
5. The λ104 continuous-family caution is CONFIRMED first-hand: the
   census's negative verdicts are stated as non-membership under the
   DECLARED inventory (unconditional at tiers 4/2 via canon
   invariance; within the declared BFS bound at tier C), never as
   non-membership under all conceivable f-preserving moves — the 14
   witnesses are precisely where a richer move set must exist.
6. No engine disagreements, no stream mismatches, no build failures,
   no BFS caps: none.

---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (afternoon): ACCEPT — BAR-PARTIAL stands; the 14-witness hidden-symmetry class is the headline result; CATCH-λ78 verified and propagated

First-hand re-verification performed before acceptance:

1. **Full census re-run (103 s):** byte-matching on every headline
   number — 31 CONNECTED@C / 39 scope-artifacts / 21 unconnected
   (14 witnesses + 7 degenerate); 70/91 at Atlas-2; chain lengths
   8–16; the complete move-type census; hardest pair 18 at 16
   steps. The re-run left no residue.
2. **CATCH-λ78 verified independently from frozen data:** the
   orchestrator recomputed the func_key comparison for the 53
   frozen-frozen pairs directly from the frozen
   keys-fg-p1b.json (21 same / 32 different) — ZERO per-pair
   mismatches vs the lane's fk_differs flags; the 91-pair totals
   (37 same / 54 different) confirmed. The λ78 record's
   "91/91 pairs … with different func_keys" is an OVERSTATEMENT
   (its own hunt defined the GROUPS as fk-split, but rep-vs-member
   pairs within a group may share the fk); a dated correction
   layer is appended to critique-l78-fg-p1-entropy.md.
3. **Witness pair 74 (frozen #380 vs #532) verified BY HAND and
   BY INDEPENDENT EVALUATION:** the active-row obstruction is
   exact (net380 active rows {(0,1,0), (1,−2,−1)}; net532
   {(0,1,1)} — its (1,0,−2) row is box-inactive by the corner
   formula 2·1−2 = 0; net380's h₁ column dies through the
   outw=0 L2 unit — the A11 irrelevance — leaving the kink at
   y = 0 in both). The two nets are GLOBALLY f-equal
   (both = max(0, 2y); the orchestrator's independent forward
   evaluation finds 0 mismatches on 16,641 rational grid points
   to [−8,8]²), with DIFFERENT box-active L1 row multisets —
   a certified witness of the missing move class (on-box
   wall-repositioning with kink cancellation: the (0,1,1)→(0,1,0)
   wall shift with bias compensation through b2). The
   non-membership under the declared atlas is genuine (no
   declared move repositions a box-crossing wall; A7 needs
   positive proportionality; B1/B2 need box-inactivity).
4. **Process lesson (on the ORCHESTRATOR's own verification,
   recorded per §28 rule 8):** the orchestrator's first grid
   verification of pair 74 produced a FALSE 528-point mismatch
   alarm caused by calling build_params() TWICE — the function is
   STATEFUL (it consumes the module-global LCG generator _g; a
   second call continues the stream, so [531] of the second call
   is NOT net 532). The lane's census was correct all along.
   Lesson registered (binding): the pinned stream builders
   (build_params and every lcg-consumer) are SINGLE-CALL
   resources — index ONE call, never re-call. This is the third
   verification-direction lesson in the chain (λ106: cohort
   attribution; λ110: cohort identification; λ109: stream
   statefulness).
5. **The honest-FAIL records verified:** the skeleton's E3
   grid-scope bug and the canon-idempotence/A7-battery fixes were
   all recorded as pre-run dated layers (before any census
   execution); the continuous-family caution is properly encoded
   (non-membership stated as under-the-declared-inventory,
   unconditional at tiers 4/2 via canon invariance, within the
   preregistered bound at tier C).

**Adjudicated results:**

- **BAR-PARTIAL is the verdict** (31/91 at the primary
  Atlas-C tier; 70/91 at the ground-truth-box tier), with
  BAR-WITNESS's both branches instantiated per pair exactly as
  its text demands.
- **THE HEADLINE: a certified NEW f-preserving move class at
  [2,2,2,1]** — 14 witness pairs (9 in the strict fk-differs
  cohort) with different box-active wall decompositions of the
  same on-box function, unconditionally unconnected under the
  declared atlas at tiers 4/2. This extends the GLR-23 mechanism
  catalogue exactly as the λ107 BAR-INCOMPLETE branch anticipated
  and is the strongest constructive lead of the wave-4 slate so
  far: the atlas's residue NAMES its own missing move family
  (on-box wall-repositioning with kink cancellation).
- **The 39 scope-artifacts:** the admission-box convention
  (certified-box/[−4,4]² vs the [−2,2]²-grazing family) — with
  exhibited near-miss chains; recorded as an atlas-CONVENTION
  datum, not a defect.
- **CATCH-λ78 lands as a ground-truth correction** (54/91, not
  91/91) and corroborating structure (27/37 same-fk pairs are
  gauge twins connected at every tier — the atlas SEES the
  f-equality that the func_key already encodes; 4/54
  different-fk pairs connected — the atlas also connects some
  fk-visible differences).
- 5 of the 14 witnesses even SHARE the func_key — on those
  strata the declared atlas is strictly FINER than the func_key:
  identical region JSONs, different declared-atlas orbits. A
  clean separation datum between the two equivalence notions.

**VERDICT: ACCEPT — H021 opens at SEED-TESTED (PARTIAL, with the
witness-class extension registered as the lead finding).**

---

## DATED CROSS-INSTRUMENT NOTES (2026-11-21 late night; found by λ142's CCA battery, confirmed first-hand by the orchestrator at λ142's adjudication) — TWO stored-data defects in THIS lane's records; both LATENT on the adjudicated results; future consumers warned

1. **The fs-891 stale fk column entry (pair 44, vs side)**: this
   lane's PRE-SWEEP fk column carries the old STORED (defective)
   key at fs-891 — one of the 247 sweep-corrupt nets. λ142's
   rebuild byte-equals the λ97 REPAIRED key there, so THREE
   independent routes now agree (the sweep rebuild + the λ97
   repair + λ142's rebuild). Pair 44's shared-member claim is
   UNAFFECTED (it was proven by λ78's arrangement-vertex route
   directly on the nets, never key-based). Any future consumer of
   the fk column must re-derive at the sweep-corrupt rows (the
   post-repair authoritative column is the reference).
2. **The pair-16 junction defect (step 7→8)**: the ONLY
   non-param-continuous junction across all 70 stored chains —
   step 7 ends at the all-zero constant-2 net while step 8 starts
   from a different state, f-equal ONLY on the ground-truth box
   [−2,2]² (0/289 grid mismatches there vs 217 on the certified
   box M_rep = 15/4); the stored 11-step chain also fails to
   reproduce this lane's own tier-C registration (chain_len 12).
   The shared-member claim stands independently (λ78
   arrangement-vertex + this lane's E3 + λ142's L3 grid). The
   defect is registered per the λ115 merge_intervals precedent:
   latent on the adjudicated results, a stored-data defect — any
   future consumer of the pair-16 chain must treat step 7→8 as
   non-continuous and use the tier-C registered length (12), not
   the stored 11.

This lane's adjudicated results STAND unchanged; the race verdicts
that consumed the chains (λ142's BAR-CCA-CHAIN-LOSE) were reported
both ways (70 primary / 69 integrity-clean) and are invariant.
