# Q901 Mikalou-Madzouna — Google Maps / OSM anchor recheck (2026-12-05)

## Objectif
Recontrôler les labels Google Maps observés le 4 décembre et géolocaliser les adresses qui portent une preuve documentaire explicite Q901. L'objectif n'est pas de transformer un point de recherche générique en coordonnées de rue, ni de déduire le polygone du quartier à partir des écoles utilisées comme centres de vote.

## 1. Google Maps — deux sessions ciblées

### Session A — vue large Mikalou (run TinyFish `53df3996-d66a-4799-b544-6f59ed53479b`)
Google Maps Plan a été parcouru aux niveaux de zoom 16 à 18. L'automatisation rapporte les centres de vue approximatifs suivants :
- -4.2159, 15.2855 (vue large);
- -4.2159, 15.2868 (vue plus rapprochée);
- -4.2140, 15.2870 (vue nord-est).

Labels rapportés : Rue Mbe, Rue Ndolo, Rue Assoko, Avenue Marien Ngouabi; Rue Mouali et Boulevard du Kougao n'étaient que partiellement lisibles. Des variantes incertaines « Rue Nfolo / Rue Nkolo / Rue Nk » sont rejetées faute de graphie lisible.

**Limite critique :** ces coordonnées sont les centres des viewports rapportés, pas les coordonnées des voies. La session a utilisé le repère générique « Mikalou » et n'a pas géolocalisé d'adresse Q901. Les observations Rue Mbe et Rue Assoko ne sont donc pas retenues comme preuves d'appartenance au Q901.

### Session B — recherche des adresses officielles Q901 (run TinyFish `8d002f23-395c-482a-bd5f-8904bff46bcf`)
Recherches séparées :
- 16 Rue Opagué, quartier 901;
- 57 Rue Okassa, quartier 901;
- 87 Rue Mazingo, quartier 901;
- 12 Rue Oyabi;
- croisement Rue Inkouélé / deuxième avenue Mikalou II.

Google Maps n'a résolu **aucune** de ces recherches en épingle d'adresse individuelle. Les quatre premières ont renvoyé le lieu générique « Mikalou », avec centre de vue `-4.2159061, 15.27812`, niveau 15; la recherche de l'intersection Inkouélé / deuxième avenue a renvoyé un autre centre de vue `-4.2322388, 15.2742149`, niveau 14. Ces valeurs sont des centres de carte, pas des coordonnées de parcelles, d'intersections ou de rues.

Dans la vue générique Mikalou, les labels lisibles étaient Rue Mazingo, Rue Ndolo et « Ave Marien N'Gouabi ». N2, Talangaï, Marché de Petit-Chose et Gymnase Nicole OBA sont des repères de contexte, pas des rues locales à compter.

Une recherche a également renvoyé un résultat de voie « Rue Diélé / Mikalou 2 » à `-4.2140851, 15.2690622`. Cette position est conservée comme piste cartographique de secteur, pas comme preuve Q901.

### Adjudication Google Maps
| Libellé | Observation | Correspondance registre | Décision |
|---|---|---|---|
| Rue Mazingo | Lisible dans la vue générique Mikalou; aucune adresse individuelle résolue | ST-BZV-0889 | Identité et ancrage Q901 restent fondés sur l'annonce cadastrale 87 rue Mazingo; Google Maps ne confirme pas la parcelle ni la limite |
| Rue Ndolo | Lisible dans les deux sessions près du repère générique Mikalou | ST-BZV-0052 | Ne pas déplacer de Talangaï vers Q901; aucun point individuel |
| Avenue Marien Ngouabi | Lisible dans les deux sessions sous la variante « Ave Marien N'Gouabi » | ST-BZV-0303 | Conserver l'identité existante; portion Q901 non prouvée |
| Rue Mbe | Rapportée dans la session A, non résolue comme adresse ni reconfirmée dans la session B | Aucune correspondance exacte | Lead cartographique à revoir; pas de création/affectation Q901 |
| Rue Assoko | Rapportée dans la session A, non reconfirmée dans la session B | ST-BZV-0043 | Conserver l'ancrage/localité existant; ne pas déplacer vers Q901 |
| Rue Mouali | Seulement partielle dans la session A; pas d'épingle dans la session B | ST-BZV-0191 | Ne pas affecter Q901; conflit de localité/continuité ouvert |
| Boulevard du Kougao | Graphie non lisible; absent des labels de la session B | Aucune correspondance exacte | Rejeter comme nom établi; garder uniquement en piste non vérifiée |
| Rue Diélé | Résultat cartographique de secteur avec coordonnée `-4.2140851, 15.2690622` | ST-BZV-0378 | Voie candidate de secteur; pas de preuve Q901 |

