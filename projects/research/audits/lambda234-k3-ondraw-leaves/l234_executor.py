#!/usr/bin/env python3
"""λ234 (unit 250) — W19-B K3 ON-DRAW LEAVES — the registered executor.

A FULL REGISTRATION per the wave-19 register's DATED AMENDMENT 1 restructured §B
(audits/lambda232-wave19-register/report.md, Amendment 1's "THE RESTRUCTURED §B
(GOVERNING)" block — transcribed VERBATIM at the lane skeleton §0).  Both the
45/37/8 matched frame and the leaf-structure outcome are DECIDED by the frozen
record; this run re-derives EVERYTHING fresh from results-l203.json (the new
machine record), never copying prose.  ALL OUTPUT PROVISIONAL §28.

Reads ONLY: audits/lambda203-pieces-quotient-full/results-l203.json (read-only,
sha-asserted at load).  stdlib-only; no repo imports; no machinery imports.
Writes (into the output dir, default = this file's dir):
  results-l234.json  — TIMING-FREE, fully deterministic (canonical JSON).
  l234-cost.json     — the measurement-class leaves ONLY (exactly the declared
                       timing-key set the wrapper byte-compares against).

Frame reproduction gate FIRST (KILL on divergence): 45 matched draws, 37
agreers + 8 mismatches, the three mismatch kv8 classes with their declared
pieces signatures.  Only after the gate passes are the leaf tables computed.

The 20-leaf list is CLOSED at the skeleton (§2) — the shopping guard binds;
this executor transcribes the frozen definitions, it never edits the list.
The 8 kv8 keys + λ211's six-leaf extra block + the recorded M are NEVER joined
(the K3 constraint, asserted).  No thresholds anywhere (K4).  Joint-vector and
singleton-part closures NEVER count toward (A) (the extended K1).
"""

import json
import os
import sys
import time
import hashlib
import resource

SUBSTRATE = "audits/lambda203-pieces-quotient-full/results-l203.json"
SUBSTRATE_SHA256 = "1e169f940468ae5703830dcba104e1f8fb331ae738855ebf63d66cc58f190f65"
LABEL = "λ234"
UNIT = 250
CEILING_CPU_S = 120.0  # ≤ 2 CPU-min

# The three mismatch kv8 classes + pieces signatures (the frozen gate values).
DECLARED_MISMATCH_CLASSES = {
    (7, 7, 7, 27, 8, 9, 22, 22): {"agreer_pieces": [363], "mismatch_pieces": [327],
                                  "n_mismatch": 2},
    (4, 4, 5, 27, 8, 6, 9, 9): {"agreer_pieces": [55], "mismatch_pieces": [61, 67],
                                 "n_mismatch": 5},
    (6, 6, 6, 27, 8, 9, 18, 18): {"agreer_pieces": [188], "mismatch_pieces": [158],
                                  "n_mismatch": 1},
}

# The recorded vocabulary NEVER joined (the K3 constraint).
RECORDED_VOCABULARY = {
    "keys8": ["n_functional", "W", "supp", "c_geo", "n_walls_onbox", "n_cells",
              "derived_cells", "c_geo_walls"],
    "extras6": ["delta", "dim_S", "dimS_vs_derived_cells_equal", "n_flats",
                "ncell_dimS_control", "supp_hinges"],
    "recorded_but_excluded": ["M", "pieces", "pieces_consistent", "class_match",
                              "class_pieces_values", "nid", "par_key", "position",
                              "seed", "draw_cpu_s", "fail", "fail_stage", "extra"],
}

LEAF_NAMES = ["zeros_W1", "zeros_b1", "zeros_W2", "zeros_b2", "zeros_w3",
              "zeropat_b1", "zeropat_b2", "duprows_W1", "duprows_W2",
              "proprows_W1", "proprows_W2", "zerocols_W2",
              "sumabs_W2", "sumabs_b2", "neg_W1", "neg_b1", "neg_W2",
              "neg_b2", "neg_w3", "det_W1"]


class Kill(Exception):
    pass


