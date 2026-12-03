# Collecteur Overture — mode opératoire

## Pourquoi un collecteur séparé ?

Overture Transportation fournit des segments routiers mondiaux en GeoParquet et un client officiel capable de télécharger une zone par bbox. Le collecteur du projet utilise ce client via `uvx`, produit des exports distincts et préserve les identifiants, les noms et les champs `sources[]`.

Références officielles :
- [Client Python et commande download](https://docs.overturemaps.org/getting-data/overturemaps-py/)
- [Schéma Transportation / Segment](https://docs.overturemaps.org/schema/reference/transportation/segment/)
- [Guide Transportation](https://docs.overturemaps.org/guides/transportation/)

## Exécution

Depuis `brazzaville-street-finder/` :

```bash
python -m pip install uv
python -m src.collect_overture
```

La bbox par défaut est `15.10,-4.40,15.45,-4.10` (ordre ouest, sud, est, nord). C'est une enveloppe de collecte prudente, non une frontière communale. Elle doit être confrontée à la relation administrative OSM 16370691 avant d'affirmer que la couverture correspond exactement à la commune.

Pour une autre zone :

```bash
python -m src.collect_overture --bbox "ouest,sud,est,nord"
```

Pour choisir un dossier dédié :

```bash
python -m src.collect_overture --output-dir data/overture_runs/test-manuel
```

Le dossier de sortie doit être absent ou vide. Les collectes précédentes ne sont jamais écrasées. En cas d'erreur de parsing, le téléchargement brut temporaire est conservé pour diagnostic.

## Schéma et provenance

Le parseur vérifie le type GeoJSON, la présence d'un identifiant stable, l'unicité des identifiants et une géométrie LineString/MultiLineString. Il ne suppose pas que chaque segment possède un nom. Les noms principaux et variantes sont extraits pour la revue, tandis que l'objet `names` complet, `sources[]`, la bbox, la géométrie et la feature originale sont conservés.

La version de release est choisie par le client officiel depuis le catalogue STAC au moment de l'exécution. Les champs source disponibles restent préservés dans les exports. La commande et l'horodatage sont enregistrés dans les métadonnées locales.

## Règles de rapprochement

- Overture et OSM restent dans des jeux de données séparés.
- Overture contient des contributions OpenStreetMap et d'autres fournisseurs ; la concordance des deux bases n'est pas une corroboration indépendante.
- Un même nom peut désigner plusieurs rues distinctes.
- Une égalité de nom, un ID GERS, ou une proximité géométrique ne suffit pas à accepter une rue ou à transférer un nom.
- Tout futur appariement devra conserver les deux identifiants, la méthode, les métriques géométriques et les conflits sans modifier automatiquement le registre des rues.

## Tests

```bash
python -m compileall -q src tests
python -m unittest discover -s tests -v
```

Les tests sont locaux, déterministes et ne téléchargent aucune donnée.

## Automated GitHub Actions collection

The repository workflow includes an isolated `collect-overture-data` job. A push to this branch whose commit message contains `[collect-overture]` triggers the job. The resulting dataset is uploaded as a GitHub Actions artifact named `brazzaville-overture-segments-<run-id>` and retained for 14 days. The job runs the collector tests before downloading data; Overture output is kept separate from the OSM registry.
