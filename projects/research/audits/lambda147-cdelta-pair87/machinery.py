#!/usr/bin/env python3
"""λ147-C (unit 163, second successor) — C-3 C-Δ probe, STEP 1: the
machinery loader per the DATED AMENDMENT (commit 13a6f9b).

AMENDED MACHINERY-LOADING CONVENTION (report.md, DATED AMENDMENT LAYER):
the λ136 machinery (canon_t, match_visibility, global_dead_reader_cert,
_clip_halfplane, the E1/E2/E3 verification stack, the pair-87 parameter
loading with the F2 byte-match gate) is loaded DIRECTLY from the committed
file audits/lambda136-pair87-anatomy/probe_pair87.py via importlib (the
programme's standard pattern), with the file's sha256 PINNED AND ASSERTED
at load time and recorded in the results — byte-identical by construction.

WRAPPER DELTAS (recorded here per the amendment; the only deviations from
pure import):
  (w1) probe_pair87.py executes its full λ136 run at module level (it is
       importable per the amendment), including an atomic re-dump of
       audits/lambda136-pair87-anatomy/results-l136.json whose only
       nondeterministic field is meta.elapsed_seconds.  To keep the λ136
       lane's committed file BYTE-IDENTICAL (this lane is read-only outside
       audits/lambda147-cdelta-pair87/), the loader snapshots that file's
       bytes BEFORE the import and restores them AFTER.  No other file is
       touched by the import (the .tmp staging file is consumed by
       os.replace inside the λ136 module's own dump()).
  (w2) SystemExit during the import (λ136's fail_loud on an F2 substrate
       mismatch) is caught, the snapshot restored, and re-raised as a
       loud RuntimeError — never silenced.

All arithmetic EXACT (fractions.Fraction); no floats in any verdict path.
"""

import hashlib
import importlib.util
import json
import os
import time

R = "/Users/yannikheizmann/github/research"
LANE = R + "/audits/lambda147-cdelta-pair87"
PROBE_PATH = R + "/audits/lambda136-pair87-anatomy/probe_pair87.py"
L136_RESULTS = R + "/audits/lambda136-pair87-anatomy/results-l136.json"
OUT = LANE + "/results-l147.json"

# sha256 of the committed λ136 probe file, pinned at load time per the
# amendment (computed first-hand 2026-11-22 from the committed file):
PINNED_SHA256 = "249e517999d96e14c1445f93c573bb89d37c68ce20c89bfd7355d7f6ad2e9e84"

RES = {"meta": {"lane": "lambda147-cdelta-pair87", "unit": 163,
                "executor": "lambda147-C (second successor, amendment 13a6f9b)",
                "date": "2026-11-22",
                "machinery_path": "audits/lambda136-pair87-anatomy/probe_pair87.py",
                "machinery_sha256": PINNED_SHA256}}


def dump():
    tmp = LANE + "/.results-l147.json.tmp"
    with open(tmp, "w") as fh:
        json.dump(RES, fh, indent=1, sort_keys=True, default=str)
    os.replace(tmp, OUT)


def load_machinery():
    """importlib direct load of the committed λ136 probe with the sha256
    pin asserted at load time; wrapper deltas (w1)/(w2) as in the header."""
    h = hashlib.sha256(open(PROBE_PATH, "rb").read()).hexdigest()
    assert h == PINNED_SHA256, (
        f"sha256 PIN FAILURE: probe_pair87.py is {h}, pinned {PINNED_SHA256}")
    t0 = time.time()
    # (w1): snapshot the λ136 results file byte-wise before the import
    snap = open(L136_RESULTS, "rb").read()
    spec = importlib.util.spec_from_file_location(
        "lambda147_cdelta_lambda136_probe_pair87", PROBE_PATH)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit as e:                                   # (w2)
        open(L136_RESULTS, "wb").write(snap)
        raise RuntimeError(
            f"λ136 module-level run exited (SystemExit {e.code}) — its "
            f"fail_loud fired (substrate F2 or hard failure); snapshot "
            f"restored, never silenced") from e
    # (w1): restore the committed λ136 results bytes (the import re-dumped
    # it with a fresh elapsed_seconds; everything else is deterministic)
    now = open(L136_RESULTS, "rb").read()
    if now != snap:
        open(L136_RESULTS, "wb").write(snap)
        restored = True
    else:
        restored = False
    info = {"sha256_asserted": True, "pinned": PINNED_SHA256,
            "load_seconds": round(time.time() - t0, 3),
            "l136_results_file_restored_after_import": restored,
            "note": "probe_pair87.py module-level λ136 run re-executed at "
                    "import (importable per the amendment); its only "
                    "side-write is the results-l136.json dump, snapshotted "
                    "and restored byte-identical (wrapper delta w1)"}
    return mod, info


