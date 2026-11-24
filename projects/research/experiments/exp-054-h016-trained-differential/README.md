# exp-054 — H016B: the trained-differential additive-separability census

**STATUS: REGISTERED NOT LAUNCHED** (`LAUNCHED = False` in
`run_exp054.py`). The census is the ORCHESTRATOR's launch act: a
one-line flip `LAUNCHED = True` after executor review, then
`python3 run_exp054.py --launch`. The executor refuses `--launch`
while the flag is False (verified: exit 1 with the refusal message).
The only execution sanctioned at registration is the §3.4 self-test
battery: `python3 run_exp054.py --selftest`.

Frozen prereg (binding): `knowledge/frontiers/FH/PREREGISTRATION-H016B-EXP054.md`
@ d19659a. Executor lane: λ96 (audits/lambda96-exp054-executor-writer.md);
prereg drafter λ95; freeze review + D-A/D-B/D-C adjudication in the
prereg header. Results PROVISIONAL until a NEW λ-numbered second hand
per GOAL.md §28.

## What it is

The H ≡ 0 decision procedure (exp-049's λ85-accepted engine, imported
unmodified) applied to exp-024's frozen 45-net cohort (36 trained +
9 matched random, conventions verbatim) — the trained side of the
additive-separability pocket that exp-049's random side settled
(0/28 generic separable; F-C fold). Registered adaptations (frozen
at d19659a): **D-A** no per-net `reps.build` in the primary path
(frozen-record joins + lazy builds for separable nets only),
**D-B** primary normalization ν_H := ‖H‖∞|W/32, **D-C** the 60 s/net
cap on certificate stages. The §2.3 transfer lemma (rationalized ↔
float-trained, per-net exact constants δ_W, δ_D, exact drift d*) and
the §2.4 conditional corollary are implemented exactly as frozen.
Ground truth is `net_eval` (= `rp.forward`, b₃-correct), never
`route_eval`.

## Registration-time verification (λ96, all first-hand)

- Self-test battery: **30/30 cases PASS** (incl. exp-049's §7.3
  battery verbatim; the mandatory b₃ ≠ 0 controls; the transfer
  hand-value case; cohort byte-equality joins on 2 cohort nets; the
  bump-a0-s0 C0 end-to-end known answer; the λ92 detector screen
  confirming the orchestrator's committed 44/45 + fold-a0-s1-clean
  certificate (c4cfc6b); the production-writer slice).
- Red/green (the production-path battery law): writer `default=str`
  removal → B7 crashes (found and fixed a genuine VACUITY: the
  raw-Fraction sentinel now routes through the production writer);
  perturbed frozen final_mse → B4 fails; a ρ-bug δ variant → B3(i)
  fails; a b₃-dropping net_eval wrapper → B2(i) fails; a
  cell-dropping refine_certificate → coverage gate fails. All
  demonstrated in `audits/scratch-l96/red-green-demos.py` (5/5).
- Cost probes: certificate stages 0.10–0.49 s/net on wall-rich
  witness nets; d* ≈ 0.2 s/net; lazy builds of the 8 W=0 nets
  ≈ 3.7 s total per the frozen actuals — LIGHT-MINUTES confirmed.

## Files

- `run_exp054.py` — the executor (battery + census + adjudication).
- `results/results-e054-battery-slice.json` — battery-slice artifact
  written by the production writer at battery time (clearly marked
  BATTERY SLICE — NOT CENSUS OUTPUT).
- `results/results-e054.json` — census output (written only by the
  launched census).
- `run-output.txt` — census transcript (launch time only).

## Known prereg catches (dated-layer notes, prereg NOT edited; see
the λ96 report §5)

1. "Every trained net has b₃ ≠ 0" is 34/36 on the rationalized cohort
   objects (xor4-a0-s0 / xor4-a0-s2 rationalize b₃ to 0 from
   |b₃| < 1/512 floats; float-side 36/36).
2. §6 item 2's per-net R.build reading is the superseded naive ~7.6 h
   design; the registered executor reading is the λ92 detector per
   net + probe-grid grid_check on built/flagged nets + full-box
   delegation to the exp-042 landing.
