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
        self.assertEqual(len(props["pont_du_centenaire_bridge_intersections"]), 2)
        line = next(f for f in data["features"] if f["properties"]["feature_role"] == "railway_segment_candidate")
        self.assertEqual(line["geometry"]["type"], "LineString")
        self.assertEqual(line["geometry"]["coordinates"][0], [15.270824, -4.2619835])
        self.assertEqual(line["geometry"]["coordinates"][-1], [15.264467704030066, -4.2614955810724435])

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
