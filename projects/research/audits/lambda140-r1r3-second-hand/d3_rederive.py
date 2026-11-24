#!/usr/bin/env python3
"""λ140 (unit 156) — SECOND-HAND duty-3/duty-5 spot re-derivations.

Independent exact-Fraction re-derivation of the λ97 R1+R3 landing's
recorded evidence (battery-r1r3-cohort-results.json) for:
  - 3 of the 32 §4.4 sliver nets (205, 656, 9989): LCG replay, par_key
    cross-check, pre/post pieces+terms byte-identity, no lost line keys,
    new-wall tuples, >=2 misroute witnesses (pre-routed != MY OWN true
    f), TRUE-kink proof by my own exact second-difference probes, and
    the grid-blindness arithmetic (own-box step-1/2 grid 0 fails
    pre-repair + the grid-free slab between wall and next lattice line).
  - 3 corrupt-list nets (17, 50, 129): replay + post key == recorded,
    pre key == stored, pre own-box grid fails == the sweep's record.
  - 3 skip-list nets (114, 180, 285): replay + post build OK with key
    == recorded, pre build raises (the 140-skip face).

INDEPENDENCE: LCG replay, par_key/emission sha, truth evaluation
(my_f — a from-scratch ReLU evaluation, NOT rp.forward), line_norm,
second-difference probes, and grid-blindness arithmetic are implemented
here from the prereg text + battery_r1r3.py's pinned census_net
construction only. The machinery modules are used ONLY through their
registered entry points (build / route_eval) — they are the object
under verification. my_f is cross-validated against the registered
net_eval (rp.forward) at every probe point (must be EXACTLY equal —
any float or divergence is a kill).

All arithmetic: Fractions. No floats anywhere in a decision path.
"""
import importlib.util, json, hashlib, os, sys, time, math
from fractions import Fraction as F

REPO = "/Users/yannikheizmann/github/research"
HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

# current (repaired) registered machinery + the committed pre-repair dump
# (audits/scratch-l97/reps_pre_l97.py — pre-verified by λ140 first-hand:
# byte-equal to `git show 3721a37:...reps.py` modulo the single HERE line)
reps = _load("reps_l140", REPO + "/experiments/exp-018-exact-rep-efficiency/reps.py")
reps_pre = _load("reps_pre_l140", REPO + "/audits/scratch-l97/reps_pre_l97.py")

KEYS = json.load(open(REPO + "/experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json"))
COH = json.load(open(REPO + "/experiments/exp-018-exact-rep-efficiency/"
                     "battery-r1r3-cohort-results.json"))
SWEEP = json.load(open(REPO + "/audits/scratch-l92/integrity-sweep-results.json"))

def sha(obj):
    # fg_p1b l.63-65 VERBATIM (verified first-hand against the source)
    s = json.dumps(obj, sort_keys=True, default=str)
    return hashlib.sha256(s.encode()).hexdigest()

def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x

def replay_net(n):
    """λ140's OWN replay, pinned to battery_r1r3.py census_net:
    seed 20261120; 14 draws/net; order W1(2x2), b1(2), W2(2x2), b2(2),
    outw(2); value F(next%5-2); Net([2,2,2,1], [(W1,b1),(W2,b2),([outw],[0]))."""
    g = lcg(20261120)
    def v(): return F(next(g) % 5 - 2)
    for _ in range(n - 1):
        for _ in range(14):
            next(g)
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    net = reps.rp.Net([2, 2, 2, 1],
                      [(W1, b1), (W2, b2), ([outw], [F(0)])])
    pk = sha([[[str(x) for x in r] for r in W1], [str(x) for x in b1],
              [[str(x) for x in r] for r in W2], [str(x) for x in b2],
              [str(x) for x in outw]])
    params = (W1, b1, W2, b2, outw)
    return params, net, pk

def my_f(params, x):
    """λ140's OWN exact truth evaluation of the registered ReLU net."""
    W1, b1, W2, b2, outw = params
    u1 = [sum(W1[i][j] * x[j] for j in range(2)) + b1[i] for i in range(2)]
    a1 = [u if u > 0 else F(0) for u in u1]
    u2 = [sum(W2[i][j] * a1[j] for j in range(2)) + b2[i] for i in range(2)]
    a2 = [u if u > 0 else F(0) for u in u2]
    return sum(outw[i] * a2[i] for i in range(2))

def my_ln(a1, a2, c):
    """§2.3 line_norm + the dated (0,0) addendum — λ140's own."""
    if a1 == 0 and a2 == 0:
        return None
    g = a1 if a1 != 0 else a2
    return (a1 / g, a2 / g, c / g)

