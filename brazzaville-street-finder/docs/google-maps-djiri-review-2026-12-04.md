# Djiri (arrondissement 9) — research closure and Google Maps audit — 2026-12-04

## Decision

The **documentary desk-research phase for Djiri is closed for this project pass**. The Google Maps visual audit is marked **inconclusive**, not complete: repeated map-tile failures prevented a reliable systematic viewport review. We can move to Poto-Poto as the next arrondissement, but retain a follow-up gap for a future stable Google Maps session.

No street identity was promoted to confirmed status in this pass. Existing registry candidates remain candidates unless otherwise stated below.

## Administrative extent and coverage context

- Djiri is arrondissement 9 of Brazzaville, created by Law No. 9-2011 of 17 May 2011. Official law: https://www.sgg.cg/JO/2011/congo-jo-2011-21.pdf#page=3
- Published geographical research describes Djiri as 83.46 km² and identifies eight quartiers: Mikalou Madzouna, Jacques Opangault, Matari, Nkombo, Itatolo, Impoh Manianga, Makabandilou and Académie Bilolo. A 2024 study says its boundary reference is IGN Congo plus field survey: https://revue.lavse.org/wp-content/uploads/2024/11/24-TAP-BAKANAHONDA-Syviney-Franck-Laurel.pdf#page=15
- The 2025 study also publishes an administrative map of Djiri and its neighbouring arrondissements, with OSM as the cartographic source: https://riges-uao.net/wp-content/uploads/journal/published_paper/volume-18/issue-1/HPrQFJBq.pdf#page=11
- The OSM2CDR extract uses an OSM boundary with bbox 15.2325,-4.22387,15.3246,-4.09684 and reports 81.4 km² / 931 km of roads. Its area differs from the 83.46 km² research figure; use the administrative/IGN boundary as the authority, not the OSM-derived area. Page: https://osm2cdr.ru/map/congo/brazzaville-departement/djiri-arrondissement-9/

## Google Maps browser audit

A controlled attempt was made to inspect Djiri around these viewport centers:

| Center (lat, lon) | Zoom | Result |
|---|---:|---|
| -4.1257, 15.3143 | 16 | Tiles failed |
| -4.1257, 15.3300 | 17 | Tiles failed |
| -4.1281, 15.3227 | 16 | Tiles failed |
| -4.1846, 15.2535 | 17 | Tiles failed |
| -4.1850, 15.2535 | 15 | Context only; no street detail |
| -4.1600, 15.2800 | 13 | Context only |
| -4.1500, 15.2700 | 14 | Context only |

Google Maps rendered black/failed map tiles during the attempt. Consequently:
- No road label was visually confirmed on the Google Maps canvas.
- The earlier pass that returned Rue Djoue and Rue Lénine around central Brazzaville did not establish that these labels lie inside Djiri; do not attribute them to Djiri.
- Google searches for “Rue Enième Djiri” and “Rue Ossobe Massengo Djiri” did not return a verifiable road feature.
- The eastern and southern parts were not systematically inspected at street-label zoom. Do not interpret this as evidence that Djiri has few named roads.

## OSM-derived street-name discovery

OSM2CDR lists the following named roads within its Djiri (arrondissement 9) map extract. This is an OSM-derived source family; OpenAlfa, OSM and OSM-derived map products are **one evidence family**, not independent votes.

| Name shown by OSM2CDR | Listed mapped length | Registry state |
|---|---:|---|
| Deuxième Sortie Nord | 8.5 km | No matching identity row found; hold as a new candidate lead |
| Rue Kimongo | 2.2 km | Existing candidate ST-BZV-0410 |
| Rue Loukolela | 2.1 km | Existing candidate ST-BZV-0436; locality and possible overlap with Talangaï require checking |
| Rue Maman Mbouale | 1.7 km | Existing candidate ST-BZV-0456; likely boundary/locality issue because Maman Mbouale is also used for a Talangaï quarter |
| Rue Ekassa | 1.6 km | Existing candidate ST-BZV-0389 |
| Avenue de la Haute Tension | 1.3 km | Existing candidate ST-BZV-0267 |
| Rue Abondji | 1.3 km | Existing candidate ST-BZV-0333 |
| Avenue de l'Amitié Congo-Chine | 1.1 km | Existing candidate ST-BZV-0262 |

The OSM2CDR page reports 931 km of roads in the boundary extract, including 836.1 km residential, 27.8 km trunk, 26.6 km unclassified, 23 km service, 13.4 km primary and 4 km tertiary. This is a measure of mapped road length, not named streets or unique street identities. The page's map passport reports OSM data 2026-03-15; do not describe it as an independent survey. Source: https://osm2cdr.ru/map/congo/brazzaville-departement/djiri-arrondissement-9/

## Documentary and address leads

### ARMP official company directory

The ARMP directory gives two explicit address anchors:
- ETABLISSEMENT BOTONDA PLURI-SERVICES: “07, Rue Enième Djiri, Brazzaville” (registry candidate ST-BZV-0054).
- ETS EXAU BUSINESS: “40, Rue Ossobe Massengo Djiri, Brazzaville” (the registry currently contains ST-BZV-0082 “Rue Ossobe Massengo” and ST-BZV-0570 “Rue Ossobe”; do not merge or split these identities until the actual road objects and spelling are checked).

These are official directory address anchors, not proof of the complete road geometry. Source: https://armp.cg/services-companies.php?lang=fr

### Land/public-notice address leads

