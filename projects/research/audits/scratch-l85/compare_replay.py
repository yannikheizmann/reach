#!/usr/bin/env python3
"""l85 (i): byte-consistency of the replay vs the registered artifacts."""
import json, re, sys

REG = "/Users/yannikheizmann/github/research/experiments/exp-049-h016-separability-census/results-e049.json"
REP = "/Users/yannikheizmann/github/research/audits/scratch-l85/results-e049.json"

META = {"seconds_wallclock_meta", "seconds_per_stage_meta"}

def load(p):
    with open(p) as f:
        return json.load(f)

a, b = load(REG), load(REP)
fails = []

def cmp_record(name, ra, rb):
    for k in sorted(set(ra) | set(rb)):
        if k in META:
            continue
        if ra.get(k) != rb.get(k):
            fails.append("%s: field %r differs:\n  reg=%r\n  rep=%r"
                         % (name, k, ra.get(k), rb.get(k)))

# top-level scalars
for k in ("prereg", "launched", "selftest_battery_passed"):
    if a[k] != b[k]:
        fails.append("top-level %r: %r vs %r" % (k, a[k], b[k]))
for stratum in ("cohort", "degenerate"):
    if set(a[stratum]) != set(b[stratum]):
        fails.append("%s net-name sets differ" % stratum)
        continue
    for n in a[stratum]:
        cmp_record("%s/%s" % (stratum, n), a[stratum][n], b[stratum][n])
if a["adjudication"] != b["adjudication"]:
    fails.append("adjudication differs: %r vs %r"
                 % (a["adjudication"], b["adjudication"]))

print("per-net record comparison (all fields EXCEPT the marked timing metas):")
if fails:
    for f in fails:
        print("DIFF", f)
    sys.exit(1)
print("  28 cohort + 414 degenerate + adjudication: ALL IDENTICAL")

# transcripts: strip timing numbers, then diff
def norm(path, total_line):
    out = []
    for ln in open(path):
        ln = ln.rstrip("\n")
        ln = re.sub(r"\d+\.\d\ds", "Ts", ln)
        ln = re.sub(r"total wall-clock: \d+\.\d+s", "total wall-clock: Ts", ln)
        if ln.startswith("results -> "):
            ln = "results -> <path>"
        out.append(ln)
    return out

la = norm("/Users/yannikheizmann/github/research/experiments/exp-049-h016-separability-census/run-output.txt", None)
lb = norm("/Users/yannikheizmann/github/research/audits/scratch-l85/run-output.txt", None)
if la == lb:
    print("  transcript: byte-identical after timing-number normalization")
else:
    for i, (x, y) in enumerate(zip(la, lb)):
        if x != y:
            print("TRANSCRIPT DIFF line %d:\n  reg=%r\n  rep=%r" % (i+1, x, y))
            fails.append("transcript")
            break
    if len(la) != len(lb):
        print("TRANSCRIPT length differs: %d vs %d" % (len(la), len(lb)))
        fails.append("transcript-len")
    sys.exit(1)

# also verify the JSON exactness discipline: every non-meta numeric string is a Fraction string
bad = []
def check_exact_strings(stratum):
    for n, r in a[stratum].items():
        for k in ("nu_per_kink_PRIMARY", "beta_per_box_secondary",
                  "coverage_area_sum", "hsup_B", "hsup_W"):
            if k in r and not re.fullmatch(r"-?\d+(/\d+)?", r[k]):
                bad.append((n, k, r[k]))
        for k in r.get("LB_components", {}).values() if False else []:
            pass
        for k, v in r.get("LB_components", {}).items():
            if not re.fullmatch(r"-?\d+(/\d+)?", v):
                bad.append((n, "LB_components." + k, v))
check_exact_strings("cohort"); check_exact_strings("degenerate")
print("  exact-string discipline (Fraction strings for all bound/coverage values):",
      "PASS" if not bad else "FAIL %r" % bad)

print("VERDICT:", "PASS" if not fails else "FAIL")
sys.exit(1 if fails else 0)
