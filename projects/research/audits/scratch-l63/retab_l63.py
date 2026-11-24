#!/usr/bin/env python3
"""L63 re-tabulation: fb1b-results.json vs my independent strata math and my
independent machinery re-run (l63-rerun.json). Exact Fractions throughout."""
import json
import os
from collections import Counter, defaultdict
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/yannikheizmann/github/research"
EXP = os.path.join(ROOT, "experiments", "exp-026-wall-corner-locus-equality")

fb1b = json.load(open(os.path.join(EXP, "fb1b-results.json")))
fb1 = json.load(open(os.path.join(EXP, "fb1-results.json")))
rerun = json.load(open(os.path.join(HERE, "l63-rerun.json")))


def parse_pt(s):
    # keys look like "(Fraction(1, 1), Fraction(-7, 1), Fraction(-2, 1))"
    import re
    nums = re.findall(r"Fraction\((-?\d+), (\d+)\)", s)
    return tuple(F(int(a), int(b)) for a, b in nums)


pts = {parse_pt(k): v for k, v in fb1b["points"].items()}
assert len(pts) == 408
rr = {parse_pt(k): v for k, v in rerun.items()}


def strata(w, d, nu):
    """MY OWN independent implementation from the PREREG definitions."""
    W = abs(w); st = []
    if nu == 0: st.append("reader-sign")
    if nu == 1: st.append("kink-cancel")
    if d == 2 * W: st.append("edge+")
    if d == -2 * W: st.append("edge-")
    # NOTE: the frozen run convention (run_fb1b.wall_strata) tags
    # tilted-shadowed only for nu<0 and shadowed-corner unconditionally;
    # at nu=0 the locus d=2*nu+2W coincides with edge+ (tagged anyway).
    if d == 2 * nu + 2 * W and nu > 0:
        st.append("tilted")
    if d == 2 * nu + 2 * W and nu < 0:
        st.append("tilted-shadowed")
    if d == -(2 * nu + 2 * W): st.append("shadowed-corner")
    return st


def wfa2(w, d, nu):
    return any(s in ("reader-sign", "kink-cancel", "edge+", "edge-", "tilted")
               for s in strata(w, d, nu))


print("=" * 70)
print("ITEM 0: internal consistency of fb1b + independent strata recompute")
for p, v in pts.items():
    assert v["strata"] == strata(*p), (p, v["strata"], strata(*p))
    assert v["wfa"] == wfa2(*p)
print("my strata/wfa recompute == fb1b's for all 408: OK")
print("fb1b verdict block:", {k: fb1b["verdict"][k] for k in
      ("wfa", "wtrop", "tp", "fa", "fb", "mirror_pairs")})
print("fb1 verdict block:", {k: fb1["verdict"][k] for k in
      ("wfa", "wtrop", "tp", "fa", "fb", "mirror_pairs")})

# --- ITEM 1: 144=144 W_trop = W_FA2 --------------------------------------
print("\n" + "=" * 70)
print("ITEM 1: W_trop = W_FA2 (three-way: fb1b flags, my strata, my rerun)")
W_trop_fb1b = {p for p, v in pts.items() if v["jump"]}
W_trop_mine = {p for p, v in rr.items() if v["jump"]}
W_FA2 = {p for p in pts if wfa2(*p)}
print("|W_FA2 (my strata math)| =", len(W_FA2))
print("|W_trop (fb1b flags)|    =", len(W_trop_fb1b))
print("|W_trop (my rerun)|      =", len(W_trop_mine))
print("fb1b jump == my rerun jump:", W_trop_fb1b == W_trop_mine)
print("W_trop == W_FA2:", W_trop_mine == W_FA2)
A = W_FA2 - W_trop_mine
B = W_trop_mine - W_FA2
print("falsifier A (wall, no jump):", sorted(A))
print("falsifier B (jump, no wall):", sorted(B))
# also run-1 (fb1) raw figures for the correction-layer narrative
print("run-1 (fb1-results.json): wfa=151 wtrop=189 fa=4 fb=42 -- "
      "the three refutations, as the README states")

