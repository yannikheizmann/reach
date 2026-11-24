#!/usr/bin/env python3
"""ADVERSARIAL check of the resolution's arithmetic citations
(exact fractions)."""
from fractions import Fraction as F

checks = [
    ("rand23 r1: d2_min = 5/72 > 1/16 (misses the quarter-ball)",
     F(5, 72) > F(1, 16)),
    ("rand23 r2: d2_min = 13/576 < 1/16 (does localize)",
     F(13, 576) < F(1, 16)),
    ("rand15: 25/1296 == 50/2592", F(25, 1296) == F(50, 2592)),
    ("rand15: 50/2592 > 5/2592 (rung2 strictly smaller)",
     F(50, 2592) > F(5, 2592)),
    ("rand15: factor is EXACTLY 10",
     F(25, 1296) / F(5, 2592) == 10),
    ("rand23 cross-rung: 5/72 > 13/576 (rung2 strictly smaller)",
     F(5, 72) > F(13, 576)),
    ("bonus rand03: 1/72 == 8/576 > 5/576",
     F(1, 72) == F(8, 576) and F(8, 576) > F(5, 576)),
]
allok = True
for (desc, ok) in checks:
    print(f"{'PASS' if ok else 'FAIL'}: {desc}")
    allok = allok and ok
print("arithmetic citations:", "ALL CONFIRMED" if allok else "BROKEN")
