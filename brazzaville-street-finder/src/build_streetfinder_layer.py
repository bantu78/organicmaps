#!/usr/bin/env python3
"""Build the publishable Poto-Poto StreetFinder GeoJSON from explicitly approved segments.

Candidate/review geometries are never promoted by this tool. A segment is exported
only when its registry row is validated + accepted and carries geometry-specific
source evidence and human-review metadata.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "data" / "registry"
ALLOWED_LOCALITY_RELATIONSHIPS = {"traverses", "borders"}
ALLOWED_GEOMETRIES = {"LineString", "MultiLineString"}


def read_csv(path: Path, required_fields: set[str] | None = None) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError(f"{path}: CSV header is missing")
        if required_fields and not required_fields.issubset(reader.fieldnames):
            missing = ", ".join(sorted(required_fields - set(reader.fieldnames)))
            raise ValueError(f"{path}: missing required columns: {missing}")
        return list(reader)


def load_geojson(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("type") != "FeatureCollection" or not isinstance(data.get("features"), list):
        raise ValueError("Source geometry must be a GeoJSON FeatureCollection")
    return data


def build_layer(
    streets_path: Path,
    segments_path: Path,
    localities_path: Path,
    evidence_path: Path,
    source_geojson_path: Path,
    locality_filter: str = "Poto-Poto",
) -> tuple[dict[str, Any], dict[str, int]]:
    required_segment_fields = {
        "segment_id", "street_id", "sequence", "osm_way_id", "geometry_status",
        "review_status", "geometry_source", "geometry_evidence_id",
        "geometry_reviewed_by", "geometry_reviewed_on", "notes",
    }
    streets = read_csv(streets_path)
    segments = read_csv(segments_path, required_segment_fields)
    localities = read_csv(localities_path)
    evidence = read_csv(evidence_path)

    street_by_id = {r["street_id"].strip(): r for r in streets if r.get("street_id", "").strip()}
    evidence_ids = {r["evidence_id"].strip() for r in evidence if r.get("evidence_id", "").strip()}
    # Also accept source-catalog IDs, which are valid documentary references.
    source_catalog = evidence_path.parent.parent / "evidence" / "source_catalog.csv"
    if source_catalog.exists():
        evidence_ids.update(
            r["source_id"].strip()
            for r in read_csv(source_catalog)
            if r.get("source_id", "").strip()
        )

    eligible_streets: set[str] = set()
    for row in localities:
        if (
            row.get("locality_name", "").strip().casefold() == locality_filter.casefold()
            and row.get("relationship", "").strip() in ALLOWED_LOCALITY_RELATIONSHIPS
            and row.get("review_status", "").strip() == "corroborated"
            and row.get("street_id", "").strip() in street_by_id
        ):
            eligible_streets.add(row["street_id"].strip())

    source = load_geojson(source_geojson_path)
    source_by_way: dict[str, dict[str, Any]] = {}
    for feature in source["features"]:
        props = feature.get("properties") or {}
        way_id = str(props.get("osm_way_id") or props.get("way_id") or "").strip()
        if not way_id and str(feature.get("id", "")).isdigit():
            way_id = str(feature["id"])
        if way_id:
            source_by_way[way_id] = feature

    output_features: list[dict[str, Any]] = []
    skipped = {
        "segments_total": len(segments),
        "not_validated_and_accepted": 0,
        "street_not_confirmed_or_not_in_locality": 0,
        "missing_geometry_evidence_or_reviewer": 0,
        "missing_source_geometry": 0,
        "exported": 0,
    }
    seen_segment_ids: set[str] = set()
    for row in segments:
        segment_id = row.get("segment_id", "").strip()
        if not segment_id or segment_id in seen_segment_ids:
            raise ValueError(f"Missing or duplicate segment_id: {segment_id!r}")
        seen_segment_ids.add(segment_id)
        if row.get("geometry_status", "").strip() != "validated" or row.get("review_status", "").strip() != "accepted":
            skipped["not_validated_and_accepted"] += 1
            continue

        street_id = row.get("street_id", "").strip()
        street = street_by_id.get(street_id)
        if not street or street.get("identity_status", "").strip() != "confirmed" or street_id not in eligible_streets:
            skipped["street_not_confirmed_or_not_in_locality"] += 1
            continue

        evidence_id = row.get("geometry_evidence_id", "").strip()
        if (
            evidence_id not in evidence_ids
            or not row.get("geometry_source", "").strip()
            or not row.get("geometry_reviewed_by", "").strip()
            or not row.get("geometry_reviewed_on", "").strip()
        ):
            skipped["missing_geometry_evidence_or_reviewer"] += 1
            continue

        way_id = row.get("osm_way_id", "").strip()
        source_feature = source_by_way.get(way_id)
        if not way_id or not source_feature:
            skipped["missing_source_geometry"] += 1
            continue
        geometry = source_feature.get("geometry")
        if not geometry or geometry.get("type") not in ALLOWED_GEOMETRIES:
            skipped["missing_source_geometry"] += 1
            continue

        output_features.append({
            "type": "Feature",
            "id": segment_id,
            "geometry": geometry,
            "properties": {
                "street_id": street_id,
                "name": street.get("official_name", "").strip() or street.get("name", "").strip(),
                "aliases": street.get("aliases", "").strip(),
                "segment_id": segment_id,
                "sequence": row.get("sequence", "").strip(),
                "source_osm_way_id": way_id,
                "geometry_source": row["geometry_source"].strip(),
                "geometry_evidence_id": evidence_id,
                "geometry_reviewed_by": row["geometry_reviewed_by"].strip(),
                "geometry_reviewed_on": row["geometry_reviewed_on"].strip(),
                "locality": locality_filter,
                "streetfinder_status": "validated",
            },
        })

    skipped["exported"] = len(output_features)
    output = {
        "type": "FeatureCollection",
        "name": f"StreetFinder — {locality_filter} — voies validées",
        "metadata": {
            "schema_version": "1.0",
            "layer_status": "publishable_validated_segments",
            "locality": locality_filter,
            "geometry_types": ["LineString", "MultiLineString"],
            "source_registry": "data/registry/",
            "warning": "Independent StreetFinder overlay; does not modify OpenStreetMap source data.",
            "feature_count": len(output_features),
        },
        "features": output_features,
    }
    return output, skipped


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-geojson", type=Path, required=True, help="GeoJSON containing source OSM ways keyed by osm_way_id")
    parser.add_argument("--locality", default="Poto-Poto")
    parser.add_argument("--output", type=Path, default=ROOT / "data/map/poto_poto_streetfinder_validated.geojson")
    args = parser.parse_args()
    try:
        output, counts = build_layer(
            REGISTRY / "streets.csv",
            REGISTRY / "street_segments.csv",
            REGISTRY / "street_localities.csv",
            REGISTRY / "street_evidence.csv",
            args.source_geojson,
            args.locality,
        )
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(output, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"StreetFinder layer build failed: {error}", file=sys.stderr)
        return 2
    print("StreetFinder layer build:", json.dumps(counts, ensure_ascii=False, sort_keys=True))
    if counts["exported"] == 0:
        print("No validated segments yet; an empty publishable layer was written deliberately.")
    print(f"GeoJSON: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
