#!/usr/bin/env python3
"""λ211 (unit 227) — W16-C REFINED-QUOTIENT: THE RECORDED-VOCABULARY
EXHAUSTION REGISTRATION — registered executor.

Pure ARTIFACT READ of the frozen λ203 record (the λ183 no-re-run idiom:
NO machinery import at all — stdlib json/hashlib only; the λ203 pipeline
is NEVER re-run, the record NEVER modified). Executes the wave-16
register DATED AMENDMENT 1 §C registration:

  the 8-key vector + the ENTIRE recorded derived vocabulary (the five
  recorded extras: delta, dim_S, n_flats, ncell_dimS_control,
  supp_hinges) UNDER-DETERMINES the pieces value — the λ203 measured
  extension law SHARPENED from "the 8 keys" to "the 8 keys + all five
  recorded extras".

KILL clauses (frozen at the skeleton §3):
  K1  the 45/8 clause_a reproduction: n_draws_run 665 / n_ok 655 /
      n_matched 45 / n_mismatches 8 + the 8 mismatch events at their
      recorded positions/classes/compiled values — any divergence a KILL.
  K2  the byte-identical-extras reproduction: any recorded extra
      differing between a mismatch draw and its agreers FALSIFIES the
      registration (falsifier declared never silent).

Byte-identity convention (f226537): canonical-JSON string equality
(sort_keys=True) of the five-extras dict — byte-identity against the
sha-pinned artifact, never structural identity, never float tolerance.

Output: results-l211.json (TIMING-FREE schema — no date stamps, no
cpu/wall leaves; the wrapper's timing-class clause VACUOUS BY DESIGN)
+ l211-cost.json (the isolated cost ledger, never merged into the
record). Output directory: this file's own directory by default, or
argv[1] (the wrapper's isolated rerun directory).

Prereg: audits/lambda211-refined-quotient/report.md @ 7e12677
(blob 1b2bbdd733fc1db93a05ecbc85bc668bc1c6d800).
"""

import hashlib
import json
import os
import resource
import sys
import time

# ---------------------------------------------------------------- pins
_WALL_T0 = time.perf_counter()
ARTIFACT_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "..", "lambda203-pieces-quotient-full", "results-l203.json",
)
ARTIFACT_SHA256 = (
    "1e169f940468ae5703830dcba104e1f8fb331ae738855ebf63d66cc58f190f65"
)
PREREG_COMMIT = "7e12677"
PREREG_REPORT_BLOB = "1b2bbdd733fc1db93a05ecbc85bc668bc1c6d800"
LANE = "lambda211-refined-quotient"
UNIT = 227

EXTRA_KEYS = ["delta", "dim_S", "n_flats", "ncell_dimS_control", "supp_hinges"]
SIXTH_LEAF = "dimS_vs_derived_cells_equal"
CEILING_CPU_S = 300.0  # ≤ 5 CPU-min, frozen at the skeleton §4

# K1 pins (frozen at the skeleton §3, from the first-hand A6 read)
K1_PINS = {
    "n_draws_run": 665, "n_ok": 655, "n_matched": 45, "n_mismatches": 8,
}
K1_MISMATCH_EVENTS = [
    {"position": 39,  "class": [7, 7, 7, 27, 8, 9, 22, 22], "compiled": 327},
    {"position": 573, "class": [7, 7, 7, 27, 8, 9, 22, 22], "compiled": 327},
    {"position": 66,  "class": [4, 4, 5, 27, 8, 6, 9, 9],  "compiled": 61},
    {"position": 268, "class": [4, 4, 5, 27, 8, 6, 9, 9],  "compiled": 61},
    {"position": 460, "class": [4, 4, 5, 27, 8, 6, 9, 9],  "compiled": 61},
    {"position": 502, "class": [4, 4, 5, 27, 8, 6, 9, 9],  "compiled": 67},
    {"position": 550, "class": [4, 4, 5, 27, 8, 6, 9, 9],  "compiled": 67},
    {"position": 400, "class": [6, 6, 6, 27, 8, 9, 18, 18], "compiled": 158},
]
# The registered evidence datum (skeleton §3): the THREE-values class.
THREE_VALUES_CLASS = [4, 4, 5, 27, 8, 6, 9, 9]
THREE_VALUES = [55, 61, 67]

