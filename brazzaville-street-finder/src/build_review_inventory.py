#!/usr/bin/env python3
"""Build a non-destructive research queue for unnamed OSM road segments.

Nearest named roads are contextual hints only. This script never assigns a
street name to an unnamed way.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
NAME_KEYS = ("name", "name_fr", "official_name", "alt_name", "loc_name", "old_name")
FIELDS = [
    "osm_way_id", "highway", "surface", "length_m",
    "start_lon", "start_lat", "midpoint_lon", "midpoint_lat", "end_lon", "end_lat",
    "nearest_named_way_id", "nearest_named_name", "nearest_named_distance_m",
    "research_status", "review_note",
]


def usable_name(props: dict[str, Any]) -> str:
    for key in NAME_KEYS:
        value = str(props.get(key) or "").strip()
        if value:
            return value
    return ""


def haversine_m(a: tuple[float, float], b: tuple[float, float]) -> float:
    lon1, lat1 = map(math.radians, a)
    lon2, lat2 = map(math.radians, b)
    dlon, dlat = lon2 - lon1, lat2 - lat1
    h = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    return 6_371_000 * 2 * math.asin(math.sqrt(h))


def line_length(coords: list[list[float]]) -> float:
    return sum(haversine_m(tuple(a), tuple(b)) for a, b in zip(coords, coords[1:]))


def midpoint(coords: list[list[float]]) -> tuple[float, float]:
    lengths = [haversine_m(tuple(a), tuple(b)) for a, b in zip(coords, coords[1:])]
    total = sum(lengths)
    if total == 0:
        return tuple(coords[0])
    target, walked = total / 2, 0.0
    for a, b, length in zip(coords, coords[1:], lengths):
        if walked + length >= target:
            fraction = (target - walked) / length if length else 0.0
            return (a[0] + (b[0] - a[0]) * fraction, a[1] + (b[1] - a[1]) * fraction)
        walked += length
    return tuple(coords[-1])


def load_features(path: Path) -> list[dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if payload.get("type") != "FeatureCollection" or not isinstance(payload.get("features"), list):
        raise ValueError("GeoJSON invalide : FeatureCollection attendue.")
    return payload["features"]


def build_inventory(features: list[dict[str, Any]], hint_radius_m: float = 500.0) -> list[dict[str, Any]]:
    named = []
    unnamed = []
    for feature in features:
        props = feature.get("properties") or {}
        geometry = feature.get("geometry") or {}
        coords = geometry.get("coordinates") or []
        if geometry.get("type") != "LineString" or len(coords) < 2:
            continue
        if usable_name(props):
            named.append((str(props.get("osm_id") or feature.get("id", "")).replace("way/", ""),
                          usable_name(props), midpoint(coords)))
        else:
            unnamed.append((feature, coords, props))

    rows = []
    for feature, coords, props in unnamed:
        mid = midpoint(coords)
        nearest = min(
            ((haversine_m(mid, point), way_id, name) for way_id, name, point in named),
            default=(None, "", ""),
            key=lambda item: item[0] if item[0] is not None else float("inf"),
        )
        distance, near_id, near_name = nearest
        if distance is not None and distance > hint_radius_m:
            near_id, near_name, distance = "", "", ""
        rows.append({
            "osm_way_id": str(props.get("osm_id") or feature.get("id", "")).replace("way/", ""),
            "highway": props.get("highway", ""),
            "surface": props.get("surface", ""),
            "length_m": round(line_length(coords), 1),
            "start_lon": coords[0][0], "start_lat": coords[0][1],
            "midpoint_lon": round(mid[0], 7), "midpoint_lat": round(mid[1], 7),
            "end_lon": coords[-1][0], "end_lat": coords[-1][1],
            "nearest_named_way_id": near_id,
            "nearest_named_name": near_name,
            "nearest_named_distance_m": round(distance, 1) if distance != "" else "",
            "research_status": "unreviewed",
            "review_note": "Nearest named road is a spatial clue only; do not copy its name without independent evidence.",
        })
    rows.sort(key=lambda row: (row["highway"], -row["length_m"], row["osm_way_id"]))
    return rows


def write_inventory(rows: list[dict[str, Any]], output: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--geojson", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--hint-radius-m", type=float, default=500.0)
    args = parser.parse_args()
    if args.hint_radius_m <= 0:
        parser.error("--hint-radius-m doit être positif.")
    rows = build_inventory(load_features(args.geojson), args.hint_radius_m)
    write_inventory(rows, args.output)
    print(f"Inventaire de recherche créé : {len(rows)} tronçons sans nom.")
    print(f"Fichier : {args.output}")
    print("Aucun nom n'a été attribué automatiquement.")


if __name__ == "__main__":
    main()
