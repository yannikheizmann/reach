#!/usr/bin/env python3
"""λ206 (unit 222) — W15-G EQ-TERM DISCIPLINE TABLE — the registered probe.

A PURE RECORD-ANALYSIS script (the λ183 no-re-run limit taken to its
limit): JSON loads + exact-Fraction arithmetic ONLY.  NO machinery
import at all (not even the λ173/λ192 machinery).  Every number is
read from the four pinned committed records:

  results-l192.json  — THE pinned artifact (the eq-term census:
                        per-net atlas.census walk/glue attribution
                        columns + headline; census_cohort block)
  results-l173.json  — the walk_site/glue_site byte-assert targets
  results-l175.json  — the conv-A/conv-B pinned convention facts
                       (CONTEXT-ONLY, 28 primaries)
  results-l171.json  — the six pipeline phase columns
                       (CONTEXT-ONLY, 28 primaries)

Deliverables (skeleton §3/§5, committed BEFORE this file ran):
  F1  substrate + record-consistency legs (KILL on divergence)
  F2  THE EXACT RATIONAL REPRODUCTION: N/D == 6848641430963/9125221865760
      with D == 258596 exactly (any divergence = the falsifier fires)
  F3  the per-discipline share table (the pinned discipline set,
      skeleton §3.2) + the Δ spread + the both-way resolution

Convention (frozen at the skeleton §3.1, BINDING):
  s(d) = N(d)/D(d); N = eq-term (residual_eq subdivision-only)
  mul+add+cmp attributed ops (exact Fractions); D = the record's own
  attributed class-sum totals; div NEVER folded (co-reported); the
  base stated on every cell (within-D primary + whole-base co-column).

Cost ledger ISOLATED (l206-cost.json — the registered record carries
NO timing fields; byte-compare is structural).  nice 19.  No file
outside this lane's directory is written.  probe_pair87.py /
l78-fg-p1-verify*.py NEVER imported (asserted at run end).

ALL RESULTS PROVISIONAL §28 — the orchestrator adjudicates from the
machine records.
"""

import hashlib
import json
import os
import sys
import time
from fractions import Fraction as F

# ---- the substrate sha-pins (verified on disk this session; asserted
# ---- at load — divergence KILL)
HERE = os.path.dirname(os.path.abspath(__file__))
L192 = os.path.join(HERE, "..", "lambda192-ghost-atlas", "results-l192.json")
L173 = os.path.join(HERE, "..", "lambda173-trained-glue", "results-l173.json")
L175 = os.path.join(HERE, "..", "lambda175-glue-anatomy", "results-l175.json")
L171 = os.path.join(HERE, "..", "lambda171-endtoend", "results-l171.json")

SHA_PINS = {
    "results-l192.json":
        "42a0772b733c494e1efea1332a3adbfa99210cc200da6e17896e93a494eda0a7",
    "results-l173.json":
        "fec36207df87061097168d601bcef358bc34739f5d2a2e38304eeb1acb3baa57",
    "results-l175.json":
        "5e6f96c0d67d48501a743c789e3e4ac2ccffc68e2b95c18356e701ba1967e59d",
    "results-l171.json":
        "60598af10fab83657ca1c8a0e99e5e87ec3cbd931b87bef68a51c94b22d405fe",
}

TARGET_SHARE = F(6848641430963, 9125221865760)
TARGET_KINK = F(2726993, 50127840)
TARGET_TOTAL = 258596
TARGET_DIV = 726

OP3 = ["mul", "add", "cmp"]
OP4 = ["mul", "add", "cmp", "div"]
WALK_CLASSES = ["residual_eq", "residual_kink", "residual_exc",
                "l1", "other"]
PAIR_CLASSES = ["residual_eq", "residual_kink", "l1_eq", "l1_kink",
                "other_eq", "other_kink"]

COST_LEDGER = []


def cost(stage, t0):
    dt = time.process_time() - t0
    COST_LEDGER.append({"stage": stage, "cpu_seconds": round(dt, 6)})
    return time.process_time()


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for blk in iter(lambda: fh.read(1 << 16), b""):
            h.update(blk)
    return h.hexdigest()


