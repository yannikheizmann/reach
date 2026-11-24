"""exp-047 FC-P4 EXECUTOR — the K=4 additive census + per-net
grade-uniformity datum.

REGISTERED **NOT LAUNCHED** (2026-11-20, before any run).  Frozen
prereg: knowledge/frontiers/FC/PREREGISTRATION-FC-P4.md.  Queue
position: LAST in the frozen serial order (after exp-046); never
auto-jumps, never launched concurrently with any other job.

STATUS: DRAFT.  Complete layers (mirroring the first-hand-verified
window-8 K=4/K=5 probes in audits/scratch-k5-rung/k5_probe.py and
the census driver in exp-038's run_exp038.py):
  [x] K<=4 atom layer (build_atoms4 / atom_value4 / expand4):
      fc1 K<=2 + r37 triples + quads (q, 4 forms, 16 sign variants)
  [x] the exp-037 grid ladder (1/2 base; 1/4, 1/8, 1/16 held-out;
      caps 40 iterations / 4000 points) with the dual-certificate
      extraction + DIRECT verification (every atom annihilated,
      integral f = 1)
  [x] census skeleton over the 28 exp-037-certified nets
      (rand13/28 excluded from the primary; N/A rows in the
      secondary datum)

REMAINING BEFORE ANY RUN (K2-gate demand; main() REFUSES to run
the census while open):
  [ ] SECONDARY ARM: deterministic K<=3 certificate replay (r37
      ladder) + evaluation against every quad atom; record the
      surviving fraction per net

CLOSED 2026-11-20 on KNOWN data only (see audits/
FINDING-2026-11-20-restriction-sign-drop.md): MONOS4 (written
SIGNED — the registered restriction drops factor signs),
cross-validation A (rand13 PASSES, same cell count), cross-validation
B (perturbation FAILS), self-test S (all four kinds agree with
direct evaluation), comparison C (the unsigned variant's record).

Cell-check import mechanics (queue-readiness-2026-11-20 obs-5,
verbatim binding): the witness-scan fast checks live in
exp-038's run_exp038b.py (cell_witness_map line 74,
cellwise_verify_fast 193, cellwise_falsifiers_fast 232) —
importing run_exp038b executes its patch block (m38.r37 / m38.cont)
which is fine, but the FC-P4 cell path MUST route through those
patched objects or it silently reverts to the infeasible 2^n
sign-pattern enumeration (the window-8 smoke hang was exactly
this miss; warning verbatim at run_exp038b.py:296ff).
"""
import importlib.util
import os
import time
from fractions import Fraction as F
from itertools import combinations, product

HERE = os.path.dirname(os.path.abspath(__file__))
E037 = ("/Users/yannikheizmann/github/research/experiments/"
        "exp-037-k3full-library-census")
E038 = ("/Users/yannikheizmann/github/research/experiments/"
        "exp-038-dualpair-forms-census")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


r37 = _load("r37", os.path.join(E037, "run_exp037.py"))
fc1 = r37.fc1
reps = fc1.reps

# the exp-038b layer: witness-scan cell machinery + the patched
# namespaces (m38.r37 / m38.cont carry the FAST cell checks)
m38b = _load("m38b", os.path.join(E038, "run_exp038b.py"))

# the 28 exp-037-certified nets (same list/order as exp-038's census;
# rand13/28 are NOT in this list — they are K<=2-representable)
NETS = [2, 3, 5, 6, 15, 22, 23, 27, 30,
        7, 8, 9, 10, 11, 12, 14, 16, 17, 18, 19, 20, 21, 24, 26, 29,
        1, 4, 25]
# secondary-datum rows recorded as N/A (no K<=3 certificate exists)
SECONDARY_NA = [13, 28]

