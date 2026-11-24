"""λ69 — remit item (1): adversarial check of the L5 equal-key
enumeration ("no other equal-key pairs exist").

Method: wrap the FROZEN machinery's own glue_count so that every
global cell list (P; Q; live keyed by (termP,termQ) = ref; live
keyed by term = f — small box AND certified box) is captured
verbatim, then enumerate ALL pairs of cells (any parents, same
parent included) with EQUAL KEYS and compute the exact
dim2d(consA + consB) of the machinery's own gluing criterion.
The observed glued-pair set (dim in {1,2}) is compared, point by
point over an adversarial grid covering every combination of p0,
p1, nu-sign, nu in {0,1}, and cut, against the pair set predicted
by proof-document L5 (re-derived independently by hand).

Guardrail (recurring-error class 10): fb.key_at is used (clears
fb._dp_cache per call); no direct type_key calls.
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
T = fb.T
e13 = fb.e13
e4 = T.e4

orig_glue = T.glue_count
orig_tb = T.tropical_box
CURRENT_BOX = [None]
CAP = []


CALL = [0]


def tb_wrap(net, box_cons, with_paths=True):
    # type_key calls tropical_box exactly twice: small then big.
    # (box_cons == fb.SMALL is NOT a safe test: at delta=0 the
    # certified box IS [−2,2]^2 (M=2) and both calls would tag small.)
    CALL[0] += 1
    CURRENT_BOX[0] = "small" if CALL[0] % 2 == 1 else "big"
    return orig_tb(net, box_cons, with_paths)


def cap_glue(cell_list, key):
    if cell_list:
        k0 = key(cell_list[0])
        rows = frozenset().union(*[frozenset(c["bits"].keys())
                                   for s, c in cell_list])
        # f-key is the affine form ((t0,t1),tb): k0[0] is a pair of
        # Fractions; ref-key is (termP, termQ): k0[0] is itself a form.
        is_ref = isinstance(k0, tuple) and isinstance(k0[0], tuple) \
            and isinstance(k0[0][0], tuple)
        if is_ref:
            kind = "ref"
        elif rows in (frozenset({0, 2}),):
            kind = "P"
        elif rows == frozenset({1}):
            kind = "Q"
        else:
            kind = "f"
        parents = {s for s, c in cell_list}
        CAP.append((CURRENT_BOX[0], kind, [(s, c) for s, c in cell_list],
                    key, len(parents)))
    return orig_glue(cell_list, key)


T.glue_count = cap_glue
T.tropical_box = tb_wrap


def cell_label(s, c):
    if s == (1, 1):
        b = c["bits"][0] if 0 in c["bits"] else c["bits"][1]
        return "wedge" if b == 0 else "main"
    return "c"


PR_01_WEDGE = tuple(sorted((((0, 1), "c"), ((1, 1), "wedge"))))
PR_10_MAIN = tuple(sorted((((1, 0), "c"), ((1, 1), "main"))))
PR_00_01 = tuple(sorted((((0, 0), "c"), ((0, 1), "c"))))
PR_11_MW = tuple(sorted((((1, 1), "main"), ((1, 1), "wedge"))))
PR_01_MAIN = tuple(sorted((((0, 1), "c"), ((1, 1), "main"))))
PR_00_10 = tuple(sorted((((0, 0), "c"), ((1, 0), "c"))))
F_TYPES = {PR_00_10, PR_01_WEDGE, PR_11_MW, PR_01_MAIN}


def p0p1c(w, d, nu, big):
    W = abs(w)
    if big:
        return True, True, nu > 0
    return (d < 2 * W), (d > -2 * W), (nu > 0 and -2 * W < d < 2 * W + 2 * nu)


def expected(w, d, nu, big):
    p0, p1, c = p0p1c(w, d, nu, big)
    e = {"P": set(), "Q": set(), "ref": set()}
    if not big:
        if p0 and c:
            e["P"].add(PR_01_WEDGE)
        if nu == 1 and p1:
            e["P"].add(PR_10_MAIN)
        if nu >= 0 and p0:
            e["Q"].add(PR_00_01)
        if p0 and c:
            e["Q"].add(PR_01_WEDGE)
        if nu == 0 and p1:
            e["Q"].add(PR_10_MAIN)
        if nu > 0 and p0 and c:
            e["ref"].add(PR_01_WEDGE)
    else:
        if nu > 0:
            e["P"].add(PR_01_WEDGE)
        if nu == 1:
            e["P"].add(PR_10_MAIN)
        if nu >= 0:
            e["Q"].add(PR_00_01)
        if nu > 0:
            e["Q"].add(PR_01_WEDGE)
        if nu == 0:
            e["Q"].add(PR_10_MAIN)
        if nu > 0:
            e["ref"].add(PR_01_WEDGE)
    return e


def build_grid():
    pts = []
    for w in [F(1), F(-1), F(2), F(1, 2)]:
        W = abs(w)
        for nu in [F(-1), F(-1, 2), F(0), F(1, 2), F(1), F(2)]:
            for d in [-3 * W, -2 * W, -W, -W / 2, F(0), 3 * W / 2,
                      2 * W, 2 * W + nu / 2, 2 * W + 2 * nu,
                      2 * W + 2 * nu + 1, -(2 * nu + 2 * W)]:
                pts.append((w, F(d), nu))
    return pts


grid = build_grid()
print(f"adversarial grid: {len(grid)} (w, d, nu) points")
problems = []
f_pair_types_seen = set()
fB_small, fB_big = set(), set()
eq_ng_summary = {}
for (w, d, nu) in grid:
    CAP.clear()
    key = fb.key_at(w, d, nu)          # clears fb._dp_cache itself
    fB_small.add(key["small_glob"][3])
    fB_big.add(key["big_glob"][3])
    for box_kind in ("small", "big"):
        exp = expected(w, d, nu, box_kind == "big")
        obs = {"P": set(), "Q": set(), "ref": set(), "f": set()}
        for (btag, kind, cells, keyf, nparents) in CAP:
            if btag != box_kind:
                continue
            n = len(cells)
            for a in range(n):
                for b in range(a + 1, n):
                    (sa, ca), (sb, cb) = cells[a], cells[b]
                    if keyf((None, ca)) != keyf((None, cb)):
                        continue
                    dd = e4.dim2d(ca["cons"] + cb["cons"])
                    pair = tuple(sorted(((sa, cell_label(sa, ca)),
                                         (sb, cell_label(sb, cb)))))
                    if dd in (1, 2):
                        try:
                            obs[kind].add(pair)
                        except TypeError:
                            print("UNHASHABLE:", btag, kind,
                                  "s-labels:", sa, cell_label(sa, ca),
                                  sb, cell_label(sb, cb),
                                  "pair:", repr(pair)[:500])
                            import sys as _s
                            _s.exit(1)
                    elif kind in ("P", "Q", "ref"):
                        eq_ng_summary.setdefault((box_kind, kind), set())\
                            .add(pair + ("dim=%s" % dd,))
        for kind in ("P", "Q", "ref"):
            extra = obs[kind] - exp[kind]
            missing = exp[kind] - obs[kind]
            if extra or missing:
                problems.append(("PAIRS", box_kind, kind, str(w), str(d),
                                 str(nu), "extra", sorted(extra),
                                 "missing", sorted(missing)))
        for p in obs["f"]:
            f_pair_types_seen.add(p)
            if p not in F_TYPES:
                problems.append(("F-TYPE", box_kind, str(w), str(d),
                                 str(nu), p))

print(f"f_B values observed (small): {sorted(fB_small)}")
print(f"f_B values observed (big):   {sorted(fB_big)}")
print("f glued-pair types observed across the whole grid:")
for p in sorted(f_pair_types_seen):
    print("   ", p, " [allowed]" if p in F_TYPES
          else " <-- OUTSIDE THE DOC'S LIST")
print("equal-key but NOT glued pairs (P/Q/ref, with dim):")
for k in sorted(eq_ng_summary):
    print("   ", k, sorted(eq_ng_summary[k]))
print(f"\nproblems: {len(problems)}")
for p in problems[:15]:
    print("  PROBLEM:", p)
print("\nVERDICT:", "L5 enumeration VERIFIED — observed glued pairs equal "
      "the doc's predicted pairs at every grid point (both boxes); "
      "no extra equal-key glued pairs"
      if not problems else "L5 PROBLEMS — see above")
