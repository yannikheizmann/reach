#!/usr/bin/env python3
"""executor.py — P-N2 near-duplicate clusters + exact deltas (frozen
prereg: audits/pn2-near-duplicate-clusters/skeleton.md, H037 USER
ADDENDUM-2 binding). Per net: the scheme's floor = min over axis
combos x ALL same-shape-constrained partitions x candidate templates
(members + rounded mean + median) of
L_bits = template_bits + label surprisal + residual surprisal
        + 3 axis bits + 8 header bits,
L = ceil(L_bits/8), all via exact integer power comparisons.
Templates are TRANSMITTED VALUES (no pointers) so the space nests
P-N1's exactly (equality-clusterings cost precisely P-N1's floor).
Residual/label surprisal pricing is declared generous-to-the-scheme
(the distributions' own descriptions are not charged; if this floor
loses, the scheme loses a fortiori). Floats raise. Exit 0 clean /
1 control failure / 2 crash."""

import hashlib
import itertools
import json
import os
import sys
import time
from collections import Counter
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


PN1 = _assert_load("pn1", os.path.join(
    ROOT, "audits", "pn1-exact-motif-census", "executor.py"),
    "bc3a5d6ff927f5db")

WPH = PN1.WPH
R = PN1.R
build_ipnet = PN1.build_ipnet
certified_error = PN1.certified_error
quantize_layers = PN1.quantize_layers
net_eval = PN1.net_eval
transmitted = PN1.transmitted
tensors_byte_equal = PN1.tensors_byte_equal
WPH_JSON = PN1.WPH_JSON
CONST_TAGS = PN1.CONST_TAGS

CHOICE_BITS = 3
HEADER_BITS = 8
UNIT_DEN = 256          # the b=8 lattice: values are k/256


def lat(v):
    """Lattice integer of an exact Fraction on the 1/256 lattice."""
    if not isinstance(v, F) and not isinstance(v, int):
        raise TypeError(f"float on the value path: {v!r}")
    x = v * UNIT_DEN
    if x.denominator != 1:
        raise TypeError(f"off-lattice value {v}")
    return int(x)


def _round_lattice(x):
    """floor(x + 1/2) on the 1/256 lattice — the imported q_b rule."""
    y = x * UNIT_DEN + F(1, 2)
    return F(int(y), UNIT_DEN)


# ---- partitions (same-shape constrained via per-shape groups) ------

def partitions_of(items):
    """All set partitions of a list, as lists of frozensets."""
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for sub in partitions_of(rest):
        # first in its own block
        yield [frozenset([first])] + sub
        # first joins an existing block
        for i in range(len(sub)):
            blocks = list(sub)
            blocks[i] = blocks[i] | {first}
            yield blocks


# ---- cluster options (templates as transmitted values) --------------

