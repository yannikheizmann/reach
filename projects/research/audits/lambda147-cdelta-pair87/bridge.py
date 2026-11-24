#!/usr/bin/env python3
"""λ147-C (unit 163, second successor) — C-3 C-Δ probe, STEP 7: the L2
meet search per tier (skeleton §4.4 bridge structure + §4.5, frozen) and
L3 (§4.6) — verification of any meet or the obstruction certificate.

Bridge structure (§4.4 frozen): per tier t ∈ {C, 4, 2} (declared order
C, 4, 2); sides rep := #223 raw, vs := #1705 raw (F2-gated in step 4).
Source states per side: {raw, canon_t(raw)}.  Anchors: T := {the other
side's raw net, the other side's canon_t state}.  Levels: ≤ 2 admitted
moves per side (level-1 = one admitted move from a source state;
level-2 = one admitted move from a level-1 state).  MEET TEST:
canon_t(x) == canon_t(y) for any rep-side state x and vs-side state y
among {raw, canon, level-1, level-2}; EARLY EXIT on the first verified
meet; every claimed meet chain verified stepwise two-engine (E1+E2+E3)
before any CONNECT prose.

Caps (§4.4, loud, never silent): ≤ 1200 admission checks per
(pair, tier); ≤ 400 canon calls per (pair, tier) (counted as DISTINCT
canon computations, the standard λ136-style cache; total invocations
recorded alongside); ≤ 40 explored states per level per side; a cap hit
is recorded in the certificate, never silenced.

Candidate order per (state, anchor): the declared §4.4 order
Δ-T, Δ-T+i←k, Δ-T+KILL-i, Δ-SWAP, Δ-KT-j, Δ-SOLVE, D-KILL, D-MATCH.
Level-2 seeding: round-robin over the sides' level-1 state lists in
generation order, until the check cap.

Usage: python3 bridge.py C 4 2   (runs the given tiers, in order;
results appended per tier to results-l147.json, atomic dump each tier).
All arithmetic EXACT (fractions.Fraction).
"""

import json
import os
import sys
import time
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import machinery as MW                                    # noqa: E402
import cdelta as CD                                        # noqa: E402
import inventory as INV                                    # noqa: E402

mod = CD.mod
RES = MW.RES

CAP_CHECKS = 1200
CAP_CANON = 400
CAP_STATES = 40

CLASS_ORDER = ["Δ-T", "Δ-T+i←k", "Δ-T+KILL-i", "Δ-SWAP", "Δ-KT-j",
               "Δ-SOLVE", "D-KILL", "D-MATCH"]


