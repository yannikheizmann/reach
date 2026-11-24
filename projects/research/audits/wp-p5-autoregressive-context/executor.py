#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""executor.py — WP-P5 autoregressive/context coding lane (frozen
prereg: audits/wp-p5-autoregressive-context/skeleton.md, commit
8919b35, BEFORE this run). Implements the smoke battery (instrument
import controls, hand cases HC-A..E, RED controls, determinism)
then the registered run: corpus rebuild via the frozen census.py
(loader controls P1–P4 verbatim, imported from the WP-H executor),
per-net curve recompute cross-checked BITWISE against the frozen
row zero (results-wph.json, P-E), constancy classification (P-C),
the five declared context models' code lengths, corpus tables,
LOO gains and the H032-L3 K* break-even, Way-F totals, and the
frozen bars (BAR-1/2/C/K). ONE process; the registered run
proceeds only if the battery passes. All certified-error value
paths are exact integer/Fraction (imported guards; a float in a
value path raises); floats appear ONLY in coding-length sums (the
row-zero float64 convention), the P3 drift recompute (census
verbatim) and display rounding. Exit 0 pass, 1 registered FAIL,
2 crash (preserved)."""

import importlib.util
import json
import math
import os
import statistics
import subprocess
import sys
import time
import traceback
from fractions import Fraction
from math import ceil, log2

SMOKE_ONLY = "--smoke" in sys.argv[1:]   # parsed BEFORE the WPH
# import (WPH resets sys.argv while loading census)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
F = Fraction


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ---- the adjudicated harness, imported (never re-transcribed) -----
WPH = _load("wph_exec", os.path.join(
    ROOT, "audits", "wp-harness-protocol", "executor.py"))
CEN = WPH.CEN
rp = CEN.rp
R = CEN.R
SWEEP = WPH.SWEEP                      # b = 0..10 (frozen)
GATES = [F(1, 16), F(1, 256)]
RZ = json.load(open(os.path.join(
    ROOT, "audits", "wp-harness-protocol", "results-wph.json")))

# the adjudicated 22-nonconstant list (WP-P1 report; frozen in the
# skeleton P-C)
FROZEN_22 = [
    "pwl3-a0-s0", "pwl3-a0-s1", "pwl3-a0-s2", "pwl3-a2-s0",
    "pwl3-a2-s2", "xor4-a0-s0", "xor4-a0-s1", "xor4-a0-s2",
    "xor4-a1-s0", "xor4-a1-s2", "xor4-a2-s1", "fold-a0-s0",
    "fold-a0-s1", "fold-a0-s2", "fold-a1-s0", "fold-a1-s2",
    "fold-a2-s0", "fold-a2-s2", "bump-a0-s1", "bump-a1-s0",
    "bump-a1-s1", "bump-a2-s1",
]

N_CHECKS = [0]
FAILS = []


def check(cond, msg):
    N_CHECKS[0] += 1
    if not cond:
        FAILS.append(msg)
        print(f"  FAIL  {msg}")
    return cond


def total_fails():
    return len(FAILS) + len(WPH.FAILS)


def total_checks():
    return N_CHECKS[0] + WPH.N_CHECKS[0]


# ---- symbol streams (value-path guarded) ----------------------------

def layer_symbols(net, b):
    """Per-layer integer symbol streams of the quantized net:
    W_l rows (row-major) then b_l. Exact only; a float raises
    (upstream via the imported q_b/_F guard; asserted here)."""
    ql = WPH.quantize_layers(net.layers, b)
    streams = []
    for (W, bias) in ql:
        syms = []
        for row in W:
            for x in row:
                if not isinstance(x, Fraction):
                    raise TypeError(f"non-exact symbol: {x!r}")
                t = x * (1 << b)
                assert t.denominator == 1
                syms.append(int(t))
        for x in bias:
            if not isinstance(x, Fraction):
                raise TypeError(f"non-exact symbol: {x!r}")
            t = x * (1 << b)
            assert t.denominator == 1
            syms.append(int(t))
        streams.append(syms)
    return streams


# ---- the declared coders (all float64 log2 sums, the row-zero
# convention; dict insertion orders deterministic) ---------------------

def order0_plug_bits(streams):
    """Row-zero convention per layer: sum c*log2(n/c) over the
    final symbol histogram (the family's null model)."""
    bits = 0.0
    for syms in streams:
        n = len(syms)
        cnt = {}
        for s in syms:
            cnt[s] = cnt.get(s, 0) + 1
        for c in cnt.values():
            bits += c * log2(n / c)
    return bits


def order1_plug_bits(streams):
    """M1A-plug: first symbol of each layer under the final
    symbol histogram, then pairs under the final pair histogram
    (model cost excluded — the row-zero convention extended)."""
    bits = 0.0
    for syms in streams:
        n = len(syms)
        if n == 0:
            continue
        cnt = {}
        for s in syms:
            cnt[s] = cnt.get(s, 0) + 1
        bits += log2(n / cnt[syms[0]])
        if n == 1:
            continue
        pc = {}
        for t in range(1, n):
            k = (syms[t - 1], syms[t])
            pc[k] = pc.get(k, 0) + 1
        for t in range(1, n):
            k = (syms[t - 1], syms[t])
            bits += log2((n - 1) / pc[k])
    return bits


def order1_kt_bits(streams, A):
    """M1A-KT: within-net sequential adaptive order-1 KT over the
    conveyed alphabet A; layer-first symbols at m=0."""
    bits = 0.0
    for syms in streams:
        n = len(syms)
        if n == 0:
            continue
        bits += log2(A)        # -log2(0.5/(0+A/2))
        cctx, cpair = {}, {}
        for t in range(1, n):
            ctx, s = syms[t - 1], syms[t]
            m = cctx.get(ctx, 0)
            c = cpair.get((ctx, s), 0)
            bits += -log2((c + 0.5) / (m + A / 2.0))
            cctx[ctx] = m + 1
            cpair[(ctx, s)] = c + 1
    return bits


def msg_kt_bits(streams, Am):
    """MSG-KT: magnitudes under within-layer adaptive KT over the
    magnitude alphabet Am, then binary-KT signs given the
    (already-decoded) magnitude."""
    bits = 0.0
    for syms in streams:
        cmag, csign, tseen = {}, {}, 0
        for s in syms:
            mag = abs(s)
            c = cmag.get(mag, 0)
            bits += -log2((c + 0.5) / (tseen + Am / 2.0))
            cmag[mag] = c + 1
            tseen += 1
            if s != 0:
                key = (mag, s > 0)
                cc = csign.get(key, 0)
                bits += -log2((cc + 0.5) / (cmag[mag] + 1))
                csign[key] = cc + 1
    return bits


def msg_plug_bits(streams):
    """MSG-plug (identity control, not scored): magnitudes and
    signs under FINAL histograms — equals order-0 by the chain
    rule (exact in reals)."""
    bits = 0.0
    for syms in streams:
        n = len(syms)
        cs, cm = {}, {}
        for s in syms:
            cs[s] = cs.get(s, 0) + 1
            cm[abs(s)] = cm.get(abs(s), 0) + 1
        for c in cm.values():
            bits += c * log2(n / c)
        for s, c in cs.items():
            if s != 0:
                bits += c * log2(cm[abs(s)] / c)
    return bits


def seq_bits(slists, A, order, first_rz_bits):
    """M-SEQ / M-SEQ1: cross-net sequential coding. Net 0 pays row
    zero (first_rz_bits); net t >= 1 pays per-position KT
    (order 0) or per-position-pair KT (order 1, first position of
    each layer order-0) with counts from the decoded nets.
    Returns (net_bits_list, field_bits) with field = ceil(log2 A)."""
    pos_counts, pair_counts = {}, {}
    bits_list = []
    for t, streams in enumerate(slists):
        if t == 0:
            bits_list.append(first_rz_bits)
        else:
            bits = 0.0
            for l, syms in enumerate(streams):
                for p, s in enumerate(syms):
                    if order == 1 and p >= 1:
                        d = pair_counts.get((l, p), {})
                        c = d.get((syms[p - 1], s), 0)
                    else:
                        d = pos_counts.get((l, p), {})
                        c = d.get(s, 0)
                    bits += -log2((c + 0.5) / (t + A / 2.0))
            bits_list.append(bits)
        for l, syms in enumerate(streams):
            for p, s in enumerate(syms):
                d = pos_counts.setdefault((l, p), {})
                d[s] = d.get(s, 0) + 1
                if p >= 1:
                    k = (syms[p - 1], s)
                    dd = pair_counts.setdefault((l, p), {})
                    dd[k] = dd.get(k, 0) + 1
    return bits_list, ceil(log2(A))


def table_kt_bits(slists, A, idx, use_all):
    """KT code length of net idx's symbols against per-position
    counts from the OTHER nets (use_all=False: LOO, m = K-1) or
    ALL nets including itself (use_all=True: the Way-F
    transductive table, m = K)."""
    pos_counts = {}
    m = 0
    for j, streams in enumerate(slists):
        if use_all or j != idx:
            m += 1
            for l, syms in enumerate(streams):
                for p, s in enumerate(syms):
                    d = pos_counts.setdefault((l, p), {})
                    d[s] = d.get(s, 0) + 1
    bits = 0.0
    for l, syms in enumerate(slists[idx]):
        for p, s in enumerate(syms):
            c = pos_counts.get((l, p), {}).get(s, 0)
            bits += -log2((c + 0.5) / (m + A / 2.0))
    return bits


# ---- constancy (the imported instrument) ----------------------------

def is_constant(net):
    """Exact vertex-scan constancy: eps(net, zero-net with
    b3 = f(0,0)) == 0."""
    v = R.net_eval(net, (F(0), F(0)))
    const = rp.Net([2, 1, 1, 1], [
        ([[F(0), F(0)]], [F(0)]),
        ([[F(0)]], [F(0)]),
        ([[F(1)]], [v]),
    ])
    ipA = WPH.build_ipnet(net.sizes, net.layers)
    ipB = WPH.build_ipnet(const.sizes, const.layers)
    err, _ = WPH.certified_error(ipA, ipB)
    return err == 0


# ---- smoke battery (skeleton §4) --------------------------------------

def battery():
    out = {}
    # 1. instrument import: the WP-H hand cases + RED controls +
    #    machinery equality (their checks land in WPH.FAILS)
    s = WPH.smoke_battery()
    check(s["HC"] == ["1", "1/4", "0"], f"instrument HC {s['HC']}")
    check(s["HC4"] == ["0", "1", "0", "1", "1/2"],
          f"instrument HC4 {s['HC4']}")
    check(s["machinery_eq_mismatches"] == 0, "instrument machinery eq")
    check(s["RED_overlay"] == "0", "instrument RED-overlay fired")
    check(s["RED_instrument"] == "0", "instrument RED-inst fired")
    check(s["RED_float"] == "raised", "instrument RED-float raised")
    out["instrument"] = s

    # 2. HC-A (KT hand): m=0, A=3, symbol 0 -> log2(3)
    got_a = order1_kt_bits([[0]], 3)
    check(abs(got_a - 1.5849625007211563) < 1e-9,
          f"HC-A: {got_a} != log2(3)")
    out["HC_A"] = got_a

    # 3. HC-B (order-1 falsifier live): (a,b,a,b,a,b)
    st = [[1, 2, 1, 2, 1, 2]]
    o0 = order0_plug_bits(st)
    o1 = order1_plug_bits(st)
    check(abs(o0 - 6.0) < 1e-9, f"HC-B order0 {o0} != 6")
    check(abs(o1 - 5.854752972273343) < 1e-9,
          f"HC-B order1 {o1} != 5.854752972273343")
    check(o1 < o0, "HC-B: order-1 must WIN on periodic stream")
    out["HC_B"] = [o0, o1]

    # 4. HC-C (chain-rule identity + row-zero redundancy)
    st2 = [[0, 1, -1, 2, -2, 1, 0, 3, -3, 0, 0, -2]]
    check(abs(msg_plug_bits(st2) - order0_plug_bits(st2)) < 1e-9,
          "HC-C: chain-rule identity broken")
    # redundancy: my order-0 == the imported accounting on a
    # hand net quantized at b=0
    hand_layers = [([[F(1), F(2)]], [F(0)]), ([[F(1)]], [F(0)]),
                   ([[F(1)]], [F(0)])]
    eb, _, rb = WPH.entropy_accounting(
        WPH.quantize_layers(hand_layers, 0), 0)
    # layer streams: L0 = W row + b = [1,2,0]; L1 = [1,0]; L2 = [1,0]
    check(abs(order0_plug_bits([[1, 2, 0], [1, 0], [1, 0]]) - eb)
          < 1e-9,
          f"HC-C redundancy: "
          f"{order0_plug_bits([[1, 2, 0], [1, 0], [1, 0]])} != {eb}")
    out["HC_C"] = [msg_plug_bits(st2), order0_plug_bits(st2)]

    # 5. HC-D (corpus KT hand): anchors [[0,1]] then net [0,2]
    sl = [[[0, 1]], [[0, 2]]]
    bl, field = seq_bits(sl, 5, 0, 2.0)
    check(abs(bl[0] - 2.0) < 1e-9, f"HC-D net0 {bl[0]} != 2")
    check(abs(bl[1] - 4.029747343394052) < 1e-9,
          f"HC-D net1 {bl[1]} != log2(49/3)")
    check(field == 3, f"HC-E field {field} != ceil(log2 5)")
    out["HC_D"] = [bl[0], bl[1]]
    out["HC_E"] = field

    # 6. R-corrupt: swapping two anchors MUST change code lengths
    bl2, _ = seq_bits([sl[1], sl[0], [[1, 1]]], 5, 0, 2.0)
    bl3, _ = seq_bits([sl[1], [[1, 1]], sl[0]], 5, 0, 2.0)
    check(bl2 != bl3, "R-corrupt: swapped anchors did not change bits")
    out["R_corrupt_changed"] = bl2 != bl3

    # 7. R-float: a float in a value path MUST raise (imported
    #    guards, re-verified)
    try:
        WPH.q_b(0.5, 3)
        check(False, "R-float: q_b(0.5) did not raise")
    except TypeError:
        check(True, "")
    try:
        WPH.canon_line(0.5, 1, 2)
        check(False, "R-float: canon_line float did not raise")
    except TypeError:
        check(True, "")
    try:
        layer_symbols(rp.Net([2, 1, 1, 1], [
            ([[0.5, F(0)]], [F(0)]), ([[F(1)]], [F(0)]),
            ([[F(1)]], [F(0)])]), 2)
        check(False, "R-float: float weight did not raise")
    except TypeError:
        check(True, "")
    out["R_float"] = "raised"
    return out


# ---- the registered run ----------------------------------------------

def arch_tags(pop, ai):
    if pop == "trained":
        return [f"{task}-a{ai}-s{si}"
                for task in CEN.TASKS for si in range(3)]
    return [f"rnd-a{ai}-s{si}" for si in range(3)]


def production():
    frozen_ex, trained, random = WPH.rebuild_corpus()
    WPH.loader_controls(frozen_ex, trained, random)
    rec = {"trained": {}, "random": {}, "corpus": {}}

    # ---- per-net: sweep recompute + bitwise row-zero cross-check +
    #      within-net model bytes ----
    for pop, nets in (("trained", trained), ("random", random)):
        for tag, r in nets.items():
            _, curve, e_self = WPH.sweep_net(r["net"])
            check(e_self == 0, f"P5: {tag} self-error {e_self}")
            frz = RZ[pop][tag]["curve"]
            check(json.dumps(curve, sort_keys=True) ==
                  json.dumps(frz, sort_keys=True),
                  f"P-E: {tag} curve != frozen row zero")
            feas = {}
            for gate in GATES:
                gk = "1_16" if gate == F(1, 16) else "1_256"
                feas[gk] = [c["b"] for c in frz
                            if F(c["err"]) <= gate]
            mb = {}
            for b in SWEEP:
                streams = layer_symbols(r["net"], b)
                Wn = max(abs(s) for st in streams for s in st)
                An, Am = 2 * Wn + 1, Wn + 1
                mb[str(b)] = {
                    "m1a_plug": ceil(order1_plug_bits(streams) / 8),
                    "m1a_kt": ceil((order1_kt_bits(streams, An)
                                    + ceil(log2(An))) / 8),
                    "msg_kt": ceil((msg_kt_bits(streams, Am)
                                    + ceil(log2(Am))) / 8),
                    "Wn": Wn,
                }
            rec[pop][tag] = {"sizes": r["sizes"],
                             "model_bytes": mb, "feasible": feas}

    # ---- P-C: constancy == the frozen 22-list ----
    nc = sorted(t for t, r in trained.items()
                if not is_constant(r["net"]))
    check(nc == sorted(FROZEN_22),
          f"P-C: nonconstant set != frozen 22 ({len(nc)})")
    rec["nonconstant"] = nc

    # ---- corpus models + LOO + K* + Way-F ----
    for pop, nets, K in (("trained", trained, 12),
                         ("random", random, 3)):
        rec["corpus"][pop] = {}
        for ai in range(3):
            tags = arch_tags(pop, ai)
            cres = {}
            for b in SWEEP:
                slists = [layer_symbols(nets[t]["net"], b)
                          for t in tags]
                Wmax = max(abs(s) for sl_ in slists
                           for st in sl_ for s in st)
                A = 2 * Wmax + 1
                ent = [WPH.entropy_accounting(
                    WPH.quantize_layers(nets[t]["net"].layers, b),
                    b)[0] for t in tags]
                entry = {"Wmax": Wmax, "A": A,
                         "row_zero_bits": [round(x, 6) for x in ent]}
                for order, name in ((0, "m_seq"), (1, "m_seq1")):
                    bl, field = seq_bits(slists, A, order, ent[0])
                    tot = field + sum(bl)
                    entry[name] = {
                        "field_bits": field,
                        "net_bits": [round(x, 6) for x in bl],
                        "corpus_bits": round(tot, 6),
                        "corpus_bytes": ceil(tot / 8),
                        "share": f"{ceil(tot / 8)}/{K}",
                    }
                # LOO gains (out-of-sample) + Way-F full table
                loo = [table_kt_bits(slists, A, i, False)
                       for i in range(K)]
                entry["loo_bits"] = [round(x, 6) for x in loo]
                full = [table_kt_bits(slists, A, i, True)
                        for i in range(K)]
                entry["way_f_total_bits"] = round(
                    sum(ent) + sum(full), 6)
                entry["row_zero_total_bits"] = round(sum(ent), 6)
                # K* (H032 L3): C(G) = the anchors' row-zero bits;
                # gain net of the field share
                c_g = sum(ent)
                field_share = entry["m_seq"]["field_bits"] / K
                gains = [ent[i] - loo[i] - field_share
                         for i in range(K)]
                gbar = sum(gains) / K
                entry["gbar_bits"] = round(gbar, 6)
                entry["C_G_bits"] = round(c_g, 6)
                entry["K_star"] = (round(c_g / gbar, 3)
                                   if gbar > 0 else None)
                cres[str(b)] = entry
            rec["corpus"][pop][f"a{ai}"] = cres

    # ---- per-net gate totals T* + frozen bars ----
    bars = {}
    for gate in GATES:
        gk = "1_16" if gate == F(1, 16) else "1_256"
        for model in ("m_seq", "m_seq1", "m1a_plug", "m1a_kt",
                      "msg_kt"):
            hits25, wins, rows = 0, 0, {}
            for tag in FROZEN_22:
                rz = RZ["trained"][tag][f"bytes_star_{gk}"]
                feas = rec["trained"][tag]["feasible"][gk]
                if not feas:
                    rows[tag] = None
                    continue
                if model in ("m_seq", "m_seq1"):
                    ai = int(tag.split("-a")[1][0])
                    shares = [F(rec["corpus"]["trained"]
                                [f"a{ai}"][str(b)][model]
                                ["share"]) for b in feas]
                    T = min(shares)
                    argb = feas[shares.index(T)]
                else:
                    bys = [rec["trained"][tag]["model_bytes"]
                           [str(b)][model] for b in feas]
                    T = min(bys)
                    argb = feas[bys.index(T)]
                rows[tag] = {"T": (T.numerator if T.denominator == 1
                                   else f"{T.numerator}/{T.denominator}"),
                             "rz": rz, "argb": argb}
                if rz is None:
                    continue
                if 4 * T <= 3 * rz:
                    hits25 += 1
                if T < rz:
                    wins += 1
            med = statistics.median(
                float(F(rows[t]["T"])) / rows[t]["rz"]
                for t in FROZEN_22 if rows[t] and rows[t]["rz"])
            bars[f"{model}@{gk}"] = {
                "hits25": hits25, "wins": wins, "n": 22,
                "median_ratio": round(med, 4),
                "bar1": "REGISTERS" if hits25 >= 11
                        else "DOES NOT REGISTER",
                "bar2": "REGISTERS" if wins >= 1
                        else "DOES NOT REGISTER",
                "rows": rows,
            }
    # BAR-C at the b=8 reference: corpus share vs row-zero share
    bar_c = {}
    for ai in range(3):
        tags = arch_tags("trained", ai)
        rz_share = sum(RZ["trained"][t]["ent_bytes_b8"]
                       for t in tags) / 12
        my_share = F(rec["corpus"]["trained"][f"a{ai}"]["8"]
                     ["m_seq"]["share"])
        bar_c[f"a{ai}"] = {
            "m_seq_share_b8": f"{my_share.numerator}/"
                              f"{my_share.denominator}",
            "row_zero_share_b8": rz_share,
            "under": my_share < rz_share,
        }
    bars["BAR_C"] = bar_c
    # BAR-K: min finite K* per arch
    bar_k = {}
    for ai in range(3):
        ks = [rec["corpus"]["trained"][f"a{ai}"][str(b)]["K_star"]
              for b in SWEEP]
        finite = [k for k in ks if k is not None]
        bar_k[f"a{ai}"] = {"min_K_star": min(finite) if finite
                           else None,
                           "n_finite_b": len(finite)}
    bars["BAR_K"] = bar_k
    rec["bars"] = bars
    return rec


def writer(rec, meta):
    """Serialize with asserts: every row-zero err string parses as
    an exact Fraction (K3-style writer assert); shares parse."""
    for pop in ("trained", "random"):
        for tag, r in RZ[pop].items():
            for c in r["curve"]:
                e = F(c["err"])
                assert c["err"] == str(e)
    for row in rec["bars"].values():
        if isinstance(row, dict) and "rows" in row:
            for tag, v in row["rows"].items():
                if v is not None and "/" in str(v["T"]):
                    # DATED CODE FIX 2026-11-22 (run-1 crash,
                    # preserved as executor-CRASH.txt): shares
                    # reduce — 18/12 == 3/2 — so the legal
                    # denominators are the DIVISORS of 12, not
                    # (1, 12).
                    assert F(v["T"]).denominator in (1, 2, 3, 4, 6,
                                                     12)
    out = {"meta": meta}
    out.update(rec)
    return json.dumps(out, indent=1, sort_keys=True)


def main():
    t0 = time.time()
    date0 = subprocess.run(["date"], capture_output=True,
                           text=True).stdout.strip()
    print(f"WP-P5 executor — start {date0}")
    print(f"python {sys.version.split()[0]}")

    print("SMOKE BATTERY")
    b1 = battery()
    b2 = battery()
    check(json.dumps(b1, sort_keys=True) ==
          json.dumps(b2, sort_keys=True),
          "battery determinism: not byte-identical")
    print(f"smoke done: {total_checks()} checks, "
          f"{total_fails()} fails")
    if total_fails():
        print("SMOKE FAILED — registered run NOT performed")
        sys.exit(1)
    if SMOKE_ONLY:
        print("SMOKE-ONLY: registered run skipped by flag")
        print("ALL SMOKE PASS")
        return

    print("REGISTERED RUN")
    rec1 = production()
    ser1 = writer(rec1, {})
    print("determinism pass 2 ...")
    rec2 = production()
    ser2 = writer(rec2, {})
    check(ser1 == ser2, "P7: production not byte-identical")

    date1 = subprocess.run(["date"], capture_output=True,
                           text=True).stdout.strip()
    meta = {"start_date": date0, "end_date": date1,
            "wall_sec": round(time.time() - t0, 1),
            "checks": total_checks(), "fails": total_fails(),
            "sweep": SWEEP, "gates": ["1/16", "1/256"],
            "skeleton_commit": "8919b35", "smoke": b1}
    final = writer(rec1, meta)
    path = os.path.join(HERE, "results-wpp5.json")
    with open(path, "w") as fh:
        fh.write(final)
    reparsed = json.load(open(path))
    check(reparsed == json.loads(final), "production write round-trip")

    print()
    print("=" * 64)
    for k, v in rec1["bars"].items():
        if k in ("BAR_C", "BAR_K"):
            print(f"{k}: {json.dumps(v, sort_keys=True)}")
        else:
            print(f"{k}: hits25 {v['hits25']}/22 "
                  f"({v['bar1']}), wins {v['wins']} "
                  f"({v['bar2']}), med ratio {v['median_ratio']}")
    print(f"nonconstant: {len(rec1['nonconstant'])} "
          f"(frozen list match)")
    print(f"TOTAL checks {total_checks()}, FAILS {total_fails()}")
    print(f"end {date1}  wall {time.time() - t0:.1f}s")
    if total_fails():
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
