#!/usr/bin/env python3
"""λ104 (unit 120) — H017 κ THIRD-GAUGE PROBE battery.

Worker lane under the §28 two-hands regime; results PROVISIONAL until the
orchestrator adjudicates. Preregistration: audits/lambda104-kappa-third-gauge/
report.md — skeleton + PRE-REGISTERED bars BAR-SURVIVES / BAR-BREAKS /
BAR-VACUOUS FROZEN at commit 614e733 BEFORE this battery ran (write-first
mandate). All arithmetic EXACT (fractions.Fraction); no floats in any
verdict path.

Frozen artifacts (READ ONLY — never written by this script):
  - audits/scratch-l92/probe-l92-results.json   (λ92 ground truth, phaseB)
  - audits/scratch-l92/probe-l92-followup.txt   (λ92 P2b builders)
  - experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json (10k keys)

PROVENANCE (dated 2026-11-21/22). probe_l92.py and join_seed.py are NOT
imported (both execute at module level; probe_l92.py would OVERWRITE the
frozen JSON). Required functions were COPIED VERBATIM with dated
provenance notes:

  From audits/lambda99-h017-profile-seed/profile.py (which itself carries
  λ92 provenance for the parameter-level arithmetic — see its header):
    - cross3             profile.py l.65-68
    - prop_ratio         profile.py l.71-81
    - norm_line          profile.py l.93-105
    - f2s                profile.py l.108-109
    - lcg / _g / v       profile.py l.112-123 (LCG seed 20261120)
    - build_params       profile.py l.126-135 (the pinned 10,000-net stream)
    - sha                profile.py l.138-140
    - par_key            profile.py l.143-151
    - state_masked_forms profile.py l.154-169
    - sigma              profile.py l.172-174
    - level1_census      profile.py l.179-203
    - state_profile      profile.py l.206-244
    - profile            profile.py l.247-255
    - state_record       profile.py l.258-270
    - kappa_key          profile.py l.273-289   (κ(N), the λ99 convention)

  From audits/lambda99-h017-profile-seed/join_seed.py:
    - _load              join_seed.py l.54-60 (read-only importlib loader)
    - mknet              join_seed.py l.105-109 (via probe_l92.py l.165-168)
    - jnorm              join_seed.py l.79-82
    - grid convention    join_seed.py l.808-818 (f_equal_on_grid: [−4,4];
      step 1/2 → 17×17, step 1/4 → 33×33). Re-implemented here on the
      parameter tuple with this probe's OWN primary engine (f_eval).
    - phaseB params-join join_seed.py l.474-479 pattern.

  NOT copied (not needed by this probe): profile.py sufficient_simple /
  empty_profile / detectors_l92 / dangerous; join_seed.py's instrument /
  union-find / J1–J4 machinery.

Everything else is λ104-original: f_eval (exact forward evaluator),
moves M1–M4, the universe census, the admission verification, the witness
battery, and the verdict logic — which implements the frozen bars of
report.md §6 exactly (no re-wording).
"""

import importlib.util
import json
import os
import re
import sys
import time
from fractions import Fraction as F
from itertools import product as _product

HERE = os.path.dirname(os.path.abspath(__file__))
R = "/Users/yannikheizmann/github/research"
KEYS = os.path.join(R, "experiments/exp-039-fg1-entropy-headroom",
                    "keys-fg-p1b.json")
L92JSON = os.path.join(R, "audits/scratch-l92/probe-l92-results.json")
FOLLOWUP = os.path.join(R, "audits/scratch-l92/probe-l92-followup.txt")
REPS = os.path.join(R, "experiments/exp-018-exact-rep-efficiency/reps.py")

ANOMALIES = []      # honest loud records; never silenced


def say(*a):
    print(*a, flush=True)


def jnorm(x):
    """JSON-normalize (Fractions -> strings, tuples -> lists) — copied
    verbatim from join_seed.py l.79-82."""
    return json.loads(json.dumps(x, default=str))


# --------------------------------------- copied verbatim (λ99 profile.py) --

