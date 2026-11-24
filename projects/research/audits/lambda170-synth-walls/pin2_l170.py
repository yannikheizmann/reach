#!/usr/bin/env python3
"""λ170 (unit 186) — C-4 SYNTH-WALLS second pre-skeleton L0 pin (the λ166
P4 precedent class: substrate pins + form-builds ONLY; NO walk/derive/r
measurements — those are the registered run's, gated behind the skeleton
commit).

THIS PROBE OWES THE SKELETON THE CONTROL-DESIGN PINS (all first-hand):

  P-CTRL-a  Wall-route agreement: for the 28 frozen primaries
            (fc1.random_net(k), k = 1..28, the UNCHANGED generator), does
            walls_path.build_walls_path(net) reproduce l157's own route
            (reps.build(net) -> rep["region"]["walls"], rep["M"]) exactly —
            same wall list (values AND order), same M?

  P-CTRL-b  Form-route byte-exactness (the CONTROL's decisive pin): for the
            28 primaries, does the declared form route (λ153's
            build_form_corpus text with the two declared adaptations —
            fnet := the net's forward eval via reps.net_eval; walls := the
            net's own wall list) reproduce the FROZEN λ112 stream bytes
            exactly (rec112["bytes_SC1"], via l157.ser1_bytes_SC1), i.e.
            affine / hinges / per-flat β byte-equal the frozen record?

  P-SYN-a   The same wall-route agreement checked on declared synthetic
            [2,3,2,1] nets (one per populated band from the bring-up's
            band_first6), wherever reps.build accepts the architecture.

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
sys.modules["sc1_machinery"] = sm      # walls_path's lazy top-level import
rp = sm.reps.rp
fc1 = _load("fc1_l170_pin2", os.path.join(E028, "run_fc1.py"))
reps = fc1.reps                        # l157's own route (l157 l.85-86)
wp = _load("wp_l170_pin2", os.path.join(L126, "walls_path.py"))
l153 = _load("l153_l170_pin2",
             os.path.join(L153D, "l153_regimeuniverse.py"))
l157 = _load("l157_l170_pin2",
             os.path.join(L157D, "l157_derive_skip.py"))
for attr in ("ser1_bytes_SC1", "R112", "build_stream", "derive_skip",
             "parse_stream"):
    assert hasattr(l157, attr), "l157 incomplete after SystemExit guard: %s" % attr


# ---- the declared form builder: λ153's build_form_corpus text with the
# TWO declared adaptations (fnet parameter; walls parameter). Identical to
# bringup_l170.py's build_form_synth (the bring-up's frozen text). ----------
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


def wall_list(walls):
    return [tuple(F(v) for v in w) for w in walls]


def main():
    t0 = time.time()
    out = {"p_ctrl_a": [], "p_ctrl_b": [], "p_syn_a": []}
    # The pinned primary k-set (λ157's own 28: rand01..rand12, rand14..rand27,
    # rand29, rand30 — rand13/rand28 were never primaries, absent from R112).
    PRIMARY_KS = [k for k in list(range(1, 31)) if k not in (13, 28)]
    assert len(PRIMARY_KS) == 28
    n_ok_a = 0
    n_ok_b = 0
    for k in PRIMARY_KS:
        nid = "rand%02d" % k
        rec = {"k": k, "nid": nid}
        net = fc1.random_net(k)[0]
        rep = reps.build(net)
        walls_rep = wall_list(rep["region"]["walls"])
        M_rep = rep["M"]
        wpd = wp.build_walls_path(net)
        walls_wp = wall_list(wpd["walls"])
        M_wp = wpd["M"]
        rec["walls_match"] = (walls_wp == walls_rep)
        rec["M_match"] = (M_wp == M_rep)
        rec["n_walls"] = len(walls_rep)
        rec["M_rep"] = str(M_rep)
        rec["M_wp"] = str(M_wp)
        if walls_wp != walls_rep:
            rec["walls_wp"] = [str(w) for w in walls_wp]
            rec["walls_rep"] = [str(w) for w in walls_rep]
        if rec["walls_match"] and rec["M_match"]:
            n_ok_a += 1
        # P-CTRL-b: the form route on the PRIMARY's own wall list + M
        try:
            rec112 = l157.R112[nid]
            form, meta = build_form_synth(net, walls_rep, M_rep)
            entries = []
            for fm, sg in zip(meta["flats_meta"], form["gens"]):
                ks = tuple(sorted(fm["lines"]))
                assert tuple(sorted(sg["sub_walls"])) == ks, \
                    "gen sub-triple != flat's sorted line triple"
                entries.append((ks[0], ks[1], ks[2], sg["beta"]))
            b1, s = l157.ser1_bytes_SC1(nid, M_rep, walls_rep,
                                        tuple(form["affine"]),
                                        list(form["hinges"]), entries)
            aff_frozen = [F(x) for x in rec112["coeffs"]["affine"]]
            gam_frozen = [F(x) for x in rec112["coeffs"]["hinges"]]
            bet_frozen = [F(x) for x in rec112["coeffs"]["flats"]]
            bet_form = [e[3] for e in entries]
            rec.update({
                "aff_match": list(form["affine"]) == aff_frozen,
                "hinges_match": list(form["hinges"]) == gam_frozen,
                "betas_match": bet_form == bet_frozen,
                "n_flats": len(entries),
                "bytes_match": (b1 == rec112["bytes_SC1"]),
                "rank_zeroed_cols": meta["rank_zeroed_cols"],
                "kge4_any": meta["kge4_any"],
            })
            if rec["bytes_match"]:
                n_ok_b += 1
            else:
                rec["bytes_formed"] = b1
                rec["bytes_frozen"] = rec112["bytes_SC1"]
        except AssertionError as exc:
            rec["form_error"] = "DESCOPE: %s" % (exc,)
        except Exception as exc:
            rec["form_error"] = "ERROR: %r" % (exc,)
        out["p_ctrl_a"].append(rec)
        out["p_ctrl_b"].append(rec)
        print("[P-CTRL] %s walls_match=%s M_match=%s bytes_match=%s %s"
              % (nid, rec.get("walls_match"), rec.get("M_match"),
                 rec.get("bytes_match"), rec.get("form_error", "")),
              flush=True)

    # P-SYN-a: wall-route agreement on declared synthetic nets (one per
    # populated band, the bring-up's band_first6 heads)
    SYN_BAND_HEADS = {9: 8, 10: 15, 11: 6, 12: 3}
    for band, k in SYN_BAND_HEADS.items():
        rec = {"band": band, "k": k}
        try:
            net, _pars = synth_net(k)
            wpd = wp.build_walls_path(net)
            walls_wp = wall_list(wpd["walls"])
            rep = reps.build(net)
            walls_rep = wall_list(rep["region"]["walls"])
            rec.update({
                "walls_match": walls_wp == walls_rep,
                "M_match": wpd["M"] == rep["M"],
                "M_wp": str(wpd["M"]), "M_rep": str(rep["M"]),
                "n_walls_wp": len(walls_wp), "n_walls_rep": len(walls_rep),
            })
        except Exception as exc:
            rec["error"] = "%r" % (exc,)
        out["p_syn_a"].append(rec)
        print("[P-SYN-A] %s" % rec, flush=True)

    out["summary"] = {
        "n_primaries": 28,
        "walls_route_agreement": n_ok_a,
        "form_bytes_match": n_ok_b,
        "cpu_sec": time.time() - t0,
    }
    with open(os.path.join(HERE, "l170-pin2.json"), "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True, default=str)
        fh.write("\n")
    print("wrote l170-pin2.json: walls agreement %d/28, bytes match %d/28 "
          "(%.1f s)" % (n_ok_a, n_ok_b, time.time() - t0), flush=True)

    loaded = sorted(m for m in sys.modules
                    if m and ("probe_pair87" in m or "l78" in m))
    assert not loaded, "IMPORT HYGIENE: forbidden modules loaded: %s" % loaded
    print("IMPORT HYGIENE: clean")


# ---- the declared synthetic generation route (bringup_l170.py's text,
# verbatim: ARCH [2,3,2,1]; the declared grid %13-6; lcg_stream(1000*k+7)) ---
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


if __name__ == "__main__":
    main()
