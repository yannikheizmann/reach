#!/usr/bin/env python3
"""(lambda64) INDEPENDENT rebuild of the exp-027 core claims.
Written from the PREREGISTRATION §2 definitions, not copied from
run_fd27.py. Full 419-net universe. Checks:
  (i)   byte identity + counts vs results.json (both modes)
  (ii)  four constructions A/C/C2/B -> byte-identical reduced DAGs
        (own canonical serialization sha1), both modes; own R2v-strict
        scan over ALL nets (adversarial hunt);
  (iv)  negative control on X1-X5: all permutations (W<=4) / 8 sampled
        (X5), own geometric canonical serialization, distinct-shape count;
  plus   OUT-OF-UNIVERSE positive control: net N* (E-FD-027-c) — does
        the R2v-strict scan fire there? (validates the scan is not
        vacuously blind).
"""
import json, hashlib, itertools, sys, time
from fractions import Fraction as F
import importlib.util

REPO = "/Users/yannikheizmann/github/research"
EXP = REPO + "/experiments"
OUT = REPO + "/experiments/exp-027-reduced-wall-dags"

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

t0 = time.time()
e7 = _load("e7", EXP + "/exp-007-deep-frontier/run_exp007.py")
rp = e7.e4.rp
e13 = _load("e13", EXP + "/exp-013-nu-family-phase-diagram/run_exp013.py")
e16 = _load("e16", EXP + "/exp-016-fourth-mechanism-probe/run_exp016.py")
reps = _load("reps", EXP + "/exp-018-exact-rep-efficiency/reps.py")
print(f"[{time.time()-t0:.0f}s] machinery loaded", flush=True)

DEAD = -1

# ---- MY OWN hash-cons / constructions (prereg §2 semantics) ----
class HC:
    def __init__(self):
        self.tab = {}
        self.lst = []
    def node(self, key):
        if key not in self.tab:
            self.tab[key] = len(self.lst)
            self.lst.append(key)
        return self.tab[key]

def _reduce(hc, lvl, lo, hi):
    """R2-forced + R2s at combine time (prereg A)."""
    if lo == DEAD and hi == DEAD: return DEAD
    if lo == DEAD: return hi
    if hi == DEAD: return lo
    if lo == hi: return lo
    return hc.node(("N", lvl, lo, hi))

def con_A(table, W, val):
    """Full ordered tree + structural reduction, no choices."""
    hc = HC()
    def rec(lvl, pref):
        if lvl == W:
            return hc.node(("L", val(table[pref]))) if pref in table else DEAD
        lo = rec(lvl + 1, pref << 1)
        hi = rec(lvl + 1, (pref << 1) | 1)
        return _reduce(hc, lvl, lo, hi)
    return hc, rec(0, 0)

def con_C(table, W, val, tie_high=True):
    """A + inline R2v-strict elimination (children content-equal over the
    table-restricted suffixes), tie-break high vs low."""
    hc = HC()
    memo = {}
    def content(lvl, pref):
        # partial function {suffix -> value} under this prefix
        m = (1 << (W - lvl)) - 1
        return frozenset((q & m, val(table[q]))
                         for q in table if q >> (W - lvl) == pref)
    def rec(lvl, pref):
        if (lvl, pref) in memo: return memo[(lvl, pref)]
        if lvl == W:
            r = hc.node(("L", val(table[pref]))) if pref in table else DEAD
        else:
            lo = rec(lvl + 1, pref << 1)
            hi = rec(lvl + 1, (pref << 1) | 1)
            if (lo != DEAD and hi != DEAD and lo != hi
                    and content(lvl + 1, pref << 1) == content(lvl + 1, (pref << 1) | 1)):
                r = hi if tie_high else lo
            else:
                r = _reduce(hc, lvl, lo, hi)
        memo[(lvl, pref)] = r
        return r
    return hc, rec(0, 0)

def con_C2(table, W, val):
    """Incremental trie insertion, scrambled order, then reduction."""
    root = {}
    for q in sorted(table.keys(), key=lambda q: (hash(str(q)) % (1 << 30), q)):
        nd = root
        for i in range(W):
            b = (q >> (W - 1 - i)) & 1
            nd = nd.setdefault(b, {})
        nd["leaf"] = val(table[q])
    hc = HC()
    def rec(nd, lvl):
        if "leaf" in nd: return hc.node(("L", nd["leaf"]))
        lo = rec(nd[0], lvl + 1) if 0 in nd else DEAD
        hi = rec(nd[1], lvl + 1) if 1 in nd else DEAD
        return _reduce(hc, lvl, lo, hi)
    return hc, rec(root, 0)

def con_B(table, W, val):
    """Semantic hash-cons keyed by content (partial fn over suffix bits);
    constant content -> leaf; equal-content children merged."""
    hc = HC()
    memo = {}
    def rec(lvl, pref):
        m = (1 << (W - lvl)) - 1
        pats = [q for q in table if q >> (W - lvl) == pref]
        key = (lvl, frozenset((q & m, val(table[q])) for q in pats))
        if key in memo: return memo[key]
        if not pats:
            r = DEAD
        else:
            vs = {val(table[q]) for q in pats}
            if len(vs) == 1:
                r = hc.node(("L", vs.pop()))
            else:
                lo = rec(lvl + 1, pref << 1)
                hi = rec(lvl + 1, (pref << 1) | 1)
                r = _reduce(hc, lvl, lo, hi)
        memo[key] = r
        return r
    return hc, rec(0, 0)

