#!/usr/bin/env python3
"""Link provisional OSM road candidates to canonical Poto-Poto inventory entries."""
from __future__ import annotations
import argparse
import csv
import json
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]

# Explicitly reviewed OSM name variants. Keys are normalized; values are inventory IDs.
EXPLICIT_ALIASES = {
    "avenueducardinalemilebiayenda": "PPT-018",
    "avenueducardinalemilebiayendaexavenuedumarechalfoch": "PPT-018",
    "avenuesergentmalamine": "PPT-021",
}


def normalize_name(value: str) -> str:
    ascii_value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]", "", ascii_value.casefold())


def load_inventory(path: Path) -> tuple[dict[str, dict[str, str]], dict[str, dict[str, str]]]:
    by_name: dict[str, dict[str, str]] = {}
    by_id: dict[str, dict[str, str]] = {}
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        required = {"entry_id", "canonical_name", "entry_group"}
        if not reader.fieldnames or not required.issubset(reader.fieldnames):
            raise ValueError(f"Inventory CSV must include columns: {', '.join(sorted(required))}")
        for row in reader:
            if row["entry_group"] != "osm_named_segments":
                continue
            entry_id = row["entry_id"].strip()
            canonical = row["canonical_name"].strip()
            if not entry_id or not canonical:
                raise ValueError("OSM inventory entry is missing entry_id or canonical_name")
            key = normalize_name(canonical)
            if key in by_name and by_name[key]["entry_id"] != entry_id:
                raise ValueError(f"Ambiguous normalized inventory name: {canonical}")
            entry = {"entry_id": entry_id, "canonical_name": canonical}
            by_name[key] = entry
            by_id[entry_id] = entry
    for entry_id in EXPLICIT_ALIASES.values():
        if entry_id not in by_id:
            raise ValueError(f"Explicit alias points to unknown inventory ID: {entry_id}")
    if len(by_id) != 64:
        raise ValueError(f"Expected 64 OSM inventory identities, found {len(by_id)}")
    return by_name, by_id


