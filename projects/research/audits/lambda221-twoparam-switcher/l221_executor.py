#!/usr/bin/env python3
"""λ221 (unit 237) W17-C TWO-PARAMETER SWITCHER INJECTION — the registered executor.

Skeleton: audits/lambda221-twoparam-switcher/report.md (committed + pushed
992e105 BEFORE this implementation existed; write-first discipline).

The two-parameter extension of λ215's empty-family census: all C(18,2) = 153
unordered pairs of λ215's injectable ±1 candidates, both perturbations applied
SIMULTANEOUSLY and additively to the λ205 pinned host (Amendment 1 S4 — the
frozen count STAYS 153, the 9 same-parameter {+1,−1} net-zero pairs INCLUDED,
declared expected no-ops, read and recorded as such, each mechanically
verified host-exact). The read per pair per target = the switcher entries
whose unit tag starts 'l2:' at the HOST's pinned geometry (walls, fitted
cells, witness directions) under the doubly-perturbed net's masked forms.

NO new instrument invented: the pinned λ176 attribute_pair, reached through
the λ205 executor's own L176MOD import (the λ215 instrument line). The λ215
executor itself is a sha-asserted SUBSTRATE (its enumeration record is the
frozen candidate list; the executor file is never imported — importing it
would re-run its registered stage — only hash-verified).

Substrates are READ-ONLY (sha-asserted at load, KILL on divergence). This
executor writes ONLY into its own directory (results-l221.json, the
timing-free registered record; l221-cost.json, the isolated cost ledger) —
the wrapper re-run in an isolated $TMPDIR sandbox therefore never touches the
registered files.

ONE process; run under `nice -n 19`. Registered stamps only; NO timestamps in
the results record (the wrapper timing-class clause is vacuous by design).
"""
import hashlib
import importlib.util
import json
import os
import time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/yannikheizmann/github/research"   # the λ215/λ205 precedent: substrates by absolute path

P215_EXEC = os.path.join(ROOT, "audits/lambda215-switcher-absence/l215_executor.py")
P215_REC = os.path.join(ROOT, "audits/lambda215-switcher-absence/results-l215.json")
P205_EXEC = os.path.join(ROOT, "audits/lambda205-realization-extended/l205_executor.py")
P205_REC = os.path.join(ROOT, "audits/lambda205-realization-extended/results-l205.json")
P176 = os.path.join(ROOT, "audits/lambda176-trained-anatomy/l176_trained_anatomy.py")

# ---- F1: substrate sha-asserts (KILL on divergence; skeleton §1.3/§7) ------
SHA_PINS = {
    P215_EXEC: "ab694d07e53a14c6dbdb3b68665672b66acf5945a813a5b8ea382bcf3eb0e879",
    P205_EXEC: "71c96072f9aa7dd7196762a01608f0b92d591a2f6de7084511c0c8d6df67f847",
    P205_REC: "a389dcbdf418a4f699254e9a44cd2fd60b088d5470bdcb8c8a4ba7bf086f593d",
    P176: "ab0673d6943882bc86ea01ae00ca081048481c4e454b29f1286d7e1923f06158",
}
for _p, _sha in SHA_PINS.items():
    _h = hashlib.sha256(open(_p, "rb").read()).hexdigest()
    assert _h == _sha, f"KILL: substrate sha divergence at {_p} ({_h} != {_sha})"

spec = importlib.util.spec_from_file_location("l205_readonly", P205_EXEC)
L = importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)
L176 = L.L176MOD
_h176 = hashlib.sha256(open(P176, "rb").read()).hexdigest()
assert _h176 == SHA_PINS[P176], "KILL: the loaded L176MOD substrate diverges from the pin"

rec = json.load(open(P205_REC))
lb = rec["leg_b"]
hv = lb["variants"][0]

# ---- §6.2 (λ215 §6.1 idiom): the host pins ---------------------------------
host_id = rec["leg_a"]["census"]["memberships"]["5-int"].index("1") + 1
assert host_id == lb["host_id"] == 3, "KILL: host_rule re-derivation divergence"
assert lb["host_b2"] == ["-2", "0"], "KILL: host_b2 pin (the record's own stringified convention)"
assert lb["host_n_walls"] == 8, "KILL: host_n_walls pin"
assert lb["host_grid"] == "5-int", "KILL: host_grid pin"
assert lb["host_stratum_units"] == [1], "KILL: host_stratum_units pin"
hd = lb["host_doors"]
assert hd["c1_n_hits"] == 4 and hd["c2_n_hits"] == 1 and hd["c4_n_hits"] == 0, \
    "KILL: host_doors pin"
