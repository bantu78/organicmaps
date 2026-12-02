#!/usr/bin/env python3
"""Validate human-reviewed street-name claims against downloaded OSM road IDs.

This tool never writes names back to OSM or Organic Maps. It only reports
whether a claim has enough traceable evidence for a human review.
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {
    "proposed_name", "osm_way_id", "evidence_type", "evidence_title",
    "evidence_url_or_file", "location_description", "confidence",
    "review_status", "review_notes",
}
VALID_STATUSES = {"pending", "accepted", "rejected", "needs_review"}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def validate(roads: list[dict[str, str]], claims: list[dict[str, str]]) -> list[str]:
    errors: list[str] = []
    road_ids = {row.get("osm_id", "").strip() for row in roads}
    seen: set[tuple[str, str]] = set()

    for line, claim in enumerate(claims, start=2):
        missing = [key for key in REQUIRED if key not in claim]
        if missing:
            errors.append(f"Ligne {line}: colonnes absentes: {', '.join(sorted(missing))}")
            continue

        name = claim["proposed_name"].strip()
        way_id = claim["osm_way_id"].strip()
        status = claim["review_status"].strip().lower()
        evidence = claim["evidence_url_or_file"].strip()
        title = claim["evidence_title"].strip()
        location = claim["location_description"].strip()
        key = (way_id, name.casefold())

        if not name:
            errors.append(f"Ligne {line}: nom proposé vide.")
        if not way_id or way_id not in road_ids:
            errors.append(f"Ligne {line}: osm_way_id {way_id!r} absent du fichier des routes.")
        if status not in VALID_STATUSES:
            errors.append(f"Ligne {line}: statut invalide {status!r}.")
        if key in seen:
            errors.append(f"Ligne {line}: proposition dupliquée pour way/{way_id}: {name}.")
        seen.add(key)

        try:
            confidence = float(claim["confidence"])
            if not 0 <= confidence <= 1:
                raise ValueError
        except (TypeError, ValueError):
            errors.append(f"Ligne {line}: confidence doit être un nombre entre 0 et 1.")

        if status == "accepted" and not all((evidence, title, location)):
            errors.append(
                f"Ligne {line}: une proposition acceptée doit avoir une preuve, "
                "un titre de preuve et une description de localisation."
            )
    return errors


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--roads", type=Path, default=ROOT / "data/roads/brazzaville_roads.csv")
    parser.add_argument("--claims", type=Path, default=ROOT / "data/evidence/claims_template.csv")
    args = parser.parse_args()

    if not args.roads.exists() or not args.claims.exists():
        parser.error("Fichiers manquants. Exécutez d'abord src.collect_sources.")
    errors = validate(read_csv(args.roads), read_csv(args.claims))
    if errors:
        print("Validation: échec")
        for error in errors:
            print(f"- {error}")
        raise SystemExit(1)
    print("Validation: structure correcte. Les décisions de nommage restent à vérifier humainement.")


if __name__ == "__main__":
    main()
