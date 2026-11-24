#!/usr/bin/env python3
"""executor.py — P-N1 exact cross-layer motif census (frozen prereg:
audits/pn1-exact-motif-census/skeleton.md incl. the dated §2-amendment
2026-11-22; lane hypotheses/H037-pernet-joint-optimization.md, USER
ADDENDUM-2 binding). Transmitted slices = per-matrix chosen-axis
(rows OR columns, min over all 8 combos) + bias vectors; the other
axis is derived, never labeled. L in bits: motif_bits (8 per value,
the imported raw convention) + exact integer label surprisal +
3 choice bits + 8 header bits. Baseline = imported ent_bytes_b8
(the b=8 entropy floor, err=0). All exact arithmetic; floats raise.

Exit 0 = clean run (controls green, bars computed — either
direction is a finding); exit 1 = control failure (registered
FAIL); exit 2 = crash (executor-CRASH.txt written)."""

import hashlib
import itertools
import json
import os
import sys
import time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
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
        raise RuntimeError(f"substrate sha mismatch {path}: {got} != {pin}")
    return _load(name, path)


WPH = _assert_load("wph", os.path.join(
    ROOT, "audits", "wp-harness-protocol", "executor.py"),
    "4c94b6a9390c8a7a")
R = _assert_load("reps", os.path.join(
    ROOT, "experiments", "exp-018-exact-rep-efficiency", "reps.py"),
    "25b56075435dc402")

build_ipnet = WPH.build_ipnet
certified_error = WPH.certified_error
quantize_layers = WPH.quantize_layers
net_eval = R.net_eval

WPH_JSON = json.load(open(os.path.join(
    ROOT, "audits", "wp-harness-protocol", "results-wph.json")))
WPP7_JSON = json.load(open(os.path.join(
    ROOT, "audits", "wp-p7-canonical-form", "results-wpp7.json")))
CONST_TAGS = set(WPP7_JSON["classification"]["const_tags"])

B = 8                       # the frozen exact-gate budget
CHOICE_BITS = 3             # 1 bit per weight matrix (3 at these sizes)
HEADER_BITS = 8             # the +1 header byte convention


# ---- exact value path -----------------------------------------------------

def _fx(v):
    if isinstance(v, F) or isinstance(v, int):
        return F(v)
    raise TypeError(f"float on the value path: {v!r}")


def _rows(W):
    return [tuple(_fx(x) for x in row) for row in W]


def _cols(W):
    if not W:
        return []
    return [tuple(_fx(W[i][j]) for i in range(len(W)))
            for j in range(len(W[0]))]


def transmitted(layers, axes):
    """Slices that carry information: per-matrix chosen-axis slices +
    every bias vector, in ADDRESS ORDER. The non-chosen axis is
    derived and never labeled."""
    out = []
    for li, (W, b) in enumerate(layers):
        sl = _rows(W) if axes[li] == 0 else _cols(W)
        out.extend(sl)
        out.append(tuple(_fx(x) for x in b))
    return out


def label_bits_exact(n, counts):
    """Total label surprisal = log2(n^n / prod(c^c)) — returned as the
    exact pair (Npow, D); never a float."""
    D = 1
    for c in counts:
        D *= c ** c
    return n ** n, D


def L_bytes(motif_bits, Npow, D, choice_bits=CHOICE_BITS,
            header_bits=HEADER_BITS):
    """L = ceil((motif_bits + log2(Npow/D) + choice + header)/8) via
    exact integer power comparison: min j with
    Npow <= D * 2^(8j - motif_bits - choice - header)."""
    j = 0
    while True:
        e = 8 * j - motif_bits - choice_bits - header_bits
        if e >= 0 and Npow <= (D << e):
            return j
        j += 1


def L_strict_bytes(motif_bits, n, k):
    lb = (k - 1).bit_length() if k > 1 else 0   # ceil(log2 k)
    total = motif_bits + n * lb + CHOICE_BITS + HEADER_BITS
    return (total + 7) // 8


