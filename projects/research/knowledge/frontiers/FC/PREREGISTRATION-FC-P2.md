# PREREGISTRATION FC-P2 — full-library K=3 spanning census (T-28.6(a) successor; 25-net primary + 3-straggler secondary)

**Registered 2026-11-20 (window 8), BEFORE any registered run.**
Probe status (pre-prereg, first-hand, this window): 3/3 probe nets
INCONSISTENT at full-library K=3 — rand02 @443 pts (55-weight
certificate extracted and DIRECTLY VERIFIED: 1565/1565 atoms
annihilated, ∫f dμ = 1); rand15 @345 pts; rand03 @440 pts — only
after the 1/8 grid-ladder exposed its 1/4-grid "rescue" as a
thin-cell-sliver artifact (52/4225 dense fails, all in a sliver at
y = 31/8 — the F-28.5 trap, now at K=3). The ladder is therefore
REGISTERED-MANDATORY below. No post-hoc rescue.

## The question (T-28.6(a), sharpened)

exp-028 proved (T-28.4) that 25/30 generic LCG random nets admit
NO representation as c₀ + a·x + Σ c_α Π_{k≤2} ReLU(s·ℓ(x)) over
the net's FULL pattern-line library, and (T-28.5) that K=3
WALL-form triples do not rescue rand02. OPEN: do K=3 triples over
the FULL library (all deduped net forms, not just wall lines)
span? Probe says no on 3/3. This census measures it on all 25.

## Registered procedure (per net)

- **Atoms**: the net's deduped library forms (per net, 10–11
  forms); full K≤2 library (singles + pairs, 4 sign variants,
  distinct lines) PLUS all triple products over ALL library forms
  (C(n,3) × 8 sign variants). Probe sizes: 1163–1565 atoms.
- **Constraint generation (grid LADDER — mandatory)**: constraint
  set = the (−4,4,1/2) grid (289 pts); held-out ladders = 1/4
  (1089), 1/8 (4225), 1/16 (16641); iterate: exact RREF solve;
  find the FIRST ladder with failing points; ADD them; repeat.
  Caps: 24 iterations OR 3000 constraint points.
- **Adjudication**:
  - **INCONSISTENT at any iterate** → extract the dual
    certificate (solve [Mᵀ; yᵀ]λ = [0; 1]) and VERIFY DIRECTLY
    by independent evaluation: λᵀA ≡ 0 for EVERY atom, λᵀy = 1.
    Verbatim record (weights, points). This is a THEOREM by the
    restriction argument: f admits no full-library K≤3 expansion
    on the box or any domain containing the sample points.
  - **LADDER-CLEAN** (consistent through the full 1/16 ladder, 0
    fails) → the candidate expansion undergoes CELL-WISE
    verification (the E-028-d method — the complete check; grid
    verification alone is NOT proof, per F-28.5 and the rand03
    probe artifact). PASS → PROVEN representable at full-K3 (a
    genuine depth-3 net — the split finding); FAIL → continue
    the ladder; cap → UNRESOLVED (honest).
- **Census targets**: PRIMARY: the 25 K≤2-certificate nets
  (rand02, 03, 05, 06, 15, 22, 23, 27, 30, 07, 08, 09, 10, 11,
  12, 14, 16, 17, 18, 19, 20, 21, 24, 26, 29). SECONDARY: the
  three K≤2-UNRESOLVED stragglers (rand01, 04, 25) — registered
  implication: a K≤3 INCONSISTENT certificate also annihilates
  the K≤2 atom subset, hence RESOLVES the straggler's K≤2 status
  as non-representable. rand13/28 are representable at K≤2 hence
  at K≤3 (span grows); excluded.

## Registered predictions (before the run)

- **Primary (calibrated 3/3, probe)**: all 25 primary nets
  INCONSISTENT with directly-verified certificates → the
  exp-028 non-representability theorem EXTENDS from K≤2 to
  K≤3-full: no net in the cohort has expansion depth exactly 3;
  the depth landscape is bimodal (K≤2 in the degeneracy pocket;
  >K3 generic).
- **Stragglers**: rand01/04/25 also INCONSISTENT (their K≤2
  status resolves non-representable as a corollary).
- **Alternative outcomes recorded honestly**: any LADDER-CLEAN
  net is a split member; the cell-wise layer adjudicates it. No
  point prediction on the split ratio — the census measures it.

## Gates (pre-committed)

- **K1 (resolution)**: every census net ends RESOLVED
  (certificate theorem or cell-wise proof). UNRESOLVED-at-cap →
  K1 FIRES (recorded verbatim, no rescue).
- **K2 (verification)**: every certificate passes direct
  independent verification (all atoms, ∫f = 1); every LADDER-CLEAN
  candidate passes cell-wise verification before any
  representability claim. Any failure → K2 FIRES.
- Verdict: all-primary INCONSISTENT + all certificates verified →
  FC-P2 CONFIRMED at the registered scope. Mixed outcomes →
  recorded as the measured split,scoped honestly.

## Cost (honest)

Probe throughputs: forward 73–144 s/net; certificate extraction
+ verification ~100 s/net. 28 nets ≈ 1.5–2 h single CPU, exact
Fractions. Cell-wise layers only for LADDER-CLEAN nets (none in
the probe).

## Two-hands / provenance

Designer: this prereg + the window-8 probe chain (3 nets forward,
1 certificate extracted+verified, the rand03 ladder artifact
discovered). Executor: first-hand script importing the FROZEN
exp-028 machinery (run_fc1.py: library_forms, dedup_forms,
build_atoms, rref_solve, grid_points, reps) unmodified. Second
hand: (λ73) — re-derive the restriction argument, re-verify the
certificates independently, adversarially examine the ladder
design (is the 1/16 cap principled? could a sliver artifact
survive the ladder and pass cell-wise?) and the atom-library
definition (does "full library" include every form the classical
toolkit would use? the DM dual-pair forms remain OUT of this
registration — T-28.6(b) stays open).
