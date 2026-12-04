# Djiri Q902 — réconciliation Google Maps / registre / sources documentaires (2026-12-04)

## Périmètre
Quartier 902 Jacques Opangault, arrondissement 9 Djiri. Ce document rapproche les onze labels de la première exploration Google Maps des 843 identités du registre avant ajout des nouvelles preuves documentaires. La première session cartographique couvre une emprise plus large que le quartier et ne fournit pas de coordonnées individuelles pour chaque label.

## A. Réconciliation des labels Google Maps

| Label Google Maps | Correspondance dans streets.csv | Localités déjà enregistrées / risques | Décision |
|---|---|---|---|
| Ave Marien N'Gouabi | ST-BZV-0303 Avenue Marien Ngouabi | Déjà ancrée dans Talangaï, Djiri et Centre-ville par des sources différentes | Correspondance de nom probable ; ne pas créer de doublon ni attribuer le segment à Q902 sans coordonnées |
| Rue Mouali | ST-BZV-0191 Rue Mouali | Ancrage ADIAC à Mikalou ; conflit historique Mikalou II / arrondissement 6 Talangaï | Identité existante ; rattachement Q902 non prouvé |
| Rue Assoko | ST-BZV-0043 Rue Assoko | Adresse ARMP et labels cartographiques antérieurs en Talangaï | Identité existante ; le label dans la vue large ne permet pas de la déplacer vers Q902 |
| Rue Malanda | ST-BZV-0451 Rue Malanda | Ancrage officiel dans le quartier Ngamaba / Mfilou ; homonymes proches Rue Malanda Roch et Rue Faustin Malanda | Ne pas rattacher à Q902 sans coordonnées ; conserver distincte des homonymes |
| Rue Ndolo | ST-BZV-0052 Rue Ndolo | Adresse ARMP et labels Google antérieurs à Talangaï ; un label a aussi été observé dans la vue Djiri | Identité existante, mais extension ou homonyme non résolu ; pas de doublon |
| Rue Itoumbi | ST-BZV-0098 Rue Itoumbi | Adresse CongoAnnuaire/SGG à Moungali et labels antérieurs Ouenzé ; la vue large Djiri ne localise pas le label dans Q902 | Identité existante ; pas d'association Q902 ajoutée |
| Rue Trois Martyrs | ST-BZV-0159 Avenue des Trois Martyrs | Registre possède l'identité sous type Avenue, avec des ancrages Moungali, Plateau des 15 ans, Ouenzé et Batignolles | Type Rue/Avenue discordant dans le label ; conserver l'identité existante, ne pas attribuer à Q902 |
| Ave Mbochi | ST-BZV-0070 Rue Mbochi | Le registre documente Rue Mbochi à Ouenzé et Moungali ; type Avenue non corroboré | Conflit de type et de localisation ; ne pas créer une nouvelle identité sans géométrie |
| Ave de Ngamaba | ST-BZV-0238 Avenue de Ngamaba | Labels antérieurs Moungali et Mfilou | Correspondance de nom probable, mais label de vue large hors Q902 non démontré |
| Ave de l'Intendance | ST-BZV-0217 Avenue de l'Intendance | Plusieurs labels/adresses dans Ouenzé | Correspondance probable, mais pas de rattachement Q902 |
| La Barrière Street | ST-BZV-0240 La Barrière Street | Labels antérieurs Moungali et Ouenzé ; forme anglaise de Google | Identité déjà présente ; ne pas créer de doublon ni attribuer à Q902 |

**Bilan cartographique :** les onze labels de la vue large ont tous une correspondance exacte ou proche dans le registre. Aucun nouveau record n'est créé à partir de ces labels. La plupart ont des associations locales ailleurs dans Brazzaville ; l'emprise de la vue Google Maps ne suffit pas à établir leur appartenance au quartier 902.

## B. Voies documentées explicitement dans Q902 — ajout au registre

