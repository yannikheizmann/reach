"""X-H44 scratch diagnosis: WHY does nu-1|-7|0 disagree?
Runs ONLY the failing net through both arms and diffs the two
complexes structurally (walls first, then the serialized cells).
Exact arithmetic throughout (machinery is exact; Z3 arm exact)."""
import sys, json
sys.path.insert(0, "/Users/yannikheizmann/github/research/audits/h044-smt-proof-carrying-extraction")
import executor as E

nets, ok = E.load_universe()
tag = "nu-1|-7|0"
net = nets[tag]
print(f"[diag] net {tag} sizes={list(map(int, net.sizes))}")

mach = E.machinery_complex(net)
print(f"[diag] machinery: walls_stored={mach['walls_stored']} "
      f"pieces_stored={mach['pieces_stored']} "
      f"real_walls={len(mach['real_walls'])}")
for w in sorted(mach["real_walls"]):
    print("  mach wall:", [E.fstr(v) for v in w])

smtc = E.smt_extract(net)
print(f"[diag] smt: real_walls={len(smtc['real_walls'])} "
      f"n_realized={smtc['n_realized']} "
      f"n_empty_proven={smtc['n_empty_proven']}")
for w in sorted(smtc["real_walls"]):
    print("  smt wall:", [E.fstr(v) for v in w])

print("[diag] walls equal:", smtc["real_walls"] == mach["real_walls"])
sw, mw = E.serialize_complex(smtc), E.serialize_complex(mach)
print("[diag] serialized complexes equal:", sw == mw)
open("/Users/yannikheizmann/github/research/audits/h044-smt-proof-carrying-extraction/diag-nu-1-7-0-mach.json", "w").write(mw)
open("/Users/yannikheizmann/github/research/audits/h044-smt-proof-carrying-extraction/diag-nu-1-7-0-smt.json", "w").write(sw)

a, b = json.loads(mw), json.loads(sw)  # a=mach, b=smt
if a["walls"] != b["walls"]:
    print("[diag] WALL DIFF: mach:", a["walls"], " smt:", b["walls"])
tm_a, tm_b = a["term_map"], b["term_map"]
print(f"[diag] term_map sizes: mach={len(tm_a)} smt={len(tm_b)}")
only_a = sorted(set(tm_a) - set(tm_b))
only_b = sorted(set(tm_b) - set(tm_a))
print("[diag] cells only in MACH:", only_a)
print("[diag] cells only in SMT :", only_b)
for k in sorted(set(tm_a) & set(tm_b)):
    if tm_a[k] != tm_b[k]:
        print(f"[diag] TERM DIFF at cell {k}: mach={tm_a[k]} smt={tm_b[k]}")
print("[diag] done")