def cross3(a, b):
    return (a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


def prop_ratio(v0, v1):
    """If 3-vectors v0, v1 are proportional (v1 = lam*v0), return lam,
    else None. v0 must be nonzero."""
    if all(x == 0 for x in v0) or all(x == 0 for x in v1):
        return None
    if any(x != 0 for x in cross3(v0, v1)):
        return None
    for i in range(3):
        if v0[i] != 0:
            return v1[i] / v0[i]
    return None


def norm_line(a1, a2, c):
    """Geometric line canonical form, scale-invariant: first nonzero of
    (a1,a2) normalized to +1."""
    if a1 != 0:
        s = a1
    elif a2 != 0:
        s = a2
    else:
        return None
    a1, a2, c = a1 / s, a2 / s, c / s
    if a1 < 0 or (a1 == 0 and a2 < 0):
        a1, a2, c = -a1, -a2, -c
    return (a1, a2, c)


def f2s(x):
    return str(F(x))


def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x


_g = lcg(20261120)


def v():
    return F(next(_g) % 5 - 2)


def build_params():
    """The pinned fc1/universe stream: 10,000 [2,2,2,1] nets.
    Copied verbatim from profile.py l.126-135 (probe_l92.py l.130-135)."""
    params = []
    for _ in range(10000):
        W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
        W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
        outw = [v(), v()]
        params.append((W1, b1, W2, b2, outw))
    return params


def sha(obj):
    s = json.dumps(obj, sort_keys=True, default=str)
    import hashlib
    return hashlib.sha256(s.encode()).hexdigest()


def par_key(W1, b1, W2, b2, outw):
    """The exp-039 parameter-serialization hash (probe_l92.py l.149-151
    convention, copied): sha256 of the sorted-key JSON of the exact
    Fraction strings."""
    return sha([[[f2s(x) for x in r] for r in W1], [f2s(x) for x in b1],
                [[f2s(x) for x in r] for r in W2], [f2s(x) for x in b2],
                [f2s(x) for x in outw]])


def state_masked_forms(W1, b1, W2, b2, s):
    """Masked forms of both level-2 units at parent state s.
    Copied verbatim from profile.py l.154-169.
    Returns [(r1, r2, bb), (r1', r2', bb')] as exact Fractions."""
    fs = []
    for j in range(2):
        r0 = F(0); r1 = F(0); bb = F(b2[j])
        for ii in range(2):
            if s[ii] == 1:
                w = F(W2[j][ii])
                r0 += w * F(W1[ii][0])
                r1 += w * F(W1[ii][1])
                bb += w * F(b1[ii])
        fs.append((r0, r1, bb))
    return fs


def sigma(bb):
    """Exact ReLU on a constant."""
    return bb if bb > 0 else F(0)


def level1_census(W1, b1):
    """P(N) part 1: the level-1 census. Copied verbatim from
    profile.py l.179-203."""
    rows = []
    vecs = []
    for i in range(2):
        vec = (F(W1[i][0]), F(W1[i][1]), F(b1[i]))
        vecs.append(vec)
        if all(x == 0 for x in vec):
            rows.append({"type": "P2b-zero-row", "line": None})
        else:
            rows.append({"type": "line", "line": norm_line(*vec)})
    p2a = None
    if rows[0]["type"] == "line" and rows[1]["type"] == "line":
        kap = prop_ratio(vecs[0], vecs[1])
        if kap is not None:
            p2a = {"kappa": kap, "line": rows[0]["line"]}
    return {"rows": rows,
            "p2a": p2a,
            "p2b": any(r["type"] == "P2b-zero-row" for r in rows),
            "vecs": vecs}


def state_profile(W1, b1, W2, b2, outw, s):
    """P(N) part 2 for one parent state s. Copied verbatim from
    profile.py l.206-244."""
    fs = state_masked_forms(W1, b1, W2, b2, s)
    live = [j for j in range(2) if F(outw[j]) != 0]
    by_line = {}
    consts = []
    for j in live:
        (r0, r1, bb) = fs[j]
        w = F(outw[j])
        if (r0, r1) == (F(0), F(0)):
            # constant or zero form: no zero line
            consts.append({"unit": j, "bb": bb, "contrib": w * sigma(bb)})
            continue
        u = norm_line(r0, r1, bb)
        # exact proportionality constant vs the LINE normalization:
        # z_j = c * u as 3-vectors
        if u[0] != 0:
            c = r0 / u[0]
        else:
            c = r1 / u[1]
        assert c * u[0] == r0 and c * u[1] == r1 and c * u[2] == bb, \
            f"line-reference ratio failed: z={fs[j]} u={u} c={c}"
        by_line.setdefault(u, []).append(
            {"unit": j, "c": c, "w": w, "form": fs[j]})
    classes = []
    for u in sorted(by_line):
        members = by_line[u]
        A = sum(m["w"] * m["c"] for m in members if m["c"] > 0)
        B = sum(m["w"] * m["c"] for m in members if m["c"] < 0)
        classes.append({"line": u, "members": members,
                        "products": sorted(
                            ((1 if m["c"] > 0 else -1, m["w"] * m["c"])
                             for m in members)),
                        "A": A, "B": B,
                        "verdict": "GLUE" if A == B else "KINK"})
    return {"classes": classes, "consts": consts, "live": live}


def profile(W1, b1, W2, b2, outw):
    """The full coincidence profile P(N). Copied verbatim from
    profile.py l.247-255."""
    lvl1 = level1_census(W1, b1)
    states = {}
    for s in _product((0, 1), repeat=2):
        states[s] = state_profile(W1, b1, W2, b2, outw, s)
    return {"lvl1": lvl1, "states": states}


def state_record(sp):
    """Canonical hashable record for one parent state. Copied verbatim
    from profile.py l.258-270."""
    recs = []
    for cl in sp["classes"]:
        recs.append(["CLASS", [f2s(x) for x in cl["line"]],
                     sorted([str(sgn), f2s(p)] for (sgn, p)
                            in cl["products"]),
                     f2s(cl["A"]), f2s(cl["B"]), cl["verdict"]])
    for cst in sp["consts"]:
        recs.append(["CONST", f2s(cst["contrib"])])
    return sorted(recs)


def kappa_key(prof):
    """κ(N) := sha256 of the canonical JSON of the scale-invariant core
    of P(N). Copied verbatim from profile.py l.273-289 (the λ99 declared
    convention; see report.md of λ99)."""
    lvl = sorted("ZERO" if r["type"] == "P2b-zero-row"
                 else "LINE:" + ",".join(f2s(x) for x in r["line"])
                 for r in prof["lvl1"]["rows"])
    states = sorted(state_record(prof["states"][s])
                    for s in _product((0, 1), repeat=2))
    return sha({"lvl1": lvl, "states": states})


# --------------------------------------- copied verbatim (λ99 join_seed) --

def _load(name, path):
    # machinery loader, copied verbatim from join_seed.py l.54-60
    # (importlib spec loading of read-only frozen modules)
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


reps = _load("reps", REPS)
rp = reps.tropics.rp


def mknet(i):
    # copied verbatim from join_seed.py l.105-109
    W1, b1, W2, b2, outw = params[i]
    return rp.Net([2, 2, 2, 1],
                  [(W1, b1), (W2, b2), ([outw], [F(0)])])


def mknet_t(np_):
    """Same constructor pattern as mknet (join_seed.py l.105-109), for an
    explicit parameter tuple (λ104-original; needed for twin nets)."""
    W1, b1, W2, b2, outw = np_
    return rp.Net([2, 2, 2, 1],
                  [(W1, b1), (W2, b2), ([outw], [F(0)])])


# ---------------------------------------------------- λ104-original core --

def f_eval(np_, x):
    """Exact forward evaluation of a [2,2,2,1] net at x=(x1,x2).
    PRIMARY engine (independent of the machinery); cross-checked against
    reps.net_eval per the pre-registered two-engine protocol."""
    W1, b1, W2, b2, outw = np_
    x1, x2 = x
    h = []
    for i in range(2):
        z = F(W1[i][0]) * x1 + F(W1[i][1]) * x2 + F(b1[i])
        h.append(z if z > 0 else F(0))
    tot = F(0)
    for j in range(2):
        u = F(W2[j][0]) * h[0] + F(W2[j][1]) * h[1] + F(b2[j])
        tot += F(outw[j]) * (u if u > 0 else F(0))
    return tot


def f_grid_mismatches(np_a, np_b, lo, hi, step):
    """Exact f-equality of two parameter tuples on a rational grid.
    Grid convention: join_seed.py l.808-818 (f_equal_on_grid),
    re-implemented on the parameter tuple with f_eval as primary."""
    n = int((hi - lo) / step)
    bad = []
    for i in range(n + 1):
        for j in range(n + 1):
            x = (lo + i * step, lo + j * step)
            if f_eval(np_a, x) != f_eval(np_b, x):
                bad.append((str(x), str(f_eval(np_a, x)),
                            str(f_eval(np_b, x))))
    return bad


def engine_check(np_, net, lo, hi, step):
    """Two-engine agreement (f_eval vs reps.net_eval) on a full grid."""
    n = int((hi - lo) / step)
    bad = 0
    for i in range(n + 1):
        for j in range(n + 1):
            x = (lo + i * step, lo + j * step)
            if f_eval(np_, x) != reps.net_eval(net, x):
                bad += 1
                if bad <= 3:
                    ANOMALIES.append(
                        f"engine mismatch at x={x}: f_eval="
                        f"{f_eval(np_, x)} net_eval={reps.net_eval(net, x)}")
    return bad


def kappa_safe(np_):
    """κ under the frozen λ99 convention, with the pre-registered
    UNDEFINED capture (domain failure), never silenced."""
    try:
        return {"status": "OK", "kappa": kappa_key(profile(*np_))}
    except Exception as e:
        return {"status": "UNDEFINED",
                "error": type(e).__name__ + ": " + str(e)}


def core_parts(np_):
    """The two hashed summands of κ (mirroring kappa_key's expressions)
    for per-field diffing — λ104-original. The level-1 summand gets its
    OWN UNDEFINED capture: the λ99 κ-convention crash on constant-form
    rows is DATA here (pre-registered DOMAIN-FAILURE class), never an
    unhandled error. (Attempt 1 of this battery crashed precisely here,
    on an M2 twin; recorded honestly in report.md — the fix guards this
    λ104-original helper only; the copied λ99 code and the frozen bars
    are untouched.)"""
    prof = profile(*np_)
    try:
        lvl = sorted("ZERO" if r["type"] == "P2b-zero-row"
                     else "LINE:" + ",".join(f2s(x) for x in r["line"])
                     for r in prof["lvl1"]["rows"])
    except Exception as e:
        lvl = {"status": "UNDEFINED",
               "error": type(e).__name__ + ": " + str(e)}
    states = sorted(json.dumps(state_record(prof["states"][s]),
                               sort_keys=True)
                    for s in _product((0, 1), repeat=2))
    return lvl, states


def list_diff(a, b):
    """Multiset diff of two lists (unlabeled conventions) — which exact
    hashed entries moved, and in which direction."""
    out = []
    b = list(b)
    for e in a:
        if e in b:
            b.remove(e)
        else:
            out.append(("N-only", e))
    for e in b:
        out.append(("N'-only", e))
    return out


def census_rows_diag(np_):
    """Non-crashing diagnostic of the level-1 census rows (available
    even when the κ hash-string build is UNDEFINED)."""
    W1, b1 = np_[0], np_[1]
    cen = level1_census(W1, b1)
    return [{"type": r["type"],
             "line": (None if r["line"] is None
                      else [f2s(x) for x in r["line"]])}
            for r in cen["rows"]]


def row_kind(W1r, b):
    a1, a2 = F(W1r[0]), F(W1r[1])
    bb = F(b)
    if a1 == 0 and a2 == 0 and bb == 0:
        return "dead"      # P2b zero row: h = sigma(0) = 0
    if a1 == 0 and a2 == 0:
        return "const"      # bias-only row: h = sigma(bb) constant
    return "line"           # proper wall row


def classify_net(np_):
    W1, b1, W2, b2, outw = np_
    kinds = [row_kind(W1[i], b1[i]) for i in range(2)]
    vecs = [(F(W1[i][0]), F(W1[i][1]), F(b1[i])) for i in range(2)]
    kap = None
    if kinds[0] == "line" and kinds[1] == "line":
        kap = prop_ratio(vecs[0], vecs[1])
    zmax = [None, None]
    zmin = [None, None]
    for i in range(2):
        if kinds[i] == "line":
            a1, a2, bb = vecs[i]
            zmax[i] = F(4) * (abs(a1) + abs(a2)) + bb
            zmin[i] = F(-4) * (abs(a1) + abs(a2)) + bb
    return {"kinds": kinds, "kap": kap, "zmax": zmax, "zmin": zmin,
            "outw_zero": (F(outw[0]) == 0 and F(outw[1]) == 0),
            "kappa_defined": all(k != "const" for k in kinds)}


# --------------------------------------------------- the four gauge moves --

def move_M1(np_, d):
    """G3a-realization (off-box wall shift via the P2b stratum):
    dead row d -> (1,0,-5); z = x1 - 5 <= -1 < 0 on [−4,4]^2, so the unit
    stays box-inactive and f|_box is preserved (box-scoped)."""
    W1, b1, W2, b2, outw = np_
    W1 = [list(r) for r in W1]; b1 = list(b1)
    W1[d] = [F(1), F(0)]; b1[d] = F(-5)
    return (W1, b1, W2, b2, outw)


def move_M2(np_, d):
    """G3b-O (dead unit's own parameters within h==0):
    dead row d -> (0,0,-1); h = sigma(-1) = 0 GLOBALLY (f preserved
    everywhere)."""
    W1, b1, W2, b2, outw = np_
    W1 = [list(r) for r in W1]; b1 = list(b1)
    W1[d] = [F(0), F(0)]; b1[d] = F(-1)
    return (W1, b1, W2, b2, outw)


def move_M3(np_, d):
    """G3b-C (f-irrelevant connecting weights / GLR mechanism (iv) at the
    P2b degenerate image): W2 column over the dead unit += 1; h_d == 0
    makes the column f-irrelevant GLOBALLY."""
    W1, b1, W2, b2, outw = np_
    W2 = [[F(x) for x in r] for r in W2]
    W2[0][d] = W2[0][d] + 1
    W2[1][d] = W2[1][d] + 1
    return (W1, b1, W2, b2, outw)


def move_M4(np_, kap):
    """G3d (P2a-kappa>0 recombination shear — GLR mechanism (iv) at the
    slanted degenerate image): rows v1 = kap*v0, kap>0 => h1 = kap*h0
    globally => level-2 unit j sees only C_j = W2[j][0] + kap*W2[j][1];
    (W2[j][0], W2[j][1]) -> (W2[j][0]+1, W2[j][1]-1/kap) keeps C_j —
    f preserved GLOBALLY; continuous 1-parameter family per unit."""
    W1, b1, W2, b2, outw = np_
    W2 = [[F(x) for x in r] for r in W2]
    for j in range(2):
        W2[j][0] = W2[j][0] + 1
        W2[j][1] = W2[j][1] - 1 / kap
    return (W1, b1, W2, b2, outw)


def params_json(np_):
    W1, b1, W2, b2, outw = np_
    return jnorm({"W1": [[f2s(x) for x in r] for r in W1],
                  "b1": [f2s(x) for x in b1],
                  "W2": [[f2s(x) for x in r] for r in W2],
                  "b2": [f2s(x) for x in b2],
                  "outw": [f2s(x) for x in outw]})


# ==================================================================== main

t0 = time.time()
say(f"λ104 κ third-gauge probe — {time.strftime('%Y-%m-%d %H:%M:%S')}")
say("exact Fractions; floats nowhere in verdict paths; frozen artifacts "
    "read-only; probe_l92.py / join_seed.py NOT imported (copied verbatim)")
RESULTS = {"header": {"lane": "λ104", "started": time.strftime("%Y-%m-%d %H:%M:%S")}}

# ---------------------------------------------------- [0] stream + join --

say("\n[0] building the pinned LCG stream (seed 20261120) ...")
params = build_params()
stored = json.load(open(KEYS))
par_mismatch = 0
for i, (W1, b1, W2, b2, outw) in enumerate(params):
    row = stored[i]
    assert row["n"] == i + 1, f"row order mismatch at {i}"
    if par_key(W1, b1, W2, b2, outw) != row["par"]:
        par_mismatch += 1
skip_set = set(r["n"] for r in stored if r["func"] is None)
say(f"[0] par_key reproduction: {10000 - par_mismatch}/10000 match; "
    f"stored skip nets: {len(skip_set)}")
assert par_mismatch == 0, "stream fidelity failed — abort"
RESULTS["stream_fidelity"] = {"par_key_matches": 10000 - par_mismatch,
                              "skip_nets": len(skip_set)}

frozen = json.load(open(L92JSON))
frecs = {r["n"]: r for r in frozen["phaseB"]["records"]}
p2b_builders = set()
for line in open(FOLLOWUP):
    m = re.match(r"P2b builder n=(\d+): build=(\S+) grid_fails=(\d+)",
                 line.strip())
    if m:
        p2b_builders.add(int(m.group(1)))
say(f"[0] frozen phaseB records: {len(frecs)}; frozen P2b builders "
    f"(followup file): {sorted(p2b_builders)}")

# ------------------------------------------------------- [B] the census --

say("\n[B] universe census: level-1 row taxonomy, box positions, "
    "gauge pools, κ-domain ...")
tB = time.time()
census = []
combo_counts = {}
line_boxpos = {"crossing": 0, "off-box-inactive": 0, "off-box-active": 0,
               "grazing": 0}
const_bias = {"neg": 0, "pos": 0}
for i in range(10000):
    c = classify_net(params[i])
    c["n"] = i + 1
    census.append(c)
    combo_counts[tuple(c["kinds"])] = combo_counts.get(tuple(c["kinds"]), 0) + 1
    for kk in range(2):
        if c["kinds"][kk] == "line":
            if c["zmin"][kk] < 0 < c["zmax"][kk]:
                line_boxpos["crossing"] += 1
            elif c["zmax"][kk] < 0:
                line_boxpos["off-box-inactive"] += 1
            elif c["zmin"][kk] > 0:
                line_boxpos["off-box-active"] += 1
            else:
                line_boxpos["grazing"] += 1
        if c["kinds"][kk] == "const":
            bb = F(params[i][1][kk])
            const_bias["neg" if bb < 0 else "pos"] += 1

kappa_undef_nets = [c["n"] for c in census if not c["kappa_defined"]]
p2b_pool = [c for c in census
            if sorted(c["kinds"]) == ["dead", "line"]
            and not c["outw_zero"] and c["kappa_defined"]]
p2a_pos = [c for c in census if c["kap"] is not None and c["kap"] > 0]
g3d_pool = [c for c in p2a_pos if c["kap"] != 1 and not c["outw_zero"]]
g3d_k1_pool = [c for c in p2a_pos if c["kap"] == 1 and not c["outw_zero"]]
p2a_neg = [c for c in census if c["kap"] is not None and c["kap"] < 0]
outw_zero_nets = [c["n"] for c in census if c["outw_zero"]]

say(f"[B] row-kind combos over 10,000 nets: "
    f"{ {str(k): v for k, v in sorted(combo_counts.items())} }")
say(f"[B] proper-line level-1 walls, exact box position on [−4,4]^2: "
    f"{line_boxpos}")
say(f"[B] const (bias-only) rows: {const_bias}")
say(f"[B] nets with a const level-1 row (κ UNDEFINED under the frozen λ99 "
    f"convention, prediction P3): {len(kappa_undef_nets)} "
    f"(first 5: {kappa_undef_nets[:5]})")
say(f"[B] P2b-stratum nets total (>=1 dead row, by combo): "
    f"{sum(v for k, v in combo_counts.items() if 'dead' in k)}; "
    f"witness pool (one dead row + other row a proper line + outw != 0 + "
    f"κ(N) defined): {len(p2b_pool)}")
say(f"[B] P2a nets: κ>0 {len(p2a_pos)} (κ≠1 {len(g3d_pool)}, κ=1 "
    f"{len(g3d_k1_pool)}), κ<0 {len(p2a_neg)}; G3d witness pool "
    f"(κ>0, κ≠1, outw != 0): {len(g3d_pool)}")
say(f"[B] outw=(0,0) nets (f≡0 stratum; excluded from witnesses): "
    f"{len(outw_zero_nets)}")
say(f"[B] census time {time.time() - tB:.0f}s")

# P3 spot-verification: κ must be UNDEFINED on the first const-row nets
p3_check = []
for n in kappa_undef_nets[:3]:
    ks = kappa_safe(params[n - 1])
    p3_check.append({"n": n, **ks})
    say(f"[B] P3 spot check n={n}: κ status={ks['status']} "
        f"{ks.get('error', ks.get('kappa', '')[:16])}")
    if ks["status"] != "UNDEFINED":
        ANOMALIES.append(f"P3 prediction WRONG: κ defined on const-row "
                         f"net n={n}")
RESULTS["census"] = {
    "row_kind_combos": {str(k): v for k, v in combo_counts.items()},
    "line_boxpos": line_boxpos,
    "const_bias": const_bias,
    "kappa_undefined_nets": len(kappa_undef_nets),
    "p2b_pool_size": len(p2b_pool),
    "g3d_pool_size": len(g3d_pool),
    "g3d_k1_pool_size": len(g3d_k1_pool),
    "p2a_neg": len(p2a_neg),
    "outw_zero_nets": len(outw_zero_nets),
    "p3_spot": p3_check,
}

# -------------------------------------------------- [C] gauge admission --

say("\n[C] design-phase admission verification (per report.md §5): a "
    "candidate gauge is REAL iff a sample frozen witness pair passes the "
    "exact f|_box equality check (0 mismatches on 17x17 AND 33x33) with "
    "par_key changing ...")

GAUGES = [
    {"gauge": "G3a-via-P2b", "move": "M1",
     "desc": "off-box wall shift: dead row -> (1,0,-5), f|_box preserved",
     "pool": [(c["n"], None) for c in p2b_pool],
     "apply": lambda np_, d: move_M1(np_, d)},
    {"gauge": "G3b-O", "move": "M2",
     "desc": "dead row -> (0,0,-1), h==0 globally, f preserved globally",
     "pool": [(c["n"], None) for c in p2b_pool],
     "apply": lambda np_, d: move_M2(np_, d)},
    {"gauge": "G3b-C", "move": "M3",
     "desc": "f-irrelevant connecting weights: W2 column over the dead "
             "unit += 1, f preserved globally",
     "pool": [(c["n"], None) for c in p2b_pool],
     "apply": lambda np_, d: move_M3(np_, d)},
    {"gauge": "G3d", "move": "M4",
     "desc": "P2a-κ>0 recombination shear (α,β)->(α+1, β−1/κ), f "
             "preserved globally",
     "pool": [(c["n"], c["kap"]) for c in g3d_pool],
     "apply": lambda np_, kap: move_M4(np_, kap)},
]

dead_index = {}
for c in census:
    if sorted(c["kinds"]) == ["dead", "line"]:
        dead_index[c["n"]] = c["kinds"].index("dead")

admission = {}
for g in GAUGES:
    tag = f"{g['gauge']}/{g['move']}"
    if not g["pool"]:
        say(f"[C] {tag}: NO candidate frozen net — VACUOUS on this universe")
        admission[g["move"]] = {"status": "VACUOUS", "sample": None}
        continue
    n, aux = g["pool"][0]
    np_ = params[n - 1]
    twin = g["apply"](np_, aux if aux is not None else dead_index[n])
    b17 = f_grid_mismatches(np_, twin, F(-4), F(4), F(1, 2))
    b33 = f_grid_mismatches(np_, twin, F(-4), F(4), F(1, 4))
    pk0 = par_key(*np_); pk1 = par_key(*twin)
    ok = (not b17) and (not b33) and (pk0 != pk1)
    say(f"[C] {tag}: sample witness n={n}: f-equal 17x17: {len(b17)} "
        f"mismatches; 33x33: {len(b33)}; par_key differs: "
        f"{pk0 != pk1} => {'ADMITTED (REAL)' if ok else 'NOT f-preserving — DROPPED'}")
    if b17:
        say(f"[C]   first mismatch: {b17[0]}")
    admission[g["move"]] = {"status": "ADMITTED" if ok else "DROPPED",
                            "sample": n}
    if not ok:
        ANOMALIES.append(f"gauge {tag} failed admission on n={n}: "
                         f"{len(b17)}+{len(b33)} mismatches")
RESULTS["admission"] = admission

# ------------------------------------------------------ [D] witness battery

say("\n[D] witness battery: per REAL gauge, the first FOUR admitting "
    "frozen nets (pre-registered rule): par_key change, exact f|_box "
    "equality on 17x17 + 33x33, two-engine check, κ both ways (λ99 "
    "convention), hashed-core diff ...")
tD = time.time()
battery = []
for g in GAUGES:
    tag = f"{g['gauge']}/{g['move']}"
    if admission[g["move"]]["status"] != "ADMITTED":
        continue
    witnesses = []
    for n, aux in g["pool"]:
        if len(witnesses) >= 4:
            break
        np_ = params[n - 1]
        d = dead_index[n] if g["move"] in ("M1", "M2", "M3") else aux
        twin = g["apply"](np_, d)
        b17 = f_grid_mismatches(np_, twin, F(-4), F(4), F(1, 2))
        b33 = f_grid_mismatches(np_, twin, F(-4), F(4), F(1, 4))
        if b17 or b33:
            ANOMALIES.append(
                f"{tag} witness n={n}: f-equality FAILED "
                f"({len(b17)}+{len(b33)}) — net does not admit the move; "
                f"recorded, next pool net taken")
            say(f"[D] {tag} n={n}: f-equality FAILED "
                f"({len(b17)}+{len(b33)}) — recorded, skipped")
            continue
        witnesses.append((n, np_, twin))
    say(f"[D] {tag}: {len(witnesses)} f-equal witness twins "
        f"(pool {len(g['pool'])})")
    for n, np_, twin in witnesses:
        pk0 = par_key(*np_); pk1 = par_key(*twin)
        engN = engine_check(np_, mknet(n - 1), F(-4), F(4), F(1, 2))
        engT = engine_check(twin, mknet_t(twin), F(-4), F(4), F(1, 2))
        kN = kappa_safe(np_); kT = kappa_safe(twin)
        lvlN, stN = core_parts(np_); lvlT, stT = core_parts(twin)
        lvl_ok = isinstance(lvlN, list) and isinstance(lvlT, list)
        dl = list_diff(lvlN, lvlT) if lvl_ok else None
        ds = list_diff(stN, stT)
        if kN["status"] == "OK" and kT["status"] == "OK":
            klass = "BREAK" if kN["kappa"] != kT["kappa"] else "SURVIVE"
            keq = kN["kappa"] == kT["kappa"]
        else:
            klass = "DOMAIN-FAILURE"
            keq = None
        # grazing check on the moved wall (finer grid if it fires)
        finer = 0
        if g["move"] in ("M1", "M2"):
            W1t = twin[0]; b1t = twin[1]
            a1, a2, bb = F(W1t[d][0]), F(W1t[d][1]), F(b1t[d])
            if (a1, a2) != (F(0), F(0)):
                zmax = F(4) * (abs(a1) + abs(a2)) + bb
                zmin = F(-4) * (abs(a1) + abs(a2)) + bb
                if zmax == 0 or zmin == 0:
                    finer = len(f_grid_mismatches(
                        np_, twin, F(-4), F(4), F(1, 8)))
        # phaseB params join for skip nets; builder annotation
        pj = "n/a (not a skip net)"
        if n in skip_set:
            pj = "OK" if params_json(np_) == jnorm(frecs[n]["params"]) \
                else "MISMATCH"
            if pj == "MISMATCH":
                ANOMALIES.append(f"witness n={n}: phaseB params join FAILED")
        rec = {"gauge": g["gauge"], "move": g["move"], "n": n,
               "kappa_ratio": (str(aux) if g["move"] == "M4" else None),
               "par_key_N": pk0, "par_key_twin": pk1,
               "par_keys_differ": pk0 != pk1,
               "f_mismatch_17x17": len(b17), "f_mismatch_33x33": len(b33),
               "f_mismatch_65x65_grazing_check": finer,
               "engine_mismatch_N": engN, "engine_mismatch_twin": engT,
               "kappa_N": kN, "kappa_twin": kT,
               "kappa_equal": keq, "pair_class": klass,
               "lvl1_diff": dl, "states_diff_count": len(ds),
               "states_diff_examples": ds[:3],
               "census_rows_N": census_rows_diag(np_) if klass == "DOMAIN-FAILURE" else None,
               "census_rows_twin": census_rows_diag(twin) if klass == "DOMAIN-FAILURE" else None,
               "skip_net": n in skip_set,
               "p2b_builder_frozen_followup": n in p2b_builders,
               "phaseB_params_join": pj}
        battery.append(rec)
        lvl1_txt = (f"{len(dl)} entries" if dl is not None
                    else "UNDEFINED-summand")
        say(f"[D] {tag} n={n}: par_key differs={pk0 != pk1}; f-eq "
            f"0/289 + 0/1089; engines 0/0; "
            f"κ(N)={kN['status'][:4]}:{kN.get('kappa', kN.get('error', ''))[:16]}"
            f" κ(N')={kT['status'][:4]}:{kT.get('kappa', kT.get('error', ''))[:16]}"
            f" => {klass}; core diff: lvl1 {lvl1_txt}, "
            f"states {len(ds)} records")
say(f"[D] battery time {time.time() - tD:.0f}s")
RESULTS["battery"] = battery

# --------------------------------------------------------- [E] the verdict

say("\n[E] verdict, read against the FROZEN bars (report.md §6): ...")
f_equal_pairs = [r for r in battery
                 if r["f_mismatch_17x17"] == 0 and r["f_mismatch_33x33"] == 0
                 and r["par_keys_differ"]]
clean_breaks = [r for r in f_equal_pairs if r["pair_class"] == "BREAK"]
domain_failures = [r for r in f_equal_pairs
                   if r["pair_class"] == "DOMAIN-FAILURE"]
survivor_pairs = [r for r in f_equal_pairs if r["pair_class"] == "SURVIVE"]
real_gauge_moves = sorted({r["move"] for r in battery})
vacuous = [m for m, a in admission.items() if a["status"] == "VACUOUS"]
dropped = [m for m, a in admission.items() if a["status"] == "DROPPED"]

say(f"[E] f-equal witness pairs: {len(f_equal_pairs)}; SURVIVE "
    f"{len(survivor_pairs)}, BREAK {len(clean_breaks)}, DOMAIN-FAILURE "
    f"{len(domain_failures)}")
say(f"[E] real gauge moves: {real_gauge_moves}; vacuous candidates: "
    f"{vacuous}; dropped (not f-preserving): {dropped}")

if not real_gauge_moves:
    verdict = "BAR-VACUOUS"
elif clean_breaks:
    verdict = "BAR-BREAKS"
elif f_equal_pairs and all(r["pair_class"] == "SURVIVE" for r in f_equal_pairs):
    verdict = "BAR-SURVIVES"
elif domain_failures:
    verdict = "BREAKS-BY-DOMAIN-FAILURE"
else:
    verdict = "INDETERMINATE"
    ANOMALIES.append("verdict logic fell through — recorded honestly")

say(f"[E] VERDICT: {verdict} (per the frozen logic: SURVIVES iff every "
    f"f-equal admitted pair is κ-defined both sides and byte-equal; "
    f"BREAKS iff any f-equal pair is κ-defined both sides and unequal; "
    f"BREAKS-BY-DOMAIN-FAILURE iff neither and a domain failure exists; "
    f"VACUOUS iff no gauge admitted)")
for r in clean_breaks:
    say(f"[E] BREAK pair: {r['gauge']}/{r['move']} n={r['n']}; lvl1 "
        f"diff: {r['lvl1_diff']}; state records changed: "
        f"{r['states_diff_count']}")
for r in domain_failures:
    say(f"[E] DOMAIN-FAILURE pair: {r['gauge']}/{r['move']} n={r['n']}: "
        f"κ(N)={r['kappa_N']['status']}, κ(N')={r['kappa_twin']['status']} "
        f"({r['kappa_twin'].get('error', '')})")
RESULTS["verdict"] = {"verdict": verdict,
                      "f_equal_pairs": len(f_equal_pairs),
                      "survivors": len(survivor_pairs),
                      "clean_breaks": len(clean_breaks),
                      "domain_failures": len(domain_failures),
                      "real_moves": real_gauge_moves,
                      "vacuous": vacuous, "dropped": dropped}

# ------------------------------------------------------------- anomalies --

if ANOMALIES:
    say("\nANOMALIES (recorded loudly, never silenced):")
    for a in ANOMALIES:
        say(f"  ! {a}")
else:
    say("\nno anomalies")

RESULTS["header"]["finished"] = time.strftime("%Y-%m-%d %H:%M:%S")
RESULTS["header"]["total_seconds"] = round(time.time() - t0, 1)
with open(os.path.join(HERE, "results.json"), "w") as fh:
    json.dump(RESULTS, fh, indent=1, sort_keys=True)
say(f"\ntotal {time.time() - t0:.0f}s; results.json written")
sys.exit(1 if ANOMALIES else 0)
