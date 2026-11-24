# λ90 duties 2e + 4 + 5: bars re-adjudication and counterexample
# search, recomputing every cited quantity from the stored per-net
# JSONs + my own census.
import json
import math
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from l90_common import NETS  # noqa

ROOT = os.path.dirname(os.path.dirname(HERE))
RUN = os.path.join(ROOT, "experiments", "exp-041-fg2-jumpvector-skeleton")
cen = json.load(open(os.path.join(HERE, "l90-gt-census.json")))["census"]
miss = json.load(open(os.path.join(HERE, "l90-miss-census.json")))

R = {n: json.load(open(os.path.join(RUN, f"results-net{n}.json")))
     for n in NETS}
EPSK = ["1/4", "1/8", "1/16"]

rep = {}

# ---- landing aggregate: wall split -------------------------------------
tot = {"walls": 0, "func": 0, "dead": 0, "off": 0}
for n in NETS:
    g = R[n]["ground"]
    tot["walls"] += g["n_walls"]
    tot["func"] += g["n_functional"]
    tot["dead"] += g["n_dead_on_box"]
    tot["off"] += g["n_off_box"]
print("JSON wall split:", tot)
rep["wall_split"] = tot

# ---- oracle crosschecks ------------------------------------------------
oc = [(n, R[n]["oracle_crosscheck"]["n_checked"],
        R[n]["oracle_crosscheck"]["n_match"]) for n in NETS]
bad_oc = [o for o in oc if o[1] < 15 or o[1] != o[2]]
print("oracle crosschecks: min checked",
      min(o[1] for o in oc), "all match:", not bad_oc)

# ---- P1 fields ----------------------------------------------------------
p1s = [R[n]["ground"]["p1_strict_ok"] for n in NETS]
p1a = [R[n]["ground"]["p1_all_samples_ok"] for n in NETS]
print("p1_strict_ok true count:", sum(p1s), "/28; p1_all true:",
      sum(p1a), "/28")
# stored-data anomaly scan (duty 2c 'within the stored data'):
anom = []
for n in NETS:
    for d, w in enumerate(R[n]["ground"]["walls"]):
        if not w.get("on_box"):
            continue
        for s in w["subsegments"]:
            if "anomaly" in s:
                anom.append((n, d, "anomaly"))
            if "jumps" in s:
                nz = any(j != ["0", "0"] for j in s["jumps"])
                if nz != s["any_nonzero"]:
                    anom.append((n, d, "nz_inconsistent"))
                if not s["perp_ok"]:
                    anom.append((n, d, "perp_false"))
            elif "anomaly" not in s:
                anom.append((n, d, "no_jumps_no_anomaly"))
        if w["functional"] is None:
            anom.append((n, d, "functional_none"))
print("stored-data internal anomalies:", anom[:10], "count", len(anom))

# ---- recall / precision / votes per rung -------------------------------
print()
for ek in EPSK:
    maxv = 0
    maxnet = None
    totv = 0
    spur_nets = []
    spur_lines = 0
    prec_not_one = []
    recall_bad = []
    for n in NETS:
        p = R[n]["probes"][ek]
        if p["n_votes"] > maxv:
            maxv, maxnet = p["n_votes"], n
        totv += p["n_votes"]
        fin = p["final"]
        if fin["precision"] not in ("1",):
            prec_not_one.append((n, fin["precision"],
                                 fin["n_detected"]))
        if len(p["spurious"]) > 0:
            spur_nets.append(n)
            spur_lines += len(p["spurious"])
        for rN, rr in p["rungs"].items():
            if rr["recall_ge_half"] not in ("1",):
                recall_bad.append((n, ek, rN, rr["recall_ge_half"]))
        # short walls reported?
        if fin["short_walls_reported"]:
            print(f"  SHORT functional walls reported net {n} {ek}:",
                  fin["short_walls_reported"])
        # discards / oracle fails
        if p["discards"] > 64 or p["oracle_fails"] > 64:
            print(f"  ANOMALY net {n} {ek}: discards="
                  f"{p['discards']} oracle_fails={p['oracle_fails']}")
        if p["n_accepted"] != 6400:
            print(f"  BAD n_accepted net {n} {ek}: {p['n_accepted']}")
    print(f"eps {ek}: max votes {maxv} (net {maxnet}), total votes "
          f"{totv}, spurious lines {spur_lines} on nets {spur_nets}, "
          f"precision != 1: {prec_not_one}")
    rep[ek] = {"max": maxv, "maxnet": maxnet, "total": totv,
               "spurious": spur_lines, "spur_nets": spur_nets}
# recall failures at final rung only:
for ek in EPSK:
    fails = []
    for n in NETS:
        fin = R[n]["probes"][ek]["final"]
        if fin["recall_ge_half"] != "1" or fin["recall_all"] != "1":
            fails.append((n, fin["recall_all"], fin["recall_ge_half"]))
    print(f"final-rung recall<1 at {ek}:", fails)

# vote-rate proportionality + closure vs my predicted lambdas
pred = {}
for ek, scale in (("1/16", 1), ("1/8", 2), ("1/4", 4)):
    obs = sum(R[n]["probes"][ek]["n_votes"] for n in NETS)
    # my predicted total votes: sum over walls of N*ell_func*ebar/64,
    # with ebar scaled by eps (approximation checked in l90_miss)
    p = 0.0
    for r in miss["rows"]:
        eb = r["ebar_over_eps"] * (1.0 / 16) * scale
        p += 6400 * r["func"] * eb / 64
    pred[ek] = (obs, p)
    print(f"vote closure {ek}: observed {obs}, model-predicted "
          f"{p:.0f}, ratio {obs/p:.3f}")

