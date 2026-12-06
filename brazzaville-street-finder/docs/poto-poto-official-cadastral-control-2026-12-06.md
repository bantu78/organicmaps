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

Le JO n°31-2025, pages 988-990, contient un autre plan cadastral de Poto-Poto pour le secteur « Camps CFCO » (section P1, bloc 74, parcelle 2), avec coordonnées déclarées en UTM zone 33S. Ce document constitue une future possibilité de contrôle géographique du secteur CFCO, mais les coordonnées transcrites dans l'extraction textuelle présentent une incohérence apparente entre les sommets (notamment la valeur Y du point B par rapport à la superficie annoncée). Elles ne sont donc pas importées ni converties à ce stade; il faut lire le tableau directement sur l'image officielle avant toute utilisation métrique.

## Décision actualisée pour PPT-029

- Identité : confirmée, sur deux plans cadastraux officiels (JO 2019 et JO 2024).
- Ancrage territorial : confirmé à Poto-Poto par les deux pièces.
- Géométrie de l'axe : toujours non validée.
- Segments OSM existants : restent candidats; aucune promotion automatique.
- Prochaine action géométrique : comparer les segments candidats au plan cadastral à l'échelle 1/500 et à l'extrait 1/2500, en gardant les limites de parcelles distinctes de l'axe routier. Ne pas géoréférencer un plan à partir de coordonnées de parcelles dont le référentiel n'est pas explicite.
