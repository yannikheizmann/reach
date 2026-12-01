"""Authored literature content should not depend on an unused network fetch."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from reach.crawler import Graph


class LiteratureNotesTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "GOAL.md").write_text("# A test topic\n")
        self.entry = self.root / "_reach"
        self.entry.mkdir()
        (self.entry / ".meta").write_text("---\nid: test-topic\n---\n# Topic\n\nText.\n")
        self.lit = self.entry / "_literature"
        self.lit.mkdir()
        (self.lit / "references.bib").write_text("""@misc{test-paper,
  title = {Test paper},
  author = {Example, Author},
  year = {2020},
  url = {https://arxiv.org/abs/2001.00001}
}
""")

    def crawl(self, offline=False):
        return Graph(str(self.root), offline=offline).crawl()

    def test_note_body_does_not_request_public_abstract(self):
        (self.lit / "test-paper.md").write_text("# Test paper\n\nAn authored explanation.\n")
        with patch("reach.crawler.fetch_arxiv_many") as fetch:
            graph = self.crawl()
        fetch.assert_called_once_with([])
        self.assertEqual(graph.nodes["_literature/test-paper"]["abstract"],
                         "An authored explanation.")

    def test_explicit_note_abstract_does_not_request_public_abstract(self):
        (self.lit / "test-paper.md").write_text(
            "---\nabstract: A supplied abstract.\n---\n# Test paper\n")
        with patch("reach.crawler.fetch_arxiv_many") as fetch:
            graph = self.crawl()
        fetch.assert_called_once_with([])
        self.assertEqual(graph.nodes["_literature/test-paper"]["abstract"],
                         "A supplied abstract.")

    def test_absent_or_empty_note_still_requests_public_abstract(self):
        for content in (None, "", "# Test paper\n"):
            with self.subTest(content=content):
                if content is not None:
                    (self.lit / "test-paper.md").write_text(content)
                with patch("reach.crawler.fetch_arxiv_many") as fetch:
                    self.crawl()
                fetch.assert_called_once_with([
                    ("2001.00001", str(self.lit / ".cache" / "test-paper.txt"))])

    def test_offline_never_requests_abstracts(self):
        with patch("reach.crawler.fetch_arxiv_many") as fetch:
            self.crawl(offline=True)
        fetch.assert_not_called()

    def test_placeholder_title_still_fetches_metadata_despite_note(self):
        bib = self.lit / "references.bib"
        bib.write_text(bib.read_text().replace("Test paper", "Title not captured"))
        (self.lit / "test-paper.md").write_text("# Reading note\n\nAn explanation.\n")
        with patch("reach.crawler.fetch_arxiv_many") as fetch:
            self.crawl()
        fetch.assert_called_once_with([
            ("2001.00001", str(self.lit / ".cache" / "test-paper.txt"))])


if __name__ == "__main__":
    unittest.main()
