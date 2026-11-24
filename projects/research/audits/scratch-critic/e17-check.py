#!/usr/bin/env python3
"""E17 adversarial audit of exp-017 tropics.py vs the reference
machinery (exp-014 analyze / exp-002b / exp-004 / exp-007).

Checks:
  [X1] tropical_box(small) vs exp-014.analyze per-parent and global
       (cells/z/paths/law, f_B vs f_regions) on six + 408 grid +
       generic probes (W1 generic, n2 in {2,3,4,5}, dead rows, zero
       forms, constant rows, duplicate rows, b3 != 0, strip parents).
  [X2] certificate stress: certified big box vs a ~100x larger box:
       P_B, Q_B, ref_B, f_B, per-parent live structure, pruned_hull
       survivors must all agree.
  [X3] masked-form algebra probe-point check + mutation tests of the
       in-tropical_box sig2 cross-assert (provided vs absent states).
  [X4] n1=3 concrete instance probing certified_box's hard-coded
       `for i in range(2)` u-line collection (tropics.py:294).
"""
import importlib.util
import os
import time
from fractions import Fraction
from itertools import product

F = Fraction
ROOT = "/Users/yannikheizmann/github/research"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


T = _load("tropics", os.path.join(
    ROOT, "experiments/exp-017-tropical-sizes-probe/tropics.py"))
e13 = _load("run_exp013", os.path.join(
    ROOT, "experiments/exp-013-nu-family-phase-diagram/run_exp013.py"))
e14 = _load("run_exp014", os.path.join(
    ROOT, "experiments/exp-014-exact-structure-sizes-e2/run_exp014.py"))
e16 = _load("run_exp016", os.path.join(
    ROOT, "experiments/exp-016-fourth-mechanism-probe/run_exp016.py"))
rp = T.rp
SMALL = rp.box_constraints(2)
FAILS = []
NOTES = []


def box_cons(M):
    return [((F(1), F(0)), M), ((F(-1), F(0)), M),
            ((F(0), F(1)), M), ((F(0), F(-1)), M)]


# ------------------------------------------------------------- X1 ----

def compare_014(net, tag):
    small = T.tropical_box(net, SMALL, with_paths=True)
    r = e14.analyze(net)
    pa = small["per"]
    pb = {eval(k): v for k, v in r["parents"].items()}
    if set(pa) != set(pb):
        FAILS.append(f"{tag}: parent sets differ: "
                     f"{sorted(map(str, pa))} vs {sorted(map(str, pb))}")
    for s in set(pa) & set(pb):
        a = (pa[s]["cells_all"], pa[s]["z_all"], pa[s]["paths_s"],
             pa[s]["law_ok"])
        b = (pb[s]["cells"], pb[s]["z"], pb[s]["paths"], pb[s]["law_ok"])
        if a != b:
            FAILS.append(f"{tag}: parent {s}: tropics {a} vs exp014 {b}")
    if small["f_B"] != r["f_regions"]:
        FAILS.append(f"{tag}: f_B {small['f_B']} vs f_regions "
                     f"{r['f_regions']}")
    if small["fd_total"] != r["fd_paths"]:
        FAILS.append(f"{tag}: fd_total {small['fd_total']} vs "
                     f"{r['fd_paths']}")
    if not small["law_all_ok"]:
        FAILS.append(f"{tag}: law_all_ok False")
    return small


# ------------------------------------------------------------- X2 ----

