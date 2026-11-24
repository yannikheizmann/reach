#!/usr/bin/env python3
"""H050-P1 followup EXPLORATORY scratch (2026-11-23; §20-labeled:
informs hypotheses, books nothing): the wall-arrival curve of arm R
on bump-1/128 (D=384) under its frozen cap. Question: at what
budget do the 6 true walls become soundly LOCATABLE (pinned-
adjacent slope changes), versus the 262,144-query cap at which
69.4% of gaps are pinned? Uses the landed probe's own Learner
(only (query, answer) + lattice; no truth-peeking; walls counted
only from pinned affines)."""
import random
import sys
import time
from fractions import Fraction as F

sys.path.insert(0, ".")
import h050p1_probe as P

name, oracle, D = P.UNIVERSE[4]  # bump-1/128
assert name == "bump-1/128"
cands = P.candidates(D)
L = P.Learner(oracle, cands)
rng = random.Random(P.R_SEED)
K = P.R_GRID
CKPT = 1 << 13  # every 8,192 draws

t0 = time.time()
rows = []
while L.n_queries < P.CAP_R:
    for _ in range(CKPT):
        if L.n_queries >= P.CAP_R:
            break
        k = rng.randint(-2 * K, 2 * K)
        L.query(F(k, K))
    walls = L.observed_walls()
    true_set = set(P.TRUE_WALLS[name])
    rows.append((L.n_queries, L.n_pinned, L.G, len(walls),
                 sum(1 for w in walls if w in true_set)))
    print(f"draws={rows[-1][0]:>7} pinned={rows[-1][1]:>6}/{L.G} "
          f"({100*rows[-1][1]/L.G:5.1f}%)  walls_located={rows[-1][2] and rows[-1][3]}"
          f"  ({rows[-1][3]}, true among them: {rows[-1][4]})  "
          f"[{time.time()-t0:6.1f}s]", flush=True)

print("\nfirst-checkpoint with all 6 true walls:",
      next((q for (q, p, g, w, t) in rows if w >= 6), "never"),
      flush=True)
