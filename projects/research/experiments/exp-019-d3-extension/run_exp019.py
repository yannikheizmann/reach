#!/usr/bin/env python3
"""Exp-019 registered run (README §4 predictions frozen before this
run; probe validated the machinery, probe-output.txt ALL_PASS).

P-A1  hand-group keys/widths match the frozen README table
P-A2  canonical realization: grid-equal + key-mirror (+ N9 identity)
P-A3  systematic pool: (i) canonical grid-equal, (ii) minimized
      grid-equal, (iii) #key-classes == #grid-signature-classes,
      (iv) within-key sampled pairs grid-equal, (v) width-0 class
      == exactly the 40 same-primitive opposite-weight pairs (f=0)
P-A4  Theorem-2 width == realized minimized width (hand + pool)
P-A5  designed collision pair: keys differ, 125/125 grid-equal,
      differ at (-1/2,0,0)
P-B1  dim3d hand instances
P-B2  G1 per-parent/glued/certified-box table
P-B3  certified-box witness (M2=100/99, M0=100, M=10198/99;
      2D-style box misses C', full box meets it; x3>=100 in C')
P-B4  embedded six nu-representatives == registered d=2 values
P-B5  embedded six D-nets == registered d=2 values

CPU, exact Fractions, no randomness. Writes results/results.json.
"""

import json
import os
import sys
import time
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d3mach as D
import probe_smoke as P

F = Fraction
rp = D.rp

FAILS = []
N_OK = 0


def check(name, cond):
    global N_OK
    if cond:
        N_OK += 1
    else:
        FAILS.append(name)
        print(f"FAIL {name}")


GRID = P.GRID


def fnet(net, p):
    return rp.forward(net, p)[0][0]


def grid_equal(netA, netB):
    return all(fnet(netA, p) == fnet(netB, p) for p in GRID)


def grid_is_zero(net):
    return all(fnet(net, p) == 0 for p in GRID)


def signature(net):
    return tuple(fnet(net, p) for p in GRID)


def key_str(k):
    def s(x):
        return str(x)
    fn, g, c = k
    return (json.dumps([[list(map(s, t[0][0])), s(t[0][1]), s(t[1])]
                        for t in fn]),
            list(map(s, g)), s(c))


results = {"run": {"date": time.strftime("%Y-%m-%d %H:%M:%S"),
                  "convention": "CPU (Apple M1), exact Fractions, "
                                "no randomness"},
           "verdicts": {}, "pool": {}, "partB": {}, "hand": {}}


def verdict(pred, cond):
    results["verdicts"][pred] = bool(cond)


