# P-S40 RECALL diagnosis (post-landing, first-hand; GOAL.md discipline:
# the X-trigger clause 'any recall failure' measured 56 -> diagnose
# before any verdict reclassification). Questions answered from the
# definitions:
#   (1) are the 8 recall nets (O:bump-a0-s2 O:bump-a1-s2 O:bump-a2-s0
#       O:fold-a2-s1 O:pwl3-a1-s1 O:xor4-a1-s1 R:rnd-a0-s0 R:rnd-a0-s2)
#       function-const on the box (PD42.is_func_const)?
#   (2) what is R.build's wall set for each (nonempty? out-of-box
#       lines?) — stage1(S, A) = {mapped lines} == S is vacuously True
#       on the EMPTY set, so RECALL (s2 pass + s1 fail) requires a
#       NONEMPTY, non-preserved line set on a net whose box-restriction
#       is constant (walls must live OUTSIDE the box).
#   (3) the full const-class roster among the 45 O/R nets (n_const = 16
#       registered) and each const net's B2 line-set invariance
#       (=> 'both' in the confusion) or non-invariance (=> 'recall').
#   (4) the complementary sanity: NONCONST nets with a nontrivial
#       s1-pass (false-candidate class; the landed confusion shows 0
#       in O/R — re-derived here).
import importlib.util
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


S40 = _load("s40_executor_for_diag",
            os.path.join(HERE, "executor.py"))
WPH, PD42, R = S40.WPH, S40.PD42, S40.WPH.R
B2 = S40.B2
AB = dict(B2)

t0 = time.time()
frozen, trained, random = WPH.rebuild_corpus()
WPH.loader_controls(frozen, trained, random)
assert len(WPH.FAILS) == 0, "P-REPRO: WP-H internal checks failed"
print(f"corpus rebuilt ({time.time()-t0:.1f}s): {len(trained)} trained, "
      f"{len(random)} random", flush=True)

recall_nets = {"bump-a0-s2", "bump-a1-s2", "bump-a2-s0", "fold-a2-s1",
                "pwl3-a1-s1", "xor4-a1-s1", "rnd-a0-s0", "rnd-a0-s2"}

const_roster = []
nonconst_s1_any = []
for coh, src in (("O", trained), ("R", random)):
    for tag, rec in sorted(src.items()):
        net = rec["net"]
        ip = WPH.build_ipnet(net.sizes, net.layers)
        fc = PD42.is_func_const(ip)
        S = set(R.build(net)["region"]["walls"])
        s1 = {lab: S40.stage1(S, AB[lab]) for lab, _ in B2}
        if fc:
            const_roster.append(f"{coh}:{tag}")
        elif any(s1[lab] for lab, _ in B2 if lab != "id"):
            nonconst_s1_any.append(f"{coh}:{tag}")
        mark = "  <RECALL-NET" if tag in recall_nets else ""
        print(f"{coh}:{tag} fc={int(fc)} |S|={len(S)} "
              f"s1nontriv={sum(1 for lab, _ in B2 if lab != 'id' and s1[lab])}"
              f"{mark} ({time.time()-t0:.1f}s)", flush=True)
        if tag in recall_nets:
            for w in sorted(S)[:12]:
                print(f"    wall line: {w}", flush=True)

rc = set(f"O:{x}" for x in
         ["bump-a0-s2", "bump-a1-s2", "bump-a2-s0", "fold-a2-s1",
          "pwl3-a1-s1", "xor4-a1-s1"]) | \
    set(f"R:{x}" for x in ["rnd-a0-s0", "rnd-a0-s2"])
print(f"\nconst roster (n={len(const_roster)}): {sorted(const_roster)}",
      flush=True)
print(f"recall nets subset of const roster: "
      f"{rc.issubset(set(const_roster))}", flush=True)
print(f"nonconst nets with any nontrivial s1-pass (expected 0): "
      f"{sorted(nonconst_s1_any)}", flush=True)
print("DIAGNOSIS COMPLETE", flush=True)