TODO_OPEN = []
# CLOSED 2026-11-20 (before any run, on KNOWN data only):
#   MONOS4 degree-<=4 restriction extension — written SIGNED (the
#     registered r37._restrict_atom drops factor signs; see
#     audits/FINDING-2026-11-20-restriction-sign-drop.md).
#   cross-validation A (rand13 known-good PASSES, 35 cells, 0 bad,
#     same cell count as degree-<=3 machinery) — PASSED.
#   cross-validation B (perturbed candidate FAILS, 35 bad both
#     machineries) — PASSED.  Plus beyond-prereg SELF-TEST S
#     (signed polynomials agree with direct evaluation, all four
#     kinds s/p/t/q) and COMPARISON C (unsigned variant kept only
#     as the finding's record).
#   secondary arm — written 2026-11-20 (verbatim mirror of the
#     exp-037 run_net loop at run_exp037.py:198-272, dual
#     extraction + direct verification built in; quad evaluation
#     against the certificate's support).  First execution happens
#     INSIDE the registered run, guarded by the rand02 banked-data
#     assertion (5280 quads, 1380 surviving — the window-8
#     grade-uniformity refutation); a mismatch HALTS the census.

LAUNCHED = False  # flip to True ONLY when the frozen queue reaches
# FC-P4-run (after exp-046; never auto-jumps; one-line queue edit)


def k3_replay_cert(net, forms_all):
    """Secondary arm, step 1: deterministic K<=3 certificate replay
    — VERBATIM mirror of the exp-037 registered ladder
    (run_exp037.py:198-272: 25-iter/3000-pt caps, held-out fails
    extension, transposed dual extraction, direct verification).
    Returns (lam, cons_pts, status); lam is None for
    LADDER-CLEAN/CAP (no certificate exists)."""
    atoms = r37.build_atoms3(forms_all)
    cons_pts = fc1.grid_points(F(-4), F(4), F(1, 2))
    ladders = [fc1.grid_points(F(-4), F(4), F(1, 4)),
               fc1.grid_points(F(-4), F(4), F(1, 8)),
               fc1.grid_points(F(-4), F(4), F(1, 16))]
    for it in range(1, 25):
        if len(cons_pts) > 3000:
            return None, cons_pts, "CAP"
        ys = [reps.net_eval(net, p) for p in cons_pts]
        M = [[r37.atom_value3(a, p) for a in atoms] for p in cons_pts]
        x, piv = fc1.rref_solve(M, ys)
        if x is None:
            A = [[M[r][c] for r in range(len(cons_pts))]
                 for c in range(len(atoms))]
            A.append(list(ys))
            b = [F(0)] * len(atoms) + [F(1)]
            lam, _ = fc1.rref_solve(A, b)
            assert lam is not None, \
                "dual solve INCONSISTENT — duality breach (HALT-worthy)"
            bad_atoms = sum(
                1 for c in range(len(atoms))
                if sum(w * M[i][c] for i, w in enumerate(lam)
                       if w != 0) != 0)
            fy = sum(w * ys[i] for i, w in enumerate(lam) if w != 0)
            assert bad_atoms == 0 and fy == 1, \
                "replayed K<=3 certificate failed direct verification"
            return lam, cons_pts, "INCONSISTENT"
        fails = []
        for held in ladders:
            fails = [p for p in held
                     if r37.expand(x, atoms, p) != reps.net_eval(net, p)]
            if fails:
                break
        if not fails:
            return None, cons_pts, "LADDER-CLEAN"
        cons_pts = cons_pts + fails
    return None, cons_pts, "CAP"


def quad_surviving_fraction(lam, cons_pts, forms_all):
    """Secondary arm, step 2: the grade-uniformity datum — the
    fraction of the net's quad atoms NOT annihilated by the
    replayed K<=3 certificate measure (the WEAK registered claim:
    the specific mu_3 does not lift; per the frozen prereg's
    secondary question)."""
    sup = [(cons_pts[i], lam[i]) for i in range(len(cons_pts))
           if lam[i] != 0]
    nf = len(forms_all)
    n_quad = 0
    n_surv = 0
    for (i, j, k, l) in combinations(range(nf), 4):
        d = [forms_all[m]["form"] for m in (i, j, k, l)]
        for sg in product((1, -1), repeat=4):
            atom = {"kind": "q", "form1": d[0], "s1": sg[0],
                    "form2": d[1], "s2": sg[1],
                    "form3": d[2], "s3": sg[2],
                    "form4": d[3], "s4": sg[3]}
            n_quad += 1
            if sum(w * atom_value4(atom, p) for (p, w) in sup) != 0:
                n_surv += 1
    return n_surv, n_quad

