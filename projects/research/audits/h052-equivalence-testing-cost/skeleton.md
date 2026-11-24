# H052-P1 skeleton — the certified cost of trusting a stored
# canonical artifact: uniform Lipschitz-grid vs wall-hinted
# adaptive verification, honest and adversarial classes

Registered 2026-11-23 (embryonic record:
hypotheses/H052-certified-equivalence-testing-cost.md; scan
verdict SCOPED-NOVEL, NOVELTY-SCAN-LOG 2026-11-23, batch
record 1 of 3). Bars FROZEN at this commit; no instrument
exists yet. Registration precedes the probe per the
preregistration discipline.

## §0 Registration-time design findings (dated, pre-instrument,
## never silent — the hand-verification pass that preceded this
## freeze caught three defects in the first draft)

1. **A naive term mutation is DISCONTINUOUS.** Swapping one
   stored cell term breaks agreement at the cell boundary, so
   the stored artifact has NO finite Lipschitz constant
   (L_C = ∞) and the Lipschitz certificate can never fire for
   it. The drafted "mutants must REFUTE" expectation was wrong
   at ε ≥ δ (there the artifact is honestly ε-close and the
   correct verdict is ACCEPT, which no Lipschitz-grid verifier
   can soundly issue). Restructured: term-swaps are the
   REFUTE-FAST / CERTIFY-NEVER asymmetry class (§4.2).
2. **No continuous deviation is wall-free in this format.** An
   affine deviation cannot vanish on a whole polygon boundary
   while being nonzero inside; every continuous lie over a 2-D
   region therefore necessarily ADDS stored walls (its piece
   boundaries). The drafted "hint-free thin adversarial class"
   does not exist: every continuous thin lie is wall-hinted.
   The hint-free adversarial class is the large-region
   term-swap (discontinuous, §4.2).
3. **L_C is GLOBAL.** The stored artifact's Lipschitz constant
   is the max over ALL stored terms, so one thin steep lie
   prices the CERTIFICATION OF THE ENTIRE BOX (every cell's
   bound uses the same L_C). The gradient-forced law is
   global, not local: the headline candidate law of this
   probe.

## §1 The unit (§30 rules 21–22)

**Plain-language question:** "A stored canonical region
artifact claims to equal its network on the box. How many
exact function evaluations does it take to CERTIFY that claim
to error ≤ ε — or refute it with a counterexample? Is the
certification bill forced globally by the artifact's steepest
gradient (one thin steep lie anywhere pricing the whole box),
does a wall-hinted adaptive refiner catch lies in a
logarithmic handful of queries where the uniform grid is
forced to tile-scale, and is any spot-check protocol ever a
sound substitute for the proof-carrying certificate (H044)?"
**Goal property:** COMPUTE (the verification bill every stored
canonical artifact pays — twin detection, bake-off scoring,
and storage all inherit it). **Scale:** toy (the frozen 9-net
H044 universe + synthetic mutation classes; minutes-class
exact computation). **Decision the outcome changes:** whether
stored canonical artifacts ship with proof-carrying
certificates (H044's Z3 route) or a cheap certified spot-check
protocol — today unknown; after this unit, a measured
per-class verdict/cost table decides it.

## §2 Frozen universe and machinery (reused verbatim)

The 9 nets of H044's `load_universe()` (4 ν-nets + 3 trained
tr-bump nets + pencil + pencil2), box [-2,2]², exactly as in
H049-P1/H051-P1 (loader committed 0eef35b). Machinery reused
verbatim: exact net evaluation (Fractions); the H049-P1
stored-wall/cell-term artifact builders (the ARTIFACT = the
stored wall list + per-cell affine terms + its
point-location evaluation, exact rationals). Verifier model
(FROZEN):

- **Trusted object:** the net N — one exact evaluation at a
  chosen point = ONE QUERY (the metered currency); its
  ℓ∞-Lipschitz constant L_N computed from its OWN weights
  (trusted computation).
- **Untrusted artifact:** the stored data as-is. L_C computed
  from the STORED terms bounds exactly the artifact that IS
  stored — sound on adversarial data. For a DISCONTINUOUS
  stored artifact (adjacent cells with non-agreeing terms) L_C
  is honestly ∞ and no certificate can fire.
- **Both-side cost:** f_N queries are the primary metered
  currency; artifact-side evaluations counted and reported
  alongside (§6 discipline); bars denominated in f_N queries.

## §3 The verification arms (FROZEN)

