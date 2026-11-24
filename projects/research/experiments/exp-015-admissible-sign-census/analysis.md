# exp-015 analysis — the admissible-sign census (2026-11-18)

Verdict: **ALL PASS** on the corrected registration. Every registered
prediction (P-A … P-H, as corrected 1–7) is confirmed by the full
census; one stratum (C_IIb-edge0) was caught BY the run itself and is
recorded below as the experiment's one post-registration miss. The
run-1 output is preserved (`results/results-run1.json`); the corrected
re-run (`results/results.json`) is the registered census. Cost: 5.3 s
wall (4.4 s building 429 nets, ~0.9 s census), exact `Fraction`
arithmetic, no randomness, CPU-only.

## 1. The honest run story

- **Run 1** (predictions as registered through correction 6): the
  census core passed — P-B/P-C (all 24×24 ordered class-pairs at both
  levels matched the predicted counts), P-A2 (the 8 Thm-1′ FD-classes
  with counts 100/25/75/28/76/52/13/39), P-E (cosets), P-F (raw/fdk2
  states + degenerate-only), P-G (separation). Three checks failed:
  - **P-H key-uniformity: a GENUINE prediction miss.** My registered
    stratum map lumped ν=0 with ν<0 at the δ=2|w| wall. The members
    genuinely split 9+3 by ν-sign (correction 7, §3 below) — the run
    caught a stratum the hand analysis missed.
  - **P-D (976 "bad"): check-semantics bug, not a prediction miss.**
    The check compared the observed ε₁-SET against the predicted set
    with equality; pairs with EMPTY admissible sets (correctly ∅)
    failed vacuously. Even in run 1, `grid_eps1_hits = 0`: the actual
    ε₁ prediction ("no ε₁ ≠ 0 among GRID pairs") was never violated.
  - **P-A aggregation bug:** multi-group classes were counted by
    overwrite instead of sum, masking the C_IIb-edge split in the
    printed counts (the partition data itself was correct).
- **Correction 7 registered, checks fixed, re-run: ALL_PASS.**

## 2. Prediction verdicts (corrected re-run)

| Prediction | Verdict | Evidence |
|---|---|---|
| P-A table-classes | **PASS** | 24 classes; per-class member counts exactly as registered (grid-derived, corrections 6–7); one key-group per class |
| P-A2 GRID FD-grouping | **PASS** | exactly the 8 Thm-1′ classes, counts 100/25/75/28/76/52/13/39 |
| P-B FD-census | **PASS** | every ordered pair, both levels, exact predicted counts (0 bad) |
| P-C FULL-census + set-equality | **PASS** | exact counts; adm_full = adm_fd as SETS for every same-class pair |
| P-D ε₁-rigidity | **PASS** | 0 ε₁ ≠ 0 hits over all GRID pairs, both levels; ε₁-freedom exactly in {UC, R, ID, origins} with the predicted bit-patterns |
| P-E forced-coset law | **PASS** | 368 nonempty (pair, level, ε₁, π₁, π₂) combos; every ε₂-set a coset with closed F₀; |F₀| ∈ {1, 4} |
| P-F states | **PASS** | raw/fdk2 member-uniform per class, incl. all own-classes; 96 extra wall states all reached ONLY from degenerate parents |
| P-G separation | **PASS** | 28 ordered mixed same-FD-class pairs: fd > 0 ∧ full = 0 |
| P-H reduction | **PASS** | member key-uniformity; non-representative point-pairs match the class census; adm(U,C) = adm(U,U) |

## 3. The one post-registration miss (correction 7)

**C_IIb-edge splits 9+3 by ν-sign.** The ν=0 members
{(1,2,0), (−1,2,0), (2,4,0)} carry NO-CUT dupe forms on their wall
parents: the masked form m₁ = s₁u₁ − νs₂u₂ loses the νs₂u₂-term, so on
the (0,·)-wall parents the dupe rows are the zero form and the wall
joints are t₃-gated only; ν<0 members have live |ν|s₂u₂-cuts there
(t₁/t₂-graded walls). This is the reader-sign-wall zero-form mechanism
(the C_I⁰ / C_III⁰ bloom) appearing INSIDE a δ-wall — a mechanism
hybrid my map missed. Hand-verified after the catch; the corrected
stratum **C_IIb-edge0** (3 members; raw 4, fdk2 2) behaves at both
levels exactly like any C_IIb member: fd 2, full-self 2, mixed
separation ∅. The universe is **24 table-classes** (15 GRID strata).

The mechanism-level lesson: wall classification needs BOTH the
δ-geometry (which parents are degenerate) AND the ν-form data (what
the masked forms do ON the degenerate parents). δ-walls at ν=0 inherit
sign-wall behavior — the two wall types are not independent.

## 4. Census results (the registered numbers, now confirmed)

Same-class self-pairs (both levels, SET-equal): C_I/C_I⁰/C_I⁻ 2,
C_IIa-int/C_IIa-edge 2, C_IIb-int/C_IIb-edge/C_IIb-edge0/
C_IIb-tilted/tilted-axis 2, C_III-int/C_III-edge 6, C_III⁰-int/
C_III⁰-edge 8, C_III′-int/C_III′-edge 6, origin+ 12, origin0 16,
origin− 12, UC 4, R 4, ID 2, IL 1, X 1.

Complement pairs (both levels): C_III-int↔C_III′-int 6,
C_III-edge↔C_III′-edge 6, origin+↔origin− 12 — in every case ε₂
FORCED (the dupe-bit complement, e.g. (1,1,0) for C_III↔C_III′) with
all viable π₂ free (exactly one forced ε₂ per π₂).

