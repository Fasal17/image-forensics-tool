"""Offline checks on synthetic data; no real evidence required."""
import unittest
import tempfile
from pathlib import Path
from PIL import Image
import imgforensicx as tool

class ForensicsTests(unittest.TestCase):
    def test_missing_metadata_is_not_proof_of_removal(self):
        self.assertEqual(tool.metadata_wipe_analysis({})["Likelihood"], "Undetermined")

    def test_synthetic_image_no_authenticity_claim(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "wall.jpg"
            Image.new("RGB", (32, 32), "blue").save(path)
            report = tool.analyze(str(path))
            self.assertEqual(report["Investigator_Summary"]["Authenticity"], "Undetermined")
            self.assertEqual(report["Confidence_Statement"]["Overall_Confidence"], "Not established")
            self.assertEqual(report["Distribution_Source_Analysis"]["Suspected_Source"], "Unknown")
            self.assertFalse(report["Investigator_Summary"]["Location_Recoverable"])
            self.assertTrue(Path(report["ELA"]["Image"]).exists())
