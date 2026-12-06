# Couche cartographique Poto-Poto pour Organic Maps

## Décision d'intégration

Le référentiel StreetFinder reste indépendant du fond cartographique et des données OpenStreetMap. Les identités, preuves et relations territoriales restent dans les CSV du registre. Les tracés destinés à la carte sont stockés séparément dans :

- \`data/registry/poto_poto_map_inventory.csv\` : 104 entrées de travail, avec statut de preuve et résolution d'identité;
- \`data/map/poto_poto_streets.geojson\` : uniquement les géométries candidates puis validées à afficher;
- \`data/exports/poto-poto-streetfinder.kml\` : export KML destiné à l'import dans Organic Maps.

Le nombre 104 représente les lignes de l'inventaire de travail et non 104 identités uniques déjà dédoublonnées ou 104 tracés validés. Les entrées OSM, les preuves administratives, les limites légales et les mentions historiques ont des niveaux de preuve distincts. Les variantes et doublons possibles sont conservés pour examen.

## Pourquoi passer par KML pour le premier affichage

Le code Android d'Organic Maps dispose déjà d'un processeur d'intention KML/KMZ. \`Factory.KmzKmlProcessor\` transmet les fichiers à \`BookmarkManager.importBookmarksFiles\`, qui charge les fichiers de favoris dans le moteur natif. Cela permet de tester un premier affichage sans modifier le moteur de rendu ni éditer OSM.

Un KML comportant des \`LineString\` représente chaque tronçon de rue comme une trace importable. Le nom de la rue et les références sont inclus dans chaque \`Placemark\`. Ce premier mécanisme est un overlay de traces/favoris; il ne transforme pas encore ces tracés en véritables objets routiers natifs du graphe de navigation et ne garantit pas que le nom soit répété comme une étiquette routière le long de toute la voie.

## Règles pour rendre une rue visible

Une entité ne devient exportable que si une Feature GeoJSON contient :

- un \`street_id\` stable et un \`name\`;
- \`map_status = "ready"\`;
- \`geometry_status = "validated"\`;
- une \`source_attribution\` non vide;
- une géométrie \`LineString\` ou \`MultiLineString\` en WGS84, coordonnées dans l'ordre longitude, latitude.

Les points d'adresse ne sont pas convertis automatiquement en lignes. La proximité d'un segment OSM ne suffit pas à lui attribuer le nom. Les rues traversant plusieurs quartiers restent une identité unique; leurs tronçons et relations territoriales sont conservés séparément.

## État au démarrage de l'intégration

- Inventaire Poto-Poto : 104 entrées de travail préservées.
- \`street_segments.csv\` : aucun tronçon relié dans la version inspectée de la branche.
- Géométries prêtes à afficher : 0.
- Le GeoJSON commence volontairement avec une collection vide. Aucun tracé, centroïde ou coordonnée n'a été inventé.
- Les entrées marquées historiques, alias ou à vérifier ne seront pas affichées tant que leur identité actuelle n'est pas résolue.

## Génération et import

Depuis le dossier \`brazzaville-street-finder\` :

\`\`\`bash
python -m src.export_organicmaps_kml
\`\`\`

Le script refuse de produire un KML vide et n'exporte que les géométries validées et attribuées. Une fois le fichier généré, le transférer sur Android puis l'ouvrir avec Organic Maps (ou le partager vers Organic Maps). L'application doit créer une catégorie d'import avec les traces.

## Étapes suivantes

1. Rapprocher les entrées de l'inventaire avec les identités stables déjà présentes dans \`streets.csv\`; résoudre doublons et alias.
2. Récupérer les géométries OSM existantes pour les noms correspondants et vérifier visuellement chaque segment dans la limite légale de Poto-Poto.
3. Cartographier les rues absentes d'OSM à partir de plans officiels, d'images/sources géographiques utilisables et de points de terrain. Les adresses officielles servent d'ancrages, pas de centreline.
4. Ajouter uniquement les tronçons validés à \`poto_poto_streets.geojson\`, documenter la source sur chaque feature, puis exporter et tester le KML sur l'APK.
5. Après validation du prototype KML, décider si un overlay natif permanent ou une intégration dans le format de données Organic Maps est justifié.

## Contrôles

\`\`\`bash
python -m unittest tests.test_export_organicmaps_kml -v
python -m unittest discover -s tests -v
\`\`\`


## Revue géographique provisoire du contour Poto-Poto

La loi n° 11-2011 du 17 mai 2011, article 2, fixe la superficie de l'arrondissement n° 3 Poto-Poto à **9,32 km²** et décrit ses limites par des voies, des cours d'eau, le chemin de fer et le fleuve Congo. La relation OpenStreetMap 16357198, libellée Poto-Poto, a une géométrie dont le calcul géodésique donne environ **12,442 km²**, soit environ **33,5 % de plus** que la superficie légale. Les pages cartographiques OSM consultées affichent également une estimation d'environ 12,595 km²; dans les deux cas, le décalage est significatif.

Par conséquent, la relation OSM est conservée comme **zone de repérage provisoire**, et non comme frontière administrative officielle. Le fichier `data/map/poto_poto_osm_boundary_review.geojson` porte explicitement le statut `unverified_area_mismatch`. Le script de génération refuse tout autre statut pour éviter qu'un contour non vérifié soit utilisé comme frontière légale.

## Générer des segments OSM candidats à partir de la collecte communale

Après une collecte OSM communale réussie, le script peut isoler les voies nommées qui croisent le polygone provisoire et découper leurs géométries à cette zone :

```bash
python -m src.build_poto_poto_osm_candidates \
  --roads data/collection_runs/<run>/roads/brazzaville_roads.geojson