assert hd["member"] is True and hd["armed_e2_loci"] == [[1, 0]], \
    "KILL: member/armed pins"
assert lb["host_baseline_realizes_flag"] is False, "KILL: host baseline realizes flag"
for s in lb["b2_sensitivity_census_only"]:
    assert s["perturbation"] == ["b2", [1], s["perturbation"][2]] and s["member"] is False \
        and s["c1_n_hits"] == 0 and s["c2_n_hits"] == 0 and s["c4_n_hits"] == 0, \
        "KILL: the pinned-units b2[1] sensitivity datum"

# ---- §6.3 (λ215 §6.2 idiom): the host re-derivation (seed 20261124) --------
g = L.l194_lcg_stream(20261124)
vfun = L.GRIDS[L.HOST_GRID_IDX][1]
net = None
for _nid in range(1, lb["host_id"] + 1):
    net = L.l194_draw_net(L.L173.ARCHS[L.PIN_ARCH_IDX], g, vfun)
assert net.sizes == [2, 3, 2, 1], "KILL: host sizes"
W1, b1 = net.layers[0]
W2, b2 = net.layers[1]
w3, b3 = net.layers[2]


def _fx(x):
    return str(F(x))


def net_params_of(n):
    _W1, _b1 = n.layers[0]
    _W2, _b2 = n.layers[1]
    _w3, _b3 = n.layers[2]
    return {
        "W1": [[_fx(v) for v in r] for r in _W1], "b1": [_fx(v) for v in _b1],
        "W2": [[_fx(v) for v in r] for r in _W2], "b2": [_fx(v) for v in _b2],
        "w3": [[_fx(v) for v in r] for r in _w3], "b3": [_fx(v) for v in _b3],
    }


host_params = net_params_of(net)
assert host_params["W1"] == [["0", "2"], ["1", "-1"], ["1", "1"]], "KILL: W1"
assert host_params["b1"] == ["2", "2", "-2"], "KILL: b1"
assert host_params["W2"] == [["-2", "2", "2"], ["1", "-1", "-1"]], "KILL: W2"
assert host_params["b2"] == ["-2", "0"], "KILL: b2 (the stratum zero-unit at index 1)"
assert host_params["w3"] == [["2", "-1"]], "KILL: w3"
assert host_params["b3"] == ["0"], "KILL: b3"

rr = L.l194_post_rebuild(net)
assert rr["n_walls"] == hv["n_walls"] == 8, "KILL: n_walls"
assert rr["census"] == hv["census"], "KILL: census byte-equality"

ob = L.l194_obstruction(net, rr)   # (bring-up fix: the 2-arg signature, λ215 l.106 verbatim — first invocation caught it pre-registration, no record written)
rob = hv["obstruction"]
assert sorted(ob.keys()) == sorted(rob.keys()), "KILL: obstruction key set"
assert ob["n_state_witness_failures"] == rob["n_state_witness_failures"] == 0, \
    "KILL: n_state_witness_failures"
for u in range(3):
    a, b = ob["per_unit"][u], rob["per_unit"][u]
    assert sorted(a.keys()) == sorted(b.keys()), f"KILL: per-unit key set u{u}"
    assert a["l1_unit"] == b["l1_unit"] and a["line_stored"] == b["line_stored"], \
        f"KILL: per-unit l1_unit/line_stored u{u}"
    assert [json.dumps(x, sort_keys=True) for x in a["adjacencies"]] == \
           [json.dumps(x, sort_keys=True) for x in b["adjacencies"]], \
           f"KILL: per-unit adjacency byte-equality u{u}"

# the 18-pair list: byte-equality on the RECORD's own 7-key pair projection
PAIR_KEYS = ("cells", "class", "parent_A", "parent_B", "switchers", "wall", "wall_kind")
assert len(rr["pairs"]) == len(hv["pairs"]) == 18, "KILL: pair count"
for a, b in zip(rr["pairs"], hv["pairs"]):
    ka = {k: a[k] for k in PAIR_KEYS}
    kb = {k: b[k] for k in PAIR_KEYS}
    assert json.dumps(ka, sort_keys=True) == json.dumps(kb, sort_keys=True), \
        f"KILL: pair projection byte-equality at cells {a.get('cells')}"

