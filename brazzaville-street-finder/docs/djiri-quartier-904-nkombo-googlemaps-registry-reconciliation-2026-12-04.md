# Djiri Q904 Nkombo — rapprochement Google Maps et registre (2026-12-04)

## Périmètre
Quartier 904 Nkombo / Kombo, arrondissement 9 Djiri. Relevé Google Maps en vue Plan aux zooms 15 à 18, avec balayage par grille. Le viewport rapporté est centré environ à -4.1731376, 15.214395; ce point n'est pas une coordonnée de rue. Les limites administratives ne sont pas établies par les seuls labels Google Maps.

## 1. Labels Google Maps
| Label de tuile | Type | Zoom | Correspondance registre | Décision |
|---|---|---:|---|---|
| Avenue de la Paix / Ave de la Paix | Avenue | 15–16 | ST-BZV-0270 Avenue de la Paix | Identité existante candidate; label observé dans la zone ciblée, mais segment exact et rattachement Q904 à confirmer |
| Avenue du Maréchal Gallieni / Av. du Maréchal Gallieni | Avenue | 15–16 | ST-BZV-0856 | Candidate cartographique déjà créée; segment exact et rattachement Q904 à confirmer |
| P20 | Route numérotée | 15–17 | — | Corridor routier numéroté, exclu du décompte des rues locales |

Les libellés « CSI NKOMBO » sont tirés d'adresses de POI et ne constituent pas un nom de voie autonome. Les adresses d'établissements indiquant Avenue de la Paix ou Avenue du Maréchal Gallieni ne sont pas comptées comme labels de carte indépendants.

## 2. Voies documentaires et rapprochement au registre
| Nom | ID | Preuve documentaire | Décision |
|---|---|---|---|
| Rue Ikémou | ST-BZV-0643 | JO 2026 n°13 : 42 rue Ikémou, quartier Nkombo, Djiri; JO 2018 n°48 : 13 rue Ikemou au même quartier | Identité candidate avec preuves officielles répétées; conserver séparément de ST-BZV-0823 jusqu'à contrôle de variante/continuité |
| Rue Ikemou | ST-BZV-0823 | JO 2018 n°48 : 13 rue Ikemou, quartier Nkombo, Djiri | Variante orthographique/identité potentiellement doublonnée avec ST-BZV-0643; ne pas fusionner sans source primaire et géométrie |
| Rue Mokana | ST-BZV-0676 | JO 2023 n°22 : 13 rue Mokana, Nkombo; avis foncier 2013 mentionne aussi la rue à Nkombo | Candidate à ancrage documentaire répété |
| Rue Otsouamva | ST-BZV-0850 | AUF : 6 rue Otsouamva, Nkombo; Les Dépêches 2020 : 12 rue Otsouamva à Nkombo | Candidate étayée par deux familles de sources d'adresse |
| Rue Tsongo | ST-BZV-0851 | La Semaine Africaine 2020 n°3968 : Rue Tsongo, quartier 904 Kombo | Association explicite Q904; géométrie non connue |
| Rue Djiri | ST-BZV-0852 | JO 2021 n°11 : 4 rue Djiri, Nkombo, arrondissement 9 | Candidate; vérifier que le nom désigne bien une voie et non un fragment d'adresse/localité |
| Rue Saint-Rufin | ST-BZV-0853 | JO 2015 n°2 : 5 rue Saint-Rufin, Nkombo, Djiri | Adresse officielle historique; usage actuel à vérifier |
| Rue Victoire | ST-BZV-0854 | JO 2026 n°25 : 67 rue Victoire, quartier Nkombo, Djiri | Possible variante courte de ST-BZV-0106 Rue de la Victoire; ne pas fusionner sans géométrie |
| Avenue des Fermiers | ST-BZV-0855 | JO 2016 n°49 : avenue des Fermiers près du CNRTV, Nkombo, Djiri | Conserver distincte de ST-BZV-0655 Rue des Fermiers (type différent) |
| Rue des Bambous | ST-BZV-0828 | JO 2024 n°51 : 48 rue des Bambous, quartier Nkombo, Djiri | Candidate avec ancrage officiel |
| Rue Nkombo | ST-BZV-0525 | Index OpenAlfa/GeoView, famille cartographique dérivée OSM | Lead cartographique uniquement; ne pas considérer comme confirmation indépendante |