def canon_ser(nodes, nid):
    k = nodes[nid]
    if k[0] == "L": return f"L{k[1]}"
    return f"N{k[1]}({canon_ser(nodes, k[2])},{canon_ser(nodes, k[3])})"

def sha(nodes, nid):
    return hashlib.sha1(canon_ser(nodes, nid).encode()).hexdigest()[:12]

def NL(nodes):
    n = sum(1 for k in nodes if k[0] == "N")
    l = sum(1 for k in nodes if k[0] == "L")
    return n, l

def my_r2v_scan(nodes, root, table, W, val):
    """Own implementation: node whose children are structurally distinct
    but whose table-restricted contents (over the patterns REACHING the
    node, per the prereg 'routes every realizable continuation to the same
    piece') coincide."""
    reach = {}
    for q in table:
        nid = root
        while nodes[nid][0] == "N":
            reach.setdefault(nid, set()).add(q)
            _, lvl, lo, hi = nodes[nid]
            nid = hi if (q >> (W - 1 - lvl)) & 1 else lo
        assert nodes[nid][0] == "L" and nodes[nid][1] == val(table[q]), \
            f"routing mismatch q={q}"
    fires = []
    for nid, k in enumerate(nodes):
        if k[0] != "N": continue
        _, lvl, lo, hi = k
        if lo == hi: continue
        pats = reach[nid]
        m = (1 << (W - lvl - 1)) - 1
        loc = frozenset((q & m, val(table[q])) for q in pats
                        if (q >> (W - 1 - lvl)) & 1 == 0)
        hic = frozenset((q & m, val(table[q])) for q in pats
                        if (q >> (W - 1 - lvl)) & 1 == 1)
        if loc == hic:
            fires.append((nid, lvl))
    return fires

def perm_table(table, W, perm):
    nt = {}
    for q, p in table.items():
        nq = 0
        for j in range(W):
            nq = (nq << 1) | ((q >> (W - 1 - perm[j])) & 1)
        nt[nq] = p
    return nt

def geo_canon(nodes, nid, walls, wpos):
    """Own geometric canonical string: internal label = wall LINE,
    children sorted (child-order-insensitive invariant)."""
    k = nodes[nid]
    if k[0] == "L": return f"L{k[1]}"
    _, lvl, lo, hi = k
    wl = "|".join(str(c) for c in walls[wpos[lvl]])
    kids = sorted([geo_canon(nodes, lo, walls, wpos),
                   geo_canon(nodes, hi, walls, wpos)])
    return f"N({wl})[{kids[0]}#{kids[1]}]"

# ---- universe (independent enumeration per prereg §4) ----
def Xnet(rows, b1, outw):
    n1 = len(rows)
    W1 = [[F(a) for a in r] for r in rows]
    W2 = [[F(int(i == j)) for j in range(n1)] for i in range(n1)]
    return rp.Net([2, n1, n1, 1], [
        (W1, [F(v) for v in b1]), (W2, [F(0)] * n1),
        ([[F(c) for c in outw]], [F(0)])])

XN = {
    "X1": Xnet([[1,0],[0,1],[1,1]], [0,0,0], (1,1,1)),
    "X2": Xnet([[1,0],[0,1],[1,1]], [0,0,0], (1,1,-1)),
    "X3": Xnet([[1,0],[1,0]], [0,-1], (1,-1)),
    "X4": Xnet([[1,0]]*4, [0,F(-1,2),-1,F(-3,2)], (1,-1,-1,1)),
    "X5": Xnet([[1,0]]*8, [0,F(-1,4),F(-1,2),F(-3,4),-1,F(-5,4),F(-3,2),F(-7,4)],
               (1,-1,1,-1,1,-1,1,-1)),
}
nets = ([(f"fam({w},{d},{nu})", e13.net_wnu(w, d, nu))
         for w in e13.WS for d in e13.DS for nu in e13.NUS]
        + [(f"six-{n}", e16.NETS[n]) for n in ("D1","D1p","D2","D3","D4","D5")]
        + [(n, XN[n]) for n in ("X1","X2","X3","X4","X5")])
assert len(nets) == 419

RES = {r["name"]: r for r in json.load(open(OUT + "/results.json"))}
fails = []
def chk(c, tag):
    if not c:
        fails.append(tag); print("  FAIL:", tag, flush=True)

