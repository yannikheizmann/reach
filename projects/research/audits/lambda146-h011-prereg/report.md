# λ146 (unit 162) — H011 SURROGATE-FREEZE PREREG DRAFTING lane

Status: **SKELETON (WRITE-FIRST, committed before any drafting — the
λ79/λ90/λ136/λ138 lesson).** NON-COMPUTE lane: reading + prose only; no
measurements, no training, no imports of training machinery. The draft
below is PROVISIONAL until the orchestrator's adjudication; the FIRING
DECISION is the orchestrator's, made at this draft's adjudication (per
the λ143 register's ruling and the λ146 firing entry in STATE.md).

Deliverables (this lane directory ONLY — knowledge/frontiers/ is
reserved for adjudicated frozen preregs; promotion happens at
adjudication):

1. `PREREGISTRATION-H011-DRAFT.md` — the draft frozen prereg for the
   H011 intervention experiment (the surrogate definition + freeze
   discipline; the λ138-instrument-pinned outcome measurements; the
   frozen arms; two-way pre-committed bars; cost + ceiling; the
   dependency screen).
2. `FIRING-DECISION-MEMO.md` — the half-page honest assessment for
   the orchestrator (prior, surrogate-drift risk ranking, cost,
   recommendation).

## Plan (frozen at skeleton time)

- **Read-first duty (done before drafting, recorded in the draft's
  provenance section):**
  - hypotheses/H011-pocket-directed-regularization.md IN FULL — the
    hypothesis record incl. the honest design-risk paragraph (the
    exact census is NOT differentiable ⟹ the penalty needs a
    SURROGATE; surrogate-drift risk = the experiment's central
    threat; the P1 flatline park rule; the P2 ≥50%-at-≤10% bar;
    the 2605.06300 design tool + novelty boundary).
  - hypotheses/H008-representation-bias-pocket-tilt.md — the exp-042
    registration + landing + λ138 repair layers (the no-tilt branch:
    BAR-1 2/14 fails the ≥2/3 leg; the honest mixture; H008 parked —
    H011's pre-registered conditional branch).
  - audits/lambda138-exp042-trueclasses/ — l138_battery.py (the exact
    sampling-free second-difference instrument: safe-ε rule
    crossing/4, corner-cut partition, fired-only CK-const rule, lam =
    sd/(eps·n2), the ±4 classification box, the MODEL S OFFBOX
    uniform rule) + report.md incl. the orchestrator's ACCEPT
    adjudication (the wall-line convention a·x+b·y+c=0 pinned from
    emission code; the two independent routes = authority).
  - experiments/exp-024-trained-net-scale-probe/census.py — READ as a
    library spec (make_task/train_mlp/ARCHS/TASKS/TASK_SEED, the
    registered seed rules, the 1/256 rationalization tie rule, the
    G-2 drift gate, fix_output_bias, the §2 byte models) — NOT
    imported, NOT executed.
  - knowledge/frontiers/FH/PREREGISTRATION-H008-EXP042.md — the frozen
    prereg FORM template (strata definitions, bar structure,
    both-way falsifiability, cost accounting + launch condition).
  - audits/lambda112-bytes-sc1-census/report.md — the FG-P1 byte
    accounting conventions (bytes_region = 16·3·(#pieces+#walls) +
    2^#walls + 8; the FING-SC1 serialization; the λ103 generator
    rule; the trained-cohort column declared optional there — it
    becomes H011's outcome here).
  - STATE.md tail (the dependency screen: in-flight λ144/λ145/exp-044;
    queued C-3/C-2/C-4/C-6; serial queue exp-045/046 → exp-047 →
    chirotope → exp-048 → exp-053 → exp-054 — NONE performs a
    training-time regularization intervention; re-verified against
    the current tail at draft time).
- **Cost anchors (read first-hand from the records, no compute):**
  exp-024 train 0.0264 s/net mean (0.95 s/36); R.build
  (sec_convert) 148.7 s mean / 4,046 s max over the 36 trained nets —
  the DOMINANT per-net cost; census ~1 s/net; λ138 classification
  1.6 s for all 45 nets; λ112 bytes_SC1 census 19.0 s for 28 nets.
- **Discipline:** read-only EXCEPT this lane directory + the
  CRITIC-PROTOCOL tail registration at close; targeted git adds only;
  commit incrementally (prefix "λ146:"), push every commit (rejected
  push ⟹ fetch, re-verify, push again); never exit silently — a
  blocked lane commits a PARTIAL marker honestly.

## Dated layers

- (skeleton — this commit)
- **2026-11-22 (same session) — DRAFT + MEMO LANDED (dd01235,
  pushed).** Deliverables complete: `PREREGISTRATION-H011-DRAFT.md`
  (the full draft frozen prereg) + `FIRING-DECISION-MEMO.md` (the
  half-page orchestrator assessment, recommendation FIRE at the
  serial-queue tail, CONDITIONAL on BAR-SV surviving adjudication as
  a hard gate — without it the recommendation drops to HOLD).
  Summary of what was frozen:
  - **Surrogate (§3):** the h1 first-layer hyperplanes as the
    candidate wall set (line a·x+b·y+c=0, c = the unit's bias — the
    λ138 convention); float mirror of the λ138 geometry (±4 box,
    corner cuts, 4 samples/subsegment, safe ε = crossing/4 with the
    box cap), lam = sd/(ε·n2) jump estimates, δ = 1e-4 soft
    fired-only masking, per-wall soft-fired variance, penalty
    (1/h1)ΣV_i, β ramp 0→β_arm over epochs 100–200 held to 400;
    β ∈ {0, 0.01, 0.1}; stop-gradient on all geometry; RNG
    discipline pinned (ARM-C = train_mlp bit-exact).
  - **Freeze discipline (§4):** BAR-SV first (exact SHEAF-frac fall
    vs control, pooled + paired legs, both outcomes pre-committed);
    the DRIFT GUARD (fail ⟹ surrogate reported NON-VALID, no
    pocket-landing claim); the five ranked drift sources; the P1
    dose-response flatline park rule.
  - **Outcomes (§5):** all λ138-pinned (exact second-difference
    route, ±4 box, fired-only CK rule, ε-robustness falsifier
    inherited); final_mse per the registered float64 convention;
    bytes_region (exp-018 model) + bytes_SC1 (λ112 FING-SC1/λ103
    rule) with the SC1-FAILED recorded-exclusion path.
  - **Arms (§2):** ARM-C/ARM-L/ARM-H over the same 36 cells × same
    seeds (108 nets); F0 reproduction gate (control byte-matches
    exp-024 results-run3.json + l138-trueclasses.json).
  - **Bars (§6):** BAR-STEER (≥1/2 sip ∧ > 2/14 ∧ SV-gate ∧
    over-steering guard) vs three DISTINCT honest negatives;
    fit-cost band (pooled ≤ 1.10× + ≤3/18 cells > 2×); byte bar
    (bytes_SC1 median + paired majority, both legs, bytes_region
    secondary); registered secondaries.
  - **Cost (§7):** 270 CPU-min mean-anchored projection (R.build
    148.7 s/net mean, 4,046 s tail — first-hand from exp-024
    results), 540 CPU-min ceiling, pre-committed descope ladder.
  - **Screen (§8):** re-verified against the STATE tail at drafting
    AND re-pulled before this close (unchanged): λ144/λ145/exp-044
    in flight, C-3/C-2/C-4/C-6 + exp-045..054 queued — NOTHING
    performs a training-time pocket-directed intervention; H011 is
    the only record with this object (H002/H004 are representation
    surrogates; H016 has no steering).
  Discipline held: NON-COMPUTE throughout (reads + prose only;
  census.py read as a spec, never imported; the only shell compute
  was reading the frozen exp-024 results JSON for the cost fields
  — no training, no measurements of the experiment's objects);
  targeted git adds only (verify-output.txt never touched);
  PROVISIONAL §28 — the orchestrator adjudicates.

---

## ORCHESTRATOR ADJUDICATION — 2026-11-22 (early hours): ACCEPT — the draft PROMOTED to knowledge/frontiers/FH/PREREGISTRATION-H011-EXP055.md; BAR-SV confirmed a HARD GATE; FIRING DECISION: FIRE at the serial-queue tail (after exp-054)

All load-bearing pins verified first-hand: the §7 cost source
figures reproduce EXACTLY (sec_convert mean 148.7 s / max 4,046 s
over the 36 trained nets — recomputed from results-run3.json);
the λ138 conventions match the emission code (eps =
nearest-crossing/4, lam = sd/(eps·n2), ±4 box); the 36-cell
arithmetic verified; the F0 gate's targets are the adjudicated
authorities; the 2/14 known rate is the orchestrator's own
number. The memo's honest drift-risk ranking (crease-line
invisibility HIGH) accepted as the correct reading of the
central threat; the memo's condition (BAR-SV as hard gate)
GRANTED and frozen into the promoted prereg. The lane's
discipline (non-compute held; census.py read as spec, never
imported; the draft confined to the lane dir pending
adjudication; the in-flight lanes' files untouched) is the
correct form throughout. λ146 is COMPLETE; the promoted
EXP-055 enters the frozen serial queue at the TAIL.
