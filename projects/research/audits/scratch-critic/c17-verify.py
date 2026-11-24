#!/usr/bin/env python3
"""C17 audit: independent re-adjudication of exp-017 P-D' census from
results.json stored signatures, compared to stored mechanisms."""

import json
from collections import defaultdict

R = "/Users/yannikheizmann/github/research/experiments/exp-017-tropical-sizes-probe/results/results.json"
with open(R) as f:
    res = json.load(f)

nets = res["nets"]
grid_tags = {t for t, v in nets.items() if v["cohort"] == "grid"}
assert len(grid_tags) == 408, len(grid_tags)

# ---- 1. census groups: coverage / disjointness / totals -------------
seen = []
for g in res["census"]["groups"]:
    seen += g["members"]
assert len(seen) == 408, len(seen)
assert len(set(seen)) == 408, "duplicate member across census groups"
assert set(seen) == grid_tags, "census members != grid tags"
print(f"[1] census covers all 408 grid nets exactly once: OK")
print(f"    n_classes={res['census']['n_classes']} groups={len(res['census']['groups'])}")

# ---- 2. re-derive signature groups from stored sigs ------------------
def nu_of(tag):
    # tag like "(1,-7,-2)" -> string of third coord
    inner = tag[1:-1]
    parts = inner.split(",")
    return parts[2]

report = []
mismatch = []
for g in res["census"]["groups"]:
    sigs = defaultdict(list)
    for m in g["members"]:
        sigs[json.dumps(nets[m]["sig"])].append(m)  # JSON tuple->list, re-key
    if len(sigs) != g["n_signatures"]:
        mismatch.append((g["members"][0], "n_sig", len(sigs), g["n_signatures"]))
    # stored mechanisms vs recomputed
    keys = sorted(sigs.keys())
    recomputed = set()
    pair_details = []
    for i in range(len(keys)):
        for j in range(i + 1, len(keys)):
            A, B = sigs[keys[i]], sigs[keys[j]]
            nuA = {nu_of(m) for m in A}
            nuB = {nu_of(m) for m in B}
            gA = [int(x) for x in nets[A[0]]["glob"]]
            gB = [int(x) for x in nets[B[0]]["glob"]]
            perA, perB = nets[A[0]]["per"], nets[B[0]]["per"]
            cols = {k for k in range(6) if gA[k] != gB[k]}
            # representative check: every member of a sig group shares per/glob
            for m in A[1:]:
                assert nets[m]["per"] == perA and [int(x) for x in nets[m]["glob"]] == gA
            for m in B[1:]:
                assert nets[m]["per"] == perB and [int(x) for x in nets[m]["glob"]] == gB
            if perA != perB:
                recomputed.add("UNPREDICTED-per-parent-differs")
                pair_details.append((sorted(nuA), sorted(nuB), sorted(cols),
                                     "per-differs", "UNPREDICTED"))
                continue
            mech_nu1 = (nuA == {"1"}) != (nuB == {"1"})
            mech_rs = (nuA == {"0"}) != (nuB == {"0"})
            allowed = set()
            if mech_nu1:
                allowed |= {0, 5}
            if mech_rs:
                allowed |= {1}
            if cols <= allowed and allowed:
                if mech_nu1:
                    recomputed.add("nu1-wall (predicted, E-017-d/f)")
                if mech_rs:
                    recomputed.add("reader-sign (predicted, E-017-e)")
                verdict = "PREDICTED"
            else:
                lab = (f"UNPREDICTED-cols{sorted(cols)}"
                      f"-nuA{sorted(nuA)}-nuB{sorted(nuB)}")
                recomputed.add(lab)
                verdict = "UNPREDICTED"
            pair_details.append((sorted(nuA), sorted(nuB), sorted(cols),
                                 None, verdict))
    stored = set(g.get("mechanisms", []))
    if stored != recomputed:
        mismatch.append((g["members"][0], "mechs", sorted(recomputed),
                         sorted(stored)))
    # strict stratum check: no sig group mixes nu=0 (or nu=1) with others
    strata = {tuple(sorted({nu_of(m) for m in A})) for A in sigs.values()}
    for st in strata:
        if ("0" in st and len(st) > 1) or ("1" in st and len(st) > 1):
            mismatch.append((g["members"][0], "mixed-stratum", st, None))
    if len(sigs) > 1:
        report.append((g["n_members"], g["classes"], g["n_signatures"],
                       sorted(recomputed), pair_details, sorted(strata)))

print(f"[2] signature-group recomputation vs stored: "
      f"{'OK (all groups match)' if not mismatch else 'MISMATCH'}")
for m in mismatch:
    print("   MISMATCH:", m)

# ---- 3. counts cross-check -------------------------------------------
n_const = sum(1 for g in res["census"]["groups"] if g["n_signatures"] == 1)
n_split = sum(1 for g in res["census"]["groups"] if g["n_signatures"] > 1)
n_pred = sum(1 for g in res["census"]["groups"]
             if g["n_signatures"] > 1
             and all("UNPREDICTED" not in m for m in g.get("mechanisms", [])))
c = res["counts"]
print(f"[3] counts: json n_classes={c['n_census_classes']} const={c['n_census_const']} "
      f"pred_split={c['n_census_pred_split']} unpredicted={c['n_census_unpredicted']}")
print(f"    recomputed:            n_classes={len(res['census']['groups'])} const={n_const} "
      f"pred_split={n_pred} split_total={n_split}")

# ---- 4. per-split-class pair table ------------------------------------
print("[4] split classes, recomputed pairwise adjudication:")
print("    (members, class, n_sig | pair: nuA vs nuB -> cols : verdict)")
for n_members, classes, n_sig, mechs, pairs, strata in report:
    print(f"    n={n_members:3d} {classes} n_sig={n_sig} mechs={list(mechs)}")
    for nuA, nuB, cols, per, verdict in pairs:
        extra = f" per-differs" if per else ""
        print(f"        nu{nuA} vs nu{nuB} -> cols={cols} : {verdict}{extra}")
    print(f"        strata: {strata}")

# ---- 5. claims from the task ------------------------------------------
by_n = {}
for g in res["census"]["groups"]:
    by_n[g["n_members"]] = g
g56 = by_n[56]
print(f"[5] 56-member class: classes={g56['classes']} n_sig={g56['n_signatures']} "
      f"mechs={g56.get('mechanisms')}")
ci = [g for g in res["census"]["groups"] if g["classes"] == ["CI"]]
ciii = [g for g in res["census"]["groups"] if g["classes"] == ["CIII"]]
print(f"    CI groups: {[(g['n_members'], g['n_signatures'], g.get('mechanisms')) for g in ci]}")
print(f"    CIII groups: {[(g['n_members'], g['n_signatures'], g.get('mechanisms')) for g in ciii]}")
