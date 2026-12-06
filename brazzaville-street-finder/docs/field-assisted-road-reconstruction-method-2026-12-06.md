# Méthode de reconstitution cartographique des rues sans axe officiel
Date : 2026-12-06

## Décision
Ne pas bloquer le projet lorsqu'un document officiel confirme le nom et l'adresse d'une rue, mais ne fournit pas son axe. Passer à une reconstitution géométrique contrôlée à partir de preuves cartographiques et terrain, sans transformer une hypothèse en géométrie validée.

## Sources et rôle
1. **Ancrage officiel** : confirme le nom, l'arrondissement et une adresse/entrée. Pour Rue Mongo, les JO 2021 n°13 p.536, 2023 n°46 p.1625, 2024 n°2 p.38 et 2025 n°11 p.363 situent le 1 rue Mongo face à la grotte mariale de Sainte-Anne, avenue Orsy, Poto-Poto. Ces documents fixent le point d'entrée descriptif, pas ses coordonnées GPS ni le tracé complet.
2. **Cartographie historique** : l'Atlas de Poto-Poto de Roland Devauges (ORSTOM, 1959) comprend une carte « Rues importantes » et une planche toponymique « Rues et Quartiers de Poto-Poto (dépliant) ». Ses cartes utilisent le plan de Brazzaville 1954, le plan d'urbanisme 1955 et une couverture aérienne 1957 à l'échelle 1:2 000. Utiliser ces planches pour retrouver la continuité et les anciens noms, puis les recaler sur le réseau actuel avec des points stables. Ne pas supposer que les alignements anciens sont inchangés.
3. **Fond cartographique contemporain** : imagerie satellite/orthophoto pour visualiser l'emprise de la chaussée, limites de parcelles, murs et carrefours. Les lignes OSM/Overture servent de propositions de forme et de topologie, jamais de validation indépendante lorsqu'elles partagent la même source.
4. **Contrôle terrain** : collecte GPS par téléphone le long de la rue, en marchant ou en véhicule lent, avec points de départ, changements de direction, intersections et extrémité. Enregistrer la précision GPS et l'heure; si possible effectuer deux passages. Une vidéo géolocalisée ou photos orientées peuvent documenter les carrefours et panneaux.

## Procédure opérationnelle
- Étape A — point d'ancrage : enregistrer le lieu officiel comme address_anchor / Point, séparé de la géométrie de la route. Ne jamais placer arbitrairement le point au centre d'une église ou d'un autre repère.
- Étape B — repérage visuel : identifier les chaussées possibles qui partent du voisinage immédiat de l'entrée. Suivre leur continuité jusqu'au prochain carrefour. Enregistrer les intersections et repères bâtis stables.
- Étape C — alignement historique : géoréférencer la carte ancienne par au moins 4 points de contrôle non colinéaires et répartis autour du secteur (carrefours durables, bâtiments patrimoniaux, limites ferroviaires/cours d'eau). Documenter le résidu RMS; rejeter le recalage si les résidus sont élevés ou si le plan est déformé.
- Étape D — tracé provisoire : numériser la ligne médiane de la chaussée visible (LineString/MultiLineString) dans un GeoJSON distinct. Attributs requis : street_id, méthode, source(s), date, précision estimée, statut reconstructed_candidate, auteur/relecteur. Pas de promotion automatique.
- Étape E — contrôle topologique : vérifier que les extrémités se connectent aux bons carrefours, que la ligne suit la chaussée et qu'elle ne traverse pas des bâtiments/parcelles. Comparer la forme avec les voies adjacentes et la carte historique.
- Étape F — validation : validated seulement après deux preuves spatiales indépendantes (ex. orthophoto + trace GPS, ou plan cadastral géoréférencé + trace terrain), ou une source officielle géoréférencée suffisamment précise. En l'absence de contrôle terrain, garder reconstructed_candidate avec confiance moyenne/faible et ne pas l'afficher comme donnée certifiée.

## Application immédiate : Rue Mongo (ST-BZV-0881)
- Identité/localité : confirmées à Poto-Poto par les quatre publications officielles ci-dessus.
- Point de départ textuel : « 1 rue Mongo, en face de la grotte mariale de Sainte-Anne, avenue Orsy ».
- Ne pas inventer une paire latitude/longitude depuis cette description.
- Prochaine action géométrique : exploiter la planche 44 de l'Atlas ORSTOM 1959 (rues et quartiers) et la planche 43 (rues importantes), la recaler sur le fond satellite actuel autour de Sainte-Anne/avenue Orsy, puis proposer le premier axe candidat. Si l'imagerie ne permet pas de distinguer l'entrée, préparer une trace GPS terrain ciblée plutôt que relancer des recherches textuelles.
- Le point d'entrée et la ligne de rue restent deux objets distincts. Mongo, Mongo Kamba et Loukossi restent des identités distinctes.

## Règles anti-boucle
- Maximum une passe documentaire ciblée par source ou problème.
- Si aucune source supplémentaire ne résout le tracé, basculer vers la méthode visuelle/terrain.
- Ne jamais inventer un axe, prolonger une rue à travers un bloc ou fusionner des segments uniquement pour obtenir une ligne continue.
- Les géométries provisoires restent séparées de l'export de production.

## Préparation de la vérification terrain
- Une file de contrôle a été créée pour les 104 entrées de l'inventaire Poto-Poto : `data/fieldwork/poto_poto_104_field_verification_queue.csv`. Une ligne supplémentaire prioritaire couvre Rue Mongo (`ST-BZV-0881`).
- Le fichier `data/fieldwork/rue_mongo_field_reference.geojson` contient uniquement un point de repère de navigation approximatif pour la Basilique Sainte-Anne (15.28453 E, -4.26846 N), issu d'une source secondaire. Ce point n'est ni la grotte mariale, ni l'entrée de Rue Mongo, ni un axe routier. Il ne doit jamais être importé comme géométrie de rue.
- Lors du passage sur place, enregistrer une trace GPS en ligne le long de l'axe praticable, de l'entrée réellement identifiée jusqu'à la jonction terminale; ajouter un waypoint à chaque intersection, changement de direction ou doute de nom. Noter précision GPS, date/heure, sens de parcours, nom observé sur panneau/adresse, et références photo/vidéo.
- Pour chaque rue, conserver la trace brute GPX/GeoJSON et une ligne médiane nettoyée distincte. Ne pas lisser au point de déplacer les intersections; conserver les points de contrôle. Après terrain, comparer la trace avec l'imagerie et le réseau candidat, puis passer de `not_collected` à `field_trace_captured`; validation uniquement après revue.
- Atlas de référence : Roland Devauges, *Atlas de Poto-Poto*, ORSTOM, 1959, cartes 43 « Rues importantes » et 44 « Rues et Quartiers de Poto-Poto (dépliant) ». Notice de l'ouvrage : https://crevilles.org/index.php/items/show/21944 ; PDF IRD : https://horizon.documentation.ird.fr/exl-doc/pleins_textes/pleins_textes_6/b_fdi_37-38/02025.pdf#page=59. La planche 44 doit être comparée à la voirie actuelle, sans supposer que le réseau de 1959 est inchangé.
