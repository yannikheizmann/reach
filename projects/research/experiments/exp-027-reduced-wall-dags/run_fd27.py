#!/usr/bin/env python3
"""exp-027 (probe FD-026): reduced ordered wall-DAGs — size, canonicity,
query cost. FIRST-HAND execution (executor path down, 8 documented
subagent deaths). Pre-registration: fd26/PREREGISTRATION.md (precedes
this run). All machinery imported VERBATIM; exact Fractions; CPU only.
Outputs preserved verbatim; JSON dumped incrementally for crash safety.
"""
import os, sys, json, time, hashlib, itertools
from collections import defaultdict
from fractions import Fraction as F
import importlib.util

REPO = "/Users/yannikheizmann/github/research"
EXP = REPO + "/experiments"
OUT = os.path.dirname(os.path.abspath(__file__))

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

T0 = time.time()
e7 = _load("e7", EXP + "/exp-007-deep-frontier/run_exp007.py")
rp = e7.e4.rp
e13 = _load("e13", EXP + "/exp-013-nu-family-phase-diagram/run_exp013.py")
e15 = _load("e15", EXP + "/exp-015-admissible-sign-census/run_exp015.py")
e16 = _load("e16", EXP + "/exp-016-fourth-mechanism-probe/run_exp016.py")
e22p = _load("e22p", EXP + "/exp-022-general-unit-walls/probe.py")
reps = _load("reps", EXP + "/exp-018-exact-rep-efficiency/reps.py")
print(f"[{time.time()-T0:.1f}s] machinery loaded", flush=True)

DEAD = -1

# ---------------- universe ----------------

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

def all_nets():
    fam = [(f"fam({w},{d},{nu})", e13.net_wnu(w, d, nu))
           for w in e13.WS for d in e13.DS for nu in e13.NUS]
    six = [(f"six-{n}", e16.NETS[n])
           for n in ("D1", "D1p", "D2", "D3", "D4", "D5")]
    xs = [(n, XNETS[n]) for n in ("X1", "X2", "X3", "X4", "X5")]
    return fam + six + xs

# ---------------- DAG constructions (prereg §2) ----------------

class Cons:
    """hash-cons table; nodes: ('L', v) or ('N', level, lo, hi)."""
    def __init__(self):
        self.ids = {}
        self.order = []
    def mk(self, key):
        if key not in self.ids:
            self.ids[key] = len(self.order)
            self.order.append(key)
        return self.ids[key]

def _combine(cons, i, lo, hi):
    if lo == DEAD and hi == DEAD:
        return DEAD
    if lo == DEAD:
        return hi
    if hi == DEAD:
        return lo
    if lo == hi:
        return lo
    return cons.mk(("N", i, lo, hi))

def build_A(table, W, val):
    """(A) full ordered tree + structural reduction (R1, R2-forced, R2s).
    No choices."""
    cons = Cons()
    def rec(i, p):
        if i == W:
            if p in table:
                return cons.mk(("L", val(table[p])))
            return DEAD
        lo = rec(i + 1, p << 1)
        hi = rec(i + 1, (p << 1) | 1)
        return _combine(cons, i, lo, hi)
    root = rec(0, 0)
    return cons.order, root

def build_C(table, W, val, tie_high=True):
    """(C) A's reduction + inline R2v-strict (content equality of the two
    table-restricted children), tie-break high (A/C differ only here)."""
    cons = Cons()
    memo = {}
    def content(i, p):
        pats = [q for q in table if q >> (W - i) == p]
        mask = (1 << (W - i)) - 1
        return frozenset((q & mask, val(table[q])) for q in pats)
    def rec(i, p):
        if (i, p) in memo:
            return memo[(i, p)]
        if i == W:
            r = cons.mk(("L", val(table[p]))) if p in table else DEAD
        else:
            lo = rec(i + 1, p << 1)
            hi = rec(i + 1, (p << 1) | 1)
            if lo != DEAD and hi != DEAD and lo != hi:
                if content(i + 1, p << 1) == content(i + 1, (p << 1) | 1):
                    r = hi if tie_high else lo
                else:
                    r = cons.mk(("N", i, lo, hi))
            else:
                r = _combine(cons, i, lo, hi)
        memo[(i, p)] = r
        return r
    root = rec(0, 0)
    return cons.order, root

def build_B(table, W, val):
    """(B) semantic hash-cons: memo keyed by content (the partial
    function over remaining bits); constant content -> leaf."""
    cons = Cons()
    memo = {}
    def rec(i, p):
        pats = [q for q in table if q >> (W - i) == p]
        key = (i, frozenset((q & ((1 << (W - i)) - 1), val(table[q]))
                            for q in pats))
        if key in memo:
            return memo[key]
        if not pats:
            r = DEAD
        else:
            vs = set(val(table[q]) for q in pats)
            if len(vs) == 1:
                r = cons.mk(("L", vs.pop()))
            else:
                lo = rec(i + 1, p << 1)
                hi = rec(i + 1, (p << 1) | 1)
                r = _combine(cons, i, lo, hi)
        memo[key] = r
        return r
    root = rec(0, 0)
    return cons.order, root

