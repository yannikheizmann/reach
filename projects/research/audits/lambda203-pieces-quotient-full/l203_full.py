#!/usr/bin/env python3
"""λ203 (unit 219) — W15-A PIECES-QUOTIENT-VALIDATION · THE FULL RUN.

PREREGISTRATION: report.md in this directory (frozen at commit 104f79a,
BEFORE this implementation existed; the amended register §A1 bars
transcribed VERBATIM there; the scan layer 855a0df).  This file implements
exactly that prereg: the 665 genuinely fresh draws (seed 20261123, block
positions 4..668 — CONTINUING the pilot's frozen seed block, never
re-drawing its positions 1..3), the per-draw pipeline BY MACHINERY REUSE
(the pilot's own l201_pilot.py, sha-pinned, imported whole — never
reimplemented), the class lookup vs the 23 frozen class vectors, the
pieces comparison (clause a), the coverage read (clause b), the cost
ceiling guard (STOP-and-record, never a silent overrun), the draw
disposition rules (exclusions counted + reported), and the report-only
co-tests.

MACHINERY REUSE (the skeleton §2 pin): l201_pilot.py sha256
39e1527b395024460a38e2faebc47c68897a6d2181af3a286263cedd4310052d,
imported via importlib; its module-level pin block re-verifies every
substrate sha at load (incl. results-l190.json 04f57b5c… — the frozen
class map).  results-l201.json sha256
db6a16f24f74329a0d3ddedac6833ef56b026f8ca53659b7b189c8fbbf79217d pinned
here (the pilot's registered record — the seed-continuation control's
byte-comparison target; its registered N_full = 665 governs, pinned).

EXACTNESS (F3/F1-float): exact Fractions everywhere in keys, counts,
pieces values, and bar decisions; floats ONLY in the declared timing-class
leaves (the wrapper's normalization surface).  f226537
never-structural-identity: every byte-match claim below is byte-identity
against a pinned file, never structural identity.  identity-grade ≠
cost-grade (λ190): the pieces values are COST-GRADE pipeline-phase op
counts.  λ187 scope rider: every read is AT THIS SAMPLE (665 fresh draws
of the pinned seed block); no general claim is made or implied.

probe_pair87.py / l78-fg-p1-verify2.py NEVER imported (asserted at end).
audits/lambda202-closure-lemma/ NEVER opened.  exp-045 NEVER touched.
"""
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import time

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))

PILOT_REL = "audits/lambda201-pieces-quotient-pilot/l201_pilot.py"
RESULTS_L201_REL = "audits/lambda201-pieces-quotient-pilot/results-l201.json"
PIN_L201_PILOT = ("39e1527b395024460a38e2faebc47c68897a6d2181af3a286"
                  "263cedd4310052d")
PIN_RESULTS_L201 = ("db6a16f24f74329a0d3ddedac6833ef56b026f8ca53659b7b"
                    "189c8fbbf79217d")
PREREG_COMMIT = "104f79a"
SCAN_COMMIT = "855a0df"

FRESH_SEED = 20261123            # the pilot's frozen seed (report §4.2)
POS_START = 4                    # CONTINUATION: the pilot consumed 1..3
POS_END = 668                    # POS_START + 665 - 1
N_FULL = 665                      # PINNED (floor(600 / 0.901398), governs)
CEILING_CPU_S = 600.0             # the ≤ 10 CPU-min frame

DATE_STAMP = subprocess.run(["date"], capture_output=True,
                            text=True).stdout.strip()

SMOKE = ("smoke" in sys.argv)
RERUN = os.environ.get("L203_RERUN") == "1"
OUT_NAME = os.environ.get("L203_OUT", "results-l203.json")
LEDGER_NAME = os.environ.get("L203_LEDGER", "l203-cost.jsonl")