def table_ent_bits(groups):
    """Context column: the motif TABLE's values entropy-priced under
    their own empirical distribution (exact product form)."""
    vals = []
    for m in groups:
        vals.extend(m)
    m_tot = len(vals)
    if m_tot == 0:
        return (0, 1)
    cnt = {}
    for v in vals:
        cnt[v] = cnt.get(v, 0) + 1
    return m_tot ** m_tot, label_bits_exact(m_tot, list(cnt.values()))[1]


def census(layers, axes):
    """Full census for ONE axis combination. Returns the exact record."""
    sl = transmitted(layers, axes)
    n = len(sl)
    groups = {}
    order = []          # first-appearance motif order (deterministic)
    labels = []
    for s in sl:
        if s not in groups:
            groups[s] = 0
            order.append(s)
        groups[s] += 1
        labels.append(order.index(s))
    k = len(order)
    motif_bits = 8 * sum(len(m) for m in order)
    counts = [groups[m] for m in order]
    Npow, D = label_bits_exact(n, counts)
    L = L_bytes(motif_bits, Npow, D)
    Ls = L_strict_bytes(motif_bits, n, k)
    tN, tD = table_ent_bits(order)
    # degenerate: k == 1, or every motif is all-zero
    degen = (k == 1) or all(all(x == 0 for x in m) for m in order)
    return {"axes": axes, "n": n, "k": k, "motif_bits": motif_bits,
            "Npow": Npow, "D": D, "L_ent": L, "L_strict": Ls,
            "table_Npow": tN, "table_D": tD,
            "labels": labels, "motifs": order, "degenerate": degen}


def best_census(layers):
    """The floor: min L_ent over all 8 axis combinations; ties recorded."""
    best = None
    ties = 0
    for axes in itertools.product((0, 1), repeat=3):
        c = census(layers, axes)
        if best is None or c["L_ent"] < best["L_ent"]:
            best = c
            ties = 1
        elif c["L_ent"] == best["L_ent"]:
            ties += 1
    best["axis_ties"] = ties
    return best


# ---- P-RECON: the exactness certificate ----------------------------------

def recon(layers, axes, motifs, labels):
    """Rebuild the tensor from transmitted slices ONLY (chosen-axis +
    biases). Returns None if labels are inconsistent with the slice
    counts (RED-census) — the corrupted-label detector."""
    idx = 0
    out = []
    for li, (W, b) in enumerate(layers):
        if axes[li] == 0:
            nr = len(W)
        else:
            nr = len(W[0]) if W else 0
        sl = []
        for _ in range(nr):
            if idx >= len(labels) or labels[idx] < 0 \
                    or labels[idx] >= len(motifs):
                return None
            sl.append(list(motifs[labels[idx]]))
            idx += 1
        if axes[li] == 0:
            W2 = sl
        else:
            if not sl:
                W2 = []
            else:
                W2 = [[sl[i][j] for i in range(len(sl))]
                      for j in range(len(sl[0]))]
        nb = len(b)
        if idx >= len(labels) or labels[idx] < 0 \
                or labels[idx] >= len(motifs):
            return None
        b2 = list(motifs[labels[idx]])
        idx += 1
        if len(b2) != nb:
            return None
        out.append((W2, b2))
    if idx != len(labels):
        return None
    return out


def tensors_byte_equal(A, B):
    if len(A) != len(B):
        return False
    for (Wa, ba), (Wb, bb) in zip(A, B):
        if len(Wa) != len(Wb) or len(ba) != len(bb):
            return False
        for ra, rb in zip(Wa, Wb):
            if [str(x) for x in ra] != [str(x) for x in rb]:
                return False
        if [str(x) for x in ba] != [str(x) for x in bb]:
            return False
    return True


# ---- smoke battery (frozen hand pins) --------------------------------------

def hc_pn1_a_layers():
    h = F(1, 2)
    return [([[h, h], [h, h]], [F(0), F(0)]),
            ([[F(1), F(1)]], [F(0)]),
            ([[F(1)]], [F(0)])]


def hc_pn1_b_layers():
    return [([[F(1), F(0)], [F(2), F(3)]], [F(4), F(5)]),
            ([[F(6), F(7)]], [F(8)]),
            ([[F(9)]], [F(10)])]


