"""exp-034 — FB-P4: the Wall-Carrier Law on GENERIC nets (b1
direction, 30-net pinned cohort).

Registered against knowledge/frontiers/FB/PREREGISTRATION-FB-P4.md
(commit 33b351f, BEFORE this run).  Executor: first-hand; imports
the FROZEN exp-026 machinery and exp-028 cohort generator,
unmodified; applies the error-ledger class-10 cache guardrail
(fb._dp_cache.clear() around every direct type_key call).

Event taxonomy (prereg §E): E1 presence, E2 z-line geometry
(line-through-fixed-x-vertex; crossing-of-lines-on-boundary;
vertical-line box edges), E3 term coincidences (structural
row-match + linear bias equation).  All exact Fractions.

Kill criteria (prereg §Adjudication): K1 every jump interval
RESOLVED by confirmed walls (flip test eps=2^-20 + segment
checks); K2 mech ⊆ union of attachments of confirmed walls.
"""
import importlib.util
import json
import sys
import time
from fractions import Fraction as F
from itertools import combinations, product

E028 = "/Users/yannikheizmann/github/research/experiments/exp-028-hinge-expansions"
E026 = "/Users/yannikheizmann/github/research/experiments/exp-026-wall-corner-locus-equality"
HERE = "/Users/yannikheizmann/github/research/experiments/exp-034-generic-wall-carrier"
sys.path.insert(0, E026)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m


fb = _load("fb1b", E026 + "/run_fb1b.py")
fc1 = _load("fc1", E028 + "/run_fc1.py")

EPS = F(1, 2 ** 20)


def safe_key(net):
    """canonical key with the class-10 cache guardrail."""
    fb._dp_cache.clear()
    k = fb.type_key(net)
    fb._dp_cache.clear()
    return k


def raw_key_at(net, b):
    W1 = net.layers[0][0]
    net2 = fc1.rp.Net(net.sizes,
                      [(W1, [b, net.layers[0][1][1]])] + list(net.layers[1:]))
    fb._dp_cache.clear()
    k = fb.type_key(net2)
    fb._dp_cache.clear()
    return k, net2


def canon_at(net, b):
    W1 = net.layers[0][0]
    net2 = fc1.rp.Net(net.sizes,
                      [(W1, [b, net.layers[0][1][1]])] + list(net.layers[1:]))
    return fb.canonical(safe_key(net2))


# ------------------------------------------------------------ events --
def masked_row(j, s, W2):
    """row of z_j|s in x-space."""
    if s == (1, 1):
        return (W2[j][0], W2[j][1])
    if s == (1, 0):
        return (W2[j][0], F(0))
    if s == (0, 1):
        return (F(0), W2[j][1])
    return (F(0), F(0))


def masked_bias(j, s, W2, b2, b1v):
    """(alpha, beta): bias of z_j|s = alpha*b1 + beta."""
    if s == (1, 1):
        return (W2[j][0], W2[j][1] * b1v + b2[j])
    if s == (1, 0):
        return (W2[j][0], b2[j])
    if s == (0, 1):
        return (F(0), W2[j][1] * b1v + b2[j])
    return (F(0), b2[j])


def solve_linear(alpha, beta):
    """root of alpha*b1 + beta = 0 (None if alpha == 0)."""
    if alpha == 0:
        return None
    return -beta / alpha


def term(net, s, subset, weights):
    """(row, alpha, beta) of the subset-sum term at parent s."""
    W2, b2 = net.layers[1]
    b1v = net.layers[0][1][1]
    row = (F(0), F(0))
    alpha = F(0)
    beta = F(0)
    for j in subset:
        w = weights[j]
        r = masked_row(j, s, W2)
        a, b = masked_bias(j, s, W2, b2, b1v)
        row = (row[0] + w * r[0], row[1] + w * r[1])
        alpha += w * a
        beta += w * b
    return row, alpha, beta


