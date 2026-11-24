"""exp-035 — FB-P5: the Wall-Carrier Law, SECOND direction (w11
rotation, 30-net cohort).

Registered against knowledge/frontiers/FB/PREREGISTRATION-FB-P5.md
(commit 7ef427d, BEFORE this run).  Executor: first-hand; imports
the FROZEN exp-026 machinery and exp-028 cohort generator,
unmodified; applies the error-ledger class-10 cache guardrail.

Event taxonomy (prereg): E1 small-box region exit (+-b10/2);
E2 z-line geometry ((1,1)-vertex, (1,0)-vertical, crossing-on-
boundary — all linear in w11); E2' parallelism/row-degeneration at
w11 = 0; E3 row-combination coincidences (linear systems); E4 the
certified-box blow-up at the u1-row zero (w11 = 0, WALL-ONLY type).

Wall types: side-type (canon(w-eps) != canon(w+eps)); wall-only
(canon(w) != canon(w-eps) AND canon(w) != canon(w+eps)).
K1: interval resolution (endpoint-walls impose no segment
constraint).  K2: mech attachment per the registered map.
"""
import importlib.util
import json
import sys
import time
from fractions import Fraction as F
from itertools import combinations

E028 = "/Users/yannikheizmann/github/research/experiments/exp-028-hinge-expansions"
E026 = "/Users/yannikheizmann/github/research/experiments/exp-026-wall-corner-locus-equality"
HERE = "/Users/yannikheizmann/github/research/experiments/exp-035-w11-wall-carrier"
sys.path.insert(0, E026)

EPS = F(1, 2 ** 20)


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


def net_at_w(net, w):
    W1, b1 = net.layers[0]
    W1n = [[w, W1[0][1]], [W1[1][0], W1[1][1]]]
    return fc1.rp.Net(net.sizes, [(W1n, list(b1))] + list(net.layers[1:]))


def raw_at_w(net, w):
    net2 = net_at_w(net, w)
    fb._dp_cache.clear()
    k = fb.type_key(net2)
    fb._dp_cache.clear()
    return k


def canon_at_w(net, w):
    return fb.canonical(raw_at_w(net, w))


