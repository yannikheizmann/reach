#!/usr/bin/env python3
"""Exp-016 B16: adversarial Claim-A counterexample search.

EXECUTED MAIN-AGENT-SIDE after three silent chunk failures (B16,
B16a, B16b — see audits/critique-exp016.md). The search is fully
mechanical: exact enumeration of T1+T2-admissible eps2 flips over
designed candidate nets, with mechanical exemption classification
of the flipped rows. An independent re-run + adversarial review
chunk verifies the script afterward.

Claim A (exp-016 README section 5): in the class of [2,2,2,1] nets
with W1 = I and BOTH level-1 units cutting the box, no eps2
bit-flip (any parent-map) is T2-admissible unless the flipped row
is form-vanishing at every parent or part of a duplicate group.

REFUTATION = a candidate net with a T1+T2-passing (full level)
eps2 != 0 whose flipped rows are ALL non-exempt (not
form-vanishing-at-every-parent, not duplicates).
"""

import importlib.util
import itertools
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))  # PATCHED: three levels up (script moved into exp016-B16-corrected/)
EXP7 = os.path.join(ROOT, "experiments", "exp-007-deep-frontier")
EXP15 = os.path.join(ROOT, "experiments", "exp-015-admissible-sign-census")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


e7 = _load("run_exp007", os.path.join(EXP7, "run_exp007.py"))
e15 = _load("run_exp015", os.path.join(EXP15, "run_exp015.py"))
rp = e7.e4.rp
structure = e15.structure
all_bits, xorb, perm = e15.all_bits, e15.xorb, e15.perm

BITS2 = all_bits(2)
PERM2 = list(itertools.permutations((0, 1)))


def net_D(b1, rows, outw):
    n2 = len(rows)
    W2 = [[F(c) for c in r] for r, _ in rows]
    b2 = [F(b) for _, b in rows]
    return rp.Net([2, 2, n2, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(b1[0]), F(b1[1])]),
        (W2, b2),
        ([[F(c) for c in outw]], [F(0)]),
    ])


def t12(A, B, e1, p1, e2, p2):
    """T1+T2 at the FULL level only (Claim A is about T2)."""
    n1, n2 = A["n1"], A["n2"]
    if any(A["dims1"][s] != B["dims1"][perm(p1, xorb(e1, s))]
           for s in all_bits(n1)):
        return "T1"
    if not all(A["paths"].get((s, t)) ==
               B["paths"].get((perm(p1, xorb(e1, s)),
                               perm(p2, xorb(e2, t))))
               for s in all_bits(n1) for t in all_bits(n2)):
        return "T2"
    return None


def masked_form(net, j, s):
    """The affine form (coeffs, bias) of row j's masked z on parent s."""
    b1 = net.layers[0][1]
    W2, b2 = net.layers[1]
    cs = [F(0), F(0)]
    c = F(b2[j])
    for i in (0, 1):
        if s[i] == 1:
            cs[i] += F(W2[j][i])
            c += F(W2[j][i]) * F(b1[i])
    return (cs[0], cs[1], c)


def form_vanishing_everywhere(net, j):
    return all(masked_form(net, j, s) == (F(0), F(0), F(0))
               for s in BITS2)


def duplicate_group(net, j):
    W2, b2 = net.layers[1]
    rj, cj = [F(W2[j][0]), F(W2[j][1])], F(b2[j])
    for k in range(len(b2)):
        if k == j:
            continue
        rk, ck = [F(W2[k][0]), F(W2[k][1])], F(b2[k])
        for lam in (F(0),):
            pass
        # exact proportional test: exists rational lam != 0 with
        # rk = lam*rj and ck = lam*cj (componentwise)
        lams = []
        for a, b in ((rk[0], rj[0]), (rk[1], rj[1]), (ck, cj)):
            if b == 0:
                if a != 0:
                    lams = None
                    break
            else:
                lams.append(a / b)
        if lams is None:
            continue
        lams = set(lams)
        if len(lams) == 1 and next(iter(lams)) != 0:
            return True
    return False


