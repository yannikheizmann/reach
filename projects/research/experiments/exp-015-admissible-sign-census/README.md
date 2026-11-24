# exp-015 — The admissible-sign census for Prop 2′ (which ε transport, exactly)

Pre-registered BEFORE the run. STATE next-actions item 1. The open question
(M005 §6, Remark 3): *which sign patterns ε = (ε₁, ε₂) admit grade-matching
transports* — answered here COMPLETELY for the ν-family universe (both
families' grids + the axis + a designed ε₁-boundary micro-cohort), at TWO
certificate levels, with the census machinery exhaustive over
(ε₁, ε₂, π₁, π₂) ∈ {0,1}ⁿ¹ × {0,1}ⁿ² × S_n1 × S_n2.

## 1. The two certificate levels

Prop 2′ (M005 §6) hypothesizes: dim R_N(s,t) = dim R_N′(Φ(s,t)) for ALL
(s,t), terminals equal on FD paths, with Φ(s,t) = (π₁(ε₁⊕s), π₂(ε₂⊕t)).
Call this the **FULL certificate**. The QDADD, however, is the FD quotient
("Write FD for full-dimensional" — M005 §2): its data is FD states per
level, FD edges, terminal labels. This motivates the **FD certificate**:
T1 on FD parents only, T2 restricted to FD joints (image-set equality),
T3 unchanged. Both are sound for QDADD-isomorphism (the transport proof
moves only FD data at the FD level). The census measures BOTH; their
comparison is the certificate-vs-criterion finding (§5, P-G).

Semantics (verified in the machinery, exp-002b/007): closed-convention
bits (s_j=1 ⟺ u_j ≥ 0, s_j=0 ⟺ u_j ≤ 0; zero forms admit both bits —
double-cover); masked forms m_i(s) = b_i + Σ_{j: s_j=1} A₂[i,j]·u_j;
absent joint = empty region (dim None); FD = dim 2; B = [−2,2]²; exact
Fractions.

## 2. Hand derivations

### 2.1 Wall strata (the FULL-certificate refinement of Thm 1′)

At w ≠ 0 the FULL joint-dim tables (all feasible joints incl. degenerate)
split the 8 Thm-1′ classes into **15 strata** — walls carry degenerate
grades interior members lack (counts corrected 6–7):

| Stratum | Members (grid-derived) | Distinguishing degenerate feature |
|---|---|---|
| C_I | 100 | none (interior only) |
| C_I⁰ | 25 | none |
| C_I⁻ | 75 | none; joint ((1,1),(0,0,1)) dim 0 (uniform) |
| C_IIa-int | 16 | (0,·) parents absent |
| C_IIa-edge | 12 | (0,·) parents dim 1 (δ=2\|w\|, ν>0) |
| C_IIb-int | 56 | no corner joint |
| C_IIb-edge | 9 | (0,·) dim 1 + corner point (−2,0) at ((1,1),(0,0,1)) dim 0; live \|ν\|s₂u₂-cuts ON the wall parents (ν<0) |
| C_IIb-edge0 | 3 | (0,·) dim 1; dupe forms ≡ 0 ON the wall parents (ν=0 no-cut zero-form mechanism — correction 7) |
| C_IIb-tilted | 8 | corner point (−2,2) at ((1,1),(0,0,1)) dim 0 (δ=2ν+2\|w\|, ν>0) |
| C_III-int | 40 | (1,·) parents absent |
| C_III-edge | 12 | (1,·) parents dim 1; ON them u₁ ≡ 0 |
| C_III⁰-int | 10 | as C_III-int |
| C_III⁰-edge | 3 | as C_III-edge; dupe forms ≡ 0 ON the wall parents too |
| C_III′-int | 30 | as C_III-int |
| C_III′-edge | 9 | as C_III-edge |

Raw-DADD state counts per stratum: 4 for C_I/C_I⁰/C_I⁻ and every EDGE
stratum, 2 for every interior/tilted stratum; FD-reached (QDADD) states:
4 for the C_I-family, 2 for all others — the wall members' extra raw
states are exactly the degenerate-only k2-states the QDADD quotient
removes (its first wall-visible work at depth).

**Axis cohort** N(0, δ; ν), δ ∈ {−2,−1,0,1,2}, ν ∈ {−1,0,1}: the δ<0
nets are FULL-TABLE-IDENTICAL to GRID interior members (the s₁=0 masked
forms forget (w,δ) and the parent regions coincide); the δ>0 nets
likewise fold (u₁ ≡ δ constant, and the δ>2|w| GRID forms u₁ are
box-positive hence grade-inert: identical (2,None)/(2,2) row grades).
Own table-classes: the three origins (ν ∈ {−1,0,1}; four FD parents via
the u₁≡0 double-cover) and the axis tilted member (0,2,1) (corner EDGE,
dim 1 — vs the GRID tilted corner POINT, dim 0). So the axis folds:
(0,−1,ν±) → C_III-int/C_III′-int, (0,−1,0) → C_III⁰-int, (0,1,1) →
C_IIa-int, (0,1,0),(0,1,−1),(0,2,0),(0,2,−1) → C_IIb-int.

**Micro cohort** (ε₁ boundary, all [2,2,2,1]): U (rows (0,1),(0,1): u₁
UNREAD), R (rows (1,0),(1,0): u₂ unread, u₁ live), ID (row1 (1,0) b=5
inert + output-dead; row2 (0,1) live; out (0,1)), IL (same but out
(1,1): output-LIVE), C (u₁≡0; rows (1,1),(0,1)), X (row1 (1,0) live
reader, out (0,1) output-dead).

### 2.2 Theorem ε-A (family ε₁-rigidity, w ≠ 0) — PROVED

At w ≠ 0, NO transport with ε₁ ≠ (0,0) exists for any pair of ν-family
members, at either certificate level. Proof: u₁ = wx₁+δ is nonconstant;
u₂ = x₂ is live. (i) ε₁ = (1,0) or (1,1): the flip maps some (1,·)-side
parent to a (0,·)-side parent. In every stratum the dims1-profiles of
the two s₁-sides differ — interior: (2,2) vs (None,None); external:
forced s₁ (2,2) vs (None,None); edge walls: (2,2) vs (1,1); the s₁=1
side is never coordinatewise equal to the s₁=0 side — EXCEPT in the
internal cone (C_I, C_I⁰, C_I⁻) where both sides are full-dim. There T1
passes but T2 kills via the **row-grade multiset**: at (1,0) the rows
1,2 read u₁ live (grades (dim P, dim{u₁=0}∩P < dim P), row 3 zero-form
(dim P, dim P)); at (0,0) ALL rows are zero-forms (dim P, dim P): the
multisets {(d,d−),(d,d−),(d,d)} vs {(d,d),(d,d),(d,d)} admit no
(ε₂,π₂)-match. (ii) ε₁ = (0,1): pairs (·,1)↔(·,0): row 3 is live at
s₂=1 (grades (d, d−)) and zero-form at s₂=0 (d,d): for ν ≠ 0 rows 1,2
also differ (live −νs₂u₂ vs zero); for ν = 0 rows 1,2 are s₂-independent,
so the multiset argument still isolates row 3's (d,d−) vs (d,d) — no
(ε₂,π₂) matches. ∎ The ε₁-freedom requires the flipped unit to be
QDADD-invisible (unread / constant / inert), which the ν-family at
w ≠ 0 forbids for BOTH units (column (1,1,0)ᵀ ≠ 0 reads u₁; (−ν,−ν,1)ᵀ
reads u₂ for ν ≠ 0, and at ν = 0 row 3 still reads u₂).

### 2.3 Theorem ε-B (forced-coset law) — PROVED

Fix a pair (N,N′) and (ε₁,π₁,π₂). Let F₀ := {f ∈ {0,1}^n2 : flipping
the π₂(f)-target bits is inert in N′} — at the FD level: the flipped
rows' contributions to FD terminal keys are bit-independent (masked form
≡ 0 as a form on all FD-relevant target parents, or output weight 0);
at the FULL level additionally the flipped rows' joint dims are
bit-invariant on all feasible target parents. Then the admissible set
S = {ε₂ : conditions hold} is either empty or a single coset ε₂* ⊕ F₀,
and F₀ is a subgroup. Proof: F₀ is ⊕-closed; if ε₂ ∈ S and f ∈ F₀ then
ε₂⊕f ∈ S (T1 untouched; T2/FD-level image set unchanged since f⊕·
permutes the cube and the target-bit flips are inert; T3 terminal keys
unchanged); conversely if ε₂, ε₂′ ∈ S then ε₂⊕ε₂′ ∈ F₀ (their target
indices differ exactly in the ε₂⊕ε₂′-bits, on which both admissibility
witnesses force dim- and terminal-key equality). ∎ The census verifies
the coset law mechanically for every (pair, π-combo) and reports the
F₀-subgroups. Observed instances: C_III⁰'s dupe-bit F₀ = {000,100,010,110}
(order 4); C_III-like F₀ trivial (singletons, one forced ε₂ per π₂);
origin ν=0: F₀ order 4.