# jump points and helpers
J = sorted(W_trop_mine)


def mech(p):
    return set(pts[p]["mech"])


def has(p, tok):
    # fb1b mech tokens: parent(s,f).field with spaces, e.g.
    # 'parent(0, 0).cells', 'small_globP_B/Q_B/ref_B/f_B', 'big_glob...'
    for m in pts[p]["mech"]:
        if m.startswith(tok):
            return True
    return False


def mechset(p):
    out = set()
    for m in pts[p]["mech"]:
        m = m.replace(" ", "")
        if m.startswith("small_glob"):
            out.add("small_glob")
        elif m.startswith("big_glob"):
            out.add("big_glob")
        else:
            out.add(m)
    return out


print("\nmech token vocabulary over the 144 fb1b jump points:")
vocab = Counter(m for p in J for m in pts[p]["mech"])
for m, c in sorted(vocab.items()):
    print(f"  {m}: {c}")
print("max mech list length:", max(len(pts[p]["mech"]) for p in J),
      "(truncation at 8 binds? ->", any(len(pts[p]["mech"]) == 8 for p in J), ")")

# --- ITEM 2: the exactness rows -----------------------------------------
print("\n" + "=" * 70)
print("ITEM 2: exactness rows (fb1b first-direction mech; my strata)")
Eplus = [p for p in J if "edge+" in strata(*p)]
Eminus = [p for p in J if "edge-" in strata(*p)]
Tilt = [p for p in J if "tilted" in strata(*p)]
print("counts: edge+ =", len(Eplus), " edge- =", len(Eminus),
      " tilted =", len(Tilt))
ep_pat = {"parent(0,0).cells", "parent(0,1).cells", "small_glob"}
em_pat = {"parent(1,0).cells", "parent(1,1).cells", "small_glob"}
tl_pat = {"parent(1,1).cells", "small_glob"}
ep_bad = [p for p in Eplus if mechset(p) != ep_pat]
em_bad = [p for p in Eminus if mechset(p) != em_pat]
tl_bad = [p for p in Tilt if mechset(p) != tl_pat]
tl_sub = [p for p in Tilt if not tl_pat <= mechset(p)]
print("edge+ deviations from {parent(0,0).cells,parent(0,1).cells,small_glob}:",
      len(ep_bad), sorted(ep_bad))
print("edge- deviations from {parent(1,0).cells,parent(1,1).cells,small_glob}:",
      len(em_bad), sorted(em_bad))
print("tilted deviations from {parent(1,1).cells,small_glob}:",
      len(tl_bad), sorted(tl_bad))
print("tilted missing a pattern element:", sorted(tl_sub))
print("tilted points and their strata/mech:")
for p in Tilt:
    print("  ", p, strata(*p), sorted(mechset(p)))
# the edge superposition claim: edge rows exact INCL. superposed points
print("edge+ points also carrying other strata:",
      [(p, strata(*p)) for p in Eplus if len(strata(*p)) > 1])
print("edge- points also carrying other strata:",
      [(p, strata(*p)) for p in Eminus if len(strata(*p)) > 1])

# --- ITEM 3: sliver law --------------------------------------------------
print("\n" + "=" * 70)
print("ITEM 3: sliver law (reader-sign, nu=0)")
RS = [p for p in J if "reader-sign" in strata(*p)]
print("reader-sign jump points:", len(RS))
agree, mism = [], []
for p in RS:
    w, d, nu = p
    sliver = abs(d) <= 2 * abs(w)
    cells11 = "parent(1,1).cells" in mechset(p)
    (agree if sliver == cells11 else mism).append((p, sliver, cells11))
print("agreement:", len(agree), "/", len(RS))
print("mismatches:", len(mism))
for p, s, c in sorted(mism):
    print("   ", p, "sliver:", s, "parent(1,1).cells:", c, "strata:", strata(*p))
