#!/usr/bin/env python3
# λ67 part 2: item-4 (print-only bug) + corrected item-5 sweep + HP-1 match fix.
import json, os, shutil, subprocess, importlib.util, io, contextlib
from fractions import Fraction as F

SCR = "/Users/yannikheizmann/github/research/audits/scratch-l67"
E030 = "/Users/yannikheizmann/github/research/experiments/exp-030-wall-carrier-outofsample"

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod
R = _load("run_exp029", "/private/var/folders/r4/s2bx_vy15gn3q577fk3d6pjc0000gn/T/opencode/fe1/run_exp029.py")
net_wnu, compare_nets = R.net_wnu, R.compare_nets
DIM2D, BBOX = R.DIM2D, R.BBOX

def log(*a): print(*a, flush=True)

# ---------- HP-1 corrected: alive set == grid points strictly inside open interval
log("=== HP-1 corrected wedge-life check ===")
def wedge_dim2(w, delta, nu):
    cons = list(BBOX)
    cons.append(((-w, F(0)), delta))
    cons.append(((F(0), F(-1)), F(0)))
    cons.append(((w, -nu), -delta))
    return DIM2D(cons)
for (w, nu) in [(F(3),F(3)), (F(1,2),F(1,3)), (F(-1,2),F(3)), (F(-3),F(4)), (F(1,2),F(1/1*0+1)) if False else (F(-1,2),F(4))]:
    if nu <= 0: continue
    grid = [F(k,2) for k in range(-60, 81)]
    alive = [d for d in grid if wedge_dim2(w, d, nu) == 2]
    expected = [d for d in grid if -2*abs(w) < d < 2*nu + 2*abs(w)]
    log(f"   w={w}, nu={nu}: alive==grid∩({-2*abs(w)},{2*nu+2*abs(w)}): {alive==expected}  "
        f"(alive {alive[0]}..{alive[-1]})")

# ---------- ITEM 4: print-only bug ----------
log("\n=== ITEM 4: determinism + inverted-condition variant ===")
os.makedirs(SCR + "/e4", exist_ok=True)
# faithful copy run
shutil.copy(E030 + "/run_exp030.py", SCR + "/e4/run_exp030.py")
r1 = subprocess.run(["python3", "run_exp030.py"], cwd=SCR + "/e4",
                    capture_output=True, text=True)
log("faithful rerun rc:", r1.returncode)
stored = json.load(open(E030 + "/results-e030.json"))
rerun = json.load(open(SCR + "/e4/results-e030.json"))
log("faithful rerun records == stored records:", rerun["records"] == stored["records"])
log("faithful rerun findings == stored findings:", rerun["findings"] == stored["findings"])
# rerun run-output adjudication lines vs frozen run-output.txt
frozen = open(E030 + "/run-output.txt").read()
mine = open(SCR + "/e4/run-output.txt").read()
log("full run-output identical to frozen:", mine == frozen)

# inverted-condition variant: replicate exec-1 bug — crossing miss print fires
# when changes EXIST (`if not cmp2["i_empty"]`) instead of when none exist.
src = open(E030 + "/run_exp030.py").read()
needle = """            if cmp2["i_empty"]:
                findings.append(
                    f"{name}: predicted wall {wl} crossing produced "
                    f"NO change (predicted-wall miss)")"""
assert needle in src
inv = src.replace(needle, """            if not cmp2["i_empty"]:
                findings.append(
                    f"{name}: predicted wall {wl} crossing produced "
                    f"NO change (predicted-wall miss)")""")
assert inv != src
open(SCR + "/e4/run_exp030_inv.py", "w").write(inv)
r2 = subprocess.run(["python3", "run_exp030_inv.py"], cwd=SCR + "/e4",
                    capture_output=True, text=True)
log("inverted-variant rc:", r2.returncode)
invout = json.load(open(SCR + "/e4/results-e030.json"))
log("inverted-variant records == stored records:", invout["records"] == stored["records"])
misses = [f for f in invout["findings"] if "predicted-wall miss" in f]
log(f"inverted-variant spurious miss findings: {len(misses)} (claimed 44)")
others = [f for f in invout["findings"] if "predicted-wall miss" not in f]
log(f"inverted-variant OTHER findings: {len(others)} (should be 0): {others[:3]}")
n_cross_fired = sum(1 for rec in invout["records"] for e in rec["crossings"] if not e["i_empty"])
log(f"crossings that actually fired: {n_cross_fired} (== spurious miss count: {n_cross_fired==len(misses)})")

# ---------- ITEM 5 corrected sweep ----------
log("\n=== ITEM 5 corrected completeness sweep (full precision) ===")
def predicted_walls(w, nu):
    ws = {2*abs(w), -2*abs(w)}
    if nu > 0: ws.add(2*nu + 2*abs(w))
    return sorted(ws)

def sweep(w, nu):
    lo0 = -(2*nu + 4*abs(w) + 4) if nu > 0 else -(4*abs(w) + 4)
    hi0 = (2*nu + 4*abs(w) + 4) if nu > 0 else (4*abs(w) + 4)
    walls = predicted_walls(w, nu)
    step = F(1,4)
    brackets = []
    k = lo0
    while k + step <= hi0:
        if not compare_nets(net_wnu(w, k, nu), net_wnu(w, k+step, nu))["i_empty"]:
            lo, hi = k, k+step
            for _ in range(14):
                mid = (lo+hi)/2
                if compare_nets(net_wnu(w, lo, nu), net_wnu(w, mid, nu))["i_empty"]:
                    lo = mid
                else:
                    hi = mid
            brackets.append((lo, hi))
        k += step
    # a wall exactly on a grid point produces two brackets sharing that point;
    # containment test: wall in [lo,hi] closed, and every bracket contains a wall
    ok = all(any(lo <= wl <= hi for wl in walls) for (lo, hi) in brackets)
    unexplained = [(str(lo), str(hi)) for (lo, hi) in brackets
                   if not any(lo <= wl <= hi for wl in walls)]
    # also each wall should be in some bracket
    covered = {wl for wl in walls for (lo, hi) in brackets if lo <= wl <= hi}
    log(f"   w={w}, nu={nu}: walls={[str(x) for x in walls]}; brackets={len(brackets)}; "
        f"all brackets explained: {ok}; all walls covered: {covered == set(walls)}")
    if unexplained:
        log(f"     *** UNEXPLAINED BRACKETS: {unexplained}")
    for (lo, hi) in brackets:
        log(f"       bracket [{lo}, {hi}] contains walls "
            f"{[str(wl) for wl in walls if lo <= wl <= hi]}")

sweep(F(5,4), F(7,5))
sweep(F(-5,4), F(1,10))
sweep(F(-7,3), F(9,2))
sweep(F(2,7), F(5,9))
sweep(F(9,5), F(-3,8))
log("\nDONE2")
