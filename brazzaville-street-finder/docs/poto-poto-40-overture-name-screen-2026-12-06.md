# Rapprochement exploratoire Overture — 40 rues sans candidat OSM

Date : 6 décembre 2026  
Collecte : GitHub Actions run `47655131239`  
Artefact : `brazzaville-overture-segments-47655131239`

## Résultats de collecte

- 86 926 segments Transportation dans l'enveloppe de recherche Brazzaville.
- 22 691 segments nommés.
- 3 028 noms distincts dans les segments nommés.
- 86 926 identifiants de features uniques.
- La totalité des enregistrements `sources[]` rencontrés dans les segments nommés indiquent OpenStreetMap comme dataset source (24 374 occurrences de sources). Overture n'apporte donc pas ici de corroboration indépendante de l'OSM pour les noms repérés.

L'enveloppe de collecte `15.10,-4.40,15.45,-4.10` couvre une zone plus vaste que Poto-Poto. Les géométries n'ont pas encore été filtrées par une limite légale Poto-Poto reconstruite. Le polygone OSM 16357198 reste un masque provisoire et ne doit pas servir de frontière administrative.

## Résultat du rapprochement des 40 entrées

- 15 entrées ont au moins un nom Overture exactement identique après normalisation (accents, ponctuation et casse ignorés).
- 25 entrées n'ont aucun nom Overture exact dans l'enveloppe.
- 6 variantes proches sont signalées pour revue d'alias : PPT-074, PPT-075, PPT-077, PPT-085, PPT-095 et PPT-099 (six entrées).
- Aucun résultat n'est encore attribué à Poto-Poto : les candidats exacts doivent être contrôlés spatialement, et les noms proches ne sont pas des alias acceptés.

Les correspondances exactes identifiées :
| ID | Nom du registre | Segments Overture nommés |
|---|---|---:|
| PPT-071 | Rue Bangangoulou | 9 |
| PPT-072 | Rue Bakoukouya | 3 |
| PPT-080 | Rue du 5-Février | 6 |
| PPT-081 | Rue des Martyrs | 4 |
| PPT-082 | Avenue Marien Ngouabi | 54 |
| PPT-086 | Rue Nkouka Batéké | 15 |
| PPT-087 | Rue Tsaba | 16 |
| PPT-088 | Rue Bankoua | 5 |
| PPT-089 | Rue Gamboma | 25 |
| PPT-092 | Rue Moukoukoulou | 6 |
| PPT-094 | Rue Lénine | 13 |
| PPT-097 | Rue Lékana | 14 |
| PPT-098 | Rue Moundzombo | 27 |
| PPT-100 | Rue Ossélé | 8 |
| PPT-101 | Rue M’Vouti | 12 |

Le détail des identifiants Overture et des références OSM sources est conservé dans `poto_poto_40_overture_name_candidates_review.csv`.

## Décision

Ces 15 noms constituent des pistes de recherche, pas 15 rues géométriquement récupérées. Plusieurs segments peuvent être situés hors de Poto-Poto dans la bbox Brazzaville. Il faut tester les géométries par rapport aux adresses et aux composantes administratives documentées avant d'envisager une association au registre.

Les 40 entrées restent conservées. Aucun nom ni tracé n'est promu automatiquement. Les références OSM contenues dans Overture ne sont pas traitées comme une seconde source indépendante.
