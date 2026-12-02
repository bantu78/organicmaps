import unittest

from src.validate_claims import validate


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

    def test_confidence_must_be_between_zero_and_one(self):
        claim = dict(self.claim, confidence="1.5")
        self.assertTrue(any("confidence" in e for e in validate(self.roads, [claim])))


if __name__ == "__main__":
    unittest.main()
