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
