from __future__ import annotations

import csv
import json
import tempfile
import unittest
from pathlib import Path

from src.build_streetfinder_layer import build_layer


class BuildStreetFinderLayerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.streets = self.root / "streets.csv"
        self.segments = self.root / "segments.csv"
        self.localities = self.root / "localities.csv"
        self.evidence = self.root / "evidence.csv"
        self.geojson = self.root / "source.geojson"
        self._csv(self.streets, ["street_id", "name", "official_name", "aliases", "identity_status"], [
            {"street_id": "ST-1", "name": "Rue Test", "official_name": "", "aliases": "", "identity_status": "confirmed"},
        ])
        self._csv(self.segments, [
            "segment_id", "street_id", "sequence", "osm_way_id", "geometry_status", "review_status",
            "geometry_source", "geometry_evidence_id", "geometry_reviewed_by", "geometry_reviewed_on", "notes",
        ], [
            {"segment_id": "SEG-1", "street_id": "ST-1", "sequence": "1", "osm_way_id": "123",
             "geometry_status": "validated", "review_status": "accepted", "geometry_source": "OSM snapshot",
             "geometry_evidence_id": "E-GEO-1", "geometry_reviewed_by": "reviewer",
             "geometry_reviewed_on": "2026-12-06", "notes": "manual review"},
        ])
        self._csv(self.localities, ["street_id", "locality_name", "relationship", "evidence_id", "review_status"], [
            {"street_id": "ST-1", "locality_name": "Poto-Poto", "relationship": "traverses",
             "evidence_id": "E-LOC-1", "review_status": "corroborated"},
        ])
        self._csv(self.evidence, ["evidence_id"], [{"evidence_id": "E-GEO-1"}])
        self.geojson.write_text(json.dumps({
            "type": "FeatureCollection",
            "features": [{
                "type": "Feature", "id": 123,
                "properties": {"osm_way_id": "123"},
                "geometry": {"type": "LineString", "coordinates": [[15.2, -4.2], [15.21, -4.21]]},
            }],
        }), encoding="utf-8")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    @staticmethod
    def _csv(path: Path, fields: list[str], rows: list[dict[str, str]]) -> None:
        with path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)

    def test_exports_only_fully_validated_segment(self) -> None:
        output, counts = build_layer(self.streets, self.segments, self.localities, self.evidence, self.geojson)
        self.assertEqual(counts["exported"], 1)
        self.assertEqual(output["features"][0]["properties"]["name"], "Rue Test")
        self.assertEqual(output["features"][0]["geometry"]["type"], "LineString")

    def test_candidate_segment_is_never_exported(self) -> None:
        rows = list(csv.DictReader(self.segments.open(encoding="utf-8")))
        rows[0]["geometry_status"] = "candidate"
        self._csv(self.segments, list(rows[0]), rows)
        output, counts = build_layer(self.streets, self.segments, self.localities, self.evidence, self.geojson)
        self.assertEqual(output["features"], [])
        self.assertEqual(counts["not_validated_and_accepted"], 1)

    def test_missing_geometry_evidence_blocks_export(self) -> None:
        rows = list(csv.DictReader(self.segments.open(encoding="utf-8")))
        rows[0]["geometry_evidence_id"] = "UNKNOWN"
        self._csv(self.segments, list(rows[0]), rows)
        output, counts = build_layer(self.streets, self.segments, self.localities, self.evidence, self.geojson)
        self.assertEqual(output["features"], [])
        self.assertEqual(counts["missing_geometry_evidence_or_reviewer"], 1)


if __name__ == "__main__":
    unittest.main()
