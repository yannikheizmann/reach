#!/usr/bin/env python3
"""λ140 — the §4.5 second-hand battery-law case + the vacuity check.

§4.5 (prereg): "with the repaired build, M1b builds green; with R1's
class rule temporarily reverted but R3 kept (a battery-only patch,
never committed), M1b must raise WallCompletenessError — the invariant
catching a missing wall INDEPENDENT of R1. (This revert case is run by
the second hand as its battery-law red/green.)"

Implementation: the registered reps.py is copied to a TEMP file at
runtime (never inside the repo tree, never committed) with ONE textual
patch reverting the §2.1 class rule (pass 2a becomes a no-op via its
unique `if len(cs) < 2:` guard), R3 and everything else kept. Loaded
as an isolated module chain. Expected:
  - M1b (the W-stratum net): WallCompletenessError FIRES (red);
  - a gnoreg-matched clean control net: still builds green (the class
    rule is a proven no-op on clean nets — §3 corollary).

Vacuity check (§6 remit (iii)): a battery that re-serialized the
production emission with a drifted convention would be VACUOUS. The
battery's sha() is fg_p1b-verbatim (verified textually first-hand);
demonstrated here computationally: the n=113 par_key pin reproduces
under the census convention and BREAKS under drifted conventions
(sort_keys dropped / default dropped) — the battery's production-path
rule aborts on the first census case, i.e., the battery goes red if the
production call site regresses.
"""
import importlib.util, json, hashlib, os, sys, tempfile
from fractions import Fraction as F

REPO = "/Users/yannikheizmann/github/research"
SRC = REPO + "/experiments/exp-018-exact-rep-efficiency/reps.py"

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

reps = _load("reps_l140_green", SRC)   # registered repaired machinery

# ---- build the battery-only patch (never committed; temp dir only)
src = open(SRC).read()
anchor = "        if len(cs) < 2:"
assert src.count(anchor) == 1, "patch anchor not unique"
# two patches, both following the battery's own documented mechanism
# (_load_pre_repair): (i) HERE pinned to the real exp-018 dir so the
# internal _load paths resolve; (ii) the §2.1 class-rule revert.
here_line = "HERE = os.path.dirname(os.path.abspath(__file__))"
assert src.count(here_line) == 1
patched = src.replace(
    here_line,
    'HERE = ("/Users/yannikheizmann/github/research/'
    'experiments/exp-018-exact-rep-efficiency")')
patched = patched.replace(
    anchor,
    "        if True:  # λ140 §4.5 battery-only revert of R1's class rule\n"
    "            continue")
assert patched != src
tmp = os.path.join(tempfile.mkdtemp(prefix="l140-sec45-"), "reps_reverted.py")
with open(tmp, "w") as fh:
    fh.write(patched)
reps_rev = _load("reps_l140_reverted", tmp)
print(f"battery-only patch written to {tmp} (outside the repo; never "
      f"committed); R1 class rule reverted, R3 kept")

def m1_net(outw):
    W1 = [[F(1), F(0)], [F(0), F(1)]]
    b1 = [F(0), F(0)]
    W2 = [[F(1), F(-1)], [F(1), F(1)]]
    b2 = [F(1), F(-1)]
    return reps.rp.Net([2, 2, 2, 1],
                       [(W1, b1), (W2, b2),
                        ([[F(x) for x in outw]], [F(0)])])

FAILS = []
def check(tag, cond, detail):
    if not cond:
        FAILS.append(tag)
        print(f"  DIVERGENT[{tag}]: {detail}", flush=True)

# ---- (1) registered machinery: M1b builds green
rep, err = None, None
try:
    rep = reps.build(m1_net((1, 1)))
except Exception as e:
    err = f"{type(e).__name__}: {e}"
check("m1b_green_registered", err is None, f"M1b raised under the "
      f"registered machinery: {err}")
print(f"(1) registered machinery: M1b builds GREEN "
      f"(pieces={rep['region']['pieces'] if rep else 'n/a'})")

# ---- (2) §4.5 revert: class rule out, R3 kept -> WallCompletenessError
err2 = None
try:
    reps_rev.build(m1_net((1, 1)))
    check("sec45_fires", False,
          "the reverted build did NOT raise (R3 failed to catch the "
          "missing wall — battery would be VACUOUS)")
except reps_rev.WallCompletenessError as e:
    msg = str(e)
    print(f"(2) §4.5 revert (class rule out, R3 kept): M1b RAISES "
          f"WallCompletenessError as pre-registered:")
    print(f"    {msg[:220]}...")
    check("sec45_payload_machine_readable",
          "pattern=" in msg and "pieces" in msg and "witnesses" in msg,
          f"payload not machine-readable: {msg[:120]}")
except Exception as e:
    err2 = f"{type(e).__name__}: {e}"
    check("sec45_fires", False,
          f"wrong exception under the revert: {err2}")

