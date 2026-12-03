# Google Maps visual road-label audit — arrondissement batch 2

Date: 2026-12-03. All observations are map-label candidates, not official confirmations or complete street geometries.

## Structured visual captures
- Poto-Poto: 13 labels, core built-up area, zoom 15–17; edges not complete.
- Madibou: 10 labels; partial grid; shortened and spelling variants preserved.
- Moungali: 16 labels around the built-up areas surrounding Maya-Maya airport; partial.
- Bacongo: structured output was empty. Only weak mentions in run limitations (Rue Tsaba, Rue Mbama, Av. Simon Kimbangou/Kimbangu) were recorded as low-confidence hints.
- Talangaï: Rue Assoko and Rue Ndolo mentioned from one center viewport only.
- Djiri: Rue NGAMBELE mentioned near 242 Rue NGAMBELE from a single viewport only.
- Mfilou: attempted but no complete road label was captured; overlay/partial text issues. No new street candidates added.

## Data quality
Existing registry identities were reused when exact normalized names matched. English map labels (e.g. "la Barrière Street", "Likouala Bis Street") are preserved literally and not translated automatically. Rue Mboshi is not merged with Rue Mbochi. Rue Mfoa is not automatically merged with Rue de la Mfoa. All new records remain candidate status. Locality links are provisional map-label anchors, not proof of legal arrondissement limits or street continuity.

See `google_maps_arrondissement_batch2_review.csv` for the row-level audit.
