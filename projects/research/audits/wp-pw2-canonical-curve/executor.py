#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""executor.py — WP-PW2 canonicalize-BEFORE-slice lane (frozen prereg:
audits/wp-pw2-canonical-curve/skeleton.md, BEFORE this run).
Composes two COMMITTED, sha-pinned, READ-ONLY substrates:
  - the P-W1 executor (sha256[:16] 878355d208103c24) — the curve
    pipeline (slicing, exact-LSQ families, orderers, arm candidates,
    byte accounting with the amendment-4 perm rule, WP-H machinery);
  - the P7 canonical-form executor (sha256[:16] b24933cac0f8358d) —
    canonicalize_A ONLY (arm A: C1 -> fixpoint{C2,C3,C5,C4,C6} ->
    C7, exact, per-step certified) + same_net.
Arms per the skeleton: ADDR-ORIG / ADDR-CAN (both perm-free,
code-resident address enumerations, granularities S + C) and the
SORT-CAN diagnostic (perm charged + uncharged). Baselines: row zero
(rz16) and the canonical floor (c16 = rebuilt canonical curve
bytes*(1/16) + the P7 side byte). B-K1 uses the SIDE-SYMMETRIC rule
(skeleton §3): the curve arms pay the side byte like the floor does —
hit iff arm_bytes < c16_raw AND arm_bytes + side < rz16. Certified error is the FULL-chain
error vs the ORIGINAL net (canonicalization is eps = 0). Controls:
T0 (WP-H row zero), T0' (P7 reproduction: sizes / changed / floors
on ALL nonconstant nets, full curve byte-match on 3 declared nets),
B4 (table == row zero AND table-CAN == canonical curve), the WP-H
RED battery + amendment-4 perm hand-cases via the imported P-W1
smoke, determinism x2. Value-path guard inherited (floats only in
cost-model reals + the declared rationalized T3 basis). ONE
process; exit 0 pass, 1 registered FAIL, 2 crash (preserved)."""

import hashlib
import json
import math
import os
import statistics
import subprocess
import sys
import time
import traceback
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
F = Fraction

N_CHECKS = [0]
FAILS = []


def check(cond, msg):
    N_CHECKS[0] += 1
    if not cond:
        FAILS.append(msg)
        print(f"  FAIL  {msg}")
    return cond


def _load(name, path):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _sha16(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()[:16]


def _assert_load(name, path, pin):
    got = _sha16(path)
    if got != pin:
        raise RuntimeError(f"substrate sha mismatch for {path}: "
                           f"{got} != pinned {pin}")
    return _load(name, path)


P1 = _assert_load("pw1exec", os.path.join(
    ROOT, "audits", "wp-pw1-weight-curve", "executor.py"),
    "878355d208103c24")
P7E = _assert_load("p7exec", os.path.join(
    ROOT, "audits", "wp-p7-canonical-form", "executor.py"),
    "b24933cac0f8358d")

CEN = P1.CEN
rp = P1.rp
FAMILIES = P1.FAMILIES
SWEEP = P1.SWEEP
GATES = P1.GATES

# machinery re-exports (thin aliases; the pinned substrates govern)
build_ipnet = P1.build_ipnet
certified_error = P1.certified_error
quantize_layers = P1.quantize_layers
entropy_accounting = P1.entropy_accounting
net_params = P1.net_params
scalar_slices = P1.scalar_slices
column_slices = P1.column_slices
arm_S_candidate = P1.arm_S_candidate
arm_C_candidate = P1.arm_C_candidate
optimized_path = P1.optimized_path
bytes_star = P1.bytes_star
bytes_star_arm = P1.bytes_star_arm
b4_table = P1.b4_table
red_permutation = P1.red_permutation
rebuild_corpus = P1.rebuild_corpus
canonicalize_A = P7E.canonicalize_A
same_net = P7E.same_net


# ---- the canonical chain -------------------------------------------------

def canonical_curve(A_orig, sizes_c, layers_c):
    """The P7 chain: quantized canonical net vs the ORIGINAL net,
    per-layer entropy accounting (the WP-H accounting verbatim)."""
    curve = []
    for b in SWEEP:
        ql = quantize_layers(layers_c, b)
        ent_bits, _, raw_bits = entropy_accounting(ql, b)
        B = build_ipnet(sizes_c, ql)
        err, arg = certified_error(A_orig, B)
        curve.append({"b": b, "ent_bytes": math.ceil(ent_bits / 8),
                     "err": str(err), "err_f": float(err)})
    return curve


def addr_arms(net, A, perms_kind="identity"):
    """Address-order arms on one net (original or canonical): S + C,
    all families, b sweep. perm-free (code-resident enumeration)."""
    sl = scalar_slices(net)
    n = len(sl)
    idperm = list(range(n))
    cols = column_slices(net)
    idperms = [list(range(len(c))) for c in cols]
    out = {"S": {}, "C": {}}
    for fam in FAMILIES:
        sw = []
        for b in SWEEP:
            cand = arm_S_candidate(net, sl, idperm, fam, b)
            if cand is None:
                sw = None
                break
            B = build_ipnet(net.sizes, cand["layers"])
            err, _ = certified_error(A, B)
            sw.append({"b": b, "bytes": cand["bytes_noperm"],
                       "coef_bits": round(cand["coef_bits"], 6),
                       "resid_bits": round(cand["resid_bits"], 6),
                       "err": str(err), "err_f": float(err)})
        out["S"][fam] = sw
    for fam in FAMILIES:
        sw = []
        for b in SWEEP:
            cand = arm_C_candidate(net, cols, idperms, fam, b)
            if cand is None:
                sw = None
                break
            B = build_ipnet(net.sizes, cand["layers"])
            err, _ = certified_error(A, B)
            sw.append({"b": b, "bytes": cand["bytes_noperm"],
                       "coef_bits": round(cand["coef_bits"], 6),
                       "resid_bits": round(cand["resid_bits"], 6),
                       "bias_bits": round(cand["bias_bits"], 6),
                       "err": str(err), "err_f": float(err)})
        out["C"][fam] = sw
    return out


def sort_can_arm(net_c, A):
    """SORT-CAN diagnostic: sorted scalar order on the canonical net;
    bytes = perm charged, bytes_noperm = the B2-style reference."""
    sl = scalar_slices(net_c)
    perm, _ = optimized_path(sl)
    out = {}
    for fam in FAMILIES:
        sw = []
        for b in SWEEP:
            cand = arm_S_candidate(net_c, sl, perm, fam, b)
            if cand is None:
                sw = None
                break
            B = build_ipnet(net_c.sizes, cand["layers"])
            err, _ = certified_error(A, B)
            sw.append({"b": b, "bytes": cand["bytes"],
                       "bytes_noperm": cand["bytes_noperm"],
                       "err": str(err), "err_f": float(err)})
        out[fam] = sw
    return out, perm


def best_bytes(arm_dict, gate, key="bytes"):
    """Best over families + granularities (dict S/C of family sweeps)
    or a flat family dict (SORT-CAN)."""
    best = None
    if "S" in arm_dict and "C" in arm_dict:
        it = (arm_dict["S"].items(), arm_dict["C"].items())
    else:
        it = (arm_dict.items(),)
    for fams in it:
        for fam, sw in fams:
            if sw is None:
                continue
            v = bytes_star_arm(sw, gate, key)
            if v is not None and (best is None or v < best):
                best = v
    return best


# ---- controls -------------------------------------------------------------

def t0_row_zero(trained, random):
    wph = json.load(open(os.path.join(
        ROOT, "audits", "wp-harness-protocol", "results-wph.json")))
    ok = True
    for tag in ("pwl3-a0-s0", "fold-a1-s1", "rnd-a2-s0"):
        pop = "random" if tag.startswith("rnd") else "trained"
        net = (random if pop == "random" else trained)[tag]["net"]
        _, curve = P1.sweep_baseline(net)
        ref = wph[pop][tag]["curve"]
        for b in SWEEP:
            if (curve[b]["err"] != ref[b]["err"]
                    or curve[b]["ent_bytes"] != ref[b]["ent_bytes"]):
                ok = False
                check(False, f"T0 {tag} b={b}")
    if ok:
        check(True, "")
    return ok


def t0_prime(trained, random):
    """P7 reproduction: canonical sizes + changed + floors on ALL
    nets; the full canonical curve byte-match on 3 declared nets;
    the const classification on all nets."""
    wpp7 = json.load(open(os.path.join(
        ROOT, "audits", "wp-p7-canonical-form", "results-wpp7.json")))
    ok_all = True
    n_checked = 0
    for pop, nets in (("trained", trained), ("random", random)):
        for tag, rec in nets.items():
            net = rec["net"]
            ref = wpp7[pop][tag]
            refA = ref["armA"]
            sizes_c, layers_c, fired, certs, is_const = \
                canonicalize_A(list(net.sizes), net.layers)
            check(is_const == ref["const"], f"T0' const {pop}/{tag}")
            if is_const:
                continue
            changed = not same_net(list(net.sizes), net.layers,
                                   sizes_c, layers_c)
            net_c = rp.Net(sizes_c, layers_c)
            A = build_ipnet(net.sizes, net.layers)
            ccurve = canonical_curve(A, sizes_c, layers_c)
            c16 = bytes_star(ccurve, GATES[0])
            c256 = bytes_star(ccurve, GATES[1])
            side = 1 if changed else 0
            my_floors = {"1_16": (None if c16 is None else
                                 c16 + side),
                         "1_256": (None if c256 is None else
                                   c256 + side),
                         "side": side}
            bad = (list(sizes_c) != list(refA["sizes"])
                   or changed != refA["changed"]
                   or my_floors != refA["floors"])
            if bad:
                ok_all = False
                check(False, f"T0' floors/sizes/changed {pop}/{tag}:"
                      f" {my_floors} vs {refA['floors']}")
            if tag in ("bump-a0-s1", "bump-a1-s0", "rnd-a1-s0"):
                for b in SWEEP:
                    if (ccurve[b]["err"] != refA["curve"][b]["err"]
                            or ccurve[b]["ent_bytes"]
                            != refA["curve"][b]["ent_bytes"]):
                        ok_all = False
                        check(False, f"T0' curve {pop}/{tag} b={b}")
            n_checked += 1
    if ok_all:
        check(True, "")
    return ok_all, n_checked


def b4_canonical(net, sizes_c, layers_c):
    """B4 table-CAN: the identity quantization of the canonical net
    (b = 8) must reproduce the canonical curve's own symbol stream —
    the table arm on the canonical net IS the canonical entropy
    accounting (checked as exact multiset equality of the symbol
    stream)."""
    ql = quantize_layers(layers_c, 8)
    syms_curve = []
    for (W, bias) in ql:
        for row in W:
            for x in row:
                t = x * (1 << 8)
                syms_curve.append(int(t))
        for x in bias:
            t = x * (1 << 8)
            syms_curve.append(int(t))
    sl = scalar_slices(rp.Net(sizes_c, layers_c))
    syms_arm = [int(P1.q_b(x, 8) * (1 << 8)) for x in sl]
    return sorted(syms_curve) == sorted(syms_arm)


# ---- production ------------------------------------------------------------

def compute_production():
    frozen, trained, random = rebuild_corpus()
    P1.loader_controls(frozen, trained, random)
    check(not P1.FAILS, f"P1 loader controls: {P1.FAILS[:3]}")
    t0_row_zero(trained, random)
    t0p_ok, n_nonconst = t0_prime(trained, random)
    # RED-permutation via the P-W1 machinery on a declared net
    check(red_permutation(trained["xor4-a2-s0"]["net"]),
          "RED-permutation")
    # B4 (original nets, 3 declared)
    for tag in ("xor4-a2-s0", "pwl3-a0-s0", "rnd-a2-s0"):
        net = (random if tag.startswith("rnd") else trained)[tag]["net"]
        check(b4_table(net), f"B4 table vs row zero ({tag})")
    # B4-CAN on 3 declared nets (nonconstant ones)
    for tag in ("bump-a0-s1", "pwl3-a2-s0", "rnd-a1-s0"):
        pop = "random" if tag.startswith("rnd") else "trained"
        net = (random if pop == "random" else trained)[tag]["net"]
        sizes_c, layers_c, _, _, is_const = canonicalize_A(
            list(net.sizes), net.layers)
        if not is_const:
            check(b4_canonical(net, sizes_c, layers_c),
                  f"B4 table-CAN ({tag})")

    rec = {"trained": {}, "random": {}}
    for pop, nets in (("trained", trained), ("random", random)):
        for tag, r in nets.items():
            net = r["net"]
            A = build_ipnet(net.sizes, net.layers)
            _, base_curve = P1.sweep_baseline(net)
            rz16 = bytes_star(base_curve, GATES[0])
            sizes_c, layers_c, fired, certs, is_const = \
                canonicalize_A(list(net.sizes), net.layers)
            entry = {"sizes": list(net.sizes),
                     "params": net_params(net.sizes),
                     "rz16": rz16, "const": is_const}
            if is_const:
                entry["canonical"] = {"sizes": list(sizes_c)}
                rec[pop][tag] = entry
                continue
            net_c = rp.Net(sizes_c, layers_c)
            ccurve = canonical_curve(A, sizes_c, layers_c)
            c16_raw = bytes_star(ccurve, GATES[0])
            changed = not same_net(list(net.sizes), net.layers,
                                   sizes_c, layers_c)
            side = 1 if changed else 0
            c16 = None if c16_raw is None else c16_raw + side
            arms_orig = addr_arms(net, A)
            arms_can = addr_arms(net_c, A)
            sort_can, perm = sort_can_arm(net_c, A)
            entry.update({
                "canonical_sizes": list(sizes_c),
                "canonical_params": net_params(sizes_c),
                "changed": changed, "side": side,
                "c16_raw": c16_raw,
                "c16": c16,
                "canonical_curve": ccurve,
                "fired_rules": {k: (v if not isinstance(v, list)
                                   else [list(x) for x in v])
                                for k, v in fired.items()},
                "addr_orig": arms_orig,
                "addr_can": arms_can,
                "sort_can": sort_can,
            })
            rec[pop][tag] = entry
            print(f"  {pop}/{tag} done", flush=True)

    # ---- bars ----
    bk1_hits = []
    bk2_rows = []
    bk2_survivors = 0
    bk2_winner_pool = 0
    bk3_rows = []
    # P-W1's B2 winners (from the landed record)
    pw1 = json.load(open(os.path.join(
        ROOT, "audits", "wp-pw1-weight-curve", "results-pw1.json")))
    pw1_b2 = {(h[0], h[1]) for h in
              pw1["bars"]["B2"]["hits_noperm"]}
    for pop in ("trained", "random"):
        for tag, r in rec[pop].items():
            if r["const"]:
                continue
            rz16, c16 = r["rz16"], r["c16"]
            c16_raw, side = r["c16_raw"], r["side"]
            a_can = best_bytes(r["addr_can"], GATES[0])
            a_orig = best_bytes(r["addr_orig"], GATES[0])
            sc = best_bytes(r["sort_can"], GATES[0], "bytes")
            sc_np = best_bytes(r["sort_can"], GATES[0],
                               "bytes_noperm")
            r["addr_can_best"] = a_can
            r["addr_orig_best"] = a_orig
            r["sort_can_best"] = sc
            r["sort_can_noperm_best"] = sc_np
            # SIDE-SYMMETRIC accounting (skeleton §3 B-K1): the curve
            # arms reconstruct the canonical shape and pay the side
            # byte exactly like the canonical floor does.
            if (a_can is not None and c16_raw is not None
                    and rz16 is not None
                    and a_can < c16_raw
                    and a_can + side < rz16):
                bk1_hits.append((pop, tag, a_can + side, c16, rz16))
            bk2_rows.append({
                "tag": f"{pop}/{tag}",
                "addr_can": a_can, "addr_orig": a_orig,
                "side": side,
                "ratio": (a_can / a_orig if (a_can is not None
                                             and a_orig) else None),
            })
            if (pop, tag) in pw1_b2:
                bk2_winner_pool += 1
                if sc_np is not None and rz16 is not None \
                        and sc_np + side < rz16:
                    bk2_survivors += 1
            bk3_rows.append({
                "tag": f"{pop}/{tag}",
                "sort_can_noperm": sc_np, "addr_can": a_can,
            })
    ratios = [x["ratio"] for x in bk2_rows if x["ratio"] is not None]
    rec["bars"] = {
        "B_K1": {"hits": bk1_hits,
                 "verdict": ("CANONICITY-PRECONDITION" if bk1_hits
                             else "ENTROPY-COUPLING-ONLY")},
        "B_K2": {"rows": bk2_rows,
                 "median_ratio": (statistics.median(ratios)
                                  if ratios else None),
                 "pw1_b2_winner_pool": bk2_winner_pool,
                 "pw1_b2_survivors_canonical": bk2_survivors},
        "B_K3": {"rows": bk3_rows},
        "n_nonconstant": n_nonconst,
    }
    return rec


def writer(rec, meta):
    for pop in ("trained", "random"):
        for tag, r in rec[pop].items():
            for c in r.get("canonical_curve", []):
                e = F(c["err"])
                assert isinstance(e, Fraction)
                assert c["err"] == str(e)
    out = {"meta": meta}
    out.update(rec)
    return json.dumps(out, indent=1, sort_keys=True)


def main():
    t0 = time.time()
    date0 = subprocess.run(["date"], capture_output=True,
                           text=True).stdout.strip()
    print(f"WP-PW2 executor — start {date0}")
    print(f"python {sys.version.split()[0]}, numpy "
          f"{P1.np.__version__}")

    print("SMOKE BATTERY (imported P-W1 battery + substrate pins)")
    s1 = P1.smoke_battery()
    s2 = P1.smoke_battery()
    check(json.dumps(s1, sort_keys=True)
          == json.dumps(s2, sort_keys=True), "smoke determinism")
    check(not P1.FAILS, f"imported battery fails: {P1.FAILS[:3]}")
    print(f"smoke done: {N_CHECKS[0]} checks, {len(FAILS)} fails")

    print("REGISTERED RUN")
    rec1 = compute_production()
    ser1 = writer(rec1, {})
    print("determinism pass 2 ...")
    rec2 = compute_production()
    ser2 = writer(rec2, {})
    check(ser1 == ser2, "production not byte-identical")

    date1 = subprocess.run(["date"], capture_output=True,
                           text=True).stdout.strip()
    meta = {
        "start_date": date0, "end_date": date1,
        "wall_sec": round(time.time() - t0, 1),
        "checks": N_CHECKS[0], "fails": len(FAILS),
        "substrates": {"pw1exec": "878355d208103c24",
                       "p7exec": "b24933cac0f8358d"},
        "sweep": SWEEP, "box": "[-2,2]^2",
        "gates": ["1/16", "1/256"],
        "skeleton": "audits/wp-pw2-canonical-curve/skeleton.md",
        "smoke": s1,
    }
    final = writer(rec1, meta)
    path = os.path.join(HERE, "results-pw2.json")
    with open(path, "w") as fh:
        fh.write(final)
    reparsed = json.load(open(path))
    check(reparsed == json.loads(final), "production write round-trip")

    print()
    print("=" * 64)
    b = rec1["bars"]
    print(f"B-K1 (headline): {b['B_K1']['verdict']} "
          f"({len(b['B_K1']['hits'])} hits)")
    print(f"B-K2: median addr_can/addr_orig ratio "
          f"{b['B_K2']['median_ratio']}; P-W1 B2 winners surviving"
          f" canonicalization: "
          f"{b['B_K2']['pw1_b2_survivors_canonical']}/"
          f"{b['B_K2']['pw1_b2_winner_pool']}")
    print(f"TOTAL checks {N_CHECKS[0]}, FAILS {len(FAILS)}")
    print(f"end {date1}  wall {time.time() - t0:.1f}s")
    if FAILS:
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception:
        crash = traceback.format_exc()
        print(crash)
        with open(os.path.join(HERE, "executor-CRASH.txt"), "w") as fh:
            fh.write(crash)
        sys.exit(2)
