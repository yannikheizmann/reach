#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""gen_l162.py — generates l162_boxladder.py from l162_template.py by
splicing the VERBATIM machinery copies (extracted programmatically via
ast source segments from l156_c4residue.py) at the @@COPIES@@ marker.
Byte-identity at write time; the run-time battery in the generated file
re-verifies every copy (the frozen §3.1 gate).

Extraction order (mirrors λ156's own file layout so that module-level
defaults — M_BOX in seg_of_line, BOX2/BOX_EDGES in the geometry
primitives — bind exactly as in the source):
  16 λ149 cell-machinery functions + _load (the loader idiom),
  then the 15 λ156 geometry primitives (with the BOX_VERTS/BOX_EDGES
  module constants in their source position between seg_seg_d2 and
  poly_box_d2), then inventory_lines.
NOT extracted: classify_cell (the §3.1 declared adaptation), λ156's
battery/loaders/per-net code (superseded by this lane's own)."""

import ast
import os

HERE = os.path.dirname(os.path.abspath(__file__))
L156 = os.path.normpath(os.path.join(
    HERE, "..", "lambda156-c4-residue", "l156_c4residue.py"))
TEMPLATE = os.path.join(HERE, "l162_template.py")
OUT = os.path.join(HERE, "l162_boxladder.py")

# (kind, name): kind 'def' = FunctionDef, 'assign' = module assignment
EXTRACT = [
    ("def", "state_masked_forms"),
    ("def", "f2s"),
    ("def", "canonical_line"),
    ("def", "clip_interval"),
    ("def", "seg_of_line"),
    ("def", "flats_of"),
    ("def", "universe_net"),
    ("def", "origin_lines"),
    ("def", "boundary_xs"),
    ("def", "grad_exact"),
    ("def", "flat_cells"),
    ("def", "_gcd3"),
    ("def", "norm_line"),
    ("def", "state_masked_forms_gen"),
    ("def", "origin_lines_gen"),
    ("def", "parse_params"),
    ("def", "_load"),
    ("def", "bound_y"),
    ("def", "bound_xset_below"),
    ("def", "bound_xset_above"),
    ("def", "isect"),
    ("def", "iv_nonempty"),
    ("def", "geom_cells"),
    ("def", "cell_interior_witness"),
    ("def", "cell_interior_meets"),
    ("def", "cell_boundary_contact"),
    ("def", "cell_entirely_inside"),
    ("def", "pt_seg_d2"),
    ("def", "seg_seg_d2"),
    ("assign", "BOX_VERTS"),
    ("assign", "BOX_EDGES"),
    ("def", "poly_box_d2"),
    ("def", "pt_box_d2"),
    ("def", "serialize_bound"),
    ("def", "inventory_lines"),
]


def main():
    txt = open(L156).read()
    tree = ast.parse(txt)
    segments = {}
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            segments.setdefault(("def", node.name),
                                ast.get_source_segment(txt, node))
        elif isinstance(node, ast.Assign):
            for t in node.targets:
                if isinstance(t, ast.Name):
                    segments.setdefault(
                        ("assign", t.id),
                        ast.get_source_segment(txt, node))
    blocks = []
    for kind, name in EXTRACT:
        seg = segments.get((kind, name))
        assert seg is not None, f"not found in λ156 source: {kind} {name}"
        blocks.append(seg)
    copies = "\n\n\n".join(blocks) + "\n"
    header = (
        "# ============ COPIED VERBATIM (provenance in the module "
        "docstring) ====\n"
        "# Spliced programmatically by gen_l162.py from "
        "l156_c4residue.py\n"
        "# (ast source-segment extraction — byte-identity at write "
        "time); the\n"
        "# run-time battery below re-verifies every copy (the frozen "
        "§3.1 gate).\n"
        "# NOT COPIED: classify_cell (the §3.1 declared adaptation — "
        "see\n"
        "# classify_cell_b below).\n\n")
    tpl = open(TEMPLATE).read()
    assert tpl.count("# @@COPIES@@") == 1, "marker not found exactly once"
    out = tpl.replace("# @@COPIES@@", header + copies)
    with open(OUT, "w") as fh:
        fh.write(out)
    ast.parse(out)   # the generated file must parse
    print(f"wrote {OUT}: {len(EXTRACT)} verbatim blocks spliced "
          f"({len(copies)} chars of copies)")


if __name__ == "__main__":
    main()
