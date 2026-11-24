# Queue-readiness manifest — 2026-11-20 (first-hand verification, commit-anchored)

Every frozen-queue slot's launch artifact verified PRESENT and
SYNTAX-OK in the current tree, so the post-exp-038b drain cannot stall
on a missing file. Slots in frozen order (never auto-jumps):

1. **λ77** (UNIT NINETY-SIX, exp-040/F-40.1 second hand, auditor
   ~minutes): remit VERIFIED at knowledge/CRITIC-PROTOCOL.md:4811–4841;
   launch prompt STAGED at audits/lambda77-launch-prompt-STAGED.md
   (background subagent; model
   trustedtokens/tng-internal/zai-org/GLM-5.3-long-context#low;
   silent no-report ⟹ NEVER relaunch).
2. **FG-P1b** (exp-039 structural-entropy run): executor
   experiments/exp-039-fg1-entropy-headroom/fg_p1b_struct_entropy.py
   — SYNTAX-OK (ast.parse) 2026-11-20; sibling artifacts README.md,
   fg_p1_entropy.py, results-fg-p1.json, run-output.txt present.
3. **λ78** (UNIT NINETY-SEVEN, exp-039 refutation second hand,
   ~50 min): remit VERIFIED at knowledge/CRITIC-PROTOCOL.md:4843 ff.
4. **λ79** (UNIT NINETY-EIGHT, F-A census prereg gate): remit VERIFIED
   at knowledge/CRITIC-PROTOCOL.md:4873 ff (frozen before launch;
   launches LAST in its window).
5. **FG-P2** (exp-041, registered NOT LAUNCHED): executor
   experiments/exp-041-fg2-jumpvector-skeleton/run_fg2.py —
   SYNTAX-OK; frozen prereg
   knowledge/frontiers/FG/PREREGISTRATION-FG-P2.md; smoke +
   8 interpretation notes recorded pre-launch.
6. **exp-042** (H008 pocket tilt): experiments/exp-042-h008-pocket-tilt/
   run_exp042.py — SYNTAX-OK.
7. **exp-043** (H007 decoration gap): experiments/exp-043-h007-decoration-gap/
   run_exp043.py — SYNTAX-OK.
8. **exp-044** (H010 AIT bridge): experiments/exp-044-h010-ait-bridge/
   run_exp044.py — SYNTAX-OK.
9. **exp-045** (H009 skeleton timing): experiments/exp-045-h009-skeleton-timing/
   run_exp045.py — SYNTAX-OK (imports census.py from exp-024 per its
   prereg).
10. **exp-046** (H012 identification-cost census): experiments/
    exp-046-h012-identification-cost/run_exp046.py — SYNTAX-OK
    (registered NOT LAUNCHED; smoke 11/11 both arms).
11. **FC-P4-run**: executor does NOT exist yet BY DESIGN — the frozen
    on-landing procedure WRITES it (importing the landed witness-scan
    layer from run_exp038b.py + frozen exp-028/037 machinery) and
    registers it NOT LAUNCHED before any run; K=4 census, 6–15 h,
    appended at the frozen tail.

All syntax checks: `python3 -c "import ast; ast.parse(...)"` run
2026-11-20 against the current tree (post-05d687f era). This manifest
is a checkpoint, not a prereg; slot order and gates remain governed by
STATE.md + the frozen preregs.

## Frozen-prereg paths (verified present 2026-11-20, same session)

- FG-P1b: knowledge/frontiers/FG/PREREGISTRATION-FG-P1b.md
- FG-P2 (exp-041): knowledge/frontiers/FG/PREREGISTRATION-FG-P2.md
- exp-042 (H008): knowledge/frontiers/FH/PREREGISTRATION-H008-EXP042.md
- exp-043 (H007): knowledge/frontiers/FG/PREREGISTRATION-H007-EXP043.md
  (NOTE: H007's exp-043 prereg lives under FG, not FH — launch cites
  must use the FG path)
- exp-044 (H010): knowledge/frontiers/FG/PREREGISTRATION-H010-EXP044.md
  (also under FG, not FH)
- exp-045 (H009): knowledge/frontiers/FH/PREREGISTRATION-H009-EXP045.md
- exp-046 (H012): knowledge/frontiers/FH/PREREGISTRATION-H012-EXP046.md
- λ78/λ79: remits frozen in knowledge/CRITIC-PROTOCOL.md (4843 ff /
  4873 ff) — these serve as the preregistration for the audit units.

## Launch-condition pointers (verified 2026-11-20)

Each experiment slot's launch condition is frozen in its prereg's
cost/launch section — read THAT section at drain time, do not
improvise:
- exp-042: PREREGISTRATION-H008-EXP042.md §"Cost accounting + launch
  condition" (line ~137; minutes-scale; W=15/17)
- exp-043: PREREGISTRATION-H007-EXP043.md §same (line ~128; ~22 min
  for 10k at measured 39 s/300)
- exp-044: PREREGISTRATION-H010-EXP044.md §same (line ~117)
- exp-045: PREREGISTRATION-H009-EXP045.md §"Cost (measured...)"
  (line ~120; mean 6.20 s/census; nice 20 serial; training replay
  ≈ 1 s)
