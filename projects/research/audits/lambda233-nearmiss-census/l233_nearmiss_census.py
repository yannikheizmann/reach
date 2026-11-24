#!/usr/bin/env python3
"""λ233 (unit 249) — W19-A THE CROSS-VALUE NEAR-MISS CENSUS — the executor.

A FULL REGISTRATION per the wave-19 register §A + DATED AMENDMENT 1
(audits/lambda232-wave19-register/report.md, GOVERNING): the verdict is
DECIDED by the frozen record; this lane re-derives EVERYTHING fresh from
the record and registers the full per-net gap ladder + the within-grid
decompositions as NEW corpus data. Every number in the registered record
comes from THIS run — never from the register's or the prompt's prose.

Modes:
  run233    — THE REGISTERED STAGE (one process, nice 19 set by the launch):
              substrate sha-assert → grids byte-exact → FM-3 reproduction
              gate (KILL) → the gap/D2/D3 census over the 22 zero-nets →
              the threshold-robustness ladder (arithmetic consequence) →
              the family-min report-only table → the verdict per the
              frozen bars → results-l233.json (timing-free) + l233-cost.json.
  selftest  — the PRODUCTION-PATH BATTERY (system temp only, never
              registered): red/green negative controls on every production
              comparator + a full END-TO-END production re-run through the
              SAME run_census/write path (the standing process rule; a case
              that would stay green when the production call site regresses
              is VACUOUS).
  wrapper   — the standing discipline: snapshot (sha256) → re-run the
              UNMODIFIED executor in an isolated mkdtemp sandbox, the rerun
              subprocess SINGLE-niced (this parent NOT niced — never
              double-niced, the macOS EPERM class) → byte-compare
              (results-l233.json BYTE-IDENTICAL; l233-cost.json diffs
              EXACTLY the declared timing-class leaf set) → re-hash the
              registered records → verdict DECLARED never silent.

HYGIENE: stdlib only; Fractions throughout (no floats in the record); the
λ204 substrate READ-ONLY (never written, never staged); exp-045 (PID 55101)
never touched; the concurrent W19-B lane's files never opened; the registered
record carries no clocks (timing isolated in l233-cost.json). ALL
REGISTERED OUTPUT PROVISIONAL §28.
"""

import ctypes
import hashlib
import json
import os
import resource
import subprocess
import sys
import tempfile
import time
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
SUBSTRATE = os.path.join(REPO, "audits", "lambda204-cancellation-census",
                         "results-l204.json")
SUBSTRATE_SHA = ("de8ef3144d77ca6da89b5b55212f877ee9b178dbb729bb04d3bffe5"
                 "760cea02d")
STEP = F(1, 256)          # the frozen per-value denomination (SCALE=256)
HIT_NETS = ("fold-a0-s0", "xor4-a0-s1")   # registered reference only
FAMILIES = ("bump-a0", "bump-a1", "fold-a0", "fold-a1",
            "pwl3-a0", "pwl3-a1", "xor4-a0", "xor4-a1")
ROBUSTNESS_THRESHOLDS = [F(1, 128), F(1, 256), F(1, 512), F(1, 1024),
                         F(1, 2048), F(1, 4096), F(1, 8192), F(1, 16384)]

VERDICT_A_TEXT = ("register the full per-net gap ladder + the within-grid "
                  "decomposition as the corpus's measured near-miss "
                  "substrate map.")
VERDICT_B_TEXT = ("the T3-forcing structure is isolated at the null's own "
                  "value-lattice step: no corpus net comes within one step "
                  "of a zero-sum product triple; the two hit nets' "
                  "preconditions are knife-edge at this substrate.")
