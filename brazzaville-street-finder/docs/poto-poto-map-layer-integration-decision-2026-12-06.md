# Décision d'intégration cartographique StreetFinder — Poto-Poto

Date : 6 décembre 2026  
Projet : `bantu78/organicmaps` — branche `agent/brazzaville-street-finder`

## État des formats de revue

L'artefact de collecte `47652307656` contient :
- `poto_poto_104_map_review.geojson` : 104 entrées de registre, dont 64 avec géométrie candidate et 40 sans candidat ;
- `poto-poto-104-review.kml` : 64 placemarks de type LineString/MultiGeometry, nommés avec le préfixe « À VÉRIFIER — » ;
- CSV de rapprochement et crosswalk.

Le KML est une couche de revue. Il ne représente pas 104 rues complètes et ne valide aucun tracé.

## Ce que permet déjà Organic Maps

Le code Android actuel contient `BookmarkManager.loadBookmarksFile(path, isTemporaryFile)` et le chargement natif de fichiers de signets/traces. La documentation officielle indique l'import de KML, KMZ et GeoJSON et leur affichage sur la carte comme signets ou traces.

Cela permet un test visuel manuel de la couche candidate, mais ce n'est pas l'intégration d'une couche routière StreetFinder native :
- le KML est importé comme contenu utilisateur (traces/signets) ;
- les tracés ne remplacent pas les routes de la carte de base ;
- ce mécanisme ne garantit pas le placement automatique de noms de rues le long des axes ;
- il ne fournit pas encore le filtrage des noms par statut de validation.

## Décision technique

### Phase A — revue cartographique immédiate

Conserver le KML et le GeoJSON dans les artefacts de collecte. Utiliser le KML uniquement pour examiner visuellement les candidats, avec le préfixe « À VÉRIFIER ». Ne pas l'embarquer comme donnée de production et ne pas le présenter comme les 104 rues validées.

### Phase B — couche StreetFinder indépendante

Le futur format de production reste un GeoJSON de lignes, indépendant du fond OSM/MWM. Chaque feature doit contenir au minimum :
- `street_id` stable ;
- `official_name` et `aliases[]` ;
- `arrondissement`, `neighborhood` et références d'évidence ;
- `geometry_status`, `identity_status`, `locality_status` ;
- `source_ids[]` et date de dernière vérification.

Le moteur d'affichage doit lire uniquement les features autorisées par la politique de publication. Les noms ne sont dessinés qu'à un niveau de zoom adapté, avec collision avoidance, répétition contrôlée et priorité aux axes importants. Les identités sans géométrie restent recherchables dans le registre mais ne provoquent pas de centrage cartographique inventé.

### Phase C — intégration Android native

Avant de modifier l'application, identifier le point d'extension du rendu vectoriel dans le moteur natif et les API de couches personnalisées réellement supportées. Ne pas détourner les bookmarks comme couche routière permanente et ne pas modifier les tuiles OSM/MWM. Le rendu doit être désactivable et ses données mises à jour séparément.

## Critères de passage en production

1. Géométrie et identité de la rue reliées par une preuve traçable.
2. Localité vérifiée séparément ; aucune utilisation de la relation OSM 16357198 comme limite légale.
3. Tests de rendu à plusieurs niveaux de zoom et de collision des étiquettes.
4. Test hors connexion, taille du paquet et performances.
5. Aucun changement au jeu OSM source.

La superficie légale de Poto-Poto demeure 9,32 km² conformément à la loi 11-2011. Le masque OSM est uniquement un outil de découverte.


## Addendum technique — contrôle #369 (6 décembre 2026)

### Données de revue désormais conservées dans le dépôt

La collecte GitHub Actions #369 (run `47662252272`) a réussi :
- 104 entrées d'inventaire ;
- 64 entrées avec candidats dans l'extrait de découverte et 40 sans candidat dans cet extrait ;
- 174 ways OSM candidats, dont les 174 géométries d'origine ont été retrouvées et contrôlées ;
- 170 tronçons candidats associés à 62 identifiants maîtres ;
- 4 ways non résolus : trois pour PPT-018 et un pour PPT-049 ;
- 40 entrées à une composante connectée à 2 m, 24 entrées multi-composantes et 8 ways de moins de 10 m ;
- 0 géométrie autorisée pour la publication.