def smoke(mod):
    """STEP 1 smoke test: canon_t on rep's raw params reproduces the λ136
    record, and the frozen-params byte-match (F2-lite, from this lane's own
    asserts) holds.  The λ136 import has ALREADY run its full F2 gate (any
    mismatch would have fired fail_loud → SystemExit → loud error here);
    this smoke independently re-asserts the load-bearing identities from
    THIS lane's own record."""
    F = mod.F
    out = {}
    # (a) frozen-params byte-match: census records vs inline LCG stream
    c223 = mod.params_from_census(223)
    c1705 = mod.params_from_census(1705)

    def census_params(rec):
        def conv(o):
            if isinstance(o, list):
                return [conv(x) for x in o]
            return F(o)
        return tuple(conv(rec["params"]))

    p_rep = census_params(c223)
    p_vs = census_params(c1705)
    stream = mod.lcg_params_upto(1705)
    out["lcg_byte_equal_223"] = mod.ser(stream[222]) == mod.ser(p_rep)
    out["lcg_byte_equal_1705"] = mod.ser(stream[1704]) == mod.ser(p_vs)
    # byte-equal to the module's own loaded pair (same convention)
    out["module_p_rep_byte_equal"] = mod.ser(mod.p_rep) == mod.ser(p_rep)
    out["module_p_vs_byte_equal"] = mod.ser(mod.p_vs) == mod.ser(p_vs)
    out["par_key_equal_223"] = mod.par_key(*p_rep) == c223["par_key"]
    out["par_key_equal_1705"] = mod.par_key(*p_vs) == c1705["par_key"]
    # (b) canon_t on rep's raw params reproduces the committed λ136 record
    rec = json.load(open(L136_RESULTS))
    canon_ok = True
    per_tier = {}
    for t in ("C", "4", "2"):
        ca = mod.canon(mod.p_rep, t)
        cb = mod.canon(mod.p_vs, t)
        ok_serial = (ca[2] == rec["canon"][t]["canon_serial_rep"]
                     and cb[2] == rec["canon"][t]["canon_serial_vs"])
        ok_flag = ((ca[2] == cb[2]) ==
                   bool(rec["canon"][t]["canon_equal_rederived"]))
        per_tier[t] = {"canon_serial_rep_reproduced": bool(ok_serial),
                       "canon_equal_flag_reproduced": bool(ok_flag)}
        canon_ok = canon_ok and ok_serial and ok_flag
    out["canon_reproduces_l136_record"] = bool(canon_ok)
    out["canon_per_tier"] = per_tier
    # (c) the λ136 (D)-gap certificate ground truth, re-asserted:
    ok3, nv = mod.e3_equal_box(mod.p_rep, mod.p_vs, F(2))
    out["e3_box2_equal_21_vertices"] = bool(ok3) and nv == 21
    ok4, _ = mod.e3_equal_box(mod.p_rep, mod.p_vs, F(4))
    out["e3_box4_not_equal"] = not ok4
    vis, wit = mod.match_visibility(mod.p_rep, mod.p_vs, 6)
    out["match_visibility_box6_witness"] = wit
    out["smoke_ok"] = all(v for k, v in out.items()
                          if isinstance(v, bool) and k != "smoke_ok")
    return out


if __name__ == "__main__":
    mod, info = load_machinery()
    RES["machinery_load"] = info
    print(f"[machinery] sha256 pin asserted: {info['pinned'][:16]}… "
          f"(load {info['load_seconds']}s, l136 results file restored: "
          f"{info['l136_results_file_restored_after_import']})", flush=True)
    sm = smoke(mod)
    RES["step1_smoke"] = sm
    dump()
    print("[machinery] STEP 1 SMOKE: "
          f"{'PASS' if sm['smoke_ok'] else 'FAIL'} "
          f"(canon reproduces λ136 record: "
          f"{sm['canon_reproduces_l136_record']}; byte-match: "
          f"223={sm['lcg_byte_equal_223']} 1705={sm['lcg_byte_equal_1705']}; "
          f"E3 box2 21-vertex equal: {sm['e3_box2_equal_21_vertices']})",
          flush=True)
    if not sm["smoke_ok"]:
        raise SystemExit(1)
