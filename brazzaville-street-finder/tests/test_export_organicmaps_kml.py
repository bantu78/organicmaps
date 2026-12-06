import json
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from src.export_organicmaps_kml import KML_NS, export_geojson_to_kml


def tag(name):
    return f"{{{KML_NS}}}{name}"


def feature(fid, entry_id, way_id, name, coords):
    return {
        "type": "Feature",
        "id": fid,
        "properties": {
            "candidate_id": fid, "osm_way_id": way_id,
            "street_entry_id": entry_id, "street_name_canonical": name, "name": name,
            "map_status": "review_required",
            "geometry_status": "candidate_clipped_to_unverified_relation",
            "warning": "OSM boundary area conflicts with legal area.",
            "source_attribution": "© OpenStreetMap contributors, ODbL 1.0",
        },
        "geometry": {"type": "LineString", "coordinates": coords},
    }


class ExportOrganicMapsKmlTests(unittest.TestCase):
    def test_groups_multiple_osm_ways_under_one_street_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, output = root/"linked.geojson", root/"review.kml"
            source.write_text(json.dumps({
                "type": "FeatureCollection",
                "features": [
                    feature("OSM-WAY-1", "PPT-001", "1", "Rue Test", [[15.28,-4.25],[15.281,-4.251]]),
                    feature("OSM-WAY-2", "PPT-001", "2", "Rue Test", [[15.282,-4.252],[15.283,-4.253]]),
                    feature("OSM-WAY-3", "PPT-002", "3", "Rue Autre", [[15.284,-4.254],[15.285,-4.255]]),
                ],
            }), encoding="utf-8")
            count = export_geojson_to_kml(source, output, review_candidates=True)
            xml = ET.parse(output).getroot()
            marks = xml.findall(f".//{tag('Placemark')}")
            self.assertEqual(count, 2)
            self.assertEqual(len(marks), 2)
            first = next(m for m in marks if "Rue Test" in m.findtext(tag("name")))
            self.assertEqual(len(first.findall(f".//{tag('LineString')}")), 2)
            self.assertIn("OSM way IDs: 1, 2", first.findtext(tag("description")))

    def test_regular_export_does_not_include_review_candidates(self):
        with tempfile.TemporaryDirectory() as tmp:
            source, output = Path(tmp)/"review.geojson", Path(tmp)/"normal.kml"
            source.write_text(json.dumps({"type":"FeatureCollection","features":[
                feature("OSM-WAY-1", "PPT-001", "1", "Rue Test", [[15.28,-4.25],[15.281,-4.251]])
            ]}), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "No eligible street geometries"):
                export_geojson_to_kml(source, output, review_candidates=False)
            self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
