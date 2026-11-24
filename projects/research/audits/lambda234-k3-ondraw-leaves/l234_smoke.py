#!/usr/bin/env python3
"""λ234 — the pre-registration smoke battery (charged pre-registration, never
registered; the PRODUCTION-PATH BATTERY LAW honored: the production write path
exercised END-TO-END + negative controls + classifier red/green).

B1  production end-to-end: run the UNMODIFIED executor into an isolated sandbox
    out-dir; parse the production outputs; assert schema + internal consistency
    (partition sums, classification <-> flags, resolution subset, grain rule,
    joint counts, verdict consistency, the cost timing-key set).
B2  determinism: two production runs byte-identical (results-l234.json).
B3  gate negative controls (RED expected):
    (a) a perturbed substrate copy (one draw's pieces flipped, sha re-pinned
        in-process) -> the gate's class-signature arm fires Kill;
    (b) the same perturbed copy with the sha left stale -> the sha arm fires.
B4  classifier red/green on a synthetic 45-draw record (the real 10-class
    structure, hand-crafted params in the 20-draw class): FINGERPRINT (det_W1
    injective), RESISTANT (neg_b2 constant across mixed pieces), IDENTITY-DRIVEN
    (sumabs_W2: agreers shared, all 5 mismatches distinct singletons), GENUINE
    (sumabs_b2: two same-pieces mismatches share a value -> 2 genuinely
    resolved); the grain rule and the verdict arithmetic asserted.
"""

import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
EXECUTOR = os.path.join(HERE, "l234_executor.py")
SUB = os.path.join(REPO, "audits/lambda203-pieces-quotient-full/results-l203.json")

TIMING_KEYS = {"process_cpu_s", "wall_time_s", "utc", "maxrss_kb", "niceness",
               "ceiling_fraction"}
LEAF_COUNT = 20
PASS = 0


def ok(name, cond, detail=""):
    global PASS
    if not cond:
        print("BATTERY FAIL: %s %s" % (name, detail))
        sys.exit(1)
    PASS += 1


def load_module():
    spec = importlib.util.spec_from_file_location("l234_executor", EXECUTOR)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def check_schema_and_consistency(res):
    assert set(res.keys()) >= {
        "lane", "label", "unit", "substrate", "leaf_list", "frame_reproduction",
        "tables", "genuine_resolution", "grains", "joint_injectivity",
        "leaf_frame_injectivity", "verdict", "kill"}
    ok("B1.schema.keys", True)
    ok("B1.leaf_list.count", res["leaf_list_count"] == LEAF_COUNT == len(res["leaf_list"]))
    fr = res["frame_reproduction"]
    ok("B1.frame.45/37/8", (fr["n_matched"], fr["n_agreers"], fr["n_mismatches"]) == (45, 37, 8))
    ok("B1.frame.10classes", fr["n_matched_classes"] == 10 and len(fr["all_matched_classes"]) == 10)
    ok("B1.frame.3mismatchclasses", len(fr["mismatch_classes"]) == 3)
    mis_nids_by_class = {tuple(e["class_vector"]): set(e["mismatch_nids"])
                         for e in fr["mismatch_classes"]}
    for e in fr["mismatch_classes"]:
        ok("B1.frame.piecescountsum",
           sum(e["mismatch_pieces_counts"].values()) == e["n_mismatches"])
    for t in res["tables"]:
        cls_mis = mis_nids_by_class[tuple(t["class_vector"])]
        ok("B1.table.miscount", len(cls_mis) == t["n_mismatches"])
        for leaf, cell in t["per_leaf"].items():
            parts = cell["partition"]
            ok("B1.partition.sums", sum(p["n_draws"] for p in parts) == t["size"],
               "%s/%s" % (t["class_vector"], leaf))
            for p in parts:
                ok("B1.partition.nids", len(p["nids"]) == p["n_draws"])
            inj = all(p["n_draws"] == 1 for p in parts)
            pc = all(len(p["pieces_values"]) == 1 for p in parts)
            ok("B1.flags", cell["within_class_injective"] == inj
               and cell["pieces_constant"] == pc)
            cls = cell["classification"]
            if cls == "FINGERPRINT":
                ok("B1.cls.fingerprint", inj)
            elif cls == "RESISTANT":
                ok("B1.cls.resistant", not pc)
            else:
                ok("B1.cls.closing", pc and not inj and cls in ("IDENTITY-DRIVEN", "GENUINE"))
            ok("B1.resolution.subset", set(cell["genuinely_resolved_nids"]) <= cls_mis,
               "%s/%s" % (t["class_vector"], leaf))
            if cls in ("FINGERPRINT", "RESISTANT"):
                ok("B1.resolution.empty", cell["genuinely_resolved_nids"] == [])
    closing = {("%s|%s" % (tuple(t["class_vector"]), leaf))
               for t in res["tables"] for leaf, cell in t["per_leaf"].items()
               if cell["pieces_constant"] and not cell["within_class_injective"]}
    for g in res["grains"]:
        ok("B1.grain.closing", ("%s|%s" % (tuple(g["class_vector"]), g["leaf"])) in closing)
        ok("B1.grain.support", g["support"] >= 2)
    gr = res["genuine_resolution"]
    ok("B1.verdict.consistent",
       (res["verdict"]["branch"] == "A") == (gr["n_genuinely_resolved_draws"] >= 7))
    ok("B1.joint.frame", res["joint_injectivity"]["frame"]["n_draws"] == 45)


