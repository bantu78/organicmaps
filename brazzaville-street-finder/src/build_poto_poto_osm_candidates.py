#!/usr/bin/env python3
"""Build a review-only OSM road overlay using the provisional Poto-Poto polygon."""
from __future__ import annotations
import argparse
import csv
import json
import sys
from pathlib import Path
from typing import Any
from shapely.geometry import GeometryCollection, LineString, MultiLineString, shape

ROOT = Path(__file__).resolve().parents[1]
NAME_FIELDS = ("official_name", "name_fr", "name", "alt_name", "loc_name", "old_name")
NON_STREET_LABELS = {
    "pont du centenaire",
    "rond-point de poto-poto",
    "rond-point de l'état major",
    "rond-point de la gare pv",
    "rond-point de la patte d'oie",
}
OSM_ATTRIBUTION = "© OpenStreetMap contributors, ODbL 1.0"


def _primary_name(properties: dict[str, Any]) -> str:
    for field in NAME_FIELDS:
        value = str(properties.get(field) or "").strip()
        if value:
            return value
    return ""


def _line_parts(geometry: Any) -> list[LineString]:
    if isinstance(geometry, LineString):
        return [geometry] if not geometry.is_empty and geometry.length > 0 else []
    if isinstance(geometry, MultiLineString):
        return [part for part in geometry.geoms if not part.is_empty and part.length > 0]
    if isinstance(geometry, GeometryCollection):
        parts: list[LineString] = []
        for item in geometry.geoms:
            parts.extend(_line_parts(item))
        return parts
    return []