CPU0 = time.process_time()
WALL0 = time.time()


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def ledger(stage, cpu_s, wall_s, notes=""):
    rec = {"stage": stage, "cpu_s": round(cpu_s, 6),
           "wall_s": round(wall_s, 6), "notes": notes,
           "date_stamp": DATE_STAMP}
    with open(os.path.join(HERE, LEDGER_NAME), "a") as fh:
        fh.write(json.dumps(rec, sort_keys=True) + "\n")


# -- the substrate pins (verified BEFORE the pilot module import, which
#    itself re-verifies every one of ITS substrate pins)
PINS_L203 = {
    PILOT_REL: PIN_L201_PILOT,
    RESULTS_L201_REL: PIN_RESULTS_L201,
}
PINS_VERIFIED = {}
for _p, _pin in PINS_L203.items():
    _got = sha256_file(os.path.join(ROOT, _p))
    assert _got == _pin, f"SHA PIN FAIL {_p}: got {_got} want {_pin}"
    PINS_VERIFIED[_p] = _got

# safety: the pilot's ledger()/OUT env (its main() is NEVER called by this
# import — module-level code only verifies pins + loads substrates)
os.environ["L201_LEDGER"] = os.path.join(HERE, "l201-pilot-main-never-called.jsonl")
os.environ.pop("L201_RERUN", None)
os.environ.pop("L201_OUT", None)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


p = _load("l201_pilot", os.path.join(ROOT, PILOT_REL))

CLASS_MAP = p.CLASS_MAP
ORIG8_NAMES = p.ORIG8_NAMES
FROZEN_VECS = set(tuple(c["class_vector"]) for c in CLASS_MAP)


def kv8_of(rec):
    return tuple(rec["keys"][n] for n in ORIG8_NAMES)


# ------------------------------------------------ the L0 controls (F1)
def seed_continuation_control():
    """L0-SEED: the pinned machinery must reproduce the pilot's 3 frozen
    parameter tuples BYTE-FOR-BYTE at positions 1..3 (the continuation is
    positional; the pilot's draws are never re-consumed by the run)."""
    with open(os.path.join(ROOT, RESULTS_L201_REL)) as fh:
        R201 = json.load(fh)
    pilot_params = [d["params"] for d in R201["draws"]]
    assert len(pilot_params) == 3, "the pilot record must carry 3 draws"
    g = p.lcg_stream(FRESH_SEED)
    first3 = [p.params_str(p.draw_params(g)) for _ in range(3)]
    byte_equal = [first3[i] == pilot_params[i] for i in range(3)]
    return {"pilot_positions": [1, 2, 3],
            "byte_equal_per_position": byte_equal,
            "all_byte_equal": all(byte_equal)}


def anchor_controls():
    """L0-ANCH: the pilot's two anchors must reproduce byte-exactly
    (rand02 → 351 ∈ [351]; rand14 → 49 ∈ [49]) — the clause-(a) statistic
    exercised match→compile→compare end-to-end BEFORE the registered run."""
    out = {}
    for k, want in ((2, [351]), (14, [49])):
        nid = "rand%02d" % k
        a = p.anchor_probe(k)
        ok = (a["pass"]
              and a["probe"]["status"] == "ok"
              and a["checks"]["f1d_pieces_value"] == want[0]
              and a["checks"]["f1d_want_class_values"] == want
              and a["checks"]["f1d_pieces_in_class_values"])
        a["want_class_values"] = want
        a["control_pass"] = bool(ok)
        out[nid] = a
    return out


# ------------------------------------------------------------------ main
def draw_the_665():
    """The seed-block CONTINUATION: consume positions 1..3 (the pilot's,
    discarded after the L0-SEED byte-check), then draw positions 4..668."""
    g = p.lcg_stream(FRESH_SEED)
    for _ in range(3):
        p.draw_params(g)                      # positions 1..3, consumed
    draws = []
    for i in range(N_FULL):                   # positions 4..668
        draws.append(p.draw_params(g))
    return draws