def cert_check(net, tag, factor=100, slack=10 ** 4):
    big_cons, M = T.certified_box(net)
    big = T.tropical_box(net, big_cons, with_paths=False)
    Mh = factor * M + slack
    huge = T.tropical_box(net, box_cons(Mh), with_paths=False)
    keys = ("P_B", "Q_B", "ref_B", "f_B")
    gv = tuple(big[k] for k in keys)
    hv = tuple(huge[k] for k in keys)
    if gv != hv:
        FAILS.append(f"{tag}: CERTIFICATE FAIL M={M}: {keys} "
                     f"{gv} vs huge({Mh}) {hv}")
    ka, kh = big["per"], huge["per"]
    if set(ka) != set(kh):
        FAILS.append(f"{tag}: CERTIFICATE parents at M={M}: "
                     f"{sorted(map(str, ka))} vs huge {sorted(map(str, kh))}")
    for s in set(ka) & set(kh):
        va = (ka[s]["cells_P"], ka[s]["cells_Q"],
              ka[s]["cells_live"], ka[s]["regions_f"])
        vh = (kh[s]["cells_P"], kh[s]["cells_Q"],
              kh[s]["cells_live"], kh[s]["regions_f"])
        if va != vh:
            FAILS.append(f"{tag}: CERTIFICATE parent {s} at M={M}: "
                         f"{va} vs huge {vh}")
    wts = {j: F(net.layers[2][0][0][j]) for j in big["Jp"]}
    for s in set(ka) & set(kh):
        sa = T.pruned_hull(big["sigma1"], big["forms_all"], s,
                           big["Jp"], wts, big_cons)
        sh = T.pruned_hull(huge["sigma1"], huge["forms_all"], s,
                           huge["Jp"], wts, box_cons(Mh))
        if sa != sh:
            FAILS.append(f"{tag}: CERTIFICATE hull survivors at {s}: "
                         f"{sa} vs {sh}")
    # cells_all is NOT certificate-scoped (dead-row z-lines are
    # deliberately not collected); record any drift as a note only.
    for s in set(ka) & set(kh):
        if ka[s]["cells_all"] != kh[s]["cells_all"]:
            NOTES.append(f"{tag}: cells_all drift big vs huge at {s} "
                         f"({ka[s]['cells_all']} vs {kh[s]['cells_all']}) "
                         f"- dead-row lines, out of certificate scope")
    return M, big, huge


# ------------------------------------------------------------- X3 ----

def algebra_probe(net, tag):
    """masked_forms_direct == (sum_{s_i=1} W2[j][i]*W1[i],
    b2[j] + sum_{s_i=1} W2[j][i]*b1[i]) at probe points."""
    W1, b1 = net.layers[0]
    W2, b2 = net.layers[1]
    forms_all = T.masked_forms_direct(net)
    probes = [(F(0), F(0)), (F(1), F(-1)), (F(5, 3), F(-7, 2)),
              (F(100), F(-250)), (F(-37), F(11, 7))]
    for s, forms in forms_all.items():
        for j, ((r0, r1), bb) in enumerate(forms):
            for (x1, x2) in probes:
                acc = F(b2[j])
                for i in range(net.sizes[1]):
                    if s[i] == 1:
                        acc += F(W2[j][i]) * (F(W1[i][0]) * x1
                                               + F(W1[i][1]) * x2
                                               + F(b1[i]))
                if acc != r0 * x1 + r1 * x2 + bb:
                    FAILS.append(f"{tag}: algebra probe fails at s={s}, "
                                 f"j={j}, x={(x1, x2)}")


def machinery_census(net):
    pd = T.deep_path_data(net)
    key1 = pd["key1"]
    states = list(product((0, 1), repeat=net.sizes[1]))
    provided = [s for s in states
                if (key1, s) in pd["levels"][0]["trans"]]
    absent = [s for s in states if s not in provided]
    return provided, absent


def mutation_tests():
    """The sig2 cross-assert in tropical_box must fire for
    machinery-provided states and only for those."""
    for name in ("D4", "D5", "D1"):
        net = e16.NETS[name]
        provided, absent = machinery_census(net)
        print(f"  {name}: machinery provides {len(provided)}/"
              f"{2 ** net.sizes[1]} states; absent: {absent}")
        if not provided:
            continue
        orig = T.masked_forms_direct

        def corrupt(states_):
            def f(net_):
                out = dict(orig(net_))
                for st in states_:
                    forms = list(out[st])
                    (r0, r1), bb = forms[0]
                    forms[0] = ((r0, r1), bb + F(1))
                    out[st] = forms
                return out
            return f

        T.masked_forms_direct = corrupt([provided[0]])
        try:
            T.tropical_box(net, SMALL, with_paths=True)
            FAILS.append(f"MUTATION {name}: corrupting provided state "
                         f"{provided[0]} did NOT trigger the sig2 assert")
        except AssertionError:
            pass
        finally:
            T.masked_forms_direct = orig
        if absent:
            T.masked_forms_direct = corrupt([absent[0]])
            try:
                T.tropical_box(net, SMALL, with_paths=True)
            except AssertionError:
                FAILS.append(f"MUTATION {name}: corrupting ABSENT state "
                             f"{absent[0]} triggered the assert")
            finally:
                T.masked_forms_direct = orig


