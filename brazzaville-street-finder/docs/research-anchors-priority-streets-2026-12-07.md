# Note de recherche — ancrages documentaires prioritaires (2026-12-07)

Branche : `agent/brazzaville-street-finder`

## Objet

Consolider les preuves documentaires pour quatre rues prioritaires du lot Poto-Poto 104. Cette note ne valide aucune géométrie et ne modifie pas le statut de production des segments.

## Rue Yaoundé — PPT-065 / ST-BZV-0621

Nouveaux ancrages publiés :
- 36 rue Yaoundé, Poto-Poto : autorisation commerciale du Ministère du Commerce (8 juin 2017), dossier Bath Trading.
  Source : https://www.bdeac.org/upload/docs/application/pdf/2021-07/03_dossier_fiscal_bath_trading.pdf#page=4
- 36 rue Yaoundé, Poto-Poto : attestation fiscale / DGID et extrait RCCM (2015/2019) dans le même dossier.
  Source : https://www.bdeac.org/upload/docs/application/pdf/2021-07/03_dossier_fiscal_bath_trading.pdf#page=9
  Source : https://www.bdeac.org/upload/docs/application/pdf/2021-07/03_dossier_fiscal_bath_trading.pdf#page=1
- 127 rue Yaoundé, quartier Poto-Poto : communiqué de l'Agence Congolaise des Systèmes d'Information (juillet 2023).
  Source : https://acsi.cg/portfolio/deces-de-madame-mbete-sylvie/
- 119 rue Yaoundé : adresse de la mosquée Nour Salam 2 dans le guide CongoBlog.
  Source : https://congoblog.net/a-voir/eglises/mosquee
- 113 rue Yaoundé, Poto-Poto : annonce publiée dans Les Dépêches de Brazzaville (2 octobre 2025).
  Source : https://www.lesdepechesdebrazzaville.fr/_zbhfiles/download.php?doc=20251002_DBZ_DBZ_ALL.pdf#page=8

Interprétation : les preuves renforcent nettement l'existence et la localisation de Rue Yaoundé à Poto-Poto. L'adresse 45 déjà conservée dans le registre reste un ancrage officiel supplémentaire. Aucune de ces adresses ne donne à elle seule l'axe complet ni les extrémités de la rue.

Décision : garder l'identité confirmable par ancrages, rechercher les ways OSM non nommés / alias et examiner les géométries Overture hors masque. Ne pas importer automatiquement les ways Overture portant le même nom : l'écran actuel ne les localise pas encore de façon fiable dans Poto-Poto.

## Rue Paul Kamba — PPT-079 / ST-BZV-0009

- Le registre conserve l'ancrage officiel SGG : 1 rue Paul Kamba, arrondissement 3 Poto-Poto, Journal officiel n°46-2026.
- Un annuaire local publie l'adresse 5 rue Paul Kamba, Poto-Poto, Brazzaville.
  Source : https://www.prayers1.com/CG/Brazzaville/100784155209216/Coordination-nationale-de-la-jeunesse-musulmane-du-congo
- Le même établissement est référencé par un second annuaire, à la même adresse.
  Source : https://www.findglocal.com/CG/Brazzaville/100784155209216/Coordination-nationale-de-la-jeunesse-musulmane-du-congo

Interprétation : deux numéros rapprochés (1 et 5) confortent l'ancrage de la rue dans Poto-Poto. Le second annuaire reprend probablement la même fiche d'établissement : ne pas le compter comme corroboration indépendante.

Décision : rechercher une géométrie non nommée ou un alias dans l'environnement des adresses; aucun segment n'est validé.

## Rue Bomitaba — PPT-104 / ST-BZV-0001

- L'étude socio-anthropologique sur les secteurs et groupes vulnérables au Congo mentionne explicitement la rue Bomitaba « à Moungali ».
  Source : https://www.academia.edu/3285276/PROJET_DE_LUTTE_CONTRE_LE_VIH_SIDA_ET_DE_SANTE_AU_CONGO_BRAZZA_Etude_socio-anthropologique_sur_les_secteurs_et_les_groupes_vulnerables_prioritaires_Analyse_de_situation_et_recommandations
- Une annonce des Dépêches de Brazzaville du 31 janvier 2017 mentionne 23 bis rue Bomitaba, Poto-Poto 2 (arrêt marché Moungali).
  Source : https://www.lesdepechesdebrazzaville.fr/_zbhfiles/download.php?doc=20170131_DBZ_DBZ_ALL.pdf#page=7

Interprétation : ces documents confortent la présence de la rue dans Moungali et Poto-Poto 2, en cohérence avec les adresses officielles déjà inscrites au registre. Ils ne prouvent pas la continuité géométrique entre les points.

Décision : conserver une seule identité de rue; rechercher le tracé complet et les éventuelles coupures, sans fusionner des segments sur la seule base du nom.

## Rue Lénine — PPT-094 / ST-BZV-0002

- L'étude historique « Histoire des rues de Brazzaville » précise que la rue Lénine (secteur Moungali/Ouenzé) est l'ancienne rue Impfondo.
  Source : https://cesbc.org/publications/banzouzi_jp/histoire_des_rues_de_brazzaville.htm
- Le registre contient déjà les ancrages officiels SGG 2026 : 94 rue Lénine, arrondissement 4 Moungali (JO n°47-2026), et 56 rue Lénine, arrondissement 3 Poto-Poto (JO n°42-2026).
- Des candidats Overture portent le nom exact « Rue Lenine », mais leur source de données est OSM; ils ne constituent donc pas une corroboration indépendante.

Interprétation : l'ancienne dénomination Rue Impfondo est une piste de recherche déterminante. Le way OSM 23500640, actuellement nommé Rue d'Impfondo et ayant old_name Rue Lénine, est à examiner avec les autres ways de la chaîne historique, mais ne doit pas être renommé automatiquement.

Décision : préserver l'identité unique de Rue Lénine et vérifier la chaîne géométrique et les jonctions avant toute validation.

## Règles de statut

- Tous les éléments ci-dessus sont des preuves d'identité / d'ancrage, pas une validation de géométrie.
- Overture étiqueté OSM n'est pas une source indépendante d'OSM.
- Une adresse ponctuelle ne prouve ni le tracé complet, ni les limites de quartier, ni la continuité.
- La couche de production `poto_poto_streetfinder_validated.geojson` ne doit pas recevoir ces segments avant vérification de l'identité, de la géométrie, de la continuité et de la provenance.
