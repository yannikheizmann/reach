#!/usr/bin/env python3
"""battery_r1r3.py — the §4 RED/GREEN battery for the R1+R3 repair of
reps.build (REPAIR-PREREG-R1R3.md, FROZEN; executor: λ97).

Implements EXACTLY the §4.1 RED table and §4.2 GREEN table (production-
path battery law: census nets by LCG replay seed 20261120 + par_key
cross-check vs keys-fg-p1b.json, abort on mismatch; the census's OWN
emission path reps.build(net)["region"] -> json.dumps(sort_keys=True,
default=str) -> sha256, fg_p1b l.63-65/l.92-94 verbatim; the registered
entry points reps.grid_check / reps.route_eval / reps.net_eval) plus
the staged-prompt dated addendum case U0 (udeep cohort net 0, seed
20261121, [2,3,3,1] zero-bias: the (0,0,0) wall tuple — dedup pass
must not raise, region must be unchanged).

Usage:
  python3 battery_r1r3.py <case>          # m1 m1b n113 n175 n2193
                                          # n968 n5287 u0 prod all
  python3 battery_r1r3.py cohort --cohort # the ONE heavy serial pass
                                          # (G-140 + G-CORRUPT + G-NOREG)

Mode detection is first-hand: the repaired machinery carries
WallCompletenessError; the pre-repair machinery does not.

ERRATUM (recorded in the landing audit, first-hand): the prereg's RED
table pins "grid on OWN certified box, step 1/2 -> exactly 21 fails"
(n968) and "grid fails exactly 120" (n5287), but the frozen sweep
convention (own certified box, step 1/2 — integrity-sweep-results.json,
orchestrator-verified) records 78 and 45 for those nets, and the pinned
21/120 numbers reproduce EXACTLY on the FIXED (-4, 4, 1/2) grid (the
LCG-λ92 probe convention, witnesses incl. (3/2,-3/2) and (-4,-4) lie in
it). The battery therefore asserts BOTH: the pinned numbers on the
fixed grid AND the own-box counts equal to the sweep's records (the
cross-validation §2.4 pins). GREEN side asserts 0 fails on the OWN
certified box (the pinned battery grid per §2.4).
"""
import importlib.util, json, hashlib, os, sys, time
import subprocess
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(HERE, "..", ".."))

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod

t0 = time.time()
fd27 = _load("fd27", os.path.join(
    R, "experiments/exp-027-reduced-wall-dags/run_fd27.py"))
rp, reps = fd27.rp, fd27.reps
tropics = _load("tropics", os.path.join(
    R, "experiments/exp-017-tropical-sizes-probe/tropics.py"))
POST = hasattr(reps, "WallCompletenessError")
MODE = "repaired" if POST else "pre-repair"

def sha(obj):
    return hashlib.sha256(
        json.dumps(obj, sort_keys=True, default=str).encode()).hexdigest()

def _local_ln(a1, a2, c):
    """§2.3 line_norm + the (0,0) degenerate guard (dated addendum).
    Battery-local fallback for the pre-repair run only."""
    if a1 == 0 and a2 == 0:
        return None
    g = a1 if a1 != 0 else a2
    return (a1 / g, a2 / g, c / g)

LN = reps.line_norm if POST else _local_ln

def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x

# ---- pinned constants (prereg §4 tables; udeep/M1b/emission pins
# derived first-hand pre-repair, audits/scratch-l97/pin_derivation.py) --
KEYS = json.load(open(os.path.join(
    R, "experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json")))
SWEEP = json.load(open(os.path.join(
    R, "audits/scratch-l92/integrity-sweep-results.json")))
PIN = {
    "n113_par": "4799637e56ee279aaad7afb985d45aac0a9515e9b481b1512a9580ea29063254",
    "n175_par": "2c4e859d6ef68b88030e6973831377d11a80fa0849758de2880ba82ed924dbcb",
    "n2193_par": "0cb0cd5f77a6577249098a5ecee83edc278aa2dd23d44a2d1897e17974e66b0e",
    "n968_par": "0d4aeedc92225dd7c31be95b66bdfb6cd29ce0043bf59cc3a62869281223c219",
    "n968_func": "560f1b67f916",
    "n5287_par": "e9ed1d78ce352de118716aeb3f1ba7bc7d887453e71feb239acaeccebf4d23cf",
    "n5287_func": "ac8ea7d4a20b",
    "n968_fixed_fails": 21, "n968_ownbox_fails": 78,
    "n5287_fixed_fails": 120, "n5287_ownbox_fails": 45,
    "m1b_func_pre": "9fe952729e01a0e41e2f0e8f3a06a37d70ea8d8874a9059b3d189d9d028628d7",
    "u0_func_pre": "394538939c3e4ec359333dfbf979c3299a7b30c9d9b14f96b9ed9b5005fcbe9e",
    "u0_W": 4, "u0_pieces": 3,
    "skip_first8": [113, 114, 175, 180, 285, 416, 565, 618],
}

CASE = None
_FAIL = []

def expect(cond, detail):
    """Pin check: on deviation print FAIL and exit nonzero."""
    if not cond:
        print(f"CASE {CASE}: FAIL {detail}")
        sys.exit(1)