**Conclusion Google Maps :** les résultats confirment une couverture de labels autour du lieu générique Mikalou, mais pas la localisation des adresses Q901. Aucun nouveau nom n'est ajouté à `streets.csv` et aucun lien Q901 n'est créé sur la base de ces deux sessions.

## 2. OpenStreetMap / Nominatim — contrôle des repères

Requêtes Nominatim exécutées pour les lieux et adresses qui pourraient servir d'ancrages :

| Requête | Résultat OSM | Coordonnées retournées | Interprétation |
|---|---|---|---|
| Lycée Thomas Sankara, Brazzaville | POI trouvé; adresse OSM : RN 2, Itatolo, Makabandilou, Djiri | -4.2074806, 15.2633537 | Le lycée est bien un centre de vote listé pour Q901 dans les JO, mais son point OSM est étiqueté Itatolo/Makabandilou. Un centre de vote peut desservir un quartier sans se trouver dans ses limites : ne pas utiliser ce point comme polygone ou centre de Q901 |
| Asseni Scolarité, Brazzaville | POI trouvé sur Avenue de Ngamaba, Mfilou (arrondissement 7) | -4.2295068, 15.2486435 | Résultat possiblement homonyme ou mauvais appariement; ne pas utiliser comme ancrage Q901 |
| École 5 Février | Aucun résultat | — | L'absence Nominatim n'invalide pas la preuve documentaire |
| Mikalou-Madzouna | Aucun résultat | — | Pas de polygone ni de point de quartier retourné |
| Rue Opagué | Aucun résultat | — | L'adresse officielle Q901 n'est pas géocodée par cette requête |
| Rue Inkouélé | Aucun résultat | — | Le croisement ADIAC reste une preuve textuelle, pas une géométrie OSM |

La recherche Overpass de voies nommées sur la fenêtre approximative des viewports Google Maps a échoué sur les instances testées (erreurs serveur 406 / indisponibilité de la base OSM). Aucun way OSM de cette fenêtre n'est donc ajouté à ce contrôle. Le dossier historique du projet indique par ailleurs une relation OSM de l'arrondissement 9 Djiri (relation 16370647) et 73 ways nommés dans l'ensemble de Djiri; cela ne fournit pas de polygone Q901.

## 3. Ce qui est confirmé et ce qui ne l'est pas

- **Preuve documentaire Q901 inchangée :** Rue Opagué, Rue Okassa, Rue Oyabi, Rue Mazingo, Rue Mah (avec conflit de localisation), Avenue de la Révolution, Rue Inkouélé (croisement ADIAC), et Avenue Emeraude (type/trace à vérifier).
- **Labels Google Maps autour du Mikalou générique :** Rue Mazingo, Rue Ndolo, Avenue Marien Ngouabi; les autres noms de la session A restent des observations faibles ou non reconfirmées.
- **OSM ne délimite pas Q901 :** Nominatim ne renvoie pas le quartier, ni les rues officielles Opagué/Inkouélé. Les deux écoles géocodées posent des problèmes d'appariement ou de localisation.
- **Aucune rue n'est promue à confirmed par cette passe.** Aucun point de viewport n'est stocké comme point de voie.
- **Aucune limite Q901 n'est dessinée.** Il manque toujours un plan de lotissement, une limite administrative géoréférencée ou des points d'adresses individuels suffisamment fiables.

## 4. Prochaine action recommandée
Poursuivre par l'extraction et le géoréférencement d'un plan municipal/cadastral du quartier 901, puis faire une revue terrain/photographique des adresses Opagué, Okassa, Mazingo et Oyabi. Tant que ces ancrages ne sont pas géolocalisés, les labels visibles dans le Mikalou générique doivent rester séparés du registre Q901.

## Sources / traces d'exécution
- Google Maps session A: https://agent.tinyfish.ai/runs/53df3996-d66a-4799-b544-6f59ed53479b
- Google Maps session B: https://agent.tinyfish.ai/runs/8d002f23-395c-482a-bd5f-8904bff46bcf
- Nominatim API: https://nominatim.openstreetmap.org/search?format=jsonv2
- OSM data licence: https://www.openstreetmap.org/copyright
- JO 2021 n°10: https://www.sgg.cg/JO/2021/congo-jo-2021-10.pdf
- JO 2022 n°29: https://sgg.cg/JO/2022/congo-jo-2022-29.pdf
- ADIAC 2013: https://www.adiac-congo.com/content/djiri-medecins-dafrique-encourage-les-activites-dhygiene-et-dassainissement-mikalou-madzouna
