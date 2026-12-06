#!/usr/bin/env python3
"""Collect rail, water and crossing features around provisional Poto-Poto extent.

The bbox is only a discovery window derived from an explicitly unverified OSM
relation. This collector never creates or asserts an administrative boundary.
"""
from __future__ import annotations

import argparse
import csv
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests

ROOT = Path(__file__).resolve().parents[1]
ENDPOINTS = (
    "https://ovp.dresel.systems/api-af/interpreter",
    "https://overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
)
USER_AGENT = "BrazzavilleStreetFinder/0.4 (open-data research tool)"
SELECTORS = (
    'way["railway"]',
    'way["waterway"]',
    'way["bridge"]',
    'way["man_made"~"^(embankment|pier)$"]',
    'way["name"~"Madoukou|Tchad",i]',
    'node["railway"]',
    'node["waterway"]',
    'node["ford"]',
    'node["bridge"]',
)
FIELDS = ("osm_type", "osm_id", "name", "railway", "waterway", "bridge",
          "ford", "man_made", "crossing", "layer", "source", "all_tags")


def bbox_from_geojson(path: Path) -> tuple[float, float, float, float]:
    data = json.loads(path.read_text(encoding="utf-8"))
    coords: list[tuple[float, float]] = []

    def walk(value: Any) -> None:
        if isinstance(value, (list, tuple)):
            if len(value) >= 2 and all(isinstance(v, (int, float)) for v in value[:2]):
                coords.append((float(value[0]), float(value[1])))
            else:
                for child in value:
                    walk(child)

    for feature in data.get("features", []):
        walk((feature.get("geometry") or {}).get("coordinates", []))
    if not coords:
        raise ValueError(f"Aucune coordonnée dans {path}")
    xs, ys = zip(*coords)
    return min(ys), min(xs), max(ys), max(xs)


def build_query(bbox: tuple[float, float, float, float]) -> str:
    south, west, north, east = bbox
    box = f"({south:.6f},{west:.6f},{north:.6f},{east:.6f})"
    selectors = ";\n".join(f"{selector}{box}" for selector in SELECTORS)
    return f"[out:json][timeout:180];\n(\n{selectors}\n);\nout geom;"


def parse_elements(payload: dict[str, Any]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    elements = payload.get("elements")
    if not isinstance(elements, list):
        raise ValueError("Réponse Overpass invalide : 'elements' absent.")
    rows: list[dict[str, Any]] = []
    features: list[dict[str, Any]] = []
    seen: set[tuple[str, str]] = set()
    for element in elements:
        if not isinstance(element, dict) or element.get("type") not in {"node", "way"}:
            continue
        osm_type, osm_id = element["type"], str(element.get("id", ""))
        key = (osm_type, osm_id)
        if not osm_id or key in seen:
            continue
        seen.add(key)
        tags = element.get("tags") or {}
        if osm_type == "node":
            if not isinstance(element.get("lat"), (int, float)) or not isinstance(element.get("lon"), (int, float)):
                continue
            geometry = {"type": "Point", "coordinates": [float(element["lon"]), float(element["lat"])]}
        else:
            points = element.get("geometry")
            if not isinstance(points, list) or len(points) < 2:
                continue
            geometry = {"type": "LineString", "coordinates": [
                [float(point["lon"]), float(point["lat"])] for point in points
            ]}
        props = {"osm_type": osm_type, "osm_id": osm_id}
        for field, tag in (
            ("name", "name"), ("railway", "railway"), ("waterway", "waterway"),
            ("bridge", "bridge"), ("ford", "ford"), ("man_made", "man_made"),
            ("crossing", "crossing"), ("layer", "layer"), ("source", "source"),
        ):
            props[field] = tags.get(tag, "")
        props["all_tags"] = json.dumps(tags, ensure_ascii=False, sort_keys=True)
        rows.append(props)
        features.append({"type": "Feature", "id": f"{osm_type}/{osm_id}",
                         "geometry": geometry, "properties": props})
    return rows, features


def fetch(query: str, session: requests.Session | None = None) -> tuple[dict[str, Any], str]:
    client = session or requests.Session()
    errors: list[str] = []
    for endpoint in ENDPOINTS:
        try:
            response = client.post(endpoint, data={"data": query},
                                   headers={"User-Agent": USER_AGENT}, timeout=(20, 240))
            response.raise_for_status()
            payload = response.json()
            if not isinstance(payload, dict) or not isinstance(payload.get("elements"), list):
                raise ValueError("JSON Overpass sans liste elements")
            return payload, endpoint
        except (requests.RequestException, ValueError) as exc:
            errors.append(f"{endpoint}: {exc}")
    raise RuntimeError("Tous les endpoints Overpass ont échoué :\n" + "\n".join(errors))


def write_outputs(rows: list[dict[str, Any]], features: list[dict[str, Any]],
                  endpoint: str, bbox: tuple[float, float, float, float],
                  output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    with (output_dir / "poto_poto_boundary_features.csv").open("w", newline="", encoding="utf-8-sig") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    (output_dir / "poto_poto_boundary_features.geojson").write_text(
        json.dumps({"type": "FeatureCollection", "name": "Poto-Poto boundary feature discovery",
                    "features": features}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    metadata = {
        "collected_at_utc": datetime.now(timezone.utc).isoformat(),
        "source": "OpenStreetMap via Overpass API",
        "endpoint": endpoint,
        "bbox_south_west_north_east": list(bbox),
        "feature_count": len(features),
        "node_count": sum(1 for f in features if f["geometry"]["type"] == "Point"),
        "way_count": sum(1 for f in features if f["geometry"]["type"] == "LineString"),
        "query_scope": "railway, waterway, bridges, fords, selected man_made and named Madoukou/Tchad features",
        "official_area_km2": 9.32,
        "official_area_status": "validated_by_law_11_2011_article_2",
        "search_mask_status": "unverified_osm_relation_used_for_discovery_only",
        "boundary_status": "legal_boundary_reconstruction_in_progress",
        "warning": "The legal Poto-Poto area is fixed at 9.32 km2 by Law 11-2011, Article 2. This extract uses the larger OSM relation only as a discovery window; it is not the legal boundary and must not replace the 18-component legal description.",
        "attribution": "© OpenStreetMap contributors, ODbL 1.0",
    }
    (output_dir / "poto_poto_boundary_features_metadata.json").write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--boundary-review", type=Path,
                        default=ROOT / "data/map/poto_poto_osm_boundary_review.geojson")
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    bbox = bbox_from_geojson(args.boundary_review)
    query = build_query(bbox)
    payload, endpoint = fetch(query)
    rows, features = parse_elements(payload)
    write_outputs(rows, features, endpoint, bbox, args.output_dir)
    print(f"Collecte terminée : {len(features)} objets ({endpoint})")
    print("Superficie légale : 9,32 km² (validée par la loi). Emprise OSM : recherche uniquement; reconstruction du contour légal en cours.")


if __name__ == "__main__":
    main()
