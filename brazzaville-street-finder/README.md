# Brazzaville Street Finder

Outil de recherche et de validation des noms de rues de Brazzaville à partir des segments routiers déjà cartographiés. Le projet est isolé du code Android d'Organic Maps.

## Objectif

- Télécharger les segments routiers existants d'OpenStreetMap pour Brazzaville.
- Conserver les identifiants OSM, géométries et tags d'origine.
- Produire GeoJSON et CSV pour examiner les rues nommées et non nommées.
- Préparer un registre de preuves pour les noms proposés (sans attribution automatique non vérifiée).

## Limite administrative vérifiée

La collecte utilise la relation OpenStreetMap **16370691 — Brazzaville (commune)**,
taguée `boundary=administrative` et `admin_level=5`. Cette relation a été
identifiée par une requête Overpass sur les relations administratives nommées
Brazzaville, puis testée directement avec `map_to_area` : la requête
`way["highway"](area.city); out count;` a retourné **15 657 ways** lors du
contrôle du 2 décembre 2026. Ce nombre est un instantané et peut évoluer.

La relation 3947308 correspond à **Brazzaville (département)**, niveau 4 ;
elle n'est pas utilisée pour délimiter la collecte communale. Le collecteur
sélectionne la relation communale par son identifiant OSM stable, plutôt que
de supposer un `admin_level` à partir du seul nom.

## Démarrage dans Codespaces

```bash
cd /workspaces/organicmaps/brazzaville-street-finder
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m src.collect_sources --city brazzaville
```

Chaque collecte crée un dossier indépendant `data/collection_runs/<horodatage UTC>/`.
Les collectes précédentes et les jeux de référence ne sont pas remplacés. Pour choisir
un emplacement vide précis, utilisez `--output-dir chemin/vers/dossier`.

```bash
python -m src.collect_sources --city brazzaville
```

Le collecteur utilise Overpass API et nécessite une connexion Internet. Il ne modifie aucune donnée OSM ni Organic Maps.

Après la collecte, contrôlez le registre de preuves et lancez les tests :

```bash
python -m src.validate_claims
python -m unittest discover -s tests -v
```

## Collecteur Overture (facultatif)

Le collecteur Overture est indépendant d'Overpass et ne modifie jamais les fichiers OSM :

```bash
# Installer uv une seule fois si uvx n'est pas disponible
python -m pip install uv

# Extraire les segments Transportation dans l'emprise par défaut
python -m src.collect_overture

# Ou définir explicitement une bbox (ouest,sud,est,nord)
python -m src.collect_overture --bbox "15.10,-4.40,15.45,-4.10"
```

Le client officiel Overture est exécuté via `uvx` et sélectionne la dernière release publiée dans le catalogue STAC. L'emprise par défaut est une enveloppe de recherche conservatrice autour de Brazzaville, **pas** une limite administrative officielle ; elle peut inclure des zones voisines et doit être vérifiée aux marges.

Sorties dans `data/overture_runs/<horodatage>/` :
- `roads/overture_segments_raw.geojson` : réponse GeoJSON brute conservée.
- `roads/overture_segments.geojson` et `roads/overture_segments.csv` : export des segments, identifiants GERS, noms et attributs.
- `overture_named_segments_review.csv` : segments portant au moins un nom candidat.
- `roads/source_metadata.json` : bbox, commande, date et limites de provenance.

Les champs `sources[]` Overture sont conservés. Overture intègre notamment des données OpenStreetMap : une correspondance OSM/Overture n'est donc pas une double confirmation indépendante. Ce collecteur ne réalise aucun rapprochement automatique et ne fusionne aucun nom ou tracé.

Dépendance : installer `uv` (qui fournit `uvx`). Aucune dépendance Overture n'est ajoutée aux dépendances obligatoires du collecteur OSM. Les tests utilisent des GeoJSON de fixture et n'appellent pas Internet.

## Sorties

Dans chaque dossier de collecte :
- `roads/brazzaville_roads.geojson` : segments routiers existants.
- `roads/brazzaville_roads.csv` : attributs et identifiants.
- `roads/source_metadata.json` : provenance et statistiques.
- `results/unnamed_roads.csv` : segments sans nom.
- `evidence/claims_template.csv` : registre vide des preuves à compléter.

## Validation des noms

Chaque proposition doit pointer vers un identifiant de segment OSM existant. Le statut `accepted` exige une preuve traçable, son titre et une description de localisation. Le validateur contrôle la structure et la cohérence des références ; il ne certifie pas l'authenticité de la preuve et ne modifie jamais les noms de la carte.

## Règle de validation

Un nom n'est proposé pour un segment que si une preuve relie le nom à sa position : document officiel, plan de ville géoréférencé, panneau photographié géolocalisé ou source cartographique traçable. La proximité seule n'est pas une preuve suffisante. Toute correction doit être validée humainement.

## Règle de décision — existence d'une rue et rattachement au quartier

