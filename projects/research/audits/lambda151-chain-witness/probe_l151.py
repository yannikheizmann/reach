#!/usr/bin/env python3
# λ151 (unit 167) — C-5 CHAIN-WITNESS executor (the functional junction
# certificate: cost/blindness trade-off on the stored λ109 gauge chains).
#
# Provenance (dated 2026-11-22; every copied block carries its source pin):
#   - _load + the fd27 machinery pattern: COPIED VERBATIM from λ142
#     cca_dedup.py l.392-402 (importlib-direct, read-only; SystemExit guard).
#   - lcg/make_net/net_n/sha/deser/params_equal: COPIED VERBATIM from λ142
#     cca_dedup.py l.405-456 (itself λ109 atlas_census.py l.72-150 lineage).
#   - flatten_params/chain_bytes_min/chain_bytes_tag: COPIED VERBATIM from
#     λ142 cca_dedup.py l.500-535 (the frozen CH-MIN/CH-TAG conventions).
#   - line_point/sigma/f_eval/kink_lines/box_lines/arrangement_vertices:
#     COPIED VERBATIM from λ109 atlas_census.py l.98-102, l.165-220 (the E3
#     engine; generalized here from L=F(2) to the declared certificate box).
#   - ser/pc/mk_net/net_to_params/certified_M: COPIED VERBATIM from λ109
#     atlas_census.py l.127-153, l.285-291 (tropics via fd27.reps.tropics).
#   - grid_check semantics: the exp-018 reps.py l.551-563 convention,
#     reimplemented inline against BOTH the current (repaired, loaded via
#     fd27.reps) and the PRE-REPAIR machinery (exp-018 reps.py at commit
#     3721a37, retrieved via `git show` into a session-temp tree at run
#     time, never committed into this lane — skeleton §5).
#
# F1/F3 discipline: exact integer/Fraction arithmetic in EVERY bar-decision
# path; floats appear ONLY in display means over integer byte sums and
# timings. Read-only outside this lane directory. Frozen artifacts
# read-only. probe_l92.py / l78-fg-p1-verify2.py NEVER imported.
#
# Phases (skeleton §9): --upto substrate | l1 | l2 | l3  (cumulative).

import argparse, hashlib, importlib.util, json, os, subprocess, sys, time
from collections import Counter
from fractions import Fraction as F
from itertools import combinations

ROOT = "/Users/yannikheizmann/github/research"
LANE = ROOT + "/audits/lambda151-chain-witness"
L109 = ROOT + "/audits/lambda109-gauge-orbit-atlas/results.json"
L136 = ROOT + "/audits/lambda136-pair87-anatomy/results-l136.json"
CENSUS = ROOT + "/audits/lambda105-census-base-rate/census-records.jsonl"
SWEEP = ROOT + "/audits/scratch-l92/integrity-sweep-results.json"
PREREPAIR_COMMIT = "3721a37"   # pre-repair exp-018 machinery (repair = 8d91804)
STALE_KEY = "c094495d215ef314552b719047c88bc1ba3ea5522278b3f6e50d56e0355568fa"
REPAIRED_KEY = "9daeede3191cea0c36efb34ca7060e6e82529ff45bae8e7886a8a747422f18a5"

T0 = time.time()
def CPU(): return time.process_time()

out_lines = []
def P(*a):
    s = " ".join(str(x) for x in a)
    out_lines.append(s)
    print(s, flush=True)

def frac_str(q):
    return f"{q.numerator}/{q.denominator}"

RESULTS = {}
def save():
    tmp = LANE + "/results-l151.json.tmp"
    with open(tmp, "w") as f:
        json.dump({"meta": {"date": "2026-11-22", "seconds": time.time() - T0,
                            "cpu_seconds": CPU(), "upto": UPTO},
                   **RESULTS}, f, default=str, indent=1, sort_keys=True)
    os.replace(tmp, LANE + "/results-l151.json")

# ---- copied verbatim from λ142 cca_dedup.py l.392-402 ----
def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod

fd27 = _load("fd27_l151", ROOT + "/experiments/exp-027-reduced-wall-dags/run_fd27.py")
rp = fd27.rp
reps = fd27.reps            # CURRENT (λ97-repaired) region machinery
tropics = reps.tropics
P(f"[t+{time.time()-T0:.1f}s] fd27 machinery loaded (rp/reps/tropics)")

# ---- copied verbatim from λ142 cca_dedup.py l.405-456 ----
def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x

def make_net(g):
    def v(): return F(next(g) % 5 - 2)
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    return rp.Net([2, 2, 2, 1],
                  [(W1, b1), (W2, b2), ([outw], [F(0)])])

def net_n(seed, n):
    g = lcg(seed)
    net = None
    for i in range(1, n + 1):
        net = make_net(g)
    return net

import hashlib
def sha(obj):
    s = json.dumps(obj, sort_keys=True, default=str)
    return hashlib.sha256(s.encode()).hexdigest()

def deser(s):
    def conv(o):
        if isinstance(o, list):
            return [conv(x) for x in o]
        return F(o)
    return tuple(conv(json.loads(s)))

def params_equal(p1, p2):
    """Exact structural equality of nested param tuples/lists of Fractions."""
    if isinstance(p1, list) or isinstance(p2, list):
        return (isinstance(p1, list) and isinstance(p2, list)
                and len(p1) == len(p2)
                and all(params_equal(a, b) for a, b in zip(p1, p2)))
    if isinstance(p1, tuple) or isinstance(p2, tuple):
        return (isinstance(p1, tuple) and isinstance(p2, tuple)
                and len(p1) == len(p2)
                and all(params_equal(a, b) for a, b in zip(p1, p2)))
    return p1 == p2

