#!/usr/bin/env python3
"""Exp-015: the ADMISSIBLE-SIGN CENSUS for Prop 2' (README = the frozen
pre-registration; run AFTER two probe rounds + six recorded corrections).

Universe: the exp-013 GRID (408 nu-family points) + AXIS (15 nets
N(0,delta;nu)) + MICRO (6 designed eps1-boundary nets [2,2,2,1]).

Census: for every ordered pair of the 23 predicted table-classes and
both certificate levels (FULL = Prop 2' literal: T1 all-s, T2
all-joints incl. absent=None, T3 FD terminals; FD = restricted to FD
parents/joints, image-set equality, T3 unchanged), enumerate ALL
(eps1, eps2, pi1, pi2) and collect the admissible ones.

Registered predictions: P-A table/FD classes and counts; P-B/P-C
per-pair admissible counts at both levels (+ set-equality for
same-class pairs); P-D eps1 structure (family eps1-rigidity);
P-E the forced-coset law; P-F raw vs FD-reached k2-state counts +
degenerate-only quotient claim; P-G the certificate-vs-criterion
separation; P-H the table-reduction soundness (member key-uniformity
+ point-level spot checks). Exact Fractions; CPU-only; no randomness.
"""

import importlib.util
import itertools
import json
import os
import time
from collections import Counter, defaultdict
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
EXP7 = os.path.normpath(os.path.join(HERE, "..", "exp-007-deep-frontier"))

spec7 = importlib.util.spec_from_file_location("run_exp007", os.path.join(EXP7, "run_exp007.py"))
e7 = importlib.util.module_from_spec(spec7)
spec7.loader.exec_module(e7)

rp = e7.e4.rp
deep_path_data = e7.deep_path_data
deep_fd_k2 = e7.deep_full_dim_level2_states

# ---------------------------------------------------------------- nets --


