#!/usr/bin/env python3
"""λ118 independent recount (seconds-scale, read-only) of the frozen artifacts:
- audits/lambda105-census-base-rate/census-records.jsonl (10,000 records)
- audits/lambda114-stratum-atlas/atlas-join.json (10,000 join rows)
Verifies: λ105 headline numbers; λ114 M-table + Q3 table + BAR-PREDICT;
the orchestrator critic-pass arithmetic (3,737/7,396; 2,734/4,644;
all-flat-rich-are-LL); census↔join per-net consistency.
"""
import json
from collections import Counter

CREC = "audits/lambda105-census-base-rate/census-records.jsonl"
JOIN = "audits/lambda114-stratum-atlas/atlas-join.json"

recs = []
with open(CREC) as f:
    for line in f:
        line = line.strip()
        if line:
            recs.append(json.loads(line))
assert len(recs) == 10000, len(recs)
assert [r["net"] for r in recs] == list(range(1, 10001))

join = json.load(open(JOIN))
assert len(join) == 10000
assert [r["net"] for r in join] == list(range(1, 10001))

out = []
def p(*a):
    s = " ".join(str(x) for x in a)
    out.append(s)
    print(s)

# ---------- λ105 headlines ----------
p("== λ105 recount ==")
status = Counter(r["status"] for r in recs)
p("status:", dict(status))
built = [r for r in recs if r["status"] == "ok"]
p("built:", len(built))
flagged = [r for r in recs if r["stratum"]["flagged"]]
p("flagged total (incl build-fails):", len(flagged))
p("build-fails all flagged:", sum(1 for r in recs if r["status"] != "ok" and r["stratum"]["flagged"]))

def census_complete(r):
    """The lane's frozen criterion (base_rate_census.py l.664–672), re-implemented."""
    if r["status"] != "ok":
        return False
    c = r.get("census")
    if c is None:
        return False
    oc = c["oracle_check"]
    return (c.get("n_anomalous_subseg", 0) == 0
            and c.get("n_undetermined_walls", 0) == 0
            and not c.get("origin_violations")
            and oc["n_checked"] >= 8
            and oc["n_match"] == oc["n_checked"]
            and not c.get("census_box_exceeds_certified"))

clean = [r for r in recs if not r["stratum"]["flagged"]]
p("clean (universe):", len(clean))
clean_built = [r for r in clean if r["status"] == "ok"]
p("clean built:", len(clean_built))
clean_complete = [r for r in clean if census_complete(r)]
p("clean census-complete:", len(clean_complete), "(λ105 claims 7,754)")
incomplete_reasons = Counter()
for r in clean_built:
    if not census_complete(r):
        c = r["census"]
        if c.get("census_box_exceeds_certified"):
            incomplete_reasons["box_exceeds"] += 1
        if c.get("n_undetermined_walls", 0) > 0:
            incomplete_reasons["undetermined"] += 1
        if c.get("n_anomalous_subseg", 0) > 0:
            incomplete_reasons["anomalous"] += 1
p("clean-incomplete reasons:", dict(incomplete_reasons), "(λ105 claims 1,067, all box_exceeds)")

primary = clean_complete
fr = [r for r in primary if r["census"]["flat_rich"]]
p("PRIMARY flat-rich: %d/%d = %.6f (λ105: 3737/7754 = 0.481945)" % (len(fr), len(primary), len(fr)/len(primary)))
p("enrichment 1/p̂ = %.4f (λ105: 2.07×)" % (len(primary)/len(fr)))

pm = [r for r in primary if r["census"]["piece_merge_net"]]
pm_fr = [r for r in pm if r["census"]["flat_rich"]]
p("PM nets (primary):", len(pm), "(λ105: 3,763); flat-rich among them:", len(pm_fr), "(λ105: 3,734); counterexamples:", len(pm)-len(pm_fr), "(λ105: 29)")

# cross-axis + k-histogram over primary flats_func
n_flats = 0; n_cross = 0; khist = Counter(); single_axis = 0
for r in primary:
    for fl in r["census"]["flats_func"]:
        n_flats += 1
        khist[fl["k"]] += 1
        if fl["cross_axis"]:
            n_cross += 1
        else:
            single_axis += 1
p("primary functional flats:", n_flats, "(λ105: 5,660); cross-axis:", n_cross, "(λ105: 5,588); single-axis:", single_axis, "(λ105: 72)")
p("q̂ = %.6f (λ105: 0.987279); 1/q̂ = %.4f (λ105: 1.01×)" % (n_cross/n_flats, n_flats/n_cross))
p("k-histogram:", dict(khist), "(λ105: {3: 5625, 4: 35})")

raw_fr = [r for r in built if r["census"]["flat_rich"]]
p("raw flat-rich (all built): %d/%d = %.6f (λ105: 4295/9860 = 0.435598)" % (len(raw_fr), len(built), len(raw_fr)/len(built)))
flagged_built = [r for r in built if r["stratum"]["flagged"]]
p("flagged built:", len(flagged_built), "(λ105: 1,039); flat-rich:", sum(1 for r in flagged_built if r["census"]["flat_rich"]), "(λ105: 393); census-complete:", sum(1 for r in flagged_built if census_complete(r)), "(λ105: 660)")

