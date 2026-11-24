#!/usr/bin/env python3
# λ77 FLAGGED ITEM 1+2: (1) confirm/refute the _restrict_atom sign-drop
# by exact reproduction; (2) re-audit the impact assessment — replay the
# rand13/rand28 K<=2 rescue path (ladder solve -> clean_x -> cellwise)
# and verify the all-positive-sign support claim + 0-bad under BOTH
# conventions.
import importlib.util, os, sys
from fractions import Fraction as F
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
E037 = os.path.join(ROOT, "experiments/exp-037-k3full-library-census")
OUT = open(os.path.join(HERE, "signcheck-output.txt"), "w", buffering=1)
def log(s): OUT.write(str(s) + "\n")

spec = importlib.util.spec_from_file_location("r37", E037 + "/run_exp037.py")
r37 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r37)
fc1 = r37.fc1
reps = r37.reps

# ---------- (1) SIGN-DROP COUNTEREXAMPLE, exact -------------------
# The claim: _restrict_atom returns the restriction of l = a.x + c,
# but the TRUE cell value of an active factor is s*l (fc1.atom_value,
# run_fc1.py kind "s": v = s*(a1*x1+a2*x2+c), returned when v>0).
# Minimal direct test, independent of any arrangement:
a = {"kind": "s", "form": (F(0), F(1), F(5, 6)), "s": -1}
sigma = [ -1 ]                      # line l = x2 + 5/6 is NEGATIVE in the cell
lidx = {(F(0), F(1), F(5, 6)): 0}
poly = r37._restrict_atom(a, sigma, lidx)
probe = (F(0), F(-2))               # interior of {x2 < -5/6}
pv = sum(poly[m] * probe[0] ** m[0] * probe[1] ** m[1] for m in r37.MONOS)
dv = fc1.atom_value(a, probe)
log(f"minimal counterexample: poly(probe)={pv}, direct atom_value={dv}, "
    f"sign-flipped={pv == -dv}")
assert dv > 0 and pv == -dv, "sign-drop NOT reproduced"

# same atom on rand13's real arrangement, if the form is in its library
net13, _ = fc1.random_net(13)
forms13 = fc1.dedup_forms(fc1.library_forms(net13))
frm = (F(0), F(1), F(5, 6))
if frm in [d["form"] for d in forms13]:
    lines = [d["form"] for d in forms13]
    lidx13 = {l: j for j, l in enumerate(lines)}
    atom13 = {"kind": "s", "form": frm, "s": -1}
    # find a realizable cell where the factor is active (s*sigma>0)
    found = False
    for sigma in product((1, -1), repeat=len(lines)):
        pr = r37._restrict_atom(atom13, list(sigma), lidx13)
        if pr is None:
            continue
        cons = list(r37.BOXC)
        for j, l in enumerate(lines):
            (a1, a2, c) = l
            cons.append(((-sigma[j]*a1, -sigma[j]*a2), sigma[j]*c))
        if r37.e4.dim2d(cons) != 2:
            continue
        # interior probe: witness from the exp-037 vertex machinery —
        # take the average of the cell's rational vertices
        pts = []
        from itertools import combinations as comb
        for (c1, c2) in comb(cons, 2):
            (a1, b1), (a2, b2) = c1, c2
            det = a1[0]*a2[1] - a1[1]*a2[0]
            if det == 0:
                continue
            px = (b1*a2[1] - a1[1]*b2) / det
            py = (a1[0]*b2 - b1*a2[0]) / det
            if all(q[0][0]*px + q[0][1]*py <= q[1] for q in cons):
                pts.append((px, py))
        if len(pts) < 3:
            continue
        probe = (sum(p[0] for p in pts) / len(pts),
                 sum(p[1] for p in pts) / len(pts))
        pv = sum(pr[m] * probe[0]**m[0] * probe[1]**m[1] for m in r37.MONOS)
        dv = fc1.atom_value(atom13, probe)
        if dv != 0:
            log(f"rand13 arrangement: poly(centroid)={pv}, direct={dv}, "
                f"negated={pv == -dv}, active-cell probe OK={dv > 0}")
            assert pv == -dv
            found = True
            break
    log(f"sign-drop reproduced on rand13's own arrangement: {found}")