FINE = [F(-2) + F(i, 8) for i in range(33)]


def parent_strict_samples(net, s):
    b1 = net.layers[0][1]
    out = []
    for x1 in FINE:
        for x2 in FINE:
            u1, u2 = x1 + F(b1[0]), x2 + F(b1[1])
            if ((u1 > 0) if s[0] == 1 else (u1 < 0)) and \
               ((u2 > 0) if s[1] == 1 else (u2 < 0)):
                out.append((x1, x2))
    return out


def forced_everywhere(net, j):
    """Row j strictly one-signed on every parent's open interior."""
    for s in BITS2:
        cs1, cs2, c = masked_form(net, j, s)
        if (cs1, cs2, c) == (F(0), F(0), F(0)):
            return False          # a bloom is not forced
        pts = parent_strict_samples(net, s)
        vals = [cs1 * x1 + cs2 * x2 + c for x1, x2 in pts]
        if not (all(v > 0 for v in vals) or all(v < 0 for v in vals)):
            return False
    return True


# ------------------------------------------------------ candidates ----
CANDS = []
# CLASS 1: c=0 single-u-reader rows (+ pairings)
for row_a in (((1, 0), 0), ((2, 0), 0), ((F(1, 2), 0), 0),
              ((-1, 0), 0), ((0, 1), 0), ((0, 2), 0)):
    for row_b, cb in (((0, 1), 0), ((0, 1), 1), ((0, 1), -1),
                      ((1, 1), 0), ((1, -1), 1)):
        for b1 in ((1, 1), (1, -1), (F(1, 2), F(3, 2)),
                   (F(-3, 2), F(1, 2))):
            for outw in ((0, 1), (1, 0)):
                CANDS.append(("C1", (b1, (row_a, (row_b, cb)), outw)))
# CLASS 2: c != 0 rows
for row_a, ca in (((1, -1), 1), ((1, 1), -1), ((1, -1), -2),
                 ((F(1, 2), F(1, 2)), F(3, 2)), ((1, 0), 1),
                 ((1, 0), -1), ((0, 1), 2), ((1, -1), F(1, 2))):
    for row_b, cb in (((0, 1), 0), ((1, 1), 0), ((1, 1), -1)):
        for b1 in ((1, 1), (F(1, 2), F(1, 2)), (1, -1)):
            for outw in ((0, 1), (1, 0)):
                CANDS.append(("C2", (b1, ((row_a, ca), (row_b, cb)),
                                     outw)))
# CLASS 3: duplicate-ish interactions
for rows in ((((1, 0), 1), ((2, 0), -1)),
             (((1, 0), 0), ((1, 0), 2)),
             (((1, -1), 0), ((-1, 1), 0)),
             (((1, -1), 1), ((-1, 1), -1)),
             (((1, -1), -1), ((-1, 1), 1)),
             (((2, 0), 0), ((2, 0), 0))):
    for b1 in ((1, 1), (1, -1), (F(1, 2), F(3, 2))):
        for outw in ((0, 1), (1, 0)):
            CANDS.append(("C3", (b1, rows, outw)))
# CLASS 4: symmetric reading patterns
for a, b in ((1, 1), (1, -1), (F(1, 2), 1), (2, 1), (F(1, 2),
                                                    F(1, 2))):
    for c, c2 in ((0, 0), (1, -1), (0, 1), (1, 0), (-1, 1)):
        for b1 in ((1, 1), (1, -1), (F(1, 2), F(3, 2))):
            for outw in ((0, 1), (1, 1)):
                CANDS.append(("C4", (b1,
                                     (((a, b), c), ((b, a), c2)),
                                     outw)))
# CLASS 5: D1-pattern with varied b1/b2 (both-bit flips)
for c in (0, 1, -1, F(1, 2)):
    for b1 in ((1, 1), (1, -1), (F(1, 2), F(1, 2)),
               (F(3, 2), F(1, 2)), (F(-3, 2), F(1, 2))):
        for outw in ((0, 1), (1, 0), (1, 1)):
            CANDS.append(("C5", (b1,
                                 (((1, -1), c), ((1, 1), -c)),
                                 outw)))

