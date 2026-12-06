#!/usr/bin/env python3
"""Export validated StreetFinder streets or provisional review candidates to Organic Maps KML."""
from __future__ import annotations
import argparse
import json
import math
import sys
import xml.etree.ElementTree as ET
from collections import OrderedDict
from pathlib import Path
from typing import Any

KML_NS = "http://www.opengis.net/kml/2.2"
ET.register_namespace("", KML_NS)


def qname(local: str) -> str:
    return f"{{{KML_NS}}}{local}"


def _validate_line(coords: Any, feature_id: str) -> list[list[float]]:
    if not isinstance(coords, list) or len(coords) < 2:
        raise ValueError(f"{feature_id}: a line must contain at least two coordinates")
    clean = []
    for pair in coords:
        if not isinstance(pair, list) or len(pair) < 2:
            raise ValueError(f"{feature_id}: invalid coordinate pair {pair!r}")
        lon, lat = pair[0], pair[1]
        if isinstance(lon, bool) or isinstance(lat, bool):
            raise ValueError(f"{feature_id}: boolean coordinates are invalid")
        if not isinstance(lon, (int, float)) or not isinstance(lat, (int, float)):
            raise ValueError(f"{feature_id}: coordinates must be numeric")
        if not math.isfinite(lon) or not math.isfinite(lat):
            raise ValueError(f"{feature_id}: coordinates must be finite")
        if not -180 <= lon <= 180 or not -90 <= lat <= 90:
            raise ValueError(f"{feature_id}: coordinate outside WGS84 bounds")
        clean.append([float(lon), float(lat)])
    return clean


def _validated_geometries(feature: dict[str, Any]) -> list[list[list[float]]]:
    feature_id = str(feature.get("id") or "unknown")
    geometry = feature.get("geometry")
    if not isinstance(geometry, dict):
        raise ValueError(f"{feature_id}: missing geometry")
    geometry_type, coordinates = geometry.get("type"), geometry.get("coordinates")
    if geometry_type == "LineString":
        return [_validate_line(coordinates, feature_id)]
    if geometry_type == "MultiLineString":
        if not isinstance(coordinates, list) or not coordinates:
            raise ValueError(f"{feature_id}: MultiLineString has no parts")
        return [_validate_line(part, feature_id) for part in coordinates]
    raise ValueError(f"{feature_id}: only LineString or MultiLineString is supported")


def _add_text(parent: ET.Element, tag: str, value: str) -> ET.Element:
    child = ET.SubElement(parent, qname(tag))
    child.text = value
    return child


def _coords_text(points: list[list[float]]) -> str:
    return " ".join(f"{lon:.7f},{lat:.7f},0" for lon, lat in points)


def _add_line(parent: ET.Element, points: list[list[float]]) -> None:
    line = ET.SubElement(parent, qname("LineString"))
    _add_text(line, "tessellate", "1")
    _add_text(line, "coordinates", _coords_text(points))