# strict form on non-edge-tagged reader-sign points
RSne = [p for p in RS if not any(s in strata(*p) for s in ("edge+", "edge-"))]
strict_ok = all((abs(p[1]) < 2 * abs(p[0])) == ("parent(1,1).cells" in mechset(p))
                for p in RSne)
print("non-edge-tagged reader-sign points:", len(RSne), "strict |d|<2W form:",
      strict_ok)
# count with/without
n_with = sum(1 for p in RS if "parent(1,1).cells" in mechset(p))
print("reader-sign points with parent(1,1).cells:", n_with, "without:",
      len(RS) - n_with)
# check the exact 3 named exception points
named = {(F(1), F(-2), F(0)), (F(-1), F(-2), F(0)), (F(2), F(-4), F(0))}
print("mismatch set == the 3 named edge--superposed points:",
      {p for p, _, _ in mism} == named)

# --- ITEM 4: u1-live law --------------------------------------------------
print("\n" + "=" * 70)
print("ITEM 4: u1-live law (kink-cancel)")
KC = [p for p in J if "kink-cancel" in strata(*p)]
KCpure = [p for p in KC if strata(*p) == ["kink-cancel"]]
KCsup = [p for p in KC if strata(*p) != ["kink-cancel"]]
print("kink-cancel jump points:", len(KC), " pure:", len(KCpure),
      " superposed:", len(KCsup))
print("superposed kink points:", [(p, strata(*p)) for p in sorted(KCsup)])
bad = []
for p in KCpure:
    live = p[1] > -2 * abs(p[0])
    sg = "small_glob" in mechset(p)
    if live != sg:
        bad.append((p, live, sg))
print("pure kink-cancel u1-live/small_glob deviations:", len(bad), bad)
nosg = sorted(p for p in KCpure if "small_glob" not in mechset(p))
print("pure kink points WITHOUT small_glob (predicted 8):", len(nosg))
for p in nosg:
    print("   ", p, "delta <", -2 * abs(p[0]), "?", p[1] < -2 * abs(p[0]))
expected_nosg = {(F(s), F(t), F(1)) for s in (1, -1) for t in (-3, -5, -7)} | \
                {(F(2), F(-5), F(1)), (F(2), F(-7), F(1))}
print("set == ANALYSIS-named set:", set(nosg) == expected_nosg)
big_ok = all("big_glob" in mechset(p) for p in KCpure)
print("big_glob present at ALL pure kink-cancel points:", big_ok,
      f"({len(KCpure)}/{len(KCpure)})")
# 41 pure? and live counts
live_ct = sum(1 for p in KCpure if p[1] > -2 * abs(p[0]))
print("pure kink live:", live_ct, " dead:", len(KCpure) - live_ct)

# --- ITEM 5: 2-point superposition residue -------------------------------
print("\n" + "=" * 70)
print("ITEM 5: kink-cancel+tilted residue (first-direction semantics)")
KT = [p for p in KC if "tilted" in strata(*p)]
for p in sorted(KT):
    print("  ", p, strata(*p), sorted(mechset(p)))
print("count:", len(KT))
resid = [p for p in KT if "big_glob" not in mechset(p)]
print("residue points (no big_glob in first-direction mech):",
      len(resid), sorted(resid))

# --- ITEM 6: adversarial -- vocabulary coarseness -------------------------
print("\n" + "=" * 70)
print("ITEM 6: coarseness probe -- FINER vocabulary from my rerun")


def fine(p):
    """union of fine part-diffs over the six directions (my rerun)."""
    u = set()
    for df in rr[p]["diffs"].values():
        u |= {t.replace(" ", "") for t in df}
    return u


def fine_firstdir(p):
    # fb1b's first direction order: w+, w-, d+, d-, n+, n-
    for dn in ("w+", "w-", "d+", "d-", "n+", "n-"):
        df = rr[p]["diffs"][dn]
        if df:
            return {t.replace(" ", "") for t in df}
    return set()