# ---------------------------------------------------------------------------
# MONOS4: the degree-<=4 cell-wise restriction extension (K2-gate TODO 1).
# Mirrors r37._restrict_atom verbatim (exp-037 run_exp037.py:99-134) with the
# degree cap raised 3 -> 4 and the kind-"q" branch added; cross-validated
# below before any census run.
# ---------------------------------------------------------------------------
MONOS4 = [(i, j) for i in range(5) for j in range(5) if i + j <= 4]


def _restrict_atom4(a, sigma, lidx):
    """The atom's exact polynomial restriction to a cell with hinge
    sign pattern sigma, in MONOS4 (degree <= 4); None if some ReLU
    factor is zero there."""
    poly = {m: F(0) for m in MONOS4}
    poly[(0, 0)] = F(1)
    k = a["kind"]
    if k == "c":
        return poly
    if k == "x1":
        return {(1, 0): F(1), **{m: F(0) for m in MONOS4
                                 if m != (1, 0)}}
    if k == "x2":
        return {(0, 1): F(1), **{m: F(0) for m in MONOS4
                                 if m != (0, 1)}}
    if k == "s":
        frms = [(a["form"], a["s"])]
    elif k == "p":
        frms = [(a["form1"], a["s1"]), (a["form2"], a["s2"])]
    elif k == "t":
        frms = [(a["form1"], a["s1"]), (a["form2"], a["s2"]),
                (a["form3"], a["s3"])]
    else:  # kind "q" — the new degree-4 branch
        frms = [(a["form1"], a["s1"]), (a["form2"], a["s2"]),
                (a["form3"], a["s3"]), (a["form4"], a["s4"])]
    for (frm, s) in frms:
        if s * sigma[lidx[frm]] <= 0:
            return None
        (a1, a2, c) = frm
        # SIGN FIX (self-test-caught, 2026-11-20): the factor's
        # affine form on the cell is s*l, NOT l.  r37._restrict_atom
        # (exp-037:99-134) builds the polynomial from (a1,a2,c)
        # unsigned — the TRUE cell value of an active factor is
        # s*l.  The registered degree-<=3 machinery therefore
        # restricts active negative-sign atoms to the NEGATIVE of
        # their true cell polynomials.  See the finding note in the
        # module docstring; exp-047 uses the SIGNED restriction.
        a1, a2, c = s * a1, s * a2, s * c
        new = {m: F(0) for m in MONOS4}
        for (i, jd), v in poly.items():
            if v == 0:
                continue
            if i + 1 + jd <= 4:
                new[(i + 1, jd)] += v * a1
            if i + jd + 1 <= 4:
                new[(i, jd + 1)] += v * a2
            new[(i, jd)] += v * c
        poly = new
    return poly


def _restrict_atom4_unsigned(a, sigma, lidx):
    """Verbatim r37._restrict_atom semantics with MONOS4 (the sign
    DROPS) — kept ONLY for the signed-vs-unsigned comparison in
    crossvalidate(); NEVER used for adjudication."""
    poly = {m: F(0) for m in MONOS4}
    poly[(0, 0)] = F(1)
    k = a["kind"]
    if k == "c":
        return poly
    if k == "x1":
        return {(1, 0): F(1), **{m: F(0) for m in MONOS4
                                 if m != (1, 0)}}
    if k == "x2":
        return {(0, 1): F(1), **{m: F(0) for m in MONOS4
                                 if m != (0, 1)}}
    if k == "s":
        frms = [(a["form"], a["s"])]
    elif k == "p":
        frms = [(a["form1"], a["s1"]), (a["form2"], a["s2"])]
    elif k == "t":
        frms = [(a["form1"], a["s1"]), (a["form2"], a["s2"]),
                (a["form3"], a["s3"])]
    else:
        frms = [(a["form1"], a["s1"]), (a["form2"], a["s2"]),
                (a["form3"], a["s3"]), (a["form4"], a["s4"])]
    for (frm, s) in frms:
        if s * sigma[lidx[frm]] <= 0:
            return None
        (a1, a2, c) = frm
        new = {m: F(0) for m in MONOS4}
        for (i, jd), v in poly.items():
            if v == 0:
                continue
            if i + 1 + jd <= 4:
                new[(i + 1, jd)] += v * a1
            if i + jd + 1 <= 4:
                new[(i, jd + 1)] += v * a2
            new[(i, jd)] += v * c
        poly = new
    return poly