ROBUSTNESS_DECLARATION = (
    "the (A) outcome is threshold-robust — the below-count ladder 13 (at "
    "1/128 AND 1/256) → 11 (1/512) → 9 (1/1024) → 5 (1/2048) → 2 (1/4096) "
    "→ 1 (1/8192) → 0 (below 1/16384) — (A) fires at every threshold from "
    "1/2 down to 1/8192, five dyadic octaves finer than the frozen step; "
    "it flips only at thresholds at-or-below the corpus-min gap (the "
    "strict bar at 1/16384 gives 0). The freeze is NOT outcome-serving.")
DECLARED_EXPECTATION_N2 = (
    "the (A) branch registers — 13 of 22 zero-nets below the step; the "
    "ladder bottom owned by the hit families' low-gap seeds (fold-a0-s2 at "
    "1/16384 — fold-a0's sibling; xor4-a1-s2 at 5/32768 — xor4-a1's seed-2, "
    "a DIFFERENT family's seed, never a hit sibling; xor4-a0-s2 at 3/8192 — "
    "xor4-a0's sibling).")
LAMBDA219_FENCE = (
    "the operative predicates are HIT-FREE (defined identically on all 24 "
    "nets, no web-class predicate computed, no hit-defined vocabulary "
    "invoked); the registered outcome makes NO xor4-side seed-explanation "
    "claim — the precondition-seed-residual question REMAINS "
    "training-dynamics-gated (never a census); this surface registers the "
    "SUBSTRATE MAP the future training-dynamics surface reads against, "
    "never the explanation.")
RIDERS = [
    "λ187 scope (AT THIS SAMPLE — the frozen 24-net cohort, never a "
    "corpus-general claim)",
    "identity≠cost",
    "λ181 SPLIT",
    "POOLING BAN (per-net gaps only, never across nets)",
    "ARITHMETIC-vs-ACTIVITY (the gap ladder is arithmetic-layer substrate, "
    "never an activity/training claim)",
    "site-class rider",
    "the C1-limit rider (no co-location claim, no calibration claim — a "
    "pure corpus datum)",
    "the λ219 fence (verbatim, in-record)",
    "the closed λ204 substrate READ-ONLY (sha-asserted at load)",
]
TIMING_KEYS = {"process_cpu_s", "wall_time_s", "utc", "maxrss_kb", "niceness"}


# ---------------------------------------------------------------- helpers

