"""S6b: is the irrational-ED3 case VACUOUS in-family?

For [2,2,2,1] identity-W1 nets, moving difference lines have
A = d0 * r0|s, B = d1 * w1 * r1|s with r0|s in {(0,0),(a,0),(0,b),(a,b)}
and r1|s in {(0,0),(c,0),(0,d),(c,d)}.  For every same-class moving
pair over a large integer box, check: qa == 0 (linear/parallel) or
disc is a perfect square (rational roots).  Any non-square positive
disc would falsify the vacuity claim.
"""
import math
from fractions import Fraction as F
from itertools import product

bad = 0
checked = 0
sq = 0
lin = 0
neg = 0
for a, b, c, d in product(range(-4, 5), repeat=4):
    if 0 in (a, b, c, d):
        continue
    r0s = {(0, 0): (0, 0), (1, 0): (a, 0), (0, 1): (0, b), (1, 1): (a, b)}
    r1s = {(0, 0): (0, 0), (1, 0): (c, 0), (0, 1): (0, d), (1, 1): (c, d)}
    for u in (-2, -1, 1, 2, 3):
        for cls in ("f", "P", "Q"):
            if cls == "P" and u < 0:
                continue
            if cls == "Q" and u > 0:
                continue
            w1 = u if cls != "Q" else -u
            lines = []
            for s in [(1, 0), (0, 1), (1, 1)]:
                for d0, d1 in ((1, -1), (1, 1)):
                    A = (d0 * r0s[s][0], d0 * r0s[s][1])
                    B = (d1 * w1 * r1s[s][0], d1 * w1 * r1s[s][1])
                    if A == (0, 0):
                        continue
                    lines.append((A, B))
            for i in range(len(lines)):
                for j in range(i + 1, len(lines)):
                    (A1, B1), (A2, B2) = lines[i], lines[j]
                    qa = A1[0] * A2[1] - A1[1] * A2[0]
                    qb = A1[0] * B2[1] + B1[0] * A2[1] - \
                        A1[1] * B2[0] - B1[1] * A2[0]
                    qc = B1[0] * B2[1] - B1[1] * B2[0]
                    checked += 1
                    if qa == 0:
                        lin += 1
                        continue
                    disc = qb * qb - 4 * qa * qc
                    if disc < 0:
                        neg += 1
                        continue
                    nd = math.isqrt(disc.numerator)
                    dd = math.isqrt(disc.denominator)
                    if nd * nd == disc.numerator and \
                            dd * dd == disc.denominator:
                        sq += 1
                    else:
                        bad += 1
                        if bad < 5:
                            print("NON-SQUARE:", a, b, c, d, u, cls,
                                  qa, qb, qc, disc)
print(f"pairs checked={checked}  linear(det==0)={lin}  disc<0={neg} "
      f"square-disc={sq}  NON-SQUARE={bad}")
