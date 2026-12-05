# Djiri — quartier 907 Makabandilou — initial street audit — 2026-12-04

## Scope and status

Initial documentary audit for **quartier 907 Makabandilou**. Official address notices give several specific road names. Other sources use broader localities such as “Makabandilou (Manianga)”; these are not automatically equivalent to the 907 boundary.

## Named road candidates

| Name | Evidence | Assessment |
|---|---|---|
| Rue Ngandzoua | Journal officiel 2025 gives 3 rue Ngandzoua, quartier 907 Makabandilou, arrondissement 9 Djiri. | Strong official address anchor. |
| Rue Abili | Journal officiel 2026 gives 7 rue Abili, quartier 907 Makabandilou, Djiri. | Strong recent official address anchor. |
| Rue Doukaye | Journal officiel 2012 gives 1 rue Doukaye, quartier Makabandilou, Brazzaville. | Historical official address anchor; verify current location and geometry. |
| Rue Ndaki | Pharmacy directory lists Exodus at 01 rue Ndaki, Makabandilou, Djiri. | Business-directory address lead; weaker than official notices, verify spelling and exact locality. |
| Rue Tsiatou | La Semaine Africaine 2021 gives 70 rue Tsiatou, quartier Makabandilou, arrondissement 9. | Property/address notice lead; no explicit 907 code in the excerpt, so keep as locality candidate. |
| Rue Kintélé / Rue Oyale | A 2020 newspaper property listing associates these addresses with quartier 907 Makabandilou. | Search excerpt suggests both names are in Q907; check original notice and road type before registering. |
| Route nationale n°2 | Road corridor through Djiri; not unique to Makabandilou. | Do not add as a 907-specific street without segment attribution. |

## Spatial / locality caution

A 2017 World Bank resettlement plan provides GPS-tagged observations in Q907 Makabandilou. Those points establish a surveyed neighbourhood footprint but are not street geometry. The same study has some nearby Q905/Q907 observations very close together; avoid using household point coordinates to decide a street boundary without the official quartier polygons.

A 2025 academic map marks Q907 Makabandilou and the adjacent Q908 Académie Bilolo. The map is useful for neighbourhood context, not as independent proof of each road name.

## Registry impact

- New identities added: 0.
- Existing identities promoted to confirmed: 0.
- Candidate leads: Rue Ngandzoua, Rue Abili, Rue Doukaye, Rue Ndaki, Rue Tsiatou, Rue Kintélé, Rue Oyale.
- Google Maps street labels visually confirmed: 0.

## Source register

1. Journal officiel 2025, n°32 — 3 rue Ngandzoua, quartier 907 Makabandilou. https://sgg.cg/JO/2025/congo-jo-2025-32.pdf
2. Journal officiel 2026, n°29 — 7 rue Abili, quartier 907 Makabandilou. https://sgg.cg/JO/2026/congo-jo-2026-29-4.pdf
3. Journal officiel 2012, n°32 — 1 rue Doukaye, quartier Makabandilou. https://www.sgg.cg/JO/2012/congo-jo-2012-32.pdf
4. La Semaine Africaine 2021, n°4106 — 70 rue Tsiatou, quartier Makabandilou. https://es.scribd.com/document/565070486/Edition-du-Mercredi-29-Decembre-2021-4106
5. La Semaine Africaine 2020, n°3977 — Rue Kintélé and Rue Oyale in quartier 907 Makabandilou. https://lasemaineafricaine.info/wp-content/uploads/2020/08/3977.pdf
6. Pharmacy directory listing — 01 rue Ndaki, Makabandilou. https://www.scribd.com/document/732577933/PHARMACIES-DE-GARDE-A-BRAZZAVILLE
7. World Bank, 2017, resettlement plan — georeferenced Q907 observations. https://documents1.worldbank.org/curated/en/399781500381088633/pdf/SFG3509-FRENCH-RP-P106975-Box-405288B-PUBLIC-Disclosed-7-18-17.pdf
8. 2025 geographic study map of Djiri — Q907 Makabandilou. https://riges-uao.net/wp-content/uploads/journal/published_paper/volume-18/issue-1/hAkUDD1U.pdf