def own_grid(params, net, route_eval, rep, M):
    """Own-box step-1/2 grid, the frozen sweep/battery convention
    (incl. the int() truncation of reps.grid_check), truth = my_f."""
    lo, hi, step = F(-M), F(M), F(1, 2)
    n = int((hi - lo) / step)
    fails = []
    for i in range(n + 1):
        for j in range(n + 1):
            x = (lo + i * step, lo + j * step)
            got = route_eval(net, rep, x)
            want = my_f(params, x)
            if got is None or got != want:
                fails.append((x, got, want))
    return fails

FAILS = []   # (net, tag, detail) divergences — printed at the end

def check(net, tag, cond, detail):
    if not cond:
        FAILS.append((net, tag, detail))
        print(f"  DIVERGENT[{tag}] n={net}: {detail}", flush=True)
    return cond

# ----------------------------------------------------------------------
SLIVER = [205, 656, 9989]
CORRUPT = [17, 50, 129]
SKIP = [114, 180, 285]
sl_by_n = {r["n"]: r for r in COH["sliver_corrupt"]}
gc_by_n = {r["n"]: r for r in COH["gcorrupt"]}
g140_by_n = {r["n"]: r for r in COH["g140"]}
sweep_corrupt_by_n = {r["n"]: r for r in SWEEP["corrupt"]}

report = {"sliver": {}, "corrupt": {}, "skip": {}}

