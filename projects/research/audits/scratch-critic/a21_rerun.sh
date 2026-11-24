#!/bin/bash
# A21 (exp-021 audit): re-run byte-identity check.
# Re-executes the frozen probe + registered run and compares against
# the COMMITTED artifacts (modulo wall-clock/cost fields only),
# then restores the committed artifacts git-clean.
set -e
EXP=/Users/yannikheizmann/github/research/experiments/exp-021-region-at-d3
REF=/tmp/e21_a21
mkdir -p $REF
cp "$EXP/run-output.txt" "$REF/run_ref.txt"
cp "$EXP/results/results.json" "$REF/res_ref.json"
cp "$EXP/probe-output.txt" "$REF/probe_ref.txt"
cp "$EXP/probe-output-run2.txt" "$REF/probe2_ref.txt"

python3 "$EXP/probe_smoke.py" > "$REF/probe_new.txt" 2>&1
python3 "$EXP/run_exp021.py" > "$REF/run_new.txt" 2>&1
cp "$EXP/results/results.json" "$REF/res_new.json"

python3 - "$REF" <<'EOF'
import json, re, sys
ref = sys.argv[1]
ok = True

def lines(p):
    return open(p).read().strip().split("\n")

def strip_volatile(ls):
    out = []
    for l in ls:
        if re.search(r"\(\d+(\.\d+)?s\)", l) or "wall:" in l \
                or "build time total" in l:
            continue
        out.append(l)
    return out

# probe (both committed probe outputs are from the 21-witness code)
a = strip_volatile(lines(ref + "/probe_ref.txt"))
b = strip_volatile(lines(ref + "/probe_new.txt"))
same = a == b
print("A21 probe re-run byte-identity (modulo wall-clock):",
      "PASS" if same else "FAIL")
if not same:
    ok = False
    for x, y in zip(a, b):
        if x != y:
            print("  ref:", x, "\n  new:", y)
    print("  len", len(a), len(b))
a2 = strip_volatile(lines(ref + "/probe2_ref.txt"))
same2 = a2 == b
print("A21 probe vs probe-run2 committed output:", "PASS" if same2
      else "FAIL")
if not same2:
    print("  lens", len(a2), len(b))

# run stdout
a = strip_volatile(lines(ref + "/run_ref.txt"))
b = strip_volatile(lines(ref + "/run_new.txt"))
same = a == b
print("A21 run re-run byte-identity (modulo wall-clock):",
      "PASS" if same else "FAIL")
if not same:
    ok = False
    for x, y in zip(a, b):
        if x != y:
            print("  ref:", x, "\n  new:", y)
            break
    print("  len", len(a), len(b))

# results.json modulo wall-clock fields
r0 = json.load(open(ref + "/res_ref.json"))
r1 = json.load(open(ref + "/res_new.json"))
for r in (r0, r1):
    r.pop("wall_seconds")
    for f in ("A", "B", "C"):
        r["parts"]["part" + f].pop("seconds")
same = r0 == r1
print("A21 results.json byte-identity (modulo wall-clock):",
      "PASS" if same else "FAIL")
if not same:
    ok = False

print("A21 overall:", "PASS" if ok else "FAIL")
EOF

# restore committed artifacts git-clean
cd /Users/yannikheizmann/github/research
git checkout -- experiments/exp-021-region-at-d3/results/results.json
git status --short experiments/exp-021-region-at-d3/ | head -3
echo "A21 done (artifacts restored)"
