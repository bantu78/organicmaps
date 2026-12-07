# Complément de recherche — sources historiques et repères OSM

Date : 2026-12-07
Branche : `agent/brazzaville-street-finder`

Ce complément ajoute des sources documentaires et une piste OSM. Il ne valide pas de géométrie.

## Rue Paul Kamba — Poto-Poto

Ancrages indépendants supplémentaires :
- Journal officiel du 1er septembre 1969 : parcelle située à Brazzaville-Poto-Poto, « rue Paul Kamba n° 28 ».
  Source : https://sgg.cg/JO/1969/congo-jo-1969-17.pdf#page=11
- Journal officiel de juin 1962 : parcelle « 7, rue Paul Kamba », Poto-Poto.
  Source : https://archive.gazettes.africa/archive/cg/1962/cg-journal-officiel-dated-1962-06-01-no-11.pdf#page=64
- ARMP : STRABA, adresse « 03, Rue Paul KAMBA Poto-Poto ».
  Source : https://armp.cg/services-companies.php
- Note OSM n°2218677, ouverte le 5 juin 2020 par Allel Yahya : « Falchi » POI name Rue Paul Kamba, POI type highway-residential, donnée source OSM datée du 21 juin 2019 (Maps.me).
  Source : https://resultmaps.neis-one.org/osm-notes-country?c=Republic+of+the+Congo

Interprétation : les adresses historiques 7 et 28, les adresses contemporaines 1 et 3 déjà relevées, et la note OSM renforcent fortement l'existence de la rue. La note OSM ne fournit pas dans le résumé consulté de way ID ni de coordonnées; elle constitue une piste de localisation à retrouver, pas un segment à importer.

## Rue Yaoundé — Poto-Poto

- 36, rue Yaoundé, Poto-Poto : autorisation du Ministère du Commerce accordée à Bath Trading le 8 juin 2017.
  Source : https://www.bdeac.org/upload/docs/application/pdf/2021-07/03_dossier_fiscal_bath_trading.pdf#page=4
- 36, rue Yaoundé, Poto-Poto : extrait RCCM du 23 juillet 2015.
  Source : https://www.bdeac.org/upload/docs/application/pdf/2021-07/03_dossier_fiscal_bath_trading.pdf#page=1
- 36, rue Yaoundé, quartier CQ 31, arrondissement Poto-Poto : attestation DGID du 19 août 2015.
  Source : https://www.bdeac.org/upload/docs/application/pdf/2021-07/03_dossier_fiscal_bath_trading.pdf#page=9
- 119, rue Yaoundé : Mosquée Nour Salam 2, annuaire CongoBlog.
  Source : https://congoblog.net/a-voir/eglises/mosquee
- 127, rue Yaoundé, quartier Poto-Poto : communiqué ACSI de juillet 2023.
  Source : https://acsi.cg/portfolio/deces-de-madame-mbete-sylvie/

Interprétation : la convergence d'adresses 36, 119 et 127 appuie l'existence et la localisation de la rue à Poto-Poto. Les 36/119/127 sont des ancrages, pas des points de tracé exacts.

## Rue Bomitaba — Moungali

- Journal officiel de 1971 : « 66, rue Bomitaba », Brazzaville-Moungali.
  Source : https://sgg.cg/JO/1971/congo-jo-1971-12.pdf#page=22
- Annuaire Go Africa Online : 25 bis rue Bomitaba, Moungali.
  Source : https://www.goafricaonline.com/cg/1181240-thievy-trading-company
- Les ancrages Poto-Poto 2 conservés dans le registre restent distincts et compatibles avec une rue traversant plusieurs secteurs.

Interprétation : nouvel ancrage historique précis à Moungali; ne pas scinder la rue par quartier.

## Rue Lénine / ancienne Rue d'Impfondo

- Le Journal officiel de 1962 mentionne « 55, rue d'Impfondo », Poto-Poto.
  Source : https://archive.gazettes.africa/archive/cg/1962/cg-journal-officiel-dated-1962-06-01-no-11.pdf#page=64
- L'étude historique de Jean-Pierre Banzouzi identifie Lénine comme l'ancienne rue Impfondo dans les secteurs Moungali/Ouenzé.
  Source : https://cesbc.org/publications/banzouzi_jp/histoire_des_rues_de_brazzaville.htm
- La loi n°11-2011 portant délimitation des arrondissements indique que la limite nord de l'arrondissement 3 Poto-Poto suit le boulevard Alfred Raoul jusqu'au pont du Centenaire, puis le chemin de fer Congo-Océan jusqu'au croisement avec la rue Lénine, puis la rue Lénine jusqu'au pont sur la rivière Madoukou.
  Source : https://www.sgg.cg/textes-officiels/lois/2011/congo-loi-2011-11.pdf#page=2
- Le registre conserve déjà les adresses officielles 56 rue Lénine (arrondissement 3 Poto-Poto, JO n°42-2026) et 94 rue Lénine (arrondissement 4 Moungali, JO n°47-2026).

Interprétation : la loi fournit une description officielle de l'axe de Rue Lénine comme limite administrative entre arrondissements sur une portion. Elle ne donne pas de coordonnées; la route et le pont sur Madoukou doivent être géoréférencés avant de délimiter le tracé. Le way 23500640 Rue d'Impfondo/old_name Rue Lénine reste une piste à vérifier, pas une acceptation automatique.

## Consignes de validation

1. Chercher les ways et les routes non nommées autour des ancrages et des intersections décrites.
2. Retrouver les coordonnées de la note OSM 2218677 et le POI source « Falchi » avant d'associer une voie à Rue Paul Kamba.
3. Pour Rue Lénine, tester la continuité entre le chemin de fer, le croisement avec la rue, et le pont de la rivière Madoukou.
4. Ne pas utiliser une limite OSM de quartier non officielle comme limite légale.
5. Aucun segment n'est promu en production par cette note.
