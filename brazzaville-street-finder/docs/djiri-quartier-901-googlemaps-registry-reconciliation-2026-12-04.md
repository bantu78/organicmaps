# Djiri Q901 — réconciliation Google Maps / registre / sources documentaires (2026-12-04)

## Périmètre
Quartier 901 Mikalou-Madzouna, arrondissement 9 Djiri. Cette réconciliation porte sur les cinq labels rapportés lors de la passe Google Maps Q901, puis sur les pistes documentaires du premier audit. Elle ne valide pas la géométrie complète des voies ni les limites administratives.

## A. Réconciliation des cinq labels Google Maps

| Label Google Maps | Correspondance registre | État du registre / preuve antérieure | Décision Q901 |
|---|---|---|---|
| Rue Mbe | Aucune correspondance exacte trouvée dans les 843 identités du registre | Label visuel seulement ; aucun point GPS précis dans le rapport Google Maps Q901 | Garder comme nouveau lead cartographique non enregistré ; ne pas créer d'identité permanente avant localisation et deuxième preuve |
| Rue Ndolo | ST-BZV-0052 — Rue Ndolo | Le registre contient une adresse ARMP au 25 Rue Ndolo, Talangaï, et des labels Google Maps antérieurs au nord/Talangaï. La passe Djiri Q901 ne donne pas de coordonnées propres au label. | Ne pas créer de doublon ni réassigner à Q901. Vérifier si le tracé est continu entre Talangaï et Djiri ou s'il existe deux homonymes |
| Rue Mouali Mikalou | ST-BZV-0191 — Rue Mouali | ADIAC (13-01-2014) associe le n°4 rue Mouali à Mikalou ; label Google Maps également rapporté à Mikalou. Un avis foncier 2019 situe toutefois « Rue Mouali (quartier Mikalou II) » en 6-BZV (Talangaï). | Correspondance de nom probable, mais arrondissement/localité contestés. Garder l'identité existante candidate ; ne pas confirmer son rattachement à Q901 sans géométrie |
| Ave Marien N'Gouabi | ST-BZV-0303 — Avenue Marien Ngouabi | Déjà répertoriée ; plusieurs observations cartographiques l'ont placée dans Talangaï et Djiri. Le registre conserve ces deux ancrages locaux sans couper la route en deux. | Correspondance de nom probable ; conserver une seule identité continue jusqu'à preuve d'une homonyme distincte. Pas de confirmation de sa portion Q901 sans coordonnées |
| Boulevard du Kougao | Aucune correspondance exacte trouvée | Label visuel seul ; aucune coordonnée précise ni preuve indépendante du nom/type dans cette passe | Nouveau lead cartographique non enregistré ; vérifier orthographe, tracé et nature avant création |

**Résultat de dédoublonnage :** 3 labels correspondent à des identités déjà présentes (Rue Ndolo, Rue Mouali, Avenue Marien Ngouabi) ; 2 sont absents du registre (Rue Mbe, Boulevard du Kougao). Aucun des cinq labels n'est promu à « confirmed » et aucun nouveau record n'est ajouté à streets.csv sur cette seule base.

## B. Réconciliation des pistes documentaires Q901

