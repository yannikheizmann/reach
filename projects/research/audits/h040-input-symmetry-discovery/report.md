# P-S40 report — exact input-symmetry discovery (B2 signed permutations)

Universe: 457 nets (4 controls + 36 trained + 9 random + 408 ν-family; fallback=False; 16 box-const; 0 build-skips).
Candidate tests: 3656 (both stages agree 932; false candidates 816; recall failures 56 (must be 0); neither 1852; stage-1 unavailable 0).
False candidates: 816 (min distance-to-symmetry 2; the fold-set filter is DATA, the certificate is stage 2).

Controls (certified groups):
  C-ABS1: ['id', 'neg1', 'neg12', 'neg2']
  C-ABS2: ['id', 'neg1', 'neg12', 'neg2', 'swap', 'swap*neg1', 'swap*neg12', 'swap*neg2']
  C-NEG: ['id']
  C-SWAP: ['id', 'swap']
Const class: 16 nets, all full-B2 = True (trivial class).

TRAINED cohort: group sizes {'bump-a0-s1': 1, 'bump-a1-s0': 1, 'bump-a1-s1': 1, 'bump-a2-s1': 1, 'fold-a0-s0': 1, 'fold-a0-s1': 1, 'fold-a0-s2': 1, 'fold-a1-s0': 1, 'fold-a1-s2': 1, 'fold-a2-s0': 1, 'fold-a2-s2': 1, 'pwl3-a0-s0': 1, 'pwl3-a0-s1': 1, 'pwl3-a0-s2': 1, 'pwl3-a2-s0': 1, 'pwl3-a2-s2': 1, 'xor4-a0-s0': 1, 'xor4-a0-s1': 1, 'xor4-a0-s2': 1, 'xor4-a1-s0': 1, 'xor4-a1-s2': 1, 'xor4-a2-s1': 1} — FINDS: none.
RANDOM cohort: 0 nontrivial [].
ν-family (designed): group-size histogram {'2': 408}; examples [['nu:1:-7:-2', ['id', 'neg1']], ['nu:1:-7:-1', ['id', 'neg1']], ['nu:1:-7:-1/2', ['id', 'neg1']], ['nu:1:-7:0', ['id', 'neg1']], ['nu:1:-7:1/2', ['id', 'neg1']]].

VERDICT: K-S40 — B2-genericity of trained toy nets: every nonconst trained net has trivial symmetry group; the fold-set filter's precision is reported above; scope = B2 only (no claim within Aff(2)); no orbit-compute or quotient-storage claim beyond this corpus.
