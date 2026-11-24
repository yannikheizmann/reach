#!/usr/bin/env python3
"""l74: which object makes the FC-P3 prereg's parallel-class census
{(0,3):6,(0,2):7,(0,1):8,(1,3):3,(1,2):3,(1,1):1} + '18/28 no
parallel classes' come out true?  Candidates:
 (a) region walls (done in struct run: {(0,1):2,(1,1):7,(2,2):10,(2,3):9});
 (b) deduped LIBRARY forms (exp-037 universe, 10-11 forms);
 (c) walls, counting a parallel class only if size>=3;
 (d) walls, 'no parallel classes' among TRIPLE-point walls only.
Exact; seconds-scale.
"""
import importlib.util, os
from fractions import Fraction as F

HERE = ("/Users/yannikheizmann/github/research/experiments/"
        "exp-038-dualpair-forms-census")
E028 = ("/Users/yannikheizmann/github/research/experiments/"
        "exp-028-hinge-expansions")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


fc1 = _load("fc1", os.path.join(E028, "run_fc1.py"))
m38 = _load("m38", os.path.join(HERE, "run_exp038.py"))
reps = fc1.reps
NETS = m38.NETS


def _ab(l):
    if isinstance(l, dict):
        (a, b, c) = l["form"]
    elif len(l) == 4:
        (a, b, c, _t) = l
    else:
        (a, b, c) = l
    return F(a), F(b)


def npar(lines):
    dirs = {}
    for l in lines:
        a, b = _ab(l)
        key = (a / b, F(1)) if b != 0 else (F(1), F(0))
        dirs.setdefault(key, []).append(l)
    return sum(1 for v in dirs.values() if len(v) >= 2)


def npar3(lines):
    dirs = {}
    for l in lines:
        a, b = _ab(l)
        key = (a / b, F(1)) if b != 0 else (F(1), F(0))
        dirs.setdefault(key, []).append(l)
    return sum(1 for v in dirs.values() if len(v) >= 3)


for label, fn in [
        ("library forms", lambda net: fc1.dedup_forms(
            list(fc1.library_forms(net)))),
        ("walls", lambda net: [tuple(w) for w in
         reps.build(net)["region"]["walls"]])]:
    cen = {}
    for netk in NETS:
        net, _ = fc1.random_net(netk)
        lines = fn(net)
        walls = [tuple(w) for w in reps.build(net)["region"]["walls"]]
        triples = m38.wall_triple_points(walls)
        key = (npar(lines), len(triples))
        cen[key] = cen.get(key, 0) + 1
    print(label, "->", dict(sorted(cen.items())))

# size>=3 variant on walls
cen = {}
for netk in NETS:
    net, _ = fc1.random_net(netk)
    walls = [tuple(w) for w in reps.build(net)["region"]["walls"]]
    triples = m38.wall_triple_points(walls)
    key = (npar3(walls), len(triples))
    cen[key] = cen.get(key, 0) + 1
print("walls, classes of size>=3 ->", dict(sorted(cen.items())))
print("prereg claim:", "{(0,3):6,(0,2):7,(0,1):8,(1,3):3,(1,2):3,(1,1):1}")
