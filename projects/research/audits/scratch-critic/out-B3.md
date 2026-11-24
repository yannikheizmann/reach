# OUT-B3 — mechanical check: two nets' wall joint tables (chunk-B3)

Independent verification, no prior context. All arithmetic is exact (integer-valued forms on B = [-2,2]^2). Written as a single final write covering Steps 1–6.

## Conventions used (forced by the chunk's SETUP + STEP 1)

- Net N(w, delta; nu), architecture [2,2,3,1]: level-1 forms u1 = w·x1 + delta, u2 = x2; level-2 rows (1,-nu), (1,-nu), (0,1) with biases 0; output (1,-1,1), output bias 0.
  (Note: the two "dupe" neurons cancel in the output, so the computed function is sigma(u2) = max(x2,0) for every (w,delta,nu). The audit object is the system of FORMS, not the function.)
- CLOSED sign convention, operational reading (the only reading consistent with STEP 1's required facts, since u1 = x1+2 >= 0 on all of B, so a strict "0-side" would be empty rather than the line {x1=-2}): the bit=1 side of a form v is {v >= 0} and the bit=0 side is {v <= 0}; the wall {v = 0} lies in both sides. Hence
  P(s) = side_{s1}(u1) ∩ side_{s2}(u2),  side_1(v) = {v >= 0}, side_0(v) = {v <= 0}.
- Masked level-2 forms at parent s: m1(s) = m2(s) = s1·u1 - nu·s2·u2, m3(s) = s2·u2.
- Joint (s,t), t ∈ {0,1}^3: region(s,t) = P(s) ∩ side_{t1}(m1(s)) ∩ side_{t2}(m2(s)) ∩ side_{t3}(m3(s)); dim ∈ {None (empty), 0, 1, 2}.

## STEP 1 — P = N(1,2;0): parent regions P(s) and dimensions

u1 = 1·x1 + 2 = x1 + 2; u2 = x2. On B = [-2,2]^2: u1 >= 0 ⟺ x1 >= -2 (all of B); u1 <= 0 ⟺ x1 = -2. u2 >= 0 ⟺ x2 >= 0; u2 <= 0 ⟺ x2 <= 0.

- P(1,1) = {x ∈ B: x1 >= -2, x2 >= 0} = [-2,2]×[0,2]  → dim 2
- P(1,0) = {x ∈ B: x1 >= -2, x2 <= 0} = [-2,2]×[-2,0] → dim 2
- P(0,1) = {x ∈ B: x1 <= -2, x2 >= 0} = {(-2, x2): 0 <= x2 <= 2} → dim 1
- P(0,0) = {x ∈ B: x1 <= -2, x2 <= 0} = {(-2, x2): -2 <= x2 <= 0} → dim 1

CONFIRMED: the s1=1 parents are 2-dimensional; the s1=0 parents are the line {x1 = -2} split by the sign of x2, each 1-dimensional.

## STEP 2 — Q = N(1,2;-1): parent regions

nu enters only the level-2 rows (1,-nu) = (1,1); the level-1 forms are still u1 = x1+2, u2 = x2. Therefore the four parent regions and their dimensions are literally identical to STEP 1:

P(1,1), P(1,0): dim 2;  P(0,1), P(0,0): dim 1 (the two halves of the line {x1 = -2}).

CONFIRMED: same parent dimensions.

## STEP 3 — P (nu=0), parent s = (0,1)

Parent region R = P(0,1) = {(-2, x2): 0 <= x2 <= 2} (a segment; dim 1).

Masked forms at s = (0,1), nu = 0, computed explicitly:
- m1 = m2 = s1·u1 - nu·s2·u2 = 0·(x1+2) - 0·1·x2 = 0 - 0 = 0 — the ZERO form (coefficients 0·u1 + 0·u2); it evaluates to 0 on all of B, hence identically 0 on R.
- m3 = s2·u2 = 1·x2 = x2.

Values on R: m1 = m2 = 0; m3 = x2 ∈ [0,2].

Side analysis: since m1 = m2 ≡ 0, both sides {m_i >= 0} and {m_i <= 0} hold at every point — the bits t1, t2 impose NO constraint. For m3 = x2: t3=1 side is {x2 >= 0} = all of R; t3=0 side is {x2 <= 0} ∩ R = {x2 = 0} = the single point {(-2, 0)}.

The 8 values dim((0,1), t) for P:

| t = (t1,t2,t3) | region of (s,t)        | dim |
|---------------|------------------------|-----|
| (0,0,0)       | {(-2,0)}               | 0   |
| (0,0,1)       | R (whole segment)      | 1   |
| (0,1,0)       | {(-2,0)}               | 0   |
| (0,1,1)       | R                      | 1   |
| (1,0,0)       | {(-2,0)}               | 0   |
| (1,0,1)       | R                      | 1   |
| (1,1,0)       | {(-2,0)}               | 0   |
| (1,1,1)       | R                      | 1   |

Rule: dim = 1 iff t3 = 1, otherwise 0. No slot is empty (None never occurs); dims ∈ {0,1} only, since the parent itself is 1-dimensional.

## STEP 4 — Q (nu=-1), parent s = (0,1)

Same parent region R = {(-2, x2): 0 <= x2 <= 2}.

Masked forms at s = (0,1), nu = -1, computed explicitly:
- m1 = m2 = 0·u1 - (-1)·1·u2 = 0 + u2 = x2 — a NONZERO form (coefficients 0·u1 + 1·u2); restricted to R it equals x2, which is not identically 0 on R (it vanishes on R only at x2 = 0).
- m3 = s2·u2 = x2 (carries no nu — identical to P's m3).

Values on R: m1 = m2 = m3 = x2 ∈ [0,2].

Side analysis: for each i, the t_i = 1 side is {x2 >= 0} = all of R; the t_i = 0 side is {x2 <= 0} ∩ R = {(-2, 0)}.

The 8 values dim((0,1), t) for Q:

| t = (t1,t2,t3) | region of (s,t)        | dim |
|---------------|------------------------|-----|
| (0,0,0)       | {(-2,0)}               | 0   |
| (0,0,1)       | {(-2,0)}               | 0   |
| (0,1,0)       | {(-2,0)}               | 0   |
| (0,1,1)       | {(-2,0)}               | 0   |
| (1,0,0)       | {(-2,0)}               | 0   |
| (1,0,1)       | {(-2,0)}               | 0   |
| (1,1,0)       | {(-2,0)}               | 0   |
| (1,1,1)       | R (whole segment)      | 1   |

Rule: dim = 1 iff t = (1,1,1), otherwise 0. Again no empty slots.

## STEP 5 — Comparison of the two tables

| t = (t1,t2,t3) | P (nu=0) | Q (nu=-1) | differ? |
|---------------|----------|-----------|---------|
| (0,0,0)       | 0        | 0         | same    |
| (0,0,1)       | 1        | 0         | DIFFER  |
| (0,1,0)       | 0        | 0         | same    |
| (0,1,1)       | 1        | 0         | DIFFER  |
| (1,0,0)       | 0        | 0         | same    |
| (1,0,1)       | 1        | 0         | DIFFER  |
| (1,1,0)       | 0        | 0         | same    |
| (1,1,1)       | 1        | 1         | same    |

Differing slots: exactly t = (0,0,1), (0,1,1), (1,0,1) — precisely the slots with t3 = 1 and (t1,t2) ≠ (1,1). There, P gives dim 1 (the dupe bits are vacuous, so the t3=1 side is the full segment), while Q gives dim 0 (a zero dupe bit forces the endpoint (-2,0)).

Why the difference is exactly the dupe pair: the only difference between the two nets' masked forms at this parent is m1 = m2. For P they are the zero form 0·u1 + 0·u2 (both t-sides trivially everything ⇒ dupe bits vacuous); for Q they are 0·u1 + 1·u2 = x2 (its 0-side is a single point). The third form m3 = x2 is the same in both nets, so the t3 behavior is identical, and the u1-coefficient s1 = 0 kills the u1 term in both nets, so no u1 contribution can intervene.

On the chunk's note ("a form can evaluate to 0 everywhere ON the parent region while being a nonzero form"): correct, and it matters here. Example inside this very net: u1 = x1 + 2 is a nonzero form but evaluates to 0 everywhere on R = {x1 = -2}. So "the dupe form is formally nonzero" would NOT by itself force different tables — the restriction to the parent must be checked. The check: Q's dupe form restricts to x2 on R, which is NOT identically 0 on R (zero set on R = the single point (-2,0)); P's dupe form is the zero form (0 on all of B). The restrictions to R genuinely differ, hence the tables genuinely differ. The note rules out the fallacious shortcut in both directions.

## STEP 6 — VERDICT

CONFIRMED.

1. The two nets have DIFFERENT wall-joint tables at the (0,1)-parent: exactly 3 of the 8 t-slots differ — (0,0,1), (0,1,1), (1,0,1) — with dim 1 under nu = 0 versus dim 0 under nu = -1. The other 5 slots agree (dim 0 at (0,0,0), (0,1,0), (1,0,0), (1,1,0); dim 1 at (1,1,1)). No slot is empty in either table.
2. The difference is caused exactly by the vanishing/nonvanishing of the term -nu·s2·u2 in the masked dupe forms m1 = m2 = s1·u1 - nu·s2·u2 at s = (0,1) (where s1 = 0 kills the u1 term): nu = 0 gives term ≡ 0, so m1 = m2 are the zero form and the dupe bits are vacuous (both sides = everything); nu = -1 gives term = +u2 = x2, a nonzero form that does not vanish on the parent, whose 0-side collapses the region to the endpoint (-2,0). The nu-free form m3 = s2·u2 = x2 behaves identically in both nets, so nothing else contributes to the difference.
3. Hence P = N(1,2;0) and Q = N(1,2;-1) belong to different table-classes, consistent with the erratum's split of the family by the nu-term. (The specific "9 members / 3 members" headcount across the full family grid is consistent with this confirmed mechanism but is not independently verifiable from the data in this chunk, which specifies only the two representative nets.)
