# FE-P3 prereg — coarse gluing invariants: out-of-family cohomology
# + the separation ladder (F-E direction (c), toy leg)

Frozen BEFORE any run (this file committed first). Probe lives
under strand F-E (no new H-number; FRONTIERS dated lines carry
it). Scan-cleared 2026-11-23: SCOPED-NOVEL
(audits/scan-fe-direction-c-2026-11-23/report.md; the two new
load-bearing characterizations re-verified first-hand by the
orchestrator at the abstracts). Decision test PASSED (§30 rule
21, FRONTIERS dated line).

## Plain-language question (§30 rule 22)

**"Does gluing local wall data into a small automatically-
function-invariant object separate networks that share the same
wall layout but compute different functions — and does the
sheaf-cohomology layer stay vacuous outside the designed family,
or did the designed family hide real gluing content?"**
Goal property: INTERPRETABILITY (a canonical, cheap, local-to-
global function descriptor) + STORAGE (the coarse rung's byte
cost vs separation power). Scale: toy probe on frozen corpora.

## The three binding scan riders (verbatim obligations)

1. **Fu arXiv:2509.05894 is the mandatory nearest citation**, and
   the prereg ANSWERS "why not toric intersection numbers": Fu's
   intersection numbers characterize REALIZABILITY of a given PL
   function by shallow unbiased rational-weight nets — a different
   question; realizability is not shown to separate
   fold-set-equal pairs, and the scope is shallow/unbiased. Our
   ladder answers SEPARATION at the corpus's actual depths with
   exact per-pair certificates.
2. **Any invariance/hierarchy claim is TESTED, never asserted**:
   Finkel–Fu–Wu's equivalence relations are parameter-side; we
   test function-determinacy of the gluing profile on the frozen
   λ78 f-equal witnesses (leg INVAR) — no refinement claim.
3. **The H006 verdict binds**: the FULL jump datum (rung G3
   below) is Kahlert–Chua's complete canonical representation —
   cited as the upper anchor, ZERO novelty claim at that rung.
   The probe's object is the COARSE rungs and the cohomology
   profile.

## Instruments (frozen machinery only)

- Region rep + function-side fold set: `R.build(net)
  ["region"]["walls"]` (exp-018 reps.py, sha16 `25b56075435dc402`).
- Certified sup-error (overlay-vertex, exact ℚ): WP-H
  (`audits/wp-harness-protocol/executor.py`, `4c94b6a9390c8a7a`);
  certified func-const test (h042 executor, `b4ae3890ce45548e`).
- Cohomology profile Γ(T_Θ), H¹(X;S_Θ), Γ(T_Aff), H¹(X;S_Aff):
  the λ66-VERIFIED exp-029 recipe (Hansen–Ghrist §2.2.2
  cellular-sheaf/cosheaf construction over the FD-cell complex;
  `experiments/exp-029-terminal-sheaf-census/run_exp029.py`,
  sha16 pinned at authoring) — extended to depth-2 nets.