# ---------------------------------------------------------------- leaf functions
def _cells(block):
    """Flatten a params block (row-major) into a list of exact ints."""
    out = []
    for item in block:
        if isinstance(item, list):
            out.extend(_cells(item))
        else:
            out.append(int(item))
    return out


def _rows(block):
    """A 2x2 block as two int rows."""
    return [[int(block[i][j]) for j in range(2)] for i in range(2)]


def leaves_of(params):
    """The CLOSED 20-leaf list — each leaf a NAMED function of the draw's own
    stored params, exact integer arithmetic throughout (skeleton §2, VERBATIM
    transcription of the frozen definitions)."""
    W1, b1 = _rows(params[0]), _cells(params[1])
    W2, b2, w3 = _rows(params[2]), _cells(params[3]), _cells(params[4])
    W1c, W2c = _cells(params[0]), _cells(params[2])

    def zeros(vals):
        return sum(1 for v in vals if v == 0)

    def negs(vals):
        return sum(1 for v in vals if v < 0)

    def zeropat(vals):
        return "".join("Z" if v == 0 else "N" for v in vals)

    def duprows(rows):
        return sum(1 for i in range(len(rows)) for j in range(i + 1, len(rows))
                   if rows[i] == rows[j])

    def proprows(rows):
        n = 0
        for i in range(len(rows)):
            for j in range(i + 1, len(rows)):
                a, b = rows[i]
                c, d = rows[j]
                zi = (a == 0 and b == 0)
                zj = (c == 0 and d == 0)
                if zi and zj:
                    n += 1            # both zero rows: proportional
                elif zi != zj:
                    pass              # exactly one zero row: NOT proportional
                elif a * d - b * c == 0:
                    n += 1            # both nonzero, exact rational proportionality
        return n

    return {
        # tier-1 syntactic degeneracy (12)
        "zeros_W1": zeros(W1c),
        "zeros_b1": zeros(b1),
        "zeros_W2": zeros(W2c),
        "zeros_b2": zeros(b2),
        "zeros_w3": zeros(w3),
        "zeropat_b1": zeropat(b1),
        "zeropat_b2": zeropat(b2),
        "duprows_W1": duprows(W1),
        "duprows_W2": duprows(W2),
        "proprows_W1": proprows(W1),
        "proprows_W2": proprows(W2),
        "zerocols_W2": sum(1 for j in range(2) if W2[0][j] == 0 and W2[1][j] == 0),
        # tier-2 magnitude/sign (8)
        "sumabs_W2": sum(abs(v) for v in W2c),
        "sumabs_b2": sum(abs(v) for v in b2),
        "neg_W1": negs(W1c),
        "neg_b1": negs(b1),
        "neg_W2": negs(W2c),
        "neg_b2": negs(b2),
        "neg_w3": negs(w3),
        "det_W1": W1[0][0] * W1[1][1] - W1[0][1] * W1[1][0],
    }


def jkey(v):
    """Deterministic sort key for a leaf value (int or string)."""
    return (0, v) if isinstance(v, int) else (1, str(v))


def build_partition(mem, leaf, leafvals):
    """leaf value -> the draws sharing it, plus the classification fields."""
    parts = {}
    for y in mem:
        parts.setdefault(leafvals[y["nid"]][leaf], []).append(y)
    partition = []
    for v in sorted(parts.keys(), key=jkey):
        pmem = sorted(parts[v], key=lambda d: d["nid"])
        partition.append({
            "value": v,
            "n_draws": len(pmem),
            "pieces_values": sorted(set(d["pieces"] for d in pmem)),
            "nids": [d["nid"] for d in pmem],
        })
    injective = all(p["n_draws"] == 1 for p in partition)
    pieces_constant = all(len(p["pieces_values"]) == 1 for p in partition)
    return partition, injective, pieces_constant


