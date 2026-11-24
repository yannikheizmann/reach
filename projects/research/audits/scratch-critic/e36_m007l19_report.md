# E36 / M007 λ19 audit report — VERDICT: PASS (192/192 MATCH)

Fresh independent recomputation of the (λ19) family-D4 laws
(math/notes/M007-wall-taxonomy.md §6.7, the block "GAP A's first
per-type closed-form family: family D4 (D3-floor + the MOVING
CAP)", Parts A–D).

## Verdict

**PASS.** Run-3 of the recompute script: **192 MATCH, 0 MISMATCH**
(`e36_m007l19_out.txt`), exit 0. Every registered table — root s
with the two-wall LP, all dims, all six walk-node margins, all
censuses, the value-level echo + the different-points fact, the
down-side firing profile, and all fourteen slope identities —
reproduced exactly with a from-scratch exact-Fraction
implementation.

## PROVENANCE (honest — a recorded deviation)

This chunk was launched TWICE as a fresh-context subagent per
protocol; BOTH attempts died silently:

- Attempt 1 (background, ses_e0e9b0d70ffeFtfqf7GAHV4ezd):
  completed with no text response and wrote NO file at all.
- Attempt 2 (foreground, ses_e0e98dbd9ffeP0OTZ1RUDwPk7U): died
  mid-task after writing only this file's 224-byte skeleton
  header.

Per the E34 precedent (recorded in knowledge/CRITIC-PROTOCOL.md),
the MAIN AGENT then executed the chunk with a fresh
implementation: `e36_m007l19_recompute.py` — stdlib only
(fractions, itertools), NO imports from any math/m007_*probe*.py;
LP/dim/margin/frame routines written from scratch (vertex
enumeration via exact Gaussian elimination). The main-agent
provenance deviation stands recorded; a fresh-context re-audit of
(λ19) is QUEUED low-priority (as E34's was for (λ17)).

Independence caveat (stated plainly): the main agent registered
the (λ19) tables this same session, so the law tables below were
known to the implementer. The chunk's evidentiary value is
accordingly the INDEPENDENT CODE PATH: the recompute re-derives
every quantity from the family definition with new machinery
(new LP code, new dim code, new census code), catching
implementation and encoding bugs. The fresh-context re-audit
will restore full independence.

## Run history (all preserved, none deleted)

- **run-1 (BUGGED, preserved `e36_m007l19_out-run1-BUGGED.txt`)**:
  IndexError crash — the k≥1 domain rows were built without the
  zero-pad for the v column (coef length k vs LP width k+1).
  Fixed before any law output.
- **run-2 (BUGGED, preserved `e36_m007l19_out-run2-BUGGED.txt`)**:
  141 MATCH, root s up-side computed None. Single root cause: the
  `box_rows` helper encoded the upper box bounds as `-x_j >= +2`
  instead of `-x_j >= -2` — a sign slip in turning a ≤-bound into
  a ≥-row. NOTE: this is EXACTLY the (p21-1) bug class, caught
  INDEPENDENTLY at the same spot (the wall-row sign) as the
  probe's own run-1 failure — a genuine corroboration both that
  the audit exercises the real encoding difficulty and that the
  transcription-lesson record (tuple-vs-label, sign-of-rhs) names
  a natural bug locus. Only the root LP consumed the buggy
  helper (node_margin builds its domain rows separately —
  correctly; dim_of consumes the correct BOX3 forms), which is
  why 141/143 checks already matched in run-2. The down-side
  root values passed run-2 COINCIDENTALLY (the buggy region
  collapses toward the vertex, which is the true down-side
  argmax).
- **run-3 (FINAL, `e36_m007l19_out.txt`)**: 192 MATCH, 0
  MISMATCH, exit 0.

## Per-law results (E36-1 … E36-13, all MATCH)

- **E36-1** root s table (0, 0, 0, 7/32, 3/8); closed forms
  s = t(2−t)/2 (t > 0), s = 0 (t ≤ 0). The LP argmax was also
  checked directly: it IS the registered witness (t−t²/2−2, −2,
  −t) — x₃ = −t (ON THE CAP) and x₂ = −2 at both t = 1/4 and
  t = 1/2.
- **E36-2** root dims (0, 0, 1, 3, 3).
- **E36-3** M′ dims 3 at all five t; cross(∇A, ∇B) =
  (−t, −t, −2).
- **E36-4** branch_A dims (0,0,1,2,2); margins (0,0,0,7/52,
  **3/14** — the (e1-D4) corrected entry); closed form
  t(2−t)/(3+t).
- **E36-5** branch_B dims (0,0,1,1,1); margins (0,0,1,7/36,
  3/10); closed form t(2−t)/(2+t).
- **E36-6** branch_B census: x1+2/x2+2 vacuous at t = 0 only,
  kept-and-varying (grad t/2, const 0) at t ≠ 0; x3+2 and G kept
  at all five t (G grad (−1), const 2−t).
- **E36-7** N_F dims (None,None,0,1,1); margins (None,None,0,
  1/48, 1/12) = t²/3; census: x3+2 vacuous at t = 0, live
  constant t at t ≠ 0; G live constant 2−2t kept at all five t.
- **E36-8** N_G dims (None,None,0,1,1); margins (−5/4, −9/16, 0,
  7/48, 1/4); closed forms t(2−t)/3 up, 2t−t² down; THE
  DISTINCTION verified as two separate facts at both t < 0: the
  pinned region is EMPTY (dim None) while the margin is DEFINED
  and negative (the k≥1 domain nonempty; the margin equals the
  chord evaluation B(w=0) = 2t−t²); census: F = 2−2t and
  x3+2 = 2−t live constants kept at all five t.
- **E36-9** LEAF_F frame/point identity; dims (None,None,0,0,0);
  margins (−1/2, −1/4, 2, 1/32, 1/8); slacks x1+2 = x2+2 =
  t²/2, x3+2 = t, G = 2−2t (the k = 0 path with the negative
  slacks kept and the t = 0 triple vacuity implied by the
  margin value 2 = G — see E36-14 note below).
- **E36-10** LEAF_G frame/point identity; dims (None,None,0,0,0);
  margins (−5/8, −9/32, 2, 7/32, 3/8); slacks x1+2 = x2+2 =
  t−t²/2, x3+2 = 2−t, F = 2−2t.
- **E36-11** the value-level echo: s⁺(t) = LEAF_G margin(t) =
  t−t²/2 at both t = 1/4, 1/2; the different-points fact: at the
  root argmax A = B = s⁺ > 0 (and the argmax is the registered
  witness point), while A(r_G) = 0. NOT a point identity — the
  corrected (e2-D4) law, machine-verified both ways.
- **E36-12** the down-side firing profile at t = −1/2, −1/4:
  s = m_A = m_B = 0 (the quiet upper chain), N_F dim None and
  margin None (empty), N_G = 2t−t² < 0 (FIRES), LEAF_F = t,
  LEAF_G = t−t²/2 (both fire) — the departure carried by the
  G-chain.
- **E36-13** all fourteen slope identities: 7/8, 3/4 (root);
  7/13 (m_A); 29/9 (m_B jump); 1/12 (m_NF, silent); 7/12 (m_NG
  up); 9/4, 5/2 (m_NG down); 63/8, 9, 5 (m_LF); 57/8, 73/8,
  21/4 (m_LG).

## E36-14 — the Part B (l1)–(l8) prose cross-check

Read first-hand from the (λ19) block; cross-checked against the
recomputation:

- (l1) root: s⁺ = t(2−t)/2 first-order, argmax ON THE CAP
  (directly verified: the LP argmax has x₃ = −t, x₂ = −2),
  s⁻ ≡ 0 at the vertex; tables as registered. ✓
- (l2) branch_A: dims, margins incl. the corrected 3/14,
  cap-tent closed form t(2−t)/(3+t). ✓
- (l3) branch_B: dims, margins, double-wall closed form, the
  inverted vacuity jump 1 → t(2−t)/(2+t), census incl. the
  exact grad t/2 values. ✓
- (l4) N_F: "IDENTICAL to (λ18)'s N" — margins/dims/census
  recomputed and consistent with the block's tables; the G
  cap enters only as the never-binding live constant
  (const 2−2t ≥ 1 on the grid, above the tent value t²/3). ✓
- (l5) N_G: the both-sides firing with asymmetric slopes (2,
  2/3); the dim-None/margin-defined distinction verified as two
  separate facts. ✓
- (l6) LEAF_F: the vertex dichotomy halved by the live constant
  G = 2 (margin 2 at t = 0; the k=0 min over kept entries
  recomputes to exactly 2, which — together with the recomputed
  slacks x1+2 = x2+2 = x3+2 = 0 at t = 0 — confirms the triple
  vacuity claim: the three zero-slacks are dropped and the live
  constant G = 2 is the binding minimum). ✓
- (l7) LEAF_G: margins both sides; the VALUE-LEVEL echo
  prose (structural, via the shared balance equation, NOT a
  point identity) — exactly what E36-11 machine-verifies. ✓
- (l8) the closed-form family / architecture law: one jet
  product t(2−t) over the denominators (2, 3+t, 2+t, 3) plus
  the down-side 2t−t² and the silent t²/3, t²/2 — every entry
  recomputed at every grid t. ✓

No discrepancy between the registered prose/tables and the
recomputation.

## Files

- `e36_m007l19_recompute.py` — the fresh implementation (stdlib
  only).
- `e36_m007l19_out.txt` — run-3 output (192 MATCH lines + total).
- `e36_m007l19_out-run1-BUGGED.txt` — preserved run-1 crash.
- `e36_m007l19_out-run2-BUGGED.txt` — preserved run-2 (the
  box_rows sign bug, 141 MATCH / root up-side None).

Chunk tally after E36: recompute results E29–E36 ALL PASS.
Provenance: E34 and E36 are main-agent-fallback entries (both
after repeated silent subagent deaths); fresh-context re-audits
of (λ17) and (λ19) queued low-priority.
