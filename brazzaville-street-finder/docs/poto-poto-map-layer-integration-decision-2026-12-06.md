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