def cluster_options(members):
    """members: list of slice tuples (exact Fractions, same length).
    Returns [(template_tuple, delta_counts Counter, member_deltas),
    ...] over the candidate templates: member values (deduped) +
    coordinate-wise rounded mean + coordinate-wise median (rounded).
    Every member contributes its delta coords (zeros included —
    decodability); member_deltas aligns with `members` (sorted member
    order is the caller's)."""
    L = len(members[0])
    cands = []
    seen = set()
    for m in members:
        if m not in seen:
            seen.add(m)
            cands.append(m)
    mean = tuple(_round_lattice(
        sum(ms[i] for ms in members) / len(members)) for i in range(L))
    if mean not in seen:
        seen.add(mean)
        cands.append(mean)
    med = []
    for i in range(L):
        col = sorted(ms[i] for ms in members)
        if len(col) % 2 == 1:
            med.append(col[len(col) // 2])
        else:
            med.append(_round_lattice(
                (col[len(col) // 2 - 1] + col[len(col) // 2]) / 2))
    med = tuple(med)
    if med not in seen:
        cands.append(med)
    out = []
    for t in cands:
        cnt = Counter()
        mdeltas = []
        for m in members:
            dt = tuple(lat(m[i]) - lat(t[i]) for i in range(L))
            mdeltas.append(dt)
            for d in dt:
                cnt[d] += 1
        out.append((t, cnt, mdeltas))
    return out


def surprisal_ints(counts):
    """(NR, DR) with surprisal bits = log2(NR/DR); M = 0 -> (1, 1)."""
    M = sum(counts.values())
    if M == 0:
        return 1, 1
    NR = M ** M
    DR = 1
    for c in counts.values():
        DR *= c ** c
    return NR, DR


def fits(tbits, NL, DL, counts, byte_bound):
    """Exact: total_bits <= 8*byte_bound ?"""
    NR, DR = surprisal_ints(counts)
    e = 8 * byte_bound - tbits - CHOICE_BITS - HEADER_BITS
    if e < 0:
        return False
    return NL * NR <= (DL * DR) << e


def L_of(tbits, NL, DL, counts):
    """min j with total_bits <= 8j (exact)."""
    j = 0
    while not fits(tbits, NL, DL, counts, j):
        j += 1
    return j


# ---- the floor search ----------------------------------------------

def floor_for_slices(slices):
    """The scheme's floor over a transmitted slice list.
    Returns (L_bytes, structure) with structure = (axes-agnostic):
    list of (template, member-deltas) + labels implicit.
    Search optimizations (all exactness-preserving): cluster-option
    memoization, exact label-inclusive partition pre-pruning, and
    coarse-first ordering so the bound bites early."""
    n = len(slices)
    if n == 0:
        return 0, []
    best = [None, None]   # [L, structure]
    memo = {}

    def get_opts(c):
        if c not in memo:
            memo[c] = cluster_options([slices[i] for i in sorted(c)])
        return memo[c]

    groups = {}
    for i, s in enumerate(slices):
        groups.setdefault(len(s), []).append(i)

    def pkey(P):
        return (len(P),
                sum(len(slices[next(iter(c))]) for c in P))

    group_parts = [sorted(list(partitions_of(idxs)), key=pkey)
                   for idxs in (groups[k] for k in sorted(groups))]
    for part_combo in itertools.product(*group_parts):
        clusters = [c for g in part_combo for c in g]
        sizes = [len(c) for c in clusters]
        tbits = 8 * sum(len(slices[next(iter(c))]) for c in clusters)
        NL = n ** n
        DL = 1
        for s in sizes:
            DL *= s ** s
        if best[0] is not None and \
                not fits(tbits, NL, DL, Counter(), best[0] - 1):
            continue        # exact: labels alone already over bound
        opts = [get_opts(c) for c in clusters]

        def rec(ci, acc, chosen):
            if best[0] is not None and \
                    not fits(tbits, NL, DL, acc, best[0] - 1):
                return                    # monotone: extensions worse
            if ci == len(clusters):
                L = L_of(tbits, NL, DL, acc)
                if best[0] is None or L < best[0]:
                    best[0] = L
                    best[1] = list(chosen)
                return
            for (t, cnt, md) in opts[ci]:
                merged = acc + cnt
                chosen.append((t, list(zip(sorted(clusters[ci]), md))))
                rec(ci + 1, merged, chosen)
                chosen.pop()

        rec(0, Counter(), [])
    return best[0], best[1]


def net_floor(layers8):
    """Min over the 8 axis combos (deduped by transmitted multiset;
    the 3 axis bits are charged regardless)."""
    best = None
    seen = set()
    for axes in itertools.product((0, 1), repeat=3):
        sl = transmitted(layers8, axes)
        key = tuple(sorted(sl, key=lambda t: tuple(str(x) for x in t)))
        if key in seen:
            continue
        seen.add(key)
        L, struct = floor_for_slices(sl)
        if best is None or L < best[0]:
            best = (L, struct, axes, sl)
    return best


# ---- rebuild (P-RECON) ----------------------------------------------

def rebuild_slices(struct, n_slices):
    """Per-address slice values from (template, [(idx, delta), ...]):
    slice = template + exact lattice delta (the P-RECON basis)."""
    vals = [None] * n_slices
    for (t, member_deltas) in struct:
        for (i, dt) in member_deltas:
            vals[i] = tuple(t[j] + F(dt[j], UNIT_DEN)
                            for j in range(len(t)))
    if any(v is None for v in vals):
        return None
    return vals


def pn1_recon(layers8, axes, slice_vals):
    """Rebuild the tensor from per-address values via the P-N1
    recon logic (identity labels into a full motif list)."""
    return PN1.recon(layers8, axes, slice_vals, list(range(len(slice_vals))))


# ---- smoke (frozen hand pins) ----------------------------------------

def hc_a_layers():
    """P-N1's hand net A, imported from the pinned substrate."""
    return PN1.hc_pn1_a_layers()


def smoke():
    print("== smoke: P-N2 frozen hand pins ==")

    # HC-N2-A (the P-N1 duplicate net): floor = 8 bytes via the
    # near-dup clusterings (pencil: 1-cluster-per-shape with
    # templates (h,h) and (1): 24 + 7.64 + 14.4 + 11 = 57.04 bits;
    # no structure reaches <= 56).
    layersA = hc_a_layers()
    layersA8 = quantize_layers(layersA, 8)   # b=8-exact values
    LA, structA, axesA, slA = net_floor(layersA8)
    check(LA == 8, f"HC-A floor: {LA}")

    # HC-N2-C nesting pin: at the FLOOR'S OWN axis combo, the
    # all-equality partition costs exactly P-N1's combo-specific
    # floor (rows-combo 12 / cols-combo 10 — robust to which combo
    # wins), and the global nesting floor <= P-N1's global floor.
    sl = transmitted(layersA8, axesA)
    n = len(sl)
    eq_groups = {}
    for i, s in enumerate(sl):
        eq_groups.setdefault(s, []).append(i)
    clusters = [frozenset(v) for v in eq_groups.values()]
    tbits = 8 * sum(len(sl[next(iter(c))]) for c in clusters)
    NL = n ** n
    DL = 1
    for c in clusters:
        DL *= len(c) ** len(c)
    # equality clustering: every member's delta = 0 -> all-zero
    # counts -> surprisal 0 per the product form
    zero_counts = Counter()
    for c in clusters:
        for i in c:
            for j in range(len(sl[i])):
                zero_counts[0] += 1
    L_eq = L_of(tbits, NL, DL, zero_counts)
    L_pn1_same_combo = PN1.census(layersA8, axesA)["L_ent"]
    check(L_eq == L_pn1_same_combo,
          f"HC-C nesting at combo {axesA}: {L_eq} vs "
          f"{L_pn1_same_combo}")
    pn1L = PN1.best_census(layersA8)["L_ent"]
    check(pn1L == 10, f"HC-C P-N1 global floor cross-check: {pn1L}")
    check(LA <= pn1L, f"HC-C global nesting: {LA} <= {pn1L}")

    # HC-N2-B (standalone near-duplicate pin): slices (1,0),(1,1),
    # (4,5): floor = 5 bytes (pencil: all-in-one — template (1,0):
    # counts {0:3, 1:1, 3:1, 5:1} -> 16 + 0 + 10.6 + 11 = 37.6
    # bits; template (4,5): 38.5; every template member's zeros
    # count (decodability convention); two-cluster: 49.7; all
    # ceil to 5; nothing reaches 32).
    LB, _ = floor_for_slices([(F(1), F(0)), (F(1), F(1)),
                              (F(4), F(5))])
    check(LB == 5, f"HC-B floor: {LB}")
    # the specific all-in-one structures' exact costs pinned:
    opts = cluster_options([(F(1), F(0)), (F(1), F(1)), (F(4), F(5))])
    by_t = {t: cnt for (t, cnt, _) in opts}
    NL3, DL3 = 27, 27          # one cluster of 3 -> label bits 0
    L_t10 = L_of(16, NL3, DL3, by_t[(F(1), F(0))])
    L_t45 = L_of(16, NL3, DL3, by_t[(F(4), F(5))])
    check(L_t10 == 5 and L_t45 == 5,
          f"HC-B all-in-one costs: {(L_t10, L_t45)}")
    NR, DR = surprisal_ints(by_t[(F(4), F(5))])
    # pencil: every member contributes (template member's zeros
    # too): deltas {0:2, -3:2, -5:1, -4:1} -> M=6, NR=6^6, DR=2^2*2^2
    check(NR == 6 ** 6 and DR == 2 ** 2 * 2 ** 2,
          f"HC-B product form: {(NR, DR)}")
    NR0, DR0 = surprisal_ints(Counter({0: 7, -128: 2, -256: 2}))
    check(NR0 == 11 ** 11 and DR0 == 7 ** 7 * 2 ** 2 * 2 ** 2,
          "HC-C residual product form (A optimum)")

    # RED-cluster: a corrupted residual must break the rebuild
    vals = rebuild_slices(structA, len(slA))
    bad = [list(v) for v in vals]
    bad[0][0] = bad[0][0] + F(1, 256)
    rec_bad = pn1_recon(layersA8, axesA, [tuple(v) for v in bad])
    rec_ok = pn1_recon(layersA8, axesA, vals)
    check(rec_ok is not None and tensors_byte_equal(rec_ok, layersA8),
          "P-RECON A: byte-equal rebuild")
    check(rec_bad is None or not tensors_byte_equal(rec_bad, layersA8),
          "RED-cluster: corrupted residual detected")

    # RED-float
    try:
        floor_for_slices([(F(1), 0.5)])
        check(False, "RED-float: float accepted")
    except TypeError:
        check(True, "RED-float raised")

    print(f"smoke: {N_CHECKS[0]} checks, {len(FAILS)} fails")
    return len(FAILS) == 0


# ---- production ------------------------------------------------------

def production():
    t0 = time.time()
    frozen, trained, random = WPH.rebuild_corpus()
    WPH.loader_controls(frozen, trained, random)
    check(not WPH.FAILS, "P1-P4 loader controls (WP-H imported)")

    nets = {}
    for tag in sorted(trained):
        net = trained[tag]["net"]
        layers8 = quantize_layers(net.layers, PN1.B)

        L, struct, axes, sl = net_floor(layers8)
        pn1 = PN1.best_census(layers8)

        # P-PN1-CONSISTENCY: nesting (P-N2 floor <= P-N1 floor)
        check(L <= pn1["L_ent"],
              f"P-PN1-CONSISTENCY {tag}: {L} > {pn1['L_ent']}")

        # P-RECON: byte-equal rebuild from the floor structure
        vals = rebuild_slices(struct, len(sl))
        rec = pn1_recon(layers8, axes, vals)
        check(rec is not None and tensors_byte_equal(rec, layers8),
              f"P-RECON {tag}")

        # P-B8EXACT: the matched boundary, first-hand
        A = build_ipnet(net.sizes, net.layers)
        B8 = build_ipnet(net.sizes, layers8)
        e, _ = certified_error(A, B8)
        check(e == 0, f"P-B8EXACT {tag}: b=8 err {e} != 0")

        # P-RAWCONV: imported raw convention
        row8 = [r for r in WPH_JSON["trained"][tag]["curve"]
                if r["b"] == PN1.B][0]
        check(row8["raw_bytes"] == WPH_JSON["trained"][tag]["params"],
              f"P-RAWCONV {tag}")

        base = WPH_JSON["trained"][tag]["ent_bytes_b8"]
        # pure-equality (P-N1-class) win attribution: every member
        # delta of the floor structure is zero
        all_zero = all(
            all(d == 0 for d in dt)
            for (_, mds) in struct for (_, dt) in mds)
        nets[tag] = {
            "L_floor": L, "L_pn1": pn1["L_ent"],
            "k_clusters": len(struct),
            "pure_equality": all_zero,
            "ent_bytes_b8": base,
            "raw_b8": row8["raw_bytes"],
            "bytes_star_1_16": WPH_JSON["trained"][tag]["bytes_star_1_16"],
            "win": L < base, "const": tag in CONST_TAGS,
        }

    # P-CONST (trained-only comparison set; random consts context)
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
    eq_wins = [t for t in wins if nets[t]["pure_equality"]]
    near_wins = [t for t in wins if not nets[t]["pure_equality"]]
    W_bar = len(wins) >= 8
    K_bar = len(unbeaten) >= 15
    verdict = ("W-N2" if W_bar and not K_bar else
               "K-N2" if K_bar and not W_bar else "MIXED")

    return {
        "nets": nets, "n_fight": len(fight), "wins": len(wins),
        "unbeaten": len(unbeaten), "pure_equality_wins": eq_wins,
        "near_duplicate_wins": near_wins,
        "W_bar": W_bar, "K_bar": K_bar, "verdict": verdict,
        "pconst_ok": my_const == CONST_TAGS,
        "random_const_context": sorted(rand_const),
    }, time.time() - t0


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
    with open(os.path.join(HERE, "results-pn2.json"), "w") as fh:
        fh.write(s1 + "\n")
    rep = [f"# P-N2 report (executor-run {time.strftime('%Y-%m-%d %H:%M')};"
           f" pass1 {t1:.1f}s)",
           "",
           f"- verdict: {r1['verdict']} (W bar >= 8/22: {r1['wins']}"
           f" wins; K bar >= 15/22: {r1['unbeaten']} unbeaten)",
           f"- pure-equality (P-N1-class) wins: {r1['pure_equality_wins']}",
           f"- near-duplicate wins: {r1['near_duplicate_wins']}",
           f"- controls: {N_CHECKS[0]} checks, 0 fails; P-DET"
           " byte-identical double-run",
           "",
           "| net | L_floor | L_pn1 | clus | eq | ent_b8 | win |",
           "|---|---|---|---|---|---|---|"]
    for tag in sorted(r1["nets"]):
        v = r1["nets"][tag]
        rep.append(f"| {tag} | {v['L_floor']} | {v['L_pn1']} | "
                   f"{v['k_clusters']} | {'E' if v['pure_equality'] else 'N'}"
                   f" | {v['ent_bytes_b8']} | "
                   f"{'Y' if v['win'] else 'n'} |")
    with open(os.path.join(HERE, "report.md"), "w") as fh:
        fh.write("\n".join(rep) + "\n")
    print(f"P-N2 COMPLETE: {r1['verdict']}; {N_CHECKS[0]} checks 0 fails")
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