r2v_any = []
for idx, (name, net) in enumerate(nets):
    rep = reps.build(net)
    reg = rep["region"]
    W, P, T = len(reg["walls"]), reg["pieces"], len(set(reg["terms"]))
    table, terms = reg["table"], reg["terms"]
    tmap = {}
    for t in terms:
        tmap.setdefault(t, len(tmap))
    rec = RES[name]
    chk((W, P, T, len(table)) == (rec["W"], rec["P"], rec["T"], rec["table_size"]),
        f"{name} region mismatch")
    for mode, val in (("piece", lambda p: p),
                      ("term", lambda p: tmap[terms[p]])):
        hA, rA = con_A(table, W, val)
        hC, rC = con_C(table, W, val, tie_high=True)
        hC2, rC2 = con_C2(table, W, val)
        hB, rB = con_B(table, W, val)
        dA, dC, dC2, dB = (sha(hA.lst, rA), sha(hC.lst, rC),
                           sha(hC2.lst, rC2), sha(hB.lst, rB))
        chk(dA == dC == dC2 == dB, f"{name}/{mode} canon: {dA} {dC} {dC2} {dB}")
        N, L = NL(hA.lst)
        m = rec["modes"][mode]
        chk((N, L, dA) == (m["N"], m["L"], m["A"]),
            f"{name}/{mode} counts/digest vs results.json {(N,L,dA)} vs {(m['N'],m['L'],m['A'])}")
        # byte identity from MY counts (prereg §3)
        base = P if mode == "piece" else T
        bD = 48 * (base + W) + 12 * (N + L) + 8
        dl = 12 * (N + L) - 2**W - (0 if mode == "piece" else 48 * (P - T))
        chk(bD - reg["bytes"] == dl, f"{name}/{mode} G3 identity")
        chk(bD == m["bytes_dag"] and dl == m["delta"], f"{name}/{mode} bytes vs rec")
        # R2v-strict hunt (own scan, full routing check inside)
        fires = my_r2v_scan(hA.lst, rA, table, W, val)
        if fires:
            r2v_any.append((name, mode, fires))
    if idx % 40 == 0 or not name.startswith(("fam(", "six-")):
        print(f"[{idx+1}/419 {time.time()-t0:.0f}s] {name} ok-so-far", flush=True)

print(f"\nR2V-STRICT HUNT (all 419, both modes): firings = {r2v_any}")

# ---- (iv) negative control: geometric shapes under permutations ----
print("\n(iv) geometric negative control (own geo canonicalization):")
for name, net in XN.items():
    reg = reps.build(net)["region"]
    W, walls, table = len(reg["walls"]), reg["walls"], reg["table"]
    if W == 0: continue
    perms = (list(itertools.permutations(range(W))) if W <= 4 else
             [tuple(range(W)), tuple(range(W-1,-1,-1)),
              tuple(range(1,W))+(0,), tuple(range(2,W))+(0,1),
              tuple(range(3,W))+(0,1,2), tuple(range(4,W))+(0,1,2,3),
              (0,2,4,6,1,3,5,7), (7,5,3,1,6,4,2,0)])
    geos = set()
    digdiff = 0
    for pm in perms:
        ntab = perm_table(table, W, pm)
        hA, rA = con_A(ntab, W, lambda p: p)
        geos.add(hashlib.sha1(
            geo_canon(hA.lst, rA, walls, list(pm)).encode()).hexdigest()[:12])
        rec = RES[name]
        if pm != tuple(range(W)):
            pass
    pdiff = sum(1 for pm in RES[name]["modes"]["piece"]["perms"]
                if not pm["same_digest"])
    # sanity: geo-set size must be <= run1 digest-diff+1? no: geo is coarser.
    print(f"  {name}: perms={len(perms)} run1-digest-diffs={pdiff} "
          f"distinct GEOMETRIC shapes={len(geos)}")

# ---- positive control: does the R2v scan fire OUT of universe (N*)? ----
print("\npositive control N* (outside the 419 universe):")
nstar = rp.Net([2, 2, 2, 1], [
    ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
    ([[F(1), F(0)], [F(1), F(-1)]], [F(0), F(-1)]),
    ([[F(1), F(1)]], [F(0)])])
rep = reps.build(nstar)
reg = rep["region"]
W, P, T = len(reg["walls"]), reg["pieces"], len(set(reg["terms"]))
table, terms = reg["table"], reg["terms"]
print(f"  N*: W={W} P={P} T={T} |S|={len(table)}")
for mode, val in (("piece", lambda p: p), ("term", None)):
    if mode == "term":
        tmap = {}
        for t in terms: tmap.setdefault(t, len(tmap))
        val = lambda p: tmap[terms[p]]
    hA, rA = con_A(table, W, val)
    hB, rB = con_B(table, W, val)
    hC, rC = con_C(table, W, val, True)
    hC2, rC2 = con_C2(table, W, val)
    N, L = NL(hA.lst)
    NB, LB = NL(hB.lst)
    fires = my_r2v_scan(hA.lst, rA, table, W, val)
    print(f"  N* {mode}: A(N,L)=({N},{L}) |S|-1={len(table)-1} "
          f"B(N,L)=({NB},{LB}) canon={sha(hA.lst,rA)==sha(hB.lst,rB)==sha(hC.lst,rC)==sha(hC2.lst,rC2)} "
          f"R2v-strict firings={len(fires)}")

print(f"\nFAILS: {len(fails)}")
for f_ in fails[:30]: print(" ", f_)
print("TOTAL TIME", round(time.time()-t0, 1), "s")
