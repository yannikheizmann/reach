#!/usr/bin/env python3
"""exp-021 run-1 FAIL diagnosis: per-parent k/C + distinct forms for
the discrepant nets. Diagnostic only; does not touch any artifact."""
import sys
from fractions import Fraction as F

sys.path.insert(0, ".")
import reps3 as R


def dump(w, d, nu, builder=R.net_wnu3):
    net = builder(w, d, nu)
    rep = R.build3(net)
    print(f"=== {builder.__name__} ({w},{d},{nu})  "
          f"sum_k={rep['cells_rep']['sum_k']} "
          f"sum_c={rep['cells_rep']['sum_c']} "
          f"bytesC={rep['cells_rep']['bytes']}")
    for s, v in rep["cells_rep"]["per_parent"].items():
        print(f"  parent {s}: k={v[0]} C={v[1]}")
    # distinct forms per parent (recompute)
    sigma1 = R.D3.net_sigma1(net)
    forms_all = R.D3.masked_forms_direct3(net)
    big, M, _, _ = R.D3.certified_box3(net)
    n2 = net.sizes[2]
    outw = [F(x) for x in net.layers[2][0][0]]
    live = sorted(j for j in range(n2) if outw[j] != 0)
    for s in sorted(forms_all.keys()):
        forms = forms_all[s]
        cons1 = R.D3.unit_cons3(sigma1, s) + big
        if R.D3.dim3d(cons1) != 3:
            print(f"  parent {s}: NOT full-dim (skipped)")
            continue
        dist = R.distinct_live_forms(forms, live)
        print(f"  parent {s} forms: "
              f"{[([str(c) for c in r], str(bb)) for (r, bb) in dist]}")


dump(-1, -5, -1)
dump(-1, -2, -1)
dump(-1, -3, -1)
dump(-1, -3, F(-1, 2))
dump(1, -5, -1)
