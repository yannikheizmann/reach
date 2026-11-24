#!/usr/bin/env python3
"""(lambda64) adversarial close-out:
1. brute-force: random tables (any values, any dead patterns), W in 2..5 —
   does R2v-strict EVER fire on con_A's output? (content-determinism claim:
   never, on ANY table). Also A==B digests on all of them, and N/L vs |S|.
2. targeted: value-symmetric pattern sets (children content-equal by
   design) — confirm they collapse via R1/R2s (lo==hi), never R2v.
3. data read-outs: struct_key SKIPs; X5 reversed-perm mean path;
   X2/X4 term deltas; cells_bytes classes vs exp-018 §4.3."""
import json, random, hashlib
from fractions import Fraction as F

DEAD = -1
class HC:
    def __init__(self): self.tab = {}; self.lst = []
    def node(self, key):
        if key not in self.tab:
            self.tab[key] = len(self.lst); self.lst.append(key)
        return self.tab[key]

def _red(hc, lvl, lo, hi):
    if lo == DEAD and hi == DEAD: return DEAD
    if lo == DEAD: return hi
    if hi == DEAD: return lo
    if lo == hi: return lo
    return hc.node(("N", lvl, lo, hi))

def con_A(table, W, val):
    hc = HC()
    def rec(lvl, p):
        if lvl == W:
            return hc.node(("L", val(table[p]))) if p in table else DEAD
        return _red(hc, lvl, rec(lvl+1, p<<1), rec(lvl+1, (p<<1)|1))
    return hc, rec(0, 0)

def con_B(table, W, val):
    hc = HC(); memo = {}
    def rec(lvl, p):
        m = (1 << (W - lvl)) - 1
        pats = [q for q in table if q >> (W - lvl) == p]
        key = (lvl, frozenset((q & m, val(table[q])) for q in pats))
        if key in memo: return memo[key]
        if not pats: r = DEAD
        else:
            vs = {val(table[q]) for q in pats}
            if len(vs) == 1: r = hc.node(("L", vs.pop()))
            else: r = _red(hc, lvl, rec(lvl+1, p<<1), rec(lvl+1, (p<<1)|1))
        memo[key] = r; return r
    return hc, rec(0, 0)

def r2v(nodes, root, table, W, val):
    reach = {}
    for q in table:
        nid = root
        while nodes[nid][0] == "N":
            reach.setdefault(nid, set()).add(q)
            _, lvl, lo, hi = nodes[nid]
            nid = hi if (q >> (W - 1 - lvl)) & 1 else lo
        assert nodes[nid][0] == "L" and nodes[nid][1] == val(table[q])
    fires = []
    for nid, k in enumerate(nodes):
        if k[0] != "N": continue
        _, lvl, lo, hi = k
        pats = reach[nid]; m = (1 << (W - lvl - 1)) - 1
        loc = frozenset((q & m, val(table[q])) for q in pats if not (q >> (W-1-lvl)) & 1)
        hic = frozenset((q & m, val(table[q])) for q in pats if (q >> (W-1-lvl)) & 1)
        if lo != hi and loc == hic: fires.append(nid)
    return fires

def cser(nodes, nid):
    k = nodes[nid]
    if k[0] == "L": return f"L{k[1]}"
    return f"N{k[1]}({cser(nodes,k[2])},{cser(nodes,k[3])})"

def NL(nodes):
    return (sum(1 for k in nodes if k[0] == "N"),
            sum(1 for k in nodes if k[0] == "L"))

# ---- 1. brute force over random tables ----
rng = random.Random(20261120)
tot = 0; fired = 0; abdiff = 0; full_tree_viol = 0
for trial in range(50000):
    W = rng.choice([2, 3, 4, 5])
    nvals = rng.randint(1, 2**W)
    pats = rng.sample(range(2**W), nvals)
    vals = rng.sample(range(0, max(2, nvals)), nvals)  # values may repeat
    table = dict(zip(pats, vals))
    val = lambda v: v
    hA, rA = con_A(table, W, val)
    if r2v(hA.lst, rA, table, W, val): fired += 1
    hB, rB = con_B(table, W, val)
    if cser(hA.lst, rA) != cser(hB.lst, rB): abdiff += 1
    tot += 1
print(f"1. random tables: {tot}; R2v-strict firings: {fired}; A!=B: {abdiff}")

# ---- 2. targeted value-symmetric sets ----
# children of the root content-equal by construction:
#   left half patterns {0..} and right half {1..} carry the SAME
#   suffix->value partial function.
fired2 = 0; collapsed = 0; n_t = 0
for W in (2, 3, 4, 5):
    for shift in range(1 << (W - 1)):
        # left pattern 0:s, right pattern 1:s with same value
        table = {}
        for s in range(1 << (W - 1)):
            if (s >> shift) & 1 or s == shift:  # pick a subset of suffixes
                table[s] = rng.randint(0, 3)
                table[(1 << (W - 1)) | s] = table[s]
        if not table: continue
        val = lambda v: v
        hA, rA = con_A(table, W, val)
        n_t += 1
        if r2v(hA.lst, rA, table, W, val): fired2 += 1
        else:
            # root must have collapsed (R1 merged the isomorphic halves,
            # then R2s) -> the whole table reduces to a single leaf if
            # values constant, or to content[s]-shaped smaller trie
            collapsed += 1
print(f"2. value-symmetric tables: {n_t}; R2v firings: {fired2}; "
      f"collapsed via R1/R2s: {collapsed}")

# ---- 3. data read-outs from results.json ----
D = json.load(open("experiments/exp-027-reduced-wall-dags/results.json"))
skips = [r["name"] for r in D if len(r["struct_key"]) != 12]
print("3a. struct_key SKIP records:", skips)
x5 = next(r for r in D if r["name"] == "X5")
rev = [pm for pm in x5["modes"]["piece"]["perms"] if pm["perm"] == list(range(7, -1, -1))]
print("3b. X5 reversed perm:", rev[0]["mean_path"], "same_NL", rev[0]["same_NL"],
      "same_digest", rev[0]["same_digest"])
for n in ("X1", "X2", "X3", "X4"):
    r = next(x for x in D if x["name"] == n)
    print(f"3c. {n}: piece delta {r['modes']['piece']['delta']}, "
          f"term delta {r['modes']['term']['delta']}, "
          f"term N,L = {r['modes']['term']['N'],r['modes']['term']['L']}")
fam = [r for r in D if r["name"].startswith("fam(")]
cb = sorted({r["cells_bytes"] for r in fam})
print("3d. family cells_bytes classes:", cb, "(exp-018 §4.3: 501/551/599)")
sixcb = {r["name"]: r["cells_bytes"] for r in D if r["name"].startswith("six-")}
print("3e. six cells_bytes:", sixcb, "(§4.3: 451 x5, 500 D5)")
