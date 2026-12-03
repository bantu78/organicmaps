import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.collect_overture import (
    extract_names,
    parse_bbox,
    parse_feature_collection,
)


class CollectOvertureTests(unittest.TestCase):
    def test_bbox_validation_uses_west_south_east_north(self):
        self.assertEqual(parse_bbox("15.1,-4.4,15.45,-4.1"), (15.1, -4.4, 15.45, -4.1))
        # Reversed coordinate order can still be a valid bbox elsewhere on Earth.
        # Reject actual invalid bounds instead of assuming this parser is city-specific.
        with self.assertRaises(Exception):
            parse_bbox("15.1,-4.4,15.45,-4.5")
        with self.assertRaises(Exception):
            parse_bbox("15.1,-91,15.45,-4.1")
        with self.assertRaises(Exception):
            parse_bbox("15.1,-4.4,15.1,-4.1")

    def test_extract_names_keeps_primary_and_variants(self):
        primary, variants = extract_names({
            "primary": "Rue Mongo",
            "common": ["Mongo Street"],
            "rules": [{"value": "Rue du Marché", "variant": "common"}],
        })
        self.assertEqual(primary, "Rue Mongo")
        self.assertEqual(variants, ["Mongo Street", "Rue du Marché"])

    def test_parse_keeps_gers_id_sources_and_geometry(self):
        feature = {
            "type": "Feature",
            "id": "gers-123",
            "geometry": {"type": "LineString", "coordinates": [[15.2, -4.2], [15.3, -4.3]]},
            "properties": {
                "id": "gers-123",
                "version": 7,
                "subtype": "road",
                "class": "residential",
                "names": {"primary": "Rue Mongo", "common": ["Mongo Street"]},
                "sources": [{"dataset": "OpenStreetMap", "record_id": "w123@4"}],
                "bbox": {"xmin": 15.2, "ymin": -4.3, "xmax": 15.3, "ymax": -4.2},
            },
        }
        rows, features = parse_feature_collection({"type": "FeatureCollection", "features": [feature]})
        self.assertEqual(rows[0]["overture_id"], "gers-123")
        self.assertEqual(rows[0]["primary_name"], "Rue Mongo")
        self.assertIn("OpenStreetMap", rows[0]["sources_json"])
        self.assertEqual(features[0], feature)
        self.assertEqual(json.loads(rows[0]["geometry_json"])["type"], "LineString")

    def test_rejects_duplicate_ids_and_non_line_geometry(self):
        feature = {
            "type": "Feature", "id": "x",
            "geometry": {"type": "LineString", "coordinates": [[0, 0], [1, 1]]},
            "properties": {"id": "x"},
        }
        with self.assertRaises(ValueError):
            parse_feature_collection({"type": "FeatureCollection", "features": [feature, feature]})
        bad = dict(feature, geometry={"type": "Point", "coordinates": [0, 0]})
        with self.assertRaises(ValueError):
            parse_feature_collection({"type": "FeatureCollection", "features": [bad]})


if __name__ == "__main__":
    unittest.main()