def predicted_events(net):
    """dict: event b1-value -> set of attachment tags."""
    W1, b1 = net.layers[0]
    W2, b2 = net.layers[1]
    outw = {j: net.layers[2][0][0][j] for j in range(len(W2))}
    J = [j for j in range(len(W2)) if outw[j] != 0]
    Jp = [j for j in J if outw[j] > 0]
    Jm = [j for j in J if outw[j] < 0]
    w11, w12 = W1[0]
    b1v = b1[1]
    ev = {}

    def add(val, tag):
        if val is None:
            return
        ev.setdefault(val, set()).add(tag)

    # ---- E1: presence
    B = 2 * abs(w11) + 2 * abs(w12)
    add(B, "E1+")
    add(-B, "E1-")

    # ---- E2: (1,1) line x fixed-x vertex; (1,0) vertical x box edge
    for j in J:
        a1, a2 = W2[j]
        for x in (F(-2), F(2)):
            for y in (-b1v, F(-2), F(2)):
                add(solve_linear(a1, a1 * x + a2 * y + a2 * b1v + b2[j]),
                    "E2(1,1)")
        if W2[j][0] != 0:
            # vertical line x1 = -b1 - b2[j]/W2[j][0]; events at x1 = -2
            # (b1 = -b2/W + 2) and x1 = +2 (b1 = -b2/W - 2)
            add(-b2[j] / W2[j][0] + 2, "E2(1,0)")
            add(-b2[j] / W2[j][0] - 2, "E2(1,0)")

    # ---- E2: crossing of (1,1)-lines j,k on a region boundary
    for j, k in combinations(J, 2):
        aj, ak = W2[j], W2[k]
        det = aj[0] * ak[1] - aj[1] * ak[0]
        if det == 0:
            continue

        def cx(t):
            rj = -aj[0] * t - aj[1] * b1v - b2[j]
            rk = -ak[0] * t - ak[1] * b1v - b2[k]
            return (rj * ak[1] - aj[1] * rk) / det

        def cy(t):
            rj = -aj[0] * t - aj[1] * b1v - b2[j]
            rk = -ak[0] * t - ak[1] * b1v - b2[k]
            return (aj[0] * rk - rj * ak[0]) / det

        for tgt in (F(-2), F(2)):
            add(solve_linear(F(1), 0) if False else _affine_root(cx, tgt),
                "E2(1,1)")
            add(_affine_root(cy, tgt), "E2(1,1)")
        # x = -b1 (the moving u1-line edge)
        add(_affine_root(lambda t: cx(t) + t, None), "E2(1,1)")
        # y = -b1v handled via cy(tgt) with tgt=-b1v:
        add(_affine_root(cy, -b1v), "E2(1,1)")

    # ---- E3: term coincidences
    wP = {j: outw[j] for j in Jp}
    wQ = {j: -outw[j] for j in Jm}
    wF = {j: outw[j] for j in J}
    parents = [(0, 0), (0, 1), (1, 0), (1, 1)]

    def subsets(rows):
        return [tuple(c) for n in range(len(rows) + 1)
                for c in combinations(rows, n)]

    def bias_pairs(weights, rows, tag):
        """all coincidences among subset-terms of one weight class."""
        entries = []
        for s in parents:
            for c in subsets(rows):
                entries.append((s, c) + term(net, s, c, weights))
        for (s1, c1, r1, a1, b1_) , (s2, c2, r2, a2, b2_) in combinations(entries, 2):
            if r1 != r2:
                continue
            add(solve_linear(a1 - a2, b1_ - b2_),
                tag.format(s=s1 if s1 == s2 else (s1, s2)))

    bias_pairs(wP, Jp, "E3P")
    bias_pairs(wQ, Jm, "E3Q")
    bias_pairs(wF, J, "E3f")

    # ref-pairs: (P-subset, Q-subset) with both parts row-matched and
    # both bias equations consistent at the same b1
    pent = [(s, c) + term(net, s, c, wP) for s in parents for c in subsets(Jp)]
    qent = [(s, c) + term(net, s, c, wQ) for s in parents for c in subsets(Jm)]
    for pe in pent:
        for qe in qent:
            s1, c1, pr1, pa1, pb1_ = pe
            s2, c2, qr1, qa1, qb1_ = qe
            # ref-key equality: P-part rows equal AND Q-part rows equal
            # is required BETWEEN THE PAIR'S OWN PARTS only when the two
            # ref-cells' keys are compared: enumerate pairs of ref-keys.
            pass
    # ref-keys: compare pairs of (P,Q) keys
    refkeys = [(s, cp, cq, term(net, s, cp, wP), term(net, s, cq, wQ))
               for s in parents for cp in subsets(Jp) for cq in subsets(Jm)]
    for r1, r2 in combinations(refkeys, 2):
        pr1, qr1 = r1[3], r1[4]
        pr2, qr2 = r2[3], r2[4]
        if pr1[0] != pr2[0] or qr1[0] != qr2[0]:
            continue
        v1 = solve_linear(pr1[1] - pr2[1], pr1[2] - pr2[2])
        if v1 is None:
            continue
        if qr1[1] - qr2[1] == 0:
            if qr1[2] == qr2[2]:
                add(v1, "E3ref")
        else:
            v2 = solve_linear(qr1[1] - qr2[1], qr1[2] - qr2[2])
            if v2 == v1:
                add(v1, "E3ref")
    return ev


def _affine_root(f, tgt):
    """root of f(t) - tgt (f affine in t; None if constant)."""
    v0 = f(F(0)) - (tgt if tgt is not None else F(0))
    v1 = f(F(1)) - (tgt if tgt is not None else F(0))
    if v1 == v0:
        return None
    return -v0 / (v1 - v0)


# ----------------------------------------------------------- run ----
ATTACH = {
    "E1+": {"parent(0, 0).cells", "parent(0, 1).cells", "small_glob"},
    "E1-": {"parent(1, 0).cells", "parent(1, 1).cells", "small_glob"},
    "E2(1,1)": {"parent(1, 1).cells", "small_glob"},
    "E2(1,0)": {"parent(1, 0).cells", "small_glob"},
}

