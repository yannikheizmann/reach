"""λ71 S1 — cohort invariants, independent event-taxonomy re-derivation
comparison, benchmark.  Item (i) groundwork.

Independent derivation (from first principles; W1 pinned = identity, so
w12 = W1[0][1] = 0 and the u2 kink line is horizontal x2 = -b1v):

 small box B = [-2,2]^2;  u1 kink line L1: x1 = -b10/w (vertical, w != 0);
 z_j|(1,1): row (W2j0*w, W2j1), bias c_j = W2j0*b10 + W2j1*b1v + b2j;
 z_j|(1,0): vertical x1 = -(W2j0*b10 + b2j)/(W2j0*w);
 z_j|(0,1): horizontal FIXED x2 = -(W2j1*b1v + b2j)/W2j1;
 z_j|(0,0): none.

 True event families in w (all others are persistent-or-never in w):
  E1  : |b10/w| = 2            (L1 exits box; also L1-vertex edge crossings)
  E2a : z_j|(1,1) through box corners (+-2, +-2)
  E2b : z_j|(1,1) through (+-2, -b1v)  ==  E2(1,0) family (identical values)
  E2c : z_j|(1,1) ^ z_k|(1,1) through x1 = +-2   (E2cross)
  E0  : w = 0 (ALL parallelism/coincidence/coplanarity/presence/surv
        degeneracies concentrate here; E4 fires iff b10 != 0)
 The registered E3 formula (-db/d1) predicts extra values not derived
 from any true degeneracy — checked below to be over-prediction only.
"""
import json
import time
from fractions import Fraction as F
from itertools import combinations
import sys
sys.path.insert(0, "/Users/yannikheizmann/github/research/audits/scratch-l71")
from common import fc1, r35, canon_at_w, EPS


def my_events(net):
    """Independent predicted-event set (values only)."""
    (_, b1) = net.layers[0]
    W2, b2 = net.layers[1]
    outw = [x for x in net.layers[2][0][0]]
    J = [j for j in range(len(W2)) if outw[j] != 0]
    b10, b1v = b1[0], b1[1]
    assert net.layers[0][0] == [[1, 0], [0, 1]], "W1 not identity"
    ev = set()
    # E1: |b10| = 2|w|
    ev |= {b10 / 2, -b10 / 2}
    c = {j: W2[j][0] * b10 + W2[j][1] * b1v + b2[j] for j in range(len(W2))}
    for j in J:
        # E2a/E2b: z_j|(1,1) through (x, y), x=+-2, y in {-b1v, +-2}
        for x in (F(-2), F(2)):
            for y in (-b1v, F(-2), F(2)):
                ev.add(F(-(W2[j][1] * y + c[j]), W2[j][0] * x))
    # E2c: z_j ^ z_k at x1 = +-2
    for j, k in combinations(J, 2):
        det0 = W2[j][0] * W2[j][1] - W2[j][1] * W2[j][0] * 0  # placeholder
    for j, k in combinations(J, 2):
        det0 = W2[j][0] * W2[k][1] - W2[j][1] * W2[k][0]
        if det0 == 0:
            continue
        num0 = -c[j] * W2[k][1] + c[k] * W2[j][1]
        ev.add(F(num0, 2 * det0))
        ev.add(F(num0, -2 * det0))
    # E0 cluster at w=0
    ev.add(F(0))
    return ev


def main():
    res = json.load(open(
        "/Users/yannikheizmann/github/research/"
        "experiments/exp-035-w11-wall-carrier/results-e035.json"))
    print("== cohort invariants (30 nets) ==")
    bad = 0
    zero_b10 = []
    zero_b2 = []
    for k in range(1, 31):
        net, meta = fc1.random_net(k)
        W1, b1 = net.layers[0]
        assert net.sizes == [2, 2, 2, 1]
        if W1 != [[1, 0], [0, 1]]:
            print(f"  k={k}: W1 != I: {W1}")
            bad += 1
        if b1[0] == 0:
            zero_b10.append(k)
        if net.layers[1][1][0] == 0 or net.layers[1][1][1] == 0:
            zero_b2.append(k)
        if all(x != 0 for x in net.layers[2][0][0]) is False:
            print(f"  k={k}: zero outw")
            bad += 1
    print(f"  W1 == I for all 30 (mismatches: {bad}); "
          f"nets with b10 == 0: {zero_b10}; nets with a zero b2j: {zero_b2}")

    print("\n== independent event-set cross-check vs registered "
          "predicted_events ==")
    only_r35 = []   # registered but not in my derivation
    only_mine = []  # in my derivation but not registered  (UNDER-prediction)
    tag_of_extra = {}
    for k in range(1, 31):
        net, _ = fc1.random_net(k)
        mine = {v for v in my_events(net) if abs(v) <= 6}
        reg = {v for v in r35.predicted_events(net) if abs(v) <= 6}
        for v in mine - reg:
            only_mine.append((k, str(v)))
        for v in reg - mine:
            tags = r35.predicted_events(net)[v]
            tag_of_extra.setdefault(frozenset(tags), []).append((k, str(v)))
    print(f"  my-derived events MISSING from registered set: {only_mine}")
    print(f"  registered extras (not in my derivation), grouped by tag:")
    for tags, exs in sorted(tag_of_extra.items(),
                            key=lambda kv: len(kv[1]), reverse=True):
        print(f"    tags={sorted(tags)}: {len(exs)} values, e.g. "
              f"{exs[:4]}")

    print("\n== registered events outside |w|>2 (potential far walls) ==")
    far = []
    for k in range(1, 31):
        for s in res["nets"][str(k)]["events_in_range"]:
            if abs(F(s)) > 2:
                far.append((k, s))
    print(f"  {len(far)} predicted events with |v|>2; sample {far[:10]}")

    print("\n== benchmark canon_at_w ==")
    net, _ = fc1.random_net(1)
    t0 = time.time()
    for w in (F(1, 16), F(-3), F(41, 16)):
        canon_at_w(net, w)
    print(f"  3 canon evals in {time.time()-t0:.2f}s "
          f"(incl. import warmup)")


if __name__ == "__main__":
    main()
