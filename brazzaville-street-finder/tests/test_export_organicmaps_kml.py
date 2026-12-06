import json
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from src.export_organicmaps_kml import KML_NS, export_geojson_to_kml


def tag(name: str) -> str:
    return f"{{{KML_NS}}}{name}"


class ExportOrganicMapsKmlTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.input_path = self.root / "streets.geojson"
        self.output_path = self.root / "streets.kml"

    def tearDown(self) -> None:
        self.temp.cleanup()

    def write_geojson(self, features: list[dict]) -> None:
        self.input_path.write_text(
            json.dumps({"type": "FeatureCollection", "features": features}),
            encoding="utf-8",
        )

    def test_exports_only_validated_map_ready_lines(self) -> None:
        self.write_geojson([
            {
                "type": "Feature",
                "id": "PPT-001",
                "properties": {
                    "street_id": "ST-BZV-0001",
                    "name": "Rue Bomitaba",
                    "map_status": "ready",
                    "geometry_status": "validated",
                    "source_attribution": "Journal officiel 1960; OSM way checked",
                    "locality": "Poto-Poto 2",
                },
                "geometry": {
                    "type": "LineString",
                    "coordinates": [[15.28, -4.25], [15.281, -4.251]],
                },
            },
            {
                "type": "Feature",
                "id": "PPT-002",
                "properties": {
                    "street_id": "ST-BZV-0002",
                    "name": "Rue non vérifiée",
                    "map_status": "not_map_ready",
                    "geometry_status": "missing",
                },
                "geometry": None,
            },
        ])

        count = export_geojson_to_kml(self.input_path, self.output_path)
        root = ET.parse(self.output_path).getroot()
        placemarks = root.findall(f".//{tag('Placemark')}")

        self.assertEqual(count, 1)
        self.assertEqual(len(placemarks), 1)
        self.assertEqual(placemarks[0].findtext(tag("name")), "Rue Bomitaba")
        coords = placemarks[0].findtext(f".//{tag('coordinates')}")
        self.assertEqual(coords, "15.2800000,-4.2500000,0 15.2810000,-4.2510000,0")

    def test_exports_multilinestring_as_multi_geometry(self) -> None:
        self.write_geojson([{
            "type": "Feature",
            "id": "PPT-003",
            "properties": {
                "street_id": "ST-BZV-0003",
                "name": "Rue à plusieurs tronçons",
                "map_status": "ready",
                "geometry_status": "validated",
                "source_attribution": "Official cadastral plan",
            },
            "geometry": {
                "type": "MultiLineString",
                "coordinates": [
                    [[15.28, -4.25], [15.281, -4.251]],
                    [[15.282, -4.252], [15.283, -4.253]],
                ],
            },
        }])

        self.assertEqual(export_geojson_to_kml(self.input_path, self.output_path), 1)
        root = ET.parse(self.output_path).getroot()
        multi = root.find(f".//{tag('MultiGeometry')}")
        self.assertIsNotNone(multi)
        self.assertEqual(len(multi.findall(tag("LineString"))), 2)

    def test_refuses_to_create_empty_kml(self) -> None:
        self.write_geojson([])
        with self.assertRaisesRegex(ValueError, "No map-ready street geometries"):
            export_geojson_to_kml(self.input_path, self.output_path)
        self.assertFalse(self.output_path.exists())

    def test_rejects_invalid_coordinates(self) -> None:
        self.write_geojson([{
            "type": "Feature",
            "id": "PPT-004",
            "properties": {
                "street_id": "ST-BZV-0004",
                "name": "Rue aux coordonnées invalides",
                "map_status": "ready",
                "geometry_status": "validated",
                "source_attribution": "Official map",
            },
            "geometry": {
                "type": "LineString",
                "coordinates": [[400, -4.25], [401, -4.251]],
            },
        }])
        with self.assertRaisesRegex(ValueError, "outside WGS84 bounds"):
            export_geojson_to_kml(self.input_path, self.output_path)


if __name__ == "__main__":
    unittest.main()
