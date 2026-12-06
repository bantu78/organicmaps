import json
import tempfile
import unittest
from pathlib import Path

from src.collect_poto_poto_boundary_features import bbox_from_geojson, build_query, parse_elements, write_outputs


class BoundaryFeatureCollectorTests(unittest.TestCase):
    def test_bbox_uses_review_geometry(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "boundary.geojson"
            path.write_text(json.dumps({"type": "FeatureCollection", "features": [
                {"type": "Feature", "geometry": {"type": "Polygon",
                 "coordinates": [[[15.25, -4.27], [15.29, -4.27],
                                  [15.29, -4.23], [15.25, -4.23], [15.25, -4.27]]]}
                }]}), encoding="utf-8")
            self.assertEqual(bbox_from_geojson(path), (-4.27, 15.25, -4.23, 15.29))

    def test_query_includes_non_road_features_and_bbox(self):
        query = build_query((-4.27, 15.25, -4.23, 15.29))
        self.assertIn('way["railway"](-4.270000,15.250000,-4.230000,15.290000)', query)
        self.assertIn('way["waterway"]', query)
        self.assertIn('node["ford"]', query)
        self.assertNotIn(";;", query)

    def test_parse_nodes_ways_and_deduplicate(self):
        payload = {"elements": [
            {"type": "node", "id": 7, "lat": -4.25, "lon": 15.27,
             "tags": {"railway": "level_crossing"}},
            {"type": "way", "id": 8, "geometry": [
                {"lat": -4.25, "lon": 15.27}, {"lat": -4.26, "lon": 15.28}],
             "tags": {"waterway": "stream", "name": "Ravin du Tchad"}},
            {"type": "way", "id": 8, "geometry": [
                {"lat": -4.25, "lon": 15.27}, {"lat": -4.26, "lon": 15.28}],
             "tags": {"waterway": "stream"}}
        ]}
        rows, features = parse_elements(payload)
        self.assertEqual(len(rows), 2)
        self.assertEqual(features[0]["geometry"]["type"], "Point")
        self.assertEqual(features[1]["properties"]["name"], "Ravin du Tchad")


if __name__ == "__main__":
    unittest.main()