def ok(detail):
    tag = "GREEN" if POST else "RED-CONFIRMED"
    print(f"CASE {CASE}: {tag} {detail}")

def census_net(n):
    """LCG replay of the FG-P1b census stream (seed 20261120, draw order
    W1,b1,W2,b2,outw; values F(next%5-2)) + par_key cross-check."""
    g = lcg(20261120)
    def v(): return F(next(g) % 5 - 2)
    for _ in range(n - 1):
        for _ in range(14):
            next(g)
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    net = rp.Net([2, 2, 2, 1], [(W1, b1), (W2, b2), ([outw], [F(0)])])
    pk = sha([[[str(x) for x in r] for r in W1], [str(x) for x in b1],
              [[str(x) for x in r] for r in W2], [str(x) for x in b2],
              [str(x) for x in outw]])
    row = KEYS[n - 1]
    expect(row["n"] == n and row["par"] == pk,
           f"par_key mismatch at n={n} (production-path rule: abort)")
    return net, row

def udeep_net(idx):
    """The udeep cohort (unbiased [2,3,3,1], seed 20261121, ZERO biases,
    draw order W1 (3x2), W2 (3x3), outw (3) — the pinned stream of
    audits/scratch-udeep-sheaf/unbiased_deep_cohort_probe.py)."""
    g = lcg(20261121)
    def v(): return F(next(g) % 5 - 2)
    for _ in range(idx):
        for _ in range(6 + 9 + 3):
            next(g)
    W1 = [[v(), v()], [v(), v()], [v(), v()]]
    b1 = [F(0)] * 3
    W2 = [[v(), v(), v()], [v(), v(), v()], [v(), v(), v()]]
    b2 = [F(0)] * 3
    outw = [v(), v(), v()]
    return rp.Net([2, 3, 3, 1], [(W1, b1), (W2, b2), ([outw], [F(0)])])

def m1_net(outw):
    W1 = [[F(1), F(0)], [F(0), F(1)]]
    b1 = [F(0), F(0)]
    W2 = [[F(1), F(-1)], [F(1), F(1)]]
    b2 = [F(1), F(-1)]
    return rp.Net([2, 2, 2, 1],
                  [(W1, b1), (W2, b2), ([[F(x) for x in outw]], [F(0)])])

def own_box_grid(net, rep):
    _, M = tropics.certified_box(net)
    return M, reps.grid_check(net, rep, F(-M), F(M), F(1, 2))

def wall_keys(walls):
    return {LN(w[0], w[1], w[2]) for w in walls}

def try_build(net):
    try:
        return reps.build(net), None
    except Exception as e:
        return None, f"{type(e).__name__}: {e}"

# ---------------- seconds-scale witness cases --------------------------

def case_m1():
    global CASE; CASE = "R-M1" if not POST else "G-M1"
    net = m1_net((1, -1))
    rep, err = try_build(net)
    if not POST:
        expect(err is not None and err == "AssertionError: f_B 7 != pieces 8",
               f"expected AssertionError 'f_B 7 != pieces 8', got {err!r}")
        ok("build raises AssertionError: f_B 7 != pieces 8 (pinned)")
    else:
        expect(err is None, f"expected build OK, got {err!r}")
        pieces = rep["region"]["pieces"]
        expect(pieces == 7, f"expected pieces == f_B == 7, got {pieces}")
        fails = reps.grid_check(net, rep, F(-4), F(4), F(1, 2))
        expect(len(fails) == 0, f"expected 0 grid fails, got {len(fails)}")
        fk = sha(rep["region"])
        expect(len(fk) == 64, "emission sha did not compute")
        ok(f"build OK; pieces == f_B == 7 (regime-B pair merged, excess "
           f"gone); grid_check(-4,4,1/2) -> 0 fails; emission sha "
           f"{fk[:12]}... computes (non-null func_key)")

