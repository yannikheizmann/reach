#!/usr/bin/env python3
"""λ215 (unit 231) W16-G SWITCHER-ABSENCE — the registered executor.

Skeleton: audits/lambda215-switcher-absence/report.md §6 (committed + pushed
BEFORE this implementation; write-first discipline).

The one-ingredient l2-switcher injection test at the λ205 pinned a1 host:
re-derive the host from the record's own machinery (read-only), enumerate the
20 minimal l2-boundary candidates in the frozen declared order, read the
pinned λ176 attribution at BOTH gap≡0 adjacency pairs per candidate, compose
the injection family, and register the verdict under the pre-declared
AMENDMENT 1 §F dispositions (EMPTY-FAMILY / partial-family / branch (a)).

Substrates are READ-ONLY (sha-asserted at load, KILL on divergence): the λ205
executor + its registered record + the λ176 pinned attribution instrument.
This executor writes ONLY into its own directory (results-l215.json, the
timing-free registered record; l215-cost.json, the isolated cost ledger) —
the wrapper re-run in $TMPDIR therefore never touches the registered files.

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
ROOT = "/Users/yannikheizmann/github/research"   # the probe precedent: substrates by absolute path

P205_EXEC = os.path.join(ROOT, "audits/lambda205-realization-extended/l205_executor.py")
P205_REC = os.path.join(ROOT, "audits/lambda205-realization-extended/results-l205.json")
P176 = os.path.join(ROOT, "audits/lambda176-trained-anatomy/l176_trained_anatomy.py")

# ---- F1: substrate sha-asserts (KILL on divergence; skeleton §7) -----------
SHA_PINS = {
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

# ---- §6.1: the host pins (skeleton §2, verified by reading one record) -----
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

# ---- §6.2: the host re-derivation (fresh seed 20261124; deterministic) -----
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

net_params = {
    "W1": [[_fx(v) for v in r] for r in W1], "b1": [_fx(v) for v in b1],
    "W2": [[_fx(v) for v in r] for r in W2], "b2": [_fx(v) for v in b2],
    "w3": [[_fx(v) for v in r] for r in w3], "b3": [_fx(v) for v in b3],
}
assert net_params["W1"] == [["0", "2"], ["1", "-1"], ["1", "1"]], "KILL: W1"
assert net_params["b1"] == ["2", "2", "-2"], "KILL: b1"
assert net_params["W2"] == [["-2", "2", "2"], ["1", "-1", "-1"]], "KILL: W2"
assert net_params["b2"] == ["-2", "0"], "KILL: b2 (the stratum zero-unit at index 1)"
assert net_params["w3"] == [["2", "-1"]], "KILL: w3"
assert net_params["b3"] == ["0"], "KILL: b3"

rr = L.l194_post_rebuild(net)
assert rr["n_walls"] == hv["n_walls"] == 8, "KILL: n_walls"
assert rr["census"] == hv["census"], "KILL: census byte-equality"

ob = L.l194_obstruction(net, rr)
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
# (the record prunes the raw attribution extras; the projection is the record's
# own schema — skeleton §2 line 4)
PAIR_KEYS = ("cells", "class", "parent_A", "parent_B", "switchers", "wall", "wall_kind")
assert len(rr["pairs"]) == len(hv["pairs"]) == 18, "KILL: pair count"
for a, b in zip(rr["pairs"], hv["pairs"]):
    ka = {k: a[k] for k in PAIR_KEYS}
    kb = {k: b[k] for k in PAIR_KEYS}
    assert json.dumps(ka, sort_keys=True) == json.dumps(kb, sort_keys=True), \
        f"KILL: pair projection byte-equality at cells {a.get('cells')}"

# the 2 gap≡0 targets (skeleton §2 lines 3–4; both wall 2, l1-kind, combo)
TARGET_CELLS = ((1, 3), (2, 4))
targets = {tuple(p["cells"]): p for p in rr["pairs"] if tuple(p["cells"]) in TARGET_CELLS}
assert sorted(targets.keys()) == [ (1, 3), (2, 4) ], "KILL: target pair presence"
for cells, pr in sorted(targets.items()):
    assert pr["wall"] == 2 and pr["wall_kind"] == "l1" and pr["class"] == "combo", \
        f"KILL: target schema {cells}"
    assert pr["parent_A"] == [0, 0, 0] and pr["parent_B"] == [0, 1, 0], \
        f"KILL: target parents {cells}"
    assert pr["switchers"] == [["l1:1", 0, 1]], f"KILL: target switchers {cells}"
# the gap≡0 datum from the record's own obstruction (unit 1's line)
u1 = {tuple(a["cells"]): a for a in rob["per_unit"][1]["adjacencies"]}
for cells in TARGET_CELLS:
    a = u1[cells]
    assert a["gap"] == ["0", "0", "0"] and a["gap_identically_zero"] is True, \
        f"KILL: gap≡0 datum {cells}"
gap_segments = {cells: u1[cells]["segment"] for cells in TARGET_CELLS}
assert gap_segments[(1, 3)] == ["-7/2", "-3"], "KILL: segment [1,3]"
assert gap_segments[(2, 4)] == ["-29/2", "-7/2"], "KILL: segment [2,4]"

# ---- §6.3: the candidate enumeration in the frozen declared order ---------
h1, h2 = net.sizes[1], net.sizes[2]
stratum = [k for k in range(h2) if F(b2[k]) == 0]
assert stratum == [1], "KILL: the pinned stratum zero-unit set"
cands = []
for k in range(h2):
    cands += [("w3", (k,), 1), ("w3", (k,), -1)]
for k in range(h2):
    cands += [("b2", (k,), 1), ("b2", (k,), -1)]
for k in range(h2):
    for j in range(h1):
        cands += [("W2", (k, j), 1), ("W2", (k, j), -1)]
FROZEN_ORDER = [
    ("w3", (0,), 1), ("w3", (0,), -1), ("w3", (1,), 1), ("w3", (1,), -1),
    ("b2", (0,), 1), ("b2", (0,), -1), ("b2", (1,), 1), ("b2", (1,), -1),
    ("W2", (0, 0), 1), ("W2", (0, 0), -1), ("W2", (0, 1), 1), ("W2", (0, 1), -1),
    ("W2", (0, 2), 1), ("W2", (0, 2), -1), ("W2", (1, 0), 1), ("W2", (1, 0), -1),
    ("W2", (1, 1), 1), ("W2", (1, 1), -1), ("W2", (1, 2), 1), ("W2", (1, 2), -1),
]
assert len(cands) == 20 and cands == FROZEN_ORDER, \
    "KILL: enumeration-order divergence from the frozen §3 order"

# ---- §6.4: the per-candidate reads (the pinned λ176 instrument) ------------
def dside(ci):
    return {"cons": rr["fitted"][ci]["cons"], "combo": rr["fitted"][ci]["combo"],
            "poly": L.cell_vertices({"cons": rr["fitted"][ci]["cons"]})}

DS = {cells: (dside(cells[0]), dside(cells[1])) for cells in TARGET_CELLS}

t0 = time.process_time()
rows = []
per_cand_cpu = []
for (field, idx, sgn) in cands:
    _tc = time.process_time()
    net2 = L.l194_perturb(net, field, idx, sgn)
    forms2 = L.tropics.masked_forms_direct(net2)
    pinned_zero = (field == "b2" and idx[0] in stratum)
    row = {
        "cand": [field, list(idx), sgn],
        "pinned_stratum_zero_unit": pinned_zero,
        "injectable": not pinned_zero,
        "pairs": [],
    }
    for cells in TARGET_CELLS:
        pr = targets[cells]
        dA, dB = DS[cells]
        att = L176.attribute_pair(net2, forms2, rr["walls"], pr["wall"], dA, dB)
        l2sw = [list(s) for s in att["switchers"] if str(s[0]).startswith("l2:")]
        row["pairs"].append({
            "cells": list(cells), "class": att["class"],
            "parent_A": att["parent_A"], "parent_B": att["parent_B"],
            "switchers": [list(s) for s in att["switchers"]],
            "l2_switchers": l2sw,
        })
    row["switches_at_target"] = any(p["l2_switchers"] for p in row["pairs"])
    rows.append(row)
    per_cand_cpu.append(time.process_time() - _tc)
enum_cpu = time.process_time() - t0

# ---- §6.5: family composition + the declared branch-(a) route --------------
FAMILY_CAP = 5          # = floor(150/27), AMENDMENT 1 §F
switching = [r for r in rows if r["switches_at_target"]]
family_full = [r for r in switching if r["injectable"]]   # pinned rows are computed-only
family = family_full[:FAMILY_CAP]   # k-major/j-minor = the frozen enumeration order
n_truncated = len(family_full) - len(family)

# the branch-(a) route (declared at the skeleton §6.4; deterministically
# unreachable per the freeze — implemented so bar (a) is genuinely wired):
# the full post-rebuild + λ194 realization-flag read on each capped member.
flag_reads = []
for r in family:
    field, idx, sgn = r["cand"][0], tuple(r["cand"][1]), r["cand"][2]
    net2 = L.l194_perturb(net, field, idx, sgn)
    rr2 = L.l194_post_rebuild(net2)
    l2_flip, stratum_realized = L.l194_realization_flags(rr2, net2, stratum)
    flag_reads.append({
        "cand": [field, list(idx), sgn],
        "realized_l2_flip": l2_flip,
        "realized_stratum": stratum_realized,
    })

n_family = len(family)
if n_family == 0:
    verdict = ("EMPTY-FAMILY: 0 of the 20 enumerated minimal l2-boundary "
               "candidates produce an l2 switcher at EITHER gap≡0 adjacency "
               "pair — the pre-declared AMENDMENT 1 §F empty-family "
               "disposition fires: a registrable outcome supporting the "
               "deeper-obstruction reading, never a silent descope")
    disposition = "EMPTY-FAMILY (deeper-obstruction reading supported)"
elif any(fr["realized_l2_flip"] for fr in flag_reads):
    verdict = "BRANCH-A: >= 1 injected variant realizes the L2-FLIP flag"
    disposition = "one-ingredient reading CONFIRMED (switcher-absence)"
else:
    verdict = "BRANCH-B: 0 of the declared family realize"
    disposition = "switcher-absence diagnosis INCOMPLETE — deeper obstruction"

# ---- the results record (timing-free; fully deterministic) -----------------
results = {
    "lane": "lambda215-switcher-absence",
    "label": "λ215 / unit 231",
    "governing_text": {
        "register": "audits/lambda208-wave16-register/report.md §W16-G (l.48–52), transcribed verbatim at the skeleton §1",
        "amendment": "DATED AMENDMENT 1 §F (l.90–91, S1 APPLIED), transcribed verbatim at the skeleton §1a — GOVERNS",
        "skeleton": "audits/lambda215-switcher-absence/report.md (committed d978d05 before any implementation)",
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
        "net_params": net_params,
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
        }
        for cells in TARGET_CELLS
    ],
    "candidate_universe": {
        "definition": ("every single-parameter ±1 perturbation of a parameter "
                       "incident to the l2 units (w3[k], b2[k], W2[k][j]); "
                       "b2[1] is the pinned stratum zero-unit — COMPUTED-ONLY, "
                       "never injectable (the λ205 leg_b pinned-units rule; the "
                       "record's own b2_sensitivity block shows b2[1]±1 exits "
                       "the configuration entirely)"),
        "declared_order": ("w3 k-major; b2 k-major (pinned included "
                           "computed-only); W2 k-major, j-minor — the λ194 P5 "
                           "idiom, the skeleton §3 frozen order"),
        "frozen_order": [[f, list(i), s] for (f, i, s) in FROZEN_ORDER],
        "n_candidates": 20,
        "n_injectable": sum(1 for r in rows if r["injectable"]),
        "n_pinned_computed_only": sum(1 for r in rows if not r["injectable"]),
    },
    "instrument": ("the pinned λ176 attribute_pair (audits/lambda176-trained-anatomy/"
                   "l176_trained_anatomy.py, sha-asserted; reached through the λ205 "
                   "executor's own L176MOD import) — no new instrument invented; the "
                   "read per candidate per pair = the switcher entries whose unit tag "
                   "starts 'l2:', at the HOST's pinned geometry (walls, fitted cells, "
                   "witness directions) under the perturbed net's masked forms"),
    "enumeration": rows,
    "family": {
        "n_switching_any": len(switching),
        "n_family_injectable": len(family_full),
        "n_family_capped": n_family,
        "cap": FAMILY_CAP,
        "cap_formula": "floor(150/27) = 5 (AMENDMENT 1 §F)",
        "cap_binds": n_truncated > 0,
        "n_truncated": n_truncated,
        "truncation_rule": "k-major, j-minor (the frozen enumeration order) — never lane-side choice",
        "members": [r["cand"] for r in family],
        "branch_a_flag_reads": flag_reads,
    },
    "verdict": verdict,
    "disposition": disposition,
    "dispositions_declared": {
        "empty_family": ("0 enumerable minimal l2 perturbations ⇒ itself a "
                         "registrable outcome supporting the deeper-obstruction "
                         "reading, never a silent descope (AMENDMENT 1 §F)"),
        "partial_family": ("if the 150-CPU-s stop fires: scope-labeled partial, "
                           "NEITHER (a) nor (b) delivered (AMENDMENT 1 §F) — "
                           "DOES NOT FIRE (per-candidate cost ~0.25 CPU-s, "
                           "measured at freeze; the stop is unreachable as composed)"),
        "branch_a": ("≥ 1 injected variant realizes the L2-FLIP flag ⇒ the "
                     "unrealizability IS switcher-absence — UNREACHABLE AS "
                     "COMPOSED (the family is empty: no member exists to read "
                     "the flag on)"),
        "branch_b": ("0 of the declared family realize ⇒ the diagnosis "
                     "INCOMPLETE, a deeper obstruction holds even with the term "
                     "precondition met — the reading the empty family supports, "
                     "AT THIS HOST and AT THIS CANDIDATE UNIVERSE only"),
    },
    "riders": [
        "the site-class rider (combo-pair sites)",
        "AT THIS HOST only (the λ187 scope rider — never a family law from one host)",
        "identity-grade ≠ cost-grade (λ190)",
        "the K6-corrected gloss NEVER promoted by this surface (its scope stays λ205's own)",
        "the empty-family reading is AT THIS HOST, AT THIS CANDIDATE UNIVERSE only — a larger (multi-parameter) perturbation class is a DIFFERENT surface, never implied here",
    ],
    "provisional": "ALL PROVISIONAL §28 — the orchestrator adjudicates from the machine records",
}

with open(os.path.join(HERE, "results-l215.json"), "w") as f:
    json.dump(results, f, indent=1, sort_keys=True)
    f.write("\n")

# ---- the isolated cost ledger (timing fields ONLY here, never the record) --
cpu_total = time.process_time()
cost = {
    "lane": "lambda215-switcher-absence",
    "label": "λ215 / unit 231",
    "process_cpu_s": cpu_total,
    "enumeration_cpu_s": enum_cpu,
    "per_candidate_cpu_s": per_cand_cpu,
    "n_candidates": len(cands),
    "hard_stop_cpu_s": 150,
    "hard_stop_fired": False,
    "ceiling_cpu_min": 4,
    "ceiling_fraction": cpu_total / 240.0,
    "one_process": True,
    "nice": 19,
}
with open(os.path.join(HERE, "l215-cost.json"), "w") as f:
    json.dump(cost, f, indent=1, sort_keys=True)
    f.write("\n")

print("λ215 registered run complete.")
print("verdict:", disposition)
print("family: n_switching_any=%d n_family_injectable=%d (cap %d never binds)"
      % (len(switching), len(family_full), FAMILY_CAP))
print("process CPU: %.3f s (enumeration %.3f s) = %.2f%% of the ≤ 4 CPU-min ceiling"
      % (cpu_total, enum_cpu, 100.0 * cpu_total / 240.0))
