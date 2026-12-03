import unittest

from src.build_review_inventory import build_inventory, haversine_m


class ReviewInventoryTests(unittest.TestCase):
    def test_nearest_name_is_hint_not_assignment(self):
        features = [
            {"type": "Feature", "id": "way/10", "geometry": {"type": "LineString", "coordinates": [[15.0, -4.0], [15.001, -4.0]]}, "properties": {"osm_id": "10", "name": "Rue témoin", "highway": "residential"}},
            {"type": "Feature", "id": "way/20", "geometry": {"type": "LineString", "coordinates": [[15.0, -4.0001], [15.001, -4.0001]]}, "properties": {"osm_id": "20", "highway": "residential"}},
        ]
        rows = build_inventory(features)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["osm_way_id"], "20")
        self.assertEqual(rows[0]["nearest_named_name"], "Rue témoin")
        self.assertEqual(rows[0]["research_status"], "unreviewed")
        self.assertIn("do not copy", rows[0]["review_note"])

    def test_no_nearby_name_leaves_hint_empty(self):
        features = [
            {"type": "Feature", "id": "way/30", "geometry": {"type": "LineString", "coordinates": [[15.0, -4.0], [15.001, -4.0]]}, "properties": {"osm_id": "30", "highway": "residential"}},
            {"type": "Feature", "id": "way/40", "geometry": {"type": "LineString", "coordinates": [[15.1, -4.1], [15.101, -4.1]]}, "properties": {"osm_id": "40", "name": "Très loin"}},
        ]
        row = build_inventory(features)[0]
        self.assertEqual(row["nearest_named_name"], "")
        self.assertEqual(row["nearest_named_way_id"], "")

    def test_haversine_distance_is_positive(self):
        self.assertGreater(haversine_m((15.0, -4.0), (15.001, -4.0)), 0)


if __name__ == "__main__":
    unittest.main()
