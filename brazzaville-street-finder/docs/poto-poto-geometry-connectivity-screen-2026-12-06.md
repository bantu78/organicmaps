# Poto-Poto — contrôle de connectivité des géométries candidates

Date : 2026-12-06. Source : artefact de collecte OSM `brazzaville-street-finder-audit-47652307656`.

## Résultat

- Inventaire conservé : 104 entrées.
- Entrées avec géométrie candidate : 64.
- Voies candidates examinées : 174.
- Entrées connectées en un seul groupe à un seuil de 2 m : 41.
- Entrées présentant plusieurs groupes à ce seuil : 23.
- Entrées sans géométrie candidate : 40.

## Alertes de continuité à examiner

| ID | Rue | Voies candidates | Groupes à 2 m | Écart minimal entre groupes (m) |
|---|---|---:|---:|---:|
| PPT-004 | Avenue Alphonse Fondère | 4 | 2 | 23.5 |
| PPT-009 | Avenue de l'Amitié | 2 | 2 | 12.1 |
| PPT-010 | Avenue de l'Indépendance | 10 | 2 | 6.0 |
| PPT-016 | Avenue des Bornous | 2 | 2 | 49.5 |
| PPT-017 | Avenue du Camp | 4 | 2 | 23.4 |
| PPT-021 | Avenue du Sergent Malamine | 3 | 3 | 202.0 |
| PPT-023 | Avenue Loutassi | 2 | 2 | 5.2 |
| PPT-026 | Avenue Orsi | 2 | 2 | 17.7 |
| PPT-029 | Boulevard Denis Sassou-Nguesso | 5 | 5 | 6.0 |
| PPT-031 | Route de la Corniche | 12 | 4 | 7.4 |
| PPT-033 | Rue Bacongo | 3 | 2 | 13.2 |
| PPT-034 | Rue Bakotas | 2 | 2 | 16.8 |
| PPT-036 | Rue Batéké | 3 | 3 | 7.6 |
| PPT-037 | Rue Bayas | 2 | 2 | 4.3 |
| PPT-043 | Rue de Maya-Maya | 3 | 2 | 69.0 |
| PPT-048 | Rue du Colonel Brisset | 6 | 2 | 10.2 |
| PPT-051 | Rue Kouyous | 2 | 2 | 16.5 |
| PPT-053 | Rue Louingui | 3 | 3 | 4.3 |
| PPT-055 | Rue Makoko | 3 | 3 | 12.9 |
| PPT-056 | Rue Makoua | 3 | 3 | 11.9 |
| PPT-059 | Rue Mbetis | 3 | 3 | 11.3 |
| PPT-061 | Rue Mbokos | 3 | 2 | 15.5 |
| PPT-063 | Rue Yakomas | 4 | 2 | 3.0 |

## Méthode et limites

Les géométries candidates ont été projetées en UTM 33S (EPSG:32733). Deux voies candidates sont reliées dans ce contrôle si leur distance géométrique minimale est inférieure ou égale à 2 m. Les composantes sont calculées par graphe de proximité entre voies associées à chaque entrée du registre. Le seuil de 2 m est un outil de tri, pas une règle de validation cartographique.

Un groupe unique ne prouve ni l'identité officielle de la rue, ni son attribution administrative, ni la justesse de son tracé. Plusieurs groupes peuvent correspondre à des tronçons réellement séparés, à des intersections non jointives, à une coupure de données ou à un candidat erroné. Les écarts et longueurs sont calculés sur les géométries découpées par le masque OSM de recherche 16357198, qui n'est pas la limite légale de Poto-Poto. La superficie légale de 9,32 km² selon la loi 11-2011 reste la référence.

**Statut global : contrôle de présélection uniquement ; aucune géométrie n'est validée ni prête à publier sur cette seule base.**