# ------------------------------------------------------------- X4 ----

def patched_certified_box(net):
    """certified_box with the one-line fix: u-lines for ALL level-1
    rows (net.sizes[1]) instead of range(2)."""
    forms_all = T.masked_forms_direct(net)
    n2 = net.sizes[2]
    outw = T.net_outw(net)
    Jp = [j for j in range(n2) if outw[j] > 0]
    Jm = [j for j in range(n2) if outw[j] < 0]
    live = sorted(set(Jp) | set(Jm))
    W0, b0 = net.layers[0]
    lines = []
    for i in range(net.sizes[1]):          # <-- the fix
        lines.append((F(W0[i][0]), F(W0[i][1]), F(-b0[i])))
    for s, forms in forms_all.items():
        for j in live:
            (r, bb) = forms[j]
            if r != (0, 0):
                lines.append((r[0], r[1], -bb))
        for rows, wts in ((Jp, {j: outw[j] for j in Jp}),
                          (Jm, {j: -outw[j] for j in Jm})):
            ms = T._monomials(forms, rows, wts)
            for (ra, ba), (rb, bb) in T.combinations(ms, 2):
                d0 = ra[0] - rb[0]
                d1 = ra[1] - rb[1]
                if (d0, d1) != (0, 0):
                    lines.append((d0, d1, bb - ba))
    lines = list(dict.fromkeys(lines))
    M0 = F(0)
    M2 = F(0)
    for (a1, a2, c) in lines:
        if a1 != 0:
            M2 = max(M2, abs(c / a1))
        if a2 != 0:
            M2 = max(M2, abs(c / a2))
    for (a1, a2, c1), (b1, b2, c2) in T.combinations(lines, 2):
        det = a1 * b2 - a2 * b1
        if det == 0:
            continue
        x = (c1 * b2 - a2 * c2) / det
        y = (a1 * c2 - c1 * b1) / det
        M0 = max(M0, abs(x), abs(y))
    M = F(2) + M0 + M2
    return box_cons(M), M


def n1_ge_3_probe():
    """Concrete [2,3,1,1] instance: u3-line far out, only reachable
    through level-1 row 2, which certified_box's range(2) skips."""
    net = rp.Net([2, 3, 1, 1], [
        ([[F(1), F(0)], [F(0), F(1)], [F(1), F(1)]],
         [F(0), F(0), F(-500)]),
        ([[F(0), F(0), F(1)]], [F(500)]),
        ([[F(1)]], [F(0)]),
    ])
    tag = "n1=3-instance"
    # machinery conventions still mirror exp-014 on the small box
    compare_014(net, tag)
    big_cons, M = T.certified_box(net)
    big = T.tropical_box(net, big_cons, with_paths=False)
    Mh = 2000
    huge = T.tropical_box(net, box_cons(F(Mh)), with_paths=False)
    pbig, phuge = big["P_B"], huge["P_B"]
    print(f"  n1=3 instance: certified M={M}, P_B(certified)={pbig}, "
          f"P_B(box 2000)={phuge}  (hand-computed truth: 2)")
    if pbig == phuge:
        NOTES.append(f"{tag}: certified box coincidentally sufficed "
                     f"(M={M})")
    else:
        NOTES.append(f"{tag}: certified M={M} gives P_B={pbig} but a "
                     f"2000-box gives {phuge}: certified_box is "
                     f"SILENTLY WRONG for n1=3 (range(2) at "
                     f"tropics.py:294 misses the u3-line)")
    # the one-line fix repairs it
    pcons, pM = patched_certified_box(net)
    pbig2 = T.tropical_box(net, pcons, with_paths=False)
    if pbig2["P_B"] != phuge:
        FAILS.append(f"{tag}: patched certified_box M={pM} still wrong:"
                     f" {pbig2['P_B']} vs {phuge}")
    else:
        print(f"  patched certified_box M={pM} -> P_B={pbig2['P_B']} "
              f"== 2000-box: one-line fix confirmed")
    # and an even larger box must not change the huge answer
    mega = T.tropical_box(net, box_cons(F(10 ** 6)), with_paths=False)
    if mega["P_B"] != phuge:
        FAILS.append(f"{tag}: 2000-box vs 10^6-box disagree "
                     f"({phuge} vs {mega['P_B']})")