def case_m1b():
    global CASE; CASE = "R-M1b" if not POST else "G-M1b"
    net = m1_net((1, 1))
    rep, err = try_build(net)
    expect(err is None, f"expected build OK, got {err!r}")
    walls = rep["region"]["walls"]
    pieces = rep["region"]["pieces"]
    keys = wall_keys(walls)
    kline = LN(F(0), F(1), F(-1))
    xw = (F(-2), F(1, 2))
    xc = (F(-2), F(3, 2))
    if not POST:
        expect(len(walls) == 5, f"expected W == 5, got {len(walls)}")
        expect(pieces == 7, f"expected pieces == 7, got {pieces}")
        expect(kline not in keys, "line_norm key (0,1,-1) unexpectedly in walls")
        fk = sha(rep["region"])
        expect(fk == PIN["m1b_func_pre"],
               f"pre-repair emission sha drifted: {fk}")
        fails = reps.grid_check(net, rep, F(-4), F(4), F(1, 2))
        expect(len(fails) == 13,
               f"expected exactly 13/289 grid fails, got {len(fails)}")
        rtd = reps.route_eval(net, rep, xw)
        tru = reps.net_eval(net, xw)
        expect(rtd == F(-1, 2) and tru == F(1, 2),
               f"witness {xw}: routed {rtd}, true {tru}")
        rc = reps.route_eval(net, rep, xc)
        tc = reps.net_eval(net, xc)
        expect(rc == F(1, 2) == tc,
               f"control {xc}: routed {rc}, true {tc}")
        ok(f"build OK, W=5, pieces 7 == f_B 7; line_norm key (0,1,-1) "
           f"(x2=1) NOT in walls; grid_check(-4,4,1/2) -> 13/289 fails; "
           f"route_eval((-2,1/2)) = -1/2 != net_eval = 1/2; control "
           f"route_eval((-2,3/2)) = 1/2 = true (already correct)")
    else:
        expect(pieces == 7, f"expected pieces 7 == f_B 7, got {pieces}")
        expect(kline in keys,
               "wall set does NOT contain the line_norm key (0,1,-1)")
        fails = reps.grid_check(net, rep, F(-4), F(4), F(1, 2))
        expect(len(fails) == 0, f"expected 0/289 grid fails, got {len(fails)}")
        rtd = reps.route_eval(net, rep, xw)
        tru = reps.net_eval(net, xw)
        expect(rtd == F(1, 2) and rtd == tru,
               f"witness {xw}: routed {rtd}, true {tru}")
        rc = reps.route_eval(net, rep, xc)
        expect(rc == F(1, 2), f"control {xc}: routed {rc}")
        fk = sha(rep["region"])
        ok(f"build OK; pieces 7 == f_B 7; wall set CONTAINS line_norm "
           f"key (0,1,-1) (x2=1, the W-stratum wall via the class rule); "
           f"grid -> 0/289 fails; route_eval((-2,1/2)) = 1/2 = net_eval; "
           f"control (-2,3/2) still 1/2; emission sha {fk[:12]}...")

def case_n113():
    _census_skip_case("n113", 113, PIN["n113_par"], "f_B 5 != pieces 6", 5)

def case_n175():
    _census_skip_case("n175", 175, PIN["n175_par"], "f_B 3 != pieces 4", 3)

def case_n2193():
    _census_skip_case("n2193", 2193, PIN["n2193_par"], "f_B 3 != pieces 4", 3)

def _census_skip_case(tag, n, par_pin, raise_pin, pieces_pin):
    global CASE; CASE = f"R-{tag}" if not POST else f"G-{tag}"
    net, row = census_net(n)
    expect(row["par"] == par_pin, f"par_key != prereg pin for {tag}")
    rep, err = try_build(net)
    if not POST:
        expect(err is not None and err == f"AssertionError: {raise_pin}",
               f"expected AssertionError '{raise_pin}', got {err!r}")
        ok(f"LCG replay + par_key cross-check OK; build raises "
           f"AssertionError: {raise_pin} (pinned)")
    else:
        expect(err is None, f"expected build OK, got {err!r}")
        pieces = rep["region"]["pieces"]
        expect(pieces == pieces_pin,
               f"expected pieces == f_B == {pieces_pin}, got {pieces}")
        M, fails = own_box_grid(net, rep)
        expect(len(fails) == 0,
               f"expected 0 grid fails on own certified box, got {len(fails)}")
        fk = sha(rep["region"])
        expect(row["func"] is None and fk is not None,
               "expected non-null func key emitted (census row was null)")
        ok(f"build OK; pieces == f_B == {pieces_pin}; grid on own "
           f"certified box (M={M}) step 1/2 -> 0 fails; non-null func "
           f"key {fk[:12]}... emitted")

