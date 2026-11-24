# Decision Log

Format: D### | date | decision | rationale | reversible?

- D001 | 2026-11-16 | Repo strategy: single coherent `main` branch; push at
  every checkpoint; short-lived feature branches only for disruptive
  experiments. | GOAL.md §5b; minimal machinery (§22 warns against orchestration
  overhead). | Yes.
- D002 | 2026-11-16 | Continuity: OpenCode goal mode (auto-continue) + STATE.md
  restart doc + git remote as persistence. Client uptime is an external
  dependency, documented in STATE.md. | GOAL.md §2: make continuity operational
  with supported mechanisms. | Yes.
- D003 | 2026-11-16 | Network workaround: local repo config
  `http.curloptResolve=github.com:443:140.82.121.3`; PyPI downloads via
  direct IP; no system changes (no admin rights anyway). | System DNS broken;
  push verification is a GOAL.md §5b requirement; workaround is reversible and
  local. | Yes (config only).
- D004 | 2026-11-16 | Foundation phase = 4 parallel literature fronts, each
  with a single owned output file in `knowledge/litnotes/`: (A) exact/interpretable
  representations of trained ReLU nets, (B) compression/efficiency/compilation,
  (C) mathematical structure of ReLU nets (tropical, splines, polyhedral),
  (D) lower bounds/cross-field/impossibility. | GOAL.md §3 breadth-first +
  §12 separable subagents; stable file ownership prevents overwrite conflicts.
  | Yes.
- D005 | 2026-11-16 | Pilot-001 design: pure-Python, fully exact (Fraction
  arithmetic), 2-input ReLU nets; activation-pattern enumeration with exact
  polyhedral feasibility via pairwise-intersection test; verification by
  exact-equality sampling; honest storage/latency accounting. | (a) numpy/scipy
  not yet available; (b) exact arithmetic makes the pilot a *proof of concept
  of exactness*, not a tolerance-based approximation — stronger evidence,
  zero dependencies; (c) GOAL.md §22 requires an end-to-end workflow pilot
  before extended runs; (d) honest baseline for representation direction A.
  Limitations: d=2 only (higher-d needs LP or exact vertex enumeration —
  later); pure-Python latency numbers are structural, not absolute. | Yes.
- D006 | 2026-11-16 | Post-pilot redirect: the naive (polytope, affine map)
  list is refuted as the target representation (storage/latency-negative);
  priority goes to structure-sharing forms: H001 carried-state diagrams
  (exp-002 measures merge rates) and E2 point-location variants; E3/E4 stay
  parked pending Fronts C/D literature. | GOAL.md §13/§21: preserve the
  negative result as a baseline, pursue the mechanism behind the edge-case
  win (degenerate net lookup beat forward pass) and the saturation/sparsity
  observations. | Yes.
- D007 | 2026-11-16 | exp-002 designed and its predictions pre-registered
  (H001 PR1/PR3) BEFORE running; states deduped by exact rational equality;
  F_2 cross-checked against pilot-001 for end-to-end validation. | GOAL.md
  §16/§20: criteria fixed before results; reproducibility from raw artifacts.
  | Yes.
- D008 | 2026-11-16 | Post-exp-002b pivot WITHIN H001: compression claims
  (C2) are declared refuted at toy scale (mechanism fully characterized:
  100% of exact merging is dead-branch confluence; zero 6-digit approximate
  redundancy); the hypothesis's load-bearing claim becomes canonicity
  modulo gauge (C1), supported by: TADS's explicit no-canonicity stance
  (verified in the primary source), the confirmed absence of any canonical
  form for continuous-input PWL functions (Front A), and our gauge-covariant
  state structure. Next: exp-003 (gauge-transform → DADD isomorphism test,
  exact arithmetic) + proof attempt. | GOAL.md §13/§15: follow the measured
  mechanism, keep the negative result, keep alternative directions alive
  (E2/E3/E4 unchanged); the pivot is a narrowing of claims, not a silent
  goal substitution — the objective (novel representation with measurable
  benefit in a stated scope) is pursued via the canonicity/operating-mode
  value of the DADD. | Yes.
