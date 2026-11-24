#!/usr/bin/env python3
"""λ147-C (unit 163, second successor) — C-3 C-Δ probe, STEP 3: the D1
designed non-vacuity instance (skeleton §4.3 D1, frozen; hand analysis
recorded in the skeleton BEFORE any run).

D1 as literally frozen: N₁ := W1 = [[1,0],[0,1]], b1 = [0,0],
W2 = [[1,0],[0,0]], b2 = [0,0], outw = [1,−1]; the pair-rewrite
slot 0 := ((2,0), 0, 1), slot 1 := ((1,0), 0, −2).

EXECUTION NOTE (recorded honestly, never silencing): the frozen D1 text
is INTERNALLY INCONSISTENT — its parameter line gives reader 1 the row
(0,0) with b2[1] = 0, so g₁ = σ(0) = 0 and f(N₁) = σ(σ(x)) ≢ 0, while
its own frozen hand analysis claims f(N₁) = σ(σ(x)) − σ(σ(x)) ≡ 0 with
both slot contributions +s/−s (s := σ(σ(x))) — coherent ONLY if reader
1's row is (1,0), i.e. W2 = [[1,0],[1,0]], the λ117-T6-lineage structure
("identical reader rows, outw = (1,−1)" — battery_T6, rewall_census.py
l.1543-1544, pinned first-hand this session).  Per the firing mandate:
the machine must ADMIT D1 GENUINE at every declared box; a machine-vs-
hand-analysis disagreement is an F1-class catch — STOP and record.

This step therefore runs BOTH readings through the machine unchanged:
  D1-LITERAL  — the frozen parameter line, exactly as written;
  D1-LINEAGE  — the hand-analysis-coherent λ117-T6-lineage reading
                (W2 = [[1,0],[1,0]]; the only edit: reader-1 row
                (0,0) → (1,0) in the PRE-move net; the rewrite itself is
                exactly as frozen: slot 0 := ((2,0),0,1),
                slot 1 := ((1,0),0,−2)).
Declared boxes (§4.1): Atlas-C (Mt = certified_M(pre-move net), the λ109
pre-move-net convention), tier 4 (Mt = 4), tier 2 (Mt = 2).

All arithmetic EXACT (fractions.Fraction); no floats in any verdict path.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import machinery as MW                                    # noqa: E402
import cdelta as CD                                        # noqa: E402

mod = CD.mod
F = mod.F
RES = MW.RES


def mk(W2rows):
    """N₁ with the two candidate reader-row readings; everything else
    exactly as frozen."""
    return ([[F(1), F(0)], [F(0), F(1)]],              # W1
            [F(0), F(0)],                              # b1
            [[F(x) for x in r] for r in W2rows],       # W2
            [F(0), F(0)],                              # b2
            [F(1), F(-1)])                             # outw


def d1_rewrite(p):
    """The frozen D1 pair-rewrite: slot 0 := ((2,0), 0, 1);
    slot 1 := ((1,0), 0, −2) — both slots edited, L1 frozen."""
    q = mod.pc(p)
    q[2][0] = [F(2), F(0)]
    q[3][0] = F(0)
    q[4][0] = F(1)
    q[2][1] = [F(1), F(0)]
    q[3][1] = F(0)
    q[4][1] = F(-2)
    return q


if __name__ == "__main__":
    d1 = {}

    # ---- the two readings of the frozen D1 instance ----
    p_lit = mk([[1, 0], [0, 0]])      # D1-LITERAL  (the parameter line)
    p_lin = mk([[1, 0], [1, 0]])      # D1-LINEAGE  (hand-coherent, T6)
    for name, p in (("D1-LITERAL", p_lit), ("D1-LINEAGE", p_lin)):
        q = d1_rewrite(p)
        rec = {"pre_params": mod.ser(p), "post_params": mod.ser(q)}
        # direct algebraic f of the pre-move net at the hand's witness
        rec["f_pre_at_(1,0)"] = str(mod.f_eval(p, (F(1), F(0))))
        rec["f_pre_at_(2,1)"] = str(mod.f_eval(p, (F(2), F(1))))
        rec["f_post_at_(1,0)"] = str(mod.f_eval(q, (F(1), F(0))))
        Mc = mod.certified_M(p)
        rec["certified_M_pre"] = str(Mc)
        boxes = {"C": Mc, "4": F(4), "2": F(2)}
        per_box = {}
        for tier, M in boxes.items():
            per_box[tier] = CD.cdelta_admit(p, q, tier, M=M)
        rec["admission_at_declared_boxes"] = per_box
        # the exact per-slot deltas at the hand's witness point (1,0)
        d0 = mod.p is not None and q[4][0] * mod.g_eval(q, 0, (F(1), F(0))) \
            - p[4][0] * mod.g_eval(p, 0, (F(1), F(0)))
        d1v = q[4][1] * mod.g_eval(q, 1, (F(1), F(0))) \
            - p[4][1] * mod.g_eval(p, 1, (F(1), F(0)))
        rec["hand_witness_(1,0)"] = {
            "Delta_0": str(d0), "Delta_1": str(d1v),
            "Delta_0_plus_Delta_1": str(d0 + d1v)}
        d1[name] = rec

    # ---- the machine-vs-hand-analysis comparison (frozen hand record:
    #      ADMIT GENUINE at every declared box; Δ₀ = s, Δ₁ = −s at (1,0)) ----
    lit_admits = [d1["D1-LITERAL"]["admission_at_declared_boxes"][t]["admitted"]
                  for t in ("C", "4", "2")]
    lin_admits = [d1["D1-LINEAGE"]["admission_at_declared_boxes"][t]["admitted"]
                  for t in ("C", "4", "2")]
    lin_genuine = [d1["D1-LINEAGE"]["admission_at_declared_boxes"][t]
                   .get("tags", {}).get("GENUINE") for t in ("C", "4", "2")]
    catch = {
        "class": "F1-class (machine-vs-hand-analysis disagreement on D1, "
                 "per the firing mandate)",
        "frozen_spec_defect": (
            "skeleton §4.3 D1 is internally inconsistent: the parameter "
            "line W2 = [[1,0],[0,0]] gives reader 1 row (0,0), b2[1]=0, "
            "hence g₁ = σ(0) = 0 and f(N₁) = σ(σ(x)) ≢ 0 — DIRECTLY "
            "CONTRADICTING the frozen hand analysis three lines later "
            "(f(N₁) = σ(σ(x)) − σ(σ(x)) ≡ 0; both slot contributions "
            "+s/−s; Δ₁ = −σ(σ(x)) with witness (1,0): −1), which is "
            "coherent ONLY with reader row (1,0) — the λ117-T6-lineage "
            "structure (identical reader rows, outw (1,−1); battery_T6 "
            "rewall_census.py l.1543-1544, pinned first-hand)"),
        "machine_verdicts": {
            "D1-LITERAL": {
                "admitted_C_4_2": lit_admits,
                "all_admitted": all(lit_admits),
                "machine_disagrees_with_hand_analysis":
                    not all(lit_admits)},
            "D1-LINEAGE": {
                "admitted_C_4_2": lin_admits,
                "GENUINE_C_4_2": lin_genuine,
                "agrees_with_hand_analysis":
                    all(lin_admits) and all(lin_genuine)}},
        "machinery_exoneration": (
            "the cancellation machinery is NOT wrong (skeleton-F1's "
            "'machinery WRONG — KILL' reading does not apply): the "
            "literal-parameter rewrite is genuinely NOT f-preserving "
            "(f_p(1,0) = 1 ≠ 0 = f_q(1,0), hand-checked and "
            "machine-witnessed), so its REJECTION is correct; the "
            "hand-coherent lineage instance ADMITS GENUINE two-engine "
            "clean at every declared box — the defect is in the frozen "
            "D1 transcription, not in the loaded λ136 machinery"),
    }
    d1["F1_CLASS_CATCH"] = catch
    d1["stop_per_mandate"] = (
        "STOP after step 3 per the firing mandate (F1-class catch on D1): "
        "steps 4-11 (D2, D3, candidate inventory, L2 meet search, L3, "
        "bar reading, results layer, CRITIC tail) remain; the "
        "orchestrator adjudicates the D1 spec defect "
        "(literal-vs-lineage reading) before the lane proceeds")
    RES["step3_d1"] = d1
    MW.dump()

    print("[d1] STEP 3 — D1 at every declared box (C/4/2):")
    for name in ("D1-LITERAL", "D1-LINEAGE"):
        r = d1[name]
        print(f"  {name}: certified_M(pre) = {r['certified_M_pre']}, "
              f"f_pre(1,0) = {r['f_pre_at_(1,0)']}, "
              f"f_post(1,0) = {r['f_post_at_(1,0)']}")
        for t in ("C", "4", "2"):
            a = r["admission_at_declared_boxes"][t]
            print(f"    @tier {t} (M={a['M']}): admitted={a['admitted']} "
                  f"tags={a.get('tags')} "
                  f"witness={a.get('visible_witness')}")
        print(f"    hand witness (1,0): {r['hand_witness_(1,0)']}")
    print(f"[d1] F1-CLASS CATCH recorded: "
          f"{catch['machine_verdicts']}")
    print("[d1] STOPPED per mandate — see results-l147.json step3_d1")