# ---- copied verbatim from λ142 cca_dedup.py l.500-535 (CH-MIN/CH-TAG) ----
ADDR = "0123456789ABCD"
def flatten_params(p):
    """Canonical 14-slot flatten: W1 r-major(4), b1(2), W2 r-major(4), b2(2), outw(2)."""
    W1, b1, W2, b2, outw = p
    flat = [x for r in W1 for x in r] + list(b1) \
         + [x for r in W2 for x in r] + list(b2) + list(outw)
    assert len(flat) == 14, len(flat)
    return flat

def chain_bytes_min(steps):
    total = 0
    for k, st in enumerate(steps):
        b = flatten_params(deser(st["b"]))
        a = flatten_params(deser(st["a"]))
        changed = [(i, a[i]) for i in range(14) if a[i] != b[i]]
        assert changed, f"step {k} changes nothing"
        total += sum(1 + len(str(v)) for _, v in changed)
        total += (len(changed) - 1)          # commas within the step
    if len(steps) > 1:
        total += len(steps) - 1             # semicolons between steps
    return total

def chain_bytes_tag(steps):
    total = 0
    for k, st in enumerate(steps):
        total += len(st["t"]) + 1            # move-type tag + separator
        b = flatten_params(deser(st["b"]))
        a = flatten_params(deser(st["a"]))
        changed = [(i, a[i]) for i in range(14) if a[i] != b[i]]
        total += sum(1 + len(str(v)) for _, v in changed)
        total += (len(changed) - 1)
    if len(steps) > 1:
        total += len(steps) - 1
    return total

# ---- copied verbatim from λ109 atlas_census.py l.98-102 (line_point) ----
def line_point(p1, p2):
    (a1, b1, c1), (a2, b2, c2) = p1, p2
    det = a1 * b2 - a2 * b1
    if det == 0: return None
    return ((b1 * c2 - b2 * c1) / det, (a2 * c1 - a1 * c2) / det)

# ---- copied verbatim from λ109 atlas_census.py l.127-153 (ser/pc/mk_net) ----
def pc(p):
    W1, b1, W2, b2, outw = p
    return [[[x for x in r] for r in W1], [x for x in b1],
            [[x for x in r] for r in W2], [x for x in b2], [x for x in outw]]

def ser(p):
    return json.dumps([list(x) if not isinstance(x, list) else x for x in p], default=str)

def mk_net(p):
    W1, b1, W2, b2, outw = p
    return rp.Net([2, 2, 2, 1],
                  [([[F(x) for x in r] for r in W1], [F(x) for x in b1]),
                   ([[F(x) for x in r] for r in W2], [F(x) for x in b2]),
                   ([[F(x) for x in outw]], [F(0)])])

def net_to_params(net):
    (W1, b1), (W2, b2), (outw_rows, ob) = net.layers
    return ([[F(x) for x in r] for r in W1], [F(x) for x in b1],
            [[F(x) for x in r] for r in W2], [F(x) for x in b2],
            [F(x) for x in outw_rows[0]])

# ---- copied verbatim from λ109 atlas_census.py l.285-291 (certified_M) ----
_Mc_cache = {}
def certified_M(p):
    s = ser(p)
    if s not in _Mc_cache:
        _Mc_cache[s] = tropics.certified_box(mk_net(p))[1]
    return _Mc_cache[s]

# ---- copied verbatim from λ109 atlas_census.py l.165-220 (E1 + E3 engine) ----
def sigma(z):
    return z if z > 0 else F(0)

def f_eval(p, x):
    W1, b1, W2, b2, outw = p
    h = [sigma(W1[i][0] * x[0] + W1[i][1] * x[1] + b1[i]) for i in range(2)]
    g = [sigma(W2[j][0] * h[0] + W2[j][1] * h[1] + b2[j]) for j in range(2)]
    return outw[0] * g[0] + outw[1] * g[1]

def kink_lines(p):
    """All kink lines of the composite: L1 rows' lines + per-L1-state
    masked L2 lines (global affine functions whose zero lines refine
    the arrangement; f is affine on every cell)."""
    W1, b1, W2, b2, outw = p
    lines = []
    for i in range(2):
        a1, a2 = W1[i]
        if (a1, a2) != (0, 0):
            lines.append((a1, a2, b1[i]))
    for s in ((0, 0), (0, 1), (1, 0), (1, 1)):
        for j in range(2):
            ae0 = ae1 = F(0)
            c = b2[j]
            for i in range(2):
                if s[i]:
                    ae0 += W2[j][i] * W1[i][0]
                    ae1 += W2[j][i] * W1[i][1]
                    c += W2[j][i] * b1[i]
            if (ae0, ae1) != (0, 0):
                lines.append((ae0, ae1, c))
    return lines

def box_lines(L):
    return [(F(1), F(0), L), (F(-1), F(0), L),
            (F(0), F(1), L), (F(0), F(-1), L)]

def arrangement_vertices(lines, L):
    pts = []
    seen = set()
    all_lines = list(lines) + box_lines(L)
    for a, b in combinations(all_lines, 2):
        pt = line_point(a, b)
        if pt is None:
            continue
        if abs(pt[0]) > L or abs(pt[1]) > L:
            continue
        if pt in seen:
            continue
        seen.add(pt)
        pts.append(pt)
    return pts

# ---- the witness families (skeleton §3) + byte conventions (skeleton §4) ----
def w_corner(M):
    return [(M, M), (M, -M), (-M, M), (-M, -M)]