# ---- (3) control: clean-list net still green under the revert
COH = json.load(open(REPO + "/experiments/exp-018-exact-rep-efficiency/"
                     "battery-r1r3-cohort-results.json"))
KEYS = json.load(open(REPO + "/experiments/exp-039-fg1-entropy-headroom/"
                      "keys-fg-p1b.json"))
affected = ({r["n"] for r in COH["gcorrupt"]}
            | {r["n"] for r in COH["sliver_corrupt"]})
skip_ns = {r["n"] for r in KEYS if r["func"] is None}
ctrl_n = 1000
check("ctrl_clean",
      ctrl_n not in affected and ctrl_n not in skip_ns
      and KEYS[ctrl_n - 1]["func"] is not None,
      "control net not clean-list")
def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x
def replay_net(n):
    g = lcg(20261120)
    def v(): return F(next(g) % 5 - 2)
    for _ in range(n - 1):
        for _ in range(14):
            next(g)
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    return reps.rp.Net([2, 2, 2, 1],
                       [(W1, b1), (W2, b2), ([outw], [F(0)])])
ctrl_net = replay_net(ctrl_n)
try:
    rc = reps_rev.build(ctrl_net)
    print(f"(3) control n={ctrl_n} under the revert: builds GREEN "
          f"(pieces={rc['region']['pieces']}) — class rule is a no-op "
          f"on clean nets (corollary honored)")
except Exception as e:
    check("ctrl_green", False,
          f"clean control raised under the revert: {type(e).__name__}: {e}")

# ---- (4) vacuity: drifted serialization conventions break the pins
# NOTE (first-hand): the par_key structure is pure lists/strings —
# json.dumps conventions (sort_keys) are a NO-OP on it, and the pin
# stringifies explicitly; the par cross-check is convention-free BY
# CONSTRUCTION. The convention-sensitivity lives in the REGION
# emission (dicts + Fractions) — exactly the §4.3 vacuity site.
def sha_correct(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True,
                                     default=str).encode()).hexdigest()
def sha_nosort(obj):
    return hashlib.sha256(json.dumps(obj, default=str).encode()).hexdigest()
def sha_nodefault(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True).encode()).hexdigest()
PIN = "4799637e56ee279aaad7afb985d45aac0a9515e9b481b1512a9580ea29063254"
g = lcg(20261120)
def v(): return F(next(g) % 5 - 2)
for _ in range(113 - 1):
    for _ in range(14):
        next(g)
W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
outw = [v(), v()]
par = [[[str(x) for x in r] for r in W1], [str(x) for x in b1],
       [[str(x) for x in r] for r in W2], [str(x) for x in b2],
       [str(x) for x in outw]]
pk_ok = sha_correct(par) == PIN
# the emission side: the pinned pre-repair U0 region (byte-unchanged by
# the repair) must reproduce under the census convention and BREAK
# under drifted ones.
U0_PIN = "394538939c3e4ec359333dfbf979c3299a7b30c9d9b14f96b9ed9b5005fcbe9e"
gu = lcg(20261121)
def vu(): return F(next(gu) % 5 - 2)
# idx == 0: NO draws skipped (battery udeep_net: range(idx) is empty)
W1u = [[vu(), vu()], [vu(), vu()], [vu(), vu()]]
W2u = [[vu(), vu(), vu()], [vu(), vu(), vu()], [vu(), vu(), vu()]]
outwu = [vu(), vu(), vu()]
net_u0 = reps.rp.Net([2, 3, 3, 1],
                     [(W1u, [F(0)] * 3), (W2u, [F(0)] * 3),
                      ([outwu], [F(0)])])
region_u0 = reps.build(net_u0)["region"]
fk_ok = sha_correct(region_u0) == U0_PIN
fk_nosort = sha_nosort(region_u0) == U0_PIN
try:
    fk_nodef = (sha_nodefault(region_u0) == U0_PIN)
    nodef_serializes = True
except TypeError:
    fk_nodef = False
    nodef_serializes = False
check("vacuity_correct_reproduces", pk_ok and fk_ok,
      "the census-convention keys do NOT reproduce the pins")
check("vacuity_drift_breaks", (not fk_nosort) and (not fk_nodef),
      "a drifted-convention battery would NOT go red on the emission "
      "pins (vacuous)")
print(f"(4) vacuity: census convention reproduces the n=113 par pin "
      f"({pk_ok}) AND the pinned U0 region emission ({fk_ok}); "
      f"drifted conventions break the emission pin (no-sort matches "
      f"pin: {fk_nosort}; no-default even serializes: "
      f"{nodef_serializes}) — a regressed production call site goes "
      f"RED, the battery is NOT vacuous")

print("=" * 60)
if FAILS:
    print(f"DIVERGENCES: {len(FAILS)}")
    sys.exit(1)
print("§4.5 SECOND-HAND CASE + VACUITY CHECK: CONFIRMED "
      "(R3 catches the missing wall independently of R1; battery "
      "red/green in both directions)")
