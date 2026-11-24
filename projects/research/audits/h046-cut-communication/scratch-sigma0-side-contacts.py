#!/usr/bin/env python3
"""scratch-sigma0-side-contacts.py — ADJUDICATION-SUPPORT
SCRATCH (not a registered probe; no claims booked from it).

Question: does the P7 closing formula's sigma0 race set (which
uses the corner-crossing norm B_cross for the C00 cell's
contacts) ever face a C00-side RAY contact on the 14 corpus
survivors? A C00-V positive-length contact on {u=0, v<0}
requires lo(I_sigma0) = 0 (some b2[j]=0 with the strip form
nonpositive toward u=0+); symmetric for C00-H on {v=0, u<0}.
Reports per net/class: lo(I), lo(J) for sigma = sigma0, V/H
aliveness, and whether any class could exercise the side-contact
case. Pure diagnostic on the landed P7 unit.
"""
import importlib.util
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


H7 = _load("h046_p7", os.path.join(HERE, "h046p7_probe.py"))
P4 = H7.P4
CEN = H7.CEN

FRESH = [(3, [0, 1, 15]), (4, [42, 75, 78, 83]),
         (8, [4, 6, 15, 34, 78])]


def sigma0_report(net_t, tag):
    dims, layers = net_t
    k2 = dims[2]
    (W1, b1), (W2, b2) = layers[0], layers[1]
    Au, Bu, Cu = F(W1[0][0]), F(W1[0][1]), F(b1[0])
    Av, Bv, Cv = F(W1[1][0]), F(W1[1][1]), F(b1[1])
    det = Au * Bv - Bu * Av
    assert det != 0
    sigma0 = tuple(1 if F(b2[j]) > 0 else 0 for j in range(k2))
    # zero-bias units with negative strip direction (the
    # lo(I)=0 enablers): b2[j]==0 and W2[j][0] <= 0 (V side),
    # b2[j]==0 and W2[j][1] <= 0 (H side)
    enablers_v = [j for j in range(k2)
                  if F(b2[j]) == 0 and F(W2[j][0]) <= 0]
    enablers_h = [j for j in range(k2)
                  if F(b2[j]) == 0 and F(W2[j][1]) <= 0]

    def side_interval(coef_idx, sigma):
        lo, hi = F(0), None
        for j in range(k2):
            a = F(W2[j][coef_idx])
            b = F(b2[j])
            s = sigma[j]
            if a == 0:
                if (s == 1 and b <= 0) or (s == 0 and b > 0):
                    return None
                continue
            r = -b / a
            if (s == 1) == (a > 0):
                if r > lo:
                    lo = r
            else:
                hi = r if hi is None else min(hi, r)
        if hi is not None and lo >= hi:
            return None
        return (lo, hi)

    I = side_interval(0, sigma0)
    J = side_interval(1, sigma0)
    out = {"tag": tag, "k2": k2, "sigma0": sigma0,
           "I_sigma0": None if I is None else [str(I[0]),
                                                str(I[1])],
           "J_sigma0": None if J is None else [str(J[0]),
                                               str(J[1])],
           "loI_zero": bool(I is not None and I[0] == 0),
           "loJ_zero": bool(J is not None and J[0] == 0),
           "enablers_v": enablers_v, "enablers_h": enablers_h,
           "zero_bias_units": sum(1 for j in range(k2)
                                  if F(b2[j]) == 0)}
    return out


def main():
    reports = []
    arms = P4.build_arms()
    s92 = next(n for (a, t, ta, k, n) in arms
               if t == "bump-k1z2-s92")
    s18 = next(n for (a, t, ta, k, n) in arms
               if t == "rnd-[2, 2, 12, 1]-s18")
    reports.append(sigma0_report(P4.to_p1_net(s92),
                                 "bump-k1z2-s92"))
    reports.append(sigma0_report(P4.to_p1_net(s18),
                                 "rnd-[2,2,12,1]-s18"))
    for ci, (k2v, sis) in enumerate(FRESH):
        for si in sis:
            seed = 70000 + 1000 * ci + si
            reports.append(sigma0_report(
                P4.to_p1_net(CEN.random_net([2, 2, k2v, 1],
                                            seed)),
                "rnd-[2,2,%d,1]-s%d" % (k2v, si)))
    n_zero_lo = 0
    for r in reports:
        flag = (r["loI_zero"] or r["loJ_zero"]
                or r["zero_bias_units"] > 0)
        if r["loI_zero"] or r["loJ_zero"]:
            n_zero_lo += 1
        print("%-22s k2=%-2d zeros=%d loI0=%s loJ0=%s "
              "I=%s J=%s%s"
              % (r["tag"], r["k2"], r["zero_bias_units"],
                 r["loI_zero"], r["loJ_zero"], r["I_sigma0"],
                 r["J_sigma0"], "  <== SIDE-CONTACT-POSSIBLE"
                 if flag else ""))
    print()
    print("nets with lo(I/J_sigma0)=0 (side-contact "
          "enabler): %d/14" % n_zero_lo)
    print("nets with ANY zero bias unit: %d/14"
          % sum(1 for r in reports
                if r["zero_bias_units"] > 0))


if __name__ == "__main__":
    main()