# the 2 gap≡0 targets (skeleton §1.4; both wall 2, l1-kind, combo)
TARGET_CELLS = ((1, 3), (2, 4))
targets = {tuple(p["cells"]): p for p in rr["pairs"] if tuple(p["cells"]) in TARGET_CELLS}
assert sorted(targets.keys()) == [(1, 3), (2, 4)], "KILL: target pair presence"
for cells, pr in sorted(targets.items()):
    assert pr["wall"] == 2 and pr["wall_kind"] == "l1" and pr["class"] == "combo", \
        f"KILL: target schema {cells}"
    assert pr["parent_A"] == [0, 0, 0] and pr["parent_B"] == [0, 1, 0], \
        f"KILL: target parents {cells}"
    assert pr["switchers"] == [["l1:1", 0, 1]], f"KILL: target switchers {cells}"
u1 = {tuple(a["cells"]): a for a in rob["per_unit"][1]["adjacencies"]}
for cells in TARGET_CELLS:
    a = u1[cells]
    assert a["gap"] == ["0", "0", "0"] and a["gap_identically_zero"] is True, \
        f"KILL: gap≡0 datum {cells}"
gap_segments = {cells: u1[cells]["segment"] for cells in TARGET_CELLS}
assert gap_segments[(1, 3)] == ["-7/2", "-3"], "KILL: segment [1,3]"
assert gap_segments[(2, 4)] == ["-29/2", "-7/2"], "KILL: segment [2,4]"

# ---- §6.4: λ215's frozen enumeration, re-verified INSIDE the run (A6) -------
l215 = json.load(open(P215_REC))
enum = l215["enumeration"]
assert len(enum) == 20, "KILL: λ215 enumeration length"
assert l215["candidate_universe"]["n_candidates"] == 20, "KILL: λ215 n_candidates"
assert l215["candidate_universe"]["n_injectable"] == 18, "KILL: λ215 n_injectable"
assert l215["candidate_universe"]["n_pinned_computed_only"] == 2, "KILL: λ215 n_pinned"
FROZEN_ORDER = [
    ("w3", (0,), 1), ("w3", (0,), -1), ("w3", (1,), 1), ("w3", (1,), -1),
    ("b2", (0,), 1), ("b2", (0,), -1), ("b2", (1,), 1), ("b2", (1,), -1),
    ("W2", (0, 0), 1), ("W2", (0, 0), -1), ("W2", (0, 1), 1), ("W2", (0, 1), -1),
    ("W2", (0, 2), 1), ("W2", (0, 2), -1), ("W2", (1, 0), 1), ("W2", (1, 0), -1),
    ("W2", (1, 1), 1), ("W2", (1, 1), -1), ("W2", (1, 2), 1), ("W2", (1, 2), -1),
]
stratum = [k for k in range(net.sizes[2]) if F(b2[k]) == 0]
assert stratum == [1], "KILL: the pinned stratum zero-unit set"
for r, (f, i, s) in zip(enum, FROZEN_ORDER):
    assert r["cand"] == [f, list(i), s], f"KILL: frozen-order divergence at {r['cand']}"
    assert r["injectable"] is not (f == "b2" and i == (1,)), \
        f"KILL: injectability divergence at {r['cand']}"
inj_positions = [i for i, r in enumerate(enum) if r["injectable"]]
assert len(inj_positions) == 18, "KILL: injectable count"
assert inj_positions == [0, 1, 2, 3, 4, 5, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19], \
    "KILL: injectable positions"

# ---- §6.5: the 153-pair space (skeleton §3, frozen) -------------------------
pairs = []
for ai in range(len(inj_positions)):
    for bi in range(ai + 1, len(inj_positions)):
        pa, pb = inj_positions[ai], inj_positions[bi]
        fa, ia, sa = enum[pa]["cand"]
        fb, ib, sb = enum[pb]["cand"]
        pairs.append((pa, pb, fa, tuple(ia), sa, fb, tuple(ib), sb))
assert len(pairs) == 153, "KILL: C(18,2) = 153"
same_param_positions = [(pa, pb) for (pa, pb, fa, ia, sa, fb, ib, sb) in pairs
                        if fa == fb and ia == ib]
assert len(same_param_positions) == 9, \
    f"KILL: the 9 same-parameter no-op pairs (got {len(same_param_positions)})"

