# Collection log — 2026-12-04

## Official Gazette batches

- Added official Journal officiel address evidence batches for 2016–2020, 2022, 2024 and 2025. Each record is treated as an address anchor, not proof of a street's full geometry or endpoints.
- Added three new candidate identities from official 2021 gazette notices: Rue Kitenguê (Mpissa), Rue Malanda Roch (Bacongo), and Rue Banzanza Pauline (Mayanga, Madibou).
- Kept Rue Malanda Roch distinct from Rue Malanda; no name-based merge was made.
- Preserved uncertain locality/abbreviated names as review-required rather than asserting full identity.

## New municipal road-network benchmark

- Added the 2023 Brazzaville Voluntary Local Review (UN / Commune de Brazzaville) as source `BRAZZAVILLE_VLR_2023` and evidence `E-STAT-VLR-2023-001`.
- The report states that Brazzaville had **12,189 recorded voies** and **3,932 km** of total network in 2023. Its Graphique 38 attributes the inventory to the Commune's Cellule Observatoire Urbain et Adressage and breaks the 12,189 total into **9,004 coded (73.9%)** and **3,185 not coded (26.1%)**.
- Important date nuance: the paragraph says 2023, but Graphique 38 itself is titled as a 2015 count. Keep this date ambiguity explicit until the original municipal dataset is obtained.
- Verified the report's actual Annex 3: it only maps A1–A9 to the nine arrondissement names. Despite the chart's “Voir annexe 3” note, it does **not** contain the detailed list of 12,189 roads. Logged this scope correction as `E-VLR-ANNEX3-SCOPE-001`.
- The report does not define whether a `voie` is a unique physical street, a road segment, or a municipal inventory object. Therefore 12,189 is a strong citywide benchmark for the mapped road inventory, including uncoded roads, but it is **not yet a confirmed count of unique street identities**.
- Mapz displays 3,941 km of streets and paths, close to the report's 3,932 km, but its categories and source lineage are not documented well enough to call it independent verification. Sprawlmap reports 2,900 km and relies on OpenStreetMap, so it is not an independent municipal census.

## DURQuaP addressing contract lead

- Added the World Bank procurement-plan record for contract `CC-DURQUAP-0228IS1-SC-SFQC` (also rendered `022BIS1` in a later plan): explicit scope was street/address census, addressing, database mechanisms and urban observatory for Brazzaville and Pointe-Noire. The plan marks it signed, actual amount USD 2,224,895.98, with a planned completion date of 2021-09-14. This proves a contracted assignment, not delivery or completeness of the resulting data.
- Added the original 2019 DURQuaP terms of reference: Brazzaville was assigned a **4.984-hectare pilot zone** (notation originale; séparateur non explicité), while Pointe-Noire received a 5,665.2-hectare extension zone. The contract scope was not the entire commune of Brazzaville.
- Added the 8 January 2022 ADIAC report: Mega Soft (Cameroon) was implementing an address survey with 70+ enumerators in Sukissa (Ouenzé) and Moukoundzi-Ngouaka (Makélékélé), with further arrondissements intended later. This is targeted-neighborhood evidence, not proof of a citywide street census.
- Added the World Bank's September 2023 completion report: DURQuaP **did not complete the extension of street addressing** in Brazzaville and Pointe-Noire. Partial outputs may exist, but a complete citywide street/address inventory cannot be assumed.
- These two sources give us a practical provenance trail: identify Mega Soft's final deliverables, the municipal urban observatory archive, and the street/address database produced under DURQuaP.


## Registry snapshot — refreshed after Djiri reconciliation

- Street identities: 873
- Source-catalog records: 103
- Street-locality links: 762
- Duplicate street IDs: 0
- Duplicate source-catalog IDs: 0
- The locality table contains multiple links per street by design; its 762 rows refer to 542 distinct street IDs.
- The eight-quartier Djiri reconciliation added 20 candidate identities (ST-BZV-0846–0848 and ST-BZV-0859–0875). No new identity was promoted to confirmed.
- All counts are records/links, not a count of unique confirmed physical streets.

## Important limitations

- These counts are registry records, not a count of confirmed unique physical streets.
- Gazette business/association addresses prove a named address anchor only. They do not establish full street geometry, length, endpoints, or continuous locality coverage.
- Some annual Gazette batches are still to be checked, especially 2021 and 2023, and candidates still require reconciliation against Google Maps/OSM geometry and independent sources.


## Djiri — eight-quartier reconciliation (2026-12-04)

- Completed a quartier-by-quartier reconciliation for Q901–Q908, combining Google Maps tile-label observations, official address anchors, local press and map-family leads.
- Q902: 13 Google Maps road labels at zoom 19 plus Rue Nkouma at zoom 15; documentary additions and two road-type candidates recorded.
- Q903, Q905, Q906, Q907: Google Maps displayed no local street labels in the explored tiles; documentary candidates were retained and never treated as disproven.
- Q904: 11 road labels visible at zoom 18; all reconciled to existing candidate identities.
- Q908: the Google Maps search result returned a viewport whose reported centre appeared spatially incompatible with Djiri; its central-Brazzaville labels were excluded from Q908 evidence.
- New documentary candidate identities added: Rue Adzi, Avenue des Ambassadeurs, Avenue Enganga Cocotier, Avenue Mbochi, Rue des Trois Martyrs, Rue Odzio, Rue Itombi, Rue du 04 Mars, Rue Motokomba, Rue Jyongo-Ekiembe, Rue Indanga, Rue Ngandzoua, Rue Abili, Rue Doukaye, Rue Ndaki, Rue Tsiatou, Rue Oyale, Avenue Dieudonné Ngankoussou, Rue Saint-Théodore, Rue Ossere.
- Existing identity-to-locality links were added only where supported; unresolved segments and locality conflicts remain marked review_required.
- Full synthesis: docs/google-maps-djiri-eight-quarter-synthesis-2026-12-04.md.
