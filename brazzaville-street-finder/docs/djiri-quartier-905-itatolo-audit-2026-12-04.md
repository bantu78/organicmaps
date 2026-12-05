# Djiri — quartier 905 Itatolo — initial street audit — 2026-12-04

## Scope and status

Initial documentary audit for **quartier 905 Itatolo**. This pass found official address anchors and historical street-address records, but few independent named-road descriptions. The neighbourhood numbering itself is confirmed by official electoral and administrative sources.

## Named road candidates and address anchors

| Name | Evidence | Assessment |
|---|---|---|
| Rue Kindaki | Journal officiel 2024 gives 43 bis rue Kindaki, quartier Itatolo, arrondissement 9 Djiri. | Recent official address anchor; candidate pending geometry. |
| Rue des Trois Poteaux / secteur Trois Poteaux | La Semaine Africaine 2021 records “03 Poteaux (quartier 905 Itatolo)”; 2024 property notice says “quartier 905 Itatolo (zone Trois Poteaux)”. | This is a locality/zone name, not proof of a formal road named Rue des Trois Poteaux. Do not register as a street identity without a road-specific source. |
| Avenue de l’Amitié Congo-Chine | Geoview/OSM-derived map entry associates the avenue with Djiri and the Itatolo cemetery; the road is also named in a Djiri geographic study map as a route in the arrondissement. | Map-derived discovery candidate only; the Itatolo segment and neighbourhood boundary require independent evidence. |
| Rue Ekassa | Geoview map index mentions Rue Ekassa near the Itatolo cemetery. | Single map-family lead; locality and spelling need verification. |
| Rue Oyonfoula? | Do not place in Itatolo: prior official addresses explicitly locate this name in Mikalou II / Mikalou-Madzouna (901). | Excluded from 905 absent contradictory evidence. |

## Administrative / spatial evidence

- The 2017 Journal officiel electoral list identifies quartier 905 as Itatolo.
- A World Bank resettlement plan contains georeferenced household/activity observations labelled Q905 Itatolo, showing the neighbourhood extends across a spatially identifiable area. Those coordinates are not road geometry.
- A 2025 academic Djiri map marks Q905 Itatolo and the cemetery; useful for boundary context, not a road-name register.
- The official 2024 address “43 bis rue Kindaki” is the best current street-specific lead in this pass.

## Registry impact

- New identities added: 0.
- Existing identities promoted to confirmed: 0.
- Candidate lead: Rue Kindaki.
- Map-derived candidates: Avenue de l’Amitié Congo-Chine; Rue Ekassa.
- Zone lead only: Trois Poteaux.
- Google Maps street labels visually confirmed: 0.

## Source register

1. Journal officiel 2024, n°43 — 43 bis rue Kindaki, quartier Itatolo, Djiri. https://sgg.cg/JO/2024/congo-jo-2024-43.pdf
2. La Semaine Africaine 2021, n°4058 — “03 Poteaux (quartier 905 Itatolo)”. https://lasemaineafricaine.info/wp-content/uploads/2021/05/4058.pdf
3. La Semaine Africaine 2024, n°4268 — “quartier 905 Itatolo (zone Trois Poteaux)”. https://fr.scribd.com/document/930014612/4268
4. World Bank, 2017, resettlement plan — Q905 Itatolo georeferenced observations. https://documents1.worldbank.org/curated/en/399781500381088633/pdf/SFG3509-FRENCH-RP-P106975-Box-405288B-PUBLIC-Disclosed-7-18-17.pdf
5. Geoview / OSM-derived map entry for Avenue de l’Amitié Congo-Chine and Rue Ekassa near Itatolo. https://cg.geoview.info/avenue_de_lamitie_congochine,1024374236w
6. Journal officiel 2017, n°28 — electoral list of the eight Djiri quartiers, including Q905 Itatolo. https://fr.scribd.com/document/738913006/congo-jo-2017-28
7. 2025 geographic study map of Djiri, including Q905 Itatolo. https://riges-uao.net/wp-content/uploads/journal/published_paper/volume-18/issue-1/hAkUDD1U.pdf

