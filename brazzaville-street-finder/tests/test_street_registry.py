import csv
import tempfile
import unittest
from pathlib import Path

from src.validate_street_registry import validate_registry


class StreetRegistryTests(unittest.TestCase):
    def test_seed_registry_is_valid_and_allows_multiple_localities(self):
        root = Path(__file__).resolve().parents[1] / "data" / "registry"
        self.assertEqual(validate_registry(root), [])
        with (root / "street_localities.csv").open(encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.DictReader(handle))
        counts = {}
        for row in rows:
            counts[row["street_id"]] = counts.get(row["street_id"], 0) + 1
        self.assertGreater(counts["ST-BZV-0001"], 1)
        self.assertGreater(counts["ST-BZV-0002"], 1)

    def test_unknown_street_reference_is_rejected(self):
        source = Path(__file__).resolve().parents[1] / "data" / "registry"
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            for name in ("streets.csv", "street_segments.csv", "street_localities.csv", "street_evidence.csv"):
                (target / name).write_text((source / name).read_text(encoding="utf-8-sig"), encoding="utf-8")
            path = target / "street_localities.csv"
            with path.open("a", encoding="utf-8") as handle:
                handle.write("ST-UNKNOWN,Test,traverses,E-LOCAL-0001,reported,fixture\\n")
            self.assertTrue(any("street_id inconnu" in error for error in validate_registry(target)))


if __name__ == "__main__":
    unittest.main()
