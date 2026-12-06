# Poto-Poto railway reference candidate

A railway polyline was retrieved from the Congo Forest Atlas ArcGIS layer **Réseau ferré** (MapServer layer 36), using a WGS84 envelope around the provisional Poto-Poto discovery area.

- Source layer: https://gis.forest-atlas.org/server/rest/services/cog/Paysage_CARPE_fr/MapServer/36
- Feature: objectid 4, type `Voie`, generalized length attribute 34 km
- Geometry length reported by the service: 33,734.723 m
- Data origin stated by the service: MEFDDE, WRI and CNIAF; Atlas Interactif du Congo v1.0
- Retrieval date: 2026-12-06
- CRS: WGS84 longitude/latitude

## Interpretation

This feature is useful as an independent railway alignment reference. It is not a cadastral survey and its positional accuracy depends on the source imagery resolution. It intersects the Poto-Poto discovery bbox, but the returned feature is a long generalized line and does not by itself isolate the legally described boundary segment from Pont du Centenaire to Rue Lénine.

**Do not** clip it and silently treat the result as the legal boundary. Next validation must match the law's two endpoints and the actual railway alignment, preferably against high-resolution imagery or surveyed control points. The legal boundary remains governed by article 2 of Law n°11-2011 (Official Journal no.21, 26 May 2011), not by this ArcGIS layer.

The feature is provided for research traceability only. Attribution: Forest Atlas / MEFDDE, WRI, CNIAF.

## Spatial alignment check added 2026-12-06

The Forest Atlas road-network layer 37 identifies OSM way 422526963 as a primary road segment tagged Pont du Centenaire. Its two mapped vertices are [15.2645180, -4.2615745] and [15.2648593, -4.2613004]. The retrieved layer-36 railway polyline has 26 generalized vertices. A local metric-distance check places its closest segment about **630 m** from that bridge line. This is too large to treat the layer-36 feature as the legal railway continuation from Pont du Centenaire. It remains a regional alignment reference only.

The same ArcGIS service exposes road-network layers 37–40 and a Surface en eau layer 8. Layer 37 is an OSM-derived road geometry layer (fields include `osm_id` and `highway`, but no street-name field); it can help cross-check line geometry by OSM way ID, but it is not independent official evidence of road naming or arrondissement attribution. Do not use it to promote a street name or to override the legal description.

- Forest Atlas service: https://gis.forest-atlas.org/server/rest/services/cog/Paysage_CARPE_fr/MapServer
- Detailed road layer 37: https://gis.forest-atlas.org/server/rest/services/cog/Paysage_CARPE_fr/MapServer/37
- Railway layer 36: https://gis.forest-atlas.org/server/rest/services/cog/Paysage_CARPE_fr/MapServer/36
- OSM bridge way: https://www.openstreetmap.org/way/422526963

**Decision:** do not draw component 4 from the current layer-36 polyline. The next collection must locate the actual railway track geometry near the legal bridge endpoint and trace it to the Rue Lénine crossing.

## Better-matched OSM railway segment found (2026-12-06)

A local Overpass query for `railway=rail` identified the main CFCO track as OSM way **277878972**, tagged `operator=CFCO`, `usage=main`, `gauge=1067`. This is a much better match for the legal component than the generalized Forest Atlas layer-36 polyline.

The track way shares a mapped level-crossing node with OSM way **23500640** at node **4551536266** (15.2708240, -4.2619835). Way 23500640 is currently tagged `name=Rue d'Impfondo`, `old_name=Rue Lénine`. The shared node establishes a topological road/rail crossing candidate for the law's Rue Lénine reference; it does not alone decide the current official street name.

The same CFCO track intersects both mapped Pont du Centenaire bridge ways:
- way **422526963** at approximately [15.2647073, -4.2614225];
- way **422527000** at approximately [15.2644677, -4.2614956].

The candidate rail segment from node 4551536266 to the farther bridge-span intersection is approximately **723 m** along the track. The first span intersects the track at about 695 m and the second at about 723 m; both are retained as the Pont du Centenaire bridge-complex envelope. The exact legal bridge-side endpoint remains a review item rather than an arbitrary choice.

The candidate segment and both bridge intersections are stored in:
`data/reference/poto_poto_railway_legal_segment_candidate.geojson`.