- D009 | 2026-11-20 | Consolidated decisions of the exp-038b census window
  (details in the cited primary records; this entry makes the decision log
  current): (a) RE-RUN ADJUDICATION STANDARD: b2 is adjudicated against the
  first epoch by the deterministic-prefix argument — every predicted value
  (iteration lines, certificates, localization) must land BIT-IDENTICAL; any
  single mismatch blocks that net's adjudication. Outcome: all 13 first-epoch
  certificates confirmed bit-identical, zero mismatches
  (experiments/exp-038-dualpair-forms-census/PREDICTION-TABLE-first-epoch.md).
  (b) OPEN-STRETCH CONVENTION: past the exhausted deterministic prefix
  (b.txt ends at rand23's rung-2 header), NO predictions are made or implied;
  open nets are logged observation-only, with genuinely open outcomes
  (e.g. rand23 rung-2) explicitly labeled and their values recorded as new
  information only after landing. (c) SIGN-DROP FINDING HANDLING: the exp-037
  restriction-sign omission was fixed forward (exp-047 uses the SIGNED
  restriction), impacted proofs were first-hand re-verified as unaffected
  (all-positive-sign supports; banked certificates are dual-path
  convention-independent), and the staged λ77 prompt was flagged for
  adversarial examination (audits/FINDING-2026-11-20-restriction-sign-drop.md).
  (d) LANDING PRE-STAGING: results-layer template, FRONTIERS registration
  skeleton, and census scoreboard (auto-extracted per-net certificate table,
  aggregate sparsity, cost accounting) prepared and verified BEFORE landing so
  the landing step is mechanical; the five blocking cross-checks are pinned in
  the template. Rationale: GOAL §16/§20/§26-29 — pre-registered criteria,
  honest adjudication, durable record. | Yes.
- D010 | 2026-11-21 | exp-038b LANDING ADJUDICATION (the pinned
  procedure executed on the drain signal "exp-038b done; queue
  drained", serial-resume.log 05:15:06 CET). (a) RUN ADJUDICATION:
  VERDICT accepted — 28/28 nets INCONSISTENT-both-rungs-with-
  verified-certificates, 0 RESCUED, 0 other, 47090s; the five
  blocking cross-checks ALL PASS (STATE landing entry; X5 extends
  D009's deterministic-prefix verification end-to-end: all 13
  first-epoch certificates AND localization records bit-identical).
  (b) GATES vs PREREGISTRATION-FC-P3.md: primary prediction MATCH
  (the dual-pair crossing-point completion FAILS at K≤2-grade on
  the entire certified cohort); K1 (resolution) does NOT fire;
  K2 (verification) does NOT fire. F-38.1 recorded CANDIDATE
  (second hand = a NEW λ-number ≠ λ77, per queue-readiness obs.1).
  (c) §28 EMBRYO ADJUDICATION (before promotions, as pinned):
  CE-A DOWNGRADE CONFIRMED (uniformity fired; pocket-distance
  prediction failed — the CE-A probe records stand as the evidence);
  CE-C DOWNGRADE CONFIRMED (soundness confirmed, cost premise
  falsified: 3.8×/7.0× < 10× bar); CE-B ALIVE — its two mathematical
  assets are ACCEPTED and PROMOTED: λ80's three-pass adversarial
  report (234 exact nets, zero counterexamples; every draft exhibit
  reproduced; §5 prose falsifications found, repaired 06428a8,
  re-checked CONFIRMED, wording-passed, pass-3 PROMOTION-READY) is
  ACCEPTED, and with it the sharp bound is adjudicated PROVEN:
  M010 (W≥5 pigeonhole) and M11 [M011] (W≥3 sharp bound, full
  scope, c=0 stratum closed) enter the durable record at
  math/notes/ with scope flags (machinery wall-set notion;
  build-returns quantifier; regime-B λ<0 gluing assert stratum
  FLAGGED not resolved). First-hand §29 novelty spot-check:
  SCOPED-NOVEL (NOVELTY-SCAN-LOG.md 2026-11-21; sources [GL-22],
  [GLR-23], [HR-19], [Serra-18], [Pet-19], [UCLA-26] logged).
  Honest accounting preserved: two falsified first-hand
  predictions recorded with corrections (positive same-sign c=0
  rows are activators; the "only escape" L-FIRE claim), one
  machinery-level open item (the f_B/pieces gluing divergence)
  carried as a flag. (d) QUEUE-DRAIN ORDER (frozen, now unblocked,
  one at a time): λ74 (exp-038 second hand, amended staged prompt)
  → λ77 (exp-040/F-40.1) → FG-P1b → λ78 → λ79 → FG-P2 (exp-041) →
  exp-042 → exp-043 → exp-044 → exp-045/H012 → FC-P4-run (exp-047,
  the one-line LAUNCHED=True flip). (e) H004 prereg to be written
  this landing per its gating decision; FRONTIERS.md F-C
  registration block pasted after the λ65/UNIT-92 dated correction
  in that row cell. | GOAL.md §13/§15/§28/§29: claims promoted only
  with verification evidence; negative results and falsified
  predictions kept with equal prominence; queue discipline held. |
  Yes.
- D011 | 2026-11-21 | λ74 (UNIT NINETY-NINE) ACCEPTED — F-38.1
  promoted CANDIDATE → REGISTERED-negative. The second hand
  re-derived the restriction argument + concurrency diagnosis,
  replayed 21 nets / 42 rungs BIT-IDENTICAL (incl. the mandated
  rand06-r2 139w/3875 at 12,550 s and rand23-r2 153w/1685, the
  never-resolved rung), re-executed X1–X5 independently (0
  mismatches), tested the perpendicular-swap adversarial reading
  (6/6 INCONSISTENT — no rescue), confirmed no classical
  prescription exists ([C-29..C-31]), and re-verified the
  b2-RESOLUTION repairs, the B1 scope cede, and the PROVISIONAL
  discipline. SEVEN CATCHES, all re-verified first-hand by the
  adjudicator before acceptance: C1 weight-max 276 (rand18-r2, not
  271) — registration corrected; C2 compute-boundary
  premise+arithmetic (44 forms; 109,827 ≈ 1.1×10⁵; the 1.2×10⁵ was
  a 4·n(n−1)(n−2) miscount; conclusion stands) — dated errata on the
  frozen prereg + registration + results layer; C3 the prereg's
  parallel-class census irreproducible + internally inconsistent
  (true: 2/28 no-parallel, rand11/rand14; impossible a fortiori via
  the PROVEN M010 with 19 nets at W≥5) — dated erratum appended;
  damage none (predictions/gates unaffected; concurrency datum
  stands 56/56-verified); C4 rand29-r2 = 4178.8 s (JSON convention)
  — results layer corrected; C5 cheapest = rand19 AND rand11 (tied
  18.2 s) — corrected; C6 deepest ladder is a 15-iter tie
  (rand06-r2, rand01-r2), and the 395-atom min is shared by FOUR
  rungs (rand01/11/14/21-r1) — META-CATCH ON THE AUDITOR: λ74's own
  C6b said three; the adjudicator's grep found four, corrected
  accordingly; C7 §4's localization sentence tightened to the weak
  claim (50/56 near-triple witnesses; median mass 3.3×10⁻⁵; NOT
  mass concentration). | GOAL.md §13/§15/§28: promotion only on
  ACCEPT after first-hand re-verification of every catch; frozen
  preregs corrected by dated errata only; auditor errors recorded
  with equal prominence. | Yes.
- D012 | 2026-11-21 | Triple second-hand adjudication + wave-2
  portfolio promotions. (a) λ81 (D010 promotion review): ACCEPT —
  PROMOTION SOUND, zero catches; 160 fresh probe nets, 0
  counterexamples; the M1 assert exhibit + P5 signature table
  reproduced; the commit chain 7c8fe09→06428a8→353b015→5d53eac→
  93e734f verified end-to-end; three non-blocking observations
  recorded — M010's "no caveat" wording clarified by dated note
  (no MATHEMATICAL caveat; scope flags binding on every reuse;
  future statements carry the flags inline), bare "PROVEN M010"
  citations in dated records noted (cohort-scoped usage, no
  catch), the frozen scratch CONJECTURE line exempt under the
  frozen-record discipline. (b) λ82 (H004/exp-048 prereg audit):
  ACCEPT — the prereg's §2 vertex-sup certification UNSOUND for
  K≥2 (f−ĝ is a per-cell degree-≤K polynomial; runnable
  counterexample: registered vertex certificate 0 vs true
  residual ≈3.0958 at (−2,3/2) on rand02) AND VACUOUS by
  fit-design interaction (interpolating fit ⇒ certificate
  identically 0 ⇒ DECAY auto-confirms; a preregistered test that
  cannot fail is not falsifiable); at K=2 the registered fit does
  not exist on the frozen machinery (rref INCONSISTENT, 245
  atoms); both flaws re-verified FIRST-HAND by the adjudicator
  re-running the probe. DATED CORRECTION LAYER adopted (appended
  to the prereg): certified interval [L,U] (exact evaluation
  points for L; Bernstein coefficients over cell triangulation
  for U — no sampling), DECAY on U / STALL on L with the banked
  dual-certificate lower bounds dist_K ≥ 1/‖μ‖_TV (K≤3, near-zero
  cost via exp-047's replay arm), decoupled fit grid +
  pre-committed subset rule (all degree-≤2 atoms + top-64 by grid
  correlation; float selection registered as non-certificate),
  K1 re-keyed, dropped-nets-force-MIXED, P1-gate scope fix (P2
  adds a nonzero-case precondition smoke), atom counts corrected
  4523–6845, cost re-registered. Zero run cost — the executor
  never existed. (c) λ77 (exp-040/F-40.1 second hand): ACCEPT —
  zero catches; census rerun confirmed 101/40/2405/0 + base rates
  0.8942/0.8614 (adjudicator re-ran independently: 51 s, 0
  per-entry diffs); fresh-universe hunt 0 falsifiers/3,543
  entries; the closed form is verbatim the λ66-B function;
  restriction-sign finding CONFIRMED with impact assessment
  intact; exp-047 cross-validation ALL GATES (A/B/S/C) PASS —
  re-run first-hand by the adjudicator; the FC-P4 launch
  precondition is BANKED. **F-40.1 → REGISTERED**, merged with
  F-29.6's refutable scope (dated block at the FRONTIERS
  arrangement-confinement row). (d) WAVE 2: H013 (iterative-root
  factorization), H014 (exact moment fingerprint), H015
  (comparison key), H016 (additive-separability census, PRIORITY
  1) promoted to the portfolio (E16–E19); the three scan-first
  kills ratified; the wave-2 §29 scans remain worker-grade
  PROVISIONAL pending the first-hand re-audit lane. |
  GOAL.md §13/§15/§27/§28/§29: promotions only on ACCEPT after
  first-hand catch re-verification; prereg flaws corrected by
  dated layers before executors exist; outside-family quota
  maintained; falsifiers-first discipline held. | Yes.
- D013 | 2026-11-21 | λ83 (FG-P1b second hand) ACCEPTED WITH A
  META-CATCH ON THE SECOND HAND, and exp-049's executor repair +
  FOLD landing recorded. (a) λ83's audit substance stands: 2,000-net
  subsample byte-identical (32 skips = transcript checkpoint), the
  P-B1 exhibit verified at CONTENT level (canonical region JSONs
  byte-identical, no hash collision, no permutation artifact), all 15
  aggregates reproduced, estimator conventions verified (log2 —
  CATCH 1; the remit's "natural log" was the remit's error; ratios
  base-invariant), skips confirmed as the M011 gluing assert stratum
  (CATCH 5), its LCG double-consume self-corrected transparently.
  BUT its CATCH 4 "no bar effect" dismissal was FALSIFIED by the
  orchestrator's first-hand recomputation from the stored keys: on
  the common support (9,860/9,860) ratio_struct_func = 0.99724 <
  1 — the P-B2 bar FLIPS from REFUTED (executor reading 1.00051,
  H_struct over all 10,000 incl. the 140 near-uniform-struct skips)
  to CONFIRMED-WEAK; the convention shift is 6.4× the margin.
  ADJUDICATION: the prereg did not pin the estimator population;
  both readings recorded; the CONSERVATIVE reading registers
  (weak-confirm). The initially-registered REFUTED is VOID as
  unqualified; the ordering leg's obituary stands in SUBSTANCE
  (≤0.3% from parity under both conventions — effectively no
  coarsening headroom via exp-022 struct_key) but with corrected
  bar language. P-B1's machinery finding REGISTERED (242 splits +
  exhibit + two-directional cross-cutting) with λ83's scope flags
  binding (struct_key not unit-permutation-invariant — no "no type
  coarsens function" claims; func_key = certified-box equality).
  CATCH 6 discharged: the FG-P1b results layer written to the
  exp-039 README. FRONTIERS registration block appended at the
  FG-P1 row. (b) exp-049: the executor-writer's registration
  reviewed (D1–D7 all approved; 33/33 self-tests after the repair),
  LAUNCHED; attempt 1 CRASHED on the first degenerate net —
  diagnosis confirmed first-hand (build_factor stale-end chain on
  merged factors; the corroboration loop's piece-location max()
  over an empty range); REPAIRED (one line: chain end = domain end;
  4 regression battery cases added); attempt-1 transcript
  preserved; the fresh complete run LANDED (35.8 s): S28 = 0/28
  separable (exact witnesses; ν spectrum 0.00434–0.4201, ratio
  96.8, median 0.0654), 414/414 degenerate separable ALL
  collapse-explained, BRANCH FOLD (F) per the frozen §5 — pocket =
  degeneracy pocket, folded into F-C boundary theory, no new
  frontier. λ85 FIRED (second hand incl. the repair audit).
  | GOAL.md §13/§15/§28: first-hand re-verification of every
  catch — including the second hand's own errors; conservative
  registration when a bar outcome is convention-dependent; the
  crash-prevents-corruption outcome recorded honestly. | Yes.
- D014 | 2026-11-21 | λ85 (exp-049 second hand) ACCEPTED — the FOLD
  REGISTERS. Deterministic replay byte-identical (442 records +
  adjudication; 36.3 s scratch re-run); the repair audit VERIFIED
  (pre-fix code reproduced the stale chains and the crash class;
  the fixed build_factor proven by a 2000-trial invariant fuzz;
  the crash net's factors rebuilt by hand — canonical forms
  confirmed; all 4 regression cases pin the class); the
  biconditional + both proof obligations re-derived, with a
  constructed coincident-wall adversarial probe (genuine kink wall
  CONTAINING the u-slice) correctly REJECTED with a direct-verified
  witness; both lower bounds independently recomputed (exact match
  on rand02/10/27); the 414 collapse reading verified at the
  strictest level (0 offenders; 16-net independent-path sample);
  0 branch-changing findings. ONE CATCH (non-blocking, verified
  first-hand by the adjudicator): the results layer's "median
  0.0654" is the upper-middle (15th) order statistic (113/1728),
  not the standard even-count median (893/13824 ≈ 0.06460) — dated
  erratum appended at the results layer + the fold registration;
  no bar input affected (r ≥ 4 reads max/min = 484/5 exactly).
  Two non-blocking notes recorded: obligation-(ii)'s "not parallel"
  parenthetical is imprecise for coincident walls (λ85's probe
  empirically closes the gap); the fold language is the prereg's
  pre-committed scope, not an architecture-class universal.
  DISPOSITION: the FOLD registers — the additive-separability
  pocket on the [2,2,2,1] universe is EXACTLY the degeneracy
  pocket (0/28 cohort with exact witnesses + the 96.8× ν spectrum;
  414/414 degenerate, all collapse-explained); folded into F-C
  boundary theory per the pre-committed rule; NO new frontier.
  H016 status: embryonic → RESOLVED-BY-FOLD at scope (honesty line
  fired exactly as pre-committed). | GOAL.md §13/§15/§28: the
  full pipeline (creative → filter → scan → smoke → prereg →
  executor → run → second hand) completed inside one day for a
  wave-2 candidate, with one crash honestly repaired mid-flight. |
  Yes.
- D015 | 2026-11-21 | λ84 (H013 Lemmas A–F second hand) ACCEPTED —
  Lemma F PROMOTED TO PROVEN as M012 (durable record
  math/notes/M012-width2-determinant-obstruction-squares.md; map
  entry in knowledge/map.md). The orchestrator re-verified every
  catch FIRST-HAND: A1 real (false cover claim + unhandled
  constant-piece case) with the repair adopted AMENDED — a
  META-CATCH on the second hand: λ84's own repair text misses the
  rank-1 image-along-wall sub-case (realizable in-family; the
  orchestrator constructed the instance W2=[[1,5],[0,1]],
  b1=(0,2), c=(7,−2); F develops 2D strips meeting no full-dim
  R(c,c'); statement survives via the closed-cell pattern
  argument); F1 verified (Δ=0 iff failure; the folded amendment
  already clean); E1 verified by hand (width-2 one-hidden-layer
  has at most one rank-2 slope); W1 verified by hand (W3=I ⟺
  outw=(1,0)∧h=x2 ⇒ W2 IS an all-active lift slope) — the H013
  fold's parenthetical corrected as a dated layer, cohort fact
  stands (9/9 machine-reproduced); AM1 draft-only (fold verified
  clean); SMOKE-REC verified (rand11/25's recorded far-field
  rows unrealizable — dated note at the smoke report); D1 verified
  (strip-cone definitional gap; no verdict affected). S1 verified
  BY HAND (depth-agnostic: slope dets ∈ {0, ∏detWi} — one sign
  class; composition squares it) + λ84 corroboration 60/155/0 —
  the H-kill and the rand02 lift-kill now ALSO exclude
  census-form [2,2,2,2] factors. S2 verified BY HAND (the Tier-1
  kill is exactly det(W3)det(W2)<0 ∧ fully-active region nonempty,
  piece-level) — feeds the future H013 battery design. λ84's
  161-check battery re-run first-hand: 161/161, 5.12 s. Lemmas
  B/C/D/E verified by λ84's from-scratch derivations (C's
  square-root characterization: 5008 cross-checks; D width-4
  realization machine-confirmed; E values byte-identical). All
  corrections applied as DATED LAYERS (case analysis corrections
  layer; H013 verification layer; smoke-report note) — no
  retro-edits. M012 carries scope flags: all-square width-2 only,
  squares only (K≥3 uncovered), field-free, embryo-level (a §29
  re-audit required before any FINDING elevation). | GOAL.md
  §13/§15/§28: first-hand re-verification of every catch —
  including the auditor's own repair text; three hands before
  PROVEN; conjecture-vs-proof separation maintained. | Yes.
- D016 | 2026-11-21 | λ86 (exp-050 second hand) ACCEPT — 0 catches;
  the exp-050 landing is FINAL. First-hand re-verification at
  adjudication: λ86's independent battery re-run by the orchestrator
  (clean; 0/45 B+W mismatches on the 6-net sample via the
  triangle-fan/Beta engine — a genuinely different exact route
  covering the higher orders the M*=0 outcome never exercised);
  replay byte-identical modulo timing meta; red/green revert checks
  passed on the attempt-1 repair; 378-erratum verified append-only;
  §10 items performed (greedy/order-determinism honestly flagged
  trivial by M*=0, not performed vacuously); counterexample search
  empty; raw-byte flip check 28/28 (no flip). OBS-1 recorded
  (unreachable), OBS-2 dispositioned (registration-era transcript
  note; artifacts un-retro-edited). Outcome registered per the
  frozen §5 E branch: representation leg LIVE at cohort scope;
  finding = the per-net storage table + the uniform order-0
  hardest-pair structure; H014 → ANSWERED-AT-SCOPE (E); the §29
  first-hand novelty re-audit still gates any FINDING-level claim. |
  GOAL.md §13/§15/§28: the auditor's own work re-verified; scope
  caveats binding. | Yes.
- D017 | 2026-11-21 | exp-052 prereg (H013 Tier-1 census) FROZEN
  after first-hand review. The drafter's control table verifies
  CLEAN — the first of the wave (independent loader probe: all
  nine subsample det products + the K1 witness + both row-sign
  certificates byte-equal; hand re-derivation of CE/CΔ/CF exact;
  the J = W3W2 slope algebra for rand02 reproduces the recorded
  far slope exactly). D10 caught and adjudicated: λ84's S2 text
  slip W2(1,1)T = (2/3,13/6) → true (2/3,2) — dated note appended
  at the λ84 report (cosmetic; conclusion unaffected). D1-D12
  approved; D2 approved WITHOUT the optional far-census leg (the CE
  control registers the divergence class as a known answer; the
  orchestrator declines the far corroboration mandate). Bars frozen:
  E (κ>=9) / M (1-8) / K (κ=0, Tier 1 retired) / X forced —
  verified exhaustive and exclusive; the one-sidedness law binds.
  exp-052 executor-writer TO BE FIRED. | GOAL.md §26-§27 rule 8;
  the exp-051 §14 join-provenance lesson applied pre-freeze by the
  drafter (D7); the twice-learned control-table standard passed
  clean for the first time. | Yes.
- D018 | 2026-11-21 | λ78 (FG-P1 second hand) ACCEPT-with-
  corrections; P-A's obituary PROMOTED PROVISIONAL →
  REGISTERED-NEGATIVE. Both catches verified FIRST-HAND by the
  orchestrator with machine probes (seconds): C1 — the P-B
  "[2,2,2,1] machinery mismatch" diagnosis is FALSE (fb.type_key
  succeeds 1,968/1,968; the TypeError is the executor's own
  raw-key json.dumps on tuple keys; the identical error fires on
  a genuine ν-family net; the prereg's canonical key serializes
  fine — a prereg deviation by the executor). Corrected prefix
  measurement (λ78's): H(type_canonical) = 9.975 > H(func) =
  9.616 — P-B ordering FAILS (within the 1-bit bar). C2 —
  func_key is NOT function-canonical (equal functions, different
  keys): 239/600 symmetry probes (orchestrator reproduction
  20/80), 93 split fingerprint groups, 91/91 arrangement-vertex-
  proven equal pairs; H(func) INFLATED (an fk-partition upper
  bound); true ratio ∈ [0.850, 0.877] ≫ 0.5 — the refutation
  ROBUST; corrected floor ≈ 11.2 bits / saving ≈ 15%; P-C
  STRENGTHENED (≥ 17.9% sub). Dated correction layer on the
  exp-039 README (incl. the FG-P1b fk-relative annotation + the
  cost-overtime attribution fix); FRONTIERS note inserted; the
  func_key ⟸-direction erratum propagated to exp-051's prereg
  (§15) with the landing-unsaffected analysis (direct witnesses).
  | GOAL.md §13/§15/§28: the auditor's work re-verified; the C2
  finding is WAVE-LEVEL (binding on every func_key user). | Yes.
- D019 | 2026-11-21 | λ87 (exp-051 second hand) ACCEPT — the
  exp-051 landing is FINAL; H015 → ANSWERED-AT-SCOPE (M branch).
  CATCH-1 verified first-hand by machine (f = (0,1,2),
  g = (0,1,1): P-keys separate, NO order witness — the D3 lemma
  false in general; latent, fail-loud, non-firing on the cohort;
  pinned in prereg §16 for successors; no landed-artifact edit
  demanded). NOTE-1 (K∩D D-first) pinned. λ87's independent
  engine reproduced everything (28/28 nets, 368 anchors, all
  keys/bytes, ft_P = ft_V = ft_P(A_2) = 0, the 605-byte gap,
  trap numbers, the 220-cell centroid check); both halves of the
  orchestrator's strengthening critique red/green-confirmed.
  Portfolio E18 note written. | GOAL.md §13/§15/§28. | Yes.
- D020 | 2026-11-21 | λ88 (exp-052 second hand) ACCEPT — the
  exp-052 landing is FINAL; H013's Tier-1 census leg ANSWERED (E).
  First-hand re-verification at adjudication: λ88's verifier
  re-run by the orchestrator (715/715); its independent engine
  (lexicographic ℚ[ε] infinitesimal FM — strictness encoded
  algebraically, no case machinery) reproduced all 84 verdicts, the
  kill certificates, the emptinesses, and the honesty sweep (every
  piece det ∈ {0, P}; no hidden negatives). CATCH-1 verified: the
  INCLUSIVE/INCONCLUSIVE slip is in the ORCHESTRATOR'S OWN results
  paraphrase (the registered output is correct) — dated erratum
  applied; the third meta-catch on orchestrator prose this wave.
  λ88's own four development bugs disclosed in its report (one
  caught by the prereg's K1 known-answer control — the discipline
  working as designed). rand11|x₂ remit clarification noted (no
  cohort-uniqueness claim in the landing). | GOAL.md §13/§15/§28. |
  Yes.
- D021 | 2026-11-21 | λ89 (the H014 §29 first-hand novelty
  re-auditor) ACCEPT — the §29 obligation for H014 DISCHARGED;
  verdict SCOPED-NOVEL at the scoped wording; the FINDING-level
  claim REGISTERED in the H014 record at λ89's Part 4(c) wording.
  First-hand spot-checks at adjudication: CATCH-1 (the wave-2
  file's title paraphrase for arXiv:2406.04103) confirmed by
  direct fetch — "Multistep Distillation of Diffusion Models via
  Moment Matching" (Salimans, Mensink, Heek, Hoogeboom); the
  content claim stands; dated erratum appended to the wave-2
  audit. The top nearest neighbor Zhang–Bölcskei (2602.00266)
  confirmed first-hand to exist and match λ89's description
  (complete structural identification via MV-logic substitution
  graphs — which sharpens the honest position: the structural
  occupant subsumes the EQUALITY side, leaving this instrument's
  delta as the cheap ONE-SIDED inequality certificate + the
  storage comparison). λ89's scan additions (Taubin–Cooper/Hu
  genre ancestor; Zhang–Bölcskei promoted to named nearest
  neighbor) incorporated. | GOAL.md §29 (per-claim novelty
  re-audit, ≥3 nearest works first-hand — met: 7 citations
  re-verified + 4 neighborhoods examined first-hand); §13/§15. |
  Yes.
- D022 | 2026-11-21 | λ79 (the Claim-A design-draft second hand,
  3rd continuation after two silent deaths) ACCEPT-AND-REPAIR — the
  draft's mathematical core VERIFIED (the §8 D2.i closure sound and
  its anti-parallel disposition shown NECESSITY; lemmas A–G/W
  faithfully transcribed, all [P2] labels recorded; the transport
  table matches all frozen records); four precise defects + three
  cleanups, EVERY catch re-verified first-hand by the orchestrator
  (C1: the frozen probe output lines 13–14 print two DIFFERENT
  (1,1)-maps — "five maps"/the (11,id)≡(11,swap) collapse is
  FALSE, six maps, closure unaffected since (11,swap) sits in the
  pillar branch (σ(1,1)=(0,0)); C2: σ⁻¹(00)=(1,1) not mixed for
  the (11)-maps; C3: verified by direct σ-structure computation —
  T1/T2 have NO point block at (1,1), Q1/Q2 only via one-step
  conjugation; C4: the S4 fifth B₁₁ shape; C5: the composition
  reversed vs the scoping's T2 semantics; C6: label normalization;
  C7: the fixed-point enumeration hand-verified — only swap∘(1,1)
  fixes points, the two mixed). Constructive: R1 the D2.ii W1
  instance (verifier re-run clean; regime NON-EMPTY, census
  detector must be PROFILE-based, W1 pre-registered as
  calibration); R2 σ=id both-cutting CLOSED (hand + machine);
  R3 the addendum verified. §9 DATED REPAIR LAYER written on the
  draft; status DRAFT → REGISTERED-DESIGN; the §4 census
  LAUNCHABLE with the two amendments bound into its prereg.
  | GOAL.md §13/§15/§27/§28 (both-way falsifiable bars; the
  auditor's REJECT-AND-REPAIR honored with mandatory edits as a
  dated layer, no retro-edits). | Yes.
- **D023 (λ90 adjudicated, 2026-11-21)**: exp-041 (FG-P2) landing
  ADJUDICATED-FINAL — REJECT-AND-REPAIR honored. The auditor's
  independent machinery (own geometry, own table logic, plus a
  table-free value-level oracle path, 485 points) reproduced every
  stored ground-truth field on all 28 nets with ZERO mismatches,
  the miss-model census (2.3237 expected vs orchestrator 2.32,
  P(≥3)=0.410), all bar aggregates, and the F8 refutation — the
  four bar adjudications stand. All four catches re-verified
  FIRST-HAND by the orchestrator (exact arithmetic + the archived
  F6 output): CATCH-1 the "two highest-risk = the two misses" claim
  FALSE (27w2 is rank 6/144 behind four detected walls; the
  model-consistency verdict unchanged); CATCH-2 threshold λ₀=6.638
  not ≳6.4, sizing 15,827–16,314/ℓ_func, certifies ℓ_func ≳
  2.47–2.55; CATCH-3 ē = 0.4167–0.4295·ε (the 0.53 stale from a
  wrong 77-point enumeration; the census used the correct 48);
  CATCH-4 F6 prose net 7 = 4/11 (not 6/11), net 3 = 4/7 (not 7/11),
  ε=1/4 stress set gains net 7 (observed ✓). Repair layer dated in
  the exp-041 README; refinements registered (box-edge halving →
  expected ≈2.39; coupon_fit second bias ≈ln2; net 19 off-box line
  x=121/30). H003's record gets the landing pointer next.
- **D024 (orchestrator machinery-dependency audit, 2026-11-21)**:
  QUEUE REORDER — the R1+R3 reps.build repair is INSERTED between
  the exp-039 integrity sweep and exp-043, ahead of the rest of the
  frozen queue. First-hand audit (grep-level + code read):
  exp-043 (reps.build l.122, 221), exp-044 (l.138, 175), exp-045
  (l.108 — and it CONSUMES exp-043's func_keys), exp-046 (l.516,
  540) ALL consume the λ92-adjudicated DEFECTIVE region machinery;
  running them pre-repair would bake the silent-misroute stratum
  (~2.5–3.5% corrupt-key risk on random [2,2,2,1]-stream nets, plus
  missing-wall corruption of wall-based censuses) into four
  registered results. exp-047 (reps.net_eval only — direct forward
  evaluation, no region routing), the chirotope count, and exp-048
  are SAFE and keep their relative order. New order: exp-042 (in
  flight) → integrity sweep → R1+R3 repair executor + battery +
  no-regression rebuild (per the FROZEN REPAIR-PREREG-R1R3) →
  exp-043 → exp-044 → exp-045/046 (launch reviews get dated layers:
  the 140-skip clauses become vacuously satisfied — expected skips
  140 → 0 post-repair; preregs NOT retro-edited) → exp-047 →
  chirotope → exp-048 → exp-053. The exp-043–046 preregs' skip
  accounting (predicated on the FG-P1 140/10,000 precedent) is
  formally still satisfiable post-repair (fewer skips than the
  precedent = pass), so NO prereg freeze is invalidated — the
  machinery under them simply becomes correct.
