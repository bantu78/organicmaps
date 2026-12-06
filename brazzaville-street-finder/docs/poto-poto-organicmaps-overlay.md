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
