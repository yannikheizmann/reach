# H1 P-addition law is DEFINITIONAL, not empirical — first-hand proof note
**Filed 2026-11-21 (orchestrator first-hand, same audit pass that
produced h8-biconditional-IS-DEFINITIONAL.md; supersedes the "H1
P-addition law STRENGTHENED — 109/109 pure pairs" verdict in
reanalysis-hypotheses-2026-11-21.md as a claim about the NETS.)**

## Claim under correction

The re-analysis tallied P(k+1) = P(k) + fails(k) as a law holding
109/109 on pure consecutive consistent→next transitions (exceptions:
the two rand06 cell-wise injections). **As a property of the
measured nets, this is an implementation identity: given the
pinned executor, no pure transition can violate it.**

## Proof (from run_exp038.py + pinned lineage modules)

1. **Injection rule**: after a consistent iteration, line 193
   executes `cons_pts = cons_pts + fails` — plain list
   concatenation. So the next count is P + len(fails) iff `fails`
   contains no duplicates and no point already in cons_pts.
2. **Consistency excludes re-injection**: `rref_solve` returns a
   solution x only when the rational system is consistent over ALL
   of cons_pts — i.e. expand(x, atoms, p) = net_eval(net, p) for
   every constraint point p (exact arithmetic). The ladder failure
   test (line 183–184) is precisely this equality evaluated at
   points of `held`. Hence no p ∈ cons_pts can appear in `fails`.
   ∎ (intersection empty)
3. **Injectivity of the ladder grids**: `held` =
   fc1.grid_points(…) = [(lo + i·step, lo + j·step)] over distinct
   (i, j) — injective by construction (double comprehension;
   implementations in run_fc1.py and common73.py verified identical
   this date; fc1 resolves through exp-037's pinned module, commit
   b357419). So `fails` has no internal duplicates. ∎
4. Therefore P(k+1) = P(k) + fails(k) is an identity for every pure
   transition — including the transition INTO the resolving
   INCONSISTENT iteration (same argument; the count printed there
   is the post-injection count of the previous step).

The two rand06 "exceptions" are the only other injection source
(cell-wise falsifier points, line 188) — and the same argument
shows those injected points are also novel (a cell vertex in
cons_pts fits, so it cannot be a falsifier); their count law is
P(k+1) = P(k) + len(fals), equally definitional.

## What the 109/109 tally actually verifies

**Transcript coherence**: the printed per-iteration point counts
reproduce exactly what the pinned executor must produce — a
mechanical check that (a) the transcript is not corrupted and (b)
the run behaved as written. This is legitimate record verification
but NOT an empirical property of the nets. The re-analysis's
"STRENGTHENED" verdict is reclassified: **implementation identity,
vacuous as a net-level law.**

## What remains genuinely empirical in H1's domain

1. **When cell-wise injections occur at all** (the ladder finds no
   grid witnesses yet cell-wise verification fails — the two rand06
   events: 206 cells/93 bad and 507 cells/435 bad): net-dependent,
   empirical, and the actual content of the original 96/98 tally.
2. The **fail-count sequences** themselves (H5's collapse-spike
   motif) and the **iteration counts** (H7) — genuinely
   net-dependent quantities.

## Record consequences (executed this date)

- reanalysis-hypotheses-2026-11-21.md: dated correction block
  appended at the top (verdict table row H1 reclassified).
- NOVELTY-SCAN-LOG: rigor-correction entry appended.
- λ74 staged prompt: checked — no H1/P-addition references, no
  amendment needed.
- Results layer: must NOT present P(k+1)=P(k)+fails(k) as a census
  law; if mentioned at all, as a definitional bookkeeping remark.
