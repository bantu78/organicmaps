#!/usr/bin/env python3
"""Build a 104-entry Poto-Poto map review layer without promoting unverified geometry."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
GEOMETRY_STATUS = "candidate_clipped_to_unverified_relation"
MAP_STATUS = "review_required"


def _read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError(f"{path}: CSV header is missing")
        return list(reader)


def build_map_review(
    inventory_path: Path, linked_candidates_path: Path
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    inventory = _read_csv(inventory_path)
    required = {
        "entry_id", "canonical_name", "street_id", "match_status",
        "geometry_status", "map_status",
    }
    if not inventory or not required.issubset(inventory[0]):
        raise ValueError(f"Inventory crosswalk must include: {', '.join(sorted(required))}")
    by_entry: dict[str, dict[str, str]] = {}
    for row in inventory:
        entry_id = (row.get("entry_id") or "").strip()
        if not entry_id or entry_id in by_entry:
            raise ValueError(f"Missing or duplicate inventory entry_id: {entry_id!r}")
        by_entry[entry_id] = row

    data = json.loads(linked_candidates_path.read_text(encoding="utf-8"))
    if data.get("type") != "FeatureCollection" or not isinstance(data.get("features"), list):
        raise ValueError("Linked candidates must be a GeoJSON FeatureCollection")

    features_by_entry: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for feature in data["features"]:
        if not isinstance(feature, dict) or feature.get("type") != "Feature":
            raise ValueError("Every linked candidate must be a GeoJSON Feature")
        props = feature.get("properties") or {}
        entry_id = str(props.get("street_entry_id") or "").strip()
        if not entry_id:
            raise ValueError(f"Candidate {feature.get('id', 'unknown')} has no street_entry_id")
        if entry_id not in by_entry:
            raise ValueError(f"Candidate references unknown inventory entry_id {entry_id}")
        if props.get("map_status") != MAP_STATUS:
            raise ValueError(f"{feature.get('id', entry_id)} is not marked review_required")
        if props.get("geometry_status") != GEOMETRY_STATUS:
            raise ValueError(f"{feature.get('id', entry_id)} has an unexpected geometry status")
        if not props.get("source_attribution") or not props.get("osm_way_id"):
            raise ValueError(f"{feature.get('id', entry_id)} is missing OSM provenance")
        copied = json.loads(json.dumps(feature))
        copied_props = copied["properties"]
        registry = by_entry[entry_id]
        copied_props["inventory_entry_id"] = entry_id
        copied_props["inventory_canonical_name"] = registry["canonical_name"]
        copied_props["street_id"] = registry["street_id"]
        copied_props["registry_match_status"] = registry["match_status"]
        copied_props["map_status"] = MAP_STATUS
        copied_props["geometry_status"] = GEOMETRY_STATUS
        copied_props["map_review_warning"] = (
            "Review layer only. An inventory ID/name match does not prove the legal locality "
            "or the complete street geometry. The clipping polygon is an OSM search mask, "
            "not the legal Poto-Poto boundary. Do not publish as a validated street."
        )
        features_by_entry[entry_id].append(copied)

    summary: list[dict[str, Any]] = []
    for entry_id, row in by_entry.items():
        linked = features_by_entry.get(entry_id, [])
        summary.append({
            "entry_id": entry_id,
            "canonical_name": row["canonical_name"],
            "street_id": row["street_id"],
            "registry_match_status": row["match_status"],
            "matched_osm_way_count": len(linked),
            "osm_way_ids": ";".join(sorted({str(f["properties"]["osm_way_id"]) for f in linked})),
            "map_status": MAP_STATUS if linked else "no_osm_geometry_candidate",
            "geometry_status": GEOMETRY_STATUS if linked else "missing",
        })

    output = {
        "type": "FeatureCollection",
        "name": "StreetFinder — 104 entrées Poto-Poto (revue cartographique)",
        "metadata": {
            "inventory_entry_count": len(by_entry),
            "entries_with_osm_geometry_candidates": sum(bool(features_by_entry.get(k)) for k in by_entry),
            "review_geometry_feature_count": len(data["features"]),
            "map_status": MAP_STATUS,
            "boundary_status": "unverified_area_mismatch",
            "official_area_km2": 9.32,
            "warning": (
                "This is a review-only overlay. The 9.32 km2 legal area remains authoritative; "
                "the OSM polygon is only a discovery mask. No geometry is marked validated or ready."
            ),
        },
        "features": [feature for entry_id in by_entry for feature in features_by_entry.get(entry_id, [])],
    }
    return output, summary


def write_outputs(
    output: dict[str, Any], summary: list[dict[str, Any]], geojson_path: Path, csv_path: Path
) -> None:
    geojson_path.parent.mkdir(parents=True, exist_ok=True)
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    geojson_path.write_text(json.dumps(output, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    fields = [
        "entry_id", "canonical_name", "street_id", "registry_match_status",
        "matched_osm_way_count", "osm_way_ids", "map_status", "geometry_status",
    ]
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(summary)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory", type=Path, default=ROOT / "data/registry/poto_poto_inventory_street_id_crosswalk.csv")
    parser.add_argument("--candidates", type=Path, default=ROOT / "data/map/poto_poto_inventory_osm_linked_review.geojson")
    parser.add_argument("--geojson", type=Path, default=ROOT / "data/map/poto_poto_104_map_review.geojson")
    parser.add_argument("--csv", type=Path, default=ROOT / "data/map/poto_poto_104_map_review.csv")
    args = parser.parse_args()
    try:
        output, summary = build_map_review(args.inventory, args.candidates)
        if not output["features"]:
            raise ValueError("No linked OSM geometries found; refusing to write an empty map overlay")
        write_outputs(output, summary, args.geojson, args.csv)
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"Poto-Poto map review build failed: {error}", file=sys.stderr)
        return 2
    meta = output["metadata"]
    print(
        f"Prepared {meta['inventory_entry_count']} inventory entries; "
        f"{meta['entries_with_osm_geometry_candidates']} have OSM geometry candidates "
        f"({meta['review_geometry_feature_count']} OSM ways)."
    )
    print(f"Review GeoJSON: {args.geojson}")
    print(f"104-entry CSV: {args.csv}")
    print("All geometries remain review_required; none is map-ready.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
