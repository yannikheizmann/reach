#!/bin/bash
# A20 — byte-identity re-run of the exp-020 registered run.
# Backs up the committed artifacts, re-runs run_exp020.py, compares
# (stdout minus timing lines; results.json minus meta.cost), then
# RESTORES the committed artifacts. No set -e: a FAIL exit from the
# run must still trigger backup/restore + comparison.
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
SCR="$ROOT/audits/scratch-critic"
E20="$ROOT/experiments/exp-020-d3-wall-inventory"

cp "$E20/results/results.json" "$SCR/e20-a20-backup-results.json"
cp "$E20/results/run-output.txt" "$SCR/e20-a20-backup-run-output.txt"

cd "$E20"
python3 run_exp020.py > "$SCR/e20-a20-fresh-run-output.txt" 2>&1
echo "RERUN_EXIT=$?"
cp results/results.json "$SCR/e20-a20-fresh-results.json"

mv "$SCR/e20-a20-backup-results.json" results/results.json
mv "$SCR/e20-a20-backup-run-output.txt" results/run-output.txt

python3 - "$SCR" <<'EOF'
import json, re, sys
scr = sys.argv[1]

def strip_timing(t):
    return [l for l in t.splitlines()
            if not re.search(r"\(\d+s\)$|sweep: \d+s$|wall time: \d+s$"
                             r"|elapsed \d+\.\d+s$", l)]

old = strip_timing(open(f"{scr}/e20-a20-backup-run-output.txt").read())
new = strip_timing(open(f"{scr}/e20-a20-fresh-run-output.txt").read())
print("stdout (timing-stripped) lines:", len(old), "vs", len(new))
same_out = old == new
print("STDOUT_IDENTITY:", same_out)
a = json.load(open(f"{scr}/e20-a20-backup-results.json"))
b = json.load(open(f"{scr}/e20-a20-fresh-results.json"))
cost_a = a["meta"].pop("cost", None)
cost_b = b["meta"].pop("cost", None)
same_json = a == b
print("RESULTS_JSON_IDENTITY (minus meta.cost):", same_json)
if not same_json:
    for k in a:
        if a[k] != b.get(k):
            print("DIFFERS:", k)
            break
print("A20_VERDICT:", "PASS" if same_out and same_json else "FAIL")
EOF
git -C "$ROOT" status --short experiments/exp-020-d3-wall-inventory/results/
