# Modèle de données des rues et quartiers

## Principe fondamental

Une rue est une entité géographique nommée unique. Elle peut traverser plusieurs quartiers et arrondissements. **Un quartier ne définit donc pas l'identité d'une rue.** Il décrit seulement la partie du territoire où se trouve une adresse ou un tronçon.

## Tables normalisées

- `data/registry/streets.csv` : identité stable de la rue (`street_id`), nom et état de validation. Une rue n'est créée qu'une fois, même si elle traverse plusieurs quartiers.
- `data/registry/street_segments.csv` : relation entre une rue et ses tronçons. Un tronçon peut être relié à un `osm_way_id` uniquement après vérification géographique. `sequence` décrit l'ordre le long de la rue lorsqu'il est connu. Une rue peut avoir plusieurs tronçons ; un tronçon ne doit pas être affecté à une rue sur la seule base de sa proximité.
- `data/registry/street_localities.csv` : relation plusieurs-à-plusieurs entre rues et quartiers. Plusieurs lignes pour le même `street_id` sont normales. `relationship` décrit `traverses`, `borders` ou `nearby`; seuls `traverses` et `borders` expriment un lien territorial avec la rue.
- `data/registry/street_evidence.csv` : provenance des affirmations. Les témoignages locaux, documents officiels, annuaires et observations cartographiques restent des types de preuve distincts.

## États de validation

- `reported` : information rapportée, non encore confirmée indépendamment.
- `probable` : plusieurs éléments concordants, avec incertitudes résiduelles.
- `confirmed` : corroboration suffisante et vérification humaine documentée.
- `rejected` : affirmation réfutée, conservée pour audit.

Un témoignage local direct est une preuve pertinente, particulièrement pour les usages locaux et les limites vécues des quartiers. Il ne doit toutefois pas être transformé automatiquement en géométrie ni en nom OSM. Les contradictions restent enregistrées ; elles ne sont pas effacées par un vote majoritaire.

## Exemples initiaux issus des témoignages locaux

- **Rue Bomitaba** : Moungali et Poto-Poto 2. Repère d'adresse rapporté : 03 rue Bomitaba, croisement avenue Maya-Maya, Moungali.
- **Rue Lénine** : Moungali, Poto-Poto 2 et Ouenze.

Ces lignes sont au statut `reported`. Aucun segment OSM, aucune coordonnée et aucun tracé continu ne sont affirmés à ce stade. Les quartiers et le tracé exact devront être affinés par des adresses géolocalisées, des documents et des observations de terrain.

## Règles d'intégrité

1. `street_id` reste stable même si le nom ou la liste des quartiers évolue.
2. Ne jamais créer une nouvelle rue uniquement parce qu'un nom apparaît dans un autre quartier.
3. Conserver le quartier propre à chaque adresse ; ne pas propager le quartier d'une adresse à toute la rue.
4. Ne relier un segment OSM qu'après vérification de son alignement et de ses extrémités.
5. Ne pas confondre une rue qui traverse un quartier (`traverses`) avec une rue située à proximité (`nearby`).
6. Garder la source, la date, le périmètre de l'affirmation et son statut pour chaque preuve.
