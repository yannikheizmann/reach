# B2m2 — answers

**1. Nonempty 2-dim parents.** u1 = x1-3 ∈ [-5,-1] < 0 on B, so any s with s1=1 is empty.
Viable parents: s=(0,0) → [-2,2]×[-2,0); s=(0,1) → [-2,2]×[0,2]. Both dim 2.
Masked forms: at (0,0): m1=m2=m3 ≡ 0; at (0,1): m1=m2 ≡ 0, m3 = x2.

**2. FD t's (dim(s,t)=2).**
- (0,0): m1=m2=m3 ≡ 0, so every t-slot is the full parent → ALL 8 t ∈ {0,1}^3 are FD. Verified.
- (0,1): m1=m2 ≡ 0; m3 = x2 with P = [-2,2]×[0,2]. {m3≥0} = P (full dim); {m3≤0}∩P = {x2=0},
  a line (dim 1). FD t's = exactly {001, 011, 101, 111} (t3=1). Verified.

**3. g ∈ {100,010,110}.**
- Maps FD set to itself? (0,0): Yes, all g (whole {0,1}^3 closed under XOR).
  (0,1): Yes, all g — g3=0 keeps t3=1, e.g. 001⊕100=101, 011⊕110=101; all images in {001,011,101,111}.
- Output form (t1−t2)·σ(m1) + t3·σ(m3) changes? No, never.
  At (0,0): σ(m1)=σ(0)=0 and σ(m3)=0 → form ≡ 0 for every t.
  At (0,1): σ(m1)=0, σ(m3)=σ(x2)=x2 on P → form = t3·x2 = x2 on FD (t3=1); g3=0 leaves t3
  (hence the form) unchanged.

**4. Claim consistent? Yes.** The group {000,100,010,110} (flips of the two dupe units, whose
masked forms vanish identically on all FD parents) preserves both FD joint sets and both
output forms — an inert action, exactly as verified in steps 2–3. The viable π2 are the
identity and the dupe swap 1↔2: any permutation moving unit 3 would move the t3=1 FD
constraint at (0,1) off slot 3, while the swap is inert since σ(m1)=0 kills the (t1−t2)
term. So 2 viable π2 × 4 inert flips = 8 self-transports. Consistent.