# ---- the instrument reads (the HOST's pinned fitted cells) ------------------
def dside(ci):
    return {"cons": rr["fitted"][ci]["cons"], "combo": rr["fitted"][ci]["combo"],
            "poly": L.cell_vertices({"cons": rr["fitted"][ci]["cons"]})}


DS = {cells: (dside(cells[0]), dside(cells[1])) for cells in TARGET_CELLS}

# the HOST BASELINE read (the unperturbed host at both targets — the no-op
# pairs' reads are asserted byte-equal to THIS, the mechanical no-op check)
forms_host = L.tropics.masked_forms_direct(net)


def read_targets(n2, forms2):
    out = []
    for cells in TARGET_CELLS:
        pr = targets[cells]
        dA, dB = DS[cells]
        try:
            att = L176.attribute_pair(n2, forms2, rr["walls"], pr["wall"], dA, dB)
            out.append({
                "cells": list(cells), "class": att["class"],
                "parent_A": att["parent_A"], "parent_B": att["parent_B"],
                "switchers": [list(s) for s in att["switchers"]],
                "l2_switchers": [list(s) for s in att["switchers"]
                                if str(s[0]).startswith("l2:")],
            })
        except L176.WitnessAmbiguous as e:
            out.append({"cells": list(cells), "class": "WITNESS-AMBIGUOUS",
                        "witness": str(e)[:300],
                        "switchers": None, "l2_switchers": None})
    return out


baseline_reads = read_targets(net, forms_host)
assert all(r["class"] == "combo" for r in baseline_reads), "KILL: host baseline class"
assert all(r["l2_switchers"] == [] for r in baseline_reads), \
    "KILL: host baseline l2 read (λ215's own empty-family datum)"

# ---- §6.6: the census (153 pairs; hard stop 150 CPU-s; scope label) --------
HARD_STOP = 150.0
t0 = time.process_time()
rows = []
per_pair_cpu = []
scope_reached = None
for (pi, (pa, pb, fa, ia, sa, fb, ib, sb)) in enumerate(pairs):
    _tc = time.process_time()
    if _tc - t0 > HARD_STOP:
        scope_reached = pi
        break
    net2 = L.l194_perturb(net, fa, ia, sa)
    net2 = L.l194_perturb(net2, fb, ib, sb)   # SIMULTANEOUS + ADDITIVE (S4)
    is_noop = (fa == fb and ia == ib)
    noop_verified = None
    if is_noop:
        assert net_params_of(net2) == host_params, \
            f"KILL: same-parameter pair {(pa, pb)} did NOT cancel at the host"
        noop_verified = True
    forms2 = L.tropics.masked_forms_direct(net2)
    reads = read_targets(net2, forms2)
    if is_noop:
        assert json.dumps(reads, sort_keys=True) == \
            json.dumps(baseline_reads, sort_keys=True), \
            f"KILL: no-op pair {(pa, pb)} read diverges from the host baseline"
    row = {
        "pair": [pa, pb],
        "cand_a": [fa, list(ia), sa],
        "cand_b": [fb, list(ib), sb],
        "same_parameter": is_noop,
        "net_zero_pair": is_noop,
        "host_params_byte_equal": noop_verified,
        "pairs": reads,
    }
    row["switches_at_target"] = any(
        r["l2_switchers"] for r in reads if r["l2_switchers"] is not None)
    rows.append(row)
    per_pair_cpu.append(time.process_time() - _tc)
enum_cpu = time.process_time() - t0

n_read = len(rows)
n_switching = sum(1 for r in rows if r["switches_at_target"])
realizers = [{
    "pair_index": i,
    "positions": r["pair"],
    "cand_a": r["cand_a"], "cand_b": r["cand_b"],
    "realizing_targets": [t for t in r["pairs"] if t["l2_switchers"]],
} for i, r in enumerate(rows) if r["switches_at_target"]]
n_noop = sum(1 for r in rows if r["net_zero_pair"])
n_wa = sum(1 for r in rows for t in r["pairs"]
           if t["class"] == "WITNESS-AMBIGUOUS")

# ---- §6.7: the verdict per the frozen §4 bars (NO OTHER VERDICT) ------------
if scope_reached is not None:
    verdict = ("SCOPE-LABELED PARTIAL: the 150-CPU-s hard stop fired at pair "
               f"index {scope_reached} of 153 — a scoped readout, never a "
               f"silent trim; NEITHER bar (A) nor bar (B) delivered")
    disposition = "SCOPE-LABELED PARTIAL (the hard stop fired; the scope label mandatory)"