def w_int(M):
    """The declared interiors: 17x17 exact rational points on [-M,M]^2,
    step 2M/16 (the lambda109 tier admission-grid convention)."""
    step = F(2 * M, 16)
    n = 16
    return [(-M + i * step, -M + j * step) for i in range(n + 1)
            for j in range(n + 1)]

def w_vert(pA, pB, M):
    """The region-aware COMPLETE family: all in-box vertices of the
    arrangement of kink(A) U kink(B) U box edges at box M."""
    return arrangement_vertices(kink_lines(pA) + kink_lines(pB), M)

def wit_min(W, vals):
    """WIT-MIN: per witness str(x)+','+str(y)+','+str(v); 2 commas per
    witness; semicolons between (skeleton section 4, mirroring CH-MIN)."""
    k = len(W)
    total = sum(len(str(x)) + len(str(y)) + len(str(v))
                for (x, y), v in zip(W, vals)) + 2 * k
    if k > 1:
        total += k - 1
    return total

def wit_coord(W, vals=None):
    """WIT-COORD sensitivity: the value-free relational variant."""
    k = len(W)
    total = sum(len(str(x)) + len(str(y)) for (x, y) in W) + k
    if k > 1:
        total += k - 1
    return total

def mismatches(pA, pB, W):
    """Exact count + list of witnesses where f_A != f_B."""
    bad = [(p, f_eval(pA, p), f_eval(pB, p)) for p in W
           if f_eval(pA, p) != f_eval(pB, p)]
    return len(bad), bad

def grid_mismatch_count(pA, pB, M, step):
    n = int((2 * M) / step)
    cnt = 0
    for i in range(n + 1):
        for j in range(n + 1):
            pt = (-M + i * step, -M + j * step)
            if f_eval(pA, pt) != f_eval(pB, pt):
                cnt += 1
    return cnt

# =====================================================================
parser = argparse.ArgumentParser()
parser.add_argument("--upto", default="l3",
                    choices=["substrate", "l1", "l2", "l3"])
args = parser.parse_args()
UPTO = args.upto
P(f"λ151 CHAIN-WITNESS probe — phase plan: --upto {UPTO}")

# =====================================================================
# PHASE 0 — substrate assembly (skeleton step 2)
# =====================================================================
P(f"\n[t+{time.time()-T0:.1f}s] PHASE 0: substrate assembly + F2 anchors")

l109 = json.load(open(L109))
pairs = l109["pairs"]
chained = [q for q in pairs if q.get("chain")]
P(f"frozen lambda109 chains: {len(chained)} (tiers {dict(Counter(q['chain_tier'] for q in chained))})")
assert len(chained) == 70
assert all(q["l78_exactly_equal"] for q in chained)
tier_count = dict(Counter(q["chain_tier"] for q in chained))
assert tier_count == {"2": 38, "C": 31, "4": 1}, tier_count

SEED_OF = {"frozen-sub": 20261120, "fresh": 20261122}
def nid_of(m):
    return ("fs-" if m[0] == "frozen-sub" else "fr-") + str(m[1])

# CH-MIN / CH-TAG re-derivation (first-hand; the λ142 table is UNADJUDICATED)
ch_min = {q["i"]: chain_bytes_min(q["chain"]) for q in chained}
ch_tag = {q["i"]: chain_bytes_tag(q["chain"]) for q in chained}
sum_min = sum(ch_min.values())
sum_tag = sum(ch_tag.values())
mean_min = F(sum_min, 70)
mean_tag = F(sum_tag, 70)
P(f"CH-MIN re-derived: sum {sum_min} B, mean {frac_str(mean_min)} ~= {float(mean_min):.4f} B "
  f"(lambda142 registered 599/5 ~ 119.80 — UNADJUDICATED-FLAGGED)")
P(f"CH-TAG re-derived: sum {sum_tag} B, mean {frac_str(mean_tag)} ~= {float(mean_tag):.4f} B "
  f"(lambda142 registered 12869/70 ~ 183.84)")
assert sum_min == 8386 and mean_min == F(599, 5), (sum_min, mean_min)
assert sum_tag == 12869 and mean_tag == F(12869, 70), (sum_tag, mean_tag)
# per-rational changed-entry byte datum (lambda142 §9.4: n=2410, min/mean/max = 1/1.509/4)
rat_bytes = []
for q in chained:
    for st in q["chain"]:
        b = flatten_params(deser(st["b"]))
        a = flatten_params(deser(st["a"]))
        for i in range(14):
            if a[i] != b[i]:
                rat_bytes.append(len(str(a[i])))
rb_mean = F(sum(rat_bytes), len(rat_bytes))
P(f"changed-entry str(Fraction) bytes: n={len(rat_bytes)}, "
  f"min/mean/max = {min(rat_bytes)}/{float(rb_mean):.3f}/{max(rat_bytes)}")
assert len(rat_bytes) == 2410 and min(rat_bytes) == 1 and max(rat_bytes) == 4

# E3 machinery calibration vs the frozen record (pair 0: E3_vertices 39)
p0 = [q for q in chained if q["i"] == 0][0]
rep0 = net_to_params(net_n(SEED_OF[p0["rep"][0]], p0["rep"][1]))
vs0 = net_to_params(net_n(SEED_OF[p0["vs"][0]], p0["vs"][1]))
ok0, nvert0, _ = (lambda pA, pB: (all(f_eval(pA, x) == f_eval(pB, x)
        for x in arrangement_vertices(kink_lines(pA) + kink_lines(pB), F(2))),
        len(arrangement_vertices(kink_lines(pA) + kink_lines(pB), F(2))), None))(rep0, vs0)
