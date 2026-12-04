# Collection log — 2026-12-04

## Official Gazette batches

- Added official Journal officiel address evidence batches for 2016–2020, 2022, 2024 and 2025. Each record is treated as an address anchor, not proof of a street's full geometry or endpoints.
- Added three new candidate identities from official 2021 gazette notices: Rue Kitenguê (Mpissa), Rue Malanda Roch (Bacongo), and Rue Banzanza Pauline (Mayanga, Madibou).
- Kept Rue Malanda Roch distinct from Rue Malanda; no name-based merge was made.
- Preserved uncertain locality/abbreviated names as review-required rather than asserting full identity.

## New municipal road-network benchmark

- Added the 2023 Brazzaville Voluntary Local Review (UN / Commune de Brazzaville) as source `BRAZZAVILLE_VLR_2023` and evidence `E-STAT-VLR-2023-001`.
- The report states that Brazzaville had **12,189 recorded voies** and **3,932 km** of total network in 2023. Its Graphique 38 attributes the inventory to the Commune's Cellule Observatoire Urbain et Adressage and breaks the 12,189 total into **9,004 coded (73.9%)** and **3,185 not coded (26.1%)**.
- Important date nuance: the paragraph says 2023, but Graphique 38 itself is titled as a 2015 count. Keep this date ambiguity explicit until the original municipal dataset / Annex 3 is obtained.
- The report does not define whether a `voie` is a unique physical street, a road segment, or a municipal inventory object. Therefore 12,189 is a strong citywide benchmark for the mapped road inventory, including uncoded roads, but it is **not yet a confirmed count of unique street identities**.
- Mapz independently displays 3,941 km of streets and paths, close to the report's 3,932 km, but its categories and source lineage are not documented well enough to call it independent verification. Sprawlmap reports 2,900 km and explicitly relies on OpenStreetMap, so it is likely an OSM-derived comparison rather than an independent census.

## Registry snapshot

- Street records: 843
- Evidence records: 109
- Street-locality links: 697
- Duplicate street IDs: 0
- Duplicate evidence IDs: 0
- Broken street/evidence references in locality links: 0

## Important limitations

- These counts are registry records, not a count of confirmed unique physical streets.
- Gazette business/association addresses prove a named address anchor only. They do not establish full street geometry, length, endpoints, or continuous locality coverage.
- Some annual Gazette batches are still to be checked, especially 2021 and 2023, and candidates still require reconciliation against Google Maps/OSM geometry and independent sources.