| Identité | ID ajouté | Sources | Décision |
|---|---|---|---|
| Rue Adzi | ST-BZV-0846 | Journal officiel 2023 n°50, récépissé 024 : 13 rue Adzi, quartier 902 Jacques Opangault, arrondissement 9 Djiri | Ajoutée comme candidate avec relation d'ancrage d'adresse Q902 |
| Avenue des Ambassadeurs | ST-BZV-0847 | Journal officiel 2014 n°50 : 48 avenue des Ambassadeurs, Jacques Opangault, Djiri ; ACI 2025 nomme l'avenue dans le contexte de Q902 | Ajoutée comme candidate, deux sources de familles distinctes soutiennent l'existence et la localité |
| Avenue Enganga Cocotier | ST-BZV-0848 | ACI 2025 associe l'avenue au quartier 902 ; Journal officiel 2018 n°41 donne « 30 rue Enganga Cocotier, quartier Lycée Thomas Sankara, arrondissement 9 Djiri » | Ajoutée comme une seule candidate avec alias de type Rue et deux associations locales ; conflit à résoudre par géométrie |

Les trois identités restent au statut `candidate`. L'ajout signifie que les noms sont documentés et doivent être conservés dans l'inventaire de travail, pas que leur tracé complet ou leur officialité actuelle sont établis.

## C. Arbitrage particulier — Enganga Cocotier
- Source ACI 2025 : **Avenue Enganga Cocotier**, explicitement dans le quartier 902 Jacques Opangault.
- Journal officiel 2018 : **Rue Enganga Cocotier**, adresse n°30 dans le quartier Lycée Thomas Sankara, arrondissement 9 Djiri.
- Hypothèses encore ouvertes : une même voie traversant plusieurs secteurs, une modification de type/nom, une limite de quartier différente selon les dates, ou deux homonymes.
- Décision actuelle : un seul identifiant candidat ST-BZV-0848, avec « Rue Enganga Cocotier » comme alias de source et les deux localités enregistrées séparément. Ne pas fusionner ni séparer définitivement sans géométrie.

## D. État de la vérification Google Maps ciblée
Une deuxième session automatisée a été lancée pour localiser précisément les labels Q902 aux zooms 16–19 et distinguer tuiles, suggestions et POI. La session a commencé l'inspection mais le service de suivi a ensuite renvoyé une erreur interne ; aucun résultat final exploitable n'a été reçu. Elle n'est donc pas considérée comme terminée. Ne pas déduire de cette session que les rues documentaires sont absentes de Google Maps.

## E. Modifications réalisées dans GitHub
Branche : `agent/brazzaville-street-finder`.
- `data/evidence/source_catalog.csv` : ajout de quatre sources cataloguées (ACI 2025, JO 2014 n°50, JO 2023 n°50, JO 2018 n°41).
- `data/registry/streets.csv` : ajout de ST-BZV-0846 Rue Adzi, ST-BZV-0847 Avenue des Ambassadeurs, ST-BZV-0848 Avenue Enganga Cocotier.
- `data/registry/street_localities.csv` : ajout des ancrages Q902 et de la localisation contradictoire Lycée Thomas Sankara pour Enganga Cocotier.
- Aucune des onze étiquettes cartographiques de la vue large n'a été promue ou déplacée dans le registre.

## F. Contrôles restant à effectuer pour fermer Q902
1. Relancer une inspection Google Maps exploitable à zoom rapproché lorsque la session navigateur est disponible.
2. Obtenir les coordonnées des labels de Rue Adzi, Avenue des Ambassadeurs et Avenue Enganga Cocotier, sans utiliser le centre de viewport.
3. Vérifier si les labels larges Avenue Marien Ngouabi, Rue Mouali, Rue Assoko, Rue Malanda, Rue Ndolo et Rue Itoumbi se trouvent réellement dans les limites de Q902.
4. Résoudre la discordance Rue/Avenue Enganga Cocotier et la localisation Lycée Thomas Sankara.
5. Ne pas utiliser les POI, établissements, adresses de commerces ou résultats de recherche comme preuve de label routier.

## Conclusion
La réconciliation a éliminé le risque de créer des doublons à partir des onze labels Google Maps et a permis d'ajouter trois identités documentées, avec leur provenance et leurs incertitudes. Q902 reste ouvert pour la géolocalisation et la résolution du conflit Enganga Cocotier. Le travail continue dans Djiri, quartier par quartier.


