#!/usr/bin/env python3
# λ66 chunk A, item (3) — δ-wall set re-derivation from exp-013's frozen
# cell_of + off-wall (i)=∅ verification on sampled members by DIRECT
# comparison of the frozen structure()/reps.build() data (my own
# comparison code implementing prereg §4 / PIN-6's (i) definition).
from fractions import Fraction as F
from itertools import product
import importlib.util, os, json

EXP = "/Users/yannikheizmann/github/research/experiments"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


reps = _load("reps", os.path.join(EXP, "exp-018-exact-rep-efficiency/reps.py"))
e13 = _load("run_exp013", os.path.join(EXP, "exp-013-nu-family-phase-diagram/run_exp013.py"))
e15 = _load("run_exp015", os.path.join(EXP, "exp-015-admissible-sign-census/run_exp015.py"))
e22probe = _load("probe_e22", os.path.join(EXP, "exp-022-general-unit-walls/probe.py"))

structure = e15.structure
struct_key = e22probe.struct_key
net_wnu = e13.net_wnu
cell_of = e13.cell_of
WS, DS, NUS = e13.WS, e13.DS, e13.NUS

# ---------- (3a) wall set from frozen cell_of: machine verification ----
print("=== (3a) δ-wall set {±2|w|} ∪ {2ν+2|w| iff ν>0} from frozen cell_of ===")
bad = []
for w in WS:
    for nu in NUS:
        W = abs(w)
        walls = sorted({F(2) * W, F(-2) * W} | ({2 * nu + 2 * W} if nu > 0 else set()))
        pts = [F(-100), F(-30)] + walls + [F(30), F(100)]
        # constancy on each open interval between consecutive test points
        # around walls; sample two interior points per interval
        for a, b in zip(walls, walls[1:]):
            m = (a + b) / 2
            if cell_of(w, m - F(1, 7), nu) != cell_of(w, m + F(1, 7), nu):
                bad.append(("interval-change", w, nu, m))
        # below the smallest wall and above the largest
        lo = walls[0]
        if cell_of(w, lo - 1, nu) != cell_of(w, lo - 9, nu):
            bad.append(("left-interval", w, nu))
        hi = walls[-1]
        if cell_of(w, hi + 1, nu) != cell_of(w, hi + 9, nu):
            bad.append(("right-interval", w, nu))
        # each registered wall is a REAL class-change point
        for x in walls:
            e = F(1, 100)
            if cell_of(w, x - e, nu) == cell_of(w, x + e, nu):
                bad.append(("dead-wall", w, nu, x))
print(f"wall-set scan over WS×NUS ({len(WS)*len(NUS)} (w,ν) pairs): "
      f"violations: {bad if bad else 'NONE'}")
print("   (each registered wall flips cell_of; class constant between walls)")

# also: every family member's stored wall_set matches this derivation
stored = json.load(open(os.path.join(
    EXP, "exp-029-terminal-sheaf-census/results-e029.json")))
recs = {r["member"]: r for r in stored["records"]}
mism = []
for w in WS:
    for d in DS:
        for nu in NUS:
            W = abs(w)
            walls = sorted({F(2) * W, F(-2) * W}
                           | ({2 * nu + 2 * W} if nu > 0 else set()))
            nm = f"fam(w={w},d={d},nu={nu})"
            if recs[nm]["wall_set"] != [str(x) for x in walls]:
                mism.append(nm)
            dmin = min(abs(d - x) for x in walls)
            if recs[nm]["d_min"] != str(dmin):
                mism.append((nm, "d_min"))
            eps = F(1, 12) if dmin == 0 else dmin / 2
            if recs[nm]["eps"] != str(eps):
                mism.append((nm, "eps"))
print(f"stored wall_set/d_min/eps vs my derivation: {mism if mism else 'ALL 408 MATCH'}")

# ---------- (3b) off-wall (i)=∅ on sampled members ---------------------
print("\n=== (3b) off-wall (i)=∅ by direct frozen-data comparison ===")


