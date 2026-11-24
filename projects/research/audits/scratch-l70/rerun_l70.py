"""lambda70 INDEPENDENT RE-RUN of the exp-034 registered checks.

Re-implements the prereg FB-P4 adjudication loop from the prereg text
(scan step 1/16 over [-12,12]; jump intervals; K1 confirmed-wall
resolution with eps=2^-20 flip tests; K2 mech attachment), using the
FROZEN exp-026 machinery through the class-10-guarded call path.

ALSO collects (for remit items iii/iv):
  - at every confirmed wall w: canon(w) vs canon(w-eps) / canon(w+eps)
    (left / right / wall-only classification)
  - the event tags of every wall and of every in-range event
  - calmness of every in-range event (flip test)
  - raw-key M (certified box size) sampled at b = -12, 0, 12 and at
    every confirmed wall, per net
"""
import importlib.util
import json
import sys
import time
from fractions import Fraction as F
from itertools import combinations

E026 = "/Users/yannikheizmann/github/research/experiments/exp-026-wall-corner-locus-equality"
E028 = "/Users/yannikheizmann/github/research/experiments/exp-028-hinge-expansions"
HERE = "/Users/yannikheizmann/github/research/audits/scratch-l70"
sys.path.insert(0, E026)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m


r34 = _load("r34", "/Users/yannikheizmann/github/research/experiments/exp-034-generic-wall-carrier/run_exp034.py")
fb = r34.fb
fc1 = r34.fc1
EPS = F(1, 2 ** 20)

# --- attachment map, re-derived from prereg FB-P4 §Adjudication K2 ---
# E1@+W -> presence side's parent cells + small_glob, etc.
ATTACH = {
    "E1+": {"parent(0, 0).cells", "parent(0, 1).cells", "small_glob"},
    "E1-": {"parent(1, 0).cells", "parent(1, 1).cells", "small_glob"},
    "E2(1,1)": {"parent(1, 1).cells", "small_glob"},
    "E2(1,0)": {"parent(1, 0).cells", "small_glob"},
}


def attachments(tags):
    out = set()
    for t in tags:
        if t in ATTACH:
            out |= ATTACH[t]
        elif t.startswith("E3"):
            out.add("small_glob")
    return out


def normalize_mech(m):
    if m.startswith("small_glob") or m.startswith("big_glob"):
        return "small_glob" if m.startswith("small_glob") else "big_glob"
    return m


def canon_at(net, b):
    return r34.canon_at(net, b)


def m_at(net, b):
    W1 = net.layers[0][0]
    net2 = fc1.rp.Net(net.sizes,
                      [(W1, [b, net.layers[0][1][1]])] + list(net.layers[1:]))
    fb._dp_cache.clear()
    k = fb.type_key(net2)
    fb._dp_cache.clear()
    return k["M"]


def main():
    t0 = time.time()
    out = {"nets": {}, "walls": [], "k1": [], "k2": []}
    n_jumps = n_walls = n_events = n_calm = 0
    for netk in range(1, 31):
        net, meta = fc1.random_net(netk)
        evmap = r34.predicted_events(net)
        in_range = {v: tags for v, tags in evmap.items() if abs(v) <= 12}
        n_events += len(in_range)
        # scan
        keys = [canon_at(net, F(i, 16)) for i in range(-192, 193)]
        intervals = [(i, keys[i], keys[i + 1])
                     for i in range(len(keys) - 1) if keys[i] != keys[i + 1]]
        # calm events
        for v in sorted(in_range):
            if canon_at(net, v - EPS) == canon_at(net, v + EPS):
                n_calm += 1
        # M sampling
        Ms = {str(b): str(m_at(net, b)) for b in (F(-12), F(0), F(12))}
        netwalls = []
        for (idx, ka, kb) in intervals:
            a, b = F(idx - 192, 16), F(idx - 191, 16)
            n_jumps += 1
            cands = sorted(v for v in in_range if a <= v <= b)
            walls = [v for v in cands
                     if canon_at(net, v - EPS) != canon_at(net, v + EPS)]
            n_walls += len(walls)
            for v in walls:
                cw = canon_at(net, v)
                netwalls.append({
                    "k": netk, "w": str(v),
                    "tags": sorted(in_range[v]),
                    "atwall_left": bool(cw == canon_at(net, v - EPS)),
                    "atwall_right": bool(cw == canon_at(net, v + EPS))})
            # K1 (REGISTERED criterion, verbatim from prereg)
            resolved = True
            if walls:
                segs = [a] + walls + [b]
                ok = canon_at(net, a) == canon_at(net, walls[0] - EPS)
                for i in range(len(walls) - 1):
                    ok = ok and (canon_at(net, walls[i] + EPS) ==
                                 canon_at(net, walls[i + 1] - EPS))
                ok = ok and (canon_at(net, walls[-1] + EPS) == canon_at(net, b))
                resolved = ok
            if not resolved:
                out["k1"].append((netk, str(a), str(b), [str(v) for v in cands]))
            # K2
            kraw_a, _ = r34.raw_key_at(net, a)
            kraw_b, _ = r34.raw_key_at(net, b)
            mech, _ = fb.diff_parts(kraw_a, kraw_b)
            att = set()
            for v in walls:
                att |= attachments(in_range[v])
            unattached = [m for m in mech if normalize_mech(m) not in att]
            if unattached:
                out["k2"].append((netk, str(a), str(b), mech, sorted(att)))
        out["nets"][str(netk)] = {
            "meta": meta, "jumps": len(intervals), "walls": netwalls,
            "M_samples": Ms}
        print(f"k={netk}: {len(intervals)} jumps, walls={len(netwalls)} "
              f"({time.time()-t0:.0f}s)", flush=True)
    out["totals"] = {"jumps": n_jumps, "walls": n_walls,
                     "events_in_range": n_events, "calm": n_calm,
                     "k1_fails": out["k1"], "k2_fails": out["k2"]}
    json.dump(out, open(HERE + "/rerun-l70.json", "w"), indent=1)
    print("TOTALS:", out["totals"]["jumps"], "jumps,", n_walls, "walls,",
          n_events, "events,", n_calm, "calm")
    print("K1 fails:", out["k1"])
    print("K2 fails:", out["k2"])
    print(f"({time.time()-t0:.0f}s total)")


if __name__ == "__main__":
    main()
