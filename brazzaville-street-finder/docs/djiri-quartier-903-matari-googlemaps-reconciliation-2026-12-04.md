# Djiri Q903 Matari — rapprochement Google Maps et registre (2026-12-04)

## Périmètre
Balayage Google Maps en vue Plan autour de Matari / Marché Djiri / secteur Matari aux zooms 16 à 19. Les labels de voies ont été séparés des POI, quartiers, marchés, cours d'eau et routes nationales.

## 1. Labels routiers observés
| Label | Zoom | Type / localisation | Décision |
|---|---:|---|---|
| Avenue Sergent ALONGO | 16 | Secteur Kintélé, à l'est du noyau Matari-Djiri | Exclue de Q903 : secteur voisin, rattachement non démontré |
| N1 | 16 | Route nationale | Exclue du décompte des rues locales |
| Le Congo | 16 | Cours d'eau | Exclu |
| Djiri River | 16 | Cours d'eau | Exclu |
| Djili River | 16 | Cours d'eau | Exclu |

**Résultat : zéro label de voie locale attribuable à Q903 identifié sur les tuiles pendant cette session.** Les zooms 18 et 19 n'ont pas révélé de nouveaux labels routiers locaux.

## 2. Rapprochement avec les pistes du registre
| Identité | ID | Éléments disponibles | Décision |
|---|---|---|---|
| Rue Arc-en-ciel | ST-BZV-0849 | Le Courrier de Kinshasa (11-03-2014) la situe explicitement au quartier 903 Matari; annonce légale 2024 n°454/2024/BZ-C : 28 bis rue Arc-en-ciel, quartier 903 Matari, arrondissement 9-BZV | Conserver candidate avec forte association Q903. Google Maps ne l'affiche pas sur les tuiles; cela ne réfute pas son existence |
| Rue des Fermiers | ST-BZV-0655 | JO 2025 n°10 : 90 rue Des Fermiers, quartier Kombo Matari, arrondissement 9 Djiri | Adresse officielle à Djiri, mais « Kombo Matari » n'est pas explicitement identifié au quartier administratif 903. Ne pas rattacher automatiquement à Q903 |
| Avenue des Fermiers | ST-BZV-0855 | JO 2016 n°49 : avenue des Fermiers près du CNRTV, Nkombo, Djiri | Conserver distincte de Rue des Fermiers; type et secteur diffèrent |
| Rue N.D. | ST-BZV-0825 | JO 2016 n°34 : 17 rue N.D., quartier Matari, Djiri | Conserver la forme abrégée de la source; ne pas inventer le développement du sigle |
| Rue Mouanga | — | ADIAC 2018 la situe à Nkombo / Saint-Denis | Ne pas assigner à Q903 sans preuve de segment et limite |
| Accès Marché Massengo–Moungouni | — | ADIAC 2014 décrit un accès à Saint-Denis, sans nom de voie | Enregistrer comme accès non nommé, pas comme identité de rue |

## 3. Éléments cartographiques non routiers
Google Maps a affiché notamment Marché Djiri, Village de la Joie, Stade olympique, Viaduc de Kintélé, écoles, fermes, commerces et arrêts de bus. Ces éléments ne sont pas comptés comme voies.
Les rues résidentielles autour du Marché Djiri, entre le marché et le stade, à l'ouest des cours d'eau et vers Village de la Joie n'affichaient pas de labels de rues pendant le balayage.

## 4. Limites et qualité
- Aucun point GPS individuel de label n'a été fourni.
- Les coordonnées de centre de viewport ne sont pas des coordonnées de rue et ne sont pas ajoutées au registre.
- L'absence de labels ne prouve pas l'absence de voies.
- Avenue Sergent ALONGO a été observée dans le secteur Kintélé et exclue de Q903.
- La limite entre Matari (Q903), Nkombo (Q904) et les secteurs composés Kombo/Nkombo-Matari reste à résoudre spatialement.

## 5. Catalogue et conclusion
La source `GOOGLE_MAPS_DJIRI_Q903_2026` est présente dans `data/evidence/source_catalog.csv`, statut `review_required`. Aucun nouveau nom de voie n'est ajouté sur la seule base du balayage et aucune identité n'est promue à `confirmed`.

Rue Arc-en-ciel reste une candidate solide, soutenue par deux familles documentaires indépendantes, malgré l'absence de label Google Maps. Rue des Fermiers est documentée à Djiri mais son rattachement au quartier administratif 903 n'est pas établi.

## Sources
- Le Courrier de Kinshasa, 11-03-2014 : https://www.lecourrierdekinshasa.com/node/9206
- La Semaine Africaine, annonce légale 454/2024/BZ-C : https://lasemaineafricaine.info/wp-content/uploads/2024/12/4259.pdf#page=10
- Journal officiel 2025 n°10 : https://www.sgg.cg/JO/2025/congo-jo-2025-10.pdf#page=59
- Journal officiel 2016 n°49 : https://www.sgg.cg/JO/2016/congo-jo-2016-49.pdf
- ADIAC 2014, Saint-Denis / Q903 : https://www.adiac-congo.com/content/saint-denisdjiri-les-defis-dun-nouveau-quartier-18113
- ADIAC 2018, Rue Mouanga : https://www.adiac-congo.com/content/les-marches-de-nkombo-matari-un-lieu-attractif-pour-les-amateurs-et-professionnels-sportifs
- Google Maps : https://www.google.com/maps/search/Matari,+Djiri,+Brazzaville,+Republic+of+the+Congo/
