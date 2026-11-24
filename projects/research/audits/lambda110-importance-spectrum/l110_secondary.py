#!/usr/bin/env python3
"""λ110 SECONDARY — the exp-024 trained-cohort survivors subset (the
frozen prereg rule, report.md §3: attempted only if the primary
completes with budget intact; first 12 survivor keys of
results-run3.json 'trained' dict order; exp-024's own frozen
evaluation box [−2,2]²).

PROVENANCE (dated): net regeneration path copied 2026-11-21 from the
FROZEN experiments/exp-024-trained-net-scale-probe/census.py
conventions (make_task / TASK_SEED / train_mlp seed rule
1000+100·ti+10·ai+si / rationalized_net with the registered
floor(256v+1/2)/256 tie rule); the census module is loaded, never
modified. Spectrum machinery: this lane's own l110_spectrum.py
(Lemma-2 refined-vertex pattern; report §4), reused locally.

DECLARED DEVIATION (preregistered in report.md §3 BEFORE this run):
the rep-routed second engine (V1) is NOT run at trained scale
(reps.build ≈ 20 s/net there — outside the minutes budget). The
second engine on the secondary is the fresh-grid + attainment
protocol (V2) plus the parameter-side certificates (V3c).
DESCRIPTIVE ONLY: the §5 frozen bars are primary-cohort-bar definitions;
no bar fires on the secondary (h ∈ {5,6} there; thresholds were
frozen for h = 4 and the 28-net cohort).

Regeneration validation (pre-declared): the retrained float mse must
match the stored results-run3.json value, and certified_box's M must
match the stored M_box exactly — else the net is recorded as
NON-REPRODUCIBLE and skipped honestly.
"""
import importlib.util
import json
import os
import time
from fractions import Fraction as F

import l110_spectrum as L

R = "/Users/yannikheizmann/github/research"
HERE = os.path.join(R, "audits", "lambda110-importance-spectrum")
E024 = os.path.join(R, "experiments", "exp-024-trained-net-scale-probe")

fails = []


def bar(tag, ok, detail=""):
    print(f"{tag}  {'PASS' if ok else 'FAIL'}  {detail}")
    if not ok:
        fails.append(tag)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


cen = _load("cen", os.path.join(E024, "census.py"))

BOXM = F(2)          # exp-024's frozen evaluation box [−2,2]²
GRID_STEP = F(1, 16)  # 65×65 = 4225 fresh-grid points on [−2,2]²


def grid_points2():
    n = int((BOXM - (-BOXM)) / GRID_STEP)
    for i in range(n + 1):
        for j in range(n + 1):
            yield (-BOXM + i * GRID_STEP, -BOXM + j * GRID_STEP)