# ------------------------------------------------------------- main --

def main():
    t0 = time.time()
    print("[X3] algebra probe + machinery census + mutation tests")
    for name in ("D1", "D2", "D3", "D4", "D5"):
        algebra_probe(e16.NETS[name], f"six-{name}")
    mutation_tests()

    print("[X1/X2] the six")
    for name in ("D1", "D1p", "D2", "D3", "D4", "D5"):
        net = e16.NETS[name]
        compare_014(net, f"six-{name}")
        M, big, huge = cert_check(net, f"six-{name}")
        algebra_probe(net, f"six-{name}")
        print(f"  {name}: M={M} ok")

    print("[X1/X2] generic probes (outside the 3-row family)")
    G = {}
    G["G1-generic"] = rp.Net([2, 2, 3, 1], [
        ([[F(1), F(1)], [F(1), F(-1)]], [F(1), F(-2)]),
        ([[F(2), F(-1), F(0)], [F(1), F(1), F(1)], [F(-1), F(2), F(0)]],
         [F(-3), F(1), F(2)]),
        ([[F(2), F(-3), F(0)]], [F(5)]),
    ])
    G["G2-parallel"] = rp.Net([2, 2, 4, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(1), F(1)], [F(2), F(2)], [F(1), F(0)], [F(0), F(0)]],
         [F(0), F(1), F(-2), F(3)]),
        ([[F(1), F(-1), F(2), F(0)]], [F(-1)]),
    ])
    G["G3-stripparent"] = rp.Net([2, 2, 2, 1], [
        ([[F(1), F(0)], [F(-1), F(0)]], [F(1), F(1)]),
        ([[F(1), F(1)], [F(0), F(1)]], [F(0), F(-5)]),
        ([[F(1), F(1)]], [F(0)]),
    ])
    G["G4-dups"] = rp.Net([2, 2, 3, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(1), F(-1)], [F(1), F(-1)], [F(0), F(0)]],
         [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(0)]], [F(0)]),
    ])
    G["G5-wide"] = rp.Net([2, 2, 5, 1], [
        ([[F(0), F(1)], [F(1), F(0)]], [F(-1), F(2)]),
        ([[F(1), F(2), F(0), F(-1), F(3)],
          [F(0), F(0), F(0), F(0), F(0)],
          [F(2), F(1), F(1), F(1), F(-1)],
          [F(1), F(1), F(-1), F(-2), F(0)],
          [F(0), F(1), F(2), F(-1), F(1)]],
         [F(1), F(0), F(-2), F(3), F(-4)]),
        ([[F(1), F(2), F(-3), F(0), F(4)]], [F(7)]),
    ])
    G["G6-noQ"] = rp.Net([2, 2, 2, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(1), F(2)], [F(3), F(-1)]], [F(1), F(1)]),
        ([[F(1), F(1)]], [F(0)]),
    ])
    G["G7-tiny"] = rp.Net([2, 2, 1, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(1), F(-1)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])
    for tag, net in G.items():
        compare_014(net, tag)
        cert_check(net, tag)
        algebra_probe(net, tag)
        print(f"  {tag}: ok")

    print("[X4] n1=3 hard-code probe")
    n1_ge_3_probe()

    print("[X1/X2] 408-net nu-family grid (this takes a while)")
    grid = [(w, d, nu) for w in e13.WS for d in e13.DS for nu in e13.NUS]
    assert len(grid) == 408
    for idx, p in enumerate(grid):
        tag = f"grid{p}"
        net = e13.net_wnu(*p)
        compare_014(net, tag)
        cert_check(net, tag)
        if (idx + 1) % 100 == 0:
            print(f"  {idx + 1}/408 ({time.time() - t0:.1f}s)")

    print(f"\nNOTES ({len(NOTES)}):")
    for n in NOTES:
        print(f"  - {n}")
    print(f"FAILS ({len(FAILS)}):")
    for f_ in FAILS:
        print(f"  - {f_}")
    print(f"total {time.time() - t0:.1f}s")
    print("AUDIT_SCRIPT_VERDICT: " +
          ("CLEAN" if not FAILS else f"{len(FAILS)} FAIL(S)"))


if __name__ == "__main__":
    main()