def case_n968():
    global CASE; CASE = "R-n968" if not POST else "G-n968"
    net, row = census_net(968)
    expect(row["par"] == PIN["n968_par"], "par_key != prereg pin for n968")
    expect(row["func"].startswith(PIN["n968_func"]),
           f"stored func key prefix mismatch: {row['func'][:12]}")
    rep, err = try_build(net)
    expect(err is None, f"expected build OK (silent face), got {err!r}")
    walls = rep["region"]["walls"]
    keys = wall_keys(walls)
    xw = (F(3, 2), F(-3, 2))
    rtd = reps.route_eval(net, rep, xw)
    tru = reps.net_eval(net, xw)
    if not POST:
        expect(rtd == 2 and tru == -1,
               f"witness {xw}: routed {rtd}, true {tru}")
    else:
        expect(rtd == tru == -1,
               f"witness {xw}: expected exact routing (routed == true == "
               f"-1), got routed {rtd}, true {tru}")
    sweep_rec = {r["n"]: r for r in SWEEP["corrupt"]}[968]
    if not POST:
        expect(len(walls) == 5, f"expected W == 5, got {len(walls)}")
        fixed = reps.grid_check(net, rep, F(-4), F(4), F(1, 2))
        expect(len(fixed) == PIN["n968_fixed_fails"],
               f"expected {PIN['n968_fixed_fails']} fails on the fixed "
               f"(-4,4,1/2) grid (prereg pin), got {len(fixed)}")
        M, own = own_box_grid(net, rep)
        expect(len(own) == PIN["n968_ownbox_fails"] == sweep_rec["n_fails"],
               f"own-box fails {len(own)} != pinned sweep record "
               f"{sweep_rec['n_fails']}")
        ok(f"build OK (silent face; stored func {PIN['n968_func']}...); "
           f"fixed (-4,4,1/2) grid -> exactly 21 fails (prereg pin); "
           f"own certified box (M={M}) step 1/2 -> 78 fails == sweep "
           f"record (battery<->sweep cross-validation); witness "
           f"(3/2,-3/2): routed 2, true -1")
    else:
        kline = LN(F(0), F(2), F(2))     # the missing class line, x2 = -1
        expect(kline in keys,
               "previously missing class line (key (0,1,1)) NOT in walls")
        M, own = own_box_grid(net, rep)
        expect(len(own) == 0,
               f"expected 0 grid fails on own certified box, got {len(own)}")
        fixed = reps.grid_check(net, rep, F(-4), F(4), F(1, 2))
        expect(len(fixed) == 0,
               f"expected 0 fails on fixed grid (inside certified box), "
               f"got {len(fixed)}")
        fk = sha(rep["region"])
        expect(fk != row["func"],
               "emitted func key equals the stored corrupt key")
        ok(f"build OK; 0 grid fails (was 21 fixed-grid / 78 own-box); "
           f"witness (3/2,-3/2) now routes -1 = true (was routed 2 "
           f"pre-repair); previously missing class line now in walls "
           f"(line_norm key (0,1,1), parent (0,1) A!=B class); emitted "
           f"func key {fk[:12]}... != stored {PIN['n968_func']}...")

def case_n5287():
    global CASE; CASE = "R-n5287" if not POST else "G-n5287"
    net, row = census_net(5287)
    expect(row["par"] == PIN["n5287_par"], "par_key != prereg pin for n5287")
    expect(row["func"].startswith(PIN["n5287_func"]),
           f"stored func key prefix mismatch: {row['func'][:12]}")
    rep, err = try_build(net)
    expect(err is None, f"expected build OK, got {err!r}")
    walls = rep["region"]["walls"]
    xw = (F(-4), F(-4))
    rtd = reps.route_eval(net, rep, xw)
    tru = reps.net_eval(net, xw)
    if not POST:
        expect(rtd == 30 and tru == 0,
               f"witness {xw}: routed {rtd}, true {tru}")
    # GREEN: the §4.2 table pins no witness for n5287 (the (−4,−4)
    # witness lies OUTSIDE the certified box M=5/2 — out-of-box
    # routing is outside the registered domain); recorded only.
    sweep_rec = {r["n"]: r for r in SWEEP["corrupt"]}[5287]
    if not POST:
        expect(len(walls) == 0,
               f"expected W == 0 walls, got {len(walls)}")
        fixed = reps.grid_check(net, rep, F(-4), F(4), F(1, 2))
        expect(len(fixed) == PIN["n5287_fixed_fails"],
               f"expected {PIN['n5287_fixed_fails']} fails on the fixed "
               f"(-4,4,1/2) grid (prereg pin), got {len(fixed)}")
        M, own = own_box_grid(net, rep)
        expect(len(own) == PIN["n5287_ownbox_fails"] == sweep_rec["n_fails"],
               f"own-box fails {len(own)} != pinned sweep record "
               f"{sweep_rec['n_fails']}")
        ok(f"build OK with W = 0 walls; fixed (-4,4,1/2) grid -> exactly "
           f"120 fails (prereg pin); own certified box (M={M}) step 1/2 "
           f"-> 45 fails == sweep record; witness (-4,-4): routed 30, "
           f"true 0 (P2a kappa=-1: W1 rows (-2,-2)/(2,2), b1 (-1,1))")
    else:
        kline = LN(F(2), F(2), F(1))     # the (2,2,1)-class u0-line
        expect(len(walls) >= 1,
               "expected W >= 1 with the coincident level-1 line present")
        expect(kline in wall_keys(walls),
               "(2,2,1)-class line_norm key (1,1,1/2) NOT in walls")
        M, own = own_box_grid(net, rep)
        expect(len(own) == 0,
               f"expected 0 grid fails on own certified box, got {len(own)}")
        fk = sha(rep["region"])
        expect(fk != row["func"],
               "emitted func key equals the stored corrupt key")
        ok(f"build OK; 0 grid fails (was 120 fixed-grid / 45 own-box); "
           f"W = {len(walls)} >= 1 with the coincident level-1 line "
           f"present (line_norm key (1,1,1/2), the (2,2,1)-class u0 "
           f"line); emitted func key {fk[:12]}... != stored "
           f"{PIN['n5287_func']}...; out-of-box witness (-4,-4) now "
           f"routes {rtd} (true {tru}, was routed 30 pre-repair; "
           f"outside the certified box, recorded only)")