class TierRun:
    def __init__(self, tier):
        self.tier = tier
        self.t0 = time.time()
        self.checks = 0
        self.canon_calls = 0            # distinct computations
        self.canon_invocations = 0      # incl. cache hits (recorded)
        self.canon_cache = {}           # ser(state) -> canon result
        self.check_cache = {}           # (ser_p, ser_q, kind) -> record
        self.solve_runs = 0
        self.caps = []               # deduped loud cap records
        self._cap_counts = {}
        self.admitted_beyond_state_cap = 0
        self.solve_deads = []        # Δ-SOLVE dead candidates (never
                                     # silenced: position, slot, ω, status)
        self.meet = None
        self.per_class = {c: {"generated": 0, "admitted": 0, "dead": 0}
                          for c in CLASS_ORDER}
        self.d_cases = []
        self.rejected = []              # (cls, name, witness) compact
        self.ctx = None                 # current generation context (for
                                        # loud cap records)
        self.skips = {"Δ-T+i←k": 0, "Δ-SOLVE": 0, "D-MATCH": 0}
        # sides
        self.raw = {"rep": mod.pc(mod.p_rep), "vs": mod.pc(mod.p_vs)}
        self.states = {s: {} for s in ("rep", "vs")}   # serial -> info
        self.levels = {s: {0: [], 1: [], 2: []} for s in ("rep", "vs")}
        self._seed_states()

    # ---------------- canon wrapper (counted, cached) ----------------
    def _cap(self, name):
        """Record a cap hit ONCE per name with its hit count and the
        current generation context (loud, never silenced, never noisy)."""
        self._cap_counts[name] = self._cap_counts.get(name, 0) + 1
        self.caps = [{"cap": n, "hits": c, "last_context": self.ctx}
                     for n, c in self._cap_counts.items()]

    def canon(self, p, tier=None):
        key = mod.ser(p)
        self.canon_invocations += 1
        if key in self.canon_cache:
            return self.canon_cache[key]
        if self.canon_calls >= CAP_CANON:
            self._cap("canon-400")
            return None
        self.canon_calls += 1
        res = mod.canon(p, self.tier)
        self.canon_cache[key] = res
        return res

    def state_M(self, p):
        return mod.certified_M(p) if self.tier == "C" else (
            F(4) if self.tier == "4" else F(2))

    def _seed_states(self):
        for side in ("rep", "vs"):
            raw = self.raw[side]
            cs = mod.ser(raw)
            self.states[side][cs] = {
                "level": 0, "params": raw, "parent": None,
                "move": None, "E": None, "M": str(self.state_M(raw)),
                "origin": "raw"}
            self.levels[side][0].append(cs)
            cn = self.canon(raw, self.tier)
            cser = mod.ser(cn[0])
            if cser not in self.states[side]:
                self.states[side][cser] = {
                    "level": 0, "params": cn[0], "parent": None,
                    "move": None,
                    # the canon pipeline preserves f on the INPUT's
                    # tier box — the canon source's equality box with
                    # the side's raw is exactly that box (recorded)
                    "E": str(self.state_M(raw)),
                    "M": str(self.state_M(cn[0])),
                    "origin": "canon_t(raw)"}
                self.levels[side][0].append(cser)

    def anchors(self, side):
        other = "vs" if side == "rep" else "rep"
        return [("raw", self.raw[other]),
                ("canon_t", self.canon(self.raw[other],
                                        self.tier)[0])]

    # ---------------- admission checks (counted, deduped) -------------
    def check_joint(self, p, q):
        key = (mod.ser(p), mod.ser(q), "joint")
        if key in self.check_cache:
            return self.check_cache[key], True
        if self.checks >= CAP_CHECKS:
            self._cap("checks-1200")
            return None, False
        self.checks += 1
        # GAUGE deferred (recorded): canon is computed only for KEPT
        # states (the meet test canons every kept state anyway), so
        # beyond-cap admitted candidates never burn canon budget; the
        # tag is attached in add_state from the canon cache
        r = CD.cdelta_admit(p, q, self.tier, record_canon_tags=False)
        self.check_cache[key] = r
        return r, False

    def check_d(self, p, q, Mt):
        key = (mod.ser(p), mod.ser(q), "d")
        if key in self.check_cache:
            return self.check_cache[key], True
        if self.checks >= CAP_CHECKS:
            self._cap("checks-1200")
            return None, False
        self.checks += 1
        ok, per, dcase, feq = INV.d_admit(p, q, Mt)
        r = {"kind": "d", "per_reader_admitted": ok, "readers": per,
             "d_case": dcase, "f_box_equal": feq}
        self.check_cache[key] = r
        return r, False

    # ---------------- state bookkeeping + meet test -------------------
    def add_state(self, side, parent_serial, q, cls, name, rec, level):
        qs = mod.ser(q)
        if qs in self.states[side]:
            return None
        # the declared cap: ≤ 40 explored states per level per side.
        # A beyond-cap state is NOT explored (no record, no canon, no
        # meet test) — the certificate's scope is the capped state set;
        # the admission census (per_class) still counts every candidate.
        if len(self.levels[side][level]) >= CAP_STATES:
            self._cap(f"states-40-{side}-L{level}")
            self.admitted_beyond_state_cap += 1
            return None
        parent = self.states[side][parent_serial]
        Mp = self.state_M(q)
        E = (str(self.state_M(parent["params"]))
             if parent["E"] is None else
             min(F(parent["E"]), self.state_M(parent["params"])))
        self.states[side][qs] = {
            "level": level, "params": q, "parent": parent_serial,
            "move": {"class": cls, "name": name,
                     "tags": (rec or {}).get("tags")},
            "E": str(E), "M": str(Mp)}
        self.levels[side][level].append(qs)
        self.test_meets(side, qs)
        # attach the deferred GAUGE tag from the canon cache (q was just
        # canon'd by the meet test; the parent is a kept state — both
        # cache hits; no new canon budget spent)
        cq = self.canon(q)
        cp = self.canon(self.states[side][parent_serial]["params"])
        mv = self.states[side][qs]["move"]
        mv["tags"] = dict(mv["tags"] or {})
        mv["tags"]["GAUGE"] = (None if (cq is None or cp is None)
                               else bool(cq[2] == cp[2]))
        return qs

    def test_meets(self, side, qs):
        """Early-exit meet test of the new state against ALL other-side
        states (canon_t byte-comparison of canon serials)."""
        if self.meet is not None:
            return
        cx = self.canon(self.states[side][qs]["params"], self.tier)
        if cx is None:
            return
        xs = cx[2]
        other = "vs" if side == "rep" else "rep"
        for ys in list(self.states[other].keys()):
            cy = self.canon(self.states[other][ys]["params"],
                            self.tier)
            if cy is None:
                continue
            if xs == cy[2]:
                self.meet = {"rep_state": qs if side == "rep" else ys,
                             "vs_state": ys if side == "rep" else qs,
                             "canon_serial": xs,
                             "found_at_check": self.checks}
                return

    # ---------------- candidate generation per (state, anchor) --------
    def gen_and_check(self, side, pserial, anchor_name, anchor):
        p = self.states[side][pserial]["params"]
        Mt = self.state_M(p)
        cands = []
        for n, d, q in INV.cand_delta_t(p, anchor):
            cands.append(("Δ-T", n, q, "joint"))
        um, uskip = INV.cand_delta_t_unitmatch(p, anchor)
        self.skips["Δ-T+i←k"] += uskip
        for n, d, q in um:
            cands.append(("Δ-T+i←k", n, q, "joint"))
        for n, d, q in INV.cand_delta_t_kill(p, anchor, Mt):
            cands.append(("Δ-T+KILL-i", n, q, "joint"))
        for n, d, q in INV.cand_delta_swap(p):
            cands.append(("Δ-SWAP", n, q, "joint"))
        for n, d, q in INV.cand_delta_kt(p, anchor, Mt):
            cands.append(("Δ-KT-j", n, q, "joint"))
        pre_solve = len(INV._SOLVE_CACHE)
        wit, dead, gen, positions, sskip = INV.cand_delta_solve(
            p, anchor, Mt)
        self.solve_runs += len(INV._SOLVE_CACHE) - pre_solve
        self.skips["Δ-SOLVE"] += sskip
        # dead Δ-SOLVE candidates are recorded, never silenced (the
        # per_class census counts only witness candidates that entered
        # the admission loop)
        for d in dead:
            self.solve_deads.append({
                "from": pserial[:24], "position": d["position"],
                "slot_j": d["slot_j"], "omega": d["omega"],
                "status": d["status"]})
        for n, d, q, tag in wit:
            cands.append(("Δ-SOLVE", n, q, "joint"))
        for n, d, q in INV.cand_d_kill(p, Mt):
            cands.append(("D-KILL", n, q, "d"))
        dmt, dskip = INV.cand_d_match(p, anchor)
        self.skips["D-MATCH"] += dskip
        for n, d, q in dmt:
            cands.append(("D-MATCH", n, q, "d"))

        level = self.states[side][pserial]["level"] + 1
        for cls, name, q, kind in cands:
            if self.meet is not None or self.checks >= CAP_CHECKS:
                return
            self.ctx = {"side": side, "from": pserial[:24],
                        "anchor": anchor_name, "cls": cls, "name": name}
            self.per_class[cls]["generated"] += 1
            if kind == "joint":
                r, dedup = self.check_joint(p, q)
                if r is None:
                    return
                if dedup:
                    self.per_class[cls]["generated"] -= 1
                    continue
                if r["admitted"]:
                    self.per_class[cls]["admitted"] += 1
                    self.add_state(side, pserial, q, cls, name, r, level)
                else:
                    self.per_class[cls]["dead"] += 1
                    self.rejected.append({
                        "cls": cls, "name": name, "from": pserial[:40],
                        "witness": r.get("visible_witness")})
            else:
                r, dedup = self.check_d(p, q, Mt)
                if r is None:
                    return
                if dedup:
                    self.per_class[cls]["generated"] -= 1
                    continue
                if r["d_case"]:
                    self.d_cases.append({"cls": cls, "name": name,
                                         "from": pserial[:40],
                                         "readers": r["readers"]})
                    # a d_case is precisely a joint-language candidate:
                    # joint-check it (recorded; counts as its own check)
                    jn, jded = self.check_joint(p, q)
                    if jn is None:
                        return
                    r["joint_on_d_case"] = {
                        "admitted": jn["admitted"],
                        "tags": jn.get("tags")}
                    if jn["admitted"]:
                        self.per_class[cls]["admitted"] += 1
                        self.add_state(side, pserial, q, cls, name, jn,
                                       level)
                        continue
                if r["per_reader_admitted"]:
                    self.per_class[cls]["admitted"] += 1
                    # uniform two-engine verification for every state
                    # that can enter a chain (L3 requirement)
                    jn, jded = self.check_joint(p, q)
                    if jn is None:
                        return
                    r["joint_check"] = {
                        "admitted": jn["admitted"],
                        "tags": jn.get("tags")}
                    if jn["admitted"]:
                        self.add_state(side, pserial, q, cls, name, jn,
                                       level)
                    else:
                        raise RuntimeError(
                            "F3: per-reader-ADMITTED move FAILED the "
                            f"joint two-engine check ({cls} {name}) — "
                            f"engine disagreement, abort")
                else:
                    self.per_class[cls]["dead"] += 1
                    witn = None
                    for j in ("0", "1"):
                        rr = r["readers"].get(j, {})
                        if rr.get("witness"):
                            witn = rr["witness"]
                            break
                    self.rejected.append({
                        "cls": cls, "name": name, "from": pserial[:40],
                        "witness": witn})

    # ---------------- the tier ----------------------------------------
    def run(self):
        # level-0 meet test (raw and canon sources both sides — the
        # λ136-recorded canon inequality re-derived per tier)
        for side in ("rep", "vs"):
            for s in list(self.levels[side][0]):
                self.test_meets(side, s)
        # level 1: sources × anchors (declared order)
        for side in ("rep", "vs"):
            for src in list(self.levels[side][0]):
                for aname, anchor in self.anchors(side):
                    if self.meet is not None or self.checks >= CAP_CHECKS:
                        break
                    self.gen_and_check(side, src, aname, anchor)
        rec = self._tier_record(1)
        if self.meet is None and self.checks < CAP_CHECKS:
            # level 2: round-robin over the sides' level-1 state lists
            k = 0
            while (self.meet is None and self.checks < CAP_CHECKS
                   and k < max(len(self.levels["rep"][1]),
                               len(self.levels["vs"][1]))):
                progressed = False
                for side in ("rep", "vs"):
                    if k < len(self.levels[side][1]):
                        progressed = True
                        if (self.meet is not None
                                or self.checks >= CAP_CHECKS):
                            break
                        src = self.levels[side][1][k]
                        for aname, anchor in self.anchors(side):
                            if (self.meet is not None
                                    or self.checks >= CAP_CHECKS):
                                break
                            self.gen_and_check(side, src, aname, anchor)
                if not progressed:
                    break
                k += 1
        rec = self._tier_record(2)
        if self.meet is not None:
            rec["meet_verification_L3"] = self.verify_meet()
        else:
            rec["obstruction_L3"] = self.obstruction_record()
        rec["elapsed_seconds"] = round(time.time() - self.t0, 3)
        return rec

    # ---------------- records -----------------------------------------
    def _chain_of(self, side, serial):
        chain = []
        s = serial
        while self.states[side][s]["parent"] is not None:
            info = self.states[side][s]
            chain.append({"to": s[:40], **info["move"]})
            s = info["parent"]
        chain.reverse()
        return chain

    def _tier_record(self, phase):
        states_compact = {
            side: {lev: [s[:40] for s in self.levels[side][lev]]
                   for lev in (0, 1, 2)}
            for side in ("rep", "vs")}
        return {
            "tier": self.tier, "phase_after": f"L{phase}",
            "counters": {
                "admission_checks": self.checks,
                "canon_calls_distinct": self.canon_calls,
                "canon_invocations_total": self.canon_invocations,
                "solve_runs": self.solve_runs,
                "d_cases": len(self.d_cases),
                "skips": dict(self.skips)},
            "caps": self.caps,
            "checks_budget_exhausted": self.checks >= CAP_CHECKS,
            "admitted_beyond_state_cap": self.admitted_beyond_state_cap,
            "solve_dead_statuses": {
                s: sum(1 for d in self.solve_deads
                       if d["status"] == s)
                for s in sorted(set(d["status"]
                                    for d in self.solve_deads))},
            "solve_deads_total": len(self.solve_deads),
            "solve_deads": self.solve_deads[:400],
            "per_class": self.per_class,
            "states": states_compact,
            "n_states": {side: {lev: len(self.levels[side][lev])
                                for lev in (0, 1, 2)}
                         for side in ("rep", "vs")},
            "meet": self.meet,
            "rejected_sample": self.rejected[:60],
            "rejected_total": len(self.rejected),
        }

    def verify_meet(self):
        """L3 (§4.6): the chain verified E1 (grids 17+33) + E2
        (machinery grid 17) + E3 (exact arrangement) per step, 0
        disagreements; canon states byte-compared; the C-Δ certificates
        re-checked at the forward before-states (the inv: lesson)."""
        out = {"note": "stepwise two-engine verification per chain step"}
        chains = {}
        for side, st in (("rep", self.meet["rep_state"]),
                         ("vs", self.meet["vs_state"])):
            steps = []
            s = st
            while self.states[side][s]["parent"] is not None:
                parent = self.states[side][s]["parent"]
                p = self.states[side][parent]["params"]
                q = self.states[side][s]["params"]
                Mt = self.state_M(p)
                fc = mod.two_engine_fcheck(p, q, Mt)
                adm = CD.cdelta_admit(p, q, self.tier, canon_fn=self.canon)
                steps.append({
                    "from": parent[:40], "to": s[:40],
                    "move": self.states[side][s]["move"],
                    "box_M": str(Mt),
                    "two_engine": fc, "readmission": {
                        "admitted": adm["admitted"],
                        "tags": adm.get("tags")}})
                s = parent
            chains[side] = list(reversed(steps))
        out["chains"] = chains
        out["canon_byte_compare"] = {
            "rep_canon_serial": self.meet["canon_serial"],
            "vs_canon_serial": self.meet["canon_serial"],
            "byte_equal": True}
        ok = all(st["two_engine"]["ok"] and st["readmission"]["admitted"]
                 for side in chains for st in chains[side])
        out["all_steps_two_engine_clean_and_re_admitted"] = bool(ok)
        return out

    def obstruction_record(self):
        """L3 (§4.6) obstruction certificate."""
        ob = {}
        # the equality-box scan re-derivation (the λ136 scan set)
        scan = {}
        for M in (2, 3, F(13, 4), F(7, 2), 4, F(9, 2), 6):
            ok, nv = mod.e3_equal_box(mod.p_rep, mod.p_vs, M)
            scan[str(M)] = {"f_equal": bool(ok), "n_vertices": nv}
        ob["equality_box_scan"] = scan
        ob["equal_boxes"] = sorted(m for m in scan
                                   if scan[m]["f_equal"])
        if self.tier in ("C", "4"):
            # the structural argument: a meet at this tier forces
            # f_rep ≡ f_vs on [min(M_x, M_y, E_x, E_y)]² (chain moves
            # preserve f on the pre-move declared box; canon_t preserves
            # f on the input's certified box) — contradicting the
            # equality box EXACTLY [−3,3]² whenever that min exceeds 3.
            # Machine-checked over every explored pair below; pairs whose
            # min ≤ 3 are NOT structurally excluded — they are covered
            # by the search record itself (scope = the capped state set,
            # caps loud).  The small-box states are listed, never
            # silenced.
            mins = []
            small_states = {}
            for side in ("rep", "vs"):
                for s, info in self.states[side].items():
                    Ex = (F(info["E"]) if info["E"] is not None
                          else F(10 ** 9))
                    if min(F(info["M"]), Ex) <= 3:
                        small_states[f"{side}:{s[:24]}"] = {
                            "M": info["M"], "E": info["E"]}
            n_excluded = n_open = 0
            worst = None
            for rs, rx in self.states["rep"].items():
                Ex = F(rx["E"]) if rx["E"] is not None else F(10 ** 9)
                for ys, yx in self.states["vs"].items():
                    Ey = (F(yx["E"]) if yx["E"] is not None
                          else F(10 ** 9))
                    m = min(F(rx["M"]), F(yx["M"]), Ex, Ey)
                    mins.append(m)
                    if m > 3:
                        n_excluded += 1
                    else:
                        n_open += 1
                        if worst is None or m < worst[0]:
                            worst = (m, f"rep:{rs[:20]}", f"vs:{ys[:20]}")
            ob["structural"] = {
                "argument": "meet ⟹ f_rep ≡ f_vs on "
                            "[min(Mx,My,Ex,Ey)]² via canon/chain "
                            "f-preservation on the declared boxes",
                "n_explored_pairs": len(mins),
                "n_pairs_structurally_excluded_min>3": n_excluded,
                "n_pairs_not_structurally_excluded": n_open,
                "worst_not_excluded_pair": (
                    {"min": str(worst[0]), "rep": worst[1],
                     "vs": worst[2]} if worst else None),
                "small_box_states_min_M_or_E_le_3": small_states,
                "equality_box_max": "3",
                "obstruction_EXACT_for_excluded_pairs": bool(
                    n_excluded > 0 and n_open == 0),
                "verdict": ("no meet among the explored (capped) "
                            "states — search record; the structural "
                            "argument additionally excludes every "
                            "explored pair"
                            + ("" if n_open == 0 else
                               " EXCEPT the small-box pairs listed "
                               "(covered by the search record, scope "
                               "capped, caps loud)"))}
        else:
            ob["structural"] = {
                "note": "tier 2: f_rep ≡ f_vs on [−2,2]² holds (21-vertex "
                        "E3), no structural impossibility — the search "
                        "record is the certificate (exhaustive within "
                        "the declared §4.4 scope and caps)"}
            # decoupled-invariant analysis: chains all-DECOUPLED/D vs
            # containing a GENUINE joint move (the measured boundary)
            dec, gen = [], []
            for side in ("rep", "vs"):
                for lev in (1, 2):
                    for s in self.levels[side][lev]:
                        ch = self._chain_of(side, s)
                        # slot-content-changing step := a GENUINE-tagged
                        # move (Δ₀ ≢ 0: the labeled slot-contribution
                        # pair changed); DECOUPLED C-Δ moves and D-moves
                        # preserve it per admission
                        genuine = any(
                            (st.get("tags") or {}).get("GENUINE")
                            for st in ch)
                        (gen if genuine else dec).append(
                            f"{side}-L{lev}:{s[:24]}")
            ob["decoupled_invariant"] = {
                "statement": "the labeled slot-contribution pair is "
                             "invariant under every decoupled chain "
                             "(D-moves preserve each outw-live g_j by "
                             "admission; DECOUPLED C-Δ moves have "
                             "Δ_j ≡ 0 per slot); GENUINE C-Δ moves "
                             "break it — the measured boundary of what "
                             "per-reader admission reaches vs what the "
                             "joint language reached",
                "states_reached_by_potentially_decoupled_only": dec,
                "states_whose_chain_contains_a_joint_class_move": gen}
        ob["open_edges"] = [
            "the M-family's Θ_j per-reader solver NOT re-implemented "
            "this lane (the λ128 M-bridge is the frozen record: tier 2 "
            "202 candidates / 200 checks CAPPED / 56 admitted / no "
            "meet; C/4: 65 candidates, 0 D-admitted; its 2 capped "
            "candidates stay its own recorded open edge)",
            "M-from-C-Δ-reached-states and C-Δ-from-M-reached-states "
            "compositions are OPEN EDGES of this probe's scope",
            "the R-family's wall_betas candidate formula not "
            "re-implemented (λ117/λ128 R-bridge coverage is the frozen "
            "record); the Δ-SOLVE bias positions carry the R-flavor "
            "into the joint language",
            "two-reader live SPLIT compensations (both readers live "
            "post-move) are beyond the declared SOLVE shape "
            "(single-reader consolidation only)",
            "depth > 2 per side excluded",
            "the λ136-recorded uncapped-decoupled-chain question stands "
            "untouched",
            "search bounded by the declared caps (§4.4): any cap hit is "
            "recorded in caps, never silenced"]
        ob["d_caveat"] = ("the (D)-caveat convention of the "
                          "λ117/λ123/λ128 lineage applies to every "
                          "non-connection verdict: decoupled admission "
                          "REJECTS cross-reader cancellations that "
                          "preserve f; this probe's d_cases are recorded "
                          "above and joint-checked")
        return ob


def main():
    tiers = sys.argv[1:] or ["C", "4", "2"]
    for tier in tiers:
        run = TierRun(tier)
        rec = run.run()
        RES.setdefault("step7_l2_meet_search", {})[tier] = rec
        MW.dump()
        counters = rec["counters"]
        n_states = rec["n_states"]
        caps = [c["cap"] for c in rec["caps"]]
        print(f"[bridge] TIER {tier}: checks="
              f"{counters['admission_checks']}, canon distinct="
              f"{counters['canon_calls_distinct']}, states={n_states}, "
              f"meet={rec['meet']}, caps={caps}, "
              f"elapsed={rec['elapsed_seconds']}s", flush=True)
        per_class = {c: (v["generated"], v["admitted"], v["dead"])
                     for c, v in rec["per_class"].items()}
        print(f"[bridge] TIER {tier} per-class "
              f"(generated, admitted, dead): {per_class}", flush=True)
        ob = rec.get("obstruction_L3") or {}
        if "structural" in ob:
            print(f"[bridge] TIER {tier} structural: "
                  f"{ob['structural']}", flush=True)


if __name__ == "__main__":
    main()