## F. Vérification Google Maps approfondie (zoom 14–19, 2026-12-04)

Une nouvelle session a été menée autour du rond-point Jacques Opangault, avec balayage horizontal et vertical au zoom 19.

### 13 labels directement visibles sur les tuiles à zoom 19
- Avenue des Ambassadeurs
- Avenue Enganga Cocotier
- Rue Adzi
- Rue Assoko
- Rue Malanda
- Rue Ndolo
- Rue Itoumbi
- Rue des Trois Martyrs (affiché « Des Trois Martyrs » au zoom 14)
- Avenue Mbochi
- Avenue de Ngamaba
- Avenue de l'Intendance
- La Barrière Street
- Avenue Marien Ngouabi

Autre label : Rue Nkouma visible à zoom 15.

### Coordonnées et précautions
Le navigateur ne fournit pas les coordonnées individuelles des labels. Le viewport initial est centré à -4.2238894, 15.2746662 et le viewport rapproché à -4.2238893, 15.2939566. Ce sont des centres de carte, non des coordonnées de voies. Aucune coordonnée de rue n'est ajoutée.
Les labels de zoom 18 forment une vue élargie sur plusieurs secteurs de Brazzaville et ne sont pas attribués à Q902. RN1, RN2, N2 et P20 sont des corridors numérotés; Le Congo est un cours d'eau. Les établissements, écoles, commerces, résidences, rond-point et viaduc sont des POI/ouvrages, pas des voies.

### Correspondance au registre
- Avenue des Ambassadeurs → ST-BZV-0847.
- Avenue Enganga Cocotier → ST-BZV-0848 (conflit avec « Rue Enganga Cocotier » au quartier Lycée Thomas Sankara dans le JO 2018).
- Rue Adzi → ST-BZV-0846.
- Rue Assoko → ST-BZV-0043 (ancrage Talangaï conservé).
- Rue Malanda → ST-BZV-0451 (distincte de Malanda Roch et Faustin Malanda).
- Rue Ndolo → ST-BZV-0052 (ancrage Talangaï conservé).
- Rue Itoumbi → ST-BZV-0098.
- Rue des Trois Martyrs → ST-BZV-0860 (candidat distinct de Avenue des Trois Martyrs ST-BZV-0159, conflit de type à résoudre).
- Avenue Mbochi → ST-BZV-0859 (distincte de Rue Mbochi ST-BZV-0070 et Rue Mbochis ST-BZV-0008).
- Avenue de Ngamaba → ST-BZV-0238 (ancrage Moungali conservé).
- Avenue de l'Intendance → ST-BZV-0217 (ancrage Ouenzé conservé).
- La Barrière Street → ST-BZV-0240.
- Avenue Marien Ngouabi → ST-BZV-0303.
- Rue Nkouma (zoom 15) → ST-BZV-0151.

Les 13 labels à zoom 19 sont des observations cartographiques, pas des preuves d'officialité ou de géométrie. Aucune identité n'est promue à « confirmed ». Les relations de localisation ajoutées au registre restent en `review_required`, car le viewport ciblé ne géoréférence pas chaque segment.

### Mise à jour du registre et sources
Le catalogue de preuves contient maintenant `GOOGLE_MAPS_DJIRI_Q902_2026`. Les relations `map_label_anchor_in` ont été ajoutées pour les 13 labels zoom 19 et Rue Nkouma. Deux entrées séparées ont été créées pour préserver le type observé : ST-BZV-0859 Avenue Mbochi et ST-BZV-0860 Rue des Trois Martyrs. Les anciennes localisations Talangaï, Moungali et Ouenzé n'ont pas été effacées.

### Conclusion révisée
Q902 possède désormais 13 labels de voies observés directement sur les tuiles à zoom 19, auxquels s'ajoute Rue Nkouma observée à zoom 15. Le registre a été enrichi sans inventer de coordonnées ni fusionner des noms de type différent. La clôture administrative de Q902 nécessite encore l'examen des géométries et des limites du quartier.
