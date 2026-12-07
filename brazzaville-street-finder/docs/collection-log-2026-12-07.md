# Journal de collecte StreetFinder — 7 décembre 2026

Relance du pipeline communal de collecte des voies via GitHub Actions (`[collect-roads]`). Objectif : actualiser les candidats OSM, reconstruire le lot de revue Poto-Poto de 104 entrées, récupérer les géométries d'origine, recalculer les contrôles topologiques et persister les résultats dans le registre de travail.

Règle de publication inchangée : les géométries restent candidates tant que l'identité, la continuité, la localité et la preuve de tracé ne sont pas validées. La limite OSM 16357198 demeure une emprise de recherche et non la limite légale de Poto-Poto.
