#!/usr/bin/env python3
"""D2.i CLOSURE PROBE — first-hand machine corroboration of the
Claim-A design draft's D2 re-derivation (§3), targeting the
σ(0,0) ≠ (0,0) affine σ's (the D2 branch). Docstring written
BEFORE the run (pre-registration discipline). Companion to
knowledge/frontiers/FA/DESIGN-DRAFT-Claim-A.md; this probe is the
machine leg of the DATED ADDENDUM (the D2.i residue kill).

THE CLAIM UNDER TEST (draft §3, D2.i): for in-class [2,2,2,1]
two-row nets (W1 = I, dims1 ≡ 2, closed convention, both c_j ≠ 0),
every ε₂ ≠ 0 T1+T2-passing tuple with σ(00) ≠ 00 belongs to the
ALL-FORCED anti-signed family (S1 / E-iv) or an EXEMPT family
(anti-parallel duplicates / bloom). The affine σ's with
σ(00) ≠ 00 are exactly: (01,id), (10,id), (11,id)≡(11,swap),
(01,swap), (10,swap) — 5 maps (the (11) ε₁ collapses id/swap).
Branch analysis:
  - T3/Q1/Q2-type (B₁₁ directly point-matched to B₀₀): the
    three-pillar kill (no-contact lemma + Lemma G + Lemma E).
  - T1/T2-type (one mixed parent point-matched pins τ =
    swap∘(1,1) with t₀ mixed; the OTHER mixed parent and (1,1)
    mutually τ-conjugate): the slot-set τ-invariance argument +
    the ≤3-interval structure + closed-convention overlaps kill
    every non-exempt configuration (strip-cut via the
    middle-segment/τ-flip mismatch; far-touch via the dim/dim
    placement mismatch; one-cut-one-forced via the edge-flip
    mismatch; coincident-root verticals SURVIVE but the rows are
    then anti-parallel duplicates at every parent = E-ii exempt).

HAND-BUILT INSTANCES (β = (1,1), box [−2,2]², exact Fractions):
  F1  S1 POSITIVE CONTROL (all-forced anti-signed):
        r1 = ((−1/8, 0); +1), r2 = ((0, −1/8); −1)
      PREDICTION: exactly 8 ε₂≠0 full-level hits — all (ε₁,π₁)
      pairs (every affine σ), the UNIQUE τ = swap∘(1,1)
      (ε₂ = (1,1), π₂ = swap). At least one hit has σ(00) ≠ 00
      by construction (σ ranges over all 8 affine maps). This
      machine-checks Lemma C's σ-freedom claim for S1.
  A1  STRIP-CUT, chords CROSSING inside R₁₁ (both rows cut
      (1,0) and (1,1), both forced at (0,1), anti-signed,
      distinct roots 0 and 1):
        r1 = ((−1, 0); +1), r2 = ((1/2, 1/4); −1)
      PREDICTION: ZERO σ(00)≠00 ε₂≠0 hits. (B₁₀ = 3-point
      missing (1,1); B₁₁ = all-4 with interior crossing — the
      conjugacy B₁₁ = B₁₀∘τ is unsatisfiable: 3 ≠ 4.)
  A2  STRIP-CUT, chords DIVERGING (B₁₁ 3-point missing the SAME
      diagonal as B₁₀):
        r1 = ((−1, 0); +1), r2 = ((1/2, −1/4); −1)
      PREDICTION: ZERO σ(00)≠00 hits. (Required missing slot
      τ-flipped vs geometric: the between-roots bottom-edge
      segment forces the middle pattern nonempty at (1,1) but
      the match demands the τ-flipped diagonal missing.)
  A1m MIRROR of A1 (cuts (0,1)+(1,1), forced at (1,0)) — the
      T2-mirror branch:
        r1 = ((0, −1); +1), r2 = ((1/4, 1/2); −1)
      PREDICTION: ZERO σ(00)≠00 hits.
  B1  FAR-TOUCH, one toucher + one forced:
        r1 = ((−1/3, 0); +1)   [root x₁ = 2, far touch at (1,0)],
        r2 = ((0, −1); −1)     [forced everywhere]
      PREDICTION: ZERO σ(00)≠00 hits. (Lemma G corner contact
      at (2,−β₂) gives a dim-0/(1,1)-slot mismatch vs the
      required τ-flipped placement.)
  B2  FAR-TOUCH, both rows far-touch at (1,0):
        r1 = ((−1/3, 0); +1), r2 = ((1/3, 0); −1)
      PREDICTION: ZERO σ(00)≠00 hits.
  C1  ONE-CUT-ONE-FORCED under T1 pairing:
        r1 = ((−1, 0); +1), r2 = ((0, −1); −1)
      PREDICTION: ZERO σ(00)≠00 hits. (Required 2-set = τ(E) ≠
      geometric 2-set E.)
  D1  COINCIDENT-ROOT VERTICALS (the exempt survivor):
        r1 = ((−1, 0); +1), r2 = ((1, 0); −1)
      PREDICTION: hits EXIST (up to 8, all σ, τ = swap∘(1,1))
      — but the rows are anti-parallel duplicates at EVERY
      parent (m₂ = −m₁ identically), i.e. E-ii EXEMPT, not a
      new species. This instance CONFIRMS the kill's carve-out.

VERDICT RULE: F1 shows σ(00)≠00 hits (S1) AND A1/A2/A1m/B1/B2/C1
show ZERO σ(00)≠00 hits AND D1's hits (if any) come with the
duplicate flag ⟹ the D2.i closure is machine-corroborated at
probe level; the ADDENDUM records it as [P] pending the λ79
second hand. Any σ(00)≠00 hit on A*/B*/C* = a NEW SPECIES
candidate (discovery — register, do not bury); any F1 hit count
≠ 8 or τ ≠ swap∘(1,1) = a Lemma-C/F transcription error in the
draft.

Machinery: structure()/transports bits VERBATIM from exp-015
(read-only import); net_D/t12 VERBATIM from the frozen claimA_X3P
probe (exp-016). Exact Fractions; CPU-only; no randomness.
"""
import importlib.util
import itertools
import os
from fractions import Fraction as F

