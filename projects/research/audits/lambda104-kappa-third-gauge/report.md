# λ104 (unit 120) — H017's κ THIRD-GAUGE PROBE (preregistration-first worker lane)

**Fired**: 2026-11-22 early hours, per `audits/lambda104-kappa-third-gauge-PROMPT.md`
(self-contained, orchestrator-staged). **Lane**: provisional worker under the
§28 two-hands regime — results PROVISIONAL until the orchestrator adjudicates.
**Registered open question under probe** (from the 2026-11-22 λ101
adjudication layer of the H017 record): κ(N)'s invariance is machine-verified
only under the rescaling and permutation gauges (λ99 J4); GLR-23's hidden
symmetries (mechanism (iv): continuous f-preserving moves on degenerate
strata) externally threaten gauge-completeness. **The probe decides: does κ
SURVIVE a third, qualitatively different gauge, or does it BREAK (demoting
the key to a screen)?**

All arithmetic EXACT (`fractions.Fraction`); no floats in any verdict path.
Read-only on the repo except this directory. Frozen artifacts read-only:
`audits/scratch-l92/probe-l92-results.json`,
`audits/scratch-l92/probe-l92-followup.txt`,
`experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json`.
`probe_l92.py` and `join_seed.py` are NEVER imported (both execute at module
level); required functions are COPIED VERBATIM with dated provenance notes.

---

## 0. Restart / failure note (recorded honestly, never silenced — mandate item 1)

The FIRST launch of this lane (this session, earlier turn) performed the
required background reading (the H017 record in full incl. all dated layers;
λ99 `profile.py`, `join_seed.py`, `report.md` incl. the orchestrator
adjudication; the λ101 re-audit report incl. its adjudication; GOAL.md
§26–§29) but **exited (code 1) before creating any file or committing
anything** — no computation ran, no frozen artifact was touched, and no bar
was at risk (nothing existed yet). Self-diagnosis: the lane stalled in
extended gauge-design analysis without issuing the write-first file actions,
violating the write-first mandate's order of operations. The orchestrator
ordered a proper restart. This skeleton is the restart's first action,
BEFORE any computation. Lesson applied: write first, compute second.

## 1. Prompt anchor / garble check (the λ100/λ101 lesson)

Every name, path, and claim in the prompt was checked against the repo
first-hand (this session): `audits/lambda104-kappa-third-gauge-PROMPT.md`
(read in full), `hypotheses/H017-coincidence-profile-canonical-type.md`
(exists, read in full incl. the λ99 results layer, the 2026-11-21 dated
correction layer, and the 2026-11-22 §29 repositioning layer),
`audits/lambda99-h017-profile-seed/` (exists: `profile.py`, `join_seed.py`,
`report.md`, `run-output.txt`), `audits/lambda101-h017-novelty-reaudit/
report.md` (exists, read in full incl. adjudication),
`audits/scratch-l92/probe-l92-results.json` (exists, READ ONLY; phaseA
par_key_matches 10000, skip_count 140; phaseB records with per-net params
verified first-hand at the head of the file),
`experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json` (exists, READ
ONLY). No garbled names found. One dating note, recorded honestly: the env
date reads 2026-11-21 while the prompt is dated 2026-11-22 early hours (the
λ101 adjudication is likewise "2026-11-21/22"); layers below are dated
"2026-11-21/22" to stay truthful to both. The exp-042 prohibition (a run in
flight) is honored: nothing under `experiments/exp-042-h008-pocket-tilt` is
read-for-write, executed, or touched.

## 2. Background absorbed (in the prompt's order, first-hand)

- **H017 record** (`hypotheses/H017-coincidence-profile-canonical-type.md`):
  P(N) = level-1 line census + per-parent-state masked-form proportionality
  classes with the exact class-sum glue/kink verdicts (the criterion is
  classical Kahlert–Chua per the 2026-11-22 repositioning layer — the dyad
  lemma + ΔJ=0 — credited there); κ(N) = sha256 of the scale-invariant core
  of P(N); λ99 J1–J3 = the validated parameter-side screen (100% on the
  frozen universe); J4 = the two-gauge key-invariance witness (n=2193
  rescaling: `32c60bf7…` both twins; n=175 permutation: `9b714f2a…` both
  twins per the dated correction layer).
