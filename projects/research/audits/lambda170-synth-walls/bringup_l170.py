#!/usr/bin/env python3
"""λ170 (unit 186) — C-4 SYNTH-WALLS pre-skeleton bring-up probe
(the λ166 P4 precedent class: generation-route pins + form-builds
ONLY; NO walk/derive/r measurements — those are the registered run's,
gated behind the skeleton commit).

PINS THIS PROBE OWES THE SKELETON (all first-hand, exact):

  P-A  The [2,2,2,1] wall ceiling: the register's premise ("a
       parameter-grid variant ... reaching W ∈ {9..12}") is tested at
       the declared small-magnitude grid — total + on-box wall counts
       over drawn [2,2,2,1] nets (both W1 conventions: the primaries'
       W1 = I and the census's general W1). Structural ceiling: 2
       layer-1 lines + ≤ 3 zero-set support lines per layer-2 neuron
       = 8 (the corpus census's own maximum over 10,000 nets).

  P-B  The declared synthetic generation route ([2,3,2,1], the
       declared small-magnitude grid): the on-box wall-count
       distribution over draws — do the W ∈ {9..12} bands populate?

  P-C  Stream compatibility per band (the λ166 smoke class): form
       builds via the λ153 corpus route text with the two declared
       adaptations (fnet := the net's forward eval; walls := the
       on-box wall list at M = 4) — kge4 / one-gen-per-k3-flat /
       V2b consistency / C-RANK zeroings / V2c mandatory sweep /
       certified-M ≥ 4 gate. NO walk measurements.

EXACTNESS: exact Fractions everywhere; floats only in timing fields.
probe_pair87.py NEVER imported; l78-fg-p1-verify2.py NEVER imported.
"""
import importlib.util
import json
import os
import sys
import time
from fractions import Fraction as F

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
E028 = os.path.join(ROOT, "experiments", "exp-028-hinge-expansions")
L126 = os.path.join(ROOT, "audits", "lambda126-canon-eval")
L153D = os.path.join(ROOT, "audits", "lambda153-regime-universe")
L105 = os.path.join(ROOT, "audits", "lambda105-census-base-rate")

# ---- sha pins (asserted at load; the frozen substrate set) ---------------
PINS = {
    os.path.join(E028, "run_fc1.py"):
        "a1e7fffbc4d15c6336070dca001c7d9f9bb11b7c2661938ee23bcd204c8152be",
    os.path.join(L126, "sc1_machinery.py"):
        "e33a2140e6eceb904e7e9d16200ac30218a6ca76b517572374c14d37b07f7ead",
    os.path.join(L126, "walls_path.py"):
        "6049eb5af5b6d285172f4a651146a5bafdb66f2863f74c8cfb10c2c909bfd0b4",
    os.path.join(L153D, "l153_regimeuniverse.py"):
        "d223bcf2e1d152e76f54e1c3fcc34800fd49622497217932da60dfa318ca23bb",
    os.path.join(L105, "base_rate_census.py"):
        "b4bca89279f13fbe67857f8c15d980be2655ca9c155a886116e9a1dc5915a864",
}


def sha_check(path):
    import hashlib
    h = hashlib.sha256(open(path, "rb").read()).hexdigest()
    if PINS[path] != h:
        raise SystemExit("SHA256 PIN MISMATCH for %s: %s" % (path, h))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


for p in PINS:
    sha_check(p)

sm = _load("sc1_machinery", os.path.join(L126, "sc1_machinery.py"))
sys.modules["sc1_machinery"] = sm      # walls_path's lazy top-level import
reps = sm.reps                    # the single frozen machinery instance
rp = reps.rp
fc1 = sm.fc1                      # run_fc1 as loaded BY the machinery
wp = _load("wp_l170_bringup", os.path.join(L126, "walls_path.py"))
l153 = _load("l153_l170_bringup",
             os.path.join(L153D, "l153_regimeuniverse.py"))
kv = l153.kv

# ---- copied VERBATIM from base_rate_census.py l.199-234 (provenance) ----
M_BOX = F(4)


def clip_interval(alpha, beta, lo, hi):
    """run_fg2.py l.124-134, verbatim (via base_rate_census l.199)."""
    if alpha == 0:
        if lo <= beta <= hi:
            return (None, None)
        return ("empty",)
    l1 = (lo - beta) / alpha
    h1 = (hi - beta) / alpha
    if alpha < 0:
        l1, h1 = h1, l1
    return (l1, h1)


