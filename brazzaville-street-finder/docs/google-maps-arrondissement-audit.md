# Google Maps visual audit — first two arrondissement batches

**Date:** 2026-12-03  
**Method:** Targeted visual inspection of Google Maps through TinyFish. Only road labels actually rendered on the map were captured. Business names, neighbourhood labels, and landmarks were excluded.

## Makélékélé

- 8 viewports sampled at zoom levels 15–16.
- 26 distinct visible road labels recorded.
- Areas sampled: southwest residential streets, central ORSTOM / Auberge de Gascogne corridor, Rue du Pool, east-central Château d'Eau area, southeast, and southern access corridors.
- Coverage remains partial; the full 3x3 grid was not completed.

## Ouenzé

- Central built-up area sampled over approximately 3x2 viewports at zoom levels 15–17.
- 10 visible road labels recorded.
- Far northern and eastern edges were not systematically inspected; smaller residential alleys remain incomplete.

## Data handling

All map observations are stored in `google_maps_arrondissement_label_review.csv`. New labels were added to `streets.csv` as `candidate`, not as official or fully confirmed streets. Existing identities were reused where normalized names matched; no new geometry, endpoints, or street continuity were inferred. Locality links are only provisional map-label anchors.

Potential conflicts preserved:
- Rue Moukoundzi Ngouaka / Rue Moukoumdzi Ngouaka: spelling variant in separate viewports.
- Avenue Loutassi / Rue Loutassi: Google Maps rendered both road-type forms in some tiles.

## Source limitations

Google Maps label visibility changes with zoom and panning. These observations are map-label evidence only, not a municipal road register and not a substitute for road geometry. The audit did not complete full arrondissement coverage.