```

Les fichiers produits sont une couche de revue distincte :

- `data/map/poto_poto_osm_way_candidates_review.geojson`;
- `data/map/poto_poto_osm_way_candidates_review.csv`.

Chaque objet conserve son identifiant de segment OSM, son nom source et l'attribution ODbL. Les géométries sont marquées `candidate_clipped_to_unverified_relation` et `review_required`; aucune n'est automatiquement reliée à une identité `street_id` ou promue au statut « validé ». Le pont et les ronds-points connus sont exclus de la liste des rues.

Pour exporter cette couche de revue dans un KML importable dans Organic Maps :

```bash
python -m src.export_organicmaps_kml --review-candidates
```

Les noms importés sont préfixés par « À VÉRIFIER » et leurs descriptions indiquent l'identifiant OSM et le problème de frontière. Pour l'export définitif, la commande sans `--review-candidates` reste réservée aux géométries explicitement `validated` et `ready`.

## Résultat d'un premier passage historique (collecte OSM du 3 décembre 2026)

Le premier croisement du réseau routier communal extrait le 3 décembre 2026 avec le contour OSM de revue a donné **174 segments nommés candidats, couvrant 67 noms distincts**, après exclusion des cinq objets non routiers identifiés. Il s'agit de tronçons OSM et non de 174 rues uniques. Comme la limite utilisée présente un écart de superficie avec la loi, ces résultats constituent un inventaire cartographique de travail, pas une attribution juridique finale à Poto-Poto.

## Prochain travail géographique

1. Reconstituer la limite légale à partir de la succession des rues, rivières, du chemin de fer et du fleuve décrite à l'article 2 de la loi n° 11-2011.
2. Comparer les 174 segments candidats avec cette limite légale reconstruite, puis confirmer individuellement les segments et leurs noms.
3. Rapprocher ces voies des 104 entrées de l'inventaire de travail, résoudre les alias et les homonymes, puis relier uniquement les tronçons géométriquement vérifiés aux identités stables de `streets.csv`.
4. Ajouter les tronçons acceptés à `street_segments.csv` et aux géométries prêtes à afficher. Les adresses officielles restent des ancrages, pas des lignes de rue.


## Reconstitution de la frontière légale — inventaire de composants

Le fichier `data/registry/poto_poto_legal_boundary_components.csv` décompose l'article 2 de la loi n° 11-2011 en **18 éléments ordonnés**, du rond-point de la Patte-d'Oie au retour à ce même rond-point. Il enregistre pour chaque élément son type (route, pont, chemin de fer, cours d'eau, rond-point ou limite foncière), les identifiants OSM éventuellement repérés dans la collecte routière du 3 décembre 2026 et les géométries supplémentaires à obtenir.

Le collecteur initial ne télécharge que les objets `highway`. Une absence dans ce seul extrait ne signifie donc pas qu'un élément n'existe pas dans OSM : il faut aussi collecter les chemins de fer, cours d'eau, ruisseaux, ponts, passages à niveau et limites cadastrales. Les identifiants proposés dans le CSV restent des candidats spatiaux, pas des segments de frontière déjà approuvés.

La reconstruction de la frontière suivra l'ordre légal et les points de connexion décrits dans la loi. Elle ne sera acceptée qu'après contrôle de la continuité géométrique, des intersections et de la superficie résultante par rapport aux 9,32 km² légaux. Le polygone de la relation OSM 16357198 ne sert qu'à repérer les éléments à examiner.


## Rapprochement des 64 identités OSM avec les segments candidats

Le script `src/link_poto_poto_inventory.py` rapproche les segments candidats issus de la collecte OSM avec les 64 identités `osm_named_segments` de l'inventaire de 104 entrées. Il normalise les accents et la ponctuation et utilise trois variantes de nom explicitement documentées (formes du nom du cardinal Biayenda et forme courte « Avenue Sergent Malamine »). Les autres groupes (rues documentées absentes d'OSM, références de limites et mentions historiques) ne sont pas fusionnés dans ces identités.

La sortie liée porte l'identifiant temporaire d'inventaire `PPT-xxx` et le nom canonique StreetFinder. Les géométries restent `review_required`, car le rapprochement d'un nom ne valide ni l'appartenance administrative du tronçon ni sa continuité. Le CSV de correspondance conserve les segments OSM associés à chacune des 64 identités, les variantes observées et les statuts manquants.

Dans l'export KML de revue, plusieurs tronçons OSM d'une même identité sont regroupés en une seule entrée avec une géométrie multiple. L'utilisateur retrouve ainsi un seul intitulé canonique par rue, précédé de « À VÉRIFIER », plutôt qu'une entrée séparée pour chaque segment OSM.


## Références juridiques et compatibilité KML confirmées

La référence juridique primaire de la limite est le [Journal officiel de la République du Congo n°21 du 26 mai 2011, page 585, loi n°11-2011, article 2](https://www.sgg.cg/JO/2011/congo-jo-2011-21.pdf#page=5). Le texte fixe la superficie de Poto-Poto à 9,32 km² et décrit la limite dans l'ordre Nord, Est, Sud et Ouest. Le CSV `data/registry/poto_poto_legal_boundary_components.csv` conserve les 18 composants opérationnels de cette description et les candidats OSM à examiner.

La compatibilité de l'export KML groupé a été contrôlée dans le code du moteur Organic Maps : `libs/kml/serdes.hpp` déclare `MultiGeometry` comme géométrie multiple de traces, et `libs/kml/serdes.cpp` reconnaît les `LineString` enfants d'un `MultiGeometry` dans un même `Placemark`. Le parseur accumule les lignes dans la géométrie de la trace. Le regroupement de plusieurs tronçons sous un seul nom canonique est donc pris en charge par le parseur KML du moteur.

Cette vérification du code ne remplace pas un test d'import sur un appareil Android. Le statut de ce travail reste : KML compatible au niveau du parseur source, import sur téléphone à tester, APK non reconstruit dans cette étape. Le KML de revue reste un overlay de traces/favoris et non une intégration des voies dans le graphe routable.


## Références cadastrales riveraines de 2024 (à ne pas confondre avec Hydro Congo)

Le Journal officiel n°10 du 7 mars 2024, décret n°2024-81/82, publie un plan cadastral de la section Q, domaine fluvial, centre-ville, arrondissement n°3 Poto-Poto, d'une superficie d'environ 98 091,16 m². Source officielle : https://www.sgg.cg/JO/2024/congo-jo-2024-10.pdf#page=4.

Le Journal officiel n°51 du 19 décembre 2024 contient également un plan cadastral section R, bloc 20, parcelle 09, « Centre-Ville (entrée du Port) », arrondissement n°3 Poto-Poto, avec une superficie de 14 308,38 m². Source officielle : https://www.sgg.cg/JO/2024/congo-jo-2024-51.pdf#page=27.

Ces références sont des objets cadastraux séparés. Le seul extrait publié ne permet pas de les identifier comme le dépôt Hydro Congo ni de les utiliser comme limite Est de ce dépôt. Ne pas convertir les coordonnées UTM sans confirmation du fuseau et de l'emprise exacte du plan.

## Références hydrographiques et ferroviaires pour la reconstruction

- Une carte scientifique du réseau hydrographique de Brazzaville représente notamment le ravin du Tchad, le fleuve Congo et plusieurs ravins : https://www.geoecotrop.be/uploads/publications/pub_101_03.pdf#page=5. Carte de contexte, pas géométrie cadastrale.
- Le répertoire OSM WaterwayMap répertorie le ravin du Tchad dans le réseau hydrographique de Brazzaville : https://waterwaymap.org/river/region/CG-Brazzaville/. La présence dans ce répertoire est une piste de découverte ; la géométrie doit être récupérée et contrôlée.
- Geofabrik publie un extrait OSM complet du Congo-Brazzaville au format PBF, comprenant les couches au-delà des routes, notamment voies ferrées et hydrographie via traitement géospatial : https://download.geofabrik.de/africa/congo-brazzaville/index.html. Les données restent OSM/ODbL, non une source officielle de limite administrative.
- L'Overpass Afrique fournit une API de requête ciblée sur les objets OSM : https://ovp.dresel.systems/api-af/interpreter.

Ces références servent à collecter des objets physiques distincts : hydrographie, ravins, rails, ouvrages de franchissement et réseau routier. Les jonctions légales (pont, ponceau, confluences, croisements) doivent être modélisées comme des nœuds de raccordement. Elles ne doivent pas être approximées par un simple contour polygonal.

**Statut :** ces données servent à la découverte dans une emprise issue du polygone OSM provisoire non vérifié. Elles ne constituent pas encore la frontière légale de Poto-Poto.


## Nouvelle pièce de découverte : confluence du ravin du Tchad

Le répertoire hydrographique WaterwayMap, fondé sur OpenStreetMap, décrit un cours d'eau non nommé à Brazzaville recevant deux affluents : la Mfoa et le Ravin du Tchad. Il identifie leur confluence au nœud OSM **3297570839**. Source : https://waterwaymap.org/river/unnamed%20000252753786/.

Cette référence localise un nœud hydrographique candidat à examiner dans le contexte de la limite légale. Elle ne suffit pas à établir que ce nœud est exactement la confluence visée par la loi de 2011. Le nœud, les ways amont/aval et leurs géométries doivent être récupérés dans OSM, puis comparés au texte légal et aux cartes historiques.

La carte hydrographique publiée par D. Loembe (communication présentée en avril 1986, document accessible dans Geo-Eco-Trop) représente le Ravin du Tchad et le réseau d'écoulement de Brazzaville. Source : https://www.geoecotrop.be/uploads/publications/pub_101_03.pdf#page=5.

**Décision :** enregistrer le nœud 3297570839 comme point de contrôle hydrographique à vérifier, jamais comme sommet définitif de la frontière administrative.


Le document du ministère de l’Économie et des Finances *Investir dans les 12 départements du Congo* apporte une précision utile : la carte des activités de Brazzaville porte le nom **Madoukou**, tandis que le texte descriptif cite le **ruisseau Madoukoutsekélé**. Le même document situe la vallée de la Mfoa sur le bas plateau de Poto-Poto et Moungali. Cela renforce l’existence officielle du nom Madoukou dans l’hydrographie de Brazzaville, mais ne prouve pas à lui seul que Madoukoutsekélé et la Madoukou de la loi désignent exactement le même tronçon. Source : https://www.finances.gouv.cg/fr/download/file/fid/8178#page=19 (carte et pages 32–33).
