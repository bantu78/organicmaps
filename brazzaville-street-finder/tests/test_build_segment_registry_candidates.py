from __future__ import annotations

import csv
import tempfile
import unittest
from pathlib import Path

from src.build_segment_registry_candidates import build_candidate_registry


class BuildCandidateSegmentRegistryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.review = self.root / "review.csv"
        self.streets = self.root / "streets.csv"
        self._write(self.review, ["entry_id", "canonical_name", "street_id", "osm_way_ids"], [
            {"entry_id": "PPT-001", "canonical_name": "Rue A", "street_id": "ST-1", "osm_way_ids": "100;101"},
            {"entry_id": "PPT-002", "canonical_name": "Rue B", "street_id": "", "osm_way_ids": "200"},
            {"entry_id": "PPT-003", "canonical_name": "Rue C", "street_id": "ST-UNKNOWN", "osm_way_ids": "300"},
            {"entry_id": "PPT-004", "canonical_name": "Rue D", "street_id": "ST-1", "osm_way_ids": ""},
        ])
        self._write(self.streets, ["street_id"], [{"street_id": "ST-1"}])

    def tearDown(self) -> None:
        self.tmp.cleanup()

    @staticmethod
    def _write(path: Path, fields: list[str], rows: list[dict[str, str]]) -> None:
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)

    def test_candidates_are_pending_and_identity_gaps_are_separated(self) -> None:
        segments, unresolved, counts = build_candidate_registry(self.review, self.streets)
        self.assertEqual(len(segments), 2)
        self.assertEqual([row["osm_way_id"] for row in segments], ["100", "101"])
        self.assertTrue(all(row["geometry_status"] == "candidate" for row in segments))
        self.assertTrue(all(row["review_status"] == "pending" for row in segments))
        self.assertEqual([row["osm_way_id"] for row in unresolved], ["200", "300"])
        self.assertEqual(counts["candidate_segments_linked_to_master"], 2)
        self.assertEqual(counts["unresolved_identity_way_ids"], 2)

    def test_duplicate_way_assignment_is_rejected(self) -> None:
        self._write(self.review, ["entry_id", "canonical_name", "street_id", "osm_way_ids"], [
            {"entry_id": "PPT-001", "canonical_name": "Rue A", "street_id": "ST-1", "osm_way_ids": "100"},
            {"entry_id": "PPT-002", "canonical_name": "Rue B", "street_id": "ST-1", "osm_way_ids": "100"},
        ])
        with self.assertRaisesRegex(ValueError, "assigned more than once"):
            build_candidate_registry(self.review, self.streets)


if __name__ == "__main__":
    unittest.main()
