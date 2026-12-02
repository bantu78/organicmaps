import tempfile
import unittest
from pathlib import Path

from src.collect_sources import CITY_ADMIN_LEVEL, CITY_BOUNDARY_RELATION_ID, QUERY, has_usable_name, parse_overpass
from src.validate_claims import REQUIRED, read_csv, validate


class ValidateClaimsTests(unittest.TestCase):
    def setUp(self):
        self.roads = [{"osm_id": "123"}, {"osm_id": "456"}]
        self.claim = {
            "proposed_name": "Rue Exemple",
            "osm_way_id": "123",
            "evidence_type": "official_map",
            "evidence_title": "Plan municipal",
            "evidence_url_or_file": "evidence/plan.pdf",
            "location_description": "Segment au nord du carrefour",
            "confidence": "0.9",
            "review_status": "accepted",
            "review_notes": "Vérifié manuellement",
        }

    def test_complete_accepted_claim_is_valid(self):
        self.assertEqual(validate(self.roads, [self.claim]), [])

    def test_unknown_road_id_is_rejected(self):
        claim = dict(self.claim, osm_way_id="999")
        self.assertTrue(any("absent du fichier" in e for e in validate(self.roads, [claim])))

    def test_accepted_claim_requires_evidence(self):
        claim = dict(self.claim, evidence_url_or_file="")
        self.assertTrue(any("doit avoir une preuve" in e for e in validate(self.roads, [claim])))

    def test_accepted_claim_requires_evidence_type(self):
        claim = dict(self.claim, evidence_type="")
        self.assertTrue(any("evidence_type" in e for e in validate(self.roads, [claim])))

    def test_confidence_must_be_between_zero_and_one(self):
        claim = dict(self.claim, confidence="1.5")
        self.assertTrue(any("confidence" in e for e in validate(self.roads, [claim])))

    def test_duplicate_claim_is_rejected(self):
        self.assertTrue(any("dupliquée" in e for e in validate(self.roads, [self.claim, self.claim])))

    def test_empty_claim_list_is_valid(self):
        self.assertEqual(validate(self.roads, []), [])

    def test_csv_reader_checks_headers_even_when_no_rows(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "claims.csv"
            path.write_text(",".join(sorted(REQUIRED)) + "\n", encoding="utf-8")
            self.assertEqual(read_csv(path, REQUIRED), [])

    def test_csv_reader_rejects_missing_headers(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "claims.csv"
            path.write_text("proposed_name,osm_way_id\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                read_csv(path, REQUIRED)


class OverpassParsingTests(unittest.TestCase):
    def test_recognizes_alternate_name_fields_as_named(self):
        for field in ("name", "name_fr", "official_name", "alt_name", "loc_name", "old_name"):
            with self.subTest(field=field):
                self.assertTrue(has_usable_name({field: "Rue Exemple"}))

    def test_blank_name_fields_remain_unnamed(self):
        self.assertFalse(has_usable_name({"name": " ", "name_fr": "", "official_name": ""}))

    def test_reference_code_alone_is_not_a_street_name(self):
        self.assertFalse(has_usable_name({"ref": "N2"}))

    def test_query_uses_verified_commune_relation_not_guessed_admin_level(self):
        self.assertEqual(CITY_BOUNDARY_RELATION_ID, 16370691)
        self.assertEqual(CITY_ADMIN_LEVEL, "5")
        self.assertIn("relation(16370691)", QUERY)
        self.assertIn("map_to_area", QUERY)
        self.assertNotIn('admin_level"="6"', QUERY)

    def test_parses_road_geometry_and_tags(self):
        payload = {"elements": [{
            "type": "way", "id": 123,
            "geometry": [{"lon": 15.2, "lat": -4.2}, {"lon": 15.21, "lat": -4.21}],
            "tags": {"highway": "residential", "name": "Rue Exemple"},
        }]}
        rows, features = parse_overpass(payload)
        self.assertEqual(rows[0]["osm_id"], "123")
        self.assertEqual(rows[0]["name"], "Rue Exemple")
        self.assertEqual(features[0]["geometry"]["coordinates"][0], [15.2, -4.2])

    def test_skips_non_way_and_incomplete_geometry(self):
        payload = {"elements": [
            {"type": "node", "id": 1},
            {"type": "way", "id": 2, "geometry": [{"lon": 1, "lat": 2}], "tags": {}},
        ]}
        self.assertEqual(parse_overpass(payload), ([], []))

    def test_rejects_invalid_overpass_payload(self):
        with self.assertRaises(ValueError):
            parse_overpass({"remark": "server error"})


if __name__ == "__main__":
    unittest.main()
