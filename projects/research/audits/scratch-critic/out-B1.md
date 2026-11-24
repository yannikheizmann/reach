# OUT-B1 — independent hand re-derivation: mirror-pair T1/T2 mechanics

Pair under test (ordered): **A = N(1, −3, 1)**, **B = N(−1, 3, 1)**; box **B = [−2, 2]²**; nu = 1 for both.
All arithmetic below is exact (integer endpoints, threshold 0); no repository lookups were used.

Level-1 affine forms:

- A: u1 = x1 − 3, u2 = x2
- B: u1 = −x1 + 3, u2 = x2

So u1_B = −u1_A (a genuine mirror pair). Key global facts on the box (x1 ∈ [−2, 2]):

- A: u1 = x1 − 3 ∈ [−5, −1] — **strictly negative everywhere** on the box.
- B: u1 = 3 − x1 ∈ [1, 5] — **strictly positive everywhere** on the box.

Hence the u1-sign never sits on the boundary inside the box for either net: every parent pattern is either full-dimensional or empty; there are no degenerate (0- or 1-dim) parents, and "u1 ≥ 0" is vacuous-but-satisfied for B while infeasible for A (and symmetrically for "u1 ≤ 0").

Masked level-2 forms (nu = 1): m1(s) = m2(s) = s1·u1 − s2·u2, m3(s) = s2·u2.

---

## 1. dims1 for all four patterns (regions shown)

**A** (u1 < 0 on the box ⇒ "u1 ≥ 0" infeasible, "u1 ≤ 0" vacuous):

| s | region P_A(s) | dims1_A |
|---|---|---|
| (0,0) | {u1 ≤ 0} ∩ {x2 ≤ 0} = [−2,2] × [−2,0] | 2 |
| (0,1) | {u1 ≤ 0} ∩ {x2 ≥ 0} = [−2,2] × [0,2] | 2 |
| (1,0) | {x1 ≥ 3} ∩ box = ∅ | None |
| (1,1) | ∅ | None |

**B** (u1 > 0 on the box ⇒ "u1 ≤ 0" infeasible, "u1 ≥ 0" vacuous):

| s | region P_B(s) | dims1_B |
|---|---|---|
| (1,0) | {u1 ≥ 0} ∩ {x2 ≤ 0} = [−2,2] × [−2,0] | 2 |
| (1,1) | {u1 ≥ 0} ∩ {x2 ≥ 0} = [−2,2] × [0,2] | 2 |
| (0,0) | {x1 ≥ 3} ∩ box = ∅ | None |
| (0,1) | ∅ | None |

Summary: **A is live exactly on {s : s1 = 0}, B exactly on {s : s1 = 1}**, each live parent being 2-dimensional; the complementary parents are empty (None).

---

## 2. All (ε1, π1) with ε1 ≠ (0,0) tested against T1 for the ordered pair (A, B)

T1 requires dims1_A(s) = dims1_B(π1(ε1 ⊕ s)) for all four s. With π1 = id the map is s ↦ ε1 ⊕ s; with π1 = swap it is s ↦ (ε1_2 ⊕ s2, ε1_1 ⊕ s1).

| (ε1, π1) | images of s = (0,0), (0,1), (1,0), (1,1) | verdict |
|---|---|---|
| **((1,0), id)** | (1,0), (1,1), (0,0), (0,1) | **PASS** (2,2,None,None ↔ 2,2,None,None) |
| **((1,1), id)** | (1,1), (1,0), (0,1), (0,0) | **PASS** (2,2,None,None ↔ 2,2,None,None) |
| ((0,1), id) | (0,1), (0,0), (1,1), (1,0) | FAIL: (0,0) ↦ (0,1): 2 vs None |
| ((1,0), swap) | (0,1), (0,0), (1,1), (1,0) | FAIL: (0,0) ↦ (0,1): 2 vs None |
| ((0,1), swap) | (1,0), (1,1), (0,0), (0,1) | FAIL: (0,1) ↦ (0,0): 2 vs None |
| ((1,1), swap) | (1,1), (1,0), (0,1), (0,0) | FAIL: (0,1) ↦ (0,1): 2 vs None |

(For completeness: ε1 = (0,0) fails too, with both π1 = id and π1 = swap — A(0,0) = 2 vs B(0,0) = None — but those are excluded by ε1 ≠ 0.)

**Answer:** exactly two transports pass T1: **((1,0), id)** and **((1,1), id)**.