elif n_switching > 0:
    verdict = ("FAMILY NON-EMPTY: the empty one-parameter family is a "
               "single-parameter-scope artifact; multi-parameter realizability "
               "confirmed — realizing pair(s) recorded with their frozen-list "
               "index positions")
    disposition = "BAR (A) — the one-parameter empty family is a single-parameter-scope artifact"
else:
    verdict = ("TWO-PARAMETER EMPTY: 0 of the 153 enumerated pairs produce an "
               "l2 switcher at EITHER gap≡0 adjacency — the empty family "
               "extends to two parameters at the pinned host; the obstruction "
               "is not a single-parameter artifact")
    disposition = "BAR (B) — the empty family extends to two parameters at the pinned host"

# ---- the results record (timing-free; fully deterministic) ------------------
results = {
    "lane": "lambda221-twoparam-switcher",
    "label": "λ221 / unit 237",
    "governing_text": {
        "register": "audits/lambda218-wave17-register/report.md §C (l.36–43), transcribed VERBATIM at the skeleton §0",
        "amendment": "DATED AMENDMENT 1 S4 (l.123–125), transcribed VERBATIM at the skeleton §0 — GOVERNS (the superseded §C draft never fires)",
        "skeleton": "audits/lambda221-twoparam-switcher/report.md (committed 992e105 before any implementation)",
    },
    "f1_substrate_shas": {os.path.relpath(p, ROOT): SHA_PINS[p] for p in SHA_PINS},
    "host": {
        "host_rule": lb["host_rule"],
        "host_id": lb["host_id"],
        "host_grid": lb["host_grid"],
        "host_b2": lb["host_b2"],
        "host_stratum_units": lb["host_stratum_units"],
        "host_n_walls": lb["host_n_walls"],
        "host_doors": lb["host_doors"],
        "host_baseline_realizes_flag": lb["host_baseline_realizes_flag"],
        "seed": 20261124,
        "sizes": list(net.sizes),
        "net_params": host_params,
        "census": rr["census"],
        "rederivation_census_byte_equal": True,
        "rederivation_obstruction_byte_equal": True,
        "rederivation_pairs_projection_byte_equal": True,
        "n_state_witness_failures": ob["n_state_witness_failures"],
        "per_unit_line_stored": [ob["per_unit"][u]["line_stored"] for u in range(3)],
    },
    "targets": [
        {
            "cells": list(cells),
            "wall": targets[cells]["wall"],
            "wall_kind": targets[cells]["wall_kind"],
            "class": targets[cells]["class"],
            "parent_A": targets[cells]["parent_A"],
            "parent_B": targets[cells]["parent_B"],
            "switchers": targets[cells]["switchers"],
            "gap": u1[cells]["gap"],
            "gap_identically_zero": u1[cells]["gap_identically_zero"],
            "segment": u1[cells]["segment"],
            "host_baseline_read": baseline_reads[i],
        }
        for i, cells in enumerate(TARGET_CELLS)
    ],
    "candidate_universe": {
        "definition": ("λ215's frozen 20-candidate enumeration (every single-"
                       "parameter ±1 perturbation incident to the l2 units: "
                       "w3[k], b2[k], W2[k][j]; b2[1] the pinned stratum "
                       "zero-unit, computed-only, never injectable) — the 18 "
                       "injectable candidates are THIS lane's pair factors"),
        "l215_record": "audits/lambda215-switcher-absence/results-l215.json enumeration (sha-asserted executor ab694d07…; the frozen order re-verified row-by-row INSIDE this run)",
        "frozen_order": [[f, list(i), s] for (f, i, s) in FROZEN_ORDER],
        "n_candidates": 20,
        "n_injectable": 18,
        "n_pinned_computed_only": 2,
        "injectable_positions": inj_positions,
        "l215_verdict_carried": l215["verdict"],
    },
    "pair_space": {
        "definition": ("all C(18,2) = 153 unordered pairs of the 18 injectable "
                       "candidates; both perturbations applied SIMULTANEOUSLY "
                       "and additively to the host (Amendment 1 S4); the "
                       "frozen count STAYS 153 — the 9 same-parameter {+1,−1} "
                       "net-zero pairs INCLUDED, declared expected no-ops, "
                       "read and recorded as such, never a silently trimmed "
                       "space"),
        "n_pairs": 153,
        "n_same_parameter_no_ops": 9,
        "n_cross_parameter": 144,
        "same_parameter_positions": [list(p) for p in same_param_positions],
        "pair_order": "lexicographic over the 18 injectable frozen-list positions (posA-major, posB-minor)",
        "application": "net2 = l194_perturb(l194_perturb(host, candA), candB) — additive, order-free",
        "noop_verification": ("for each of the 9: the doubly-perturbed net's "
                              "full parameter block asserted BYTE-EQUAL to the "
                              "host's AND both target reads asserted byte-equal "
                              "to the unperturbed host baseline read"),
    },
    "instrument": ("the pinned λ176 attribute_pair (audits/lambda176-trained-anatomy/"
                   "l176_trained_anatomy.py, sha-asserted; reached through the λ205 "
                   "executor's own L176MOD import) — no new instrument invented; the "
                   "read per pair per target = the switcher entries whose unit tag "
                   "starts 'l2:' at the HOST's pinned geometry (walls, fitted cells, "
                   "witness directions) under the doubly-perturbed net's masked forms"),
    "enumeration": rows,
    "census": {
        "n_pairs_enumerated": n_read,
        "n_switching": n_switching,
        "n_noop_verified": n_noop,
        "n_witness_ambiguous_reads": n_wa,
        "host_baseline_l2_read": [],
        "scope_reached": scope_reached,
        "hard_stop_cpu_s": HARD_STOP,
        "hard_stop_fired": scope_reached is not None,
    },
    "realizers": realizers,
    "verdict": verdict,
    "disposition": disposition,
    "dispositions_declared": {
        "bar_a": ("any of the 153 pairs yields an l2 switcher at either gap≡0 "
                  "adjacency ⇒ 'the one-parameter empty family is a "
                  "single-parameter-scope artifact; multi-parameter realizability "
                  "confirmed' — the realizing pair(s) and their frozen-list "
                  "index positions recorded"),
        "bar_b": ("0/153 ⇒ 'the empty family extends to two parameters at the "
                  "pinned host; the obstruction is not a single-parameter "
                  "artifact'"),
        "scope_label": ("if the 150-CPU-s hard stop fires: a scope-labeled "
                        "partial readout, NEITHER bar delivered, never a silent "
                        "trim — deterministically unreachable as composed "
                        "(the enumeration measures ~0.0006 CPU-s/pair)"),
        "no_other_verdict": "NO OTHER VERDICT (the register's frozen both-way rule)",
    },
    "riders": [
        "AT THIS HOST + THIS PAIR-CLASS only (the λ187 scope rider — a three-parameter class a DIFFERENT surface, never implied)",
        "the site-class rider (combo-pair sites)",
        "identity-grade ≠ cost-grade (λ190/λ203)",
        "ARITHMETIC-vs-ACTIVITY: an exact-arithmetic predicate, no activation claims",
        "the K6-corrected gloss NEVER promoted by this surface (its scope stays λ205's own)",
    ],
    "provisional": "ALL PROVISIONAL §28 — the orchestrator adjudicates from the machine records",
}