def export_geojson_to_kml(input_path: Path, output_path: Path, review_candidates: bool = False) -> int:
    data = json.loads(input_path.read_text(encoding="utf-8"))
    if data.get("type") != "FeatureCollection" or not isinstance(data.get("features"), list):
        raise ValueError("Input must be a GeoJSON FeatureCollection")
    selected = []
    for feature in data["features"]:
        if not isinstance(feature, dict) or feature.get("type") != "Feature":
            raise ValueError("Every GeoJSON entry must be a Feature")
        props = feature.get("properties") or {}
        if review_candidates:
            if props.get("map_status") != "review_required" or props.get("geometry_status") != "candidate_clipped_to_unverified_relation":
                continue
            if not props.get("candidate_id") or not props.get("osm_way_id") or not props.get("name"):
                raise ValueError("Review candidate requires candidate_id, osm_way_id and name")
            if not props.get("warning") or not props.get("source_attribution"):
                raise ValueError("Review candidate requires warning and source_attribution")
        else:
            if props.get("map_status") != "ready" or props.get("geometry_status") != "validated":
                continue
            if not props.get("street_id") or not props.get("name"):
                raise ValueError("Map-ready feature requires street_id and name")
            if not props.get("source_attribution"):
                raise ValueError(f"{props.get('street_id')}: source_attribution is required")
        selected.append((feature, _validated_geometries(feature)))
    if not selected:
        raise ValueError("No eligible street geometries found. The exporter never writes an empty KML.")

    grouped: OrderedDict[str, dict[str, Any]] = OrderedDict()
    if review_candidates:
        for index, (feature, parts) in enumerate(selected):
            props = feature["properties"]
            key = str(props.get("street_entry_id") or feature.get("id") or f"candidate-{index}")
            record = grouped.setdefault(key, {"properties": props, "parts": [], "osm_way_ids": [], "feature_count": 0})
            record["parts"].extend(parts)
            record["osm_way_ids"].append(str(props.get("osm_way_id") or ""))
            record["feature_count"] += 1
        records = list(grouped.values())
    else:
        records = [
            {"properties": f["properties"], "parts": parts, "osm_way_ids": [], "feature_count": 1}
            for f, parts in selected
        ]

    kml = ET.Element(qname("kml"))
    document = ET.SubElement(kml, qname("Document"))
    _add_text(document, "name", (
        "StreetFinder — candidats OSM Poto-Poto (REVUE PROVISOIRE)"
        if review_candidates else "StreetFinder — Poto-Poto"
    ))
    style = ET.SubElement(document, qname("Style"), {"id": "street-line"})
    line_style = ET.SubElement(style, qname("LineStyle"))
    _add_text(line_style, "color", "ff0080ff" if review_candidates else "ff00a5ff")
    _add_text(line_style, "width", "4" if review_candidates else "5")

    for record in records:
        props = record["properties"]
        placemark = ET.SubElement(document, qname("Placemark"))
        if review_candidates:
            label = f"À VÉRIFIER — {props.get('street_name_canonical') or props['name']}"
            description = (
                f"StreetFinder entry ID: {props.get('street_entry_id', 'Non rapproché')}\n"
                f"Segments OSM associés: {record['feature_count']}\n"
                f"OSM way IDs: {', '.join(sorted(set(record['osm_way_ids'])))}\n"
                "Statut: REVUE REQUISE — ne pas considérer comme rue confirmée à Poto-Poto.\n"
                f"Avertissement: {props['warning']}\n"
                f"Attribution: {props['source_attribution']}"
            )
        else:
            label = str(props["name"])
            description = (
                f"StreetFinder ID: {props['street_id']}\n"
                f"Arrondissement: Poto-Poto\n"
                f"Localité: {props.get('locality', 'Non précisée')}\n"
                f"Source: {props['source_attribution']}"
            )
        _add_text(placemark, "name", label)
        _add_text(placemark, "description", description)
        _add_text(placemark, "styleUrl", "#street-line")
        if len(record["parts"]) == 1:
            _add_line(placemark, record["parts"][0])
        else:
            multi = ET.SubElement(placemark, qname("MultiGeometry"))
            for part in record["parts"]:
                _add_line(multi, part)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    ET.ElementTree(kml).write(output_path, encoding="utf-8", xml_declaration=True)
    return len(records)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--review-candidates", action="store_true")
    parser.add_argument("--input", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.review_candidates:
        input_path = args.input or Path("data/map/poto_poto_inventory_osm_linked_review.geojson")
        output_path = args.output or Path("data/exports/poto-poto-osm-inventory-review.kml")
    else:
        input_path = args.input or Path("data/map/poto_poto_streets.geojson")
        output_path = args.output or Path("data/exports/poto-poto-streetfinder.kml")
    try:
        count = export_geojson_to_kml(input_path, output_path, args.review_candidates)
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"Export failed: {error}", file=sys.stderr)
        return 2
    label = "review streets" if args.review_candidates else "validated streets"
    print(f"Exported {count} {label} to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
