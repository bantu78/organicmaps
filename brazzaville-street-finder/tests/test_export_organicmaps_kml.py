import json
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from src.export_organicmaps_kml import KML_NS, export_geojson_to_kml


def tag(name):
    return f"{{{KML_NS}}}{name}"


class ExportOrganicMapsKmlTests(unittest.TestCase):
    def test_review_candidates_are_explicitly_marked_and_exported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "candidates.geojson"
            output = root / "review.kml"
            source.write_text(json.dumps({
                "type": "FeatureCollection",
                "features": [{
                    "type": "Feature",
                    "id": "OSM-WAY-123",
                    "properties": {
                        "candidate_id": "OSM-WAY-123",
                        "osm_way_id": "123",
                        "name": "Rue Test",
                        "map_status": "review_required",
                        "geometry_status": "candidate_clipped_to_unverified_relation",
                        "warning": "Boundary mismatch; review required.",
                        "source_attribution": "© OpenStreetMap contributors, ODbL 1.0",
                    },
                    "geometry": {"type": "LineString", "coordinates": [[15.28,-4.25],[15.281,-4.251]]},
                }],
            }), encoding="utf-8")
            count = export_geojson_to_kml(source, output, review_candidates=True)
            tree = ET.parse(output)
            placemark = tree.find(f".//{tag('Placemark')}")
            self.assertEqual(count, 1)
            self.assertTrue(placemark.findtext(tag("name")).startswith("À VÉRIFIER"))
            self.assertIn("Boundary mismatch", placemark.findtext(tag("description")))

    def test_normal_export_does_not_include_review_candidates(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "candidates.geojson"
            output = root / "normal.kml"
            source.write_text(json.dumps({
                "type": "FeatureCollection",
                "features": [{
                    "type": "Feature",
                    "id": "OSM-WAY-123",
                    "properties": {
                        "candidate_id": "OSM-WAY-123", "osm_way_id": "123", "name": "Rue Test",
                        "map_status": "review_required",
                        "geometry_status": "candidate_clipped_to_unverified_relation",
                        "warning": "Boundary mismatch; review required.",
                        "source_attribution": "© OpenStreetMap contributors, ODbL 1.0",
                    },
                    "geometry": {"type": "LineString", "coordinates": [[15.28,-4.25],[15.281,-4.251]]},
                }],
            }), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "No eligible street geometries"):
                export_geojson_to_kml(source, output, review_candidates=False)
            self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
