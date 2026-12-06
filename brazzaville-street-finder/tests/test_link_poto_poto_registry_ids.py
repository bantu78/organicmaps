import unittest
from src.link_poto_poto_registry_ids import build_crosswalk, normalize_name


class RegistryCrosswalkTests(unittest.TestCase):
    def test_normalization_ignores_accents_punctuation_and_case(self):
        self.assertEqual(normalize_name("Avenue Félix Éboué"), normalize_name("avenue felix-eboue"))

    def test_unique_exact_name_is_linked_without_promoting_geometry(self):
        rows = build_crosswalk(
            [{"entry_id": "PPT-1", "observed_name": "Rue Étoile", "canonical_name": "Rue Étoile"}],
            [{"street_id": "ST-1", "name": "Rue Etoile", "identity_status": "candidate"}],
        )
        self.assertEqual(rows[0]["street_id"], "ST-1")
        self.assertEqual(rows[0]["match_status"], "exact_unique_name_match")
        self.assertEqual(rows[0]["geometry_status"], "missing")
        self.assertEqual(rows[0]["map_status"], "not_map_ready")

    def test_duplicate_master_names_are_held_for_manual_review(self):
        rows = build_crosswalk(
            [{"entry_id": "PPT-2", "observed_name": "Rue Enyelle", "canonical_name": "Rue Enyelle"}],
            [
                {"street_id": "ST-2", "name": "Rue Enyelle", "identity_status": "candidate"},
                {"street_id": "ST-3", "name": "Rue Enyelle", "identity_status": "candidate"},
            ],
        )
        self.assertEqual(rows[0]["match_status"], "ambiguous_duplicate_master_name")
        self.assertEqual(rows[0]["street_id"], "")
        self.assertEqual(rows[0]["candidate_street_ids"], "ST-2;ST-3")

    def test_unmatched_names_are_not_fuzzy_merged(self):
        rows = build_crosswalk(
            [{"entry_id": "PPT-3", "observed_name": "Rue de Kinkala", "canonical_name": "Rue de Kinkala"}],
            [{"street_id": "ST-4", "name": "Rue Kinkala", "identity_status": "candidate"}],
        )
        self.assertEqual(rows[0]["match_status"], "no_exact_name_match")
        self.assertEqual(rows[0]["street_id"], "")

    def test_duplicate_inventory_ids_are_rejected(self):
        items = [
            {"entry_id": "PPT-4", "canonical_name": "Rue A"},
            {"entry_id": "PPT-4", "canonical_name": "Rue B"},
        ]
        with self.assertRaises(ValueError):
            build_crosswalk(items, [])


if __name__ == "__main__":
    unittest.main()