def cellwise_verify_k4(net, x, atoms, forms_all,
                       restrictor=None):
    """The registered COMPLETE cell-wise coefficient check with the
    DEGREE-<=4 extension: witness-scan cell enumeration (m38b's
    patched objects) + directional affine read-off of f — identical
    to m38b.cellwise_verify_fast except the restriction is the
    SIGNED _restrict_atom4 over MONOS4 (handles kind 'q').
    `restrictor` allows the comparison harness to swap in the
    verbatim-unsigned variant; adjudication ALWAYS uses the
    signed default."""
    if restrictor is None:
        restrictor = _restrict_atom4
    lines = [d["form"] for d in forms_all]
    lidx = {l: j for j, l in enumerate(lines)}
    wmap = m38b.cell_witness_map(lines)
    n_cells = 0
    bad = 0
    for sigma in sorted(wmap):
        w = wmap[sigma]
        n_cells += 1
        e1 = m38b._cell_step_bound(w, lines, (F(1), F(0)))
        e2 = m38b._cell_step_bound(w, lines, (F(0), F(1)))
        f0 = reps.net_eval(net, w)
        f1 = reps.net_eval(net, (w[0] + e1, w[1]))
        f2 = reps.net_eval(net, (w[0], w[1] + e2))
        fa = (f1 - f0) / e1
        fb = (f2 - f0) / e2
        fc = f0 - fa * w[0] - fb * w[1]
        tot = {m: F(0) for m in MONOS4}
        for c, a in zip(x, atoms):
            if c == 0:
                continue
            pr = restrictor(a, sigma, lidx)
            if pr is None:
                continue
            for m in MONOS4:
                tot[m] += c * pr[m]
        ok = (tot[(0, 0)] == fc and tot[(1, 0)] == fa and
              tot[(0, 1)] == fb and
              all(tot[m] == 0 for m in MONOS4 if m[0] + m[1] >= 2))
        if not ok:
            bad += 1
    return (bad == 0, n_cells, bad)


def _poly_eval4(poly, p):
    tot = F(0)
    for (i, j), v in poly.items():
        if v != 0:
            tot += v * (p[0] ** i) * (p[1] ** j)
    return tot


def restrict_selftest(forms_all, atoms):
    """Beyond-prereg strengthening: per-atom restriction correctness
    on REALIZED cells — the MONOS4 restriction polynomial must agree
    with direct atom_value4 evaluation at the witness point and its
    two directional probes (3 non-collinear interior points)."""
    lines = [d["form"] for d in forms_all]
    lidx = {l: j for j, l in enumerate(lines)}
    wmap = m38b.cell_witness_map(lines)
    checked = {k: 0 for k in ("s", "p", "t", "q")}
    for sigma in sorted(wmap):
        w = wmap[sigma]
        e1 = m38b._cell_step_bound(w, lines, (F(1), F(0)))
        e2 = m38b._cell_step_bound(w, lines, (F(0), F(1)))
        probes = [w, (w[0] + e1, w[1]), (w[0], w[1] + e2)]
        for a in atoms:
            if a["kind"] not in checked or checked[a["kind"]] >= 5:
                continue
            pr = _restrict_atom4(a, sigma, lidx)
            for p in probes:
                direct = atom_value4(a, p)
                if pr is None:
                    assert direct == 0, (a, sigma, p)
                else:
                    assert _poly_eval4(pr, p) == direct, (a, sigma, p)
            checked[a["kind"]] += 1
    return checked


