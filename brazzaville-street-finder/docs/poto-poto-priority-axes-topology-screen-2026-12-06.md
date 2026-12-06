# Poto-Poto — revue topologique des axes prioritaires (2026-12-06)

## Portée et méthode

Cette revue porte sur huit noms prioritaires déjà présents dans l'inventaire des candidats OSM découpés par le masque de recherche OSM relation 16357198. Les identifiants de voies et longueurs ci-dessous sont repris de l'extrait routier OSM de Brazzaville, en utilisant la géométrie complète de chaque way lorsqu'elle est disponible. Les longueurs sont arrondies au mètre et servent uniquement à repérer les relations topologiques.

Le masque OSM n'est pas la limite légale de Poto-Poto. La présence d'un way dans cet extrait ne confirme ni l'appartenance administrative, ni le nom officiel, ni l'identité d'une rue. Les géométries restent donc en statut `review_required`. Aucune fusion automatique, aucune promotion en couche publiable et aucune modification OSM ne sont effectuées.

## Résultats par axe

### Route de la Corniche — 12 ways candidats

- Ways principaux 400728798 (937 m) et 422456208 (942 m) sont deux tracés presque parallèles, avec des extrémités qui se rejoignent au voisinage des petits connecteurs 422456212 (12 m) et 422456216 (10 m).
- 422456219 (271 m), 422456220 (399 m) et 422456221 (147 m) prolongent le réseau vers le nord-est.
- 448547804 (900 m) et 618529860 (898 m) forment un autre couple de tracés parallèles au sud-ouest.
- Les petits ways 322374105 (61 m), 422458099 (42 m) et 422458100 (40 m) demandent une inspection cartographique : ils peuvent représenter des connecteurs, des voies parallèles ou des fragments de cartographie.
- Décision : conserver les ways séparés. La géométrie évoque des chaussées parallèles et des connecteurs; les agréger en une seule ligne ferait perdre la structure réelle.

### Avenue de l'Indépendance — 10 ways candidats

- Les ways 4692460 (332 m), 281247317 (29 m), 422488333 (28 m) et 422488346 (335 m) forment une chaîne continue vers le sud-ouest.
- Les ways 422488324 (258 m), 422488325 (259 m), 281247320 (87 m) et 422488326 (95 m) composent le tronçon nord-est, avec de petits raccords 617415151 et 617415152 (6 m chacun).
- Décision : candidat de chaîne relativement cohérente, mais les doubles tracés et les connecteurs courts doivent être examinés avant toute dissolution en géométrie de rue.

### Rue Mbochi — 9 ways candidats

- 23342572 (82 m) rejoint 23342580 (258 m); cette chaîne rejoint 422489586 (229 m) au point (15.275838, -4.264570), puis la géométrie 336089321 (1 253 m) vers le nord-est.
- 37364862 (89 m) partage un nœud avec 23342580 mais part dans une autre direction : c'est une branche, pas une continuation à fusionner sans discernement.
- Les ways 336089322, 336089324, 628167835 et 628167836 (2 à 9 m) sont de très petits segments de raccord.
- Décision : conserver une topologie en branches; ne pas transformer toutes les branches portant le même nom en une ligne unique.

### Avenue Amilcar Cabral — 6 ways candidats

- 4692540 (2 295 m) est le tracé principal de loin le plus long.
- 37363370 (218 m), 628167839 (22 m) et 628167840 (17 m) forment un groupe distinct au sud-ouest; 422471826 (10 m) raccorde l'extrémité nord-est.
- 37366031 (62 m) est une géométrie fermée ou quasi fermée (départ et arrivée identiques) : à inspecter comme possible boucle/erreur de tracé, sans correction automatique.
- Décision : le tracé principal et le groupe sud-ouest ne sont pas fusionnés sur la seule base du nom.

### Rue du Colonel Brisset — 6 ways candidats

- 37365839 (457 m) et 23342586 (393 m) constituent les deux grands tronçons.
- 923422347 (30 m) et 923422346 (49 m) forment des raccords successifs entre ces tronçons.
- 422456223 (11 m) et 422456224 (16 m) se situent près de l'extrémité sud-ouest; le second rejoint le premier.
- Décision : chaîne plausible avec raccords, à confirmer visuellement; garder les identifiants sources et la segmentation d'origine.

### Boulevard Denis Sassou-Nguesso — 5 ways candidats

- 4692249 (1 748 m) et 37362548 (1 741 m) suivent des tracés presque parallèles et se rejoignent aux deux extrémités, ce qui est compatible avec deux chaussées séparées.
- 37362671 (2 206 m) est un long tracé distinct.
- 153731496 (582 m) et 422471827 (583 m) forment un autre couple parallèle qui se raccorde au voisinage de l'extrémité nord-est des deux premiers ways.
- Décision : conserver les chaussées séparées; ne pas les dissoudre en une ligne médiane inventée.

### Boulevard du Maréchal Lyautey — 5 ways candidats

- 4692262 (2 062 m) est le tracé principal.
- 422489593 (33 m) et 422489595 (31 m) sont deux petits segments au même raccord oriental.
- 459259776 (25 m) et 459259777 (22 m) sont de petits segments au raccord occidental.
- Décision : traiter les quatre petits ways comme raccords potentiels à examiner, pas comme des rues distinctes ni comme des doublons à supprimer automatiquement.

### Avenue des Anciens Enfants de Troupe

Aucun candidat n'a été trouvé sous ce nom normalisé dans les 174 géométries de l'extrait. Cela ne prouve pas l'absence de la voie : elle peut être cartographiée sous un alias, un nom différent, ou hors du masque de recherche. La recherche doit passer par les alias de l'inventaire et les intersections/adresses officielles, pas par une attribution forcée.

## Conséquence pour StreetFinder

1. Conserver chaque OSM way source et sa géométrie originale dans la table de correspondance.
2. Représenter les axes composés comme des graphes de segments; une rue nommée n'est pas nécessairement une seule LineString.
3. Distinguer chaussées parallèles, branches, connecteurs courts, boucles et fragments.
4. N'assembler les segments qu'après vérification de la continuité, du contexte cartographique et des preuves de localisation.
5. Maintenir `review_required` tant que l'attribution officielle à Poto-Poto et la géométrie ne sont pas confirmées séparément.

## Sources de données et limites

- Extrait routier OSM Brazzaville issu de la collecte du projet; attribution © OpenStreetMap contributors, ODbL 1.0.
- Candidats Poto-Poto découpés avec le masque de découverte relation 16357198.
- Le découpage par masque peut tronquer les voies aux limites du masque; il ne doit jamais être interprété comme la longueur totale d'une rue ou comme une frontière légale.
