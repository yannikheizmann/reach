"""S3b: is the conditional small_glob attachment EXACT (not a catch-all)?

For every confirmed wall (all 59 incl. o=0), run the executor's own
attachment logic (frozen run_exp036 module) and compare:
  - fired(small_glob)  vs  small_glob actually in the at-wall mech;
  - fired surv parts    vs  surv parts actually in the at-wall mech;
  - over/under firing counts.
Also: per-only intervals (mech = surv only) census.
"""
import importlib.util, json, os, sys
from fractions import Fraction as F

E036 = ("/Users/yannikheizmann/github/research/experiments/"
        "exp-036-outw-wall-carrier")
E028 = "/Users/yannikheizmann/github/research/experiments/exp-028-hinge-expansions"
E026 = "/Users/yannikheizmann/github/research/experiments/exp-026-wall-corner-locus-equality"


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
run = _load("run_exp036", E036 + "/run_exp036.py")

R = json.load(open(E036 + "/results-e036.json"))
EPS = F(1, 2 ** 20)

n_fire_noflip = n_flip_nofire = 0
n_surv_over = n_surv_under = 0
peronly = []
tot = 0
for k in range(1, 31):
    net, _ = fc1.random_net(k)
    ctx = run.NetCtx(net)
    walls = sorted({F(w[0]) for j in R["nets"][str(k)]["jumps"]
                    for w in j["walls"]})
    for v in walls:
        tot += 1
        km = ctx.key(v)
        kn = ctx.key(v - EPS)
        kp = ctx.key(v + EPS)
        mechs = set()
        for kx in (kn, kp):
            m2, _ = fb.diff_parts(km, kx)
            mechs |= set(m2)
        recs = run.predicted_events(ctx)[v]
        for r in recs:
            if r["tag"] == "ED2":
                r["oval"] = v      # main() sets this before attachments
        att = run.attachments(ctx, recs, km, kn, kp)
        small_mech = any(m.startswith("small_glob") for m in mechs)
        big_mech = any(m.startswith("big_glob") for m in mechs)
        surv_mech = {m for m in mechs if ".surv" in m or "presence" in m}
        cells_mech = {m for m in mechs if ".cells" in m}
        if ("small_glob" in att) != small_mech:
            if "small_glob" in att:
                n_fire_noflip += 1
                print(f"  over-fire k={k} v={v}: small attached, "
                      f"not flipped")
            else:
                n_flip_nofire += 1
                print(f"  UNDER-FIRE k={k} v={v}: small flipped, "
                      f"NOT attached  <-- would be a K2 miss")
        if not big_mech and "big_glob" not in att:
            pass
        surv_att = {m for m in att if ".surv" in m or "presence" in m}
        if surv_mech - surv_att:
            n_surv_under += 1
            print(f"  surv UNDER k={k} v={v}: {surv_mech - surv_att}")
        # per-only interval census: intervals whose mech has surv but
        # no glob (from the JSON mechs)
for k in range(1, 31):
    for j in R["nets"][str(k)]["jumps"]:
        m = j["mech"]
        if any(".surv" in x for x in m) and \
           not any("glob" in x for x in m):
            peronly.append((k, j["interval"]))

print(f"\nwalls checked={tot}")
print(f"small over-fire={n_fire_noflip}  small UNDER-fire="
      f"{n_flip_nofire}")
print(f"surv under-attachment={n_surv_under}")
print(f"per-only intervals (surv mech, no glob): {len(peronly)}")
for p in peronly:
    print("   ", p)