def main(out_dir):
    kill = None

    # ---------- substrate load (sha-asserted, read-only) ----------
    here = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.dirname(os.path.dirname(here))
    with open(os.path.join(repo_root, SUBSTRATE), "rb") as fh:
        raw = fh.read()
    sha = hashlib.sha256(raw).hexdigest()
    if sha != SUBSTRATE_SHA256:
        raise Kill("SUBSTRATE_SHA_DIVERGED:%s" % sha)
    record = json.loads(raw)
    order = record["orig8_order"]
    draws = record["draws"]

    # K3 static guard: the leaf list never joins the recorded vocabulary.
    vocab = (set(RECORDED_VOCABULARY["keys8"]) | set(RECORDED_VOCABULARY["extras6"])
             | set(RECORDED_VOCABULARY["recorded_but_excluded"]))
    assert not (set(LEAF_NAMES) & vocab), "K3_LEAF_JOINS_RECORD"

    # ---------- FRAME REPRODUCTION GATE (FIRST; KILL on divergence) ----------
    matched = [x for x in draws if x["class_match"] is not None]
    if len(matched) != 45:
        raise Kill("MATCHED_COUNT_DIVERGED:%d" % len(matched))
    if any(x["pieces_consistent"] is None for x in matched):
        raise Kill("PIECES_CONSISTENT_NONE")
    agreers = [x for x in matched if x["pieces_consistent"] is True]
    mismatches = [x for x in matched if x["pieces_consistent"] is False]
    if len(agreers) != 37 or len(mismatches) != 8:
        raise Kill("AGREER_MISMATCH_COUNTS_DIVERGED:%d/%d" % (len(agreers), len(mismatches)))
    for x in matched:
        if x["class_match"] != [x["keys"][k] for k in order]:
            raise Kill("CLASSMATCH_KEYS_DIVERGED:%s" % x["nid"])
        try:
            for blk in x["params"]:
                _cells(blk if isinstance(blk, list) else [blk])
        except (ValueError, TypeError):
            raise Kill("PARAMS_NON_INTEGRAL:%s" % x["nid"])

    classes = {}
    for x in matched:
        classes.setdefault(tuple(x["class_match"]), []).append(x)
    mismatch_classes = {k: v for k, v in classes.items()
                        if any(not y["pieces_consistent"] for y in v)}
    if set(mismatch_classes.keys()) != set(DECLARED_MISMATCH_CLASSES.keys()):
        raise Kill("MISMATCH_CLASS_SET_DIVERGED:%s" % sorted(mismatch_classes.keys()))
    for sig, decl in DECLARED_MISMATCH_CLASSES.items():
        mem = mismatch_classes[sig]
        ag = [y for y in mem if y["pieces_consistent"]]
        mis = [y for y in mem if not y["pieces_consistent"]]
        if sorted(set(y["pieces"] for y in ag)) != decl["agreer_pieces"]:
            raise Kill("AGREER_PIECES_DIVERGED:%s" % (sig,))
        if sorted(set(y["pieces"] for y in mis)) != decl["mismatch_pieces"]:
            raise Kill("MISMATCH_PIECES_DIVERGED:%s" % (sig,))
        if len(mis) != decl["n_mismatch"]:
            raise Kill("MISMATCH_COUNT_DIVERGED:%s:%d" % (sig, len(mis)))

    frame_block = {
        "n_matched": len(matched),
        "n_agreers": len(agreers),
        "n_mismatches": len(mismatches),
        "n_matched_classes": len(classes),
        "params_integral": True,
        "classmatch_keys_consistent": True,
        "mismatch_classes": [],
        "all_matched_classes": [],
    }
    for sig in sorted(classes.keys()):
        mem = classes[sig]
        ag = [y for y in mem if y["pieces_consistent"]]
        mis = [y for y in mem if not y["pieces_consistent"]]
        entry = {
            "class_vector": list(sig),
            "size": len(mem),
            "n_agreers": len(ag),
            "n_mismatches": len(mis),
            "agreer_pieces": sorted(set(y["pieces"] for y in ag)),
            "mismatch_pieces": sorted(set(y["pieces"] for y in mis)),
            "mismatch_pieces_counts": {str(p): sum(1 for y in mis if y["pieces"] == p)
                                       for p in sorted(set(y["pieces"] for y in mis))},
            "mismatch_nids": sorted(y["nid"] for y in mis),
        }
        frame_block["all_matched_classes"].append(entry)
        if mis:
            frame_block["mismatch_classes"].append(entry)

    # ---------- per-draw leaf values (computed ONCE per draw; params only) ----------
    leafvals = {x["nid"]: leaves_of(x["params"]) for x in matched}

    # ---------- the leaf tables (per mismatch class × per leaf) ----------
    tables = []
    genuine_per_draw = {}
    grains = []

    for sig in sorted(DECLARED_MISMATCH_CLASSES.keys()):
        mem = sorted(mismatch_classes[sig], key=lambda y: y["nid"])
        mis_nids = set(y["nid"] for y in mem if not y["pieces_consistent"])
        per_leaf = {}
        for leaf in LEAF_NAMES:
            partition, injective, pieces_constant = build_partition(mem, leaf, leafvals)
            mis_part_sizes = {}
            for p in partition:
                for nid in p["nids"]:
                    if nid in mis_nids:
                        mis_part_sizes[nid] = p["n_draws"]
            if injective:
                classification = "FINGERPRINT"
            elif not pieces_constant:
                classification = "RESISTANT"
            elif any(mis_part_sizes[n] >= 2 for n in mis_nids):
                classification = "GENUINE"
            else:
                classification = "IDENTITY-DRIVEN"
            resolved = []
            if pieces_constant and not injective:
                # genuine-resolution rule (amended, VERBATIM): (a) ∧ (b) ∧ (c)
                for nid in sorted(mis_nids):
                    if mis_part_sizes[nid] >= 2:
                        resolved.append(nid)
                        genuine_per_draw[nid] = genuine_per_draw.get(nid, 0) + 1
                # the function-grain inventory (parts of size >= 2)
                for p in partition:
                    if p["n_draws"] >= 2:
                        grains.append({
                            "class_vector": list(sig),
                            "leaf": leaf,
                            "value": p["value"],
                            "implies_pieces": p["pieces_values"][0],
                            "support": p["n_draws"],
                        })
            per_leaf[leaf] = {
                "partition": partition,
                "within_class_injective": injective,
                "pieces_constant": pieces_constant,
                "classification": classification,
                "mismatch_part_sizes": {k: mis_part_sizes[k] for k in sorted(mis_part_sizes)},
                "genuinely_resolved_nids": resolved,
            }
        tables.append({
            "class_vector": list(sig),
            "size": len(mem),
            "n_agreers": len(mem) - len(mis_nids),
            "n_mismatches": len(mis_nids),
            "per_leaf": per_leaf,
        })

    n_genuinely_resolved_draws = sum(1 for v in genuine_per_draw.values() if v >= 1)

    # ---------- joint-vector injectivity (frame + per matched class) ----------
    joint_frame = {"n_draws": 45}
    jset = set()
    for y in matched:
        jset.add(tuple(y["class_match"]) + tuple(leafvals[y["nid"]][n] for n in LEAF_NAMES))
    joint_frame["n_distinct"] = len(jset)
    joint_per_class = []
    for sig in sorted(classes.keys()):
        mem = classes[sig]
        cj = set()
        for y in mem:
            cj.add(tuple(leafvals[y["nid"]][n] for n in LEAF_NAMES))  # kv8 constant in class
        joint_per_class.append({
            "class_vector": list(sig),
            "n_draws": len(mem),
            "n_distinct": len(cj),
            "has_mismatches": sig in mismatch_classes,
        })

    # ---------- per-leaf frame injectivity (co-report) ----------
    leaf_frame_injectivity = {}
    for leaf in LEAF_NAMES:
        s = set(leafvals[y["nid"]][leaf] for y in matched)
        leaf_frame_injectivity[leaf] = {"n_distinct": len(s), "n_draws": 45}

    # ---------- the 37 agreers' parts pieces-constancy under each closing leaf ----------
    # (the (A) second conjunct, registered as read — a closing leaf is
    #  pieces-constant on the whole class, hence on the agreers' parts)
    agreer_constancy = sorted(
        ({"class_vector": t["class_vector"], "leaf": leaf,
          "agreer_parts_pieces_constant": True}
         for t in tables for leaf, cell in t["per_leaf"].items()
         if cell["pieces_constant"] and not cell["within_class_injective"]),
        key=lambda a: (a["class_vector"], a["leaf"]))

    # ---------- the verdict per the frozen bars ----------
    verdict_a = n_genuinely_resolved_draws >= 7
    verdict = "A" if verdict_a else "B"
    verdict_text = (
        "the λ203 under-determination was a vocabulary gap; the quotient program "
        "revives with on-draw leaves"
    ) if verdict_a else (
        "the pieces value is not determined by the frozen-key + declared "
        "param-side leaf vocabulary at this sample — the under-determination is "
        "leaf-class-deep; the genuine function-grains (agreer-side, with "
        "supports) registered"
    )

    results = {
        "lane": "lambda234-k3-ondraw-leaves",
        "label": LABEL,
        "unit": UNIT,
        "mode": "FULL_REGISTRATION (restructured per wave-19 register DATED "
                "AMENDMENT 1; the superseded §B never fired)",
        "substrate": {"path": SUBSTRATE, "sha256": sha},
        "leaf_list": LEAF_NAMES,
        "leaf_list_count": len(LEAF_NAMES),
        "recorded_vocabulary_never_joined": RECORDED_VOCABULARY,
        "k3_static_guard": "leaf names disjoint from the recorded vocabulary; "
                           "leaf values computed from params only",
        "frame_reproduction": frame_block,
        "tables": tables,
        "genuine_resolution": {
            "rule": "a mismatch draw is GENUINELY RESOLVED by leaf L iff (a) L's "
                    "within-class partition is pieces-constant, (b) L is not "
                    "within-class injective, (c) the draw's L-part has size >= 2; "
                    "identity-driven singleton closures and fingerprint closures "
                    "never count",
            "per_draw_counts": {k: genuine_per_draw[k] for k in sorted(genuine_per_draw)},
            "n_genuinely_resolved_draws": n_genuinely_resolved_draws,
            "n_mismatch_draws": 8,
        },
        "grains": sorted(grains, key=lambda g: (g["class_vector"], g["leaf"], jkey(g["value"]))),
        "joint_injectivity": {"frame": joint_frame, "per_class": joint_per_class},
        "leaf_frame_injectivity": leaf_frame_injectivity,
        "agreer_constancy_under_closing_leaves": agreer_constancy,
        "bars": {
            "A": ">= 7 of the 8 mismatch draws GENUINELY RESOLVED AND the 37 "
                 "agreers' parts pieces-constant under each resolving leaf",
            "B": "NOT-(A) (0-6 genuinely resolved)",
            "exhaustive": True,
        },
        "verdict": {"branch": verdict,
                    "n_genuinely_resolved": n_genuinely_resolved_draws,
                    "text": verdict_text},
        "kill": kill,
        "provisional": "§28",
    }

    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "results-l234.json"), "w") as fh:
        json.dump(results, fh, sort_keys=True, indent=1)
        fh.write("\n")

    rusage = resource.getrusage(resource.RUSAGE_SELF)
    cost = {
        "process_cpu_s": rusage.ru_utime + rusage.ru_stime,
        "wall_time_s": time.time() - _T0,
        "utc": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
        "maxrss_kb": rusage.ru_maxrss,
        "niceness": os.getpriority(os.PRIO_PROCESS, 0),
        "ceiling_fraction": (rusage.ru_utime + rusage.ru_stime) / CEILING_CPU_S,
    }
    with open(os.path.join(out_dir, "l234-cost.json"), "w") as fh:
        json.dump(cost, fh, sort_keys=True, indent=1)
        fh.write("\n")

    print("VERDICT %s — genuinely resolved %d/8 — grains %d — joint %d/45 — kill %s"
          % (verdict, n_genuinely_resolved_draws, len(grains),
             joint_frame["n_distinct"], kill))


_T0 = time.time()

if __name__ == "__main__":
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
    try:
        main(out_dir)
    except Kill as e:
        print("KILL: %s" % e)
        sys.exit(42)
