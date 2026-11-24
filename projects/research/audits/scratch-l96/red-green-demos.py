#!/usr/bin/env python3
"""λ96 RED/GREEN demonstrations (the production-path battery law's
accepted first-hand method).  Each mutation is applied to a FRESH
import of the executor module and must make the battery FAIL; the
unmutated module is green (verified separately)."""
import copy
import importlib.util
import json
import subprocess
import sys
from fractions import Fraction as F

PATH = "experiments/exp-054-h016-trained-differential/run_exp054.py"


def fresh():
    spec = importlib.util.spec_from_file_location("run_exp054_red", PATH)
    mod = importlib.util.module_from_spec(spec)
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(mod)
    return mod


def run_battery_expect_failure(label, mutate):
    mod = fresh()
    mutate(mod)
    try:
        mod.battery(log=lambda s: None)
    except AssertionError as e:
        msg = str(e)
        print("RED  [%s]: battery FAILED as required -> %s"
              % (label, msg[:160]))
        return True
    except TypeError as e:
        print("RED  [%s]: battery CRASHED as required -> %s"
              % (label, str(e)[:160]))
        return True
    print("RED-DEFECT [%s]: battery stayed GREEN under the deliberate "
          "break — VACUOUS case, must be fixed!" % label)
    return False


ok = True

# R2: frozen-record join (production read path) — corrupt final_mse
def m_join(mod):
    r3 = copy.deepcopy(mod.run3())
    r3["trained"]["pwl3-a0-s0"]["final_mse"] = \
        r3["trained"]["pwl3-a0-s0"]["final_mse"] + 1.0
    mod._RUN3 = r3
ok &= run_battery_expect_failure("R2 join: perturbed frozen final_mse",
                                 m_join)

# R3: delta arithmetic — reintroduce the rho bug (2*(hi-lo) vs 2*hi)
def m_delta(mod):
    orig = mod.transfer_constants

    def buggy(Ws, bs, lo, hi):
        out = dict(orig(Ws, bs, lo, hi))
        # rho was 2*hi; the bug variant uses 2*(hi-lo) (double):
        factor = F(2 * (hi - lo)) / F(2 * hi)
        out["delta"] = out["eps1"] * 0  # placeholder, not used below
        return out
    # simpler: swap delta_box directly with an off-by-variant:
    mod.delta_box = lambda Ws, bs, lo, hi: orig(Ws, bs, lo, hi)["delta"] \
        * F(2 * (hi - lo)) / F(2 * hi)
ok &= run_battery_expect_failure(
    "R3 delta: rho-bug variant of delta_box (2*(hi-lo)/2*hi factor)",
    m_delta)

# R4: ground truth — net_eval dropping b3 == 7/13 (the route_eval
# defect mode) must break the b3 controls / hand-forward face
def m_net_eval(mod):
    orig = mod.e49.net_eval

    def drop_b3(net, x):
        v = orig(net, x)
        b3 = net.layers[2][1][0]
        if b3 == F(7, 13):
            return v - b3
        return v
    mod.e49.net_eval = drop_b3
    mod.net_eval = drop_b3
ok &= run_battery_expect_failure(
    "R4 net_eval: b3-dropping ground-truth wrapper", m_net_eval)

# R5: certificate engine — refine_certificate dropping one cell must
# break the coverage gate (production certificate path)
def m_refine(mod):
    orig = mod.e49.refine_certificate

    def drop_last(cells, U, V, M, fev, f00):
        return orig(cells[:-1], U, V, M, fev, f00)
    mod.e49.refine_certificate = drop_last
ok &= run_battery_expect_failure(
    "R5 refine_certificate: one cell dropped -> coverage gate",
    m_refine)

# R6: the LAUNCHED refusal (green demonstration of the refusal itself)
p = subprocess.run([sys.executable, PATH, "--launch"],
                    capture_output=True, text=True)
refused = ("REGISTERED NOT LAUNCHED" in (p.stdout + p.stderr)
           and p.returncode != 0)
print("GREEN [R6 launch refusal]: exit %d, message: %s"
      % (p.returncode, (p.stdout + p.stderr).strip()[:120]))
ok &= refused

print("\nALL RED/GREEN DEMONSTRATIONS OK" if ok
      else "\nSOME DEMONSTRATIONS FAILED")
sys.exit(0 if ok else 1)
