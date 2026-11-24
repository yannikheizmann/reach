#!/usr/bin/env python3
"""UNIT NINETY-NINE (lambda74) structural verification — 2026-11-21.

First-hand, exact-arithmetic checks that need NO ladder solving:
 (S1) per-net wall counts, triple points (locations+counts), parallel
      classes -> verify results-e038.json 'triple_points' + transcript
      headers + the FC-P3 prereg census {(0,3):6,...} and '18/28 no
      parallel classes';
 (S2) all 56 rungs: forms count + atoms count (deterministic build)
      vs every 'forms N (walls W), atoms M' transcript header;
 (S3) rand13/rand28 (the K<=2-representable pocket): triple points?;
 (S4) JSON vs transcript X2-style diff (cert weights, pts, localization
      strings, verdict); X1 verdict-line prefix check; X5 vs the
      PREDICTION-TABLE first-epoch rows;
 (S5) arithmetic identities: seconds sums; 13/12/3 d2_min split; six
      non-localization rungs; rigidity instances; definitional
      biconditional mass=0 <=> d2_min>1/16; sparsity stats; K<=2 and
      K=3 atom-count formulas (incl. the compute-boundary check).
Serial, single CPU, exact Fractions. Output: l74-verify-struct-output.txt
"""
import importlib.util, json, os, re, sys
from fractions import Fraction as F
from itertools import combinations

HERE = ("/Users/yannikheizmann/github/research/experiments/"
        "exp-038-dualpair-forms-census")
E028 = ("/Users/yannikheizmann/github/research/experiments/"
        "exp-028-hinge-expansions")
SCRATCH = ("/Users/yannikheizmann/github/research/audits/"
           "scratch-exp038-landing")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


fc1 = _load("fc1", os.path.join(E028, "run_fc1.py"))
m38 = _load("m38", os.path.join(HERE, "run_exp038.py"))
reps = fc1.reps

NETS = m38.NETS
res = json.load(open(os.path.join(HERE, "results-e038.json")))
tran = open(os.path.join(HERE, "run-output-b2.txt")).read().splitlines()

out = []
def P(*a):
    s = " ".join(str(x) for x in a)
    out.append(s)
    print(s, flush=True)

# ---------- S1: walls, triples, parallel classes ----------
def parallel_classes(walls):
    """Group walls by direction (normal up to scaling). Classes with
    >= 2 members counted; also return list of (size, count) data."""
    dirs = {}
    for (a, b, c) in walls:
        a, b = F(a), F(b)
        # canonical direction: slope a/b if b != 0, else vertical
        key = (a / b, F(1)) if b != 0 else (F(1), F(0))
        dirs.setdefault(key, []).append((a, b, c))
    sizes = sorted((len(v) for v in dirs.values() if len(v) >= 2),
                   reverse=True)
    nclasses = len(sizes)
    return nclasses, sizes, dirs

P("== S1: walls / triple points / parallel classes (28 nets) ==")
census = {}
nets_with_parallel = []
for netk in NETS:
    net, _ = fc1.random_net(netk)
    rep = reps.build(net)
    walls = [tuple(w) for w in rep["region"]["walls"]]
    triples = m38.wall_triple_points(walls)
    ncl, sizes, dirs = parallel_classes(walls)
    key = (ncl, len(triples))
    census[key] = census.get(key, 0) + 1
    j = res[str(netk)]
    jtrip = {k: v for k, v in j["triple_points"].items()}
    ok_walls = (j["walls"] == len(walls))
    ok_trip = (len(jtrip) == len(triples))
    # verify each JSON triple point location + multiplicity exactly
    ok_locs = True
    for pstr, mult in jtrip.items():
        m = re.match(r"\(Fraction\((-?\d+), (\d+)\), Fraction\((-?\d+), (\d+)\)\)", pstr)
        pt = (F(int(m.group(1)), int(m.group(2))),
              F(int(m.group(3)), int(m.group(4))))
        if pt not in triples or triples[pt] != mult:
            ok_locs = False
    if ncl >= 1:
        nets_with_parallel.append((netk, ncl, sizes))
    P("rand%02d: walls=%d triples=%d parallel_classes=%d sizes=%s "
      "| JSON walls ok=%s triples ok=%s locs ok=%s"
      % (netk, len(walls), len(triples), ncl, sizes,
         ok_walls, ok_trip, ok_locs))
