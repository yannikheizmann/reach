#!/usr/bin/env python3
"""lambda76 chunk A audit, items (v) and (vi).

(v)  DAG measurement on N* with the FROZEN exp-027 builders: N and L
     under ALL FOUR constructions (A, C, C2, B), canonical digests,
     and identification of WHICH subtrees are R1-shared (the merged
     pattern-subtries), via an independent content-signature
     reduction of the positional pattern trie.
(vi) semantics boundary on N*: pieces = union-find components (4) vs
     pattern count (9); the addendum's maximal-piece injectivity
     statement for N*.
"""
import importlib.util
import os
from collections import defaultdict
from fractions import Fraction as F

REPO = "/Users/yannikheizmann/github/research"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


fd27 = _load("fd27", REPO + "/experiments/exp-027-reduced-wall-dags/run_fd27.py")
rp = fd27.rp
reps = fd27.reps

net = rp.Net([2, 2, 2, 1], [
    ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
    ([[F(1), F(0)], [F(1), F(-1)]], [F(0), F(-1)]),
    ([[F(1), F(1)]], [F(0)]),
])
region = reps.build(net)["region"]
table = region["table"]
W = len(region["walls"])
P = region["pieces"]
terms = region["terms"]
print("N*: W=%d P=%d |S|=%d" % (W, P, len(table)))

val = lambda p: p          # piece mode

print()
print("== (v) N, L under all four constructions (piece mode) ==")
for label, builder in (("A", fd27.build_A), ("C", fd27.build_C),
                       ("C2", fd27.build_C2), ("B", fd27.build_B)):
    if label == "C":
        for th in (True, False):
            o, r = builder(table, W, val, th)
            N, L = fd27.counts(o)
            print("  %s(tie_high=%s): N=%d L=%d digest=%s"
                  % (label, th, N, L, fd27.digest(o, r)))
        continue
    o, r = builder(table, W, val)
    N, L = fd27.counts(o)
    print("  %s: N=%d L=%d digest=%s" % (label, N, L, fd27.digest(o, r)))
print("  |S|-1 = %d (the E-FD026-b full-tree prediction for injective g)"
      % (len(table) - 1))
tmap = {}
tterms = []
for t in terms:
    if t not in tmap:
        tmap[t] = len(tterms)
        tterms.append(t)
oT, rT = fd27.build_A(table, W, lambda p: tmap[terms[p]])
NT, LT = fd27.counts(oT)
print("  term mode (A): N=%d L=%d (T=%d)" % (NT, LT, len(tterms)))

print()
print("== (v-b) R1 sharing: which subtries merged ==")
# independent reduction of the POSITIONAL pattern trie: content
# signature with dead-side forwarding and lo==hi collapse, memoized.
# R1 classes with >1 position = the hash-cons merges.
DEAD = -1


def content_sig(i, p):
    if i == W:
        return ("L", val(table[p])) if p in table else DEAD
    lo = content_sig(i + 1, p << 1)
    hi = content_sig(i + 1, (p << 1) | 1)
    if lo == DEAD and hi == DEAD:
        return DEAD
    if lo == DEAD:
        return hi
    if hi == DEAD:
        return lo
    if lo == hi:
        return lo
    return ("N", i, lo, hi)


positions = defaultdict(list)


def collect(i, p):
    if i > W:
        return
    if not any(q >> (W - i) == p for q in table):
        return
    sig = content_sig(i, p)
    if sig != DEAD and isinstance(sig, tuple) and sig[0] == "N":
        positions[sig].append((i, p))
    collect(i + 1, p << 1)
    collect(i + 1, (p << 1) | 1)


collect(0, 0)
n_pos = sum(len(ps) for ps in positions.values())
print("positional internal nodes (after dead/forwarding/collapse): %d ; "
      "distinct internal contents (R1 classes): %d"
      % (n_pos, len(positions)))
for sig, ps in sorted(positions.items(), key=lambda kv: -len(kv[1])):
    if len(ps) > 1:
        print("  R1-MERGED internal node, level %d, at trie positions %s"
              % (ps[0][0], ps))
        for (i, p) in ps:
            pats = sorted(q for q in table
                          if (q >> (W - i)) == p)
            print("    position (level=%d, prefix=%d) carries patterns %s"
                  % (i, p, pats))
leafpos = defaultdict(list)
for q, v in table.items():
    leafpos[val(v)].append(q)
print("leaf classes (piece labels): ")
for k, v in sorted(leafpos.items()):
    print("  leaf label %s <- patterns %s" % (k, v))

print()
print("== (vi) semantics boundary on N* ==")
print("pattern count |S| = %d ; pieces (union-find comps) = %d ; "
      "distinct terms = %d" % (len(table), P, len(set(terms))))
print("pattern->term injective: %s ; maximal-piece->term injective: %s"
      % (len(set(table.values())) == len(table),
         len(terms) == len(set(terms))))
groups = defaultdict(list)
for q, pid in table.items():
    groups[pid].append(q)
print("piece->patterns map: %s"
      % {pid: groups[pid] for pid in sorted(groups)})
# cross-check: pieces spanning multiple patterns
multi = {pid: groups[pid] for pid in groups if len(groups[pid]) > 1}
print("multi-pattern pieces: %s" % multi)