Les fichiers permanents sont :
- `data/review/poto_poto_original_way_geometry_review.geojson`
- `data/review/poto_poto_geometry_topology_review.csv`
- `data/review/poto_poto_original_way_geometry_summary.json`
- `data/review/poto_poto_104_map_review.csv` et `.geojson`
- `data/review/poto_poto_street_segments_identity_unresolved.csv`
- `data/exports/poto-poto-original-way-geometry-review.kml`
- `data/registry/street_segments.csv` (toutes les 170 lignes restent candidate/pending)

La couche de production `data/map/poto_poto_streetfinder_validated.geojson` conserve `feature_count=0`. Ce résultat est intentionnel et le validateur CI est vert.

### Inspection du point d'extension Android

L'inspection du code Android confirme que :
- `android/sdk/src/main/java/app/organicmaps/sdk/MapView.java` est une `SurfaceView` dont la surface est fournie au moteur natif ; le dessin du `Canvas` Android est réservé à l'aperçu de mise en page ;
- `android/sdk/src/main/java/app/organicmaps/sdk/Framework.java` expose des commutateurs natifs pour des couches prédéfinies (isolines, outdoors, hiking, cycling, etc.) ainsi que des fonctions de fonds cartographiques, mais aucune API publique générique pour enregistrer un GeoJSON externe de routes et afficher ses lignes/étiquettes ;
- `android/app/src/main/java/app/organicmaps/maplayer/LayersUtils.java` construit une liste de modes prédéfinis ; il ne s'agit pas d'un moteur de couches vecteur personnalisées ;
- `BookmarkManager` et son code JNI/C++ sont destinés à importer et gérer des signets/traces. Ils ne forment pas une couche routière avec placement de noms le long des axes.

La Phase C exige donc un changement explicite dans le moteur natif de rendu, et pas un simple adaptateur Java/Kotlin ou une importation KML. La conception devra lire une source StreetFinder indépendante, ne sélectionner que les entités validées, projeter les LineString/MultiLineString, gérer les étiquettes par niveau de zoom et collisions, puis supporter activation/désactivation, mise à jour hors ligne et tests de performance.

### Décision de blocage de publication

Aucun rendu natif des 174 candidats n'est ajouté à ce stade : leur statut reste `review_required`. Les 24 entrées multi-composantes et les 8 ways courts doivent faire l'objet d'une revue, mais un raccordement géométrique à 2 mètres ne constitue jamais une validation de nom ou de localité. Les 40 entrées sans candidat dans le masque de découverte exigent une recherche complémentaire et ne doivent pas être supprimées de l'inventaire.

**Prochaine porte de passage :** revue d'identité/localité et de géométrie par rue, enrichissement du registre d'évidence, validation des tronçons acceptés, puis seulement implémentation native et tests Android. Aucun fichier OSM/MWM n'est modifié par cette procédure.

## Résultat de la collecte #378 — 6 décembre 2026

La collecte #378 (run `47664116181`) a réussi avec les tests, la validation du registre, la collecte Overpass, les deux extractions supplémentaires et la persistance des fichiers.

- 5 variantes de noms ont été retrouvées exactement dans les ways OSM communaux ; 15 ways nouveaux restent en revue après exclusion de 3 doublons déjà présents dans la couche principale.
- PPT-074 / Rue de Maya-Maya : 1 way nouveau (129265831) ; les trois autres ways de cette variante étaient déjà dans le premier jeu de revue.
- PPT-075 / Rue Kinkala : 6 ways ; PPT-085 / Rue de Franceville : 6 ways ; PPT-095 / Avenue de la Pointe Hollandaise : 1 way ; PPT-099 / Rue Dispensaire : 1 way.
- Les 15 restent `possible_alias_unverified`, `unresolved_spatial_review_required`, `pending`. Aucun alias maître n'est fusionné automatiquement.
- Les 170 lignes du registre principal restent `candidate/pending`, avec 4 identités non résolues ; la couche de publication validée reste à 0 entité.

Fichiers ajoutés : `data/review/poto_poto_possible_alias_geometry_review.geojson`, `data/review/poto_poto_possible_alias_ways_review.csv`, `data/review/poto_poto_possible_alias_summary.json` et `data/exports/poto-poto-possible-alias-review.kml`.

Archive de collecte et de revue #378 : artifact GitHub Actions `15993942145`. Les tracés originaux sont destinés à la revue visuelle, pas à une publication dans la carte principale.
