# Poto-Poto — contrôle des géométries OSM originales et continuité

**Date du contrôle :** 6 décembre 2026  
**Collecte source :** GitHub Actions run `47662252272` (exécution #369), commit de workflow `28b5fe7d50aab8aa124251e50d52f37148948566`; commit de données `00ab1cd9dc56e1c8c5db9a1c7df613c5a347c969`  
**Zone de collecte :** commune de Brazzaville, relation OSM `16370691`  
**Attribution :** © OpenStreetMap contributors, ODbL 1.0

## Résultat du rapprochement source

La collecte communale contient 15 657 voies. Le calque de revue des 104 noms comprend 174 identifiants OSM `way`, tous retrouvés dans le GeoJSON routier communal d'origine. Les géométries extraites sont des LineString valides et conservent le tracé original non découpé.

| Indicateur | Résultat |
|---|---:|
| Noms dans l'inventaire de départ | 104 |
| Entrées avec au moins un candidat OSM | 64 |
| Entrées sans candidat OSM dans cet extrait | 40 |
| Identifiants OSM examinés | 174 |
| Géométries originales retrouvées | 174 |
| Géométries absentes ou invalides | 0 |
| Tronçons rattachés à un identifiant maître | 170 |
| Tronçons sans identité maître résolue | 4 |
| Géométries promues au statut validé | **0** |

Les 4 identités non résolues sont les trois ways de **PPT-018 — Avenue du Cardinal Émile Biayenda (ex-Foch)** et le way de **PPT-049 — Rue Enyelle**. Aucune affectation automatique de `street_id` n'a été faite.

## Contrôle de continuité

Les géométries originales non découpées ont été comparées par extrémités avec une tolérance de connexion de 2 mètres, calculée par distance haversine sur WGS84. Les ways d'une même entrée ont été regroupés dès qu'au moins une paire de leurs extrémités était distante de 2 m ou moins.

| Indicateur | Résultat |
|---|---:|
| Entrées avec une seule composante connectée dans l'extrait | 40 |
| Entrées avec plusieurs composantes | 24 |
| Ways de moins de 10 m | 8 |

### Plus grands écarts entre composantes

| Inventaire | Rue | Ways | Composantes | Écart minimal |
|---|---|---:|---:|---:|
| PPT-029 | Boulevard Denis Sassou-Nguesso | 5 | 5 | 2 689,4 m |
| PPT-021 | Avenue du Sergent Malamine | 3 | 3 | 1 440,6 m |
| PPT-056 | Rue Makoua | 3 | 3 | 985,5 m |
| PPT-059 | Rue Mbetis | 3 | 3 | 863,0 m |
| PPT-027 | Avenue Paul Doumer | 3 | 2 | 515,0 m |
| PPT-055 | Rue Makoko | 3 | 3 | 346,7 m |
| PPT-036 | Rue Batéké | 3 | 3 | 133,5 m |
| PPT-043 | Rue de Maya-Maya | 3 | 2 | 70,0 m |
| PPT-053 | Rue Louingui | 3 | 3 | 58,4 m |
| PPT-031 | Route de la Corniche | 12 | 4 | 53,4 m |

Un écart élevé n'est pas une preuve d'erreur : une voie peut être segmentée à des carrefours, contenir plusieurs sections, ou avoir été rapprochée à tort par son nom. De même, une seule composante connectée ne prouve ni l'identité de la rue, ni son exhaustivité, ni son appartenance à Poto-Poto. Les 24 entrées multi-composantes sont une file prioritaire de revue spatiale.

## Artefacts de revue

La commande `src.screen_poto_poto_original_ways` produit :

- `poto_poto_original_way_geometry_review.geojson` : 174 ways et leurs géométries originales non découpées ;
- `poto_poto_geometry_topology_review.csv` : continuité par entrée d'inventaire ;
- `poto_poto_original_way_geometry_summary.json` : compteurs et statuts ;
- `poto-poto-original-way-geometry-review.kml` : KML regroupé par rue, pour inspection visuelle ;
- `poto_poto_104_map_review.csv/.geojson` : les 104 entrées et leurs rapprochements candidats.

Le registre contient actuellement 170 lignes `candidate/pending`, avec 4 voies gardées dans la file d'identités non résolues. Aucune ligne n'a d'approbation géométrique ou de publication.

Le KML est un support de revue. Dans Organic Maps, un KML importé est géré comme des favoris/traces ; il ne constitue pas une couche native permanente de noms de rues sur la carte. Il ne remplace donc pas l'intégration applicative native nécessaire pour un affichage de noms à différents niveaux de zoom.

## Emplacements permanents dans le dépôt

Les exports de la collecte #369 sont maintenant enregistrés dans la branche `agent/brazzaville-street-finder` :

- `data/registry/street_segments.csv` : 170 tronçons en `candidate/pending` ;
- `data/review/poto_poto_street_segments_identity_unresolved.csv` : 4 ways sans identifiant maître confirmé ;
- `data/review/poto_poto_original_way_geometry_review.geojson` : 174 géométries d'origine, sans découpage ;
- `data/review/poto_poto_geometry_topology_review.csv` : analyse de continuité pour les 64 entrées ayant des candidats ;
- `data/review/poto_poto_original_way_geometry_summary.json` : résumé des contrôles ;
- `data/review/poto_poto_104_map_review.csv` et `.geojson` : rapprochement des 104 noms de l'inventaire ;
- `data/exports/poto-poto-original-way-geometry-review.kml` : couche de contrôle visuel.

La couche de publication `data/map/poto_poto_streetfinder_validated.geojson` reste volontairement vide (`feature_count=0`). Aucun candidat n'a rempli les conditions de validation humaine et documentaire.

## Règles de publication maintenues

1. La relation OSM `16357198` reste un masque provisoire de recherche, jamais une limite administrative légale.
2. La superficie légale de Poto-Poto reste 9,32 km² selon la loi 11-2011 ; aucune frontière n'est inventée pour faire correspondre les ways.
3. Aucun `map_status=ready` ni `geometry_status=validated` n'est produit par ce contrôle.
4. Aucun changement n'est apporté aux données OpenStreetMap.
5. La validation de chaque rue exige encore une identité fiable, une attribution locale établie, une géométrie complète et une revue cartographique.

**Conclusion :** les 174 géométries candidates sont maintenant récupérées et contrôlées depuis les ways OSM originaux. Le lot est prêt pour revue spatiale, mais n'est pas encore une couche de rues validées ni un affichage natif prêt pour la production.
