# Synthèse — Google Maps pour les huit quartiers de Djiri (2026-12-04)

## Objet
Ce document consolide les huit explorations Google Maps menées quartier par quartier. Il ne constitue pas un inventaire exhaustif des rues de Djiri. Les résultats sont des observations de labels visibles, avec des niveaux de couverture et de fiabilité variables.

## Résultats par quartier

| Quartier | Résultat de l'exploration | Décision de registre |
|---|---|---|
| 901 Mikalou-Madzouna | 5 libellés locaux observés : Rue Mbe, Rue Ndolo, Rue Mouali Mikalou, Ave Marien N'Gouabi, Boulevard du Kougao. Zone de contact avec Talangaï ; rattachement exact non établi. | Candidats cartographiques, ne pas confirmer sans contrôle de limites et dédoublonnage. |
| 902 Jacques Opangault | 11 libellés dans une vue large : Ave Marien N'Gouabi, Rue Mouali, Rue Assoko, Rue Malanda, Rue Ndolo, Rue Itoumbi, Rue Trois Martyrs, Ave Mbochi, Ave de Ngamaba, Ave de l'Intendance, La Barrière Street. Plusieurs labels de zoom 14 peuvent être hors du quartier. | Candidats à géolocaliser ; aucun rattachement automatique à Q902. |
| 903 Matari | Aucun nom de voie locale lisible ; N1 visible et exclue du décompte des rues locales. | Ne pas conclure à l'absence de rues ; conserver les pistes documentaires Rue Arc-en-ciel et Rue des Fermiers (localisation à préciser). |
| 904 Nkombo | Avenue de la Paix et Avenue du Maréchal Gallieni observées ; P20 visible et exclue. CSI NKOMBO est un fragment d'adresse, non retenu comme voie. | Deux candidats cartographiques à géolocaliser ; rattachement au quartier à vérifier. |
| 905 Itatolo | Aucun nom de voie locale lisible sur les tuiles. | Conserver les pistes documentaires Rue Kindaki, Avenue de l'Amitié Congo-Chine et Rue Ekassa ; absence Google Maps non réfutante. |
| 906 Impoh Manianga | Google Maps a signalé un affichage limité ; des labels de rues sont apparus dans une vue urbaine large mêlant plusieurs arrondissements/quartiers. | Aucun de ces labels n'est attribué à Q906. Conserver Rue Odzio, Rue Itombi, Rue du 04 Mars, Rue Motokomba, Rue Jyongo-Ekiembe, Rue Indanga et Avenue Congo-Chine comme pistes documentaires. |
| 907 Makabandilou | Aucun nom de voie lisible sur les tuiles. Deux textes contenant des noms de rues proviennent d'adresses/POI et sont exclus. | Conserver les pistes documentaires Rue Ngandzoua, Rue Abili, Rue Doukaye, Rue Ndaki, Rue Tsiatou, Rue Kintélé et Rue Oyale. |
| 908 Académie Bilolo | Plusieurs résultats mélangés géographiquement ; Rue Rayo reste un candidat à localiser, les autres noms sont issus de POI, établissements ou zones éloignées. | Aucun nouveau nom attribué à Q908 ; conserver Avenue Dieudonné Ngankoussou, Rue Saint-Théodore, Rue Ossere, Rue Ossio et Rue Mamona comme pistes documentaires. |