**Dès qu'une source officielle primaire (Journal officiel, acte ou arrêté administratif,
document cadastral ou document public authentifié) nomme une rue à une adresse située
dans un secteur donné, l'existence de cette rue est considérée comme confirmée.**
Il n'est pas nécessaire d'attendre une deuxième source pour enregistrer son identité.
La source, l'adresse exacte et sa portée sont consignées dans le registre.

Cette confirmation porte sur l'existence du nom de rue à l'adresse attestée. Elle ne
prouve pas automatiquement :
- le tracé complet, les extrémités ou la géométrie de la rue ;
- que toutes les occurrences du même nom désignent le même axe (homonymes possibles) ;
- l'appartenance au quartier Q901 si le document ne nomme pas explicitement Q901
  ou si une vérification géographique fiable ne permet pas de rattacher l'adresse à
  ses limites.

**Conséquence opérationnelle :** une rue confirmée officiellement est inscrite comme
identité confirmée dans le registre général, même si son rattachement à Q901 reste
« à vérifier ». Les statuts d'existence et de localisation doivent être suivis séparément.
Une annonce légale ou une source secondaire utile à la découverte reste une candidate
documentaire tant qu'elle ne constitue pas elle-même une source officielle primaire.

## Modèle des rues traversant plusieurs quartiers

Une rue conserve une identité unique même lorsqu'elle traverse plusieurs quartiers ou arrondissements. Le quartier décrit une adresse ou une portion locale ; il ne sert pas à créer une nouvelle identité de rue. La rue est ensuite reliée à plusieurs tronçons, et chaque tronçon ne sera associé à un way OSM qu'après vérification de sa géométrie.

Le registre normalisé est dans `data/registry/` :
- `streets.csv` : identité unique de chaque rue.
- `street_segments.csv` : tronçons et éventuels identifiants OSM vérifiés.
- `street_localities.csv` : relation plusieurs-à-plusieurs entre rues et quartiers.
- `street_evidence.csv` : provenance des témoignages et autres preuves.

Les premiers exemples enregistrés au statut `reported` sont :
- Rue Bomitaba : Moungali et Poto-Poto 2 ; repère rapporté au 03 rue Bomitaba, croisement avenue Maya-Maya.
- Rue Lénine : Moungali, Poto-Poto 2 et Ouenze.

Ces déclarations sont consignées comme témoignages locaux directs, pas comme confirmations cartographiques indépendantes. Aucun segment OSM ni aucune coordonnée ne leur sont attribués automatiquement. Voir [le modèle détaillé](docs/street-data-model.md).

Valider le registre :

```bash
python -m src.validate_street_registry
```

Le validateur contrôle les identifiants et les références entre tables. Les tests vérifient notamment qu'une rue peut être associée à plusieurs quartiers et qu'une référence inconnue est rejetée.

### Nouvelles recherches Firecrawl — 3 décembre 2026

La recherche Firecrawl a ajouté des preuves documentaires et des pistes cartographiques :

- **Rue Bomitaba / Poto-Poto** : le Journal officiel 2022, page imprimée 1141, indique le transfert de l'Imprimerie GASSIA au « rue Bomitaba n° 2 » dans le contexte de l'arrondissement 3, Poto-Poto. Cela confirme une adresse Bomitaba dans l'arrondissement de Poto-Poto, sans prouver à lui seul le quartier précis Poto-Poto 2 ni les limites de la rue.
- **Rue Lénine / Moungali et Ouenzé** : le répertoire des entreprises certifiées de l'ARMP donne 37 bis Rue Lénine à Moungali (SOCIETE BAMBI SERVICES SARLU, RC 0094/2025), et 187/191 Rue Lénine à Ouenzé (SOCIETE TINDA MULTI SERVIVES, RC 0109/2025, et SOCIETE LA NOBLESSE DIVINE). Ces adresses corroborent l'usage du même nom de rue dans les deux secteurs, mais ne décrivent pas le tracé continu.
- **Contexte routier près de Novatrice** : une recherche Overpass via Firecrawl a retourné 26 ways portant le tag `highway` dans un rayon de 250 m autour de l'épingle d'établissement MapsScraper (-4.2641967, 15.2752903). Les ways nommés comprennent Rue Mbochi, Rue Kouyous, Rue Bateke, Rue Zande, Rue Makoko et Rue de Maya-Maya ; plusieurs ways résidentiels/de service sont sans nom. La réponse fournit des centres de ways, pas leurs géométries complètes ni la façade exacte du commerce : elle ne permet donc pas d'identifier Rue Bomitaba à cet endroit.
- **VectorMapShop** liste 124 noms de rues dans une fenêtre cartographique de 4 × 4 km, dont Rue Lénine et Rue de Maya-Maya. Le site déclare utiliser Overture Maps et OpenStreetMap : ce n'est donc pas une corroboration indépendante de ces bases.
- **OpenAlfa** fournit un index alphabétique des rues de Brazzaville, utile pour générer des candidats, mais sans provenance officielle indépendante établie.
- **EzaLocal** n'a pas fourni d'entrée textuelle exploitable pour Bomitaba ou Lénine lors de la consultation.

