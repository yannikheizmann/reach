#!/usr/bin/env python3
"""λ87: compare the registered exp-051 artifacts vs my fresh replay,
ignoring ONLY timing meta fields (determinism check)."""
import json, re, sys

REG = "/Users/yannikheizmann/github/research/experiments/exp-051-h015-comparison-key-census"
REP = "/Users/yannikheizmann/github/research/audits/scratch-l87/replaytree/experiments/exp-051-h015-comparison-key-census"

TIMING_KEYS = {"seconds_wallclock_meta", "seconds_per_stage_meta",
               "seconds_AK_keys_meta", "seconds_total_meta",
               "near_cap_flag", "total_seconds_wallclock_meta",
               "cohort_level_seconds_meta", "b_approx_meta"}

diffs = []

def scrub(o, path="$"):
    if isinstance(o, dict):
        return {k: ("<<TIMING>>" if k in TIMING_KEYS else scrub(v, path + "." + k))
                for k, v in sorted(o.items())}
    if isinstance(o, list):
        return [scrub(v, path + "[%d]" % i) for i, v in enumerate(o)]
    return o

a = scrub(json.load(open(REG + "/results-e051.json")))
b = scrub(json.load(open(REP + "/results-e051.json")))
if a == b:
    print("RESULTS JSON: IDENTICAL modulo timing meta (all non-timing fields)")
else:
    def walk(x, y, p="$"):
        if type(x) != type(y):
            diffs.append((p, x, y)); return
        if isinstance(x, dict):
            for k in set(x) | set(y):
                if k not in x or k not in y:
                    diffs.append((p + "." + str(k), x.get(k, "<MISSING>"), y.get(k, "<MISSING>")))
                else:
                    walk(x[k], y[k], p + "." + str(k))
        elif isinstance(x, list) and len(x) == len(y):
            for i, (u, v) in enumerate(zip(x, y)):
                walk(u, v, p + "[%d]" % i)
        elif x != y:
            diffs.append((p, x, y))
    walk(a, b)
    print("RESULTS JSON DIFFS (mod timing meta):", len(diffs))
    for p, x, y in diffs[:20]:
        print("  ", p, "reg=", str(x)[:80], "replay=", str(y)[:80])

# run-output.txt: strip stage timing lines + battery smoke timing + totals
def norm_out(p):
    out = []
    for ln in open(p):
        if re.search(r"done at \d|\(total \d|wall-clock: \d|within 2x|< 60s cap each", ln):
            continue
        out.append(ln)
    return out

oa = norm_out(REG + "/run-output.txt")
ob = norm_out(REP + "/run-output.txt")
if oa == ob:
    print("RUN-OUTPUT: IDENTICAL modulo timing lines (%d lines)" % len(oa))
else:
    print("RUN-OUTPUT DIFFS:")
    import difflib
    for ln in list(difflib.unified_diff(oa, ob, "registered", "replay"))[:60]:
        print(ln, end="")