### 2.4 Viable (ε₁,π₂) counts (the census predictions)

For same-table-class pairs the constrained FD paths pin the map; the
viable count is #viable-π₂ × |F₀| × #viable-(ε₁,π₁). Pre-registered:

| Table-class (self-pairs, both levels) | adm count | structure |
|---|---|---|
| C_I, C_I⁰, C_I⁻, C_IIa-int, C_IIa-edge, C_IIb-int, C_IIb-edge, C_IIb-edge0, C_IIb-tilted, tilted-axis | 2 | ε=0, π₂ ∈ {id,(12)} (dupe rows identical) |
| C_III-int, C_III-edge, C_III′-int, C_III′-edge | 6 | all π₂ ∈ S₃, one forced ε₂ each (constrained path ((0,1),(0,0,1))-fixing / ↦(1,1,1)) |
| C_III⁰-int, C_III⁰-edge | 8 | π₂ ∈ {id,(12)} (BLOOM4 pins position 3) × F₀ (4 dupe flips) |
| origin ν≠0 | 12 | (ε₁ ∈ {00,10}) × 6 π₂ × singleton |
| origin ν=0 | 16 | (ε₁ ∈ {00,10}) × 2 π₂ × F₀ (4) |
| U | 4 | (ε₁ ∈ {00,10}) × π₂ ∈ {id,(12)} |
| R | 4 | (ε₁ ∈ {00,01} — u₂ unread!) × π₂ ∈ {id,(12)} |
| ID | 2 | (ε₁ ∈ {00,10}) × π₂ = id |
| C | 4 | (ε₁ ∈ {00,10}) × π₂ ∈ {id,(12)} (masked forms coincide: u₁≡0) — SAME class as U (correction 5) |
| IL, X | 1 | identity only |

