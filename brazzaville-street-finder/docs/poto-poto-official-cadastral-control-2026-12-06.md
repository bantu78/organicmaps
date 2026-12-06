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
