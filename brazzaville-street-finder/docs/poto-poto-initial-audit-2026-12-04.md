# Poto-Poto (arrondissement 3) — initial street audit and local verification queue — 2026-12-04

## Status

Poto-Poto is the second arrondissement in the sequential audit, as requested. Documentary and existing-project review is underway. The new Google Maps browser session is **blocked by map-tile loading failure**: Google Maps resolves the correct Poto-Poto search result (map center approx. -4.2740288, 15.2677562, zoom 16), but the map canvas is black and no labels or roads render. This prevents a fresh grid-based extraction.

This does not erase the earlier Google Maps observations already recorded on 2026-12-03. Those 13 labels remain map-label candidates, not official confirmations. No street identity was promoted in this pass.

## Administrative reference

The official Brazzaville municipal site identifies Poto-Poto as arrondissement 3. Source: https://mairiedebrazzaville.cg/mairies-darrondissement/

A 2022 World Bank project report describes Poto-Poto as comprising six quartiers and situates its boundaries relative to Moungali, Ouenzé, Bacongo and the Congo River. Source: https://documents1.worldbank.org/curated/en/944121540540755140/pdf/RAPPORT-NIES-REHABILITATION-25-POSTES-BRAZZAVILLE-VERSION-FINALE-A4357-ISSA-AUF.pdf#page=34

## Existing Google Maps visual observations (2026-12-03)

The project’s prior visual review recorded 13 road labels in the core built-up area at zoom 15–17. Edges were not fully covered.

| Displayed label | Normalized candidate | Existing ID | Review note |
|---|---|---|---|
| Bd du Maréchal Lyautey | Boulevard du Maréchal Lyautey | ST-BZV-0223 | Repeated across viewports |
| Av. de la 2ème Division Blindée | Avenue de la 2ème Division Blindée | ST-BZV-0224 | Abbreviated form |
| Av. de l'Amitié | Avenue de l'Amitié | ST-BZV-0225 | Variant “Av. de la Amitié” |
| Avenue Monseigneur Augouard | Avenue Monseigneur Augouard | ST-BZV-0226 | Several abbreviations |
| Rue Mbaka | Rue Mbaka | ST-BZV-0181 | Existing registry entry |
| Rue Béhangle | Rue Béhangle | ST-BZV-0227 | Variants Bèhangle / Behangale |
| Rue Charles Foucault | Rue Charles Foucault | ST-BZV-0228 | Variant Faucault appears elsewhere |
| Rue Oyo | Rue Oyo | ST-BZV-0073 | Existing registry entry |
| Rue du Colonel Brisset | Rue du Colonel Brisset | ST-BZV-0229 | Consistent rendering |
| Bd Denis Sassou Nguesso | Boulevard Denis Sassou Nguesso | ST-BZV-0230 | Major north-south boulevard |
| Av. du Général De Gaulle | Avenue du Général de Gaulle | ST-BZV-0163 | Capitalization variant |
| Rte de la Corniche | Route de la Corniche | ST-BZV-0231 | Southeast edge |
| Impasse des Enfants de Troupe | Impasse des Enfants de Troupe | ST-BZV-0232 | Limited visibility |

A second-pass project note also recorded Rue de la Corniche, Rue Lyautey and Rue de la Morgue. These remain distinct unresolved labels; do not merge Rue de la Corniche with Route de la Corniche, or Rue Lyautey with Boulevard du Maréchal Lyautey, without road-object comparison.

Source files:
- `data/evidence/google_maps_arrondissement_batch2_review.csv`
- `docs/google-maps-arrondissement-batch2.md`

## Independent documentary / address evidence

### Municipal roadworks (2022)

MBTP’s Brazzaville roadworks page lists three Poto-Poto projects for the Brazzaville City Hall:
- Rue Docteur Cureau — 400 m
- Rue de la Musique Tambourinée — 286 m
- Rue Charles Foucault — 90 m

This is stronger than a map-only candidate because it ties the road names to a municipal roadworks project in Borough 3 Poto-Poto. It still does not provide full street geometry or endpoints. Source: https://mbtpsa.com/roads-brazzaville/?lang=en

### Official and institutional address anchors