def main():
    t0 = time.time()
    stored = json.load(open(os.path.join(
        E024, "results", "results-run3.json")))["trained"]
    keys = list(stored.keys())[:12]     # the frozen preregistered subset
    print("λ110 SECONDARY — exp-024 trained survivors (first 12 "
          "keys, frozen rule), box [−2,2]^2, descriptive only")
    print("(declared deviation: no rep-routed engine at trained "
          "scale; fresh-grid + attainment + parameter certificates)\n")
    out = []
    regen_bad = []
    for tag in keys:
        task, arch, si = tag.split("-")
        ai = int(arch[1:])
        ti = cen.TASKS.index(task)
        sizes = cen.ARCHS[ai]
        seed = 1000 + 100 * ti + 10 * ai + int(si[1:])
        X, y = cen.make_task(task, 300, cen.TASK_SEED[task])
        Ws, bs = cen.train_mlp(sizes, X, y, seed)
        mse = float(((cen.f_float(Ws, bs, X).ravel() - y) ** 2).mean())
        srec = stored[tag]
        if abs(mse - srec["final_mse"]) > 1e-12:
            regen_bad.append((tag, "mse", mse, srec["final_mse"]))
            continue
        net = L.Fnet(cen.rationalized_net(sizes, Ws, bs))
        big_cons, M = L.certified_box(net)      # (constraints, M) — M SECOND
        if str(M) != srec["M_box"]:
            regen_bad.append((tag, "M_box", str(M), srec["M_box"]))
            continue
        units = L.units_of(net)
        own_verts, _ = L.refined_vertices([L.net_lines(net)], BOXM)
        fown = [L.net_eval(net, v) for v in own_verts]
        Rng = max(fown) - min(fown)
        spec = {}
        for (lvl, j) in units:
            P = L.delete_unit(net, lvl, j)
            d, verts, lines = L.exact_sup(net, P, BOXM)
            gmax = F(0)
            gok = True
            for p in grid_points2():
                e = abs(L.net_eval(net, p) - L.net_eval(P, p))
                if e > d:
                    gok = False
                if e > gmax:
                    gmax = e
            cert = L.param_certificate(net, lvl, j, BOXM)
            spec[(lvl, j)] = {
                "d": d, "n_verts": len(verts), "grid_ok": gok,
                "grid_max": gmax, "zero": d == 0, "cert": cert,
                "attained_on_grid": gmax == d,
            }
        ds = sorted((e["d"] for e in spec.values()), reverse=True)
        sigma = sum(ds)
        c2 = ((ds[0] + ds[1]) / sigma) if sigma > 0 else None
        ueff = sum(1 for x in ds if x > 0)
        h = len(units)
        out.append({
            "tag": tag, "sizes": sizes, "h": h, "R": str(Rng),
            "M_box": str(M),
            "spectrum": {f"L{a}u{b}": {
                "d": str(e["d"]), "grid_ok": e["grid_ok"],
                "grid_max": str(e["grid_max"]), "zero": e["zero"],
                "cert": e["cert"],
                "attained_on_grid": e["attained_on_grid"]}
                for (a, b), e in spec.items()},
            "sorted": [str(x) for x in ds], "sum_d": str(sigma),
            "C2": str(c2), "U_eff": ueff,
            "stored_dead_units": srec["dead_units"],
            "stored_W": srec["W"],
        })
        print(f"{tag}  h={h}  R={Rng}  σ={{{', '.join(str(x) for x in ds)}}}"
              f"  U_eff={ueff}/{h}  C2={c2}  "
              f"[stored dead: {len(srec['dead_units'])}, W={srec['W']}]")
    v2_bad = [(n["tag"], u) for n in out for u, e in n["spectrum"].items()
              if not e["grid_ok"]]
    att = sum(1 for n in out for e in n["spectrum"].values()
              if e["attained_on_grid"])
    tot = sum(len(n["spectrum"]) for n in out)
    bar("S-V2", not v2_bad,
        f"fresh-grid (step 1/16, 4225 pts on [−2,2]^2) |f−f_-i| <= d_i "
        f"on all {tot} secondary deletions; attainment on grid: "
        f"{att}/{tot}; violations: {v2_bad[:5]}")
    bar("S-REGEN", not regen_bad,
        f"regeneration validated on all attempted keys "
        f"(mse exact to 1e-12; certified_box M == stored M_box); "
        f"failures: {regen_bad}")
    zcert = [(n["tag"], u) for n in out for u, e in n["spectrum"].items()
             if e["zero"] and e["cert"]]
    zfs = [(n["tag"], u) for n in out for u, e in n["spectrum"].items()
           if e["zero"] and not e["cert"]]
    print(f"    secondary zero stratum: {len(zcert) + len(zfs)} d_i = 0 "
          f"units ({len(zcert)} parameter-certified, "
          f"{len(zfs)} function-side-only: {zfs})")
    with open(os.path.join(HERE, "results-l110-secondary.json"),
              "w") as f:
        json.dump({"cohort": "exp-024 trained survivors, first 12 "
                   "keys (frozen rule)", "box": "[-2,2]^2",
                   "grid_step": "1/16", "nets": out,
                   "regen_failures": [list(map(str, x))
                                      for x in regen_bad],
                   "fails": fails}, f, indent=1)
    print(f"\ntotal wall time {time.time() - t0:.1f}s")
    if fails:
        print(f"L110 SECONDARY: BAR FAILURES {fails} — recorded")
        raise SystemExit(1)
    print("L110 SECONDARY: descriptive run clean (S-V2, S-REGEN PASS); "
          "no bars fire on the secondary (descriptive per the frozen "
          "preregistration).")


if __name__ == "__main__":
    main()
