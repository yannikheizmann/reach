#!/usr/bin/env python3
"""λ170 (unit 186) — C-4 SYNTH-WALLS third pre-skeleton L0 pin: the
REGISTERED COHORT MEMBERSHIP, frozen BEFORE the skeleton commit (no
post-hoc selection freedom), + the selection-path descope census.

THE DECLARED SELECTION RULE (deterministic, no new randomness):
  over the pinned 400-draw population (k = 1..400, the bring-up's P-B
  population), per band W ∈ {9..12}: walk the band's nets in ascending k,
  run the pre-walk substrate battery (form build + stream roundtrip +
  G0 + GEN battery — the λ166 P4 precedent class, NO walk/baseline/r
  measurements), and collect the FIRST 4 STREAM-OK nets. The selection
  path's descopes are censused (which k, which reason), recorded never
  silently.

STREAM-OK := form builds (V2b/C-RANK/V2c clean) AND delta == n_flats AND
not kge4_any AND the gen sub-triples match the flats' sorted line
triples AND ser1_bytes_SC1 + parse_stream roundtrip clean AND
reconstruct_gens + make_f_stream + G0 (9×9 vs reps.net_eval) AND
gen_battery all clean.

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
L157D = os.path.join(ROOT, "audits", "lambda157-derive-skip")
L112D = os.path.join(ROOT, "audits", "lambda112-bytes-sc1-census")

PINS = {
    os.path.join(E028, "run_fc1.py"):
        "a1e7fffbc4d15c6336070dca001c7d9f9bb11b7c2661938ee23bcd204c8152be",
    os.path.join(L126, "sc1_machinery.py"):
        "e33a2140e6eceb904e7e9d16200ac30218a6ca76b517572374c14d37b07f7ead",
    os.path.join(L126, "walls_path.py"):
        "6049eb5af5b6d285172f4a651146a5bafdb66f2863f74c8cfb10c2c909bfd0b4",
    os.path.join(L153D, "l153_regimeuniverse.py"):
        "d223bcf2e1d152e76f54e1c3fcc34800fd49622497217932da60dfa318ca23bb",
    os.path.join(L157D, "l157_derive_skip.py"):
        "41ba22c0cb66cc003b52a0022f3bcc288b37ccdf17df21ddeef5cda53b393f38",
    os.path.join(L112D, "results-l112.json"):
        "c47864c778a97f1739d5c706ffcb3fc86f42d1c3a7515c94769c5b09915d1105",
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
sys.modules["sc1_machinery"] = sm
rp = sm.reps.rp
fc1 = _load("fc1_l170_pin3", os.path.join(E028, "run_fc1.py"))
reps = fc1.reps
wp = _load("wp_l170_pin3", os.path.join(L126, "walls_path.py"))
l153 = _load("l153_l170_pin3",
             os.path.join(L153D, "l153_regimeuniverse.py"))
l157 = _load("l157_l170_pin3",
             os.path.join(L157D, "l157_derive_skip.py"))
for attr in ("ser1_bytes_SC1", "parse_stream", "reconstruct_gens",
             "make_f_stream", "gen_battery"):
    assert hasattr(l157, attr), "l157 incomplete: %s" % attr

M_BOX = F(4)


def clip_interval(alpha, beta, lo, hi):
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


ARCH = [2, 3, 2, 1]


def rval_small(g):
    return F(next(g) % 13 - 6, 6)


def synth_net(k, arch=ARCH):
    g = fc1.lcg_stream(1000 * k + 7)

    def rval():
        return rval_small(g)

    def nonzero():
        v = rval()
        while v == 0:
            v = rval()
        return v

    n1, n2 = arch[1], arch[2]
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
    wpd = wp.build_walls_path(net)
    walls = [tuple(F(v) for v in w) for w in wpd["walls"]]
    onbox = [w for w in walls if seg_of_line(w) is not None]
    return walls, onbox, wpd["M"]


def build_form_synth(net, walls, M):
    n = len(walls)
    import itertools as _it
    for i, j in _it.combinations(range(n), 2):
        (a1, b1, c1), (a2, b2, c2) = walls[i], walls[j]
        cr = a1 * b2 - a2 * b1
        if cr == 0:
            same = (a1 * c2 == a2 * c1) and (b1 * c2 == b2 * c1)
            assert not same, "geometric-duplicate walls (V7b, F1-class)"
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
    pts = sm.cell_constraint_pts(walls, sm.box_cons(M))
    basis = sm.hinge_fns(walls) + [g["fn"] for g in gens]
    fnet = (lambda x, y, net=net: reps.net_eval(net, (x, y)))
    cons, rk, coeffs, neq = sm.solve_exact(basis, fnet, pts)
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
    mism = 0
    for i in range(9):
        for j in range(9):
            px = M * F(i - 4, 4)
            py = M * F(j - 4, 4)
            rhs = sum(c * bf(px, py) for c, bf in zip(coeffs, basis))
            if fnet(px, py) != rhs:
                mism += 1
    assert mism == 0, "%d V2c mismatches (KILL)" % mism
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
            "rescaled_any": any(fm["flags"]["rescaled"] for fm in flat_meta)}
    return form, meta


def substrate_battery(k):
    """The pre-walk substrate battery (λ166 P4 class): form + stream
    roundtrip + G0 + GEN. Returns the per-net record; STREAM-OK or the
    descope reason."""
    nid = "syn%04d" % k
    rec = {"k": k, "nid": nid}
    net, pars = synth_net(k)
    walls_all, onbox, Mcert = walls_and_box(net)
    rec["n_walls_total"] = len(walls_all)
    rec["n_walls_onbox"] = len(onbox)
    rec["cert_M"] = str(Mcert)
    if len(onbox) not in (9, 10, 11, 12):
        rec["status"] = "OUT-OF-BAND"
        return rec
    rec["band"] = len(onbox)
    try:
        form, meta = build_form_synth(net, onbox, F(4))
        rec.update({
            "n_flats": meta["n_flats"], "delta": meta["delta"],
            "kge4_any": meta["kge4_any"],
            "rescaled_any": meta["rescaled_any"],
            "rank_zeroed_cols": meta["rank_zeroed_cols"],
        })
        if meta["delta"] != meta["n_flats"] or meta["kge4_any"]:
            rec["status"] = "DESCOPE: kge4/multi-gen flat structure"
            return rec
        entries = []
        for fm, sg in zip(meta["flats_meta"], form["gens"]):
            ks = tuple(sorted(fm["lines"]))
            assert tuple(sorted(sg["sub_walls"])) == ks, \
                "gen sub-triple != flat's sorted line triple"
            entries.append((ks[0], ks[1], ks[2], sg["beta"]))
        b1, s = l157.ser1_bytes_SC1(nid, F(4), onbox,
                                    tuple(form["affine"]),
                                    list(form["hinges"]), entries)
        st = l157.parse_stream(s)
        assert st["walls"] == onbox
        assert st["aff"] == list(form["affine"])
        assert st["hinges"] == list(form["hinges"])
        assert st["M"] == F(4)
        rec["bytes_SC1"] = b1
        gens0, gp0 = l157.reconstruct_gens(st)
        fstr0 = l157.make_f_stream(st, gens0)
        mism0 = 0
        for i in range(9):
            for j in range(9):
                px = F(4) * F(i - 4, 4)
                py = F(4) * F(j - 4, 4)
                if fstr0(px, py) != reps.net_eval(net, (px, py)):
                    mism0 += 1
        assert mism0 == 0, "G0: stream expansion != net_eval"
        l157.gen_battery(st, gens0, gp0)
        rec["status"] = "STREAM-OK"
    except AssertionError as exc:
        rec["status"] = "DESCOPE: %s" % (exc,)
    except Exception as exc:
        rec["status"] = "ERROR: %r" % (exc,)
    return rec


def main():
    t0 = time.time()
    QUOTA = 4
    BANDS = (9, 10, 11, 12)
    # ---- pass 1: the 400-draw wall-count scan (deterministic; cross-check
    #      vs the bring-up's P-B hist) ------------------------------------
    band_members = {w: [] for w in BANDS}
    hist_on = {}
    for k in range(1, 401):
        net, _pars = synth_net(k)
        try:
            _walls_all, onbox, _Mcert = walls_and_box(net)
        except Exception as exc:
            hist_on["err"] = hist_on.get("err", 0) + 1
            continue
        wo = len(onbox)
        hist_on[wo] = hist_on.get(wo, 0) + 1
        if wo in band_members:
            band_members[wo].append(k)
    out = {"scan_onbox_hist": {str(a): b for a, b in sorted(hist_on.items())},
           "cohort": {}, "cohort_meta": {}, "selection_census": {},
           "quota_per_band": QUOTA}
    # ---- pass 2: per band, walk candidates ascending until QUOTA OK -----
    for w in BANDS:
        picked = []
        census = []
        for k in band_members[w]:
            if len(picked) >= QUOTA:
                break
            rec = substrate_battery(k)
            census.append({"k": k, "status": rec["status"]})
            if rec["status"] == "STREAM-OK":
                picked.append(k)
                out["cohort_meta"][str(k)] = {
                    "band": w, "n_walls_total": rec["n_walls_total"],
                    "n_walls_onbox": rec["n_walls_onbox"],
                    "n_flats": rec["n_flats"], "delta": rec["delta"],
                    "cert_M": rec["cert_M"],
                    "rank_zeroed_cols": rec["rank_zeroed_cols"],
                    "rescaled_any": rec["rescaled_any"],
                    "bytes_SC1": rec["bytes_SC1"],
                }
        out["cohort"][str(w)] = picked
        out["selection_census"][str(w)] = census
        print("[PIN3] band %d: cohort %s (from %d candidates; %d checked)"
              % (w, picked, len(band_members[w]), len(census)), flush=True)
    out["cpu_sec"] = time.time() - t0
    with open(os.path.join(HERE, "l170-pin3.json"), "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True, default=str)
        fh.write("\n")
    print("wrote l170-pin3.json (%.1f s)" % (time.time() - t0), flush=True)

    loaded = sorted(m for m in sys.modules
                     if m and ("probe_pair87" in m or "l78" in m))
    assert not loaded, "IMPORT HYGIENE: forbidden modules loaded: %s" % loaded
    print("IMPORT HYGIENE: clean")


if __name__ == "__main__":
    main()
