#!/usr/bin/env python3
"""DADD coincidence-stratum probe (audits/scratch-dadd-probe).

QUESTION: does the e3/e4 DADD machinery (deep_path_data = build_dadd_full
+ path-dim enumeration; the engine behind e22.struct_key(e15.structure)),
exp-039 FG-P1b) agree with the registered tropics reference semantics on
coincidence-stratum [2,2,2,1] census nets, or does it have its own stratum
bug (missing regions / wrong dims / wrong terms)?

READ-ONLY wrt frozen machinery (all modules imported unmodified).
Single process, to be run under nice -n 19. Incremental JSONL per net
(audits/scratch-dadd-probe/dadd-probe-records.jsonl) + final summary
(audits/scratch-dadd-probe/dadd-probe-results.json). Resume-safe: nets
already in the JSONL are skipped on restart.

Comparison criterion: see dadd-probe-report.md section 2 (stated before
running). Checks:
  C1  every DADD FD path maps to a tropics FD cell with EXACTLY equal
      affine term  (kinds: path-without-cell, dup-bit-conflict,
      term-inequality)
  C2  every tropics FD cell is covered by >=1 DADD FD path
      (kind: cell-uncovered)
  C3  per DADD FD path: vertex-average strict interior point x of the
      path region; direct (s1,t) strict sign check from parameters;
      DADD-term(x) == reps.net_eval(net, x) exactly
      (kinds: no-vertices, not-interior, sig2-mismatch,
      pattern-violation-level1, pattern-violation-level2,
      net-eval-mismatch)
  C7' grid sweep (15x15 interior quarter-points, no false positives):
      strict-sign witness at a parent with dims1 != 2
      (grid-parent-dim-wrong); strict-sign witness of a pattern DADD
      does not claim FD (grid-path-dim-wrong)
  C8  FD parent with zero FD paths (fd-parent-without-paths)
  C9  exact demoted/missing-path check at FD parents: vertex-average
      strict-interior witness for a pattern DADD does not claim FD
      (path-dim-wrong) / nonempty region missing from trans
      (trans-missing-nonempty-path)
  C9b path dim exceeds parent dim (path-dim-exceeds-parent)
  C10 level-1 trans membership vs dims1 nonemptiness disagreement
      (feasible2d-dim2d-conflict)
  C11 e15.structure vs deep_path_data divergence (structure-pd-divergence)
  C12 machinery sig2 vs parameter-direct masked forms (sig2-mismatch)
"""
import importlib.util
import json
import os
import random
import time
from fractions import Fraction as F
from itertools import combinations, product

R = "/Users/yannikheizmann/github/research"
SCRATCH = os.path.join(R, "audits/scratch-dadd-probe")
RECS = os.path.join(SCRATCH, "dadd-probe-records.jsonl")
OUT = os.path.join(SCRATCH, "dadd-probe-results.json")

t0 = time.time()


def log(msg):
    print(f"[{time.time() - t0:7.1f}s] {msg}", flush=True)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


reps = _load("reps", os.path.join(
    R, "experiments/exp-018-exact-rep-efficiency/reps.py"))
tropics = reps.tropics
rp = reps.rp
e4 = reps.e4
e2b = reps.e2b
e7 = _load("run_exp007", os.path.join(
    R, "experiments/exp-007-deep-frontier/run_exp007.py"))
deep_path_data = e7.deep_path_data
deep_fd_k2 = e7.deep_full_dim_level2_states
e15 = _load("run_exp015", os.path.join(
    R, "experiments/exp-015-admissible-sign-census/run_exp015.py"))
structure = e15.structure
e22probe = _load("probe_e22", os.path.join(
    R, "experiments/exp-022-general-unit-walls/probe.py"))
struct_key = e22probe.struct_key
log("machinery loaded (reps/tropics/e4/e2b via exp-018 idiom; e7/e15/e22)")

# ------------------------------------------------------------ the stream --

def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x


_g = lcg(20261120)


