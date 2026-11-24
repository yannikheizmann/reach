# Critic audit — exp-018 (exact-representation efficiency)

Date: 2026-11-18 (same day as the registered run). Protocol:
knowledge/CRITIC-PROTOCOL.md (chunked mechanism; re-run/review
chunk types only, per the exp-016/017 envelope). Every finding was
verified first-hand by the main agent before being accepted; every
accepted fix was applied the same day.

## Chunk outcomes

| chunk | type | outcome |
|---|---|---|
| A18 | RE-RUN | **PASS** — probe byte-identical (cmp exit 0); run identical on every deterministic line (sole diffs: 4 wall-clock `sec` values, the same variability the two preserved registered outputs show each other); results.json aggregates exact (414 / 410 / ["D1","D1p","D2","D4"] / 1 / 5). |
| B18 | RE-RUN/REVIEW | **PASS** — e18-recompute.py is genuinely independent (import closure contains neither reps.py nor tropics.py; verified through the full dynamic-import chain); formulas match §2.2 verbatim; re-run byte-identical to the preserved output (3,301/0, 408/408); six wall identities additionally verified vs results.json. Blind-spot analysis: the 4-corner interpolation gate has a theoretical mid-edge-kink evasion (demonstrated concretely: co-affine corners (0,0,t,t)) — cannot bite here (all walls on ½-grid lines, ≥2-cell clearance; global piece structure hand-derived from the constructors). |
| C18 | REVIEW | **PASS** — adversarial fairness review: op formulas re-derived from the source eval semantics (the missing output-ReLU is correct: last layer affine); density symmetric (zero-coefficient mults charged on both sides); the 1-op table index disclosed and non-load-bearing (harsher W-op packing keeps every P-A win; D1-class margin 9 ops); no header choice flips any P-B verdict (the four losses lose by 48 B on payload; D3's win survives every plausible perturbation); worst case on both sides; conversion disclosure + scope statements quoted verbatim; the family's degenerate-correlated win disclosed. No demonstrable bias. |
| D18 | REVIEW | **PASS** — 14 FAILs counted, all bytes_cells on ν≤0 family nets; E-018-a's C(1,1)=2⟺ν>0 independently re-derived (two lines) and byte arithmetic reproduced (551/501/599); E-018-b's 4 pattern FAILs + None-net crash confirmed in run-1 output; run-1/run-3 outputs match §9; the fixed P-F check is a data-independent magnitude envelope, not a rigged bound; run-2 overwrite disclosure judged honest; cross-artifact numbers agree everywhere. One precision note (finding 22 omitted the 447 probe-check count) — FIXED. |
| E18 | REVIEW | **DIED SILENTLY 2/2** (ses_e10856262ffe…, ses_e1081d82affe…) — first observed deaths of the review type. Executed MAIN-AGENT-SIDE per the B17 precedent (e18-report-main.md), then E18v2 confirmation chunk — also died (3rd silent death); E18v3 (minimal prompt) **LANDED: CONFIRM**. |

## E18 main-agent-side verdict (with confirmation status)

- **A (necessity): SOUND** with one routine repair — the face point
  must be chosen off the finitely many other-line crossings (a
  dim-1 face has infinitely many relint points).
- **B (sufficiency): SOUND** with the vertex-fan repair — pieces
  may touch at points without sharing a face, but every boundary
  point of a piece still lies on a wall line (fan argument), and
  an open convex pattern region cannot contain a wall-line point.
- **C (tie-correctness): SOUND** — the tie→+ pattern is realized
  strictly in the adjacent + sector; the selected piece's closure
  contains the point; continuity gives g_P(x) = f(x).
- **D (OQ6 labeling): HONEST** — conjecture-grade, adaptive-reuse
  caveat present.
- **E (totality): machine-checked** as claimed (P-E(iii)/(v), the
  run's grid gate fails on any unassigned pattern; 6,223/0).

Both argument repairs were added to analysis.md F-5 as
audit-driven precision (conclusions, tables, verdicts unchanged).

## Confirmation record

- E18v2 (attack-the-repairs chunk): silent death #3.
- E18v3 (minimal 12-line prompt): **LANDED — E18v3 VERDICT:
  CONFIRM** (audits/scratch-critic/e18v3-report.md). Independent
  verification of both repairs, including the details the
  main-agent review asserted but did not spell out: the
  box-boundary face can never be a shared cell-pair face
  (one-sided); the gluing criterion makes any cross-piece shared
  face a wall face by definition (equal terms would have glued);
  genuine piece-boundary vertices always have in/out fan cells.
  The E18 main-agent-side verdict now carries an independent
  confirmation.

## Envelope update (binding for future audits)

Review-type chunks are no longer reliable in this environment:
exp-015/016/017 reviews landed (7/7, 7/7, 5/5-ish), exp-018's E18
died 2/2 + confirmation 1/1. The envelope becomes: RE-RUN chunks
remain the most reliable class (5/5 here); REVIEW chunks must be
short and are allowed up to 2 attempts, after which the work moves
main-agent-side with the reasoning recorded and a
confirmation-attempt note (successful independent confirmation
preferred but not always attainable — disclose honestly).

## Verdict

**0 outstanding FLAW.** One record-precision fix applied (D18's
note: probe-check count added to STATE finding 22). Two
audit-driven precision repairs to analysis prose (F-5), disclosed.
All registered tables, predictions, run outputs, and headline
claims stand as committed.
