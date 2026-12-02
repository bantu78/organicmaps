# Brazzaville Street Finder

Outil de recherche et de validation des noms de rues de Brazzaville à partir des segments routiers déjà cartographiés. Le projet est isolé du code Android d'Organic Maps.

## Objectif

- Télécharger les segments routiers existants d'OpenStreetMap pour Brazzaville.
- Conserver les identifiants OSM, géométries et tags d'origine.
- Produire GeoJSON et CSV pour examiner les rues nommées et non nommées.
- Préparer un registre de preuves pour les noms proposés (sans attribution automatique non vérifiée).

## Démarrage dans Codespaces

```bash
cd /workspaces/organicmaps/brazzaville-street-finder
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m src.collect_sources --city brazzaville
```

Le collecteur utilise Overpass API et nécessite une connexion Internet. Il ne modifie aucune donnée OSM ni Organic Maps.

Après la collecte, contrôlez le registre de preuves et lancez les tests :

```bash
python -m src.validate_claims
python -m unittest discover -s tests -v
```

## Sorties

- `data/roads/brazzaville_roads.geojson` : segments routiers existants.
- `data/roads/brazzaville_roads.csv` : attributs et identifiants.
- `data/results/unnamed_roads.csv` : segments sans nom.
- `data/evidence/claims_template.csv` : registre vide des preuves à compléter.

## Validation des noms

Chaque proposition doit pointer vers un identifiant de segment OSM existant. Le statut `accepted` exige une preuve traçable, son titre et une description de localisation. Le validateur contrôle la structure et la cohérence des références ; il ne certifie pas l'authenticité de la preuve et ne modifie jamais les noms de la carte.

## Règle de validation

Un nom n'est proposé pour un segment que si une preuve relie le nom à sa position : document officiel, plan de ville géoréférencé, panneau photographié géolocalisé ou source cartographique traçable. La proximité seule n'est pas une preuve suffisante. Toute correction doit être validée humainement.

## Sources et limites

OSM est une source de géométrie et de tags, pas une autorité garantissant les noms officiels. Les données Overture, Microsoft et les documents locaux pourront être ajoutés comme sources complémentaires dans les prochaines étapes. Respecter les licences et attribuer les sources.