| Nom | Registre | Source / force | Décision |
|---|---|---|---|
| Avenue de la Révolution | Absente | ACI 21-02-2025 associe explicitement cette avenue au quartier 901 | Lead documentaire prioritaire ; à ajouter au registre comme candidate après création/référence de la source et vérification géographique |
| Rue Inkouélé | Absente | ADIAC 02-10-2013 cite le croisement avec la deuxième avenue Mikalou II au quartier 901. Mais le Journal officiel 2008 indique « rue Inkouélé n°20, quartier Mikalou Madzouna, arrondissement n°7 Mfilou » | Conflit important d'arrondissement/localité ou homonymie. Ne pas rattacher définitivement à Q901 avant résolution |
| Deuxième avenue Mikalou II | Absente | Même source ADIAC ; expression exacte « deuxième avenue Mikalou II » | Garder la forme de la source ; déterminer si c'est un nom officiel de voie ou une description locale |
| Rue Opagué | ST-BZV-0650 | Journal officiel 2026 : 16 rue Opagué, quartier 901 Mikalou-Madzouna, arrondissement 9 Djiri | Ancrage officiel solide ; identité reste candidate car géométrie non connue |
| Rue Okassa | Absente | Journal officiel 2026 : 57 rue Okassa, quartier 901 Mikalou-Madzouna, arrondissement 9 Djiri | Lead officiel prioritaire ; à ajouter comme candidate avec son ancrage Q901 |
| Rue Oyonfoula | Absente | Journal officiel 2026 : 49 rue Oyonfoula, quartier Mikalou-Madzouma, Djiri ; Journal officiel 2015 : 49 rue Oyonfoula, Mikalou II, Djiri | Ancrage officiel répété dans le temps ; quartier précis et tracé à contrôler |
| Rue Oyabi | Absente | La Semaine Africaine 2024 : 12 rue Oyabi, quartier 901 Mikalou | Ancrage de propriété/localité explicite ; orthographe et tracé à vérifier |
| Rue Émeraude / Avenue Émeraude | ST-BZV-0610 — Rue Emeraude | ARMP : 01 rue Emeraude, Mikalou 2 ; Journal officiel 2015/2026 et article académique 2023 présentent aussi la forme « avenue Émeraude » à Mikalou-Madzouna | Ne pas créer une deuxième identité à ce stade ; conserver le conflit de type Rue/Avenue dans notes/alias jusqu'à vérification de la géométrie |
| Rue Obeli | ST-BZV-0802 — Rue Obeli | Adresse officielle : 22 rue Obeli, Mikalou II, arrondissement 6 Talangaï ; autre document personnel indexé précédemment associait Obeli à Mikalou-Madzouna | Conflit de localisation. Ne pas rattacher à Q901 ni fusionner sans preuve spatiale |

## C. Décisions sur le registre

1. **Aucune fusion automatique** des homonymes ou variantes.
2. Les trois identités existantes issues de Google Maps restent candidates : ST-BZV-0052, ST-BZV-0191 et ST-BZV-0303.
3. ST-BZV-0650 Rue Opagué et ST-BZV-0610 Rue Emeraude restent des identités candidates avec ancrages documentaires.
4. Rue Mbe et Boulevard du Kougao restent dans la liste de travail non enregistrée, car le label visuel seul ne permet pas d'établir leur localisation exacte et leur identité.
5. Les leads officiels Rue Okassa, Rue Oyonfoula et Rue Oyabi doivent être enregistrés avec source cataloguée et relationship d'adresse ; Avenue de la Révolution, Rue Inkouélé et deuxième avenue Mikalou II nécessitent une adjudication du nom/type et du conflit géographique.
6. Aucune identité n'est promue à confirmed. Aucune géométrie, coordonnée ou limite de quartier n'est inventée.

## D. Contrôles ciblés à effectuer pour fermer Q901

- Obtenir des coordonnées de labels Google Maps (et non des centres de viewport) pour Rue Mbe, Rue Ndolo, Rue Mouali, Avenue Marien Ngouabi et Boulevard du Kougao.
- Inspecter les segments routiers autour du centre de Mikalou-Madzouna pour distinguer les limites Djiri/Talangaï.
- Résoudre le conflit Rue Inkouélé (ADIAC 2013 Q901 vs Journal officiel 2008 arrondissement 7 Mfilou).
- Vérifier si Rue Mouali est un seul axe ou un homonyme entre Mikalou/Talangaï et Mikalou-Madzouna/Djiri.
- Déterminer si Rue Émeraude et Avenue Émeraude sont une même voie avec type incohérent dans les sources, ou deux voies distinctes.
- Rechercher les plans de lotissement, documents d'adressage ou listes municipales des quartiers 901 et Mikalou II.

## Conclusion
Le rapprochement a évité les doublons les plus évidents, mais il met aussi au jour des conflits administratifs importants. Q901 n'est pas encore fermé : les labels Google Maps doivent être géolocalisés et les pistes documentaires doivent être intégrées proprement au catalogue des preuves avant la mise à jour définitive du registre.