P("census (parallel_classes, triples) -> count:", dict(sorted(census.items())))
P("prereg claim: {(0,3):6,(0,2):7,(0,1):8,(1,3):3,(1,2):3,(1,1):1}")
P("nets with >=1 parallel class: %d -> %s" % (len(nets_with_parallel),
                                               nets_with_parallel))
P("'18/28 have no parallel classes' -> actual no-parallel count = %d"
  % sum(1 for netk in NETS
        if parallel_classes([tuple(w) for w in
            reps.build(fc1.random_net(netk)[0])["region"]["walls"]])[0] == 0))

# ---------- S3: rand13 / rand28 ----------
P("")
P("== S3: the K<=2-representable pocket (rand13, rand28) ==")
for netk in (13, 28):
    net, _ = fc1.random_net(netk)
    rep = reps.build(net)
    walls = [tuple(w) for w in rep["region"]["walls"]]
    triples = m38.wall_triple_points(walls)
    ncl, sizes, _ = parallel_classes(walls)
    P("rand%02d: walls=%d triples=%d parallel_classes=%d sizes=%s"
      % (netk, len(walls), len(triples), ncl, sizes))

# ---------- S2: forms/atoms for all 56 rungs ----------
P("")
P("== S2: forms/atoms headers, 56 rungs ==")
def header_lines():
    """Extract transcript per-rung headers in order."""
    hdr = []
    cur = None
    for ln in tran:
        m = re.match(r"NET rand(\d+): (\d+) walls, (\d+) triple points", ln)
        if m:
            cur = int(m.group(1))
        m = re.match(r"  forms (\d+) \(walls (\d+)\), atoms (\d+)", ln)
        if m:
            hdr.append((cur, int(m.group(1)), int(m.group(2)),
                        int(m.group(3))))
    return hdr

hdrs = header_lines()
P("transcript headers found: %d (expect 56)" % len(hdrs))
idx = 0
bad = 0
for netk in NETS:
    net, _ = fc1.random_net(netk)
    rep = reps.build(net)
    walls = [tuple(w) for w in rep["region"]["walls"]]
    triples = m38.wall_triple_points(walls)
    j = res[str(netk)]
    for rung, wd in ((1, False), (2, True)):
        raw = list(fc1.library_forms(net)) + m38.dual_raw(walls, wd)
        forms_all = fc1.dedup_forms(raw)
        atoms = list(fc1.build_atoms(forms_all))
        h = hdrs[idx]
        ok = (h[0] == netk and h[1] == len(forms_all)
              and h[2] == len(walls) and h[3] == len(atoms))
        if not ok:
            bad += 1
        # atom formula check 2n^2+3
        formula_ok = (len(atoms) == 2 * len(forms_all) ** 2 + 3)
        P("rand%02d.r%d: forms=%d atoms=%d | transcript (%d,%d,%d,%d) "
          "match=%s formula(2n^2+3)=%s"
          % (netk, rung, len(forms_all), len(atoms),
             h[0], h[1], h[2], h[3], ok, formula_ok))
        idx += 1
P("header mismatches: %d" % bad)

# ---------- S4: JSON vs transcript ----------
P("")
P("== S4: X1/X2/X5 cross-checks ==")
# X1
vline = [l for l in tran if l.startswith("VERDICT:")]
jv = res["verdict"]
P("X1: transcript verdict line: %r" % vline[0])
P("X1: JSON verdict: %r" % jv)
P("X1 PASS(prefix-stripped) = %s" % (vline[0][len("VERDICT: "):] == jv))