def net_wnu(w, delta, nu):
    w, delta, nu = F(w), F(delta), F(nu)
    return rp.Net([2, 2, 3, 1], [
        ([[w, F(0)], [F(0), F(1)]], [delta, F(0)]),
        ([[F(1), F(-nu)], [F(1), F(-nu)], [F(0), F(1)]], [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def micro_net(W1, W2, b2, outw):
    return rp.Net([2, 2, 2, 1], [
        ([[F(x) for x in r] for r in W1], [F(0), F(0)]),
        ([[F(x) for x in r] for r in W2], [F(x) for x in b2]),
        ([[F(x) for x in outw]], [F(0)]),
    ])


MICRO_NETS = {
    "U":  lambda: micro_net([[1, 0], [0, 1]], [[0, 1], [0, 1]], [0, 0], [1, 1]),
    "R":  lambda: micro_net([[1, 0], [0, 1]], [[1, 0], [1, 0]], [0, 0], [1, -1]),
    "ID": lambda: micro_net([[1, 0], [0, 1]], [[1, 0], [0, 1]], [5, 0], [0, 1]),
    "IL": lambda: micro_net([[1, 0], [0, 1]], [[1, 0], [0, 1]], [5, 0], [1, 1]),
    "C":  lambda: micro_net([[0, 0], [0, 1]], [[1, 1], [0, 1]], [0, 0], [1, 1]),
    "X":  lambda: micro_net([[1, 0], [0, 1]], [[1, 0], [0, 1]], [0, 0], [0, 1]),
}
MICRO_CLASS = {"U": "UC", "C": "UC", "R": "R", "ID": "ID", "IL": "IL", "X": "X"}

# ----------------------------------------------------------- structure --


def all_bits(n):
    return list(itertools.product((0, 1), repeat=n))


def xorb(e, s):
    return tuple(a ^ b for a, b in zip(e, s))


def perm(p, s):
    return tuple(s[j] for j in p)


def structure(net):
    pd = deep_path_data(net)
    n1, n2 = net.sizes[1], net.sizes[2]
    dims1 = {s: pd["dims1"][s] for s in all_bits(n1)}
    paths = {}
    for (s, t), v in pd["paths"].items():
        paths[(s, t)] = v["dim"]
    fd = {(s, t) for (s, t) in paths if dims1[s] == 2 and paths[(s, t)] == 2}
    terms = {(s, t): pd["paths"][(s, t)]["term"] for (s, t) in fd}
    return {"n1": n1, "n2": n2, "dims1": dims1, "paths": paths, "fd": fd,
            "terms": terms,
            "raw": len(set(pd["levels"][0]["trans"].values())),
            "fdk2": len(deep_fd_k2(pd)),
            "trans0": dict(pd["levels"][0]["trans"]),
            "key1": pd["key1"]}


def table_key(st):
    return (
        tuple(sorted((str(s), str(st["dims1"][s])) for s in st["dims1"])),
        tuple(sorted((str(s), str(t), str(st["paths"][(s, t)]))
                     for (s, t) in st["paths"])),
        tuple(sorted((str(s), str(t), str(st["terms"][(s, t)]))
                     for (s, t) in st["terms"])),
    )


def fd_key(st):
    return (
        tuple(sorted(str(s) for s in st["dims1"] if st["dims1"][s] == 2)),
        tuple(sorted((str(s), str(t)) for (s, t) in st["fd"])),
        tuple(sorted((str(s), str(t), str(st["terms"][(s, t)]))
                     for (s, t) in st["fd"])),
    )


def transports(A, B, level):
    """All (eps1, eps2, pi1, pi2) transporting A -> B at the given level.

    level 'full': Prop 2' LITERAL (T1 all-s, T2 all joints, T3 FD terms).
    level 'fd':   FD-restricted certificate (T1 FD parents, T2 FD joints
                  image-set equality, T3 FD terms).
    """
    if A["n1"] != B["n1"] or A["n2"] != B["n2"]:
        return []
    n1, n2 = A["n1"], A["n2"]
    fda = {s for s in all_bits(n1) if A["dims1"][s] == 2}
    fdb = {s for s in all_bits(n1) if B["dims1"][s] == 2}
    out = []
    for e1 in all_bits(n1):
        for p1 in itertools.permutations(range(n1)):
            if level == "full":
                if any(A["dims1"][s] != B["dims1"][perm(p1, xorb(e1, s))]
                       for s in all_bits(n1)):
                    continue
            else:
                if {perm(p1, xorb(e1, s)) for s in fda} != fdb:
                    continue
            for e2 in all_bits(n2):
                for p2 in itertools.permutations(range(n2)):
                    if level == "full":
                        if not all(A["paths"].get((s, t)) ==
                                   B["paths"].get((perm(p1, xorb(e1, s)),
                                                   perm(p2, xorb(e2, t))))
                                   for s in all_bits(n1) for t in all_bits(n2)):
                            continue
                    else:
                        img = {(perm(p1, xorb(e1, s)), perm(p2, xorb(e2, t)))
                               for (s, t) in A["fd"]}
                        if img != B["fd"]:
                            continue
                    if all(A["terms"][k] == B["terms"][
                            (perm(p1, xorb(e1, k[0])),
                             perm(p2, xorb(e2, k[1])))] for k in A["fd"]):
                        out.append((e1, e2, p1, p2))
    return out


# ------------------------------------------------- predicted stratum map --


def sgn(x):
    return 1 if x > 0 else (0 if x == 0 else -1)


def stratum_of(w, delta, nu):
    W = abs(w)
    if w != 0:
        if delta < -2 * W:
            return {1: "CIII-int", 0: "CIIIo-int", -1: "CIIIp-int"}[sgn(nu)]
        if delta == -2 * W:
            return {1: "CIII-edge", 0: "CIIIo-edge", -1: "CIIIp-edge"}[sgn(nu)]
        if delta < 2 * W:
            return {1: "CI", 0: "CIo", -1: "CIm"}[sgn(nu)]
        if delta == 2 * W:
            if nu > 0:
                return "CIIa-edge"
            return "CIIb-edge0" if nu == 0 else "CIIb-edge"
        if nu <= 0:
            return "CIIb-int"
        if delta < 2 * nu + 2 * W:
            return "CIIa-int"
        if delta == 2 * nu + 2 * W:
            return "CIIb-tilted"
        return "CIIb-int"
    else:
        if delta < 0:
            return {1: "CIII-int", 0: "CIIIo-int", -1: "CIIIp-int"}[sgn(nu)]
        if delta == 0:
            return {1: "origin+", 0: "origin0", -1: "origin-"}[sgn(nu)]
        if nu > 0:
            if delta < 2 * nu:
                return "CIIa-int"
            if delta == 2 * nu:
                return "tilted-axis"
        return "CIIb-int"


FD_CLASS = {
    "CI": "CI", "CIo": "CIo", "CIm": "CIm",
    "CIIa-int": "CIIa", "CIIa-edge": "CIIa",
    "CIIb-int": "CIIb", "CIIb-edge": "CIIb", "CIIb-edge0": "CIIb",
    "CIIb-tilted": "CIIb", "tilted-axis": "CIIb",
    "CIII-int": "CIII", "CIII-edge": "CIII",
    "CIIIo-int": "CIIIo", "CIIIo-edge": "CIIIo",
    "CIIIp-int": "CIIIp", "CIIIp-edge": "CIIIp",
    "origin+": "origin+", "origin0": "origin0", "origin-": "origin-",
    "UC": "UC", "R": "R", "ID": "ID", "IL": "IL", "X": "X",
}
FD_SELF = {"CI": 2, "CIo": 2, "CIm": 2, "CIIa": 2, "CIIb": 2, "CIII": 6,
           "CIIIo": 8, "CIIIp": 6, "origin+": 12, "origin0": 16,
           "origin-": 12, "UC": 4, "R": 4, "ID": 2, "IL": 1, "X": 1}

GRID_CLASSES = ["CI", "CIo", "CIm", "CIIa-int", "CIIa-edge", "CIIb-int",
                "CIIb-edge", "CIIb-edge0", "CIIb-tilted", "CIII-int",
                "CIII-edge", "CIIIo-int", "CIIIo-edge", "CIIIp-int",
                "CIIIp-edge"]
EPS1_CLASSES = {"UC": [(0, 0), (1, 0)], "R": [(0, 0), (0, 1)],
                "ID": [(0, 0), (1, 0)], "origin+": [(0, 0), (1, 0)],
                "origin0": [(0, 0), (1, 0)], "origin-": [(0, 0), (1, 0)]}

# raw / fd-reached k2-state counts per class (P-F)
RAW_PRED = {
    "CI": (4, 4), "CIo": (4, 4), "CIm": (4, 4),
    "CIIa-int": (2, 2), "CIIa-edge": (4, 2),
    "CIIb-int": (2, 2), "CIIb-edge": (4, 2), "CIIb-edge0": (4, 2),
    "CIIb-tilted": (2, 2),
    "CIII-int": (2, 2), "CIII-edge": (4, 2),
    "CIIIo-int": (2, 2), "CIIIo-edge": (4, 2),
    "CIIIp-int": (2, 2), "CIIIp-edge": (4, 2),
    "origin+": (2, 2), "origin0": (2, 2), "origin-": (2, 2),
    "tilted-axis": (2, 2), "UC": (2, 2), "R": (2, 2),
    "ID": (4, 4), "IL": (4, 4), "X": (4, 4),
}


def fd_pred(a, b):
    if a == b:
        return FD_SELF[FD_CLASS[a]]
    fa, fb = FD_CLASS[a], FD_CLASS[b]
    if fa == fb:
        return FD_SELF[fa]
    if {fa, fb} == {"CIII", "CIIIp"}:
        return 6
    if {fa, fb} == {"origin+", "origin-"}:
        return 12
    return 0


def full_pred(a, b):
    if a == b:
        return FD_SELF[FD_CLASS[a]]
    if {a, b} == {"CIII-int", "CIIIp-int"}:
        return 6
    if {a, b} == {"CIII-edge", "CIIIp-edge"}:
        return 6
    if {a, b} == {"origin+", "origin-"}:
        return 12
    return 0


def eps1_pred(a, b):
    if a == b:
        return sorted(EPS1_CLASSES.get(a, [(0, 0)]))
    if {a, b} == {"origin+", "origin-"}:
        return sorted([(0, 0), (1, 0)])
    return sorted([(0, 0)])


# ----------------------------------------------------------------- main --


def main():
    t0 = time.time()

    WS = [F(1), F(-1), F(2)]
    DS = [F(-7), F(-5), F(-4), F(-3), F(-2), F(-3, 2), F(-1), F(-1, 2), F(0),
          F(1, 2), F(1), F(3, 2), F(2), F(3), F(4), F(5), F(7)]
    NUS = [F(-2), F(-1), F(-1, 2), F(0), F(1, 2), F(1), F(3, 2), F(2)]
    GRID = [(w, d, nu) for w in WS for d in DS for nu in NUS]
    AXIS = [(F(0), F(d), F(nu)) for d in (-2, -1, 0, 1, 2) for nu in (-1, 0, 1)]

    nets, pclasses = {}, {}
    for p in GRID:
        nid = "GRID:%s,%s,%s" % p
        nets[nid] = structure(net_wnu(*p))
        pclasses[nid] = stratum_of(*p)
    for p in AXIS:
        nid = "AXIS:%s,%s,%s" % p
        nets[nid] = structure(net_wnu(*p))
        pclasses[nid] = stratum_of(*p)
    for name, mk in MICRO_NETS.items():
        nid = "MICRO:" + name
        nets[nid] = structure(mk())
        pclasses[nid] = MICRO_CLASS[name]

    t_build = time.time() - t0

    # ---- P-A: table-class partition -----------------------------------
    by_key = defaultdict(list)
    for nid, st in nets.items():
        by_key[table_key(st)].append(nid)
    pa_bad = []
    groups_per_class = Counter()
    obs_counts = Counter()
    for key, members in by_key.items():
        cls = {pclasses[m] for m in members}
        if len(cls) != 1:
            pa_bad.append({"members": sorted(members), "classes": sorted(cls)})
            continue
        c = cls.pop()
        groups_per_class[c] += 1
        obs_counts[c] += len(members)
    pred_counts = Counter(pclasses.values())
    pa_ok = (not pa_bad) and dict(pred_counts) == dict(obs_counts) \
        and set(groups_per_class.values()) == {1} and len(by_key) == 24

    # ---- P-A2: GRID FD-grouping == the 8 Thm 1' classes ----------------
    grid_ids = [nid for nid in nets if nid.startswith("GRID")]
    fd_groups = defaultdict(set)
    for nid in grid_ids:
        fd_groups[fd_key(nets[nid])].add(FD_CLASS[pclasses[nid]])
    THM1P = {"CI": 100, "CIo": 25, "CIm": 75, "CIIa": 28, "CIIb": 76,
             "CIII": 52, "CIIIo": 13, "CIIIp": 39}
    fd_grid_counts = Counter(FD_CLASS[pclasses[nid]] for nid in grid_ids)
    pa2_ok = ({len(v) for v in fd_groups.values()} == {1}
              and dict(fd_grid_counts) == THM1P
              and len(fd_groups) == 8)

    # ---- representatives ------------------------------------------------
    classes = sorted({pclasses[nid] for nid in nets})
    members = {c: sorted(nid for nid in nets if pclasses[nid] == c)
               for c in classes}
    reps = {c: members[c][0] for c in classes}
    rep_st = {c: nets[reps[c]] for c in classes}

    # member key-uniformity per class (P-H part 1)
    ph_bad = [c for c in classes
              if len({table_key(nets[m]) for m in members[c]}) != 1]

    # ---- P-B/P-C: the census ------------------------------------------
    census = {}
    pbc_bad = []
    for a in classes:
        for b in classes:
            for level in ("fd", "full"):
                adm = transports(rep_st[a], rep_st[b], level)
                census[(a, b, level)] = adm
                pred = fd_pred(a, b) if level == "fd" else full_pred(a, b)
                if len(adm) != pred:
                    pbc_bad.append({"pair": [a, b], "level": level,
                                    "predicted": pred, "observed": len(adm),
                                    "adm": sorted(map(str, adm))})

    # same-class set-equality (correction-4 law)
    seteq_bad = [c for c in classes
                 if sorted(map(str, census[(c, c, "fd")]))
                 != sorted(map(str, census[(c, c, "full")]))]

    # ---- P-D: eps1 structure -------------------------------------------
    pd_bad = []
    for a in classes:
        for b in classes:
            for level in ("fd", "full"):
                obs_set = {adm[0] for adm in census[(a, b, level)]}
                pred_set = set(map(tuple, eps1_pred(a, b)))
                ok = (obs_set <= pred_set
                      and (pred_set == {(0, 0)} or obs_set == pred_set))
                if not ok:
                    pd_bad.append({"pair": [a, b], "level": level,
                                   "predicted": sorted(map(list, pred_set)),
                                   "observed": sorted(map(list, obs_set))})
    grid_eps1_hits = [adm for pair in census if pair[0] in GRID_CLASSES
                      and pair[1] in GRID_CLASSES
                      for adm in census[pair] if adm[0] != (0, 0)]

    # ---- P-E: the forced-coset law -------------------------------------
    pe_bad, pe_cosets = [], []
    for (a, b, level), adm in census.items():
        for e1 in all_bits(rep_st[a]["n1"]):
            for p1 in itertools.permutations(range(rep_st[a]["n1"])):
                for p2 in itertools.permutations(range(rep_st[a]["n2"])):
                    S = [x[1] for x in adm if x[0] == e1 and x[2] == p1
                         and x[3] == p2]
                    if not S:
                        continue
                    s0 = S[0]
                    Fset = {xorb(s, s0) for s in S}
                    closed = all(xorb(f, g) in Fset for f in Fset for g in Fset)
                    pe_cosets.append({"pair": [a, b], "level": level,
                                      "e1": list(e1), "p1": list(p1),
                                      "p2": list(p2), "|S|": len(S),
                                      "closed": closed})
                    if not closed:
                        pe_bad.append({"pair": [a, b], "level": level,
                                       "e1": list(e1), "S": sorted(map(str, S))})

    # ---- P-F: raw / fd-reached states + degenerate-only ----------------
    pf_bad = []
    for nid, st in nets.items():
        pred = RAW_PRED[pclasses[nid]]
        if (st["raw"], st["fdk2"]) != pred:
            pf_bad.append({"net": nid, "class": pclasses[nid],
                           "predicted": list(pred),
                           "observed": [st["raw"], st["fdk2"]]})
    degen_bad = []
    degen_checked = 0
    for nid, st in nets.items():
        raw_set = set(st["trans0"].values())
        fd_set = {k for (key, s1), k in st["trans0"].items()
                  if st["dims1"][s1] == 2}
        for k in raw_set - fd_set:
            degen_checked += 1
            srcs = [s1 for (key, s1), kk in st["trans0"].items() if kk == k]
            if any(st["dims1"][s] == 2 for s in srcs):
                degen_bad.append({"net": nid, "state": str(k),
                                  "fd_sources": [str(s) for s in srcs
                                                 if st["dims1"][s] == 2]})

    # ---- P-G: the separation --------------------------------------------
    sep_pairs, sep_bad = [], []
    for fdc in {FD_CLASS[c] for c in classes}:
        tbl = [c for c in classes if FD_CLASS[c] == fdc]
        if len(tbl) < 2:
            continue
        for a in tbl:
            for b in tbl:
                if a == b:
                    continue
                fd_n = len(census[(a, b, "fd")])
                full_n = len(census[(a, b, "full")])
                sep_pairs.append({"pair": [a, b], "fd": fd_n, "full": full_n})
                if fd_n == 0 or full_n != 0:
                    sep_bad.append({"pair": [a, b], "fd": fd_n,
                                    "full": full_n})

    # ---- P-H spot checks (point-level, non-representative members) ------
    ph_spot_bad = []
    for (na, nb, cls) in (("GRID:2,-5,3/2", "GRID:-1,-3,1", "CIII-int"),
                          ("GRID:-1,-2,1", "GRID:2,-4,1", "CIII-edge")):
        ref = sorted(map(str, census[(cls, cls, "full")]))
        for level in ("fd", "full"):
            obs = sorted(map(str, transports(nets[na], nets[nb], level)))
            if obs != sorted(map(str, census[(cls, cls, level)])):
                ph_spot_bad.append({"pair": [na, nb], "level": level,
                                    "cls": cls, "observed": obs[:6]})

    # U <-> C explicit (correction 5 consequence)
    uc_bad = []
    for level in ("fd", "full"):
        aU = transports(nets["MICRO:U"], nets["MICRO:C"], level)
        aUu = transports(nets["MICRO:U"], nets["MICRO:U"], level)
        if sorted(map(str, aU)) != sorted(map(str, aUu)):
            uc_bad.append({"level": level, "UC": len(aU), "UU": len(aUu)})

    results = {
        "universe": {"nets": len(nets), "grid": len(GRID), "axis": len(AXIS),
                     "micro": len(MICRO_NETS)},
        "P_A_classes": {"n_classes": len(by_key), "pass": pa_ok,
                        "bad": pa_bad[:5],
                        "groups_per_class": dict(groups_per_class),
                        "predicted_counts": dict(pred_counts),
                        "observed_counts": dict(obs_counts)},
        "P_A2_grid_fd_grouping": {"n_groups": len(fd_groups),
                                   "counts": dict(fd_grid_counts),
                                   "pass": pa2_ok},
        "P_BC_census": {
            "pass": not pbc_bad, "n_bad": len(pbc_bad),
            "bad": pbc_bad[:10],
            "same_class_set_equality_pass": not seteq_bad,
            "seteq_bad": seteq_bad,
            "counts": {("%s>%s" % (a, b)): {lv: len(census[(a, b, lv)])
                                            for lv in ("fd", "full")}
                       for a in classes for b in classes},
            "adm_sets": {("%s>%s@%s" % (a, b, lv)): sorted(map(str, adm))
                         for (a, b, lv), adm in census.items() if adm},
        },
        "P_D_eps1": {"pass": not pd_bad, "n_bad": len(pd_bad),
                     "bad": pd_bad[:10],
                     "grid_eps1_hits": len(grid_eps1_hits)},
        "P_E_cosets": {"pass": not pe_bad, "n_bad": len(pe_bad),
                       "n_cosets_checked": len(pe_cosets),
                       "bad": pe_bad[:5],
                       "sizes": sorted({(c["|S|"], c["pair"][0] == c["pair"][1])
                                        for c in pe_cosets})},
        "P_F_states": {"pass": not pf_bad and not degen_bad,
                       "n_bad": len(pf_bad), "bad": pf_bad[:10],
                       "degenerate_only_checked": degen_checked,
                       "degenerate_only_bad": degen_bad[:5]},
        "P_G_separation": {"n_pairs": len(sep_pairs), "pass": not sep_bad,
                           "bad": sep_bad[:5]},
        "P_H_reduction": {"key_uniform_bad": ph_bad,
                          "spot_bad": ph_spot_bad, "uc_bad": uc_bad,
                          "pass": not ph_bad and not ph_spot_bad
                                  and not uc_bad},
        "cost": {"wall_seconds": round(time.time() - t0, 1),
                 "build_seconds": round(t_build, 1),
                 "arithmetic": "fractions.Fraction (exact)",
                 "randomness": "none (deterministic)"},
    }
    results["ALL_PASS"] = all([
        results["P_A_classes"]["pass"], pa2_ok,
        results["P_BC_census"]["pass"],
        results["P_BC_census"]["same_class_set_equality_pass"],
        results["P_D_eps1"]["pass"], results["P_E_cosets"]["pass"],
        results["P_F_states"]["pass"], results["P_G_separation"]["pass"],
        results["P_H_reduction"]["pass"]])

    outdir = os.path.join(HERE, "results")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "results.json"), "w") as f:
        json.dump(results, f, indent=1, default=str)

    print("universe: %d nets" % len(nets))
    print("P-A  classes: %s (bad=%d)  counts_match=%s"
          % ("PASS" if pa_ok else "FAIL", len(pa_bad), pa_ok))
    print("P-A2 grid FD-grouping: %s (8 groups: %s)"
          % ("PASS" if pa2_ok else "FAIL", pa2_ok))
    print("P-B/C census: %s (bad=%d, seteq_bad=%s)"
          % ("PASS" if not pbc_bad else "FAIL", len(pbc_bad), seteq_bad))
    print("P-D  eps1: %s (bad=%d, grid_eps1_hits=%d)"
          % ("PASS" if not pd_bad else "FAIL", len(pd_bad),
             len(grid_eps1_hits)))
    print("P-E  cosets: %s (checked=%d, bad=%d)"
          % ("PASS" if not pe_bad else "FAIL", len(pe_cosets), len(pe_bad)))
    print("P-F  states: %s (raw_bad=%d, degen_bad=%d)"
          % ("PASS" if not pf_bad and not degen_bad else "FAIL",
             len(pf_bad), len(degen_bad)))
    print("P-G  separation: %s (pairs=%d, bad=%d)"
          % ("PASS" if not sep_bad else "FAIL", len(sep_pairs),
             len(sep_bad)))
    print("P-H  reduction: %s (key=%s, spot=%s, uc=%s)"
          % ("PASS" if not ph_bad and not ph_spot_bad and not uc_bad else
             "FAIL", not ph_bad, not ph_spot_bad, not uc_bad))
    print("ALL_PASS: %s   cost: %.1fs"
          % (results["ALL_PASS"], results["cost"]["wall_seconds"]))


if __name__ == "__main__":
    main()