# ---- walls invisible at ALL THREE rungs --------------------------------
invisible = []
for n in NETS:
    funcwalls = set()
    for d, w in enumerate(R[n]["ground"]["walls"]):
        if w.get("on_box") and w["functional"]:
            funcwalls.add(d)
    seen = set()
    for ek in EPSK:
        seen |= set(R[n]["probes"][ek]["rungs"]["6400"]
                    ["matched_functional_walls"])
    inv = funcwalls - seen
    if inv:
        invisible.append((n, sorted(inv)))
print("functional walls matched at NO rung, no eps:", invisible)

# coarser-rung detection of the three missed walls
for (n, d) in ((2, 4), (24, 3), (27, 2)):
    det = {}
    for ek in EPSK:
        det[ek] = (str(d) in R[n]["probes"][ek]["per_wall_first_rung"],
                   R[n]["probes"][ek]["per_wall_first_rung"].get(str(d)))
    print(f"missed wall net {n} wall {d} first-rung by eps: {det}")

# ---- the 2 EDGE walls (my census) ---------------------------------------
for n in NETS:
    for d, w in enumerate(cen[str(n)]["walls"]):
        if w.get("kind") == "EDGE":
            det = {}
            for ek in EPSK:
                pr = R[n]["probes"][ek]["per_wall_first_rung"]
                det[ek] = pr.get(str(d))
            print(f"EDGE wall net {n} wall {d}: line={w['line']} "
                  f"functional={w['functional']} "
                  f"len2={w['len2']} detected (first rung) {det}")

# ---- parallel-distance census (F6 attack, my own) ----------------------
def prim(a, b):
    from math import gcd
    den = a.denominator * b.denominator // gcd(a.denominator,
                                                b.denominator)
    n0, n1 = int(a * den), int(b * den)
    g = gcd(abs(n0), abs(n1))
    n0 //= g
    n1 //= g
    return n0, n1

pairs = []
for n in NETS:
    walls_f = []
    for d, w in enumerate(cen[str(n)]["walls"]):
        if w["on_box"] and w["functional"]:
            a, b, c = (F(x) for x in w["line"])
            n0, n1 = prim(a, b)
            # normalized constant for primitive normal:
            t = a / n0 if n0 != 0 else b / n1
            walls_f.append((d, (n0, n1), c / t))
    for i in range(len(walls_f)):
        for j in range(i + 1, len(walls_f)):
            if walls_f[i][1] != walls_f[j][1]:
                continue
            (n0, n1) = walls_f[i][1]
            dc = walls_f[i][2] - walls_f[j][2]
            d2 = dc * dc / (n0 * n0 + n1 * n1)
            pairs.append((d2, n, walls_f[i][0], walls_f[j][0]))
pairs.sort()
print()
print("parallel functional pairs: total", len(pairs))
print("smallest 12 separations (d, net, wallA, wallB):")
seen_d = set()
below_half = set()
below_quarter = set()
for (d2, n, wa, wb) in pairs:
    d = math.sqrt(float(d2))
    if d < 0.5:
        below_half.add(n)
    if d < 0.25:
        below_quarter.add(n)
    key = (str(d2), n)
    if key not in seen_d and len(seen_d) < 12:
        seen_d.add(key)
        print(f"  d = {d:.4f} (d^2 = {d2}) net {n} walls {wa},{wb}")
mind2 = pairs[0][0]
print("minimum distance^2:", mind2, "=", float(math.sqrt(float(mind2))),
      "on nets:", sorted(set(n for (d2, n, _, _) in pairs
                             if d2 == mind2)))
print("any pair BELOW 1/6? ",
      any(d2 < F(1, 36) for (d2, _, _, _) in pairs))
print("F6 stress sets: d<1/2 (eps=1/4 pred):", sorted(below_half),
      " d<1/4 (eps=1/8 pred):", sorted(below_quarter))

# ---- coupon_fit bias check (P3 flag) -----------------------------------
cs = []
cs_corr = []
for n in NETS:
    cf = R[n]["probes"]["1/16"]["coupon_fit"]
    for r in cf["walls"]:
        d = r["wall"]
        fl = miss and next(
            x["func"] for x in miss["rows"]
            if x["net"] == n and x["wall"] == d)
        full = r["ell"]
        if fl and fl > 0:
            cs.append(r["c"])
            cs_corr.append(r["c"] * full / fl)
cs.sort()
cs_corr.sort()
print()
print(f"coupon_fit at 1/16: {len(cs)} rows; median c = "
      f"{cs[len(cs)//2]:.4f}; median c*ell_full/ell_func = "
      f"{cs_corr[len(cs_corr)//2]:.4f} (unbiased-geometry target "
      f"~0.417-0.430)")
cens = sum(1 for n in NETS
           for r in R[n]["probes"]["1/16"]["coupon_fit"]["censored"])
print(f"censored (never matched at 1/16): {cens} walls "
      f"(expect exactly 3: nets 2/24/27)")

json.dump(rep, open(os.path.join(HERE, "l90-bars-report.json"), "w"),
          indent=1)
print("\nreport written")