for n in SLIVER:
    print(f"=== SLIVER n={n} ===", flush=True)
    rec = sl_by_n[n]
    ev = rec["evidence"]
    params, net, pk = replay_net(n)
    check(n, "par_key", KEYS[n - 1]["n"] == n and KEYS[n - 1]["par"] == pk,
          f"par_key mismatch (production-path abort)")
    if KEYS[n - 1]["par"] != pk:
        continue
    # ---- post-repair build (current machinery)
    rep = reps.build(net)
    fk = sha(rep["region"])
    check(n, "post_func", fk == rec["func"],
          f"post func {fk[:16]}... != recorded {rec['func'][:16]}...")
    check(n, "post_pieces", rep["region"]["pieces"] == rec["pieces"],
          f"post pieces {rep['region']['pieces']} != {rec['pieces']}")
    check(n, "post_W", len(rep["region"]["walls"]) == rec["W"],
          f"post W {len(rep['region']['walls'])} != {rec['W']}")
    # ---- pre-repair build (committed dump == 3721a37)
    rep_pre = reps_pre.build(net)
    fk_pre = sha(rep_pre["region"])
    check(n, "pre_func", fk_pre == rec["stored"] == ev["pre_func"],
          f"pre func {fk_pre[:16]}... vs stored {rec['stored'][:16]}... "
          f"vs recorded pre_func {ev['pre_func'][:16]}...")
    # ---- D5: pieces AND terms byte-identical pre/post, no lost lines
    pp, pq = rep_pre["region"]["pieces"], rep["region"]["pieces"]
    check(n, "pieces_identical",
          pp == pq == ev["pre_pieces"] == ev["post_pieces"],
          f"pieces pre {pp} post {pq}")
    check(n, "terms_identical",
          rep_pre["region"]["terms"] == rep["region"]["terms"]
          and ev["terms_identical"],
          "terms differ pre/post")
    pre_keys = {my_ln(w[0], w[1], w[2]) for w in rep_pre["region"]["walls"]}
    pre_keys.discard(None)
    post_keys = {my_ln(w[0], w[1], w[2]) for w in rep["region"]["walls"]}
    post_keys.discard(None)
    lost = pre_keys - post_keys
    check(n, "lost_keys", not lost and ev["lost_keys"] == [],
          f"lost line keys {lost}")
    new_tuples = [w for w in rep["region"]["walls"]
                  if my_ln(w[0], w[1], w[2]) not in pre_keys
                  and not (w[0] == 0 and w[1] == 0)]
    rec_new = [tuple(F(t) for t in w) for w in ev["new_walls"]]
    check(n, "new_walls", sorted(new_tuples) == sorted(rec_new),
          f"new walls {new_tuples} != recorded {rec_new}")
    # ---- witnesses (>=2 unique, pre-routed != MY true)
    seen_x = set()
    uniq_wit = []
    for w in ev["misroute_witnesses"]:
        x = (F(w["x"][0]), F(w["x"][1]))
        if x in seen_x:
            continue
        seen_x.add(x)
        uniq_wit.append((x, F(w["pre_routed"]), F(w["true"])))
    check(n, "witness_count", len(uniq_wit) >= 2,
          f"only {len(uniq_wit)} unique misroute witnesses (<2)")
    for (x, pre_routed, true_rec) in uniq_wit:
        truth = my_f(params, x)
        reg_truth = reps.net_eval(net, x)      # cross-validation of my_f
        check(n, "myf_vs_rp", truth == reg_truth,
              f"my_f {truth} != rp.forward {reg_truth} at {x}")
        check(n, "true_recorded", truth == true_rec,
              f"my true {truth} != recorded true {true_rec} at {x}")
        got_pre = reps_pre.route_eval(net, rep_pre, x)
        check(n, "pre_routed", got_pre == pre_routed,
              f"pre route_eval {got_pre} != recorded {pre_routed} at {x}")
        check(n, "misroute", got_pre is not None and got_pre != truth,
              f"witness {x} does NOT misroute pre-repair "
              f"({got_pre} vs {truth})")
        got_post = reps.route_eval(net, rep, x)
        check(n, "post_routes_true", got_post == truth,
              f"post routes {got_post} != true {truth} at {x}")
    # ---- TRUE-kink proof: my own exact second-difference probes
    kink_results = []
    for wall in rec_new:
        a1, a2, c = wall
        # base points: projections of the first two unique witnesses
        bases = []
        for (x, _, _) in uniq_wit[:2]:
            s = a1 * x[0] + a2 * x[1] + c
            den = a1 * a1 + a2 * a2
            bases.append((x[0] - s * a1 / den, x[1] - s * a2 / den, x, s))
        fired = 0
        for (px, py, wit, s_w) in bases:
            # offset vector u = witness - base (normal direction)
            u = (wit[0] - px, wit[1] - py)
            scale = F(1)
            ok_window = False
            for _ in range(10):
                uu = (u[0] * scale, u[1] * scale)
                f_m1 = my_f(params, (px - uu[0], py - uu[1]))
                f_p1 = my_f(params, (px + uu[0], py + uu[1]))
                f_m2 = my_f(params, (px - 2 * uu[0], py - 2 * uu[1]))
                f_p2 = my_f(params, (px + 2 * uu[0], py + 2 * uu[1]))
                f_0 = my_f(params, (px, py))
                if (f_m2 + f_0 - 2 * f_m1 == 0) and (f_p2 + f_0 - 2 * f_p1 == 0):
                    ok_window = True
                    break
                scale = scale / 2
            if not ok_window:
                check(n, "kink_window",
                      False,
                      f"wall {wall}: no affine one-sided window at base "
                      f"({px},{py})")
                continue
            d2 = f_m1 + f_p1 - 2 * f_0
            if d2 != 0:
                fired += 1
                kink_results.append(
                    {"wall": [str(t) for t in wall],
                     "base": [str(px), str(py)],
                     "scale": str(scale), "D2": str(d2)})
            else:
                check(n, "kink_D2", False,
                      f"wall {wall}: D2 == 0 at base ({px},{py}) — "
                      f"NOT a kink (refutes the §4.4 record)")
        check(n, "kink_fires", fired >= 2,
              f"wall {wall}: kink second-difference fired at only "
              f"{fired} base point(s) (<2)")
    # ---- grid-blindness
    M = reps.tropics.certified_box(net)[1]
    pre_fails = own_grid(params, net, reps_pre.route_eval, rep_pre, M)
    post_fails = own_grid(params, net, reps.route_eval, rep, M)
    check(n, "pre_grid_blind", len(pre_fails) == 0,
          f"pre-repair own-box grid has {len(pre_fails)} fails — "
          f"NOT grid-blind (contradicts the sweep's clean record)")
    check(n, "post_grid_clean", len(post_fails) == 0,
          f"post-repair own-box grid has {len(post_fails)} fails")
    # slab arithmetic: s at grid points lives in the lattice
    #   L = { a1*i/2 + a2*j/2 + c };  generator g = gcd(a1/2, a2/2) > 0;
    # the open slab 0 < s < g contains NO grid point. The witnesses sit
    # at 0 < s_w < g  => the recorded misroute strip (between the new
    # wall and the next lattice-parallel line) is grid-free.
    slabs = []
    for wall in rec_new:
        a1, a2, c = wall
        q1, q2 = a1 / 2, a2 / 2
        num = math.gcd((q1.numerator * q2.denominator),
                       (q2.numerator * q1.denominator))
        den = q1.denominator * q2.denominator
        g = F(num, den) if num else None
        if g is None or g == 0:
            g = abs(q1) if q1 != 0 else abs(q2)
        for (x, _, _) in uniq_wit:
            s_w = a1 * x[0] + a2 * x[1] + c
            if 0 < abs(s_w):
                check(n, "slab_membership", abs(s_w) < g,
                      f"witness {x} s={s_w} NOT inside grid-free slab "
                      f"(0, {g}) of wall {wall}")
        # fine exact scan along the ray base->witness: strip extent
        (px, py, wit, s_w) = bases[0]
        t_end = g / abs(s_w)
        strip_max = None
        for k in range(1, 481):
            t = t_end * k / 480
            xx = px + t * (wit[0] - px)
            yy = py + t * (wit[1] - py)
            if not (-M <= xx <= M and -M <= yy <= M):
                break
            got = reps_pre.route_eval(net, rep_pre, (xx, yy))
            if got is None or got != my_f(params, (xx, yy)):
                strip_max = t * abs(s_w)
        slabs.append({"wall": [str(t) for t in wall],
                      "lattice_step": str(g),
                      "witness_s": [str(a1 * x[0] + a2 * x[1] + c)
                                    for (x, _, _) in uniq_wit],
                      "strip_extent_s": (str(strip_max)
                                         if strip_max is not None else None)})
    report["sliver"][n] = {
        "M": str(M), "func": fk, "pre_func": fk_pre,
        "pieces": rep["region"]["pieces"],
        "unique_witnesses": len(uniq_wit),
        "kink_probes": kink_results, "slabs": slabs,
        "pre_grid_fails": len(pre_fails),
        "post_grid_fails": len(post_fails)}

