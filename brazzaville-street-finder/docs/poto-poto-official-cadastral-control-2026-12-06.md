# Contrôle cadastral officiel des voies de Poto-Poto — 6 décembre 2026

## Source primaire retenue

**Journal officiel de la République du Congo, 66e année, n° 7, jeudi 15 février 2024, page imprimée 173** — décret n° 2023-1808 du 30 décembre 2023, portant cession par voie d'échange de la propriété immobilière de l'État cadastrée section L, bloc 15, parcelles 4, 5, 6, 7, 10, 11 et 12, située au centre-ville, arrondissement n° 3 Poto-Poto, commune de Brazzaville.

URL officielle : https://sgg.cg/JO/2024/congo-jo-2024-07.pdf#page=5

L'annexe est un extrait cadastral à l'échelle 1/2500. Le dessin identifie notamment :
- Rue Chailly ;
- Boulevard Denis Sassou Nguesso ;
- Avenue de la Démocratie ;
- plusieurs parcelles et blocs cadastraux adjacents.

Le même document contient un plan de délimitation et un tableau de coordonnées UTM A-F pour les parcelles 8 et 9. Coordonnées publiées :

| Point | X (m) | Y (m) |
|---|---:|---:|
| A | 530026,25 | 9527076,37 |
| B | 530090,86 | 9526941,87 |
| C | 530022,74 | 9526900,79 |
| D | 529970,25 | 9526940,06 |
| E | 529990,56 | 9526975,11 |
| F | 529935,82 | 9527007,67 |

## Décision de preuve

- **Boulevard Denis Sassou Nguesso (PPT-029 / ST-BZV-0230)** : le nom apparaît sur le plan cadastral officiel, en bordure de parcelles dont le décret situe explicitement la propriété dans l'arrondissement 3 Poto-Poto. L'identité et cet ancrage territorial sont donc confirmés par une source officielle primaire. Le registre maître passe à `identity_status=confirmed`.
- **Géométrie du boulevard** : non validée. Les coordonnées A-F sont des sommets de parcelles, pas des points de l'axe routier. Elles ne doivent pas être copiées dans `street_segments.csv` comme coordonnées de voie.
- **Rue Chailly** et **Avenue de la Démocratie** : noms officiellement visibles sur le même plan. Elles sont conservées comme références de contrôle géographique; aucune identité maîtresse n'est créée ni fusionnée sans rapprochement explicite avec l'inventaire et le registre.
- L'extrait indique « UTM » mais ne précise pas, dans le tableau reproduit, la zone, l'hémisphère ni le datum. Aucune conversion en WGS84 ne doit être faite avant vérification de ces paramètres dans la documentation cadastrale ou auprès du service émetteur.

## Utilisation cartographique autorisée

Ce plan peut servir à :
1. contrôler la position relative des rues et des parcelles ;
2. géoréférencer l'extrait cadastral après confirmation du système de coordonnées ;
3. établir des points de contrôle et des contraintes spatiales pour une future numérisation ;
4. comparer les axes candidats existants avec la voirie représentée.

Il ne permet pas, à lui seul, de valider une ligne centrale routière complète, ses extrémités, ses intersections, sa continuité ou son emprise. Les limites de parcelles ne sont pas des axes de rues.

## Changements persistés

- Ajout de la preuve `E-CAD-JO-2024-07-L15` dans `data/registry/street_evidence.csv`.
- Confirmation de l'identité de `ST-BZV-0230` dans `data/registry/streets.csv`.
- Mise à jour de `PPT-029` dans `data/registry/poto_poto_map_inventory.csv` : identité et ancrage territorial confirmés, géométrie toujours `missing` et statut cartographique `not_map_ready`.

## Prochaine action ciblée

Géoréférencer le plan cadastral sur ses propres sommets de parcelles, après résolution du système de coordonnées, puis numériser séparément les segments de voirie réellement représentés. Conserver la source, l'échelle, les points de contrôle, l'erreur résiduelle et les limites de couverture. Les tracés numériques resteront candidats tant que leur axe et leur continuité ne sont pas suffisamment établis.

## Deuxième plan officiel — boulevard Denis Sassou-Nguesso

