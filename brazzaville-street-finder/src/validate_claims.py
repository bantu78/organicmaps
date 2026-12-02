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


def read_csv(path: Path, required_columns: set[str] | None = None) -> list[dict[str, str]]:
    """Read UTF-8/Excel CSV and reject malformed or incomplete headers."""
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        headers = set(reader.fieldnames or [])
        missing = (required_columns or set()) - headers
        if missing:
            raise ValueError(f"{path}: colonnes absentes: {', '.join(sorted(missing))}")
        return list(reader)


def validate(roads: list[dict[str, str]], claims: list[dict[str, str]]) -> list[str]:
    errors: list[str] = []
    road_ids = {str(row.get("osm_id", "")).strip() for row in roads}
    seen: set[tuple[str, str]] = set()

    for line, claim in enumerate(claims, start=2):
        missing = REQUIRED - set(claim)
        if missing:
            errors.append(f"Ligne {line}: colonnes absentes: {', '.join(sorted(missing))}")
            continue

        name = (claim.get("proposed_name") or "").strip()
        way_id = (claim.get("osm_way_id") or "").strip()
        status = (claim.get("review_status") or "").strip().lower()
        evidence = (claim.get("evidence_url_or_file") or "").strip()
        title = (claim.get("evidence_title") or "").strip()
        location = (claim.get("location_description") or "").strip()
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
            confidence = float(claim.get("confidence", ""))
            if not 0 <= confidence <= 1:
                raise ValueError
        except (TypeError, ValueError):
            errors.append(f"Ligne {line}: confidence doit être un nombre entre 0 et 1.")

        if status == "accepted":
            if not claim.get("evidence_type", "").strip():
                errors.append(f"Ligne {line}: une proposition acceptée doit préciser evidence_type.")
            if not all((evidence, title, location)):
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
    try:
        roads = read_csv(args.roads, {"osm_id"})
        claims = read_csv(args.claims, REQUIRED)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))

    errors = validate(roads, claims)
    if errors:
        print("Validation: échec")
        for error in errors:
            print(f"- {error}")
        raise SystemExit(1)
    print(
        f"Validation: structure correcte ({len(claims)} proposition(s)). "
        "Les décisions de nommage restent à vérifier humainement."
    )


if __name__ == "__main__":
    main()