def smoke():
    print("== smoke: P-N1 frozen hand pins ==")

    # HC-PN1-A: duplicate net. FLOOR = columns axis (W2-cols): any
    # combo with W2-cols wins (4 tie): n=8, k=4, motif_bits=48,
    # D=2^2*3^3=432, Npow=8^8, L_ent=10, L_strict=10.
    cA = best_census(hc_pn1_a_layers())
    check(cA["n"] == 8, f"HC-A n: {cA['n']}")
    check(cA["k"] == 4, f"HC-A k: {cA['k']}")
    check(cA["motif_bits"] == 48, f"HC-A motif_bits: {cA['motif_bits']}")
    check(cA["L_ent"] == 10, f"HC-A L_ent: {cA['L_ent']}")
    check(cA["L_strict"] == 10, f"HC-A L_strict: {cA['L_strict']}")
    check(cA["D"] == 432, f"HC-A D: {cA['D']}")
    check(cA["Npow"] == 8 ** 8, f"HC-A Npow: {cA['Npow']}")
    check(cA["axis_ties"] == 4, f"HC-A axis ties: {cA['axis_ties']}")
    # secondary pin: the rows-combo census directly (n=7, k=5,
    # motif_bits=64, D=16 — b2=(0) and b3=(0) are ONE motif of
    # multiplicity 2 — L_ent=12, L_strict=12)
    cA_rows = census(hc_pn1_a_layers(), (0, 0, 0))
    check(cA_rows["n"] == 7 and cA_rows["k"] == 5
          and cA_rows["motif_bits"] == 64 and cA_rows["D"] == 16
          and cA_rows["Npow"] == 7 ** 7 and cA_rows["L_ent"] == 12
          and cA_rows["L_strict"] == 12,
          f"HC-A rows-combo census: {cA_rows['n']}/{cA_rows['k']}/"
          f"{cA_rows['motif_bits']}/{cA_rows['D']}/{cA_rows['L_ent']}")

    # HC-PN1-B: near-no-duplicate net. FLOOR = W2-rows: n=7, k=7
    # (all distinct), motif_bits=88, D=1, L_ent=15=L_strict; the
    # W2-COLS combo (n=8, k=8, L=16) must NOT win; ties = 4
    # (W1 and W3 axes free).
    cB = best_census(hc_pn1_b_layers())
    check(cB["n"] == 7, f"HC-B n: {cB['n']}")
    check(cB["k"] == 7, f"HC-B k: {cB['k']}")
    check(cB["motif_bits"] == 88, f"HC-B motif_bits: {cB['motif_bits']}")
    check(cB["D"] == 1, f"HC-B D: {cB['D']}")
    check(cB["L_ent"] == 15, f"HC-B L_ent: {cB['L_ent']}")
    check(cB["L_strict"] == 15, f"HC-B L_strict: {cB['L_strict']}")
    check(cB["axis_ties"] == 4, f"HC-B ties: {cB['axis_ties']}")
    cB_cols = census(hc_pn1_b_layers(), (0, 1, 0))
    check(cB_cols["n"] == 8 and cB_cols["k"] == 8
          and cB_cols["L_ent"] == 16,
          "HC-B W2-cols combo is the losing 16 (enumeration honesty)")

    # HC-PN1-C: the exact integer-power label-bit comparison pinned
    # against ALL FOUR hand values + the boundary pins.
    check(L_bytes(48, 8 ** 8, 432) == 10, "HC-C A-floor power comparison")
    check(L_bytes(64, 7 ** 7, 4) == 12, "HC-C A-rows power comparison")
    check(L_bytes(88, 7 ** 7, 1) == 15, "HC-C B-floor power comparison")
    check(L_bytes(88, 8 ** 8, 1) == 16, "HC-C B-rejected power comparison")
    # boundary pins (pencil): total = 5+11 = 16 bits -> exactly 2
    # bytes; total = 6+11 = 17 bits -> 3 (never overshoots by padding)
    check(L_bytes(0, 32, 1) == 2, "HC-C exact-byte boundary 16b")
    check(L_bytes(0, 64, 1) == 3, "HC-C boundary 17b -> 3")

    # P-RECON: rebuild byte-equal from transmitted only
    for name, layers in (("A", hc_pn1_a_layers()),
                         ("B", hc_pn1_b_layers())):
        c = cA if name == "A" else cB
        rec = recon(layers, c["axes"], c["motifs"], c["labels"])
        check(rec is not None and tensors_byte_equal(rec, layers),
              f"P-RECON {name}: byte-equal rebuild")

    # RED-census: one flipped label must break P-RECON
    bad = list(cA["labels"])
    bad[0] = (bad[0] + 1) % cA["k"]
    rec = recon(hc_pn1_a_layers(), cA["axes"], cA["motifs"], bad)
    check(rec is None or not tensors_byte_equal(
              rec, hc_pn1_a_layers()),
          "RED-census: flipped label detected")

    # RED-float: a float on the value path must raise
    try:
        census([([[0.5, 0.5]], [F(0)])], (0, 0, 0))
        check(False, "RED-float: float accepted")
    except TypeError:
        check(True, "RED-float raised")

    print(f"smoke: {N_CHECKS[0]} checks, {len(FAILS)} fails")
    return len(FAILS) == 0


