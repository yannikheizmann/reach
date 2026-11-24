#!/usr/bin/env python3
"""λ97 pin derivation (scratch, read-only, pre-repair machinery).

Derives first-hand the pins the battery needs beyond the prereg's tables:
  - U0 (udeep cohort net 0, seed 20261121, [2,3,3,1] zero-bias): walls,
    (0,0,0) presence, pre-repair emission sha, pieces, certified box.
  - census nets 968 / 5287: stored func prefixes, own-box grid-fail
    counts, witnesses, and the MISSING class/coincident lines (the
    line_norm keys the GREEN battery must see land).
  - census keys + sweep JSON structural checks (R-PROD pins).
  - M1/M1b hand-exhibit pins (walls list, W, pieces, raise messages).

Never imports probe_l92.py / l78-fg-p1-verify2.py. Exact Fractions.
"""
import importlib.util, json, hashlib, os, time
from fractions import Fraction as F

R = "/Users/yannikheizmann/github/research"

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod

t0 = time.time()
fd27 = _load("fd27", os.path.join(
    R, "experiments/exp-027-reduced-wall-dags/run_fd27.py"))
rp, reps = fd27.rp, fd27.reps
tropics = _load("tropics", os.path.join(
    R, "experiments/exp-017-tropical-sizes-probe/tropics.py"))
e2b = tropics.e2b
e4 = tropics.e4
print(f"[{time.time()-t0:.1f}s] machinery loaded", flush=True)

def sha(obj):
    return hashlib.sha256(
        json.dumps(obj, sort_keys=True, default=str).encode()).hexdigest()

def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x

def ln(a, b, c):
    """§2.3 line_norm with the (0,0)-guard (dated addendum)."""
    if a == 0 and b == 0:
        return None
    g = a if a != 0 else b
    return (a / g, b / g, c / g)

def prop_test(zd, ze):
    """§2.1 exact proportionality test on (r, bb) pairs, r != (0,0)."""
    (r0, b0), (r1, b1) = zd, ze
    if r0[0] != 0:
        mu = r1[0] / r0[0]
        return r1[1] == mu * r0[1] and b1 == mu * b0
    mu = r1[1] / r0[1]
    return r1[0] == 0 and b1 == mu * b0

KEYS = json.load(open(os.path.join(
    R, "experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json")))
SWEEP = json.load(open(os.path.join(
    R, "audits/scratch-l92/integrity-sweep-results.json")))

# ---------- census stream ----------
def census_net(n):
    g = lcg(20261120)
    def v(): return F(next(g) % 5 - 2)
    for _ in range(n - 1):
        for _ in range(14):
            next(g)
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    net = rp.Net([2, 2, 2, 1], [(W1, b1), (W2, b2), ([outw], [F(0)])])
    pk = sha([[[str(x) for x in r] for r in W1], [str(x) for x in b1],
              [[str(x) for x in r] for r in W2], [str(x) for x in b2],
              [str(x) for x in outw]])
    return net, pk

def udeep_net(idx):
    g = lcg(20261121)
    def v(): return F(next(g) % 5 - 2)
    for _ in range(idx):
        for _ in range(6 + 9 + 3):
            next(g)
    W1 = [[v(), v()], [v(), v()], [v(), v()]]
    b1 = [F(0)] * 3
    W2 = [[v(), v(), v()], [v(), v(), v()], [v(), v(), v()]]
    b2 = [F(0)] * 3
    outw = [v(), v(), v()]
    return rp.Net([2, 3, 3, 1], [(W1, b1), (W2, b2), ([outw], [F(0)])])

def class_candidates(net):
    """Per-parent proportionality classes of distinct live masked forms
    with firing |D|>=2 different-term dim-1 cell pairs (the class-rule
    candidates, battery-side replica of §2.1)."""
    sigma1 = tropics.net_sigma1(net)
    forms_all = tropics.masked_forms_direct(net)
    big, M = tropics.certified_box(net)
    outw = tropics.net_outw(net)
    n2 = net.sizes[2]
    live = [j for j in range(n2) if outw[j] != 0]
    wF = {j: outw[j] for j in live}
    res = []
    for s in sorted(forms_all.keys()):
        forms = forms_all[s]
        cons1 = e2b.unit_cons_from_state(sigma1, s) + big
        if e4.dim2d(cons1) != 2:
            continue
        cL, _ = tropics.subset_cells(forms, live, wF, cons1)
        dist = reps.distinct_live_forms(forms, live)
        cls = {}
        classes = []
        for d, z in enumerate(dist):
            (r, bb) = z
            if r == (0, 0):
                continue
            placed = False
            for ci, C in enumerate(classes):
                if prop_test(dist[C[0]], z):
                    C.append(d); cls[d] = ci; placed = True
                    break
            if not placed:
                classes.append([d]); cls[d] = len(classes) - 1
        for C in classes:
            if len(C) < 2:
                continue
            d0 = min(C)
            (r, bb) = dist[d0]
            cand = reps.canonical_line(r[0], r[1], bb)
            key = ln(r[0], r[1], bb)
            fires = []
            for i in range(len(cL)):
                for j in range(i + 1, len(cL)):
                    D = [d for d in range(len(cL[i]["combo"]))
                         if cL[i]["combo"][d] != cL[j]["combo"][d]]
                    if len(D) < 2:
                        continue
                    if any(cls.get(d, -1) != cls[C[0]] for d in D):
                        continue
                    dd = e4.dim2d(cL[i]["cons"] + cL[j]["cons"])
                    if dd in (1, 2) and cL[i]["term"] != cL[j]["term"]:
                        fires.append((i, j, tuple(D), dd,
                                      cL[i]["term"], cL[j]["term"]))
            res.append({"s": s, "C": C, "d0": d0, "cand": cand,
                        "key": key, "n_fires": len(fires),
                        "fire0": fires[0] if fires else None})
    return res

