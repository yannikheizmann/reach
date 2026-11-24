# Research Landscape Map

Statuses: PRIOR BELIEF (agent's unverified prior knowledge — to check against
sources) · VERIFYING (lit front in flight) · ESTABLISHED (verified source,
see sources.md) · REFUTED.

## 1. Exact / interpretable representations of trained ReLU nets  [Front A — done]
Statuses below ESTABLISHED via verified litnotes (knowledge/litnotes/A-exact-representations.md, fetched 2026-11-16), unless marked otherwise.
- ReLU nets are piecewise-affine; fixed network = finite list of (region,
  affine map). Status: PROVED here (M001) + standard in the literature.
- [DATED CORRECTION 2026-11-20, the §29 novelty re-audit — this
  bullet's former wording ("exact tree extraction is mature ... All
  TREES") was FALSE/STALE and is superseded:] EXACT REGION EXTRACTION
  is NOT trees-only. Two artifact families exist: (i) the TREE line —
  EC-DT (Nguyen et al. 2020) → Aytekin 2022 (per-path effective
  matrices) → RENTT (2025; CNN/RNN, efficient build) — all TREES, no
  sharing/merging/canonicity, pre-pruning size 2^N; (ii) the
  LLC/REGIONAL line — **OpenBox (Chu et al., KDD 2018, S-10): exact
  CLOSED-FORM region extraction; PLNN ≡ set of local linear
  classifiers on convex configuration polytopes (Thm 4.1), active-set
  enumeration, EXACT+CONSISTENT by their own words**, extended by
  Sudjianto 2020 / Glass 2021 / Trimmel 2021 / Robinson 2021
  [A-24], and translated to lattice/logical formats by Preto–Finger
  (EPTCS 421 2025, S-11). Family (ii) is NET-determined (configuration
  regions, never merged by equal affine law; NO canonicity, NO
  minimality, NO function-identity claims, NO certified-box
  completeness, NO degeneracy theory) — the precise deltas our
  programme's claims must now be scoped against
  (audits/novelty-reaudit-2026-11-20.md, Claim 0). ESTABLISHED
  (corrected).
- Region/pattern counts: maxima exponential in depth (Montúfar et al. 2014
  Thm 5); trained/initialized nets realize ≪ maxima (Hanin-Rolnick ICML
  2019; Hanin-Rolnick NeurIPS 2019 "few patterns"; Serra et al. 2018 exact
  counts). **Scope now VERIFIED firsthand (VERIFY-001, Claim 2):** the
  NeurIPS 2019 result is an average-case, initialization-time *local
  density* bound (Thm 5: E[regions in cube]/vol ≤ (T·#neurons)^n/n!,
  continuous biases required); the global "(neurons)^d" form is Remark 1's
  heuristic; trained-network claims are empirical/conjectural only. Our
  pilot's sparsity measurements (1.5–25% of 2^m feasible) are consistent.
  ESTABLISHED with precise scope.
- Complexity of counting regions: **VERIFIED firsthand (VERIFY-001,
  Claim 1):** exact counting is #P-hard (indeed #P-complete for their
  Defs 1–4) with ONE hidden layer — crucially over all of R^n with
  *variable* n, via *degenerate* hyperplane arrangements (even bias-free);
  the general-position closed form Σ_{i≤d} C(m,i) is neither stated nor
  contradicted (no tension). For ≥2 hidden layers, deciding ">K regions"
  (K=1) is NP-complete — but only for function-level definitions (3–6),
  not activation regions (1/2). Implication for us: our fixed-small-d
  experiments sit in the polynomial regime; hardness bites with variable
  input dimension. ESTABLISHED with precise scope.
- Knowledge compilation: OBDD canonicity + exponential lower bounds
  (Bryant 1986/1991); KC map (Darwiche-Marquis 2002); SDD canonical per
  vtree; algebraic diagrams MTBDD/EVBDD/AADD/XADD. Applications to NNs:
  BNNs→OBDD/SDD (Shi et al. 2020, per-neuron 2^{n/2}); ReLU→XADD for
  optimization (Ye-Say-Sanner 2018 §4.3); ReLU→TADS (Schlüter et al. 2023).
  **TADS audit VERIFIED (VERIFY-001, Claim 3): DAGs (Def 3.4) with
  semantic+vacuity reduction laws but explicitly NO canonicity ("we cannot
  guarantee canonicity"); exponential worst case, linear in region
  complexity.** [RETILED 2026-11-20, the §29 re-audit — the unqualified statement is
  CONTRADICTED and retracted; the scoped gap stands:] **No
  function-identity-exact, box-restricted, degenerate-regime,
  byte-canonical COMPUTABLE form for continuous-input piecewise-linear
  functions is known.** Canonical forms DO exist: univariate
  (Chua–Deng 1988 [C-24]; canonical piecewise-polynomial forms,
  arXiv:1411.6919), convex (unique coarsest complex — standard),
  R²-conewise-linear tropical (canonical balancing, minimal w.r.t.
  monomial complexity, arXiv:2205.05647 = S-12; unique minimal in d=1
  and under fan-irreducibility in d=2; V(φ)=V(ψ) ⟺ up-to-LINEAR,
  Prop 9), and generic-regime (Grillo–Montúfar, S-03, existential).
  Our target = the remaining scoped gap (byte-canonical + exact +
  computable + degenerate regime + box). ESTABLISHED (scoped).
- Verification tools (Reluplex/Marabou/DeepPoly/MIP: Anderson et al. 2019,
  Tjeng et al. 2019) build per-query artifacts; compile-once/query-many
  exact per-network representations are absent. ESTABLISHED (gap).
- SyReNN (2019): exact per-input-region symbolic partition, recomputed per
  query. ESTABLISHED.

## 2. Compression / efficiency / compilation  [Front B — done]
Statuses ESTABLISHED via knowledge/litnotes/B-compression-efficiency.md
(24 entries, fetched 2026-11-16), unless marked otherwise.
- **Weight-level compression is lossy across the board**: pruning,
  quantization, low-rank, tensor-train, Monarch, hashing, folding,
  distillation — all claim empirical *accuracy parity*, never function
  equality. Genuine losslessness exists only at the byte/coding layer
  (Deep Compression's Huffman stage; ZipNN ~33–50%; safetensors/GGUF
  containers of unquantized tensors). ESTABLISHED — confirms the exactness
  gap our programme targets.
- **Lossless speedups live at the execution level**: FlashAttention (exact
  attention, faster by IO-awareness), speculative decoding (provably
  distribution-preserving 2–3×), CUDA Graphs/XLA fusion (launch-overhead
  removal). The frontier is lossless execution optimization, NOT
  function-level representation change. ESTABLISHED.
- **Fundamental limits: precise but narrow**: exact minimization is NP-hard
  (Lee, TPAMI 2026: minimal 2-hidden-layer ReLU neuron count; 3-SAT gap 0
  vs ≥d+2 neurons); lossless functional-equivalence-preserving compression
  asserted NP-hard (premise) with deterministic heuristics reducing
  connections/neurons by UP TO 70%/60% vs state-of-the-art in the
  Boolean-representation setting (Russell et al., ICLR 2025 — nearest
  neighbor to our exactness-first programme on the exactness axis;
  **verified firsthand at abstract level, VERIFY-004** — scope:
  circuit-derived nets, Boolean-function equivalence; body-level status
  access-limited and recorded); info-theoretic converses exist (Zhou 2019
  compressibility
  limit; Gao 2019 rate–distortion; Livni 2014 VC = O(#edges) at constant
  bits). The folklore "no compression unless complexity classes collapse"
  claim was NOT located after 5+ searches — recorded as folklore.
  ESTABLISHED with flags.
- UNVERIFIED bibliographic shells listed in the B notes (Lebedev &
  Lempitsky; Bucila et al.; Jacob et al.; LLM.int8(); Fastfood; Butterfly;
  feature hashing; ALBERT; MCSP/Σ₂P leads).

## 3. Mathematical structure of ReLU nets  [Front C — done]
Statuses ESTABLISHED via knowledge/litnotes/C-math-structure.md (23 sources).
- Tropical equivalence: ReLU nets ≡ tropical rational maps; constructive;
  monomial/Newton-polytope blow-up multiplicative with depth; converse depth
  ⌈log2 r⌉+1 (Zhang-Naitzat-Lim ICML 2018). ESTABLISHED.
- Computational tropical geometry for NNs exists (Lezeau et al. 2024-26,
  TropicalNN.jl): region algorithms, monomial pruning, Hoffman constants.
  **No minimal/canonical tropical form theory for a fixed trained net** —
  confirmed novelty opening (→ E3). ESTABLISHED (gap).
- CPWL representation theory: max-basis with arity n+1 necessary AND
  sufficient (Koutschan et al. 2023, resolves Wang-Sun 2005); depth
  ⌈log2(d+1)⌉ suffices (He et al. 2018), improved by exact computer-assisted
  linear algebra to ⌈log6((d+1)/2)⌉+1, depth-2 for d≤11 (Rueß et al. 2026);
  width quadratic in piece count (Chen et al. NeurIPS 2022). ESTABLISHED.
- Splines: nets = max-affine spline operators (Balestriero-Baraniuk 2018);
  shallow ReLU = free-knot splines with representer theorems (Parhi-Nowak
  2021); infinite-width shallow nets ↔ finite on CPWL (McCarty 2023).
  ESTABLISHED.
- Exact optimization: ideal ReLU MIP (Anderson et al.), big-M (Fischetti-Jo),
  SMT (Reluplex), unified view (Bunel et al. 2018) = search over activation
  patterns with linear constraints. ESTABLISHED.
- **[ADJUDICATED AT exp-038b LANDING 2026-11-21]** Census-architecture wall
  arrangements (the fired-line sets of the [2,2,2,1], W1 = I certified
  cohort): **M010 — PROVEN**: every wall set with W ≥ 5 contains a
  parallel pair (four-class pigeonhole X/Y/D₀/D₁) — no simple type on
  ≥ 5 elements. **M011 — PROVEN** (first-hand trees + λ80 three-pass
  adversarial verification, 234/234): non-simplicity extends to every
  W ≥ 3 (full b1/b2 scope, c = 0 stratum closed); realizable simple types
  exactly W ∈ {0,1,2}, each exhibited. NOVELTY: SCOPED-NOVEL per the
  first-hand §29 scan (NOVELTY-SCAN-LOG.md 2026-11-21) — the genericity
  line (Grigsby–Lindsey 2022/23) proves generic parameters are
  full-measure and defers the forced-degeneracy regime; the counting lines
  and the parametrization-degeneracy lines ask different questions. Scope
  flags in math/notes/M010/M011 (machinery wall-set notion; build-returns
  quantifier; the flagged regime-B λ<0 gluing assert stratum). Durable
  record: math/notes/M010-wall-arrangement-nonsimplicity-W5.md,
  math/notes/M011-sharp-bound-W3.md.
- **[ADJUDICATED AT λ84 LANDING 2026-11-21]** ReLU self-composition
  determinants (the H013 iterative-root line): **M012 — PROVEN**
  (three hands: lane proof + orchestrator hand re-derivation + λ84's
  self-contained proof, independently hand-verified at adjudication;
  machine-corroborated twice — 400/1807/0 + 600/2516/0 incl. 173
  singular-Δ nets): every piece slope J of the square G∘G of a
  width-2 ALL-SQUARE-layer ReLU net (any depth, field-free) has
  det J = Δ²·ε ∈ {0, Δ²} ≥ 0, Δ := ∏ det Wᵢ; hence any PWL
  F: ℝ²→ℝ² with a piece slope of det < 0 is not the square of any
  such net (cone-crossing cannot evade it in-family; the naive
  unrestricted version is REFUTED by G = (x₁,|x₂|), and width ≥ 3
  evaporates it — explicit det −192 witness). Embryo-level support
  lemma (not a FINDING; a §29 re-audit is required before any
  FINDING-level elevation). Durable record:
  math/notes/M012-width2-determinant-obstruction-squares.md.

## 4. Lower bounds / impossibility / cross-field  [Front D — done]
Statuses ESTABLISHED via knowledge/litnotes/D-lower-bounds-cross-field.md
(22 entries with exact quantifiers/assumptions), unless marked otherwise.
- Depth separations, quantified at every adjacent depth: Safran 2026 (width
  2^d/2d(k−1) still loses 1/24 L2² on sawtooth-type targets); Telgarsky
  sawtooth (2^L width needed at depth L); Safran–Shamir (Ω~(min{1/ε,
  exp(Ω(d))}) for depth-2 on radial targets). ESTABLISHED.
- **The impossibility wall is provable but bounded:** Vardi et al. — any
  constant-depth lower bound for "benign" functions beyond depth 4 implies
  EXP ⊄ TC0 (depth ≥ 6 hits the natural-proofs barrier); small ReLU nets
  ≈ TC0 (Grohe 2023). Unconditional universal "flat" impossibility is out
  of reach; formats must be judged format-by-format. ESTABLISHED (frames
  our negative results honestly).
- Knowledge-compilation witness classes: DNNF has strongly exponential lower
  bounds (Bova et al.); HWB separates OBDD (exponential) from FBDD/SDD
  (O(n²)); de Colnet et al. 2026 — random 2-CNFs (trivially tiny
  threshold/ReLU-computable) require exponential OBDDs in a treewidth
  window: **small network ≠ small ordered diagram.** No containment known
  either way between TC0 and OBDD/d-DNNF/SDD classes — a concrete novelty
  opening (candidate lower-bound target for DADD-like formats).
  ESTABLISHED.
- Transformation hardness: ReLU equivalence is coNP-complete (Wurm 2026),
  ∃R-complete with parameter quantification; linear-region counting #P-hard
  at one hidden layer (Stargalla et al., scope verified); OBDD minimization
  NP-complete and constant-factor-inapproximable (Sieling 2002).
  ESTABLISHED. Consequence: representation-change wins need *certified
  mechanisms* (canonicity, exact-equality merge certificates), not search.
- **The programme's first native lower-bound theorem (M006, findings
  26+27, PROVED 2026-11-18): #walls is a lower bound on the distinct
  query hyperplanes of ANY exact sign-pattern structure for f — and
  the bound is EXACT (both sides unconditional).** The fixed
  model (finite structures whose output is affine per realized
  pattern of affine sign tests) provably contains adaptive decision
  trees AND DAGs, oblivious pattern routing (REGION), cell tables
  (CELLS), and ReLU nets of any depth (queries = masked-form
  hyperplanes). Theorem 1: every wall hyperplane of f is the
  hyperplane of some query (local necessity + finite closed-cover +
  hyperplane identity); Theorem 2 (the fan-walk sufficiency): the
  wall set refines every continuous PWAff f (resolving the E18
  vertex case) — so W(f) = min #query hyperplanes, and REGION's
  routing is exact for EVERY such f, all d ≥ 1. Prop 2a/2b:
  #leaves ≥ #distinct terms (all structures), ≥ #pieces
  (convex-leaf); leaf attainment is characterized (pieces can
  straddle wall hyperplanes: max(0,x₂,x₃) has 3 pieces, 6 oblivious
  patterns, provably minimal adaptive tree 4 leaves — adaptivity
  can beat obliviousness on leaves, never on hyperplanes). Exact
  machine corroboration 3,808/3,808 over the 952-net universe (net
  carries 2–7 query hyperplanes vs REGION's 1–2 walls). Scope: no
  op-count/storage bound; affine sign tests only; worst-case SIZE
  asymptotics for net families remain open (OBDD-style exponential
  gaps unaddressed). See math/notes/M006-query-hyperplane-
  complexity.md. [DATED SCOPE NOTE 2026-11-20, the §29 re-audit —
  see Claim 3 of audits/novelty-reaudit-2026-11-20.md: the classical
  point-location LDT line (Meiser 1993; Kane–Lovett–Moran(+Zheng)
  2017/18; Ezra–Sharir 2019 [D-23]) minimizes tree DEPTH with
  exponentially many DISTINCT off-arrangement query hyperplanes;
  M006's measure is the number of DISTINCT query hyperplanes — no
  conflict, but the elementary core of Thm 1 (a hyperplane cannot be
  covered by finitely many other hyperplanes ⟹ convex-cell
  refinements must use every arrangement hyperplane) is classical in
  essence and is now cited as such. Unclaimed deltas: the
  FUNCTION-level formulation (coarsened functional walls), the exact
  minimum over the broad fixed model, the fan-walk sufficiency, and
  the adaptive-vs-oblivious leaf separation.]
- Cross-field representation-change wins all used certificate-based
  mechanisms: BDD canonicity (Bryant), L* oracle extraction (Weiss et al.,
  RNN→automata), superoptimizer search with equivalence oracle, FFT
  factorization, FMM low-rank hierarchies. ESTABLISHED (mechanism lesson:
  the certificate IS the win).
- UNVERIFIED items in the D notes (flagged there): Angluin 1987 details;
  Sontag 1985 venue; Jones–Gomard–Sestoft 1993; Futamura 1971; Grohe's
  ref [21]; parity-specific HMPTS corollary; multiplication 2^{n/8} via
  secondary source; Bova AAAI-2016 author list.

## 5. Identifiability / equivalence classes of ReLU parameterizations
[IDENTIFIABILITY-001 — done]
Statuses via knowledge/litnotes/IDENTIFIABILITY-001-relu-parameterizations.md
(fetched 2026-11-16). Firsthand re-verification DONE: VERIFY-002 (BBM
Thm 7 + Ramakrishnan twins) and VERIFY-003 (Ramakrishnan Thm 1–4 + ∼
generators + Prop 14 + Cor 18; Grillo–Montúfar Lemma 2.1 + Thms
4.10/4.11/4.13 + Prop 3.19 + generic regime).
- **The gauge is settled** and matches our Lemma G1 exactly: per-hidden-unit
  positive rescaling + within-layer permutation (Bona-Pellissier–Bachoc–
  Malgouyres arXiv:2112.12982v2, Def 3 + Prop 4; classical antecedents
  Kůrková–Kainen 1994, Sussmann 1992, Fefferman 1994). ESTABLISHED.
- **Conditional identifiability exists**: BBM Thm 7 — same widths, same
  function on Ω (nonempty interior), conditions P on BOTH nets (full row
  rank; every kink visible in Ω; every kink propagated to the output;
  hyperplanes not swallowed) ⇒ parameters gauge-equivalent. Rigid
  parameter sets exist for every width-≥2 architecture (Grillo–Montúfar
  arXiv:2605.03601 Thm 4.11; Phuong–Lampert non-widening; Grigsby et al.
  2306.06179 non-bottleneck). ESTABLISHED — **load-bearing for C1**
  (verified firsthand, VERIFY-002; deep counterpart verified:
  Grillo–Montúfar Thms 4.11/4.13 — pure-gauge fibers on nonempty open
  sets for EVERY architecture nᵢ ≥ 2 in the generic regime, VERIFY-003).
- **Unconditional identifiability is FALSE, non-degenerately**: σ(x)−σ(−x)=x
  twins survive supertransversality+LRA+TPIC (Ramakrishnan
  arXiv:2604.14037); hidden symmetries have positive measure in EVERY
  architecture with ≥1 hidden layer (Grigsby et al. §5); even *minimal*
  nets can have positive-dimensional fibers (Grillo–Montúfar §5).
  ESTABLISHED ⇒ **C1 must be conditional**; the twin pairs were the
  sharpest test objects (exp-004 done: the DADD canonicalizes them via
  the extended correspondence, exact). **The COMPLETE global shallow
  classification is now verified firsthand (VERIFY-003, Ramakrishnan
  Thm 3)**: same function ⟺ gauge ∪ {duplicate-merging,
  output-dead row freedom, constant absorption} ∪ {σ(x)−σ(−x)} — an
  exact iff matching our {G1, DUPE, KM, CA, N1′} one-for-one.
- **Canonical forms known to exist**: Ramakrishnan's shallow minimal form
  θ_min (computable; θ_min = θ′_min ⟺ same function; the ONLY full
  canonicity result found — shallow only, parameter-space, his §6 has
  code); Grillo–Montúfar's generic-regime function-side normal form
  (canonical polyhedral complex + tropical facet weights + one affine
  piece, Lemma 2.1) — effective in principle but packaged
  existentially, no algorithm (VERIFY-003 B3); their Prop 3.19
  (breakpoint complex + weighted geometry function-determined, generic
  regime) is the closest function-level canonical object — our T-FP
  is its unconditional + exactly-computable shadow. Deep-net
  canonicity: open (their cancellation-free/LRA conditions confirm
  the kink-propagation family needed for deep Level-2).
  **Programme update (2026-11-16; SCOPE ANNOTATED 2026-11-20 by the
  §29 re-audit — see Claim 2 of audits/novelty-reaudit-2026-11-20.md:
  "complete" = within the audited universes; the nearest published
  canonicity/minimality results are Ramakrishnan θ_min (S-02,
  parameter-space), the tropical canonical balancing (S-12, up-to-
  linear, R²-conewise, monomial-complexity), and the exact-
  representation width bounds (Hertrich et al. 2021; Chen et al.
  2022) — canonicity COMBINED with exact minimal width for the
  function-identity class on a restricted box is the unclaimed
  delta): shallow canonicity is OURS at the audited scope —
  the function-determined canonical form on B with
  exact minimal width (M004 Thm 1–2, Cor 3–4, exp-010) and the
  box-completeness of the move set at all widths (M004 Thm 3,
  exp-011: OR + RAₖ complete the generators; Ramakrishnan's
  classification is the global-soundness special case). At depth,
  the phase diagrams (M005 Thm 1/1′, exp-012/013) make the failure
  quantitative: one function fiber carries exactly 5 (w-family) /
  8 (ν-family) QDADD classes with explicit algebraic walls of
  three types — function-level data determines only the
  fingerprint; the class is a parameter-level constructible
  observable; correspondence requires signed matchings (Prop 2′).
  The E2 structure-size subprobe is complete (M005 §7, exp-014): the
  exact size law (Thm 2: paths = cells·2^z, arrangement bound,
  tight) factors QDADD size as geometric complexity × degenerate
  multiplicity; the exact f-region gluing machinery counts f's
  true regions at depth (validated 595/595 + an independent
  affine-fit check); and the function/computation decoupling is
  mechanical (f_regions constant while paths span 3–18; constant
  functions with 10 paths) — vs Hanin–Rolnick Thm 5 (average-case,
  continuous biases), our exact per-net counts + local constancy
  with algebraic walls + the decoupling are orthogonal
  refinements; no asymptotic claim. The admissible-sign question
  is CLOSED for the censused universe (M005 §6.5, exp-015): the
  complete two-level transport census over 429 nets / 24
  table-classes gives family ε₁-rigidity (Thm ε-A) and the
  forced-coset law for ε₂ (Thm ε-B) as PROVED mechanisms, 15
  FULL-certificate strata refining the 8 Thm-1′ classes (Thm 1″),
  and the FD-certificate completing QDADD-isomorphism with an
  explicit 28-pair separation from the literal FULL certificate —
  the ε-structure of the transport groupoid is now exact data,
  not an open gap; general ε₁-necessity remains a conjecture
  with proved mechanisms. The E-2 QUESTION is ANSWERED (M005
  §6.5 addendum, exp-016): the FOURTH ε₂-invisibility mechanism
  (output-dead interior-cut rows) EXISTS — realized purely by
  the designed D4 (always-active input unit + row bias pulling
  the zero set into parent interiors; flip certified at both
  levels, identity parent-maps, no bloom/dupe/forced compensation)
  — and is IMPOSSIBLE in the fully-cutting minimal class (Claim A,
  conjecture-grade corner argument; formal proof open); terminal
  keys pin parent orientation (D5's constant terminal admits the
  parent-swaps that distinct terminals reject); the certificate
  stratifies WHERE equivalence breaks (T1 activity / T2 table /
  T3 terminal / SHAPE width). The E3/OQ4 tropical-size layer is
  SETTLED AT FAMILY SCALE (M005 §7.5, exp-017): exact split sizes
  (P/Q/refinement/f composite piece counts, box-local AND
  certified-global via exact big boxes M = 2..23) computed for all
  408 grid nets + the exp-016 six — every table exact — and the
  tropical layer REFINES the reader-sign census at EXACTLY TWO
  walls, both strength coincidences invisible to sign tables: the
  reader-sign wall (ν=0 in CIIb: Q_B 1-vs-2, witness pair
  confirmed) and the composition-cancellation wall (ν=1: P_B and
  P_R² drop by one in all four ν>0 classes; probe-caught
  correction E-017-f); pruned Newton polygons are points/segments
  everywhere (only the trivial factorization); the size tables +
  the two walls are now machinery-computable inputs to any
  storage-efficiency claim (E2 direction unblocked).** ESTABLISHED —
  positions the DADD's novelty (merged reachable-state diagram,
  box-restricted scope, any depth), and C1′-shallow-global is now
  THEOREM-GRADE on the ∼-part + pure-negation pairs (M003 Thm 4.1 +
  VERIFY-003; Factoring Lemma = the remaining gap).
- **The E2 evaluation-efficiency question is now ANSWERED at the
  censused-universe scale (exp-018, finding 22): the MINIMAL exact
  region representation (pieces + walls + dense pattern table;
  the wall set is the MINIMAL routing line set — necessity/
  sufficiency argument in analysis.md F-5) beats the parameter
  circuit on worst-case exact evaluation ops 414/414 (1.6–4.8×)
  and beats it on storage exactly when function complexity <
  parameter complexity (410/414; win/lose = a mechanically computed
  inequality; the computation-level CELLS rep is dominated on both
  metrics and loses storage to the circuit everywhere); 414 nets
  collapse to 5 canonical function objects (family → 1 object;
  D1≡D2≡D3 byte-identical — dead rows invisible at the function
  level); conversion one-time (median 99 dim2d calls / 45 ms per
  net). Scope honestly bounded: d=2, [2,2,{2,3},1], registered
  exact op/byte models, no asymptotic or wall-clock claims.
  Pilot-001's naive-form negative result stands (different
  object).** ESTABLISHED — the programme's first positive scoped
  efficiency claim; the conjecture-grade OQ6 thread (#walls as a
  lower bound on distinct query lines of any decision structure
  for f) is now RESOLVED AS A THEOREM for the fixed model (M006,
  finding 26 — see Front D). **The parameter-space wall structure
  is now a THEOREM at d=2 (M007, finding 29): the QDADD structural
  class changes only on the explicit four-type locus Λ (zero forms,
  squeezing proportional pairs, concurrent triples incl. box lines,
  terminal equalities); finitely many wall types per architecture;
  M005 Remark 3 closed at d=2; structural identities inert
  (Prop 2); necessity/where-live and d≥3 remain conjecture-grade
  (math/notes/M007-wall-taxonomy.md).** **The d>2 foundation is now BUILT
  (exp-019, finding 23):
  M004 verified at d=3 and the d=3 cell/gluing/certified-box
  machinery validated against every registered d=2 readout (12
  embedded nets) — with the 3D certified-box theorem PROVED and a
  PROVABLY NECESSARY new line-foot certificate term (the first
  structural d=2↔d=3 machinery difference: a witness cell at
  x₃ ≥ 100 that the 2D-style certificate provably misses). The
  d=3 WALL INVENTORY is now ANSWERED (exp-020, finding 24): NO
  new strength-wall type at family scale (universe-limited
  negative result, 952 nets, 15 registered predictions ALL PASS)
  — the two strength walls unmoved in all three designed
  families; corner walls MOVE (prism: δ=4ν+2|w|) and SPLIT into
  a two-level structure (non-prism n₁=3); the ν=1 wall is
  box-UNIFORM globally but box-LOCAL at the B-layer
  (dimension-stable: box geometry, not strength, decides local
  wall visibility). The dimension-lift of the efficiency
  question itself is exp-021 (open).**
- **Domain restriction strictly coarsens equivalence** (BBM Example 10 —
  1-parameter family agreeing on Ω = [1,∞), distinct on R; Kumar–Serra–
  Ramalingam local equivalence — strictly smaller equivalent nets on a
  domain). Box-restricted canonicity must handle never-active-on-box
  units (our Lemma D1 does, exp-003 3/3), always-active folds, duplicated
  units, ±-pairs, off-box kinks. ESTABLISHED.

## Adjacent areas mapped later (parking lot)
- exp-014 scope audit: only the structure-size subprobe is complete;
  E2 point-location/evaluation efficiency is now ANSWERED at the
  censused-universe scale (exp-018, finding 22) for the minimal
  region form; open beyond it: d>2 dimensions, larger widths, other
  architectures. Its function region counts are connected
  local-affinity components, not necessarily convex. Its discrete
  grids do not satisfy HR's continuity assumptions.
- **[DATED UPDATE 2026-11-22 — the E2 point-location/evaluation
  line has since produced the programme's first full-§29-validated
  FINDING, registered in PORTFOLIO as FINDING F-1]**: on the frozen
  28-net built corpus ([2,2,2,1] architecture, exact-Fraction op
  census, per-query means over frozen query sets), the compiled
  λ115 point-location structure's per-query advantage over the
  stream-side derived structure (the registered 1.21× gap, λ135)
  is CLOSED AND OVERTURNED at the cohort mean by EQUAL-TERM CELL
  GLUING with exact product identity (glued 14.8020 < S 15.1238
  < S′ 18.2697; ν̄ ≈ 1.1023; R1 25/28, R2 28/28; PI/G1 clean
  28/28; 15 nets ν=1 exact, 10/15 cell-count coincident, 5
  strictly coarser at equal cost — structural identity never
  claimed). THE NOVEL CONTRIBUTION: the operationalization of the
  function-side partition (the classical literature's own
  Definition-1 alternative — Serra–Tjandraatmadja–Ramalingam
  1711.02114 footnote 1, verified verbatim) as a compiled
  point-location structure with an exact-equality merge and a
  per-query exact-op-cost census against frozen alternatives
  under a product-identity kill-bar. BINDING CREDITS: the
  equal-affine-adjacency observation (Gamba et al. 2202.11749);
  the CLASSICAL HOME of equal-gain region merging is explicit
  MPC (MATLAB `simplify 'exact'`; Tøndel–Johansen–Bemporad 2003;
  Kvasnica–Hledík–Fikar CDC 2012) — different object (controller
  partition vs NN-derived product), purpose (memory vs op
  census), and measurement (no kill-bar census in that line).
  SCOPE (no elevation beyond): THIS corpus under THESE
  conventions — no asymptotic claim, no architecture-
  generalization claim, no claim about trained networks, no
  claim outside the frozen 28. SOURCES (precise locations):
  hypotheses/PORTFOLIO.md FINDING F-1 entry (2026-11-22) — the
  canonical text; audits/lambda164-glue-promotion/report.md —
  the §29 evidence record (§5R boundary, §6R scope, §7R
  engagements, the orchestrator adjudication layer with the
  verbatim quote verifications); audits/lambda158-piece-glue/
  results-l158.json + report.md (adjudication + addendum +
  f226537 correction layers) — the machine record. Status:
  ESTABLISHED at the stated scope (both frozen promotion-bar
  conditions met; the claim scoped against the LLC/OpenBox
  family deltas above and the explicit-MPC classical line).
  **[DATED CORRECTION 2026-11-22 (~20:00 CET), per the λ167
  adversarial review ADJUDICATED PROMOTION-STANDS-AMENDED —
  binding on this restatement]: the classical-home credit list
  above is superseded by the corrected list in PORTFOLIO's F-1
  correction layer — ADD Geyer–Torrisi–Morari 2008 (Automatica
  44(7):1728–1740: the nearest classical merge-operation
  cousin — exact same-affine merging minimal in polyhedra
  count, CONVEXITY-AWARE; its non-convex-union remark
  independently corroborates λ158's 100-blocked census) and
  Wen–Ma–Ydstie 2009 (Automatica 45(4):910–917: lattice-PWA
  same-affine redundancy tied to online calculation AND
  memory); Tøndel–Johansen–Bemporad 2003 is complexity
  analysis and Kvasnica–Hledík–Fikar 2012 partial selection —
  NEITHER is a merging work (moved out of the merging
  parenthetical); the no-kill-bar-census negative is scoped to
  the MERGING subline + the merge-induced per-query delta
  (Bayat–Johansen–Jalali 2011 elsewhere credited IS a
  per-query point-location cost line); the equal-affine-
  adjacency noticing ALSO appears earlier in Serra–Ramalingam
  1810.03370 (the MAPS conditioning clause); Lee–Preparata
  1977 / Kirkpatrick 1983 / Aytekin 2022 join the point-
  location credits. Every number verified exact (the miss gaps
  57/653, 211/326, 1161/1304 — read ≤ 0.90, not ≤ 0.89; the
  cohort query span 1,301–1,306). The promotion's outcome
  UNCHANGED.**
  **[DATED SCOPE NOTE 2026-11-23 — the wave-11 measurement
  batch, all adjudicated]**: F-1's declared open axes now have
  measured first datums, NONE of which widens F-1's own scope:
  (a) the TRAINED axis (λ173, audits/lambda173-trained-glue/):
  F-1's glue-recovery mechanism reproduces on the corrected
  24-net trained a0+a1 cohort (BAR-TRAINED-GLUE all three
  clauses; ν̄ ≈ 1.40300; all 370 pairs same-piece structural,
  0 cross-piece — λ165's coincidence-class prediction confirmed
  within its class) — its own cohort-scoped datum, never an F-1
  scope claim; (b) the VALUE-SET axis (λ172): λ155's recurrence
  family completes at three conventions {5-int; 7-quarter;
  9-int}, P* ladder monotone up, recurrence-count rise the
  family's first — λ155's four riders still binding; (c) the
  W-SCALE axis (λ170): the pre-committed graded middle on the
  synthetic W ∈ {9..12} ladder (continuation real, band
  medians strictly below the W8 band minimum; the W ≥ 13 tail
  the named follow-on); (d) the COST map (λ169/λ171): the
  memoized assembly cut verified; the derive→glue→compile
  premium decomposed (glue 43.70% of P dominant on 23/28; Q**
  finite on 10/28); (e) the ARCHITECTURE axis remains UNMEASURED
  (C-6 ARCH-2, queued heavy-class). Sources: PORTFOLIO dated
  entries λ169–λ173; the lanes' reports under audits/.

  **[DATED SCOPE NOTE (clock-read 2026-11-22, ~04:27 CET) — the
  wave-12 minutes batch, all adjudicated; the wave-11 note's
  stamps above are governed by the timestamp erratum]**: the
  wave-12 follow-on probes sharpened the wave-11 datums without
  widening any scope: (a) the glue phase's copied share is a
  CONVENTION-PINNED MIXTURE (λ175 — neither reducible-machinery
  nor intrinsic-output; the priced floor 48.46% in candidate
  construction; memo redundancy 2.53%); (b) the trained
  same-piece abundance's cause is 84.32% ghost walls — the derive
  premium's spurious-subdivision mechanism named at term level
  (λ176; λ165's duplicate-unit prediction confirmed ABSENT at the
  map level; the combo class's zero-column universal WITHDRAWN
  per the §12 correction — isolation-by-inactivity 16/58 measured,
  cancellation ≤ 42/58 unverified pending W13-A); (c) the
  value-set family's shape boundary measured at a fourth point
  (λ178 — the raw-count peak at 9 values with the F2-fallback
  cohort-size confound standing both ways; per-net proliferation
  and P* both still monotone; the matched-scale read W13-B the
  named follow-up); (d) the walk's on-box advantage extends
  through W15 (λ177 — BAR-WTAIL-CONTINUES; W14's descope
  declared; the synthetic-axis rider governs); (e) the
  architecture axis (C-6 ARCH-2) and the dimension axis (C-5
  F-1-D3) remain UNMEASURED (heavy-queued behind exp-045/exp-046).
  Sources: PORTFOLIO dated entries λ175–λ178 + the two dated
  corrections; the lanes' reports under audits/; the
  λ176 §12 correction layer governing every combo restatement.

  **[DATED SCOPE NOTE (clock-read 2026-11-22, ~05:43 CET) — the
  wave-13 minutes batch, all eight lanes adjudicated ACCEPT]**:
  the wave-13 batch closes the wave-12 register's named follow-ons
  and opens two lemma agendas, each datum scoped exactly as its
  lane's adjudication layer licenses: (a) the combo class's
  zero-column question consummated — 58/58 ISOLATION-BY-INACTIVITY,
  0 cancellation, 0 mixed; the withdrawn universal measured FALSE
  as stated; the e2b census-deadness label independent of the
  activity gate (λ180 — λ176's §12-corrected decomposition now
  consummated); (b) the ghost-wall phenomenon is SUBDIVISION-LEVEL
  ONLY — 0/79 distinct wall lines globally inert on-box, the
  storage-spuriousness reading dies, the local claim is the
  complete claim; the kink action L2-carried (137/137) (λ182 —
  the §12.4(b) scope license resolved); (c) the value-set family's
  cohort-size confound settled at matched 2,000-net scale — the
  rise extends 637 → 632 → 778 → 945; P* ≈ 9.057 the first
  floor-9 point; LIVE universality exact 100%; the raw-count
  "peak at 9" was the cohort-size artifact (λ181 — the governing
  layer for the family's cardinality-axis shape; λ155's four
  riders + the MIXED-CONVENTION axis on every restatement); (d)
  the build-side phase costs resist the 328-member declared menu
  (0/6) and five phases are certified NOT-functions-of-the-keys
  menu-independently via the twin datum — the Q** payback map
  does not extend as a computed map, per-net compilation
  unavoidable (λ183 — a registrable negative); (e) the decoration
  residue's coefficient part 48.449% convention-invariant; the
  arrangement/extent split convention-dependent, dying honestly
  per the frozen bar (λ184 — the graded middle); (f) the
  minimal-cost plurality class is exactly the f226537 tie class
  with the middle EMPTY (column-equality, never merely mean);
  glued byte-smaller on every live net under both byte
  conventions; the cost function not injective on representation
  (λ185 — the f226537 correction on every restatement); (g) the
  l2-switcher law a THEOREM at realized sites with a NEW
  degeneracy stratum (the zero-bias class, codim-1, flip-capable
  but unrealized) and the designed witness proving non-vacuity
  (λ186 — the graded middle; the site-class rider governs —
  the W13-C kink-site L2 datum and the combo-site L1 datum are
  distinct); (h) the trajectory-witness rung measured ABSENT
  within 4× — λ151's trade-off gap has an interior point at
  6.89×; the lower-bound lemma agenda opens with a measured seed
  (λ187 — scoped to this architecture + class + declared family
  set, no general statement; the λ142 CH-MIN UNADJUDICATED-FLAGGED
  status carried). Sources: PORTFOLIO dated entries λ180–λ187
  (all eight ADJUDICATED ACCEPT); the lanes' reports under
  audits/; every row's riders binding on every restatement.
**[DATED SCOPE NOTE (clock-read 2026-11-22, ~07:42 CET) — the
  wave-14 batch, all seven fireable surfaces adjudicated ACCEPT
  (three at the graded middle; W14-H GHOST-GROWTH remains
  exp-045-gated with frozen bars)]**: the wave-14 register (λ189)
  fired seven surfaces from the wave-13 adjudications, its own
  critic cycle closed (6 amendments, e02a4b2), and the wave-15
  register was composed, critic-reviewed pre-firing, and amended
  (λ197 + 0d3fe4b — 6 KILL + 10 SHARPEN + 7 NOTE, all accepted,
  before any lane fired). The batch's data, each scoped exactly
  as its adjudication layer licenses: (a) the build-side phase
  map TOTALLY opaque in parameter-side keys — five phases
  obstruction-certified on the original keys (λ183), `pieces`
  menu-resisting on the enriched set (λ190) — yet the pieces-key
  FULLY injective — identity-grade ≠ cost-grade, a binding
  separation (λ190); (b) the H007 residue book CLOSED — the
  interaction classical co-information I₃ = 0.2282459359787108
  bits STRICTLY POSITIVE (the register's negative premise
  measured false; the attributed-family order-intrinsic lemma;
  the measure-shopping trap avoided; W15-H rests) (λ191); (c) the
  extent-scoped wall atlas PAYS on all 19 structurally-possible
  nets on the op axis (exactness 0/137; the subdivision overhead
  an EQ-TERM phenomenon at 75.05% vs kink-extent 5.44%; the
  ≥ 20/28 clause arithmetically unreachable — cap 19) (λ192 —
  the graded middle); (d) the sliver-closure obligation: SE-BL
  10/10 at k_move 7; k_move 14 is the sliver closure's
  footprint, not the planted class's (λ193); (e) the b2-locus:
  membership IS the codim-1 zero-bias stratum; the λ=ρ identity
  STRUCTURAL with 0 violations on 8,933 stratum-C1 hits (the
  critic-corrected denominator); realization RIGID 0/32 =
  UNREALIZED in-family (λ194); (f) the cancellation stratum
  non-empty by designed witness (two pairs, Σ_active = 0), the
  pooled-union datum a POOLING ARTIFACT — per-net counts only
  (λ195 — the λ176 saga closes completely); (g) the corpus-scale
  equal-cost census (the wildcard): the tie class LARGE (19/34 ≈
  55.88%), RISING (4/6 > 15/28), convention-robust, middle-EMPTY
  on all 34 — yet STRUCTURELESS (zero identity keys on ≥ half the
  tie nets; the λ181 carrier law is a value-table law, not a cost
  law); the convention-flip nets MIRROR (the λ115 risk live at
  corpus scale); cost 4.0× the ceiling breached twice honestly
  and adjudicated KEPT (λ196 — the graded middle). Sources:
  PORTFOLIO dated entries λ190–λ196 (all seven ADJUDICATED
  ACCEPT) + the two critic-cycle correction layers (e02a4b2 on
  the batch, 0d3fe4b on the wave-15 register); the lanes' reports
  under audits/; the wave-15 register λ197 governs the next
  firings under its AMENDED text.

**[DATED SCOPE NOTE (clock-read 2026-11-22, "Sun Nov 22 08:41:38 CET
  2026" read verbatim at compose) — the wave-15 batch, all EIGHT
  fireable surfaces adjudicated ACCEPT (X resolved negative at its
  gate — does not fire; H rests per the register; W14-H remains
  exp-045-gated with frozen bars)]**: the wave-15 register (λ197,
  twice renumbered by dated amendments, 0d3fe4b governing) fired
  eight surfaces from the wave-14 adjudications; two mid-wave
  critic cycles closed on the batch (critic 1: 4 SHARPEN adopted;
  critic 2: NO KILL — NO SHARPEN — 1 NOTE, the in-lane-caught
  λ206 sha-pin). The batch's data, each scoped exactly as its
  adjudication layer licenses: (a) the SE-BL placement-family
  pricing corpus-side: a uniform 118-B single-shape breach stratum
  at the 15/4-class boxes (27/826) — λ193's shortcut does not
  extend uniformly; the corpus otherwise price-light with
  kink-line count (never box size) the driver; the M=6 premise
  measured false and quarantined (λ199); (b) the λ181 carrier
  program SPLITS: sub-extensivity extends undiluted at 3,000 nets
  (LIVE universality 100%; 124 new identities — growth resumed)
  while saturation is FALSIFIED — the 433 a two-block snapshot of
  inter-block axis-sharing, churn 45/433; the own-block series
  block-noisy with the 26 anchor from block 1's peak (λ200); (c)
  the 23-class pieces quotient does NOT extend — class-internal
  heterogeneity (8/45 mismatches at 665 draws; 316 new classes;
  6.9% match) — the identity-grade ≠ cost-grade separation now a
  MEASURED LAW at the extension frame (λ201 pilot + λ203 full
  run); (d) the sliver-closure lemma lands at full scope (290
  points; 18 non-load-bearing at exactly 5 B; the load-bearing
  two-tier shape 8–13 B — the 8-B floor named for wave-16)
  (λ202); (e) the cancellation program closes both layers:
  T = 15 arithmetic-layer discoveries (the first full-matrix
  |A|≥2 zero-sum coincidences on the trained cohort —
  ARITHMETIC-LAYER ONLY, never activity-layer cancellation) with
  activity-layer cohort-genericity re-confirmed (Σ S_n = 0; the
  POOLING BAN binding) (λ204); (f) the eq-term share is
  DISCIPLINE-SPECIFIC — stage-skewed, glue-heavy (Δ 85.59 pp /
  Δ_inner 41.71 pp, both > 10; the pipeline phases structural
  zeros; the eq-vs-kink anti-correlation a registrable
  co-datum); X's invariance gate fails and X does not fire
  (λ206); (g) the neighboring-family extension: the λ194
  per-family census structure extends to a1=[2,3,2,1] undisturbed
  at both census scales (0 λ=ρ violations; the monotone ladder;
  membership = the codim-1 locus), the registered persistence bar
  falsified AS WRITTEN on the adjudicated freeze-time scale defect
  (three-arch bands vs a one-family ⅓-scale census — never a
  structural instability; the production-scale co-read in-band
  both), the realization probe direction-consistent with rigidity
  at PARTIAL scope (0/14 under the fired guard — never promoted),
  and a SECOND UNREALIZABILITY MECHANISM named: SWITCHER-ABSENCE
  with the equal-term term precondition already met (distinct
  from the λ194 term obstruction) (λ205). Sources: PORTFOLIO
  dated entries λ199–λ206 (all eight ADJUDICATED ACCEPT) + the
  two mid-wave critic cycles; the lanes' reports under audits/;
  the wave-16 register (composed next, λ208/224) governs the
  follow-on firings.

**[DATED SCOPE NOTE (clock-read 2026-11-22, "Sun Nov 22 09:17:33 CET
  2026" read verbatim at compose) — the wave-16 batch, all EIGHT
  fireable surfaces adjudicated ACCEPT (the wildcard X = C1 admitted
  by the creative scan and fired; the pre-assigned label block
  λ209–λ216 EXHAUSTED; W14-H remains exp-045-gated with frozen
  bars)]**: the wave-16 register (λ208/224, its pre-firing critic
  KILL — 5 KILL + 4 SHARPEN + 3 NOTE all adjudicated — landed as
  DATED AMENDMENT 1, 2796ac4 governing, with AMENDMENT 2 correcting
  the W16-A prose counts) fired eight surfaces from the wave-15
  adjudications; every A6 pin verified first-hand at the artifacts
  before any bar froze (the λ205 A4 lesson at composition). The
  batch's data, each scoped exactly as its adjudication layer
  licenses: (a) the λ181 churn anatomy registers STRUCTURE-FREE
  under the pinned exact construction (Bonferroni 26 classes,
  per-class α = 1/520; 0 fire; the m=6 raw-band flag report-only at
  p ≈ 0.034–0.050 convention-dependent) — the churn a MIDDLE-MASS
  phenomenon (masses 4–13; the 15 heavy classes zero-churned)
  (λ209); (b) the load-bearing witness floor REGISTERS at exactly
  8 B with full provenance: the exit-trace lemma (divergence-class)
  derives the ladder's exit points E_M = ((M+1)/4, −M) on the
  composite kink line −4x − y + 1 = 0 with values forced by algebra
  in M, the closed form B(M) = len(str((M+1)/4)) + len(str(M)) + 4
  reproducing every measured B; the honest scoping 8 = divergence ×
  ladder × serialization (the string-length reading refused; NO
  KILL — the 290-point closure byte-exact) (λ210); (c) the pieces
  quotient's under-determination law SHARPENED: the 8-key vector +
  the ENTIRE recorded derived vocabulary (all six extra leaves)
  under-determines the pieces value — one byte-identical profile
  realizing three values 55/61/67; no recorded-vocabulary
  augmentation can close it (a fresh-data test must add NEW
  leaves) (λ211); (d) the M=6 substrate stratum clause [41, 68] B
  REGISTERED on its own dated surface, the λ199 report-only
  quarantine SUPERSEDED exactly per its own promotion rule (max 68
  EXACT / min 41 EXACT / 0 over / 0 under at 24 cells) (λ212); (e)
  the eq-vs-kink anti-correlation UPGRADED to a PER-NET CORPUS LAW:
  A_n on 18 of 19 nonzero-share line-hosting nets (the exception an
  eq near-miss ≈ 1.09 pp with its kink conjunct holding 17.2074 pp
  (a 94.67× ratio, never a pp figure); the
  kink side nowhere knife-edge, min margin 4.0387 pp at xor4-a1-s2); the
  co-report's kink statistic convention PINNED (count + the
  residual_kink extent class alone) (λ213); (f) the T=15
  coincidence structure REGISTERS as a PARAMETRIZED STRATUM under
  the C1 grid-chance prior: fold's 9 forced by the unique
  ratio-(−2) pair (123/256, −123/128) via Lemma F (M3 complete — 0
  outside the family), xor4's 6 the 3! orderings of the
  shared-factor web 123·(9+41) = 150·41, the 22 zero-nets carry no
  ratio pair; forced-at-the-grid-level, the enrichment premise
  excluded — the full discipline stack (reproduction → structure →
  mechanism → calibration) on one datum, closed (λ214); (g) the
  switcher-absence injection test returns EMPTY-FAMILY: 0 of the 20
  minimal ±1 l2-boundary candidates produce a switcher at either
  gap≡0 adjacency of the λ205 pinned host — the deeper-obstruction
  reading gains its first measured support (at least two-parameter
  or non-boundary; a multi-parameter class a DIFFERENT surface,
  never implied) (λ215); (h) THE HEADLINE READING: the T=15
  coincidences calibrate NOT-STRUCTURED — grid-chance at the
  per-net grid-uniform null (xor4's 6 below its p95 of 9, the
  falsifier fired as frozen; fold's 9 in the explicit-open middle
  band; the alternative null agrees; the pooling ban measured
  load-bearing — per-net null p95 spans 0..18) while the family
  ONE-SEED CONCENTRATION stands byte-exact (fold-a0 9/0/0 on seed
  1200; xor4-a0 0/6/0 on seed 1101 — seed-specific, never
  task-forced: the trained-cohort surprise that survives the
  deflation, itself un-calibrated by the null) (λ216 = C1). Sources:
  PORTFOLIO dated entries λ209–λ216 (all eight ADJUDICATED ACCEPT,
  each with the orchestrator's first-hand machine-record
  verification) + the register's AMENDMENT 1 (2796ac4) and
  AMENDMENT 2 (791d268); the lanes' reports under audits/; the
  wave-17 register (composed next) governs the follow-on firings.

**[DATED SCOPE NOTE (clock-read 2026-11-22, "Sun Nov 22 09:43:34 CET
  2026" read verbatim at compose) — the wave-17 batch: FOUR fireable
  surfaces adjudicated ACCEPT (λ219/220/221/223, each with the
  orchestrator's first-hand machine-record verification); W17-D
  DESCOPED dead-on-arrival at the pre-firing critic (the fresh2026
  disjointness — λ222/238 never fired, never consumed); W17-X
  conditional-UNADMITTED (λ224/240 never fired, never consumed — no
  mid-wave scan landed)]**: the wave-17 register (λ218/234) fired
  under its DATED AMENDMENT 1 (b954693 governing — the pre-firing
  critic's 5 KILL + 4 SHARPEN + 3 NOTE all adjudicated before any
  lane; two of the KILLs were composition defects the orchestrator
  introduced while correcting the scan, registered honestly). The
  batch's data, each scoped exactly as its adjudication layer
  licenses: (a) the precondition-seed co-location question CLOSES
  MIXED — fold-side CO-LOCATED (λ214's ratio-pair corollary carried,
  byte-reproduced at canonical-JSON sha 13f1f9725dad4eeb7737…);
  xor4-side UNANSWERABLE BY GRID CONTENT (the circularity limit: the
  λ214 web vocabulary is entirely hit-defined — 0 hit-free web
  predicates; a grid census cannot separate precondition from hit);
  the corpus's grids MULTIPLICITY-FREE 24/24 (single and joint — the
  repeated-value precondition class never fires on this substrate);
  the one-seed law's xor4-side concentration remains seed-residual
  with NO arithmetic handle at this substrate, and any future
  explanation surface must bring a non-grid-content handle (a
  seed-null calibration or a training-dynamics surface) (λ219); (b)
  123/256 — the value in both λ214 hit mechanisms — is carried by
  EXACTLY THE TWO HIT NETS of 24: SHARED-INGREDIENT RARE under the
  frozen ≤3/≥4 rule (the mechanisms stay arithmetically distinct —
  what downgrades is the independence framing: both draw on the same
  rare ingredient; the lattice baseline E ≈ 0.2656540344 report-only,
  never the rule) (λ220); (c) λ215's own named-but-unfired rider
  fired and closed NEGATIVE: 0 of the 153 unordered pairs of the 18
  injectable ±1 candidates produce an l2 switcher at the pinned host
  — TWO-PARAMETER EMPTY, the obstruction NOT a single-parameter
  artifact; the family measured empty at one AND two parameters of
  the frozen class; the deeper-obstruction reading's two-parameter
  leg closed, sharpening toward non-boundary or ≥3-parameter classes
  (each a different surface, never implied) (λ221); (d) the
  λ216 null's arithmetic refined on both legs: the ORBIT-DIVISIBILITY
  LEMMA registers (every grid-null T3 value lies in 3ℤ structurally —
  S3 orbit sizes {3,6} only, rotation-invariance forcing the shared
  product 0, excluded; 0 counterexamples among 319 stored + 240,000
  re-run values; a standing constraint on all future T3-null
  readings), and the conditional-tail census RE-BUCKETS fold's 9
  from unconditional-middle to conditional-BELOW (P(T3≥9 | T3>0) =
  389/569 ≈ 68% — among positive null draws 9 is a LOW value);
  NOT-STRUCTURED stands — sharpened never flipped; the one-seed
  concentration untouched (null-side arithmetic, never a
  trained-cohort calibration) (λ223). Sources: PORTFOLIO dated
  entries λ219/220/221/223 (all four ADJUDICATED ACCEPT with
  first-hand verification — including the P1 sha independently
  recomputed, the baseline summed exactly, the orbit structure
  independently derived); the lanes' reports under audits/
  (λ219/λ220/λ221/λ223 each with its orchestrator adjudication
  layer); the register's AMENDMENT 1 (b954693); the wave-18 register
  (composed after this close's critic cycle) governs the follow-on
  firings. The wave's standing process rule adopted: wrapper rerun
  subprocesses SINGLE-niced (the macOS double-nice EPERM class,
  twice-registered), the cost-ledger niceness leaf read post-set via
  the implemented getpriority route (the operative content: the rerun
  never double-niced).

**[DATED SCOPE NOTE (clock-read 2026-11-22, "Sun Nov 22 10:05:02 CET
  2026" read verbatim at compose) — the wave-18 batch: THREE fireable
  surfaces adjudicated ACCEPT (λ227/228/229, units 243/244/245, each
  with the orchestrator's first-hand machine-record verification,
  including the orchestrator's own independent exact recomputations of
  the load-bearing statistics — the placement fractions and the
  Poisson-binomial); W18-X conditional-UNADMITTED (λ230/246 never
  fired, never consumed — no mid-wave scan landed)]**: the wave-18
  register (λ226/242, composed 74daf8d) fired under its DATED
  AMENDMENT 1 (9dbb300 governing — the pre-firing critic's 1 KILL +
  2 SHARPEN + 4 NOTE all adjudicated before any lane: the W18-A
  robustness leg's non-convergent protocol + undeclared foregone
  conclusion restructured the surface as a full registration, both
  legs decided; the composition-time changes declared). The batch's
  data, each scoped exactly as its adjudication layer licenses:
  (a) the one-seed law's PLACEMENT layer closes — LEG-1 (the
  wave-16 headline's surviving leg) DEFLATES TO PLACEMENT CHANCE at
  orbit granularity (p_fold = 1/9 chance-level; p_xor4 = 1
  single-orbit vacuity — zero concentration evidence; both grid-null
  concentration rates ≥ 1/20, ROBUST-AGREE; the FULL 24-net canonical
  machinery re-run byte-equal vs both λ223 and λ216) — the
  concentration FACTS stand byte-exact (fold-a0 9/0/0 seed 1200;
  xor4-a0 0/6/0 seed 1101); what deflates is the SURPRISE reading;
  the remaining open layer is the precondition-seed-residual
  question (training-dynamics-gated, never a census); the λ216
  FRONTIERS row's LEG-1 gloss carries the dated correction (λ227);
  (b) the 123/256 co-carrier count is MARGINAL under the
  per-net-uniform null (P(X ≥ 2) ≈ 0.02831546003356043 exact-Fraction,
  in [1/100, 1/20) — neither surprising nor cleanly plausible; the
  exact value registered, never a verdict beyond it; the λ220
  shared-ingredient datum stands — the value rare; the look-elsewhere
  selection declared and unaccounted) (λ228); (c) the ±1
  boundary-injection family measured EMPTY at one (0/20), two
  (0/153), AND three (0/816) parameters at the pinned host —
  parameter-count-robust; the live obstruction hypothesis moves to
  the non-boundary class (a different surface, never implied) (λ229).
  Sources: PORTFOLIO dated entries λ227/228/229 (all ADJUDICATED
  ACCEPT with first-hand verification — three independent derivations
  byte-agreeing on both the placement fractions and the exact
  Poisson-binomial); the lanes' reports under audits/ (λ227/λ228/λ229
  each with its orchestrator adjudication layer); the register's
  AMENDMENT 1 (9dbb300); the wave-19 register (composed after this
  close's critic cycle) governs the follow-on firings. The wave's
  discipline data: the wave-18 register critic found 1 KILL (the
  W18-A robustness leg — the composition's own defect, adjudicated
  by restructure before any lane fired); all three lanes' wrappers
  clean (W18-A + W18-C first-invocation PASS; W18-B invocation-2
  after a preserved measurement-class-leaf FAIL); W18-C the wave's
  first fully-clean lane at the prose class; the standing lessons
  (single-niced reruns; defect counts from committed layers) held.
- Point-location data structures in computational geometry (for exact fast
  evaluation over arrangements).
- Boolean function analysis / Fourier representation (for sign-agreement).
- Mixed-integer optimization exact formulations of ReLU (global fits).
