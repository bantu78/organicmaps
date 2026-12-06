#!/usr/bin/env python3
"""Build a review-only layer from original, uncut OSM ways linked to Poto-Poto inventory candidates.

This utility deliberately does not promote geometry or establish legal locality attribution.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path
from typing import Any

KML_NS = "http://www.opengis.net/kml/2.2"
ET.register_namespace("", KML_NS)
EARTH_RADIUS_M = 6_371_008.8


def _haversine(a: list[float], b: list[float]) -> float:
    lon1, lat1 = map(math.radians, a[:2])
    lon2, lat2 = map(math.radians, b[:2])
    dlon, dlat = lon2 - lon1, lat2 - lat1
    h = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    return 2 * EARTH_RADIUS_M * math.asin(min(1.0, math.sqrt(h)))


def _validate_line(geometry: dict[str, Any], way_id: str) -> list[list[float]]:
    if not isinstance(geometry, dict) or geometry.get("type") != "LineString":
        raise ValueError(f"way/{way_id}: only original LineString geometry is supported")
    coords = geometry.get("coordinates")
    if not isinstance(coords, list) or len(coords) < 2:
        raise ValueError(f"way/{way_id}: line must contain at least two coordinate pairs")
    clean: list[list[float]] = []
    for pair in coords:
        if not isinstance(pair, (list, tuple)) or len(pair) < 2:
            raise ValueError(f"way/{way_id}: invalid coordinate pair {pair!r}")
        lon, lat = pair[0], pair[1]
        if isinstance(lon, bool) or isinstance(lat, bool) or not isinstance(lon, (int, float)) or not isinstance(lat, (int, float)):
            raise ValueError(f"way/{way_id}: coordinates must be numeric")
        if not math.isfinite(lon) or not math.isfinite(lat) or not -180 <= lon <= 180 or not -90 <= lat <= 90:
            raise ValueError(f"way/{way_id}: coordinate outside finite WGS84 bounds")
        clean.append([float(lon), float(lat)])
    return clean


def _line_length(coords: list[list[float]]) -> float:
    return sum(_haversine(a, b) for a, b in zip(coords, coords[1:]))


def _feature_id(feature: dict[str, Any]) -> str:
    props = feature.get("properties") or {}
    return str(props.get("osm_way_id") or str(feature.get("id") or "").replace("way/", "")).strip()


def _build_topology_rows(groups: dict[str, list[dict[str, Any]]], snap_m: float, short_m: float) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for entry_id, features in sorted(groups.items()):
        ids = [str(f["properties"]["osm_way_id"]) for f in features]
        endpoints = {
            str(f["properties"]["osm_way_id"]): (f["geometry"]["coordinates"][0], f["geometry"]["coordinates"][-1])
            for f in features
        }
        lengths = {str(f["properties"]["osm_way_id"]): float(f["properties"]["original_length_m"]) for f in features}
        parent = {way_id: way_id for way_id in ids}

        def find(value: str) -> str:
            while parent[value] != value:
                parent[value] = parent[parent[value]]
                value = parent[value]
            return value

        def union(a: str, b: str) -> None:
            root_a, root_b = find(a), find(b)
            if root_a != root_b:
                parent[root_b] = root_a

        endpoint_links = 0
        for index, way_a in enumerate(ids):
            for way_b in ids[index + 1:]:
                ends_a, ends_b = endpoints[way_a], endpoints[way_b]
                gap = min(_haversine(pa, pb) for pa in ends_a for pb in ends_b)
                if gap <= snap_m:
                    union(way_a, way_b)
                    endpoint_links += 1

        components: dict[str, list[str]] = defaultdict(list)
        for way_id in ids:
            components[find(way_id)].append(way_id)
        component_list = list(components.values())
        inter_component_gaps: list[tuple[float, str, str]] = []
        for index, component_a in enumerate(component_list):
            for component_b in component_list[index + 1:]:
                best = min(
                    (min(_haversine(a, b) for a in endpoints[way_a] for b in endpoints[way_b]), way_a, way_b)
                    for way_a in component_a for way_b in component_b
                )
                inter_component_gaps.append(best)
        largest_gap = max(inter_component_gaps) if inter_component_gaps else (0.0, "", "")
        first_props = features[0]["properties"]
        rows.append({
            "entry_id": entry_id,
            "street_id": first_props.get("street_id", ""),
            "canonical_name": first_props.get("street_name_canonical", ""),
            "way_count": len(ids),
            "connected_components_at_2m": len(component_list),
            "component_sizes": ";".join(str(len(c)) for c in sorted(component_list, key=lambda x: (-len(x), x))),
            "original_length_m_total": round(sum(lengths.values()), 1),
            "ways_under_10m": sum(length < short_m for length in lengths.values()),
            "endpoint_links_at_2m": endpoint_links,
            "largest_gap_between_components_m": round(largest_gap[0], 1),
            "nearest_gap_way_ids": f"{largest_gap[1]}/{largest_gap[2]}" if inter_component_gaps else "",
            "connectivity_screen": "multiple_components_review_required" if len(component_list) > 1 else "single_component_endpoint_connected",
            "review_status": "pending",
            "note": "Endpoint proximity is a topology screen only; it does not validate street identity, locality, completeness, or legal boundary.",
        })
    return rows


def _add_text(parent: ET.Element, tag: str, value: str) -> ET.Element:
    child = ET.SubElement(parent, f"{{{KML_NS}}}{tag}")
    child.text = value
    return child


def _build_kml(groups: dict[str, list[dict[str, Any]]]) -> bytes:
    root = ET.Element(f"{{{KML_NS}}}kml")
    doc = ET.SubElement(root, f"{{{KML_NS}}}Document")
    _add_text(doc, "name", "StreetFinder — Poto-Poto, géométries OSM originales — REVUE SEULEMENT")
    style = ET.SubElement(doc, f"{{{KML_NS}}}Style", {"id": "candidate-line"})
    line_style = ET.SubElement(style, f"{{{KML_NS}}}LineStyle")
    _add_text(line_style, "color", "ff00a5ff")
    _add_text(line_style, "width", "4")
    for entry_id, features in sorted(groups.items()):
        props = features[0]["properties"]
        folder = ET.SubElement(doc, f"{{{KML_NS}}}Folder")
        _add_text(folder, "name", f"{entry_id} — {props.get('street_name_canonical') or 'Nom à résoudre'}")
        place = ET.SubElement(folder, f"{{{KML_NS}}}Placemark")
        street_name = props.get("street_name_canonical") or props.get("name") or "Rue à résoudre"
        _add_text(place, "name", f"À VÉRIFIER — {street_name}")
        description = (
            f"Inventaire : {entry_id}\nNom : {street_name}\n"
            f"Street ID maître : {props.get('street_id') or 'NON RÉSOLU'}\n"
            f"Ways OSM originaux : {', '.join(str(f['properties']['osm_way_id']) for f in features)}\n"
            "Géométrie : way OSM d'origine non découpée, peut déborder de Poto-Poto.\n"
            "Statut : REVUE REQUISE — ne pas publier comme rue validée.\n"
            "Le masque OSM relation 16357198 n'est pas la limite légale de Poto-Poto."
        )
        _add_text(place, "description", description)
        _add_text(place, "styleUrl", "#candidate-line")
        multi = ET.SubElement(place, f"{{{KML_NS}}}MultiGeometry")
        for feature in features:
            line = ET.SubElement(multi, f"{{{KML_NS}}}LineString")
            _add_text(line, "tessellate", "1")
            coord_text = " ".join(f"{lon:.7f},{lat:.7f},0" for lon, lat in feature["geometry"]["coordinates"])
            _add_text(line, "coordinates", coord_text)
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def build_original_geometry_review(
    roads_data: dict[str, Any], review_data: dict[str, Any], snap_m: float = 2.0, short_m: float = 10.0
) -> tuple[dict[str, Any], list[dict[str, Any]], dict[str, Any], bytes]:
    if roads_data.get("type") != "FeatureCollection" or not isinstance(roads_data.get("features"), list):
        raise ValueError("Road source must be a GeoJSON FeatureCollection")
    if review_data.get("type") != "FeatureCollection" or not isinstance(review_data.get("features"), list):
        raise ValueError("Inventory review must be a GeoJSON FeatureCollection")

    roads_by_id: dict[str, dict[str, Any]] = {}
    for feature in roads_data["features"]:
        way_id = _feature_id(feature)
        if not way_id:
            continue
        if way_id in roads_by_id:
            raise ValueError(f"Duplicate original source way ID: {way_id}")
        roads_by_id[way_id] = feature

    seen_review_ids: set[str] = set()
    groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    output_features: list[dict[str, Any]] = []
    missing: list[str] = []
    unresolved = 0
    for reviewed_feature in review_data["features"]:
        way_id = _feature_id(reviewed_feature)
        if not way_id:
            raise ValueError("Review candidate missing OSM way ID")
        if way_id in seen_review_ids:
            raise ValueError(f"Duplicate review candidate way ID: {way_id}")
        seen_review_ids.add(way_id)
        original = roads_by_id.get(way_id)
        if original is None:
            missing.append(way_id)
            continue
        original_props = original.get("properties") or {}
        review_props = reviewed_feature.get("properties") or {}
        original_coords = _validate_line(original.get("geometry") or {}, way_id)
        original_length = _line_length(original_coords)
        clipped_geometry = reviewed_feature.get("geometry") or {}
        clipped_length = 0.0
        if clipped_geometry.get("type") == "LineString":
            clipped_length = _line_length(_validate_line(clipped_geometry, way_id))
        elif clipped_geometry.get("type") == "MultiLineString":
            parts = clipped_geometry.get("coordinates") or []
            clipped_length = sum(
                _line_length(_validate_line({"type": "LineString", "coordinates": part}, way_id))
                for part in parts
            )
        entry_id = str(review_props.get("street_entry_id") or review_props.get("inventory_entry_id") or "")
        if not entry_id:
            raise ValueError(f"way/{way_id}: missing inventory entry ID")
        street_id = str(review_props.get("street_id") or "").strip()
        if not street_id:
            unresolved += 1
        props = {
            "candidate_id": f"OSM-WAY-{way_id}",
            "osm_way_id": way_id,
            "street_entry_id": entry_id,
            "street_id": street_id,
            "street_name_canonical": str(review_props.get("street_name_canonical") or review_props.get("name") or ""),
            "source_way_name": str(original_props.get("name") or ""),
            "source_official_name": str(original_props.get("official_name") or ""),
            "source_alt_name": str(original_props.get("alt_name") or ""),
            "highway": str(original_props.get("highway") or ""),
            "geometry_status": "original_way_unclipped_review_required",
            "map_status": "review_required",
            "original_length_m": round(original_length, 2),
            "clipped_candidate_length_m": round(clipped_length, 2),
            "clipped_to_original_length_ratio": round(clipped_length / original_length, 4) if original_length else 0,
            "coordinate_count": len(original_coords),
            "geometry_source": "OpenStreetMap via Overpass; original full way geometry from Brazzaville commune extract",
            "source_attribution": "© OpenStreetMap contributors, ODbL 1.0",
            "warning": "Original uncut OSM way only. It may extend beyond Poto-Poto; the provisional OSM relation 16357198 is only a discovery mask, not the legal boundary. Identity, locality, completeness and geometry remain unvalidated.",
        }
        feature = {
            "type": "Feature",
            "id": f"way/{way_id}",
            "geometry": {"type": "LineString", "coordinates": original_coords},
            "properties": props,
        }
        output_features.append(feature)
        groups[entry_id].append(feature)

    if missing:
        raise ValueError("Original source geometry missing for review way IDs: " + ", ".join(sorted(missing, key=int)))
    if len(output_features) != len(seen_review_ids):
        raise ValueError("Not all review candidates received an original source geometry")

    topology = _build_topology_rows(groups, snap_m, short_m)
    linked_entries = sum(bool(features[0]["properties"].get("street_id")) for features in groups.values())
    summary = {
        "source_road_features": len(roads_data["features"]),
        "review_way_ids": len(seen_review_ids),
        "original_source_geometries_found": len(output_features),
        "missing_original_geometries": 0,
        "original_geometry_invalid_count": 0,
        "inventory_entries_with_way_geometry": len(groups),
        "entries_linked_to_master_street_id": linked_entries,
        "unresolved_identity_way_ids": unresolved,
        "entries_single_endpoint_component_at_2m": sum(row["connected_components_at_2m"] == 1 for row in topology),
        "entries_multiple_endpoint_components": sum(row["connected_components_at_2m"] > 1 for row in topology),
        "ways_under_10m": sum(row["ways_under_10m"] for row in topology),
        "endpoint_snap_tolerance_m": snap_m,
        "short_way_threshold_m": short_m,
        "all_features_remain_review_required": True,
        "validated_features": 0,
        "note": "Original line geometry is preserved without clipping. Endpoint connectivity is a review screen, not validation. No legal Poto-Poto boundary or official locality is inferred.",
    }
    collection = {
        "type": "FeatureCollection",
        "name": "Poto-Poto original OSM way geometries — review only",
        "metadata": summary,
        "features": output_features,
    }
    return collection, topology, summary, _build_kml(groups)


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = list(rows[0]) if rows else [
        "entry_id", "street_id", "canonical_name", "way_count",
        "connected_components_at_2m", "review_status",
    ]
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--roads", type=Path, required=True)
    parser.add_argument("--review", type=Path, required=True)
    parser.add_argument("--geojson", type=Path, required=True)
    parser.add_argument("--topology-csv", type=Path, required=True)
    parser.add_argument("--summary-json", type=Path, required=True)
    parser.add_argument("--kml", type=Path, required=True)
    parser.add_argument("--snap-m", type=float, default=2.0)
    parser.add_argument("--short-m", type=float, default=10.0)
    args = parser.parse_args()
    try:
        roads_data = json.loads(args.roads.read_text(encoding="utf-8"))
        review_data = json.loads(args.review.read_text(encoding="utf-8"))
        collection, topology, summary, kml = build_original_geometry_review(
            roads_data, review_data, args.snap_m, args.short_m
        )
        args.geojson.parent.mkdir(parents=True, exist_ok=True)
        args.geojson.write_text(
            json.dumps(collection, ensure_ascii=False, separators=(",", ":")) + "\n",
            encoding="utf-8",
        )
        write_csv(args.topology_csv, topology)
        args.summary_json.parent.mkdir(parents=True, exist_ok=True)
        args.summary_json.write_text(
            json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        args.kml.parent.mkdir(parents=True, exist_ok=True)
        args.kml.write_bytes(kml)
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"Original way geometry review failed: {error}", file=sys.stderr)
        return 2
    print("Original way geometry review:", json.dumps(summary, ensure_ascii=False, sort_keys=True))
    print("All features remain review_required; no geometry was promoted.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