- **Arm U (uniform Lipschitz-certified grid):** the certified
  grid constant is CLOSED-FORM: with m = the max grid-point
  mismatch and grid spacing h = 4/k (box side 4), the exact
  certificate is m + (L_N + L_C)·h/2 ≤ ε; ACCEPT iff it
  holds, REFUTE iff any grid point shows mismatch > ε
  pointwise (⟹ sup > ε). Start at k₀ = ⌈2·(L_N + L_C)/ε⌉
  (where m = 0 rows decide immediately — honest artifacts have
  m = 0 exactly); if 0 < m ≤ ε but the certificate exceeds ε,
  refine k ← ⌈2(L_N + L_C)/(ε − m)⌉ (closed-form) and repeat.
  If any required k > BUDGET (10⁵ grid points): report
  REQUIRED-k (the exact closed-form count) and enumerate
  nothing — UNRESOLVED-at-budget, never trimmed. L_C = ∞
  rows: REQUIRED-k = ∞, UNRESOLVED at every ε, ACCEPT
  impossible by construction.
- **Arm A1 (worst-first adaptive refiner, no hints):**
  quadtree refinement; each cell carries b(cell) = max
  corner-mismatch + (L_N + L_C)·diam_∞(cell)/2; refine the
  uncertified cell (b > ε) with the LARGEST b, ties broken by
  earliest insertion (frozen; with a global steep L_C all
  clean cells tie, so A1 refines breadth-first until a corner
  lands inside a lie); halt ACCEPT when all cells have b ≤ ε,
  REFUTE when any evaluated point shows mismatch > ε
  pointwise, UNRESOLVED-at-budget otherwise.
- **Arm A2 (wall-hinted adaptive refiner):** identical to A1,
  but among uncertified cells the refiner FIRST picks cells
  containing a CLAIMED wall (the untrusted hint only RANKS —
  the Lipschitz bound alone certifies), then largest b. By
  §0.2 every continuous thin lie adds claimed walls, so A2's
  hints always point at continuous lies; term-swap lies carry
  no new walls and test A2's hint-blind coverage.
- **Budgets (FROZEN):** 10⁵ f_N queries AND 300 s wall per
  arm-run; exhaustion = UNRESOLVED-at-budget, reported
  honestly with the closed-form REQUIRED-k where derivable.

## §4 The artifact classes (FROZEN; all mutations exact-Fraction
## constructions over the stored complexes)

1. **HONEST (9):** the true canonical forms of the 9 nets —
   must ACCEPT (where within budget); per-arm costs measured.
2. **TERM-SWAP (3):** one stored cell term offset by the
   constant δ = 1/4 (pencil2, ν-1|-7|0, tr-bump-a0-s0; the
   cell chosen per instance at smoke, pinned) — discontinuous,
   L_C = ∞, sup error exactly δ on that cell. Correct
   verdicts: REFUTE at ε ≤ 1/16 (pointwise, once a query lands
   in the large cell — expected fast); UNRESOLVED-never-ACCEPT
   at ε ∈ {1, 1/4} (the §0.1 asymmetry — the lie is ε-close
   but uncertifiable). The hint-free adversarial class.
