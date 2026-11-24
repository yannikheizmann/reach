# B2m — answers

**1. FD parents / masked forms.** u1 = x1-3 lies in [-5,-1] < 0 on all of B, so s1 = 0 is forced (P(1,0), P(1,1) empty); both s2 = 0 and s2 = 1 are viable. FD (2D) parents: P(0,0) = {x in B : x2 < 0}, P(0,1) = {x in B : x2 >= 0}. Masked forms: m1 = m2 = s1*u1 ≡ 0 at both parents; m3 = s2*u2, i.e. m3 ≡ 0 at P(0,0) and m3 = x2 at P(0,1).

**2. FD joints.** At P(0,0): all m_i ≡ 0, so each 0-side {m_i < 0} is empty → only t = (1,1,1) is FD (joint = P(0,0)). At P(0,1): m1 = m2 ≡ 0 force t1 = t2 = 1; m3 = x2 >= 0 on the parent forces t3 = 1 → only t = (1,1,1) is FD (joint = P(0,1)). FD set at each parent: {111}; total FD joints = 2. Output forms: 0 at P(0,0), x2 at P(0,1) — matching f = sigma(x2) on B.

**3. Flips.** Each FD set is the singleton {111}; t XOR g (g ≠ 000) sets some t_i = 0 on an identically-zero form, so the flipped joint is empty.
- g = 100 (111 → 011): FD set preserved? **No.** Output form (t1-t2)*sigma(m1) + t3*sigma(m3) the same? **Yes, vacuously** (sigma(m1) ≡ 0 kills the (t1-t2) term; t3 untouched) — but the target cell is empty.
- g = 010 (111 → 101): FD set preserved? **No.** Form the same? **Yes, vacuously** (same reason).
- g = 110 (111 → 001): FD set preserved? **No.** Form the same? **Yes, vacuously** (same reason).

**4. Claim.** **No — not consistent.** At every FD parent the dupe forms vanish (m1 = m2 ≡ 0 because s1 = 0), so each FD parent has exactly one FD joint (t = 111), not four: nonzero flips keep the form expression inert but send FD joints to the empty set, so the four-element group does not act on the FD parents' joints at all. The flip factor is 1, not 4: the count is 2 = 2 x 1, not 8 = 2 x 4.