def case_u0():
    """Dated addendum (staged prompt): the udeep cohort net 0 builds
    with a literal (0,0,0) wall tuple; the dedup pass must not raise
    and the region must be unchanged."""
    global CASE; CASE = "R-U0" if not POST else "G-U0"
    net = udeep_net(0)
    scans_before = (reps.DEDUP_SCANS[0]
                    if hasattr(reps, "DEDUP_SCANS") else None)
    rep, err = try_build(net)
    scans_delta = ((reps.DEDUP_SCANS[0] - scans_before)
                   if scans_before is not None else None)
    expect(err is None, f"expected build OK, got {err!r}")
    walls = rep["region"]["walls"]
    pieces = rep["region"]["pieces"]
    fk = sha(rep["region"])
    deg = (F(0), F(0), F(0))
    expect(deg in walls, "walls do NOT contain the literal (0,0,0) tuple")
    expect(len(walls) == PIN["u0_W"] and pieces == PIN["u0_pieces"],
           f"expected W={PIN['u0_W']} pieces={PIN['u0_pieces']}, "
           f"got W={len(walls)} pieces={pieces}")
    if not POST:
        expect(fk == PIN["u0_func_pre"],
               f"pre-repair U0 emission drifted: {fk}")
        ok(f"build OK; W=4, pieces=3; walls contain the literal (0,0,0) "
           f"degenerate tuple (always-true no-op; routing-benign); "
           f"emission sha {fk[:12]}... (pinned pre-repair)")
    else:
        expect(fk == PIN["u0_func_pre"],
               f"REGION CHANGED: post-repair emission {fk} != pre-repair "
               f"pin {PIN['u0_func_pre']}")
        guard = LN(F(0), F(0), F(0))
        expect(guard is None,
               f"line_norm((0,0,0)) must return None (excluded from the "
               f"key space), got {guard!r}")
        scan_note = (f"this build ran {scans_delta} new-source dedup "
                     f"scan(s) — first-hand: U0 fires no class-rule/"
                     "(b1)-new-source candidates (verified by spy "
                     f"instrumentation in the landing audit), so the "
                     f"addendum's hazard is the conditional one; the "
                     f"guard is line_norm's None return + the "
                     f"skip-degenerate rule in _insert_new_source_wall, "
                     f"exercised on the production path by any net with "
                     f"a degenerate wall AND a firing candidate "
                     f"(tallied in the cohort)"
                     if scans_delta is not None else
                     "dedup_scans=n/a")
        ok(f"build OK; the dedup pass does not raise ({scan_note}); "
           f"region UNCHANGED (emission sha {fk[:12]}... == pre-repair "
           f"pin; (0,0,0) still in stored tuples)")

def case_prod():
    """R-PROD: the integrity sweep IS this case's red reference
    (post-sweep: verify against integrity-sweep-results.json)."""
    global CASE; CASE = "R-PROD"
    expect(len(KEYS) == 10000 and all(
        r["n"] == i + 1 for i, r in enumerate(KEYS)),
        "keys-fg-p1b.json row structure broken")
    skip_ns = sorted(r["n"] for r in KEYS if r["func"] is None)
    expect(len(skip_ns) == 140, f"expected 140 stored null-func rows, "
           f"got {len(skip_ns)}")
    expect(skip_ns[:8] == PIN["skip_first8"],
           f"first skip entries {skip_ns[:8]} != pinned "
           f"{PIN['skip_first8']}")
    expect(SWEEP["par_match"] == 10000, "sweep par_match != 10000")
    expect(SWEEP["func_match"] == 9860, "sweep func_match != 9860")
    expect(SWEEP["n_skips"] == 140, "sweep n_skips != 140")
    expect(SWEEP["n_corrupt"] == 247, "sweep n_corrupt != 247")
    expect(SWEEP["n_clean"] == 9613, "sweep n_clean != 9613")
    corrupt_ns = [rec["n"] for rec in SWEEP["corrupt"]]
    survivors = {r["n"] for r in KEYS if r["func"] is not None}
    expect(len(corrupt_ns) == 247 and len(survivors) == 9860
           and set(corrupt_ns) <= survivors,
           "corrupt list is not a 247-subset of the 9860 survivors")
    tag = "GREEN" if POST else "RED-CONFIRMED"
    print(f"CASE R-PROD: {tag} the landed sweep is this case's red "
          f"reference: LCG replay + reps.build + sha(region) over all "
          f"10,000 nets reproduces the stored 140 null-func rows "
          f"EXACTLY (skip set byte-equal to the null-func rows; first "
          f"entries 113, 114, 175, 180, 285, 416, 565, 618, ...), "
          f"par_match 10000/10000, func_match 9860/9860 on the "
          f"survivors; corrupt 247 / clean 9613 per "
          f"integrity-sweep-results.json (verified here)")

# ---------------- the ONE heavy serial cohort pass ----------------------

_REPS_PRE = [None]