def _load_boundary(path: Path) -> tuple[Any, dict[str, Any]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("type") != "FeatureCollection" or not data.get("features"):
        raise ValueError("Boundary must be a non-empty GeoJSON FeatureCollection.")
    feature = data["features"][0]
    properties = feature.get("properties") or {}
    geometry = shape(feature.get("geometry"))
    if geometry.is_empty or not geometry.is_valid:
        raise ValueError("The provisional boundary geometry is empty or invalid.")
    if properties.get("boundary_status") not in {
        "search_mask_only_not_legal_boundary",
        "unverified_area_mismatch",
    }:
        raise ValueError("Refusing to use a polygon not explicitly marked as a provisional OSM search mask.")
    if properties.get("official_area_km2") != 9.32:
        raise ValueError("The official Poto-Poto area must remain 9.32 km2.")
    if properties.get("source_attribution") != OSM_ATTRIBUTION:
        raise ValueError("Boundary attribution is missing or does not match OpenStreetMap.")
    return geometry, properties


def build_candidates(roads_path: Path, boundary_path: Path) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    roads = json.loads(roads_path.read_text(encoding="utf-8"))
    if roads.get("type") != "FeatureCollection" or not isinstance(roads.get("features"), list):
        raise ValueError("Road input must be a GeoJSON FeatureCollection.")
    boundary, boundary_props = _load_boundary(boundary_path)
    candidates: list[dict[str, Any]] = []
    rows: list[dict[str, Any]] = []

    for feature in roads["features"]:
        if not isinstance(feature, dict) or feature.get("type") != "Feature":
            continue
        properties = feature.get("properties") or {}
        name = _primary_name(properties)
        if not name or name.casefold() in NON_STREET_LABELS:
            continue
        geometry_value = feature.get("geometry")
        if not isinstance(geometry_value, dict):
            continue
        source_geometry = shape(geometry_value)
        if source_geometry.is_empty or not source_geometry.is_valid:
            continue
        parts = _line_parts(source_geometry.intersection(boundary))
        if not parts:
            continue
        output_geometry = parts[0] if len(parts) == 1 else MultiLineString(parts)
        osm_way_id = str(properties.get("osm_id") or feature.get("id") or "").replace("way/", "")
        if not osm_way_id:
            raise ValueError(f"Named road {name!r} has no OSM way id.")
        candidate_id = f"OSM-WAY-{osm_way_id}"
        candidate_properties = {
            "candidate_id": candidate_id,
            "osm_way_id": osm_way_id,
            "name": name,
            "name_original": properties.get("name", ""),
            "name_fr": properties.get("name_fr", ""),
            "official_name": properties.get("official_name", ""),
            "alt_name": properties.get("alt_name", ""),
            "old_name": properties.get("old_name", ""),
            "loc_name": properties.get("loc_name", ""),
            "highway": properties.get("highway", ""),
            "geometry_status": "candidate_clipped_to_osm_search_mask",
            "map_status": "review_required",
            "boundary_relation_id": boundary_props.get("osm_relation_id"),
            "boundary_status": boundary_props.get("boundary_status"),
            "source_dataset": "OpenStreetMap via Overpass; Brazzaville commune road extract",
            "source_attribution": OSM_ATTRIBUTION,
            "warning": (
                "Review candidate only. Clipped to OSM relation 16357198 used solely as a "
                "discovery mask; it is not the legal Poto-Poto boundary. The legal area is "
                "9.32 km2 under Law 11-2011. This intersection does not establish official locality attribution."
            ),
        }
        candidates.append({
            "type": "Feature",
            "id": candidate_id,
            "properties": candidate_properties,
            "geometry": {
                "type": output_geometry.geom_type,
                "coordinates": output_geometry.__geo_interface__["coordinates"],
            },
        })
        rows.append({
            "candidate_id": candidate_id,
            "osm_way_id": osm_way_id,
            "name": name,
            "highway": str(properties.get("highway") or ""),
            "geometry_status": candidate_properties["geometry_status"],
            "map_status": candidate_properties["map_status"],
            "boundary_relation_id": str(boundary_props.get("osm_relation_id") or ""),
            "source_attribution": OSM_ATTRIBUTION,
        })

    unique_names = {row["name"] for row in rows}
    collection = {
        "type": "FeatureCollection",
        "name": "Poto-Poto — OSM road candidates (review only)",
        "metadata": {
            "boundary_relation_id": boundary_props.get("osm_relation_id"),
            "boundary_status": boundary_props.get("boundary_status"),
            "official_law": boundary_props.get("official_law"),
            "official_area_km2": boundary_props.get("official_area_km2"),
            "osm_relation_geodesic_area_km2": boundary_props.get("osm_relation_geodesic_area_km2"),
            "area_difference_percent": boundary_props.get("area_difference_percent"),
            "candidate_way_count": len(candidates),
            "unique_name_count": len(unique_names),
            "source_attribution": OSM_ATTRIBUTION,
            "warning": (
                "Provisional review overlay only. The OSM relation polygon is not accepted "
                "as the official administrative boundary because its calculated area differs "
                "from the official 9.32 km2 area in Law 11-2011. No candidate is map-ready."
            ),
        },
        "features": candidates,
    }
    return collection, rows


def write_outputs(collection: dict[str, Any], rows: list[dict[str, Any]], geojson_path: Path, csv_path: Path) -> None:
    geojson_path.parent.mkdir(parents=True, exist_ok=True)
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    geojson_path.write_text(json.dumps(collection, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    fields = [
        "candidate_id", "osm_way_id", "name", "highway",
        "geometry_status", "map_status", "boundary_relation_id", "source_attribution",
    ]
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--roads", type=Path, required=True, help="Citywide OSM roads GeoJSON.")
    parser.add_argument("--boundary", type=Path, default=ROOT / "data/map/poto_poto_osm_boundary_review.geojson")
    parser.add_argument("--output", type=Path, default=ROOT / "data/map/poto_poto_osm_way_candidates_review.geojson")
    parser.add_argument("--csv", type=Path, default=ROOT / "data/map/poto_poto_osm_way_candidates_review.csv")
    args = parser.parse_args()
    try:
        collection, rows = build_candidates(args.roads, args.boundary)
        if not rows:
            raise ValueError("No named road ways intersect the provisional boundary.")
        write_outputs(collection, rows, args.output, args.csv)
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"Candidate build failed: {error}", file=sys.stderr)
        return 2
    print(f"Built {len(rows)} review-only OSM way candidates ({collection['metadata']['unique_name_count']} unique names).")
    print(f"GeoJSON: {args.output}")
    print(f"CSV: {args.csv}")
    print("None of these candidates is marked map-ready.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