else:
    log(f"form {frm} not in rand13's library (minimal case stands)")

# ---------- (2) RESCUE REPLAY under BOTH conventions ---------------
def signed_restrict_atom(a, sigma, lidx):
    poly = {m: F(0) for m in r37.MONOS}
    poly[(0, 0)] = F(1)
    k = a["kind"]
    if k == "c":
        return poly
    if k == "x1":
        return {(1, 0): F(1), **{m: F(0) for m in r37.MONOS if m != (1, 0)}}
    if k == "x2":
        return {(0, 1): F(1), **{m: F(0) for m in r37.MONOS if m != (0, 1)}}
    frms = ([(a["form"], a["s"])] if k == "s" else
            [(a["form1"], a["s1"]), (a["form2"], a["s2"])] if k == "p" else
            [(a["form1"], a["s1"]), (a["form2"], a["s2"]),
             (a["form3"], a["s3"])])
    for (frm_, s) in frms:
        if s * sigma[lidx[frm_]] <= 0:
            return None
        (a1, a2, c) = frm_
        a1, a2, c = s*a1, s*a2, s*c      # THE SIGN, applied
        new = {m: F(0) for m in r37.MONOS}
        for (i, jd), v in poly.items():
            if v == 0:
                continue
            if i + 1 + jd <= 3:
                new[(i+1, jd)] += v * a1
            if i + jd + 1 <= 3:
                new[(i, jd+1)] += v * a2
            new[(i, jd)] += v * c
        poly = new
    return poly

orig = r37._restrict_atom

def rescue_replay(netk):
    net, _ = fc1.random_net(netk)
    forms_all = fc1.dedup_forms(fc1.library_forms(net))
    atoms = fc1.build_atoms(forms_all)
    cons_pts = fc1.grid_points(F(-4), F(4), F(1, 2))
    ladders = [fc1.grid_points(F(-4), F(4), F(1, 4)),
               fc1.grid_points(F(-4), F(4), F(1, 8)),
               fc1.grid_points(F(-4), F(4), F(1, 16))]
    clean_x = None
    for it in range(1, 25):
        if len(cons_pts) > 3000:
            break
        ys = [reps.net_eval(net, p) for p in cons_pts]
        M = [[r37.atom_value3(a, p) for a in atoms] for p in cons_pts]
        x, piv = fc1.rref_solve(M, ys)
        if x is None:
            return None
        fails = []
        for held in ladders:
            fails = [p for p in held
                     if r37.expand(x, atoms, p) != reps.net_eval(net, p)]
            if fails:
                break
        if not fails:
            clean_x = x
            break
        cons_pts = cons_pts + fails
    if clean_x is None:
        return None
    sup = [(atoms[i]["kind"], clean_x[i]) for i in range(len(atoms))
           if clean_x[i] != 0]
    detail = []
    for i in range(len(atoms)):
        if clean_x[i] == 0:
            continue
        a = atoms[i]
        sgn = [a.get("s"), a.get("s1"), a.get("s2"), a.get("s3")]
        detail.append((a["kind"], sgn, str(clean_x[i])))
    res = {}
    for tag, fn in (("unsigned(r37-frozen)", orig),
                    ("signed", signed_restrict_atom)):
        r37._restrict_atom = fn
        ok, nc, nb = r37.cellwise_verify(net, clean_x, atoms, forms_all)
        res[tag] = (ok, nc, nb)
    r37._restrict_atom = orig
    return sup, detail, res

for netk in (13, 28):
    out = rescue_replay(netk)
    log(f"\nrand{netk} rescue replay:")
    sup, detail, res = out
    log(f"  support ({len(sup)} atoms): {detail}")
    allpos = all(all(isinstance(s, int) and s > 0
                     for s in d[1] if s is not None) for d in detail)
    log(f"  ALL-POSITIVE-SIGN support: {allpos}")
    for tag, (ok, nc, nb) in res.items():
        log(f"  cellwise [{tag}]: ok={ok} cells={nc} bad={nb}")
log("\nSIGNCHECK DONE")