def i_components(netA, netB):
    """My own implementation of the (i) comparison (prereg §4, PIN-6):
    struct_key, dims1, paths, fd, and reps pieces/wall-count/table-size/
    per_parent/n_cells/cell-key-set.  Returns (i_empty, detail)."""
    stA, stB = structure(netA), structure(netB)
    det = {}
    det["struct_key"] = struct_key(stA) == struct_key(stB)
    det["dims1"] = stA["dims1"] == stB["dims1"]
    det["paths"] = stA["paths"] == stB["paths"]
    det["fd"] = stA["fd"] == stB["fd"]
    rA, rB = reps.build(netA), reps.build(netB)
    det["pieces"] = rA["region"]["pieces"] == rB["region"]["pieces"]
    det["wall_count"] = len(rA["region"]["walls"]) == len(rB["region"]["walls"])
    det["table_size"] = len(rA["region"]["table"]) == len(rB["region"]["table"])
    det["per_parent"] = (rA["cells_rep"]["per_parent"]
                         == rB["cells_rep"]["per_parent"])
    det["n_cells"] = rA["n_cells"] == rB["n_cells"]
    cellsA, _, _ = None, None, None
    # cell key set (s, combo): re-derive via reps' enumeration primitives
    tropics = reps.tropics
    e2b = reps.e2b
    e4 = reps.e4
    def keys_of(net):
        sigma1 = tropics.net_sigma1(net)
        forms_all = tropics.masked_forms_direct(net)
        big, _ = tropics.certified_box(net)
        outw = tropics.net_outw(net)
        n2 = net.sizes[2]
        live = [j for j in range(n2) if outw[j] != 0]
        wF = {j: outw[j] for j in live}
        out = set()
        for s in sorted(forms_all.keys()):
            forms = forms_all[s]
            cons1 = e2b.unit_cons_from_state(sigma1, s) + big
            if e4.dim2d(cons1) != 2:
                continue
            cL, _ = tropics.subset_cells(forms, live, wF, cons1)
            for c in cL:
                out.add((s, c["combo"]))
        return out
    det["cell_keys"] = keys_of(netA) == keys_of(netB)
    # (ii) sanity: the perturbation DID change arithmetic data
    changed_terms = [k for k in stA["terms"]
                     if stB["terms"].get(k) != stA["terms"][k]]
    walls_moved = [wd for wd in rA["region"]["walls"]
                   if wd not in rB["region"]["walls"]]
    i_empty = all(det.values())
    return i_empty, det, len(changed_terms), len(walls_moved)


SAMPLE = [
    ("fam(w=1,d=3,nu=1)", F(1), F(3), F(1)),
    ("fam(w=2,d=-7,nu=-2)", F(2), F(-7), F(-2)),
    ("fam(w=-1,d=-3/2,nu=-1/2)", F(-1), F(-3, 2), F(-1, 2)),
    ("fam(w=1,d=0,nu=1)", F(1), F(0), F(1)),
]
for nm, w, d, nu in SAMPLE:
    W = abs(w)
    walls = sorted({2 * W, -2 * W} | ({2 * nu + 2 * W} if nu > 0 else set()))
    dmin = min(abs(d - x) for x in walls)
    net = net_wnu(w, d, nu)
    rec = recs[nm]
    for tag, eps in [("certified", dmin / 2), ("adversarial-tiny", F(1, 100))]:
        net2 = net_wnu(w, d + eps, nu)
        ie, det, nterms, nwalls = i_components(net, net2)
        st_ok = "MATCH" if ie == rec["pert_eps"]["i_empty"] else "MISMATCH-stored"
        print(f"{nm} eps={eps} ({tag}): (i)=∅: {ie} "
              f"[stored pert_eps.i_empty={rec['pert_eps']['i_empty']}: {st_ok}] "
              f"components={ {k: v for k, v in det.items()} } "
              f"(ii): {nterms} terms changed, {nwalls} wall lines moved")
