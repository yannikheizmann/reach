#!/usr/bin/env python3
"""λ110 — machine computation of the EXACT UNIT-DELETION IMPORTANCE
SPECTRUM σ(N) + U_eff(N) on the frozen exp-038 28-net LCG cohort
(primary; the exp-024 secondary only if budget allows — see report.md
§3, frozen at commit f536219).

PROVENANCE (dated; copied, never imported across frozen boundaries):
- Net/rep load idiom (_load via importlib, fg2 -> fc1/reps), the
  bar()/allF() scaffolding, exact solve idioms: copied 2026-11-21 from
  audits/lambda108-minimax-coarsening/l108_minimax.py (which itself
  copied from the frozen orchestrator probes), with dated notes.
- canonical_line (sign canonicalization): copied 2026-11-21 from
  experiments/exp-018-exact-rep-efficiency/reps.py l.96-101; EXTENDED
  here by positive-rational scale normalization (first nonzero
  coefficient scaled to 1 — the same geometric line, better dedup;
  dated extension).
- masked_forms_direct logic (masked affine forms per level-1 state):
  copied 2026-11-21 from experiments/exp-017-tropical-sizes-probe/
  tropics.py l.64-88 (via its own docstring lineage), reimplemented
  locally as net_lines() — never imported across the frozen boundary.
- tropics.certified_box(net) returns (constraints, M) — the scalar M
  is SECOND (verified against exp-017 tropics.py l.277-330; the same
  fact recorded in l108_minimax.py). Recorded per net as provenance.
- NEVER imports probe_l92.py. Read-only on the repo except this
  directory (audits/lambda110-importance-spectrum/); exp-042,
  lambda105, lambda109 untouched.

ARITHMETIC: exact Fractions ONLY; every stored coefficient is coerced
with F() AT LOAD (int coefficients divided in Python produce silent
floats). No floats anywhere.

PRE-REGISTERED bars (report.md §5, frozen at commit f536219 BEFORE
this run; hand predictions for the controls registered there):
  C1  synthetic control net reproduces the hand-checked spectrum
      (4, 0, 4, 0) exactly (V4 positive + negative control).
  C2  cohort negative control: every net has max_i d_i > 0 (V5).
  C3  cohort positive control: every parameter-certifiable dead unit
      gives d = 0 (V4ii).
  V1  two-engine vertex agreement (net_eval vs route_eval, both
      nets, every routable refined vertex).
  V2  fresh-grid corroboration: |f - f_-i| <= d_i on the 65x65
      step-1/8 grid, exactly, every deletion.
  V3  every d_i = 0 cross-checked: all-vertex equality (both
      engines), grid identically zero, parameter-side LEO-style
      certificate classified (parameter-certified vs
      function-side-only).
  BAR-CONCENTRATION / BAR-FLAT / MIXED per the frozen §5 counts;
  BAR-ZERO reported as a measurement.
All bars print PASS/FAIL; every FAIL is recorded, never retro-fitted.
Minutes-scale compute only.
"""
import importlib.util
import json
import os
import time
from fractions import Fraction as F
from itertools import product

R = "/Users/yannikheizmann/github/research"
HERE = os.path.join(R, "audits", "lambda110-importance-spectrum")


def _load(name, path):
    # copied from l108_minimax.py (2026-11-21), verbatim
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


fg2 = _load("fg2", os.path.join(
    R, "experiments", "exp-041-fg2-jumpvector-skeleton", "run_fg2.py"))
fc1, reps = fg2.fc1, fg2.reps
rp = reps.rp
net_eval = fc1.reps.net_eval          # direct forward engine
route_eval = fc1.reps.route_eval      # rep-routed engine
certified_box = reps.tropics.certified_box

BOXLO, BOXHI = F(-4), F(4)            # the frozen exp-038 data box
GRID_STEP = F(1, 8)                    # V2 fresh grid (prereg V2)
NETS = [2, 3, 5, 6, 15, 22, 23, 27, 30,
        7, 8, 9, 10, 11, 12, 14, 16, 17, 18, 19, 20, 21, 24, 26, 29,
        1, 4, 25]                     # frozen cohort order (report §3)

