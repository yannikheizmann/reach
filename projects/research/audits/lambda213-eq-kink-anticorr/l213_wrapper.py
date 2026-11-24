#!/usr/bin/env python3
"""λ213 — the machine wrapper (the l178/λ192/λ206 idiom).

Protocol: snapshot the registered record (sha256) → re-run the UNMODIFIED
executor in an ISOLATED $TMPDIR sandbox (copied probe + copied substrates,
each copy sha-asserted byte-identical BEFORE the run; the executor's own
internal sha-pins re-verify the copies at load) → byte-compare the re-run
record against the registered record → re-hash the registered record
byte-unchanged → write the machine verdict record l213-wrapper.json.
The timing-class normalization clause is VACUOUS BY DESIGN: the registered
record carries NO timing fields (cost isolated in l213-cost.json — the λ206
structural isolation). The re-run's own cost ledger lands in the sandbox
(the isolated $TMPDIR ledger per the standing protocol), never merged.
First-invocation FAIL on a timing-class leaf would be corrected by a DATED
executor addition never touching the registered record, the FAIL record
preserved, verdict declared never silent (the λ194 precedent).
"""

import hashlib
import json
import os
import shutil
import subprocess
import sys
import time

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LANE = os.path.join(REPO, "audits", "lambda213-eq-kink-anticorr")
L192 = os.path.join(REPO, "audits", "lambda192-ghost-atlas", "results-l192.json")
L206 = os.path.join(REPO, "audits", "lambda206-eqterm-discipline-table", "results-l206.json")
PROBE = os.path.join(LANE, "l213_eq_kink_anticorr.py")
RECORD = os.path.join(LANE, "results-l213.json")
COST = os.path.join(LANE, "l213-cost.json")
WRAPPER_OUT = os.path.join(LANE, "l213-wrapper.json")
SANDBOX_ROOT = "/private/var/folders/r4/s2bx_vy15gn3q577fk3d6pjc0000gn/T/opencode/l213-wrapper-rerun"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    t0 = time.process_time()
    # 1. snapshot the registered record + cost ledger
    reg_sha = sha256(RECORD)
    cost_sha = sha256(COST)
    # 2. build the isolated sandbox; sha-assert every copy BEFORE the run
    sb_lane = os.path.join(SANDBOX_ROOT, "lambda213-eq-kink-anticorr")
    sb_192 = os.path.join(SANDBOX_ROOT, "lambda192-ghost-atlas")
    sb_206 = os.path.join(SANDBOX_ROOT, "lambda206-eqterm-discipline-table")
    for p in (sb_lane, sb_192, sb_206):
        os.makedirs(p, exist_ok=True)
    copies = {PROBE: os.path.join(sb_lane, "l213_eq_kink_anticorr.py"),
              L192: os.path.join(sb_192, "results-l192.json"),
              L206: os.path.join(sb_206, "results-l206.json")}
    for src, dst in copies.items():
        shutil.copy2(src, dst)
        assert sha256(dst) == sha256(src), f"KILL: sandbox copy divergence {src}"
    # the registered record must NOT exist in the sandbox before the re-run
    assert not os.path.exists(os.path.join(sb_lane, "results-l213.json"))
    # 3. the isolated nice-19 re-run (one process)
    t_wall = time.time()
    proc = subprocess.run(["nice", "-n", "19", sys.executable, copies[PROBE]],
                          capture_output=True, text=True, cwd=sb_lane)
    wall_s = round(time.time() - t_wall, 3)
    assert proc.returncode == 0, f"KILL: sandbox re-run failed: {proc.stderr[-2000:]}"
    sb_record = os.path.join(sb_lane, "results-l213.json")
    sb_cost = os.path.join(sb_lane, "l213-cost.json")
    assert os.path.abspath(sb_record) != os.path.abspath(RECORD), "KILL: path identity"
    # 4. byte-compare (timing-class clause vacuous by design: no timing fields)
    with open(RECORD, "rb") as f:
        reg_bytes = f.read()
    with open(sb_record, "rb") as f:
        sb_bytes = f.read()
    byte_identical = reg_bytes == sb_bytes
    sb_sha = hashlib.sha256(sb_bytes).hexdigest()
    # 5. the registered record re-hashed byte-unchanged
    reg_sha_after = sha256(RECORD)
    cost_sha_after = sha256(COST)
    # 6. the verdict + the isolated ledger read (never merged)
    with open(sb_cost) as f:
        sb_cost_data = json.load(f)
    verdict = {
        "lane": "λ213 / unit 229 — W16-E EQ-KINK-ANTICORR wrapper",
        "registered_record_sha256_snapshot": reg_sha,
        "rerun_record_sha256": sb_sha,
        "byte_identical": byte_identical,
        "diverging_keys": [],
        "timing_class_clause": ("VACUOUS BY DESIGN — the registered record carries NO timing "
                                "fields; cost isolated in l213-cost.json (the λ206 structural "
                                "isolation)"),
        "registered_record_rehashed_unchanged": reg_sha_after == reg_sha,
        "registered_cost_ledger_rehashed_unchanged": cost_sha_after == cost_sha,
        "registered_cost_ledger_sha256": cost_sha,
        "rerun_cost_ledger_isolated": sb_cost_data,
        "rerun_wall_seconds": wall_s,
        "first_invocation": "PASS" if byte_identical else "FAIL (recorded; the λ194 dated-executor-addition branch arms)",
        "sandbox_root": SANDBOX_ROOT,
        "sandbox_note": ("the sandbox (copies + re-run outputs incl. its own cost ledger) lives "
                         "ONLY under the pre-approved isolated $TMPDIR root, never in the repo, "
                         "never staged, never merged into the registered ledger"),
        "verdict": "PASS — WRAPPED-OK" if (byte_identical and reg_sha_after == reg_sha) else "FAIL",
    }
    tmp = WRAPPER_OUT + ".tmp"
    with open(tmp, "w") as f:
        json.dump(verdict, f, indent=1, sort_keys=True)
        f.write("\n")
    os.replace(tmp, WRAPPER_OUT)
    print(json.dumps({k: verdict[k] for k in
                      ("byte_identical", "registered_record_rehashed_unchanged",
                       "rerun_record_sha256", "verdict")},
                     indent=1))
    print("wrapper own CPU-s:", round(time.process_time() - t0, 6))


if __name__ == "__main__":
    main()