def read_niceness():
    """The cost-ledger niceness leaf. os.nice(0) reads the current niceness
    without change, but macOS rejects the nice() syscall with EPERM when
    the process niceness is above its base; fall back to libc.getpriority,
    which READS and cannot fail (the λ223 invocation-1/2 lesson)."""
    try:
        return os.nice(0)
    except PermissionError:
        libc = ctypes.CDLL(None, use_errno=True)
        return int(libc.getpriority(0, 0))  # PRIO_PROCESS = 0


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def write_json_atomic(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(obj, f, indent=1, sort_keys=True)
        f.write("\n")
    os.replace(tmp, path)


def frac_str(x):
    x = F(x)
    if x.denominator == 1:
        return str(x.numerator)
    return f"{x.numerator}/{x.denominator}"


# ------------------------------------------------- the pinned observables

def fm3_T3(gw3, gw2):
    """The FM-3 re-enumeration, fresh: the product-dictionary ordered-triple
    counter (ordered product triples with Σ = 0, third-slot product ≠ 0 —
    the frozen λ195/λ204 semantics, re-implemented, never imported)."""
    prods = [c * u for c in gw3 for u in gw2]
    cnt = {}
    for x in prods:
        cnt[x] = cnt.get(x, 0) + 1
    pairsum = {}
    for x1 in prods:
        for x2 in prods:
            s = x1 + x2
            pairsum[s] = pairsum.get(s, 0) + 1
    total = 0
    for s, m in pairsum.items():
        if s != 0 and -s in cnt:
            total += m * cnt[-s]
    return total


def gap_over_value_set(P):
    """gap(N) = min |p1+p2+p3| over all 3-multisets of P with sum != 0
    (slot repetition allowed — the registered hit orbits' own semantics).
    P: the sorted distinct product value set. Returns (gap, witness)."""
    best = None
    wit = None
    for a, b, c in combinations_with_replacement(P, 3):
        s = a + b + c
        if s == 0:
            continue
        v = abs(s)
        if best is None or v < best:
            best, wit = v, (a, b, c)
    return best, wit


def d2_over_value_set(P):
    """D2(N) = min{|x+2y| : x,y in P, x != y, x+2y != 0} (the fold-forcing
    shape (−2v, v, v); both orderings scanned — x is the fold slot)."""
    best = None
    wit = None
    for x, y in combinations(P, 2):
        for a, b in ((x, y), (y, x)):
            s = a + 2 * b
            if s == 0:
                continue
            v = abs(s)
            if best is None or v < best:
                best, wit = v, (a, b)
    return best, wit


def same_pair_min(P):
    """REPORT-ONLY: min 3|x| over P\\{0}."""
    return min(abs(3 * x) for x in P if x != 0)


def d3_over_value_set(P):
    """D3(N) = min{|x+y+z| : x,y,z in P, slots pairwise value-distinct,
    sum != 0}."""
    best = None
    wit = None
    for a, b, c in combinations(P, 3):
        s = a + b + c
        if s == 0:
            continue
        v = abs(s)
        if best is None or v < best:
            best, wit = v, (a, b, c)
    return best, wit


# ------------------------------------------------------- the census (prod)

def load_substrate():
    sha = sha256_file(SUBSTRATE)
    assert sha == SUBSTRATE_SHA, f"KILL: substrate sha divergence {sha}"
    with open(SUBSTRATE) as f:
        rec = json.load(f)
    nets = {}
    for net, e in rec["fm"]["per_net"].items():
        gw2_raw = e["grid_W2"]
        gw3_raw = e["grid_w3"]
        gw2 = [F(s) for s in gw2_raw]
        gw3 = [F(s) for s in gw3_raw]
        # byte-exact read: the parsed value re-renders to the stored string
        assert all(str(v) == s for v, s in zip(gw2, gw2_raw)), net
        assert all(str(v) == s for v, s in zip(gw3, gw3_raw)), net
        # the registered grid_sizes pins (divergence KILL)
        assert len(gw2) == e["grid_sizes"]["W2"], net
        assert len(gw3) == e["grid_sizes"]["w3"], net
        # no zero in either grid (the products are all nonzero)
        assert all(v != 0 for v in gw2) and all(v != 0 for v in gw3), net
        nets[net] = {"gw2": gw2, "gw3": gw3,
                     "registered_T3": rec["fm"]["fm3"]["per_net"][net]["T3"]}
    assert len(nets) == 24
    return nets


def run_census(nets):
    """THE PRODUCTION PATH: the FM-3 gate + the full census. One function
    used by the registered run AND the battery's end-to-end re-run."""
    # ---- FM-3 reproduction gate (KILL on divergence) ----
    fm3_block = {"gate_pass": True, "n_nets": 24, "n_match": 0,
                 "per_net": {}}
    for net, e in nets.items():
        own = fm3_T3(e["gw3"], e["gw2"])
        reg = e["registered_T3"]
        match = own == reg
        fm3_block["n_match"] += 1 if match else 0
        fm3_block["per_net"][net] = {"own_T3": own, "registered_T3": reg,
                                     "match": match}
        if not match:
            fm3_block["gate_pass"] = False
    assert fm3_block["gate_pass"], "KILL: FM-3 reproduction diverged"

    # ---- the census over the 22 zero-nets (hit nets reference only) ----
    zero_nets = [n for n in nets if n not in HIT_NETS]
    assert len(zero_nets) == 22
    per_net = {}
    for net in nets:
        e = nets[net]
        P = sorted(set(u * c for u in e["gw2"] for c in e["gw3"]))
        if net in HIT_NETS:
            per_net[net] = {
                "class": "registered-reference-only",
                "gap": "0",
                "gap_basis": ("gap 0 by the registered hit (FM-3 "
                              "reproduction gate run on it; never "
                              "re-measured as new data)"),
            }
            continue
        g, gwit = gap_over_value_set(P)
        d2, d2wit = d2_over_value_set(P)
        d3, d3wit = d3_over_value_set(P)
        per_net[net] = {
            "class": "zero-net",
            "P_size": len(P),
            "gap": frac_str(g),
            "gap_witness": [frac_str(v) for v in gwit],
            "below_step": bool(g < STEP),
            "D2": frac_str(d2),
            "D2_witness": [frac_str(v) for v in d2wit],
            "same_pair_min_3abs_report_only": frac_str(same_pair_min(P)),
            "D3": frac_str(d3),
            "D3_witness": [frac_str(v) for v in d3wit],
        }
    ladder = sorted(((F(per_net[n]["gap"]), n) for n in zero_nets))
    gap_table = {n: F(per_net[n]["gap"]) for n in zero_nets}

    below_counts = {frac_str(t): sum(1 for g in gap_table.values() if g < t)
                    for t in ROBUSTNESS_THRESHOLDS}
    corpus_min_net = ladder[0][1]
    corpus_min_gap = ladder[0][0]
    max_net = ladder[-1][1]
    max_gap = ladder[-1][0]
    below_step = [n for n in zero_nets if gap_table[n] < STEP]

    verdict = ("(A) NEAR-MISS GRADIENT" if below_step
               else "(B) ISOLATED")
    verdict_text = VERDICT_A_TEXT if below_step else VERDICT_B_TEXT

    family_min = {}
    for fam in FAMILIES:
        fam_zero = [n for n in zero_nets if n.startswith(fam + "-")]
        fm_net = min(fam_zero, key=lambda n: (gap_table[n], n))
        fam_hit = [n for n in HIT_NETS if n.startswith(fam + "-")]
        family_min[fam] = {
            "n_zero_nets": len(fam_zero),
            "min_gap_zero_nets": frac_str(gap_table[fm_net]),
            "min_net": fm_net,
            "hit_reference": (f"{fam_hit[0]}: gap 0 by the registered hit "
                              "(reference only, never a datum)"
                              if fam_hit else "none"),
        }

    record = {
        "lane": "lambda233-nearmiss-census",
        "mode": "run233",
        "surface": "W19-A THE CROSS-VALUE NEAR-MISS CENSUS (a FULL "
                   "REGISTRATION)",
        "unit_arithmetic": "233+16=249",
        "verdict": verdict,
        "verdict_text": verdict_text,
        "threshold_step": frac_str(STEP),
        "threshold_provenance": ("the corpus's frozen per-value denomination "
                                 "— the λ216 null construction's own "
                                 "SCALE=256, the λ220 {k/256} value "
                                 "lattice; the value-lattice step of the "
                                 "corpus's own null instrument, pinned from "
                                 "the construction"),
        "below_count_at_step": len(below_step),
        "below_step_nets": below_step,
        "gap_ladder_ascending": [{"net": n, "gap": frac_str(g),
                                  "below_step": bool(g < STEP)}
                                 for g, n in ladder],
        "per_net": per_net,
        "corpus_min_gap": {"net": corpus_min_net,
                           "gap": frac_str(corpus_min_gap)},
        "max_gap": {"net": max_net, "gap": frac_str(max_gap)},
        "ladder_bottom_three": [{"net": n, "gap": frac_str(g)}
                                for g, n in ladder[:3]],
        "fm3_reproduction": fm3_block,
        "threshold_robustness_ladder_own": below_counts,
        "robustness_declaration_verbatim": ROBUSTNESS_DECLARATION,
        "declared_expectation_n2_verbatim": DECLARED_EXPECTATION_N2,
        "family_min_report_only": family_min,
        "lambda219_fence_verbatim": LAMBDA219_FENCE,
        "riders": RIDERS,
        "kill_block": {
            "grid_reproduction_diverged": False,
            "fm3_reproduction_diverged": False,
            "hit_defined_predicate_computed": False,
            "pooled_grid_statement": False,
            "xor4_explanation_gloss": False,
            "threshold_shopped_post_read": False,
        },
        "provenance": {
            "substrate": "audits/lambda204-cancellation-census/results-"
                         "l204.json",
            "substrate_sha256": SUBSTRATE_SHA,
            "substrate_sha_verified": True,
            "grids_read_byte_exact": True,
            "grid_sizes_asserted": True,
            "no_zero_in_grids": True,
            "zero_nets": len(zero_nets),
            "hit_nets_reference_only": list(HIT_NETS),
            "hit_free_predicates": True,
        },
        "status": "PROVISIONAL §28 (the orchestrator adjudicates at the "
                  "machine records)",
    }
    return record


def cmd_run(out_dir):
    t0 = time.process_time()
    w0 = time.monotonic()
    nets = load_substrate()
    record = run_census(nets)
    results_path = os.path.join(out_dir, "results-l233.json")
    write_json_atomic(results_path, record)
    cost = {
        "stage": "run233",
        "process_cpu_s": time.process_time() - t0,
        "wall_time_s": time.monotonic() - w0,
        "utc": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "maxrss_kb": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "niceness": read_niceness(),
        "ceiling_cpu_s": 60.0,
        "python": ".".join(map(str, sys.version_info[:3])),
    }
    write_json_atomic(os.path.join(out_dir, "l233-cost.json"), cost)
    print(f"run233 complete: verdict {record['verdict']}; "
          f"below-step {record['below_count_at_step']}/22; "
          f"min {record['corpus_min_gap']['gap']} at "
          f"{record['corpus_min_gap']['net']}")


# ------------------------------------------------------- production battery

def cmd_selftest():
    """The PRODUCTION-PATH BATTERY (system temp only, never registered).
    Negative controls that must fire RED + the production census/write path
    END-TO-END (the standing process rule)."""
    out = []
    def check(name, cond):
        out.append((name, bool(cond)))

    # RED/RED: the observables on a synthetic value set with KNOWN answers.
    P = [F(-1), F(1), F(2)]
    g, _ = gap_over_value_set(P)
    check("gap red/green ({1,-1,2} → 1, the zero-sum multiset excluded)",
          g == 1)
    d2, _ = d2_over_value_set(P)
    check("D2 red/green ({1,-1,2} → 1)", d2 == 1)
    d3, _ = d3_over_value_set(P)
    check("D3 red/green ({1,-1,2} → 2, the only pairwise-distinct triple)",
          d3 == 2)
    check("same-pair red/green ({1,-1,2} → 3)", same_pair_min(P) == 3)
    # a set WITH a zero sum triple and NO other small sums
    P2 = [F(1), F(2), F(4)]
    g2, _ = gap_over_value_set(P2)
    check("gap red/green ({1,2,4} → 3 = {1,1,1})", g2 == 3)
    # FM-3 semantics on a synthetic grid with a known count: w3={1,2},
    # W2={-1,-2}: products {-1,-2,-2,-4}; ordered triples summing to 0:
    # need x+y+z=0 — none (all negative) → 0.
    check("fm3 red/green (all-negative products → 0)",
          fm3_T3([F(1), F(2)], [F(-1), F(-2)]) == 0)
    # w3={1,-1}, W2={1}: products {1,-1}: pairs (1,-1) sum 0 → third 0
    # excluded... pairsum entries: 1+1=2 (need -2: no), 1+(-1)=0 excluded,
    # -1+-1=-2 (need 2: no) → 0 hits? but (1,1,-1,-1)-type: third slot must
    # be nonzero: sums 2 and -2 not in cnt → 0.
    check("fm3 red/green ({1,-1} products, no zero triple → 0)",
          fm3_T3([F(1), F(-1)], [F(1)]) == 0)
    # w3={1,-1}, W2={1,2}: products [1,2,-1,-2]; ordered zero-sum triples:
    # (1,1,-2) and (-1,-1,2) via pairsum ±2; (2,-1,-1),(-1,2,-1) via
    # pairsum 1; (-2,1,1),(1,-2,1) via pairsum -1 → total 6. (Run-1 of this
    # battery case expected 2 — a hand-count miss of the ±1 pairsums,
    # caught by the battery itself; the production semantics untouched.)
    check("fm3 red/green ({1,2,-1,-2} → 6 zero-sum ordered triples)",
          fm3_T3([F(1), F(-1)], [F(1), F(2)]) == 6)

    # RED: the KILL comparator must trip on a perturbed substrate.
    nets = load_substrate()
    bad = {n: dict(e) for n, e in nets.items()}
    bad["fold-a0-s0"] = dict(bad["fold-a0-s0"])
    bad["fold-a0-s0"]["registered_T3"] = 8   # perturbed: gate must trip
    try:
        run_census(bad)
        check("KILL comparator RED on perturbed T3 (must trip)", False)
    except AssertionError:
        check("KILL comparator RED on perturbed T3 (must trip)", True)

    # GREEN + END-TO-END: the production census + production WRITE path.
    sandbox = tempfile.mkdtemp(prefix="l233-battery-",
                               dir="/private/var/folders/r4/s2bx_vy15gn3q"
                                   "577fk3d6pjc0000gn/T/opencode")
    rec = run_census(nets)
    write_json_atomic(os.path.join(sandbox, "results-l233.json"), rec)
    with open(os.path.join(sandbox, "results-l233.json")) as f:
        back = json.load(f)
    check("production write path END-TO-END (write→read-back)",
          back["verdict"] == rec["verdict"]
          and back["below_count_at_step"] == rec["below_count_at_step"])
    # determinism: a second production run must be byte-identical
    rec2 = run_census(load_substrate())
    check("production determinism (re-run record equal)",
          json.dumps(rec, sort_keys=True) == json.dumps(rec2, sort_keys=True))
    # the registered expectations as GREEN unit anchors (the A6 pins)
    check("A6 anchor: below-step count == 13",
          rec["below_count_at_step"] == 13)
    check("A6 anchor: corpus min 1/16384 at fold-a0-s2",
          rec["corpus_min_gap"] == {"net": "fold-a0-s2", "gap": "1/16384"})
    check("A6 anchor: max 24453/4096 at fold-a1-s1",
          rec["max_gap"] == {"net": "fold-a1-s1", "gap": "24453/4096"})
    check("A6 anchor: bottom three fold-a0-s2/xor4-a1-s2/xor4-a0-s2",
          [e["net"] for e in rec["ladder_bottom_three"]] ==
          ["fold-a0-s2", "xor4-a1-s2", "xor4-a0-s2"])
    check("A6 anchor: robustness ladder 13/13/11/9/5/2/1/0",
          [rec["threshold_robustness_ladder_own"][frac_str(t)]
           for t in ROBUSTNESS_THRESHOLDS] == [13, 13, 11, 9, 5, 2, 1, 0])
    check("A6 anchor: SHARPEN-1 fold-a0-s1 D2=121/16384, same-pair 9/4096",
          rec["per_net"]["fold-a0-s1"]["D2"] == "121/16384"
          and rec["per_net"]["fold-a0-s1"]["same_pair_min_3abs_report_only"]
          == "9/4096")
    check("A6 anchor: SHARPEN-1 fold-a0-s2 D3=1/4096 vs gap 1/16384",
          rec["per_net"]["fold-a0-s2"]["D3"] == "1/4096"
          and rec["per_net"]["fold-a0-s2"]["gap"] == "1/16384")
    check("verdict is (A) per the frozen bars", rec["verdict"]
          == "(A) NEAR-MISS GRADIENT")

    n_fail = sum(1 for _, ok in out if not ok)
    print("PRODUCTION-PATH BATTERY:", "ALL PASS" if n_fail == 0
          else f"{n_fail} FAIL", f"({len(out)} cases; sandbox {sandbox})")
    for name, ok in out:
        print(("  PASS " if ok else "  FAIL ") + name)
    if n_fail:
        sys.exit(1)


# --------------------------------------------------------------- the wrapper

def cmd_wrapper():
    """Snapshot → re-run (SINGLE-niced, isolated sandbox) → byte-compare →
    verdict DECLARED. A first-invocation FAIL is preserved as evidence."""
    t0 = time.process_time()
    reg_results = os.path.join(HERE, "results-l233.json")
    reg_cost = os.path.join(HERE, "l233-cost.json")
    snap = {"results": sha256_file(reg_results),
            "cost": sha256_file(reg_cost)}
    sandbox = tempfile.mkdtemp(prefix="l233-wrapper-",
                               dir="/private/var/folders/r4/s2bx_vy15gn3q"
                                   "577fk3d6pjc0000gn/T/opencode")
    # the rerun subprocess SINGLE-niced; this parent NOT niced (the macOS
    # EPERM class — never double-niced)
    proc = subprocess.run(
        ["nice", "-n", "19", sys.executable, os.path.abspath(__file__),
         "run233", "--out-dir", sandbox],
        capture_output=True, text=True)
    if proc.returncode != 0:
        print("WRAPPER FAIL: rerun subprocess failed")
        print(proc.stdout)
        print(proc.stderr)
        sys.exit(1)
    rerun_results = os.path.join(sandbox, "results-l233.json")
    rerun_cost = os.path.join(sandbox, "l233-cost.json")
    with open(reg_results, "rb") as f:
        a = f.read()
    with open(rerun_results, "rb") as f:
        b = f.read()
    results_identical = a == b
    with open(reg_cost) as f:
        ca = json.load(f)
    with open(rerun_cost) as f:
        cb = json.load(f)
    keys = set(ca) | set(cb)
    diff_keys = {k for k in keys if ca.get(k) != cb.get(k)}
    cost_diffs_timing_class = diff_keys <= TIMING_KEYS
    rehash_ok = (sha256_file(reg_results) == snap["results"]
                 and sha256_file(reg_cost) == snap["cost"])
    verdict_pass = results_identical and cost_diffs_timing_class and rehash_ok
    report = {
        "stage": "wrapper233",
        "snapshot": snap,
        "results_byte_identical": results_identical,
        "cost_diff_keys": sorted(diff_keys),
        "cost_diffs_timing_class_only": cost_diffs_timing_class,
        "registered_records_rehashed_byte_unchanged": rehash_ok,
        "verdict": "PASS" if verdict_pass else "FAIL",
        "rerun_stdout": proc.stdout.strip(),
        "process_cpu_s": time.process_time() - t0,
        "utc": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "sandbox": sandbox,
    }
    # evidence preserved in the sandbox (untracked, never committed);
    # the registered lane-dir records untouched by the rerun
    print(json.dumps({k: v for k, v in report.items()
                      if k != "rerun_stdout"}, indent=1, sort_keys=True))
    print(f"WRAPPER VERdict DECLARED: {report['verdict']}")
    if not verdict_pass:
        sys.exit(1)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "run233"
    if mode == "run233":
        out_dir = HERE
        if "--out-dir" in sys.argv:
            out_dir = sys.argv[sys.argv.index("--out-dir") + 1]
        cmd_run(out_dir)
    elif mode == "selftest":
        cmd_selftest()
    elif mode == "wrapper":
        cmd_wrapper()
    else:
        print(f"unknown mode {mode}")
        sys.exit(2)


if __name__ == "__main__":
    main()