origin_viol = [r for r in recs if r["status"]=="ok" and r["census"].get("origin_violations")]
p("nets with origin violations (built):", len(origin_viol), "clean among them:", sum(1 for r in origin_viol if not r["stratum"]["flagged"]), "(λ105: 70 built, ALL flagged)")

# walls context
walls = [r["census"]["n_walls"] for r in primary]
p("mean walls/net (primary): %.3f (λ105: 2.870); 0-wall nets: %d (λ105: 1,195)" % (sum(walls)/len(walls), sum(1 for w in walls if w==0)))
p("no-functional-wall nets: %d (λ105: 1,215)" % sum(1 for r in primary if r["census"]["n_functional"]==0))
p("mean flats per flat-rich net: %.3f (λ105: 1.515)" % (n_flats/len(fr)))

# PM counterexample ids
pm_cx = sorted(r["net"] for r in pm if not r["census"]["flat_rich"])
p("PM counterexample ids (first 15):", pm_cx[:15], "(λ105 starts 243, 833, 852, 950, 2462, ...)")

# ---------- join recount (λ114) ----------
p("")
p("== λ114 join recount ==")
jm = Counter(r["M"] for r in join)
p("M-class sizes:", dict(jm), "(λ114: CLEAN 8491, KINK 683, DUP 330, P2A 183, P2B 168, GLUE 145; sum 10,000)")
p("sum check:", sum(jm.values()))

# per-M behaviors
for M in ["CLEAN","KINK","DUP","P2A","P2B","GLUE"]:
    rows = [r for r in join if r["M"] == M]
    bf = sum(1 for r in rows if r["status"] != "ok")
    b  = [r for r in rows if r["status"] == "ok"]
    inc = sum(1 for r in b if not r["complete"])
    prim = [r for r in b if r["complete"] and M in ("CLEAN","DUP")]
    prfr = sum(1 for r in prim if r["flat_rich"])
    p("  %-5s n=%d build-fail=%d built=%d incomplete=%d primary=%d primary-flat-rich=%d" % (M, len(rows), bf, len(b), inc, len(prim), prfr))

# consistency: join vs census per net
mism = 0
jmap = {r["net"]: r for r in join}
for r in recs:
    j = jmap[r["net"]]
    cflag = r["stratum"]["flagged"]
    jflag = j["M"] in ("KINK","GLUE","P2A","P2B")
    fr_c = r["status"]=="ok" and r["census"]["flat_rich"]
    if cflag != jflag or (r["status"]=="ok" and fr_c != j["flat_rich"]):
        mism += 1
p("census↔join flag/flat_rich mismatches:", mism, "(expect 0)")

# complete-flag consistency
cmism = 0
for r in recs:
    j = jmap[r["net"]]
    if r["status"] == "ok" and j["complete"] != census_complete(r):
        cmism += 1
p("census↔join 'complete' mismatches:", cmism, "(expect 0)")

# ---------- critic-pass arithmetic (H019 rider) ----------
p("")
p("== orchestrator critic-pass arithmetic (H019 rider) ==")
# clean = M in {CLEAN, DUP}; complete; LL stratum
prim_all = [r for r in join if r["status"]=="ok" and r["complete"] and r["M"] in ("CLEAN","DUP")]
p("primary (clean∧complete) via join:", len(prim_all), "(λ105: 7,754)")
p("primary flat-rich via join:", sum(1 for r in prim_all if r["flat_rich"]), "(λ105: 3,737)")

ll = [r for r in prim_all if r["L1"] == "LL"]
ll_fr = [r for r in ll if r["flat_rich"]]
p("LL ∧ clean ∧ complete: %d; flat-rich %d; rate = %.6f (rider: 3737/7396 = 0.5053)" % (len(ll), len(ll_fr), len(ll_fr)/len(ll)))
p("  contrast 1.00/rate = %.4f (rider: 1.98×)" % (len(ll)/len(ll_fr)))

# all flat-rich are LL?
nonll_fr = [r for r in prim_all if r["flat_rich"] and r["L1"] != "LL"]
p("flat-rich primary nets NOT LL:", len(nonll_fr), "(rider claims ALL flat-rich are LL; expect 0)")
if nonll_fr:
    p("  examples:", [(r["net"], r["L1"], r["T"]) for r in nonll_fr[:10]])

# fully-live LL restriction: no dead units, no const rows
fll = [r for r in ll if r["n_dead"] == 0 and r["n_const_rows"] == 0]
fll_fr = [r for r in fll if r["flat_rich"]]
p("fully-live LL (n_dead=0, n_const=0) ∧ clean ∧ complete: %d; flat-rich %d; rate = %.6f (rider: 2734/4644 = 0.5887)" % (len(fll), len(fll_fr), len(fll_fr)/len(fll)))
p("  contrast 1.00/rate = %.4f (rider: 1.70×)" % (len(fll)/len(fll_fr)))

