# Poto-Poto — dépistage de continuité des géométries candidates

Date : 6 décembre 2026  
Entrée : artefact de collecte GitHub Actions `47652307656`, couche `poto_poto_104_map_review.geojson`  
Statut : diagnostic technique interne, non-validant

## Méthode

- Projection métrique : WGS84 vers UTM zone 33 Sud (EPSG:32733), adaptée à la zone de Brazzaville.
- Regroupement par identifiant de rue du registre (`street_entry_id`).
- Décomposition des géométries LineString/MultiLineString en composants linéaires.
- Deux composants sont considérés connectés si au moins une paire de leurs extrémités est distante de 2 mètres ou moins.
- Le nombre de composants est un indicateur de dépistage seulement. Il ne prouve ni l'identité officielle du tracé, ni l'appartenance à Poto-Poto, ni l'exhaustivité de la rue. Les croisements intermédiaires, les voies séparées, les bretelles et les coupures dues au masque peuvent créer des groupes distincts légitimes.

## Résultat

- 174 features candidates initiales.
- 64 identifiants de rues représentés.
- 39 rues ont un seul groupe connecté selon ce critère.
- 25 rues ont plusieurs groupes à examiner.
- Aucune géométrie n'est promue au statut validé ou prête à publier.

## Priorité de revue — plus grand écart entre groupes

| ID | Rue du registre | Composants | Écart minimal entre groupes |
|---|---|---:|---:|
| PPT-021 | Avenue du Sergent Malamine | 3 | 202,0 m |
| PPT-043 | Rue de Maya-Maya | 2 | 69,7 m |
| PPT-016 | Avenue des Bornous | 2 | 49,5 m |
| PPT-004 | Avenue Alphonse Fondère | 2 | 23,5 m |
| PPT-017 | Avenue du Camp | 2 | 23,4 m |
| PPT-026 | Avenue Orsi | 2 | 17,7 m |
| PPT-034 | Rue Bakotas | 2 | 16,8 m |
| PPT-051 | Rue Kouyous | 2 | 16,5 m |
| PPT-061 | Rue Mbokos | 2 | 15,5 m |
| PPT-063 | Rue Yakomas | 2 | 13,4 m |
| PPT-033 | Rue Bacongo | 2 | 13,2 m |
| PPT-055 | Rue Makoko | 3 | 12,9 m |
| PPT-009 | Avenue de l'Amitié | 2 | 12,1 m |
| PPT-056 | Rue Makoua | 3 | 11,9 m |
| PPT-059 | Rue Mbetis | 3 | 11,4 m |
| PPT-048 | Rue du Colonel Brisset | 2 | 10,2 m |
| PPT-031 | Route de la Corniche | 4 | 8,8 m |
| PPT-036 | Rue Batéké | 3 | 7,8 m |
| PPT-029 | Boulevard Denis Sassou-Nguesso | 5 | 7,4 m |
| PPT-010 | Avenue de l'Indépendance | 2 | 7,3 m |
| PPT-027 | Avenue Paul Doumer | 3 | 6,2 m |
| PPT-023 | Avenue Loutassi | 2 | 5,5 m |
| PPT-053 | Rue Louingui | 3 | 4,4 m |
| PPT-037 | Rue Bayas | 2 | 4,3 m |
| PPT-005 | Avenue Amilcar Cabral | 3 | 2,6 m |

## Décision de travail

1. Examiner d'abord PPT-021, PPT-043 et PPT-016 sur le fond de carte et les sources d'adresses.
2. Pour les écarts inférieurs à 25 m, déterminer si les extrémités correspondent à une coupure artificielle, un carrefour, une voie parallèle ou des tronçons réellement distincts.
3. Conserver les identifiants OSM et la provenance pour chaque morceau ; ne jamais fusionner automatiquement des lignes uniquement parce qu'elles sont proches.
4. Ne pas confondre une correspondance de nom avec une validation géographique ou administrative.

## Limites connues

Le dépistage porte sur les candidats déjà découpés au moyen de la relation OSM 16357198, utilisée exclusivement comme masque de recherche non vérifié. La limite légale de référence reste la superficie de 9,32 km² fixée par la loi 11-2011. Cette analyse ne modifie pas le fond OSM et ne certifie aucun segment.
