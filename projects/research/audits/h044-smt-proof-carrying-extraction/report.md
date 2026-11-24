# P-C44 report — SMT proof-carrying extraction (H044)

- nu-1|-7|-2: t_R 17ms, t_SMT 81ms, walls 1 (stored 1), cells 2 (queries 4), patterns 1 realized + 31 UNSAT-proven (38071 proof chars), keys 2, agree=True
- nu-1|-7|-1: t_R 13ms, t_SMT 77ms, walls 1 (stored 1), cells 2 (queries 4), patterns 1 realized + 31 UNSAT-proven (37561 proof chars), keys 2, agree=True
- nu-1|-7|-1/2: t_R 17ms, t_SMT 78ms, walls 1 (stored 1), cells 2 (queries 4), patterns 1 realized + 31 UNSAT-proven (38647 proof chars), keys 2, agree=True
- nu-1|-7|0: t_R 12ms, t_SMT 78ms, walls 1 (stored 1), cells 2 (queries 4), patterns 0 realized + 32 UNSAT-proven (41672 proof chars), keys 2, agree=True
- tr-bump-a0-s0: t_R 93ms, t_SMT 1476ms, walls 0 (stored 0), cells 48 (queries 352), patterns 4 realized + 28 UNSAT-proven (136492 proof chars), keys 1, agree=True
- tr-bump-a1-s0: t_R 36694ms, t_SMT 3311ms, walls 10 (stored 10), cells 70 (queries 776), patterns 16 realized + 16 UNSAT-proven (75129 proof chars), keys 42, agree=True
- tr-bump-a2-s1: t_R 208709ms, t_SMT 11405ms, walls 12 (stored 12), cells 147 (queries 2308), patterns 17 realized + 47 UNSAT-proven (268053 proof chars), keys 59, agree=True
- pencil: t_R 23ms, t_SMT 41ms, walls 1 (stored 1), cells 2 (queries 2), patterns 1 realized + 15 UNSAT-proven (21468 proof chars), keys 2, agree=True
- pencil2: t_R 47ms, t_SMT 180ms, walls 3 (stored 3), cells 4 (queries 8), patterns 1 realized + 63 UNSAT-proven (110577 proof chars), keys 4, agree=True

Crossover (SMT/R): tr-bump-a0-s0 492/31; tr-bump-a1-s0 473/5242; tr-bump-a2-s1 11405/208709
P-DET: two in-process passes of the deterministic core byte-identical.
CPU 535.8s; wall 538.8s.

Adjudication vs W-H44/K-H44/X-H44 per skeleton §6 (lean, first-hand, from results-h044.json).
