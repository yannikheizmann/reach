#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
λ155 LINE-SHARE (unit 171, C-5) — the exact cross-net wall-line
recurrence census + class-stratified storage accounting over the
8,821-net clean denominator.

Worker lane, PROVISIONAL (§28). Preregistration: the report skeleton
(audits/lambda155-line-share/report.md, commit ec2aa93) is BEFORE this
file's creating commit (WRITE-FIRST); the skeleton froze the bars,
the operationalizations, the byte conventions, and this plan.

MACHINERY PROVENANCE: λ127's frozen Engine-1 canon_lines is loaded
IMPORTLIB-DIRECT with the sha256 pin asserted at load (the λ150
13a6f9b-lineage idiom; sha 18f7c247…93e91). NEVER sign-only dedup (the
λ150 G2 lesson). probe_l92.py and l78-fg-p1-verify2.py are NEVER
imported. No state; pure joins over frozen records; exact
fractions.Fraction in EVERY line key, count, byte sum, and accounting
path (F3); floats ONLY in timing records.

Stages (each run separately, output committed per stage):
  --stage l0 : engine pin + join batteries B1-B3 + the F1 200-line
               normalization spot-check (independent hand
               transcription vs the frozen engine) + control
               assertions (proportional collapse).
  --stage l1 : the line multiset + recurrence table + per-net class
               join (PRIMARY on-box; SENSITIVITY all-walls).
  --stage l2 : the storage accounting at P ∈ {0,1,2,4,8} + per-class
               break-even P* + composition table + the merger-group
               control (register-literal + G2-spirit core) + the
               bar-decision inputs.
