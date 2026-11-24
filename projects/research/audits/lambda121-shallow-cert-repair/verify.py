#!/usr/bin/env python3
"""λ121 — INDEPENDENT VERIFICATION PASS (verify.py).

Deliberately shares NO code with shallowcert.py: fresh JSON parsing,
own counting logic, own completeness predicate, own mechanism
partition. Imports ONLY the λ99-adjudicated profile.py (importable-
safe; build_params is NOT called at all — the stream integrity was
already established by the characterization pass and is re-derived
here from the records' own params + the frozen par-key file).
Recounts every headline number and reads each frozen bar exactly as
worded in report.md @ a46fcc1, then prints PASS/FAIL per check.
"""
import hashlib
import importlib.util
import json
import os
import re
import sys
from fractions import Fraction as F

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
CENSUS = os.path.join(ROOT, "audits", "lambda105-census-base-rate",
                      "census-records.jsonl")
SUMMARY105 = os.path.join(ROOT, "audits", "lambda105-census-base-rate",
                          "summary.json")
KEYS = os.path.join(ROOT, "experiments", "exp-039-fg1-entropy-headroom",
                    "keys-fg-p1b.json")
PROFILE = os.path.join(ROOT, "audits", "lambda99-h017-profile-seed",
                       "profile.py")

spec = importlib.util.spec_from_file_location("profile_l99_v", PROFILE)
profile = importlib.util.module_from_spec(spec)
spec.loader.exec_module(profile)

REPAIRED = os.path.join(HERE, "repaired-records.jsonl")
CHARZ = os.path.join(HERE, "characterize.json")
TIMINGS = os.path.join(HERE, "repair-timings.json")
REDGREEN = os.path.join(HERE, "redgreen.json")

results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" — {detail}" if detail else ""),
          flush=True)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def complete(cc):
    """Own reimplementation of the λ105 completeness predicate."""
    oc = cc["oracle_check"]
    return (cc["n_anomalous_subseg"] == 0
            and cc["n_undetermined_walls"] == 0
            and not cc["origin_violations"]
            and oc["n_checked"] >= 8
            and oc["n_match"] == oc["n_checked"]
            and not cc["census_box_exceeds_certified"])


def mechanism(cc):
    oc = cc["oracle_check"]
    why = []
    if cc["n_anomalous_subseg"]:
        why.append("anom")
    if cc["n_undetermined_walls"]:
        why.append("undet")
    if cc["origin_violations"]:
        why.append("origviol")
    if oc["n_match"] != oc["n_checked"]:
        why.append("oracle_mismatch")
    if oc["n_checked"] < 8:
        why.append("oracle_depth")
    if cc["census_box_exceeds_certified"]:
        why.append("box_exceeds")
    return "+".join(why) if why else "none"


def params_of(r):
    return ([[F(x) for x in row] for row in r["params"][0]],
            [F(x) for x in r["params"][1]],
            [[F(x) for x in row] for row in r["params"][2]],
            [F(x) for x in r["params"][3]],
            [F(x) for x in r["params"][4]])