def run_executor(out_dir):
    return subprocess.run([sys.executable, EXECUTOR, out_dir],
                           capture_output=True, text=True)


def main():
    tmp = tempfile.mkdtemp(prefix="l234-smoke-")
    try:
        # ---------------- B1 + B2: production end-to-end, twice ----------------
        d1 = os.path.join(tmp, "run1")
        d2 = os.path.join(tmp, "run2")
        for d in (d1, d2):
            r = run_executor(d)
            ok("B1.exit", r.returncode == 0, r.stdout + r.stderr)
        res1 = json.load(open(os.path.join(d1, "results-l234.json")))
        json.load(open(os.path.join(d2, "results-l234.json")))
        cost = json.load(open(os.path.join(d1, "l234-cost.json")))
        ok("B1.cost.timingkeys", set(cost.keys()) == TIMING_KEYS, str(sorted(cost.keys())))
        check_schema_and_consistency(res1)
        b1 = open(os.path.join(d1, "results-l234.json"), "rb").read()
        b2 = open(os.path.join(d2, "results-l234.json"), "rb").read()
        ok("B2.determinism", b1 == b2)

        # ---------------- B3: gate negative controls (RED expected) ----------------
        record = json.load(open(SUB))
        perturbed = json.loads(json.dumps(record))
        for x in perturbed["draws"]:
            if x["nid"] == "fresh20261123#39":  # a 327 mismatch -> 999
                x["pieces"] = 999
                break
        ppath = os.path.join(tmp, "perturbed-l203.json")
        with open(ppath, "w") as fh:
            json.dump(perturbed, fh)
        psha = hashlib.sha256(open(ppath, "rb").read()).hexdigest()

        mod2 = load_module()
        mod2.SUBSTRATE = os.path.relpath(ppath, REPO)
        try:  # (b) stale sha -> the sha arm
            mod2.main(os.path.join(tmp, "kill_sha"))
            ok("B3.sha.red", False, "no Kill raised")
        except mod2.Kill as e:
            ok("B3.sha.red", str(e).startswith("SUBSTRATE_SHA_DIVERGED"), str(e))

        mod = load_module()  # (a) sha re-pinned, pieces signature diverged
        mod.SUBSTRATE = os.path.relpath(ppath, REPO)
        mod.SUBSTRATE_SHA256 = psha
        try:
            mod.main(os.path.join(tmp, "kill_sig"))
            ok("B3.signature.red", False, "no Kill raised")
        except mod.Kill as e:
            ok("B3.signature.red", "MISMATCH_PIECES_DIVERGED" in str(e)
               or "AGREER_PIECES_DIVERGED" in str(e), str(e))

        # ---------------- B4: classifier red/green on a synthetic record --------
        synth = {
            "orig8_order": ["n_functional", "W", "supp", "c_geo", "n_walls_onbox",
                            "n_cells", "derived_cells", "c_geo_walls"],
            "draws": [],
        }
        plan = [  # (class_vector, n, pieces, consistent)
            ((3, 3, 3, 27, 8, 6, 6, 6), 7, 49, True),
            ((4, 4, 3, 26, 8, 6, 9, 9), 4, 67, True),
            ((4, 4, 5, 20, 7, 6, 9, 9), 1, 55, True),
            ((4, 4, 5, 27, 8, 6, 9, 9), 15, 55, True),
            ((4, 4, 5, 27, 8, 6, 9, 9), 3, 61, False),
            ((4, 4, 5, 27, 8, 6, 9, 9), 2, 67, False),
            ((5, 5, 7, 16, 6, 7, 12, 12), 1, 158, True),
            ((6, 6, 6, 25, 8, 8, 18, 18), 1, 194, True),
            ((6, 6, 6, 26, 8, 8, 18, 18), 1, 194, True),
            ((6, 6, 6, 27, 8, 9, 18, 18), 2, 188, True),
            ((6, 6, 6, 27, 8, 9, 18, 18), 1, 158, False),
            ((7, 7, 7, 27, 8, 9, 22, 22), 4, 363, True),
            ((7, 7, 7, 27, 8, 9, 22, 22), 2, 327, False),
            ((7, 7, 8, 26, 8, 9, 22, 22), 1, 363, True),
        ]
        nid_counter = [0]

        def mkdraw(sig, pieces, consistent, params):
            nid_counter[0] += 1
            return {"nid": "synth#%d" % nid_counter[0], "class_match": list(sig),
                    "keys": dict(zip(synth["orig8_order"], sig)), "params": params,
                    "pieces": pieces, "pieces_consistent": consistent}

        def p(W1, b1, W2, b2, w3):
            return [[[str(x) for x in W1[0]], [str(x) for x in W1[1]]],
                    [str(x) for x in b1],
                    [[str(x) for x in W2[0]], [str(x) for x in W2[1]]],
                    [str(x) for x in b2], [str(x) for x in w3]]

        Z = p([[0, 0], [0, 0]], [0, 0], [[0, 0], [0, 0]], [0, 0], [0, 0])
        for sig, n, pieces, cons in plan:
            for _ in range(n):
                synth["draws"].append(mkdraw(sig, pieces, cons, Z))

        dw = synth["draws"]
        big = [d for d in dw if d["class_match"] == [4, 4, 5, 27, 8, 6, 9, 9]]
        ok("B4.bigclass", len(big) == 20)
        ag = [d for d in big if d["pieces_consistent"]]
        m61 = [d for d in big if not d["pieces_consistent"] and d["pieces"] == 61]
        m67 = [d for d in big if not d["pieces_consistent"] and d["pieces"] == 67]
        ok("B4.bigclass.split", (len(ag), len(m61), len(m67)) == (15, 3, 2))

        for i, d in enumerate(big):
            det = 101 + i                       # det_W1 injective -> FINGERPRINT
            W1 = [[det, 0], [0, 1]]
            if d["pieces_consistent"]:
                sW2 = 500                       # agreers share -> size-15 part
            else:
                sW2 = 1000 + i                  # 5 distinct mismatch singletons
            if d in m61[:2]:
                sb2 = 77                        # a same-pieces mismatch PAIR -> GENUINE
            elif d in m61[2:]:
                sb2 = 88
            elif d in m67:
                sb2 = 99 + i
            else:
                sb2 = 55
            W2 = [[sW2, 0], [0, 0]]             # sumabs_W2 == sW2 exactly
            # b2 = [-sb2, 0]: sumabs_b2 == sb2 (the designed partition) AND
            # neg_b2 == 1 on every draw (the RESISTANT control leaf)
            d["params"] = p(W1, [0, 0], W2, [-sb2, 0], [0, 0])

        spath = os.path.join(tmp, "synth-l203.json")
        with open(spath, "w") as fh:
            json.dump(synth, fh)
        ssha = hashlib.sha256(open(spath, "rb").read()).hexdigest()
        mod3 = load_module()
        mod3.SUBSTRATE = os.path.relpath(spath, REPO)
        mod3.SUBSTRATE_SHA256 = ssha
        sdir = os.path.join(tmp, "synth-out")
        mod3.main(sdir)
        sres = json.load(open(os.path.join(sdir, "results-l234.json")))
        st = [t for t in sres["tables"] if t["class_vector"] == [4, 4, 5, 27, 8, 6, 9, 9]][0]
        ok("B4.fingerprint", st["per_leaf"]["det_W1"]["classification"] == "FINGERPRINT")
        ok("B4.resistant", st["per_leaf"]["neg_b2"]["classification"] == "RESISTANT")
        ok("B4.identitydriven", st["per_leaf"]["sumabs_W2"]["classification"] == "IDENTITY-DRIVEN")
        ok("B4.genuine", st["per_leaf"]["sumabs_b2"]["classification"] == "GENUINE")
        ok("B4.genuine.nids",
           sorted(st["per_leaf"]["sumabs_b2"]["genuinely_resolved_nids"])
           == sorted(d["nid"] for d in m61[:2]))
        ok("B4.verdict.count", sres["genuine_resolution"]["n_genuinely_resolved_draws"] == 2)
        ok("B4.verdict.branch", sres["verdict"]["branch"] == "B")
        sgrains = [g for g in sres["grains"]
                   if g["class_vector"] == [4, 4, 5, 27, 8, 6, 9, 9] and g["leaf"] == "sumabs_b2"]
        ok("B4.grains", any(g["implies_pieces"] == 61 and g["support"] == 2 for g in sgrains))
        mod4 = load_module()
        mod4.SUBSTRATE = mod3.SUBSTRATE
        mod4.SUBSTRATE_SHA256 = ssha
        sdir2 = os.path.join(tmp, "synth-out2")
        mod4.main(sdir2)
        ok("B4.determinism",
           open(os.path.join(sdir, "results-l234.json"), "rb").read()
           == open(os.path.join(sdir2, "results-l234.json"), "rb").read())

        print("SMOKE BATTERY ALL GREEN: %d checks" % PASS)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