def build_C2(table, W, val):
    """(C2) incremental trie insertion in the pre-registered scrambled
    order, then structural reduction. Independent code path."""
    root = {}
    pats = sorted(table.keys(),
                  key=lambda q: (hash(str(q)) % (1 << 30), q))
    for q in pats:
        node = root
        for i in range(W):
            b = (q >> (W - 1 - i)) & 1
            if b not in node:
                node[b] = {}
            node = node[b]
        node["leaf"] = val(table[q])
    cons = Cons()
    def rec(node, level):
        if "leaf" in node:
            return cons.mk(("L", node["leaf"]))
        lo = rec(node[0], level + 1) if 0 in node else DEAD
        hi = rec(node[1], level + 1) if 1 in node else DEAD
        return _combine(cons, level, lo, hi)
    rid = rec(root, 0)
    return cons.order, rid

def r2v_scan(order, root, table, W, val):
    """R2v-strict scan on A's output: nodes whose children are
    structurally distinct but content-equal. Also a FULL per-pattern
    routing correctness check (every realizable pattern must route to
    val(table[q]))."""
    reach = defaultdict(set)
    for q in table:
        nid = root
        while order[nid][0] == "N":
            reach[nid].add(q)
            _, i, lo, hi = order[nid]
            b = (q >> (W - 1 - i)) & 1
            nid = hi if b else lo
        assert order[nid][0] == "L" and order[nid][1] == val(table[q]), \
            f"routing mismatch at pattern {q}"
    firings = []
    for nid, key in enumerate(order):
        if key[0] != "N":
            continue
        _, i, lo, hi = key
        pats = reach[nid]
        mask = (1 << (W - i - 1)) - 1
        lo_c = frozenset((q & mask, val(table[q])) for q in pats
                         if (q >> (W - 1 - i)) & 1 == 0)
        hi_c = frozenset((q & mask, val(table[q])) for q in pats
                         if (q >> (W - 1 - i)) & 1 == 1)
        if lo != hi and lo_c == hi_c:
            firings.append({"node": nid, "level": i,
                            "patterns": sorted(pats)})
    return firings

# ---------------- stats ----------------

def ser(order, nid):
    key = order[nid]
    if key[0] == "L":
        return f"L{key[1]}"
    _, i, lo, hi = key
    return f"N{i}({ser(order, lo)},{ser(order, hi)})"

def counts(order):
    N = sum(1 for k in order if k[0] == "N")
    L = sum(1 for k in order if k[0] == "L")
    return N, L

def digest(order, root):
    return hashlib.sha1(ser(order, root).encode()).hexdigest()[:12]

def route_grid(net, region, order, root, term_of, W):
    """Registered probe grid (-4,4,1/2): exact eval + path lengths."""
    lo, hi, step = F(-4), F(4), F(1, 2)
    n = int((hi - lo) / step)
    total_tests = 0
    pts = 0
    fails = []
    for i in range(n + 1):
        x1 = lo + i * step
        for j in range(n + 1):
            x2 = lo + j * step
            nid = root
            tests = 0
            while order[nid][0] == "N":
                _, il, lo_id, hi_id = order[nid]
                a1, a2, c = region["walls"][il]
                nid = hi_id if a1 * x1 + a2 * x2 + c >= 0 else lo_id
                tests += 1
            ((t0, t1), tb) = term_of(order[nid][1])
            got = t0 * x1 + t1 * x2 + tb
            want = rp.forward(net, (x1, x2))[0][0]
            if got != want:
                fails.append(((str(x1), str(x2)), str(got), str(want)))
            total_tests += tests
            pts += 1
    return F(total_tests, pts), fails

def permuted_table(table, W, perm):
    nt = {}
    for q, p in table.items():
        nq = 0
        for j in range(W):
            ob = (q >> (W - 1 - perm[j])) & 1
            nq = (nq << 1) | ob
        nt[nq] = p
    return nt

# ---------------- per-net analysis ----------------