## Next step

Continue with **quartier 906 Impoh Manianga**.

## Google Maps — seconde passe détaillée et réconciliation (2026-12-04)

Une exploration de la vue Plan aux zooms 15–18 par balayage de grille n'a montré aucun nom de voie locale directement imprimé sur les tuiles dans les secteurs explorés d'Itatolo. Les libellés MANIANGA, Makabandilou-VSD, Résidence ODZISSA, Ferme Ibara, letsandzi et Maison Omega Nsela sont des secteurs, résidences ou POI, pas des rues. Les résultats de panneau latéral (mairie, cimetière, commissariat, écoles, fermes, commerces, hôtels, etc.) sont exclus du relevé des voies.

### Réconciliation des candidats
- **ST-BZV-0857 Rue Kindaki** : l'adresse officielle du Journal officiel 2024 n°43 donne 43 bis rue Kindaki, quartier Itatolo, arrondissement 9 Djiri. Relation `address_anchor_in` Q905 conservée. Google Maps n'affiche pas le label dans cette passe; absence non réfutante.
- **ST-BZV-0858 Rue Ibolo** : l'annonce légale 489/2026/BZ-C, consultable par une copie tierce de La Semaine Africaine n°4335, cite Rue Ibolo, quartier Itatolo, 9-BZV. La relation Q905 est conservée en `review_required` car le numéro original de La Semaine Africaine et la source primaire ne sont pas encore vérifiés.
- **ST-BZV-0262 Avenue de l'Amitié Congo-Chine** et **ST-BZV-0389 Rue Ekassa** : pistes d'un index GeoView dérivé d'OSM près du cimetière d'Itatolo. Les deux relations sont ajoutées comme ancrages cartographiques à proximité, en `review_required`; elles ne sont pas une corroboration indépendante et ne prouvent pas à elles seules le rattachement administratif à Q905.
- **Trois Poteaux** : reste un nom de zone/localité, pas une identité de rue.
- **Rue des Fermiers** : ne pas attribuer automatiquement à Q905; le JO 2025 cite « Kombo Matari », qui n'est pas assimilé sans preuve au seul quartier 903.
- **Avenue des Fermiers** : ST-BZV-0855 demeure une identité distincte à Nkombo (Q904), ne pas fusionner avec Rue des Fermiers.

La source `GOOGLE_MAPS_DJIRI_Q905_2026` a été ajoutée au catalogue de preuves. Aucune nouvelle identité de rue n'a été créée depuis cette passe Google Maps. Les relations de localisation des candidats restent distinctes des validations de géométrie.

## Conclusion révisée
La passe Google Maps ne découvre pas de nouveau nom de voie pour Q905, mais elle n'invalide pas les sources documentaires. Rue Kindaki reste une candidate officielle solidement ancrée; Rue Ibolo reste une candidate à vérifier sur source primaire; Avenue de l'Amitié Congo-Chine et Rue Ekassa restent des pistes de la seule famille OSM/GeoView.

## Complément documentaire — La Semaine Africaine n°4296 (22 août 2025)

Le tableau de réquisitions foncières publie explicitement **« Rue Elondie (quartier 905 Itatolo) »**, avec arrondissement 9-BZV. Cette mention confirme une piste de voie nommée dans Q905, mais sans numéro de maison, coordonnées ni endpoints. Une candidate est ajoutée sous **ST-BZV-0879 — Rue Elondie**.

Le même tableau mentionne **« 18, rue Nzabana Rene (Quartier 3 Poteaux) »**. Comme 3 Poteaux est documenté comme zone/localité d'Itatolo mais que cette ligne ne porte pas explicitement le code Q905, elle reste une piste liée à la zone et n'est pas attribuée formellement au registre Q905.

Source : https://lasemaineafricaine.info/wp-content/uploads/2025/08/4296.pdf