P(f"E3 calibration on pair 0: equal={ok0}, vertices={nvert0} (frozen record: "
  f"E3_equal={p0['E3_equal']}, E3_vertices={p0['E3_vertices']})")
assert ok0 is True and nvert0 == p0["E3_vertices"] == 39

# pair-16 anchors: endpoints byte-verified; junction 7->8 the sole discontinuity
p16 = [q for q in chained if q["i"] == 16][0]
ch16 = p16["chain"]
rep16 = net_to_params(net_n(SEED_OF[p16["rep"][0]], p16["rep"][1]))
vs16 = net_to_params(net_n(SEED_OF[p16["vs"][0]], p16["vs"][1]))
assert params_equal(deser(ch16[0]["b"]), rep16), "pair-16 rep endpoint"
assert params_equal(deser(ch16[-1]["a"]), vs16), "pair-16 vs endpoint"
disc = [k for k in range(len(ch16) - 1)
        if not params_equal(deser(ch16[k]["a"]), deser(ch16[k + 1]["b"]))]
P(f"pair-16: endpoints byte-verified; param-discontinuous junctions (0-based "
  f"step k -> k+1): {disc} (lambda142 registered step 7->8)")
assert disc == [7], disc
A16 = deser(ch16[7]["a"])   # the all-zero constant-2 net
B16 = deser(ch16[8]["b"])   # the different state
assert not params_equal(A16, B16)
M16 = certified_M(rep16)
P(f"pair-16 certified box M_rep = {M16} (registered 15/4)")
assert M16 == F(15, 4)

# pair-87 anchors: census params byte-matched vs the lambda136 F2 record
census = {}
for line in open(CENSUS):
    r = json.loads(line)
    census[r["net"]] = r
l136 = json.load(open(L136))["F2"]
p87_rep = tuple(deser(l136["census_params_rep"]))
p87_vs = tuple(deser(l136["census_params_vs"]))
assert json.loads(json.dumps(p87_rep, default=str)) == census[223]["params"], "pair-87 rep params"
assert json.loads(json.dumps(p87_vs, default=str)) == census[1705]["params"], "pair-87 vs params"
P(f"pair-87 params byte-matched: rep fs-223 (certified_M {certified_M(p87_rep)}), "
  f"vs fs-1705 (certified_M {certified_M(p87_vs)}) — registered 6 / 9/2")
assert certified_M(p87_rep) == F(6) and certified_M(p87_vs) == F(9, 2)

def input_relabel(p):
    """The exact (x,y)->(y,x) sibling constructor: swap W1 columns."""
    W1, b1, W2, b2, outw = pc(p)
    W1s = [[r[1], r[0]] for r in W1]
    return tuple(deser(ser((W1s, b1, W2, b2, outw))))
p87_rep_s = input_relabel(p87_rep)
p87_vs_s = input_relabel(p87_vs)
# sibling sanity: f_sibling(x,y) == f_original(y,x) at probe points
for pt in [(F(1), F(-3)), (F(2), F(-5)), (F(-13, 4), F(-13, 4)), (F(0), F(0))]:
    assert f_eval(p87_rep_s, pt) == f_eval(p87_rep, (pt[1], pt[0])), pt
    assert f_eval(p87_vs_s, pt) == f_eval(p87_vs, (pt[1], pt[0])), pt
P("pair-87 input-relabel sibling constructed + f-identity probe-verified (4/4 points)")

# fs-891 anchors: the pre-repair stale artifact + both keys byte-matched
sweep = json.load(open(SWEEP))
sw891 = [e for e in sweep["corrupt"] if e["n"] == 891][0]
assert str(sw891["M"]) == "13/2" and sw891["n_fails"] == 27
TMPT = os.environ.get("L151_PREREPAIR_TREE",
                      "/private/var/folders/r4/s2bx_vy15gn3q577fk3d6pjc0000gn/T/opencode/l151tree")
if not os.path.exists(TMPT + "/mach/exp-018-exact-rep-efficiency/reps.py"):
    os.makedirs(TMPT + "/mach/exp-018-exact-rep-efficiency", exist_ok=True)
    src = subprocess.run(["git", "-C", ROOT, "show",
                          PREREPAIR_COMMIT + ":experiments/exp-018-exact-rep-efficiency/reps.py"],
                         capture_output=True, text=True, check=True).stdout
    with open(TMPT + "/mach/exp-018-exact-rep-efficiency/reps.py", "w") as f:
        f.write(src)
    if not os.path.exists(TMPT + "/mach/exp-017-tropical-sizes-probe"):
        os.symlink(ROOT + "/experiments/exp-017-tropical-sizes-probe",
                   TMPT + "/mach/exp-017-tropical-sizes-probe")
    if not os.path.exists(TMPT + "/experiments"):
        os.symlink(ROOT + "/experiments", TMPT + "/experiments")
with open(TMPT + "/mach/exp-018-exact-rep-efficiency/reps.py", "rb") as f:
    pre_sha = hashlib.sha256(f.read()).hexdigest()
reps_pre = _load("reps_pre_l151", TMPT + "/mach/exp-018-exact-rep-efficiency/reps.py")
net891 = net_n(SEED_OF["frozen-sub"], 891)
p891 = net_to_params(net891)
rep891_pre = reps_pre.build(net891)
fk_pre = sha(rep891_pre["region"])
rep891_cur = reps.build(net891)
fk_cur = sha(rep891_cur["region"])
P(f"fs-891: pre-repair rebuild key {fk_pre[:16]}… (stale-registered c094495d… "
  f"-> {'MATCH' if fk_pre == STALE_KEY else 'MISMATCH'}); "
  f"current rebuild key {fk_cur[:16]}… (repaired-registered 9daeede3… "
  f"-> {'MATCH' if fk_cur == REPAIRED_KEY else 'MISMATCH'})")