def main():
    print(f"λ203 full run — date stamp: {DATE_STAMP}", flush=True)
    print(f"substrate pins verified: {len(PINS_VERIFIED)}/{len(PINS_VERIFIED)}"
          f" + the pilot's own {len(p.PINS_VERIFIED)} at import", flush=True)

    # ---- L0-SEED (the continuation convention, byte-verified)
    t0 = time.process_time()
    sc = seed_continuation_control()
    assert sc["all_byte_equal"], "L0-SEED KILL: positions 1..3 != pilot"
    print("L0-SEED continuation: PASS (positions 1..3 byte-equal the "
          "pilot's frozen params; the run continues at 4..668)", flush=True)
    ledger("L0_seed_continuation", time.process_time() - t0, 0.0,
           "positions 1..3 byte-equal results-l201.json; run = 4..668")

    # ---- L0-ANCH (the anchors reproduce; the statistic is PRODUCIBLE)
    anchors = anchor_controls()
    for nid, a in anchors.items():
        assert a["control_pass"], f"L0-ANCH KILL {nid}"
        print(f"L0-ANCH {nid}: PASS (pieces {a['checks']['f1d_pieces_value']}"
              f" in {a['checks']['f1d_want_class_values']}, "
              f"{a['cpu_s']} CPU-s)", flush=True)
        ledger(f"L0_anchor_{nid}", a["cpu_s"], 0.0,
               f"pieces={a['checks']['f1d_pieces_value']} "
               f"want={a['checks']['f1d_want_class_values']}")

    # ---- the 665 draws (positional continuation; drawn ONCE)
    t1 = time.process_time()
    draws = draw_the_665()
    draw_pstrs = [p.params_str(pn) for pn in draws]
    draw_parkeys = [p.par_key_of(pn) for pn in draws]
    print(f"block drawn: seed {FRESH_SEED}, positions {POS_START}..{POS_END}"
          f" ({time.process_time() - t1:.3f} s)", flush=True)

    if SMOKE:
        for i in range(3):
            net = p.universe_net(draws[i])
            rec = p.probe_net(f"fresh{FRESH_SEED}#{POS_START + i}",
                               net, draw_pstrs[i])
            print(f"SMOKE draw pos {POS_START + i}: status={rec['status']} "
                  f"pieces={rec['pieces']} match={rec['class_match']}",
                  flush=True)
            assert rec["status"] == "ok", "SMOKE FAIL"
        print("SMOKE PASS (3 continuation draws ok; anchors + seed control "
              "green)", flush=True)
        return

    # ---- L0-FRESH (F1e over the 665: grid11/l105/cohort28/self-dup)
    f1e = p.freshness_control(draw_pstrs)
    print(f"L0-FRESH: {'PASS' if f1e['pass'] else 'COLLISIONS'} "
          f"(grid11 {f1e['n_grid11_universe']}, l105 "
          f"{f1e['n_l105_universe']}, cohort {f1e['n_cohort']}; "
          f"{f1e['cpu_s']} s)", flush=True)
    ledger("L0_freshness", f1e["cpu_s"], 0.0,
           "the 665 draws vs grid11/l105/cohort byte-tuple identity")

    # ---- THE REGISTERED RUN: 665 draws, ≤ 600 CPU-s ceiling, nice 19
    #      (the invoking wrapper), STOP-and-record trap on projection
    draw_recs = []
    reg_cpu0 = time.process_time()
    stop_fired = False
    stop_note = None
    for i, pn in enumerate(draws):
        pos = POS_START + i
        pstr = draw_pstrs[i]
        net = p.universe_net(pn)
        nid = f"fresh{FRESH_SEED}#{pos}"
        t2 = time.process_time()
        rec = p.probe_net(nid, net, pstr)
        c_i = time.process_time() - t2
        rec["position"] = pos
        rec["seed"] = FRESH_SEED
        rec["params"] = pstr
        rec["par_key"] = draw_parkeys[i]
        rec["draw_cpu_s"] = round(c_i, 6)
        draw_recs.append(rec)
        if (i + 1) % 25 == 0 or rec["status"] != "ok" or i == N_FULL - 1:
            print(f"draw pos {pos}: status={rec['status']} "
                  f"pieces={rec['pieces']} "
                  f"match={'yes' if rec['class_match'] else 'no'} "
                  f"cpu={c_i:.3f}s ({i + 1}/{N_FULL})", flush=True)
        ledger(f"draw_{pos}", c_i, 0.0,
               f"status={rec['status']} pieces={rec['pieces']} "
               f"match={'yes' if rec['class_match'] else 'no'}")
        cum = time.process_time() - reg_cpu0
        remaining = N_FULL - (i + 1)
        cmax_run = max(r["draw_cpu_s"] for r in draw_recs)
        projection = (cum + remaining * cmax_run)   # informative ONLY
        # THE CEILING GUARD — the pilot's OWN guard VERBATIM
        # (l201_pilot.py l.665): cumulative > ceiling ⇒ STOP + record.
        # (Attempt 1 of this lane carried a running-max PROJECTION stop
        # instead — an unforced deviation from the substrate that aborted
        # the pinned run at draw 2 on a single 1.758-CPU-s draw; recorded
        # as a dated defect, fixed to the pilot's verbatim guard here.
        # The projection is recorded as an informative field, NEVER a
        # stop condition.)
        if cum > CEILING_CPU_S:
            stop_fired = True
            stop_note = (f"TRAP fired after position {pos}: cumulative "
                         f"{cum:.3f} CPU-s exceeds the "
                         f"{CEILING_CPU_S} CPU-s ceiling — STOPPED per the "
                         f"conditional re-adjudication idiom, never a "
                         f"silent overrun (projection at stop: "
                         f"{projection:.1f} CPU-s)")
            print(stop_note, flush=True)
            break
    reg_cpu = time.process_time() - reg_cpu0
    print(f"registered run: {len(draw_recs)} draws, {reg_cpu:.3f} CPU-s "
          f"(ceiling {CEILING_CPU_S}, stop_fired={stop_fired})", flush=True)

    # ---- the bar reads (mechanical, exact integers)
    ok_draws = [r for r in draw_recs if r["status"] == "ok"]
    failed = [r for r in draw_recs if r["status"] != "ok"]
    matched = [r for r in ok_draws if r["class_match"] is not None]
    unmatched = [r for r in ok_draws if r["class_match"] is None]
    mismatches = [r for r in matched if not r["pieces_consistent"]]

    # falsifier-class events: failed draws whose keys ARE computable and
    # match a frozen class (a matched draw whose compile failed — never
    # absorbed into "0 mismatches")
    falsifier_class = []
    for r in failed:
        if r["keys"] is not None:
            if kv8_of(r) in FROZEN_VECS:
                falsifier_class.append(
                    {"nid": r["nid"], "stage": r["fail_stage"],
                     "status": r["status"], "fail": r["fail"]})

    n_mismatch = len(mismatches)
    if matched and n_mismatch == 0:
        clause_a_read = (f"CONSISTENT at the full sample: 0 mismatches "
                         f"over {len(matched)} matched draws — the 23-class "
                         f"pieces quotient's extension HOLDS at the "
                         f"665-draw sample (λ187 rider: AT THIS SAMPLE)")
    elif matched and n_mismatch > 0:
        clause_a_read = (f"FALSIFIED at the full sample: {n_mismatch} "
                         f"mismatch(es) over {len(matched)} matched draws "
                         f"— the quotient's extension does NOT hold")
    else:
        clause_a_read = ("0 matched draws at the 665-draw sample — the "
                         "statistic is PRODUCIBLE (the L0 anchors exercised "
                         "the exact match->compile->compare statistic "
                         "end-to-end byte-exactly) and the 0-mismatch "
                         "branch reads VACUOUSLY-CLEAN; that fact is the "
                         "registrable datum, stated never shopped, never "
                         "elevated; the coverage clause carries the "
                         "informative load")
    clause_a = {
        "n_draws_run": len(draw_recs), "n_ok": len(ok_draws),
        "n_matched": len(matched), "n_mismatches": n_mismatch,
        "read": clause_a_read,
    }

    # the new-key-vector tally (clause b's informative load)
    new_vec_counts = {}
    for r in unmatched:
        v = kv8_of(r)
        new_vec_counts[v] = new_vec_counts.get(v, 0) + 1
    new_vecs_sorted = sorted(new_vec_counts.items(),
                             key=lambda kv: (-kv[1], kv[0]))
    n_new_vecs = len(new_vec_counts)
    if len(unmatched) == 0:
        clause_b_read = ("0 fresh draws outside the frozen classes at the "
                         "sample — the 23 classes cover the 665-draw sample")
    else:
        clause_b_read = (f"{len(unmatched)} fresh draws land in NO frozen "
                         f"class ⇒ new key-vector classes exist at the "
                         f"665-draw sample (report-only disposition, "
                         f"informative either way, never a failure); "
                         f"{n_new_vecs} distinct new key-vector "
                         f"class(es) among them")
    clause_b = {
        "n_draws_run": len(draw_recs), "n_ok": len(ok_draws),
        "n_in_no_frozen_class": len(unmatched),
        "n_failed_excluded": len(failed),
        "n_distinct_new_key_vectors": n_new_vecs,
        "new_key_vectors": (
            [{"vector": list(v), "count": c}
             for v, c in new_vecs_sorted] if n_new_vecs <= 25 else
            {"summarized": True, "n_distinct": n_new_vecs,
             "top_by_multiplicity": [
                 {"vector": list(v), "count": c}
                 for v, c in new_vecs_sorted[:25]]}),
        "failed_classes": [
            {"nid": r["nid"], "stage": r["fail_stage"],
             "status": r["status"]} for r in failed],
        "read": clause_b_read,
    }

    # ---- the report-only co-tests (never verdict-bearing)
    dc_eq_cgw = sum(1 for r in ok_draws
                    if r["keys"]["derived_cells"] == r["keys"]["c_geo_walls"])
    dims_eq_dc = sum(1 for r in ok_draws
                     if r["extra"]["dimS_vs_derived_cells_equal"])
    co_tests = {
        "derived_cells_eq_c_geo_walls": {
            "n_equal": dc_eq_cgw, "n_ok": len(ok_draws),
            "extension_rate": (f"{dc_eq_cgw}/{len(ok_draws)} at the "
                               "665-draw sample (the λ190 duplicate pair)")},
        "dimS_vs_derived_cells": {
            "n_equal": dims_eq_dc, "n_ok": len(ok_draws),
            "extension_rate": f"{dims_eq_dc}/{len(ok_draws)}"},
    }

    # ---- the cost block (timing-class; the honest ledger)
    per_draw = [r["draw_cpu_s"] for r in draw_recs]
    c_max = max(per_draw) if per_draw else None
    c_mean = (sum(per_draw) / len(per_draw)) if per_draw else None

    # ---- timing-derived re-derivations (isolated; NEVER verdict-bearing)
    n_recomputed = int(CEILING_CPU_S // c_max) if c_max else None
    n_mean_recomputed = int(CEILING_CPU_S // c_mean) if c_mean else None
    timing_derived = {
        "note": ("TIMING-DERIVED from THIS run's measured costs — never "
                 "verdict-bearing; the REGISTERED pin N_full = 665 "
                 "(floor(600/0.901398) from the pilot) governs"),
        "N_recomputed_max": n_recomputed,
        "N_recomputed_mean": n_mean_recomputed,
        "c_max_this_run": c_max, "c_mean_this_run": c_mean,
        "registered_run_cpu_s": round(reg_cpu, 6),
        "per_draw_cpu_s": per_draw,
    }

    # ---- the results record (atomic write; wrapper-ready)
    results = {
        "lane": "lambda203", "unit": 219,
        "prereg_commit": PREREG_COMMIT, "scan_commit": SCAN_COMMIT,
        "mode": "rerun" if RERUN else "registered-full-run",
        "date_stamp": DATE_STAMP,
        "pins_verified": PINS_VERIFIED,
        "pilot_pins_verified": p.PINS_VERIFIED,
        "orig8_order": ORIG8_NAMES,
        "frozen_class_map_digest": {
            "n_classes": len(CLASS_MAP),
            "n_distinct_pieces_values": p.N_DISTINCT_PIECES,
            "class_vectors": [c["class_vector"] for c in CLASS_MAP],
            "pieces_values": [c["pieces_values"] for c in CLASS_MAP],
        },
        "n_full_pinned": N_FULL,
        "seed_block": {
            "seed": FRESH_SEED,
            "positions": [POS_START, POS_END],
            "machinery": ("lcg_stream + the 14-value draw order "
                          "(l178_grid_census.py l.94-121, the λ181 "
                          "machinery; v = F(next(g) % 11 - 5))"),
            "continuation_note": ("CONTINUES the pilot's frozen seed block "
                                  "(positions 1..3 consumed by λ201, "
                                  "byte-verified at L0-SEED); this run "
                                  "draws positions 4..668 — 665 genuinely "
                                  "fresh draws, never re-drawing 1..3"),
        },
        "f1": {
            "seed_continuation": sc,
            "anchors_pass": all(a["control_pass"]
                                 for a in anchors.values()),
            "anchors": anchors,
            "f1e_freshness": f1e,
        },
        "draws": draw_recs,
        "bars": {"clause_a": clause_a, "clause_b": clause_b,
                 "falsifier_class_events": falsifier_class,
                 "buildfail_pattern_change_vs_pilot": bool(failed)},
        "co_tests": co_tests,
        "prior_stopped_attempt": {
            "note": ("attempt 1 of this lane stopped at 2/665 draws by a "
                     "DEFECTIVE projection-stop guard (an unforced "
                     "deviation from the pilot's verbatim cumulative "
                     "guard — a single 1.758-CPU-s draw tripped the "
                     "running-max projection against the pinned count); "
                     "recorded never silent, fixed by the dated "
                     "defect-fix layer, the stopped record preserved at "
                     "results-l203-attempt1-stopped.json"),
            "n_draws_attempted_run": 2,
        },
        "cost": {
            "n_draws_run": len(draw_recs),
            "ceiling_cpu_s": CEILING_CPU_S,
            "budget_stop_fired": stop_fired,
            "stop_note": stop_note,
        },
        "timing_derived": timing_derived,
        "cpu_seconds": round(time.process_time() - CPU0, 6),
        "wallclock_s": round(time.time() - WALL0, 6),
    }
    out_path = os.path.join(HERE, OUT_NAME)
    tmp = out_path + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(results, fh, indent=1, sort_keys=True)
    os.replace(tmp, out_path)
    print(f"wrote {out_path}", flush=True)
    print(f"clause (a): {clause_a['read']}", flush=True)
    print(f"clause (b): {clause_b['read']}", flush=True)
    print(f"co-test derived_cells ≡ c_geo_walls: "
          f"{dc_eq_cgw}/{len(ok_draws)}; dimS-vs-derived-cells: "
          f"{dims_eq_dc}/{len(ok_draws)}", flush=True)
    ledger("full_run", results["cpu_seconds"], results["wallclock_s"],
           f"n_draws={len(draw_recs)} stop_fired={stop_fired} "
           f"mismatches={n_mismatch} matched={len(matched)} "
           f"unmatched={len(unmatched)} failed={len(failed)}")

    # hygiene asserts (the λ158 convention, carried)
    assert "probe_pair87" not in sys.modules, "probe_pair87 imported!"
    assert "l78-fg-p1-verify2" not in {
        m.split(".")[0] for m in sys.modules}, "l78 verify imported!"
    assert "lambda202" not in {
        m.split(".")[0] for m in sys.modules}, "λ202 module imported!"


if __name__ == "__main__":
    main()