fails = []


def bar(tag, ok, detail=""):
    print(f"{tag}  {'PASS' if ok else 'FAIL'}  {detail}")
    if not ok:
        fails.append(tag)


def allF(*xs):
    return all(isinstance(x, F) for x in xs)


# ------------------------------------------------------------- coercion --

def Fnet(net):
    """Rebuild a net with every coefficient coerced to F() at load
    (the int-coefficient silent-float trap)."""
    layers = []
    for (W, b) in net.layers:
        layers.append(([[F(x) for x in row] for row in W],
                       [F(x) for x in b]))
    return rp.Net(list(net.sizes), layers)


def canon(a1, a2, c):
    """canonical_line copied from reps.py l.96-101 (sign), EXTENDED
    2026-11-21 by positive-rational scale normalization to first
    nonzero coefficient = 1 (same geometric line; better dedup)."""
    if a1 < 0 or (a1 == 0 and a2 < 0):
        a1, a2, c = -a1, -a2, -c
    s = a1 if a1 != 0 else a2
    if s != 1:
        a1, a2, c = a1 / s, a2 / s, c / s
    return (a1, a2, c)


# ---------------------------------------------------- deletion convention --

def delete_unit(net, lvl, j):
    """FROZEN deletion convention (report §2): classical LEO/pruning
    row+column removal, all other parameters bit-identical.
    lvl=1: layer-0 row j + its W2 column.  lvl=2: layer-1 row j +
    its output column."""
    sizes = list(net.sizes)
    (W0, b0), (W1l, b1l), (W2l, b2l) = net.layers
    if lvl == 1:
        W0n = [row[:] for k, row in enumerate(W0) if k != j]
        b0n = [v for k, v in enumerate(b0) if k != j]
        W1n = [row[:j] + row[j + 1:] for row in W1l]
        return rp.Net(sizes[:1] + [sizes[1] - 1] + sizes[2:],
                      [(W0n, b0n), (W1n, b1l), (W2l, b2l)])
    W1n = [row[:] for k, row in enumerate(W1l) if k != j]
    b1n = [v for k, v in enumerate(b1l) if k != j]
    W2n = [[x for k, x in enumerate(row) if k != j] for row in W2l]
    return rp.Net(sizes[:2] + [sizes[2] - 1] + sizes[3:],
                  [(W0, b0), (W1n, b1n), (W2n, b2l)])


def units_of(net):
    """Frozen unit order: level-1 units first, then level-2."""
    return ([(1, i) for i in range(net.sizes[1])] +
            [(2, j) for j in range(net.sizes[2])])


# --------------------------------------------------------- line superset --

def net_lines(net):
    """L(N): the kink-arrangement SUPERSET of a 3-layer net (report
    §4): all level-1 unit lines + all masked level-2 form lines over
    all level-1 states (masked_forms_direct logic, copied with
    provenance). f is affine on each cell of the arrangement (proof
    sketch in report §4)."""
    (W0, b0), (W1l, b1l), (W2l, b2l) = net.layers
    n1, n2 = net.sizes[1], net.sizes[2]
    lines = set()
    for i in range(n1):
        lines.add(canon(F(W0[i][0]), F(W0[i][1]), F(b0[i])))
    for s in product((0, 1), repeat=n1):
        for j in range(n2):
            r0 = r1 = F(0)
            bb = F(b1l[j])
            for i in range(n1):
                if s[i] == 1:
                    w = F(W1l[j][i])
                    r0 += w * F(W0[i][0])
                    r1 += w * F(W0[i][1])
                    bb += w * F(b0[i])
            if (r0, r1) != (0, 0):     # zero/constant forms: no line
                lines.add(canon(r0, r1, bb))
    return sorted(lines)