def v():
    return F(next(_g) % 5 - 2)


params = []
for _ in range(10000):
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    params.append((W1, b1, W2, b2, outw))


def mknet(i):
    W1, b1, W2, b2, outw = params[i]
    return rp.Net([2, 2, 2, 1],
                  [(W1, b1), (W2, b2), ([outw], [F(0)])])


stored = json.load(open(os.path.join(
    R, "experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json")))
skip_idx = [r["n"] for r in stored if r["func"] is None]
skip_set = set(skip_idx)
log(f"stream reproduced; stored skip nets: {len(skip_idx)}")

# --------------------------------------- phase-D scan (verbatim lambda92) --

def prop_ratio(v0, v1):
    if all(x == 0 for x in v0) or all(x == 0 for x in v1):
        return None
    if any(x != 0 for x in (v0[0]*v1[1] - v0[1]*v1[0],
                            v0[2]*v1[1] - v0[1]*v1[2],
                            v0[0]*v1[2] - v0[2]*v1[0])):
        return None
    for i in range(3):
        if v0[i] != 0:
            return v1[i] / v0[i]
    return None


def class_sums(base_form, lam, w0, w1):
    cs = [(F(1), w0), (lam, w1)]
    A = sum(w * c for c, w in cs if c > 0)
    B = sum(w * c for c, w in cs if c < 0)
    return A, B


scan = []
for i in range(10000):
    W1, b1, W2, b2, outw = params[i]
    entry = {"n": i + 1, "rb2": [], "lvl1": None}
    for s in product((0, 1), repeat=2):
        fs = []
        for j in range(2):
            r0 = F(0); r1 = F(0); bb = F(b2[j])
            for ii in range(2):
                if s[ii] == 1:
                    w = F(W2[j][ii])
                    r0 += w * F(W1[ii][0])
                    r1 += w * F(W1[ii][1])
                    bb += w * F(b1[ii])
            fs.append((r0, r1, bb))
        if any(x != 0 for x in fs[0]) and any(x != 0 for x in fs[1]) \
                and fs[0][:2] != (F(0), F(0)) \
                and fs[1][:2] != (F(0), F(0)):
            lam = prop_ratio(fs[0], fs[1])
            if lam is not None and lam != 1 and outw[0] != 0 \
                    and outw[1] != 0:
                A, B = class_sums((fs[0][0], fs[0][1]), lam,
                                  outw[0], outw[1])
                entry["rb2"].append({"s": list(s), "lam": str(lam),
                                     "AeqB": (A == B)})
    lv = [(F(W1[0][0]), F(W1[0][1]), F(b1[0])),
          (F(W1[1][0]), F(W1[1][1]), F(b1[1]))]
    if all(x == 0 for x in lv[0]) or all(x == 0 for x in lv[1]):
        entry["lvl1"] = "P2b-zero-row"
    else:
        kap = prop_ratio(lv[0], lv[1])
        if kap is not None:
            entry["lvl1"] = f"P2a kappa={kap}"
    scan.append(entry)

rb2_nets = [e["n"] for e in scan if e["rb2"]]
rb2_AeqB = [e["n"] for e in scan
            if e["rb2"] and any(c["AeqB"] for c in e["rb2"])]
rb2_AneB = [e["n"] for e in scan
            if e["rb2"] and any(not c["AeqB"] for c in e["rb2"])]
lvl1_nets = [e["n"] for e in scan if e["lvl1"]]
p2a_nets = [e["n"] for e in scan
            if e["lvl1"] and e["lvl1"].startswith("P2a")]
p2b_nets = [e["n"] for e in scan if e["lvl1"] == "P2b-zero-row"]
log(f"scan: rb2={len(rb2_nets)} (AeqB={len(rb2_AeqB)}, "
    f"AneB={len(rb2_AneB)}); lvl1={len(lvl1_nets)} "
    f"(P2a={len(p2a_nets)}, P2b={len(p2b_nets)})")
