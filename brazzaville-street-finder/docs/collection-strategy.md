# Stratégie d'inventaire à grande échelle — Brazzaville

## Décision d'architecture

TinyFish n'est pas le collecteur principal. Son usage est réservé aux cas ambigus qui nécessitent une interaction visuelle ponctuelle. Aucun nouveau crédit MapsScraper n'est consommé sans autorisation explicite.

Le pipeline doit maximiser les données réutilisables, garder une provenance par observation et éviter de confondre segments routiers, rues nommées et adresses.

## Sources et rôles

| Source | Rôle | Limite à conserver |
|---|---|---|
| OpenStreetMap (Overpass) | Géométries routières, tags et identifiants OSM | Couverture communautaire incomplète ; un way n'est pas une rue |
| Overture Maps Transportation | Deuxième jeu de données routières ouvert, avec identifiants GERS et attributs | Intègre notamment OSM et TomTom ; une concordance avec OSM n'est pas une corroboration indépendante |
| ARMP, Journal officiel, mairie, documents publics | Noms et ancrages d'adresses documentés | Une adresse confirme un point d'usage, pas les extrémités ni toute la géométrie |
| Annuaires locaux | Génération de candidats et adresses | Données dynamiques, erreurs et doublons possibles |
| Google Maps | Découverte visuelle des libellés routiers | Ne pas aspirer ou republier les données propriétaires ; un libellé ne prouve pas le tracé complet |
| Témoignages locaux | Connaissance de terrain, résolution de conflits | Garder l'auteur/type de preuve et ne pas les présenter comme documents officiels |

## Pipeline de collecte sans navigation automatisée répétitive

### Étape 1 — Réutiliser les extractions OSM existantes

- Réutiliser les snapshots versionnés dans `data/collection_runs/`.
- Distinguer les ways nommés des ways sans nom.
- Conserver séparément `name`, `name:fr`, `official_name`, `alt_name`, `loc_name` et `old_name`.
- Ne jamais créer un nom en copiant celui du way nommé le plus proche.

### Étape 2 — Ajouter Overture par extraction géographique

Overture publie les thèmes en GeoParquet dans le cloud. Télécharger uniquement le thème `transportation`, type `segment`, qui intersecte l'emprise de Brazzaville (bbox communale ou bbox des tuiles de collecte). Utiliser le client Python Overture ou DuckDB pour filtrer dans le cloud et exporter un GeoJSON/GeoParquet local.

