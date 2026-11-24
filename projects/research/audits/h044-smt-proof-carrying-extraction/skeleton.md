# PREREGISTRATION — H044 / P-C44: proof-carrying SMT extraction of
# the region complex + the extraction-vs-enumeration cost boundary

**Status: FROZEN at registration (clock-read at compose; see the
erratum note).** Executor:
`audits/h044-smt-proof-carrying-extraction/executor.py` (to be
committed with this skeleton; its sha16 recorded in STATE.md at
registration). Hypothesis record:
`hypotheses/H044-smt-proof-carrying-extraction.md` (scan verdict
SCOPED-NOVEL, `audits/scan-h044-smt-boundary-2026-11-24/report.md`;
the two load-bearing NEW characterizations orchestrator-verified
first-hand at the abstracts: JIT-PL 2510.17622 = B&B prototype
with per-leaf property certificates, not SMT, no complex-level
proof object; 2512.24339 = property-verification certificate
calculus over ℚ — the technology to build on, the complex never
its deliverable). Riders §7 BINDING. Results PROVISIONAL until
an independent second-hand adjudication lands.

**Clock erratum (recorded, never shopped):** the hypothesis
record's registration stamp reads 2026-11-24; the machine clock
at this skeleton's compose reads 2026-11-22 CET. The verbatim
clock at compose governs the dated layers below.

## §1 Plain-language question (§30 rule 22)

**"Can an off-the-shelf proof-producing SMT solver extract the
complete exact region complex of a small ReLU net on the box —
every affine piece with a machine-checkable certificate — and
where does that route's cost cross over the direct enumeration
the programme already uses? That crossover is the measured
boundary of when exactness is cheap."** Goal property: COMPUTE
(the §27-sanctioned boundary theory of when exactness is cheap)
+ INTERPRETABILITY (proof-carrying region certificates —
extraction checkable without trusting any solver). Scale: toy
probe (small rational nets, the pinned common box); real-net
claims explicitly NOT made (rider 2).

## §2 Universe (frozen; deterministic)

- **ν-nets:** the FIRST 4 ν-nets in the FE-P3/P-M45 construction
  order (`for w in M13.WS: for d in M13.DS: for nu in M13.NUS:`
  first 4; M13 pinned `1ca299738abdd867`).
- **Cohort nets (3, chosen for cost spread, deterministic
  tags):** `tr-bump-a0-s0` (light: 0.1 s), `tr-bump-a1-s0`
  (medium: 37.8 s), `tr-bump-a2-s1` (heavy: 208.4 s — the
  P-M45-measured worst net; the crossover's most informative
  row). Loaded via the WP-H corpus loader (`WPH.rebuild_corpus()
  + WPH.loader_controls(...)`; WP-H pinned `4c94b6a9390c8a7a`).
- **Pencil control (1, hand-known complex):** the P-M45 C1 net —
  f = ReLU(x−y) on [2,2,2,1] with outw = [1, 0] — whose complex
  is hand-derived and FROZEN from P-M45's C1 control: pinned-box
  walls = [(1,−1,0)], two dim-2 regions, terms {((0,0),0),
  ((1,−1),0)} (the machinery's nested (gradient, const) shape).
- **The box (BOTH arms):** the PINNED COMMON BOX [-2,2]² —
  identical to P-M45's AMENDMENT 1 (the WP-H comparison box,
  BOX = 2; per-net certified boxes differ and always contain
  it — the P-M45 first-hand finding; the same runtime override
  pattern; native M recorded per net as provenance).
- **The enumeration arm:** the frozen masked-form machinery
  `R.build` (reps.py pinned `25b56075435dc402`) — the strong
  recursive enumeration (rider 3 qualifies it), under the same
  pinned-box override.

## §3 The two arms (all arithmetic exact ℚ)

**Arm (a) — enumeration:** `R.build(net)` on the pinned box →
walls, pattern table, pieces, terms (the programme's standing
instrument).