def refined_vertices(line_sets, M):
    """Refined vertices of the common refinement (report §4, the
    λ108 Lemma-2 pattern): pairwise crossings of the union lines +
    the 4 box edges, inside the box, + the 4 box corners. Exact."""
    lines = sorted(set().union(*[set(ls) for ls in line_sets]))
    edges = [(F(1), F(0), -M), (F(1), F(0), M),
             (F(0), F(1), -M), (F(0), F(1), M)]
    all_l = lines + edges
    pts = {(M, M), (M, -M), (-M, M), (-M, -M)}
    n = len(all_l)
    for i in range(n):
        a1, b1_, c1 = all_l[i]
        for k in range(i + 1, n):
            a2, b2_, c2 = all_l[k]
            det = a1 * b2_ - a2 * b1_
            if det == 0:
                continue
            x = (b1_ * c2 - b2_ * c1) / det
            y = (c1 * a2 - c2 * a1) / det
            if -M <= x <= M and -M <= y <= M:
                pts.add((x, y))
    return sorted(pts), lines


# -------------------------------------------------------- sup machinery --

def exact_sup(netA, netB, M):
    """d = sup_{x in box} |f_A - f_B| EXACTLY, at the refined
    vertices of the common refinement (Lemma-2 pattern; report §4).
    Returns (d, vertices, lines)."""
    verts, lines = refined_vertices([net_lines(netA), net_lines(netB)], M)
    d = F(0)
    for v in verts:
        e = abs(net_eval(netA, v) - net_eval(netB, v))
        if e > d:
            d = e
    return d, verts, lines


def unit_zmax_on_box(net, lvl, j, M):
    """Exact max over the box of the pre-activation z of unit (lvl,j)
    — affine for level 1 (the λ104 corner formula), PWL for level 2
    (max over the net's own L(N)-refined vertices: z_j is affine per
    cell of L(N)). Used by the V3 parameter-side certificates."""
    (W0, b0), (W1l, b1l), (W2l, b2l) = net.layers
    if lvl == 1:
        # affine: the λ104 corner formula (max at a box corner)
        return (M * abs(F(W0[j][0])) + M * abs(F(W0[j][1]))
                + F(b0[j]))
    # level 2: z_j(x) = sum_i W2[j][i].sigma(W1row_i . x + b1_i) + b2_j
    # is affine per cell of L(N) -> exact max over L(N)-refined vertices
    verts, _ = refined_vertices([net_lines(net)], M)

    def zj(x):
        s = F(0)
        for i in range(net.sizes[1]):
            zi = (F(W0[i][0]) * x[0] + F(W0[i][1]) * x[1]
                  + F(b0[i]))
            if zi > 0:
                s += F(W1l[j][i]) * zi
        return s + F(b1l[j])
    return max(zj(x) for x in verts)


def param_certificate(net, lvl, j, M):
    """Parameter-side LEO-style exact-equality certificate for
    'deleting unit (lvl,j) is f-preserving on the box' (report V3c).
    Returns a string tag or None."""
    (W0, b0), (W1l, b1l), (W2l, b2l) = net.layers
    if lvl == 1:
        col = [F(W1l[r][j]) for r in range(net.sizes[2])]
        if all(c == 0 for c in col):
            return "zero-outgoing-column (W2 col all zero)"
        row0 = (F(W0[j][0]), F(W0[j][1]), F(b0[j]))
        if row0 == (F(0), F(0), F(0)):
            return "P2b zero row (h = 0 identically)"
        if unit_zmax_on_box(net, 1, j, M) <= 0:
            return "never-active-on-box (max z <= 0)"
        return None
    if F(net.layers[2][0][0][j]) == 0:
        return "zero-outgoing-column (outw entry 0)"
    if unit_zmax_on_box(net, 2, j, M) <= 0:
        return "never-active-on-box (max z <= 0)"
    return None


# -------------------------------------------------------------- controls --