def link_candidates(inventory_path: Path, candidates_path: Path) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    by_name, by_id = load_inventory(inventory_path)
    data = json.loads(candidates_path.read_text(encoding="utf-8"))
    if data.get("type") != "FeatureCollection" or not isinstance(data.get("features"), list):
        raise ValueError("Candidates input must be a GeoJSON FeatureCollection")

    features: list[dict[str, Any]] = []
    matches: dict[str, list[dict[str, str]]] = defaultdict(list)
    unmatched: dict[str, list[str]] = defaultdict(list)
    segment_match_counts = {"normalized_exact": 0, "explicit_alias": 0}

    for feature in data["features"]:
        if not isinstance(feature, dict) or feature.get("type") != "Feature":
            raise ValueError("Every candidate must be a GeoJSON Feature")
        props = feature.get("properties") or {}
        source_name = str(props.get("name") or "").strip()
        if not source_name:
            raise ValueError(f"Candidate {feature.get('id', 'unknown')} has no name")
        key = normalize_name(source_name)
        alias_id = EXPLICIT_ALIASES.get(key)
        entry = by_id.get(alias_id) if alias_id else by_name.get(key)
        way_id = str(props.get("osm_way_id") or "")
        if entry is None:
            unmatched[source_name].append(way_id or str(feature.get("id") or ""))
            continue

        match_type = "explicit_alias" if alias_id else "normalized_exact"
        segment_match_counts[match_type] += 1
        updated = dict(feature)
        linked = dict(props)
        linked["name_original_osm"] = source_name
        linked["name"] = entry["canonical_name"]
        linked["street_entry_id"] = entry["entry_id"]
        linked["street_name_canonical"] = entry["canonical_name"]
        linked["registry_match_type"] = match_type
        linked["registry_match_status"] = "matched_review_required"
        # Name matching never promotes geometry or administrative attribution.
        linked["map_status"] = "review_required"
        linked["geometry_status"] = "candidate_clipped_to_unverified_relation"
        linked["registry_review_note"] = (
            "Street identity matched to the working inventory; spatial/legal segment "
            "attribution remains under review because the OSM relation boundary is unverified."
        )
        updated["properties"] = linked
        features.append(updated)
        matches[entry["entry_id"]].append({
            "osm_way_id": way_id,
            "source_name": source_name,
            "match_type": match_type,
        })

    crosswalk: list[dict[str, Any]] = []
    for entry_id, entry in sorted(by_id.items()):
        found = matches.get(entry_id, [])
        crosswalk.append({
            "entry_id": entry_id,
            "canonical_name": entry["canonical_name"],
            "matched_osm_way_count": len(found),
            "osm_way_ids": ";".join(sorted({x["osm_way_id"] for x in found if x["osm_way_id"]})),
            "observed_osm_names": ";".join(sorted({x["source_name"] for x in found}, key=str.casefold)),
            "match_types": ";".join(sorted({x["match_type"] for x in found})),
            "map_status": "review_required" if found else "no_osm_candidate",
            "geometry_status": "candidate_clipped_to_unverified_relation" if found else "missing",
        })
    for name, way_ids in sorted(unmatched.items(), key=lambda item: item[0].casefold()):
        crosswalk.append({
            "entry_id": "",
            "canonical_name": "",
            "matched_osm_way_count": len(way_ids),
            "osm_way_ids": ";".join(sorted(set(filter(None, way_ids)))),
            "observed_osm_names": name,
            "match_types": "unmatched",
            "map_status": "unmatched_name",
            "geometry_status": "candidate_requires_identity_review",
        })

    output = {
        "type": "FeatureCollection",
        "name": "StreetFinder Poto-Poto — OSM candidates linked to inventory",
        "metadata": {
            "inventory_identity_count": len(by_id),
            "linked_osm_way_count": len(features),
            "linked_inventory_identity_count": len(matches),
            "unmatched_osm_name_count": len(unmatched),
            "segment_match_counts": segment_match_counts,
            "boundary_status": "unverified_area_mismatch",
            "warning": (
                "Registry matching links names to working inventory IDs only. All geometries "
                "remain review_required and are not legal locality assignments."
            ),
        },
        "features": features,
    }
    return output, crosswalk


def write_outputs(output: dict[str, Any], crosswalk: list[dict[str, Any]], geojson_path: Path, csv_path: Path) -> None:
    geojson_path.parent.mkdir(parents=True, exist_ok=True)
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    geojson_path.write_text(json.dumps(output, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    fields = [
        "entry_id", "canonical_name", "matched_osm_way_count", "osm_way_ids",
        "observed_osm_names", "match_types", "map_status", "geometry_status",
    ]
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(crosswalk)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory", type=Path, default=ROOT / "data/registry/poto_poto_map_inventory.csv")
    parser.add_argument("--candidates", type=Path, default=ROOT / "data/map/poto_poto_osm_way_candidates_review.geojson")
    parser.add_argument("--geojson", type=Path, default=ROOT / "data/map/poto_poto_inventory_osm_linked_review.geojson")
    parser.add_argument("--crosswalk", type=Path, default=ROOT / "data/map/poto_poto_inventory_osm_crosswalk_review.csv")
    args = parser.parse_args()
    try:
        output, crosswalk = link_candidates(args.inventory, args.candidates)
        write_outputs(output, crosswalk, args.geojson, args.crosswalk)
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"Inventory link failed: {error}", file=sys.stderr)
        return 2
    metadata = output["metadata"]
    print(
        f"Linked {metadata['linked_osm_way_count']} OSM segments to "
        f"{metadata['linked_inventory_identity_count']} of "
        f"{metadata['inventory_identity_count']} OSM inventory identities."
    )
    print(f"Unmatched OSM names: {metadata['unmatched_osm_name_count']}")
    print(f"Linked GeoJSON: {args.geojson}")
    print(f"Crosswalk CSV: {args.crosswalk}")
    print("All linked geometries remain review_required.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