# ------------------------------------------------------------ events --
def predicted_events(net):
    """dict: rational event w11-value -> set of tags."""
    W1, b1 = net.layers[0]
    W2, b2 = net.layers[1]
    outw = [x for x in net.layers[2][0][0]]
    J = [j for j in range(len(W2)) if outw[j] != 0]
    w12 = W1[0][1]
    b10, b1v = b1[0], b1[1]
    ev = {}

    def add(val, tag):
        if val is not None:
            ev.setdefault(val, set()).add(tag)

    # E1: |b10| = 2|w| + 2|w12| -> per sign cases
    for s1 in (1, -1):
        for rhs in (b10, -b10):
            add((rhs - 2 * abs(w12)) / (2 * s1), "E1")
            add((rhs + 2 * abs(w12)) / (2 * s1), "E1")

    r2 = {j: W2[j][0] * w12 + W2[j][1] for j in range(len(W2))}
    c = {j: W2[j][0] * b10 + W2[j][1] * b1v + b2[j]
         for j in range(len(W2))}

    for j in J:
        # E2 (1,1)-vertex: w = -(r_j2*y + c_j)/(W2[j][0]*x)
        for x in (F(-2), F(2)):
            for y in (-b1v, F(-2), F(2)):
                denom = W2[j][0] * x
                if denom != 0:
                    add(F(-(r2[j] * y + c[j]), denom), "E2(1,1)")
        # E2 (1,0)-vertical: x1* = -(W2[j][0]*b10 + b2[j])/(W2[j][0]*w) = +-2
        if W2[j][0] != 0:
            num = W2[j][0] * b10 + b2[j]
            add(F(-num, 2 * W2[j][0]), "E2(1,0)")
            add(F(num, 2 * W2[j][0]), "E2(1,0)")

    for j, k in combinations(J, 2):
        det0 = W2[j][0] * r2[k] - r2[j] * W2[k][0]
        if det0 == 0:
            continue
        num0 = -c[j] * r2[k] + c[k] * r2[j]
        add(F(num0, 2 * det0), "E2cross")
        add(F(num0, -2 * det0), "E2cross")
        add(F(0), "E2'par")

    # E2'' (1,0)-row degeneration at w = 0 (same value as E2'par/E4)
    if any(W2[j][0] != 0 for j in J):
        add(F(0), "E2''")

    # E3: subset-sum row-combination coincidences (2 linear eqs in w)
    weights = {}
    for j in J:
        weights[j] = outw[j]
    # enumerate subset pairs across parents for P/Q/f term classes
    parents = [(0, 0), (0, 1), (1, 0), (1, 1)]

    def masked_row(j, s):
        # (UNUSED; kept for reference — rows are w-DEPENDENT, see row_dep)
        return None

    # NOTE: rows are w-DEPENDENT for the (1,*) parents:
    # z_j|(1,1) row = W2[j][0]*(w, w12) + (0, W2[j][1])
    #               = (W2[j][0]*w, W2[j][0]*w12 + W2[j][1])
    # z_j|(1,0) row = W2[j][0]*(w, w12) masked to u1 = (W2[j][0]*w, 0)
    def row_dep(j, s):
        if s == (1, 1):
            return ((W2[j][0], W2[j][0] * w12 + W2[j][1]))
        if s == (1, 0):
            return ((W2[j][0], F(0)))
        if s == (0, 1):
            return ((F(0), W2[j][1]))
        return ((F(0), F(0)))

    def subsets(rows):
        return [tuple(c) for n in range(len(rows) + 1)
                for c in combinations(rows, n)]

    for cls, rowsel in (("E3P", [j for j in J if outw[j] > 0]),
                       ("E3Q", [j for j in J if outw[j] < 0]),
                       ("E3f", J)):
        entries = []
        for s in parents:
            for c_ in subsets(rowsel):
                # row = sum over j in c_ of outw[j]*row_dep(j, s):
                # each component linear in w: (a1*w + a0, b)
                a1 = sum(outw[j] * row_dep(j, s)[0] for j in c_)
                a0 = F(0)
                comp2 = sum(outw[j] * row_dep(j, s)[1] for j in c_)
                # bias: sum outw[j]*bias_j|s; bias_j|s for (1,*):
                # W2[j][0]*(w*?)... z_j|(1,1) = W2[j][0]*u1 + W2[j][1]*u2 + b2[j]
                # with u1 = w*x1 + w12*x2 + b10: bias = W2[j][0]*b10 +
                # W2[j][1]*b1v + b2[j] (CONSTANT in w)
                # z_j|(1,0): bias = W2[j][0]*b10 + b2[j]
                # z_j|(0,1): W2[j][1]*b1v + b2[j]; z_j|(0,0): b2[j]
                if s == (1, 1):
                    b_ = sum(outw[j] * (W2[j][0] * b10 + W2[j][1] * b1v
                                        + b2[j]) for j in c_)
                elif s == (1, 0):
                    b_ = sum(outw[j] * (W2[j][0] * b10 + b2[j])
                             for j in c_)
                elif s == (0, 1):
                    b_ = sum(outw[j] * (W2[j][1] * b1v + b2[j])
                             for j in c_)
                else:
                    b_ = sum(outw[j] * b2[j] for j in c_)
                entries.append((s, c_, a1, comp2, b_))
        for e1, e2 in combinations(entries, 2):
            # row equality: component1: (a1e1 - a1e2)*w + (comp2 equal?)
            # comp2 is w-INDEPENDENT: must be equal
            if e1[3] != e2[3]:
                continue
            d1 = e1[2] - e2[2]
            if d1 == 0:
                continue           # rows identical for ALL w or never
            db = e1[4] - e2[4]
            add(F(-db, d1), cls)

    # E4: certified-box blow-up at the u1-row zero
    if b10 != 0:
        add(F(0), "E4")
    return ev


# ------------------------------------------------- adjudication ------
ATTACH = {
    "E1": "DYNAMIC",        # dead-side parent cells + small_glob
    "E2(1,1)": {"parent(1, 1).cells", "small_glob"},
    "E2(1,0)": {"parent(1, 0).cells", "small_glob"},
    "E2cross": {"parent(1, 1).cells", "small_glob"},
    "E2'par": {"parent(1, 1).cells", "small_glob"},
    "E2''": {"parent(1, 0).cells", "small_glob"},
    "E3P": "DYNAMIC-E3", "E3Q": "DYNAMIC-E3", "E3f": "DYNAMIC-E3",
    "E4": "DYNAMIC-E4",      # dead-side presence + big_glob
}


def attachments(tags, net):
    b10 = net.layers[0][1][0]
    out = set()
    for t in tags:
        a = ATTACH.get(t)
        if a == "DYNAMIC":
            if b10 > 0:
                out |= {"parent(0, 0).cells", "parent(0, 1).cells",
                        "small_glob"}
            else:
                out |= {"parent(1, 0).cells", "parent(1, 1).cells",
                        "small_glob"}
        elif a == "DYNAMIC-E3":
            out.add("small_glob")   # conservative: + specific parents
        elif a == "DYNAMIC-E4":
            if b10 > 0:
                out |= {"parent(0, 0)presence", "parent(0, 1)presence",
                        "big_glob"}
            else:
                out |= {"parent(1, 0)presence", "parent(1, 1)presence",
                        "big_glob"}
        elif isinstance(a, set):
            out |= a
    return out


def normalize_mech(m):
    if m.startswith("small_glob"):
        return "small_glob"
    if m.startswith("big_glob"):
        return "big_glob"
    return m


