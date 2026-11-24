# WP-P7-R — canonical-form REPLICATION lane — PREREGISTRATION (write-first, frozen BEFORE any run)

Worker lane (replication slot), fired by the orchestrator 2026-11-22
after the F-J bake-off closure (FRONTIERS/STATE commit b784876: "the
P7 win's replication is the live continuation"). All results
PROVISIONAL (§18/§28) until the orchestrator adjudicates.

**Plain-language question (§30 rule 22):** the WP-P7 lane registered
a canonical-form win on the frozen exp-024 fight corpus — structural
canonicalization (arm A: box-dead-unit removal + permutation C7 +
charged +1-byte side tag) beat the entropy-coding row zero outright
on 17/22 certified-nonconstant trained nets, 11/22 at the ≥25% bar
(EXACTLY at the pre-registered threshold — one net either way flips
it), median b=8 entropy ratio 0.674. Was that win a property of
TRAINED TOY NETS, or a property of those 22 particular nets? **This
lane trains a FRESH, seed-disjoint confirmation corpus with the SAME
frozen recipe and re-runs the SAME instrument and the SAME arm-A
canonicalization against it.** Goal property: STORAGE; scale: fresh
trained toy nets. Both outcomes are clean findings: REPLICATION
generalizes the registration; FAILURE re-scopes it to the original
corpus (honest reverse, equal prominence).

## 0. The checked precondition (verified before this skeleton was
written): census.py EMBEDS the training procedure

`experiments/exp-024-trained-net-scale-probe/census.py` is not a
frozen-weight loader: it contains `train_mlp` (full-batch SGD +
momentum, 400 epochs, lr 0.1, mu 0.9, init W ~ N(0,0.8), b ~
N(0,0.5), linear output, MSE), `make_task` (teachers T1–T4, per-task
sampling seeds 101/202/303/404), the registered TRAIN-SEED RULE
(seed = 1000 + 100·task_idx + 10·arch_idx + seed_idx), the
rationalization tie rule (floor(256·v+1/2)/256, ties toward +∞), and
the G-2 drift gate (≤ 1/16 on the registered 64×64 probe grid). A
fresh corpus with the same recipe therefore EXISTS by construction;
freshness is obtained by moving to a disjoint seed block. The
executor verifies this in-run (P-REPRO below): with the ORIGINAL
seeds the imported recipe must reproduce the frozen run3
registration bitwise (drift_f + final_mse, 36/36) — proving the
imported recipe IS the original recipe before any fresh net is
scored.

## 1. The confirmation corpus (frozen)

- **Population:** 36 FRESH trained nets = 4 tasks {pwl3, xor4, fold,
  bump} × 3 archs {[2,2,3,1], [2,3,2,1], [2,4,2,1]} × 3 fresh seeds.
- **Fresh seed rule (registered here):** train seed = **2000 + 100·ti
  + 10·ai + si** (ti, ai, si ∈ {0,1,2} as in census.py). Disjointness
  proof: original seeds lie in [1000, 1322], fresh seeds in
  [2000, 2322]; also disjoint from the random-control block
  [7000, 7022] and the teacher sampling constants {101, 202, 303,
  404}. Fresh tags: `{task}-a{ai}-s{si}-r` (suffix −r; cannot collide
  with any original-corpus key).
- **Same recipe, verbatim, via importlib of census.py (never
  re-transcribed):** teachers, sampling (300 points, per-task frozen
  sampling seeds — these are constants of the RECIPE, i.e. of the
  tasks themselves; freshness lives in the training seed, which
  controls init AND the full SGD trajectory), training conventions,
  rationalization, G-2 drift gate. Nets failing the drift gate are
  EXCLUDED + logged (attrition), exactly as the recipe prescribes;
  the original corpus had 45/45 survivors, the fresh corpus's
  attrition is data, reported honestly.
