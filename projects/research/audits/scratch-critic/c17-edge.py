#!/usr/bin/env python3
"""C17 audit: drive the REAL classifier code text (run_exp017.py lines
313-351, extracted verbatim and exec'd) through synthetic signature-pair
cases, including the required edge case nu={"1/2"} vs nu={"3/2"}."""

SRC = ("/Users/yannikheizmann/github/research/experiments/"
       "exp-017-tropical-sizes-probe/run_exp017.py")

with open(SRC) as f:
    lines = f.readlines()

# lines[312:351] == file lines 313..351, the pairwise classifier block
block_txt = "".join((l[12:] if l.strip() else "\n")
                    for l in lines[312:351])
assert block_txt.splitlines()[0] == "keys = sorted(sigs.keys())", \
    block_txt.splitlines()[0]
assert block_txt.splitlines()[-1].strip() == f'f"cols{{sorted(cols)}}"))', \
    block_txt.splitlines()[-1]
print("[extract] run_exp017.py lines 313-351 loaded verbatim "
      f"({len(block_txt.splitlines())} lines)")
print("          first: " + block_txt.splitlines()[0])
print("          mech_nu1 line: " +
      [l for l in block_txt.splitlines() if "mech_nu1 = " in l][0].strip())
print("          mech_rs line:  " +
      [l for l in block_txt.splitlines() if "mech_rs = " in l][0].strip())


def classify(sigs_members, nets_data):
    """sigs_members: {sig_key: [(w,d,nu), ...]}; nets_data maps member
    tuple -> (glob6 ints, per dict). Returns (mechs, unpredicted)."""
    results = {"nets": {}}
    for (w, d, nu), (glob, per) in nets_data.items():
        results["nets"][f"({w},{d},{nu})"] = {
            "glob": [str(x) for x in glob], "per": per}
    ns = {"sigs": sigs_members, "results": results,
          "entry": {"members": ["<synthetic>"]}, "unpredicted": []}
    exec(block_txt, ns)
    return sorted(ns["mechs"]), ns["unpredicted"]


def case(name, membersA, membersB, globA, globB,
         perA=None, perB=None, expect=None):
    perA = {"s0": ["1", "1", "1", "1", "8", "3"]} if perA is None else perA
    perB = perA if perB is None else perB
    nets = {}
    for m, g, per in ([(m, globA, perA) for m in membersA] +
                      [(m, globB, perB) for m in membersB]):
        nets[m] = (g, per)
    mechs, unp = classify({("sigA",): membersA, ("sigB",): membersB}, nets)
    ok = "OK" if expect is None else ("OK" if mechs == expect else "XX")
    print(f"  [{ok}] {name}")
    print(f"        mechs={mechs} unpredicted={len(unp)}")
    return mechs


BASE = [4, 3, 4, 2, 13, 4]          # (P_B,Q_B,ref,f_B,FD,P_R2)
def glob_with(**kw):
    g = list(BASE)
    for k, v in kw.items():
        g[{"P_B": 0, "Q_B": 1, "ref": 2, "f_B": 3, "FD": 4, "P_R2": 5}[k]] = v
    return g

print("\n[3] edge case (required): nu={'1/2'} vs nu={'3/2'} — neither wall")
case("1/2 vs 3/2, cols={Q_B}", [(1, 2, "1/2")], [(1, 3, "3/2")],
     glob_with(Q_B=1), BASE,
     expect=["UNPREDICTED-cols[1]-nuA['1/2']-nuB['3/2']"])
case("1/2 vs 3/2, cols={P_B,P_R2}", [(1, 2, "1/2")], [(1, 3, "3/2")],
     glob_with(P_B=2, P_R2=3), BASE,
     expect=["UNPREDICTED-cols[0, 5]-nuA['1/2']-nuB['3/2']"])
case("1/2 vs 3/2, cols={Q_B,P_B}", [(1, 2, "1/2")], [(1, 3, "3/2")],
     glob_with(Q_B=1, P_B=2), BASE,
     expect=["UNPREDICTED-cols[0, 1]-nuA['1/2']-nuB['3/2']"])

print("\n(a) reader-sign: one side exactly nu={'0'}, cols within {Q_B} only")
case("0 vs 1/2, cols={Q_B} -> reader-sign",
     [(1, 2, "0")], [(1, 3, "1/2")], glob_with(Q_B=1), BASE,
     expect=["reader-sign (predicted, E-017-e)"])
case("0 vs 1/2, cols={P_B} -> UNPREDICTED",
     [(1, 2, "0")], [(1, 3, "1/2")], glob_with(P_B=3), BASE,
     expect=["UNPREDICTED-cols[0]-nuA['0']-nuB['1/2']"])
case("0 vs 1/2, cols={Q_B,P_R2} -> UNPREDICTED",
     [(1, 2, "0")], [(1, 3, "1/2")], glob_with(Q_B=1, P_R2=3), BASE,
     expect=["UNPREDICTED-cols[1, 5]-nuA['0']-nuB['1/2']"])
case("0 vs 1/2, cols={ref} -> UNPREDICTED",
     [(1, 2, "0")], [(1, 3, "1/2")], glob_with(ref=5), BASE,
     expect=["UNPREDICTED-cols[2]-nuA['0']-nuB['1/2']"])

print("\n(b) nu=1 wall: one side exactly nu={'1'}, cols within {P_B,P_R2}")
case("1 vs 1/2, cols={P_B} -> nu1-wall",
     [(1, 2, "1")], [(1, 3, "1/2")], glob_with(P_B=3), BASE,
     expect=["nu1-wall (predicted, E-017-d/f)"])
