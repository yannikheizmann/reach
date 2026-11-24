# exp-038 — FC-P3: the DM dual-pair crossing-point forms census (T-28.6(b) at K≤2-grade)

Registered: `knowledge/frontiers/FC/PREREGISTRATION-FC-P3.md` (commit
b357419, BEFORE any run). Executor: `run_exp038.py` (as committed).
Repair layer: `run_exp038b.py` (dated; see below). Census output:
`run-output-b.txt` (in flight at this writing; the halted first
attempt's partial transcript preserved verbatim in
`run-output-partial-halted.txt`; smoke/debug transcripts
`smoke-rand06b/c/d-output.txt` preserved as debugging evidence).

## The question

Do the classical crossing-point completion forms — new lines through
in-box wall-pair crossings with normals dual to the wall-normal
pairs (rung 1: nᵢ+nⱼ; rung 2: also nᵢ−nⱼ) — rescue K≤2
representability of the 28 exp-037-certified nets? Probe calibration
(pre-prereg, 3/3 nets × 2 rungs = 6/6 INCONSISTENT with verified
certificates) predicted a clean negative; the census measures it,
with the obstruction-localization record (certificate support vs
triple points) per net.

## The dated repair layer (recorded verbatim; run_exp038.py stays as committed)

**Deviation discovered at rand06:** the registered protocol's
cell-wise verification (inherited from exp-037's r37.cellwise_verify)
enumerates ALL 2ⁿ sign patterns with a dim2d call each — feasible at
exp-037's n ≤ 11 forms, infeasible at exp-038's union arrangements
(27–32 forms: 2²⁷–2³²). rand06 rung-1 went LADDER-CLEAN at 428 pts
and the executor entered the enumeration with no prospect of
completion (34+ min at halt). The registered CHECK ("the COMPLETE
cell-wise coefficient comparison over the FULL union arrangement")
is unchanged; `run_exp038b.py` implements it feasibly and exactly:

1. **Witness-scan cell enumeration.** Every full-dim cell C has a
   line segment of its closure on some line ℓ (a cell bounded only
   by box edges would force the whole box to be one cell); C ∩ ℓ is
   a single interval between consecutive breakpoints of ℓ (crossings
   with other lines + box-edge crossings); its midpoint m is
   box-interior and off every other line; the two offsets
   m ± t·n_ℓ (exact rational t, bounded by line distances AND the
   box-exit distance) land in the two adjacent cells. Box corners
   are EXCLUDED as witnesses (they sit on the boundary and break
   directional probes). Empty map ⟹ single cell (witness (0,0)).
2. **Witness-gradient affine read-off.** f's affine restriction on
   each cell is read EXACTLY from net evaluations at the witness:
   gradients = one-sided rational differences with step bounds
   (line distances + box distances) keeping the probes inside the
   same cell — replacing the O(vertices³) non-collinear-triple
   search that dominated the first repair draft.
3. The per-cell polynomial restriction comparison (r37._restrict_atom)
   is UNCHANGED.

**Two repair-layer bugs found and fixed before any census result was
recorded (debugging transcripts preserved):**
- **Namespace miss:** the first patch (`r37.cellwise_verify = fast`)
  patched the repair module's OWN r37 copy, not the registered
  executor's — run_exp038b now routes `m38.r37`/`m38.cont` explicitly.
  (The 2nd smoke hung on the old 2²⁷ enumeration exactly because of
  this miss.)
- **Sign convention:** the falsifier vertex constraints must use the
  frozen exp-037 convention `((-σa, -σb), σc)` = {σ·ℓ ≥ 0} (+1 =
   positive side, matching the witness map); an inverted draft caused
  empty vertex sets (ZeroDivisionError on the non-centrally-symmetric
  dual-form arrangements).

**Cross-validation (both directions, before the census relaunch):**
- `cellwise_verify`: on rand13's known-good K≤2 expansion (11 forms)
  OLD (2ⁿ) and NEW agree exactly — (True, 35, 0) both; on a
  deliberately-perturbed candidate both give (False, 35, 35).
- `cellwise_falsifiers`: on the same bad candidate, ORIGINAL and
  FAST agree exactly — (35 cells, 35 bad, 196 falsifiers) — and
  every returned falsifier was re-verified genuine by direct
  evaluation.

**rand06 rung-1 adjudication under the repaired layer:** LADDER-CLEAN
at 428 pts (rank 212) → cell-wise FAIL over 206 cells (93 bad) →
falsifier continuation (the registered protocol). The first
ladder-clean candidate of the census is NOT a rescue.

## Census status

In flight (`run-output-b.txt`); deterministic replay verified:
rand02 40w/54w, rand03 52w/58w, rand05 88w/140w — all certificates
directly verified (all atoms annihilated, ∫f dμ = 1). Results layer
to be appended at completion.