**Pattern of pass/fail:** T1 passes **iff π1 = id and ε1 flips the first (u1) bit**; the second (u2) bit may be flipped or not.
Why: A's live parents are {s1 = 0} and B's are {s1 = 1}, so the transport must send bit 1 of the label 0 → 1, forcing ε1_1 = 1 with π1 = id. Bit 2 is free because dims1_B(1,0) = dims1_B(1,1) = 2 (both live parents of B carry the same dimension), so ε1_2 ∈ {0,1} both work. Any coordinate swap fails: then the first output bit is ε1_2 ⊕ s2, which takes both values 0 and 1 as s2 ranges over A's two live parents, so at least one live parent of A lands on a dead (s'1 = 0) parent of B, giving 2 vs None.

---

## 3. Joint-dim tables at the mapped blocks of the transport ((1,0), id): A's parent (0,0) ↦ B's parent (1,0)

### 3a. A at parent s = (0,0)

P_A(0,0) = [−2,2] × [−2,0], dim 2. Masked forms at s = (0,0) (s1 = s2 = 0, nu = 1):

- m1 = m2 = 0·u1 − 1·0·u2 ≡ **0**
- m3 = 0·u2 ≡ **0**

All three masked forms vanish identically, so each sign constraint ("0 ≥ 0" for t_i = 1, "0 ≤ 0" for t_i = 0) holds on all of P. The joint region equals P_A(0,0) for **every** t ∈ {0,1}³:

| t | (0,0,0) | (0,0,1) | (0,1,0) | (0,1,1) | (1,0,0) | (1,0,1) | (1,1,0) | (1,1,1) |
|---|---|---|---|---|---|---|---|---|
| dim_A((0,0), t) | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |

Multiset of table entries: **{2 × 8}**. (This block is u1-free — and in fact u2-free too: no masked form carries any level-1 coordinate.)

### 3b. B at parent s' = (1,0)

P_B(1,0) = [−2,2] × [−2,0], dim 2 — geometrically the *same* region as P_A(0,0). Masked forms at s' = (1,0) (s'1 = 1, s'2 = 0):

- m1 = m2 = 1·u1 − 1·0·u2 = u1 = 3 − x1
- m3 = 0·u2 ≡ 0

On the box, m1 = m2 = 3 − x1 ∈ [1, 5] > 0 **strictly** (forced positive, never ≤ 0); m3 ≡ 0 is free. Therefore:

- t1 = 1: m1 ≥ 0 always true; t1 = 0: m1 ≤ 0 **never** true ⇒ joint empty.
- t2 = 1: always true; t2 = 0: never true ⇒ joint empty.
- t3: both "0 ≥ 0" and "0 ≤ 0" hold ⇒ no restriction.

| t | (0,0,0) | (0,0,1) | (0,1,0) | (0,1,1) | (1,0,0) | (1,0,1) | (1,1,0) | (1,1,1) |
|---|---|---|---|---|---|---|---|---|
| dim_B((1,0), t) | None | None | None | None | None | None | 2 | 2 |

Multiset of table entries: **{2, 2, None × 6}**. (This block carries u1 in its live forms m1 = m2; the lone dead form m3 ≡ 0 fills the remaining slots.)

### 3c. Can ANY (ε2, π2) make T2 hold at these mapped blocks?

**No — for all 48 combinations (ε2 ∈ {0,1}³, π2 ∈ S3), T2 fails at these blocks.**

Reason: the T2 slot-matching map t ↦ π2(ε2 ⊕ t) is a composition of bitwise flips and a coordinate permutation — a bijection of the 8 vertices of {0,1}³ (a cube isometry), whatever ε2 and π2 are. T2 at these blocks demands

dim_A((0,0), t) = dim_B((1,0), π2(ε2 ⊕ t)) for all 8 t.

The left side is 2 for all 8 t. As t runs over all 8 vertices, the bijection's images cover all 8 B-slots exactly once, and dim_B is 2 on only 2 of those slots (t'1 = t'2 = 1) and None on the other 6. Hence exactly 6 values of t give 2 ≠ None: T2 fails. Equivalently, a bijection must preserve the multiset of table entries, and

{2, 2, 2, 2, 2, 2, 2, 2} ≠ {2, 2, None, None, None, None, None, None}.

No cube isometry can align the two tables. ∎

### 3d. Secondary checks (needed to justify "killed only at T2" in full)

The pair is killed at T2 only if T2 fails for **every** T1-passing transport and every (ε2, π2). Both remaining live-block comparisons fail as well:

