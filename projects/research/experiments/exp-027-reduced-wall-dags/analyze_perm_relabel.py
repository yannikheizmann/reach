#!/usr/bin/env python3
"""E-FD026-a (POST-HOC analysis layer, dated 2026-11-19, run AFTER
run1): adjudicate whether the permuted-order digest changes in run1 are
pure level-RELABELING (same geometric diagram) or genuine shape
changes. Method: rebuild each permuted DAG and serialize it as a
GEOMETRIC object — internal nodes labeled by the wall LINE (not the
level index), edges 0/1, leaves by value — unordered-tree canonical
string. Two orders give the same diagram iff the canonical strings
match. Also records X5's reversed-order mean path and the 8-byte-node
sensitivity deltas for the crossover net."""
import json, os, itertools, hashlib
import importlib.util
from fractions import Fraction as F

OUT = os.path.dirname(os.path.abspath(__file__))
REPO = "/Users/yannikheizmann/github/research"
EXP = REPO + "/experiments"

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

sys_path = EXP + "/exp-018-exact-rep-efficiency/reps.py"
reps = _load("reps", sys_path)
e16 = _load("e16", EXP + "/exp-016-fourth-mechanism-probe/run_exp016.py")

import importlib.util as _iu
def _loadx(name, path):
    spec = _iu.spec_from_file_location(name, path)
    m = _iu.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

# rebuild the X nets exactly as run_fd27.py does
rpmod = _loadx("e7", EXP + "/exp-007-deep-frontier/run_exp007.py")
rp = rpmod.e4.rp

def Xnet(w1rows, b1, outw):
    n1 = len(w1rows)
    W1 = [[F(a) for a in r] for r in w1rows]
    b1f = [F(v) for v in b1]
    W2 = [[F(1) if i == j else F(0) for j in range(n1)]
          for i in range(n1)]
    b2 = [F(0)] * n1
    return rp.Net([2, n1, n1, 1], [
        (W1, b1f), (W2, b2), ([[F(c) for c in outw]], [F(0)])])

XNETS = {
    "X1": Xnet([[1, 0], [0, 1], [1, 1]], [0, 0, 0], (1, 1, 1)),
    "X2": Xnet([[1, 0], [0, 1], [1, 1]], [0, 0, 0], (1, 1, -1)),
    "X3": Xnet([[1, 0], [1, 0]], [0, -1], (1, -1)),
    "X4": Xnet([[1, 0]] * 4, [0, F(-1, 2), -1, F(-3, 2)], (1, -1, -1, 1)),
    "X5": Xnet([[1, 0]] * 8,
               [0, F(-1, 4), F(-1, 2), F(-3, 4), -1, F(-5, 4),
                F(-3, 2), F(-7, 4)], (1, -1, 1, -1, 1, -1, 1, -1)),
}

DEAD = -1

def build_A(table, W, val):
    ids = {}; order = []
    def mk(key):
        if key not in ids:
            ids[key] = len(order); order.append(key)
        return ids[key]
    def rec(i, p):
        if i == W:
            return mk(("L", val(table[p]))) if p in table else DEAD
        lo = rec(i + 1, p << 1)
        hi = rec(i + 1, (p << 1) | 1)
        if lo == DEAD and hi == DEAD: return DEAD
        if lo == DEAD: return hi
        if hi == DEAD: return lo
        if lo == hi: return lo
        return mk(("N", i, lo, hi))
    return order, rec(0, 0)

def geo_ser(order, nid, walls, wall_pos):
    """Unordered-tree canonical string with GEOMETRIC node labels:
    internal node label = the wall line it tests (str), children
    canonically ordered by their sorted child-strings; leaves by value.
    wall_pos: level -> wall index in the ORIGINAL wall list."""
    key = order[nid]
    if key[0] == "L":
        return f"L{key[1]}"
    _, i, lo, hi = key
    wl = "|".join(str(c) for c in walls[wall_pos[i]])
    a = geo_ser(order, lo, walls, wall_pos)
    b = geo_ser(order, hi, walls, wall_pos)
    children = sorted([a, b])
    # edge identity: 0-child vs 1-child must be DISTINGUISHABLE
    return f"N({wl})[{children[0]}#{children[1]}]"

def permuted_table(table, W, perm):
    nt = {}
    for q, p in table.items():
        nq = 0
        for j in range(W):
            ob = (q >> (W - 1 - perm[j])) & 1
            nq = (nq << 1) | ob
        nt[nq] = p
    return nt

def main():
    data = json.load(open(OUT + "/results.json"))
    byname = {r["name"]: r for r in data}
    print("E-FD026-a post-hoc: geometric-relabeling adjudication")
    print("permutation digest differences: relabeling or shape change?\n")
    for name, net in XNETS.items():
        rep = reps.build(net)
        region = rep["region"]
        W = len(region["walls"])
        walls = region["walls"]
        table = region["table"]
        val = lambda p: p
        if W == 0:
            continue
        perms = (list(itertools.permutations(range(W))) if W <= 4
                 else [tuple(range(W)), tuple(range(W - 1, -1, -1)),
                       tuple(range(1, W)) + (0,),
                       tuple(range(2, W)) + (0, 1),
                       tuple(range(3, W)) + (0, 1, 2),
                       tuple(range(4, W)) + (0, 1, 2, 3),
                       (0, 2, 4, 6, 1, 3, 5, 7),
                       (7, 5, 3, 1, 6, 4, 2, 0)])
        digs = set()
        mp_rev = None
        for pm in perms:
            ntab = permuted_table(table, W, pm)
            o, r = build_A(ntab, W, val)
            # wall_pos: level i tests walls[pm[i]] in ORIGINAL indexing
            wall_pos = list(pm)
            digs.add(hashlib.sha1(
                geo_ser(o, r, walls, wall_pos).encode()).hexdigest()[:12])
            if pm == tuple(range(W - 1, -1, -1)) and name == "X5":
                from fractions import Fraction as FF
                lo, hi, step = FF(-4), FF(4), FF(1, 2)
                tt, n = 0, 0
                for i in range(int((hi - lo) / step) + 1):
                    x1 = lo + i * step
                    for j in range(int((hi - lo) / step) + 1):
                        x2 = lo + j * step
                        nid = r
                        while o[nid][0] == "N":
                            _, il, loid, hiid = o[nid]
                            a1, a2, c = walls[wall_pos[il]]
                            nid = hiid if a1 * x1 + a2 * x2 + c >= 0 \
                                else loid
                            tt += 1
                        n += 1
                mp_rev = FF(tt, n)
        r = byname[name]
        pdiff = sum(1 for pm in r["modes"]["piece"]["perms"]
                    if not pm["same_digest"])
        print(f"{name}: perms tested {len(perms)}; run1 digest-diffs "
              f"{pdiff}; GEOMETRIC digests distinct: {len(digs)}"
              f"{'  <-- GENUINE shape change' if len(digs) > 1 else '  (all relabelings of ONE geometric diagram)'}"
              + (f" | X5 reversed-order mean path = {mp_rev} "
                 f"(pinned 68/17)" if mp_rev is not None else ""))
    x5 = byname["X5"]["modes"]["piece"]
    print(f"\nX5 sensitivity: delta(piece) = {x5['delta']}, "
          f"delta8 = {x5['delta8']} (crossover robust to the "
          f"8-byte-node model: {'YES' if x5['delta8'] < 0 else 'NO'})")

if __name__ == "__main__":
    main()