- **No random controls:** the confirmation corpus is the 36 fresh
  trained nets (the orchestrator's definition); random controls are
  out of declared scope, noted, not run.

## 2. The instrument and the arm (verbatim by import)

- **Instrument:** the WP-H overlay-vertex certified-error scan,
  quantization sweep b ∈ {0..10} with the census tie rule, per-layer
  empirical-entropy byte accounting (model cost excluded, declared),
  box B = [−2,2]². IMPORTED from
  `audits/wp-harness-protocol/executor.py` via importlib — never
  re-transcribed. **Row zero of the ORIGINAL corpus is NEVER
  recomputed** (frozen `results-wph.json` remains the only row zero of
  the original corpus and is used NOWHERE in this lane's bars); the
  fresh nets' baseline (their own b-sweep curves) is computed
  first-time by the imported instrument — that is the fresh corpus's
  row zero, not a recomputation.
- **Arm:** P7's arm A ONLY (the registered win's mechanism):
  `canonicalize_A` = C1 constant-folding → fixpoint{C2 box-dead l1
  removal, C3 box-dead l2 removal, C5 constant folding, C4
  zero-consumption, C6 proportional merging} → C7 permutation,
  imported from `audits/wp-p7-canonical-form/executor.py`, with its
  per-step certified certificates (ε_cert = 0 per step). Arms B (C8
  scaling) and S (shallow key) were byte-DEAD in the original
  registration and are NOT part of the win under replication — out
  of scope, noted.
- **INSTR-SRC control:** the executor asserts (inspect.getsource)
  that P7's internal copies of build_ipnet, eval_int,
  certified_error, canon_line, q_b, quantize_layers,
  entropy_accounting are BYTE-IDENTICAL to the WP-H executor's —
  proving the imported arm-A machinery certifies against the same
  instrument.
- **Charge convention (frozen, same as P7 §2.4):** side = 1 byte if
  the canonical net differs from W as a parameter object, else 0;
  canon_floor(ε) = min over certified-feasible b of ent_bytes + side.
  Gates: ε ≤ 1/16 (the bar) and ε ≤ 1/256 (context). Constant nets
  are excluded from the bars (their 1-byte floor degeneracy is
  flagged, as in P7 §6 note iii).

## 3. The certified constancy split (same instrument)

Fresh nets are split by P7's C1 (canonicalize_A's rule_C1: candidate
c = f_W(0,0), certified ε = 0 against [2,0,0,1]) — the same
instrument that reproduced WP-P1's frozen 14-tag list in the original
run. The bar population is the fresh CERTIFIED-NONCONSTANT set,
n′ = (fresh survivors) − (fresh C1-constant). The fresh constant
count is itself a replication readout (original: 14/36).

## 4. Frozen bars (never shopped; ambiguity resolved BEFORE the run)

Let n′ = the fresh nonconstant count, T := ⌈(11/22)·n′′⌉ where the
double-ceil is a typo-guard: **T = ⌈11·n′/22⌉ = ⌈n′/2⌉** (the
original registered threshold 11-of-22, scaled proportionally).

- **R-WIN (the PRIMARY replication bar, the orchestrator's sentence
  verbatim):** with strict win := canon_floor(1/16) < row-zero
  bytes*(1/16) (both exact integers on the fresh net's own curves):
  **REPLICATION REGISTERS iff (strict wins ≥ T) AND (median over the
  n′ nonconstant nets of arm-A b=8 ent-bits / row-zero b=8 ent-bits
  < 1).** The honest reverse — registration RE-SCOPES to the original
  corpus (the win is a property of those 22 nets, not of trained toy
  nets at this scale) — is reported with EQUAL prominence if either
  clause fails.
- **R-WIN-25 (secondary, the original B-WIN structure scaled):**
  #{nets with canon_floor(1/16) ≤ (3/4)·row-zero bytes*(1/16)} ≥ T
  AND median B-ENT ratio ≤ 0.85 (the original bars, proportionally
  rescaled). Reported alongside the primary, never shopped between
  them; the original result satisfied this (11/22 at exactly T, median
  0.674).
- **Context readouts (no bar):** per-net table (rz16, c16, class
  win/eq/worse/infeas, rz256, c256, b8 ratio, fired rules); eq/worse/
  infeas counts; the 1/256 gate; attrition; fresh constant count and
  tags; P-REPRO result.
- **Degenerate cases, frozen:** if n′ = 0 the bars are UNDEFINED
  (recorded honestly, no improvisation). If attrition removes nets,
  n′ counts survivors only and attrition is reported. C7-only nets
  (nothing fired but permutation) are expected to pay +1 byte — the
  honest null, as registered in P7.

**Frozen predictions (both ways, from prior registered artifacts
only):** (i) the fresh constant count is predicted NEAR the
original's 14/36 (task mix: bump 5, pwl3 4, xor4 3, fold 2) but the
replication's subject is exactly its variance — no point prediction
is bar-relevant; (ii) on nonconstant nets, C3/C2 removals are
predicted to fire broadly (original: C3 on 17/22, C2 on 5/22, C5/C6
never) — B-ENT < 1 iff they do; (iii) several permutation-only nets
are predicted (original: 5/22), each an honest +1-byte null;
(iv) EITHER DIRECTION of R-WIN is a clean, publishable finding: the
original registration was threshold-exact (11/22), so replication
is genuinely uncertain — that is the point of running it. No
prediction here was obtained from any new run of mine.

## 5. Controls (battery first, same process; any failure = KILL,
record, stop)

