#!/usr/bin/env python3
"""UNIT NINETY-NINE (lambda74) DETERMINISTIC LADDER REPLAY — 2026-11-21.

Re-runs the registered exp-038b census path (run_exp038b.py's patched
machinery, frozen exp-028/037 layers) rung-by-rung, in priority order:
  1. rand23 (the rung-2 the first epoch never resolved) both rungs
  2. rand06 (the mandated known-hard replay; rung-2 must reproduce
     the 139w/3875-atom certificate)
  3. the load-bearing no-cross-epoch-anchor nets (upward d2_min
     counterexamples rand17/19/25; non-localizers rand10/11/21;
     sparse-rung-2 exceptions rand07/24; rigidity rand14/16)
  4. remaining light/medium nets
  5. the heavy tail (rand09/20/04/29)
Each rung's stdout mirrors the transcript format; the returned record
is asserted against the landed results-e038.json values (cert_weights,
pts, localization). Serial, single CPU, exact Fractions.
Output: l74-replay-log.txt (stdout) + l74-replay-records.json.
"""
import importlib.util, json, os, sys, time
from fractions import Fraction as F

HERE = ("/Users/yannikheizmann/github/research/experiments/"
        "exp-038-dualpair-forms-census")
SCRATCH = ("/Users/yannikheizmann/github/research/audits/"
           "scratch-exp038-landing")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


b2 = _load("b2", os.path.join(HERE, "run_exp038b.py"))
m38 = b2.m38
fc1 = b2.fc1
reps = fc1.reps

res = json.load(open(os.path.join(HERE, "results-e038.json")))

# --- lambda74 instrumentation: intercept localization_record (which
# receives (lam, cons_pts, triples)) to CAPTURE the exact certificate
# support points and their squared distances to the triple points.
# The original is called unchanged and its return value passed through
# untouched, so the ladder path is bit-identical.
_orig_loc = m38.localization_record
CAPTURE = {}


def _capturing_loc(lam, cons_pts, triples):
    rec = _orig_loc(lam, cons_pts, triples)
    sup = [(cons_pts[i], lam[i]) for i in range(len(lam))
           if lam[i] != 0]
    d2s = {}
    for p, w in sup:
        if triples:
            d2 = min((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
                     for q in triples)
        else:
            d2 = None
        d2s[str(p)] = [str(d2), str(w)]
    CAPTURE.clear()
    CAPTURE["localization_record"] = rec
    CAPTURE["support_d2"] = d2s
    return rec


m38.localization_record = _capturing_loc

ORDER = [23, 6,
         19, 10, 11, 21, 17, 25, 24, 14, 16, 7,
         5, 15, 3, 30, 8, 12, 27, 1, 18, 22, 26,
         9, 20, 4, 29,
         2]

records = {}
t_all = time.time()
for netk in ORDER:
    j = res[str(netk)]
    net, _ = fc1.random_net(netk)
    rep = reps.build(net)
    walls = [tuple(w) for w in rep["region"]["walls"]]
    triples = m38.wall_triple_points(walls)
    print("NET rand%02d: %d walls, %d triple points"
          % (netk, len(walls), len(triples)), flush=True)
    rec = {"net": netk, "walls": len(walls),
           "triple_points": {str(p): k for p, k in triples.items()}}
    for rung in (1, 2):
        exp = j["rung%d" % rung]
        t0 = time.time()
        r = m38.run_rung(netk, walls, list(triples), rung == 2)
        r["replay_seconds"] = round(time.time() - t0, 1)
        if CAPTURE:
            r["support_d2"] = dict(CAPTURE.get("support_d2", {}))
            # sanity: captured record equals the returned localization
            assert (CAPTURE["localization_record"] == r["localization"]
                    if "localization" in r else True)
        ok = (r.get("verdict") == exp["verdict"]
              and r.get("cert_weights") == exp["cert_weights"]
              and r.get("pts") == exp["pts"]
              and r.get("localization") == exp["localization"]
              and r.get("cert_verified") == exp["cert_verified"])
        r["MATCHES_LANDED"] = bool(ok)
        print("  [lambda74] rung %d replay vs landed JSON: %s "
              "(weights %s vs %s, pts %s vs %s) [%.1fs replay]"
              % (rung, "MATCH" if ok else "*** MISMATCH ***",
                 r.get("cert_weights"), exp["cert_weights"],
                 r.get("pts"), exp["pts"], r["replay_seconds"]),
              flush=True)
        if not ok:
            print("  [lambda74] replay record: %r" % r, flush=True)
            print("  [lambda74] landed record: %r" % exp, flush=True)
        rec["rung%d" % rung] = r
        if r.get("verdict") != "INCONSISTENT":
            break
    records[str(netk)] = rec
    json.dump(records, open(os.path.join(
        SCRATCH, "l74-replay-records.json"), "w"), indent=1)

print("\n[lambda74] REPLAY CHAIN DONE: %d nets in %.0fs"
      % (len(records), time.time() - t_all), flush=True)
nm = sum(1 for k in records for r in (1, 2)
         if records[k].get("rung%d" % r)
         and not records[k]["rung%d" % r].get("MATCHES_LANDED", False))
print("[lambda74] mismatched rungs: %d" % nm, flush=True)
