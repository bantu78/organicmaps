# Couche de revue cartographique unifiée — 104 entrées Poto-Poto

Ce pipeline relie les géométries OSM candidates déjà associées aux identifiants temporaires `PPT-xxx` à la table de rapprochement des 104 entrées et aux `street_id` stables lorsqu'ils sont non ambigus.

## Génération

Après la collecte OSM communale et la génération des candidats :

```bash
python -m src.build_poto_poto_osm_candidates --roads data/collection_runs/<run>/roads/brazzaville_roads.geojson
python -m src.link_poto_poto_inventory
python -m src.build_poto_poto_104_map_review
python -m src.export_organicmaps_kml --review-candidates \\\n  --input data/map/poto_poto_104_map_review.geojson \\\n  --output data/exports/poto-poto-104-review.kml
```

Le script `build_poto_poto_104_map_review.py` produit :

- `data/map/poto_poto_104_map_review.geojson` : géométries OSM candidates, reliées à l'entrée d'inventaire et au `street_id` seulement si le rapprochement est unique ;
- `data/map/poto_poto_104_map_review.csv` : exactement une ligne par entrée de l'inventaire, y compris les entrées sans géométrie.

Le fichier source `poto_poto_inventory_street_id_crosswalk.csv` demeure la référence des 104 entrées. Les collisions de noms ne reçoivent aucun `street_id` arbitraire. Les entrées sans géométrie restent visibles dans le CSV de suivi, pas sous forme de lignes fictives.

## Séparation des statuts

Toutes les géométries générées restent `review_required` et `candidate_clipped_to_unverified_relation`. Le contour OSM 16357198 est une emprise de recherche seulement : son aire géodésique calculée (12,442 km²) diffère de l'aire légale de 9,32 km² fixée par la loi n°11-2011. La couche ne doit donc jamais être présentée comme la limite légale ou comme la carte définitive.

Le KML produit avec `--review-candidates` est un overlay de revue importable dans Organic Maps. Il ne modifie ni OSM, ni le graphe routable natif, ni les statuts des identités. La publication finale nécessite la reconstruction et la vérification de la frontière légale, puis la validation individuelle des géométries et des localités.
