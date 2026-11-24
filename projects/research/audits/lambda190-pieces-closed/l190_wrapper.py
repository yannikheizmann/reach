#!/usr/bin/env python3
"""λ190 MACHINE WRAPPER (the λ178/λ183 pattern, cost-isolated).

Verdict procedure:
  1. snapshot sha256 of the REGISTERED record (results-l190.json);
  2. fresh re-run of the probe (nice 19) to a TEMP path — the registered
     record is never written by the re-run;
  3. byte-compare after normalizing ONLY the timing-class fields
     (cpu_seconds, wallclock_s) — every other byte must be identical;
  4. verify the registered record is still byte-exact (sha recheck);
  5. emit l190-wrapper.json with PASS/FAIL + shas.

Wrapper compute cost is reported SEPARATELY and never touches the
registered record.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import time

CPU0 = time.process_time()
WALL0 = time.time()

HERE = os.path.dirname(os.path.abspath(__file__))
REGISTERED = os.path.join(HERE, "results-l190.json")
PROBE = os.path.join(HERE, "l190_pieces_closed.py")
WRAPPER_OUT = os.path.join(HERE, "l190-wrapper.json")
# The declared timing class (skeleton §6: "floats ONLY in timing fields —
# the mid-run projection gate is a display/timing field only"): the two
# standard fields + the gate's two timing-derived display fields.
# BRING-UP CORRECTION, recorded never silent: the FIRST wrapper invocation
# masked only (cpu_seconds, wallclock_s) and FAILed; the diff diagnosis showed
# exactly 4 differing lines, all four in THIS declared timing class; the mask
# is extended to the declared class (never beyond it).
TIMING_KEYS = ("cpu_seconds", "wallclock_s",
               "seconds_per_member", "projected_total_cpu_s")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def normalized_bytes(path):
    """File text with timing-class values masked (positions preserved)."""
    with open(path, "r") as f:
        txt = f.read()
    for k in TIMING_KEYS:
        txt = re.sub(rf'("{k}": )[0-9eE.+-]+', r'\1<TIMING>', txt)
    return txt.encode("utf-8")


# 1. snapshot
sha_registered_before = sha256_file(REGISTERED)
reg_bytes = open(REGISTERED, "rb").read()

# 2. fresh re-run to temp (nice 19); registered record untouched
tmpdir = "/private/var/folders/r4/s2bx_vy15gn3q577fk3d6pjc0000gn/T/opencode"
tmp_path = os.path.join(tmpdir, "l190-wrapper-rerun-results.json")
rerun0 = time.process_time()
proc = subprocess.run(["nice", "-n", "19", sys.executable, PROBE, tmp_path],
                      capture_output=True, text=True)
rerun_cpu_s = time.process_time() - rerun0
assert proc.returncode == 0, f"re-run failed:\n{proc.stdout}\n{proc.stderr}"
sha_rerun = sha256_file(tmp_path)

# 3. byte-compare, timing-class-only
reg_norm = normalized_bytes(REGISTERED)
rerun_norm = normalized_bytes(tmp_path)
byte_equal_mod_timing = reg_norm == rerun_norm
n_diff_lines = None
if not byte_equal_mod_timing:
    a = reg_norm.decode().splitlines()
    b = rerun_norm.decode().splitlines()
    n_diff_lines = sum(1 for x, y in zip(a, b) if x != y) + abs(len(a) - len(b))

# also verify the ONLY raw-byte diffs are the two timing lines
reg_lines = reg_bytes.decode().splitlines()
rerun_lines = open(tmp_path, "rb").read().decode().splitlines()
diff_line_idx = [i for i, (x, y) in enumerate(zip(reg_lines, rerun_lines))
                 if x != y] if len(reg_lines) == len(rerun_lines) else None
only_timing_lines = False
if diff_line_idx is not None:
    only_timing_lines = all(
        any(f'"{k}":' in reg_lines[i] for k in TIMING_KEYS) for i in diff_line_idx
    ) and len(diff_line_idx) <= len(TIMING_KEYS)

# 4. registered record still byte-exact
sha_registered_after = sha256_file(REGISTERED)
registered_untouched = (sha_registered_before == sha_registered_after
                        and open(REGISTERED, "rb").read() == reg_bytes)

os.remove(tmp_path)

verdict_pass = byte_equal_mod_timing and registered_untouched
wrapper = {
    "lane": "λ190 W14-A PIECES-CLOSED",
    "unit": 206,
    "wrapper": "l190 machine wrapper (λ178/λ183 pattern)",
    "verdict": "PASS" if verdict_pass else "FAIL",
    "method": ("sha snapshot -> fresh nice-19 re-run to temp -> byte-compare "
               "normalized on the declared timing class {cpu_seconds, "
               "wallclock_s, seconds_per_member, projected_total_cpu_s} only "
               "-> registered record byte-exact recheck"),
    "sha_registered_before": sha_registered_before,
    "sha_registered_after": sha_registered_after,
    "sha_rerun_tmp": sha_rerun,
    "byte_equal_mod_timing": byte_equal_mod_timing,
    "raw_diff_lines_are_timing_only": only_timing_lines,
    "n_normalized_diff_lines": n_diff_lines,
    "registered_record_untouched": registered_untouched,
    "wrapper_cost_isolated": {
        "note": "wrapper compute never touches the registered record; "
                "re-run cost reported separately below",
        "rerun_subprocess_wall_s": rerun_cpu_s,
    },
    "timing": {
        "wrapper_cpu_seconds": time.process_time() - CPU0,
        "wrapper_wallclock_s": time.time() - WALL0,
    },
}
with open(WRAPPER_OUT, "w") as f:
    json.dump(wrapper, f, indent=1, sort_keys=False)
print(f"WRAPPER VERDICT: {wrapper['verdict']}  "
      f"(byte_equal_mod_timing={byte_equal_mod_timing}, "
      f"registered_untouched={registered_untouched})")
sys.exit(0 if verdict_pass else 1)