**Arm (b) — SMT extraction with proofs:** the INDEPENDENT route.
Pattern space = UNIT patterns (s1 ∈ {0,1}^n1, s2 ∈ {0,1}^n2) —
NOT the machinery's wall patterns; the SMT arm's query count is
2^(n1+n2), independent of wall-arrangement complexity. For each
unit pattern σ: the closed pattern polyhedron = box ∧ h1-sign
constraints (s1_k=1 ⟹ W1[k]·x + b1[k] ≥ 0, else ≤ 0) ∧ h2-sign
constraints on the SUBSTITUTED affine pre-activations
(A_j^σ(x) = Σ_k W2[j][k]·s1_k·(W1[k]·x + b1[k]) + b2[j];
s2_j=1 ⟹ A_j^σ ≥ 0, else ≤ 0). Two checks:

1. **DIM-2 REALIZED ⟺ STRICT FEASIBLE** (a closed polyhedron has
   nonempty interior in ℝ² iff its strict relaxation is
   satisfiable): one Z3 QF_LRA query per pattern with ALL
   inequalities strict. sat → the pattern is dim-2-realized; a
   model point w = an exact interior witness (Z3 QF_LRA models
   are exact rationals; `RatNumRef.as_fraction()`).
   unsat → **the Z3 UNSAT PROOF TERM is the pattern's emptiness
   certificate** (serialized sexpr, stored per pattern). Every
   empty pattern carries a proof; the stored proofs are the
   COMPLEX-LEVEL COMPLETENESS certificate (the unit-pattern
   space covers the box; every non-realized pattern is
   proven empty — coverage argument recorded in §4).
2. **TERM + WITNESS CERTIFICATE (per realized pattern):** the
   term is the substitution-derived affine form
   T_σ(x) = Σ_j outw_j·(s2_j ? A_j^σ(x) : 0) + b3, in the
   machinery's ((g1,g2),c) shape. The machine-checkable
   certificate = three EXACT arithmetic checks per witness:
   (i) w satisfies every closed pattern constraint; (ii) w ∈
   box; (iii) f(w) computed by an INDEPENDENT hand-coded exact
   evaluator (layer-by-layer ReLU, Fractions — NOT the rp/masked
   machinery) equals T_σ(w). Term correctness on the whole cell
   rests on the substitution lemma (ReLU algebra, 4 lines,
   stated and proved in the record): on the pattern region the
   sign-substituted affine form IS f; the witness checks are its
   machine-verified instantiation — the certificate story
   declared exactly, never inflated.

**Solver (frozen at tooling smoke, 2026-11-22):** Z3 5.4.1
(pip `z3-solver`), `z3.Context(proof=True)`, per-query fresh
solver in the proof context (expressions created IN that
context — the cross-context cast trap recorded from the smoke),
QF_LRA, no timeouts (queries are LP-scale). Proof format: the
Z3 proof-term sexpr (unit-resolution over asserted hypotheses +
th-lemma LRA theory lemmas) — **the DECLARED EQUIVALENT of the
Reluplex/Marabou-lineage proof-producing arm (rider 3): a
general-purpose proof-producing SMT solver over exact ℚ-LRA.**
Proof sexprs measured byte-stable across repeated solves at the
smoke (2/2 identical); the executor re-asserts determinism
(S12).

## §4 The agreement check (the cross-validation)

Both arms' complexes are canonicalized to the SAME comparison
object — the canonical TERM MAP (piece-structure-free, so the
arms' differing internal partitions never cause spurious
mismatch):

- **Real walls:** the walls across which the term changes. Arm
  (a): P-M45's real-wall classification of R's stored walls
  (XOR-bit test on realized pattern pairs with different
  pieces). Arm (b): collect the constraint hyperplanes from the
  realized unit patterns, canonicalize each line independently
  (leading nonzero coefficient +1, sign-canonical, (a1,a2,c)
  triple), keep those separating different-term witnesses.
  The two wall SETS (canonical triples, sorted) must be EQUAL.
