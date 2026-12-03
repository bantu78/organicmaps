# Overture ↔ OSM comparison — 2026-12-03

## Status

Completed a provenance-based comparison between the Brazzaville OSM audit extract and the Overture Transportation segment export. This is a review dataset only: no street names, OSM geometries, or registry identities were overwritten or merged.

## Inputs

- OSM audit run: `47088458268`, retrieved 2026-12-03 10:41:55 UTC.
- OSM commune selection: relation `16370691`, Brazzaville, admin_level 5.
- OSM ways in audit: 15,657; named ways: 1,121; unnamed ways: 14,536.
- Overture export: run `47120951084`, Overture Transportation `segment`, release `2026-11-07`.
- Overture extraction envelope: `15.10,-4.40,15.45,-4.10` (west,south,east,north). This is a broad rectangle, not the legal commune boundary.

## Matching method

1. Restrict the Overture scan to features whose centroids fall within the coordinate extent of the OSM audit extract. This rectangle is used only to reduce the broad Overture envelope; it is not treated as the commune polygon.
2. Read each Overture feature's `sources[].record_id` and extract referenced OSM way IDs (for example `w12345@7`).
3. Join those IDs to the OSM ways in the audited Brazzaville extract.
4. Compare names while preserving source labels. No fuzzy-name join, nearest-road name propagation, automatic geometry merge, or registry insertion was performed.

## Results

- 15,639 of 15,657 OSM ways have at least one exact OSM source-ID reference in Overture (99.885%).
- All 1,121 OSM-named ways have a matching Overture source-ID reference.
- 14,518 OSM-unnamed ways have a matching Overture source-ID reference.
- 27 of those OSM-unnamed ways have an Overture primary name associated with the same source way ID. They represent 91 Overture segment features and 24 distinct labels.
- Three of the 24 labels already occur in the current 181-entry street candidate registry (accent/punctuation-normalized): Rue Hinda, Rue Saint Paul / Rue Saint-Paul, and Avenue Bouéta/Boueta Mbongo.
- The remaining 21 labels are not currently present as exact normalized names in that registry. They remain candidates only, not confirmed streets.
- Five source-way IDs have different names between the current OSM extract and Overture. Both labels are preserved in a conflict queue.
- 18 OSM ways have no exact Overture source-ID match in this export; all 18 are unnamed in the OSM extract.
- In the OSM coordinate-extent rectangle, 63,780 Overture features were scanned; 14,122 had a primary name. This is not a Brazzaville commune total because the rectangle extends beyond the administrative boundary.
- 44,632 Overture features in that scan cite at least one of the 15,639 OSM way IDs in the commune extract; 6,603 of those have a primary name. These are segments, not unique streets.

## Critical provenance warning

The Overture source metadata in this area is overwhelmingly OpenStreetMap-derived: 63,764 of the 63,780 scanned features cite OpenStreetMap, while 16 cite TomTom only. The 27 name candidates therefore show a difference between OSM-derived snapshots/tags, not independent corroboration. Overture's cited OSM source records carry update times ranging from 2018 to 2026, while the commune OSM extract was retrieved on 2026-12-03. Treat candidates as historical/tag discrepancies requiring another source (official document, address evidence, Google Maps visual review, or local testimony).

## Review files

- `data/evidence/overture_osm_name_candidates.csv`: 27 candidate source ways, Overture label, OSM source reference, update time, and registry exact-match check.
- `data/evidence/overture_osm_name_conflicts.csv`: five name conflicts. Keep both labels until reviewed.
- `data/evidence/overture_osm_unmatched_ways.csv`: 18 unnamed OSM ways with no exact Overture source reference.

## Decision

Do not bulk-add the 21 new labels to `streets.csv` yet. Review each candidate against independent documentary/address/map evidence, resolve aliases and street identity, and only then promote a candidate. Do not treat segment counts as street counts.

## Targeted Google Maps follow-up

A targeted exact-phrase search was performed for the 21 candidate labels not already present as exact normalized names in the 181-entry registry. This is a label-presence screen, not a complete map survey and not proof of absence.