La correction locale de l'utilisateur demeure distincte : Novatrice Assurances est indiquée au 03 rue Bomitaba, croisement avenue Maya-Maya, Moungali. La source de presse de 2016 citée ailleurs dans ce README documente un autre repère Bomitaba au croisement de l'avenue de la Paix. Ces deux repères ne doivent pas être confondus : ils peuvent correspondre à des points différents de la même rue, mais la géométrie intermédiaire reste à confirmer.

Les nouvelles sources sont inscrites dans `data/evidence/source_catalog.csv`; les affirmations et associations territoriales sont dans `data/registry/street_evidence.csv` et `data/registry/street_localities.csv`. Aucune source secondaire ou adresse seule ne déclenche un renommage OSM automatique.

### Recherche avec Firecrawl et MapsScraper — 3 décembre 2026

Les outils connectés ont permis d'ajouter les constats suivants :

- **Rue Bomitaba / arrondissement de Poto-Poto** : le Journal officiel 2022, page imprimée 1141, indique le transfert de l'Imprimerie GASSIA au « rue Bomitaba n° 2 » dans le contexte de l'arrondissement 3, Poto-Poto. Cela confirme une adresse Bomitaba dans l'arrondissement de Poto-Poto, mais pas à lui seul le quartier précis Poto-Poto 2 ni les extrémités de la rue.
- **Rue Lénine / Moungali et Ouenzé** : le répertoire des entreprises certifiées de l'ARMP donne 37 bis Rue Lénine à Moungali (SOCIETE BAMBI SERVICES SARLU, RC 0094/2025), et 187/191 Rue Lénine à Ouenzé (SOCIETE TINDA MULTI SERVIVES, RC 0109/2025, et SOCIETE LA NOBLESSE DIVINE). Ces adresses corroborent le même nom dans les deux secteurs, sans décrire le tracé continu.
- **Novatrice Congo Assurances** : la recherche MapsScraper/Google Maps a trouvé une fiche d'établissement avec l'adresse affichée « 03 Rue de Maya-Maya, Brazzaville » et un point cartographique à -4.2641967, 15.2752903. Cette fiche ne mentionne pas Rue Bomitaba et ne confirme donc pas l'adresse locale donnée par l'utilisateur (« 03 rue Bomitaba, croisement avenue Maya-Maya »). Les deux informations sont conservées comme contradictoires ; le point d'établissement n'est pas un axe de rue et ne doit pas servir à attribuer un way OSM.
- **VectorMapShop** liste 124 noms de rues dans une fenêtre de 4 × 4 km, dont Rue Lénine et Rue de Maya-Maya. Le site déclare utiliser Overture Maps et OpenStreetMap : ce n'est pas une corroboration indépendante de ces bases.
- **OpenAlfa** fournit un index alphabétique des rues de Brazzaville, utile pour générer des candidats, mais sans provenance officielle indépendante établie.
- **EzaLocal** n'a pas fourni d'entrée textuelle exploitable pour Bomitaba ou Lénine lors de la consultation.

La source de presse de 2016 citée plus haut documente un autre repère Bomitaba au croisement de l'avenue de la Paix ; le repère Novatrice communiqué par l'utilisateur concerne l'avenue Maya-Maya. Ces points peuvent être différents le long de la même rue, mais la continuité et les segments intermédiaires restent à vérifier.

Les sources et leurs limites sont dans `data/evidence/source_catalog.csv`; les affirmations sont dans `data/registry/street_evidence.csv`. Aucune fiche d'entreprise, épingle cartographique ou source secondaire ne déclenche un renommage OSM automatique.

### Collecte automatique et inventaire de recherche — 3 décembre 2026

La collecte CI exécutée sur la commune OSM (relation 16370691) a produit un instantané distinct dans `data/collection_runs/ci-47088458268` :

- 15 657 ways routiers extraits ;
- 1 121 segments avec un nom OSM ;
- 14 536 segments sans nom OSM (92,84 %) ;
- 0 identifiant OSM dupliqué, 0 géométrie invalide, 0 coordonnée invalide, 0 avertissement d'audit.

L'inventaire `results/unnamed_roads_research_queue.csv` contient exactement 14 536 lignes à examiner. Il ajoute un repère spatial vers le way nommé le plus proche lorsqu'il se trouve dans le rayon défini ; ce repère ne transfère jamais le nom au segment sans nom. 7 811 lignes n'ont aucun repère nommé à moins de 500 m. Les ways restent des segments OSM, pas 14 536 rues distinctes.

#### Nouvelles pistes issues du répertoire ARMP

