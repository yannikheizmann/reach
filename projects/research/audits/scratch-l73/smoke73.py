import importlib.util, sys, time
from fractions import Fraction as F
sys.path.insert(0, 'audits/scratch-l73')
import common73 as C

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m

fc1 = load("fc1", "experiments/exp-028-hinge-expansions/run_fc1.py")
r37 = load("r37", "experiments/exp-037-k3full-library-census/run_exp037.py")
reps = fc1.reps

for k in (1, 2, 13, 25, 30):
    net, pars = fc1.random_net(k)
    mine = C.lcg_params(k)
    assert [F(s) for s in pars["b1"]] == list(mine["b1"]), (k, "b1")
    assert [[F(s) for s in row] for row in pars["W2"]] == [list(r) for r in mine["W2"]], (k, "W2")
    assert [F(s) for s in pars["b2"]] == list(mine["b2"])
    assert [F(s) for s in pars["outw"]] == list(mine["outw"])
    # net_eval agreement on a mixed grid incl. kink points
    for p in [(F(-4), F(-4)), (F(0), F(0)), (F(1, 3), F(-7, 2)),
              (F(11, 8), F(31, 8)), (F(2), F(-3)), (F(-4), F(4))]:
        assert C.net_eval(mine, p) == reps.net_eval(net, p), (k, p)
    # library / dedup agreement
    raw_f = fc1.library_forms(net)
    raw_m = C.library_forms(mine)
    assert [(str(a), str(b), str(c)) for (a, b, c, t) in raw_f] == \
           [(str(a), str(b), str(c)) for (a, b, c) in raw_m], (k, "raw")
    fa = fc1.dedup_forms(raw_f)
    fm = C.dedup_forms(raw_m)
    assert [d["form"] for d in fa] == [d["form"] for d in fm], (k, "forms")
    # atom set equality (as multisets of signatures)
    a_f = r37.build_atoms3(fa)
    a_m = C.build_atoms3(fm)
    assert len(a_f) == len(a_m)
    def sig(a):
        kk = a["kind"]
        if kk == "c": return ("c",)
        if kk == "x1": return ("x1",)
        if kk == "x2": return ("x2",)
        def g(a, key, alt):
            return a.get(key, a.get(alt))
        if kk == "s": return ("s", g(a, "form", "f"), a["s"])
        if kk == "p":
            fs = sorted([(g(a, "form1", "f1"), a["s1"]), (g(a, "form2", "f2"), a["s2"])])
            return ("p", fs[0][0], fs[0][1], fs[1][0], fs[1][1])
        fs = sorted([(g(a, "form1", "f1"), a["s1"]), (g(a, "form2", "f2"), a["s2"]), (g(a, "form3", "f3"), a["s3"])])
        return ("t", fs[0][0], fs[0][1], fs[1][0], fs[1][1], fs[2][0], fs[2][1])
    assert sorted(map(sig, a_f)) == sorted(map(sig, a_m)), (k, "atoms")
    # atom VALUE agreement on sample points (all kinds incl. boundary)
    import random
    rnd = random.Random(1)
    sf = {sig(a): a for a in a_f}
    sm = {sig(a): a for a in a_m}
    for _ in range(60):
        p = (F(rnd.randint(-40, 40), 8), F(rnd.randint(-40, 40), 8))
        for s in list(sf)[:5] + list(sf)[len(sf) // 2:len(sf) // 2 + 5] + list(sf)[-5:]:
            assert r37.atom_value3(sf[s], p) == C.atom_value3(sm[s], p), (k, s, p)
    print("net %02d OK: forms=%d atoms=%d (registered %s)" %
          (k, len(fm), len(a_m), len(a_m)))

# rref cross-check on random exact systems
rnd = random.Random(7)
for trial in range(20):
    nr, nc = rnd.randint(2, 8), rnd.randint(2, 8)
    M = [[F(rnd.randint(-5, 5)) for _ in range(nc)] for _ in range(nr)]
    y = [F(rnd.randint(-5, 5)) for _ in range(nr)]
    x1_, p1_ = fc1.rref_solve(M, y)
    x2_, p2_ = C.rref_solve(M, y)
    assert (x1_ is None) == (x2_ is None)
    if x1_ is not None:
        assert x1_ == x2_ and p1_ == p2_, trial
print("rref cross-check: 20/20 identical")

# cell machinery cross-check vs frozen cellwise_verify on rand01 (counts)
net1, _ = fc1.random_net(1)
mine1 = C.lcg_params(1)
fa = C.dedup_forms(C.library_forms(mine1))
n_cells = 0
verts_hist = {}
for sigma, lidx, pts, trip in C.full_cells(fa):
    n_cells += 1
    verts_hist[len(pts)] = verts_hist.get(len(pts), 0) + 1
print("rand01 full cells (mine):", n_cells, "vertex histogram:", verts_hist)
ok, nc_f, bad_f = r37.cellwise_verify(net1, [F(0)] * 1565,
                                      r37.build_atoms3(fc1.dedup_forms(fc1.library_forms(net1))),
                                      fc1.dedup_forms(fc1.library_forms(net1)))
print("rand01 cells (frozen):", nc_f)
print("SMOKE OK")
