import json
from pathlib import Path
import unittest

import accuracy as model


class TestAnalysis(unittest.TestCase):
    def setUp(self):
        self.sample = json.loads(Path(__file__).with_name('example.json').read_text(encoding="utf-8"))

    def test_example(self):
        self.assertEqual(model.analyze(self.sample), json.loads(Path(__file__).with_name("result.json").read_text()))

    def test_area_weighting(self):
        result = model.analyze(self.sample)
        self.assertAlmostEqual(result["overall"],0.86)
        self.assertEqual(result["classes"]["forest"]["adjusted_ha"],78)

    def test_missing_stratum(self):
        self.sample["references"]["urban"] = {}
        with self.assertRaises(ValueError):
            model.analyze(self.sample)


if __name__ == "__main__":
    unittest.main()