A 2019 *La Semaine Africaine* land notice includes “11, Rue Indanga (qtier Impoh Manianga)” among Brazzaville property addresses. This is a useful Djiri/Impoh Manianga lead; the notice does not establish the road geometry or endpoints. Source: https://lasemaineafricaine.info/wp-content/uploads/2020/09/3926.pdf#page=12

Other names appearing in the same notice include Rue Louingui, Rue Loukolela and Rue Nkombo-Tsika, but the extracted table layout makes some row-to-arrondissement associations ambiguous. Do not assign these to Djiri from the name alone.

### Yandex Maps lead

The browser research reported “Rue Ekomissa Patrick” at approximately -4.1690, 15.3001 in the Commune de Djiri, attributed to Yandex Maps. No independent second source was found in this pass. It is a **single-source candidate lead only** and is not added to the registry yet.

## Previous Google Maps labels rejected or retained as weak leads

- Rue NGAMBELE: the 2026-12-03 batch-2 review records one low-confidence mention near Marché Djiri at approximately -4.1257, 15.3328 (ST-BZV-0248). It was mentioned only in run limitations, not in a structured road-label capture; retain as a weak lead, not a confirmed road label.
- Rue Djoue: existing city-wide candidate ST-BZV-0579, with other address evidence in Moungali/Ouenzé; the earlier map center was not a verified Djiri viewport.
- Rue Lénine: existing identity ST-BZV-0002, with independent evidence in Moungali/Ouenzé; not established in Djiri.
- Street Royaume, Street cocktail 242, 242 Tacos Street, Fashion street: no independent road evidence; likely informal or POI/business labels.
- STREET FOOD and BONELESS AFR street food: POI/business labels, excluded.

## Registry impact

- New identities added: **0**
- Existing identities promoted: **0**
- Existing candidates with useful Djiri-related evidence retained: ST-BZV-0054 Rue Enième Djiri; ST-BZV-0082 Rue Ossobe Massengo; ST-BZV-0570 Rue Ossobe; ST-BZV-0262 Avenue de l'Amitié Congo-Chine; ST-BZV-0267 Avenue de la Haute Tension; ST-BZV-0333 Rue Abondji; ST-BZV-0389 Rue Ekassa; ST-BZV-0410 Rue Kimongo; ST-BZV-0436 Rue Loukolela; ST-BZV-0456 Rue Maman Mbouale.
- New unregistered leads to revisit: Deuxième Sortie Nord; Rue Ekomissa Patrick; Rue Indanga.
- No visual Google Maps street-label coverage was achieved because of tile failures.

## Closure status

**Documentary review: closed for this pass. Google Maps visual review: inconclusive / deferred.** Move to Poto-Poto next, keeping the Djiri follow-up list available for a future browser session.


## Second Google Maps diagnostic and systematic pass — 2026-12-04

A second TinyFish browser diagnostic used Google Maps around -4.169, 15.30 with a Stealth browser and a Congo-configured proxy. That diagnostic reported that the map canvas, roads, buildings and some POI labels loaded, with no error message. It did **not** capture named street labels.

A subsequent wider automated pass attempted zoom levels 14, 15 and 16 and movements across central, northern, southern, eastern and western Djiri. The final structured result reported:
- no explicitly named local street, avenue, route or boulevard could be read from Google Maps;
- map tiles / vector road labels did not load reliably during the wider pass;
- N1 and P20 were mentioned only as broad route identifiers, not as Djiri-specific local street names;
- visible names such as Marché Djiri, Arrêt général de Djiri, Usine de traitement d'eau de Djiri, Rivière Djiri and Rivière Lifoula are POIs or geographic features, not street identities.

The two runs are not truly contradictory: the point diagnostic could render a general map and POIs at one viewport, while the wider zoom-and-pan audit failed to produce usable local road labels. **Google Maps is therefore intermittently renderable but not yet a reliable street-label capture source for Djiri in this browser setup.** Do not infer that Djiri lacks named streets.

### Additional documentary road-name leads

A 2025 geographical study map for Djiri explicitly represents RN2, Route Ngamakosso, Avenue Itatolo, Avenue de Djiri and Avenue Mikalou. These are documentary candidates; the map's underlying cartographic source is OSM, so this is not an independent map-data family. Source: https://riges-uao.net/wp-content/uploads/journal/published_paper/volume-18/issue-1/hAkUDD1U.pdf#page=15

An Agence Congolaise d'Information report on road maintenance in Djiri names:
- Avenue de la Révolution in quartier 901 Mikalou Madzouna;
- Avenue des Ambassadeurs and Avenue Enganga Cocotier in quartier 902 Jacques Opangault.
These are stronger local documentary leads, but they still need independent corroboration or geometry review before promotion. Source: https://www.aci.cg/brazza-assainissement-appel-aux-populations-a-participer-a-la-salubrite-dans-leurs-quartiers/

A 2022 Djiri Hebdo item discusses an address/identification initiative for main streets in quartier 906 Impoh Manianga, mentioning Avenue Congo-Chine. Treat this as a further local lead and verify the exact wording/type against another source. Source: https://www.fichier-pdf.fr/2022/03/11/djiri-hebdo-n1/

### Updated Google Maps status

**Point-level map rendering: successful in one diagnostic. Systematic street-label audit: unsuccessful/inconclusive.** No registry changes are justified by this run. Continue documentary triangulation and revisit Google Maps using smaller, individually targeted viewports rather than treating the arrondissement-wide pass as complete.