- 2 direct road-label matches: `Boulevard Alfred Raôul` (displayed as `Bd Alfred Raôul`) and `Rue Massoukou Brazzaville`.
- 7 ambiguous results: `Avenue Ntembé` (search displayed `Rue Mayama`), `Contour des Ecoles` (suggested `Avenue des Écoles`), `Rue Bangala` (displayed `Avenue Bangala`), `Rue Mbokos` (business addresses only), `Rue Mouali` (church address only), `Rue du 5 Février` (displayed `Av. du 5 Février`), and `Vieux Pont du Djoué` (bridge/landmark result, not a street).
- 12 searches returned no direct road label/result. This does not establish that those roads do not exist.

The two direct matches still need independent documentary/address support before promotion to confirmed status. Type differences such as Rue/Avenue must not be normalized into aliases without evidence. Full row-by-row results are in `data/evidence/overture_googlemaps_candidate_review.csv`.

## External documentary and address evidence triage

A follow-up search found additional evidence for several labels. The row-level inventory and source URLs are in `data/evidence/overture_external_evidence_review.csv`.

Higher-value evidence:
- `Rue Biza`: Journal officiel address references in 1967 and 2021, plus a 2024 local press address in Makélékélé.
- `Rue Massoukou`: Journal officiel references in 1957, 1963, 1969 and 2026. References span Poto-Poto and Moungali; preserve locality-specific address anchors rather than assuming endpoints.
- `Rue Père Dréan`: Journal officiel 1970 address in Bacongo and a 2024 business address in the Pool area. These are separate anchors, not proof of continuous geometry.
- `Rue Madzoua`: published company contact address at 51 Rue Madzoua, Kinsoundi, Makélékélé.
- `Rue des Balaris`: business address at 4 Rue des Balaris in Pool, plus street-directory entries.
- `Rue Mbokos`: business/navigation address references at 69 and 71 Rue Mbokos.
- `Boulevard Alfred Raôul`: government ministry page and academic/local press references.

Directory-only or type-conflict leads:
- `Avenue Général Moigny`, `Avenue du Marché`, `Avenue Ntembé`, `Avenue Mayama`, and `Rue Bangala` appear in third-party street/map directories. Their underlying data provenance may overlap OSM and is not treated as independent confirmation.
- `Rue Bangala` appears in directories as Rue, while Google Maps displayed Avenue Bangala.
- `Rue du 5 Février` differs from the historical document's `Avenue du 5 Février 1979`; preserve the distinction pending review.
- `Vieux Pont du Djoué` is a bridge/landmark result, not a street candidate.

No direct Brazzaville evidence was found in this search batch for `Avenue de la Frontière`, `Avenue de la Météo`, `Contour des Ecoles`, `Rue Mère Essengo Joséphine`, `Rue Ngafoula`, or `rue école`. This is a search limitation, not evidence of non-existence.

## Promotion policy

Do not promote candidates to confirmed status solely from Overture or a third-party street directory. Official gazette entries and published business addresses establish address anchors; verify the street label, locality, aliases, and geometry separately. A street can have address anchors in more than one arrondissement without proving that the segments form one continuous street.

## Registry update

Added eight evidence-backed entries as **candidates**, not confirmed streets, in `data/registry/streets.csv`:
- `ST-BZV-0182` Boulevard Alfred Raôul
- `ST-BZV-0183` Rue Biza
- `ST-BZV-0184` Rue Père Dréan
- `ST-BZV-0185` Rue Madzoua
- `ST-BZV-0186` Rue des Balaris
- `ST-BZV-0187` Rue Mbokos
- `ST-BZV-0188` Avenue Mayama (kept separate from existing Rue Mayama, `ST-BZV-0003`)
- `ST-BZV-0189` Rue Bangala (Rue/Avenue conflict remains open)

The Overture label `Rue Massoukou Brazzaville` was not added as a duplicate: the registry already contains `Rue Massoukou` (`ST-BZV-0173`). Treat the longer label as a possible variant requiring review, not an automatically accepted alias. The other three labels already in the registry are Rue Hinda, Rue Saint Paul, and Avenue Bouéta Mbongo.