def _load_pre_repair():
    """The red-reference machinery: reps.py at the dated layer's parent
    commit (3721a37 — the machinery of record the stored func keys
    certify), dumped from git (single documented patch: HERE pinned to
    the real exp-018 dir so internal _load paths resolve), imported as
    an isolated module chain. Loaded lazily — only a §4.4 adjudication
    needs it."""
    if _REPS_PRE[0] is not None:
        return _REPS_PRE[0]
    src = subprocess.check_output(
        ["git", "-C", R, "show",
         "3721a37:experiments/exp-018-exact-rep-efficiency/reps.py"]
    ).decode()
    old = "HERE = os.path.dirname(os.path.abspath(__file__))"
    assert old in src
    src = src.replace(
        old, 'HERE = ("/Users/yannikheizmann/github/research/'
              'experiments/exp-018-exact-rep-efficiency")')
    dump = os.path.join(R, "audits", "scratch-l97", "reps_pre_l97.py")
    with open(dump, "w") as fh:
        fh.write(src)
    _REPS_PRE[0] = _load("reps_pre_l97", dump)
    return _REPS_PRE[0]


def _adjudicate_gnoreg_mismatch(net, rep, row):
    """§4.4 pre-registered adjudication (in-process, never a silent
    pass): the mismatch must be a NEW-SOURCE wall whose absence made
    the PRE-REPAIR rep misroute on a sliver thinner than the sweep's
    step-1/2 grid. Proven -> the net moves clean->corrupt (dated
    correction; the repair is right, the grid was blind). Refuted ->
    the repair has a defect (the caller halts)."""
    reps_pre = _load_pre_repair()
    rep_pre = reps_pre.build(net)
    fk_pre = sha(rep_pre["region"])
    pre_keys = {LN(w[0], w[1], w[2])
                for w in rep_pre["region"]["walls"]}
    post_keys = {LN(w[0], w[1], w[2])
                 for w in rep["region"]["walls"]}
    new_tuples = [w for w in rep["region"]["walls"]
                  if LN(w[0], w[1], w[2]) not in pre_keys]
    lost = pre_keys - post_keys
    ev = {"pre_func": fk_pre, "pre_pieces": rep_pre["region"]["pieces"],
          "post_pieces": rep["region"]["pieces"],
          "new_walls": [[str(x) for x in w] for w in new_tuples],
          "lost_keys": [[str(x) for x in k] for k in lost],
          "pieces_identical":
              rep_pre["region"]["pieces"] == rep["region"]["pieces"],
          "terms_identical":
              rep_pre["region"]["terms"] == rep["region"]["terms"],
          "probes": [], "misroute_witnesses": []}
    _, M = tropics.certified_box(net)
    for (a1, a2, c) in new_tuples:
        if a1 == 0 and a2 == 0:
            continue
        pts = []
        if a2 != 0:
            for xx in (F(-M), F(-M) / 2, F(0), F(M) / 2, F(M)):
                yy = (-c - a1 * xx) / a2
                if -M < yy < M:
                    pts.append((xx, yy))
        if a1 != 0:
            for yy in (F(-M), F(-M) / 2, F(0), F(M) / 2, F(M)):
                xx = (-c - a2 * yy) / a1
                if -M < xx < M:
                    pts.append((xx, yy))
        delta = F(1) / (16 * (abs(a1) + abs(a2) + 1))
        for (xx, yy) in pts:
            for sgn in (1, -1):
                x = (xx + sgn * delta * a1, yy + sgn * delta * a2)
                got = reps_pre.route_eval(net, rep_pre, x)
                want = reps_pre.net_eval(net, x)
                ev["probes"].append(
                    {"x": [str(x[0]), str(x[1])],
                     "pre_routed": (str(got) if got is not None else None),
                     "true": str(want)})
                if got is not None and got != want:
                    ev["misroute_witnesses"].append(
                        {"x": [str(x[0]), str(x[1])],
                         "pre_routed": str(got), "true": str(want)})
    ev["proven"] = bool(ev["misroute_witnesses"]) and not lost
    return ev

def _straddle_probes(net, rep):
    """§4.4 pre-registered adjudication probes: exact-Fraction point
    pairs straddling every wall of the emitted region."""
    _, M = tropics.certified_box(net)
    probes = []
    for (a1, a2, c) in rep["region"]["walls"]:
        if a1 == 0 and a2 == 0:
            continue
        pts = []
        if a2 != 0:
            for xx in (F(-M), F(0), F(M)):
                yy = (-c - a1 * xx) / a2
                if -M < yy < M:
                    pts.append((xx, yy))
        if a1 != 0:
            for yy in (F(-M), F(0), F(M)):
                xx = (-c - a2 * yy) / a1
                if -M < xx < M:
                    pts.append((xx, yy))
        delta = F(1) / (8 * (abs(a1) + abs(a2) + 1))
        for (xx, yy) in pts[:3]:
            pm = (xx - delta * a1, yy - delta * a2)
            pp = (xx + delta * a1, yy + delta * a2)
            probes.append({
                "wall": [str(a1), str(a2), str(c)],
                "on_line": [str(xx), str(yy)],
                "minus": {"x": [str(pm[0]), str(pm[1])],
                          "routed": str(reps.route_eval(net, rep, pm)),
                          "true": str(reps.net_eval(net, pm))},
                "plus": {"x": [str(pp[0]), str(pp[1])],
                         "routed": str(reps.route_eval(net, rep, pp)),
                         "true": str(reps.net_eval(net, pp))}})
    return probes