def main():
    t0 = time.time()
    elapsed = lambda: f"{time.time() - t0:.1f}s"

    # ---------------------------------------------- Part A: hand groups --
    print("[hand] P-A1/P-A2/P-A4/P-A5 (frozen README tables)")
    a1 = a2 = a4 = a5 = True
    keys = {}
    widths = {}
    for name, exp, width, nets in P.GROUPS:
        ok_k = ok_c = ok_w = True
        for idx, net in enumerate(nets):
            k = D.net_key3(net)
            if k != exp:
                ok_k = False
            if D.width3(k) != width:
                ok_w = False
            cf = D.canonical_form3(k)
            cn = D.canon_net3(cf)
            if cn is None:
                if not all(fnet(net, p) == cf[1] for p in GRID):
                    ok_c = False
            else:
                if not grid_equal(net, cn) or D.net_key3(cn) != k:
                    ok_c = False
            mf, _fl = D.minimized_form3(k)
            mn = D.canon_net3(mf)
            if mn is None:
                if not all(fnet(net, p) == mf[1] for p in GRID):
                    ok_c = False
            else:
                if not grid_equal(net, mn) or len(mf[0]) != width:
                    ok_c = False
        check(f"P-A1 {name}", ok_k)
        check(f"P-A2 {name}", ok_c)
        check(f"P-A4 {name}", ok_w)
        a1 = a1 and ok_k
        a2 = a2 and ok_c
        a4 = a4 and ok_w
        keys[name] = exp
        widths[name] = width
    names = [g[0] for g in P.GROUPS]
    ok_dist = all(keys[i] != keys[j]
                  for i in names for j in names if i < j)
    check("P-A1 cross-group distinct", ok_dist)
    a1 = a1 and ok_dist
    na, nb = P.GROUPS[-2][3][0], P.GROUPS[-1][3][0]
    ka, kb = D.net_key3(na), D.net_key3(nb)
    poff = (F(-1, 2), F(0), F(0))
    ok5 = (ka != kb and grid_equal(na, nb)
           and fnet(na, poff) == 0 and fnet(nb, poff) == F(1, 2))
    check("P-A5 collision pair", ok5)
    a5 = ok5
    n9 = P.GROUPS[2][3][2]
    cf9 = D.canonical_form3(D.net_key3(n9))
    ok9 = cf9 == (tuple(sorted(
        [((F(0), F(0), F(1)), F(0), F(1)),
         ((F(1), F(0), F(0)), F(3), F(1))], key=lambda u: (u[0], u[1], u[2]))), F(-3))
    check("P-A2 E3 canon == N9", cf9 == (tuple(sorted(
        [((F(0), F(0), F(1)), F(0), F(1)),
         ((F(1), F(0), F(0)), F(3), F(1))], key=lambda u: (u[0], u[1], u[2]))), F(-3)))
    a2 = a2 and ok9
    verdict("P-A1", a1)
    verdict("P-A2", a2)
    verdict("P-A4", a4)
    verdict("P-A5", a5)
    results["hand"]["groups"] = [
        {"name": g[0],
         "key": key_str(g[1]), "width": g[2], "n_nets": len(g[3])}
        for g in P.GROUPS]
    print(f"  done ({elapsed()})")

    # ---------------------------------------------- Part A: pool --------
    print("[pool] P-A3: 80 units, 3240 nets, 125-pt grid")
    NORMS = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1),
             (0, 1, 1), (1, 1, 1), (1, -1, 0), (1, 0, -1), (0, 1, -1)]
    UNITS = [(a, b, w) for a in NORMS for b in (0, 1)
             for w in (-2, -1, 1, 2)]
    assert len(UNITS) == 80
    nets = []
    tags = []
    for i, u in enumerate(UNITS):
        nets.append(P.shallow3([u]))
        tags.append(f"u{i}")
    for i in range(80):
        for j in range(i + 1, 80):
            nets.append(P.shallow3([UNITS[i], UNITS[j]]))
            tags.append(f"u{i}+u{j}")
    assert len(nets) == 3240

    classes = {}
    sig_classes = {}
    n_canon_ok = n_mirror_ok = n_min_ok = n_min_extra = 0
    n_min_distinct = 0
    width_counts = {}
    ok_i = ok_ii = ok_iv = True
    zero_members = []
    per_net = []
    ok_resid = True
    for idx, net in enumerate(nets):
        k = D.net_key3(net)
        if k[1] != (F(0), F(0), F(0)) or k[2] != 0:
            ok_resid = False
        cf = D.canonical_form3(k)
        cn = D.canon_net3(cf)
        if cn is None:
            good = all(fnet(net, p) == cf[1] for p in GRID)
        else:
            good = grid_equal(net, cn) and D.net_key3(cn) == k
        if good:
            n_canon_ok += 1
        else:
            ok_i = False
            check(f"P-A3i {tags[idx]}", False)
        mf, _fl = D.minimized_form3(k)
        mn = D.canon_net3(mf)
        if mf != cf:
            n_min_distinct += 1
            if mn is None:
                goodm = all(fnet(net, p) == mf[1] for p in GRID)
            else:
                goodm = grid_equal(net, mn)
            if goodm:
                n_min_ok += 1
            else:
                ok_ii = False
                check(f"P-A3ii {tags[idx]}", False)
        if D.width3(k) != len(cf[0]):
            ok_ii = False
            check(f"P-A3ii width {tags[idx]}", False)
        if len(mf[0]) != D.width3(k):
            ok_ii = False
            check(f"P-A3ii minwidth {tags[idx]}", False)
        w = D.width3(k)
        width_counts[w] = width_counts.get(w, 0) + 1
        if w == 0:
            zero_members.append(idx)
        classes.setdefault(k, []).append(idx)
        sig_classes.setdefault(signature(net), []).append(idx)
        per_net.append((tags[idx], w))

    check("P-A3i canonical", ok_i)
    verdict("P-A3i", ok_i)
    check("P-A3ii minimized+width", ok_ii)
    verdict("P-A3ii", ok_ii)

    ok_iii = len(classes) == len(sig_classes)
    check("P-A3iii #classes", ok_iii)
    verdict("P-A3iii", ok_iii)

    # P-A3iv: within-key sampled pairs (deterministic, cap 2000)
    pairs_done = 0
    ok_iv = True
    CAP = 2000
    for k in sorted(classes, key=key_str):
        members = classes[k]
        for a in range(len(members)):
            for b in range(a + 1, len(members)):
                if pairs_done >= CAP:
                    break
                if not grid_equal(nets[members[a]], nets[members[b]]):
                    ok_iv = False
                    check(f"P-A3iv {tags[members[a]]}/{tags[members[b]]}",
                          False)
                pairs_done += 1
            if pairs_done >= CAP:
                break
        if pairs_done >= CAP:
            break
    check("P-A3iv sampled pairs", ok_iv)
    verdict("P-A3iv", ok_iv)

    # P-A3v: width-0 class == exactly the 40 same-primitive
    # opposite-weight pairs == f == 0 on the grid
    expected_zero = set()
    for i in range(80):
        for j in range(i + 1, 80):
            (a1r, b1r, w1r), (a2r, b2r, w2r) = UNITS[i], UNITS[j]
            if a1r == a2r and b1r == b2r and w1r == -w2r:
                expected_zero.add(f"u{i}+u{j}")
    zero_tags = {tags[i] for i in zero_members}
    ok_v = (zero_tags == expected_zero and len(zero_tags) == 40
            and all(grid_is_zero(nets[i]) for i in zero_members))
    check("P-A3v zero class", ok_v)
    verdict("P-A3v", ok_v)

    # registered derived fact (README §1): every pool unit crossing
    # => all pool keys have g = 0, c = 0 (ok_resid from the loop)
    check("P-A3 resid zero", ok_resid)

    results["pool"].update({
        "n_units": 80, "n_nets": len(nets), "grid_points": len(GRID),
        "n_key_classes": len(classes),
        "n_signature_classes": len(sig_classes),
        "width_counts": {str(k): v for k, v in sorted(width_counts.items())},
        "n_zero_class": len(zero_members),
        "n_minimized_distinct_from_canonical": n_min_distinct,
        "n_minimized_checked": n_min_ok,
        "sampled_pairs": pairs_done,
        "all_keys_residual_zero": bool(ok_resid),
    })
    cls_out = []
    for k in sorted(classes, key=key_str):
        w = D.width3(k)
        mf, _fl = D.minimized_form3(k)
        cls_out.append({
            "key": key_str(k), "width": w, "n_members": len(classes[k]),
            "min_units": len(mf[0]),
            "members": [tags[i] for i in classes[k]][:8]})
    results["pool"]["classes"] = cls_out
    print(f"  classes {len(classes)}, sig classes {len(sig_classes)}, "
          f"widths {results['pool']['width_counts']}, "
          f"zero {len(zero_members)}, pairs {pairs_done} ({elapsed()})")

    # ---------------------------------------------- Part B ---------------
    print("[B] P-B1 dim3d instances")
    B = D.BOX3
    x3f = [((0, 0, 1), 0), ((0, 0, -1), 0)]
    x1f = [((1, 0, 0), 0), ((-1, 0, 0), 0)]
    x2f = [((0, 1, 0), 0), ((0, -1, 0), 0)]
    b1_cases = [
        ("i", D.dim3d(B) == 3),
        ("ii", D.dim3d(B + x3f) == 2),
        ("iii", D.dim3d(B + x3f + x1f) == 1),
        ("iv", D.dim3d(B + x3f + x1f + x2f) == 0),
        ("v", D.dim3d(B + x3f + [((0, 0, 1), -1)]) is None),
        ("vi", D.dim3d(B + [((-1, -1, -1), -1)]) == 3),
        ("vii", D.dim3d(B + x3f + [((1, 0, -1), 0), ((-1, 0, 1), 0)]) == 1),
        ("viii", D.dim3d(B + [((0, 0, -1), 0), ((0, 0, 1), 0),
                              ((0, 0, 1), 0)]) == 2),
        ("ix", D.dim3d(B + [((0, 0, 0), 5)]) == 3),
        ("x", D.dim3d(B + [((0, 0, 0), -5)]) is None),
    ]
    ok_b1 = all(c for _n, c in b1_cases)
    for n, c in b1_cases:
        check(f"P-B1({n})", c)
    verdict("P-B1", ok_b1)

    print("[B] P-B2 G1 table")
    net = P.g1_net()
    small, big, big_cons, M, M0, M2 = D.readouts3(net, D.BOX3)
    ok_b2 = (set(small["per"].keys()) == set(P.G1_PER.keys()))
    for s, exp in P.G1_PER.items():
        v = small["per"][s]
        got = (v["cells_P"], v["cells_Q"], v["cells_live"],
               v["regions_f"], v["z_all"])
        ok_b2 = ok_b2 and got == exp
    gl = (small["P_B"], small["Q_B"], small["ref_B"], small["f_B"])
    ok_b2 = (ok_b2 and gl == P.G1_GL and M == P.G1_M and M0 == 0
             and M2 == 0
             and (big["P_B"], big["Q_B"], big["ref_B"], big["f_B"])
             == P.G1_BIG)
    check("P-B2 G1", ok_b2)
    verdict("P-B2", ok_b2)
    fa = rp.forward(net, (F(3, 2), F(0), F(0)))[0][0]
    fb = rp.forward(net, (F(1), F(0), F(2)))[0][0]
    fc = rp.forward(net, (F(2), F(0), F(1)))[0][0]
    check("P-B2 f spots", (fa, fb, fc) == (0, 3, 2))
    ok_b2 = ok_b2 and (fa, fb, fc) == (0, 3, 2)
    verdict("P-B2", ok_b2)
    results["partB"]["G1"] = {
        "per": {str(s): [v["cells_P"], v["cells_Q"], v["cells_live"],
                         v["regions_f"], v["z_all"]]
                for s, v in small["per"].items()},
        "glued": list(gl), "M": str(M), "M0": str(M0), "M2": str(M2),
        "big_glued": [big["P_B"], big["Q_B"], big["ref_B"], big["f_B"]]}

    print("[B] P-B3 certified-box witness")
    P1 = ((F(1), F(0), F(-1)), F(0))
    P2 = ((F(1), F(0), F(-99, 100)), F(1))
    box, M, M0, M2 = D.certified_box3_from_planes([P1, P2])
    Cp = [((F(1), F(0), F(-1)), F(0)), ((F(-1), F(0), F(99, 100)), F(-1))]
    ok_b3 = (M2 == F(100, 99) and M0 == 100 and M == F(10198, 99)
             and D.dim3d(Cp + D.box_cons3(F(298, 99))) is None
             and D.dim3d(Cp + box) == 3
             and D.dim3d(Cp + D.box_cons3(F(200))
                         + [((F(0), F(0), F(1)), F(99))]) is None)
    check("P-B3 witness", ok_b3)
    verdict("P-B3", ok_b3)
    results["partB"]["witness"] = {
        "M": str(M), "M0": str(M0), "M2": str(M2),
        "M_2D_style": str(F(298, 99)),
        "Cp_meets_full_box": True, "Cp_meets_2D_box": False,
        "x3_geq_100_forced": True}

    print("[B] P-B4/P-B5 embedded tables")
    ok_b4 = True
    emb_out = {}
    for nu, exp in P.NU_TABLE.items():
        sm, bg, bc, m, m0, m2 = D.readouts3(P.net_wnu3(1, 3, nu), D.BOX3)
        good = (set(sm["per"].keys()) == set(exp["per"].keys()))
        for s, e in exp["per"].items():
            v = sm["per"][s]
            good = good and (v["cells_P"], v["cells_Q"], v["cells_live"],
                             v["regions_f"], v["z_all"]) == e
        good = good and ((sm["P_B"], sm["Q_B"], sm["ref_B"], sm["f_B"])
                         == exp["gl"]) and m == exp["M"]
        good = good and ((bg["P_B"], bg["Q_B"], bg["ref_B"], bg["f_B"])
                         == exp["big"])
        check(f"P-B4 nu={nu}", good)
        ok_b4 = ok_b4 and good
        emb_out[f"nu={nu}"] = {
            "per": {str(s): [sm["per"][s]["cells_P"], sm["per"][s]["cells_Q"],
                             sm["per"][s]["cells_live"],
                             sm["per"][s]["regions_f"], sm["per"][s]["z_all"]]
                    for s in sm["per"]},
            "glued": [sm["P_B"], sm["Q_B"], sm["ref_B"], sm["f_B"]],
            "M": str(m),
            "big": [bg["P_B"], bg["Q_B"], bg["ref_B"], bg["f_B"]]}
    verdict("P-B4", ok_b4)
    ok_b5 = True
    for name, exp in P.D_TABLE.items():
        sm, bg, bc, m, m0, m2 = D.readouts3(P.dnet_D(name), D.BOX3)
        good = (set(sm["per"].keys()) == set(exp["per"].keys()))
        for s, e in exp["per"].items():
            v = sm["per"][s]
            good = good and (v["cells_P"], v["cells_Q"], v["cells_live"],
                             v["regions_f"], v["z_all"]) == e
        good = good and ((sm["P_B"], sm["Q_B"], sm["ref_B"], sm["f_B"])
                         == exp["gl"]) and m == exp["M"]
        good = good and ((bg["P_B"], bg["Q_B"], bg["ref_B"], bg["f_B"])
                         == exp["big"])
        check(f"P-B5 {name}", good)
        ok_b5 = ok_b5 and good
        emb_out[name] = {
            "per": {str(s): [sm["per"][s]["cells_P"], sm["per"][s]["cells_Q"],
                             sm["per"][s]["cells_live"],
                             sm["per"][s]["regions_f"], sm["per"][s]["z_all"]]
                    for s in sm["per"]},
            "glued": [sm["P_B"], sm["Q_B"], sm["ref_B"], sm["f_B"]],
            "M": str(m),
            "big": [bg["P_B"], bg["Q_B"], bg["ref_B"], bg["f_B"]]}
    verdict("P-B5", ok_b5)
    results["partB"]["embedded"] = emb_out

    # ------------------------------------------------ finalize ----------
    all_ok = not FAILS
    if all_ok:
        print(f"\nRUN PASS: {N_OK} checks, 0 fails ({elapsed()})")
    else:
        print(f"\nRUN FAIL: {len(FAILS)} failing checks "
              f"({N_OK} passed, {elapsed()}):")
        for f in FAILS:
            print(f"  - {f}")
    results["run"]["elapsed_seconds"] = round(time.time() - t0, 1)
    results["run"]["n_checks"] = N_OK
    results["run"]["n_fails"] = len(FAILS)
    os.makedirs("results", exist_ok=True)
    with open("results/results.json", "w") as fh:
        json.dump(results, fh, indent=1)
    print(f"results/results.json written "
          f"({os.path.getsize('results/results.json')} bytes)")
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
