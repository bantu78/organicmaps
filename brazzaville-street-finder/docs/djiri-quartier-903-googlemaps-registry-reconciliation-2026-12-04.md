# Djiri Q903 — réconciliation Google Maps / registre / sources documentaires (2026-12-04)

## Périmètre
Quartier 903 Matari, arrondissement 9 Djiri. La passe Google Maps aux zooms 15–17,5 n'a montré aucun nom de voie locale lisible ; seule la N1 a été identifiée comme route numérotée et exclue du décompte des rues locales. Cette absence de labels ne constitue pas une preuve d'absence de rues.

## A. Réconciliation Google Maps
- Labels de voies locales visibles : **0**.
- Route numérotée visible : **N1**, exclue du registre des rues locales.
- POI et localités exclus : Marché Djiri, Matari, Djiri, cybercafé Nkombo Matari, Stade olympique, établissements, écoles et services.
- Aucun POI, adresse de commerce ou centre de viewport n'est converti en coordonnée de rue.
- La session n'a pas fourni de nouveaux noms cartographiques à ajouter au registre.

## B. Réconciliation des pistes documentaires

| Nom | Correspondance registre | Preuve / statut | Décision |
|---|---|---|---|
| Rue Arc-en-ciel | **ST-BZV-0849 ajouté** | Le Courrier de Kinshasa (11-03-2014) situe explicitement la rue au quartier 903 Matari ; annonce légale immobilière 2024 n°454/2024/BZ-C donne 28 bis rue Arc-en-ciel, quartier 903 Matari, arrondissement 9-BZV | Candidate soutenue par deux familles de sources indépendantes ; géométrie et endpoints à vérifier |
| Rue des Fermiers | ST-BZV-0655 existant | Journal officiel 2025 n°10 : 90 rue Des Fermiers, quartier Kombo Matari, arrondissement 9 Djiri | Adresse officielle ajoutée sous localité « Kombo Matari » ; ne pas attribuer automatiquement à Q903 car le compound toponymique n'est pas équivalent démontré au quartier administratif Matari |
| Rue N.D. | ST-BZV-0825 existant | Journal officiel 2016 n°34 : 17 rue N.D., quartier Matari, Djiri | Conserver la forme abrégée publiée ; ne pas développer « N.D. » sans source |
| Rue Mouanga | Pas de correspondance exacte confirmée ; noms proches au registre ne sont pas fusionnés | ADIAC 2018 la situe dans Nkombo / Saint-Denis ; Saint-Denis aurait été annexé à Matari en 2014, mais l'emplacement exact de la rue par rapport à la limite 903 reste inconnu | Garder comme piste hors attribution Q903 ; ne pas créer ou fusionner sans géométrie |
| Avenue de la télévision nationale | Aucune correspondance Q903 fiable | Mention dans un rapport de stage indexé avec une numérotation de quartier « 714 Matari », incompatible avec la nomenclature 901–908 | Non retenue pour Q903 en l'état ; rechercher la source originale et la localisation |
| Accès Saint-Denis – Marché Massengo vers station satellite Moungouni | Pas de nom | ADIAC 2014 décrit un accès routier mais ne donne aucun nom | Conserver comme corridor d'accès non nommé, pas comme identité de rue |

## C. Décisions de registre
- Ajout de **ST-BZV-0849 Rue Arc-en-ciel**, au statut candidate.
- Ajout de deux ancrages de localité indépendants pour Rue Arc-en-ciel : presse 2014 et annonce légale 2024, tous deux explicitement Q903.
- Ajout d'un ancrage officiel pour ST-BZV-0655 Rue des Fermiers dans « Kombo Matari » ; Q903 reste non attribué.
- ST-BZV-0825 Rue N.D. conservée sans normalisation.
- Aucun candidat issu de la passe Google Maps n'est ajouté.
- Aucune identité n'est promue à un statut confirmé et aucune géométrie n'est inventée.

## D. Frontière Matari / Nkombo-Matari / Nkombo
Les sources distinguent au moins trois formulations :
1. « quartier 903 Matari » — nomenclature administrative de Djiri ;
2. « quartier Kombo Matari » — adresse officielle de Rue des Fermiers ;
3. « quartier Nkombo-Matari » et Nkombo / Saint-Denis — usages locaux et médiatiques.
Ne pas supposer qu'elles désignent exactement la même zone. La délimitation doit être résolue avec une carte administrative officielle et la géométrie des voies.