def crossvalidate():
    """The prereg's two cross-validation gates + the restriction
    self-test — run on KNOWN data only (rand13, K<=2-representable;
    no census net is touched).  Gates:
      A: rand13's regenerated K<=2 expansion PASSES cellwise_verify_k4
         with the SAME cell count as the degree-<=3 machinery
         (m38b.cellwise_verify_fast) and both are ok.
      B: the deliberately-perturbed candidate FAILS both.
      S: restriction self-test — MONOS4 polynomials agree with direct
         evaluation on all four atom kinds."""
    print("== exp-047 cross-validation (known data only) ==")
    net, _ = fc1.random_net(13)
    forms_all = fc1.dedup_forms(fc1.library_forms(net))
    atoms2 = fc1.build_atoms(forms_all)
    # deterministic K<=2 ladder (the exp-037 grid family)
    cons_pts = fc1.grid_points(F(-4), F(4), F(1, 2))
    ladders = [fc1.grid_points(F(-4), F(4), F(1, 4)),
               fc1.grid_points(F(-4), F(4), F(1, 8)),
               fc1.grid_points(F(-4), F(4), F(1, 16))]
    x = None
    for it in range(1, 10):
        ys = [reps.net_eval(net, p) for p in cons_pts]
        M = [[fc1.atom_value(a, p) for a in atoms2] for p in cons_pts]
        x, piv = fc1.rref_solve(M, ys)
        if x is not None:
            print("rand13 K<=2 ladder: consistent at iter %d "
                  "(%d pts)" % (it, len(cons_pts)))
            break
        cons_pts = sorted(set(cons_pts + ladders[it - 1]))
    assert x is not None, "rand13 must be K<=2-representable"
    # GATE A: degree-3 vs degree-4 machinery, same expansion
    ok3, n3, bad3 = m38b.cellwise_verify_fast(net, x, atoms2, forms_all)
    ok4, n4, bad4 = cellwise_verify_k4(net, x, atoms2, forms_all)
    print("GATE A: degree-3 (%s, %d cells, %d bad) vs degree-4 "
          "(%s, %d cells, %d bad)" % (ok3, n3, bad3, ok4, n4, bad4))
    assert ok3 and ok4 and bad3 == 0 and bad4 == 0, "GATE A FAILED"
    assert n3 == n4, "GATE A: cell counts differ"
    # GATE B: deliberately perturbed candidate must FAIL both
    xp = list(x)
    for i, c in enumerate(xp):
        if c != 0:
            xp[i] = c + F(1, 1000)
            break
    pok3, pn3, pbad3 = m38b.cellwise_verify_fast(net, xp, atoms2,
                                                 forms_all)
    pok4, pn4, pbad4 = cellwise_verify_k4(net, xp, atoms2, forms_all)
    print("GATE B: perturbed degree-3 (%s, %d bad) / degree-4 "
          "(%s, %d bad)" % (pok3, pbad3, pok4, pbad4))
    assert (not pok3) and pbad3 > 0 and (not pok4) and pbad4 > 0, \
        "GATE B FAILED"
    # SELF-TEST S: restriction polynomials vs direct evaluation
    atoms34 = r37.build_atoms3(forms_all)
    # add quad atoms over the first few line quadruples
    from itertools import combinations as _comb
    nf = len(forms_all)
    quads = []
    for (i, j, k, l) in _comb(range(nf), 4):
        d = [forms_all[m]["form"] for m in (i, j, k, l)]
        quads.append({"kind": "q", "form1": d[0], "s1": 1,
                      "form2": d[1], "s2": 1,
                      "form3": d[2], "s3": 1,
                      "form4": d[3], "s4": 1})
        if len(quads) >= 40:
            break
    checked = restrict_selftest(forms_all, atoms2 + atoms34 + quads)
    print("SELF-TEST S: restriction-vs-direct agreement counts:",
          checked)
    assert all(v >= 1 for v in checked.values()), \
        "some atom kind unexercised"
    # COMPARISON C (the sign-finding record): the registered
    # degree-<=3 machinery's UNSIGNED restriction vs the SIGNED
    # one, on rand13's expansion + the support's sign structure.
    ok_u, n_u, bad_u = cellwise_verify_k4(
        net, x, atoms2, forms_all, restrictor=_restrict_atom4_unsigned)
    print("COMPARISON C: UNSIGNED variant (%s, %d cells, %d bad) "
          "vs SIGNED GATE A (%s, %d cells, %d bad)"
          % (ok_u, n_u, bad_u, ok4, n4, bad4))
    from collections import Counter
    signs = Counter()
    for a, c in zip(atoms2, x):
        if c == 0:
            continue
        ss = tuple(a["s%d" % i] for i in (1, 2, 3, 4)
                   if "s%d" % i in a) or (a.get("s", 1),)
        signs[(a["kind"], ss)] += 1
    print("support sign structure:", dict(signs))
    print("== ALL CROSS-VALIDATION GATES PASS ==")