def seg_of_line(line, lo=-M_BOX, hi=M_BOX):
    """run_fg2.py l.137-160, verbatim (via base_rate_census l.212)."""
    a1, a2, c = line
    if a2 != 0 and abs(a2) >= abs(a1):
        axis, alpha, beta = 0, -a1 / a2, -c / a2
        scale = (a1 * a1 + a2 * a2) / (a2 * a2)
    elif a1 != 0:
        axis, alpha, beta = 1, -a2 / a1, -c / a1
        scale = (a1 * a1 + a2 * a2) / (a1 * a1)
    else:
        return None
    iv = clip_interval(alpha, beta, lo, hi)
    if iv == ("empty",):
        return None
    l1, h1 = iv
    if l1 is None:
        l1, h1 = lo, hi
    tlo, thi = max(l1, lo), min(h1, hi)
    if tlo > thi:
        return None
    return {"axis": axis, "alpha": alpha, "beta": beta,
            "tlo": tlo, "thi": thi,
            "len2": (thi - tlo) * (thi - tlo) * scale}


# ---- the declared synthetic generation route (design under test) --------
# The λ170 declared grid: the SAME pinned-LCG + denominator-6 idiom as the
# primaries' run_fc1.random_net, with the declared small-magnitude value
# range (13 values in [-1, 1], step 1/6) and the declared architecture
# width [2,3,2,1] (the dated L0 premise correction — see the skeleton's
# dated layer: [2,2,2,1] has a structural wall ceiling of 8).
ARCH = [2, 3, 2, 1]


def rval_small(g):
    """The declared grid expression (the ONE parameter-grid constant
    change vs run_fc1.random_net's rval: %25-12 -> %13-6)."""
    return F(next(g) % 13 - 6, 6)


def synth_net(k, arch=ARCH, w1_identity=False):
    """The declared synthetic net draw, seed convention verbatim from
    run_fc1.random_net (lcg_stream(1000*k+7), one stream per net)."""
    g = fc1.lcg_stream(1000 * k + 7)

    def rval():
        return rval_small(g)

    def nonzero():
        v = rval()
        while v == 0:
            v = rval()
        return v

    n1, n2 = arch[1], arch[2]
    if w1_identity:
        assert n1 == 2
        W1 = [[F(1), F(0)], [F(0), F(1)]]
    else:
        W1 = [[nonzero(), nonzero()] for _ in range(n1)]
    b1 = [rval() for _ in range(n1)]
    W2 = [[nonzero() for _ in range(n1)] for _ in range(n2)]
    b2 = [rval() for _ in range(n2)]
    outw = [nonzero() for _ in range(n2)]
    net = rp.Net(list(arch), [
        (W1, b1),
        (W2, b2),
        ([list(outw)], [F(0)]),
    ])
    pars = {"W1": [[str(x) for x in r] for r in W1],
            "b1": [str(x) for x in b1],
            "W2": [[str(x) for x in r] for r in W2],
            "b2": [str(x) for x in b2],
            "outw": [str(x) for x in outw]}
    return net, pars


def walls_and_box(net):
    """λ126's walls-path (the pre-table portion of reps.build, the
    trained-leg route) + the census on-box filter."""
    wpd = wp.build_walls_path(net)
    walls = [tuple(F(v) for v in w) for w in wpd["walls"]]
    onbox = [w for w in walls if seg_of_line(w) is not None]
    return walls, onbox, wpd["M"]