EXPECT = {"rb2": 828, "AeqB": 161, "AneB": 683, "lvl1": 375,
          "P2a": 203, "P2b": 172, "skips": 140}
GOT = {"rb2": len(rb2_nets), "AeqB": len(rb2_AeqB),
       "AneB": len(rb2_AneB), "lvl1": len(lvl1_nets),
       "P2a": len(p2a_nets), "P2b": len(p2b_nets),
       "skips": len(skip_idx)}
log(f"scan-vs-lambda92 counts: {GOT} "
    f"{'MATCH' if GOT == EXPECT else 'MISMATCH vs ' + str(EXPECT)}")

tags_of = {}
for e in scan:
    tg = []
    if e["rb2"]:
        if any(c["AeqB"] for c in e["rb2"]):
            tg.append("rb2-AeqB")
        if any(not c["AeqB"] for c in e["rb2"]):
            tg.append("rb2-AneB")
    if e["lvl1"] and e["lvl1"].startswith("P2a"):
        tg.append("P2a")
    if e["lvl1"] == "P2b-zero-row":
        tg.append("P2b")
    tags_of[e["n"]] = tg

# candidate union: ALL stratum candidates + ALL skips
cand = sorted(set(rb2_nets) | set(lvl1_nets) | skip_set)
for n in skip_set:
    tg = tags_of.setdefault(n, [])
    if "skip" not in tg:
        tg.append("skip")
# order: skips first, then P2a, AneB, P2b, AeqB, rest
def prio(n):
    tg = tags_of[n]
    if "skip" in tg:
        return 0
    if "P2a" in tg:
        return 1
    if "rb2-AneB" in tg:
        return 2
    if "P2b" in tg:
        return 3
    if "rb2-AeqB" in tg:
        return 4
    return 5


cand_sorted = sorted(cand, key=lambda n: (prio(n), n))
# control: 50 random non-flagged nets
flagged = set(cand)
pool = [n for n in range(1, 10001) if n not in flagged]
ctrl = random.Random(20261121).sample(pool, 50)
log(f"candidate union: {len(cand)} nets; control: {len(ctrl)} nets")

# ---------------------------------------------------------------- helpers --

BCONS = rp.box_constraints(2)

# execution counters (positive control: prove the checks actually ran)
CNT = {
    "nets": 0, "c11_structure_compares": 0, "c12_sig2_compares": 0,
    "c9b_monotonicity": 0, "c10_parent_nonempty_compares": 0,
    "c1_term_compares": 0, "c1_path_without_cell": 0,
    "c3_interior_points": 0, "c3_net_eval_compares": 0,
    "c2_cells_checked": 0, "c2_uncovered": 0,
    "c9_exact_checks": 0, "c9_nonempty_regions": 0,
    "c9_strict_interior_found": 0,
    "c7_grid_points": 0, "c7_grid_witnesses": 0,
    "fd_paths_total": 0, "tropics_cells_total": 0,
}


def vertices_of(cons):
    pts = []
    for (a1, b1), (a2, b2) in combinations(cons, 2):
        det = a1[0] * a2[1] - a1[1] * a2[0]
        if det == 0:
            continue
        x = (b1 * a2[1] - a1[1] * b2) / det
        y = (a1[0] * b2 - b1 * a2[0]) / det
        if all(a[0] * x + a[1] * y <= b for a, b in cons):
            pts.append((x, y))
    return pts


def strict_interior(cons):
    """(x, strict): vertex-average of the bounded region; strict iff x
    satisfies every non-degenerate constraint strictly (region full-dim)."""
    verts = vertices_of(cons)
    if not verts:
        return None, False
    m = len(verts)
    x = (sum(p[0] for p in verts) / m, sum(p[1] for p in verts) / m)
    strict = True
    for a, b in cons:
        if a[0] == 0 and a[1] == 0:
            if b < 0:
                strict = False
            continue
        if not (a[0] * x[0] + a[1] * x[1] < b):
            strict = False
    return x, strict