def level1_coincidence_lines(net):
    """(b1)-style |I'|>=2 candidates: parent pairs differing in >=2
    genuine level-1 rows, dim-1 closure intersection, proportional I'
    triples (battery-side replica of §2.2)."""
    sigma1 = tropics.net_sigma1(net)
    big, M = tropics.certified_box(net)
    W1, b1 = net.layers[0]
    n1 = net.sizes[1]
    import itertools
    states = []
    for s in sorted(set().union(*[set()] )) if False else __import__(
        "itertools").product((0, 1), repeat=n1):
        cons1 = e2b.unit_cons_from_state(sigma1, tuple(s)) + big
        if e4.dim2d(cons1) == 2:
            states.append(tuple(s))
    res = []
    for sa, sb in itertools.combinations(states, 2):
        I = [i for i in range(n1) if sa[i] != sb[i]]
        if len(I) < 2:
            continue
        Ip = [i for i in I
              if not (F(W1[i][0]) == 0 and F(W1[i][1]) == 0
                      and F(b1[i]) == 0)]
        if len(Ip) < 2:
            continue
        d = e4.dim2d(e2b.unit_cons_from_state(sigma1, sa) + big
                     + e2b.unit_cons_from_state(sigma1, sb) + big)
        if d != 1:
            continue
        i0 = min(Ip)
        t0 = (F(W1[i0][0]), F(W1[i0][1]), F(b1[i0]))
        ok = True
        for i in Ip:
            ti = (F(W1[i][0]), F(W1[i][1]), F(b1[i]))
            if ln(*ti) != ln(*t0):
                ok = False
        if ok:
            cand = reps.canonical_line(*t0)
            res.append({"sa": sa, "sb": sb, "I": I, "Ip": Ip,
                        "cand": cand, "key": ln(*t0)})
    return res

print("\n==== census keys + sweep structural checks (R-PROD pins) ====",
      flush=True)
assert len(KEYS) == 10000 and all(
    r["n"] == i + 1 for i, r in enumerate(KEYS))
skip_ns = sorted(r["n"] for r in KEYS if r["func"] is None)
print("len(KEYS)=10000 OK; skips:", len(skip_ns),
      "first8:", skip_ns[:8])
assert SWEEP["par_match"] == 10000 and SWEEP["func_match"] == 9860
assert SWEEP["n_skips"] == 140 and SWEEP["n_corrupt"] == 247
assert SWEEP["n_clean"] == 9613
corrupt_ns = [rec["n"] for rec in SWEEP["corrupt"]]
survivors = {r["n"] for r in KEYS if r["func"] is not None}
assert len(corrupt_ns) == 247 and set(corrupt_ns) <= survivors
assert len(survivors) == 9860
print("SWEEP counts OK: 10000/9860 par/func match, 140/247/9613 "
      "skip/corrupt/clean; corrupt ⊆ survivors OK")

for n, pref in ((113, "4799637e56ee279a"), (175, "2c4e859d6ef68b88"),
                (2193, "0cb0cd5f77a65772"), (968, "0d4aeedc92225dd7"),
                (5287, "e9ed1d78ce352de1")):
    row = KEYS[n - 1]
    ok = row["par"].startswith(pref)
    print(f"n={n}: par prefix {pref} -> {ok}")
    assert ok

print("\n==== M1 / M1b hand exhibits ====", flush=True)
def m1_net(outw):
    W1 = [[F(1), F(0)], [F(0), F(1)]]
    b1 = [F(0), F(0)]
    W2 = [[F(1), F(-1)], [F(1), F(1)]]
    b2 = [F(1), F(-1)]
    return rp.Net([2, 2, 2, 1],
                   [(W1, b1), (W2, b2), ([[F(x) for x in outw]], [F(0)])])

