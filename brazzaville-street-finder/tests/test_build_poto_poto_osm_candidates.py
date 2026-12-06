import csv
import json
import tempfile
import unittest
from pathlib import Path
from shapely.geometry import shape
from src.build_poto_poto_osm_candidates import build_candidates, write_outputs


class BuildPotoPotoCandidatesTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.boundary = self.root / "boundary.geojson"
        self.roads = self.root / "roads.geojson"
        self.output = self.root / "candidates.geojson"
        self.csv_output = self.root / "candidates.csv"
        self.boundary.write_text(json.dumps({
            "type": "FeatureCollection",
            "features": [{
                "type": "Feature",
                "properties": {
                    "osm_relation_id": 16357198,
                    "boundary_status": "search_mask_only_not_legal_boundary",
                    "source_attribution": "© OpenStreetMap contributors, ODbL 1.0",
                    "official_area_km2": 9.32,
                    "osm_relation_geodesic_area_km2": 12.442,
                },
                "geometry": {"type": "Polygon", "coordinates": [[[0,0],[10,0],[10,10],[0,10],[0,0]]]},
            }],
        }), encoding="utf-8")
        self.roads.write_text(json.dumps({
            "type": "FeatureCollection",
            "features": [
                {"type": "Feature", "id": "way/100", "properties": {"osm_id":"100","name":"Rue Test","highway":"residential"},
                 "geometry": {"type":"LineString","coordinates":[[2,2],[8,8]]}},
                {"type": "Feature", "id": "way/101", "properties": {"osm_id":"101","name":"Rue Traversante","highway":"tertiary"},
                 "geometry": {"type":"LineString","coordinates":[[-2,5],[12,5]]}},
                {"type": "Feature", "id": "way/102", "properties": {"osm_id":"102","name":"Rue extérieure","highway":"residential"},
                 "geometry": {"type":"LineString","coordinates":[[20,20],[22,22]]}},
                {"type": "Feature", "id": "way/103", "properties": {"osm_id":"103","name":"Pont du Centenaire","highway":"primary"},
                 "geometry": {"type":"LineString","coordinates":[[2,3],[8,3]]}},
            ],
        }), encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def test_keeps_only_intersecting_named_street_candidates(self):
        collection, rows = build_candidates(self.roads, self.boundary)
        self.assertEqual(len(collection["features"]), 2)
        self.assertEqual(len(rows), 2)
        self.assertEqual({f["properties"]["name"] for f in collection["features"]},
                         {"Rue Test", "Rue Traversante"})
        self.assertTrue(all(f["properties"]["map_status"] == "review_required"
                            for f in collection["features"]))

    def test_crossing_way_is_clipped_to_provisional_boundary(self):
        collection, _ = build_candidates(self.roads, self.boundary)
        crossing = next(f for f in collection["features"]
                        if f["properties"]["name"] == "Rue Traversante")
        self.assertEqual(shape(crossing["geometry"]).bounds, (0.0, 5.0, 10.0, 5.0))

    def test_outputs_are_written(self):
        collection, rows = build_candidates(self.roads, self.boundary)
        write_outputs(collection, rows, self.output, self.csv_output)
        saved = json.loads(self.output.read_text(encoding="utf-8"))
        with self.csv_output.open(encoding="utf-8", newline="") as handle:
            saved_rows = list(csv.DictReader(handle))
        self.assertEqual(len(saved["features"]), 2)
        self.assertEqual(len(saved_rows), 2)

    def test_refuses_boundary_without_explicit_search_mask_status(self):
        data = json.loads(self.boundary.read_text(encoding="utf-8"))
        data["features"][0]["properties"]["boundary_status"] = "official"
        self.boundary.write_text(json.dumps(data), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "provisional OSM search mask"):
            build_candidates(self.roads, self.boundary)

    def test_refuses_to_change_official_area(self):
        data = json.loads(self.boundary.read_text(encoding="utf-8"))
        data["features"][0]["properties"]["official_area_km2"] = 12.442
        self.boundary.write_text(json.dumps(data), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "official Poto-Poto area must remain 9.32"):
            build_candidates(self.roads, self.boundary)


if __name__ == "__main__":
    unittest.main()