# The sharpened law, VERBATIM from the governing text (never shopped).
SHARPENED_LAW = (
    "the 8-key vector + the ENTIRE recorded derived vocabulary (the five "
    "recorded extras: delta, dim_S, n_flats, ncell_dimS_control, "
    "supp_hinges) UNDER-DETERMINES the pieces value"
)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def extras_profile(draw):
    """Canonical-JSON serialization of the five recorded extras (f226537:
    byte-identity = string equality of this serialization)."""
    return json.dumps(
        {k: draw["extra"][k] for k in EXTRA_KEYS}, sort_keys=True
    )


def main():
    out_dir = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 \
        else os.path.dirname(os.path.abspath(__file__))
    os.makedirs(out_dir, exist_ok=True)
    t0 = time.process_time()

    # ---- artifact pin -------------------------------------------------
    artifact_sha = sha256_file(ARTIFACT_PATH)
    assert artifact_sha == ARTIFACT_SHA256, (
        "ARTIFACT SHA KILL: results-l203.json diverges from the pinned "
        f"sha (measured {artifact_sha})"
    )
    with open(ARTIFACT_PATH, "r") as f:
        rec = json.load(f)
    draws = rec["draws"]

    # ---- K1: the 45/8 clause_a reproduction ----------------------------
    ok_draws = [d for d in draws if d.get("status") == "ok"]
    matched = [d for d in draws if d.get("class_match")]
    mismatch = [d for d in matched if d.get("pieces_consistent") is not True]
    recomputed = {
        "n_draws_run": len(draws),
        "n_ok": len(ok_draws),
        "n_matched": len(matched),
        "n_mismatches": len(mismatch),
    }
    clause_a = rec["bars"]["clause_a"]
    record_vals = {
        "n_draws_run": clause_a["n_draws_run"],
        "n_ok": clause_a["n_ok"],
        "n_matched": clause_a["n_matched"],
        "n_mismatches": clause_a["n_mismatches"],
    }
    k1_divergences = []
    if recomputed != K1_PINS:
        k1_divergences.append({"kind": "recomputed-vs-skeleton-pins",
                               "recomputed": recomputed})
    if record_vals != K1_PINS:
        k1_divergences.append({"kind": "record-bars-vs-skeleton-pins",
                               "record": record_vals})
    if recomputed != record_vals:
        k1_divergences.append({"kind": "recomputed-vs-record",
                               "recomputed": recomputed,
                               "record": record_vals})
    # the 8 mismatch events at their recorded positions/classes/values
    events = sorted(
        ({"position": d["position"],
          "class": d["class_match"],
          "compiled": d["pieces"]} for d in mismatch),
        key=lambda e: (e["position"], json.dumps(e["class"])),
    )
    pins_sorted = sorted(
        K1_MISMATCH_EVENTS,
        key=lambda e: (e["position"], json.dumps(e["class"])),
    )
    if events != pins_sorted:
        k1_divergences.append({"kind": "mismatch-events",
                               "recomputed": events, "pins": pins_sorted})
    k1_passed = not k1_divergences

    # ---- schema check: every matched draw carries the five extras ------
    schema_missing = []
    for d in matched:
        missing = [k for k in EXTRA_KEYS if k not in d.get("extra", {})]
        if missing:
            schema_missing.append({"position": d["position"],
                                   "missing": missing})
    assert not schema_missing, f"SCHEMA KILL: extras missing {schema_missing}"

    # ---- the frozen class values, re-pinned from the record's own digest
    digest = rec["frozen_class_map_digest"]
    digest_map = {
        tuple(v): list(pv)
        for v, pv in zip(digest["class_vectors"], digest["pieces_values"])
    }
    for d in matched:
        assert d["class_pieces_values"] == digest_map[tuple(d["class_match"])], (
            f"KILL: draw {d['position']} class_pieces_values diverges "
            "from the record's own frozen_class_map_digest"
        )

    # ---- K2: the byte-identical-extras statistic ------------------------
    groups = {}
    for d in matched:
        groups.setdefault(tuple(d["class_match"]), []).append(d)
    mismatch_classes = sorted(
        (c for c, xs in groups.items() if any(x["pieces_consistent"] is not True
                                              for x in xs)),
    )
    per_class = []
    falsifiers = []
    n_pairwise = 0
    n_byte_identical = 0
    for c in mismatch_classes:
        xs = groups[c]
        agreers = [x for x in xs if x["pieces_consistent"] is True]
        misms = [x for x in xs if x["pieces_consistent"] is not True]
        profiles_agree = {extras_profile(a) for a in agreers}
        assert len(profiles_agree) == 1, (
            f"KILL: class {list(c)} agreers carry {len(profiles_agree)} "
            "distinct extras profiles (expected 1)"
        )
        class_profile = next(iter(profiles_agree))
        cls_pairwise = 0
        cls_identical = 0
        for m in misms:
            m_prof = extras_profile(m)
            for a in agreers:
                cls_pairwise += 1
                n_pairwise += 1
                if m_prof == extras_profile(a):
                    cls_identical += 1
                    n_byte_identical += 1
                else:
                    falsifiers.append({
                        "mismatch_position": m["position"],
                        "agreer_position": a["position"],
                        "class": list(c),
                        "mismatch_extras": json.loads(m_prof),
                        "agreer_extras": json.loads(extras_profile(a)),
                    })
        realized = sorted({x["pieces"] for x in xs})
        per_class.append({
            "class_vector": list(c),
            "frozen_pieces_values": xs[0]["class_pieces_values"],
            "n_matched_draws": len(xs),
            "n_agreeing_draws": len(agreers),
            "n_mismatch_draws": len(misms),
            "realized_pieces_values": realized,
            "n_distinct_pieces_values_on_identical_profile": len(realized),
            "extras_profile_canonical": class_profile,
            "all_mismatch_draws_byte_identical_to_all_agreers":
                cls_identical == cls_pairwise,
            "pairwise_comparisons": cls_pairwise,
            "pairwise_byte_identical": cls_identical,
            "mismatch_events": [
                {"position": m["position"], "compiled": m["pieces"]}
                for m in sorted(misms, key=lambda x: x["position"])
            ],
        })
    k2_passed = (not falsifiers) and n_pairwise == n_byte_identical

    # ---- the THREE-values datum (the registered evidence) ---------------
    three = next((pc for pc in per_class
                  if pc["class_vector"] == THREE_VALUES_CLASS), None)
    assert three is not None, "KILL: the THREE-values class absent"
    three_values_datum = {
        "class_vector": THREE_VALUES_CLASS,
        "realized_pieces_values": three["realized_pieces_values"],
        "n_distinct_pieces_values_on_identical_profile":
            three["n_distinct_pieces_values_on_identical_profile"],
        "extras_profile_canonical": three["extras_profile_canonical"],
        "expected_values": THREE_VALUES,
        "verified": (three["realized_pieces_values"] == THREE_VALUES
                     and three["n_distinct_pieces_values_on_identical_profile"] == 3),
    }
    assert three_values_datum["verified"], (
        "KILL: the THREE-values datum (55/61/67 on one byte-identical "
        "profile) NOT verified"
    )

    # ---- registration verdict ------------------------------------------
    registered = k1_passed and k2_passed
    verdict = (
        "REGISTERED: the 8-key vector + the ENTIRE recorded derived "
        "vocabulary (the five recorded extras) UNDER-DETERMINES the "
        "pieces value — all 8 mismatch draws carry extras byte-identical "
        "to their classes' agreeing draws; the λ203 measured extension "
        "law SHARPENED from 'the 8 keys' to 'the 8 keys + all five "
        "recorded extras'"
        if registered else
        "FALSIFIED: " + (
            "K1 clause_a reproduction diverged" if not k1_passed else ""
        ) + ("; " if not k1_passed and falsifiers else "") + (
            f"{len(falsifiers)} byte-identical-extras falsifier(s) fired"
            if falsifiers else
            ("the K2 byte-identity comparison failed" if not k2_passed else "")
        )
    )

    # ---- report-only co-tests ------------------------------------------
    sixth_leaf = []
    for c in mismatch_classes:
        xs = groups[c]
        vals = {x["extra"].get(SIXTH_LEAF, "<absent>") for x in xs}
        sixth_leaf.append({
            "class_vector": list(c),
            "distinct_values_across_all_matched_draws_of_class":
                sorted(vals, key=str),
            "entire_extra_block_byte_identical": len(vals) == 1,
        })
    consistent = [d for d in matched if d["pieces_consistent"] is True]
    classes_hit = {tuple(d["class_match"]) for d in matched}
    clean_classes = sorted(
        c for c in classes_hit
        if all(x["pieces_consistent"] is True for x in groups[c])
    )
    co_tests = {
        "sixth_leaf_dimS_vs_derived_cells_equal": sixth_leaf,
        "consistent_matched_draws": len(consistent),
        "n_hit_frozen_classes": len(classes_hit),
        "n_hit_classes_with_zero_mismatches": len(clean_classes),
        "clean_class_vectors": [list(c) for c in clean_classes],
        "note": ("report-only, never verdict-bearing; the registration "
                 "sharpens the WITHIN-class law only, the clause-(b) "
                 "316-new-class datum unchanged from λ203"),
    }

    cpu_s = time.process_time() - t0

    # ---- the timing-free record -----------------------------------------
    results = {
        "lane": LANE,
        "unit": UNIT,
        "label": "λ211",
        "mode": "registered-run",
        "prereg_commit": PREREG_COMMIT,
        "prereg_report_blob": PREREG_REPORT_BLOB,
        "governing_text": ("wave-16 register DATED AMENDMENT 1 §C "
                           "(audits/lambda208-wave16-register/report.md "
                           "l.81–83)"),
        "artifact": {
            "path": "audits/lambda203-pieces-quotient-full/results-l203.json",
            "sha256": artifact_sha,
        },
        "conventions": {
            "byte_identity": ("f226537: canonical-JSON string equality "
                              "(sort_keys=True) of the five-extras dict"),
            "per_draw_counts_only": True,
            "machinery_import": "NONE (the λ183 no-re-run idiom)",
            "timing_free_schema": True,
        },
        "kill_clauses": {
            "k1_clause_a_reproduction": {
                "passed": k1_passed,
                "skeleton_pins": K1_PINS,
                "recomputed_from_draws": recomputed,
                "record_bars_clause_a": record_vals,
                "divergences": k1_divergences,
                "mismatch_events_verified": events,
            },
            "k2_byte_identical_extras": {
                "passed": k2_passed,
                "n_mismatch_draws": len(mismatch),
                "n_agreeing_draws_total": sum(
                    pc["n_agreeing_draws"] for pc in per_class),
                "n_pairwise_comparisons": n_pairwise,
                "n_pairwise_byte_identical": n_byte_identical,
                "falsifiers": falsifiers,
            },
        },
        "registration": {
            "registered": registered,
            "sharpened_law": SHARPENED_LAW,
            "law_sharpened_from": "the 8 keys",
            "law_sharpened_to": "the 8 keys + all five recorded extras",
            "verdict": verdict,
            "evidence_three_values_class": three_values_datum,
            "per_class_evidence": per_class,
        },
        "co_tests": co_tests,
        "riders": {
            "lambda203_measured_extension_law": (
                "identity-grade ≠ cost-grade: the pieces values are "
                "COST-GRADE pipeline-phase op counts; THIS registration "
                "sharpens the measured extension law — the 8 keys + all "
                "five recorded extras still do NOT pin the cost-grade "
                "pieces value"),
            "lambda187_scope": ("AT THIS SAMPLE: the λ203 frozen 665-draw "
                                "record (seed block 20261123, positions "
                                "4..668); no claim about other samples, "
                                "seeds, or the general population"),
            "augmentation_tests": ("train=test WITHDRAWN (circular — the "
                                   "critic's K3); the fresh-data "
                                   "augmentation test named as a possible "
                                   "later surface, NEVER fired here"),
        },
    }

    results_path = os.path.join(out_dir, "results-l211.json")
    with open(results_path, "w") as f:
        json.dump(results, f, indent=1, sort_keys=True)
        f.write("\n")

    # ---- isolated cost ledger (never merged into the record) -------------
    wall_s = time.perf_counter() - _WALL_T0
    cost = {
        "lane": LANE,
        "cpu_seconds": round(cpu_s, 6),
        "wall_seconds": round(wall_s, 6),
        "ceiling_cpu_seconds": CEILING_CPU_S,
        "ceiling_share_percent": round(100.0 * cpu_s / CEILING_CPU_S, 4),
        "max_rss_kb": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "one_process_nice_19": True,
    }
    with open(os.path.join(out_dir, "l211-cost.json"), "w") as f:
        json.dump(cost, f, indent=1, sort_keys=True)
        f.write("\n")

    print(json.dumps({
        "verdict": verdict,
        "registered": registered,
        "k1_passed": k1_passed,
        "k2_passed": k2_passed,
        "n_pairwise_comparisons": n_pairwise,
        "n_pairwise_byte_identical": n_byte_identical,
        "falsifiers": len(falsifiers),
        "per_class": [
            {"class": pc["class_vector"],
             "agree/mism": [pc["n_agreeing_draws"], pc["n_mismatch_draws"]],
             "values": pc["realized_pieces_values"],
             "pairwise": [pc["pairwise_byte_identical"],
                          pc["pairwise_comparisons"]]}
            for pc in per_class
        ],
        "cpu_seconds": round(cpu_s, 6),
        "results_sha256": sha256_file(results_path),
    }, indent=1))


if __name__ == "__main__":
    main()