assert fk_pre == STALE_KEY and fk_cur == REPAIRED_KEY
assert str(certified_M(p891)) == "13/2"
# the registered misroute + 27-fail grid, first-hand (pre-repair machinery)
def grid_check_pre(net, rep, lo, hi, step):
    fails = []
    n = int((hi - lo) / step)
    for i in range(n + 1):
        for j in range(n + 1):
            x = (lo + i * step, lo + j * step)
            got = reps_pre.route_eval(net, rep, x)
            want = reps_pre.net_eval(net, x)
            if got is None or got != want:
                fails.append((x, got, want))
    return fails
fails_pre = grid_check_pre(net891, rep891_pre, F(-13, 2), F(13, 2), F(1, 2))
P(f"fs-891 pre-repair grid (step 1/2 on [-13/2,13/2]^2): {len(fails_pre)} fails "
  f"(registered 27); first: {[[str(c) for c in fails_pre[0][0]], str(fails_pre[0][1]), str(fails_pre[0][2])]}"
  f" (registered [['-13/2','-5/2'],'-1','0'])")
assert len(fails_pre) == 27
assert [str(c) for c in fails_pre[0][0]] == ["-13/2", "-5/2"]
assert str(fails_pre[0][1]) == "-1" and str(fails_pre[0][2]) == "0"
fails_cur = []
n891 = int((F(13, 2) - F(-13, 2)) / F(1, 2))
for i in range(n891 + 1):
    for j in range(n891 + 1):
        x = (F(-13, 2) + i * F(1, 2), F(-13, 2) + j * F(1, 2))
        got = reps.route_eval(net891, rep891_cur, x)
        want = reps.net_eval(net891, x)
        if got is None or got != want:
            fails_cur.append((x, got, want))
P(f"fs-891 current (repaired) machinery grid: {len(fails_cur)} fails (registered 0)")
assert len(fails_cur) == 0
# pair-44 chain endpoint anchor: the stored endpoint IS the true fs-891 net
p44 = [q for q in chained if q["i"] == 44][0]
assert tuple(p44["vs"]) == ("frozen-sub", 891)
assert params_equal(deser(p44["chain"][-1]["a"]), p891), "pair-44 vs endpoint != fs-891 net"
P("pair-44 chain vs endpoint byte-equals the stream-rebuilt fs-891 net (the λ142 140/140 endpoint claim, spot-verified)")

RESULTS["substrate"] = {
    "n_chains": 70, "tiers": tier_count,
    "ch_min": {"sum": sum_min, "mean": frac_str(mean_min)},
    "ch_tag": {"sum": sum_tag, "mean": frac_str(mean_tag)},
    "rat_bytes": {"n": len(rat_bytes), "mean": frac_str(rb_mean)},
    "e3_calibration": {"pair": 0, "vertices": nvert0, "equal": ok0},
    "pair16": {"sole_discontinuity": disc, "M_rep": str(M16)},
    "pair87": {"M_rep": str(certified_M(p87_rep)), "M_vs": str(certified_M(p87_vs)),
               "census_byte_match": True, "sibling_f_identity_probe": 4},
    "fs891": {"pre_key_match": True, "cur_key_match": True, "grid_fails_pre": 27,
              "grid_fails_cur": 0, "M": "13/2", "chain_endpoint_match": True},
    "prerepair_sha256": pre_sha,
}
save()
P("PHASE 0 COMPLETE — substrate assembled, anchors byte-verified.")
if UPTO == "substrate":
    P("[PARTIAL — substrate only, per the decomposed mandate; L1/L2/L3 not yet run]")
    sys.exit(0)

# =====================================================================
# PHASE 1 — L1: the overhead table per chain + the F1 battery (skeleton §6)
# =====================================================================
P(f"\n[t+{time.time()-T0:.1f}s] PHASE 1 (L1): the overhead table + F1 battery over all steps")

def step_box(q, pB):
    t = q["chain_tier"]
    if t == "2":
        return F(2)
    if t == "4":
        return F(4)
    if t == "C":
        return certified_M(pB)     # the pre-move net's certified box
    raise ValueError(t)

l1_rows = []
f1_failures = []
k_vert_all = []
cert_M_calls = len(_Mc_cache)
for q in chained:
    tier = q["chain_tier"]
    row = {"pair": q["i"], "tier": tier, "steps": len(q["chain"]),
           "ch_min": ch_min[q["i"]],
           "k_vert": [], "wit_min_vert": 0, "wit_coord_vert": 0,
           "wit_min_corner": 0, "wit_min_int": 0,
           "mism_vert": 0, "mism_corner": 0, "mism_int": 0,
           "boxes": []}
    for st in q["chain"]:
        pB = deser(st["b"]); pA = deser(st["a"])
        M = step_box(q, pB)
        Wv = w_vert(pA, pB, M)
        vals = [f_eval(pB, p) for p in Wv]
        mv, badv = mismatches(pB, pA, Wv)
        if mv:
            f1_failures.append({"pair": q["i"], "step": st["t"], "M": str(M),
                                "n": mv, "first": [[str(c) for c in badv[0][0]],
                                                   str(badv[0][1]), str(badv[0][2])]})
        Wc = w_corner(M)
        mc, _ = mismatches(pB, pA, Wc)
        Wi = w_int(M)
        mi, _ = mismatches(pB, pA, Wi)
        row["k_vert"].append(len(Wv))
        row["wit_min_vert"] += wit_min(Wv, vals)
        row["wit_coord_vert"] += wit_coord(Wv)
        row["wit_min_corner"] += wit_min(Wc, [f_eval(pB, p) for p in Wc])
        row["wit_min_int"] += wit_min(Wi, [f_eval(pB, p) for p in Wi])
        row["mism_vert"] += mv
        row["mism_corner"] += mc
        row["mism_int"] += mi
        row["boxes"].append(str(M))
        k_vert_all.append(len(Wv))
    # endpoint fk-witness sets (the endpoint's own certified box)
    end_bytes = 0
    for m in (q["rep"], q["vs"]):
        pm = net_to_params(net_n(SEED_OF[m[0]], m[1]))
        Me = certified_M(pm)
        We = arrangement_vertices(kink_lines(pm), Me)
        end_bytes += wit_min(We, [f_eval(pm, p) for p in We])
    row["wit_min_endpoints"] = end_bytes
    row["wit_min_full_format"] = row["wit_min_vert"] + end_bytes
    l1_rows.append(row)