case("1 vs 1/2, cols={P_R2} -> nu1-wall",
     [(1, 2, "1")], [(1, 3, "1/2")], glob_with(P_R2=3), BASE,
     expect=["nu1-wall (predicted, E-017-d/f)"])
case("1 vs 1/2, cols={P_B,P_R2} -> nu1-wall",
     [(1, 2, "1")], [(1, 3, "1/2")], glob_with(P_B=3, P_R2=3), BASE,
     expect=["nu1-wall (predicted, E-017-d/f)"])
case("1 vs 1/2, cols={Q_B} -> UNPREDICTED",
     [(1, 2, "1")], [(1, 3, "1/2")], glob_with(Q_B=1), BASE,
     expect=["UNPREDICTED-cols[1]-nuA['1']-nuB['1/2']"])
case("1 vs 1/2, cols={P_B,Q_B} -> UNPREDICTED",
     [(1, 2, "1")], [(1, 3, "1/2")], glob_with(P_B=3, Q_B=1), BASE,
     expect=["UNPREDICTED-cols[0, 1]-nuA['1']-nuB['1/2']"])
case("1 vs 1/2, cols={FD} -> UNPREDICTED",
     [(1, 2, "1")], [(1, 3, "1/2")], glob_with(FD=12), BASE,
     expect=["UNPREDICTED-cols[4]-nuA['1']-nuB['1/2']"])

print("\n(c) per-parent difference, or columns without matching stratum")
case("per differs (cols match reader-sign) -> UNPREDICTED-per-parent",
     [(1, 2, "0")], [(1, 3, "1/2")], glob_with(Q_B=1), BASE,
     perA={"s0": ["1", "1", "1", "1", "8", "3"]},
     perB={"s0": ["2", "1", "1", "1", "8", "3"]},
     expect=["UNPREDICTED-per-parent-differs"])
case("per differs, cols empty -> UNPREDICTED-per-parent",
     [(1, 2, "1")], [(1, 3, "1/2")], BASE, BASE,
     perA={"s0": ["1"]}, perB={"s0": ["2"]},
     expect=["UNPREDICTED-per-parent-differs"])
case("cols={Q_B} but strata {1/2} vs {2} (no wall) -> UNPREDICTED",
     [(1, 2, "1/2")], [(1, 3, "2")], glob_with(Q_B=1), BASE,
     expect=["UNPREDICTED-cols[1]-nuA['1/2']-nuB['2']"])
case("mixed side {0,1/2} is NOT the nu=0 stratum",
     [(1, 2, "0"), (1, 3, "1/2")], [(1, 4, "3/2")],
     glob_with(Q_B=1), BASE,
     expect=["UNPREDICTED-cols[1]-nuA['0', '1/2']-nuB['3/2']"])
case("mixed side {1,1/2} is NOT the nu=1 stratum",
     [(1, 2, "1"), (1, 3, "1/2")], [(1, 4, "3/2")],
     glob_with(P_B=3, P_R2=3), BASE,
     expect=["UNPREDICTED-cols[0, 5]-nuA['1', '1/2']-nuB['3/2']"])
case("both sides nu={'0'} (nu=0 vs nu=0 diff) -> UNPREDICTED",
     [(1, 2, "0")], [(1, 3, "0")], glob_with(Q_B=1), BASE,
     expect=["UNPREDICTED-cols[1]-nuA['0']-nuB['0']"])
case("both sides nu={'1'} (nu=1 vs nu=1 diff) -> UNPREDICTED",
     [(1, 2, "1")], [(1, 3, "1")], glob_with(P_B=3), BASE,
     expect=["UNPREDICTED-cols[0]-nuA['1']-nuB['1']"])

print("\n(d) both mechanisms: nu={'0'} vs nu={'1'}, union {P_B,Q_B,P_R2}")
case("0 vs 1, cols={Q_B,P_B,P_R2} -> accepted (both labels)",
     [(1, 2, "0")], [(1, 3, "1")],
     glob_with(Q_B=1, P_B=2, P_R2=3), glob_with(Q_B=2, P_B=1, P_R2=3),
     expect=["nu1-wall (predicted, E-017-d/f)",
             "reader-sign (predicted, E-017-e)"])
case("0 vs 1, cols={P_B} only -> accepted (within union)",
     [(1, 2, "0")], [(1, 3, "1")], glob_with(P_B=3), BASE,
     expect=["nu1-wall (predicted, E-017-d/f)",
             "reader-sign (predicted, E-017-e)"])
case("0 vs 1, cols={ref} -> UNPREDICTED (outside union)",
     [(1, 2, "0")], [(1, 3, "1")], glob_with(ref=5), BASE,
     expect=["UNPREDICTED-cols[2]-nuA['0']-nuB['1']"])
case("0 vs 1, cols={Q_B,ref} -> UNPREDICTED (outside union)",
     [(1, 2, "0")], [(1, 3, "1")], glob_with(Q_B=1, ref=5), BASE,
     expect=["UNPREDICTED-cols[1, 2]-nuA['0']-nuB['1']"])

print("\n[obs] robustness observations (not required by checklist):")
case("pure {0} vs mixed {0,1/2}, cols={Q_B} -> accepted by code",
     [(1, 2, "0")], [(1, 3, "0"), (1, 4, "1/2")],
     glob_with(Q_B=1), BASE,
     expect=["reader-sign (predicted, E-017-e)"])
case("pure {1} vs mixed {1,1/2}, cols={P_B} -> accepted by code",
     [(1, 2, "1")], [(1, 3, "1"), (1, 4, "1/2")],
     glob_with(P_B=3), BASE,
     expect=["nu1-wall (predicted, E-017-d/f)"])
