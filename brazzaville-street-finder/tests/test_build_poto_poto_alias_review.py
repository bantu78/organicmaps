import unittest
from src.build_poto_poto_alias_review import build

def feature(wid,name,coords=None):
    return {"type":"Feature","id":f"way/{wid}","geometry":{"type":"LineString","coordinates":coords or [[15.2,-4.2],[15.201,-4.2]]},"properties":{"osm_id":str(wid),"name":name,"highway":"residential"}}

class AliasReviewTests(unittest.TestCase):
    def test_builds_separate_unverified_alias_layer_and_deduplicates_primary(self):
        roads={"type":"FeatureCollection","features":[
            feature(1,"Rue de Maya-Maya"),feature(2,"Rue Kinkala"),
            feature(3,"Avenue de la Pointe Hollandaise"),feature(4,"Rue Dispensaire")]}
        primary={"type":"FeatureCollection","features":[{"type":"Feature","properties":{"osm_way_id":"1"}}]}
        geo,rows,summary,kml=build(roads,primary)
        self.assertEqual(len(geo["features"]),3)
        self.assertEqual(summary["excluded_as_primary_duplicates"],1)
        self.assertEqual(summary["validated_count"],0)
        self.assertTrue(all(r["alias_status"]=="possible_alias_unverified" for r in rows))
        self.assertIn(b"revue seulement",kml.lower())

    def test_does_not_promote_or_infer_missing_alias(self):
        geo,rows,summary,kml=build({"type":"FeatureCollection","features":[]},None)
        self.assertEqual(len(geo["features"]),0)
        self.assertEqual(summary["validated_count"],0)
        self.assertTrue(summary["all_pending"])

    def test_rejects_invalid_geometry(self):
        roads={"type":"FeatureCollection","features":[feature(1,"Rue Kinkala",[[15.2,-4.2]])]}
        with self.assertRaises(ValueError): build(roads,None)

if __name__=="__main__": unittest.main()