# ---- production ------------------------------------------------------------

def imported_curve_row(tag, b):
    return [r for r in WPH_JSON["trained"][tag]["curve"]
            if r["b"] == b][0]


def production():
    t0 = time.time()
    frozen, trained, random = WPH.rebuild_corpus()
    WPH.loader_controls(frozen, trained, random)
    check(not WPH.FAILS, "P1-P4 loader controls (WP-H imported)")

    nets = {}
    for tag in sorted(trained):
        net = trained[tag]["net"]
        layers8 = quantize_layers(net.layers, B)
        c = best_census(layers8)

        # P-RECON (production): byte-equal rebuild from transmitted
        rec = recon(layers8, c["axes"], c["motifs"], c["labels"])
        check(rec is not None and tensors_byte_equal(rec, layers8),
              f"P-RECON {tag}")

        # P-B8EXACT: the matched-boundary claim, first-hand
        A = build_ipnet(net.sizes, net.layers)
        B8 = build_ipnet(net.sizes, layers8)
        e, _ = certified_error(A, B8)
        check(e == 0, f"P-B8EXACT {tag}: b=8 err {e} != 0")

        # P-RAWCONV: the imported raw convention is the motif price
        row8 = imported_curve_row(tag, B)
        check(row8["raw_bytes"] == WPH_JSON["trained"][tag]["params"],
              f"P-RAWCONV {tag}")

        # baselines
        exact_bs = [r["b"] for r in WPH_JSON["trained"][tag]["curve"]
                    if r["err"] == "0"]
        bmin = min(exact_bs)
        row_min = imported_curve_row(tag, bmin)
        base = WPH_JSON["trained"][tag]["ent_bytes_b8"]
        L = c["L_ent"]
        # table-entropy context: L with the motif TABLE's values
        # entropy-priced under their own distribution (exact ceiling
        # of log2(tN/tD) + log2(Npow/D) + choice + header over 8).
        tN, tD = c["table_Npow"], c["table_D"]
        j = 0
        while True:
            # condition: tN*Npow <= tD*D * 2^(8j - choice - header)
            e2 = 8 * j - CHOICE_BITS - HEADER_BITS
            if e2 >= 0 and tN * c["Npow"] <= (tD * c["D"] << e2):
                L_table = j
                break
            j += 1

        nets[tag] = {
            "L_ent": L, "L_strict": c["L_strict"],
            "L_table_ctx": L_table,
            "k": c["k"], "n": c["n"], "axes": "".join(map(str, c["axes"])),
            "axis_ties": c["axis_ties"],
            "degenerate": c["degenerate"],
            "ent_bytes_b8": base,
            "raw_b8": row8["raw_bytes"],
            "b_min_exact": bmin, "ent_bytes_bmin": row_min["ent_bytes"],
            "bytes_star_1_16": WPH_JSON["trained"][tag]["bytes_star_1_16"],
            "win": L < base, "const": tag in CONST_TAGS,
        }

    # P-CONST: certified_error(A, const f(0,0)) == 0 iff const.
    # The imported const_tags are the 14 TRAINED-const tags — the
    # comparison set is TRAINED-only (2/9 random nets are
    # functionally constant, first-hand: rnd-a0-s0, rnd-a0-s2 —
    # reported as context, never a control failure).
    my_const = set()
    rand_const = set()
    for tag in sorted(trained) + sorted(random):
        net = trained[tag]["net"] if tag in trained \
            else random[tag]["net"]
        A = build_ipnet(net.sizes, net.layers)
        f0 = net_eval(net, (F(0), F(0)))
        C = build_ipnet([2, 0, 0, 1],
                        [([], []), ([], []), ([[]], [f0])])
        e, _ = certified_error(A, C)
        if e == 0:
            (my_const if tag in trained else rand_const).add(tag)
    check(my_const == CONST_TAGS,
          f"P-CONST the 14 trained tags reproduce "
          f"(mine: {len(my_const)})")

    fight = [t for t in sorted(nets) if t not in CONST_TAGS]
    wins = [t for t in fight if nets[t]["win"]]
    unbeaten = [t for t in fight if not nets[t]["win"]]
    degenerate_wins = [t for t in wins if nets[t]["degenerate"]]
    W_bar = len(wins) >= 8
    K_bar = len(unbeaten) >= 15
    verdict = ("W-N1" if W_bar and not K_bar else
               "K-N1" if K_bar and not W_bar else "MIXED")

    result = {
        "nets": nets, "n_fight": len(fight), "wins": len(wins),
        "unbeaten": len(unbeaten),
        "degenerate_wins": degenerate_wins,
        "W_bar": W_bar, "K_bar": K_bar, "verdict": verdict,
        "pconst_ok": my_const == CONST_TAGS,
        "random_const_context": sorted(rand_const),
    }
    return result, time.time() - t0


