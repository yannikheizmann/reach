#!/usr/bin/env python3
"""exp-015 PRE-REGISTRATION SMOKE PROBE, ROUND 2.

Round 1 (probe_smoke.py) caught three prediction errors (recorded as
pre-run corrections in the README). This round pins the four riskiest
REMAINING hand predictions before the registration is frozen:

  R2-1  full-level AUTOMORPHISM DROPS at wall strata:
        C_III-edge full-self = 2 (fd = 6): the dim-1 (1,·) parents carry
        a live row-3 gate (dim 1 iff t3=1) that pins pi2-position-3.
        C_IIb-tilted full-self = 1 (fd = 2): the dim-0 corner joint
        ((1,1),(0,0,1)) kills even the dupe swap.
        C_IIa-edge and C_IIb-edge full-self = 2 (no drop).
        C_III^0 both strata: 8 at both levels (dupe bits wall-safe).
  R2-2  complement pair across the SAME wall stratum:
        C_III-edge <-> C_III'-edge full = 2 (fd = 6).
  R2-3  cross-stratum complement kill: C_III-int <-> C_III'-edge
        full = 0.
  R2-4  mixed wall/interior separation at C_IIa and C_IIb:
        edge/tilted vs interior members: fd = 2, full = 0.
  R2-5  the axis tilted member (0,2,1) (corner EDGE, dim 1) is its own
        table-class: full-self = 1; no full-level transport to the GRID
        tilted member (1,4,1) (corner POINT, dim 0); fd-level = 2
        (same C_IIb class).
  R2-6  origin fd-level self = 12 (matches full).
"""

import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PROBE1 = os.path.join(HERE, "probe_smoke.py")

spec = importlib.util.spec_from_file_location("probe1", PROBE1)
p1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p1)

net_wnu = p1.net_wnu
structure = p1.structure
transports = p1.transports


def main():
    n_ok = n_miss = 0

    def check(name, predicted, observed):
        nonlocal n_ok, n_miss
        ok = predicted == observed
        n_ok, n_miss = n_ok + ok, n_miss + (not ok)
        print(("OK   " if ok else "MISS ") + name + ": predicted=" +
              str(predicted) + " observed=" + str(observed))

    IIIe = structure(net_wnu(1, -2, 1))
    IIIpe = structure(net_wnu(1, -2, -1))
    IIIi = structure(net_wnu(1, -3, 1))
    IIIt = structure(net_wnu(1, 4, 1))
    IIbI = structure(net_wnu(1, 5, 1))
    IIbe = structure(net_wnu(1, 2, -1))
    IIbi = structure(net_wnu(1, 5, -1))
    IIae = structure(net_wnu(1, 2, 1))
    IIai = structure(net_wnu(1, 3, 1))
    axT = structure(net_wnu(0, 2, 1))
    axO = structure(net_wnu(0, 0, 1))

    # R2-1 automorphism drops at walls
    check("R2-1 C_III-edge self full", 2, len(transports(IIIe, IIIe, "full")))
    check("R2-1 C_III-edge self fd", 6, len(transports(IIIe, IIIe, "fd")))
    check("R2-1 C_III'-edge self full", 2, len(transports(IIIpe, IIIpe, "full")))
    check("R2-1 C_IIb-tilted self full", 1, len(transports(IIIt, IIIt, "full")))
    check("R2-1 C_IIb-tilted self fd", 2, len(transports(IIIt, IIIt, "fd")))
    check("R2-1 C_IIa-edge self full", 2, len(transports(IIae, IIae, "full")))
    check("R2-1 C_IIb-edge self full", 2, len(transports(IIbe, IIbe, "full")))
    check("R2-1 C_IIa-edge self fd", 2, len(transports(IIae, IIae, "fd")))
    check("R2-1 C_IIb-edge self fd", 2, len(transports(IIbe, IIbe, "fd")))

    # R2-2 complement across the same wall stratum
    check("R2-2 C_III-edge <-> C_III'-edge full", 2,
          len(transports(IIIe, IIIpe, "full")))
    check("R2-2 reverse direction full", 2,
          len(transports(IIIpe, IIIe, "full")))
    check("R2-2 C_III-edge <-> C_III'-edge fd", 6,
          len(transports(IIIe, IIIpe, "fd")))

    # R2-3 cross-stratum complement kill
    check("R2-3 C_III-int <-> C_III'-edge full", 0,
          len(transports(IIIi, IIIpe, "full")))
    check("R2-3 C_III-edge <-> C_III'-int full", 0,
          len(transports(IIIe, structure(net_wnu(1, -3, -1)), "full")))

    # R2-4 mixed wall/interior separations (C_IIa, C_IIb)
    check("R2-4 C_IIa edge/int fd", 2, len(transports(IIae, IIai, "fd")))
    check("R2-4 C_IIa edge/int full", 0, len(transports(IIae, IIai, "full")))
    check("R2-4 C_IIb tilted/int fd", 2, len(transports(IIIt, IIbI, "fd")))
    check("R2-4 C_IIb tilted/int full", 0, len(transports(IIIt, IIbI, "full")))
    check("R2-4 C_IIb edge/int fd", 2, len(transports(IIbe, IIbi, "fd")))
    check("R2-4 C_IIb edge/int full", 0, len(transports(IIbe, IIbi, "full")))

    # R2-5 axis tilted member is its own table-class
    check("R2-5 axis-tilted self full", 1, len(transports(axT, axT, "full")))
    check("R2-5 axis-tilted self fd", 2, len(transports(axT, axT, "fd")))
    check("R2-5 axis-tilted <-> GRID-tilted fd (same class)", 2,
          len(transports(axT, IIIt, "fd")))
    check("R2-5 axis-tilted <-> GRID-tilted full (own class)", 0,
          len(transports(axT, IIIt, "full")))

    # R2-6 origin fd-level
    check("R2-6 origin nu=1 self fd", 12, len(transports(axO, axO, "fd")))

    print("\n%d OK, %d MISS" % (n_ok, n_miss))


if __name__ == "__main__":
    main()