def _halt_artifact(kind, n, net, rep, row, extra):
    art = os.path.join(HERE, "battery-r1r3-cohort-HALT.json")
    with open(art, "w") as fh:
        json.dump({
            "kind": kind, "n": n,
            "net_params": [[[str(x) for x in r] for r in net.layers[0][0]],
                           [str(x) for x in net.layers[0][1]],
                           [[str(x) for x in r] for r in net.layers[1][0]],
                           [str(x) for x in net.layers[1][1]],
                           [str(x) for x in net.layers[2][0][0]]],
            "stored_func": row["func"], "detail": extra,
            "emitted_region": (rep["region"] if rep is not None else None),
            "straddle_probes": (_straddle_probes(net, rep)
                                if rep is not None else None),
        }, fh, indent=1, default=str)
    print(f"CASE {CASE}: HALT {kind} at n={n}: {extra} -> {art}")
    print(f"COHORT: HALTED (pre-registered §4.4 adjudication rule; "
          f"never a silent pass)")
    sys.exit(1)

def case_cohort():
    global CASE; CASE = "G-COHORT"
    if not POST:
        print(f"CASE {CASE}: STAGED (pre-repair machinery) — the cohort "
              f"tier is the GREEN side; run after the dated layer lands")
        return
    skip_ns = {r["n"] for r in KEYS if r["func"] is None}
    corrupt_ns = {rec["n"] for rec in SWEEP["corrupt"]}
    assert len(skip_ns) == 140 and len(corrupt_ns) == 247
    g = lcg(20261120)
    def v(): return F(next(g) % 5 - 2)
    res = {"mode": "repaired", "g140": [], "gcorrupt": [],
           "sliver_corrupt": [], "gnoreg_matched": 0,
           "degenerate_wall_nets": 0,
           "degenerate_and_scanned": 0, "seconds": None}
    n_140 = n_cor = 0
    tc = time.time()
    for n in range(1, 10001):
        W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
        W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
        outw = [v(), v()]
        net = rp.Net([2, 2, 2, 1], [(W1, b1), (W2, b2), ([outw], [F(0)])])
        row = KEYS[n - 1]
        pk = sha([[[str(x) for x in r] for r in W1], [str(x) for x in b1],
                  [[str(x) for x in r] for r in W2],
                  [str(x) for x in b2], [str(x) for x in outw]])
        if row["par"] != pk:
            print(f"CASE {CASE}: FAIL par_key mismatch at n={n}")
            sys.exit(1)
        scans_before = (reps.DEDUP_SCANS[0]
                        if hasattr(reps, "DEDUP_SCANS") else None)
        rep, err = try_build(net)
        scans_after = (reps.DEDUP_SCANS[0]
                       if hasattr(reps, "DEDUP_SCANS") else None)
        if err is not None:
            _halt_artifact("BUILD-RAISED", n, net, rep, row, err)
        walls = rep["region"]["walls"]
        fk = sha(rep["region"])
        deg = any(w[0] == 0 and w[1] == 0 for w in walls)
        scanned = (scans_after is not None
                   and scans_after > (scans_before or 0))
        if deg:
            res["degenerate_wall_nets"] += 1
            if scanned:
                res["degenerate_and_scanned"] += 1
        if n in skip_ns:
            # G-140: builds OK, pieces == f_B, 0 grid fails on own
            # certified box step 1/2, non-null func key emitted.
            M, fails = own_box_grid(net, rep)
            if len(fails) != 0:
                _halt_artifact("G140-GRID", n, net, rep, row,
                               f"{len(fails)} grid fails on own box "
                               f"(M={M})")
            res["g140"].append({"n": n, "func": fk, "W": len(walls),
                                "pieces": rep["region"]["pieces"]})
            n_140 += 1
        elif n in corrupt_ns:
            # G-CORRUPT: rebuilds; pieces == f_B; 0 grid fails; emitted
            # func key DIFFERS from the stored (non-null) key.
            M, fails = own_box_grid(net, rep)
            if len(fails) != 0:
                _halt_artifact("GCORRUPT-GRID", n, net, rep, row,
                               f"{len(fails)} grid fails on own box "
                               f"(M={M})")
            if fk == row["func"]:
                _halt_artifact("GCORRUPT-KEY-UNCHANGED", n, net, rep, row,
                               "emitted func key EQUALS the stored "
                               "corrupt key (fix not visible in the "
                               "production emission)")
            res["gcorrupt"].append({"n": n, "func": fk,
                                    "stored": row["func"],
                                    "W": len(walls),
                                    "pieces": rep["region"]["pieces"]})
            n_cor += 1
        else:
            # G-NOREG: byte comparison IS the production emission; 0
            # mismatches expected; ANY mismatch runs the §4.4
            # pre-registered adjudication (never a silent pass): proven
            # grid-blind sliver -> the net moves clean->corrupt by a
            # dated correction and the pass continues; refuted -> HALT.
            if fk != row["func"]:
                ev = _adjudicate_gnoreg_mismatch(net, rep, row)
                if not ev["proven"]:
                    art = os.path.join(
                        HERE, "battery-r1r3-cohort-HALT.json")
                    with open(art, "w") as fh:
                        json.dump({
                            "kind": "GNOREG-MISMATCH-REFUTED", "n": n,
                            "stored_func": row["func"], "detail": ev,
                            "emitted_region": rep["region"],
                        }, fh, indent=1, default=str)
                    print(f"CASE {CASE}: HALT GNOREG-MISMATCH-REFUTED "
                          f"at n={n}: §4.4 adjudication REFUTED (no "
                          f"pre-repair misroute at any straddle probe, "
                          f"or lines LOST) -> {art}")
                    print(f"COHORT: HALTED (repair defect; erratum "
                          f"discipline)")
                    sys.exit(1)
                M2, fails2 = own_box_grid(net, rep)
                if len(fails2) != 0:
                    art = os.path.join(
                        HERE, "battery-r1r3-cohort-HALT.json")
                    with open(art, "w") as fh:
                        json.dump({
                            "kind": "SLIVER-POST-GRID-FAIL", "n": n,
                            "stored_func": row["func"],
                            "grid_fails": len(fails2),
                        }, fh, indent=1)
                    print(f"CASE {CASE}: HALT SLIVER-POST-GRID-FAIL at "
                          f"n={n}: post-repair grid has {len(fails2)} "
                          f"fails")
                    sys.exit(1)
                res["sliver_corrupt"].append({
                    "n": n, "func": fk, "stored": row["func"],
                    "W": len(walls), "pieces": rep["region"]["pieces"],
                    "evidence": ev})
                print(f"... n={n}: §4.4 adjudication PROVEN — grid-blind "
                      f"sliver corrupt (clean->corrupt, dated correction; "
                      f"{len(ev['misroute_witnesses'])} pre-repair "
                      f"misroute witness(es), new walls "
                      f"{ev['new_walls']})", flush=True)
            else:
                res["gnoreg_matched"] += 1
        if n % 500 == 0:
            print(f"... {n}/10000 (140-tier {n_140}/140, corrupt-tier "
                  f"{n_cor}/247, noreg {res['gnoreg_matched']}/9613 "
                  f"+{len(res['sliver_corrupt'])} sliver) "
                  f"{round(time.time() - tc)}s", flush=True)
    res["seconds"] = time.time() - tc
    out = os.path.join(HERE, "battery-r1r3-cohort-results.json")
    with open(out, "w") as fh:
        json.dump(res, fh, indent=1)
    expect(len(res["g140"]) == 140, "140-tier did not cover all 140")
    expect(len(res["gcorrupt"]) == 247, "corrupt tier did not cover all 247")
    expect(res["gnoreg_matched"] + len(res["sliver_corrupt"]) == 9613,
           f"clean tier covered {res['gnoreg_matched']} + "
           f"{len(res['sliver_corrupt'])} sliver != 9613")
    n_sliver = len(res["sliver_corrupt"])
    sliver_note = (
        f"; G-NOREG: {res['gnoreg_matched']} clean-list func keys "
        f"byte-match stored, {n_sliver} adjudicated grid-blind sliver "
        f"net(s) moved clean->corrupt per the pre-registered §4.4 rule "
        f"(each with first-hand pre-repair misroute witnesses; dated "
        f"correction to the sweep's interpretation)"
        if n_sliver else
        f"; G-NOREG: all 9,613 clean-list func keys byte-match their "
        f"stored keys (0 mismatches)")
    ok(f"G-140: all 140 stored skip nets BUILD OK with pieces == f_B "
       f"and 0 grid fails on their own certified boxes, non-null func "
       f"keys emitted; G-CORRUPT: all 247 corrupt-list nets rebuild "
       f"with pieces == f_B, 0 grid fails, emitted func keys DIFFER "
       f"from the stored keys on exactly the affected set{sliver_note}; "
       f"degenerate-tuple nets {res['degenerate_wall_nets']} "
       f"(of which {res['degenerate_and_scanned']} exercised the dedup "
       f"scan); {round(res['seconds'])}s -> {out}")

# ---------------- dispatch ----------------

CASES = {"m1": case_m1, "m1b": case_m1b, "n113": case_n113,
         "n175": case_n175, "n2193": case_n2193, "n968": case_n968,
         "n5287": case_n5287, "u0": case_u0, "prod": case_prod,
         "cohort": case_cohort}

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    cohort_flag = "--cohort" in sys.argv
    if not args or (args[0] not in CASES and args[0] != "all"):
        print("usage: battery_r1r3.py <m1|m1b|n113|n175|n2193|n968|"
              "n5287|u0|prod|all|cohort> [--cohort]")
        sys.exit(2)
    sel = args[0]
    print(f"battery_r1r3: machinery mode = {MODE} "
          f"(WallCompletenessError {'present' if POST else 'absent'}); "
          f"machinery load {time.time()-t0:.1f}s")
    if sel == "all":
        for name in ("m1", "m1b", "n113", "n175", "n2193", "n968",
                     "n5287", "u0", "prod"):
            CASES[name]()
        print(f"BATTERY ({MODE}): ALL PASS")
    else:
        CASES[sel]()
    sys.exit(0)

if __name__ == "__main__":
    main()
