import csv
import json
import tempfile
import unittest
from pathlib import Path

from src.build_poto_poto_104_map_review import build_map_review, write_outputs


class PotoPoto104MapReviewTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.inventory = self.root / "crosswalk.csv"
        self.candidates = self.root / "linked.geojson"
        self.output = self.root / "review.geojson"
        self.summary = self.root / "summary.csv"
        with self.inventory.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=[
                "entry_id", "canonical_name", "street_id", "match_status",
                "geometry_status", "map_status",
            ])
            writer.writeheader()
            writer.writerows([
                {"entry_id":"PPT-001","canonical_name":"Rue Test","street_id":"ST-1",
                 "match_status":"exact_unique_name_match","geometry_status":"missing","map_status":"not_map_ready"},
                {"entry_id":"PPT-002","canonical_name":"Rue Sans tracé","street_id":"",
                 "match_status":"ambiguous_duplicate_master_name","geometry_status":"missing","map_status":"not_map_ready"},
            ])
        self.candidates.write_text(json.dumps({
            "type":"FeatureCollection",
            "features":[{
                "type":"Feature","id":"OSM-WAY-100",
                "properties":{
                    "street_entry_id":"PPT-001","osm_way_id":"100","name":"Rue Test",
                    "map_status":"review_required",
                    "geometry_status":"candidate_clipped_to_unverified_relation",
                    "source_attribution":"© OpenStreetMap contributors, ODbL 1.0",
                },
                "geometry":{"type":"LineString","coordinates":[[15.2,-4.2],[15.21,-4.21]]},
            }],
        }), encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def test_keeps_all_inventory_entries_and_only_attaches_review_geometry(self):
        output, summary = build_map_review(self.inventory, self.candidates)
        self.assertEqual(len(summary), 2)
        self.assertEqual(len(output["features"]), 1)
        self.assertEqual(output["features"][0]["properties"]["street_id"], "ST-1")
        self.assertEqual(output["features"][0]["properties"]["map_status"], "review_required")
        self.assertEqual(summary[1]["geometry_status"], "missing")
        self.assertEqual(summary[1]["map_status"], "no_osm_geometry_candidate")

    def test_refuses_candidate_without_provenance(self):
        data = json.loads(self.candidates.read_text(encoding="utf-8"))
        del data["features"][0]["properties"]["source_attribution"]
        self.candidates.write_text(json.dumps(data), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "missing OSM provenance"):
            build_map_review(self.inventory, self.candidates)

    def test_refuses_unknown_inventory_entry(self):
        data = json.loads(self.candidates.read_text(encoding="utf-8"))
        data["features"][0]["properties"]["street_entry_id"] = "PPT-999"
        self.candidates.write_text(json.dumps(data), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "unknown inventory entry_id"):
            build_map_review(self.inventory, self.candidates)

    def test_writes_geojson_and_104_row_summary(self):
        output, summary = build_map_review(self.inventory, self.candidates)
        write_outputs(output, summary, self.output, self.summary)
        self.assertTrue(self.output.exists())
        with self.summary.open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
        self.assertEqual(len(rows), 2)


if __name__ == "__main__":
    unittest.main()