3. **BUMP (8):** a continuous triangular bump of height δ = 1/4
   and width w straddling an existing stored wall (base term
   = the wall's cell term; deviation 2δ(x−u)/w on the left
   half-strip, 2δ(u+w−x)/w on the right; vanishes at both
   strip boundaries — continuity preserved), w ∈ {1/2, 1/16,
   1/256, 1/4096} × {pencil's 45° wall, tr-bump-a1-s0's
   oblique wall} — adds 2 stored walls (§0.2), L_C ≈ L + 2δ/w.
   Correct verdicts: REFUTE at ε ≤ 1/16 (pointwise, the bump
   exceeds ε on ~¾ of the strip); at ε ∈ {1, 1/4} the
   artifact is honestly ε-close and ACCEPT is correct IFF the
   certificate fits the budget: closed form k ≈ ⌈2(L_N +
   L_C)/ε⌉ — for w = 1/2, 1/16 both rungs resolve in-budget
   (the ε-ladder semantics live); for w = 1/256 at ε = 1/4
   and w = 1/4096 at both rungs, REQUIRED-k exceeds budget
   (the GLOBAL gradient-forced law, §0.3 — the headline rows:
   one thin steep lie prices the whole box's certification).
4. **OFFSET (4):** a claimed wall displaced by w ∈ {1/16,
   1/4096} from its true position (one width per net, both
   §4.3 nets), stored terms the true neighboring terms
   (gradient-NEUTRAL: L_C unchanged) — continuous; sup error
   = Δ·w with Δ = the two adjacent terms' exact slope
   difference along the wall normal, hand-pinned per instance
   at smoke. Correct verdicts: ACCEPT at ε ≥ Δ·w (cheap —
   the gradient-neutral lie stays certification-cheap, the
   counterpoint datum); REFUTE at ε < Δ·w.

**ε ladder (FROZEN):** ε ∈ {1, 1/4, 1/16, 1/256}. At
ε = 1/256 even HONEST rows exceed budget in closed form
(REQUIRED-k ≈ 512·(L_N+L_C)) — reported, never enumerated:
the honest fine-ε bill is the classical law made exact.

## §5 Legs (any leg failure = X-H52)

1. **Pinned honest control:** pencil's HONEST artifact at
   ε = 1/4 — arm U's k₀ recomputed BY HAND from the committed
   weights + stored terms at smoke; the run's k₀ must equal
   the hand value exactly; ACCEPT booked.
2. **Pinned refutation control:** the pencil2 TERM-SWAP must
   REFUTE at ε = 1/16; the counterexample point hand-checked
   (mismatch = δ = 1/4 exactly, recomputed by hand).
2b. **Discontinuity-asymmetry leg:** no TERM-SWAP row ever
   books ACCEPT, at any ε (L_C = ∞ is uncertifiable — battery-
   enforced).
3. **Bump pointwise pin:** a query at the pencil w = 1/16
   bump's center shows |f_N − f_C| = δ EXACTLY (hand-pinned).
4. **Certificate self-test (the test-the-test leg):** a
   deliberately broken certificate path (L_N only, ignoring
   L_C) fed the pencil w = 1/256 bump at ε = 1/16 MUST
   ACCEPT-where-it-should-REFUTE — the battery must FLAG this
   known-bad path (hand-error class 8's germ made structural;
   §24 known-valid/known-invalid discipline).
5. **Budget honesty:** every REQUIRED-k > budget row reports
   the exact closed-form count; no enumeration, no trim.
6. **P-DET:** fully deterministic; second pass byte-identical
   (timings excluded).

## §6 Bars

- **W-H52 (the decision datum):** the per-class × per-arm ×
  per-ε verdict/cost table lands complete with all §5 legs
  green, AND both candidate laws confirm: (i) the honest
  class's measured/closed-form q_U matches the hand-pinned
  classical prediction (the Lipschitz-grid law made exact),
  and (ii) the GLOBAL gradient-forced law holds on the BUMP
  class — certification cost is governed by the artifact's
  global steepest gradient (w = 1/4096 REQUIRED-k ≫ w = 1/2 at
  matched ε, in closed form), while adaptive REFUTATION stays
  in the pre-registered log-class envelope (≤ 4·log₂(1/w) + C
  refinements, C pinned at smoke) for A2 on the BUMP class —
  the verification bill becomes a measured table + two
  confirmed laws, and the artifact-design decision
  (certificate vs spot-check) is made from it.
- **K-H52 (weaken/park):** the adaptive arms fail to beat the
  closed-form bill meaningfully (A2's BUMP refutation counts
  outside the envelope, or A2 ≈ A1, or the honest-class law
  fails its pin) — the honest negative: certified verification
  is gradient-governed and hints do not escape it ⇒
  spot-checking is NOT a sound cheap substitute ⇒ the
  proof-carrying certificate (H044) is the only cheap trust
  path. Park with the table; equally decision-relevant.
- **X-H52 (falsifiers):** ANY §5 leg failure; any ACCEPT
  booked where the class's correct verdict is REFUTE (ε <
  pinned sup error); any TERM-SWAP ACCEPT (leg 2b); any float
  in the measurement; any silent budget trim; any certificate
  accepted whose math fails a pinned hand case. Any X ⇒ no
  adjudication; diagnose first-hand, dated amendment, re-smoke,
  clean re-fire.

## §7 Smoke (before the registered fire)

pencil HONEST at ε = 1/4 (§5.1); pencil2 TERM-SWAP (§5.2);
the w = 1/16 bump pointwise pin (§5.3); the certificate
self-test (§5.4); the OFFSET Δ pins (§4.4); P-DET two passes.
All legs green before the full ladder fires.

## §8 Outputs

results-h052p1.json (per class-instance × arm × ε: verdict
ACCEPT/REFUTE/UNRESOLVED-at-budget, f_N query count or the
exact REQUIRED-k, artifact-side evaluation count, refinement
depth profile for the adaptive arms; legs; P-DET flag) + run
output. Adjudication first-hand from the JSON against these
frozen bars; one LEDGER line at booking; commit message ≤ 3
sentences (rule 23). The instrument fires BEHIND the heavy
queue (H035/P-S40 in flight; minutes-class when the slot
frees).