"""

import argparse
import hashlib
import importlib.util
import json
import os
import sys
import time
from collections import Counter, defaultdict
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
CENSUS = os.path.join(ROOT, "audits/lambda105-census-base-rate",
                      "census-records.jsonl")
L149 = os.path.join(ROOT, "audits/lambda149-tri-notion",
                    "l149-l1-join.jsonl")
ENGINE = os.path.join(ROOT, "audits/lambda127-cell-census",
                      "cellcensus.py")
ENGINE_SHA = ("18f7c247da783ab36d2b6585f7333d8b724bd5a114314e5e84"
              "c8ea20a5973e91")
KEYS = os.path.join(ROOT, "audits/scratch-l87/replaytree/experiments",
                    "exp-039-fg1-entropy-headroom/keys-fg-p1b.json")

# the 8 registered cross-net byte-identical KEY merger groups (λ141
# l.231-233; exp-039 README l.331) — (repaired_side, stored_side)
MERGER_PAIRS = [(357, 1410), (458, 224), (2228, 6017), (2307, 3420),
                (2307, 8425), (3092, 4981), (6616, 3048),
                (6616, 5791), (8128, 7646), (8981, 8244)]

P_GRID = [0, 1, 2, 4, 8]


def load_engine():
    h = hashlib.sha256(open(ENGINE, "rb").read()).hexdigest()
    assert h == ENGINE_SHA, "engine sha pin FAILED: %s" % h
    spec = importlib.util.spec_from_file_location("l127_cellcensus",
                                                  ENGINE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod, h


def hand_canonical(a, b, c):
    """Independent transcription of the pinned convention (λ127
    cellcensus.py canonical_line l.230-234 + canon_lines l.511-531),
    used ONLY by the F1 spot-check — the census itself runs the
    frozen engine."""
    if (a, b) == (0, 0):
        return None
    if a < 0 or (a == 0 and b < 0):
        a, b, c = -a, -b, -c
    k = a if a != 0 else b
    return (a / k, b / k, c / k)


def hand_canon_list(raw):
    out, seen = [], set()
    for (a, b, c) in raw:
        L = hand_canonical(a, b, c)
        if L is None:
            continue
        if L not in seen:
            seen.add(L)
            out.append(L)
    return out


def load_census():
    recs = {}
    for line in open(CENSUS):
        r = json.loads(line)
        recs[r["net"]] = r
    return recs


def clean_denominator(recs):
    return sorted(n for n, r in recs.items()
                  if r.get("status") == "ok"
                  and not r["stratum"]["flagged"])


def group_of(nf, flat):
    """VERBATIM λ141 kf_join.py l.201-205 (first-match partition)."""
    if nf == 0:
        return "DEGENERATE"
    if nf in (1, 2):
        return "LOW-WALL"
    if flat:
        return "FLAT-RICH"
    return "GENERIC"


def raw_walls(rec, onbox_only):
    raw = []
    for w in rec["census"]["walls"]:
        if onbox_only and not w.get("on_box", False):
            continue
        ln = w["line"]
        raw.append((F(ln[0]), F(ln[1]), F(ln[2])))
    return raw


def fs(x):
    return str(F(x))


def entry_bytes(L):
    """CH-MIN-style line entry (λ142 §4.4 per-rational convention):
    len(str(Fraction(v))) + 1 separator byte per rational."""
    return sum(len(fs(v)) + 1 for v in L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", required=True,
                    choices=["l0", "l1", "l2"])
    args = ap.parse_args()
    t0 = time.process_time()

    eng, sha = load_engine()
    recs = load_census()
    clean = clean_denominator(recs)
    assert len(clean) == 8821, len(clean)
    cls = {n: group_of(recs[n]["census"]["n_functional"],
                       recs[n]["census"]["flat_rich"]) for n in clean}

    # ---------------- L0 ----------------
    if args.stage == "l0":
        out = {"engine_sha256": sha, "denominator": len(clean)}

        # B1/B2: the λ149 join battery
        l149 = {}
        for line in open(L149):
            r = json.loads(line)
            l149[r["net"]] = r
        b1_nf = b1_kv = b2 = missing = 0
        snf = 0
        for n in clean:
            j = l149.get(n)
            if j is None:
                missing += 1
                continue
            if (recs[n]["census"]["n_functional"]
                    == j["n_functional_census"]):
                b1_nf += 1
            if (recs[n]["census"]["n_functional"]
                    == j["n_functional_kv"]):
                b1_kv += 1
            if recs[n]["census"]["flat_rich"] == j["flat_rich"]:
                b2 += 1
            snf += recs[n]["census"]["n_functional"]
        csize = Counter(cls[n] for n in clean)
        out["B1_nfunctional_census"] = [b1_nf, 8821]
        out["B1_nfunction_kv"] = [b1_kv, 8821]
        out["B2_flat_rich"] = [b2, 8821]
        out["B1_missing"] = missing
        out["sum_nfunctional"] = snf
        assert snf == 23180, snf
        out["SYS4_sizes"] = dict(csize)
        out["B3_flatrich_vs_conc_3902"] = [csize["FLAT-RICH"], 3902]
        out["LIVE_size"] = csize["FLAT-RICH"] + csize["GENERIC"]

        # inventory pins
        tot = onbox = offbox = fonbox = 0
        for n in clean:
            for w in recs[n]["census"]["walls"]:
                tot += 1
                if w.get("on_box"):
                    onbox += 1
                    if w["functional"]:
                        fonbox += 1
                else:
                    offbox += 1
        out["walls_total"] = tot
        out["walls_onbox"] = onbox
        out["walls_offbox"] = offbox
        out["walls_onbox_functional"] = fonbox

        # F1: the 200-line normalization spot-check — independent
        # hand transcription vs the frozen engine
        spot_lines = 0
        spot_agree = 0
        spot_nets = 0
        net_list_agree = 0
        skipped_nonline = 0
        for n in clean:
            if spot_lines >= 200:
                break
            raw = raw_walls(recs[n], True)
            spot_nets += 1
            eng_list, eng_skip = eng.canon_lines(raw)
            hand_list = hand_canon_list(raw)
            if eng_list == hand_list:
                net_list_agree += 1
            skipped_nonline += eng_skip
            for (a, b, c) in raw:
                if spot_lines >= 200:
                    break
                spot_lines += 1
                single, _ = eng.canon_lines([(a, b, c)])
                if hand_canonical(a, b, c) == single[0]:
                    spot_agree += 1
        out["F1_spot_lines"] = spot_lines
        out["F1_spot_agree"] = spot_agree
        out["F1_spot_nets"] = spot_nets
        out["F1_net_list_agree"] = net_list_agree
        out["F1_skipped_nonline"] = skipped_nonline
        f1_ok = (spot_agree == spot_lines
                 and net_list_agree == spot_nets)
        out["F1_VERDICT"] = "PASS" if f1_ok else "FAIL-KILL"

        # control assertions: the engine's proportional collapse (the
        # λ150 G2 class guard — sign-only dedup would overcount)
        ls, sk = eng.canon_lines([(F(1), F(1), F(2)),
                                  (F(2), F(2), F(4))])
        out["proportional_collapse_pair"] = [len(ls), sk]  # [1,0]
        ls2, _ = eng.canon_lines([(F(-1), F(1), F(3))])
        out["negation_test"] = [fs(v) for v in ls2[0]]
        out["control_assertions_PASS"] = (
            len(ls) == 1 and sk == 0
            and ls2[0] == (F(1), F(-1), F(-3)))

        out["cpu_seconds"] = time.process_time() - t0
        json.dump(out, open(os.path.join(HERE, "l155-l0.json"), "w"),
                  sort_keys=True, indent=1)
        print(json.dumps(out, sort_keys=True, indent=1))
        return

    # ---------------- L1 ----------------
    if args.stage == "l1":
        # per-net canonical line lists (PRIMARY on-box)
        net_lines = {}
        skipped = 0
        for n in clean:
            raw = raw_walls(recs[n], True)
            ls, sk = eng.canon_lines(raw)
            net_lines[n] = ls
            skipped += sk
        line_nets = defaultdict(list)
        for n in clean:
            for L in net_lines[n]:
                line_nets[L].append(n)
        recur = {L: ns for L, ns in line_nets.items() if len(ns) >= 2}

        # sensitivity: all-walls reading
        aw_line_nets = defaultdict(list)
        for n in clean:
            raw = raw_walls(recs[n], False)
            ls, _ = eng.canon_lines(raw)
            for L in ls:
                aw_line_nets[L].append(n)
        aw_recur = {L: ns for L, ns in aw_line_nets.items()
                    if len(ns) >= 2}

        # sharing nets per class
        sharing_nets = set()
        live_sharing = set()
        for L, ns in recur.items():
            for n in ns:
                sharing_nets.add(n)
                if cls[n] in ("FLAT-RICH", "GENERIC"):
                    live_sharing.add(n)
        csize = Counter(cls[n] for n in clean)
        share_by_class = Counter(cls[n] for n in sharing_nets)
        live_size = csize["FLAT-RICH"] + csize["GENERIC"]

        # shared-line class stratification
        within = Counter()
        spanning = {}
        for L, ns in recur.items():
            cs = {cls[n] for n in ns}
            if len(cs) == 1:
                within[cs.pop()] += 1
            else:
                spanning[L] = sorted(cs)

        # degenerate-atom context: denominator members of the
        # 1,503-net top fk class (the (a)-column top class)
        keys = json.load(open(KEYS))
        fkc = Counter()
        for r in keys:
            if r["func"]:
                fkc[r["func"]] += 1
        top_key, top_size = fkc.most_common(1)[0]
        top_members_clean = sorted(
            n for n in clean
            if any(k["n"] == n and k["func"] == top_key
                   for k in keys))
        top_sharing = sum(1 for n in top_members_clean
                          if n in sharing_nets)
        out = {
            "denominator": len(clean),
            "skipped_nonline_total": skipped,
            "distinct_lines_all": len(line_nets),
            "total_canonical_line_slots": sum(
                len(v) for v in net_lines.values()),
            "recurrence_lines": len(recur),
            "sharing_nets": len(sharing_nets),
            "share_by_class": dict(share_by_class),
            "SYS4_sizes": dict(csize),
            "LIVE_size": live_size,
            "live_sharing_nets": len(live_sharing),
            "live_sharing_fraction": "%d/%d" % (
                len(live_sharing), live_size),
            "live_sharing_ge_1pct": (
                len(live_sharing) * 100 >= live_size),
            "shared_lines_within_class": dict(within),
            "shared_lines_spanning": {
                "%s|%s" % (fs(L[0]), fs(L[1])) + "|" + fs(L[2]):
                v for L, v in spanning.items()},
            "sensitivity_allwalls": {
                "distinct_lines_all": len(aw_line_nets),
                "recurrence_lines": len(aw_recur)},
            "degenerate_atom_context": {
                "top_key": top_key, "top_size_survivors": top_size,
                "top_members_in_denominator":
                    len(top_members_clean),
                "top_members_sharing": top_sharing},
            "cpu_seconds": time.process_time() - t0,
        }
        # the full recurrence table (machine record)
        with open(os.path.join(HERE, "l155-l1-lines.jsonl"), "w") as f:
            for L in sorted(recur, key=lambda t: (
                    -len(recur[t]), t)):
                ns = recur[L]
                f.write(json.dumps({
                    "line": [fs(L[0]), fs(L[1]), fs(L[2])],
                    "n_nets": len(ns),
                    "nets": ns,
                    "classes": sorted({cls[n] for n in ns}),
                }, sort_keys=True) + "\n")
        json.dump(out, open(os.path.join(HERE, "l155-l1.json"), "w"),
                  sort_keys=True, indent=1)
        print(json.dumps(out, sort_keys=True, indent=1))
        return

    # ---------------- L2 ----------------
    assert args.stage == "l2"
    net_lines = {}
    for n in clean:
        raw = raw_walls(recs[n], True)
        ls, _ = eng.canon_lines(raw)
        net_lines[n] = ls
    line_nets = defaultdict(list)
    for n in clean:
        for L in net_lines[n]:
            line_nets[L].append(n)
    recur = {L: ns for L, ns in line_nets.items() if len(ns) >= 2}
    cls = {n: group_of(recs[n]["census"]["n_functional"],
                       recs[n]["census"]["flat_rich"]) for n in clean}

    # byte accounting (λ142 conventions, skeleton §4)
    ebytes = {L: entry_bytes(L) for L in recur}
    bs_total = sum((len(ns) - 1) * ebytes[L]
                   for L, ns in recur.items())
    refs_total = sum(len(ns) - 1 for ns in recur.values())
    occ_total = sum(len(ns) for ns in recur.values())

    # per-class member attribution (representative = smallest net id
    # stays inline; every other occurrence is a reference attributed
    # to its own net's class)
    bs_cls = Counter()
    ref_cls = Counter()
    for L, ns in recur.items():
        e = ebytes[L]
        rep = min(ns)
        for n in ns:
            if n != rep:
                bs_cls[cls[n]] += e
                ref_cls[cls[n]] += 1

    value = {P: bs_total - P * refs_total for P in P_GRID}
    value_full = {P: bs_total - P * occ_total for P in P_GRID}
    pstar_cls = {}
    for c in ["DEGENERATE", "LOW-WALL", "FLAT-RICH", "GENERIC"]:
        if ref_cls[c] > 0:
            pstar_cls[c] = {
                "bytes_saved": bs_cls[c], "references": ref_cls[c],
                "Pstar": "%d/%d" % (bs_cls[c], ref_cls[c]),
                "Pstar_frac": float(F(bs_cls[c], ref_cls[c])),
                "Pstar_int_floor": bs_cls[c] // ref_cls[c]}
        else:
            pstar_cls[c] = {"bytes_saved": 0, "references": 0,
                            "Pstar": None}
    live_bs = bs_cls["FLAT-RICH"] + bs_cls["GENERIC"]
    live_ref = ref_cls["FLAT-RICH"] + ref_cls["GENERIC"]
    pstar_live = ({"bytes_saved": live_bs, "references": live_ref,
                   "Pstar": "%d/%d" % (live_bs, live_ref),
                   "Pstar_frac": float(F(live_bs, live_ref)),
                   "Pstar_int_floor": live_bs // live_ref}
                  if live_ref > 0 else
                  {"bytes_saved": 0, "references": 0, "Pstar": None})
    llive_bs = live_bs + bs_cls["LOW-WALL"]
    llive_ref = live_ref + ref_cls["LOW-WALL"]
    pstar_llive = ({"bytes_saved": llive_bs, "references": llive_ref,
                    "Pstar": "%d/%d" % (llive_bs, llive_ref)}
                   if llive_ref > 0 else
                   {"bytes_saved": 0, "references": 0,
                    "Pstar": None})

    # composition fractions (bytes-saved mass by class)
    comp = {c: (bs_cls[c], (F(bs_cls[c], bs_total)
                             if bs_total else F(0)))
            for c in ["DEGENERATE", "LOW-WALL", "FLAT-RICH",
                      "GENERIC"]}
    e_dist = sorted(ebytes.values())
    out = {
        "recurrence_lines": len(recur),
        "bytes_saved_total": bs_total,
        "references_total": refs_total,
        "occurrences_total": occ_total,
        "value_by_P_PRIMARY": {str(P): value[P] for P in P_GRID},
        "value_by_P_FULLTABLE": {str(P): value_full[P]
                                 for P in P_GRID},
        "Pstar_corpus": {
            "Pstar": "%d/%d" % (bs_total, refs_total),
            "Pstar_int_floor": (bs_total // refs_total
                                if refs_total else None)},
        "Pstar_by_class": pstar_cls,
        "Pstar_LIVE_FR_GEN": pstar_live,
        "Pstar_Llive_nf_ge_1_secondary": pstar_llive,
        "composition_bytes_saved_by_class": {
            c: {"bytes": v[0],
                "fraction": "%d/%d" % (v[1].numerator,
                                       v[1].denominator),
                "approx": float(v[1])} for c, v in comp.items()},
        "entry_bytes_distribution": {
            "min": e_dist[0] if e_dist else None,
            "max": e_dist[-1] if e_dist else None,
            "mean": ("%d/%d" % (sum(e_dist), len(e_dist))
                     if e_dist else None)},
        "cpu_seconds": time.process_time() - t0,
    }

    # the merger-group control — register-literal + G2-spirit core
    ctrl = {"pairs": [], "literal_full_linesharing_pairs": 0,
           "in_denominator_pairs": 0}
    for (a, b) in MERGER_PAIRS:
        ra, rb = recs.get(a), recs.get(b)
        la, _ = eng.canon_lines(raw_walls(ra, True))
        lb, _ = eng.canon_lines(raw_walls(rb, True))
        sa, sb = set(la), set(lb)
        in_denom = (a in set(clean)) and (b in set(clean))
        full = (sa == sb and len(sa) > 0)
        shares = len(sa & sb)
        ctrl["pairs"].append({
            "repaired": a, "stored": b,
            "repaired_flagged": ra["stratum"]["flagged"],
            "stored_flagged": rb["stratum"]["flagged"],
            "in_denominator": in_denom,
            "n_lines_repaired": len(sa), "n_lines_stored": len(sb),
            "shared_lines": shares,
            "full_line_sharing": full})
        if full:
            ctrl["literal_full_linesharing_pairs"] += 1
        if in_denom:
            ctrl["in_denominator_pairs"] += 1
    both_walled = [p for p in ctrl["pairs"]
                   if p["n_lines_repaired"] > 0
                   and p["n_lines_stored"] > 0]
    ctrl["core_pairs"] = len(both_walled)
    ctrl["core_sharing_pairs"] = sum(
        1 for p in both_walled if p["shared_lines"] >= 1)
    ctrl["core_VERDICT"] = (
        "PASS" if ctrl["core_sharing_pairs"] == ctrl["core_pairs"]
        else "FAIL-KILL")
    out["merger_control"] = ctrl

    # bar-decision inputs (the read itself is the report's, from
    # these exact numbers)
    l1 = json.load(open(os.path.join(HERE, "l155-l1.json")))
    out["bar_inputs"] = {
        "live_sharing_nets": l1["live_sharing_nets"],
        "LIVE_size": l1["LIVE_size"],
        "live_ge_1pct": l1["live_sharing_ge_1pct"],
        "Pstar_LIVE_nonneg": (live_ref > 0 and F(live_bs, live_ref)
                              >= 0),
        "recurrence_lines": len(recur)}
    json.dump(out, open(os.path.join(HERE, "l155-l2.json"), "w"),
              sort_keys=True, indent=1)
    print(json.dumps(out, sort_keys=True, indent=1))


if __name__ == "__main__":
    main()
