# Evidence adjudication policy — Brazzaville Street Finder

**Adopted:** 2026-12-04  
**Purpose:** Decide whether a candidate is a street, what its name is, and which localities it crosses without overcounting duplicated map data.

## 1. The 12,189 municipal figure is a benchmark, not a street target

The Brazzaville Voluntary Local Review (VLR) states that 12,189 "voies" were recorded and gives a total network length of 3,932 km. Its Graphique 38 breaks the 12,189 into 9,004 coded and 3,185 uncoded. However, the same graph is titled "Nombre de voiries ... en 2015", while the surrounding paragraph refers to 2023. The source is the Commune's Cellule Observatoire Urbain et Adressage.

The VLR does not define whether each "voie" is a unique named street, a physical road, a segment, or an addressing/inventory object. Therefore:
- Do not set the target number of unique street identities to 12,189.
- Do not compare 12,189 directly with the number of registry rows.
- Use it as a municipal road-inventory/network-scale benchmark, with the date ambiguity recorded.
- Seek the underlying municipal inventory and its data dictionary before using it as a count of unique streets.

Source: https://congo.un.org/sites/default/files/2024-11/RAPPORT%20VLR%20BZV-2023.pdf

## 2. Decide by majority of independent evidence, not raw URL count

The project should use the majority of sources **after grouping sources by provenance**. Ten websites copying one map database do not equal ten independent confirmations.

For every candidate, record:
- exact displayed name and road type;
- source URL, date/access date, and quoted address or map evidence;
- source family / underlying dataset;
- whether the evidence establishes existence, spelling, road type, locality, or geometry;
- confidence and unresolved conflicts.

### Source families

Treat sources that share or republish an underlying dataset as one evidence family for the same claim.

Examples:
- **OSM-derived family:** OpenStreetMap, OpenAlfa where its content is OSM-derived, GeoView where it displays OSM objects, and VectorMapShop where its map credits OSM/Overture. They can help discover candidates and inspect mapped features, but must not be counted as multiple independent votes for an OSM-derived name.
- **Google Maps family:** labels actually visible in Google Maps and Google Maps business/address references. Record map-label evidence separately from business-address evidence where the underlying evidence is distinct.
- **Official/municipal family:** Commune, government, cadastral/addressing records, official gazettes, public agencies and official address documents.
- **Business/legal address family:** company websites, commercial-register records, professional directories, and business contact pages. Multiple pages repeating the same registered address are one underlying address anchor unless independently sourced.
- **Independent media/local publications family:** reporting and publications that explicitly identify a street or address.
- **Local testimony family:** first-hand local knowledge supplied by residents or the project user. Record as testimony, not as an official documentary source.

## 3. Majority rule and promotion thresholds

- **Confirmed street identity:** normally require agreement from at least two independent source families. Where three or more independent families provide usable evidence, choose the interpretation supported by the majority.
- **Strong primary evidence exception:** one authoritative municipal/legal record explicitly naming a street can establish that the name exists historically or officially; seek a second independent source before treating current identity and location as fully confirmed.
- **Map-only discovery:** a visible Google Maps road label or an OSM-derived label creates/updates a candidate. It is not, by itself, proof of official naming, full street continuity, endpoints, or arrondissement boundaries.
- **Conflicts:** if the majority is tied, the evidence is not independent, or sources refer to different road objects, keep the candidate unresolved. Never force a vote.
- **No evidence inflation:** a street appearing on multiple zoom levels, multiple tiles, copied directories, or mirrored pages is not multiple independent confirmations.

The majority decides only the claim supported by the evidence. For example, a majority may confirm that a name exists while the locality or geometry remains unresolved.

## 4. Separate claims; never infer one from another

Keep these questions distinct:
1. Does a physical road feature exist?
2. Is it a street/avenue/route/roundabout/bridge/place/footpath?
3. What exact name and road type are used?
4. Which arrondissement(s) or neighbourhood(s) does it cross?
5. What are its geometry, connected segments, and endpoints?
6. Is it a unique street identity or a segment/alias of another identity?

A business address is an address anchor, not proof of the full street alignment. A roundabout or bridge named on a map is not automatically a street identity. A street that crosses an arrondissement boundary should remain one identity with multiple locality associations if geometry supports that.

## 5. Current project implications

- Keep the registry's unique street identity count separate from road-segment, map-label, roundabout, bridge, and municipal "voie" counts.
- Google Maps remains a major discovery source, inspected systematically arrondissement by arrondissement.
- Reconcile each Google Maps candidate against official/address evidence and the other map datasets, while avoiding double-counting OSM-derived sources.
- Preserve uncertainty and provenance in evidence files; do not silently promote uncertain candidates.
- The user's direct local testimony about Rue Bomitaba in Moungali and Poto-Poto 2 remains recorded as local testimony, distinct from documentary/map evidence.

## 6. Practical adjudication record

For each candidate, the review should state:
- **Decision:** confirmed / candidate / unresolved / excluded from street registry;
- **Majority:** which independent source families agree and how many;
- **Counter-evidence:** strongest contradictory evidence;
- **Scope:** existence / name / road type / locality / geometry;
- **Next verification:** the specific missing evidence needed.

This policy is intended to prevent both undercounting real streets and inflating the registry with duplicated, misclassified, or non-independent map labels.
