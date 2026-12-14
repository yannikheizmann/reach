"""The native adapter: `.reachnotes` itself, exactly.

Reading validates; writing validates; nothing is translated, so
the report is always exact. This is the format the other
adapters aim at.
"""
import json
import os

from . import model
from . import policy
from .fidelity import Report
from .registry import Adapter, register


class Native(Adapter):
    name = "reachnotes"
    extensions = (".reachnotes",)
    capabilities = ("read", "write")
    draws = None                      # every element type, verbatim
    blocks = True
    page_meta = ("frontmatter", "tags", "cover", "icon", "ruling")
    backgrounds = ("pdf", "image")
    keeps_opaque = True

    def read(self, path):
        with open(path, encoding="utf-8") as f:
            try:
                doc = json.load(f)
            except ValueError as e:
                raise model.NoteError(
                    "%s is not valid JSON: %s"
                    % (os.path.basename(path), e))
        report = Report(self.name)
        try:
            doc = model.validate(doc)
        except model.NoteError as e:
            raise model.NoteError("%s: %s"
                                  % (os.path.basename(path), e))
        pages = len(doc["pages"])
        els = sum(len(p["elements"]) for p in doc["pages"])
        report.exact("document", "%d page(s), %d element(s)"
                     % (pages, els))
        return doc, report

    def write(self, doc, path):
        doc = model.validate(doc)
        report = Report(self.name)
        doc = policy.prune(doc, self, report)
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(doc, f, separators=(",", ":"))
        os.replace(tmp, path)
        report = Report(self.name)
        report.exact("document", "written as JSON")
        return report


register(Native())
