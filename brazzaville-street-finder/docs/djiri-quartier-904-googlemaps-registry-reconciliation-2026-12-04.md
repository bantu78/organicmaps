# Djiri Q904 — réconciliation Google Maps / registre / sources documentaires (2026-12-04)

## Périmètre
Quartier 904 Nkombo, arrondissement 9 Djiri. Le relevé Google Maps aux zooms 15–18 a montré deux labels d'avenues et la route numérotée P20. Les labels d'avenues sont des observations de carte, mais leurs coordonnées individuelles et leur rattachement exact aux limites administratives ne sont pas disponibles.

## A. Réconciliation Google Maps

| Label Google Maps | Correspondance registre | Décision |
|---|---|---|
| Avenue de la Paix / Ave de la Paix | ST-BZV-0270 Avenue de la Paix | Correspondance exacte avec une identité existante ; ajout d'un ancrage cartographique prudent au viewport Nkombo, sans confirmation Q904 |
| Avenue du Maréchal Gallieni / Av. du Maréchal Gallieni | Aucune correspondance exacte antérieure | Ajoutée comme ST-BZV-0856, candidate map-only ; pas de coordonnées individuelles, ni de rattachement administratif confirmé |
| P20 | Route numérotée | Exclue du registre des rues locales |

« CSI NKOMBO » provient d'une adresse d'établissement et n'est pas traité comme un nom de voie. Les POI, plus-codes et centres de viewport ne sont pas convertis en rues ou en coordonnées de rues.

## B. Réconciliation des sources documentaires

| Nom | Correspondance registre | Sources et décision |
|---|---|---|
| Rue Ikémou / Rue Ikemou | ST-BZV-0643 Rue Ikémou et ST-BZV-0823 Rue Ikemou | Deux IDs déjà présents pour la même graphie avec/sans accent. JO 2018 et JO 2026 situent des adresses à Nkombo. Ne pas fusionner avant comparaison des adresses, des numéros et de la géométrie ; l'accent peut être une variante orthographique ou deux objets homonymes |
| Rue Mokana | ST-BZV-0676 | JO 2023 et notice La Semaine Africaine 2013 situent la rue à Nkombo. Identité existante ; preuves supplémentaires à ajouter dans la suite de la normalisation du catalogue |
| Rue Otsouamva | ST-BZV-0850 ajouté | AUF : 6 rue Otsouamva, Nkombo ; Les Dépêches 2020 : 12 rue Otsouamva à Nkombo. Deux familles indépendantes soutiennent le nom et la localité |
| Rue Tsongo | ST-BZV-0851 ajouté | La Semaine Africaine 2020 n°3968 cite explicitement Rue Tsongo, quartier 904 Kombo |
| Rue Djiri | ST-BZV-0852 ajouté | JO 2021 n°11 : 4 rue Djiri, Nkombo, arrondissement 9. Attention à l'homonymie avec l'arrondissement et la localité Djiri |
| Rue Saint-Rufin | ST-BZV-0853 ajouté | JO 2015 n°02 : 5 rue Saint-Rufin, Nkombo, Djiri |
| Rue Victoire | ST-BZV-0854 ajouté | JO 2026 n°25 : 67 rue Victoire, quartier Nkombo, Djiri. L'identité existante ST-BZV-0106 Rue de la Victoire pourrait être la même voie sous forme abrégée, mais aucune fusion n'est faite |
| Avenue des Fermiers | ST-BZV-0855 ajouté | JO 2016 n°49 : avenue des Fermiers près du CNRTV, Nkombo, Djiri. À distinguer provisoirement de ST-BZV-0655 Rue des Fermiers (adresse 90 rue des Fermiers dans Kombo Matari) ; possible conflit de type ou voies distinctes |
| Rue des Bambous | ST-BZV-0828 | Identité déjà présente ; JO 2024 n°51 : 48 rue des Bambous, quartier Nkombo, Djiri |
| Rue Bokotaka | ST-BZV-0645 | Adresse dans Nkombo, mais source disponible est une copie tierce du Journal officiel ; conserver en review_required, ne pas promouvoir |
| Rue Kitaba | ST-BZV-0673 | Identité déjà présente ; JO 2024 adresse à Nkombo |
| Rue Bokotama | ST-BZV-0759 | Identité déjà présente ; JO 2013 adresse à Nkombo |

## C. Modifications GitHub réalisées

Branche : `agent/brazzaville-street-finder`.

- `data/evidence/source_catalog.csv` : ajout des sources AUF, Les Dépêches 2020, La Semaine Africaine 2013 et 2020, Journal officiel 2015, 2016, 2018, 2021, 2023, 2024, 2026, ainsi que du relevé Google Maps Q904.
- `data/registry/streets.csv` : ajout de sept candidats :
  - ST-BZV-0850 Rue Otsouamva
  - ST-BZV-0851 Rue Tsongo
  - ST-BZV-0852 Rue Djiri
  - ST-BZV-0853 Rue Saint-Rufin
  - ST-BZV-0854 Rue Victoire
  - ST-BZV-0855 Avenue des Fermiers
  - ST-BZV-0856 Avenue du Maréchal Gallieni
- `data/registry/street_localities.csv` : ajout des ancrages documentaires Nkombo et des deux observations Google Maps en statut review_required.
- Aucun candidat n'est promu à confirmé. Aucun des doublons potentiels n'est fusionné.

