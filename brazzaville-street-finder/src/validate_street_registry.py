#!/usr/bin/env python3
"""Validate the normalized street/locality/evidence registry."""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "data" / "registry"


def read_csv(path: Path, required: set[str]) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"{path.name}: colonnes manquantes: {', '.join(sorted(missing))}")
        return list(reader)


def validate_registry(registry_dir: Path = REGISTRY) -> list[str]:
    errors: list[str] = []
    try:
        streets = read_csv(registry_dir / "streets.csv", {"street_id", "name", "identity_status"})
        segments = read_csv(registry_dir / "street_segments.csv", {"segment_id", "street_id", "sequence", "osm_way_id", "geometry_status", "review_status", "geometry_source", "geometry_evidence_id", "geometry_reviewed_by", "geometry_reviewed_on", "notes"})
        localities = read_csv(registry_dir / "street_localities.csv", {"street_id", "locality_name", "relationship", "evidence_id"})
        evidence = read_csv(registry_dir / "street_evidence.csv", {"evidence_id", "evidence_type", "claim_scope"})
    except (OSError, ValueError) as exc:
        return [str(exc)]

    street_ids = [row["street_id"].strip() for row in streets]
    evidence_ids = [row["evidence_id"].strip() for row in evidence]
    segment_ids = [row["segment_id"].strip() for row in segments]
    for label, values in (("street_id", street_ids), ("evidence_id", evidence_ids), ("segment_id", segment_ids)):
        duplicates = sorted(value for value in set(values) if value and values.count(value) > 1)
        if duplicates:
            errors.append(f"{label} dupliqué(s): {', '.join(duplicates)}")

    known_streets = {value for value in street_ids if value}
    known_evidence = {value for value in evidence_ids if value}
    # Locality rows may cite either a curated claim in street_evidence.csv or
    # a source record directly in evidence/source_catalog.csv. Keep both
    # reference types valid, while still rejecting unknown IDs.
    source_catalog = registry_dir.parent / "evidence" / "source_catalog.csv"
    if source_catalog.exists():
        try:
            source_rows = read_csv(source_catalog, {"source_id"})
        except (OSError, ValueError) as exc:
            errors.append(str(exc))
            source_rows = []
        known_evidence.update(
            row["source_id"].strip() for row in source_rows if row["source_id"].strip()
        )
    for row in segments:
        sid = row["street_id"].strip()
        if sid not in known_streets:
            errors.append(f"Tronçon {row['segment_id']}: street_id inconnu '{sid}'.")
        # Empty OSM IDs are intentionally allowed until geometry is verified.
        if row["osm_way_id"].strip() and not row["osm_way_id"].strip().isdigit():
            errors.append(f"Tronçon {row['segment_id']}: osm_way_id doit être numérique ou vide.")
        geometry_status = row["geometry_status"].strip()
        review_status = row["review_status"].strip()
        if review_status == "accepted" and geometry_status != "validated":
            errors.append(f"Tronçon {row['segment_id']}: accepted exige geometry_status=validated.")
        if geometry_status == "validated" or review_status == "accepted":
            required_geometry_fields = (
                "geometry_source", "geometry_evidence_id", "geometry_reviewed_by", "geometry_reviewed_on"
            )
            missing_fields = [field for field in required_geometry_fields if not row[field].strip()]
            if missing_fields:
                errors.append(
                    f"Tronçon {row['segment_id']}: métadonnées de validation manquantes: "
                    + ", ".join(missing_fields)
                )
            elif row["geometry_evidence_id"].strip() not in known_evidence:
                errors.append(
                    f"Tronçon {row['segment_id']}: geometry_evidence_id inconnu "
                    f"'{row['geometry_evidence_id'].strip()}'."
                )
    for row in localities:
        sid, eid = row["street_id"].strip(), row["evidence_id"].strip()
        if sid not in known_streets:
            errors.append(f"Quartier '{row['locality_name']}': street_id inconnu '{sid}'.")
        if eid not in known_evidence:
            errors.append(f"Quartier '{row['locality_name']}': evidence_id inconnu '{eid}'.")
        allowed_relationships = {
            "traverses", "borders", "nearby", "address_anchor_in", "address_anchor_near",
            "cross_street_anchor_in", "explicit_quartier_road_association",
            "historic_address_anchor_in", "junction_anchor_in", "locality_reference_in",
            "map_label_anchor_in", "mapped_in", "named_in", "near_Q901_reference",
            "parallel_street_in", "press_report_locates_in", "public_works_project_in",
            "public_works_segment_in", "reported_in", "road_access_in", "route_reference_to",
            "segment_description_in", "user_confidence_high", "user_confidence_high_border",
            "user_list_formal_Q901", "user_list_subsector_association",
        }
        if row["relationship"].strip() not in allowed_relationships:
            errors.append(f"Relation territoriale invalide: '{row['relationship']}'.")
    return errors


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registry-dir", type=Path, default=REGISTRY)
    args = parser.parse_args()
    errors = validate_registry(args.registry_dir)
    if errors:
        print("REGISTRE INVALIDE")
        for error in errors:
            print(f"- {error}")
        raise SystemExit(1)
    print("Registre des rues valide : identifiants et références cohérents.")


if __name__ == "__main__":
    main()