def build_atoms4(forms_all):
    """K<=4 additive hinge-product atoms over the net's deduped
    library: fc1 K<=2 (c/x1/x2/s/p) + r37 triples (t, 8 sign
    variants) + quads (q, 4 distinct forms, 16 sign variants).
    Frozen prereg: sizes 4523-6845 for the census cohort."""
    atoms = list(r37.build_atoms3(forms_all))
    nf = len(forms_all)
    for (i, j, k, l) in combinations(range(nf), 4):
        d = [forms_all[m]["form"] for m in (i, j, k, l)]
        for (s1, s2, s3, s4) in product((1, -1), repeat=4):
            atoms.append({"kind": "q", "form1": d[0], "s1": s1,
                          "form2": d[1], "s2": s2,
                          "form3": d[2], "s3": s3,
                          "form4": d[3], "s4": s4})
    return atoms


def atom_value4(a, x):
    k = a["kind"]
    if k == "q":
        v = F(1)
        for i in (1, 2, 3, 4):
            (a1, a2, c) = a["form%d" % i]
            t = a["s%d" % i] * (a1 * x[0] + a2 * x[1] + c)
            v *= t if t > 0 else F(0)
        return v
    return r37.atom_value3(a, x)


def expand4(x, atoms, p):
    tot = F(0)
    for c, a in zip(x, atoms):
        if c != 0:
            tot += c * atom_value4(a, p)
    return tot


def ladder_k4(net, atoms, log):
    """The exp-037 grid ladder at K<=4 (1/2 base; 1/4, 1/8, 1/16
    held-out; caps 40 iterations / 4000 points).  Returns
    ("INCONSISTENT", sup, n_atoms_ok, integral) with the dual
    certificate + DIRECT verification, or ("LADDER-CLEAN", None,
    None, None)."""
    cons_pts = fc1.grid_points(F(-4), F(4), F(1, 2))
    ladders = [fc1.grid_points(F(-4), F(4), F(1, 4)),
               fc1.grid_points(F(-4), F(4), F(1, 8)),
               fc1.grid_points(F(-4), F(4), F(1, 16))]
    t0 = time.time()
    for it in range(1, 40):
        if len(cons_pts) > 4000:
            log("CAP reached without resolution")
            return "CAP", None, None, None
        ys = [reps.net_eval(net, p) for p in cons_pts]
        M = [[atom_value4(a, p) for a in atoms] for p in cons_pts]
        x, piv = fc1.rref_solve(M, ys)
        if x is None:
            log("iter %d: INCONSISTENT over %d pts (rank %d) (%.0fs)"
                % (it, len(cons_pts), len(piv), time.time() - t0))
            # dual certificate: lam . M = 0, lam . ys = 1
            A = [[M[r][c] for r in range(len(cons_pts))]
                 for c in range(len(atoms))]
            A.append(list(ys))
            b = [F(0)] * len(atoms) + [F(1)]
            lam, _ = fc1.rref_solve(A, b)
            assert lam is not None
            bad = sum(1 for c in range(len(atoms))
                      if sum(w * M[i][c] for i, w in
                             enumerate(lam) if w != 0) != 0)
            fy = sum(w * ys[i] for i, w in enumerate(lam) if w != 0)
            sup = [(cons_pts[i], lam[i])
                   for i in range(len(cons_pts)) if lam[i] != 0]
            log("certificate: %d weights, %d/%d atoms, integral "
                "f = %s, verified=%s"
                % (len(sup), len(atoms) - bad, len(atoms), fy,
                   bad == 0 and fy == 1))
            return "INCONSISTENT", sup, len(atoms) - bad, fy
        # consistent: extend with the next held-out ladder rung
        if it <= len(ladders):
            cons_pts = cons_pts + ladders[it - 1]
            cons_pts = sorted(set(cons_pts))
            log("iter %d: consistent over %d pts, extending"
                % (it, len(cons_pts)))
        else:
            log("iter %d: LADDER-CLEAN (all rungs consistent)"
                % it)
            return "LADDER-CLEAN", x, None, None
    return "CAP", None, None, None