Cross-table transports (both levels): C_III-int ↔ C_III′-int: 6
(ε₂=(1,1,0) forced, all π₂); C_III-edge ↔ C_III′-edge: 6; origin+ ↔
origin−: 12 (ε₂=(1,1,0) forced, all π₂, ε₁ ∈ {00,10}). At the FD level
additionally: ALL same-FD-class pairs across strata (mixed wall/interior:
the strata merge), and ALL C_III-class × C_III′-class pairs: 6.
Everything else: ∅.

### 2.5 The ε₁-conjecture (beyond the family) — CONJECTURE

For depth-2 nets: ε₁ with a 1 in position j is admissible only if unit
j's contribution is QDADD-invisible: every level-2 row i with A₂[i,j] ≠ 0
has s_j-flip-invariant joint grades (mechanisms: A₂-column-j = 0 unread;
u_j ≡ 0 constant double-cover; both-sided box-inert forced forms) AND
flip-invariant FD terminal keys (row output-dead or masked form ≡ 0 on
FD parents). Mechanisms PROVED inline (unread: forms equal; constant:
regions and forms coincide; inert+dead: grades (2,None)-equal and the
t-bit absent from output forms). The micro cohort is the designed
boundary: ADMITTED {U (unread), C (constant), ID (inert+dead), R
(unread other unit), origins (constant)} vs REFUSED {IL (inert but
terminal-visible), X (grade-visible though output-dead), all w ≠ 0
family pairs, axis δ≠0 (forced bit)}. General necessity: CONJECTURE.

## 3. Pre-run corrections (probe-forced; recorded honestly)

Seven registration corrections total: six caught BEFORE the run (by the
pre-registration probes — probe_smoke.py round 1: 48 OK/13 MISS;
probe_smoke2.py round 2: 19 OK/6 MISS, all misses diagnosed, machinery
verdicts never in doubt — or by direct recomputation against the
committed grid definition), and ONE caught BY the run's own
key-uniformity check (correction 7, recorded as a post-registration
miss):

1. **Bloom-freedom / forced-coset undercount** (round 1): I predicted
   only π₂ ∈ {id,(12)} viable. In fact ALL SIX π₂ are viable whenever a
   forced ε₂ per π₂ exists (the zero-form blooms are symmetric under any
   signed perm): C_III-like adm = 6 not 2; origins 12/16 not 4/16. The
   corrected law is Thm ε-B (cosets), which is stronger and cleaner.
2. **M-R's ε₁ = (0,1)** (round 1): rows (1,0) do not read u₂ — M-R
   admits the unread-u₂ flip. My micro-boundary analysis had a blind
   spot for the second unit.
