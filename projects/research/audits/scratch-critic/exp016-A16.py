#!/usr/bin/env python3
"""INDEPENDENT AUDIT A16 (exp-016 chunk): re-implement the FULL-level
transport enumeration straight from the certificate definition and
compare the admissible sets against the committed census
(experiments/exp-016-fourth-mechanism-probe/results/results.json).

Machinery is loaded exactly as run_exp016.py does (importlib on
exp-007 then exp-015; rp = e7.e4.rp; structure = e15.structure).
net_D and NETS are copied VERBATIM from run_exp016.py. The enumeration
below does NOT use e15.transports(); T1/T2/T3 are written from the
certificate definition only.
"""

import importlib.util
import itertools
import json
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
EXP7 = os.path.join(ROOT, "experiments", "exp-007-deep-frontier")
EXP15 = os.path.join(ROOT, "experiments", "exp-015-admissible-sign-census")
RES = os.path.join(ROOT, "experiments", "exp-016-fourth-mechanism-probe",
                   "results", "results.json")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


e7 = _load("run_exp007", os.path.join(EXP7, "run_exp007.py"))
e15 = _load("run_exp015", os.path.join(EXP15, "run_exp015.py"))
rp = e7.e4.rp
structure = e15.structure


# ---------------------------------------------------------------- nets --
# COPIED VERBATIM from run_exp016.py (top: net_D + NETS).

def net_D(b1, rows, outw):
    n2 = len(rows)
    W2 = [[F(c) for c in r] for r, _ in rows]
    b2 = [F(b) for _, b in rows]
    return rp.Net([2, 2, n2, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(b1[0]), F(b1[1])]),
        (W2, b2),
        ([[F(c) for c in outw]], [F(0)]),
    ])


NETS = {
    "D1":  net_D((1, 1), [((1, -1), 0), ((1, 1), 0)], (0, 1)),
    "D1p": net_D((0, 0), [((1, -1), 0), ((1, 1), 0)], (0, 1)),
    "D2":  net_D((1, 1), [((1, -1), 2), ((1, 1), 0)], (0, 1)),
    "D3":  net_D((1, 1), [((1, -1), 0), ((2, -1), 0), ((1, 1), 0)],
                 (0, 0, 1)),
    "D4":  net_D((3, 1), [((1, -1), -3), ((1, 1), 0)], (0, 1)),
    "D5":  net_D((1, 1), [((1, -1), 0), ((0, 0), 1)], (0, 1)),
}
STS = {name: structure(net) for name, net in NETS.items()}


# --------------------------- INDEPENDENT full-level enumeration ----------
# Written from the certificate definition; no use of transports().

def bits(n):
    """All n-bit tuples."""
    return list(itertools.product((0, 1), repeat=n))


def xorb(e, s):
    """Componentwise bitwise xor."""
    return tuple(a ^ b for a, b in zip(e, s))


def perm(p, v):
    return tuple(v[j] for j in p)


def full_admissible(A, B, eps1, eps2, pi1, pi2):
    """Certificate, FULL level.  parent-map: s' = perm(pi1, xorb(eps1, s));
    term-map: t' = perm(pi2, xorb(eps2, t))."""
    n1, n2 = A["n1"], A["n2"]
    S1, S2 = bits(n1), bits(n2)
    pmap = {s: perm(pi1, xorb(eps1, s)) for s in S1}
    tmap = {t: perm(pi2, xorb(eps2, t)) for t in S2}
    # T1: dims1 for ALL level-1 parents.
    if any(A["dims1"][s] != B["dims1"][pmap[s]] for s in S1):
        return False
    # T2: ALL joints (absent joint == None on both sides).
    if any(A["paths"].get((s, t)) != B["paths"].get((pmap[s], tmap[t]))
           for s in S1 for t in S2):
        return False
    # T3: FD terminal terms.
    for k in A["fd"]:
        kk = (pmap[k[0]], tmap[k[1]])
        if kk not in B["terms"] or A["terms"][k] != B["terms"][kk]:
            return False
    return True