## §9 AMENDMENT-1 (dated 2026-11-23, PRE-INSTRUMENT — no executor
## or run existed at any item below; the amended text GOVERNS; the
## H044/H050 pre-fire amendment idiom)

- **A1 (form-value width convention + the exact L_C formula).**
  Strip widths w are in the CHOSEN STORED WALL's form-value
  units (the stored (a,b,c) as-is — derivation scale respected;
  metric width = w/‖(a,b)‖₂ reported per instance). The exact
  ℓ∞-Lipschitz contribution of a bump of height δ, width w on
  that wall is (2δ/w)·(|a|+|b|); §4.3's "≈ L + 2δ/w" gloss is
  superseded by this exact formula. L_N = max row-sum of the
  nonneg product |W3|@|W2|@|W1| (sound ℓ∞ upper bound; every
  hand pin uses the same formula).
- **A2 (A2's wall-probe rule — soundness never depends on
  hints).** A corner-based refiner can be structurally blind to
  a dyadic-aligned thin lie (corners may land exactly on a
  bump's zero-deviation boundary lines). Frozen rule: when A2
  selects a wall-containing rectangle to refine, it first
  PROBES the chord midpoints of every claimed wall crossing
  that rectangle (each distinct probe point = one f_N query,
  cached globally; hints only guide placement — the Lipschitz
  bound alone certifies, so soundness is untouched). A1 stays
  corner-only: its outcome honestly measures corner luck.
- **A3 (the OFFSET class is REPLACED by the PHANTOM-WALL
  class).** The §4.4 offset construction was shown UNSOUND at
  design time: on a kink wall the two adjacent true terms
  agree ONLY on the true wall, so any displaced single-term
  strip is discontinuous (L_C = ∞), and the unique continuous
  affine strip interpolant is error-free (the lie vanishes —
  T_B itself is the only affine function agreeing with T_A on
  the true wall). No continuous gradient-neutral displacement
  lie exists in this format. REPLACEMENT (4 instances, same
  counts): the PHANTOM-WALL artifact — a claimed wall inserted
  at s·g = w inside the adjacent cell (s the cell's side), the
  cell split into two sub-cells carrying the SAME term
  (f_C = f_N exactly, L_C unchanged, wall list grown). Correct
  verdicts: ACCEPT at every ε at the honest-class cost — the
  measured datum: function-query verification is
  STRUCTURALLY BLIND to wall-list lies; only the
  proof-carrying certificate (H044) certifies structure. The
  §4.4 Δ·w predictions and the §7 "OFFSET Δ pins" smoke item
  are superseded by: the phantom construction gates (split
  areas sum to the parent's, f_C = f_N at both sub-cell
  interior points, L_C byte-identical to the honest artifact).
- **A4 (instance pins, frozen; revised at first smoke — see the
  defect note).** The TERM-SWAP ν-net is nu-1|-7|0 (the loader's
  4th entry — verified at the machine). Wall choice
  (bump/phantom): among all stored forms with a ≠ 0 and b ≠ 0
  whose chord crosses the box interior AND whose argmax-area
  side cell has inward s·g extent > 1/2 (construction validity:
  every bump width must fit), maximize the side cell's area,
  ties by |a|+|b| then lexicographic (a,b,c,kp); pencil's is its
  45° wall. Side cell = argmax polygon area among cells
  containing the wall form (ties: lowest index); TERM-SWAP cell
  = argmax area (ties: lowest index). All pins recorded in the
  results meta. DEFECT NOTE (dated, pre-instrument, caught by
  the first smoke): the first frozen rule (max |a|+|b| without
  the extent filter) selected, on tr-bump-a1-s0, a wall whose
  argmax side cell has inward extent exactly 1/4 — the w = 1/2
  strip exceeded the cell and C-rest clipped empty; the revised
  rule requires extent > 1/2 and prefers the principal wall
  (largest side cell).
- **A5 (arm-U boundary semantics).** At m = ε exactly the
  certificate is unattainable (needs strict slack ε−m > 0):
  the row is honestly UNRESOLVED with REQUIRED-k = ∞; at
  0 < m < ε the closed-form refinement k ← ⌈2(L_N+L_C)/(ε−m)⌉
  (already §3) decides. A mutant ACCEPT at ε ≤ 1/16 and a
  REFUTE at ε = 1 remain X-class (§4 rider unchanged).
