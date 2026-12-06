import unittest

from src.screen_poto_poto_original_ways import build_original_geometry_review


def way(wid, coords, name="Rue Test"):
    return {
        "type": "Feature",
        "id": f"way/{wid}",
        "geometry": {"type": "LineString", "coordinates": coords},
        "properties": {"osm_id": str(wid), "name": name, "highway": "residential"},
    }


def review(wid, entry="PPT-001", street_id="ST-BZV-0001", coords=None):
    coords = coords or [[15.25, -4.27], [15.2501, -4.27]]
    return {
        "type": "Feature",
        "id": f"OSM-WAY-{wid}",
        "geometry": {"type": "LineString", "coordinates": coords},
        "properties": {
            "osm_way_id": str(wid),
            "street_entry_id": entry,
            "street_name_canonical": "Rue Test",
            "street_id": street_id,
            "name": "Rue Test",
        },
    }


class OriginalWayScreenTests(unittest.TestCase):
    def test_preserves_full_original_geometry_and_does_not_promote(self):
        full = [[15.25, -4.27], [15.251, -4.27], [15.252, -4.27]]
        clipped = [[15.251, -4.27], [15.252, -4.27]]
        roads = {"type": "FeatureCollection", "features": [way(101, full)]}
        inventory = {"type": "FeatureCollection", "features": [review(101, coords=clipped)]}
        collection, topology, summary, kml = build_original_geometry_review(roads, inventory)
        feature = collection["features"][0]
        self.assertEqual(feature["geometry"]["coordinates"], full)
        self.assertEqual(feature["properties"]["geometry_status"], "original_way_unclipped_review_required")
        self.assertEqual(feature["properties"]["map_status"], "review_required")
        self.assertEqual(summary["validated_features"], 0)
        self.assertIn(b"REVUE SEULEMENT", kml)

    def test_detects_disconnected_components_and_unresolved_identity(self):
        roads = {"type": "FeatureCollection", "features": [
            way(101, [[15.25, -4.27], [15.2501, -4.27]]),
            way(102, [[15.251, -4.27], [15.2511, -4.27]]),
        ]}
        inventory = {"type": "FeatureCollection", "features": [
            review(101, street_id=""), review(102, street_id=""),
        ]}
        collection, topology, summary, _ = build_original_geometry_review(roads, inventory)
        self.assertEqual(len(topology), 1)
        self.assertEqual(topology[0]["connected_components_at_2m"], 2)
        self.assertEqual(topology[0]["connectivity_screen"], "multiple_components_review_required")
        self.assertEqual(summary["unresolved_identity_way_ids"], 2)
        self.assertTrue(all(f["properties"]["map_status"] == "review_required" for f in collection["features"]))

    def test_rejects_duplicate_review_way_ids(self):
        roads = {"type": "FeatureCollection", "features": [way(101, [[15.25, -4.27], [15.2501, -4.27]])]}
        inventory = {"type": "FeatureCollection", "features": [review(101), review(101)]}
        with self.assertRaisesRegex(ValueError, "Duplicate review candidate"):
            build_original_geometry_review(roads, inventory)

    def test_rejects_missing_original_source_geometry(self):
        roads = {"type": "FeatureCollection", "features": []}
        inventory = {"type": "FeatureCollection", "features": [review(101)]}
        with self.assertRaisesRegex(ValueError, "Original source geometry missing"):
            build_original_geometry_review(roads, inventory)


if __name__ == "__main__":
    unittest.main()