def analyze(name, net, is_family, six_name):
    t_start = time.time()
    rep = reps.build(net)
    region = rep["region"]
    W = len(region["walls"])
    P = region["pieces"]
    table = region["table"]
    terms = region["terms"]
    T = len(set(terms))
    d2d = rep["dim2d_calls"]

    # G-1 regression
    g1 = None
    if is_family:
        ok = (P, W, region["bytes"], region["ops"]) == (2, 1, 154, 10)
        g1 = ("family(2,1,154,10)", ok)
    elif six_name:
        want = (4, 2, 300, 15) if six_name != "D5" else (1, 0, 57, 5)
        ok = (P, W, region["bytes"], region["ops"]) == want
        g1 = (f"six{six_name}{want}", ok)
        if not ok:
            print(f"  !! G-1 FAIL {name}: got "
                  f"{(P, W, region['bytes'], region['ops'])}", flush=True)

    # term table
    tmap = {}
    tterms = []
    for t in terms:
        if t not in tmap:
            tmap[t] = len(tterms)
            tterms.append(t)

    rec = {"name": name, "W": W, "P": P, "T": T,
           "table_size": len(table), "dead": 2 ** W - len(table),
           "region_bytes": region["bytes"], "region_ops": region["ops"],
           "cells_bytes": rep["cells_rep"]["bytes"],
           "cells_ops": rep["cells_rep"]["ops"],
           "net_bytes": rep["bytes_net"], "net_ops": rep["ops_net"],
           "n_cells": rep["n_cells"], "dim2d": d2d,
           "walls": [[str(c) for c in w] for w in region["walls"]],
           "g1": g1, "modes": {}}

    for mode, val, term_of in (
            ("piece", (lambda p: p), (lambda v: terms[v])),
            ("term", (lambda p: tmap[terms[p]]),
             (lambda v: tterms[v]))):
        oA, rA = build_A(table, W, val)
        oC, rC = build_C(table, W, val)
        oC2, rC2 = build_C2(table, W, val)
        oB, rB = build_B(table, W, val)
        NA, LA = counts(oA)
        fir = r2v_scan(oA, rA, table, W, val)
        mean_path, fails = route_grid(net, region, oA, rA, term_of, W)
        bD = 48 * (P if mode == "piece" else T) + \
            48 * W + 12 * (NA + LA) + 8
        delta = 12 * (NA + LA) - 2 ** W
        if mode == "term":
            delta = delta - 48 * (P - T)
        # G-3 identity
        assert bD - region["bytes"] == delta, \
            f"G-3 identity FAIL {name} {mode}"
        # G-2 grid gate
        g2 = (len(fails) == 0)
        if not g2:
            print(f"  !! G-2 FAIL {name} {mode}: {fails[:3]}", flush=True)
        # permutations
        perms_data = []
        if W == 0:
            perms = []
        elif W == 1:
            perms = [(0,)]
        elif W <= 4:
            perms = list(itertools.permutations(range(W)))
        else:
            perms = [tuple(range(W)), tuple(range(W - 1, -1, -1)),
                     tuple(range(1, W)) + (0,),
                     tuple(range(2, W)) + (0, 1),
                     tuple(range(3, W)) + (0, 1, 2),
                     tuple(range(4, W)) + (0, 1, 2, 3),
                     (0, 2, 4, 6, 1, 3, 5, 7),
                     (7, 5, 3, 1, 6, 4, 2, 0)]
        base_dig = digest(oA, rA)
        perm_sensitivity = []
        for pm in perms:
            if pm == tuple(range(W)):
                continue
            ntab = permuted_table(table, W, pm)
            oP, rP = build_A(ntab, W, val)
            NP, LP = counts(oP)
            mp, _ = route_grid(net, region, oP, rP, term_of, W)
            perm_sensitivity.append({
                "perm": list(pm), "N": NP, "L": LP,
                "digest": digest(oP, rP),
                "same_NL": (NP, LP) == (NA, LA),
                "same_digest": digest(oP, rP) == base_dig,
                "mean_path": str(mp)})
        rec["modes"][mode] = {
            "N": NA, "L": LA,
            "A": digest(oA, rA), "C": digest(oC, rC),
            "C2": digest(oC2, rC2), "B": digest(oB, rB),
            "canon": (digest(oA, rA) == digest(oC, rC) ==
                      digest(oC2, rC2) == digest(oB, rB)),
            "r2v_strict_firings": fir,
            "bytes_dag": bD, "delta": delta,
            "delta8": 8 * (NA + LA) - 2 ** W,
            "bytes_dag8": 48 * (P if mode == "piece" else T) +
                          48 * W + 8 * (NA + LA) + 8,
            "mean_path": str(mean_path),
            "mean_ops": str(5 * mean_path + 4),
            "g2_grid_ok": g2,
            "perms": perm_sensitivity}

    # struct_key (P5)
    try:
        tk, st = e22p.key_of(net)
        rec["struct_key"] = hashlib.sha1(
            repr(e22p.struct_key(st)).encode()).hexdigest()[:12]
    except Exception as ex:
        rec["struct_key"] = f"SKIP({type(ex).__name__})"
    rec["secs"] = round(time.time() - t_start, 2)
    return rec

# ---------------- main ----------------

