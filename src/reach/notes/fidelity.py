"""Fidelity: what a conversion carried, approximated, or lost.

Every adapter answers in the same vocabulary, so a reader (and
the tests) can tell an exact port from a lossy one:

    exact  the concept survived byte-for-byte in the model
    approx the concept survived with a documented difference
    lost   the concept did not survive; the entry says what and
           why, and the conversion should keep the source file
           in the lossless bucket when the loss matters

A report is a list of entries; a conversion with no entries is
by definition exact. This is the mechanism behind the rulebook:
the docs name the mapping, the report proves what happened.
"""

EXACT = "exact"
APPROX = "approx"
LOST = "lost"
_STATUS = (EXACT, APPROX, LOST)


class Report:
    """One conversion's account of itself."""

    def __init__(self, adapter):
        self.adapter = adapter
        self.entries = []
        # structured fragments a writer could not carry, so a format
        # that can hold a round-trip payload can keep them for reach
        self.dropped = []
        # True when the writer embedded the payload itself; registry
        # then does not add a sidecar
        self.payload_embedded = False
        # True when the writer approximated a channel but dropped no
        # element: the sidecar still carries the exact document
        self.needs_sidecar = False

    def add(self, capability, status, detail="", source=None):
        if status not in _STATUS:
            raise ValueError("unknown fidelity status %r" % status)
        self.entries.append({
            "capability": str(capability),
            "status": status,
            "detail": str(detail or ""),
            "source": source,
        })
        return self

    def exact(self, capability, detail=""):
        return self.add(capability, EXACT, detail)

    def approx(self, capability, detail=""):
        return self.add(capability, APPROX, detail)

    def lost(self, capability, detail=""):
        return self.add(capability, LOST, detail)

    def drop(self, page, kind, value, field=None):
        """Remember one fragment the writer cannot carry. Writers that
        embed a round-trip payload use it to restore the fragment on
        the way back; other writers leave it unused."""
        item = {"page": int(page), "kind": str(kind), "value": value}
        if field is not None:
            item["field"] = str(field)
        self.dropped.append(item)
        return self

    @property
    def losses(self):
        return [e for e in self.entries if e["status"] == LOST]

    @property
    def approximations(self):
        return [e for e in self.entries if e["status"] == APPROX]

    def as_list(self):
        return list(self.entries)

    def summary(self):
        if not self.entries:
            return "exact (nothing to report)"
        n = {s: sum(1 for e in self.entries if e["status"] == s)
             for s in _STATUS}
        worst = "lost" if n[LOST] else ("approx" if n[APPROX]
                                        else "exact")
        return "%s: %d exact, %d approximated, %d lost" % (
            worst, n[EXACT], n[APPROX], n[LOST])


__all__ = ["EXACT", "APPROX", "LOST", "Report"]