- exp-046: PREREGISTRATION-H012-EXP046.md (STATE.md pin: ~30–60 min
  at nice 20; bars B1/B2)
- FG-P1b: PREREGISTRATION-FG-P1b.md §"Honest cost accounting" (line
  ~70)
- NOTE: exp-045 and exp-046 have NO README.md (dir = prereg +
  executor only) — their preregs and STATE.md are the record; do not
  expect a README at drain time.

## Launch mechanics pre-flight (2026-11-20)

Model ID verified against the live provider list:
`trustedtokens/tng-internal/zai-org/GLM-5.3-long-context` — status
active, variants max/high/low; the `#low` variant cited by all four
staged audit prompts (λ74/λ77/λ78/λ79) is valid.

## Dated observations (2026-11-20, first-hand FC-P4 prereg read —
frozen file NOT edited; these govern landing-time execution)

0. **λ74 GAP discovered and CLOSED (2026-11-20, commit 6af54d9)**:
   FC-P3's frozen two-hands section names "(lambda74)" as exp-038's
   second hand, but no λ74 unit existed anywhere (λ73/75/76/77/78/79
   all did) — F-38.1-CANDIDATE could never promote (§28: no second
   hand, no promotion). Fix: UNIT NINETY-NINE written and frozen
   BEFORE the exp-038b landing (preserving remit-before-landing
   hygiene), 6-point remit at knowledge/CRITIC-PROTOCOL.md tail.
   Launch condition: on F-38.1-CANDIDATE registration at landing
   (auditor subagent; audits never pause the compute queue; silent
   no-report ⟹ never relaunch). The frozen COMPUTE queue order is
   unchanged.

1. **Second-hand label collision**: FC-P4 prereg line 99–100 labels
   its second hand "(λ77)", but λ77 is frozen as UNIT NINETY-SIX
   (exp-040/F-40.1 second hand, CRITIC-PROTOCOL.md:4811). The
   later-frozen queue supersedes the label: FC-P4's second hand
   gets a NEW λ-number assigned at FC-P4 registration time (after
   FC-P4-run), never λ77. No action on the frozen file.
2. **FC-P4 executor requirements** (for the on-landing WRITE step):
   imports frozen exp-028/037 machinery + the exp-038b witness-scan
   layer; degree-≤4 cell-wise extension (MONOS4, 15 monomials, the
   q-restriction) must pass BOTH cross-validations (rand13 known-good
   K≤2, same cell count; deliberately-perturbed candidate must FAIL)
   BEFORE adjudicating any ladder-clean candidate.
3. **K1 gate semantics**: CAP → K1 FIRES verbatim (UNRESOLVED-CAP
   outcomes are pre-anticipated, mirroring exp-038b).
4. **Census targets**: 28 exp-037-certified nets; rand13/28
   EXCLUDED from primary, INCLUDED in secondary as N/A (their
   K≤3 certificates do not exist).
6. **H004 prereg sequencing re-verified** (2026-11-20, first-hand
   read of hypotheses/H004-distill-verify-surrogate.md): the
   binding PREREG SEQUENCING DECISION there says H004's P1
   certifier leg IS FC-P4's degree-≤K cell-wise extension (shared
   machinery; cross-validation on rand13 already an FC-P4 prereg
   demand), and the H004 prereg is written TOGETHER WITH or
   immediately after the FC-P4 executor design, once exp-038b
   lands — NOT before. Prior-art gate: CLEARED (per the record).
   The frozen on-landing order (results layer → λ74 → FC-P4
   executor → H004 prereg → λ77) is consistent with this; no
   reorder needed.
7. **Transcript tracking state** (2026-11-20, git-status audit):
   run-output-b2.txt is TRACKED with mid-run snapshots committed
   (f63e5bf, 6def788) — landing commits the FINAL transcript as an
   ordinary diff update, not a first add; no stale results-e038.json
   exists (dumped only at process end — verified absent); the tree
   is otherwise clean; serial-resume.log is already tracked. The
   "untracked until landing" phrasing in older notes is superseded.


5. **Witness-scan import mechanics** (verified first-hand in
   run_exp038b.py): `__main__` guard at line 305 — importing does
   NOT re-run the census. Import DOES execute the patch block:
   r37 loaded from exp-037-k3full-library-census/run_exp037.py via
   importlib (SystemExit tolerated on module exec); then
   `r37.cellwise_verify = cellwise_verify_fast`, cont loaded from
   exp-037's continuation_exp037.py and
   `_cont.cellwise_falsifiers = cellwise_falsifiers_fast`, then
   `m38.r37 = r37; m38.cont = _cont`. The FC-P4 executor must
   route cell checks through THOSE patched objects (m38.r37 /
   m38.cont) to get the fast witness-scan versions — patching
   any other copy silently reverts to the slow 2^n enumeration
   (the window-8 smoke hang was exactly this miss; warning is
   verbatim at run_exp038b.py:296ff). Functions to import:
   cell_witness_map (line 74), cellwise_verify_fast (193),
   cellwise_falsifiers_fast (232).



