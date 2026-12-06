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