# alternative fully-live definitions (sensitivity)
fll2 = [r for r in ll if r["n_dead"] == 0]
p("sensitivity: n_dead=0 only: %d / fr %d = %.6f" % (len(fll2), sum(1 for r in fll2 if r['flat_rich']), (sum(1 for r in fll2 if r['flat_rich'])/len(fll2)) if fll2 else 0))

# what are the fully-live LL types and their rates?
tc = Counter()
tfr = Counter()
for r in fll:
    tc[r["T"]] += 1
    if r["flat_rich"]:
        tfr[r["T"]] += 1
p("fully-live LL types (n, fr, rate):")
for t, n in tc.most_common():
    p("  %s: %d, %d, %.4f" % (t, n, tfr[t], tfr[t]/n))
p("  total types:", len(tc))

# ---------- λ114 Q3 table spot rows ----------
p("")
p("== λ114 Q3 table rows (primary = clean∧complete) ==")
q3 = Counter(); q3fr = Counter()
for r in prim_all:
    q3[r["T"]] += 1
    if r["flat_rich"]:
        q3fr[r["T"]] += 1
for t in ["LL|D,P,P,R","LL|P,P,P,R","LL|M,M,M,N","LL|P,P,Q,R","LL|Q,Q,Q,R","LL|D,P,Q,R","LL|D,D,D,R","LL|M,M,N,N","LL|P,Q,Q,R","LL|E,E,E,E","LL|P,P,R,R","LC|P,P,R,R","LL|Q,Q,R,R","LC|M,M,N,N","LC|Q,Q,R,R","LL|N,N,N,N"]:
    p("  %-14s n=%d fr=%d rate=%s" % (t, q3.get(t,0), q3fr.get(t,0), ("%.4f" % (q3fr[t]/q3[t])) if q3.get(t) else "n/a"))

# ---------- k=4 flats by M class ----------
p("")
p("== k=4 flats attribution ==")
k4_hosts = Counter(); k3_flats = Counter(); k4_flats = Counter()
for r in prim_all:
    for k in r["ks"]:
        if k == 4:
            k4_flats[r["M"]] += 1
            k4_hosts[r["M"]] += 1
        elif k == 3:
            k3_flats[r["M"]] += 1
p("k3 flats by M:", dict(k3_flats), "(λ114: CLEAN 5386, DUP 239)")
p("k4 flats by M:", dict(k4_flats), "(λ114: DUP 35)")
p("k4 host nets by M:", dict(k4_hosts), "(λ114: 35 hosts, all DUP)")

# ---------- BAR-PREDICT numbers ----------
p("")
p("== λ114 BAR-PREDICT ==")
bf = [r for r in join if r["status"] != "ok"]
p("build-fails:", len(bf), "by M:", dict(Counter(r["M"] for r in bf)), "(λ114: P2A 80, GLUE 56, KINK 4)")
p("universe build-fail rate: %.4f" % (len(bf)/10000))
for M in ["P2A","GLUE","KINK"]:
    rows = [r for r in join if r["M"]==M]
    p("  %s build-fail rate: %d/%d = %.3f" % (M, sum(1 for r in rows if r["status"]!="ok"), len(rows), sum(1 for r in rows if r["status"]!="ok")/len(rows)))
built_all = [r for r in join if r["status"]=="ok"]
inc_all = [r for r in built_all if not r["complete"]]
p("built-universe census-incomplete rate: %d/%d = %.4f (λ114: 1446/9860 = 0.1467)" % (len(inc_all), len(built_all), len(inc_all)/len(built_all)))
for M in ["P2A","P2B"]:
    rows = [r for r in built_all if r["M"]==M]
    inc = sum(1 for r in rows if not r["complete"])
    p("  %s incomplete: %d/%d = %.4f" % (M, inc, len(rows), inc/len(rows)))

# ---------- T-type structure (S1/S2) ----------
p("")
p("== Q1 structure ==")
tt = Counter(r["T"] for r in join)
p("realized T-types:", len(tt), "(λ114: 125)")
top16 = sum(n for _, n in tt.most_common(16))
p("top-16 coverage: %d/10000 = %.4f (λ114: 8875 = 0.8875)" % (top16, top16/10000))
p("types with n>=100:", sum(1 for n in tt.values() if n >= 100), "(λ114: 17)")
p("singleton types:", sum(1 for n in tt.values() if n == 1), "(λ114: 39)")

# const-row bonus anchor
p("")
p("== bonus anchors ==")
cc = Counter(r["L1"] for r in join)
p("L1 codes:", dict(cc))
lc = cc.get("LC",0)+cc.get("CC",0)+cc.get("CZ",0)
p("const-row nets LC+CC+CZ:", lc, "(λ114: 658)")

print()
print("ALL DONE")
