#!/usr/bin/env python3
"""lambda76 chunk A audit, items (iii) and (iv).

(iii) codim-1 stratum: construct a Mechanism-A counterexample with
      w_j = (0, alpha) (outer unit reading only inner unit 2);
      re-run the 6-point b2_2 family independently; scan the frozen
      exp-027 419-net universe for stratum membership vs injectivity.
(iv)  C4: (a) does the frozen exp-028 random_net nonzero rule cover
      ALL W2 and outw entries? (b) is the exp-027 census universe
      really generator-EXCLUDED from the stratum? (c) census
      injectivity from results.json + sample recomputation.
"""
import importlib.util
import json
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/Users/yannikheizmann/github/research"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


fd27 = _load("fd27", REPO + "/experiments/exp-027-reduced-wall-dags/run_fd27.py")
rp = fd27.rp
reps = fd27.reps


def region_of(net):
    return reps.build(net)["region"]


def inj_stats(net):
    r = region_of(net)
    t = r["table"]
    return (len(t), len(set(t.values())), r["pieces"],
            len(set(r["terms"])))


def star(w2rows, b2, outw, b1=(0, 0)):
    return rp.Net([2, 2, 2, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(b1[0]), F(b1[1])]),
        ([[F(a) for a in r] for r in w2rows], [F(v) for v in b2]),
        ([[F(a) for a in outw]], [F(0)]),
    ])


print("== (iii-a) Mechanism-A instance with w_j = (0, alpha) ==")
# outer unit 1 reads ONLY inner unit 2: W2 row (0, 1).
cands = [
    ("(0,1),(1,-1), b2=(0,-1), outw=(1,1)",
     star([[0, 1], [1, -1]], [0, -1], [1, 1])),
    ("(0,-1),(1,-1), b2=(0,-1), outw=(1,1)",
     star([[0, -1], [1, -1]], [0, -1], [1, 1])),
    ("(0,2),(1,-1), b2=(0,-1), outw=(1,1)",
     star([[0, 2], [1, -1]], [0, -1], [1, 1])),
    ("(0,1),(1,1), b2=(0,-1), outw=(1,1)",
     star([[0, 1], [1, 1]], [0, -1], [1, 1])),
    ("(0,1),(1,-2), b2=(0,-1), outw=(2,1)",
     star([[0, 1], [1, -2]], [0, -1], [2, 1])),
]
found = None
for name, net in cands:
    np_, nt, P, dt = inj_stats(net)
    noninj = (np_ != nt)
    print("  %s : %d patterns -> %d piece-ids (P=%d, distinct terms=%d)"
          " non-injective=%s" % (name, np_, nt, P, dt, noninj))
    if noninj and found is None:
        found = (name, net, (np_, nt, P, dt))
assert found is not None, "no (0,alpha) non-injective instance found"
name, net0, st = found
print("  => (0,alpha) Mechanism-A instance CONFIRMED: %s (%d->%d)"
      % (name, st[0], st[1]))

print()
print("== (iii-b) 6-point b2_2 family, independent re-run ==")
def build_star(b22):
    return star([[1, 0], [1, -1]], [0, b22], [1, 1])


ok = 0
for b22 in (F(-2), F(-1), F(-1, 2), F(-3), F(-1, 4), F(-5)):
    np_, nt, P, dt = inj_stats(build_star(b22))
    noninj = (np_ != nt)
    ok += noninj
    print("  b2_2=%s : %d patterns -> %d terms, non-injective=%s"
          % (b22, np_, nt, noninj))
print("  family non-injective: %d/6" % ok)

print()
print("== (iii-c)/(iv-b) stratum membership of the 419-net census ==")
# stratum (Mechanism-A locus): some LIVE outer unit (outw != 0) whose
# W2 row has exactly one nonzero entry.  Also record any zero W2
# entries at all and dead outer units.
nets = fd27.all_nets()
print("universe size: %d" % len(nets))
on_stratum = {"family": [], "six": [], "X": []}
zero_entry = {"family": 0, "six": 0, "X": 0}
for name, net in nets:
    grp = ("family" if name.startswith("fam(") else
           "six" if name.startswith("six-") else "X")
    outw = net.layers[2][0][0]
    W2 = net.layers[1][0]
    ze = any(v == 0 for row in W2 for v in row)
    if ze:
        zero_entry[grp] += 1
    for j in range(len(W2)):
        if outw[j] != 0 and sum(1 for v in W2[j] if v != 0) == 1:
            on_stratum[grp].append(name)
            break
for grp in ("family", "six", "X"):
    print("  %s: nets with a zero W2 entry: %d; ON the Mechanism-A "
          "stratum (live outer row reading exactly one inner unit): %d "
          "(e.g. %s)" % (grp, zero_entry[grp], len(on_stratum[grp]),
                         on_stratum[grp][:3]))
all_on = sum(len(v) for v in on_stratum.values())
print("  TOTAL on-stratum census nets: %d / %d" % (all_on, len(nets)))

print()
print("== (iv-a) exp-028 random_net nonzero rule, ALL W2/outw entries ==")
fc1 = _load("fc1", REPO + "/experiments/exp-028-hinge-expansions/run_fc1.py")
bad = 0
for k in range(1, 31):
    net, pars = fc1.random_net(k)
    W2 = net.layers[1][0]
    outw = net.layers[2][0][0]
    for row in W2:
        for v in row:
            if v == 0:
                bad += 1
    for v in outw:
        if v == 0:
            bad += 1
print("random_net(1..30): zero W2/outw entries found: %d "
      "(b1/b2 zeros are allowed by the rule and irrelevant to the "
      "stratum)" % bad)

print()
print("== (iv-c)/(vi-b) census injectivity: results.json ==")
res = json.load(open(REPO + "/experiments/exp-027-reduced-wall-dags/"
                     "results.json"))
print("records: %d" % len(res))
n_ok_tab = sum(1 for r in res if r["table_size"] == r["P"])
n_ok_T = sum(1 for r in res if r["T"] == r["P"])
n_ok_all = sum(1 for r in res
               if r["table_size"] == r["P"] == r["T"])
print("|table|==P: %d/%d ; T==P: %d/%d ; all three equal: %d/%d"
      % (n_ok_tab, len(res), n_ok_T, len(res), n_ok_all, len(res)))

print()
print("== (iv-d) sample recomputation with the FROZEN machinery ==")
byname = {n: net for n, net in nets}
sample = ["fam(1,-7,-2)", "fam(-1,0,0)", "six-D1", "six-D3", "six-D5",
          "X1", "X2", "X3", "X4"]
for name in sample:
    net = byname[name]
    r = region_of(net)
    t = r["table"]
    line = ("%s: |S|=%d P=%d distinct-terms=%d one-term-per-comp=%s" %
            (name, len(t), r["pieces"], len(set(r["terms"])),
             len(r["terms"]) == len(set(r["terms"]))))
    on = name in on_stratum["family"] + on_stratum["six"] + on_stratum["X"]
    print("  %s ; on-stratum=%s ; pattern-injective=%s ; "
          "maxpiece-term-injective=%s"
          % (line, on, len(t) == r["pieces"],
             len(set(t.values())) == r["pieces"]
             and len(set(r["terms"])) == r["pieces"]))