3. **Axis-C_IIa/C_IIb fold** (round 1): my designed "second separation
   instance" (axis δ>0 vs GRID C_IIa) does not exist — box-positive u₁
   makes the s₁=1 forms grade-inert, so the axis δ>0 slice is
   table-identical to the GRID interior strata (a fold, §2.1). The
   separation instance is the mixed wall/interior pair.
4. **False "wall automorphism drop"** (round 2): I predicted full-level
   automorphism drops at C_III-edge (2) and C_IIb-tilted (1). Both
   wrong: at wall parents the live forms are mutual negatives ON the
   parent, so the unique full-dim joint sits at the constrained pattern
   itself — no extra pinning; and my tilted-kill tested a coordinate
   ROTATION, not the dupe swap (which fixes (0,0,1)). Corrected law:
   same-table-class ⟹ adm_full = adm_fd.
5. **U/C table-merge** (caught by hand derivation while finalizing the
   run script, before the run): the unread-u₁ net U and the
   constant-u₁ net C have IDENTICAL (dims1, joint-dim, FD-terminal)
   tables — both mechanisms erase u₁ from the masked forms and the
   parent-region difference {x₁≥0}-side vs double-cover is
   dim-invisible. They form ONE table-class (universe: 23 classes, not
   24 — as counted at the time; correction 7 later re-adds one, to
   24 total), with uniform self-transport count 4 (including U↔C via
   ε₁=(1,0)). Theoretically meaningful: the graded table sees the
   ε₁-INVISIBILITY, not the mechanism realizing it.
6. **Stratum member counts, four C_IIa/C_IIb wall strata** (caught by
   recomputing against the exp-013 grid definition WS×DS×NUS before
   the run): my earlier hand enumeration registered 20/8/60/8 for
   C_IIa-int/C_IIa-edge/C_IIb-int/C_IIb-edge; the correct counts are
   **16/12/56/12** (per-w: C_IIa-int 6+6+4, C_IIa-edge 4+4+4,
   C_IIb-int 23+23+10, C_IIb-edge 4+4+4, C_IIb-tilted 3+3+2;
   cross-checked against exp-013's verified per-w class slices
   CIIa 10/10/8 and CIIb 30/30/16). Corrected P-A table:
   100/25/75/16/12/56/12/8/40/12/10/3/30/9 (sum 408 ✓). The stratum
   STRUCTURE predictions are unaffected — only these four member
   counts were mis-enumerated.

Model refinement (NOT a correction — the registered P-F numbers stand,
but the model is now exact, verified against the machinery code):
raw DADD k2-states are ONE PER FEASIBLE LEVEL-1 PATTERN
(levels[0]["trans"]: (key1,s1) ↦ k2 — exp-007), and distinct patterns
share a k2 exactly when their masked-form σ-states coincide as FORMS.
Hence walls add raw states iff their degenerate parents carry
form-distinct masked states (C_III-edge walls retain the x₁−2 term
inside the masked forms even though u₁ ≡ 0 on the wall REGION), while
unread/constant double-covers COLLAPSE pattern states (origins, U, C,
R: raw 2 despite 4 feasible patterns). Own-class raw/fdk2 predictions
added to P-F: origins 2/2; tilted-axis 2/2; UC 2/2; R 2/2; ID 4/4;
IL 4/4; X 4/4.

7. **The C_IIb-edge ν-split (caught BY the first run execution — the
   one POST-registration miss, recorded honestly).** The registered
   stratum map lumped ν=0 with ν<0 at the δ=2|w| wall. The run's
   key-uniformity check (P-H) showed C_IIb-edge splits 9+3: the ν=0
   members' wall parents carry NO-CUT dupe forms (the νs₂u₂-term
   vanishes — the reader-sign-wall zero-form mechanism appearing
   INSIDE a δ-wall), while ν<0 members have live |ν|s₂u₂-cuts
   there. Hand-verified after the catch; corrected map adds the
   stratum **C_IIb-edge0** = {(±1,2,0), (2,4,0)} (3 members; raw 4,
   fdk2 2; census behavior identical to any C_IIb member at both
   levels: fd 2, full-self 2, mixed-separation ∅). Universe: **24
   table-classes** (15 GRID strata). The first execution's output is
   preserved at results/results-run1.json.

Run-code errata (check implementation, not predictions — recorded
honestly; the census data of run 1 was sound): (a) P-D compared the
observed ε₁-set to the predicted set with EQUALITY — vacuously-empty
admissible sets (976 false bads; grid ε₁-hits were 0 even then);
corrected to subset + equality-when-nontrivial. (b) P-A aggregated
multi-group classes by overwrite instead of sum, masking the ν-split;
corrected to per-class sums + groups-per-class == 1.

