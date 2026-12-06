# Poto-Poto — audit des candidats géométriques des 104 rues

Date d'exécution : 6 décembre 2026  
Dépôt : `bantu78/organicmaps`  
Branche : `agent/brazzaville-street-finder`  
Collecte : GitHub Actions run `47652307656`  
Artefact : `brazzaville-street-finder-audit-47652307656`

## Règles appliquées

- Le registre StreetFinder, les preuves d'identité/localité et les géométries restent trois couches distinctes.
- Une source officielle congolaise qui nomme explicitement une voie et son quartier/arrondissement confirme cette attribution sans audit de corroboration répétitif.
- Un nom OSM ou une intersection géométrique ne constitue pas une preuve d'officialité ni d'appartenance administrative.
- Les géométries sont des LineString/MultiLineString indépendantes du fond de carte. Aucune donnée OSM n'est modifiée.
- La relation OSM 16357198 sert uniquement de masque de découverte non vérifié. Elle ne remplace pas la superficie légale de Poto-Poto : 9,32 km² (loi 11-2011).
- Aucun segment n'est déclaré prêt à être affiché comme tracé validé sans contrôle de son identité et de son emprise.

## Résultat de la collecte Brazzaville

L'extraction OSM via Overpass (relation communale 16370691) a produit 15 657 ways :
- 1 121 segments avec nom ;
- 14 536 segments sans nom OSM (92,84 %) ;
- 0 identifiant OSM dupliqué ;
- 0 géométrie invalide ;
- 0 coordonnée invalide.

Ces chiffres comptent des segments OSM, pas des rues distinctes et ne démontrent ni l'exhaustivité de Brazzaville ni l'officialité des noms.

## Rapprochement des 104 entrées Poto-Poto

| Indicateur | Résultat |
|---|---:|
| Entrées conservées dans le tableau | 104 |
| Entrées avec au moins un candidat géométrique OSM | 64 |
| Entrées sans candidat géométrique OSM dans l'extrait | 40 |
| Ways OSM candidats après découpage par le masque de recherche | 174 |
| Correspondances exactes et uniques avec le registre maître | 90 |
| Noms sans correspondance exacte | 10 |
| Collisions ambiguës de noms dans le registre maître | 4 |
| Placemark(s) exporté(s) dans le KML de revue | 64 |
| Géométries validées / map-ready | 0 |

Les 64 entrées candidates sont toutes `review_required`, avec `candidate_clipped_to_unverified_relation`. Les 40 autres restent `no_osm_geometry_candidate`. Le KML est un support de revue, pas une couche de publication validée.

### Entrées sans candidat géométrique OSM

PPT-065 Rue Yaoundé; PPT-066 Rue Bandas; PPT-067 Rue Kassai; PPT-068 Rue Dahomey; PPT-069 Rue Haoussa; PPT-070 Rue Banziris; PPT-071 Rue Bangangoulou; PPT-072 Rue Bakoukouya; PPT-073 Rue Docteur Cureau; PPT-074 Rue Maya-Maya; PPT-075 Rue de Kinkala; PPT-076 Rue de la Mosquée; PPT-077 Rue Loangos; PPT-078 Rue Minduoli; PPT-079 Rue Paul Kamba; PPT-080 Rue du 5-Février; PPT-081 Rue des Martyrs; PPT-082 Avenue Marien Ngouabi; PPT-083 Rue Charles Foucault; PPT-084 Rue Campel; PPT-085 Rue Franceville; PPT-086 Rue Nkouka Batéké; PPT-087 Rue Tsaba; PPT-088 Rue Bankoua; PPT-089 Rue Gamboma; PPT-090 Rue Boundji; PPT-091 Rue Lastour; PPT-092 Rue Moukoukoulou; PPT-093 Rue Paul Karoba; PPT-094 Rue Lénine; PPT-095 Rue de la Pointe Hollandaise; PPT-096 Avenue d'Ornano; PPT-097 Rue Lékana; PPT-098 Rue Moundzombo; PPT-099 Rue du Dispensaire; PPT-100 Rue Ossélé; PPT-101 Rue M’Vouti; PPT-102 Rue Djoué; PPT-103 Rue du CFCO; PPT-104 Rue Bomitaba.

L'absence de candidat dans cet extrait ne signifie pas que la rue n'existe pas. Cela signifie seulement qu'aucun segment correspondant n'a été trouvé dans le jeu OSM collecté et le masque de recherche utilisé.

### Noms nécessitant un rapprochement de registre

Sans correspondance exacte (10) :
- PPT-018 Avenue du Cardinal Émile Biayenda (ex-Foch) — 3 ways candidats ; revue d'alias/nom historique nécessaire.
- PPT-075 Rue de Kinkala
- PPT-076 Rue de la Mosquée
- PPT-077 Rue Loangos
- PPT-078 Rue Minduoli
- PPT-091 Rue Lastour
- PPT-093 Rue Paul Karoba
- PPT-095 Rue de la Pointe Hollandaise
- PPT-096 Avenue d'Ornano
- PPT-103 Rue du CFCO

Collision ambiguë (4) :
- PPT-049 Rue Enyelle — 1 way candidat
- PPT-092 Rue Moukoukoulou
- PPT-097 Rue Lékana
- PPT-100 Rue Ossélé

Ne pas forcer de correspondance automatique pour ces 14 cas. Résoudre par alias sourcé, identité stable et localisation documentée, sans déduire la géométrie du seul nom.

## Incident secondaire : collecte des éléments de limite

L'étape complémentaire des voies ferrées, cours d'eau et franchissements a reçu HTTP 400 de chacun des trois endpoints Overpass. Elle est distincte de la collecte routière, de l'audit, du rapprochement des 104 entrées et de l'export KML, qui ont tous terminé avec succès.

Le workflow marque maintenant cette recherche complémentaire comme non bloquante. L'erreur ne doit pas faire perdre ni invalider les résultats principaux déjà produits.

## Suite de travail décidée

1. Conserver les 104 entrées et les 90 correspondances uniques sans les requalifier comme preuves de localité.
2. Résoudre les 14 cas d'identité/alias à partir des sources déjà collectées et du registre maître.
3. Pour les 64 candidates, examiner les segments et leurs extrémités, continuité, noms alternatifs et recoupements avec les adresses officielles; accepter seulement les tronçons réellement attribuables.
4. Pour les 40 sans candidat, poursuivre la recherche géométrique par les autres sources cartographiques disponibles et les adresses géoréférencées; ne pas inventer de coordonnées.
5. Maintenir les résultats de collecte en artefact versionné et ne pas importer les candidats non validés dans la couche publiée d'Organic Maps.

## Fichiers produits par l'exécution

- `results/poto_poto_104_map_review.geojson` — couche de revue unifiée (104 entrées, 174 ways candidats associés à 64 entrées).
- `results/poto_poto_104_map_review.csv` — tableau des 104 entrées et de leur statut.
- `results/poto-poto-104-review.kml` — 64 placemarks de revue, préfixés comme candidats à vérifier.
- `results/poto_poto_inventory_osm_crosswalk_review.csv` — rapprochement détaillé.
- `roads/brazzaville_roads.geojson` — extraction communale OSM complète.
- `audit_report.md` et `audit_report.json` — contrôle de qualité de la collecte.
