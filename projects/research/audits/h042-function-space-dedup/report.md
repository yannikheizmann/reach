# P-D42 report — the function-space dedup census

Universe: 36 ORIG-trained + 9 ORIG-random + 36 FRESH (0 attrition) = 81 nets.
Stage 2: 3240 of 3240 universe pairs tested (fallback=False; per-pair 0.779 ms, projected full 2.5 s).

Const class: 31 functional / 31 structural (frozen-14 pin ok=True; excess=[]; split disagreements=[]).
Const values (trivial dedup):
  -3843/4096: 1 net(s)
  125/256: 4 net(s)
  31/32: 9 net(s)
  63/64: 7 net(s)
  83/256: 9 net(s)
  9/32: 1 net(s)

Canonical keys (nonconst): 50 distinct; key collisions 0 (X-violations 0).
Gauge-canonicality datum (AMENDMENT-1): [['bump-a0-s1', False], ['bump-a1-s0', False], ['bump-a1-s1', False]]
Box-function zero pairs: 99 total = 99 trivial (const-class) + 0 FINDS (nonconst); under-complete (zero sup, different keys): 0.

Per-arch (n / func-const / zero-pair touches):
  [2, 2, 3, 1] (hidden INCREASING): 27 / 8 / 46
  [2, 3, 2, 1] (hidden non-increasing): 27 / 11 / 77
  [2, 4, 2, 1] (hidden non-increasing): 27 / 12 / 75

VERDICT: K-D42 — zero nonconstant cross-seed collisions: the Phuong–Lampert predicted null confirmed at toy scale with the exact bounded-box instrument; trivial const-class dedup reported above; no zoo-storage extrapolation beyond this corpus.