- **Real-pattern keys + term map:** for each realized unit
  pattern, its side-bits per real wall evaluated AT THE WITNESS
  (interior ⟹ no zero evaluations ⟹ well-defined bits) →
  W-bit key; map key → term. Same-key patterns must agree on
  the term (assert; violation = X-class — the P-M45 §4
  convexity claim tested by an independent instrument). Arm
  (a): R's table + pieces → the same key → term map. The two
  term maps must be BYTE-EQUAL after canonical serialization
  (Fractions as num/den strings, sorted keys).
- The piece partition is NOT compared (it is machinery-internal;
  the term map is the function-level object — declared, never
  hidden).
- **Coverage (completeness of the SMT complex):** every interior
  box point with all pre-activations nonzero lies strictly in
  exactly one unit pattern (dim-2 realized); points on kink
  boundaries lie in the closure of adjacent dim-2 patterns.
  With every non-realized pattern carrying an UNSAT proof, the
  dim-2 cells + closures cover the box — the complex is
  complete. Recorded in the record; not re-proved per net.

## §5 Legs

1. **CONTROLS (any failure = X-H44):**
   - C1 pencil: the pencil control's complex must equal the
     FROZEN hand-derived object from both arms (walls
     [(1,−1,0)]; key set {0,1}; terms {((0,0),0),((1,−1),0)}).
   - C2 RED-witness: a deliberately perturbed witness (w + 1 on
     one coordinate, outside the box) must FAIL check (ii); a
     perturbed term (gradient +1) must FAIL check (iii). The
     exact checks catch what they claim to catch.
   - C3 RED-wall: removing a real wall from arm (a)'s set (or
     adding a phantom) must make the agreement check FAIL (the
     comparator is not vacuous).
   - C4 solver reproducibility: the proof context is fresh per
     pass; repeated extraction of one net byte-identical
     (proofs + witnesses + term map).
2. **GATES (any failure = X-H44):**
   - AGREEMENT: per-net wall-set equality + byte-equal term
     maps on ALL 8 universe nets (the first independent
     cross-instrument validation of the programme's central
     object; disagreement = the falsifier, §6).
   - Certificate integrity: every non-realized pattern carries
     a nonempty stored UNSAT proof; every realized pattern
     passes checks (i)–(iii); counts recorded.
   - Loader controls (WP-H pattern); P-DET: the FULL
     measurement twice in-process, byte-identical JSON (no
     floats/timestamps; Fractions as strings).
3. **MAIN:** the CROSSOVER TABLE — per net: arm-(a) CPU time,
   arm-(b) CPU time (extraction incl. proof serialization),
   ratio, query count, realized/empty pattern counts, total
   proof bytes, witness-check count; plus the agreement verdicts
   and certificate counts. Corpus summary (max/mean ratios per
   class).

## §6 Bars (frozen; lean adjudication per §30 rule 27)

- **W-H44 (the decision datum):** the crossover table lands with
  full agreement. EITHER cost direction is a boundary datum:
  SMT cheaper on heavy-arrangement nets ⇒ the proof-carrying
  route is the cheap exactness boundary's crossover point
  (decision: cross-validation and heavy-net extraction work
  goes SMT-first; the machinery keeps the canonical-storage
  role); enumeration cheaper everywhere ⇒ the machinery stands
  as the only cheap exact route at this scale (decision: the
  boundary theory records its first measured table; SMT remains
  the audit instrument). Agreement holding ⇒ the region
  machinery is cross-validated by an independent instrument —
  de-risking every downstream canonicity claim that rests on it.
  All arms change decisions; none is null.
- **K-H44 (park):** the SMT arm cannot complete the frozen
  universe (solver/proof production impractical within the
  ceiling on every net) ⇒ the honest negative boundary datum:
  proof-carrying extraction is NOT cheap at this scale —
  registrable per §13, no adjudication of direction.
- **X-H44 (falsifiers):** ANY per-net disagreement (wall sets or
  term maps differ) — the instrument falsifier: either the
  machinery or the SMT arm is wrong, load-bearing either way;
  any certificate-check failure (C2-style failure on a REAL
  witness); the same-key-different-term assertion firing;
  loader-control failure; P-DET divergence; crash (exit 2).
  Any X-H44 ⇒ no adjudication; diagnose, dated amendment,
  re-smoke, clean re-fire.