# X2: per-rung cert/pts/localization vs JSON
tj = {}   # (net, rung) -> dict(cert_weights, pts, d2_min, d2_median, mass)
cur = None; rung = 0
for ln in tran:
    m = re.match(r"NET rand(\d+):", ln)
    if m:
        cur = int(m.group(1)); rung = 0
    m = re.match(r"  forms ", ln)
    if m:
        rung += 1
    m = re.match(r"  iter \d+: INCONSISTENT over (\d+) pts", ln)
    if m:
        tj.setdefault((cur, rung), {})["pts"] = int(m.group(1))
    m = re.match(r"  certificate: (\d+) weights, (\d+)/(\d+) atoms, "
                 r"integral f = (\S+), verified=(\S+)", ln)
    if m:
        tj.setdefault((cur, rung), {}).update(
            {"cert_weights": int(m.group(1)),
             "atoms_ok": m.group(2) == m.group(3),
             "integral": m.group(4),
             "verified": m.group(5)})
    m = re.match(r"  localization: (.*)$", ln)
    if m:
        d = eval(m.group(1).replace("'", '"'))
        tj[(cur, rung)].update(d)
mism = 0
for netk in NETS:
    j = res[str(netk)]
    for rung in (1, 2):
        t = tj[(netk, rung)]
        r = j["rung%d" % rung]
        lok = (t["d2_min"] == r["localization"]["d2_min"]
               and t["d2_median"] == r["localization"]["d2_median"]
               and t["mass_within_quarter"] ==
               r["localization"]["mass_within_quarter"]
               and t["support"] == r["localization"]["support"])
        cok = (t["cert_weights"] == r["cert_weights"]
               and t["pts"] == r["pts"]
               and t["verified"] == "True" and r["cert_verified"]
               and t["integral"] == "1" and t["atoms_ok"])
        if not (lok and cok):
            mism += 1
            P("  MISMATCH rand%02d.r%d: t=%s r=%s" % (netk, rung, t, r))
P("X2: 56 rungs compared; mismatches = %d" % mism)
P("X2: cert_weights range = %d..%d (expect 30..271)" %
  (min(t["cert_weights"] for t in tj.values()),
   max(t["cert_weights"] for t in tj.values())))

# X5: prediction table rows
pred = open(os.path.join(HERE, "PREDICTION-TABLE-first-epoch.md")
            ).read().splitlines()
pcerts = {}
for ln in pred:
    m = re.match(r"\| rand(\d+) \| (\d) \| (\d+) \| (\d+)/(\d+) \| "
                 r"f = (\d+) \| (\S+) \|", ln)
    if m:
        pcerts[(int(m.group(1)), int(m.group(2)))] = (int(m.group(3)),
                                                     int(m.group(4)))
ploc = {}
for ln in pred:
    m = re.match(r"\| (\d+)\.(\d) \| (\d+) \| (\S+) \| (\S+) \| (\S+) \|", ln)
    if m and m.group(1).isdigit():
        ploc[(int(m.group(1)), int(m.group(2)))] = (int(m.group(3)),
                                                    m.group(4), m.group(5),
                                                    m.group(6)[1:-1]
                                                    if m.group(6).startswith("`")
                                                    else m.group(6))
P("X5: prediction-table certificates: %d (expect 13)" % len(pcerts))
x5bad = 0
for (netk, rung), (w, atoms) in sorted(pcerts.items()):
    t = tj[(netk, rung)]
    ok = (t["cert_weights"] == w)
    if not ok:
        x5bad += 1
        P("  X5 CERT MISMATCH rand%02d.r%d: table %dw vs landed %dw"
          % (netk, rung, w, t["cert_weights"]))
P("X5 cert mismatches: %d" % x5bad)
# localization rows: net.rung -> support, d2_min, d2_median, mass
plocrows = {}
for ln in pred:
    m = re.match(r"\| (\d+)\.(\d) \| (\d+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|", ln)
    if m and m.group(1).isdigit():
        plocrows[(int(m.group(1)), int(m.group(2)))] = (
            int(m.group(3)), m.group(4).strip(), m.group(5).strip(),
            m.group(6).strip())