def main():
    nets = all_nets()
    print(f"universe: {len(nets)} nets "
          f"(408 family + 6 designed + 5 E-cohort)", flush=True)
    results = []
    for idx, (name, net) in enumerate(nets):
        is_fam = name.startswith("fam(")
        six = name[4:] if name.startswith("six-") else None
        try:
            r = analyze(name, net, is_fam, six)
        except AssertionError as ex:
            print(f"!! GATE HALT at {name}: {ex}", flush=True)
            json.dump(results, open(OUT + "/results-partial.json", "w"),
                      indent=1)
            sys.exit(1)
        results.append(r)
        if idx % 20 == 0 or not is_fam:
            m = r["modes"]["piece"]
            print(f"[{idx+1}/{len(nets)} {time.time()-T0:.0f}s] {name}: "
                  f"W={r['W']} P={r['P']} T={r['T']} dead={r['dead']} "
                  f"N={m['N']} L={m['L']} Δ={m['delta']} "
                  f"canon={m['canon']} mp={m['mean_path']} "
                  f"g2={m['g2_grid_ok']} r2v={len(m['r2v_strict_firings'])} "
                  f"[{r['secs']}s]", flush=True)
        if idx % 50 == 25:
            json.dump(results,
                      open(OUT + "/results-partial.json", "w"), indent=1)

    json.dump(results, open(OUT + "/results.json", "w"), indent=1)

    # ---------------- aggregates ----------------
    print("\n================ AGGREGATES ================", flush=True)
    fam = [r for r in results if r["name"].startswith("fam(")]
    sixr = [r for r in results if r["name"].startswith("six-")]
    xr = [r for r in results if r["name"].startswith("X")]

    for label, group in (("family", fam), ("six", sixr), ("cohort", xr)):
        if not group:
            continue
        wins = [r for r in group
                if r["modes"]["piece"]["delta"] < 0]
        winsT = [r for r in group
                 if r["modes"]["term"]["delta"] < 0]
        p4 = [r for r in group
              if F(r["modes"]["piece"]["mean_path"]) < r["W"]]
        canon = [r for r in group if r["modes"]["piece"]["canon"]
                 and r["modes"]["term"]["canon"]]
        r2v = sum(len(r["modes"][m]["r2v_strict_firings"])
                 for r in group for m in ("piece", "term"))
        g2ok = all(r["modes"][m]["g2_grid_ok"]
                   for r in group for m in ("piece", "term"))
        permsens = sum(1 for r in group for pm in
                       r["modes"]["piece"]["perms"]
                       if not pm["same_NL"])
        permsensD = sum(1 for r in group for pm in
                        r["modes"]["piece"]["perms"]
                        if not pm["same_digest"])
        p2a = sum(1 for r in group
                  if r["modes"]["piece"]["bytes_dag"] <= r["cells_bytes"])
        lEqP = all(r["modes"]["piece"]["L"] == r["P"] for r in group)
        nGeW = all(r["modes"]["piece"]["N"] >= r["W"] for r in group)
        print(f"[{label}] n={len(group)} | P1 wins(piece)={len(wins)} "
              f"wins(term)={len(winsT)} | P2: bytes<=CELLS {p2a}/{len(group)}"
              f" L==P {lEqP} N>=W {nGeW} | P3 canon {len(canon)}/{len(group)}"
              f" r2v-strict firings {r2v} perm-(N,L)-sens {permsens} "
              f"perm-digest-sens {permsensD} | P4 meanpath<W {len(p4)}"
              f"/{len(group)} | G2 grid {'OK' if g2ok else 'FAIL'}",
              flush=True)

    # P5 cross-tab (piece-mode digests)
    groups = defaultdict(set)
    for r in results:
        if len(r["struct_key"]) == 12:
            groups[r["struct_key"]].add(r["modes"]["piece"]["A"])
    multi = {k: v for k, v in groups.items() if len(v) > 1}
    print(f"P5: {len(groups)} struct_key groups; groups with >1 DAG "
          f"digest (falsifier): {len(multi)}", flush=True)
    fam_digs = {r["modes"]["piece"]["A"] for r in fam}
    fam_keys = {r["struct_key"] for r in fam}
    print(f"P5 cross-tab family: {len(fam)} nets, {len(fam_digs)} DAG "
          f"digest(s), {len(fam_keys)} struct_key(s) "
          f"(key {'FINER' if len(fam_keys) > len(fam_digs) else '??'} "
          f"than function)", flush=True)
    for r in sixr + xr:
        print(f"  {r['name']}: key={r['struct_key']} "
              f"W={r['W']} N={r['modes']['piece']['N']} "
              f"L={r['modes']['piece']['L']} "
              f"Δpiece={r['modes']['piece']['delta']} "
              f"Δterm={r['modes']['term']['delta']}", flush=True)
    print(f"\ntotal {time.time()-T0:.0f}s; results.json + "
          f"results-partial.json written", flush=True)

if __name__ == "__main__":
    main()
