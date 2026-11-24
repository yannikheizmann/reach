#!/usr/bin/env python3
"""λ147-C (unit 163, second successor) — C-3 C-Δ probe, STEP 2: the C-Δ
admission check (skeleton §4.2, frozen), delegating to the λ136 machinery
loaded DIRECTLY per the dated amendment (importlib + sha256 pin; see
machinery.py — every machinery function used here is the committed
λ136 file's own, byte-identical by construction).

The family definition (§4.2, frozen):
- SHAPE: the L1 layer changes in at most ONE unit's (row, bias) pair;
  the reader layer (both slots) is freely editable; everything outside
  the L1-change unit and the reader layer is FROZEN (at [2,2,2,1] the
  remaining blocks are exactly W1/b1 — so the check is: the set of L1
  units with a changed (row, bias) has size <= 1).
- CANCELLATION: Δ₀ + Δ₁ ≡ 0 on B ⟺ f_q ≡ f_p on B, decided EXACTLY at
  the in-box arrangement vertices of kink_lines(p) ∪ kink_lines(q) ∪ box
  edges (λ136 match_visibility — the λ78/E3 argument), and every ADMITTED
  move cross-checked two-engine (λ136 two_engine_fcheck: E1 grids 17+33 +
  E2 machinery grid 17 + E3 exact; 0 mismatches and 0 engine disagreements
  required, else F1/F3).
- TAGS: GENUINE / DECOUPLED (Δ₀ ≢ 0 / ≡ 0 on B, λ136 slot_delta_witness;
  under CANCELLATION Δ₀ ≡ 0 ⟺ Δ₁ ≡ 0, asserted), GAUGE (canon_t(q) ==
  canon_t(p), the λ136 canon pipeline at the move's declared tier),
  DEAD-COMPLETED (GENUINE and a globally dead slot pre- or post-move,
  λ136 global_dead_reader_cert).

All arithmetic EXACT (fractions.Fraction); no floats in any verdict path.
"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import machinery as MW                                    # noqa: E402

mod, info = MW.load_machinery()
F = mod.F
RES = MW.RES
RES["machinery_load"] = info


def tier_box_M(p, tier):
    """B_t = [−Mt,Mt]² per skeleton §4.1: Mt = certified_M(pre-move net)
    at Atlas-C, 4 at tier 4, 2 at tier 2."""
    if tier == "C":
        return mod.certified_M(p)
    if tier == "4":
        return F(4)
    if tier == "2":
        return F(2)
    raise ValueError(tier)


def shape_check(p, q):
    """(SHAPE): changed L1 entries contained in one unit's (row, bias)."""
    changed = [i for i in range(2)
               if (p[0][i], p[1][i]) != (q[0][i], q[1][i])]
    return (len(changed) <= 1), changed


def cdelta_admit(p, q, tier, M=None, record_canon_tags=True, canon_fn=None):
    """The §4.2 admission decision at the tier box (or an explicit box M,
    for the designed-instance scans), with the four §4.2 tags on every
    admitted move.  Exact everywhere; loud on machinery inconsistency.
    canon_fn (bridge plumbing, recorded): an optional counted/cached
    canon wrapper (default: the loaded λ136 canon itself)."""
    Mt = tier_box_M(p, tier) if M is None else F(M)
    rec = {"tier": tier, "M": str(Mt)}
    ok_shape, units = shape_check(p, q)
    rec["shape_ok"] = bool(ok_shape)
    rec["l1_units_changed"] = units
    if not ok_shape:
        rec["admitted"] = False
        rec["reason"] = ("SHAPE violation: L1 changed in "
                         f"units {units} (> 1 unit)")
        return rec
    vis, wit = mod.match_visibility(p, q, Mt)
    rec["visible_witness"] = wit
    if vis:
        rec["admitted"] = False
        rec["reason"] = ("CANCELLATION fails: Δ₀+Δ₁ ≢ 0 on B (f_q ≢ f_p; "
                         "exact in-box arrangement-vertex witness above)")
        return rec
    fc = mod.two_engine_fcheck(p, q, Mt)
    rec["two_engine_fcheck"] = fc
    if not fc["ok"]:
        rec["admitted"] = False
        rec["reason"] = ("F1/F3: the move passed the exact E3 arrangement "
                         "admission but FAILED the two-engine cross-check")
        return rec
    rec["admitted"] = True
    d0 = mod.slot_delta_witness(p, q, 0, Mt)
    d1 = mod.slot_delta_witness(p, q, 1, Mt)
    if d0[0] != d1[0]:
        raise RuntimeError(
            f"MACHINERY INCONSISTENCY: under cancellation Δ₀≡0 ⟺ Δ₁≡0 but "
            f"slot_delta_witness flags disagree (Δ₀ nonzero={d0[0]}, "
            f"Δ₁ nonzero={d1[0]}) at M={Mt}")
    rec["delta_0"] = {"nonzero_on_box": bool(d0[0]), "witness": d0[1],
                      "n_vertices": d0[2]}
    rec["delta_1"] = {"nonzero_on_box": bool(d1[0]), "witness": d1[1],
                      "n_vertices": d1[2]}
    tags = {"GENUINE": bool(d0[0]), "DECOUPLED": not d0[0]}
    dead = {"pre": {"slot0": mod.global_dead_reader_cert(p, 0)[0],
                    "slot1": mod.global_dead_reader_cert(p, 1)[0]},
            "post": {"slot0": mod.global_dead_reader_cert(q, 0)[0],
                     "slot1": mod.global_dead_reader_cert(q, 1)[0]}}
    rec["global_dead_slots"] = dead
    tags["DEAD-COMPLETED"] = bool(
        tags["GENUINE"] and (dead["pre"]["slot0"] or dead["pre"]["slot1"]
                             or dead["post"]["slot0"]
                             or dead["post"]["slot1"]))
    if record_canon_tags:
        _c = canon_fn or mod.canon
        cq = _c(mod.pc(q), tier)
        cp = _c(mod.pc(p), tier)
        if cq is None or cp is None:
            # the canon cap fired (bridge plumbing): the GAUGE tag is
            # not computable within the declared cap — recorded, never
            # silenced, never guessed
            tags["GAUGE"] = None
            tags["GAUGE_note"] = "canon cap: tag not computable in scope"
        else:
            tags["GAUGE"] = bool(cq[2] == cp[2])
    rec["tags"] = tags
    return rec