n_steps = sum(r["steps"] for r in l1_rows)
sum_vert = sum(r["wit_min_vert"] for r in l1_rows)
sum_corner = sum(r["wit_min_corner"] for r in l1_rows)
sum_int = sum(r["wit_min_int"] for r in l1_rows)
sum_ends = sum(r["wit_min_endpoints"] for r in l1_rows)
sum_full = sum(r["wit_min_full_format"] for r in l1_rows)
mean_vert = F(sum_vert, 70)
mean_corner = F(sum_corner, 70)
mean_int = F(sum_int, 70)
mean_full = F(sum_full, 70)
ratio_vert = F(sum_vert, sum_min)
ratio_corner = F(sum_corner, sum_min)
ratio_int = F(sum_int, sum_min)
ratio_full = F(sum_full, sum_min)
k_tot = sum(sum(r["k_vert"]) for r in l1_rows)
P(f"steps: {n_steps} (registered Σ 826); certified_M distinct-net calls: {len(_Mc_cache) - cert_M_calls}")
assert n_steps == 826
P(f"F1 battery (W-VERT at the lambda109 admission boxes, all steps): "
  f"{len(f1_failures)} step mismatches {'— F1 DOES NOT FIRE (all clean)' if not f1_failures else '— F1 CLASS, INVESTIGATE'}")
P(f"W-VERT k per junction: min {min(k_vert_all)} / mean {float(F(k_tot, n_steps)):.4f} / max {max(k_vert_all)}; "
  f"Σ k = {k_tot}")
P(f"witness bytes per chain (means): W-CORNER {frac_str(mean_corner)} ~= {float(mean_corner):.2f} B; "
  f"W-INT(17x17) {frac_str(mean_int)} ~= {float(mean_int):.2f} B; "
  f"W-VERT {frac_str(mean_vert)} ~= {float(mean_vert):.2f} B; "
  f"W-VERT+endpoints(full format) {frac_str(mean_full)} ~= {float(mean_full):.2f} B")
P(f"overhead ratios vs CH-MIN mean {frac_str(mean_min)}: "
  f"W-CORNER {frac_str(ratio_corner)} ~= {float(ratio_corner):.4f}x; "
  f"W-INT {frac_str(ratio_int)} ~= {float(ratio_int):.4f}x; "
  f"W-VERT {frac_str(ratio_vert)} ~= {float(ratio_vert):.4f}x; "
  f"FULL {frac_str(ratio_full)} ~= {float(ratio_full):.4f}x")
P(f"CHEAP threshold: ratio <= 1/10 = {float(F(1,10))}; W-CORNER alone exceeds it: "
  f"{ratio_corner > F(1,10)}")

# the k-bound datum at this architecture (the PRICEY parenthetical):
# direction-count bound: each net contributes <=2 L1 lines + <=8 masked lines
# spanning <=3 distinct directions; union <=16 kink lines + 4 box lines.
max_theory = 16 + 4
k_bound_theory = max_theory * (max_theory - 1) // 2
P(f"analytic placement bound at this architecture: <= {max_theory} lines/junction "
  f"-> <= {k_bound_theory} in-box vertices possible; measured max k = {max(k_vert_all)}")

RESULTS["l1"] = {
    "rows": l1_rows,
    "n_steps": n_steps,
    "k_vert": {"min": min(k_vert_all), "mean": frac_str(F(k_tot, n_steps)),
               "max": max(k_vert_all), "sum": k_tot,
               "theory_bound": k_bound_theory},
    "bytes": {"sum_min": sum_min, "sum_corner": sum_corner, "sum_int": sum_int,
              "sum_vert": sum_vert, "sum_ends": sum_ends, "sum_full": sum_full,
              "mean_corner": frac_str(mean_corner), "mean_int": frac_str(mean_int),
              "mean_vert": frac_str(mean_vert), "mean_full": frac_str(mean_full)},
    "ratios": {"corner": frac_str(ratio_corner), "int": frac_str(ratio_int),
               "vert": frac_str(ratio_vert), "full": frac_str(ratio_full)},
    "f1_failures": f1_failures,
}
save()
P("PHASE 1 COMPLETE — L1 overhead table + F1 battery.")
if UPTO == "l1":
    P("[PARTIAL — through L1, per the decomposed mandate; L2/L3 not yet run]")
    sys.exit(0)

# =====================================================================
# PHASE 2 — L2: the detection battery (skeleton §5, §6)
# =====================================================================
P(f"\n[t+{time.time()-T0:.1f}s] PHASE 2 (L2): the detection battery")