Références :
- [Guide officiel Transportation](https://github.com/overturemaps/docs/blob/main/docs/guides/transportation/index.mdx)
- [Accès au catalogue et aux fichiers cloud](https://github.com/overturemaps/docs/blob/main/docs/getting-data/cloud-sources.mdx)
- [Guide DuckDB](https://github.com/overturemaps/docs/blob/main/docs/getting-data/duckdb.mdx)

Conserver au minimum : release Overture, GERS id, noms/variantes, classe de route, bbox, géométrie et métadonnées de source disponibles. Vérifier le schéma exact de la release avant d'écrire le parseur ; ne pas supposer les noms de colonnes.

### Étape 3 — Faire une comparaison géospatiale, pas une fusion aveugle

- Normaliser les textes uniquement pour produire des clés de comparaison (Unicode, casse, espaces, ponctuation). Garder la forme originale.
- Comparer les lignes OSM/Overture par intersection spatiale, distance et proportion de longueur commune.
- Classer les résultats : correspondance probable, correspondance partielle, conflit de nom, segment non apparié.
- Les seuils spatiaux doivent être configurables et testés sur des exemples locaux. Une correspondance géométrique n'établit pas à elle seule le caractère officiel du nom.
- Ne pas fusionner deux rues sur la seule égalité de nom : une même appellation peut désigner plusieurs voies distinctes.
- Ne pas fusionner deux noms proches sans preuve d'alias.

### Étape 4 — Construire une file de recherche géographique

- Utiliser la limite communale OSM comme emprise initiale, sans confondre la limite de commune avec les limites exactes des quartiers.
- Générer une grille régulière de cellules avec un léger chevauchement.
- Chaque cellule reçoit un identifiant stable, une bbox, un statut, une date de revue et les sources déjà consultées.
- La revue Google Maps est manuelle et opportuniste : une cellule peut être examinée dans le navigateur ordinaire sans appeler TinyFish.
- Enregistrer seulement les libellés effectivement lisibles dans la vue ; joindre l'URL, le niveau de zoom, la date et une capture si disponible.
- Les vues partielles ne doivent jamais faire passer tout un arrondissement au statut « terminé ».

### Étape 5 — Prioriser les vérifications

Priorité haute :
1. noms connus localement mais absents d'OSM ;
2. rues documentées par des adresses dans plusieurs quartiers ;
3. divergences entre Google Maps, OSM, Overture et documents ;
4. rues sans nom OSM situées dans des secteurs denses avec de nombreuses adresses ;
5. zones périphériques ou cellules jamais examinées.

TinyFish n'est utilisé que si une question visuelle précise ne peut pas être résolue autrement. Chaque exécution doit avoir un objectif limité, une liste de faits à vérifier et une condition d'arrêt.

## Modèle de preuve et états

Un nom candidat et une géométrie candidate sont deux objets différents.

- `candidate` : le nom est découvert, mais pas suffisamment corroboré.
- `reported` : témoignage local enregistré, sans prétendre à une preuve documentaire.
- `corroborated` : plusieurs éléments compatibles soutiennent l'existence ou un ancrage, avec leur dépendance entre sources explicitée.
- `accepted` : nom validé selon les règles du projet et relié à un ou plusieurs tronçons par preuve spatiale suffisante.
- `conflict` : des sources crédibles se contredisent ; ne pas choisir arbitrairement.

Les adresses restent des ancrages. Une rue qui traverse plusieurs quartiers conserve une seule identité et plusieurs associations de localité. Les géométries restent séparées jusqu'à leur validation.

## Indicateurs à suivre

Ne pas utiliser un seul « nombre de rues » qui mélange les objets. Publier séparément :
- nombre de ways OSM ;
- nombre de segments Overture ;
- nombre de segments nommés par source ;
- nombre de noms distincts candidats après normalisation ;
- nombre de rues acceptées ;
- nombre d'ancrages d'adresses ;
- nombre de cellules cartographiques examinées / total ;
- nombre de conflits ouverts.

## État de départ — 3 décembre 2026

- OSM : snapshot communal précédemment collecté, 15 657 ways dont 1 121 nommés et 14 536 sans nom. Ce sont des segments, pas des rues.
- Google Maps : une vue à zoom 16 a été examinée près de Moungali ; 16 libellés routiers ont été relevés. Cette observation ne couvre qu'une fenêtre, pas tout l'arrondissement.
- Moungali : Rue Bomitaba et Avenue Maya-Maya sont visibles comme libellés Google Maps dans cette vue.
- Les autres zones ne sont pas déclarées examinées par défaut.
- Aucun crédit MapsScraper supplémentaire n'est autorisé par cette stratégie.

## Conditions de qualité avant toute publication

- Chaque nom doit avoir une source, une date et une portée de preuve.
- Chaque association quartier/rue doit indiquer si elle vient d'une adresse, d'un témoignage, d'une limite administrative ou d'une géométrie vérifiée.
- Chaque rapprochement OSM/Overture doit conserver les deux identifiants et la méthode de rapprochement.
- Les valeurs manquantes restent manquantes ; ne pas compléter par proximité ou intuition.
- Les tests doivent vérifier la stabilité des identifiants, l'absence de doublons non expliqués, les conflits de noms et la traçabilité des exports.


### Implémentation du collecteur Overture — 3 décembre 2026

Le premier collecteur optionnel est disponible dans `src/collect_overture.py` :
- utilise le client officiel Overture via `uvx`, qui résout la release courante depuis le catalogue STAC ;
- télécharge uniquement les segments `transportation/segment` d'une bbox, sans télécharger le monde entier ;
- conserve une copie GeoJSON brute, les identifiants GERS, la géométrie, les noms et les métadonnées `sources[]` ;
- produit un CSV de revue des segments nommés, sans les intégrer au registre des rues ;
- refuse d'écraser un dossier de sortie non vide ;
- valide les identifiants uniques et les géométries linéaires avant export.

La bbox par défaut `15.10,-4.40,15.45,-4.10` est une enveloppe de collecte prudente, **pas** la frontière officielle de la commune. Elle devra être comparée à la limite de la relation OSM 16370691 et ajustée si nécessaire. Les tests de parsing utilisent des fixtures et n'appellent aucun service distant.

Guide d'exécution : [docs/overture-collector.md](overture-collector.md). Aucun appariement OSM/Overture ni renommage automatique n'est encore implémenté.