P("X5: prediction-table localization rows: %d (expect 13)" % len(plocrows))
x5lbad = 0
for (netk, rung), (sup, d2min, d2med, mass) in sorted(plocrows.items()):
    t = tj[(netk, rung)]
    ok = (t["support"] == sup and t["d2_min"] == d2min
          and t["d2_median"] == d2med and t["mass_within_quarter"] == mass)
    if not ok:
        x5lbad += 1
        P("  X5 LOC MISMATCH rand%02d.r%d: table (%s,%s,%s,%s) vs "
          "landed (%d,%s,%s,%s)"
          % (netk, rung, sup, d2min, d2med, mass, t["support"],
             t["d2_min"], t["d2_median"], t["mass_within_quarter"]))
P("X5 localization mismatches: %d" % x5lbad)

# ---------- S5: arithmetic ----------
P("")
P("== S5: arithmetic identities ==")
tot = 0.0
for netk in NETS:
    j = res[str(netk)]
    tot += j["rung1"]["seconds"] + j["rung2"]["seconds"]
P("sum of JSON per-rung seconds = %.1f (results layer claims 47070.7; "
  "transcript total 47090)" % tot)
P("transcript-internal total = %s (X-check verdict line)" %
  re.search(r"total (\d+)s", vline[0]).group(1))

same = dec = inc = []
same = []; dec = []; inc = []
for netk in NETS:
    j = res[str(netk)]
    a = F(j["rung1"]["localization"]["d2_min"])
    b = F(j["rung2"]["localization"]["d2_min"])
    if a == b:
        same.append(netk)
    elif b < a:
        dec.append(netk)
    else:
        inc.append(netk)
P("d2_min split: identical %d %s | decrease %d %s | increase %d %s"
  % (len(same), same, len(dec), dec, len(inc), inc))

nonloc = [(netk, r) for netk in NETS for r in (1, 2)
          if res[str(netk)]["rung%d" % r]["localization"]
          ["mass_within_quarter"] == "0"]
P("non-localization rungs (mass=0): %s (expect six: 23-r1, 10 both, "
  "11-r1, 19-r2, 21-r1)" % sorted(nonloc))

rig = []
for netk in NETS:
    l1 = res[str(netk)]["rung1"]["localization"]
    l2 = res[str(netk)]["rung2"]["localization"]
    if (l1["d2_min"] == l2["d2_min"]
            and l1["d2_median"] == l2["d2_median"]):
        rig.append(netk)
P("localization-rigidity nets (identical d2_min AND d2_median): %s "
  "(expect [2, 14, 16])" % rig)

# definitional biconditional
bic_bad = 0
for netk in NETS:
    j = res[str(netk)]
    for r in (1, 2):
        loc = j["rung%d" % r]["localization"]
        mass0 = (loc["mass_within_quarter"] == "0")
        d2big = (F(loc["d2_min"]) > F(1, 16))
        if mass0 != d2big:
            bic_bad += 1
P("definitional biconditional mass=0 <=> d2_min>1/16 violations: %d "
  "(expect 0; identity per h8 note)" % bic_bad)
for netk in NETS:
    j = res[str(netk)]
    for r in (1, 2):
        loc = j["rung%d" % r]["localization"]
        if loc["d2_min"] == "0":
            P("  d2_min=0 rung: rand%02d.r%d mass=%s (must be >0)"
              % (netk, r, loc["mass_within_quarter"]))

# sparsity
spr = []
for netk in NETS:
    j = res[str(netk)]
    for r in (1, 2):
        rr = j["rung%d" % r]
        spr.append((rr["cert_weights"], rr["localization"]["support"]))
# atoms per rung from headers
atoms_of = {}
i = 0
for netk in NETS:
    for r in (1, 2):
        atoms_of[(netk, r)] = hdrs[i][3]
        i += 1