# ---- the declared form builder: λ153's build_form_corpus text with the
# TWO declared adaptations (fnet parameter; walls parameter). The C-RANK
# block is l153's verbatim (solve_pinned imported from l153). ------------
def build_form_synth(net, walls, M):
    n = len(walls)
    # V7b geometric-duplicate contingency (verbatim λ112/λ153)
    import itertools as _it
    for i, j in _it.combinations(range(n), 2):
        (a1, b1, c1), (a2, b2, c2) = walls[i], walls[j]
        cr = a1 * b2 - a2 * b1
        if cr == 0:
            same = (a1 * c2 == a2 * c1) and (b1 * c2 == b2 * c1)
            assert not same, "geometric-duplicate walls (V7b, F1-class)"
    # flats: in-box concurrences of >= 3 wall lines (verbatim λ112/λ153)
    cand = {}
    for i, j in _it.combinations(range(n), 2):
        (a1, b1, c1), (a2, b2, c2) = walls[i], walls[j]
        det = a1 * b2 - a2 * b1
        if det == 0:
            continue
        x = ((-c1) * b2 - b1 * (-c2)) / det
        y = (a1 * (-c2) - (-c1) * a2) / det
        if abs(x) <= M and abs(y) <= M:
            cand.setdefault((x, y), set()).update([i, j])
    flats = []
    for (pt, ks0) in cand.items():
        full = {i for i in range(n)
                if walls[i][0] * pt[0] + walls[i][1] * pt[1]
                + walls[i][2] == 0}
        if len(full) >= 3:
            flats.append((pt, sorted(full)))
    flats.sort(key=lambda t: (t[0][0], t[0][1], t[1]))
    flat_data, gens, flat_meta = [], [], []
    for (pt, ks) in flats:
        sub_lines = [walls[i] for i in ks]
        det_ok = sm.verify_rule_determinism(sub_lines, pt)
        assert det_ok, "rule not deterministic at %s" % (pt,)
        gl, flags, _ = sm.sc1_gens_for_flat(sub_lines, pt)
        flat_data.append((pt, ks, gl))
        gens.extend(gl)
        flat_meta.append({"pt": [str(pt[0]), str(pt[1])],
                          "lines": ks, "flags": flags})
    delta = len(gens)
    dimb = 3 + n + delta
    # V2b (verbatim λ153; fnet ADAPTED: the synthetic net's forward eval)
    pts = sm.cell_constraint_pts(walls, sm.box_cons(M))
    basis = sm.hinge_fns(walls) + [g["fn"] for g in gens]
    fnet = (lambda x, y, net=net: reps.net_eval(net, (x, y)))
    cons, rk, coeffs, neq = sm.solve_exact(basis, fnet, pts)
    # A-153c: the C-RANK declared resolution (verbatim λ153 block)
    zeroed = []
    while (not cons) or any(c is None for c in coeffs):
        unresolved = [i for i, c in enumerate(coeffs) if c is None]
        pick = None
        for i in unresolved:
            if i >= 3 + n:
                pick = i
                break
        if pick is None:
            for i in unresolved:
                if 3 <= i < 3 + n:
                    pick = i
                    break
        if pick is None or not cons:
            raise AssertionError(
                "V2b inconsistent (cons=%s, unresolved=%s) — F1-class"
                % (cons, unresolved))
        zeroed.append(pick)
        rows = []
        for q in pts:
            rows.append([bf(*q) for bf in basis] + [fnet(*q)])
        for z in zeroed:
            row = [F(0)] * (dimb + 1)
            row[z] = F(1)
            rows.append(row)
        cons, rk, coeffs, neq = l153.solve_pinned(rows, dimb)
    assert all(c is not None for c in coeffs), "coeffs unresolved after C-RANK"
    # V2c fresh-point sweep (verbatim; MANDATORY)
    mism = 0
    for i in range(9):
        for j in range(9):
            px = M * F(i - 4, 4)
            py = M * F(j - 4, 4)
            rhs = sum(c * bf(px, py) for c, bf in zip(coeffs, basis))
            if fnet(px, py) != rhs:
                mism += 1
    assert mism == 0, "%d V2c mismatches (KILL)" % mism
    # serialization (verbatim λ126/λ153 A3 route)
    ser_gens = []
    gi = 0
    for (pt, ks, gl) in flat_data:
        for g in gl:
            sg = sm.serialize_gen(g, ks, walls, coeffs[3 + n + gi])
            sg["flat_pt"] = [str(pt[0]), str(pt[1])]
            ser_gens.append(sg)
            gi += 1
    form = {"M": M, "walls": walls, "affine": tuple(coeffs[0:3]),
            "hinges": list(coeffs[3:3 + n]), "gens": ser_gens}
    meta = {"n_walls": n, "n_flats": len(flats), "delta": delta,
            "n_solve_pts": neq, "rank_zeroed_cols": zeroed,
            "flats_meta": flat_meta,
            "kge4_any": any(fm["flags"]["kge4"] for fm in flat_meta),
            "rescaled_any": any(fm["flags"]["rescaled"] for fm in flat_meta),
            "strict_any_false": any(not fm["flags"]["strict"]
                                    for fm in flat_meta)}
    return form, meta


