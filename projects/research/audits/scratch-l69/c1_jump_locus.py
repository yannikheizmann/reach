"""λ69 — remit item (5), C1 check against the machinery: the canonical
pruned type is CONSTANT on off-locus points (all 6 epsilon-perturbed
neighbours agree) and JUMPS at every on-locus point (at least one
neighbour differs), for the wall set {delta=2W, delta=-2W,
delta=2nu+2W (nu>0), nu=0, nu=1}, while the shadowed loci
delta=-(2nu+2W) and delta=2nu+2W (nu<0) behave like generic points.
eps = 1/256 (exp-026's convention). Guardrail: fb.key_at only.
"""
import importlib.util
import sys
from fractions import Fraction as F

E026 = "/Users/yannikheizmann/github/research/experiments/exp-026-wall-corner-locus-equality"
sys.path.insert(0, E026)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m


fb = _load("fb1b", E026 + "/run_fb1b.py")
EPS = F(1, 256)

tests = [
    ("generic", F(1), F(1, 2), F(1, 3), False),
    ("generic w<0", F(-1), F(-1, 2), F(-4, 3), False),
    ("edge+ (d=2W)", F(1), F(2), F(1, 2), True),
    ("edge- (d=-2W)", F(1), F(-2), F(1, 2), True),
    ("tilted (d=2nu+2W, nu>0)", F(1), F(3), F(1, 2), True),
    ("reader-sign (nu=0)", F(1), F(1, 2), F(0), True),
    ("kink-cancel (nu=1)", F(1), F(1, 2), F(1), True),
    ("superposition edge+ & nu=0", F(1), F(2), F(0), True),
    ("superposition edge- & nu=1", F(1), F(-2), F(1), True),
    ("shadowed d=-(2nu+2W), nu>0", F(1), F(-3), F(1, 2), False),
    ("shadowed d=2nu+2W, nu<0", F(1), F(1), F(-1, 2), False),
    ("generic big |d|", F(1, 2), F(3), F(2), False),
]

problems = []
for name, w, d, nu, expect_jump in tests:
    k0 = fb.canonical(fb.key_at(w, d, nu))
    diffs = []
    for idx, sgn in ((0, 1), (0, -1), (1, 1), (1, -1), (2, 1), (2, -1)):
        q = [w, d, nu]
        q[idx] += sgn * EPS
        kq = fb.canonical(fb.key_at(*q))
        if kq != k0:
            diffs.append(f"{'wdn'[idx]}{'+' if sgn > 0 else '-'}")
    jumped = bool(diffs)
    ok = (jumped == expect_jump)
    print(f"{name:38s} jumped={jumped} dirs={diffs} "
          f"expected={'JUMP' if expect_jump else 'CALM'} "
          f"{'OK' if ok else 'MISMATCH'}")
    if not ok:
        problems.append(name)

print(f"\nproblems: {len(problems)} {problems}")
print("VERDICT:", "C1 jump-locus claim VERIFIED against the machinery"
      if not problems else "C1 PROBLEMS — see above")