def run_synthetic_control():
    """V4/V5(i): the SYNTHETIC CONTROL NET registered in report §V4
    BEFORE any run. f = sigma(x1); expected spectrum (4, 0, 4, 0)
    in unit order (u1,u2,u3,u4), U_eff = 2."""
    net = Fnet(rp.Net([2, 2, 2, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(1), F(0)], [F(0), F(0)]], [F(0), F(0)]),
        ([[F(1), F(1)]], [F(0)]),
    ]))
    exp = {(1, 0): F(4), (1, 1): F(0), (2, 0): F(4), (2, 1): F(0)}
    got = {}
    for (lvl, j) in units_of(net):
        P = delete_unit(net, lvl, j)
        d, verts, lines = exact_sup(net, P, F(4))
        got[(lvl, j)] = d
    ok = (got[(1, 0)] == F(4) and got[(1, 1)] == F(0)
          and got[(2, 0)] == F(4) and got[(2, 1)] == F(0))
    bar("C1", ok,
        f"synthetic control spectrum (u1,u2,u3,u4) = "
        f"({got[(1,0)]}, {got[(1,1)]}, {got[(2,0)]}, {got[(2,1)]}) "
        f"— expected (4, 0, 4, 0), U_eff = "
        f"{sum(1 for v in got.values() if v > 0)} (expected 2)")
    # dead units must carry parameter certificates (V3c on the control)
    certs = {u: param_certificate(net, u[0], u[1], F(4))
             for u in units_of(net)}
    bar("C1b", certs[(1, 1)] is not None and certs[(2, 1)] is not None
        and certs[(1, 0)] is None and certs[(2, 0)] is None,
        f"control certificates: u2={certs[(1,1)]}, u4={certs[(2,1)]}; "
        f"load-bearing u1/u3: {certs[(1,0)]}/{certs[(2,0)]} (None)")
    return ok and certs[(1, 1)] and certs[(2, 1)]


# -------------------------------------------------------------- per net --

def grid_points():
    n = int((BOXHI - BOXLO) / GRID_STEP)
    for i in range(n + 1):
        for j in range(n + 1):
            yield (BOXLO + i * GRID_STEP, BOXLO + j * GRID_STEP)


def analyze_net(k):
    """Full per-net measurement (report §§4-6). Returns the record."""
    t0 = time.time()
    net, _ = fc1.random_net(k)
    net = Fnet(net)
    label = "rand%02d" % k
    big_cons, M_cert = certified_box(net)      # (constraints, M) — M SECOND
    units = units_of(net)
    # own refined vertices -> R(N) (range of f on B; f affine per cell)
    own_verts, own_lines = refined_vertices([net_lines(net)], F(4))
    fown = [net_eval(net, v) for v in own_verts]
    R = max(fown) - min(fown)
    repN = reps.build(net)                       # engine-2 rep for N
    spec = {}          # (lvl,j) -> dict
    for (lvl, j) in units:
        P = delete_unit(net, lvl, j)
        P = Fnet(P)
        d, verts, lines = exact_sup(net, P, F(4))
        # V1: two-engine vertex agreement (both nets, routable vertices)
        try:
            repP = reps.build(P)
            routable = agree = 0
            skips = 0
            for v in verts:
                aN = route_eval(net, repN, v)
                aP = route_eval(P, repP, v)
                if aN is None or aP is None:
                    skips += 1
                    continue
                routable += 1
                if net_eval(net, v) == aN and net_eval(P, v) == aP:
                    agree += 1
            # routable == 0 would make the check vacuous — recorded as
            # an honest V1 failure (second engine provided no check)
            v1_ok = (agree == routable and routable > 0)
            v1_skip = skips
            v1_routable = routable
        except Exception as ex:                   # recorded honestly
            v1_ok, v1_skip, v1_routable = False, -1, -1
            repP = None
            print(f"    [V1 RECORD] reps.build failed on pruned net "
                  f"{label} unit ({lvl},{j}): {type(ex).__name__}: {ex}")
        # V2: fresh-grid corroboration
        gmax = F(0)
        gok = True
        for p in grid_points():
            e = abs(net_eval(net, p) - net_eval(P, p))
            if e > d:
                gok = False
            if e > gmax:
                gmax = e
        # V3: zero cross-check
        zero = (d == 0)
        cert = param_certificate(net, lvl, j, F(4))
        if zero:
            z_ok = (v1_ok and gok and gmax == 0)
        else:
            z_ok = True
        spec[(lvl, j)] = {
            "d": d, "n_verts": len(verts), "n_lines": len(lines),
            "v1_ok": v1_ok, "v1_routable": v1_routable,
            "v1_skip": v1_skip, "grid_ok": gok, "grid_max": gmax,
            "zero": zero, "cert": cert, "z_ok": z_ok,
        }
    rec = {
        "label": label, "k": k, "M_cert": str(M_cert),
        "walls_N": len(repN["region"]["walls"]), "R": R,
        "h": len(units), "sec": round(time.time() - t0, 2),
        "spec": spec,
    }
    return rec


