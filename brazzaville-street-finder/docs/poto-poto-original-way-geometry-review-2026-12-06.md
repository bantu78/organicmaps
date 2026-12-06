# Poto-Poto — contrôle des géométries OSM originales et continuité

**Date du contrôle :** 6 décembre 2026  
**Collecte source :** GitHub Actions run `47660184438`, commit de collecte `aa7d2a99397859a5b4179d0ae7d98e64bc10d543`  
**Zone de collecte :** commune de Brazzaville, relation OSM `16370691`  
**Attribution :** © OpenStreetMap contributors, ODbL 1.0

## Résultat du rapprochement source

La collecte contenait 15 250 voies communales. Les 170 identifiants `way` du calque de revue des 104 rues ont tous été retrouvés dans le GeoJSON routier communal d'origine.

| Indicateur | Résultat |
|---|---:|
| Identifiants OSM examinés | 170 |
| Géométries originales retrouvées | 170 |
| Géométries LineString invalides ou absentes | 0 |
| Entrées d'inventaire ayant au moins un candidat géométrique | 62 |
| Tronçons rattachés à un identifiant maître | 166 |
| Tronçons avec identité maître non résolue | 4 |
| Géométries promues au statut validé | **0** |

Les 4 identités toujours non résolues sont les trois ways de **PPT-018 — Avenue du Cardinal Émile Biayenda (ex-Foch)** et le way de **PPT-049 — Rue Enyelle**. Elles restent explicitement sans `street_id`.

## Contrôle de continuité

Les géométries originales non découpées ont été comparées par extrémités, avec une tolérance de connexion de 2 mètres calculée par distance haversine sur WGS84. Les ways d'une même entrée ont été regroupés lorsqu'au moins une paire de leurs extrémités était à 2 m ou moins.

| Indicateur | Résultat |
|---|---:|
| Entrées avec une seule composante connectée dans l'extrait | 39 |
| Entrées avec plusieurs composantes | 23 |
| Ways de moins de 10 m | 8 |

### Plus grands écarts entre composantes

| Inventaire | Rue | Ways | Composantes | Écart minimal entre les composantes les plus éloignées |
|---|---|---:|---:|---:|
| PPT-029 | Boulevard Denis Sassou-Nguesso | 5 | 5 | 2 689,4 m |
| PPT-021 | Avenue du Sergent Malamine | 3 | 3 | 1 440,6 m |
| PPT-056 | Rue Makoua | 3 | 3 | 985,5 m |
| PPT-059 | Rue Mbetis | 3 | 3 | 863,0 m |
| PPT-027 | Avenue Paul Doumer | 3 | 2 | 515,0 m |
| PPT-055 | Rue Makoko | 3 | 3 | 346,7 m |
| PPT-036 | Rue Batéké | 3 | 3 | 133,5 m |
| PPT-043 | Rue de Maya-Maya | 3 | 2 | 70,0 m |
| PPT-053 | Rue Louingui | 3 | 3 | 58,4 m |
| PPT-031 | Route de la Corniche | 12 | 4 | 53,4 m |

Un écart élevé n'est pas une preuve d'erreur : une voie peut être segmentée à des carrefours, inclure plusieurs tronçons ou être mal rapprochée par son nom. De même, une seule composante connectée ne prouve ni l'appartenance à Poto-Poto ni l'exhaustivité de la rue. Les 23 entrées multi-composantes constituent une file prioritaire de revue spatiale.

## Artefacts générés

La commande `src.screen_poto_poto_original_ways` produit à chaque collecte :

- `poto_poto_original_way_geometry_review.geojson` : les 170 ways avec leurs **géométries originales non découpées**, nom d'inventaire, identifiant OSM et avertissements ;
- `poto_poto_geometry_topology_review.csv` : un rapport de continuité par entrée d'inventaire ;
- `poto_poto_original_way_geometry_summary.json` : les compteurs de contrôle ;
- `poto-poto-original-way-geometry-review.kml` : une couche KML regroupée par rue, importable pour revue visuelle dans Organic Maps.

Tous ces éléments sont marqués `review_required`. Le KML est un support de vérification et non une couche de rues validées ; les géométries originales peuvent dépasser l'arrondissement.

## Règles de publication maintenues

1. La relation OSM `16357198` demeure un masque provisoire de recherche, jamais une limite administrative légale.
2. La superficie légale de Poto-Poto reste 9,32 km² selon la loi 11-2011 ; aucune géométrie de frontière n'est inventée pour faire correspondre les ways.
3. Aucun `map_status=ready` ni `geometry_status=validated` n'est généré par ce contrôle.
4. Aucun changement n'est apporté aux données OpenStreetMap.
5. La validation finale exige encore l'identité de rue et l'attribution locale confirmées, le tracé complet au niveau de la rue, puis une revue cartographique.

**Conclusion :** la géométrie source est maintenant disponible et contrôlée pour les 170 candidates ; l'étape de continuité a isolé 23 rues à revoir. Le lot est prêt pour une revue spatiale plus fine, pas pour une publication comme couche cartographique validée.
