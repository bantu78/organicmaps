import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def load_geojson(name):
    return json.loads((ROOT / "data" / "reference" / name).read_text(encoding="utf-8"))


class PotoPotoBoundaryCandidateDataTests(unittest.TestCase):
    def test_official_area_is_fixed_and_osm_polygon_is_search_only(self):
        data = json.loads(
            (ROOT / "data" / "map" / "poto_poto_osm_boundary_review.geojson").read_text(encoding="utf-8")
        )
        props = data["features"][0]["properties"]
        self.assertEqual(props["official_area_km2"], 9.32)
        self.assertEqual(props["official_area_status"], "validated_by_law")
        self.assertEqual(props["boundary_status"], "search_mask_only_not_legal_boundary")

    def test_cfco_railway_segment_has_both_bridge_intersections(self):
        data = load_geojson("poto_poto_railway_legal_segment_candidate.geojson")
        props = data["metadata"]
        self.assertEqual(props["official_area_km2"], 9.32)
        self.assertEqual(props["railway_way_id"], 277878972)
        self.assertEqual(props["legal_crossing_node_id"], 4551536266)
        self.assertEqual(props["approximate_length_m"], 723)
        self.assertEqual(len(props["pont_du_centenaire_bridge_intersections"]), 2)
        line = next(f for f in data["features"] if f["properties"]["feature_role"] == "railway_segment_candidate")
        self.assertEqual(line["geometry"]["type"], "LineString")
        self.assertEqual(line["geometry"]["coordinates"][0], [15.270824, -4.2619835])
        self.assertEqual(line["geometry"]["coordinates"][-1], [15.264467704030066, -4.2614955810724435])

    def test_madoukou_reaches_rue_des_balaris_crossing_candidate(self):
        data = load_geojson("poto_poto_madoukou_balaris_boundary_candidate.geojson")
        meta = data["metadata"]
        self.assertEqual(meta["legal_component_id"], 6)
        self.assertEqual(meta["madoukou_waterway_way_id"], 361735130)
        self.assertEqual(meta["rue_des_balaris_way_id"], 331592700)
        self.assertEqual(meta["madoukou_waterway_endpoint_node_id"], 253180464)
        self.assertEqual(meta["rue_des_balaris_crossing_node_id"], 3431715803)
        self.assertEqual(meta["approximate_river_length_m"], 1035)
        self.assertLessEqual(meta["crossing_bridge_waterway_nearest_distance_m"], 17)
        self.assertEqual(meta["boundary_status"], "candidate_geometry_not_legally_validated")

    def test_rue_des_balaris_segment_candidate(self):
        data = load_geojson("poto_poto_rue_des_balaris_boundary_candidate.geojson")
        meta = data["metadata"]
        self.assertEqual(meta["legal_component_id"], 7)
        self.assertEqual(meta["osm_way_id"], 331592700)
        self.assertEqual(meta["approximate_length_m"], 395)
        line = next(f for f in data["features"] if f["properties"]["feature_role"] == "legal_boundary_road_segment_candidate")
        self.assertEqual(len(line["geometry"]["coordinates"]), 15)
        self.assertEqual(line["geometry"]["coordinates"][0], [15.2899355, -4.2594856])
        self.assertEqual(line["geometry"]["coordinates"][-1], [15.2892405, -4.262933])

    def test_gare_pv_connector_is_partial_and_gap_is_preserved(self):
        data = load_geojson("poto_poto_gare_pv_connector_partial_candidate.geojson")
        meta = data["metadata"]
        self.assertEqual(meta["legal_component_id"], 8)
        self.assertEqual(meta["approach_way_id"], 23500533)
        self.assertEqual(meta["approach_start_node_id"], 435983986)
        self.assertEqual(meta["approach_end_node_id"], 3309605670)
        self.assertEqual(meta["approximate_approach_length_m"], 325)
        self.assertEqual(meta["nearest_roundabout_way_id"], 422488340)
        self.assertAlmostEqual(meta["approximate_gap_to_roundabout_m"], 193.3, places=1)
        self.assertEqual(meta["boundary_status"], "partial_approach_only_missing_connection_not_legally_validated")
        approach = next(f for f in data["features"] if f["properties"]["feature_role"] == "unnamed_road_approach_candidate")
        self.assertEqual(len(approach["geometry"]["coordinates"]), 6)
        self.assertEqual(approach["geometry"]["coordinates"][0], [15.2892405, -4.262933])
        self.assertEqual(approach["geometry"]["coordinates"][-1], [15.2914283, -4.260992])
        branch = next(f for f in data["features"] if f["properties"]["feature_role"] == "non_continuing_residential_branch")
        self.assertEqual(branch["properties"]["osm_way_id"], 324237858)

    def test_rue_lenine_chain_reaches_madoukou_bridge(self):
        data = load_geojson("poto_poto_rue_lenine_madoukou_boundary_candidate.geojson")
        meta = data["metadata"]
        self.assertEqual(meta["official_area_km2"], 9.32)
        self.assertEqual(meta["road_way_chain"], [23500640, 336089344, 336089339, 336089343])
        self.assertEqual(meta["railway_crossing_node_id"], 4551536266)
        self.assertEqual(meta["madoukou_bridge_way_id"], 336089343)
        self.assertEqual(meta["madoukou_waterway_way_id"], 1209618434)
        self.assertEqual(meta["approximate_road_chain_length_m"], 1733)
        self.assertLessEqual(meta["bridge_to_waterway_nearest_distance_m"], 6)
        self.assertEqual(meta["boundary_status"], "candidate_geometry_not_legally_validated")
        line = next(f for f in data["features"] if f["properties"]["feature_role"] == "legal_boundary_road_segment_candidate")
        self.assertEqual(line["geometry"]["type"], "LineString")
        self.assertEqual(len(line["geometry"]["coordinates"]), 34)
        self.assertEqual(line["geometry"]["coordinates"][0], [15.270824, -4.2619835])
        self.assertEqual(line["geometry"]["coordinates"][-1], [15.283274, -4.2525683])


if __name__ == "__main__":
    unittest.main()