## E. Modifications GitHub
Branche : `agent/brazzaville-street-finder`.
- `data/evidence/source_catalog.csv` : ajout des sources Le Courrier de Kinshasa 2014, La Semaine Africaine / annonce légale 2024 n°4259, Journal officiel 2025 n°10.
- `data/registry/streets.csv` : ajout de ST-BZV-0849 Rue Arc-en-ciel.
- `data/registry/street_localities.csv` : ajout de deux associations Q903 pour Rue Arc-en-ciel et de l'ancrage Kombo Matari pour Rue des Fermiers.
- Rapport Google Maps Q903 conservé comme résultat négatif de labels, non comme preuve d'absence de voies.

## F. Contrôles restants pour fermer Q903
1. Géolocaliser Rue Arc-en-ciel par les numéros d'adresse 28 bis et les sources de terrain/cartographie.
2. Obtenir une carte de limite administrative entre Matari (903), Nkombo (904) et les localités composées Nkombo-Matari / Kombo Matari.
3. Identifier l'axe d'accès Saint-Denis et vérifier si Rue Mouanga se trouve dans Q903 ou Q904.
4. Retrouver la source originale de la mention « Avenue de la télévision nationale ».
5. Poursuivre la recherche Google Maps sur les tuiles du cœur de Matari quand les labels sont disponibles.

## Conclusion
Q903 apporte désormais une voie nommée soutenue par deux familles de sources indépendantes : Rue Arc-en-ciel. La passe Google Maps n'a pas affiché de labels routiers locaux, mais cela n'invalide pas les sources documentaires. Rue des Fermiers reste associée à Kombo Matari sans rattachement définitif à Q903. Le travail reste dans Djiri et le prochain quartier à traiter est Q904 Nkombo.


## D. Relevé Google Maps approfondi — zooms 16 à 19 (2026-12-04)

La nouvelle session en vue Plan a balayé Matari / Marché Massengo / noyau Matari-Djiri aux zooms 16, 17, 18 et 19.

### Labels de voies observés directement sur les tuiles
- **Avenue Sergent ALONGO** (zoom 16) : visible à l'est du noyau Matari-Djiri, dans le secteur Kintélé près du Stade olympique. Ne pas l'attribuer à Q903.
- **N1** (zoom 16) : route nationale, exclue du décompte des rues locales.
- **Le Congo**, **Djiri River**, **Djili River** : cours d'eau, exclus.
Aucun autre nom de voie locale n'a été identifié sur les tuiles dans le noyau Matari aux zooms 16–19.

### Vérification des pistes documentaires
- **Rue Arc-en-ciel (ST-BZV-0849)** : le nom n'est pas imprimé sur les tuiles consultées. Les sources documentaires déjà cataloguées restent fortes : Le Courrier de Kinshasa (2014) et annonce légale 2024 n°454/2024/BZ-C (28 bis rue Arc-en-ciel, quartier 903 Matari). L'absence Google Maps ne réfute pas la voie.
- **Rue des Fermiers (ST-BZV-0655)** : aucun label de tuile. Le Journal officiel 2025 n°10 donne une adresse au quartier Kombo Matari, arrondissement 9. Ne pas assimiler automatiquement Kombo Matari au seul quartier administratif 903.
- **Accès Marché Massengo–Moungouni** : aucun nom de voie n'a été relevé; le marché est un POI, pas une voie. Ne pas inventer un nom pour l'accès.
- **Avenue des Fermiers (ST-BZV-0855)** : demeure une identité distincte de Rue des Fermiers, liée à Nkombo par le JO 2016 n°49.

### POI, marchés et secteurs exclus
Marché Djiri, Marché Massengo, Stade olympique, Viaduc Kintélé, écoles, fermes, commerces, résidences et arrêts de bus sont exclus des voies. Les labels Matari, Djiri et Village de la Joie sont des secteurs, non des rues. Les cours d'eau Le Congo, Djiri River et Djili River sont également exclus.

### Secteurs sans labels
Les zones résidentielles autour du Marché Djiri, entre le marché et le stade, à l'ouest des cours d'eau et vers Village de la Joie n'affichent pas de noms de voies locales sur les tuiles consultées. Les zooms 18 et 19 n'ont pas révélé de nouveaux labels locaux. Cette absence d'affichage ne prouve pas l'absence de rues.

### Décision de registre
Aucun nouveau nom n'est créé à partir de cette passe. ST-BZV-0849 Rue Arc-en-ciel et ST-BZV-0655 Rue des Fermiers restent des pistes documentaires. Avenue Sergent ALONGO n'est pas attribuée à Q903. N1, cours d'eau, marchés et POI sont exclus.

Source de la session : https://www.google.com/maps/search/Matari,+Djiri,+Brazzaville,+Republic+of+the+Congo/
Catalogue : `GOOGLE_MAPS_DJIRI_Q903_2026`.
