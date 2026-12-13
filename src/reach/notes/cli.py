"""The notes CLI: detect, convert, and read the fidelity report.

    python -m reach.notes <file>                 # inspect
    python -m reach.notes <in> <out> [--to NAME] # convert
    python -m reach.notes --adapters             # the capabilities
"""
import argparse
import json
import sys

from . import model, registry


def main(argv=None):
    ap = argparse.ArgumentParser(
        prog="reach-notes",
        description="Inspect or convert a note document through "
                    "the .reachnotes interchange format.")
    ap.add_argument("source", nargs="?")
    ap.add_argument("target", nargs="?")
    ap.add_argument("--from", dest="src_adapter", default=None,
                    help="the source adapter (default: detect)")
    ap.add_argument("--to", dest="dst_adapter", default=None,
                    help="the target adapter (default: by extension)")
    ap.add_argument("--adapters", action="store_true",
                    help="list adapters and their capabilities")
    ap.add_argument("--json", action="store_true",
                    help="print the report as JSON")
    a = ap.parse_args(argv)

    if a.source == "matrix":
        from .matrix import run, _html
        target = a.target or "reach-matrix"
        import os
        rep = run(target)
        with open(os.path.join(target, "report.html"), "w") as f:
            f.write(_html(rep))
        import json
        with open(os.path.join(target, "report.json"), "w") as f:
            json.dump(rep, f, indent=1)
        for ad, d in rep["adapters"].items():
            print("%-12s %s" % (ad, "codec OK" if not d["silent"]
                                else "FAIL: " + ", ".join(d["silent"])))
            if "archive_structure" in d:
                print("  archive structure: %s" % d["archive_structure"])
        for k, v in rep["foreign"].items():
            print("foreign %-10s %s" % (k, v.get("elements")
                                        or v.get("error")))
        print("report: %s/report.html" % target)
        print("Destination app import and editing are not tested by this matrix.")
        return int(any(d["silent"] or d.get("archive_structure", "pass") != "pass"
                       for d in rep["adapters"].values()))
    if a.source == "conformance":
        from .conformance import build
        target = a.target or "reach-conformance"
        report = build(target)
        print("conformance kit written to %s" % target)
        print("%-24s %-10s %-12s %s" % ("source", "adapter",
                                        "verdict", "read report"))
        for r in report:
            print("%-24s %-10s %-12s %s"
                  % (r["source"], r["adapter"], r["verdict"],
                     r["read"]))
        print("report: %s/report.html" % target)
        print("serve the project: reach %s/project --serve"
              % target)
        return 0

    if a.adapters:
        for name, caps in registry.capabilities().items():
            print("%-12s %s" % (name, ", ".join(caps)))
        return 0
    if not a.source:
        ap.error("a source file is required")

    if a.target:
        doc, r1 = registry.load(a.source, a.src_adapter)
        r2 = registry.save(doc, a.target, a.dst_adapter)
        print("read  %s: %s" % (a.source, r1.summary()))
        print("write %s: %s" % (a.target, r2.summary()))
        for r in (r1, r2):
            for e in r.entries:
                if e["status"] != "exact":
                    print("  %-6s %s: %s"
                          % (e["status"], e["capability"],
                             e["detail"]))
        return 0

    doc, report = registry.load(a.source, a.src_adapter)
    if a.json:
        print(json.dumps({"document": doc,
                          "report": report.as_list()}, indent=1))
        return 0
    print("document: %s" % (doc.get("title") or "(untitled)"))
    print("pages: %d" % len(doc["pages"]))
    for i, p in enumerate(doc["pages"], 1):
        bg = p.get("background")
        print("  page %d: %d x %d, %d element(s)%s"
              % (i, p["page"]["width"], p["page"]["height"],
                 len(p["elements"]),
                 ", background %s" % bg["type"] if bg else ""))
    print("report: %s" % report.summary())
    for e in report.entries:
        if e["status"] != "exact":
            print("  %-6s %s: %s" % (e["status"],
                                     e["capability"], e["detail"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
