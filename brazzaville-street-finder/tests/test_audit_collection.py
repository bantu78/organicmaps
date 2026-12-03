import json
import tempfile
import unittest
from pathlib import Path

from src.audit_collection import audit_collection


class AuditCollectionTests(unittest.TestCase):
    def make_run(self, root: Path):
        roads = root / "roads"
        results = root / "results"
        roads.mkdir(parents=True)
        results.mkdir()
        features = [
            {
                "type": "Feature", "id": "way/1",
                "geometry": {"type": "LineString", "coordinates": [[15.2, -4.2], [15.21, -4.21]]},
                "properties": {"osm_id": "1", "highway": "residential", "name": "Rue Exemple"},
            },
            {
                "type": "Feature", "id": "way/2",
                "geometry": {"type": "LineString", "coordinates": [[15.22, -4.22], [15.23, -4.23]]},
                "properties": {"osm_id": "2", "highway": "service"},
            },
        ]
        (roads / "brazzaville_roads.geojson").write_text(json.dumps({"type": "FeatureCollection", "features": features}), encoding="utf-8")
        headers = "osm_id,name,name_fr,official_name,alt_name,loc_name,old_name,ref,highway,surface,source,all_tags\n"
        rows = "1,Rue Exemple,,,,,,,residential,,,,\n2,,,,,,,,service,,,,\n"
        (roads / "brazzaville_roads.csv").write_text(headers + rows, encoding="utf-8")
        (results / "unnamed_roads.csv").write_text(headers + "2,,,,,,,,service,,,,\n", encoding="utf-8")
        metadata = {"source": "OSM", "endpoint": "test", "ways_total": 2, "ways_without_name": 1}
        (roads / "source_metadata.json").write_text(json.dumps(metadata), encoding="utf-8")

    def test_valid_collection_passes_and_writes_report(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "run"
            self.make_run(root)
            report = audit_collection(root)
            self.assertEqual(report["status"], "PASS")
            self.assertEqual(report["metrics"]["unnamed_segments"], 1)
            self.assertTrue((root / "audit_report.md").exists())
            self.assertTrue((root / "audit_report.json").exists())

    def test_duplicate_osm_ids_fail(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "run"
            self.make_run(root)
            p = root / "roads" / "brazzaville_roads.geojson"
            data = json.loads(p.read_text(encoding="utf-8"))
            data["features"][1]["properties"]["osm_id"] = "1"
            p.write_text(json.dumps(data), encoding="utf-8")
            report = audit_collection(root)
            self.assertEqual(report["status"], "FAIL")
            self.assertEqual(report["metrics"]["duplicate_osm_ids"], 1)

    def test_bad_geometry_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "run"
            self.make_run(root)
            p = root / "roads" / "brazzaville_roads.geojson"
            data = json.loads(p.read_text(encoding="utf-8"))
            data["features"][0]["geometry"] = {"type": "Point", "coordinates": [15.2, -4.2]}
            p.write_text(json.dumps(data), encoding="utf-8")
            report = audit_collection(root)
            self.assertEqual(report["status"], "FAIL")
            self.assertEqual(report["metrics"]["invalid_geometries"], 1)


if __name__ == "__main__":
    unittest.main()