# ----------------------------------------------------------------------
# STEP 2 quick self-test (before any designed instance): three controls.
# ----------------------------------------------------------------------

if __name__ == "__main__":
    st = {}

    # control 1: the identity rewrite q = p — must ADMIT, DECOUPLED, GAUGE
    st["identity"] = cdelta_admit(mod.p_rep, mod.pc(mod.p_rep), "2")

    # control 2: the λ136 (D)-gap witness itself as a C-Δ move —
    # p = rep raw; q = rep's L1 frozen, BOTH slots ← vs's ((W2,b2,outw) ←
    # vs's values): the skeleton's D2 transplant.  Hand-frozen prediction:
    # ADMIT (GENUINE, DEAD-COMPLETED) at boxes 2 and 3; REJECT at 4.
    q_d2 = mod.pc(mod.p_rep)
    q_d2[2] = [[F(x) for x in r] for r in mod.p_vs[2]]
    q_d2[3] = [F(x) for x in mod.p_vs[3]]
    q_d2[4] = [F(x) for x in mod.p_vs[4]]
    for bname, M in (("2", 2), ("3", 3), ("4", 4)):
        st[f"dgap_transplant@{bname}"] = cdelta_admit(
            mod.p_rep, q_d2, "2", M=M)

    # control 3: SHAPE violation — both L1 units changed (reader layer
    # untouched): must NOT be a C-Δ move (shape), never admitted.
    q_bad = mod.pc(mod.p_rep)
    q_bad[0][0] = [F(1), F(1)]
    q_bad[0][1] = [F(1), F(1)]
    st["shape_violation"] = cdelta_admit(mod.p_rep, q_bad, "2",
                                         record_canon_tags=False)

    ok = (st["identity"]["admitted"]
          and st["identity"]["tags"]["DECOUPLED"]
          and st["identity"]["tags"]["GAUGE"]
          and st["dgap_transplant@2"]["admitted"]
          and st["dgap_transplant@2"]["tags"]["GENUINE"]
          and st["dgap_transplant@2"]["tags"]["DEAD-COMPLETED"]
          and st["dgap_transplant@3"]["admitted"]
          and not st["dgap_transplant@4"]["admitted"]
          and not st["shape_violation"]["admitted"]
          and not st["shape_violation"]["shape_ok"])
    RES["step2_selftest"] = {"controls": st, "selftest_ok": bool(ok)}
    MW.dump()
    print(f"[cdelta] STEP 2 SELF-TEST: {'PASS' if ok else 'FAIL'}")
    print(f"  identity: admitted={st['identity']['admitted']} "
          f"tags={st['identity']['tags']}")
    for b in ("2", "3", "4"):
        r = st[f"dgap_transplant@{b}"]
        print(f"  (D)-gap transplant @B{b}: admitted={r['admitted']} "
              f"tags={r.get('tags')} witness={r.get('visible_witness')}")
    print(f"  shape violation: shape_ok={st['shape_violation']['shape_ok']} "
          f"admitted={st['shape_violation']['admitted']}")
    if not ok:
        raise SystemExit(1)
