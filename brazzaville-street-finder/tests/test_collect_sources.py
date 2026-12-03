import csv
import json
import tempfile
import unittest
from pathlib import Path

from src.collect_sources import has_usable_name, parse_overpass, write_outputs


class CollectSourcesTests(unittest.TestCase):
    def test_ref_alone_does_not_count_as_a_street_name(self):
        self.assertFalse(has_usable_name({"ref": "RN1"}))
        self.assertTrue(has_usable_name({"name": "Rue Mongo"}))

    def test_parse_overpass_preserves_unnamed_way_and_geometry(self):
        payload = {
            "elements": [{
                "type": "way",
                "id": 123,
                "geometry": [{"lon": 15.2, "lat": -4.2}, {"lon": 15.3, "lat": -4.3}],
                "tags": {"highway": "residential", "ref": "X1"},
            }]
        }
        rows, features = parse_overpass(payload)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["osm_id"], "123")
        self.assertEqual(rows[0]["name"], "")
        self.assertEqual(features[0]["geometry"]["coordinates"], [[15.2, -4.2], [15.3, -4.3]])

    def test_write_outputs_uses_only_the_requested_run_directory(self):
        rows = [{
            "osm_id": "123", "name": "", "name_fr": "", "official_name": "",
            "alt_name": "", "loc_name": "", "old_name": "", "ref": "",
            "highway": "residential", "surface": "", "source": "",
            "all_tags": '{"highway": "residential"}',
        }]
        features = [{
            "type": "Feature", "id": "way/123",
            "geometry": {"type": "LineString", "coordinates": [[15.2, -4.2], [15.3, -4.3]]},
            "properties": rows[0],
        }]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            reference = root / "reference.csv"
            reference.write_text("keep,this\n", encoding="utf-8")
            run = root / "collection_runs" / "run_001"
            write_outputs(rows, features, "https://overpass.example/api", run)
            self.assertEqual(reference.read_text(encoding="utf-8"), "keep,this\n")
            self.assertTrue((run / "roads" / "brazzaville_roads.geojson").exists())
            self.assertTrue((run / "results" / "unnamed_roads.csv").exists())
            self.assertTrue((run / "evidence" / "claims_template.csv").exists())
            with (run / "results" / "unnamed_roads.csv").open(encoding="utf-8-sig") as handle:
                self.assertEqual(len(list(csv.DictReader(handle))), 1)
            metadata = json.loads((run / "roads" / "source_metadata.json").read_text(encoding="utf-8"))
            self.assertEqual(metadata["ways_total"], 1)
            self.assertEqual(metadata["ways_without_name"], 1)


if __name__ == "__main__":
    unittest.main()