## Lecture correcte des chiffres
- Les nombres de libellés ci-dessus sont des observations brutes par session, pas un nombre de rues uniques de Djiri.
- Plusieurs noms sont répétés entre les vues des quartiers (ex. Ave Marien N'Gouabi, Rue Ndolo, Rue Itoumbi, Rue Mbochi).
- Certaines sessions ont été menées sur des vues trop larges ou avec des tuiles incomplètes.
- Les labels provenant d'adresses de POI, d'établissements, de commerces ou de résultats latéraux ne sont pas des labels routiers sur les tuiles.
- Les routes nationales/numérotées, ponts, ronds-points, cours d'eau, marchés, écoles, établissements et quartiers sont exclus du décompte des rues locales.

## Conclusion technique
La première campagne Google Maps des huit quartiers est terminée, mais elle n'a pas permis de mesurer le nombre total de rues de Djiri. Les résultats utiles sont des pistes à dédoublonner, géolocaliser et rattacher aux limites administratives avant toute intégration dans le registre. Les résultats négatifs (absence de labels) ne prouvent pas l'absence de voies.

## Rapports détaillés
- Q901 : `google-maps-djiri-quartier-901-mikalou-madzouna-2026-12-04.md`
- Q902 : `google-maps-djiri-quartier-902-jacques-opangault-2026-12-04.md`
- Q903 : `google-maps-djiri-quartier-903-matari-2026-12-04.md`
- Q904 : `google-maps-djiri-quartier-904-nkombo-2026-12-04.md`
- Q905 : `google-maps-djiri-quartier-905-itatolo-2026-12-04.md`
- Q906 : `google-maps-djiri-quartier-906-impoh-manianga-2026-12-04.md`
- Q907 : `google-maps-djiri-quartier-907-makabandilou-2026-12-04.md`
- Q908 : `google-maps-djiri-quartier-908-academie-bilolo-2026-12-04.md`

Branche : `agent/brazzaville-street-finder`.


## Phase 2 — réconciliation quartier par quartier (2026-12-04)

Cette phase a rapproché les observations cartographiques des huit quartiers des identités et preuves déjà présentes dans les CSV. Elle a aussi créé les identités candidates manquantes lorsque des sources documentaires explicites existaient.

| Quartier | Réconciliation et décision |
|---|---|
| 901 Mikalou-Madzouna | 5 labels cartographiques rapprochés. Rue Ndolo, Rue Mouali et Avenue Marien Ngouabi correspondent à des identités existantes, avec conflits de localité/continuité à résoudre. Rue Mbe et Boulevard du Kougao restent des leads non géolocalisés. Les sources documentaires Rue Opagué, Rue Okassa, Rue Oyonfoula, Rue Oyabi et Avenue de la Révolution sont conservées; aucun nouveau record permanent créé dans cette phase. |
| 902 Jacques Opangault | 13 labels directement visibles à zoom 19 et Rue Nkouma à zoom 15. Trois identités documentaires ajoutées (Rue Adzi, Avenue des Ambassadeurs, Avenue Enganga Cocotier) et deux candidates distinctes pour préserver les types observés (Avenue Mbochi, Rue des Trois Martyrs). Les autres labels sont rapprochés des identités existantes. |
| 903 Matari | Aucun nom de voie locale directement visible sur les tuiles. Rue Arc-en-ciel est fortement étayée par deux familles documentaires; Rue des Fermiers reste liée à Kombo Matari, sans assimilation automatique à Q903. Aucun nouveau nom issu de Google Maps. |
| 904 Nkombo | 11 labels directement visibles à zoom 18, tous rapprochés d'identités existantes. Aucune nouvelle identité créée. Les variantes Rue Victoire/Rue de la Victoire et Avenue des Fermiers/Rue des Fermiers restent séparées. |
| 905 Itatolo | Aucun label de voie locale visible. Rue Kindaki garde son ancrage officiel Q905; Rue Ibolo reste à vérifier sur source primaire; Avenue de l'Amitié Congo-Chine et Rue Ekassa restent des pistes GeoView/OSM près du cimetière, sans corroboration indépendante. Aucun nouveau nom créé. |
| 906 Impoh Manianga | Aucun label de voie visible sur Google Maps. Six identités documentaires ajoutées : Rue Odzio, Rue Itombi, Rue du 04 Mars, Rue Motokomba, Rue Jyongo-Ekiembe et Rue Indanga. Avenue Congo-Chine était déjà présente et reçoit un ancrage documentaire Q906. |
| 907 Makabandilou | Aucun label de voie visible. Six identités documentaires ajoutées : Rue Ngandzoua, Rue Abili, Rue Doukaye, Rue Ndaki, Rue Tsiatou et Rue Oyale. Rue Kintélé existait déjà et reçoit un ancrage Q907. |
| 908 Académie Bilolo | La session Google Maps a livré une vue spatialement incohérente (centre rapporté -4.2744215, 15.2787081, avec des rues centrales de Brazzaville). Ses labels ne sont pas utilisés comme preuves Q908. Trois identités documentaires ajoutées : Avenue Dieudonné Ngankoussou, Rue Saint-Théodore et Rue Ossere. Rue Ossio et Rue Mamona existaient déjà; leurs liens Q908 restent à contrôler. |

### Contrôle de cohérence du registre après les ajouts
- `streets.csv` contient **873 identités uniques** au moment de cette vérification.
- Aucun identifiant en double n'a été détecté.
- **20 nouvelles identités** ont été ajoutées au cours de cette phase : ST-BZV-0846 à ST-BZV-0848 et ST-BZV-0859 à ST-BZV-0875.
- Les nouvelles identités restent au statut `candidate`; aucune n'a été promue à `confirmed` sur la seule base d'une adresse ou d'un label Google Maps.
- Les relations de localisation incertaines sont conservées en `review_required`. Les anciens ancrages Talangaï, Moungali, Ouenzé et autres localités ne sont pas effacés pour forcer une attribution au quartier ciblé.
- Les centres de viewport ne sont jamais utilisés comme coordonnées de rue.

### Rapports de réconciliation
- Q901 : `djiri-quartier-901-googlemaps-registry-reconciliation-2026-12-04.md`
- Q902 : `djiri-quartier-902-googlemaps-registry-reconciliation-2026-12-04.md`
- Q903 : `djiri-quartier-903-googlemaps-registry-reconciliation-2026-12-04.md`
- Q904 : `djiri-quartier-904-googlemaps-registry-reconciliation-2026-12-04.md`
- Q905 : `djiri-quartier-905-itatolo-audit-2026-12-04.md`
- Q906 : `djiri-quartier-906-impoh-manianga-audit-2026-12-04.md`
- Q907 : `djiri-quartier-907-makabandilou-audit-2026-12-04.md`
- Q908 : `djiri-quartier-908-academie-bilolo-audit-2026-12-04.md`

## Conclusion de la phase 2
Les huit quartiers de Djiri ont maintenant été parcourus et réconciliés au niveau documentaire/cartographique. Cela ne signifie pas que l'inventaire des rues de Djiri est exhaustif ni que toutes les limites de quartiers sont résolues. La suite technique utile est une phase de géométrie : récupérer les segments routiers, les comparer aux limites administratives des quartiers, résoudre les homonymes et continuités, puis seulement envisager le statut confirmé.
