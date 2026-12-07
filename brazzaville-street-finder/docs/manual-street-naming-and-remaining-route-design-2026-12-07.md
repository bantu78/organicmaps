# StreetFinder — éditeur manuel des noms de rues et trajet restant

Date: 2026-12-07
Branche: agent/brazzaville-street-finder

## Décision produit

Abandonner la collecte automatique comme condition préalable à l'affichage des noms. StreetFinder doit permettre de nommer manuellement une géométrie routière déjà présente sur la carte.

Le tracé routier est sélectionné, jamais redessiné par l'utilisateur dans le flux normal.

## Parcours utilisateur attendu

1. Activer le mode « Modifier les noms ».
2. Toucher une rue existante. La sélection doit utiliser le moteur de sélection/picking des objets cartographiques et tolérer un toucher Android imprécis.
3. Afficher une fiche avec le nom actuel (s'il existe), le nom proposé et les actions Enregistrer / Annuler.
4. Enregistrer une attribution locale StreetFinder associée à un identifiant stable de géométrie (type + identifiant source), et non à une position écran ou à un simple nom.
5. Afficher le nom le long de la géométrie routière sur la carte.
6. Permettre de rouvrir la fiche pour corriger, renommer ou effacer l'attribution.

## Données et synchronisation

- Séparer les noms ajoutés par StreetFinder des données OSM de base : ne jamais prétendre modifier OSM.
- Enregistrer au minimum: source, identifiant stable du segment, nom, langue, auteur, date de création/modification, statut et provenance.
- Prévoir plusieurs segments pour une même rue (même nom / même identifiant logique de rue), car une rue peut être composée de plusieurs objets routiers.
- Prévoir les segments sans identifiant stable ou issus d'une source non persistante comme non éditables jusqu'à résolution.
- Persistance locale d'abord; export/import JSON versionné ensuite. Synchronisation multi-appareil seulement dans une phase distincte avec gestion des conflits.
- Conserver l'historique des modifications ou au minimum permettre annulation de la dernière modification.

## Rendu cartographique

- Le nom doit suivre la géométrie de la route, avec répétition/espacement contrôlés selon le zoom.
- Éviter les doublons de labels, les collisions avec les noms existants et les libellés qui débordent sur une rue voisine.
- Les labels StreetFinder doivent être visuellement distinguables en mode édition, mais rester lisibles et sobres en navigation normale.
- Un changement de nom ne doit jamais modifier la géométrie ni le graphe de routage.

## Navigation : ligne bleue restante

Comportement demandé: après démarrage de la navigation, la ligne bleue représente uniquement la portion non parcourue. La partie déjà parcourue disparaît progressivement derrière la position GPS; à destination, la ligne restante devient nulle.

Constat technique: `libs/drape_frontend/route_renderer.cpp` contient déjà `RouteRenderer::UpdateDistanceFromBegin(double)`, `SetFollowingEnabled(bool)` et transmet une distance relative au programme de rendu lorsque le suivi est actif. C'est un point d'appui existant, pas une preuve suffisante que le rendu actuel correspond exactement à l'effet demandé.

À vérifier et tester:
- sens et unités de la distance transmise (mètres le long de l'itinéraire);
- découpage au milieu d'un sous-tronçon, pas seulement entre sous-tronçons;
- progression monotone et recalage GPS lorsque l'utilisateur dévie/revient;
- recalcul d'itinéraire: remise à zéro correcte de la distance parcourue;
- arrivée: disparition complète du trait restant;
- aperçu avant démarrage: itinéraire complet toujours visible;
- modes voiture, piéton et vélo.

## Critique des approches à éviter

- Ne pas continuer à enrichir des CSV/KML de recherche en espérant que cela crée des labels dans l'application.
- Ne pas dessiner une polyligne libre pour chaque nom: elle dérive de la vraie route et casse la navigation.
- Ne pas attacher un nom à des coordonnées écran ou à un index de tableau susceptible de changer.
- Ne pas modifier directement les noms OSM ni écraser les données source.
- Ne pas confondre nom d'une rue logique et nom d'un seul segment routier.
- Ne pas déclencher une nouvelle collecte Overpass complète pour valider l'éditeur.
- Ne pas déclarer terminé sur la seule réussite CI: il faut une validation interactive sur Android.

## Découpage de livraison avec critères de sortie

### M1 — sélection et attribution persistante
Critère: un utilisateur touche un segment routier, lui donne un nom, ferme/réouvre l'application et retrouve le nom sur le même segment. Renommer et supprimer fonctionnent.

### M2 — labels alignés sur les routes
Critère: les noms suivent les géométries à plusieurs niveaux de zoom, sans doublons majeurs ni décalage vers une route parallèle.

### M3 — ligne bleue restante
Critère: pendant un trajet réel/simulé, la partie parcourue disparaît continûment; la ligne restante atteint zéro à destination; l'aperçu avant départ reste complet.

### M4 — validation Android et non-régression
Critère: tests tactiles sur écran mobile, persistance, import/export, recalcul, hors-route, reprise après fermeture et vérification des modes de transport.

## Ordre de travail recommandé

1. Cartographier les points d'entrée existants de sélection d'objets, stockage local et rendu de labels dans le fork Organic Maps.
2. Implémenter M1 de bout en bout avant tout travail de collecte de rues.
3. Implémenter M2 en réutilisant le moteur de labels routiers si possible.
4. Auditer le shader / le calcul de progression du moteur de navigation puis corriger M3 seulement là où le comportement manque.
5. Construire et tester l'application Android; ne pas déclarer la fonctionnalité livrée avant ce test.

## Fichiers examinés

- `libs/drape_frontend/route_renderer.cpp`: progression de distance et rendu du tracé en mode suivi.
- `brazzaville-street-finder/data/registry/streets.csv` et les exports de revue: données de recherche, pas un mécanisme d'édition interactif.