- **Sibling blocks under ((1,0), id): A(0,1) ↦ B(1,1).**
  A(0,1): P = [−2,2] × [0,2]; m1 = m2 = −u2 = −x2 ∈ [−2, 0] (≤ 0, = 0 iff x2 = 0), m3 = u2 = x2 ≥ 0 (= 0 iff x2 = 0). Any "wrong-side" constraint (t1 = 1, t2 = 1, or t3 = 0) collapses the region to the segment [−2,2] × {0}, dim 1. Table: t = (0,0,1) → 2; the other seven t → 1. Multiset {2, 1 × 7}.
  B(1,1): P = [−2,2] × [0,2]; m1 = m2 = u1 − u2 = 3 − x1 − x2 ∈ [−1, 5] (sign varies; zero line x1 + x2 = 3 cuts P along the segment (1,2)–(2,1)), m3 = x2 ≥ 0 (= 0 iff x2 = 0). Table: (1,1,1) → 2, (0,0,1) → 2, (1,1,0) → 1, (1,0,1) → 1, (0,1,1) → 1, (1,0,0) → None, (0,1,0) → None, (0,0,0) → None. Multiset {2, 2, 1, 1, 1, None, None, None}.
  {2, 1×7} ≠ {2,2,1,1,1,None,None,None} ⇒ T2 fails here too, for all 48 (ε2, π2).
- **Other T1-passing transport ((1,1), id):** A(0,0) ↦ B(1,1): {2×8} vs {2,2,1,1,1,None,None,None} ⇒ fails; A(0,1) ↦ B(1,0): {2,1×7} vs {2,2,None×6} ⇒ fails.

So: T1 is passable (two transports), and every T1-passing transport is killed at T2 for every (ε2, π2).

---

## 4. VERDICT on the published claim

Claim: *"Mirror pairs like this one pass T1 with eps1=(1,0) (the live parent sides are swapped) and are killed only at T2, because the u1-free block tables (all-zero masked forms -> every t-slot full-dim) cannot match the u1-carrying block tables (forced-positive live forms -> most t-slots empty or degenerate) under any cube isometry."*

Component-by-component, for A = N(1,−3,1), B = N(−1,3,1):

1. **"pass T1 with eps1=(1,0)"** — **CORRECT.** ((1,0), id) passes T1 (Section 2). Minor unstated nuances, neither of which falsifies the claim: π1 must be the identity (the swap fails), and ε1 = (1,1) with π1 = id passes as well.
2. **"(the live parent sides are swapped)"** — **CORRECT.** A is live on the u1 ≤ 0 side (s1 = 0) because u1_A = x1 − 3 ∈ [−5,−1] < 0 on the box; B is live on the u1 ≥ 0 side (s1 = 1) because u1_B = 3 − x1 ∈ [1,5] > 0. Flipping bit 1 swaps live↔live and dead↔dead exactly.
3. **"killed only at T2"** — **CORRECT.** Exactly two transports pass T1, and for each of them T2 fails (for all 48 (ε2, π2)), already at the first live block comparison (Sections 3c–3d). The pair survives T1 and is always killed at T2.
4. **"because the u1-free block tables (all-zero masked forms -> every t-slot full-dim) cannot match the u1-carrying block tables (forced-positive live forms -> most t-slots empty or degenerate) under any cube isometry"** — **CORRECT**, both as to the objects and as to the mechanism. A's (0,0) block is u1-free (indeed all-zero: m1 = m2 = m3 ≡ 0), so all 8 t-slots are full-dim (2). B's (1,0) block carries u1 (m1 = m2 = u1 = 3 − x1 ∈ [1,5], forced positive; m3 ≡ 0), so the 6 slots with t1 = 0 or t2 = 0 are empty (None) — i.e., most (6/8) slots empty. The matching map t ↦ π2(ε2 ⊕ t) is a cube isometry, i.e., a bijection of the 8 slots, hence preserves the multiset of dims; {2×8} ≠ {2×2, None×6}, so no isometry matches. (Pedantic nitpick, not an error: in this specific block pair the non-full slots are empty, not degenerate — the disjunction "empty or degenerate" is harmless here; degenerate (dim-1) slots do occur in the sibling blocks A(0,1)/B(1,1).)

**Remark (context only):** both networks compute the identical function on the box: for A, σ(u1) ≡ 0 there; for B, the level-2 rows 1 and 2 are identical so σ(v1) − σ(v2) ≡ 0; either way the output is σ(σ(u2)) = σ(x2) = ReLU(x2). They are functionally indistinguishable on B yet separated by the signature checks — and separated exactly at T2, as the claim states.

**VERDICT: The published claim is CORRECT for this pair.**