# does the lumped token small_glob ever mask finer variation?
def split_tokens(p, union=True):
    g = fine(p) if union else fine_firstdir(p)
    small = sorted(t for t in g if t.startswith("small."))
    big = sorted(t for t in g if t.startswith("big."))
    cells = sorted(t for t in g if ".cells_" in t)
    surv = sorted(t for t in g if ".surv" in t)
    pres = sorted(t for t in g if "!presence" in t)
    return small, big, cells, surv, pres


print("edge+ rows under the finer vocabulary (union over directions):")
for p in Eplus[:4] + Eplus[-2:]:
    s, b, c, sv, pr = split_tokens(p)
    print("  ", p, "small:", s, "big:", b, "cells:", c, "surv:", sv,
          "presence:", pr)
sub_small_ep = {tuple(split_tokens(p)[0]) for p in Eplus}
sub_big_ep = {tuple(split_tokens(p)[1]) for p in Eplus}
sub_cel_ep = {tuple(split_tokens(p)[2]) for p in Eplus}
print("edge+ distinct small-token sets:", sub_small_ep)
print("edge+ distinct big-token sets:", sub_big_ep)
print("edge+ distinct cells-token sets:", sub_cel_ep)

sub_small_em = {tuple(split_tokens(p)[0]) for p in Eminus}
sub_big_em = {tuple(split_tokens(p)[1]) for p in Eminus}
sub_cel_em = {tuple(split_tokens(p)[2]) for p in Eminus}
print("edge- distinct small-token sets:", sub_small_em)
print("edge- distinct big-token sets:", sub_big_em)
print("edge- distinct cells-token sets:", sub_cel_em)

print("tilted rows under the finer vocabulary (union):")
sub_small_tl = {tuple(split_tokens(p)[0]) for p in Tilt}
sub_big_tl = {tuple(split_tokens(p)[1]) for p in Tilt}
sub_cel_tl = {tuple(split_tokens(p)[2]) for p in Tilt}
sub_surv_tl = {tuple(split_tokens(p)[3]) for p in Tilt}
print("  distinct small:", sub_small_tl)
print("  distinct big:", sub_big_tl)
print("  distinct cells:", sub_cel_tl)
print("  distinct surv:", sub_surv_tl)

print("reader-sign rows (union): surv-token sets distinct values:",
      len({tuple(split_tokens(p)[3]) for p in RS}))
for p in RS[:3]:
    s, b, c, sv, pr = split_tokens(p)
    print("   ", p, "small:", s, "big:", b, "cells:", c, "surv:", sv)

print("kink rows (union): distinct big-token sets across pure kink:")
print("  ", {tuple(split_tokens(p)[1]) for p in KCpure})
print("  distinct small-token sets across pure kink:",
      {tuple(split_tokens(p)[0]) for p in KCpure})

# does the sliver iff survive the finer vocabulary?
print("\nsliver law under finer vocabulary (union semantics):")
bad2 = []
for p in RS:
    sliver = abs(p[1]) <= 2 * abs(p[0])
    c11 = any(t in fine(p) for t in ("parent(1,1).cells_P", "parent(1,1).cells_Q"))
    if sliver != c11:
        bad2.append((p, sliver, c11))
print("  deviations:", len(bad2), sorted(bad2)[:5])
print("u1-live law under finer vocabulary (union):")
bad3 = []
for p in KCpure:
    live = p[1] > -2 * abs(p[0])
    sg = any(t.startswith("small.") for t in fine(p))
    if live != sg:
        bad3.append((p, live, sg))
print("  deviations:", len(bad3), bad3)

# presence flips (parents appearing/disappearing) anywhere?
allpres = {p: split_tokens(p)[4] for p in J}
pres_pts = {p: v for p, v in allpres.items() if v}
print("presence-flip tokens and where:", pres_pts)

# ever-seen fine vocabulary at the 144 jump points
finevocab = Counter(t for p in J for t in fine(p))
print("\nfull fine diff vocabulary over 144 jump points (union):")
for t, c in sorted(finevocab.items()):
    print(f"  {t}: {c}")