## Next step

Continue with **quartier 908 Académie Bilolo**.

## Google Maps — seconde passe détaillée et réconciliation (2026-12-04)

Une session Google Maps en vue Plan, panneau latéral fermé, a balayé Makabandilou aux zooms 16, 17, 18 et 19. Le centre approximatif du viewport était -4.1538, 15.2995; il ne s'agit pas d'une coordonnée de voie.

### Résultat cartographique
Aucun nom de rue n'a été directement imprimé sur les tuiles dans le secteur exploré. Le seul libellé local clairement visible est « Makabandilou-VSD », qui désigne un secteur/localité. Les voies recherchées et non visibles comme labels de tuiles sont Rue Ngandzoua, Rue Abili, Rue Doukaye, Rue Ndaki, Rue Tsiatou, Rue Kintélé et Rue Oyale.

Les POI visibles (Jetstream Aviation Congo, NewsCafe, établissements de santé, écoles, commerces, résidences, églises, etc.) sont exclus. L'adresse d'une église « 10 Rue Kimbouta La Frontière » est un texte d'adresse de POI, pas un label routier. Aucun nom de voie n'est déduit depuis ces fiches.

### Réconciliation et ajouts au registre
Les six noms suivants ne figuraient pas encore comme identités dans streets.csv et ont été ajoutés comme candidats documentaires :
- ST-BZV-0867 — Rue Ngandzoua : JO 2025 n°32, 3 rue, Q907.
- ST-BZV-0868 — Rue Abili : JO 2026 n°29, 7 rue, Q907.
- ST-BZV-0869 — Rue Doukaye : JO 2012 n°32, 1 rue, quartier Makabandilou; code 907 non explicite.
- ST-BZV-0870 — Rue Ndaki : répertoire secondaire, Pharmacie Exodus, 01 rue Ndaki, Makabandilou; source primaire à vérifier.
- ST-BZV-0871 — Rue Tsiatou : La Semaine Africaine 2021 n°4106, 70 rue, quartier Makabandilou; code 907 non explicite dans l'extrait.
- ST-BZV-0872 — Rue Oyale : La Semaine Africaine 2020 n°3977, quartier 907 Makabandilou.
- ST-BZV-0030 Rue Kintélé existait déjà; une relation Q907 a été ajoutée à partir de la même source 2020. Ses autres ancrages de localité ne sont pas supprimés.

Les relations de localisation ont été ajoutées avec prudence : les adresses explicitement Q907 sont corroborées comme ancrages ponctuels; les cas sans code 907, issus de copies tierces ou d'annuaires secondaires restent `review_required`.

### Conclusion
Google Maps n'a livré aucun nouveau nom de voie pour Q907, mais cela ne réfute pas les adresses officielles et les annonces légales. Six identités documentaires ont été ajoutées et Rue Kintélé a reçu un ancrage Q907. Aucune voie n'est promue à « confirmed » et aucune géométrie n'est inventée.

Sources de la session :
- Google Maps : https://www.google.com/maps/search/Makabandilou,+Djiri,+Brazzaville,+Republic+of+the+Congo/
- Catalogue : `GOOGLE_MAPS_DJIRI_Q907_2026`.

## Complément documentaire — annonce légale 2025 n°4269

La Semaine Africaine n°4269 (février 2025), dans le tableau de réquisitions foncières, associe explicitement au quartier 907 Makabandilou :
- **18, rue Elota** : adresse explicite Q907. Une nouvelle candidate est ajoutée au registre sous ST-BZV-0877.
- **« Rue Ollouo et Nguie »** : libellé imprimé dans la même colonne de quartier. Le libellé est conservé comme piste composite non résolue; il peut désigner une voie, deux voies ou une forme abrégée. Aucun nom distinct n'est créé avant vérification du document original et d'une autre source.

Source : https://lasemaineafricaine.info/wp-content/uploads/2025/02/4269.pdf
