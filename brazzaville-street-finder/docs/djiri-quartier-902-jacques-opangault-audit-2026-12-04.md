# Djiri — quartier 902 Jacques Opangault — initial street audit — 2026-12-04

## Scope and status

This is the first documentary audit of **quartier 902 Jacques Opangault**, following quartier 901 Mikalou-Madzouna. It is not a complete street inventory and does not claim complete road geometry.

A named address is evidence that a road name is used at a location. It does not establish the whole road trace, endpoints, or whether two similar names refer to the same road. ACI's 2025 report is useful for direct quartier-to-road associations; official Journal officiel address notices provide address anchors.

## Findings

### Strong quartier-specific road associations

| Road name | Evidence | Assessment |
|---|---|---|
| Avenue des Ambassadeurs | Journal officiel 2014 records an association headquarters at “48, avenue des ambassadeurs, Jacques Opangault, Djiri, Brazzaville”. | Strong historical official address anchor explicitly in Jacques Opangault. Confirm present-day spelling and geometry. |
| Avenue des Ambassadeurs | A 2025 ACI report names this avenue among roads concerned by sanitation activities in quartier 902 Jacques Opangault. | Independent and more recent direct quartier association; supports current local use. |
| Avenue Enganga Cocotier | ACI 2025 report explicitly associates it with quartier 902 Jacques Opangault. | Strong direct quartier association; geometry and spelling still to check. |
| Rue Adzi | Journal officiel 2023, Récépissé n°024, gives “13, rue Adzi, quartier 902, Jacques Opangault, arrondissement 9 Djiri”. | Official address anchor explicitly in quartier 902. |

### Conflicting locality attribution requiring adjudication

- **Rue / Avenue Enganga Cocotier:** the 2018 Journal officiel notice gives “30, rue Enganga cocotier, quartier Lycée Thomas Sankara, arrondissement 9 Djiri”; the 2025 ACI report associates “avenue Enganga cocotier” with quartier 902 Jacques Opangault. This may reflect a boundary/renaming/locality update, or a road extending between neighbourhoods. Keep one candidate identity with two locality claims pending geometry and local confirmation; do not create duplicate streets or assume one source is wrong.
- The 2014 official notice and 2025 ACI report both support Avenue des Ambassadeurs in Jacques Opangault. No conflict observed in the road name itself.

## Area context and boundary caution

A 2023 academic study provides a mapped localization of Jacques Opangault and describes its neighbours (Impoh Manianga, Mikalou-Madzouna, Nkombo, Matari and Talangaï). Its map is useful for quartier-level context but does not supply a named street inventory. A separate 2025 academic publication describes the zone of study in Jacques Opangault; its administrative wording includes a likely area/formatting error (83.464 km², which should not be treated as a verified quartier area). Use the legal administrative boundary, not the study's area figure, for GIS assignment.

## Leads not assigned to quartier 902

- **Rue Jacques Opangault / Avenue Jacques Opangault:** ARMP listings and business listings use variants of this name, but the retrieved addresses do not consistently establish quartier 902. Do not add it to the 902 inventory until the exact locality and geometry are resolved.
- **Rue Adzi** is currently the only named Rue supported by an exact official street-numbered address in this pass; other institution names, schools, roundabouts and points of interest are not street identities.

## Registry impact (updated after Q902 reconciliation)

- New candidate identities added: **3** — ST-BZV-0846 Rue Adzi; ST-BZV-0847 Avenue des Ambassadeurs; ST-BZV-0848 Avenue Enganga Cocotier.
- Existing identities promoted to confirmed: **0**.
- Four source records were added to `data/evidence/source_catalog.csv` (ACI 2025, Journal officiel 2014 n°50, 2023 n°50 and 2018 n°41).
- Locality conflict preserved for ST-BZV-0848: 2018 address in quartier Lycée Thomas Sankara; 2025 ACI association with quartier 902 Jacques Opangault.
- The first Google Maps pass produced 11 labels in a broad viewport, but no label was conclusively attributed to Q902. The follow-up zoom 16–19 session did not return a final result due to an internal tracking error.
- Detailed reconciliation: `docs/djiri-quartier-902-googlemaps-registry-reconciliation-2026-12-04.md`.

## Source register

1. ACI, 21 February 2025, “Brazza/Assainissement : Appel aux populations à participer à la salubrité dans leurs quartiers” — names Avenue des Ambassadeurs and Avenue Enganga Cocotier in quartier 902. https://www.aci.cg/brazza-assainissement-appel-aux-populations-a-participer-a-la-salubrite-dans-leurs-quartiers/
2. Journal officiel, 2014, n°50 — “48, avenue des ambassadeurs, Jacques Opangault, Djiri, Brazzaville”. https://archive.gazettes.africa/archive/cg/2014/cg-journal-officiel-dated-2014-12-11-no-50.pdf#page=40
3. Journal officiel, 2023, n°50 — Récépissé n°024, “13, rue Adzi, quartier 902, Jacques Opangault, arrondissement 9 Djiri”. https://sgg.cg/JO/2023/congo-jo-2023-50.pdf#page=23
4. Journal officiel, 2018, n°41 — “30, rue Enganga cocotier, quartier Lycée Thomas Sankara, arrondissement 9 Djiri”. https://archive.gazettes.africa/archive/cg/2018/cg-journal-officiel-dated-2018-10-11-no-41.pdf#page=12
5. Les Dépêches de Brazzaville, 26 February 2019 — local coverage refers to the four quarters of Djiri II including 902 Jacques-Opangault, 904 Nkombo, 906 Ipo Manianga and 907 Makabandilou. https://www.lesdepechesdebrazzaville.fr/_zbhfiles/download.php?doc=20190226_LCK_LCK_ALL.pdf#page=12
6. 2023 international colloquium proceedings, study of electricity access in Jacques Opangault — quartier map and neighbouring quartiers. https://assets.nicepagecdn.com/c2c5a27a/6194616/files/PUBLICATIONDESACTESVILLENOUVELLEENAFRIQUE_compressed.pdf#page=327
7. Journal officiel 2017, n°28 — polling-place listing for quartier 902 (contextual confirmation of neighbourhood naming, not street evidence). https://sgg.cg/JO/2017/congo-jo-2017-28.pdf#page=73

## Next step

Continue with **quartier 903 Matari**. Keep 902 open for street geometry, the current status of Avenue des Ambassadeurs, and the Enganga Cocotier locality conflict. Do not begin another arrondissement until all Djiri quartiers have an initial documentary audit.