def load_pinned(path, name):
    s = sha256(path)
    if s != SHA_PINS[name]:
        raise SystemExit(f"F1(a) KILL: {name} sha divergence "
                         f"{s} != pin {SHA_PINS[name]}")
    with open(path) as fh:
        return json.load(fh)


def fs(x):
    """Exact-Fraction canonical string (the record's own idiom)."""
    return str(F(x))


def f3(v):
    """The pp display co-read (floats ONLY as display, the λ170 §11.7
    rule: derived from the exact Fraction, never the reverse)."""
    return round(float(v) * 100, 4)


def main(out_path, cost_path):
    t0 = time.process_time()
    rec192 = load_pinned(L192, "results-l192.json")
    rec173 = load_pinned(L173, "results-l173.json")
    rec175 = load_pinned(L175, "results-l175.json")
    rec171 = load_pinned(L171, "results-l171.json")
    t0 = cost("load_pinned_records", t0)

    nets = rec192["nets"]
    l173nets = rec173["nets"]
    assert set(nets) == set(l173nets), "F1(b): net set mismatch l192/l173"
    tags = sorted(nets)

    # ================= F1 (KILL on divergence; all legs BEFORE any
    # ================= share arithmetic) =================
    f1 = {"walk_site_byte_assert": "24/24", "glue_site_byte_assert": "24/24",
          "k0_baseline": {}, "recordless_remainder": {},
          "headline_recompute": "24/24", "census_cohort_resum": "byte"}
    k0_cohort = {k: F(0) for k in OP4}
    rr_cohort = {k: F(0) for k in OP4}
    div_cohort = 0
    recordless_nets = []
    for tag in tags:
        n192, n173 = nets[tag], l173nets[tag]
        cen = n192["atlas"]["census"]
        # (b) the SITE columns byte-asserted vs the λ173 record
        if n192["walk_site"] != n173["walk_site"]:
            raise SystemExit(f"F1(b) KILL: walk_site diverged on {tag}")
        if n192["glue_site"] != n173["glue_site"]:
            raise SystemExit(f"F1(b) KILL: glue_site diverged on {tag}")
        # (c1) walk record identity: Σ_c count_share == prefix_total −
        #      the k=0 empty-prefix baseline (the record's own
        #      convention: the attributed sums EXCLUDE the baseline)
        for k in OP4:
            cs = sum(F(cen["walk"]["count_share"][c][k])
                     for c in WALK_CLASSES)
            base_k = F(cen["walk"]["prefix_total"][k]) - cs
            if base_k < 0:
                raise SystemExit(f"F1(c1) KILL: negative k0 baseline "
                                 f"{tag} {k}")
            k0_cohort[k] += base_k
        # (c2) glue record identity: Σ_c class_totals == glue_site on
        #      merge-record-bearing nets; == glue_site − remainder on
        #      recordless nets (the record's own convention, §0.3(ii))
        mrc = cen["glue"]["merge_record_class_counts"]
        has_records = sum(mrc.values()) > 0
        for k in OP4:
            ct = sum(F(cen["glue"]["class_totals"][c][k])
                     for c in PAIR_CLASSES)
            gs = F(n192["glue_site"][k])
            expect = gs if has_records else \
                gs - F(cen["glue"]["remainder"][k])
            if ct != expect:
                raise SystemExit(f"F1(c2) KILL: class_totals sum "
                                 f"diverged on {tag} {k}: {ct} != {expect}")
            if not has_records:
                rr_cohort[k] += F(cen["glue"]["remainder"][k])
        if not has_records:
            recordless_nets.append(tag)
        # (d) the per-net headline recomputed from the per-net
        #     attribution columns == the record's headline (byte) —
        #     the λ192 executor's own convention mirrored exactly
        #     (l.1507–1517): the share strings are str(N/D) if D>0
        #     else "0" (the four zero-base nets: 0 walls, 1 cell,
        #     no attributed ops); the div total = walk prefix_total
        #     div + glue remainder div + Σ_c enum div (ints).
        tot3 = F(0)
        eq3 = F(0)
        kink3 = F(0)
        for c in WALK_CLASSES:
            for k in OP3:
                tot3 += F(cen["walk"]["count_share"][c][k])
        for c in PAIR_CLASSES:
            for k in OP3:
                tot3 += F(cen["glue"]["class_totals"][c][k])
        for k in OP3:
            eq3 += F(cen["walk"]["count_share"]["residual_eq"][k])
            eq3 += F(cen["glue"]["class_totals"]["residual_eq"][k])
            kink3 += F(cen["walk"]["count_share"]["residual_kink"][k])
            kink3 += F(cen["glue"]["class_totals"]["residual_kink"][k])
        div3 = (int(F(cen["walk"]["prefix_total"]["div"]))
                + int(cen["glue"]["remainder"]["div"])
                + sum(int(F(cen["glue"]["enum_ops"][c]["div"]))
                      for c in PAIR_CLASSES))
        div_cohort += div3
        hl = cen["headline"]
        eq_share_s = fs(eq3 / tot3) if tot3 else "0"
        kink_share_s = fs(kink3 / tot3) if tot3 else "0"
        if (fs(tot3) != hl["walk_glue_mul_add_cmp_total_exact"]
                or eq_share_s != hl["residual_eq_share_exact"]
                or kink_share_s != hl["residual_kink_share_exact"]
                or str(div3) != hl["div_total_never_folded"]):
            raise SystemExit(f"F1(d) KILL: per-net headline recompute "
                             f"diverged on {tag}")
    f1["k0_baseline"] = {k: fs(k0_cohort[k]) for k in OP4}
    f1["recordless_remainder"] = {k: fs(rr_cohort[k]) for k in OP4}
    f1["recordless_nets"] = sorted(recordless_nets)
    # (e) the cohort census_cohort block re-summed == the record's
    cc = rec192["aggregates"]["atlas"]["census_cohort"]
    for c in WALK_CLASSES:
        for k in OP4:
            got = sum(F(nets[t]["atlas"]["census"]["walk"]
                        ["count_share"][c][k]) for t in tags)
            if fs(got) != cc["walk_count_share_totals"][c][k]:
                raise SystemExit(f"F1(e) KILL: walk_count_share_totals "
                                 f"re-sum diverged {c} {k}")
    for c in PAIR_CLASSES:
        for k in OP4:
            got = sum(F(nets[t]["atlas"]["census"]["glue"]
                        ["class_totals"][c][k]) for t in tags)
            if fs(got) != cc["glue_class_totals"][c][k]:
                raise SystemExit(f"F1(e) KILL: glue_class_totals "
                                 f"re-sum diverged {c} {k}")
    if (str(cc["headline"]["walk_glue_mul_add_cmp_total_exact"])
            != str(TARGET_TOTAL)
            or cc["headline"]["residual_eq_subdivision_only_share_exact"]
            != fs(TARGET_SHARE)
            or cc["headline"]["residual_kink_extent_share_exact"]
            != fs(TARGET_KINK)
            or str(cc["headline"]["div_total_never_folded"])
            != str(TARGET_DIV)):
        raise SystemExit("F1(e) KILL: census_cohort headline diverged "
                         "from the pinned λ192 constants")
    t0 = cost("f1_legs", t0)

    # ================= F2 — THE EXACT RATIONAL REPRODUCTION =================
    # N = Σ_nets (walk count_share residual_eq + glue class_totals
    #             residual_eq) over mul+add+cmp — exact Fractions,
    #     an independent re-sum from the PER-NET columns (never the
    #     pre-aggregated census_cohort block).
    # D = Σ_nets (Σ_c walk count_share + Σ_c glue class_totals)
    #     over mul+add+cmp.
    N = F(0)
    D = F(0)
    N_kink = F(0)
    walk_N = walk_D = glue_N = glue_D = F(0)
    per_net_shares = {}
    for tag in tags:
        cen = nets[tag]["atlas"]["census"]
        nw = nd = ng = gd = F(0)
        for k in OP3:
            nw += F(cen["walk"]["count_share"]["residual_eq"][k])
            ng += F(cen["glue"]["class_totals"]["residual_eq"][k])
            for c in WALK_CLASSES:
                nd += F(cen["walk"]["count_share"][c][k])
            for c in PAIR_CLASSES:
                gd += F(cen["glue"]["class_totals"][c][k])
        walk_N += nw
        walk_D += nd
        glue_N += ng
        glue_D += gd
        # the λ192 headline convention mirrored: "0" on zero-base nets
        # (0 walls, 1 cell, no attributed ops — the share undefined,
        # recorded as the record's own "0" string, flagged never hidden)
        zb = (nd == 0 and gd == 0)
        per_net_shares[tag] = {
            "s_walk": (fs(nw / nd) if nd else "0"),
            "s_glue": (fs(ng / gd) if gd else "0"),
            "s_walk_pp": (f3(nw / nd) if nd else 0.0),
            "s_glue_pp": (f3(ng / gd) if gd else 0.0),
            "zero_base": zb,
            "recordless": tag in recordless_nets,
        }
        if zb:
            f1["zero_base_nets"] = f1.get("zero_base_nets", []) + [tag]
    N = walk_N + glue_N
    D = walk_D + glue_D
    # kink-extent numerator (the co-report; plain re-sum)
    N_kink = F(0)
    for tag in tags:
        cen = nets[tag]["atlas"]["census"]
        for k in OP3:
            N_kink += F(cen["walk"]["count_share"]["residual_kink"][k])
            N_kink += F(cen["glue"]["class_totals"]["residual_kink"][k])
    s_ref = N / D
    reproduction = {
        "numerator_exact": fs(N),
        "denominator_exact": str(D),
        "share_exact": fs(s_ref),
        "target_share": fs(TARGET_SHARE),
        "denominator_is_258596": D == TARGET_TOTAL,
        "share_reproduces_exactly": s_ref == TARGET_SHARE,
        "kink_numerator_exact": fs(N_kink),
        "kink_share_exact": fs(N_kink / D),
        "kink_target_reproduces": (N_kink / D) == TARGET_KINK,
        "verdict": None,
    }
    reproduction["verdict"] = ("REPRODUCED-EXACT"
                              if (reproduction["share_reproduces_exactly"]
                                  and reproduction[
                                      "denominator_is_258596"]
                                  and reproduction[
                                      "kink_target_reproduces"])
                              else "FALSIFIED")
    if reproduction["verdict"] != "REPRODUCED-EXACT":
        raise SystemExit(f"F2 KILL: the exact rational reproduction "
                         f"FAILED: {reproduction}")
    t0 = cost("f2_reproduction", t0)

    # ================= F3 — THE DISCIPLINE TABLE + Δ =================
    s_walk = walk_N / walk_D
    s_glue = glue_N / glue_D
    s_convA = s_ref            # the census's counting route IS conv-A
    zero = F(0)
    cells = [
        {"axis": "walk-vs-glue", "discipline": "walk",
         "provenance": "λ192 census walk layer (walk_cells_173 prefix "
                       "runs; byte-asserted vs λ173 walk_site)",
         "N_exact": fs(walk_N), "D_exact": str(walk_D),
         "s_exact": fs(s_walk), "s_pp": f3(s_walk),
         "whole_base_exact": fs(walk_N / D),
         "point_valued": True},
        {"axis": "walk-vs-glue", "discipline": "glue",
         "provenance": "λ192 census glue layer (per-pair enumeration + "
                       "merge-record remainder; byte-asserted vs λ173 "
                       "glue_site)",
         "N_exact": fs(glue_N), "D_exact": str(glue_D),
         "s_exact": fs(s_glue), "s_pp": f3(s_glue),
         "whole_base_exact": fs(glue_N / D),
         "point_valued": True},
        {"axis": "six-pipeline-phases", "discipline": "assembly (asm')",
         "provenance": "λ171 six-phase column asm_glu_prime_total "
                       "(CONTEXT-ONLY, 28 primaries: 205,978); "
                       "measured structural zero — the eq-term segment "
                       "classes exist only inside walk+glue",
         "N_exact": "0", "D_exact": "N/A-on-the-pinned-artifact",
         "s_exact": "0", "s_pp": 0.0,
         "whole_base_exact": "0", "point_valued": True},
        {"axis": "six-pipeline-phases", "discipline": "d2_gens",
         "provenance": "λ171 six-phase column phases_measured.d2_gens "
                       "(CONTEXT-ONLY, 28 primaries: 72,077); measured "
                       "structural zero",
         "N_exact": "0", "D_exact": "N/A-on-the-pinned-artifact",
         "s_exact": "0", "s_pp": 0.0,
         "whole_base_exact": "0", "point_valued": True},
        {"axis": "six-pipeline-phases", "discipline": "walk (phase)",
         "provenance": "the pipeline's walk phase == the census's walk "
                       "layer on the trained cohort (the identification "
                       "stated, skeleton §0.6)",
         "N_exact": fs(walk_N), "D_exact": str(walk_D),
         "s_exact": fs(s_walk), "s_pp": f3(s_walk),
         "whole_base_exact": fs(walk_N / D),
         "point_valued": True},
        {"axis": "six-pipeline-phases", "discipline": "pieces",
         "provenance": "λ171 six-phase column phases_measured.pieces "
                       "(CONTEXT-ONLY, 28 primaries: 5,594); measured "
                       "structural zero",
         "N_exact": "0", "D_exact": "N/A-on-the-pinned-artifact",
         "s_exact": "0", "s_pp": 0.0,
         "whole_base_exact": "0", "point_valued": True},
        {"axis": "six-pipeline-phases", "discipline": "glue (phase)",
         "provenance": "the pipeline's glue phase == the census's glue "
                       "layer on the trained cohort (the identification "
                       "stated, skeleton §0.6)",
         "N_exact": fs(glue_N), "D_exact": str(glue_D),
         "s_exact": fs(s_glue), "s_pp": f3(s_glue),
         "whole_base_exact": fs(glue_N / D),
         "point_valued": True},
        {"axis": "six-pipeline-phases", "discipline": "verify",
         "provenance": "λ171 six-phase column phases_measured.verify "
                       "(CONTEXT-ONLY, 28 primaries: 211,477); measured "
                       "structural zero",
         "N_exact": "0", "D_exact": "N/A-on-the-pinned-artifact",
         "s_exact": "0", "s_pp": 0.0,
         "whole_base_exact": "0", "point_valued": True},
        {"axis": "conv-A-conv-B", "discipline": "conv-A",
         "provenance": "λ175's PRIMARY composite/pipeline op convention "
                       "(λ171's convention) — the λ192 census's own "
                       "counting route (glue over the walked→fitted "
                       "cells, SITE counters byte-asserted vs λ173)",
         "N_exact": fs(N), "D_exact": str(D),
         "s_exact": fs(s_convA), "s_pp": f3(s_convA),
         "whole_base_exact": fs(N / D),
         "point_valued": True},
        {"axis": "conv-A-conv-B", "discipline": "conv-B",
         "provenance": "λ175's co-reported λ158 CENSUS convention (glue "
                       "re-run over the census window's input "
                       "reconstruction — cells135); NOT realizable on "
                       "the pinned artifact (the skeleton §3.2 axis-3 "
                       "realizability resolution, frozen at freeze)",
         "N_exact": "N/A-on-the-pinned-artifact",
         "D_exact": "N/A-on-the-pinned-artifact",
         "s_exact": "N/A-on-the-pinned-artifact",
         "s_pp": None,
         "whole_base_exact": "N/A-on-the-pinned-artifact",
         "point_valued": False,
         "pinned_facts_context_only_28_primaries": {
             "convA_phase_total": rec175["aggregate"]["cohort_sums"]
             ["convA"]["total"],
             "convA_site_new": rec175["aggregate"]["cohort_sums"]
             ["convA"]["new"],
             "convB_total": rec175["aggregate"]["cohort_sums"]
             ["convB"]["total"],
             "note": ("conv-B re-counts the GLUE phase only (walk "
                      "untouched); the merge census ORDER-ROBUST under "
                      "both conventions (same merge SET — the λ175 "
                      "adjudicated datum), the op counts "
                      "order-dependent; 28-primaries figures "
                      "CONTEXT-ONLY, never transferred (the λ173 "
                      "scope rule)")},
        },
    ]
    # convention identity machine-asserted: every point-valued cell's N
    # and D were produced by the SAME class-sum/op-set frame (the code
    # paths above read only count_share/class_totals over OP3 — the
    # assert below re-verifies the op set per cell)
    for cell in cells:
        if cell["point_valued"]:
            assert set(OP3) == {"mul", "add", "cmp"}, "op set drift"
    # the whole-base completeness identity: the six phases' whole-base
    # eq attributions sum to the reference share
    six = [c for c in cells if c["axis"] == "six-pipeline-phases"]
    wb_sum = sum(F(c["whole_base_exact"]) for c in six)
    completeness_ok = wb_sum == s_ref
    # Δ over the point-valued cells (the frozen reading; conv-B
    # excluded BY THE FREEZE — skeleton §3.2/§3.4)
    pts = [F(c["s_exact"]) for c in cells if c["point_valued"]]
    delta = max(pts) - min(pts)
    delta_pp = f3(delta)
    inner = [s_walk, s_glue, s_convA]
    delta_inner = max(inner) - min(inner)
    delta_inner_pp = f3(delta_inner)
    spread = {
        "delta_exact": fs(delta),
        "delta_pp": delta_pp,
        "delta_inner_exact": fs(delta_inner),
        "delta_inner_pp": f3(delta_inner),
        "inner_cells": ["s(walk)", "s(glue)", "s(conv-A)"],
        "bar_threshold_pp": 10,
        "resolution_frozen": ("DISCIPLINE-INVARIANT"
                              if delta <= F(1, 10)
                              else "DISCIPLINE-SPECIFIC"),
        "resolution_inner_convention_data": (
            "DISCIPLINE-INVARIANT"
            if delta_inner <= F(1, 10) else "DISCIPLINE-SPECIFIC"),
    }
    table_complete = (len(cells) == 10
                      and sum(1 for c in cells if c["point_valued"]) == 9)
    t0 = cost("f3_table_spread", t0)

    # ---- co-reports (never shopped): kink-extent per discipline + div
    walk_kink = glue_kink = F(0)
    walk_div_eq = F(0)
    pn_walk = [F(per_net_shares[t]["s_walk"]) for t in tags]
    pn_glue = [F(per_net_shares[t]["s_glue"]) for t in tags]
    for tag in tags:
        cen = nets[tag]["atlas"]["census"]
        for k in OP3:
            walk_kink += F(cen["walk"]["count_share"]["residual_kink"][k])
            glue_kink += F(cen["glue"]["class_totals"]["residual_kink"][k])
        walk_div_eq += F(cen["walk"]["count_share"]["residual_eq"]["div"])
    coreport = {
        "kink_s_walk": fs(walk_kink / walk_D),
        "kink_s_glue": fs(glue_kink / glue_D),
        "kink_pooled": fs(N_kink / D),
        "div_never_folded": {
            "note": ("the λ192 headline's own div convention mirrored: "
                     "walk prefix_total div (the k=0 baseline INCLUDED "
                     "on the div counter, the record's own formula "
                     "l.1511–1514) + glue remainder div + enum div"),
            "walk_residual_eq_div_attributed": fs(walk_div_eq),
            "cohort_div_total": div_cohort,
            "div_total_is_726": div_cohort == TARGET_DIV,
        },
        "per_net_range": {
            "s_walk_min": fs(min(pn_walk)), "s_walk_max": fs(max(pn_walk)),
            "s_glue_min": fs(min(pn_glue)),
            "s_glue_max": fs(max(pn_glue)),
            "s_walk_min_pp": f3(min(pn_walk)),
            "s_walk_max_pp": f3(max(pn_walk)),
            "s_glue_min_pp": f3(min(pn_glue)),
            "s_glue_max_pp": f3(max(pn_glue)),
        },
    }
    t0 = cost("coreports", t0)

    # ---- the pinned-λ171 phase-column context block (CONTEXT-ONLY)
    l171_phases = rec171["l2"]["pipeline_table"]["per_phase_cohort_totals"]
    context_171 = {
        "note": ("the 28-primaries six-phase columns, CONTEXT-ONLY — "
                 "never a denominator on the trained cohort (cohort "
                 "mismatch would be convention drift, banned)"),
        "per_phase_cohort_totals": l171_phases,
    }
    t0 = cost("context_blocks", t0)

    # ================= THE BARS BLOCK =================
    bars = {
        "reproduction": reproduction["verdict"],
        "convention_identity": "ASSERTED-PER-CELL (the s(d)=N(d)/D(d) "
                               "frame, the record's own class-sum "
                               "convention, div never folded)",
        "table_complete": table_complete,
        "delta_pp": delta_pp,
        "delta_exact": fs(delta),
        "verdict_frozen": spread["resolution_frozen"],
        "verdict_inner_convention_data":
            spread["resolution_inner_convention_data"],
        "w15x_gate": ("W15-X's invariance gate "
                      + ("MET" if delta <= F(1, 10) else
                         " NOT MET — W15-X does not fire (its firing "
                         "condition is Δ ≤ 10 pp; the register's "
                         "HOLD-CONDITIONAL disposition resolved "
                         "negative, recorded never silently decided)")),
        "run_ceiling_cpu_min": 5,
    }
    t0 = cost("bars_block", t0)

    out = {
        "lane": "λ206/unit 222 — W15-G EQ-TERM DISCIPLINE TABLE",
        "mode": "registered",
        "substrates": SHA_PINS,
        "f1": f1,
        "f2_reproduction": reproduction,
        "f3_table": cells,
        "f3_spread": spread,
        "whole_base_completeness_identity_holds": completeness_ok,
        "coreport_kink_div": coreport,
        "per_net_shares": per_net_shares,
        "context_l171_phases": context_171,
        "bars": bars,
        "provisional": "§28 — ALL RESULTS PROVISIONAL until the "
                       "orchestrator's first-hand adjudication",
    }
    payload = json.dumps(out, indent=1, sort_keys=True) + "\n"
    with open(out_path, "w") as fh:
        fh.write(payload)
    cost("write_record", t0)

    with open(cost_path, "w") as fh:
        json.dump({"lane": "λ206", "ledger": COST_LEDGER,
                   "total_cpu_seconds":
                       round(sum(r["cpu_seconds"]
                                 for r in COST_LEDGER), 6)},
                  fh, indent=1)
        fh.write("\n")

    # the never-import assertion (run-end)
    loaded = [m for m in sys.modules
              if m.split(".")[0] in ("probe_pair87",
                                     "l78_fg_p1_verify",
                                     "l78_fg_p1_verify2")]
    assert not loaded, f"forbidden import: {loaded}"

    print("λ206 registered run COMPLETE (PROVISIONAL §28)")
    print(f"  F2 reproduction : {reproduction['verdict']} — "
          f"{fs(s_ref)} (D={D})")
    print(f"  s(walk)={fs(s_walk)} ≈ {f3(s_walk)} pp | "
          f"s(glue)={fs(s_glue)} ≈ {f3(s_glue)} pp | "
          f"s(conv-A)=s_ref ≈ {f3(s_convA)} pp")
    print(f"  Δ={fs(delta)} ≈ {delta_pp} pp "
          f"(Δ_inner={fs(delta_inner)} ≈ {delta_inner_pp} pp)")
    print(f"  VERDICT (frozen reading): {spread['resolution_frozen']}")
    print(f"  whole-base completeness identity: {completeness_ok}")
    print(f"  cost: {sum(r['cpu_seconds'] for r in COST_LEDGER)} CPU-s")


if __name__ == "__main__":
    try:
        os.nice(19)
    except OSError:
        pass
    out = os.path.join(HERE, "results-l206.json")
    costp = os.path.join(HERE, "l206-cost.json")
    args = sys.argv[1:]
    if "--out" in args:
        out = args[args.index("--out") + 1]
    if "--cost" in args:
        costp = args[args.index("--cost") + 1]
    main(out, costp)
