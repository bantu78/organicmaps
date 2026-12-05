# Rue Mongo — geolocation from addresses and landmarks (Poto-Poto, Brazzaville)

Date: 2026-12-05

## Finding

Rue Mongo is a real, named address corridor in **Poto-Poto, arrondissement 3, Brazzaville**. The strongest exact location evidence is not a standalone map label but the repeated official address:

> 1, rue Mongo, en face de la grotte mariale de l'église catholique Sainte-Anne, avenue Orsy, Poto-Poto.

This appears in:
- Journal officiel de la République du Congo, n°2-2024, page 38: https://sgg.cg/JO/2024/congo-jo-2024-2.pdf#page=14
- Journal officiel de la République du Congo, n°11-2025, page 363: https://sgg.cg/JO/2025/congo-jo-2025-11.pdf#page=31
- La Semaine Africaine n°3855 (2020), which also gives 1 rue Mongo, opposite the Marian grotto of Sainte-Anne, Avenue Orsy, Poto-Poto: https://lasemaineafricaine.info/wp-content/uploads/2020/11/3855.pdf#page=2

This is strong repeated address evidence for the street's existence and its point of access / address anchor. It does **not** establish the full road centerline, exact endpoints, or the full extent of the street.

## Other address anchors

Additional online address records point to the same named street in Poto-Poto:
- 4 rue Mongo, opposite Sainte-Anne (published legal notice): https://lasemaineafricaine.info/wp-content/uploads/2024/03/3422.pdf#page=18
- 10 rue Mongo, Avenue Nyck Fylla (local business listing): https://www.beautynailhairsalons.com/CG/Brazzaville/101745282749590/Salon-de-coiffure-mixte-la-merveille-de-Victoria
- 19 rue Mongo, Poto-Poto (business listing): https://www.findglocal.com/CG/Brazzaville/436409416769111/EDN-Production

These are address anchors at different numbers, not independent proof that the entire street runs along one continuous alignment. Numbering and road geometry still need to be matched.

## Coordinate interpretation — important

The shared Gemini answer proposed **-4.26833, 15.28444**. These numbers are close to the mapped location of the **Basilique Sainte-Anne-du-Congo**, not a surveyed coordinate for Rue Mongo.

An OpenStreetMap-derived record for the basilica (OSM way 50491968) reports approximately:
- Latitude: **-4.26840**
- Longitude: **15.28443**
- OSM object: https://www.openstreetmap.org/way/50491968

Other map references report the basilica near -4.26837, 15.28453. Small differences reflect different representative points on/within the basilica geometry.

**Do not store any of these basilica coordinates as the coordinates of Rue Mongo or the 1 rue Mongo entrance.** The official address says the entrance is opposite the Marian grotto, at the Avenue Orsy side. The basilica coordinate is only a nearby landmark reference. The precise point of the grotto / street-mouth must be digitized from a georeferenced map or field-checked before storing a street coordinate.

## Why Google Maps alone was insufficient

The Gemini workflow combined:
1. Official Journal entries with a numbered street address.
2. A named cross street (Avenue Orsy).
3. A precise landmark relationship (opposite the Marian grotto at Sainte-Anne).
4. Independent newspaper and business-address repetitions.
5. Geographic coordinates for the landmark, used only as a reference point.

A missing Google Maps street label is therefore not evidence that the street does not exist. For Brazzaville, address-to-landmark triangulation can recover the location even when the street itself has no searchable map feature.

## Name and identity caution

A 2024 historical article mentions **« rue des Mongos »** in Poto-Poto, while official addresses use **« rue Mongo »**. Preserve these as a possible plural/variant form; do not merge or create a second street identity until the exact wording and geometry are checked.

## Registry action

- Added **ST-BZV-0881 — Rue Mongo** as a candidate street identity.
- Added three locality evidence associations for Poto-Poto: Journal officiel 2024, Journal officiel 2025, and the historical Poto-Poto article.
- Status remains candidate / corroborated address anchor; full geometry and endpoints are unresolved.
- No street coordinates were fabricated or copied from the basilica centroid.

## Source references

- Official Journal 2024 n°2: https://sgg.cg/JO/2024/congo-jo-2024-2.pdf#page=14
- Official Journal 2025 n°11: https://sgg.cg/JO/2025/congo-jo-2025-11.pdf#page=31
- La Semaine Africaine 2020 n°3855: https://lasemaineafricaine.info/wp-content/uploads/2020/11/3855.pdf#page=2
- La Semaine Africaine 2024 n°3422: https://lasemaineafricaine.info/wp-content/uploads/2024/03/3422.pdf#page=18
- OpenStreetMap basilica way 50491968: https://www.openstreetmap.org/way/50491968
- GeoView OSM-derived basilica record: https://cg.geoview.info/basilique_sainteanne%2C50491968w