# --- item 1: the pair-16 junction, both ways ---
Wv16 = w_vert(A16, B16, M16)
mv16, badv16 = mismatches(A16, B16, Wv16)
mc16, badc16 = mismatches(A16, B16, w_corner(M16))
mi16, badi16 = mismatches(A16, B16, w_int(M16))
g217 = grid_mismatch_count(A16, B16, M16, F(1, 4))
g289 = grid_mismatch_count(A16, B16, F(2), F(1, 4))
Wv16_2 = w_vert(A16, B16, F(2))
mv16_2, _ = mismatches(A16, B16, Wv16_2)
mc16_2, _ = mismatches(A16, B16, w_corner(F(2)))
P(f"pair-16 junction CATCH (M=15/4): W-VERT {mv16}/{len(Wv16)} mismatching witnesses "
  f"(k={len(Wv16)}); corners {mc16}/4; W-INT {mi16}/289")
for (p, va, vb) in badv16:
    P(f"  catching witness ({p[0]}, {p[1]}): f_A={va} f_B={vb}")
P(f"pair-16 junction MISS ([−2,2]^2): W-VERT {mv16_2}/{len(Wv16_2)}; corners {mc16_2}/4; "
  f"17x17 grid {g289}/289 (registered 0/289)")
P(f"pair-16 registered 217 reproduction (step-1/4 grid on [−15/4,15/4]^2): {g217} "
  f"(registered 217)")
assert g289 == 0
battery_16 = {"catch_M": {"wvert": [mv16, len(Wv16)], "corner": [mc16, 4],
                          "int": [mi16, 289],
                          "catching": [[[str(c) for c in p], str(va), str(vb)]
                                       for (p, va, vb) in badv16]},
              "miss_2": {"wvert": [mv16_2, len(Wv16_2)], "corner": [mc16_2, 4],
                         "grid289": g289},
              "g217": g217}

# --- item 2: the fs-891 stale-fk end-point (an fk witness) ---
W891 = arrangement_vertices(kink_lines(p891), F(13, 2))
vals891 = [f_eval(p891, p) for p in W891]
stale_bad = []
for p, v in zip(W891, vals891):
    got = reps_pre.route_eval(net891, rep891_pre, p)
    if got is None or got != v:
        stale_bad.append([str(p[0]), str(p[1]), str(got), str(v)])
W891_ground = [p for p in W891 if abs(p[0]) <= 2 and abs(p[1]) <= 2]
stale_bad_ground = 0
for p in W891_ground:
    got = reps_pre.route_eval(net891, rep891_pre, p)
    if got is None or got != f_eval(p891, p):
        stale_bad_ground += 1
P(f"fs-891 fk witness (M=13/2, k={len(W891)}): stale artifact MISMATCHES at "
  f"{len(stale_bad)}/{len(W891)} witnesses"
  f"{' — CAUGHT at load' if stale_bad else ' — BLIND (honest datum)'}")
for b in stale_bad[:6]:
    P(f"  witness ({b[0]}, {b[1]}): stale routed {b[2]} vs true {b[3]}")
P(f"  ground-box sub-variant ([−2,2]^2 witnesses only): "
  f"{stale_bad_ground}/{len(W891_ground)} mismatch "
  f"({'the certified-box scope is LOAD-BEARING for the fk witness' if stale_bad and not stale_bad_ground else 'recorded'})")
battery_891 = {"k": len(W891), "stale_mismatches": len(stale_bad),
               "stale_bad": stale_bad,
               "ground_k": len(W891_ground), "ground_mismatches": stale_bad_ground}

# --- item 3 (first column): the planted class registered instance, box ladder ---
LADDER = [F(13, 4), F(15, 4), F(4), F(9, 2), F(6)]
def planted_evasion(pA, pB, M):
    """Evasion map for one planted member at one box, per family."""
    Wc = w_corner(M); Wi = w_int(M); Wv = w_vert(pA, pB, M)
    mc, _ = mismatches(pA, pB, Wc)
    mi, _ = mismatches(pA, pB, Wi)
    mv, _ = mismatches(pA, pB, Wv)
    gq, _ = mismatches(pA, pB, [(-M + i * F(1, 4), -M + j * F(1, 4))
                                for i in range(int(2 * M * 4) + 1)
                                for j in range(int(2 * M * 4) + 1)])
    return {"corner": mc, "int17": mi, "grid_quarter": gq, "wvert": mv,
            "k_vert": len(Wv)}
planted = {"p87": {}, "p87_swap": {}}
for M in LADDER:
    planted["p87"][str(M)] = planted_evasion(p87_rep, p87_vs, M)
    planted["p87_swap"][str(M)] = planted_evasion(p87_rep_s, p87_vs_s, M)
P("planted class (L3 preview, the L2 first column): mismatch counts per family per box")
for mem in ("p87", "p87_swap"):
    for M in LADDER:
        d = planted[mem][str(M)]
        P(f"  {mem} @ M={M}: corners {d['corner']}/4, W-INT {d['int17']}/289, "
          f"1/4-grid {d['grid_quarter']}, W-VERT {d['wvert']}/{d['k_vert']}")

RESULTS["l2"] = {"battery_16": battery_16, "battery_891": battery_891,
                 "planted_preview": planted}
save()
P("PHASE 2 COMPLETE — L2 detection battery.")
if UPTO == "l2":
    P("[PARTIAL — through L2, per the decomposed mandate; L3 not yet run]")
    sys.exit(0)