rats = []
for netk in NETS:
    for r in (1, 2):
        w = res[str(netk)]["rung%d" % r]["cert_weights"]
        rats.append(F(w, atoms_of[(netk, r)]))
mean = sum(rats) / len(rats)
srt = sorted(rats)
med = srt[len(srt) // 2]
P("sparsity: mean %.4f%% median %.4f%% (scoreboard claims 10.36 / 9.08)"
  % (float(mean) * 100, float(med) * 100))
best = min(rats); worst = max(rats)
bi = rats.index(best); wi = rats.index(worst)
keys = [(n, r) for n in NETS for r in (1, 2)]
P("best sparsity %s = %.4f%% at %s (claim rand07 r2 0.85%%)" %
  (best, float(best) * 100, keys[bi]))
P("worst sparsity %s = %.4f%% at %s (claim rand30 r1 21.17%%)" %
  (worst, float(worst) * 100, keys[wi]))
sparser2 = [n for n in NETS
            if res[str(n)]["rung2"]["cert_weights"] /
            atoms_of[(n, 2)] < res[str(n)]["rung1"]["cert_weights"] /
            atoms_of[(n, 1)]
            and atoms_of[(n, 1)] != atoms_of[(n, 2)]]
equal_atoms = [n for n in NETS if atoms_of[(n, 1)] == atoms_of[(n, 2)]]
P("rung-2 sparser-than-rung-1 nets (per-atom density): %s" % sparser2)
P("nets with equal atom counts across rungs (density ill-defined): %s"
  % equal_atoms)

# compute-boundary arithmetic
P("")
P("== S5b: compute-boundary arithmetic ==")
maxforms = max(h[1] for h in hdrs)
maxnet = [hdrs[i] for i in range(len(hdrs)) if hdrs[i][1] == maxforms]
P("max forms over 56 rungs = %d (header %s)" % (maxforms, maxnet))
for n in (32, 44):
    k2 = 2 * n * n + 3
    k3 = k2 + 8 * (n * (n - 1) * (n - 2) // 6)
    P("n=%d: K<=2 atoms = %d; K=3 atoms (unordered triples, 8 sign "
      "variants) = %d" % (n, k2, k3))
P("claimed: 'union set reaches 32 forms; K=3 ~ 1.2e5 atoms'")
P("ordered-triple miscount at n=32: 8*32*31*30 = %d; half (4 signs): %d"
  % (8 * 32 * 31 * 30, 4 * 32 * 31 * 30))

# weight-tendency (results layer (a))
up = [n for n in NETS
      if res[str(n)]["rung2"]["cert_weights"] >
      res[str(n)]["rung1"]["cert_weights"]]
down = [n for n in NETS
        if res[str(n)]["rung2"]["cert_weights"] <
        res[str(n)]["rung1"]["cert_weights"]]
P("rung-2 weights > rung-1: %d nets; below: %s (claim 25/28, "
  "exceptions 07, 11, 24)" % (len(up), down))

# cell-wise-False events
cw = re.findall(r"cell-wise: (\S+) over (\d+) cells \((\d+) bad\)",
                "\n".join(tran))
P("cell-wise-False events in transcript: %s (expect rand06 r1 206/93, "
  "rand06 r2 507/435, rand01 r2 110/68, rand04 r2 305/302, "
  "rand25 r2 119/119)" % cw)

# iteration depth
deepest = {}
cur = None; rung = 0; it = 0
for ln in tran:
    m = re.match(r"NET rand(\d+):", ln)
    if m:
        cur = int(m.group(1)); rung = 0
    if re.match(r"  forms ", ln):
        rung += 1; it = 0
    if ("iter " in ln):
        it += 1
        deepest[(cur, rung)] = it
P("deepest ladders: %s" % sorted(deepest.items(), key=lambda kv: -kv[1])[:4])

open(os.path.join(SCRATCH, "l74-verify-struct-output.txt"), "w"
     ).write("\n".join(out) + "\n")
P("")
P("STRUCTURAL VERIFICATION DONE.")