try:
    reps.build(m1_net((1, -1)))
    print("M1: BUILD OK (UNEXPECTED)")
except AssertionError as e:
    print("M1 raises:", repr(str(e)))
rep = reps.build(m1_net((1, 1)))
walls = rep["region"]["walls"]
print("M1b: build OK; W =", len(walls), "pieces =",
      rep["region"]["pieces"], "; walls:", walls)
print("M1b: (0,1,-1) key in walls:",
      any(ln(*w) == (F(0), F(1), F(-1)) for w in walls))
fails = reps.grid_check(m1_net((1, 1)), rep, F(-4), F(4), F(1, 2))
print("M1b grid (-4,4,1/2):", len(fails), "fails")
print("M1b route((-2,1/2)):", reps.route_eval(m1_net((1, 1)), rep,
      (F(-2), F(1, 2))), "net:", reps.net_eval(m1_net((1, 1)),
      (F(-2), F(1, 2))))
print("M1b route((-2,3/2)):", reps.route_eval(m1_net((1, 1)), rep,
      (F(-2), F(3, 2))), "net:", reps.net_eval(m1_net((1, 1)),
      (F(-2), F(3, 2))))
print("M1b emission sha:", sha(rep["region"]))

print("\n==== U0 (udeep net 0) ====", flush=True)
u0 = udeep_net(0)
print("U0 W1:", u0.layers[0][0], "b1:", u0.layers[0][1])
rep = reps.build(u0)
walls = rep["region"]["walls"]
print("U0: build OK; W =", len(walls), "pieces =",
      rep["region"]["pieces"])
print("U0 walls:", walls)
print("U0: (0,0,0) literally in walls:",
      (F(0), F(0), F(0)) in walls)
_, M = tropics.certified_box(u0)
print("U0 certified M:", M)
gf = reps.grid_check(u0, rep, F(-M), F(M), F(1, 2))
print("U0 certified-box step-1/2 grid fails:", len(gf))
print("U0 emission sha:", sha(rep["region"]))
print("U0 class candidates:", json.dumps(
    class_candidates(u0), default=str))
print("U0 level-1 coincidence lines:", json.dumps(
    level1_coincidence_lines(u0), default=str))

print("\n==== census net 968 ====", flush=True)
net, pk = census_net(968)
assert KEYS[967]["par"] == pk
print("n968 par_key OK; stored func:", KEYS[967]["func"][:16], "…")
rep = reps.build(net)
walls = rep["region"]["walls"]
_, M = tropics.certified_box(net)
print("n968: build OK; W =", len(walls), "M =", M)
fails = reps.grid_check(net, rep, F(-M), F(M), F(1, 2))
print("n968 own-box step-1/2 grid fails:", len(fails))
w = (F(3, 2), F(-3, 2))
print("n968 witness", w, "routed:", reps.route_eval(net, rep, w),
      "true:", reps.net_eval(net, w))
keys_in_walls = {ln(*x) for x in walls}
print("n968 class candidates:", json.dumps(class_candidates(net),
      default=str))
for c in class_candidates(net):
    if c["n_fires"] > 0:
        print(f"  MISSING-CLASS-LINE? parent {c['s']}: cand "
              f"{c['cand']} key {c['key']} "
              f"in-walls={c['key'] in keys_in_walls} "
              f"fires={c['n_fires']} fire0={c['fire0']}")
print("n968 level-1 coincidence lines:", json.dumps(
    level1_coincidence_lines(net), default=str))

print("\n==== census net 5287 ====", flush=True)
net, pk = census_net(5287)
assert KEYS[5286]["par"] == pk
print("n5287 par_key OK; stored func:", KEYS[5286]["func"][:16], "…")
print("n5287 W1:", net.layers[0][0], "b1:", net.layers[0][1])
rep = reps.build(net)
walls = rep["region"]["walls"]
_, M = tropics.certified_box(net)
print("n5287: build OK; W =", len(walls), "M =", M)
fails = reps.grid_check(net, rep, F(-M), F(M), F(1, 2))
print("n5287 own-box step-1/2 grid fails:", len(fails))
w = (F(-4), F(-4))
print("n5287 witness", w, "routed:", reps.route_eval(net, rep, w),
      "true:", reps.net_eval(net, w))
keys_in_walls = {ln(*x) for x in walls}
print("n5287 walls keys:", keys_in_walls)
print("n5287 (2,2,1)-class key", ln(F(2), F(2), F(1)),
      "in walls:", ln(F(2), F(2), F(1)) in keys_in_walls)
print("n5287 level-1 coincidence lines:", json.dumps(
    level1_coincidence_lines(net), default=str))
print("n5287 class candidates:", json.dumps(class_candidates(net),
      default=str))

print(f"\nPIN DERIVATION DONE {time.time()-t0:.1f}s", flush=True)
