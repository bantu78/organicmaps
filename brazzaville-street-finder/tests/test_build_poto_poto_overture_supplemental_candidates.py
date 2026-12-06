import unittest
import xml.etree.ElementTree as ET

from src.build_poto_poto_overture_supplemental_candidates import build_supplemental_candidates


def way(wid, coords, name="Rue Exemple"):
    return {
        "type": "Feature",
        "id": f"way/{wid}",
        "geometry": {"type": "LineString", "coordinates": coords},
        "properties": {"osm_id": str(wid), "name": name, "highway": "residential"},
    }


def exact_row(entry="PPT-071", ids="w100@3;w101@2", canonical="Rue Exemple"):
    return {
        "entry_id": entry,
        "canonical_name": canonical,
        "overture_exact_name_match": canonical,
        "overture_candidate_count": str(len(ids.split(";"))),
        "source_osm_record_ids": ids,
        "review_status": "exact_name_candidate_spatial_review_required",
        "decision": "Do not promote to Poto-Poto",
    }


class SupplementalOvertureCandidateTests(unittest.TestCase):
    def test_builds_unclipped_review_only_geometry_and_topology(self):
        roads = {
            "type": "FeatureCollection",
            "features": [
                way(100, [[15.25, -4.27], [15.2501, -4.27]]),
                way(101, [[15.2501, -4.27], [15.2502, -4.27]]),
            ],
        }
        collection, rows, topology, summary, kml = build_supplemental_candidates(
            roads, [exact_row()]
        )
        self.assertEqual(len(collection["features"]), 2)
        self.assertEqual(len(rows), 2)
        self.assertEqual(topology[0]["connected_components_at_2m"], 1)
        self.assertEqual(summary["validated_features"], 0)
        self.assertTrue(summary["all_features_remain_review_required"])
        self.assertTrue(all(f["properties"]["map_status"] == "review_required" for f in collection["features"]))
        self.assertTrue(all(f["properties"]["geometry_status"] == "supplemental_candidate_review_required" for f in collection["features"]))
        self.assertIn(b"REVUE SEULEMENT", kml)
        ET.fromstring(kml)

    def test_skips_non_exact_rows_and_reuses_primary_candidates_without_duplication(self):
        roads = {"type": "FeatureCollection", "features": [
            way(100, [[15.25, -4.27], [15.2501, -4.27]]),
            way(101, [[15.251, -4.27], [15.2511, -4.27]]),
        ]}
        rows = [
            exact_row(ids="w100@3"),
            {
                "entry_id": "PPT-074",
                "canonical_name": "Rue Maya-Maya",
                "overture_exact_name_match": "",
                "source_osm_record_ids": "",
                "review_status": "alias_candidate_review_required",
            },
        ]
        primary = {"type": "FeatureCollection", "features": [
            {"type": "Feature", "properties": {"osm_way_id": "100"}}
        ]}
        collection, way_rows, topology, summary, _ = build_supplemental_candidates(roads, rows, primary)
        self.assertEqual(collection["features"], [])
        self.assertEqual(way_rows, [])
        self.assertEqual(summary["reused_primary_candidate_way_ids"], 1)
        self.assertEqual(summary["new_supplemental_way_ids"], 0)

    def test_rejects_a_way_assigned_to_two_inventory_entries(self):
        roads = {"type": "FeatureCollection", "features": [
            way(100, [[15.25, -4.27], [15.2501, -4.27]])
        ]}
        with self.assertRaisesRegex(ValueError, "assigned to multiple"):
            build_supplemental_candidates(
                roads, [exact_row(entry="PPT-071", ids="w100@3"), exact_row(entry="PPT-072", ids="w100@3")]
            )

    def test_rejects_missing_original_way_geometry(self):
        roads = {"type": "FeatureCollection", "features": []}
        with self.assertRaisesRegex(ValueError, "geometries missing"):
            build_supplemental_candidates(roads, [exact_row(ids="w999@1")])


if __name__ == "__main__":
    unittest.main()