1. **Imported batteries:** WP-H `smoke_battery()` (HC1 = 1, HC2 =
   1/4, HC3 = 0, HC4 tie rule; RED-overlay, RED-instrument,
   RED-float; machinery equality vs reps.net_eval over the full
   64×64 grid) and P7's frozen `battery()` (arm-A hand cases
   HC-C1/C2a/C2b/C2c/C3a/C3b/C4/C5/C6, HC-C7 byte-neutrality at all
   11 budgets, RED-wrong naive ± flip caught at ε = 2, plus the
   arm-B/S hand cases the frozen battery carries). Each run twice
   in-process; byte-identical results required.
2. **INSTR-SRC:** source-identity of the instrument functions across
   the two imported executors (§2).
3. **P-REPRO (recipe fidelity):** rebuild the ORIGINAL 36 trained
   nets with the imported census recipe at the ORIGINAL seeds;
   recomputed drift and final_mse must equal frozen
   `results-run3.json` BITWISE on 36/36 (sizes equal too). This
   certifies same-recipe-ness without touching row zero.
4. **Fresh-corpus self-checks:** P5 (ε_cert(W, W) = 0 on all 36
   fresh); E0 (row-zero identity: ε_cert(W, q_b(W)) = 0 exactly at
   b ∈ {8,9,10} — fresh trained weights are k/256 dyadics);
   B-EXACT (ε_cert(W, C_A(W)) = 0 on all fresh, with a per-step
   certificate for every fired rule); E0′ (lattice-only arm-A nets
   identity-quantized at b ∈ {8,9,10}); machinery equality
   (integer path == reps.net_eval) on 4 declared fresh nets
   (pwl3-a0-s0-r, fold-a1-s1-r, bump-a2-s2-r, xor4-a2-s0-r), original
   AND canonical forms (degenerate → constant check); P8 grid
   domination on the declared fresh net xor4-a2-s0-r over all 11
   budgets.
5. **Determinism:** battery ×2 and production ×2 byte-identical
   serialization (trainings included — default_rng seeds are
   deterministic).
6. **Writer asserts:** every serialized ε is an exact Fraction
   string.

## 6. Executor + outputs

One script (`executor.py`), ONE process, `nice -n 19`, ≤ 10 CPU-min
(expected ≈ 1 min wall: 72 trainings + 36 drift recomputes + ~80
certified scans ×2 determinism passes; the strictly larger P7 run
took 17.6 s wall). Smoke battery first; the registered run proceeds
only if the battery is clean. Outputs: `results-wpp7r.json` (per-net
fresh curves with exact Fraction strings, fired-rule records, per-step
certificate counts, classification, bars, P-REPRO record),
`run-output-wpp7r.txt` (verbatim), `report.md` (≤ 150 lines; the
per-net fresh table vs the fresh row zero; verdicts per frozen bars
with numbers; surprises never silent; verbatim `date` stamps). Lane
touches ONLY `audits/wp-p7r-canonical-replication/`; targeted git
add only (never `git add -A`; never stage `oversight/`); the census
job PID 55101's heavy slot untouched. Commit order: this skeleton
FIRST (pushed), then executor (pushed), then run artifacts + report
(pushed).