def main():
    if not LAUNCHED:
        raise SystemExit(
            "exp-047 FC-P4 executor is REGISTERED NOT LAUNCHED. "
            "All TODOs are closed; the census runs ONLY when the "
            "frozen serial queue reaches FC-P4-run (after exp-046; "
            "one-line LAUNCHED=True queue edit). Refusing.")
    results = {}
    out = open(os.path.join(HERE, "run-output.txt"), "w")

    def log(s):
        print(s, flush=True)
        out.write(s + "\n")
        out.flush()

    log("exp-047 FC-P4 K=4 census + grade-uniformity datum "
        "(frozen prereg PREREGISTRATION-FC-P4.md)")
    for netk in NETS:
        net, _ = fc1.random_net(netk)
        forms_all = fc1.dedup_forms(fc1.library_forms(net))
        atoms = build_atoms4(forms_all)
        log("rand%02d: %d forms, %d atoms (K<=4)"
            % (netk, len(forms_all), len(atoms)))
        status, sup, nok, fy = ladder_k4(net, atoms, log)
        rec = {}
        if status == "INCONSISTENT":
            rec.update({"primary": "INCONSISTENT",
                        "weights": len(sup), "atoms_ok": nok,
                        "atoms_total": len(atoms),
                        "integral": str(fy), "verified": True})
        elif status == "LADDER-CLEAN":
            # K2 gate: the degree-<=4 cell-wise check with the
            # SIGNED restriction (cross-validated); rescue => major
            # split finding (first "needs exactly 4" net).
            # (ladder_k4 returns the clean candidate x in `sup`
            # on this branch — it is the cell-wise input.)
            ok, n_cells, n_bad = cellwise_verify_k4(
                net, sup, atoms, forms_all)
            log("  cell-wise: %s over %d cells (%d bad)"
                % (ok, n_cells, n_bad))
            rec.update({"primary": "RESCUE" if ok else "CELLWISE-BAD",
                        "cells": n_cells, "cells_bad": n_bad})
        elif status == "CAP":
            # K1 gate: CAP -> K1 FIRES verbatim (UNRESOLVED-CAP
            # pre-anticipated, mirroring exp-038b).
            rec.update({"primary": "UNRESOLVED-CAP"})
        # secondary arm: K<=3 certificate replay + quad evaluation
        lam, cpts, sstatus = k3_replay_cert(net, forms_all)
        log("  secondary replay: %s" % sstatus)
        if lam is not None:
            n_surv, n_quad = quad_surviving_fraction(
                lam, cpts, forms_all)
            log("  secondary: %d/%d quads survive mu_3"
                % (n_surv, n_quad))
            if netk == 2:
                # banked-data assertion (window-8 grade-uniformity
                # refutation): rand02's mu_3 kills only 3900/5280.
                assert n_quad == 5280 and n_surv == 1380, \
                    "rand02 secondary datum deviates from the " \
                    "banked refutation — HALT"
            rec.update({"secondary": ("uniform" if n_surv == 0
                                     else "NOT-UNIFORM"),
                       "quads_surviving": n_surv,
                       "quads_total": n_quad})
        else:
            rec.update({"secondary": sstatus})
        results["rand%02d" % netk] = rec
    for k in SECONDARY_NA:
        results["rand%02d" % k] = {"primary": "EXCLUDED",
                                   "secondary": "N/A"}
    import json
    with open(os.path.join(HERE, "results-e047.json"), "w") as f:
        json.dump(results, f, indent=1)
    log("results -> %s/results-e047.json" % HERE)


if __name__ == "__main__":
    import sys
    if "--crossvalidate" in sys.argv:
        crossvalidate()
    else:
        main()