## 3. Voies sans nom et POI exclus
Des chemins et voies secondaires sont visibles dans le réseau interne et vers Gomatchitche, Bimé, Makélélé, Tchaba et Manianga, mais les tuiles examinées n'en affichent pas les noms.
POI exclus : Résidence Nkombo, Hôpital de campagne de Djiri, Hôpital Général de Nkombo, Bar Nkombo, Nkombo Station, Marché Massengo, Marché Moderne de Nkombo, Stade olympique, écoles, fermes et autres établissements. Les plus-codes associés aux POI ne sont pas des coordonnées de rues.
Les localités Gomatchitche, Bimé, Makélélé, Tchaba, Manianga, Talangaï, Ouenzé, Gampoko, Inzouli, Moungali et Diata ne sont pas des noms de voies.

## 4. Limites et arbitrage
- Aucun point GPS individuel de label n'est fourni; le centre du viewport ne doit pas être copié comme coordonnées de voie.
- Google Maps ne valide pas les limites de Q904. Les deux avenues visibles sont des candidats dans le viewport, pas des rattachements administratifs définitifs.
- Nkombo et Nkombo-Matari/Kombo Matari ne doivent pas être confondus automatiquement avec Q903 Matari.
- Les formes Ikémou/Ikemou et Victoire/de la Victoire peuvent être variantes ou homonymes; géométrie requise avant fusion.
- Les rues sans label sur la carte ne sont pas considérées inexistantes.
- Aucun candidat n'est promu à `confirmed` sur la seule base de ce rapprochement.

## Conclusion
Q904 a deux labels de voie observés sur Google Maps (Avenue de la Paix et Avenue du Maréchal Gallieni), et plusieurs identités soutenues par des adresses documentaires. Le réseau local reste sous-étiqueté. La validation finale nécessite les géométries et la limite administrative exacte du quartier.

## Sources
- Google Maps, relevé Q904 : https://www.google.com/maps/search/Nkombo,+Djiri,+Brazzaville,+Republic+of+the+Congo/
- Journal officiel 2026 n°13 : https://sgg.cg/JO/2026/congo-jo-2026-13-5.pdf
- Journal officiel 2018 n°48 : https://archive.gazettes.africa/archive/cg/2018/cg-journal-officiel-dated-2018-11-29-no-48.pdf
- Journal officiel 2023 n°22 : https://www.unicongo.cg/wp-content/uploads/2023/06/congo-jo-2023-22.pdf
- La Semaine Africaine 2013 n°3353 : https://lasemaineafricaine.info/wp-content/uploads/2024/03/3353.pdf
- AUF, Rue Otsouamva : https://www.auf.org/membre/institut-des-sciences-et-techniques-professionnelles-2/
- Les Dépêches de Brazzaville, 27-05-2020 : https://www.lesdepechesdebrazzaville.fr/_zbhfiles/download.php?doc=20200527_LCK_LCK_ALL.pdf
- Journal officiel 2021 n°11 : https://sgg.cg/JO/2021/congo-jo-2021-11.pdf
- La Semaine Africaine 2020 n°3968 : https://lasemaineafricaine.info/wp-content/uploads/2020/08/3968.pdf
- Journal officiel 2015 n°2 : https://www.sgg.cg/JO/2015/congo-jo-2015-02.pdf
- Journal officiel 2026 n°25 : https://sgg.cg/JO/2026/congo-jo-2026-25.pdf
- Journal officiel 2016 n°49 : https://www.sgg.cg/JO/2016/congo-jo-2016-49.pdf
- Journal officiel 2024 n°51 : https://www.sgg.cg/JO/2024/congo-jo-2024-51.pdf