for n in CORRUPT:
    print(f"=== CORRUPT n={n} ===", flush=True)
    rec = gc_by_n[n]
    sw = sweep_corrupt_by_n[n]
    params, net, pk = replay_net(n)
    check(n, "par_key", KEYS[n - 1]["n"] == n and KEYS[n - 1]["par"] == pk,
          "par_key mismatch")
    if KEYS[n - 1]["par"] != pk:
        continue
    rep = reps.build(net)
    fk = sha(rep["region"])
    check(n, "post_func", fk == rec["func"],
          f"post func {fk[:16]}... != recorded {rec['func'][:16]}...")
    check(n, "key_changed", fk != rec["stored"],
          "post func EQUALS stored corrupt key")
    M = reps.tropics.certified_box(net)[1]
    post_fails = own_grid(params, net, reps.route_eval, rep, M)
    check(n, "post_grid_clean", len(post_fails) == 0,
          f"post own-box grid {len(post_fails)} fails")
    rep_pre = reps_pre.build(net)
    fk_pre = sha(rep_pre["region"])
    check(n, "pre_func_stored", fk_pre == rec["stored"] == KEYS[n - 1]["func"],
          f"pre func {fk_pre[:16]}... != stored {rec['stored'][:16]}...")
    pre_fails = own_grid(params, net, reps_pre.route_eval, rep_pre, M)
    check(n, "sweep_crossval", len(pre_fails) == sw["n_fails"],
          f"pre own-box grid {len(pre_fails)} != sweep record "
          f"{sw['n_fails']} (M {M} vs sweep {sw['M']})")
    check(n, "sweep_M", str(M) == sw["M"], f"M {M} != sweep {sw['M']}")
    report["corrupt"][n] = {"M": str(M), "func": fk, "pre_func": fk_pre,
                            "pre_grid_fails": len(pre_fails),
                            "sweep_n_fails": sw["n_fails"]}

for n in SKIP:
    print(f"=== SKIP n={n} ===", flush=True)
    rec = g140_by_n[n]
    params, net, pk = replay_net(n)
    check(n, "par_key", KEYS[n - 1]["n"] == n and KEYS[n - 1]["par"] == pk,
          "par_key mismatch")
    if KEYS[n - 1]["par"] != pk:
        continue
    check(n, "stored_null", KEYS[n - 1]["func"] is None,
          "stored func not null for a 140-skip net")
    rep = reps.build(net)      # must not raise
    fk = sha(rep["region"])
    check(n, "post_func", fk == rec["func"],
          f"post func {fk[:16]}... != recorded {rec['func'][:16]}...")
    check(n, "post_pieces", rep["region"]["pieces"] == rec["pieces"],
          f"pieces {rep['region']['pieces']} != recorded {rec['pieces']}")
    try:
        reps_pre.build(net)
        check(n, "pre_raises", False,
              "pre-repair build did NOT raise for a stored skip net")
        pre_err = None
    except Exception as e:
        pre_err = f"{type(e).__name__}: {e}"
        print(f"  n={n} pre-repair raises: {pre_err}", flush=True)
    report["skip"][n] = {"func": fk, "pre_raise": pre_err,
                         "pieces": rep["region"]["pieces"]}

report["seconds"] = time.time() - T0
report["n_divergences"] = len(FAILS)
out = os.path.join(HERE, "d3-rederivation-results.json")
with open(out, "w") as fh:
    json.dump(report, fh, indent=1, default=str)
print(f"\n{'='*60}")
if FAILS:
    print(f"DIVERGENCES: {len(FAILS)} (F2 — do NOT adjudicate; report)")
    for (n, tag, d) in FAILS:
        print(f"  n={n} [{tag}]: {d}")
    sys.exit(1)
print(f"ALL SPOT RE-DERIVATIONS CONFIRM λ97's RECORD (0 divergences); "
      f"{round(report['seconds'])}s -> {out}")
