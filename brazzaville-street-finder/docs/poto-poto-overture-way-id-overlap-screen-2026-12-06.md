# Contrôle spatial des correspondances Overture — Poto-Poto

Date : 2026-12-06

## Résultat

Le contrôle croisé des identifiants OSM ne confirme aucune des correspondances Overture comme géométrie candidate déjà présente dans l'extrait Poto-Poto.

- 40 entrées de l'inventaire sans candidat OSM exact ont été comparées au jeu Overture.
- 15 noms ont une correspondance exacte dans l'extrait Overture.
- Ces correspondances représentent 217 occurrences de segments Overture et 41 identifiants OSM way distincts.
- Les 41 identifiants distincts ont été comparés aux 174 ways candidats de l'extrait Poto-Poto construit avec la relation OSM 16357198 comme masque de découverte.
- **Intersection des identifiants : 0 sur 41.**
- Les 41 identifiants Overture ne figurent donc pas dans les 174 ways candidats du masque.

## Correspondances exactes Overture

| Entrée | Nom | Occurrences Overture |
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

## Interprétation prudente

Ce résultat ne signifie pas que les 41 ways sont nécessairement hors de Poto-Poto : il signifie seulement qu'ils ne sont pas parmi les 174 ways de l'extrait OSM découpé par le masque de recherche utilisé. Il faut encore contrôler leurs géométries et leur position par rapport à une limite administrative légalement établie.

L'extrait Overture analysé attribue les occurrences nommées à OpenStreetMap. Overture n'est donc pas une corroboration indépendante de ces noms dans ce jeu de données. Les correspondances de noms sont des pistes de recherche, pas des preuves d'appartenance territoriale.

## Décision

1. Ne rattacher aucun des 41 ways Overture à une rue Poto-Poto sur la seule base du nom.
2. Garder les 15 correspondances en statut `spatial_review_required`.
3. Maintenir séparées les 6 variantes possibles et les 19 entrées sans correspondance convaincante.
4. Ne pas modifier les 174 candidats OSM existants ni leur statut `review_required`.
5. Ne promouvoir aucune géométrie vers la couche de publication.

Masque de recherche : relation OSM 16357198, non reconnue comme limite légale. La superficie officielle de Poto-Poto reste 9,32 km² selon la loi n°11-2011 du 17 mai 2011.
