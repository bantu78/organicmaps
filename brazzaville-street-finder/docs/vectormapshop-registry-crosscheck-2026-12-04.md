# Cross-check — VectorMapShop Brazzaville street map (2026-12-04)

## Objective
Use a second published street-name inventory to test coverage of the current Street Finder registry without treating derivative map products as independent corroboration.

## Source and scope
- Source page: https://www.vectormapshop.com/cg/francais/maps/cg-brazzaville.html
- The page reports 23 distinct street names in its 1 km map and 124 in its 4 km map (the latter comprises the 23-name inner area plus 101 additional names).
- The page explicitly credits Overture Maps Foundation and OpenStreetMap contributors among its map data sources. It is therefore useful as a discovery/coverage cross-check, but not independent confirmation of OSM-derived names.
- The published map is geographically bounded (4 km x 4 km), not a citywide inventory.

## Registry comparison
Compared the 124 unique names displayed in the page's two street lists (23 inner-area names + 101 additional names) against the 843 identities in `data/registry/streets.csv`, normalizing case, accents, punctuation and whitespace and checking name, official_name and aliases.

- Unique names in map inventory: **124**
- Exact normalized matches in registry: **120**
- Unmatched labels: **4**
  - Rond-Point de Poto-Poto
  - Rond-Point de l'État Major
  - Rond-point de la Gare PV
  - Rond-Point de Moungali

All four unmatched labels are roundabouts, not street identities under the current registry's street-only scope. No new street identity was added from this source. This comparison does not prove that all 120 matched identities have correct geometry, locality or spelling; it only establishes name-level overlap.

## Place de la République classification
OpenAlfa's detailed page for Place de la République reports OSM tags `highway=primary`, `junction=roundabout`, `name=Place de la République`, and lists two connected streets: Avenue des Anciens Enfants de Troupe (AET) and Avenue du Général Charles de Gaulle.

- OpenAlfa detail: https://congo-streets.openalfa.com/streets/place-de-la-republique-brazzaville-congo-brazzaville
- A second OSM data viewer identifies a separate nearby OSM node named Place de la République as a fountain, not a street: https://cg.geoview.info/place_de_la_republique%2C4444460026n

Decision: retain Place de la République as a mapped roundabout/place feature, not a new street identity. Do not merge the roundabout with either connected avenue. The separate fountain node is a point of interest and must not be counted as a road.

## Method and limits
- Exact normalized name comparison only; no geometry matching was performed.
- OpenAlfa and VectorMapShop both use OSM/Overture-derived map data, so they are not counted as two independent confirmations.
- Google Maps visual coverage remains a separate audit stream; its labels must be captured from actual map viewports and not inferred from these derivative lists.
- The 124-name inventory covers only the displayed 4 km x 4 km area and cannot be extrapolated to all Brazzaville.

## Outcome
No registry changes. The audit narrows four apparent name gaps to roundabout features and resolves the Place de la République ambiguity at the feature-type level. Next useful step: continue arrondissement-by-arrondissement Google Maps label capture, then reconcile only genuinely new road labels against this registry.