Une deuxième pièce primaire a été repérée dans le Journal officiel n°40-2019, page imprimée 1185 (PDF officiel : https://www.sgg.cg/JO/2019/congo-jo-2019-40.pdf#page=23). Le plan de situation parcellaire, dressé en juin 2018 par les services du Cadastre, indique dans son cartouche : section R, bloc 14, pile 1 (ex 26), superficie 1 055,14 m², lieu « A. Boulevard Denis SASSOU NGUESSO », arrondissement n°3 Poto-Poto, Brazzaville, échelle 1/500. Le plan porte les mentions du service cadastral et ses visas.

Cette source constitue un second ancrage officiel distinct du plan de 2024. Elle renforce la confirmation de l'identité et de la présence du boulevard à Poto-Poto. Elle ne donne toutefois pas de coordonnées géographiques de l'axe ni de ligne centrale routière; aucun segment de voirie n'est promu sur cette seule base.

## Références officielles voisines à conserver sans fusion

Le plan du JO n°7-2024 p.173 étiquette également la Rue Chailly et l'Avenue de la Démocratie. Ces libellés sont conservés comme repères cartographiques officiels du secteur. Ils ne sont pas automatiquement fusionnés avec une entrée de l'inventaire des 104 rues : aucune correspondance de nom suffisamment explicite n'a été établie dans cette étape.

Le JO n°31-2025, page imprimée 988 (PDF officiel : https://sgg.cg/JO/2025/congo-jo-2025-31.pdf#page=4), contient le plan cadastral du secteur « Camps CFCO » (section P1, bloc 74, parcelle 2), explicitement situé à Poto-Poto. Le tableau imprimé sur l'image originale a été contrôlé visuellement : les valeurs publiées sont bien A (531809,20 ; 9528029,12), B (531827,19 ; 9528985,85), C (531781,05 ; 9528963,01) et D (531771,18 ; 9527998,08). Il ne s'agit donc pas seulement d'une erreur OCR. En prenant ces quatre points dans l'ordre A-B-C-D, le calcul planimétrique donne environ 40 056,45 m², avec deux côtés d'environ 956,90 m et 964,98 m, alors que l'article 2 annonce 1 000,60 m². Le plan dessiné représente une parcelle compacte, ce qui renforce le constat d'une incohérence interne entre le tableau publié et la superficie/figure. Aucune correction supposée des chiffres n'est autorisée : ces coordonnées sont mises en quarantaine, non importées et non converties. Elles ne peuvent servir de contrôle métrique fiable tant qu'une rectification officielle ou une copie cadastrale certifiée cohérente n'est pas obtenue. Le nom du secteur et son rattachement à Poto-Poto restent, eux, confirmés par le décret; cette anomalie ne remet pas en cause cette preuve de localisation.

## Décision actualisée pour PPT-029

- Identité : confirmée, sur deux plans cadastraux officiels (JO 2019 et JO 2024).
- Ancrage territorial : confirmé à Poto-Poto par les deux pièces.
- Géométrie de l'axe : toujours non validée.
- Segments OSM existants : restent candidats; aucune promotion automatique.
- Prochaine action géométrique : comparer les segments candidats au plan cadastral à l'échelle 1/500 et à l'extrait 1/2500, en gardant les limites de parcelles distinctes de l'axe routier. Ne pas géoréférencer le plan de 2025 avec le tableau incohérent; ne pas géoréférencer le plan de 2024 tant que son référentiel complet n'est pas confirmé.


## Contrôle du référentiel géodésique — source officielle complémentaire

Un document officiel distinct, le décret n° 2014-189 du 30 avril 2014 publié par le SGG (annexe 1, paramètres du système de coordonnées), définit un « Local coordinate reference system » en UTM zone 32S, méridien central 9°E, datum local « Pointe Noire », ellipsoïde Clarke 1880 (IGN). Cette définition est explicitement liée à la carte et aux coordonnées du permis d'exploitation Foukanda II (points X autour de 758 100 m, Y autour de 9 480 000 m). Elle ne constitue pas une preuve que les plans cadastraux de Brazzaville utilisent ce même référentiel : le périmètre documenté concerne un autre site et un autre contexte de levé.

Conséquence : ne pas appliquer EPSG:32733 (WGS 84 / UTM 33S), EPSG:28232 (Pointe-Noire / UTM 32S), ni un autre CRS aux coordonnées des plans de Poto-Poto sans métadonnée cadastrale propre au levé ou points de contrôle indépendants. La proximité numérique des coordonnées du plan 2024 avec des coordonnées UTM 33S de Brazzaville peut aider à formuler une hypothèse de travail, mais ne prouve pas le datum ni la transformation. La géoréférence reste suspendue jusqu'à obtention du système exact ou à un calage documenté sur des points de contrôle indépendants avec erreur résiduelle publiée.

Source officielle : https://www.finances.gouv.cg/fr/download/file/fid/3292 (décret n° 2014-189, annexe 1, paramètres aux pages 3-4 du PDF). Le champ « Local Datum: Pointe Noire » et le contexte Foukanda II sont conservés ensemble; ne pas généraliser ce référentiel à l'ensemble du territoire.

## Référence officielle complémentaire — coordonnées UTM à Brazzaville (2010)

Le Journal officiel, édition spéciale n°2-2010, annexe 1, section « Aéroport de Brazzaville », précise explicitement que les coordonnées des points du périmètre de concession de l'aéroport de Brazzaville Maya-Maya sont exprimées en système UTM. Il publie trois tableaux de coordonnées pour les zones A, B et C (pages imprimées 35-36; PDF officiel : https://www.sgg.cg/JO/2010/congo-jo-2010-02-sp.pdf#page=36).

Cette pièce apporte une information nouvelle mais limitée : **l'utilisation de coordonnées UTM est officiellement attestée pour un levé situé à Brazzaville**. Elle ne donne toutefois ni numéro de zone UTM, ni hémisphère, ni datum. De plus, elle porte sur le périmètre aéroportuaire et non sur le levé cadastral des parcelles de Poto-Poto en 2024. Elle ne suffit donc pas à identifier le CRS des coordonnées A-F du plan de Poto-Poto et ne permet aucune conversion fiable vers WGS84.

Décision :
- enregistrer cette source comme contexte géodésique officiel de Brazzaville, sans l'associer à une rue ni à une géométrie de Poto-Poto ;
- conserver le CRS des plans de Poto-Poto comme **non résolu** ;
- ne pas déduire EPSG:32733, EPSG:28232, la zone 33S ou un datum à partir de la seule proximité numérique des coordonnées ;
- poursuivre la recherche de métadonnées du levé cadastral lui-même ou obtenir des points de contrôle indépendants et documentés avant tout géoréférencement.

Preuve ajoutée au registre : `E-CAD-JO-2010-02-SP-BZV-AIRPORT` dans `data/registry/street_evidence.csv`, avec le statut `source_verified_context_only`. Cette preuve ne modifie aucun statut de géométrie routière.



## Nouvelles pièces officielles repérées — 8 décembre 2026

### JO n°23-2023, page imprimée 827 — section S, bloc 8

Arrêté n°6577 du 27 mai 2023, acquisition foncière et extension d'une usine d'eau minérale, lieu-dit centre-ville, arrondissement 3 Poto-Poto. Le texte donne une emprise de 7 090,96 m² et huit sommets UTM (A-H). L'extrait cadastral annexé nomme notamment **Rue du Coup de lune** et **Rue Léon Jacobo**, ainsi que deux voies indiquées « Avenue non dénommée ».

Coordonnées publiées (X,Y en mètres) :
- A (532329,467 ; 9528526,319)
- B (532443,053 ; 9528503,605)
- C (532369,937 ; 9528462,629)
- D (532364,094 ; 9528464,187)
- E (532329,467 ; 9528526,319)
- F (532331,042 ; 9528533,269)
- G (532338,961 ; 9528537,276)
- H (532338,353 ; 9528538,445)

Le document dit UTM mais ne précise pas la zone, l'hémisphère ni le datum dans le tableau. E est identique à A dans la transcription officielle; conserver cette répétition sans correction supposée. Ces sommets délimitent une propriété, pas les axes des rues. **Utilisation immédiate autorisée :** preuve officielle de noms de voies et de repères de voisinage; coordonnées conservées en table de contrôle cadastrale brute, sans transformation ni import comme géométrie routière.

Source : https://www.sgg.cg/JO/2023/congo-jo-2023-23.pdf#page=12

### JO n°10-2024, page imprimée 252 — section Q, bloc 16

Décret n°2024-81 du 23 février 2024, parcelle 1 ter située au centre-ville, arrondissement 3 Poto-Poto. L'article 2 publie treize sommets UTM pour une emprise de 98 091,16 m². Le système reste incomplet (zone, hémisphère et datum non indiqués). Le plan de situation est schématique et concerne une grande propriété; les coordonnées ne décrivent pas des axes de rues.

Source : https://www.sgg.cg/JO/2024/congo-jo-2024-10.pdf#page=4

### JO n°31-2025, pages imprimées 988-990 — Camps CFCO, section P1, bloc 74

Le décret n°2025-311 indique explicitement « UTM Zone 33S » pour le site Camps CFCO à Poto-Poto, mais les valeurs publiées dans le tableau sont incompatibles avec la superficie annoncée de 1 000,60 m² et le plan compact. Le décret n°2025-310 de déclassement présente en outre une transcription différente/incohérente du tableau. Cette mention de zone 33S est donc un **indice documentaire localisé à cette opération**, pas une autorisation de convertir les autres plans cadastraux. Les coordonnées restent en quarantaine et aucune correction n'est supposée.

Sources :
- https://sgg.cg/JO/2025/congo-jo-2025-31.pdf#page=4
- https://www.sgg.cg/JO/2025/congo-jo-2025-31.pdf#page=6

## Conséquence opérationnelle pour StreetFinder

1. Les documents officiels fournissent désormais plusieurs contrôles cadastraux bruts à Poto-Poto, ainsi que deux libellés supplémentaires visibles sur plan : Rue du Coup de lune et Rue Léon Jacobo.
2. Aucune de ces coordonnées de sommets parcellaires ne doit être transformée en points de commerces, points de rue ou lignes d'axe.
3. La seule mention explicite « UTM Zone 33S » retrouvée concerne le dossier Camps CFCO 2025, dont les coordonnées sont incohérentes avec le plan et la superficie. Elle ne permet pas de résoudre le CRS des plans 2023/2024.
4. Pour produire des coordonnées WGS84 utilisables sur la carte, il faut obtenir auprès de la Direction départementale des Affaires foncières, du Cadastre et de la Topographie de Brazzaville la fiche de levé ou les métadonnées de référence des plans concernés, ou des points de contrôle indépendants issus d'un levé officiel documenté.
5. Les sommets cadastraux peuvent dès maintenant être conservés dans un registre de contrôle séparé en coordonnées brutes (X,Y, unité, document, page, parcelle, CRS déclaré/incomplet, état de confiance). Ils ne sont pas exportés en GeoJSON WGS84 tant que le CRS n'est pas résolu.


## Ancrage cadastral local explicite — WGS 84 / UTM zone 33S (JO n°51-2024)

Le Journal officiel n°51-2024, page imprimée 1565 (décret publié le 19 décembre 2024), contient un plan de délimitation établi par la Direction générale des affaires foncières du cadastre et de la topographie et la Direction départementale de Brazzaville. Le document situe la parcelle au Centre-Ville (entrée du Port), arrondissement n°3 Poto-Poto, Brazzaville. Son article 2 et son tableau de coordonnées indiquent explicitement **WGS/84_UTM_Zone_33_S**. Le tableau publie notamment des sommets autour de X=532 000 m et Y=9 527 000 m.

Source primaire officielle : https://www.sgg.cg/JO/2024/congo-jo-2024-51.pdf#page=27

Cette pièce est le premier ancrage trouvé qui réunit, dans un même document officiel de la Direction du cadastre de Brazzaville, (a) la localisation à Poto-Poto, (b) des coordonnées cadastrales et (c) le CRS complet WGS 84 / UTM 33S. Elle établit que ce référentiel est effectivement utilisé pour au moins une opération cadastrale de Poto-Poto en 2024. Elle constitue donc un contrôle local nettement plus pertinent que les sources UTM génériques ou le référentiel Pointe-Noire.

**Portée et limites :**
- Pour les coordonnées de cette opération JO n°51-2024, le CRS est explicite : EPSG:32733 est le référentiel correspondant à WGS 84 / UTM zone 33S.
- Pour le plan cadastral JO n°7-2024 (section L, bloc 15) et les autres plans dont le tableau dit seulement « UTM », la zone et le datum ne sont pas explicitement imprimés sur la pièce. Le nouveau document fournit un ancrage local fort et une hypothèse de travail prioritaire, mais ne prouve pas à lui seul que tous les levés antérieurs ou distincts ont utilisé le même CRS.
- Avant de géoréférencer le plan JO n°7-2024, confronter ses coordonnées et sa configuration au contrôle JO n°51-2024 et à au moins un repère indépendant identifiable. Publier les résidus du calage et rejeter la transformation si les contrôles ne concordent pas.
- Les coordonnées du tableau JO n°51-2024 délimitent une propriété foncière; elles ne sont pas des axes de rue et ne doivent pas être converties en géométrie routière.
- Les coordonnées contradictoires du dossier Camps CFCO 2025 restent en quarantaine; cette nouvelle preuve ne les corrige pas rétroactivement.

**Décision StreetFinder :** enregistrer cette pièce comme ancrage CRS cadastral local officiel de haute confiance; autoriser son usage comme contrôle de référence pour tester les plans voisins, mais maintenir chaque autre plan à son propre statut de CRS déclaré/incomplet jusqu'à validation par superposition indépendante. Aucune géométrie routière n'est promue sur la seule base de cette preuve.
