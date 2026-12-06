# Revue topologique des trois géométries prioritaires

Date : 6 décembre 2026  
Source : collecte routière Brazzaville, artefact `47652307656`  
Méthode : retour aux géométries OSM complètes des ways candidats, puis examen des extrémités et des ways routiers voisins dans un rayon de 12 m (projection UTM 33S).  
Statut : diagnostic de réseau, non validation officielle.

## Pourquoi la distance entre groupes ne suffit pas

Le contrôle précédent mesurait les groupes de lignes candidates par proximité de leurs extrémités. Un grand écart ne signifie pas nécessairement que la rue est coupée : chaque tronçon peut se terminer à une intersection, et un tronçon intermédiaire peut être non nommé ou porter un autre nom. Il faut donc regarder le réseau routier autour des extrémités, sans fusionner les voies automatiquement.

## PPT-021 — Avenue du Sergent Malamine

Trois ways nommés ont été retrouvés :

| Way OSM | Nom observé | Connexions visibles aux extrémités |
|---|---|---|
| 23342339 | Avenue du Sergent Malamine | Avenue Amilcar Cabral ; way primaire sans nom 422471832, à proximité du boulevard Denis Sassou-Nguesso |
| 322956955 | Avenue Sergent Malamine | Rue Moundzombo ; Rue Mbakas |
| 339555540 | Avenue Sergent Malamine | deux ways résidentiels sans nom : 37357325 et 23500518 |

**Décision :** conserver les trois tronçons comme candidats distincts. La variante « Avenue Sergent Malamine » est déjà une variante explicitement rapprochée de PPT-021 dans le code de liaison, mais cela ne prouve pas que les trois ways forment un seul axe continu. Les intersections et les voies sans nom nécessitent une lecture cartographique avant toute fusion.

## PPT-043 — Rue de Maya-Maya

Trois ways nommés :

| Way OSM | Nom observé | Observation |
|---|---|---|
| 422489601 | Rue de Maya-Maya | rejoint exactement le way 737187627 au point (15.275838, -4.264570) ; intersection avec Rue Mbochi |
| 737187627 | Rue de Maya-Maya | rejoint exactement le way 422489601 au même point ; autre extrémité près d'un way résidentiel sans nom 23500613 |
| 459245687 | Rue de Maya-Maya | petit segment distinct ; une extrémité touche le way résidentiel sans nom 459245691, l'autre n'a pas de voisin identifié dans le rayon de 12 m |

**Décision :** les ways 422489601 et 737187627 forment une chaîne géométrique connectée. Le way 459245687 reste une branche/occurrence séparée à examiner ; ne pas le rattacher automatiquement à la chaîne principale.

## PPT-016 — Avenue des Bornous

Deux ways nommés :

| Way OSM | Nom observé | Connexions visibles aux extrémités |
|---|---|---|
| 37362791 | Avenue des Bornous | way résidentiel sans nom 40097755 ; Avenue des Trois Martyrs (4692517) |
| 1103102213 | Avenue des Bornous | way résidentiel sans nom 23500518 ; Rue Mbakas (37364789) |

**Décision :** conserver deux tronçons candidats. Les extrémités se raccordent au réseau routier, mais aucun élément observé ne prouve que les deux segments sont les parties d'un même axe continu. Il faut vérifier les adresses, le plan et la morphologie des carrefours.

## Conclusion opérationnelle

- La revue des extrémités révèle des connexions au réseau qui n'étaient pas visibles dans le seul comptage des groupes.
- Les voies sans nom servent ici à comprendre la topologie ; elles ne deviennent pas des rues nommées.
- Les intersections avec une autre rue ne justifient pas la fusion de deux noms.
- Les 3 identités restent au statut `review_required`. Aucune géométrie n'est déclarée map-ready.
- Pour la prochaine validation, rechercher des adresses officielles géolocalisables le long de chaque tronçon et comparer les alignements au plan de quartier, sans réutiliser le masque OSM comme limite légale.