The ARMP company directory contains multiple addresses explicitly assigned to Poto-Poto, including:
- Rue des Martyrs (e.g. 87 Rue des Martyrs Poto-Poto; another entry also says Rue des Martyrs Poto-Poto)
- Rue Dahomey (63 Rue Dahomey Poto-Poto)
- Rue 5 Février (12 Rue 5 Février Poto-Poto)
- Rue Likouala (24 Rue Likouala Poto-Poto)
- Rue Mbochis (25 Rue Mbochis Poto-Poto)
- Rue Paul Kamba (03 Rue Paul Kamba Poto-Poto)
- Rue de Reims (2 Rue de Reims Poto-Poto)
- Rue Orsy (02 Rue Orsy Poto-Poto)
- Rue Haoussa (107 bis Rue Haoussa Poto-Poto)
- Rue Bandas (124 Rue Bandas Poto-Poto)
- Rue Campel (15 Rue Campel Poto-Poto centre-ville)
- Rue des Martyrs and Rue Likouala are also present in the existing registry.

Source: https://armp.cg/services-companies.php?lang=fr

The official La Poste Congo page for its Poto-Poto unit gives “Rue Mbochis, croisement avenue de la paix”. This independently anchors Rue Mbochis and Avenue de la Paix in the Poto-Poto postal area. Source: https://www.laposte.cg/brazzaville/26-poto-poto.html

The DGIFN/MUCODEC directory lists the Poto-Poto branch at 19 Rue Kinkala Poto-Poto. The ARMP directory separately lists 75 Rue Kinkala Moungali. This may mean Rue Kinkala crosses an arrondissement boundary, or there may be two similarly named road objects; preserve both locality anchors pending geometry. Source: https://www.dgifn.cg/index.php/assujettis/ and https://armp.cg/services-companies.php?lang=fr

A Google Maps business result also gives the Poto-Poto tax office address as Rue de Maya-Maya. Treat this as an address anchor only. Source: Google Maps business listing, search result from this audit.

### OSM-derived directory candidates

OpenAlfa lists the following streets under Poto-Poto:
- Avenue de la Paix
- Rue Bacongo
- Rue Batéké
- Rue Bayas
- Rue de Maya-Maya
- Rue des Sénégalais
- Rue Kouyous
- Rue Makoko
- Rue Makoua
- Rue Mbetis
- Rue Mbochi

OpenAlfa is OSM-derived and is not an independent vote from OSM or other OSM-derived products. Note spelling variants:
- Rue Mbochi (OpenAlfa) vs Rue Mbochis (ARMP / La Poste)
- Rue Batéké vs Rue Bateke
- Do not silently normalize these without inspecting the road object and documentary spelling.

Source: https://rues-congo.openalfa.com/poto-poto

## Priority local verification queue

The most useful first checks for the resident are:
1. Whether Rue Docteur Cureau, Rue de la Musique Tambourinée and Rue Charles Foucault are still the exact names used locally, and where they run.
2. Whether the Google Maps labels Boulevard du Maréchal Lyautey and Rue Lyautey are one road or distinct road objects.
3. Whether Route de la Corniche and Rue de la Corniche are distinct roads or a map type-label inconsistency.
4. Whether Rue Mbochi and Rue Mbochis are spelling variants of one street.
5. Whether Rue Kinkala continues from Poto-Poto into Moungali or there are two different streets.
6. Whether Rue 5 Février and Rue du 5 Février are the same named street.
7. Whether Rue Charles Foucault and Rue Faucault are the same identity or separate roads.
8. Whether Avenue de l'Amitié is distinct from Avenue de l'Amitié Congo-Chine.
9. Whether Avenue Bassandza is the correct road type/name; one institutional listing says “22 Avenue Albert Bassandza”, while the project registry has “Rue Bassandza”.
10. Check the remaining labels in the Google Maps candidate table against local use, especially Rue Béhangle, Rue du Colonel Brisset, Avenue Monseigneur Augouard and Impasse des Enfants de Troupe.

## Current registry snapshot

- **65 distinct street IDs** currently have at least one locality link containing “Poto-Poto” in `data/registry/street_localities.csv`. This is a coverage snapshot, not 65 confirmed unique Poto-Poto streets: it includes candidates, cross-arrondissement locality links and provisional associations.
- Existing Google Maps observations: 13 labels in the 2026-12-03 partial visual review.
- Municipal roadworks names: 3 distinct names (Rue Charles Foucault overlaps one of the Google labels).
- OpenAlfa directory: 11 listed names (OSM-derived family).
- Registry identities added in this pass: **0**.
- Registry identities promoted in this pass: **0**.

## Google Maps session coverage failure

The new session resolved Poto-Poto at approx. -4.2740288, 15.2677562 and attempted zoom 13–17. The canvas remained black with a loading/failure icon. No road lines or labels could be captured. A systematic fresh grid, including Camp Clairon, market, mairie/cultural circle, port edge and boundaries, remains uncompleted.

## Next step

Use this document and the companion field-verification CSV as the working shortlist while the resident checks local names. Preserve each correction as a distinct local-testimony record and compare it against independent documentary/map evidence before changing identity status or geometry.
