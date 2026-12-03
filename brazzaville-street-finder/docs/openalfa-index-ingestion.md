# OpenAlfa Brazzaville index ingestion

Date: 2026-12-03

## Extraction
- Source: https://rues-congo.openalfa.com/brazzaville
- 488 unique labels extracted from the Brazzaville index.
- 444 labels began with an explicit road-like prefix: Rue, Avenue, Boulevard, Route, Allée, Contour, Voie, Descente or Piste.
- 44 other labels were excluded from the road candidate registry because they represented localities, neighbourhoods, bridges, landmarks, roundabouts, places or other non-road labels.
- 124 road-like labels matched existing registry names after conservative accent/punctuation/case normalization.
- 320 new names were added as candidate-only entries, IDs ST-BZV-0249 through ST-BZV-0568.

## Provenance and limitations
OpenAlfa is likely derived substantially from OpenStreetMap. It is therefore a discovery index, not an independent source and not evidence of official naming. The extraction does not assign arrondissement, locality, geometry, street continuity or endpoints. No candidate was promoted to confirmed status. Similar names and spelling variants were not automatically merged beyond exact normalized equality.

The full row-level extraction is in `data/evidence/openalfa_candidate_discovery.csv`; candidate names are in `data/registry/streets.csv`; source provenance is recorded as `E-OPENALFA-INDEX-2026` and in `data/evidence/source_catalog.csv`.

## Next validation steps
1. Match candidates against OSM way names and geometries without treating OSM as independent proof.
2. Seek independent administrative, cadastral, municipal, official-journal and institutional address references.
3. Use Google Maps visual map labels as separate evidence where legible.
4. Add locality links only when an address, map viewport, or authoritative boundary supports them.
5. Keep aliases, spelling conflicts, and separate same-name streets unresolved until supported by evidence.
