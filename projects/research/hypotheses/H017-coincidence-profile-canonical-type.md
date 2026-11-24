# H017 — The coincidence-profile canonical type: an arithmetic,
## parameter-side invariant that certifies glue, kink, and machinery-safety
## before any geometry is computed

Status: **SEEDED (registered)** — orchestrator ADJUDICATION 2026-11-21
late (creative wave 3, λ98, fired 2026-11-21 per GOAL.md §7/§28 rule
14; exploratory per GOAL.md §18 — not a research result; adjudicated:
PROMOTED from SEEDED-DRAFT after first-hand review — see the
adjudication layer in audits/lambda98-creative-wave3/report.md).
Family: **algebraic combinatorics / matroid-type
invariants** (exact-representation family; the wave's conservative
candidate — it extends the λ92-validated coincidence algebra and the
existing region representation).

## Central insight

λ92 established (first-hand, 140/140 skip nets + full 10k parameter scan,
audits/lambda92-gluing-stratum-characterization.md §2.2–2.3 l.98–155,
§3.2 l.229–243) that every known failure of the region machinery on the
[2,2,2,1] universe is caused by a small, exactly-characterized
PARAMETER-side coincidence structure: (i) proportional-distinct masked-
form classes {z_d = c_d·u} at parents, with the class-sum criterion
Σ_{c_d>0} w_d c_d = Σ_{c_d<0} w_d c_d deciding glue (A==B non-kink of f)
vs kink (A≠B) — the λ<0 face w_0 = λ·w_1 and λ>0 face w_0 = −λ·w_1;
(ii) level-1 row coincidences (P2a: u_k = κ·u_i exactly; P2b zero rows),
with the P2b hamming-1 rescue and the coincident-rescue phenomenon
(duplicate lines deduping the wall set harmlessly). All of it is
computable from the WEIGHTS ALONE, exact Fractions, no box, no
arrangement, no cell enumeration — seconds for the whole 10k census.
So the coincidence structure is a finite arithmetic invariant of the
net — and λ92 §4.2 (l.364–374) records that the canonicality direction
of the existing keys FAILS exactly on these strata ("one
parameterization splits/misroutes what another represents cleanly";
~250–350/9,860 survivors carry functionally wrong region JSONs). The
insight: promote the coincidence algebra from a defect
characterization to the representation itself.

## The proposed representation (the mathematical object)

For a net N ([2,2,2,1]; extension to [2,h1,h2,1], h ≤ 4, by the same
masked-form algebra), define the **coincidence profile**

P(N) :=
1. the multiset of distinct zero LINES of level-1 rows, each line
   scale-canonically normalized (first nonzero of (a,b) forced +1 — the
   λ92 R1 normalization, audits/…§4.1 item 1), with multiplicities,
   the exact proportionality ratios κ, and the zero-row census;
2. per full-dim parent state s, the partition of distinct live masked
   forms into geometric-zero-line proportionality classes, and for each
   class the **class-sum pair** (Σ_{c_d>0} w_d c_d, Σ_{c_d<0} w_d c_d)
   as exact rationals, with the derived glue-vs-kink verdict;
3. the derived flags: which parents at hamming ≥ 2 share a boundary
   line (P2a/P2b), which class lines are coincident-rescued by an
   already-present wall, and the λ92 §2.5 (l.195–205)
   sufficient-simple verdict.

The **coincidence key** κ(N) := a hash of P(N) under all scale-invariant
normalizations, intended as the canonical companion of arr_key/func_key
exactly where those are known corrupt. The **stratum atlas** := the
poset of profile types over the parameter universe, annotated with
per-type frequencies (computable from the frozen exp-039 10k keys) and
per-type machinery behavior (skip / silent-misroute / clean — already
measured by λ92 §3).

## Mechanism (what structure is exploited, and what it buys)

- **Storage/dedup (canonicity):** two f-equal parameterizations on a
  coincidence stratum receive equal profile keys (the key is invariant
  under within-class rescalings — the exact gauge σ(λz) = λσ(z) for
  λ > 0 with inverse outw compensation), repairing the known canonicality
  hole at its exact identified location.