def my_transports_full(A, B):
    """Enumerate ALL (eps1, eps2, pi1, pi2) with eps1 over all 2-bit
    tuples, pi1 over permutations(range(2)), eps2 over all n2-bit
    tuples, pi2 over permutations(range(n2))."""
    if A["n1"] != B["n1"] or A["n2"] != B["n2"]:
        return None  # shape mismatch: no enumeration possible
    n1, n2 = A["n1"], A["n2"]
    out = []
    for eps1 in bits(n1):
        for pi1 in itertools.permutations(range(n1)):
            for eps2 in bits(n2):
                for pi2 in itertools.permutations(range(n2)):
                    if full_admissible(A, B, eps1, eps2, pi1, pi2):
                        out.append((eps1, eps2, pi1, pi2))
    return out


# ---------------------------------------------------------------- audit --

PAIRS = [("D4", "D4"), ("D5", "D5"), ("D1", "D1p"), ("D3", "D3")]

with open(RES) as f:
    census = json.load(f)["census"]

rows = []
all_ok = True
for a, b in PAIRS:
    key = "%s x %s" % (a, b)
    A, B = STS[a], STS[b]
    adm = my_transports_full(A, B)
    n_cand = (2 ** A["n1"]) * 2 * (2 ** A["n2"]) * len(
        list(itertools.permutations(range(A["n2"]))))
    mine = sorted([list(map(list, t)) for t in adm])
    theirs = sorted(census[key]["full"]["transports"])
    ok = mine == theirs
    all_ok = all_ok and ok
    rows.append({
        "key": key, "n2": A["n2"], "cand": n_cand,
        "mine": mine, "theirs": theirs, "ok": ok,
        "count_mine": len(mine), "count_json": census[key]["full"]["count"],
    })

# --------------------------------------------------------------- report --

def fmt(s):
    return "; ".join(json.dumps(x) for x in s) if s else "(empty)"

lines = []
lines.append("# A16 audit: exp-016 FULL-level transport census, "
             "independent re-implementation")
lines.append("")
lines.append("Pairs: (D4,D4), (D5,D5), (D1,D1p), (D3,D3) at the FULL "
             "level. Nets rebuilt via")
lines.append("verbatim net_D/NETS from run_exp016.py; structure() from "
             "the exp-015 machinery, loaded")
lines.append("exactly as run_exp016.py loads it. The enumeration "
             "(T1 all-s dims1, T2 all joints with")
lines.append("absent=None, T3 FD terms) was re-implemented from the "
             "certificate definition and does NOT")
lines.append("use transports(). Comparison target: results.json "
             "census[\"<pair>\"][\"full\"][\"transports\"],")
lines.append("compared as sorted lists of [e1, e2, p1, p2] nested "
             "lists.")
lines.append("")
for r in rows:
    lines.append("## %s — %s" % (r["key"], "PASS" if r["ok"] else "FAIL"))
    lines.append("- candidates enumerated: %d (n2=%d; eps2 is %d-bit, "
                 "pi2 has %d perms)" % (r["cand"], r["n2"], r["n2"],
                                        1 if r["n2"] < 2 else
                                        (2 if r["n2"] == 2 else 6)))
    lines.append("- mine   (%d): %s" % (r["count_mine"], fmt(r["mine"])))
    lines.append("- json   (%d): %s"
                 % (len(r["theirs"]), fmt(r["theirs"])))
    if r["ok"]:
        lines.append("- exact set equality: YES")
    else:
        lines.append("- exact set equality: NO — discrepancy:")
        lines.append("  - only in mine: %s"
                     % fmt([x for x in r["mine"] if x not in r["theirs"]]))
        lines.append("  - only in json: %s"
                     % fmt([x for x in r["theirs"] if x not in r["mine"]]))
    lines.append("")
lines.append("OVERALL: %s" % ("PASS — all four pairs match exactly"
                             if all_ok else "FAIL"))

out_md = os.path.join(HERE, "exp016-A16.md")
with open(out_md, "w") as f:
    f.write("\n".join(lines) + "\n")

print("\n".join(lines))
print()
print("A16 VERDICT: %s" % ("PASS" if all_ok else "FAIL"))