## D. Arbitrages qui restent ouverts

1. Rue Ikémou / Rue Ikemou : deux identifiants actuels ; vérifier si l'accent est la seule différence et si les numéros d'adresse correspondent à un seul tracé.
2. Rue Victoire / Rue de la Victoire : comparer le n°67 de Nkombo avec les sources de l'identité ST-BZV-0106.
3. Avenue des Fermiers / Rue des Fermiers : contrôler les géométries autour du CNRTV et de Kombo Matari ; ne pas fusionner par simple proximité de nom.
4. Avenue de la Paix et Avenue du Maréchal Gallieni : obtenir des coordonnées de labels et vérifier leur position par rapport à la limite de Q904.
5. Rue Djiri : confirmer qu'il s'agit bien d'un odonyme et non d'un libellé d'adresse ou d'un alias local.
6. Rue Bokotaka : retrouver le Journal officiel original plutôt que la copie tierce.

## Conclusion
Q904 a livré deux labels d'avenues sur Google Maps et plusieurs adresses documentaires. La réconciliation a ajouté sept identités candidates, tout en gardant les doublons et conflits de type ouverts. Les labels cartographiques ne suffisent pas à confirmer la limite du quartier. Le prochain secteur dans l'ordre de Djiri est Q905 Itatolo.


## D. Relevé Google Maps approfondi — zooms 15 à 19 (2026-12-04)

Une nouvelle session Google Maps en vue Plan a examiné Nkombo aux zooms 15, 17, 18 et 19.

### Labels de voies directement visibles sur les tuiles à zoom 18
1. Avenue de la Paix
2. Avenue du Maréchal Gallieni
3. Rue Ikémou
4. Rue Mokana
5. Rue Otsouamva
6. Rue Tsongo
7. Rue Djiri
8. Rue Saint-Rufin
9. Rue Victoire
10. Avenue des Fermiers
11. Rue des Bambous

À zoom 15, Rue Ekouembé est apparue dans un secteur voisin affichant Moungali; elle n'est pas attribuée à Q904. À zoom 17, les libellés dominants sont des POI/ateliers/boutiques et « Matari Nkobo », pas des noms de rues. À zoom 19, plusieurs noms de rues disparaissent à cause de la densité de labels; les POI Nkomblo, Complexe Scolaire Saint Luc Marissa et Key's Food Congo apparaissent. La disparition à zoom 19 ne réfute pas les labels visibles à zoom 18.

### Réconciliation avec les identités du registre
- Avenue de la Paix → ST-BZV-0270.
- Avenue du Maréchal Gallieni → ST-BZV-0856 (identité déjà créée à partir du premier passage cartographique).
- Rue Ikémou → ST-BZV-0643.
- Rue Mokana → ST-BZV-0676.
- Rue Otsouamva → ST-BZV-0850.
- Rue Tsongo → ST-BZV-0851.
- Rue Djiri → ST-BZV-0852 (attention : « Djiri » est également le nom de l'arrondissement et d'une localité).
- Rue Saint-Rufin → ST-BZV-0853.
- Rue Victoire → ST-BZV-0854 (possible variante courte de ST-BZV-0106 Rue de la Victoire; ne pas fusionner sans géométrie).
- Avenue des Fermiers → ST-BZV-0855 (distincte de ST-BZV-0655 Rue des Fermiers).
- Rue des Bambous → ST-BZV-0828.

Les 11 noms de voies apparaissent sur les tuiles à zoom 18; les coordonnées individuelles des labels ne sont pas exposées. Aucune coordonnée de viewport n'est enregistrée comme coordonnée de rue. Les relations `map_label_anchor_in` ont été ajoutées avec statut `review_required`, sans effacer les ancrages documentaires existants.

### Éléments exclus
- Rue Ekouembé : secteur voisin Moungali.
- RN1, RN2, N1, P20 et autres routes numérotées : corridors, pas des rues locales dans ce relevé.
- Nkobo/Nkomblo, Garage, marchés, hôpitaux, écoles, ateliers, commerces et autres POI : non comptés comme voies.
- Labels observés à plus grande échelle (Talangaï, Ouenzé, Makélékélé, Gampoko, Bacongo, Bimé) : hors attribution Q904.

### Limites de l'observation
- Les 11 labels ont été vus à zoom 18; à zoom 19, plusieurs labels de rues disparaissent.
- Plusieurs tuiles, notamment à droite et en bas de la vue, n'affichent aucun nom de voie.
- Le quartier Nkombo est visible à zoom 18, mais l'outil n'a pas livré de coordonnées individuelles permettant d'assigner chaque segment au périmètre administratif.
- Les libellés constituent une preuve de découverte cartographique, pas une validation officielle de géométrie, endpoints ou statut cadastral.

### Décision
Aucun nouvel identifiant de rue n'a été créé à partir de cette passe, car les 11 labels correspondent à des identités déjà présentes dans le registre. Les 11 relations cartographiques ont été ajoutées comme `review_required`. Les différences Avenue/Rue (Avenue des Fermiers vs Rue des Fermiers; Rue Victoire vs Rue de la Victoire) restent non fusionnées.

Source : https://www.google.com/maps/search/Nkombo,+Djiri,+Brazzaville,+Republic+of+the+Congo/
Catalogue : `GOOGLE_MAPS_DJIRI_Q904_2026`.