def signs_direct(net, forms_s, x):
    """Strict (s1, t) sign pattern at x, direct from parameters.
    Identically-zero rows (level-1 zero row with zero bias; level-2
    zero masked form) give a None bit: pattern-neutral (relu(0)=0).
    Returns None if any NONZERO row is on its kink."""
    W1, b1 = net.layers[0]
    s = []
    for j in range(len(W1)):
        if W1[j][0] == 0 and W1[j][1] == 0 and b1[j] == 0:
            s.append(None)
            continue
        val = W1[j][0] * x[0] + W1[j][1] * x[1] + b1[j]
        if val > 0:
            s.append(1)
        elif val < 0:
            s.append(0)
        else:
            return None
    if forms_s is None:
        return tuple(s), None
    t = []
    for (r, bb) in forms_s:
        if r == (0, 0) and bb == 0:
            t.append(None)
            continue
        val = r[0] * x[0] + r[1] * x[1] + bb
        if val > 0:
            t.append(1)
        elif val < 0:
            t.append(0)
        else:
            return None
    return tuple(s), tuple(t)


def fstr(u):
    if isinstance(u, (list, tuple)):
        return [fstr(x) for x in u]
    return str(u)


# ------------------------------------------------------------- per-net -----

def check_net(n):
    net = mknet(n - 1)
    tags = tags_of.get(n, [])
    rec = {"n": n, "tags": tags, "mismatches": []}
    mm = rec["mismatches"]
    CNT["nets"] += 1

    def add(kind, **kw):
        d = {"kind": kind, "n": n}
        d.update(kw)
        mm.append(d)

    pd = deep_path_data(net)
    st = structure(net)
    levels = pd["levels"]
    key1 = pd["key1"]
    b3 = net.layers[2][1][0]

    # C11: structure must be exactly the deep_path_data reshuffle
    fd_mine = {(s, t) for (s, t), v in pd["paths"].items()
               if pd["dims1"][s] == 2 and v["dim"] == 2}
    terms_mine = {(s, t): v["term"] for (s, t), v in pd["paths"].items()
                  if pd["dims1"][s] == 2 and v["dim"] == 2}
    if (st["key1"] != key1 or st["dims1"] != pd["dims1"]
            or st["paths"] != {(s, t): v["dim"]
                               for (s, t), v in pd["paths"].items()}
            or st["fd"] != fd_mine or st["terms"] != terms_mine
            or st["trans0"] != dict(levels[0]["trans"])
            or st["raw"] != len(set(levels[0]["trans"].values()))
            or st["fdk2"] != len(deep_fd_k2(pd))):
        add("structure-pd-divergence")
    CNT["c11_structure_compares"] += 1

    sigma1 = tropics.net_sigma1(net)
    forms_all = tropics.masked_forms_direct(net)
    outw = tropics.net_outw(net)
    n1, n2 = net.sizes[1], net.sizes[2]
    live = [j for j in range(n2) if outw[j] != 0]
    wF = {j: outw[j] for j in live}

    # C12: machinery sig2 vs parameter-direct masked forms (tropics'
    # own cross-validation, run per trans parent)
    for s in sorted(pd["dims1"].keys()):
        if (key1, s) not in levels[0]["trans"]:
            continue
        k2 = levels[0]["trans"][(key1, s)]
        sig2 = levels[1]["sigmas"][k2]
        mach = [((F(r[0]), F(r[1])), F(bb))
                for r, bb in zip(sig2[0], sig2[1])]
        if mach != forms_all[s]:
            add("sig2-mismatch", s=list(s),
                mach=fstr(mach), direct=fstr(forms_all[s]))
        CNT["c12_sig2_compares"] += 1

    fd_paths = {}
    for (s, t), info in pd["paths"].items():
        # C9b: monotonicity
        d1 = pd["dims1"][s]
        if info["dim"] is not None and d1 is not None \
                and info["dim"] > d1:
            add("path-dim-exceeds-parent", s=list(s), t=list(t),
                dim=info["dim"], dims1=d1)
        CNT["c9b_monotonicity"] += 1
        if d1 == 2 and info["dim"] == 2:
            fd_paths[(s, t)] = info

    covered = {}   # (s, combo) -> True
    for s in sorted(pd["dims1"].keys()):
        d1 = pd["dims1"][s]
        cons1 = e2b.unit_cons_from_state(sigma1, s) + BCONS
        in_trans = (key1, s) in levels[0]["trans"]
        # C10: feasible2d (trans) vs dim2d (dims1) nonemptiness
        if in_trans != (d1 is not None):
            add("feasible2d-dim2d-conflict", s=list(s), dims1=d1,
                in_trans=in_trans)
        CNT["c10_parent_nonempty_compares"] += 1
        fd_parent = (d1 == 2)
        cells_by_combo = {}
        rd = {}
        if fd_parent and in_trans:
            k2 = levels[0]["trans"][(key1, s)]
            sig2 = levels[1]["sigmas"][k2]
            forms = forms_all[s]
            if live:
                cL, rd = tropics.subset_cells(forms, live, wF, cons1)
            else:
                cL = [{"combo": (), "term": ((F(0), F(0)), F(0))}]
                rd = {}
            cells_by_combo = {c["combo"]: c for c in cL}
            CNT["tropics_cells_total"] += len(cL)
            s_fd = [t for (ss, t) in fd_paths if ss == s]
            if not s_fd:
                add("fd-parent-without-paths", s=list(s))
            # ---- per claimed-FD path: C1 + C3
            for t in s_fd:
                info = fd_paths[(s, t)]
                term = info["term"]
                # combo mapping on distinct live forms
                k = len(set(d for d in rd.values() if d is not None))
                bits = [None] * k
                conflict = False
                for j in live:
                    d = rd.get(j)
                    if d is None:
                        continue
                    if bits[d] is None:
                        bits[d] = t[j]
                    elif bits[d] != t[j]:
                        conflict = True
                if conflict:
                    add("dup-bit-conflict", s=list(s), t=list(t))
                    continue
                combo = tuple(bits)
                cell = cells_by_combo.get(combo)
                if cell is None:
                    CNT["c1_path_without_cell"] += 1
                    add("path-without-cell", s=list(s), t=list(t),
                        combo=fstr(combo),
                        cell_combos=[fstr(c) for c in cells_by_combo])
                    continue
                covered[(s, combo)] = True
                # C1 term equality (b3 folded onto the tropics side)
                CNT["c1_term_compares"] += 1
                sig3 = levels[2]["sigmas"][term]
                dadd_term = (((F(sig3[0][0][0]), F(sig3[0][0][1]))),
                             F(sig3[1][0]))
                cell_term = cell["term"]
                want = ((cell_term[0][0], cell_term[0][1]),
                        cell_term[1] + b3)
                if dadd_term != want:
                    add("term-inequality", s=list(s), t=list(t),
                        dadd=fstr(dadd_term), tropics=fstr(want))
                # C3: interior point + direct signs + net_eval
                consP = cons1 + e2b.unit_cons_from_state(sig2, t)
                x, strict = strict_interior(consP)
                if x is None:
                    add("no-vertices", s=list(s), t=list(t))
                    continue
                if not strict:
                    add("not-interior", s=list(s), t=list(t),
                        x=fstr(x))
                    continue
                CNT["c3_interior_points"] += 1
                pat = signs_direct(net, forms, x)
                if pat is None or any(ss is not None and ss != s[j]
                                      for j, ss in enumerate(pat[0])):
                    add("pattern-violation-level1", s=list(s),
                        t=list(t), x=fstr(x), pat=fstr(pat))
                    continue
                ok2 = all(tt is None or tt == t[j]
                          for j, tt in enumerate(pat[1]))
                if not ok2:
                    add("pattern-violation-level2", s=list(s),
                        t=list(t), x=fstr(x), pat_t=fstr(pat[1]))
                    continue
                CNT["c3_net_eval_compares"] += 1
                dadd_val = (dadd_term[0][0] * x[0]
                            + dadd_term[0][1] * x[1] + dadd_term[1])
                true_val = reps.net_eval(net, x)
                if dadd_val != true_val:
                    add("net-eval-mismatch", s=list(s), t=list(t),
                        x=fstr(x), dadd=str(dadd_val),
                        true=str(true_val))
            # ---- C2: coverage of every tropics FD cell
            for combo, cell in cells_by_combo.items():
                CNT["c2_cells_checked"] += 1
                if (s, combo) not in covered:
                    CNT["c2_uncovered"] += 1
                    add("cell-uncovered", s=list(s),
                        combo=fstr(combo), term=fstr(cell["term"]),
                        fd_paths_t=[list(t) for t in s_fd])
            # ---- C9: exact demoted/missing-path check
            for t in product((0, 1), repeat=n2):
                if (s, t) in fd_paths:
                    continue
                CNT["c9_exact_checks"] += 1
                consP = cons1 + e2b.unit_cons_from_state(sig2, t)
                verts = vertices_of(consP)
                if not verts:
                    continue  # region empty: consistent
                CNT["c9_nonempty_regions"] += 1
                if (k2, t) not in levels[1]["trans"]:
                    add("trans-missing-nonempty-path", s=list(s),
                        t=list(t), x=fstr(verts[0]))
                    continue
                x, strict = strict_interior(consP)
                if not strict:
                    continue  # region nonempty but lower-dim: consistent
                CNT["c9_strict_interior_found"] += 1
                pat = signs_direct(net, forms, x)
                if pat is None or \
                        any(ss is not None and ss != s[j]
                            for j, ss in enumerate(pat[0])) or \
                        not all(tt is None or tt == t[j]
                                for j, tt in enumerate(pat[1])):
                    continue  # degenerate interior witness: skip
                add("path-dim-wrong", s=list(s), t=list(t),
                    x=fstr(x), claimed_dim=st["paths"].get((s, t)))

    # C7': grid sweep (strict-sign witnesses; sound, incomplete)
    for i in range(-7, 8):
        for j in range(-7, 8):
            CNT["c7_grid_points"] += 1
            x = (F(i, 4), F(j, 4))
            pat = signs_direct(net, None, x)
            if pat is None:
                continue
            CNT["c7_grid_witnesses"] += 1
            (s0, _) = pat
            forms = None
            # expand pattern-neutral (None) level-1 bits; the true forms
            # for a strict level-1 pattern s are masked_forms_direct[s]
            none1 = [jj for jj, ss in enumerate(s0) if ss is None]
            for ex1 in product((0, 1), repeat=len(none1)):
                s = list(s0)
                for pos, jj in enumerate(none1):
                    s[jj] = ex1[pos]
                s = tuple(s)
                if forms is None:
                    # level-1 signs are strict on nonzero rows; s0 fixes
                    # them, so masked forms are the same for every ex1
                    forms = forms_all[s]
                # level-2 signs direct from parameters at strict s
                t2 = []
                ok = True
                for (r, bb) in forms:
                    if r == (0, 0) and bb == 0:
                        t2.append(None)
                        continue
                    val = r[0] * x[0] + r[1] * x[1] + bb
                    if val > 0:
                        t2.append(1)
                    elif val < 0:
                        t2.append(0)
                    else:
                        ok = False
                        break
                if not ok:
                    continue
                if pd["dims1"][s] != 2:
                    add("grid-parent-dim-wrong", s=list(s), x=fstr(x))
                    continue
                # does DADD claim some expansion of this pattern FD?
                idxs = [jj for jj, tt in enumerate(t2) if tt is None]
                claimed = False
                for extra in product((0, 1), repeat=len(idxs)):
                    tt = list(t2)
                    for pos, jj in enumerate(idxs):
                        tt[jj] = extra[pos]
                    if (s, tuple(tt)) in fd_paths:
                        claimed = True
                        break
                if not claimed:
                    add("grid-path-dim-wrong", s=list(s),
                        t=fstr(t2), x=fstr(x))

    rec["n_fd_paths"] = len(fd_paths)
    rec["n_mismatches"] = len(mm)
    CNT["fd_paths_total"] += len(fd_paths)
    return rec