def normalize_mech(m):
    """diff_parts concatenates glob names (e.g. 'small_globP_B/...');
    normalize to the bare part names used in ATTACH."""
    if m.startswith("small_glob") or m.startswith("big_glob"):
        return "small_glob" if m.startswith("small_glob") else "big_glob"
    return m


def attachments(tags):
    out = set()
    for t in tags:
        if t in ATTACH:
            out |= ATTACH[t]
        elif t.startswith("E3"):
            out.add("small_glob")
    return out


def main():
    t0 = time.time()
    print("FB-P4: the Wall-Carrier Law on GENERIC nets (registered run)")
    print("30-net cohort, b1 in [-12,12] step 1/16, exact Fractions, CPU-only\n")
    results = {"nets": {}, "verdict": None}
    k1_fails, k2_fails = [], []
    n_jumps = n_walls = n_events_in_range = 0
    calm = 0
    for netk in range(1, 31):
        net, meta = fc1.random_net(netk)
        evmap = predicted_events(net)
        in_range = {v: tags for v, tags in evmap.items() if abs(v) <= 12}
        n_events_in_range += len(in_range)
        # scan
        keys = []
        for i in range(-192, 193):
            keys.append(canon_at(net, F(i, 16)))
        intervals = [(i, keys[i], keys[i + 1])
                     for i in range(len(keys) - 1) if keys[i] != keys[i + 1]]
        netres = {"meta": meta, "events_in_range": [str(v) for v in sorted(in_range)],
                  "jumps": []}
        for (idx, ka, kb) in intervals:
            a, b = F(idx - 192, 16), F(idx - 191, 16)
            n_jumps += 1
            # confirmed walls in [a, b]
            cands = sorted(v for v in in_range if a <= v <= b)
            walls = []
            for v in cands:
                if canon_at(net, v - EPS) != canon_at(net, v + EPS):
                    walls.append(v)
            n_walls += len(walls)
            # K1: resolved?
            resolved = True
            if walls:
                segs = [a] + walls + [b]
                ok = canon_at(net, a) == canon_at(net, walls[0] - EPS)
                for i in range(len(walls) - 1):
                    ok = ok and (canon_at(net, walls[i] + EPS) ==
                                 canon_at(net, walls[i + 1] - EPS))
                ok = ok and (canon_at(net, walls[-1] + EPS) ==
                             canon_at(net, b))
                resolved = ok
            if not resolved:
                k1_fails.append((netk, str(a), str(b),
                                 [str(v) for v in cands]))
            # K2: mech attachment
            kraw_a, _ = raw_key_at(net, a)
            kraw_b, _ = raw_key_at(net, b)
            mech, rawdiff = fb.diff_parts(kraw_a, kraw_b)
            att = set()
            for v in walls:
                att |= attachments(in_range[v])
            unattached = [m for m in mech
                          if normalize_mech(m) not in att]
            if unattached:
                k2_fails.append((netk, str(a), str(b), mech,
                                 sorted(att)))
            netres["jumps"].append({
                "interval": [str(a), str(b)],
                "mech": mech,
                "cand_events": [str(v) for v in cands],
                "walls": [str(v) for v in walls],
                "resolved": resolved,
                "unattached": unattached})
            print(f"  k={netk} jump ({a}, {b}): walls={[str(v) for v in walls]} "
                  f"mech={mech} resolved={resolved} unattached={unattached}",
                  flush=True)
        # calm events (descriptive)
        calm += sum(1 for v in in_range
                    if canon_at(net, v - EPS) == canon_at(net, v + EPS))
        results["nets"][str(netk)] = netres
        print(f"k={netk}: {len(intervals)} jumps, {len(in_range)} events in range "
              f"({time.time() - t0:.0f}s elapsed)", flush=True)
    verdict = {
        "k1_fails": k1_fails, "k2_fails": k2_fails,
        "jumps": n_jumps, "walls": n_walls,
        "events_in_range": n_events_in_range, "calm_events": calm}
    if not k1_fails and not k2_fails:
        vtxt = (f"ALL PASS: {n_jumps} jumps, every interval resolved (K1), "
                f"every mech attached (K2); {calm}/{n_events_in_range} "
                f"predicted events calm (shadowing)")
    else:
        vtxt = (f"REFUTED/SCOPED: {len(k1_fails)} K1 fails, "
                f"{len(k2_fails)} K2 fails")
    verdict["text"] = vtxt
    results["verdict"] = verdict
    print(f"\nVERDICT: {vtxt}")
    print(f"({time.time() - t0:.0f}s total)")
    json.dump(results, open(HERE + "/results-e034.json", "w"), indent=1)
    print(f"results -> {HERE}/results-e034.json")


if __name__ == "__main__":
    main()