FD level additionally: ALL same-FD-class pairs (strata merge within
Thm-1′ classes; 28 ordered mixed pairs have fd > 0 ∧ full = 0 — the
certificate-vs-criterion separation), and ALL C_III × C_III′
cross-stratum pairs: 6. Everything else ∅ (including every
family×micro shape pair — incompatible level-2 widths).

ε₁-structure: within-class ε₁-freedom exactly where the registered
invisibility mechanisms are: UC {00,10}, R {00,01} (u₂ unread!), ID
{00,10}, origins {00,10} (+↔−: {00,10}); everything else {00} only.

Coset data: all 368 nonempty ε₂-sets are single cosets; |F₀| = 4
exactly at the zero-form dupe classes (C_III⁰, origin ν=0), else 1.
Counts factor as (#viable ε₁,π₁) × (#viable π₂) × |F₀| everywhere.

Raw-state data: one k2 per feasible level-1 pattern
(`levels[0]["trans"]`: (key1,s1) ↦ k2); walls add states exactly when
their degenerate parents carry form-distinct masked states (the x₁−2
term survives inside the forms even where u₁ ≡ 0 on the wall region);
unread/constant double-covers collapse pattern states (origins, U, C,
R: raw 2 despite 4 feasible patterns). 96/96 extra wall states are
degenerate-only (the QDADD quotient's first wall-visible work).

## 5. Theory status after exp-015 (→ M005 §6.5)

- **Thm ε-A (family ε₁-rigidity)** — PROVED; census-confirmed (0 hits).
- **Thm ε-B (forced-coset law)** — PROVED; census-confirmed (368/368).
- **Thm 1″ (15-stratum FULL refinement)** — census-confirmed 429/429
  (hand map corrected once by the run; the corrected map is now
  exactly the observed partition).
- **Prop 2″-FD** — sound for QDADD-iso, complete within the universe;
  the **separation corollary**: Prop 2′'s literal all-(s,t) hypothesis
  is sufficient-not-necessary (28 counter-pairs), so the two
  certificate levels grade two different objects (FD grades the
  QDADD quotient; FULL grades the feasibility-graded DADD).
- **Conjecture ε₁ (invisibility)** — mechanisms proved; designed micro
  boundary confirmed exactly; general necessity open.

## 6. Scope (honest)

Everything is within the censused universe: the exp-013 GRID (408),
the AXIS cohort (15), and the designed MICRO cohort (6). No claim is
made about depth > 2, other architectures, or general ε₁-necessity.
Seven registration corrections are recorded verbatim in the README
(six pre-run, one run-caught) — this file and the README together are
the complete record; nothing was silently fixed.

## 6.5 Post-commit errata (self-caught during critic-audit preparation)

While preparing the critic audit chunks (hand re-derivation of the
proof texts + `probe_audit_self.py`, committed), TWO proof-text
flaws were found and fixed in M005 §6.5 the same day. The census
DATA was never affected — both flaws are in written mechanisms, and
in both cases the enumeration had already certified the true
statement:

- **E-1 (Thm ε-A proof gap).** The written proof claimed T1 kills
  all ε₁ ≠ 0 candidates except internal-cone pairs. FALSE: mirror
  pairs (C_III-type × C_II-type, e.g. N(1,−3,1) → N(−1,3,1)) PASS
  T1 with ε₁ ∈ {(1,0),(1,1)} at both levels, and same-side s₂-flips
  (e.g. the complement pair C_III-int × C_III′-int at ε₁=(0,1))
  also pass T1 — all die at T2. Corrected statement: the T1-survivor
  classes are (i) internal-cone, (ii) mirror L0×L1, (iii) same-side
  s₂-flips; the kill is the T2 slot-table mismatch (u₁-visible vs
  u₁-free blocks). Label downgraded honestly: census-certified over
  the universe; general-(w,δ,ν) case analysis OPEN.
- **E-2 (Thm ε-B F₀ definition).** The FD-level F₀'s "or output
  weight 0" disjunct alone is UNSOUND: an output-dead row with a
  live masked form has bit-dependent joint dims (σ-side asymmetry),
  breaking the T2-fd image-set preservation step. Repaired F₀ =
  dim-symmetric (masked form vanishes on the relevant parent
  regions) AND terminal-invariant (zero form on FD-relevant parents,
  or output weight 0). Every observed |F₀|=4 coset is a
  form-vanishing case (mechanically confirmed) — no observed coset
  relied on the broken disjunct. The repaired definition also
  yields a NEW TESTABLE PREDICTION (QUESTION, absent from the
  universe): an output-dead row whose masked form cuts the interior
  of every relevant parent (both σ-sides full-dim) would lie in F₀
  — a fourth invisibility mechanism for a future probe family.

These errata are exactly the kind of flaw the standing critic
protocol exists to catch; they were caught by the main agent's own
hand re-derivation during audit preparation (the audit chunks are
derived FROM the re-derivations, so the work was not wasted).

## 7. Next

- Critic audit of exp-015 + M005 §6/§6.5 (standing protocol; the
  background attempts to date produced no output — see
  knowledge/CRITIC-PROTOCOL.md status note; a foreground attempt is
  the diagnostic next step).
- E3 probe (exp-014 gluing ground truth), E2 evaluation-efficiency,
  optional d>2 mechanical verification of M004, general-architecture
  wall inventory.