def is_wall(net, v):
    """(side_type, wall_only, confirmed) for candidate event v."""
    km = canon_at_w(net, v)
    kn = canon_at_w(net, v - EPS)
    kp = canon_at_w(net, v + EPS)
    side = kn != kp
    only = (km != kn) and (km != kp)
    return (side, only, side or only)


def main():
    t0 = time.time()
    print("FB-P5: Wall-Carrier Law, w11 direction (registered run)")
    print("30-net cohort, w11 in [-6,6] step 1/16, exact Fractions\n")
    results = {"nets": {}, "verdict": None}
    k1_fails, k2_fails = [], []
    n_jumps = n_walls_side = n_walls_only = n_events = n_calm = 0
    for netk in range(1, 31):
        net, meta = fc1.random_net(netk)
        evmap = predicted_events(net)
        in_range = {v: tags for v, tags in evmap.items() if abs(v) <= 6}
        n_events += len(in_range)
        # scan
        keys = [canon_at_w(net, F(i, 16)) for i in range(-96, 97)]
        intervals = [(i, keys[i], keys[i + 1])
                     for i in range(len(keys) - 1) if keys[i] != keys[i + 1]]
        netres = {"meta": meta,
                  "events_in_range": [str(v) for v in sorted(in_range)],
                  "jumps": []}
        for (idx, ka, kb) in intervals:
            a, b = F(idx - 96, 16), F(idx - 95, 16)
            n_jumps += 1
            cands = sorted(v for v in in_range if a <= v <= b)
            walls = []
            for v in cands:
                side, only, conf = is_wall(net, v)
                if conf:
                    walls.append((v, side, only))
                    if side:
                        n_walls_side += 1
                    if only:
                        n_walls_only += 1
            n_calm += sum(1 for v in in_range if not is_wall(net, v)[2])
            # K1 resolution
            resolved = True
            if walls:
                wvals = [w[0] for w in walls]
                if a != wvals[0]:
                    resolved = (canon_at_w(net, a) ==
                                canon_at_w(net, wvals[0] - EPS))
                for i in range(len(wvals) - 1):
                    resolved = resolved and (
                        canon_at_w(net, wvals[i] + EPS) ==
                        canon_at_w(net, wvals[i + 1] - EPS))
                if b != wvals[-1]:
                    resolved = resolved and (
                        canon_at_w(net, wvals[-1] + EPS) == canon_at_w(net, b))
            if not resolved:
                k1_fails.append((netk, str(a), str(b),
                                 [str(v) for v in cands]))
            # K2 attachment
            kraw_a, kraw_b = raw_at_w(net, a), raw_at_w(net, b)
            mech, _ = fb.diff_parts(kraw_a, kraw_b)
            att = set()
            for (v, side, only) in walls:
                att |= attachments(in_range[v], net)
            unattached = [m for m in mech
                          if normalize_mech(m) not in att]
            if unattached:
                k2_fails.append((netk, str(a), str(b), mech, sorted(att)))
            netres["jumps"].append({
                "interval": [str(a), str(b)], "mech": mech,
                "cand_events": [str(v) for v in cands],
                "walls": [[str(v[0]), "side" if v[1] else "",
                           "wall-only" if v[2] else ""] for v in walls],
                "resolved": resolved, "unattached": unattached})
            print(f"  k={netk} ({a}, {b}): walls="
                  f"{[(str(v[0]), 'side' if v[1] else '', 'only' if v[2] else '') for v in walls]} "
                  f"mech={mech} resolved={resolved} unatt={unattached}",
                  flush=True)
        results["nets"][str(netk)] = netres
        print(f"k={netk}: {len(intervals)} jumps, {len(in_range)} events "
              f"in range ({time.time() - t0:.0f}s)", flush=True)
    verdict = {"k1_fails": k1_fails, "k2_fails": k2_fails,
               "jumps": n_jumps, "walls_side": n_walls_side,
               "walls_only": n_walls_only, "events": n_events,
               "calm": n_calm}
    if not k1_fails and not k2_fails:
        vtxt = (f"ALL PASS: {n_jumps} jumps resolved (K1) and attached "
                f"(K2); {n_walls_side} side-type + {n_walls_only} "
                f"wall-only confirmed walls; {n_calm}/{n_events} "
                f"predicted events calm")
    else:
        vtxt = (f"REFUTED/SCOPED: {len(k1_fails)} K1 fails, "
                f"{len(k2_fails)} K2 fails")
    verdict["text"] = vtxt
    results["verdict"] = verdict
    print(f"\nVERDICT: {vtxt}")
    print(f"({time.time() - t0:.0f}s total)")
    json.dump(results, open(HERE + "/results-e035.json", "w"), indent=1)
    print(f"results -> {HERE}/results-e035.json")


if __name__ == "__main__":
    main()