- λ78 f-equal witnesses: frozen pair data in
  `audits/l78-fg-p1-verify-results.json` (91 pairs,
  arrangement-vertex-proven f-equal; the 54/91 different-
  func_keys correction is the record's own dated layer).

## Universe (frozen assets only; no new training)

- **INVAR leg:** the frozen λ78 f-equal witness pairs.
- **SEP leg:** all pairs within {408 ν-family} ∪ {36 trained + 9
  random exp-024 cohort} grouped by FUNCTION-SIDE fold-set key
  (prim-line canonical, exp-029's fix); within-group pairs with
  certified sup-error > 0 = the separation-leg pairs (the
  arrangement key conflates them BY CONSTRUCTION).
- **COH leg:** the 45 exp-024 cohort nets + 4 pencil controls
  (C-SWAP, C-ABS1, C-ABS2, C-NEG from P-S40) — all OUTSIDE the
  designed 2-hidden-unit family. Const nets = trivial class
  (certified func-const test; excluded from bars, reported).

## The gluing-profile ladder (per net; all exact ℚ)

From the region rep's per-cell affine pieces and the fold set:

- **G0 (control, arrangement grain):** the canonical fold-set
  key — conflates every SEP-leg pair by construction.
- **G1 (coarsest function grain):** per-wall UNORIENTED
  projective jump-direction classes — for wall w between cells
  c±, jump J_w = ∇f|_{c+} − ∇f|_{c−}; the class is the
  canonical representative of the unoriented line {±J_w}
  (primitive integer form; the ORIENTATION-FREE convention is
  pinned because c± ordering is machinery-internal).
- **G2 (magnitudes):** G1 + per-wall jump magnitudes (the
  primitive-form scale factor, exact rational).
- **G3 (upper anchor):** the full jump dictionary + one anchor
  cell = Kahlert–Chua (H006) — complete, NOT claimed novel.
- **COH:** the exp-029 profile (Γ(T_Θ), H¹(S_Θ), Γ(T_Aff),
  H¹(S_Aff), H⁰ both conventions) — the cohomological grain.

## Bars (frozen)

- **W-FE3 (the find, either leg):** (a) COH non-vacuous
  out-of-family: H¹(X;S_Θ) ≠ 0 or Γ(T_Θ) ≠ 1 on ≥1 nonconst
  exp-024/control net — the designed family HID gluing content
  (F-29.1's softness theorem does NOT extend); OR (b) ≥1
  certified f-different fold-set-equal pair separated at G1
  (jump DIRECTIONS alone) with the INVAR leg green (all witness
  pairs' full profiles equal).
- **K-FE3 (the honest boundary datum):** COH vacuous out-of-
  family (softness extends — F-29.1's negative scope-widened)
  AND separation requires G2 or G3 (the decoration lives in
  jump magnitudes, not directions). F-E parks with the
  registrable negative + the measured ladder.
- **X-FE3 (instrument falsifier ⇒ exit 1):** any f-equal
  witness pair whose full gluing profile differs (function-
  determinacy of the region-rep extraction falsified — a
  P-D42-AMENDMENT-1-class datum, reportable but kills the
  canonicity claim for this scope); any pencil control's
  profile disagreeing with its hand-derivation; P-DET
  divergence; any loader/sha pin failure.

## Pre-declared fallback (scope insurance, declared BEFORE smoke)

If the depth-2 port of the exp-029 cohomology recipe is
nontrivial at smoke time (FD-terminal conventions differ at
depth 2), the COH leg DEFERS to a batch item and the probe runs
the INVAR + SEP legs only (G0–G3 on frozen machinery); the
skeleton's COH bars move to the deferred record — dated
amendment, never silent. (The §28 rule: a week of infrastructure
is failure — the fallback keeps the probe minutes-class.)

## Controls / pins (smoke battery, all must pass pre-fire)

1. C-ABS1 pencil derivation: fold set {x1=−1, x1=+1} (the P-V41
   masked-kink pin); G1 classes: both walls carry jump direction
   (2,0)... hand-derive EXACT values in the executor comments
   and assert equality.
2. Const-net pin: certified-const nets have empty fold set,
   G1=G2={∅}, excluded from bars.
3. INVAR micro-pin: one known f-equal gauge pair (e.g., a
   rescaling twin) built by hand must give identical profiles.
4. SEP construction pin: a hand-built pair with identical fold
   set, certified-different functions, must be separated at G2
   minimum (validates the certificate direction).
5. P-DET: production ×2 byte-identical.
6. Loader sha16 pins assert at import (exp-018, WP-H, h042,
   exp-029 recipe); drift = exit before any measurement.
7. lambda-78 single-pair reconstruction pin (AMENDMENT-1 item
   11): rebuild pair members[0] vs members[1] of the largest
   split group (ast-extracted net_n, the audit-file path,
   [2,2,2,1] profiles), re-certify f-equality, require G0–G3
   equality — the INVAR machinery's pre-fire hand pin (the
   registered 91-pair measurement runs at fire).

## Honesty rails (binding)

1. G3 is Kahlert–Chua (H006) — no novelty at that rung; the
   scan's riders 1–3 bind every restatement.
2. Toy scale; frozen corpora; no claim beyond them; the real-net
   leg is user-gated (corpus-gated).
3. Orientation-free G1 convention is machinery-independence
   insurance — pinned, not chosen post-hoc.
4. The INVAR leg's possible failure (X-FE3) is itself a reportable
   instrument datum (cf. P-D42 AMENDMENT-1) — either way the
   probe's outcome is a recorded result, never void.

## Costs + machine stewardship

Minutes-class: builds ≈ 60 s (457 nets, measured 0.03–0.8 s/net
in P-S40/P-D42); fold-set keys free from builds; within-group
certified pairs (expected small groups; the 408→15-key collapse
suggests ν-groups exist — the executor reports the actual
grouping); COH recipe ≈ exp-029 measured 87 s/414 nets at depth
1 — depth-2 complexes larger, declared cap 10 CPU-min for the
COH leg (fallback fires above it); ×2 P-DET. nice 19, direct
redirect `run-output-fep3.txt`. FIRE ORDER: behind P-V41 (one
minutes-job at a time alongside H035). Gate: results-fep3.json +
report.md + run-output-fep3.txt ≤ 150 lines total. Exit 0 clean
/ 1 registered FAIL / 2 crash (executor-CRASH.txt, no results).

## AMENDMENT-1 (dated 2026-11-23, pre-executor-commit pencil
## pass — the P-V41 masked-kink precedent: instrument
## refinements found at authoring time, BEFORE any run)

1. **G1/G2/G3 are computed from the routing table's pattern
   pairs, NOT from complex edges.** The region table is keyed by
   the wall-sign routing pattern pi (function-determined: the
   λ78 exhibit's same_table_pairs precedent — f-equal twins
   match there while func_key splits). Per wall d: jumps =
   {term(pi | 1<<d) − term(pi) : both patterns valid}. G1 =
   per-wall sorted SET of distinct unoriented primitive jump
   classes (SETS, not multisets — subsegment granularity is
   machinery-internal and NOT function-determined); G2 = the
   same sets WITH exact rational scales; G3 = (walls, sorted
   (pi → term) table) = the complete Kahlert–Chua datum
   (function-determined; the λ78 exhibit verified the twins
   match). The "jump dictionary + anchor cell" phrasing above
   is superseded by this item.
2. **The COH profile is declared NET-side** (decomposition-
   dependent by construction — the complex may differ between
   f-equal twins): X-FE3's function-determinacy falsifier
   scopes to G0–G3 ONLY; COH inequality on f-equal pairs is a
   REPORTED DATUM (the net-vs-function invariant distinction),
   never a falsifier. COH bars stay per-net vacuity only
   (W-FE3(a) / K-FE3 as already scoped).
3. **INVAR pair reconstruction (declared):** witness pairs =
   members[0] vs members[1:12] of the 12 largest equal-fp/
   diff-fk split groups in audits/l78-fg-p1-audit-results.json
   (the verify2 convention); nets rebuilt via
   l78-fg-p1-verify2.py's net_n(20261120, n) (the deterministic
   LCG generator, sha-pinned below — the exact reconstruction
   the λ78 verifier itself used).
4. **Added machinery pins (sha16, at authoring):**
   run_exp029.py `355b7ef13e8517ab`; l78-fg-p1-verify2.py
   `50349696aa510ade`; l78-fg-p1-audit-results.json
   `8d4a15a35bb31123`; P-S40 executor (the control-net
   builders; import-guarded) sha16 at authoring.
5. **verify2 import safety:** l78-fg-p1-verify2.py has NO
   `__main__` guard — its module body re-runs the verification and
   OVERWRITES the frozen results file. The executor therefore does
   NOT import the module; it loads the three FunctionDefs
   lcg/make_net/net_n (source lines 26–45) VERBATIM from the
   sha-pinned file via ast-extraction (the pinned source text
   executes; zero transcription), and functionally cross-checks
   the reconstruction by re-certifying f-equality
   (certified_error == 0) on every reconstructed witness pair.
6. **SEP within-group pair policy (cost rail, declared at
   authoring; bars unaffected):** groups of size k ≤ 12 → all
   pairs; larger groups → all pairs among the 12
   lexicographically-first members PLUS (first member, every
   remaining member). Bounded ≈ k + 66 certified checks per
   group; keeps the probe minutes-class. The executor reports
   actual group sizes.
7. **INVAR evidence cross-check:** the reconstructed pairs must
   reproduce the frozen verify file exactly (same 12 group fps,
   same (src, n) lists, all exactly_equal_on_box true) — any
   divergence = X-FE3 (instrument falsifier).
8. **Output-bias restoration (dated 2026-11-23, found at smoke:
   the C-ABS1 pencil pin caught it).** tropics.subset_cells
   builds cell terms as sum_j outw_j*(masked form) — the output
   layer's bias b_out is NEVER added (verified in the pinned
   source; net_eval includes it). Every net the rep was ever
   grid-verified on (exp-013 family, λ78 witnesses) has
   b_out = 0, so route_eval == f held there; the exp-024 cohort
   has trained b_out != 0, so the raw terms are f − b_out.
   FE-P3 therefore adds b_out = net.layers[-1][1][0] back into
   every tb (restoring exact f per cell; G1/G2 gradient jumps
   and the exp-029 COH stalks are difference-based and
   b_out-invariant — only G3 needs it). R.build itself is NOT
   modified.
9. **Routing-pattern bit order (executor bug caught at smoke,
   fixed pre-commit):** route_eval shifts left per wall in build
   order, so build-wall d lives at bit position W−1−d, not d.
   The sv remap uses W−1−order[w]. Two nets sharing a wall set
   in different build order otherwise get scrambled sv labels
   (a false X-FE3 on f-equal twins).
10. **Wall scale-canonicalization (dated 2026-11-23, found at
    smoke S3b: the gauge twin).** The region rep stores walls
    in DERIVATION scale, not primitive form — the same
    geometric line appears as (1,2,1/2) in a net and
    (5/4,5/2,5/8) in a scale-gauged f-equal twin (integer-
    weight nets mask this). All profile wall keys are
    canonicalized with exp-029's prim_line — the fold-set key
    fix this skeleton already names. The λ78 exhibit's
    same_sorted_walls held because those twins share parameter
    scale; the fix makes G0–G3 scale-gauge-invariant.
11. **Smoke item 7 added (dated 2026-11-23, pre-fire):** the
    INVAR leg's machinery (ast-extracted net_n generator,
    audit-file pair reconstruction, [2,2,2,1] profiles) had no
    smoke coverage — a single λ78 witness pair is now a
    required hand pin (re-certify + G0–G3 equality) before any
    fire. Also: WP-H clears sys.argv at import (its line 60),
    so the smoke-only flag is captured before instrument
    imports.