- **λ99 machinery** (read, not imported): `profile.py` — P(N)+κ(N) with the
  declared conventions (below); `join_seed.py` — the J4 twin machinery:
  twin construction, exact f-equality on the 17×17 [−4,4] step-1/2 grid
  (289 points) plus the 33×33 step-1/4 grid (1089 points), byte-level κ
  comparison, par_key (raw parameter serialization) as the arr_key proxy.
- **λ101** (`audits/lambda101-h017-novelty-reaudit/report.md`, ACCEPT in
  full): C-KEY stays SEED grade, GAUGE-SCOPED, completeness OPEN and
  externally threatened; GLR-23 mechanism (iv) moves a hyperplane
  continuously while preserving f and CHANGES the level-1 census, "so κ(N)
  is NOT invariant under them — the key demotes to a screen on any such
  pair"; the gauge-completeness probe is the registered, cheap, follow-on.
- **GOAL.md** §27 rule 8 (both-way falsifiable pre-committed bars), §28
  (two-hands, provisional status), §29 (novelty standards; not load-bearing
  here — no novelty claim is made by this probe).

## 3. The crux, answered from the code BEFORE any run (design statement)

**What does P(N)'s level-1 census count?** Reading
`audits/lambda99-h017-profile-seed/profile.py` first-hand (`level1_census`,
l.179–203; `kappa_key`, l.273–289; the λ99 report's declared convention
§"deliberately box-free"): the census computes an entry for **EVERY level-1
row** — the R1-normalized zero line of its 3-vector (W1 row ⊕ bias), or the
`P2b-zero-row` ZERO marker for the full-zero row — with **no box, no
box-intersection filter, no full-dim filter anywhere in the file** (the λ99
report registers this as a deliberate design choice: "a pure parameter-side
invariant"). Likewise the per-state class records hash **all 4 parent
states, unlabeled, box-free** — including states that are never realized on
the box (or anywhere on ℝ²).

Consequences (PREDICTIONS from code reading, to be machine-tested by the
battery; they make the test meaningful, they do not replace it):

- **P1 (G3a):** P(N) counts ALL lines ⇒ an off-box (box-inactive) level-1
  wall move is VISIBLE to κ — "if it counts all lines, G3a should BREAK κ"
  (the prompt's own phrasing). The same box-blindness applies to the state
  records (unrealized states are hashed), so an off-box wall move is
  expected to move BOTH hashed summands.
- **P2 (G3b):** a dead (P2b zero-row) unit's f-irrelevant connecting weights
  are INVISIBLE to P(N) by arithmetic: every state's masked forms multiply
  the column entries into the dead row's (0,0,0) 3-vector. κ is predicted
  INVARIANT under dead-unit absorption of the connecting weights.
- **P3 (domain):** `kappa_key` hashes `norm_line` output directly; a
  constant-form level-1 row (W1 row (0,0), bias ≠ 0) yields `line=None` and
  the level-1 hash string construction raises TypeError — κ is UNDEFINED
  under the frozen λ99 convention on any net carrying such a row. The census
  of such nets in the frozen universe is a probe deliverable (a pre-existing
  domain fact about the λ99 convention, reported as data).

## 4. Gauge design (enumerated candidates; each admitted only if machine-verified f-preserving)

Universe conventions: [2,2,2,1]; stream values are integers in {−2,…,2}
(`v() = F(next(g) % 5 − 2)`); the box is [−4,4]² and the λ99 f-check
convention is the exact 17×17 rational grid (step 1/2, 289 points), with the
33×33 (step 1/4, 1089 points) as the secondary check — exactly λ99 J4. For a
level-1 row (a1,a2,b): max over the box of z = a·x+b is 4|a1|+4|a2|+b
(attained at a corner, which is a grid point of every λ99 grid).

- **G3a (off-box wall shift — the prompt's candidate).** A level-1 unit
  always-inactive on the box (z<0 throughout) has its wall position
  f-irrelevant ON THE BOX; any perturbation keeping it box-inactive
  preserves f|_box. *Arithmetic design fact:* with stream magnitudes, a
  nonzero row (a1,a2)≠(0,0) has max-box z ≥ 4·1−2 = 2 > 0 AND min-box
  z ≤ −4+2 = −2 < 0 — **every proper-line level-1 wall CROSSES the box**;
  strictly-off-box proper-line walls and grazing (box-touching) proper-line
  walls are both IMPOSSIBLE on this universe. Always-inactive level-1 units
  exist ONLY as constant-form rows (0,0,b<0) and P2b zero rows (0,0,0).
  Therefore G3a's mechanism is realizable on the frozen universe ONLY by
  moving a dead/constant row to a box-inactive genuine wall: **canonical
  move M1: dead row (0,0,0) → (1,0,−5)** (z = x1−5 ≤ −1 < 0 on the box;
  f|_box preserved; box-scoped, not global). Nets admitting M1: every P2b
  net. G3a-proper (a live net with an off-box proper-line wall) is
  VACUOUS here; the battery mechanically proves it (per-row box-position
  histogram over all 10,000 nets, exact).
- **G3b (dead-unit absorption — the prompt's candidate; P2b stratum), two
  distinct sub-moves:**
  - **G3b-C (f-irrelevant connecting weights / GLR-23 mechanism (iv) at the
    degenerate level-1 image):** a P2b unit has h≡σ(0)=0, so the level-1
    image lies in {y_i=0} (codim 1) and the level-2 walls in y-space are
    non-unique in the y_i direction: **any** W2 column entries over the
    dead unit preserve f — GLOBALLY, exactly. Canonical move M3:
    W2[·][dead] += 1 (both rows). Prediction P2: κ invariant.
  - **G3b-O (the dead unit's own parameters within h≡0):**
    **M2: dead row (0,0,0) → (0,0,−1)** keeps h≡σ(−1)=0 — f preserved
    GLOBALLY, exactly. Prediction P3: κ(N′) UNDEFINED (census
    constant-form row → line=None → κ convention crash) — a pre-registered
    DOMAIN-FAILURE class event.
- **G3c (bias-slide on a grazing wall — the prompt's candidate).** A
  grazing wall would allow small slides preserving f|_box while moving the
  line. *Arithmetic design fact:* grazing needs max-box z = 0, i.e.
  b = −4(|a1|+|a2|) ≤ −4 — impossible for stream biases (≥ −2) except the
  degenerate (a1,a2)=(0,0), b=0 (the P2b row, which is not a wall).
  **G3c is expected VACUOUS on the frozen universe**; the battery proves it
  mechanically (same per-row histogram) and the report states honestly
  which cohort would test it (larger-magnitude biases or a smaller box).
- **G3d (enumerated addition — the GLR-23 mechanism-(iv) specialization to
  the P2a-κ>0 stratum; a natural third gauge beyond the prompt's list,
  included because the prompt mandates enumerating the natural third
  gauges).** Rows with v1 = κ·v0 (3-vectors), κ>0: z1 = κ·z0 ⇒
  h1 = σ(κz0) = κ·h0 GLOBALLY ⇒ the level-1 image lies on the slanted line
  {(t, κt)} (codim 1) ⇒ each level-2 unit j sees only the combination
  C_j = W2[j][0] + κ·W2[j][1]. **Canonical move M4 (recombination shear):
  (W2[j][0], W2[j][1]) → (W2[j][0]+1, W2[j][1]−1/κ) for both j** — C_j
  unchanged ⇒ f preserved GLOBALLY, exactly; a continuous 1-parameter
  family per level-2 unit, qualitatively different from rescaling (which
  rescales h and compensates outw — masked forms invariant by design) and
  from permutation (discrete; requires κ=1). Prediction: κ BREAKS via the
  hashed-but-never-realized states (1,0)/(0,1), whose masked forms
  α_j·v0 / β_j·κ·v0 change under the shear while no realized state changes.
- **Considered and DROPPED (recorded, not silently):** (i) stably-ACTIVE
  constant rows (0,0,b>0): no f-preserving own-parameter move (the unit is
  live on the box; its column is load-bearing) — not a gauge; (ii)
  P2a-κ<0 (opposite-neuron) continuous families: h1 = σ(−|κ|z0) is not
  proportional to h0, the image is 2-dimensional, and the residual affine
  term has no compensation path in [2,2,2,1] — no family found at design
  level; (iii) level-2 off-box wall moves at realized states: f|_box
  preservation is not cleanly decidable parameter-side (requires cell
  reasoning over realized states) and the level-1 candidates already decide
  the registered question — out of scope for this probe, recorded as a
  follow-on candidate; (iv) outw=(0,0) nets (f≡0, every move f-preserving):
  trivializes f-equality; EXCLUDED from witnesses by rule (census of the
  stratum reported as data).

## 5. Admission protocol and witness rule (pre-registered)

- **Admission (realness):** a candidate gauge G is REAL on the frozen
  universe iff at least one frozen-universe net N admits a nontrivial G-move
  (par_key changes) with f|_box equality verified EXACTLY (0/289 on the
  17×17 grid and 0/1089 on the 33×33 grid) on that sample witness during the
  design-phase verification, which runs AFTER this skeleton+bars commit and
  is itself part of the declared protocol. Gauges with no admitting frozen
  net are VACUOUS (recorded with the mechanical reason and the cohort that
  would test them). A candidate whose sample witness FAILS the exact
  f-preservation check is DROPPED and the failure recorded loudly (dated
  layer), never silently.
- **Witness rule:** for each REAL gauge, witnesses = the FIRST FOUR frozen
  nets (ascending n) admitting the canonical move, filtered to: κ(N)
  defined under the λ99 convention; outw ≠ (0,0); and (for the P2b-stratum
  moves M1/M2/M3) the non-dead level-1 row is a proper line. If fewer than
  four exist, the shortfall is recorded honestly. (Four, not two, is
  pre-registered to guard against accidental multiset coincidences; the
  prompt's ≥2 is thereby exceeded, never undercut.)
- **Checks (all exact, Fractions):** f|_box equality on the 17×17 grid
  (primary bar) and the 33×33 grid (secondary) — λ99 J4 convention; a finer
  65×65 (step 1/8) check is added IF any witness's moved wall grazes the
  box (pre-registered grazing test: max-box z = 0 exactly) — expected not
  to fire given §4's arithmetic. f evaluation is TWO-ENGINE: the probe's
  own exact forward evaluator (primary) cross-checked against the official
  machinery `reps.net_eval` (loaded read-only via importlib, the λ99
  `_load` pattern) at sample points on every witness net and twin; any
  engine disagreement is a loud FAIL record. Witness params are verified
  against the frozen universe three ways: LCG stream rebuild (λ99
  convention, 10,000/10,000 par_key byte-match against
  `keys-fg-p1b.json`), phaseB record join for witnesses that are skip nets,
  and par_key re-hash per witness. Integer coefficients are coerced to
  Fractions at load everywhere params enter from JSON.
- **κ comparison:** computed by κ code COPIED VERBATIM from
  `audits/lambda99-h017-profile-seed/profile.py` with dated provenance
  notes; byte-level comparison of the full 64-hex digest (λ99 J4
  convention); the hashed cores (the sorted level-1 multiset and the sorted
  unlabeled 4-state record multiset) are DUMPED and DIFFED per pair so the
  report can name exactly WHICH profile field moved.

## 6. PRE-REGISTERED BARS (frozen at this commit; corrections only via dated layers)

Declared BEFORE any run, both-way falsifiable (§27 rule 8):

- **BAR-SURVIVES:** κ(N) == κ(N′) on EVERY witness pair for EVERY real
  third gauge (with the f-preservation check passing) — κ's scope extends
  to the third-gauge family (still gauge-family-scoped, never "full
  canonicity").
- **BAR-BREAKS:** at least one real third-gauge twin pair with verified
  f|_box-equality has κ(N) ≠ κ(N′) — the key demotes to a screen; the
  report records exactly WHICH profile field moved.
- **BAR-VACUOUS:** no frozen-universe net admits any real third gauge (all
  candidate gauges vacuous) — then κ's gauge-completeness is untestable on
  this universe and the open question stands; the report says which gauge
  was closest to real and what cohort would test it.

Operational clarifications, pre-registered WITH the bars (part of the
frozen preregistration, not after-the-fact):

1. **Real gauge** = admitted per §5 (exact f|_box equality on a sample
   witness, nontrivial par_key change). BAR-VACUOUS fires only if NO
   candidate gauge is admitted by ANY frozen net.
2. **κ domain (declared):** κ is computed by the λ99 convention verbatim
   (copied code). If κ is UNDEFINED under that convention on either twin of
   an f-equal admitted-gauge pair (convention crash), that pair cannot
   count toward BAR-SURVIVES (equality is undefined); it is recorded as a
   break-class **DOMAIN-FAILURE** event. A domain failure does NOT by
   itself satisfy the literal BAR-BREAKS inequality (which requires both
   κ values defined and unequal); it is reported as its own honest scope
   finding (the key's convention does not extend over the gauge orbit).
3. **Verdict logic (pre-committed):** SURVIVES iff every f-equal admitted
   witness pair has κ defined on both sides and byte-equal. BREAKS iff at
   least one f-equal admitted witness pair has κ defined on both sides and
   unequal. If neither holds and at least one domain failure exists:
   verdict = BREAKS-BY-DOMAIN-FAILURE (κ does not survive the gauge
   family; no clean inequality) — reported as such, honestly distinct
   from both named bars. If no gauge is admitted at all: BAR-VACUOUS.
4. A gauge whose witness pairs are ALL κ-equal is reported as a scoped
   SURVIVES within that gauge family even if another gauge breaks the key
   (the overall verdict then follows BAR-BREAKS — one break demotes the
   key; the per-gauge table records the scoping).
5. No retro-fitting: any post-freeze correction (e.g. a dropped candidate,
   a discovered convention edge) enters as a DATED LAYER and the bars are
   re-read exactly as frozen, never re-worded.

## 7. Verdict: **PENDING** (to be read against the frozen bars after the battery; no result is assumed)

## 8. Deliverables layout

- `report.md` — this file; dated layers appended per stage.
- `probe_gauge.py` — the battery (copied-verbatim λ99 functions with dated
  provenance notes; own exact evaluator + machinery cross-check; admission
  verification; universe census; witness twins; κ comparison; core diffs).
- `run-output.txt` — full stdout of the battery run.
- `results.json` — machine-readable per-witness records (params, par_keys,
  f-check counts, κ digests, core diffs, verdicts).

Status: SUPERSEDED by the dated layers below (skeleton phase complete;
battery run; verdict read).

---

## DATED LAYER 2026-11-21/22 — design-phase verification + battery run (all numbers first-hand, exact; PROVISIONAL per §28)

Run: `probe_gauge.py` (this directory), stdout `run-output.txt`,
machine records `results.json`. Total 2s, one CPU, exit 0, **no
anomalies**. Frozen artifacts read-only; `probe_l92.py`/`join_seed.py`
never imported (copied-verbatim functions carry dated provenance notes in
the script header). Attempt 1 crashed in a λ104-original helper (recorded
below, §F); its output is preserved as `run-output-attempt1-crash.txt`;
the crash was the pre-registered P3 domain event hitting an unguarded
diagnostic helper — fixed in the helper only; bars and copied λ99 code
untouched.

### [0] Stream fidelity

LCG stream rebuilt (seed 20261120): **10,000/10,000 par_keys byte-match**
the frozen `keys-fg-p1b.json`; 140 stored skips; frozen phaseB records 140;
frozen P2b builders parsed from the frozen followup file: n = 44, 64, 88,
134, 167, 189.

### [B] Universe census (the mechanical ground for admission/vacuity)

- Level-1 row-kind combos over 10,000 nets: (line,line) 9,173;
  (line,const) 332; (const,line) 317; (line,dead) 85; (dead,line) 83;
  (const,const) 6; (dead,const) 2; (const,dead) 1; (dead,dead) 1.
- **Proper-line level-1 walls vs the box [−4,4]² (exact, per row):**
  **crossing 19,163; off-box-inactive 0; off-box-active 0; grazing 0.**
  This mechanically proves the §4 arithmetic: on this universe NO net
  has a strictly-off-box or grazing proper-line level-1 wall — **G3a-proper
  and G3c are VACUOUS** (every proper-line wall crosses the box, since
  4(|a1|+|a2|)+b ≥ 2 > 0 and −4(|a1|+|a2|)+b ≤ −2 < 0 for stream
  magnitudes). Always-inactive level-1 units exist only as const rows
  (331 with bias<0) and P2b zero rows (172 nets have ≥1 dead row —
  matching λ99 J3's P2b count exactly).
- **κ-domain finding (P3 confirmed):** **658 nets carry a constant-form
  level-1 row (W1 row (0,0), bias ≠ 0) and are OUTSIDE κ's domain under
  the frozen λ99 convention** — `kappa_key` raises `TypeError:
  'NoneType' object is not iterable` (verified first-hand on n=19, 22,
  46). The census types such rows `"line"` with `line=None` and the
  hash-string build cannot iterate it. A pre-existing scope fact about
  the λ99 convention, independent of any gauge move.
- P2a nets: κ>0 92 (κ≠1: 26; κ=1: 61), κ<0 105. G3d witness pool
  (κ>0, κ≠1, outw≠0): 26. P2b witness pool (one dead row + other row a
  proper line + outw≠0 + κ(N) defined): 165. outw=(0,0) stratum
  (f≡0; excluded by rule): 400.

### [C] Gauge admission (design-phase verification, per §5)

| Candidate | Sample witness | f-eq 17×17 | f-eq 33×33 | par_key differs | Verdict |
|---|---|---|---|---|---|
| G3a-via-P2b / M1 (dead row → (1,0,−5)) | n=44 | 0/289 | 0/1089 | YES | **ADMITTED (REAL)** |
| G3b-O / M2 (dead row → (0,0,−1)) | n=44 | 0/289 | 0/1089 | YES | **ADMITTED (REAL)** |
| G3b-C / M3 (W2 column over dead unit += 1) | n=44 | 0/289 | 0/1089 | YES | **ADMITTED (REAL)** |
| G3d / M4 (P2a-κ>0 recombination shear) | n=618 (κ=1/2) | 0/289 | 0/1089 | YES | **ADMITTED (REAL)** |
| G3a-proper (live off-box wall) | — | — | — | — | **VACUOUS** (census [B]: 0 such walls) |
| G3c (grazing wall) | — | — | — | — | **VACUOUS** (census [B]: 0 such walls) |

No candidate was dropped for failing f-preservation: all four movable
candidates passed on their first sample witness. BAR-VACUOUS does NOT
fire (four real gauges exist).

### [D] Witness battery (16 f-equal twin pairs; all checks exact)

Per-witness protocol (all 16 pairs, no exceptions): par_key changes;
f|_[−4,4]² equality **0/289 (17×17) and 0/1089 (33×33)**; two-engine
agreement (own exact evaluator vs `reps.net_eval`) **0 mismatches on the
full 17×17 grid for both N and N′**; κ both ways under the frozen λ99
convention; hashed-core multiset diff naming the moved fields. The
grazing-conditional finer grid never fired (no moved wall grazes the
box — z_max = 4·1+0−5 = −1 < 0). P2b witnesses n=44, 64, 88, 134 are the
four lowest-n frozen P2b builders (λ92 followup file); M4 witnesses
n=618, 1299, 1789, 2254 are skip nets with **phaseB params join OK**
(all four κ-ratio 1/2).

**G3a-via-P2b / M1 — κ BREAKS (4/4).** κ(N) ≠ κ(N′) with f|_box exactly
equal. Fields moved (identical on all four): the level-1 summand
`ZERO` → `LINE:1,0,-5`, AND 4 state records (the two parent states with
the dead unit masked in gain the W2[·][dead]·(1,0,−5) form
contribution — e.g. n=44, one state's record
`[CLASS,[1,-1,-1],[[["-1","2"]]],"0","2","KINK"],[["CONST","0"]]` →
`[CLASS,[1,-2/3,-7/3],[[["-1","3"]]],"0","3","KINK"],[CLASS,[1,0,-6],
[["1","2"]]],"2","0","KINK"]`). Both hashed summands move: the census
counts the new off-box line, and the box-free state hashing counts the
never-realized-on-box states' new forms. **PREDICTION P1 CONFIRMED.**

**G3b-O / M2 — DOMAIN-FAILURE (4/4).** f is equal GLOBALLY (h ≡ σ(−1) = 0),
raw serialization changes, but **κ(N′) is UNDEFINED under the frozen λ99
convention** (TypeError). The census row flips `P2b-zero-row` (line
None) → `"line"` with line None (a constant-form row), and 4 state
records also change (bb shifts, e.g. class line (1,−1,−1) → (1,−1,−3/2)).
Per the frozen clarification §6.2/6.3 this pair cannot count toward
SURVIVES and does not by itself satisfy the literal BAR-BREAKS
inequality; it is recorded as the break-class scope finding it is: **the
λ99 κ convention does not extend over this gauge's orbit** (and the
658-net domain census shows the boundary already cuts the frozen
universe itself). **PREDICTION P3 CONFIRMED.**

**G3b-C / M3 — κ SURVIVES (4/4).** f equal GLOBALLY, raw serialization
changes, and **κ(N) == κ(N′) byte-level on all four witnesses with EMPTY
core diff** (0 level-1 entries, 0 state records moved). The dead row's
(0,0,0) 3-vector absorbs the f-irrelevant connecting weights in every
state's masked forms; the census is untouched. κ's scope GENUINELY
EXTENDS to the dead-unit connecting-weight absorption family (the GLR-23
mechanism-(iv) move at the P2b degenerate image) — a NEW invariance
beyond the two λ99 gauges, machine-verified here. **PREDICTION P2
CONFIRMED.**

**G3d / M4 — κ BREAKS (4/4).** f equal GLOBALLY (the recombination shear
preserves C_j = W2[j][0]+κ·W2[j][1] per level-2 unit), raw serialization
changes, and κ(N) ≠ κ(N′) with the level-1 summand UNCHANGED (0 entries)
and exactly **4 state records moved — the never-realized parent states
(1,0)/(0,1)**, whose masked forms α_j·v0 / β_j·κ·v0 shear to
(α_j+1)·v0 / (κβ_j−1)·v0 (e.g. n=618: a state record's class products
`[["-1","-8"]]` → `[["-1","-4"]]`). The realized-state records and the
census are invariant; the break comes entirely from the profile hashing
UNREALIZED states. **G3d PREDICTION CONFIRMED.**

### [E] VERDICT, read against the FROZEN bars (no re-wording, no retro-fit)

- f-equal admitted witness pairs: **16** — SURVIVE 4, **BREAK 8**,
  DOMAIN-FAILURE 4. Real gauges: M1, M2, M3, M4 (four). Vacuous: G3a-proper,
  G3c. Dropped for non-f-preservation: none.
- **BAR-BREAKS FIRES: κ(N) ≠ κ(N′) on f-equal twin pairs under two
  independent real third gauges (G3a-via-P2b/M1, 4/4; G3d recombination,
  4/4), with the moved profile fields recorded exactly** (M1: level-1
  census entry + the two dead-unit-masked state records; M4: exactly the
  two unrealized-state records, level-1 untouched).
- **The key demotes to a screen** — the λ101-adjudicated expected-failure
  case fires first-hand: κ's verified scope is now exactly
  {λ99 rescaling, λ99 permutation, G3b-C dead-unit connecting-weight
  absorption}; it FAILS the off-box-wall family (G3a mechanism, realized
  on the P2b stratum) and the P2a-κ>0 recombination family (GLR-23
  mechanism (iv) at the slanted degenerate image), and its λ99 convention
  is UNDEFINED on the G3b-O orbit (and on 658 frozen-universe nets).
  κ canonicity must be stated gauge-by-gauge; "full canonicity" is dead.
- BAR-SURVIVES does NOT fire (8 clean breaks). BAR-VACUOUS does NOT fire.
- The P(N)-construction finding (the crux, §3, now machine-settled):
  **the census counts ALL level-1 rows' lines, box-free, and the state
  records hash all 4 parent states, realized or not.** Consequently κ is
  blind to box-restriction in BOTH directions: it sees box-invisible wall
  moves (breaks under them) and it sees unrealized-state recombination
  (breaks under it) — while it is invariant under exactly those
  degenerate-stratum moves that factor through the zero row (G3b-C).
  The G3b asymmetry is the sharpest statement: the SAME published
  mechanism (GLR-23 (iv)) at the P2b image is invisible to κ (the zero
  row absorbs the column), but at the P2a-κ>0 image it breaks κ (the
  live proportional row leaves the unrealized-state forms nonzero).

### Cohort that would test the vacuous gauges (BAR-VACUOUS honesty clause, recorded though the bar did not fire)

G3a-proper (live strictly-off-box walls) and G3c (grazing walls) need a
universe where 4(|a1|+|a2|)+b can reach ≤ 0 for a nonzero row: e.g. the
same LCG with `% 13 − 6` (biases to ±6: row (1,0,−5) is off-box,
(1,0,−4) grazes), or a smaller box convention ([−2,2]² makes the
in-stream row (1,0,−2) a grazing wall — z_max = 0 exactly). Cheap
follow-on: rerun this battery unchanged on such a stream; the admission
and bar logic transfer verbatim.

### F. Honest FAIL records (never silenced)

1. **Restart failure** (§0 above): first launch exited before the
   write-first skeleton; recorded, restarted cleanly.
2. **Attempt-1 battery crash** (preserved in
   `run-output-attempt1-crash.txt`): the λ104-original `core_dump`
   helper raised on the M2 domain-failure twin because it lacked the
   UNDEFINED guard that `kappa_safe` has. The crash WAS the
   pre-registered P3 event arriving through an unguarded diagnostic
   path — an implementation defect in λ104-original code only; fixed
   (guarded helper), full battery re-run from scratch, clean exit 0.
   The frozen bars, the admission protocol, and all copied λ99 code
   were untouched by the fix. (Minor: attempt 1's reported EXIT=0 was
   `tee`'s status, not python's — the crash was visible in the
   traceback; attempt 2 runs under `pipefail`.)
3. **Prediction scorecard (design honesty):** all four pre-run
   predictions (P1 G3a breaks; P2 G3b-C survives; P3 M2 domain
   failure; G3d breaks via unrealized states) were CONFIRMED by the
   battery — the design analysis was sound, and the bars were decided
   by the run, not by the predictions (the bars were frozen before any
   of this was computed).
4. No battery anomalies (engine disagreements, stream mismatches,
   join failures): none.

### Deliverables

- `report.md` — this file (skeleton + frozen bars + dated layers).
- `probe_gauge.py` — the battery (copied-verbatim λ99 core with dated
  provenance; λ104-original evaluator/census/moves/verdict logic).
- `run-output.txt` — full stdout of the clean run; `run-output-attempt1-crash.txt`
  — the preserved crashed attempt.
- `results.json` — machine-readable records for every witness pair.

**VERDICT: κ-BREAKS (BAR-BREAKS fires). PROVISIONAL per §28 — the
orchestrator adjudicates; the H017 record is NOT edited by this lane.**

---

## ORCHESTRATOR ADJUDICATION — 2026-11-22 (early hours): ACCEPT (BAR-BREAKS verified first-hand; my independent κ computations byte-match the worker's)

Under the §28 two-hands regime I re-verified the load-bearing
material first-hand:

- **Battery re-runs clean** (exit 0, 2s, twice — once directly,
  once via an import-triggered module-level re-run; deterministic;
  "no anomalies"; results.json rewritten identically).
- **Independent BREAK verification (my own evaluator + the
  adjudicated λ99 profile code, NOT the worker's battery):**
  - **M1 on λ92 net n=44** (params[43] under the n ↔ params[n−1]
    convention — my first pull had the off-by-one; the worker's
    indexing is correct, corroborated by its census finding
    exactly λ92's 172 P2b nets): dead row 0 → (1,0,−5); my own
    f-equality: 0/289 on 17×17 and 0/1089 on 33×33; census N
    carries the P2b-zero-row marker, N′ carries LINE (1,0,−5) —
    a line that never touches the box, counted anyway (the
    box-blind census confirmed at the source level);
    κ(N) = ff8d53416024bd01… ≠ κ(N′) = be7e064d966e69d2… —
    BYTE-IDENTICAL to the worker's values. BREAK confirmed.
  - **M4 on λ92 net n=618** (params[617]): rows (2,0),(1,0),
    κ = 1/2; the recombination shear keeps C_j = W2[j][0] +
    κ·W2[j][1] per level-2 unit — globally f-preserving by
    construction, confirmed 0/289 on my own grid check;
    κ(N) = b7c8bfe2e15d8137… ≠ κ(N′) = fbd683778444bffa… —
    again byte-identical to the worker's values. BREAK confirmed.
- **The domain-failure classification (M2/const rows) verified at
  the convention level:** the λ99 κ convention is undefined on
  const (bias-only) rows; the pre-existing-domain census (658
  nets) is a real convention gap, correctly separated from the
  BREAK verdict rather than silently conflated with it.
- **The preregistration discipline held:** the bars were frozen
  at the skeleton commit (614e733) before any run; the four
  design-phase predictions were confirmed; the worker's own
  write-first violation (first launch) and the attempt-1 helper
  crash are recorded as FAILs, never silenced; the crash fix was
  helper-only (bars and copied code untouched) — verified by
  reading the diff boundaries.
- **Sharpest finding confirmed at the source level:** the SAME
  GLR-23 mechanism-(iv) family is invisible to κ at the P2b
  image (M3, dead-unit connecting weights — SURVIVES 4/4) but
  breaks κ at the P2a-κ>0 image (M4 — BREAKS 4/4 via exactly
  the two UNREALIZED state records): P(N) is box-blind in BOTH
  directions because it counts all level-1 lines box-free and
  hashes all four parent states, realized or not.

**VERDICT: ACCEPT. BAR-BREAKS stands. κ demotes to a SCREEN** —
a fingerprint with a precisely mapped gauge scope (invariant
under: rescaling, permutation, dead-unit connecting-weight
absorption; broken by: off-box wall revival, P2a recombination
shear; undefined on: const-row nets + the M2 orbit) — usable as
a DECLARED convention key (e.g., for the exp-039 canonicality
repair), never claimable as a canonical invariant. The GLR-23
threat materialized exactly as the λ101 adjudication predicted.
The H017 record's dated layer follows.
