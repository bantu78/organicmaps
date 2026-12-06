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