with open(os.path.join(HERE, "results-l221.json"), "w") as f:
    json.dump(results, f, indent=1, sort_keys=True)
    f.write("\n")

# ---- the isolated cost ledger (timing fields ONLY here, never the record) --
cpu_total = time.process_time()
cost = {
    "lane": "lambda221-twoparam-switcher",
    "label": "λ221 / unit 237",
    "process_cpu_s": cpu_total,
    "enumeration_cpu_s": enum_cpu,
    "per_pair_cpu_s": per_pair_cpu,
    "n_pairs": n_read,
    "hard_stop_cpu_s": HARD_STOP,
    "hard_stop_fired": scope_reached is not None,
    "ceiling_cpu_min": 4,
    "ceiling_fraction": cpu_total / 240.0,
    "one_process": True,
    "nice": os.nice(0),
}
with open(os.path.join(HERE, "l221-cost.json"), "w") as f:
    json.dump(cost, f, indent=1, sort_keys=True)
    f.write("\n")

print("λ221 registered run complete.")
print("verdict:", disposition)
print("census: %d/153 pairs read, %d switching, %d no-ops verified, %d witness-ambiguous"
      % (n_read, n_switching, n_noop, n_wa))
print("process CPU: %.3f s (enumeration %.4f s) = %.2f%% of the ≤ 4 CPU-min ceiling"
      % (cpu_total, enum_cpu, 100.0 * cpu_total / 240.0))