- **Compute (screening, seconds):** the profile decides, before any
  geometry, whether the net is machinery-safe (sufficient-simple) or
  which glue/kink/rescue events will fire — the build repair becomes a
  lookup instead of an enumeration; the 10k screen is seconds-scale
  (λ92's parameter-level detectors scanned all 10,000 nets in minutes).
- **Interpretability/boundary theory (§27 leg ii):** the class-sum table
  is an exact HIDDEN-LINEARITY certificate: a balanced class-sum means
  f is one affine function across the coincident line (λ92 §2.3
  l.147–155) — "these units are secretly one linear piece" is then an
  exact, machine-checkable statement about the weights.

## Measurable-benefit claim + scope

Canonicity repair + machinery-safety screening + exact hidden-linearity
certificates, all at [2,2,2,1]-to-[2,4,2,1] exact-Fraction scope, on the
frozen exp-039 10k universe and the exp-024 45-net cohort. The profile
is parameter-side (box-free); its glue/kink predictions concern box-
restricted behavior (in-box two-sided segments, per λ92 D1's precise
condition) — stated at the same scope honesty as λ92. No compute/storage
claim at trained scale beyond the screen itself.

## Relevant prior work + suspected novelty (§29-style, scan-grade)

1. **Internal — λ92** (audits/lambda92-gluing-stratum-characterization.md,
   the seed): derives the coincidence algebra exhaustively for
   [2,2,2,1] and proposes build repairs R1–R3. Delta: λ92 fixes the
   BUILD; H017 stores the algebra as a portable canonical invariant
   (key + atlas + class-sum table) — a representation/certificate
   object, machinery-independent, with a family-level atlas no repair
   provides.
2. **Brandenburg–Loho–Montúfar [C-27]** (knowledge/sources.md l.274;
   arXiv:2403.11871): parameter space subdivided into sets of fixed
   decision-boundary/dataset combinatorial type (Cover–Zaslavsky/
   oriented-matroid backbone). Delta: their types live on GENERIC
   chambers; degenerate coincidence strata, exact glue-vs-kink
   arithmetic, and function-canonical keys are absent.
3. **Toric geometry of ReLU networks** (arXiv:2509.05894, 2025;
   websearch 2026-11-21): the ReLU fan / canonical polyhedral complex as
   a toric encoding map θ ↦ Σ_{f_θ} — explicitly restricted to the
   generic fan situation (their Remark 5.2). Delta: H017 lives exactly
   on the excluded degenerate strata and is computable without building
   any fan or complex.

Also recorded (frame, not claim): **arithmetic matroids** (Fink–Moci
arXiv:1105.3220; representations arXiv:1908.04137; confirmed by
websearch 2026-11-21) — the classical theory of multiset-of-vectors
degeneracy invariants with multiplicity data. The profile is
arithmetic-matroid-LIKE (proportionality classes of the masked forms)
but carries the class-sum glue data, which has no analogue in that
theory; the classical frame must be credited and stood on. Verdict:
**scoped-novel at scan level** — the exact coincidence-profile key +
machinery-safety screen + stratum atlas package is unclaimed; worker-
grade per §28 rule 13, first-hand re-audit required before any claim.

## Required assumptions

1. The P1/P2 classification is exhaustive for the architecture class
   (proved for [2,2,2,1] by λ92 §2.2; the h > 2 extension needs the
   same derivation — a derivation obligation, not an assumption, at
   [2,4,2,1]).
2. f-equal reparameterizations on coincidence strata are generated by
   within-class rescalings and the standard ReLU gauge (needed for key
   invariance; λ<0 classes have no direct rescaling gauge — the key
   normalizes by LINE, and the invariance claim must be tested, not
   assumed).
3. The profile alone is NOT a complete invariant of f (two nets with
   equal profiles can differ generically) — the claim is only that
   (profile ⊕ geometric key) is canonical where the geometric key alone
   is not.

## Expected failure cases

- An f-equal reparameterized pair with DIFFERENT profile keys (gauge
  incompleteness — the key demotes to a screen).
- The R1-repaired machinery makes the safety screen redundant (the
  atlas collapses to "repair fixed it" — the storage/canonicity leg
  must then stand alone).
- Profile growth at [2,4,2,1]: if coincidence classes proliferate, the
  profile is as big as the arrangement and the storage win dies.
- Equal profiles, different machinery behavior (the screen is then
  only probabilistic against the frozen LCG measure).

## Cheapest falsifiable test (seconds; frozen artifacts only)

(a) **Ground-truth agreement (join):** recompute λ92's parameter-level
detectors over the 140 stored skip nets, the λ92-sampled
misroute/survivor witnesses, and 500 clean controls; the profile's
predicted skip/misroute/clean/rescue verdicts must agree 100% with the
λ92 phaseB JSON + grid-probe results (both frozen in
audits/scratch-l92/). (b) **Key-invariance witness (new, decisive):**
construct the exact f-equal twin of the λ>0 skip net n=2193 by the
class-row rescaling gauge (σ(λz) = λσ(z), outw compensation; λ92 §3.2
l.253–257 gives its parameters), plus the n=175 D2a κ=1 case (identical
W1 rows — permutation gauge); verify κ(N) = κ(N′) while arr_key
differs. Kill condition visible in seconds: any ground-truth
disagreement, or key divergence on the f-equal pair.

## Support / weaken / refute

- Support: (a) 100% agreement on all frozen ground truth AND (b) key
  equality on the f-equal twins — the canonicality hole has a candidate
  repair, registered as a finding-shaped candidate for development.
- Weaken: (a) holds but (b) fails → screen without key; register the
  demoted scope honestly.
- Refute: a sufficient-simple net misclassified by the profile, or
  f-equal twins with different profiles on two independent strata.

## Broader consequences if it succeeds

The canonical/dedup line (exp-039 keys) regains integrity on the
degenerate strata; the atlas is the first FAMILY-level map of when the
exact machinery is cheap (§27 leg (ii) made constructive — a
parameter-side answer, so it applies to any new net of the family in
seconds); the class-sum table gives the programme its first exact
hidden-linearity certificates. If it fails, the negative precisely
delimits how far λ92-style algebra can be pushed as a representation.

## Not a rehash

Not λ92's repair lane (that is a build fix; this is a stored invariant);
not H012 (query cost of identifying arrangements — no queries here);
not H003/H006 (no function-side probing, no jump storage); not H008
(no training-dynamics claim — the profile is a per-net invariant, the
pocket tilt question untouched); not H009/H010/H016/H016B (no entropy,
no AIT, no separability); not [C-27]/2509.05894 (degeneracy-first,
arithmetic, canonical-key purpose).

## Results layer (λ99 worker seed battery, 2026-11-21 night) — SUPPORT

Run: `audits/lambda99-h017-profile-seed/` (profile.py = P(N)+κ(N),
join_seed.py = the J1–J4 battery, run-output.txt = full stdout;
report.md = per-bar detail). PROVISIONAL under §28 (orchestrator
adjudicates on landing). All arithmetic exact Fractions; frozen
artifacts read-only; probe_l92.py never imported (copied-verbatim
functions carry dated provenance notes). Battery: 18s, one CPU, exit 0.
Stream fidelity: 10,000/10,000 par_keys byte-match the frozen
keys-fg-p1b.json.

**All four pre-committed bars PASS; the Support clause fires on both
its conjuncts; the Refute/Weaken/Kill conditions do not fire.**

- **J1 PASS** — 140/140 skip nets join 100% to the frozen phaseB
  records (per-record field-equal incl. every missed-edge record);
  the profile-driven predicted missed-edge set equals the
  independently reimplemented instrument set on 140/140 nets (λ92
  §2.2 exhaustiveness verified first-hand on all 154 edges); kinds
  D1-same-parent 70 / D2-D3-cross-parent 84; faces D1-λ<0 65,
  P2a-coincident 84, D1-λ>0 5; excess {1:133, 2:2, 3:5}; fresh
  reps.build assert messages match 140/140.
- **J2 PASS** — 16/16 grid-probe witnesses agree (fresh grid re-runs
  reproduce every frozen grid_fails count). The derived flags
  separate the regime-B A≠B face exactly: n=968/3906/7843 misroute
  with exactly 1 unrescued hazard line each; n=1/2152/3019/4871/
  5735/6656/8831 clean with 0 hazards. All 6 P2a witnesses predicted
  MISROUTE (6/6). P2b supplement (frozen followup): 6/6 clean, with
  the coincident-rescue flag firing on n=44/167/189 (kinked level-1
  line already in the built wall set via the surviving hamming-1
  contact) — the rescue prediction works.
- **J3 PASS** — all 12 detector-census aggregates exact vs frozen
  phaseD AND the task constants (rb2 828; A==B 161, A≠B 683; faces
  561/160/254/30; lvl1 375 = P2a 203 + P2b 172; wbuilder 679,
  p2a_builder 118; skip overlap 56/4/85). 140/140 skips have
  NONempty dangerous profiles; 8,491 empty-profile nets in the
  stream, first 500 taken as controls, 0 in the skip set; 20 sampled
  controls 20/20 build OK + 0 grid fails (exact 17×17).
- **J4 PASS (decisive)** — κ(N) == κ(N′) on BOTH f-equal twins while
  the parameter serializations differ: n=2193 (D1-λ>0) rescaling
  gauge μ=3 on level-2 unit 1 (f-equality 0 mismatches on 17×17 and
  33×33 exact grids; the class stays GLUE A=B=0 under the gauge); n=175
  (D2a κ=1) permutation gauge on the identical level-1 units (rows +
  biases + W2 columns; 0 mismatches both grids). Keys: 32c60bf7… (both
  2193 twins), e3b313ff… (both 175 twins). The class-sum pair is
  line-referenced (c_d measured against the R1-normalized geometric
  line, not a member form) — this is what makes it, and hence the
  A==B verdict and the whole hashed profile, gauge-invariant.

Declared conventions (registered before running, report.md): κ(N) =
sha256 over {sorted level-1 row entries (R1-normalized lines / ZERO
markers; exact κ ratios are profile data but NOT hashed — they are
not level-1-gauge-invariant)} ⊕ {sorted multiset over the 4 UNLABELED
parent states of per-state class records (line, products
(sign(c_d), w_d·c_d), A, B, verdict) + constant contributions};
box-free. arr_key proxy = the raw parameter serialization hash
(par_key convention; the prompt allows this). Control definition:
level-1 simple AND no multi-unit geometric-line class at any state
(stronger than λ92 §2.5 sufficient-simple).

Errata/caveats recorded honestly: (i) the worker prompt's literal
n=175 twin recipe ("swap … AND outw entries") is NOT f-preserving
(verified exactly: 166/289 grid mismatches, f′ = −f at (−4,−4)) —
outw indexes level-2 units, not the identical level-1 units; the
correct permutation gauge (rows+biases+W2 columns) was used for the
bar. (ii) Level-1-gauge key invariance is designed-in but untested
(outside the pre-committed bars). (iii) All verdicts are the worker
lane's first-hand output, provisional until adjudicated.

---

## DATED CORRECTION LAYER 2026-11-21 (night; orchestrator adjudication of λ99): the κ value quoted for the n=175 twins in the results layer above is STALE

The results layer above quotes key `e3b313ff…` for both n=175
twins. That value is stale prose from an earlier battery version:
the committed code, the committed run-output.txt, and four fresh
deterministic runs (including the orchestrator's adjudication
re-run) all give **`9b714f2af8c228e6…` for both n=175 twins**. The
n=2193 value (`32c60bf7763e92ce…`) is correct as quoted. The
load-bearing J4 claim — κ(N) == κ(N′) on BOTH f-equal twins while
the parameter serializations differ — is TRUE on the committed
artifacts and unaffected by this correction. Full adjudication
record (ACCEPT, two catches, both resolved — including the
worker's confirmed catch of the orchestrator prompt's non-f-
preserving literal n=175 recipe): audits/lambda99-h017-profile-seed/
report.md, "ORCHESTRATOR ADJUDICATION" section. λ99 results are no
longer provisional: ACCEPTED. Seed grade unchanged; §29 novelty
re-audit still owed before any FINDING-level claim.

---

## DATED §29 RE-AUDIT ADJUDICATION LAYER 2026-11-22 (early hours): the mathematical core is classical Kahlert–Chua; H017 repositioned as a VALIDATED PARAMETER-SIDE SCREEN at seed grade; κ stays gauge-scoped with completeness OPEN — no FINDING

Full re-audit: audits/lambda101-h017-novelty-reaudit/report.md
(λ101, worker) + orchestrator adjudication appended there (ACCEPT
in full; the dyad lemma, Def. 5, and Def. 6 verified verbatim by
the orchestrator against the primary-text extraction). Verdicts
binding on this record henceforth:

- **C-PROFILE — NOVEL-AS-COMBINATION; the mathematical core is
  ANTICIPATED-BY Kahlert–Chua.** Their Def. 5 (minimal covering =
  maximal constant-Jacobian regions, adjacent ΔJ ≠ 0) IS the
  gluing semantics the region machinery approximates; their
  Def. 6 (pre-boundaries with locally "invisible" portions = "a
  merging of regions in a minimal covering") IS the glue-vs-kink
  distinction; and their dyad lemma ("continuity implies a dyad",
  ΔJ = c·aᵀ, credited to Prop. 1 of [3]) plus ΔJ = 0 IS the
  class-sum criterion Σ_{c_d>0} w_d c_d = Σ_{c_d<0} w_d c_d —
  the profile's glue/kink verdict is the classical dyad test,
  and ERL M90/26 supplies the degenerate-intersection
  classification. **Correction owed by this layer:** the
  results-layer phrasings that present the class-sum criterion
  or the classification as novel mathematics are retracted by
  this layer; the class-sum criterion is classical and is
  credited to Kahlert–Chua (1989/1990) henceforth.
- **The surviving residue (what H017 actually is):** a
  PARAMETER-SIDE EXACT-ARITHMETIC SCREEN — P(N) computed from
  the weights alone, pre-geometry, seconds-scale, predicting the
  exact-machinery skip/misroute/clean/rescue behavior 100%
  (λ99: 140/140 skips, 16/16 witnesses, 500 controls, 10k
  census), with derived rescue flags. No engaged source
  (Kahlert–Chua line; Ovchinnikov; Fu 2509.05894 incl. Def.
  7.4/Lemma 7.5 "reduced ReLU representation" which anticipates
  the normalization design; Grigsby–Lindsey 2022; GLR 2023;
  Finkel–Fu–Wu 2611.20346 — the nearest 2026 parameter-side
  characterization, whose Prop. 2.2 obstructions (zero row;
  opposite neurons) match the P2b/P2a-κ<0 faces but whose
  equivalence is pattern-set equality, NOT f-equality) provides
  a machinery-safety screen for a representation-construction
  algorithm. H017 is registered as a validated INSTRUMENT at
  SEED grade with these credit lines; it is NOT a representation
  novelty.
- **C-KEY — SEED grade, GAUGE-SCOPED, completeness OPEN and
  externally threatened.** κ(N)'s invariance is machine-verified
  under the rescaling and permutation gauges only (λ99 J4);
  Fu's Def. 7.4 anticipates the normalization design; and
  GLR-23's hidden symmetries (e.g., mechanism (iv): moving a
  level-1 hyperplane continuously while preserving f) CHANGE
  the level-1 census, so κ(N) is NOT invariant under them —
  published, degenerate-strata, f-preserving moves beyond the
  tested gauges exist, and the key demotes to a screen on any
  such pair. κ canonicity must be stated gauge-by-gauge, never
  as full canonicity; the gauge-completeness question (does a
  third gauge break κ on the frozen universe?) is a registered
  open probe, cheap (reuse the λ99 battery).
- **C-RESCUE — folds into the screen package** (the
  visible/invisible-portion mechanism is classical; the rescue
  flags are engineering residue of the screen; no standalone
  claim).
- **ERL M90/26 is now first-hand read** (the λ102 and λ101
  workers both; the [BIB-LEVEL] tag in earlier layers is
  superseded).

No FINDING is registered from H017. The candidate's value to the
programme is instrumental: the screen makes the exp-039 repair
and the stratum atlas actionable (the H017 follow-on development
decisions), and κ remains a candidate canonicality mechanism
only if the gauge-completeness probe passes.

---

## DATED κ THIRD-GAUGE PROBE LAYER 2026-11-22 (early hours; λ104 adjudicated ACCEPT): κ DEMOTES TO A SCREEN — the registered open probe resolves BAR-BREAKS; gauge-completeness is FALSE

Full lane: audits/lambda104-kappa-third-gauge/report.md (λ104,
worker) + orchestrator adjudication appended there (ACCEPT; the
orchestrator's independent κ computations on the BREAK witnesses
byte-match the worker's values; f-equality re-verified with the
orchestrator's own evaluator at 0/289 and 0/1089). Binding on
this record henceforth:

- **BAR-BREAKS fires.** Two REAL third gauges (f-preservation
  verified exactly, two-engine-checked, on frozen-universe
  witnesses) BREAK κ:
  - **M1 (off-box wall revival via the P2b stratum):** dead row →
    (1,0,−5), box-inactive, f|_box preserved — 4/4 witnesses
    BREAK (the census P2b-zero-row marker becomes LINE (1,0,−5):
    a line that never touches the box, counted anyway).
  - **M4 (P2a-κ>0 recombination shear — GLR-23 mechanism (iv)
    at the slanted degenerate image):** W2-column moves keeping
    C_j = W2[j][0] + κ·W2[j][1], GLOBALLY f-preserving — 4/4
    witnesses BREAK, via exactly the two UNREALIZED state
    records (the profile hashes all four parent states,
    realized or not).
- **The gauge map (κ's exact scope):** INVARIANT under
  rescaling + permutation (λ99 J4) + dead-unit
  connecting-weight absorption (M3, SURVIVES 4/4 — the same
  GLR-23 mechanism is invisible to κ at the P2b image); BROKEN
  by M1 and M4; UNDEFINED on const (bias-only) rows — a
  pre-existing convention gap of 658/10,000 frozen nets plus
  the M2 orbit (dead row → (0,0,−1)), correctly separated from
  the BREAK verdict.
- **Root cause (the construction finding):** P(N) is BOX-BLIND
  in both directions — the level-1 census counts ALL lines
  box-free, and the state records hash all four parent states,
  realized or not. κ is therefore a fingerprint of the
  parameter-side coincidence STRUCTURE, not of f.
- **Consequences:** (i) κ is a SCREEN — a declared-convention
  fingerprint with a precisely mapped gauge scope; it is usable
  as a keying convention (e.g., for the exp-039 canonicality
  repair on degenerate strata, where a DECLARED key suffices)
  but is NEVER claimable as a canonical invariant of f; the
  λ99 J4 results stand as what they are: invariance under the
  two named gauges. (ii) The GLR-23 external threat
  (λ101 adjudication) materialized exactly as predicted —
  mechanism-(iv)-type moves break κ on the degenerate strata.
  (iii) H017's instrument status is otherwise unchanged: the
  screen's machinery-safety PREDICTION power (λ99: 100% on the
  frozen universe) was never premised on canonicity and stands.
  (iv) A canonicality-repaired profile would have to restrict
  the census to box-interacting lines and the state records to
  REALIZED states — a registered design obligation IF a
  canonical-type object is ever wanted (it would then need its
  own preregistered probe; note the box-interaction restriction
  collides with the box-blindness that makes P(N) a complete
  machinery-safety predictor, so the two goals may be in
  tension — recorded as an open design question, not a plan).