# dedupe specs
seen = set()
UNIQ = []
for cls, spec in CANDS:
    key = (cls, str(spec))
    if key not in seen:
        seen.add(key)
        UNIQ.append((cls, spec))

log = []
n_refuted = 0
n_exempt = 0
n_noflip = 0
n_skip = 0
for cls, (b1, rows_spec, outw) in UNIQ:
    rows = []
    for r, c in rows_spec:
        rows.append((tuple(F(v) for v in r), F(c)))
    b1t = tuple(F(v) for v in b1)
    net = net_D(b1t, rows, outw)
    st = structure(net)
    if any(st["dims1"][s] != 2 for s in BITS2):
        n_skip += 1
        continue                      # out of Claim A's class
    hits = []
    for e1 in BITS2:
        for p1 in PERM2:
            for e2 in BITS2:
                for p2 in PERM2:
                    if e2 == (0, 0):
                        continue
                    if t12(st, st, e1, p1, e2, p2) is None:  # THE FIX (see ERRATUM.md)
                        hits.append((e1, e2, p1, p2))
    if not hits:
        n_noflip += 1
        continue
    exempt_all = True
    details = []
    for j in (0, 1):
        fv = form_vanishing_everywhere(net, j)
        du = duplicate_group(net, j)
        fo = forced_everywhere(net, j)
        details.append((fv, du, fo))
    # a hit REFUTES only if EVERY flipped row is non-exempt;
    # exemption per Claim A = form-vanishing-everywhere OR duplicate
    for (e1, e2, p1, p2) in hits:
        ok_refute = True
        for j in (0, 1):
            if e2[j] == 1:
                fj, dj, oj = details[j]
                if fj or dj:
                    ok_refute = False
        if ok_refute:
            n_refuted += 1
            log.append("REFUTES %s %s b1=%s rows=%s outw=%s "
                       "tuple=%s rowclass=%s"
                       % (cls, "", b1, rows_spec, outw,
                          (e1, e2, p1, p2), details))
        else:
            n_exempt += 1
            log.append("EXEMPT-FLIP %s b1=%s rows=%s outw=%s "
                       "ntuples=%d rowclass=%s"
                       % (cls, b1, rows_spec, outw, len(hits),
                          details))

out = ["# exp-016 B16: adversarial Claim-A search (main-agent run)",
       "",
       "Executed main-agent-side after 3 silent chunk failures.",
       "Claim A: no eps2 != 0 flip is T2-admissible (full level,",
       "any parent-map) in the fully-cutting [2,2,2,1] W1=I class",
       "unless the flipped row is form-vanishing at every parent",
       "or in a duplicate group. REFUTATION = T1+T2-passing flip",
       "with ALL flipped rows non-exempt.",
       "",
       "candidates: %d unique specs across classes C1-C5" % len(UNIQ),
       "out-of-class (dims1 not all 2): %d" % n_skip,
       "no T1+T2-passing eps2 != 0: %d" % n_noflip,
       "T1+T2-passing flips, all flipped rows exempt: %d" % n_exempt,
       "REFUTATIONS: %d" % n_refuted,
       ""] + log + ["",
                    "VERDICT: %s" % ("REFUTED" if n_refuted
                                    else "NO COUNTEREXAMPLE (%d "
                                    "in-class candidates)"
                                    % (len(UNIQ) - n_skip))]

with open(os.path.join(HERE, "exp016-B16-main.md"), "w") as fh:
    fh.write("\n".join(out) + "\n")
print("\n".join(out[:14]))
print("... (full log: exp016-B16-main.md)")
print("VERDICT: %s" % ("REFUTED" if n_refuted
                       else "NO COUNTEREXAMPLE (%d in-class)"
                       % (len(UNIQ) - n_skip)))