def summarize(rec):
    spec = rec["spec"]
    ds = sorted((e["d"] for e in spec.values()), reverse=True)
    sigma = sum(ds)
    h = rec["h"]
    R = rec["R"]
    c2 = ((ds[0] + ds[1]) / sigma) if sigma > 0 else None
    ueff = sum(1 for d in ds if d > 0)
    ueff16 = sum(1 for d in ds if d > R / F(16))
    conc = (sigma > 0 and c2 is not None and c2 >= F(15, 16)
            and ueff16 <= 2)
    flat = (ueff == h and ueff16 == h and c2 is not None
            and c2 <= F(9, 16))
    return {"ds": ds, "sigma": sigma, "C2": c2, "U_eff": ueff,
            "U_eff16": ueff16, "concentrated": conc, "flat": flat}


# ------------------------------------------------------------------ main --

def main():
    t0 = time.time()
    print("λ110 — exact unit-deletion importance spectrum σ(N) + "
          "U_eff(N), primary cohort (exp-038 28-net LCG, frozen order)")
    print(f"box B = [−4,4]^2; deletion = frozen LEO row+column "
          f"convention; all values exact Fractions\n")

    ctrl_ok = run_synthetic_control()

    records = []
    for k in NETS:
        rec = analyze_net(k)
        s = summarize(rec)
        records.append((rec, s))
        ds = [str(x) for x in s["ds"]]
        print(f"{rec['label']}  M_cert={rec['M_cert']}  "
              f"W={rec['walls_N']}  R={rec['R']}  "
              f"σ(N)={{{', '.join(ds)}}}  Σd={s['sigma']}  "
              f"C2={s['C2']}  U_eff={s['U_eff']}  "
              f"U_eff16={s['U_eff16']}  "
              f"{'CONC' if s['concentrated'] else ''}"
              f"{'FLAT' if s['flat'] else ''}  [{rec['sec']}s]")

    # ---------------- verification bars ----------------
    print("\n---- verification protocol")
    v1_bad = [(rec["label"], u) for rec, s in records
              for u, e in rec["spec"].items() if not e["v1_ok"]]
    n_routable = sum(e["v1_routable"] for rec, _ in records
                     for e in rec["spec"].values())
    n_skip = sum(e["v1_skip"] for rec, _ in records
                 for e in rec["spec"].values())
    bar("V1", not v1_bad,
        f"two-engine vertex agreement on all deletions "
        f"({n_routable} routable-vertex checks, {n_skip} skips; "
        f"failures: {v1_bad[:5]})")
    v2_bad = [(rec["label"], u) for rec, s in records
              for u, e in rec["spec"].items() if not e["grid_ok"]]
    bar("V2", not v2_bad,
        f"fresh-grid (step 1/8, 4225 pts) |f−f_-i| <= d_i on all "
        f"{4*len(records)} deletions; violations: {v2_bad[:5]}")
    z_recs = [(rec["label"], u, e) for rec, s in records
              for u, e in rec["spec"].items() if e["zero"]]
    z_bad = [x for x in z_recs if not x[2]["z_ok"]]
    bar("V3", not z_bad,
        f"{len(z_recs)} d_i = 0 units cross-checked (vertex equality "
        f"both engines + grid identically zero); failures: {z_bad}")
    z_cert = [x for x in z_recs if x[2]["cert"]]
    z_fsonly = [x for x in z_recs if not x[2]["cert"]]
    print(f"    zero stratum: {len(z_cert)} parameter-certified, "
          f"{len(z_fsonly)} function-side-only "
          f"{[(x[0], x[1]) for x in z_fsonly]}")
    # C2 negative control: every net has max d > 0
    c2_bad = [rec["label"] for rec, s in records if s["ds"][0] <= 0]
    bar("C2", not c2_bad,
        f"cohort negative control: max_i d_i > 0 on all "
        f"{len(records)} nets; violations: {c2_bad}")
    # C3 positive control: every parameter-certifiable dead unit -> d=0
    # (also checks the converse direction as data: d=0 without cert)
    cert_units = [(rec["label"], u, e) for rec, s in records
                  for u, e in rec["spec"].items() if e["cert"]]
    c3_bad = [x[:2] for x in cert_units if not x[2]["zero"]]
    bar("C3", not c3_bad,
        f"{len(cert_units)} parameter-certifiable dead units all give "
        f"d = 0; violations: {c3_bad}")

    # ---------------- frozen bars ----------------
    print("\n---- pre-registered bars (frozen at commit f536219)")
    n = len(records)
    n_conc = sum(1 for rec, s in records if s["concentrated"])
    n_flat = sum(1 for rec, s in records if s["flat"])
    bar("BAR-CONCENTRATION", n_conc >= 15,
        f"{n_conc}/{n} nets CONCENTRATED (C2>=15/16 and "
        f"U_eff16<=2 and Σd>0); fires iff >= 15")
    bar("BAR-FLAT", n_flat >= 15,
        f"{n_flat}/{n} nets FLAT (U_eff=4 and U_eff16=4 and "
        f"C2<=9/16); fires iff >= 15")
    ueffs = sorted(s["U_eff"] for _, s in records)
    ueff16s = sorted(s["U_eff16"] for _, s in records)
    c2s = sorted(s["C2"] for _, s in records if s["C2"] is not None)
    med_c2 = c2s[len(c2s) // 2] if c2s else None
    sigs = sorted(s["sigma"] for _, s in records)
    hist = {u: ueffs.count(u) for u in sorted(set(ueffs))}
    print(f"    medians (descriptive): U_eff="
          f"{ueffs[n//2]}, U_eff16={ueff16s[n//2]}, "
          f"C2={med_c2}, Σd={sigs[n//2]}")
    print(f"    BAR-ZERO (measurement): cohort d_i=0 stratum = "
          f"{len(z_recs)} units of {4*n}; per-net U_eff histogram: "
          f"{hist}")

    # ---------------- raw results ----------------
    out = {"cohort": "exp-038 28-net LCG (frozen order)",
           "box": "[-4,4]^2", "grid_step": "1/8",
           "controls": {"synthetic_ok": bool(ctrl_ok)},
           "nets": []}
    for rec, s in records:
        out["nets"].append({
            "label": rec["label"], "k": rec["k"],
            "M_cert": rec["M_cert"], "walls": rec["walls_N"],
            "R": str(rec["R"]), "h": rec["h"],
            "spectrum": {f"L{lvl}u{j}": {
                "d": str(e["d"]), "n_verts": e["n_verts"],
                "n_lines": e["n_lines"], "v1_ok": e["v1_ok"],
                "v1_routable": e["v1_routable"],
                "v1_skip": e["v1_skip"], "grid_ok": e["grid_ok"],
                "grid_max": str(e["grid_max"]), "zero": e["zero"],
                "cert": e["cert"]} for (lvl, j), e in
                rec["spec"].items()},
            "sorted": [str(x) for x in s["ds"]],
            "sum_d": str(s["sigma"]), "C2": str(s["C2"]),
            "U_eff": s["U_eff"], "U_eff16": s["U_eff16"],
            "concentrated": s["concentrated"], "flat": s["flat"],
            "sec": rec["sec"]})
    out["aggregates"] = {
        "n_concentrated": n_conc, "n_flat": n_flat, "n_nets": n,
        "zero_stratum_units": len(z_recs),
        "zero_param_certified": len(z_cert),
        "zero_function_side_only": len(z_fsonly),
        "fails": fails}
    with open(os.path.join(HERE, "results-l110.json"), "w") as f:
        json.dump(out, f, indent=1)

    print(f"\ntotal wall time {time.time() - t0:.1f}s")
    print()
    if fails:
        print(f"L110 MACHINE VERDICT: BAR FAILURES {fails} — "
              f"recorded, not retro-fitted")
        raise SystemExit(1)
    print("L110 MACHINE VERDICT: all verification bars (V1-V3, C1-C3) "
          "PASS; frozen-bar counts above determine the verdict.")


if __name__ == "__main__":
    main()