**Interpretation:** this is the first useful topological reconstruction of legal component 4: bridge → CFCO mainline → Rue Lénine crossing candidate. It is still a candidate geometry, not the complete legal boundary and not a substitute for the law. Continue component 5 along the Rue d'Impfondo / former Rue Lénine candidate toward the Madoukou bridge.

Sources:
- OSM railway way: https://www.openstreetmap.org/way/277878972
- OSM road way (Rue d'Impfondo, old name Rue Lénine): https://www.openstreetmap.org/way/23500640
- Pont du Centenaire ways: https://www.openstreetmap.org/way/422526963 and https://www.openstreetmap.org/way/422527000
- Railway crossing node: https://www.openstreetmap.org/node/4551536266
- Overpass endpoint used: https://ovp.dresel.systems/api-af/interpreter

Attribution: © OpenStreetMap contributors, ODbL 1.0.

### Rue Lénine identity caveat added 2026-12-06

The railway crossing at node 4551536266 is topologically shared by CFCO way 277878972 and way 23500640. However, way 23500640 is named **Rue d'Impfondo** and only carries **old_name=Rue Lénine**. OpenAlfa maintains separate street pages for Rue Lénine and Rue d'Impfondo, and lists Rue d'Impfondo as adjacent to Rue Lénine. This means the old-name tag is an unresolved identity conflict, not proof that way 23500640 is the legal Rue Lénine named in the 2011 law.

Local business/address references do independently place Rue Lénine near Pont Madoukou M'foa (including 40 Rue Lénine, Poto-Poto), but they do not identify the precise road centerline or bridge crossing. The evidence is catalogued in `data/evidence/poto_poto_rue_lenine_madoukou_evidence.csv`.

**Decision:** retain the 723 m railway geometry as a candidate from the Pont du Centenaire bridge complex to a mapped road crossing, but do not label that endpoint as the legally confirmed Rue Lénine crossing until the road identity is resolved.

### Independent Rue Lénine–Madoukou anchors added

Two additional records help locate the legally described road-watercourse connection:
- A municipal planning document reproduced in the IRD archive (1985) describes Rue Lénine from Pont Madoukoutsekélé to CEP GAMFO-OLILOU.
- A 2023 legal notice gives 43 Rue Lénine at the crossing with Madoukou de la Mfoa, in arrondissement 4 Moungali.

These support the existence and corridor of the Rue Lénine–Madoukou connection, but neither provides surveyed centerline coordinates. The 2023 address is explicitly in Moungali, so it is a useful cross-arrondissement anchor, not a reason to extend the Poto-Poto polygon beyond the law. The source records and limitations are tracked in `data/evidence/poto_poto_rue_lenine_madoukou_evidence.csv`.

### Official historical crosswalk: Rue Impfondo → Rue Lénine

A decisive historical source is the **Délibération n°17-69 du 30 novembre 1969**, published in the Journal officiel of 15 April 1970, no. 8, Article 4(c)-(d). It defines Poto-Poto's northern boundary from the bridge on Madoukoutsékélé at the Rue Impfondo crossing, along Rue Impfondo to its crossing with the CFCO, then along the railway. It also states that Rue Impfondo formed Moungali's southern boundary.

The 2011 Law 11-2011, Article 2, describes the same sequence in reverse: from Pont du Centenaire along CFCO to Rue Lénine, then along Rue Lénine to the bridge over Madoukou. This strongly supports the historical identity of the corridor as Rue Impfondo / Rue Lénine. OSM way 23500640 (Rue d'Impfondo, `old_name=Rue Lénine`) shares node 4551536266 with the CFCO mainline way 277878972 at the mapped railway crossing.

This resolves the naming question to a strong historical route match; it does **not** complete the road geometry. The OSM road line remains fragmented and the continuation to the Madoukou bridge must still be reconstructed. Do not mark component 5 geometry as validated until the road-to-bridge trace is complete.

Official source: https://www.sgg.cg/JO/1970/congo-jo-1970-08.pdf#page=19
Current legal control: https://www.sgg.cg/JO/2011/congo-jo-2011-21.pdf#page=5

### Component 5 connected road chain and Madoukou bridge candidate

The legal sequence is now represented by a continuous OSM way chain from the CFCO crossing to a mapped bridge at Madoukou:
`23500640 → 336089344 → 336089339 → 336089343`.

- Way 23500640: Rue d'Impfondo, `old_name=Rue Lénine`, includes CFCO crossing node 4551536266.
- Way 336089344: short bridge segment on Rue d'Impfondo connecting the first road segment to way 336089339.
- Way 336089339: continuous Rue d'Impfondo road geometry.
- Way 336089343: bridge=yes segment on Rue d'Impfondo at the Madoukou crossing.
- Way 1209618434: named Madoukou river; its endpoint is approximately 5.15 m from bridge way 336089343.
- Way 336089341 (Rue Lenine) begins at the far-side node 3431715795 of bridge way 336089343.

The assembled road chain contains 34 coordinates and is approximately **1,733 m** long from the CFCO crossing to the far side of the bridge. It is stored in `data/reference/poto_poto_rue_lenine_madoukou_boundary_candidate.geojson`.

This is now a strong connected geometry candidate for legal component 5, supported by the 1970 official Rue Impfondo boundary sequence and the 2011 Rue Lénine description. It is not yet marked legally validated: the exact river/bridge intersection and the legal line placement still require visual review against available imagery or an official plan.

### Component 6: Madoukou to Rue des Balaris crossing candidate

The mapped Madoukou river continues from the Rue d'Impfondo bridge-side node 11206707709 along OSM way **361735130** to node **253180464**. This waterway is tagged `name=Madoukou`, `waterway=river`, `boundary=administrative`, `admin_level=6`. Its mapped length is approximately **1,035 m**.

At the Rue des Balaris end, OSM way **331592700** is named Rue des Balaris. It shares node **3431715803** with bridge=yes way **336089333**. The Madoukou way endpoint node 253180464 is approximately **16.87 m** from that bridge segment. Thus the river and the mapped road bridge are spatially close, but they do not share a node; the exact ponceau position is still a candidate, not a confirmed intersection.

The watercourse and crossing candidate are stored in `data/reference/poto_poto_madoukou_balaris_boundary_candidate.geojson`. Component 7 continues along Rue des Balaris from the bridge/crossing area toward the Gare PV roundabout. The evidence and limitations are tracked in `data/evidence/poto_poto_rue_lenine_madoukou_evidence.csv`.


### Component 7: Rue des Balaris road segment

OSM way **331592700** is named Rue des Balaris. It connects the Madoukou/Rue des Balaris bridge-side node **3431715803** to the next junction node **435983986** over approximately **395 m** (15 coordinates). This line is stored in `data/reference/poto_poto_rue_des_balaris_boundary_candidate.geojson`. The junction also connects to several residential roads and Avenue de France.

### Component 8: Gare PV roundabout confirmed; connector still open

OSM way **422488340** is explicitly named **Rond-point de la Gare PV**. It confirms the legal destination of component 8. Rue des Balaris ends at junction node 435983986; candidate connecting ways include residential ways 23500530 and 23500533, residential way 331592701, and Avenue de France way 37368717. None has yet been traced continuously to the Gare PV roundabout, so the unnamed connector remains unresolved and no name is assigned.
### Component 8: partial approach traced; final connection still missing (2026-12-06)

A direct inspection of OSM API way geometries refines the connector search:

- Way **23500533** is an unnamed `highway=residential` line from Rue des Balaris junction node **435983986** to node **3309605670**. It has six coordinates and measures approximately **325 m**.
- Its terminal node at [15.2914283, -4.2609920] is approximately **193 m** from the nearest node of the Gare PV roundabout way **422488340**.
- Node 3309605670 also belongs to residential way **324237858**. That way turns back west/northwest; it does not provide the missing eastward continuation to the roundabout.
- Several queried nodes of roundabout way 422488340 returned only the roundabout itself, with no connected access-road way in the inspected OSM topology.

This narrows the issue: the mapped candidate approach is 23500533, but the remaining approximately 193 m is not represented as a continuous connected road in the inspected OSM data. It may be an unmapped street, an incompletely mapped access segment, or a geometry gap; the current evidence does not distinguish these. Do not draw a straight-line bridge, do not promote a nearby road name, and do not mark component 8 complete. The legal wording remains **Rue non dénommée**. Next validation should inspect Google Maps/satellite imagery and local or official plans around the gap, then trace any visible continuation to an actual roundabout node.

Additional evidence rows LEN-016 to LEN-018 record the partial approach, the terminal residential junction, and the roundabout connectivity check.