Les extraits indexés du répertoire officiel de l'ARMP fournissent des adresses d'entreprises certifiées et des noms de rues candidats dans plusieurs quartiers. Exemples particulièrement utiles :
- Rue Lénine : 37 bis à Moungali et 187 BIS / 191 à Ouenzé ;
- Rue Mbochis : 25 à Poto-Poto et 153 à Ouenzé ;
- Rue de Reims : 2 à Poto-Poto et 129 au Centre-ville ;
- Rue Franceville : une adresse à Moungali et une autre entrée à Brazzaville ;
- Rue Mayama : 112 à Moungali ;
- Rue Paul Kamba : 03 à Poto-Poto ;
- Rue Mbochis, Rue Djambala, Rue Saint Anne, Rue Mbetis et d'autres noms figurent également dans le répertoire.

Ces mentions sont des **ancrages d'adresses**. Elles ne prouvent pas automatiquement que la rue traverse toutes les zones intermédiaires ni que les numéros sont géolocalisés correctement. Les variantes orthographiques (ex. Lénine/LENINE, Lindzolo/Linzolo) restent à réconcilier à partir des fiches exactes. Les noms ajoutés à `streets.csv` ont le statut `candidate`, et les relations territoriales sont `address_anchor_in`, pas `traverses`.

Le répertoire est consultable sur [le site officiel ARMP](https://armp.cg/services-companies.php?lang=fr). Les résultats indexés sont partiels et dynamiques : il faudra extraire les fiches une par une et éviter de considérer cette première liste comme exhaustive.

## Sources et limites

OSM est une source de géométrie et de tags, pas une autorité garantissant les noms officiels. Les données Overture, Microsoft et les documents locaux pourront être ajoutés comme sources complémentaires dans les prochaines étapes. Respecter les licences et attribuer les sources.

### Base de découverte prioritaire : Google Maps

Google Maps devient la **carte de référence pour découvrir visuellement les noms affichés**, car sa couverture apparente des rues de Brazzaville est plus large que les listes d'adresses commerciales que nous avons collectées. Cela ne signifie pas que Google Maps est une autorité sur les noms officiels ni que toutes les rues y sont visibles à chaque niveau de zoom.

Procédure de relevé, quartier par quartier et arrondissement par arrondissement :
1. Parcourir toute la commune par zones contiguës, avec des niveaux de zoom comparables afin de ne pas oublier les secteurs périphériques.
2. Relever manuellement chaque libellé routier visible, en conservant exactement l'orthographe affichée et le type (rue, avenue, boulevard, etc.).
3. Consigner la date d'observation, le lien ou la vue de carte, le niveau de zoom et le quartier uniquement lorsqu'il est identifiable sans extrapolation.
4. Dédupliquer les variantes sans fusionner automatiquement les noms proches ; une voie qui traverse plusieurs quartiers reste une seule identité de rue avec plusieurs relations territoriales.
5. Chercher ensuite des corroborations indépendantes dans les documents administratifs, les annuaires, les adresses d'institutions et les témoignages locaux. Les adresses de commerces restent des points d'ancrage, pas des tracés de rue.

Le suivi de couverture par arrondissement est conservé dans `data/registry/google_maps_coverage.csv`. Au 3 décembre 2026, Moungali est `partially_reviewed` : une seule vue à zoom 16 a permis de relever 16 libellés routiers, dont Rue Bomitaba et Avenue Maya-Maya. Cette observation ne couvre pas tout l'arrondissement. Les huit autres arrondissements restent `not_started`. La grille et le protocole de collecte à faible coût sont décrits dans [la stratégie de collecte](docs/collection-strategy.md). La liste administrative est référencée à partir de la [Mairie de Brazzaville](https://mairiedebrazzaville.cg/mairies-darrondissement/) et corroborée par le [rapport VLR 2023 des Nations unies](https://congo.un.org/sites/default/files/2024-11/RAPPORT%20VLR%20BZV-2023.pdf).

Le relevé Google Maps est une **méthode de découverte visuelle**, pas une extraction massive de données propriétaires. Ne pas copier ni republier les géométries Google ; utiliser des géométries ouvertes ou dûment autorisées pour le tracé et conserver la provenance de chaque nom. Une étiquette, un résultat de recherche ou l'absence d'une étiquette ne suffit pas à prouver ou réfuter l'existence, le nom officiel ou l'étendue d'une rue.

Le projet communautaire [Nommez les rues de Brazza](https://draner53480.wixsite.com/rues-de-brazzaville) décrit une méthode complémentaire : annoter les noms ainsi que les points de début et de fin sur un fond Google Maps, Google Earth ou IGN. Les pages inspectées ne fournissent pas encore de liste de rues exploitable ; le forum était indisponible lors du contrôle du 3 décembre 2026.

### Hiérarchie des preuves pour les noms actuels

Google Maps sert en premier à **repérer les noms candidats visibles**. Pour confirmer l'usage actuel et l'orthographe, privilégier les documents administratifs récents, le Journal officiel, les adresses d'institutions publiques et les observations terrain géolocalisées. L'Atlas ORSTOM de 1984 reste une source historique secondaire. Une étiquette Google Maps ne suffit pas à elle seule à prouver toute la géométrie d'une rue.

Premières confirmations documentaires indépendantes :
- **Rue Yaoundé, Poto-Poto** : avis public de l'ACSI indiquant 127 rue Yaoundé, quartier Poto-Poto (2023), et document administratif indiquant 36 rue Yaoundé, Poto-Poto (2017).
- **Rue Mongo, Poto-Poto** : Journal officiel 2025 et 2024 situant le 1 rue Mongo en face de la grotte mariale de Sainte-Anne, avenue Orsy, Poto-Poto.
- Les Dépêches de Brazzaville (2024) mentionne également les rues des Mongos, Yahoundé et Paul-Kamba dans sa description de Poto-Poto.

Ces sources confirment l'existence et l'usage des noms/adresses, mais l'association aux way OSM doit encore être faite par localisation précise. Voir `data/evidence/source_catalog.csv` et `data/evidence/atlas_historical_candidates.csv`.

### Première source toponymique historique : Atlas de Brazzaville

Le répertoire de l'Atlas de Brazzaville de Roland Devauges (ORSTOM, édition 1984) contient un répertoire alphabétique des voies et lieux-dits, des noms actuels et anciens tels qu'identifiés à l'époque, ainsi que des repères cartographiques. Le texte précise que certaines appellations proviennent d'enquêtes directes et peuvent ne pas figurer au cadastre. Il avertit aussi que des noms peuvent être incertains, rapidement périmés ou attribués de façon ambiguë. Cette source est donc une piste historique à confronter aux géométries et aux preuves contemporaines, jamais une autorisation de renommer automatiquement une voie.

- Document : [Atlas de Brazzaville — Roland Devauges, ORSTOM (1984)](https://horizon.documentation.ird.fr/exl-doc/pleins_textes/pleins_textes_6/Tra_d_cm/22053.pdf)
- Schéma directeur d'urbanisme : [Brazzaville — SDU 2016](https://www.unicongo.cg/wp-content/uploads/2024/10/Schemas-Directeurs-dUrbanisme-de-Brazzaville.pdf)
- Les références, dates, usages et limites des sources sont consignés dans `data/evidence/source_catalog.csv`.
- Exemple de piste : le répertoire historique mentionne « Paul Kamba r. » ; sa position actuelle doit encore être vérifiée avant toute association à un segment OSM.


## Audit automatique d'une collecte

Après une collecte, le contrôle en lecture seule peut être lancé avec :

```bash
python -m src.audit_collection --input-dir data/collection_runs/<nom-de-la-collecte>
```

Le rapport `audit_report.md` et son équivalent JSON sont écrits dans le dossier
de cette collecte. L'audit vérifie les fichiers attendus, la cohérence des
comptages GeoJSON/CSV/métadonnées, les identifiants OSM dupliqués, les
géométries, les coordonnées, les classes `highway` et les voies sans nom.
Il ne modifie pas les données sources et ne prétend pas mesurer l'exhaustivité
physique de toutes les rues de la commune.

Le workflow GitHub Actions exécute aussi cet audit après une collecte
déclenchée manuellement ou par un commit contenant `[collect-roads]`.
Le rapport est conservé dans l'artefact de la collecte.

## Exhaustivité de la collecte des voies

La requête utilise `way["highway"](area.city)` sans filtrer les valeurs
de `highway`. Elle conserve donc toutes les classes de voies renvoyées par
OpenStreetMap dans la limite communale, et pas uniquement `residential` ou
les voies portant un nom. Les voies sans nom restent dans le jeu de données.

Les colonnes de nom conservent séparément `name`, `name:fr`,
`official_name`, `alt_name`, `loc_name` et `old_name`. Le fichier
`source_metadata.json` fournit aussi le décompte par classe `highway`.
Cela mesure la couverture des données OSM ; cela ne prouve pas que chaque
voie physique de Brazzaville existe déjà dans OSM.

### Contrôle anti-faux positifs — Rue Bomitaba

Les recherches Google Maps de décembre 2026 ont révélé que les épingles de lieux ne doivent pas être traitées comme des centres de rue : l'épingle Ets KOITA est proche du way OSM 50491998, mais Google Maps affiche « Ave de la Paix » comme étiquette routière la plus proche. L'épingle Family's Center initialement utilisée n'a pas été reproduite par une recherche ultérieure et est retirée de la comparaison ; le way 129265807 n'est donc plus un candidat Bomitaba. Une source de presse datée du 18 octobre 2016 situe explicitement Rue Bomitaba à l'intersection avec Avenue de la Paix, à Moungali. Le way 50491998 croise l'Avenue de la Paix dans OSM à proximité et devient un candidat sérieux, sans être encore confirmé. La date 2016 est celle de l'article ; le chemin de fichier PDF contient « 2024 » uniquement dans son URL d'hébergement. Aucun renommage automatique n'est autorisé avant vérification de l'alignement exact.


### Collecte automatisée et audit — exécution GitHub Actions 47088458268

La collecte distante du 3 décembre 2026 a terminé avec succès. L'artefact `brazzaville-street-finder-audit-47088458268` contient les données complètes, l'audit et la file de recherche.

Résultats vérifiés dans `audit_report.json` :
- 15 657 ways OSM dans la relation communale 16370691.
- 1 121 segments nommés et 14 536 segments sans nom OSM (92,84 %).
- 15 657 identifiants OSM uniques ; aucun doublon d'identifiant.
- 0 géométrie invalide, 0 coordonnée invalide, 0 géométrie exacte dupliquée.
- Aucune erreur ni aucun avertissement d'audit ; statut `PASS`.
- Compilation Python et 27 tests unitaires réussis.

La file `results/unnamed_roads_research_queue.csv` contient 14 536 lignes, une par way sans nom. Elle ajoute longueur, coordonnées début/milieu/fin et nom de voie nommée la plus proche (indice spatial uniquement). Ce nombre désigne des segments OSM, pas 14 536 rues distinctes. Les voies résidentielles représentent 12 294 segments sans nom dans cette extraction.

### Extraction ARMP : nouveaux candidats de noms

Firecrawl a extrait un grand nombre d'adresses du répertoire officiel des entreprises certifiées ARMP. Un premier sous-ensemble de 51 enregistrements est structuré dans `data/evidence/armp_street_candidates.csv`, avec le nom d'entreprise, l'adresse brute, le nom de rue tel qu'écrit et la localité indiquée. Les candidats couvrent notamment Moungali, Poto-Poto, Ouenzé, Bacongo, Talangaï, Makélékélé, Djiri et Plateau des 15 ans.

Quelques pistes qui méritent un rapprochement indépendant :
- **Moungali** : Rue Mayama, Rue Moundzombo, Rue Mboko, Rue Sibiti, Rue Djambala, Rue Lobi, Rue Mossaka.
- **Poto-Poto** : Rue Likouala, Rue Dahomey, Rue Compagnons de Brazza, Rue Paul Kamba, Rue Mbochis, Rue des Martyrs, Rue de Reims, Rue Haoussa.
- **Ouenzé** : Rue Mbochi, Rue Bordeaux, Rue Ewo, Rue Campement, Rue Sainte-Anne.
- **Autres secteurs** : Rue Joly (Bacongo), Rue Ampère (Bacongo), Rue Okoyo (Talangaï), Rue Boupanda (Makélékélé), Rue Ossobe (Djiri).

Ce sont des noms candidats et des adresses commerciales, pas une validation définitive de leur tracé. Les répétitions dans le même répertoire ne sont pas des sources indépendantes. Les variantes telles que « Rue Mbochi » et « Rue Mbochis », ou « Rue Lobi » et « Rue Loby », restent distinctes tant qu'elles ne sont pas résolues. Une adresse qui ne précise pas de quartier doit rester sans localité inférée.

Artefact de la collecte : [résultats et rapports GitHub Actions](https://github.com/bantu78/organicmaps/actions/runs/47088458268).



<!-- Automated CI collection trigger: [collect-roads] -->

## État de l'inventaire — 3 décembre 2026

Le registre normalisé contient actuellement **638 entrées** : 2 au statut `reported` et 636 au statut `candidate`. Ce total n'est pas un décompte de rues officiellement confirmées. Les identités candidates doivent encore être examinées, rapprochées des géométries et corroborées.

### Sources intégrées
- **OpenAlfa** : 488 noms uniques extraits ; 444 libellés à préfixe routier explicite ont été examinés. Après comparaison normalisée, 320 nouveaux candidats ont été ajoutés. OpenAlfa est vraisemblablement dérivé d'OSM et ne constitue pas une corroboration indépendante.
- **Go2Congo** : 148 fiches d'entreprises extraites sur six pages de la catégorie Brazzaville ; 100 comportaient une adresse de type routier. 14 nouveaux candidats propres ont été intégrés après contrôle ; les formes ambiguës restent dans une file de revue.
- **ARMP** : un premier lot de 52 lignes a fourni 2 noms supplémentaires et 37 liens d'adresse. L'extraction complète du répertoire BTP officiel a ensuite livré 256 adresses, 174 mentions avec localité de Brazzaville et 138 noms distincts ; 15 nouveaux candidats propres et 36 liens d'adresse ont été intégrés. 94 adresses sont tronquées ; les mentions d'autres villes ou de portée géographique incertaine restent en revue.
- **Journal officiel / SGG** : 27 documents officiels de 2023 et 2025 ont apporté des adresses pour Rue Malafou, Rue des Amateurs, Rue Moukoukoulou, Rue Mbochis, Rue Mbochi, Rue Mbiémo, Rue Yaoundé, Rue Jack Mayassi, Rue Komo, Rue Olou, Rue Sergent Malamine et Avenue Sébastien Mafouta. Dix-sept candidats ont été ajoutés ; les adresses officielles servent d'ancrages, pas de géométries.
- **Google Maps** : 134 observations de libellés routiers dans des fenêtres visuelles échantillonnées sur les 9 arrondissements. Les observations se recoupent parfois entre secteurs et ne représentent pas 134 rues uniques.

### Couverture Google Maps par arrondissement

| Arrondissement | Libellés observés | Couverture |
| --- | ---: | --- |
| Makélékélé | 27 | Partielle |
| Bacongo | 36 | Partielle |
| Poto-Poto | 22 | Partielle |
| Moungali | 17 | Partielle |
| Ouenzé | 13 | Partielle |
| Talangaï | 4 | Partielle |
| Mfilou | 35 | Partielle |
| Madibou | 12 | Partielle |
| Djiri | 6 | Partielle |

Les zones non étiquetées ou non parcourues sur Google Maps restent inconnues. Une rue affichée dans un viewport n'est qu'un candidat cartographique ; elle ne prouve ni l'officialité, ni l'étendue du tracé, ni la limite exacte de l'arrondissement. Les noms tronqués et variantes d'orthographe restent en revue.

### Fichiers de revue ajoutés
- `data/evidence/openalfa_candidate_discovery.csv` et `docs/openalfa-index-ingestion.md`
- `data/evidence/go2congo_brazzaville_address_records.csv` et `data/evidence/go2congo_street_mention_review.csv`
- `data/evidence/google_maps_arrondissement_label_review.csv`
- `data/evidence/google_maps_arrondissement_batch2_review.csv`
- `data/evidence/google_maps_bacongo_talangai_review.csv`
- `data/evidence/google_maps_mfilou_review.csv`
- `data/evidence/google_maps_moungali_pass2_review.csv`
- `data/evidence/google_maps_potopoto_pass2_review.csv`
- `data/evidence/google_maps_ouenze_pass2_review.csv`
- `data/evidence/google_maps_q901_anchor_recheck_2026-12-05.csv` et `docs/google-maps-osm-q901-anchor-recheck-2026-12-05.md`
- `data/evidence/ministry_official_address_review.csv`
- `data/evidence/vectormapshop_street_index_review.csv`
- `data/evidence/sgg_official_address_review.csv`
- `data/evidence/sgg_official_address_review_batch2.csv`
- `data/evidence/sgg_official_address_review_batch3.csv`
- `data/evidence/sgg_official_address_review_batch4.csv`

Les contrôles de cohérence du registre ont été exécutés : identifiants de rues et de preuves uniques, aucune référence locale orpheline, et nombre de colonnes cohérent dans les quatre tables principales. Les contrôles CI des lots déjà terminés sont à suivre dans GitHub Actions ; les données ne doivent être considérées comme validées qu'après réussite du workflow correspondant.

- **VectorMapShop** : 124 libellés dans une fenêtre de 4 × 4 km centrée près de Rue Bangala ; 120 noms à préfixe routier, tous déjà présents dans le registre, et 4 ronds-points exclus. La page attribue explicitement les données à Overture Maps et OpenStreetMap : ce contrôle ne constitue donc pas une corroboration indépendante. Revue : `data/evidence/vectormapshop_street_index_review.csv`.

## Couche StreetFinder validée — Poto-Poto

Le fichier `data/map/poto_poto_streetfinder_validated.geojson` est la couche indépendante destinée au rendu StreetFinder. Il ne modifie aucune donnée OpenStreetMap. Le fichier est initialement vide tant qu'aucun tronçon n'a passé la revue humaine.

Pour ajouter un tronçon à cette couche, renseigner `data/registry/street_segments.csv` avec :
- `geometry_status=validated` et `review_status=accepted` ;
- `geometry_source` et `geometry_evidence_id` (référence existante dans le registre de preuves ou le catalogue des sources) ;
- `geometry_reviewed_by` et `geometry_reviewed_on` ;
- un `osm_way_id` correspondant à une géométrie source LineString ou MultiLineString.

La rue doit également avoir `identity_status=confirmed` et une relation territoriale Poto-Poto explicitement corroborée (`traverses` ou `borders`). Une simple adresse-ancre ne suffit pas à attribuer tout un tracé à Poto-Poto.

Générer la couche à partir d'un export GeoJSON routier OSM conservant les identifiants de ways :

```bash
python -m src.build_streetfinder_layer \
  --source-geojson data/collection_runs/<run>/roads/brazzaville_roads.geojson \
  --output data/map/poto_poto_streetfinder_validated.geojson
```

Le générateur n'importe jamais les géométries de revue et ne promeut aucun candidat automatiquement. Les segments incomplets sont exclus et comptabilisés. Un résultat vide est valide et signifie qu'aucun tracé ne satisfait encore toutes les conditions de publication.

### Importer les tronçons candidats des 104 rues

Après la construction de `poto_poto_104_map_review.csv`, le workflow produit désormais trois fichiers de travail :
- `street_segments_candidate_import.csv` : une ligne par identifiant de way OSM rattaché à un `street_id` du registre maître ;
- `street_segments_identity_unresolved.csv` : les ways dont l'entrée d'inventaire n'a pas encore de `street_id` maître ;
- `street_segments_candidate_import_summary.json` : les totaux de l'import.

Ces fichiers restent des files de revue. L'importeur ne remplit pas automatiquement le registre de publication `street_segments.csv`, ne valide aucun tracé et ne transforme pas l'intersection avec la relation OSM 16357198 en preuve d'appartenance à Poto-Poto. Les 4 tronçons sans identité maître sont isolés au lieu de recevoir un identifiant inventé.

## Points du registre cadastral Poto-Poto — couche de carte

Le fichier `data/map/poto_poto_registry_points.geojson` expose les coordonnées du document `Registre Cadastral Poto-Poto Brazzaville.pdf` sous forme de **marqueurs ponctuels nommés** :

- 107 lignes du tableau numéroté (les points multiples des numéros 014, 058 et 066 sont conservés séparément) ;
- 1 entrée complémentaire : Avenue Miadeka ;
- coordonnées WGS84 dans l'ordre GeoJSON `[longitude, latitude]` ;
- chaque point porte un identifiant stable `record_id`, le numéro du registre, le nom et la provenance.

Cette couche ponctuelle est indépendante de `poto_poto_streets.geojson`, qui reste réservée aux géométries linéaires validées. Elle n'effectue aucun tracé de rue. Le PDF source indique que les coordonnées en gras sont des repères géoréférencés vérifiés et que les autres sont des estimations par maille ; consulter le document source pour cette distinction avant tout usage cadastral.

## Registre cadastral corrigé — revue géométrique du 7 décembre 2026

Le classeur utilisateur `registre_poto_poto_coordonnees_corrigees.xlsx` a été analysé. La feuille « Registre des voies » contient 112 enregistrements exploitables (numéros principaux, entrées bis/compléments), avec 112 coordonnées finales. Les lignes de méthode/légende en bas de feuille ne sont pas des rues.

La coordonnée finale est utilisée comme ancre de recherche, jamais comme géométrie de route. La revue a interrogé les ways OSM complets et Nominatim, puis comparé le point final à la géométrie réelle. Résultat :
- **44 segments nommés validés pour le rendu (43 noms distincts)** : le nom OSM correspond au nom du registre (les variantes ne diffèrent que par les accents/diacritiques), le way est localisé à Poto-Poto et l'ancre finale est à 0–49 m de sa géométrie. Les 44 géométries nommées complètes sont enregistrées dans `data/map/poto_poto_verified_road_geometries.geojson`.
- **9 segments supplémentaires sont provisoires sur 8 ways non nommés** : Rue Kassai, Rue Loangos, Rue M'Vouti, Avenue Alphonse Alfassa, Rue Docteur Cureau, Rue du 5-Février, Rue de Kinkala, Avenue des Bornous et Avenue Miadeka. Leurs ways OSM sans name se trouvent à 3–15 m des ancres; Rue M'Vouti et Rue de Kinkala partagent un way mais leurs libellés sont limités à des segments locaux distincts. Le classeur marque ces coordonnées « À lever », « À contrôler » ou « Non revérifié »; les noms sont donc affichés provisoirement, avec vérification terrain requise.
- **60 enregistrements restent à rapprocher** : les candidats disponibles sont absents, éloignés, homonymes ou ne correspondent pas à Poto-Poto. Ils ne sont pas dessinés sur une rue supposée. Rue Mongo est bien confirmée à Poto-Poto par les sources cadastrales et les adresses officielles, mais son point de référence est proche de trois ways concurrents (Avenue Orsi et deux voies résidentielles non nommées); son segment exact reste non résolu et n'est pas dessiné.

Les 44 segments nommés validés sont inscrits dans `data/registry/street_segments.csv` avec la preuve `E-OSM-2026-12-07`. Le KML Android `android/app/src/main/assets/poto_poto_street_labels.kml` contient 49 chemins de texte supplémentaires (40 segments nommés validés et 9 segments provisoires). Avenue de France, Rue Bangala et Avenue Orsi sont déjà étiquetées par la carte de base et ne sont pas dupliquées. Le moteur utilise `PathTextShape` pour dessiner le nom le long du chemin, sans dessiner le track importé, ses extrémités, une épingle ou un cercle. Aucune nouvelle ligne routière n'est créée.

Cette validation porte sur les segments OSM existants et les ancres contrôlées, pas sur l'étendue légale complète de chaque rue. Les 60 enregistrements restants nécessitent de nouvelles géométries ou une vérification terrain avant leur affichage.

**Règle de rendu StreetFinder :** utiliser les coordonnées finales comme ancres, retrouver le way routier existant, puis dessiner le nom comme texte de chemin aligné sur sa géométrie. Ne jamais afficher l'ancre sous forme de pin/cercle, ni déplacer un nom sur un way éloigné pour forcer une correspondance.