def main():
    t0 = time.time()
    out = {"pin_a_2221": [], "pin_b_hist": {}, "pin_c": [], "bands": {}}

    # ---- P-A: the [2,2,2,1] ceiling at the declared small grid ----------
    for variant in ("general_w1", "identity_w1"):
        tots, onbx = [], []
        for k in range(1, 101):
            net, _ = synth_net(k, arch=[2, 2, 2, 1],
                               w1_identity=(variant == "identity_w1"))
            walls, onbox, Mcert = walls_and_box(net)
            tots.append(len(walls))
            onbx.append(len(onbox))
        out["pin_a_2221"].append({
            "variant": variant, "n_draws": 100,
            "max_total_walls": max(tots), "max_onbox_walls": max(onbx),
            "total_hist": {str(w): tots.count(w) for w in sorted(set(tots))},
            "onbox_hist": {str(w): onbx.count(w) for w in sorted(set(onbx))},
        })
        print("[P-A] %s: max total %d, max onbox %d, hist tot %s"
              % (variant, max(tots), max(onbx),
                 {w: tots.count(w) for w in sorted(set(tots))}), flush=True)

    # ---- P-B: the declared [2,3,2,1] synthetic grid ----------------------
    hist_tot, hist_on = {}, {}
    band_nets = {w: [] for w in (9, 10, 11, 12)}
    draws = 400
    for k in range(1, draws + 1):
        net, pars = synth_net(k)
        try:
            walls, onbox, Mcert = walls_and_box(net)
        except Exception as exc:
            out.setdefault("pB_errors", []).append((k, repr(exc)))
            continue
        wt, wo = len(walls), len(onbox)
        hist_tot[wt] = hist_tot.get(wt, 0) + 1
        hist_on[wo] = hist_on.get(wo, 0) + 1
        if wo in band_nets and len(band_nets[wo]) < 6:
            band_nets[wo].append({"k": k, "pars": pars,
                                  "total_walls": wt, "cert_M": str(Mcert)})
    out["pin_b_hist"] = {"n_draws": draws,
                         "total_hist": {str(k2): v
                                        for k2, v in sorted(hist_tot.items())},
                         "onbox_hist": {str(k2): v
                                        for k2, v in sorted(hist_on.items())},
                         "band_first6": {str(w): [b["k"] for b in v]
                                         for w, v in band_nets.items()}}
    print("[P-B] draws %d; onbox hist %s" % (draws, dict(sorted(hist_on.items()))),
          flush=True)
    for w in (9, 10, 11, 12):
        print("[P-B] band W=%d: first %d ks %s cert_M %s"
              % (w, len(band_nets[w]), [b["k"] for b in band_nets[w]],
                 [b["cert_M"] for b in band_nets[w]]), flush=True)

    # ---- P-C: stream compatibility per band (form builds ONLY) -----------
    for w in (9, 10, 11, 12):
        for b in band_nets[w][:3]:
            net, pars = synth_net(b["k"])
            rec = {"band": w, "k": b["k"]}
            try:
                walls, onbox, Mcert = walls_and_box(net)
                assert len(onbox) == w, "band drift"
                rec["cert_M_ge_4"] = Mcert >= 4
                rec["cert_M"] = str(Mcert)
                form, meta = build_form_synth(net, onbox, F(4))
                rec.update({
                    "n_walls": meta["n_walls"], "n_flats": meta["n_flats"],
                    "delta": meta["delta"],
                    "one_gen_per_flat": meta["delta"] == meta["n_flats"],
                    "kge4_any": meta["kge4_any"],
                    "rescaled_any": meta["rescaled_any"],
                    "rank_zeroed_cols": meta["rank_zeroed_cols"],
                    "v2c_clean": True,
                    "status": "STREAM-OK" if (meta["delta"] == meta["n_flats"]
                                              and not meta["kge4_any"]) else
                              "DESCOPE",
                })
                # stream-construction probe (parse-level only, uncounted):
                # the serialized entries must roundtrip l157's conventions
                entries = []
                for fm, sg in zip(meta["flats_meta"], form["gens"]):
                    ks = tuple(sorted(fm["lines"]))
                    assert tuple(sorted(sg["sub_walls"])) == ks, \
                        "gen sub-triple != flat's sorted line triple"
                    entries.append((ks[0], ks[1], ks[2], sg["beta"]))
            except AssertionError as exc:
                rec["status"] = "DESCOPE: %s" % (exc,)
            except Exception as exc:
                rec["status"] = "ERROR: %r" % (exc,)
            out["pin_c"].append(rec)
            print("[P-C] %s" % rec, flush=True)

    out["cpu_sec"] = time.time() - t0
    with open(os.path.join(HERE, "l170-bringup.json"), "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True, default=str)
        fh.write("\n")
    print("wrote l170-bringup.json (%.1f s)" % (time.time() - t0))

    loaded = sorted(m for m in sys.modules
                    if m and ("probe_pair87" in m or "l78" in m))
    assert not loaded, "IMPORT HYGIENE: forbidden modules loaded: %s" % loaded
    print("IMPORT HYGIENE: clean")


if __name__ == "__main__":
    main()
