"""Apple PencilKit: channels, per-point widths and pressure."""
import os
import shutil
import tempfile
import unittest

from reach import notes

FIX = os.path.join(os.path.dirname(__file__), "fixtures", "pencilkit")


class PencilKit(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-pk-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.path = os.path.join(self.tmp, "ink.pkdrawing")
        shutil.copyfile(os.path.join(FIX, "ink.pkdrawing"), self.path)

    def test_channels_become_points_widths_and_pressure(self):
        doc, report = notes.load(self.path, "pencilkit")
        page = doc["pages"][0]
        els = page["elements"]
        self.assertEqual(len(els), 1)
        ink = els[0]
        self.assertEqual(ink["points"], [[10.0, 10.0], [40.0, 50.0],
                                         [70.0, 30.0]])
        self.assertEqual(ink["widths"], [2.4, 2.4, 2.4])
        self.assertEqual(ink["pressures"], [0.5, 0.8, 0.3])
        self.assertEqual(ink["strokeColor"], "#000000")
        self.assertEqual(ink["pen"]["kind"], "pen")
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("tilt channels", "lost"), caps)
        self.assertIn(("erase masks", "lost"), caps)

    def test_detection_is_the_magic(self):
        self.assertEqual(notes.registry.detect(self.path).name,
                         "pencilkit")


if __name__ == "__main__":
    unittest.main()