## §7 Binding riders (from the scan; carried verbatim)

1. Mandatory citations: 2510.17622, 2512.24339, APTP (NeurIPS
   2025), Isac et al. 2022, 2401.11188, 2111.08922, Serra 2018,
   Montúfar 2014; positioned explicitly as "extraction with
   proofs, distinct from property verification and from count
   bounds".
2. Toy-scale-only scope, justified by #P-hardness of counting
   (2505.16716); no claims beyond measured instances.
3. The SMT arm must be proof-producing (Reluplex/Marabou lineage
   or declared equivalent — Z3's proof terms are the declared
   equivalent, §3); the enumeration arm must be the strong
   recursive/BFS algorithm — the frozen masked-form machinery
   qualifies.

## §8 Cost, smoke, and fire

Measured basis (P-M45's pinned-box timing probe, 2026-11-22):
R.build costs 0.1 s (a0-s0) / 37.8 s (a1-s0) / 208.4 s (a2-s1);
the 4 ν-nets build in ~0 s; the SMT arm's per-net cost is
2^(n1+n2) LP-scale queries + proof serialization (smoke-measured
at registration; recorded in the executor's smoke log). Whole-job
ceiling **1800 s process_time** (two P-DET passes over a ~250 s
enumeration side + the SMT side; margin >60%). Smoke battery
(SMOKE_ONLY): pins; loader controls; C1 pencil (both arms vs the
frozen object); C2 RED-witness/term; C3 RED-wall; C4 solver
reproducibility; the agreement gate on the pencil + 1 ν-net;
proof-nonemptiness count; P-DET on the subset. Fire (only after
smoke green): `cd audits/h044-smt-proof-carrying-extraction &&
nice -n 19 python3 executor.py > run-output-h044.txt 2>&1`.
Exit 0 clean / 1 X-H44 / 2 crash. The probe is independent of
the heavy chains (P-S40 → P-V41 → FE-P3; H035 → exp-046) and of
P-M45 (in flight at this skeleton's freeze — its landing
adjudication is unaffected and unaffected by this).

## §9 DATED AMENDMENTS 2026-11-22 (registration-time, executor
## authoring; append-only, the frozen text above never retro-edited;
## the amended text governs)

**AMENDMENT 1 (b3 convention):** FE-P3's recorded instrument
fact is load-bearing here — the tropics region terms EXCLUDE the
output bias b3, and the exp-024 cohort nets have b3 != 0. The
agreement comparison therefore adds b3 to the MACHINERY-side
terms (mech_term_true = machinery term + b3); the SMT arm's
terms and its f(w) == T(w) certificates use the TRUE function
(b3 included). The pencil and nu-nets have b3 = 0 (invisible
there). Without this the two arms' term maps could not be
compared on the cohort.

**AMENDMENT 2 (real-wall semantics = term change, both arms):**
a wall is REAL iff the TERMS change across it (the function-
level kink), not iff the machinery's piece indices differ. On
R's complexes the two conventions coincide for adjacent
patterns (pieces are adjacency-merged equal-term unions — the
P-M45 C3 evidence: 4 canon pieces, 3 deduped floor terms), and
the executor ASSERTS the coincidence per net as an instrument
cross-check (divergence = X-class). Arm (b) implements the
test as a cell-graph BFS over its OWN candidate lines: an edge
across a line connecting different-term realized cells marks
it real — exactly parallel to the machinery's pattern graph,
over independently derived walls and an independent
(strict-feasibility SMT) realizability oracle.

**AMENDMENT 3 (degenerate units; candidate completeness; P-DET
scope):** a degenerate h2 pre-activation form (A_j identically
0 for a given s1) admits NO strictly-feasible unit pattern (0>0
and 0<0 are both unsat), so the dim-2 region behind it carries
no stage-1 witness — the cell BFS recovers it (the pencil
control itself exercises this on its x-y<0 half), the witness
term derived from the exact unit signs at the witness
(degenerate units contribute 0 either way; asserted — a witness
on a NON-candidate kink line is an X-class completeness
failure). Candidate lines therefore include the A_j lines of
EVERY h1-feasible s1 (not only stage-1-realized patterns), so
no kink line is missed; |C| <= n1 + 2^n1 * n2 (small — at most
14 for [2,2,3,1], 36 for [2,4,2,1]). The completeness
certificate remains the per-empty-STRICT-pattern UNSAT proofs
(closed unit patterns cover the box; dim-2 cells are all found
by the BFS — the arrangement cell graph inside the box is
connected). P-DET scope: the DETERMINISTIC CORE (complexes,
counts, proof hashes — no timings) is the byte-compared object;
CPU timings are pass-1 measurements reported alongside, never
part of the comparison (they are nondeterministic by nature).

**AMENDMENT 4 (2026-11-22, registration-time; from the first
cohort cost probe + first-hand instrument checks — the amended
text governs):**

**(a) THE ν-NET COLLAPSE (first-hand finding):** every
`net_wnu(w, δ, ν)` computes f ≡ ReLU(y) — the W2 rows `[1, −ν]`
appear twice and cancel exactly under `w3row = [1, −1, 1]`
(hand-verified at sample points). The first-4 ν universe leg is
therefore 4 IDENTICAL trivial complexes {wall (0,1,0)} — kept
frozen (they exercise h1-feasible-but-function-irrelevant
candidate lines, a real classification test), never claimed
informative beyond that.

**(b) DERIVATION-SCALE WALLS CONFIRMED (FE-P3's recorded
instrument fact, now first-hand on this probe's universe):** the
machinery stores region walls in DERIVATION SCALE, not primitive
form. First-hand evidence: the pre-fix a1-s0 probe pair
DISAGREED (the machinery's raw stored walls vs the SMT arm's
primitive-canonicalized lines). Fix (in the executor): the
machinery side primitive-canonicalizes every stored wall
(canon_line) and tracks ORIENTATION — a negative scale factor
inverts the bit convention (stored affine > 0 = the primitive
affine < 0 side); each stored wall asserted a scalar multiple of
its primitive form. The SMT side's key-bit ranking is likewise
fixed to rank by the SORTED PRIMITIVE real-wall list (candidate
order is not the ranking; the defect was invisible on 1-wall
nets and would have broken multi-wall agreement, e.g. a2-s1's
10 real walls).

**(c) PENCIL-2 ADDED (the informative constructed control the
collapsed ν-leg cannot provide):** the P-M45 C3 net verbatim —
f = ReLU(x−1) + ReLU(x+1) − 2·ReLU(x) on [2,3,3,1], three
interior walls x = −1, 0, 1, the term (0,0,0) revisited on two
NON-ADJACENT pieces. Hand-derived frozen complex: real walls
sorted [(1,0,−1), (1,0,0), (1,0,1)]; term map {0: (0,0,0),
1: (1,0,1), 3: (−1,0,1), 7: (0,0,0)} (key bits ranked by the
sorted wall list, bit 1 = affine > 0). Smoke battery extended
(S4b/S5b): both arms must reproduce it byte-exactly.

**(d) MEASURED COST BASIS (first-hand, the probe):** SMT arm
1.5 s (a0-s0) / 3.6 s (a1-s0) / 11.5 s (a2-s1) vs R.build
0.1 / 38.6 / 208.4 s — the crossover's headline row: the
heavy-arrangement net is SMT-favored ≈ 18×. Full-run estimate
≈ 530 s ≪ the 1800 s ceiling (§8 stands). Declared: a0-s0 has
ZERO stored walls on the pinned box (its kink lines lie
outside [-2,2]²) — its agreement is trivial, never shopped as
evidence of instrument strength; the informative rows are
pencil-2, a1-s0, a2-s1.

**AMENDMENT 5 (2026-11-22, post-landing X-H44 diagnosis + fix; the
amended text governs; bars/universe/all other amendments
UNCHANGED):** The first full fire exited 1 (X-H44: P-DET
divergence). First-hand scratch diagnosis (audits/
h044-smt-proof-carrying-extraction/diagnose-x-h44.py: two
in-process FULL measures, leaf-level diff of the byte-compared
records; evidence preserved as diagnose-output-x-h44.txt +
diagnose-x-h44-pass1.json + diagnose-x-h44-pass2.json): EXACTLY 9
leaves differ — ALL of them the crossover table's timing strings
(t_R_ms, t_SMT_ms, SMT_over_R for the three tr- nets);
every complex/count/proof-hash/agreement/gate leaf is
byte-identical between the passes. ROOT CAUSE: the full-mode
crossover table wrote per-pass CPU timing measurements into
rec["stats"] — the record that AMENDMENT 3 registered as the
timing-EXCLUDED deterministic core ("CPU timings are pass-1
measurements reported alongside, never part of the comparison").
The P-DET tripwire worked as designed; the defect was placement,
invisible to smoke because the crossover block is subset-gated
(`if not subset`) and smoke's S10 ran on the subset only — the
same class as P-M45's X (a full-run-only class absent from the
battery). FIX (executor): (1) the crossover table moves to the
pass-1 timings channel — its registered home — and remains in
results-h044.json under timings_pass1.crossover for the W-H44
crossover arm (which reads its numbers from there); (2)
measure() ends with a structural assertion that the serialized
deterministic core contains no "_ms" leaf, valid in BOTH modes,
so this class fires at pass 1 (~270 s) instead of a silent
cross-pass divergence after 542 s; (3) smoke S11 added (battery
13 checks) exercising the same invariant in subset mode.
Re-smoke must be 13/13 green, then the clean re-fire per the
X-protocol (fix → dated amendment → re-smoke with the failing
class permanently guarded → clean re-fire).

**AMENDMENT 6 (2026-11-22, post-landing X-H44 SECOND finding + fix; the amended text governs; bars/universe/all other amendments UNCHANGED):** After AMENDMENT 5's clean re-fire, P-DET passed (the deterministic core is byte-identical; the timing-leak fix worked) but the gate check found fails:1 — net nu-1|-7|0, error COMPLEXES DISAGREE. First-hand diagnosis (audits/h044-smt-proof-carrying-extraction/diagnose-nu-disagree.py + diag-nu-1-7-0-{mach,smt}.json): the machinery (arm a) correctly finds 1 real wall {y=0} and 2 cells; arm (b) returned an EMPTY complex — 0 real walls, 0 realized cells, all 32 unit patterns proven empty. Root cause (read first-hand from the net's weights): unit 0's preactivation x−7 is strictly negative everywhere on the box (never active), so every s1[0]=1 pattern is UNSAT; under every remaining pattern, second-layer units 0 and 1 have A_j ≡ 0 identically (W2 rows (1,0),(1,0) with the dead contribution), and 0 satisfies NEITHER strict sign — so EVERY strict pattern is UNSAT and arm (b)'s cell BFS, seeded ONLY from realized patterns, never started. The pencil's degenerate half (S4/S5) was covered only because SOME strict pattern existed to seed the BFS across the wall — the seeding gap was a full-run-only class (the third instance: a class absent from the battery because the subset's first nu-net, nu-1|-7|−2, does not exercise it). FIX (executor): arm (b) seeds ALSO from every h1-feasible sign vector — for each, a witness strictly off ALL candidate lines exists (the s1-region is open convex nonempty; finitely many lines cannot cover it) and seeds a cell; the box's arrangement-cell adjacency graph is connected, so any seed reaches every cell; the BFS, the term certificates, the degenerate-A_j witness branch (s2 = 0, contributing 0 either way — EXACT since ReLU(0)=0), and every in-measure X-class guard are UNCHANGED. A guarded all-zero fallback covers the argued-impossible no-seed case (all-degenerate W1 → no candidate lines → the box is one cell). Smoke S12 added (battery 14 checks): the degenerate net joins the subset and its arms must AGREE with exactly 1 real wall and 2 realized cells. The X-protocol chain repeats: fix → dated amendment → re-smoke with the class permanently guarded → clean re-fire.