def serialize(result):
    return json.dumps(result, sort_keys=True, separators=(",", ":"))


def main():
    if not smoke():
        print("SMOKE FAILED — registered FAIL, no production.")
        sys.exit(1)
    r1, t1 = production()
    if FAILS:
        print(f"CONTROL FAILURES: {FAILS}")
        sys.exit(1)
    s1 = serialize(r1)
    r2, _ = production()
    s2 = serialize(r2)
    if s1 != s2:
        print("P-DET FAILED: double-run serialization differs.")
        sys.exit(1)
    with open(os.path.join(HERE, "results-pn1.json"), "w") as fh:
        fh.write(s1 + "\n")
    rep = [f"# P-N1 report (executor-run {time.strftime('%Y-%m-%d %H:%M')};"
           f" pass1 {t1:.1f}s)",
           "",
           f"- verdict: {r1['verdict']} (W bar >= 8/22: {r1['wins']}"
           f" wins; K bar >= 15/22: {r1['unbeaten']} unbeaten)",
           f"- degenerate wins: {r1['degenerate_wins']}",
           f"- controls: {N_CHECKS[0]} checks, 0 fails; P-DET"
           " byte-identical double-run",
           "",
           "| net | L_ent | L_str | L_tab | k | ent_b8 | win | degen |",
           "|---|---|---|---|---|---|---|---|"]
    for tag in sorted(r1["nets"]):
        v = r1["nets"][tag]
        rep.append(f"| {tag} | {v['L_ent']} | {v['L_strict']} | "
                   f"{v['L_table_ctx']} | {v['k']} | {v['ent_bytes_b8']} "
                   f"| {'Y' if v['win'] else 'n'} | "
                   f"{'D' if v['degenerate'] else ''} |")
    with open(os.path.join(HERE, "report.md"), "w") as fh:
        fh.write("\n".join(rep) + "\n")
    print(f"P-N1 COMPLETE: {r1['verdict']}; {N_CHECKS[0]} checks 0 fails")
    sys.exit(0)


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as exc:
        with open(os.path.join(HERE, "executor-CRASH.txt"), "w") as fh:
            fh.write(repr(exc) + "\n")
        raise