## Sources de travail
- Google Maps Q901, rapport exploratoire : `docs/google-maps-djiri-quartier-901-mikalou-madzouna-2026-12-04.md`.
- Audit documentaire Q901 : `docs/djiri-quartier-901-mikalou-madzouna-audit-2026-12-04.md`.
- ADIAC 2013, quartier 901 / Rue Inkouélé / deuxième avenue Mikalou II : https://www.adiac-congo.com/content/djiri-medecins-dafrique-encourage-les-activites-dhygiene-et-dassainissement-mikalou-madzouna
- Journal officiel 2008, rue Inkouélé n°20, Mikalou-Madzouna, arrondissement 7 Mfilou : https://archive.gazettes.africa/archive/cg/2008/cg-journal-officiel-dated-2008-03-13-no-11.pdf
- Journal officiel 2026 n°15, rue Oyonfoula : https://sgg.cg/JO/2026/congo-jo-2026-15-3.pdf
- Journal officiel 2026 n°26, rue Opagué : https://sgg.cg/JO/2026/congo-jo-2026-26.pdf
- Journal officiel 2026 n°40, rue Okassa : https://www.journaldebrazza.com/wp-content/uploads/2026/11/congo-jo-2026-40.pdf
- La Semaine Africaine 2024, rue Oyabi : https://lasemaineafricaine.info/wp-content/uploads/2024/03/4218.pdf
- ARMP, répertoire officiel, rue Émeraude : https://armp.cg/services-companies.php?lang=fr
- Avis foncier 2019, Rue Mouali, quartier Mikalou II, 6-BZV : https://lasemaineafricaine.info/wp-content/uploads/2020/09/3942.pdf#page=4
- ACI 2025, avenue de la Révolution Q901 : https://www.aci.cg/brazza-assainissement-appel-aux-populations-a-participer-a-la-salubrite-dans-leurs-quartiers/


## E. Vérification Google Maps ciblée complémentaire (zoom 16–19)

Une deuxième session ciblée a cherché les labels au voisinage du secteur Mikalou. Google Maps ne montre pas « Mikalou-Madzouna » comme label distinct : il affiche « Mikalou », « Talangaï » et « Djiri ». La description du lieu Mikalou indique une position à cheval entre les arrondissements 6 et 9. Cela confirme que le nom Mikalou seul n'est pas une preuve suffisante d'appartenance au quartier administratif 901.

### Labels visibles sur les tuiles selon la session
- Rue Ndolo : label visible.
- Rue Mouali : label visible.
- Avenue Marien Ngouabi : label visible.
- Rue Assoko : label visible (autre label observé pendant la session).
- Rue Mbe : le résultat d'automatisation affirme un label visible, mais la recherche associée renvoie aussi un fast-food « rue mbe ». Il faut donc une capture/coordonnée du label de tuile avant de retenir ce nom comme identité routière.
- Boulevard du Kougao, Avenue de la Révolution, Rue Opagué, Rue Okassa, Rue Oyonfoula, Rue Oyabi et Rue Emeraude : non localisés sur les tuiles de cette zone pendant cette session. Cette absence ne réfute pas les adresses officielles ou les sources documentaires.

### Précaution sur les coordonnées
Le résultat automatique a fourni des valeurs présentées comme « coordonnées approximatives (centre carte au moment de la vérification) », dont plusieurs identiques. Elles ne sont donc **pas des coordonnées individuelles des labels**. En outre, la latitude a été restituée sans signe négatif alors que Brazzaville se trouve au sud de l'équateur. Ces valeurs sont rejetées comme coordonnées de rues et ne doivent pas être utilisées dans le registre.

### Rue Assoko
Le label Rue Assoko est apparu directement sur les tuiles, mais l'identité existante ST-BZV-0043 est déjà liée à des adresses et labels de Talangaï. Sans point GPS du label et géométrie, ne pas déplacer ST-BZV-0043 vers Q901 ni créer une homonyme.

### Résultat révisé
La session ciblée confirme la présence visuelle de plusieurs noms dans le secteur cartographique large de Mikalou, mais **ne prouve pas leur appartenance au quartier 901**. Elle renforce l'importance du contrôle de la limite Djiri/Talangaï. Aucune coordonnée de rue n'est ajoutée et aucune identité n'est promue.
