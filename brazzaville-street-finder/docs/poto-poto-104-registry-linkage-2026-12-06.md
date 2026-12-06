# Poto-Poto — rapprochement des 104 entrées avec les identités StreetFinder

Date : 6 décembre 2026

## Résultat du rapprochement conservateur

Le fichier `poto_poto_map_inventory.csv` contient 104 entrées de travail. Elles ne représentent pas 104 identités de rue toutes uniques : elles rassemblent des noms de segments OSM, des adresses et annuaires officiels, des références historiques, des variantes et des références à la limite administrative.

Un rapprochement par nom normalisé (accents, casse, espaces et ponctuation neutralisés) avec le registre maître `streets.csv` donne :

- 90 correspondances exactes et uniques, reliées à un `street_id` stable ;
- 4 noms présents plusieurs fois dans le registre maître, laissés sans attribution automatique : Rue Enyelle, Rue Moukoukoulou, Rue Lékana et Rue Ossélé ;
- 10 entrées sans correspondance exacte, conservées pour revue manuelle.

Les quatre collisions ont plusieurs identifiants candidats dans le CSV de correspondance. Les dix entrées sans correspondance peuvent relever d'un alias, d'une variante orthographique, d'une mention historique ou d'une identité distincte. Aucun rapprochement flou n'est appliqué.

## Fichiers ajoutés

- `data/registry/poto_poto_inventory_street_id_crosswalk.csv` : une ligne pour chacune des 104 entrées, avec résultat et motif.
- `src/link_poto_poto_registry_ids.py` : génération reproductible du rapprochement.
- `tests/test_link_poto_poto_registry_ids.py` : tests des règles de normalisation, de collision et de non-fusion automatique.

## Ce que ce résultat ne signifie pas

Une correspondance avec un `street_id` ne valide ni l'identité administrative à Poto-Poto, ni le tracé, ni l'appartenance d'un tronçon à la rue. Le CSV garde donc toutes les entrées à `geometry_status=missing` et `map_status=not_map_ready`. Aucun statut de confirmation du registre maître n'est modifié.

Le fichier `street_segments.csv` reste vide et `poto_poto_streets.geojson` reste volontairement sans géométrie validée. Il n'est donc pas encore possible de produire une carte finale fiable des 104 entrées.

## Étape géographique suivante

Récupérer à nouveau les géométries des 174 segments OSM de revue mentionnés dans la précédente analyse, conserver leurs identifiants OSM et l'attribution ODbL, puis les rapprocher des 64 identités issues de noms OSM. Les segments doivent ensuite être vérifiés par rapport à la limite légale de Poto-Poto (9,32 km² selon la loi n°11-2011), et non validés par la seule intersection avec la relation OSM provisoire. Les 40 autres entrées doivent être traitées à partir de leurs preuves documentaires et d'ancrages géographiques, sans transformer les points d'adresse en tracés de rue.

## Commande de reproduction

Depuis `brazzaville-street-finder` :

```bash
python -m src.link_poto_poto_registry_ids
python -m unittest tests.test_link_poto_poto_registry_ids -v
```