def main():
    print("=== λ121 INDEPENDENT VERIFICATION (verify.py; no shallowcert code) ===",
          flush=True)
    sha = sha256_file(CENSUS)
    check("frozen census file sha256 unchanged",
          sha == "8b45c6258a9015c0938b949309a880c8a5b59de7db6f7fd7fd4fdcca69626fdd",
          sha)

    recs = []
    with open(CENSUS) as fh:
        for line in fh:
            line = line.strip()
            if line:
                recs.append(json.loads(line))
    check("10,000 records, ids in order 1..10000",
          len(recs) == 10000 and [r["net"] for r in recs] == list(range(1, 10001)))

    keys = json.load(open(KEYS))
    pk_bad = sum(1 for n, r in enumerate(recs, start=1)
                 if profile.par_key(*params_of(r)) != r["par_key"]
                 or r["par_key"] != keys[n - 1]["par"])
    check("par_key(params) == stored par_key == frozen keys-fg-p1b (10,000/10,000)",
          pk_bad == 0, f"mismatches {pk_bad}")

    det_bad = 0
    for r in recs:
        if r["status"] != "ok":
            continue
        det = profile.detectors_l92(*params_of(r))
        if (bool(det["rb2"]) or det["lvl1"] is not None) != r["stratum"]["flagged"]:
            det_bad += 1
    check("independent detector recount == stored stratum.flagged (9,860/9,860)",
          det_bad == 0, f"mismatches {det_bad}")

    built = [r for r in recs if r["status"] == "ok"]
    clean = [r for r in built if not r["stratum"]["flagged"]]
    comp = [r for r in clean if complete(r["census"])]
    inc = [r for r in clean if not complete(r["census"])]
    check("stratum anchors 140 / 9,860 / 8,821 / 7,754 / 1,067",
          (len(recs) - len(built), len(built), len(clean), len(comp), len(inc))
          == (140, 9860, 8821, 7754, 1067),
          f"{len(recs)-len(built)}/{len(built)}/{len(clean)}/{len(comp)}/{len(inc)}")

    fr = sum(1 for r in comp if r["census"]["flat_rich"])
    check("flat-rich complete 3,737/7,754", (fr, len(comp)) == (3737, 7754),
          f"{fr}/{len(comp)}")
    kh = {}
    for r in comp:
        for f in r["census"]["flats_func"]:
            kh[f["k"]] = kh.get(f["k"], 0) + 1
    check("flat k-histogram {3: 5625, 4: 35}", kh == {3: 5625, 4: 35}, str(kh))
    pm_ids = sorted(r["net"] for r in comp
                    if r["census"]["piece_merge_net"]
                    and not r["census"]["flat_rich"])
    s105 = json.load(open(SUMMARY105))
    check("PM counterexamples 29, id-list equal to frozen λ105 summary.json",
          len(pm_ids) == 29 and pm_ids == sorted(s105["fails"]["pm_converse_counterexamples"]),
          f"n={len(pm_ids)}")
    fr_all = sum(1 for r in clean if r["census"]["flat_rich"])
    check("flat-rich among all clean built 3,902/8,821",
          (fr_all, len(clean)) == (3902, 8821), f"{fr_all}/{len(clean)}")

    # frozen 500-id sample (λ105 draw, recomputed here from the seed rule)
    def lcg(seed):
        x = seed
        while True:
            x = (1664525 * x + 1013904223) % (2 ** 32)
            yield x
    g = lcg(20261122)
    ids, seen = [], set()
    while len(ids) < 500:
        nid = next(g) % 10000 + 1
        if nid not in seen:
            seen.add(nid)
            ids.append(nid)
    slice_n = sum(1 for r in comp if r["net"] in set(ids))
    check("frozen-500 ∩ complete slice = 394 (BAR-NEUTRAL N2 population)",
          slice_n == 394, f"{slice_n}")

    mech = {}
    for r in inc:
        m = mechanism(r["census"])
        mech[m] = mech.get(m, 0) + 1
    check("mechanism partition over the 1,067 = {box_exceeds: 1067} (BAR-MECHANISM)",
          mech == {"box_exceeds": 1067}, str(mech))

    mclass = {}
    for r in inc:
        pn = params_of(r)
        det = profile.detectors_l92(*pn)
        if bool(det["rb2"]) or det["lvl1"] is not None:
            cls = "FLAGGED"
        elif profile.empty_profile(*pn):
            cls = "CLEAN"
        else:
            cls = "DUP"
        mclass[cls] = mclass.get(cls, 0) + 1
    check("per-M-class breakdown CLEAN 1,036 / DUP 31 (no flagged)",
          mclass == {"CLEAN": 1036, "DUP": 31}, str(mclass))

    mhist = {}
    zero_wall = 0
    ochist = {}
    for r in inc:
        cc = r["census"]
        mhist[cc["certified_M"]] = mhist.get(cc["certified_M"], 0) + 1
        if cc["n_walls"] == 0:
            zero_wall += 1
        c = cc["oracle_check"]["n_checked"]
        ochist[c] = ochist.get(c, 0) + 1
    check("0-wall nets among the 1,067 = 357", zero_wall == 357, f"{zero_wall}")
    check("oracle n_checked == 10 on all 1,067 (oracle 10/10)",
          ochist == {10: 1067}, str(ochist))
    B = sum(r["census"]["build_seconds"] + r["census"]["census_seconds"]
            for r in inc)
    check("BAR-COST baseline B recomputed", abs(B - 94.197) < 0.01, f"B={B:.3f}s")

    # ---------------- repaired-records recount ----------------
    rep = []
    with open(REPAIRED) as fh:
        for line in fh:
            line = line.strip()
            if line:
                rep.append(json.loads(line))
    inc_ids = sorted(r["net"] for r in inc)
    check("repaired-records: 1,067 lines, id set == the clean-incomplete set",
          len(rep) == 1067 and sorted(r["net"] for r in rep) == inc_ids)
    stored_by_id = {r["net"]: r for r in recs}

    n_rescued = 0
    n_ctd = 0
    n_e2 = 0
    joint_pts = 0
    joint_agree = 0
    n_bad = 0
    oracle_depth = 0
    verbatim_ok = 0
    deep_complete_ok = 0
    reason_ok = 0
    pk_ok = 0
    boxm_ok = 0
    for r in rep:
        s = stored_by_id[r["net"]]
        rs = r["rescue"]
        if rs["census_complete"]:
            n_rescued += 1
        n_ctd += len(rs["contradictions"])
        n_e2 += rs["engine2"]["n_disagreements"]
        joint_pts += rs["joint"]["n_points"]
        joint_agree += rs["joint"]["n_agree"]
        n_bad += rs["joint"]["n_bad"]
        if rs["oracle_rescue_depth"]:
            oracle_depth += 1
        if r["census_block_original"] == s["census"]:
            verbatim_ok += 1
        if complete(rs["deepened"]):
            deep_complete_ok += 1
        if r["reasons_original"] == "box_exceeds":
            reason_ok += 1
        if r["par_key"] == s["par_key"]:
            pk_ok += 1
        if rs["region_box_M"] == "4":
            boxm_ok += 1
    check("BAR-RESCUE: census_complete=true on ≥ 90% of the 1,067",
          n_rescued / 1067 >= 0.90, f"{n_rescued}/1067 = {n_rescued/1067:.4f}")
    check("BAR-RESCUE (strict reading): rescued 1,067/1,067 = 100%",
          n_rescued == 1067, f"{n_rescued}/1067")
    check("zero contradictions across all 1,067 (skeleton §3.3 comparator)",
          n_ctd == 0, f"total {n_ctd}")
    check("two engines: 0 disagreements across all 1,067",
          n_e2 == 0, f"total {n_e2}")
    check("joint value check: n_agree == n_points on every net, 0 bad",
          n_bad == 0 and joint_pts == joint_agree,
          f"{joint_agree}/{joint_pts} points, bad {n_bad}")
    check("oracle depth rescues (predicted 0 — all stored oracles 10/10)",
          oracle_depth == 0, f"{oracle_depth}")
    check("original census block preserved VERBATIM in every repaired record",
          verbatim_ok == 1067, f"{verbatim_ok}/1067")
    check("the deepened census block ITSELF satisfies the λ105 completeness predicate",
          deep_complete_ok == 1067, f"{deep_complete_ok}/1067")
    check("reasons_original == box_exceeds on all (single-mechanism attribution)",
          reason_ok == 1067, f"{reason_ok}/1067")
    check("par_key preserved; region_box_M == '4' on all",
          pk_ok == 1067 and boxm_ok == 1067,
          f"{pk_ok}/1067, {boxm_ok}/1067")

    tim = json.load(open(TIMINGS))
    check("BAR-COST: repair CPU ≤ 3.0×B (B = summed stored build+census seconds)",
          tim["cpu_seconds"] <= 3.0 * B,
          f"cpu {tim['cpu_seconds']:.1f}s vs 3B = {3*B:.1f}s "
          f"({tim['cpu_seconds']/B:.3f}×B)")
    check("BAR-COST: wall ≤ 900 s", tim["wall_seconds"] <= 900,
          f"wall {tim['wall_seconds']:.1f}s")

    # ---------------- BAR-NEUTRAL / V3 / V4 output cross-checks ----------------
    ntext = open(os.path.join(HERE, "neutral-output.txt")).read()
    check("BAR-NEUTRAL N2: 394/394 byte-match modulo the 2 declared timing "
          "fields; phase-B would-fire 0",
          "394/394 equal; mismatches 0" in ntext
          and "phase-B would-fire count 0" in ntext)
    stext = open(os.path.join(HERE, "shadow-output.txt")).read()
    check("BAR-NEUTRAL N3: deepening shadow on first 500 complete "
          "certified_M=='4' nets, 0 diffs",
          "500/500 nets with 0 diffs; diffs 0 (required 0)" in stext)
    elig = sum(1 for r in comp if r["census"]["certified_M"] == "4")
    check("N3 population recheck: 932 eligible complete M=4 nets, first 500 run",
          elig == 932 and "eligible complete M=4 nets: 932" in stext, f"{elig}")
    rg = json.load(open(REDGREEN))
    check("V3 red/green: all witnesses REJECT both seeded corruptions; "
          "green controls 0 disagreements",
          len(rg) == 5 and all(x["rejected"] for x in rg)
          and all(x["green_dis"] == 0 for x in rg))
    dtext = open(os.path.join(HERE, "determinism-output.txt")).read()
    check("V4 determinism: 50/50 byte-identical rescue blocks on re-run",
          "50/50" in dtext and "diffs 0 (required 0)" in dtext)
    rtext = open(os.path.join(HERE, "repair-output.txt")).read()
    check("compute discipline: ps-audit performed; exp-042 (PID 78473) "
          "present and untouched; frozen sha re-checked after the run",
          "78473" in rtext and "(unchanged: True)" in rtext)

    # ---------------- characterize.json cross-check ----------------
    ch = json.load(open(CHARZ))
    check("characterize.json headline numbers == this recount",
          ch["counts"] == {"build_fail": 140, "built": 9860, "clean": 8821,
                           "complete": 7754, "incomplete": 1067}
          and ch["mechanism_partition"] == {"box_exceeds": 1067}
          and ch["mclass_recount"] == {"CLEAN": 1036, "DUP": 31}
          and ch["zero_wall_nets"] == 357
          and ch["pm_counterexamples_n"] == 29
          and ch["slice500_complete_n"] == 394
          and ch["oracle_checked_hist"] == {"10": 1067}
          and ch["m_recompute_mismatch"] == 0
          and ch["detector_recount_mismatch"] == 0
          and ch["stream_mismatches"] == 0)

    n_pass = sum(1 for _, ok, _ in results if ok)
    print(f"\n=== verify.py: {n_pass}/{len(results)} checks PASS ===", flush=True)
    if n_pass < len(results):
        sys.exit(1)


if __name__ == "__main__":
    main()
