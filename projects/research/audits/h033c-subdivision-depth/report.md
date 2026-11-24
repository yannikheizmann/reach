# H033c — subdivision-depth probe — REPORT (PROVISIONAL, §18/§28)

Registered run 2026-11-22, start `Sun Nov 22 15:42:50 CET 2026`, end
`Sun Nov 22 15:44:34 CET 2026`, wall 103.2 s, ONE process, `nice 19`.
Skeleton frozen BEFORE the executor (commit 33d4689); executor 30aa175
(+ two dated pre-run corrections, below). 6311 checks, 0 fails.
Frozen bars (skeleton §7), never shopped:

**VERDICT @1/16: SUBDIVISION-DEEP** — the infeasibility clause fires:
16/22 certified-nonconstant nets cannot certify ε ≤ 1/16 within the
8192-leaf budget (13 infeasible-at-cap, stop partition 8191 on all;
3 infeasible-by-precondition). The median clause did NOT fire on its
own: the 6 feasible minima are {55, 1405, 1651, 1717, 3631, 3697},
median 1684 — above the CHEAP bar (64) but below 4096. The parent
record's "subdivision fixes toy scale trivially" is RETIRED and
replaced by: subdivision+IBP certifies the 1/16 gate on 6/22 nets at
a median 1684 leaves, and on 0/22 without near-partition-resolution
of the box (≥ 8192 leaves) — even in 2D, with the exact scan's k → ∞
limit far from reached at the cap.

**Infeasibility decomposition (honest, per skeleton §3):** the 3
precondition-only nets are exactly the pre-declared scoping trio —
fold-a1-s0 (scoped {0,1,2}), pwl3-a2-s0 ({1,3,4}), xor4-a0-s0
({0,2,3}) — all three scoped budgets have imported exact ε > 1/16, a
soundness-derived impossibility at ANY leaf count, a scoping artifact
NOT a depth datum (each has exact-feasible budgets elsewhere in the
sweep, imported). The 13 at-cap nets ARE depth data: an
exact-feasible scoped budget (mostly identity b ∈ {8,9,10}, exact
ε = 0) still failed at 8192 leaves. Either clause alone carries DEEP.

**The 22-net table** (scoped budgets b:status:leaves; c=certified,
x=precondition, k=infeasible-at-cap; min = per-net leaf-count minimum;
fa = # exact-feasible budgets in the full sweep, imported):

    bump-a0-s1   8:c:55 9:c:55 10:c:55        min 55     fa 8
    bump-a1-s0   0:x 3:x 6:c:1651             min 1651   fa 7
    bump-a1-s1   5:c:4576 8:c:1717 9:c:1717   min 1717   fa 7
    bump-a2-s1   2:x 3:x 6:k                  min —      fa 5
    fold-a0-s0   0:x 8:k 9:k                  min —      fa 5
    fold-a0-s1   2:x 8:k 9:k                  min —      fa 5
    fold-a0-s2   1:x 4:x 8:c:3631             min 3631   fa 6
    fold-a1-s0   0:x 1:x 2:x                 min —      fa 4
    fold-a1-s2   6:k 8:k 9:k                  min —      fa 5
    fold-a2-s0   8:k 9:k 10:k                 min —      fa 5
    fold-a2-s2   6:k 8:k 9:k                  min —      fa 5
    pwl3-a0-s0   0:x 8:k 9:k                  min —      fa 4
    pwl3-a0-s1   5:x 6:k 8:k                  min —      fa 5
    pwl3-a0-s2   3:x 7:k 8:k                  min —      fa 6
    pwl3-a2-s0   1:x 3:x 4:x                 min —      fa 5
    pwl3-a2-s2   4:x 7:k 8:k                  min —      fa 6
    xor4-a0-s0   0:x 2:x 3:x                 min —      fa 6
    xor4-a0-s1   1:x 5:x 8:k                  min —      fa 5
    xor4-a0-s2   2:x 3:c:6112 8:c:3697        min 3697   fa 8
    xor4-a1-s0   2:x 3:x 8:k                  min —      fa 5
    xor4-a1-s2   6:c:1411 2:x 8:c:1405        min 1405   fa 6
    xor4-a2-s1   3:x 4:x 8:k                  min —      fa 5

**Identity datum (gate 0 at b = 8, exact ε is 0 there, cap 8192):**
12/36 nets certify with 1 leaf (the point-collapsed class, exactly the
parent's E0-IBP 12/36); 22/36 infeasible at cap — ALL 22
certified-nonconstant nets: even subdivided to 8192-leaf resolution,
plain IBP cannot confirm a nonconstant net equals itself; the
two-rung impossibility law (H033/H033b) extends to the subdivided
rung on the fight population. **Surprise (never silent):** 2
certified-CONSTANT nets certify ε = 0 at DEPTH — pwl3-a1-s1 (the
constant-by-cancellation net) at 7 leaves and pwl3-a2-s1 at 19
leaves, where full-box plain IBP gives a strictly positive bound:
refinement resolves the cancellation interval arithmetic cannot see
at the root. Constants context at the 1/16 gate: 13/14 certify at 1
leaf, pwl3-a1-s1 at 7 — subdivision repairs the one constant the
parent's plain IBP could not certify at any budget.

**Mechanism (measured):** the feasible leaf counts 55–3697 sit at
quadtree depth ~6–7 (4^6 = 4096), matching the frozen §8 prediction
(interval-width decay ⇒ near-uniform refinement; several nets
projected over the 4^7 = 16384-leaf cap — observed as the 13 at-cap
stops). Non-identity budgets can beat identity ones (xor4-a1-s2: 1411
leaves at b=6 vs 1405 at b=8; bump-a1-s1: 4576 at b=5): the kink
arrangement + dependency decay, not budget choice, dominates the
depth. IBP is NOT exact on kink-free subboxes (skeleton §2
correction, HC3 witness) — the leaf counts price BOTH.

**Controls:** smoke 39 checks 0 fails (HC-S1 hand value 130 leaves
exact; RED-order invariance 130; RED-unsound eager-ReLU certificate
caught; RED-float raised; HC4 tie pins). Loader P1–P4 bitwise;
P-import/P-class (14+22); P-import-H033 (both imports of
ε_cert/ent_bytes agree 396/396, 396 sound flags, E0-IBP constancy
across b ∈ {8,9,10}); **P-R-396: root-box evaluator == imported ε_IBP
on 396/396, exact string equality** (challenger quantity only —
ε_cert never recomputed in this lane); P-S-396 root ≥ imported exact
396/396; per-run P-S/P-S2/P-R 0 violations (89 distinct runs,
330,570 evals/pass); determinism ×2 byte-identical (P7).

**Pre-run corrections (dated, disclosed):** (1) dev-smoke-caught: the
leaf-cap check must count the popped box in the partition (else the
8192 budget can be exceeded by 3) — fixed before the registered run;
(2) the first registered attempt crashed AFTER a fully clean pass-1
computation (0 P-bar fails) on a writer type-assert: the
identity-datum row slice was off by one — the assert did its job, no
results written, crash preserved (`executor-CRASH.txt`), slice fixed,
run re-fired and completed. **Cost:** 103.2 s wall vs the ≤ 30 CPU-min
budget (estimate basis 207 µs/eval; census PID 55101 untouched).

Artifacts: `skeleton.md` (33d4689), `executor.py`, `results-h033c.json`
(42 lines, one line per net), `run-output-h033c.txt` (verbatim), this
report — JSON + report ≤ 150 lines, wc-verified. PROVISIONAL until
the orchestrator adjudicates.