## 4. Registered predictions

Cohorts: GRID = the exp-013 408-point grid; AXIS = 15 nets; MICRO = 6.
All exact; CPU-only.

- **P-A (table-classes):** GRID yields exactly the 15 strata with member
  counts 100/25/75/16/12/56/9/3/8/40/12/10/3/30/9 — order C_I, C_I⁰,
  C_I⁻, C_IIa-int, C_IIa-edge, C_IIb-int, C_IIb-edge, C_IIb-edge0,
  C_IIb-tilted, C_III-int, C_III-edge, C_III⁰-int, C_III⁰-edge,
  C_III′-int, C_III′-edge (sum 408 — corrections 6–7);
  FD-level grouping reproduces the 8 Thm-1′ classes with counts
  100/25/75/28/76/52/13/39. AXIS: 11 nets fold into the predicted GRID
  strata; origins and (0,2,1) are own classes. MICRO: 5 own classes
  (U and C MERGE — correction 5). Universe: 24 table-classes.
- **P-B (FD-certificate census):** for every ordered pair of the 24
  table-classes: adm_fd nonempty exactly for same-FD-class pairs,
  C_III-class × C_III′-class pairs, and origin+ × origin−, with counts
  per §2.4 (class-uniform: 2 / 4 / 6 / 8 / 12 / 16; cross-class
  complement: 6 and 12; everything else ∅).
- **P-C (FULL-certificate census):** adm_full nonempty exactly for
  same-table-class pairs (counts per §2.4, and SET-equal to adm_fd —
  correction 4) plus the three complement pairs (C_III-int↔C_III′-int: 6,
  C_III-edge↔C_III′-edge: 6, origin+↔origin−: 12). All mixed
  same-FD-class strata pairs: ∅ at FULL level (the separation).
- **P-D (ε₁):** zero ε₁ ≠ 0 among ALL GRID pairs at both levels
  (Thm ε-A); ε₁ ≠ 0 only in {U, R, ID, C, origins} within the universe.
- **P-E (coset law):** for every (pair, ε₁,π₁,π₂): the ε₂-set is ∅ or a
  coset of a subgroup F₀ (mechanical closure check); reported F₀'s match
  §2.3.
- **P-F (raw vs QDADD states):** per-stratum raw k2-state counts
  4/4/4/2/4/2/4/2/2/4/2/4/2/4 (interior/tilted 2, walls 4) and
  FD-reached counts 4/4/4/2/2/2/2/2/2/2/2/2/2/2 (order C_I, C_I⁰, C_I⁻,
  C_IIa-int, C_IIa-edge, C_IIb-int, C_IIb-edge, C_IIb-tilted, C_III-int,
  C_III-edge, C_III⁰-int, C_III⁰-edge, C_III′-int, C_III′-edge);
  own-classes (§3 model refinement): origins 2/2, tilted-axis 2/2,
  UC 2/2, R 2/2, ID 4/4, IL 4/4, X 4/4; and the quotient claim: every
  extra raw state at a wall stratum is reached ONLY from degenerate
  (non-FD) parents (mechanical preimage check).
- **P-G (certificate vs criterion):** mixed wall/interior pairs have
  isomorphic QDADDs (equal FD structures) yet NO full-certificate —
  Prop 2′'s literal all-(s,t) hypothesis is SUFFICIENT NOT NECESSARY;
  the FD-certificate is sound, and COMPLETE within this universe
  (adm_fd ≠ ∅ ⟺ QDADD-iso among the cohorts).
- **P-H (reduction soundness):** the class-level census is complete
  because the transport conditions read only (dims1, all-joint dims,
  FD-terminal) tables: the run verifies every member's table equals its
  class representative's (the grouping itself).

## 5. Planned record updates (post-run, honest)

M005: Thm ε-A + Thm ε-B (coset law) + the stratum map (Thm 1′
refinement: the FULL-certificate classes) + Prop 2″-FD (the FD
certificate: sound, complete within the censused universe) + the
separation corollary + the raw-state wall remark + the ε₁-conjecture
with mechanisms. STATE finding 19; cycles session 8; map.md. A critic
agent audits exp-015's registration + results after the run (standing
protocol, knowledge/CRITIC-PROTOCOL.md).

Cost estimate: 429 deep_path_data builds (~15 s) + 24² ordered
class-pairs × ≤384 (ε,π)-combos × 2 levels (small) — well under 2 min.
