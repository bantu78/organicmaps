# External-source review of Overture street-name candidates

**Review date:** 2026-12-03  
**Branch:** `agent/brazzaville-street-finder`

## Purpose and method

This pass checks the 21 candidate labels previously extracted from Overture/OSM differences against external web sources, Congolese official documents, local reporting, business address pages, directories, and map listings. Search results were followed by direct page reads for the 1975 decree, the 2017 commercial-register extract, the ADIAC article, and the JMM-Partners contact page.

This is a **candidate evidence review**, not a final street registry update. An address establishes an address anchor, not the road's complete geometry, endpoints, or every arrondissement crossed. Map indexes such as GeoView and OpenAlfa may republish OSM-derived data and therefore are not treated as independent corroboration.

## Main findings

### Stronger address/document evidence

- **Rue Biza:** an official Congolese decree dated 23 May 1975 records a resident at 1160 Rue Biza, Makélékélé, Brazzaville. This is historical official evidence of the street name and locality; current geometry still needs checking.
- **Rue du 5 Février:** a commercial-register extract from the Tribunal de Commerce de Brazzaville records a company at 02 Rue du 5 février, Poto-Poto, Brazzaville.
- **Rue Mouali:** ADIAC's article dated 13 January 2014 explicitly places an event at 4 Rue Mouali, Mikalou.
- **Rue Madzoua:** multiple current business/legal pages give addresses on Rue Madzoua in Kinsoundi, Makélékélé.
- **Rue Bangala:** several address references and a local publication place Rue Bangala in Poto-Poto. Do not merge with Avenue Bangala; the road-type discrepancy remains open.
- **Rue des Balaris, Rue Ngafoula, Rue Mbokos, Rue Massoukou, Avenue Mayama, Avenue de la Météo, Rue Père Dréan, Boulevard Alfred Raôul:** one or more address/map listings provide useful locality anchors. These should be checked against road geometry before any locality assignment is generalized.

### Ambiguous or weak candidates

- **Avenue du Marché:** mentions refer to both Dix-Francs and Sukissa. Because this is a generic name, these may be distinct roads; do not merge.
- **Avenue Ntembé, Rue Mère Essengo Joséphine, Contour des Ecoles, Avenue de la Frontière:** results in this pass are primarily OSM-derived map indexes or directory examples, not independent evidence.
- **Vieux Pont du Djoué:** the map result is a bridge/landmark or Route du Djoué, not a confirmed street name.
- **rue école** and **Avenue Général Moigny:** no independent address or documentary evidence was found in this pass.

## Decisions

1. Do not bulk-add candidates to `streets.csv` based only on this review.
2. Preserve each candidate and its evidence URL in `external_source_candidate_review.csv`.
3. Promote only after checking exact road identity, locality, and geometry; retain conflicts as separate records.
4. For streets with several locality anchors, store multiple locality associations only after map evidence supports the actual alignment.

## Important limitations

- Search results and map listings can be stale, duplicated, or derived from OSM.
- Business addresses are point evidence, not complete street geometry.
- A historical official address proves use of a street name at that time, not necessarily its current route.
- No street endpoints or arrondissement-wide coverage totals are inferred in this review.
