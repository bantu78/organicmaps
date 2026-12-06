#!/usr/bin/env python3
"""Build a separate, review-only layer for exact-name Overture discoveries.

The reviewed Overture sample has OpenStreetMap as its source lineage. This is
therefore a secondary discovery index, not independent name corroboration.
Original citywide OSM ways are kept whole and are never attributed to Poto-Poto
by this tool.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import re
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path
from typing import Any

KML_NS = "http://www.opengis.net/kml/2.2"
ET.register_namespace("", KML_NS)
EARTH_RADIUS_M = 6_371_008.8
WAY_RE = re.compile(r"(?:^|;)\s*w(\d+)(?:@\d+)?\s*(?=;|$)")


def _way_ids(value: str) -> list[str]:
    return WAY_RE.findall(value or "")


def _haversine(a: list[float], b: list[float]) -> float:
    lon1, lat1 = map(math.radians, a[:2])
    lon2, lat2 = map(math.radians, b[:2])
    dlon, dlat = lon2 - lon1, lat2 - lat1
    h = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlat / 2) ** 2
    return 2 * EARTH_RADIUS_M * math.asin(min(1.0, math.sqrt(h)))


def _line_coordinates(geometry: dict[str, Any], way_id: str) -> list[list[float]]:
    if not isinstance(geometry, dict) or geometry.get("type") != "LineString":
        raise ValueError(f"way/{way_id}: original geometry must be a LineString")
    coords = geometry.get("coordinates")
    if not isinstance(coords, list) or len(coords) < 2:
        raise ValueError(f"way/{way_id}: original geometry has fewer than two points")
    result: list[list[float]] = []
    for pair in coords:
        if not isinstance(pair, (list, tuple)) or len(pair) < 2:
            raise ValueError(f"way/{way_id}: invalid coordinate pair")
        lon, lat = pair[0], pair[1]
        if isinstance(lon, bool) or isinstance(lat, bool) or not isinstance(lon, (int, float)) or not isinstance(lat, (int, float)):
            raise ValueError(f"way/{way_id}: coordinates must be numeric")
        if not math.isfinite(lon) or not math.isfinite(lat) or not -180 <= lon <= 180 or not -90 <= lat <= 90:
            raise ValueError(f"way/{way_id}: coordinate outside WGS84 bounds")
        result.append([float(lon), float(lat)])
    return result


def _length(coords: list[list[float]]) -> float:
    return sum(_haversine(a, b) for a, b in zip(coords, coords[1:]))


def _build_topology(groups: dict[str, list[dict[str, Any]]], snap_m: float) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for entry_id, features in sorted(groups.items()):
        ids = [str(f["properties"]["osm_way_id"]) for f in features]
        ends = {
            str(f["properties"]["osm_way_id"]):
            (f["geometry"]["coordinates"][0], f["geometry"]["coordinates"][-1])
            for f in features
        }
        parent = {way_id: way_id for way_id in ids}

        def find(item: str) -> str:
            while parent[item] != item:
                parent[item] = parent[parent[item]]
                item = parent[item]
            return item

        for i, a in enumerate(ids):
            for b in ids[i + 1:]:
                gap = min(_haversine(pa, pb) for pa in ends[a] for pb in ends[b])
                if gap <= snap_m:
                    ra, rb = find(a), find(b)
                    if ra != rb:
                        parent[rb] = ra

        components: dict[str, list[str]] = defaultdict(list)
        for way_id in ids:
            components[find(way_id)].append(way_id)
        sizes = sorted((len(c) for c in components.values()), reverse=True)
        rows.append({
            "inventory_entry_id": entry_id,
            "canonical_name": features[0]["properties"]["inventory_canonical_name"],
            "way_count": len(ids),
            "connected_components_at_2m": len(components),
            "component_sizes": ";".join(map(str, sizes)),
            "original_length_m_total": round(sum(f["properties"]["original_length_m"] for f in features), 1),
            "review_status": "pending",
            "note": "Overture exact-name discovery is OSM-derived; endpoint connectivity is not locality or street-identity validation.",
        })
    return rows


def _add_text(parent: ET.Element, tag: str, value: str) -> ET.Element:
    item = ET.SubElement(parent, f"{{{KML_NS}}}{tag}")
    item.text = value
    return item


def _build_kml(groups: dict[str, list[dict[str, Any]]]) -> bytes:
    root = ET.Element(f"{{{KML_NS}}}kml")
    doc = ET.SubElement(root, f"{{{KML_NS}}}Document")
    _add_text(doc, "name", "StreetFinder — correspondances Overture exactes issues d’OSM — REVUE SEULEMENT")
    style = ET.SubElement(doc, f"{{{KML_NS}}}Style", {"id": "overture-candidate"})
    line_style = ET.SubElement(style, f"{{{KML_NS}}}LineStyle")
    _add_text(line_style, "color", "ff00ffff")
    _add_text(line_style, "width", "4")
    for entry_id, features in sorted(groups.items()):
        props = features[0]["properties"]
        folder = ET.SubElement(doc, f"{{{KML_NS}}}Folder")
        _add_text(folder, "name", f"{entry_id} — {props['inventory_canonical_name']}")
        place = ET.SubElement(folder, f"{{{KML_NS}}}Placemark")
        _add_text(place, "name", f"À VÉRIFIER — {props['inventory_canonical_name']}")
        ids = ", ".join(str(f["properties"]["osm_way_id"]) for f in features)
        _add_text(
            place, "description",
            f"Correspondance exacte issue de l’écran Overture ; la provenance des occurrences dans l’échantillon est OpenStreetMap, donc pas de confirmation indépendante. Ways : {ids}. Géométries originales non découpées ; elles peuvent être hors de Poto-Poto. Statut : revue requise."
        )
        _add_text(place, "styleUrl", "#overture-candidate")
        multi = ET.SubElement(place, f"{{{KML_NS}}}MultiGeometry")
        for feature in features:
            line = ET.SubElement(multi, f"{{{KML_NS}}}LineString")
            _add_text(line, "tessellate", "1")
            coords = " ".join(
                f"{lon:.7f},{lat:.7f},0"
                for lon, lat in feature["geometry"]["coordinates"]
            )
            _add_text(line, "coordinates", coords)
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def build_supplemental_candidates(
    roads_data: dict[str, Any],
    overture_rows: list[dict[str, str]],
    primary_review: dict[str, Any] | None = None,
    snap_m: float = 2.0,
) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]], dict[str, Any], bytes]:
    if roads_data.get("type") != "FeatureCollection" or not isinstance(roads_data.get("features"), list):
        raise ValueError("Road source must be a GeoJSON FeatureCollection")
    road_by_id: dict[str, dict[str, Any]] = {}
    for feature in roads_data["features"]:
        props = feature.get("properties") or {}
        way_id = str(props.get("osm_id") or str(feature.get("id") or "").removeprefix("way/")).strip()
        if not way_id:
            continue
        if way_id in road_by_id:
            raise ValueError(f"Duplicate source OSM way ID: {way_id}")
        road_by_id[way_id] = feature

    primary_ids: set[str] = set()
    if primary_review:
        for feature in primary_review.get("features", []):
            props = feature.get("properties") or {}
            if props.get("osm_way_id"):
                primary_ids.add(str(props["osm_way_id"]))

    groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    rows: list[dict[str, Any]] = []
    seen_assignments: dict[str, str] = {}
    reused_primary: set[str] = set()
    missing: set[str] = set()
    for row in overture_rows:
        if row.get("review_status") != "exact_name_candidate_spatial_review_required":
            continue
        entry_id = str(row.get("entry_id") or "").strip()
        canonical = str(row.get("canonical_name") or "").strip()
        matched_name = str(row.get("overture_exact_name_match") or "").strip()
        ids = _way_ids(row.get("source_osm_record_ids", ""))
        if not entry_id or not canonical:
            raise ValueError("Overture exact-name row requires entry_id and canonical_name")
        if not ids:
            continue
        for way_id in ids:
            if way_id in seen_assignments and seen_assignments[way_id] != entry_id:
                raise ValueError(f"OSM way/{way_id} assigned to multiple inventory entries")
            seen_assignments[way_id] = entry_id
            if way_id in primary_ids:
                reused_primary.add(way_id)
                continue
            original = road_by_id.get(way_id)
            if original is None:
                missing.add(way_id)
                continue
            coords = _line_coordinates(original.get("geometry") or {}, way_id)
            source_props = original.get("properties") or {}
            original_length = _length(coords)
            props = {
                "candidate_id": f"OVERTURE-OSM-WAY-{way_id}",
                "inventory_entry_id": entry_id,
                "inventory_canonical_name": canonical,
                "overture_matched_name": matched_name,
                "osm_way_id": way_id,
                "osm_source_name": str(source_props.get("name") or ""),
                "highway": str(source_props.get("highway") or ""),
                "original_length_m": round(original_length, 2),
                "source_lineage": "Overture screen; the reviewed sample reports OpenStreetMap as its source dataset",
                "geometry_source": "OpenStreetMap commune extract; original full way, uncut",
                "geometry_status": "supplemental_candidate_review_required",
                "identity_status": "candidate_exact_name_only",
                "locality_status": "unresolved_spatial_review_required",
                "map_status": "review_required",
                "warning": "Overture is OSM-derived in this sample and is not independent confirmation. The full way may lie outside Poto-Poto. Do not promote or merge automatically.",
            }
            feature = {
                "type": "Feature",
                "id": f"way/{way_id}",
                "geometry": {"type": "LineString", "coordinates": coords},
                "properties": props,
            }
            groups[entry_id].append(feature)
            rows.append({
                "inventory_entry_id": entry_id,
                "inventory_canonical_name": canonical,
                "overture_matched_name": matched_name,
                "osm_way_id": way_id,
                "osm_source_name": props["osm_source_name"],
                "highway": props["highway"],
                "original_length_m": props["original_length_m"],
                "source_lineage": props["source_lineage"],
                "geometry_status": props["geometry_status"],
                "identity_status": props["identity_status"],
                "locality_status": props["locality_status"],
                "map_status": props["map_status"],
            })

    if missing:
        raise ValueError("Original commune geometries missing for Overture way IDs: " + ", ".join(sorted(missing, key=int)))
    features = [f for entry in sorted(groups) for f in groups[entry]]
    topology = _build_topology(groups, snap_m)
    summary = {
        "source_road_features": len(roads_data["features"]),
        "overture_exact_name_inventory_entries": len(groups),
        "original_way_geometries_found": len(features),
        "missing_original_geometries": 0,
        "reused_primary_candidate_way_ids": len(reused_primary),
        "new_supplemental_way_ids": len(features),
        "ways_single_endpoint_component_at_2m": sum(r["connected_components_at_2m"] == 1 for r in topology),
        "ways_multiple_endpoint_components_at_2m": sum(r["connected_components_at_2m"] > 1 for r in topology),
        "endpoint_snap_tolerance_m": snap_m,
        "all_features_remain_review_required": True,
        "validated_features": 0,
        "source_lineage_note": "All source occurrences in the reviewed Overture sample reported OpenStreetMap; this is a discovery crosswalk, not independent corroboration.",
        "locality_note": "Full commune ways are preserved. No Poto-Poto legal boundary or locality is inferred.",
    }
    collection = {
        "type": "FeatureCollection",
        "name": "Poto-Poto supplementary Overture exact-name candidates — review only",
        "metadata": summary,
        "features": features,
    }
    return collection, rows, topology, summary, _build_kml(groups)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--roads", type=Path, required=True)
    parser.add_argument("--overture-review", type=Path, required=True)
    parser.add_argument("--primary-review", type=Path)
    parser.add_argument("--geojson", type=Path, required=True)
    parser.add_argument("--ways-csv", type=Path, required=True)
    parser.add_argument("--topology-csv", type=Path, required=True)
    parser.add_argument("--summary-json", type=Path, required=True)
    parser.add_argument("--kml", type=Path, required=True)
    args = parser.parse_args()
    try:
        roads = json.loads(args.roads.read_text(encoding="utf-8"))
        overture_rows = list(csv.DictReader(args.overture_review.open(encoding="utf-8-sig", newline="")))
        primary = json.loads(args.primary_review.read_text(encoding="utf-8")) if args.primary_review else None
        collection, way_rows, topology, summary, kml = build_supplemental_candidates(
            roads, overture_rows, primary
        )
        for path in (args.geojson, args.ways_csv, args.topology_csv, args.summary_json, args.kml):
            path.parent.mkdir(parents=True, exist_ok=True)
        args.geojson.write_text(json.dumps(collection, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
        for path, rows in ((args.ways_csv, way_rows), (args.topology_csv, topology)):
            fields = list(rows[0]) if rows else ["inventory_entry_id", "review_status"]
            with path.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=fields)
                writer.writeheader()
                writer.writerows(rows)
        args.summary_json.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        args.kml.write_bytes(kml)
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"Supplemental Overture candidate build failed: {error}", file=sys.stderr)
        return 2
    print("Supplemental Overture candidates:", json.dumps(summary, ensure_ascii=False, sort_keys=True))
    print("All features remain review_required; no registry or production layer was changed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