# =====================================================================
# PHASE 3 — L3: the blindness certificate (evasion regions recorded exactly)
# =====================================================================
P(f"\n[t+{time.time()-T0:.1f}s] PHASE 3 (L3): the blindness certificate")

# the recorded divergence regions + interior witnesses with exact values
def region_witness(pA, pB, region_pred, M, name):
    """Find an in-box rational point in the divergence region with
    f_A != f_B (region nonemptiness made exact), scanning a fine grid."""
    step = F(1, 32)
    n = int((2 * M) / step)
    for i in range(n + 1):
        for j in range(n + 1):
            pt = (-M + i * step, -M + j * step)
            if region_pred(pt) and f_eval(pA, pt) != f_eval(pB, pt):
                return [str(pt[0]), str(pt[1]), str(f_eval(pA, pt)), str(f_eval(pB, pt))]
    return None

reg_p87 = lambda pt: pt[0] > 1 and pt[1] < -2 * pt[0] - 1
reg_p87s = lambda pt: pt[1] > 1 and pt[0] < -2 * pt[1] - 1
wit_p87 = {}
wit_p87s = {}
for M in LADDER:
    wit_p87[str(M)] = region_witness(p87_rep, p87_vs, reg_p87, M, "p87")
    wit_p87s[str(M)] = region_witness(p87_rep_s, p87_vs_s, reg_p87s, M, "p87s")
P("divergence-region interior witnesses (exact values, f_rep vs f_vs):")
for M in LADDER:
    P(f"  M={M}: p87 region {{x>1, y<−2x−1}} witness {wit_p87[str(M)]}; "
      f"p87_swap region {{y>1, x<−2y−1}} witness {wit_p87s[str(M)]}")

# corner-equality datum (the registered 'corners equal out to ±6')
corner_eq_6 = all(f_eval(p87_rep, p) == f_eval(p87_vs, p) for p in w_corner(F(6)))
corner_eq_6s = all(f_eval(p87_rep_s, p) == f_eval(p87_vs_s, p) for p in w_corner(F(6)))
P(f"corners f-equal at M=6: p87 {corner_eq_6} (λ136 registered datum), p87_swap {corner_eq_6s}")

# the equality box first-hand (the registered [−3,3]^2):
eqbox = {}
for M in (F(2), F(3), F(13, 4)):
    mv, _ = mismatches(p87_rep, p87_vs, w_vert(p87_rep, p87_vs, M))
    eqbox[str(M)] = (mv == 0)
P(f"pair-87 W-VERT equality by box: {eqbox} (registered: equal exactly on [−3,3]^2)")
assert eqbox["2"] is True and eqbox["3"] is True and eqbox["13/4"] is False

# the evasion map reading: for each member x box: which declared families evade?
evasion = {}
for mem, regs in (("p87", wit_p87), ("p87_swap", wit_p87s)):
    evasion[mem] = {}
    for M in LADDER:
        d = planted[mem][str(M)]
        in_box_divergence = regs[str(M)] is not None
        evasion[mem][str(M)] = {
            "f_diverges_on_box": in_box_divergence,
            "corner_evasion": in_box_divergence and d["corner"] == 0,
            "int17_evasion": in_box_divergence and d["int17"] == 0,
            "quarter_grid_evasion": in_box_divergence and d["grid_quarter"] == 0,
            "wvert_evasion": in_box_divergence and d["wvert"] == 0,
        }
P("the evasion map (a family is EVADED iff f diverges on the box but the family's "
  "witnesses all agree):")
for mem in evasion:
    for M in LADDER:
        e = evasion[mem][str(M)]
        P(f"  {mem} @ M={M}: diverges={e['f_diverges_on_box']} | evaded: corners "
          f"{e['corner_evasion']}, W-INT {e['int17_evasion']}, 1/4-grid "
          f"{e['quarter_grid_evasion']}, W-VERT {e['wvert_evasion']}")

# W-VERT completeness machine-check on every planted member x box:
wvert_clean_everywhere = all(planted[mem][str(M)]["wvert"] == 0
                             for mem in ("p87", "p87_swap") for M in LADDER
                             if not evasion[mem][str(M)]["f_diverges_on_box"])
wvert_catches_all_divergent = all(planted[mem][str(M)]["wvert"] > 0
                                  for mem in ("p87", "p87_swap") for M in LADDER
                                  if evasion[mem][str(M)]["f_diverges_on_box"])
P(f"W-VERT completeness machine-check: clean-on-equal-boxes {wvert_clean_everywhere}; "
  f"catches-on-all-divergent-boxes {wvert_catches_all_divergent} (the λ78/E3 argument, "
  f"verified on the planted class)")

RESULTS["l3"] = {
    "regions": {"p87": "{x > 1, y < -2x - 1} (registered, λ136 §9.5)",
                "p87_swap": "{y > 1, x < -2y - 1} (the input-relabel sibling)"},
    "interior_witnesses": {"p87": wit_p87, "p87_swap": wit_p87s},
    "corner_eq_M6": {"p87": corner_eq_6, "p87_swap": corner_eq_6s},
    "equality_box": {k: v for k, v in eqbox.items()},
    "planted": planted,
    "evasion": evasion,
    "wvert_completeness": {"clean_on_equal": wvert_clean_everywhere,
                           "catches_all_divergent": wvert_catches_all_divergent},
}
save()
P(f"PHASE 3 COMPLETE — L3 blindness certificate. [total {time.time()-T0:.1f}s wall, "
  f"{CPU():.1f}s CPU]")
P("[PARTIAL marker: all phases through L3 executed; the bar read + dated results "
  "layer follow as report layers per the decomposed mandate]")