# ------------------------------------------------------------------- run --

def main():
    done = set()
    if os.path.exists(RECS):
        with open(RECS) as fh:
            for line in fh:
                try:
                    done.add(json.loads(line)["n"])
                except Exception:
                    pass
    log(f"resume: {len(done)} nets already recorded")

    order = [(n, "candidate") for n in cand_sorted] + \
             [(n, "control") for n in sorted(ctrl)]
    todo = [(n, cls) for (n, cls) in order if n not in done]
    log(f"running {len(todo)} nets "
        f"({sum(1 for _, c in todo if c == 'control')} control)")

    fh = open(RECS, "a")
    n_ok = n_err = 0
    t_start = time.time()
    for idx, (n, cls) in enumerate(todo):
        try:
            rec = check_net(n)
            rec["class"] = cls
            n_ok += 1
        except Exception as e:
            import traceback
            rec = {"n": n, "class": cls,
                   "tags": tags_of.get(n, []),
                   "error": f"{type(e).__name__}: {e}",
                   "tb": traceback.format_exc()[-2000:]}
            n_err += 1
        fh.write(json.dumps(rec, default=str) + "\n")
        if (idx + 1) % 50 == 0:
            fh.flush()
            el = time.time() - t_start
            proj = el / (idx + 1) * (len(todo) - idx - 1)
            log(f"  {idx + 1}/{len(todo)} done ({n_ok} ok, {n_err} err); "
                f"projected remaining {proj:.0f}s")
    fh.close()

    # ------------------------------------------------------------ summary -

    recs = []
    with open(RECS) as f:
        for line in f:
            try:
                recs.append(json.loads(line))
            except Exception:
                pass
    by_tag = {}
    for rec in recs:
        for tg in rec.get("tags", []):
            by_tag.setdefault(tg, {"n": 0, "with_mm": 0, "kinds": {}})
            by_tag[tg]["n"] += 1
            if rec.get("n_mismatches", 0) > 0 or "error" in rec:
                by_tag[tg]["with_mm"] += 1
                for m in rec.get("mismatches", []):
                    by_tag[tg]["kinds"][m["kind"]] = \
                        by_tag[tg]["kinds"].get(m["kind"], 0) + 1
    kinds_all = {}
    err_nets = []
    mm_nets = []
    for rec in recs:
        if "error" in rec:
            err_nets.append(rec["n"])
        if rec.get("n_mismatches", 0) > 0:
            mm_nets.append(rec["n"])
            for m in rec["mismatches"]:
                kinds_all[m["kind"]] = kinds_all.get(m["kind"], 0) + 1

    summary = {
        "total_checked": len(recs),
        "candidates_checked": sum(1 for r in recs
                                  if r.get("class") == "candidate"),
        "control_checked": sum(1 for r in recs
                               if r.get("class") == "control"),
        "nets_with_mismatch": len(mm_nets),
        "mismatch_nets": mm_nets,
        "mismatch_kinds": kinds_all,
        "error_nets": err_nets,
        "by_tag": by_tag,
        "scan_counts": GOT,
        "scan_counts_expected": EXPECT,
        "execution_counters": CNT,
        "seconds_total": time.time() - t0,
    }
    with open(OUT, "w") as f:
        json.dump(summary, f, indent=1, default=str)
    log(f"DONE: {summary['total_checked']} checked, "
        f"{len(mm_nets)} with mismatch, kinds={kinds_all}, "
        f"errors={len(err_nets)}")
    log(f"execution counters: {CNT}")
    log(f"results: {OUT}")


if __name__ == "__main__":
    main()
