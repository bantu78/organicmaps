import csv
import json
import tempfile
import unittest
from pathlib import Path
from src.link_poto_poto_inventory import link_candidates, write_outputs


class LinkPotoPotoInventoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.inventory = self.root / "inventory.csv"
        self.candidates = self.root / "candidates.geojson"
        self.out_geo = self.root / "linked.geojson"
        self.out_csv = self.root / "crosswalk.csv"
        rows = []
        for i in range(1, 65):
            rows.append({
                "entry_id": f"PPT-{i:03d}",
                "canonical_name": (
                    "Avenue du Cardinal Émile Biayenda (ex-Foch)" if i == 18
                    else "Avenue du Sergent Malamine" if i == 21
                    else f"Rue de Test {i}"
                ),
                "entry_group": "osm_named_segments",
            })
        with self.inventory.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=["entry_id", "canonical_name", "entry_group"])
            writer.writeheader()
            writer.writerows(rows)
        names = [
            ("PPT-018-A", "Avenue du Cardinal Émile Biayenda", "101"),
            ("PPT-018-B", "Avenue du Cardinal Émile Biayenda (ex Avenue du Maréchal Foch)", "102"),
            ("PPT-021", "Avenue Sergent Malamine", "103"),
            ("PPT-001", "Rue de Test 1", "104"),
            ("UNMATCHED", "Rue non répertoriée", "105"),
        ]
        features = []
        for fid, name, way in names:
            features.append({
                "type": "Feature", "id": fid,
                "properties": {
                    "candidate_id": fid, "osm_way_id": way, "name": name,
                    "map_status": "review_required",
                    "geometry_status": "candidate_clipped_to_unverified_relation",
                    "warning": "Unverified boundary",
                    "source_attribution": "© OpenStreetMap contributors, ODbL 1.0",
                },
                "geometry": {"type": "LineString", "coordinates": [[15.28, -4.25], [15.281, -4.251]]},
            })
        self.candidates.write_text(json.dumps({"type": "FeatureCollection", "features": features}), encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def test_matches_normalized_names_and_explicit_aliases(self):
        linked, crosswalk = link_candidates(self.inventory, self.candidates)
        self.assertEqual(len(linked["features"]), 4)
        self.assertEqual(linked["metadata"]["unmatched_osm_name_count"], 1)
        self.assertEqual(linked["metadata"]["linked_inventory_identity_count"], 3)
        self.assertEqual(
            {f["properties"]["street_entry_id"] for f in linked["features"]},
            {"PPT-001", "PPT-018", "PPT-021"},
        )
        self.assertTrue(all(f["properties"]["map_status"] == "review_required" for f in linked["features"]))
        self.assertTrue(all(f["properties"]["geometry_status"] == "candidate_clipped_to_unverified_relation" for f in linked["features"]))

    def test_crosswalk_and_linked_geojson_are_written(self):
        linked, crosswalk = link_candidates(self.inventory, self.candidates)
        write_outputs(linked, crosswalk, self.out_geo, self.out_csv)
        saved = json.loads(self.out_geo.read_text(encoding="utf-8"))
        with self.out_csv.open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
        self.assertEqual(len(saved["features"]), 4)
        self.assertEqual(len(rows), 65)
        self.assertEqual(sum(r["map_status"] == "unmatched_name" for r in rows), 1)


if __name__ == "__main__":
    unittest.main()