ROOT = "/Users/yannikheizmann/github/research"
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


def sig00(e1, p1):
    """σ(00) = π₁(ε₁ ⊕ 00) as a bit tuple; None means σ(00)=00."""
    s = tuple(perm(p1, xorb(e1, (0, 0))))
    return None if s == (0, 0) else s


def sig_map(e1, p1):
    return {s: tuple(perm(p1, xorb(e1, s))) for s in BITS2}


def block_table(A):
    """B_s: slot -> dim (2-set + all slots), for the record."""
    out = {}
    for s in BITS2:
        tbl = {}
        for t in BITS2:
            d = A["paths"].get((s, t))
            tbl[t] = d
        out[s] = tbl
    return out


def enumerate_hits(net):
    A = structure(net)
    assert all(A["dims1"][s] == 2 for s in BITS2), "not in-class (dims1)"
    hits = []
    for e1 in BITS2:
        for p1 in PERM2:
            for e2 in BITS2:
                if e2 == (0, 0):
                    continue
                for p2 in PERM2:
                    if t12(A, A, e1, p1, e2, p2) is None:
                        hits.append((e1, p1, e2, p2))
    return A, hits


def dup_flag(net):
    """Anti-parallel-duplicate check: m2 == -m1 identically at
    every parent (row-level proportionality with lambda < 0)."""
    (W1, b1), (W2, b2), _ = net.layers
    r1 = list(W2[0]) + [b2[0]]
    r2 = list(W2[1]) + [b2[1]]
    lam = None
    for a, b in zip(r1, r2):
        if a != 0:
            cand = b / a
            if lam is not None and cand != lam:
                return None
            lam = cand
        elif b != 0:
            return None
    return lam


CASES = [
    # rows: uniform (w1, w2, c); a 2-tuple (num, den) means a Fraction
    ("F1", (1, 1), [((-1, 8), 0, 1), (0, (-1, 8), -1)], "S1 positive control"),
    ("A1", (1, 1), [(-1, 0, 1), ((1, 2), (1, 4), -1)], "strip-cut crossing"),
    ("A2", (1, 1), [(-1, 0, 1), ((1, 2), (-1, 4), -1)], "strip-cut diverging"),
    ("A1m", (1, 1), [(0, -1, 1), ((1, 4), (1, 2), -1)], "mirror strip-cut"),
    ("B1", (1, 1), [((-1, 3), 0, 1), (0, -1, -1)], "far-touch one toucher"),
    ("B2", (1, 1), [((-1, 3), 0, 1), ((1, 3), 0, -1)], "far-touch both"),
    ("C1", (1, 1), [(-1, 0, 1), (0, -1, -1)], "one-cut-one-forced"),
    ("D1", (1, 1), [(-1, 0, 1), (1, 0, -1)], "coincident verticals (dup)"),
]

print("in-class check + full enumeration (self-pairs, ε₂≠0, FULL level)")
for name, b1, rows, desc in CASES:
    rows_f = []
    for r in rows:
        parts = []
        for x in r[:-1]:
            if isinstance(x, tuple):
                parts.append(F(x[0], x[1]))
            else:
                parts.append(F(x))
        rows_f.append((tuple(parts), F(r[-1])))
    net = net_D((F(b1[0]), F(b1[1])),
                [(w, c) for w, c in rows_f], (1, 0))
    A, hits = enumerate_hits(net)
    d2 = [h for h in hits if sig00(h[0], h[1]) is not None]
    lam = dup_flag(net)
    bt = block_table(A)
    print("\n=== %s (%s) ===" % (name, desc))
    print("  rows:", [(tuple(str(x) for x in w), str(c)) for w, c in rows_f])
    print("  blocks:", {s: {t: d for t, d in tbl.items() if d is not None}
                         for s, tbl in bt.items()})
    print("  ε₂≠0 hits: %d | with σ(00)≠00: %d | duplicate λ: %s"
          % (len(hits), len(d2), str(lam) if lam is not None else "no"))
    for h in hits:
        s00 = sig00(h[0], h[1])
        sm = sig_map(h[0], h[1])
        tau = {t: tuple(perm(h[3], xorb(h[2], t))) for t in BITS2}
        print("    hit (ε₁=%s,π₁=%s,ε₂=%s,π₂=%s) σ=%s σ(00)=%s τ=%s"
              % (str(h[0]), str(h[1]), str(h[2]), str(h[3]),
                 {k: str(v) for k, v in sm.items()},
                 ("00" if s00 is None else str(s00)),
                 {k: str(v) for k, v in tau.items()}))
print("\nDONE")
